import json
import random
import datetime

# Configuration
OUTPUT_FILE = "final_refined_data.jsonl"
# We want to add significant new examples to reach 6000+ total.
# Base is ~2700. We need ~3300 more.
HIGH_PRIORITY_COUNT = 300  # 6 * 300 = 1800
MEDIUM_PRIORITY_COUNT = 150 # 21 * 150 = 3150
# Total ~ 4950 new examples, Grand Total ~ 7650

# Full map aligned with generate_comprehensive_training_data.py schemas
# key differences fixed: 
# - level is STRING ("50", "max") 
# - state/enabled is STRING ("on", "off") and key is 'state' not 'enabled'
INTENT_MAP = {
    # --- HIGH PRIORITY (FAILING) ---
    "set_ringer_mode": {
        "phrases": [
            "mute phone", "silence phone", "turn off ringer", "put on silent", "shush phone",
            "mute calls", "silent mode", "go silent", "quiet mode", "vibrate only", "vibrate mode",
            "enable vibrate", "disable sound", "turn off sound", "ringer off"
        ],
        "args": [
            {"mode": "silent"}, {"mode": "vibrate"}, {"mode": "normal"}
        ],
        "priority": "high"
    },
    "set_brightness": {
        "phrases": [
            "dim screen", "lower brightness", "make screen darker", "brighten screen", "increase brightness",
            "max brightness", "min brightness", "screen too bright", "screen too dark", "adjust backlight",
            "set brightness to 50%", "turn up brightness", "turn down brightness"
        ],
        "args": [
            {"level": "0"}, {"level": "50"}, {"level": "100"}, {"level": "25"}, {"level": "75"}, 
            {"level": "10"}, {"level": "auto"}, {"level": "max"}, {"level": "min"}
        ],
        "priority": "high"
    },
    "set_volume": {
        "phrases": [
            "turn up volume", "turn down volume", "volume up", "volume down", "make it louder",
            "make it quieter", "mute media", "max volume", "min volume", "quiet down",
            "boost volume", "lower sound", "raise sound", "mute music"
        ],
        "args": [
            {"level": "0"}, {"level": "50"}, 
            {"level": "100"}, {"level": "10"}, {"level": "max"}, {"level": "mute"}
        ],
        "priority": "high"
    },
    "make_phone_call": {
        "phrases": [
            "call dad", "ring mom", "dial 555-0199", "phone home", "call emergency",
            "make a call to bob", "voice call alice", "connect me to john",
            "call 911", "dial number", "call number"
        ],
        "args": [ # Handled dynamically mostly, but templates here
            {"phone_number": "555-1234"}, {"phone_number": "Mom"}, {"phone_number": "Dad"},
            {"phone_number": "John Doe"}, {"phone_number": "911"}
        ],
        "priority": "high"
    },
    "turn_on_flashlight": {
        "phrases": [
             "flashlight on", "torch on", "enable flashlight", "light on", "I can't see",
             "shine light", "activate torch", "turn on the light", "lantern on"
        ],
        "args": [{}],
        "priority": "high"
    },
    "set_alarm": {
         "phrases": [
            "wake me up at 7", "alarm for 6am", "set an alarm", "wake up call 8:00",
            "alert me in the morning", "buzz me at noon", "alarm clock 7:30", "start alarm"
        ],
        "args": [
            {"time": "07:00", "label": ""}, {"time": "06:00", "label": ""}, 
            {"time": "08:00", "label": "work"}, {"time": "12:00", "label": ""}, {"time": "09:30", "label": ""}
        ],
        "priority": "high"
    },
    "turn_off_flashlight": {
         "phrases": ["flashlight off", "torch off", "stop light", "kill light"],
         "args": [{}],
         "priority": "high" # Bumped priority to balance ON/OFF
    },

    # --- MEDIUM PRIORITY ---
    # Aligned schemas check:
    # send_sms: phone_number, message
    "send_sms": {
        "phrases": ["text mom", "send message to dad", "sms john", "message alice hello"],
        "args": [{"phone_number": "555-0000", "message": "Hello"}, {"phone_number": "Mom", "message": "Hi"}],
        "priority": "medium"
    },
    # read_sms: contact_filter
    "read_sms": {
        "phrases": ["read messages", "show texts", "check sms", "get messages", "my messages"],
        "args": [{}, {"contact_filter": "Mom"}, {"contact_filter": "John"}],
        "priority": "medium"
    },
    "answer_call": {
        "phrases": ["pick up", "answer phone", "take call", "accept call", "hello"],
        "args": [{}],
        "priority": "medium"
    },
    "reject_call": {
        "phrases": ["hang up", "reject call", "decline call", "busy", "send to voicemail"],
        "args": [{}],
        "priority": "medium"
    },
    "open_app": {
        "phrases": ["open youtube", "launch gmail", "start spotify", "go to maps", "run calculator"],
        "args": [{"app_name": "YouTube"}, {"app_name": "Gmail"}, {"app_name": "Maps"}],
        "priority": "medium"
    },
    # toggle_wifi: state (STRING)
    "toggle_wifi": {
        "phrases": ["turn wifi on", "wifi off", "enable wifi", "disable internet", "toggle wifi"],
        "args": [{"state": "on"}, {"state": "off"}],
        "priority": "medium"
    },
    # toggle_bluetooth: state (STRING)
    "toggle_bluetooth": {
         "phrases": ["bluetooth on", "connect bluetooth", "disable bluetooth", "bt off"],
         "args": [{"state": "on"}, {"state": "off"}],
         "priority": "medium"
    },
    # toggle_airplane_mode: state (STRING)
    "toggle_airplane_mode": {
         "phrases": ["airplane mode on", "flight mode", "go offline", "disable radio"],
         "args": [{"state": "on"}, {"state": "off"}],
         "priority": "medium"
    },
    "take_photo": {
         "phrases": ["take a picture", "snap photo", "capture image", "selfie"],
         "args": [{}],
         "priority": "medium"
    },
     "open_gallery": {
         "phrases": ["show photos", "open gallery", "view pictures", "my images", "see photos"],
         "args": [{}],
         "priority": "medium"
    },
    # get_directions: destination, mode
    "get_directions": {
         "phrases": ["navigate home", "directions to work", "go to airport", "map to starbucks"],
         "args": [{"destination": "Home", "mode": "driving"}, {"destination": "Airport", "mode": "driving"}, 
                  {"destination": "Work", "mode": "transit"}],
         "priority": "medium"
    },
    # Missing from previous map:
    "create_calendar_event": {"phrases": ["new meeting", "schedule event"], "args": [{"title": "Meeting", "datetime": "2025-06-05T10:00:00"}], "priority": "medium"},
    "delete_calendar_event": {"phrases": ["cancel meeting", "remove event"], "args": [{"event_title": "Meeting"}], "priority": "medium"},
    "create_contact": {"phrases": ["save number", "add contact"], "args": [{"first_name": "Bob", "last_name": "Jones", "phone_number":"123", "email": "bob@email.com"}], "priority": "medium"},
    "delete_contact": {"phrases": ["remove contact", "delete bob"], "args": [{"name": "Bob"}], "priority": "medium"},
    "play_music": {"phrases": ["play song", "music start", "resume"], "args": [{"query": "rock"}], "priority": "medium"},
    "pause_music": {"phrases": ["pause", "stop music", "hold"], "args": [{}], "priority": "medium"},
    "next_track": {"phrases": ["skip song", "next", "play next"], "args": [{}], "priority": "medium"},
    "previous_track": {"phrases": ["go back", "previous song", "replay"], "args": [{}], "priority": "medium"},
    "search_web": {"phrases": ["google pizza", "search cat"], "args": [{"query": "pizza"}, {"query": "cat"}], "priority": "medium"},
    "open_url": {"phrases": ["open google.com", "goto website"], "args": [{"url": "https://google.com"}], "priority": "medium"},
    "read_notifications": {"phrases": ["read alerts"], "args": [{"count": 5}], "priority": "medium"}, # count is INT in schema
    "clear_notifications": {"phrases": ["clear all"], "args": [{"app_name": ""}], "priority": "medium"},
    "reply_to_notification": {"phrases": ["reply yes"], "args": [{"target": "mom", "message": "yes"}], "priority": "medium"},
}

TOOLS = [
    {"function": {"name": "turn_on_flashlight", "description": "Turns the flashlight on.", "parameters": {"type": "OBJECT", "properties": {}}}},
    {"function": {"name": "turn_off_flashlight", "description": "Turns the flashlight off.", "parameters": {"type": "OBJECT", "properties": {}}}},
    {"function": {"name": "make_phone_call", "description": "Makes a phone call to a contact or phone number.", "parameters": {"type": "OBJECT", "properties": {"phone_number": {"type": "STRING", "description": "The phone number or contact name to call."}}, "required": ["phone_number"]}}},
    {"function": {"name": "send_sms", "description": "Sends an SMS text message.", "parameters": {"type": "OBJECT", "properties": {"phone_number": {"type": "STRING", "description": "The phone number or contact name to send the message to."}, "message": {"type": "STRING", "description": "The message content to send."}}, "required": ["phone_number", "message"]}}},
    {"function": {"name": "read_sms", "description": "Reads recent SMS messages from a contact or all messages.", "parameters": {"type": "OBJECT", "properties": {"contact_filter": {"type": "STRING", "description": "Optional contact name or phone number to filter messages. Leave empty for all messages."}}}}},
    {"function": {"name": "answer_call", "description": "Answers an incoming phone call.", "parameters": {"type": "OBJECT", "properties": {}}}},
    {"function": {"name": "reject_call", "description": "Rejects or declines an incoming phone call.", "parameters": {"type": "OBJECT", "properties": {}}}},
    {"function": {"name": "get_call_log", "description": "Retrieves recent call history log.", "parameters": {"type": "OBJECT", "properties": {"count": {"type": "INTEGER", "description": "Number of recent calls to retrieve. Default is 10."}}}}},
    {"function": {"name": "create_calendar_event", "description": "Creates a new calendar event.", "parameters": {"type": "OBJECT", "properties": {"title": {"type": "STRING", "description": "The title of the event."}, "datetime": {"type": "STRING", "description": "The date and time of the event in the format YYYY-MM-DDTHH:MM:SS."}}, "required": ["title", "datetime"]}}},
    {"function": {"name": "update_calendar_event", "description": "Updates an existing calendar event.", "parameters": {"type": "OBJECT", "properties": {"event_title": {"type": "STRING", "description": "The title of the event to update."}, "new_datetime": {"type": "STRING", "description": "The new date and time in format YYYY-MM-DDTHH:MM:SS."}}, "required": ["event_title", "new_datetime"]}}},
    {"function": {"name": "delete_calendar_event", "description": "Deletes a calendar event.", "parameters": {"type": "OBJECT", "properties": {"event_title": {"type": "STRING", "description": "The title of the event to delete."}}, "required": ["event_title"]}}},
    {"function": {"name": "set_alarm", "description": "Sets an alarm or timer.", "parameters": {"type": "OBJECT", "properties": {"time": {"type": "STRING", "description": "The time for the alarm in format HH:MM (24-hour format)."}, "label": {"type": "STRING", "description": "Optional label or description for the alarm."}}, "required": ["time"]}}},
    {"function": {"name": "set_reminder", "description": "Creates a reminder notification.", "parameters": {"type": "OBJECT", "properties": {"message": {"type": "STRING", "description": "The reminder message or title."}, "datetime": {"type": "STRING", "description": "The date and time for the reminder in format YYYY-MM-DDTHH:MM:SS."}}, "required": ["message", "datetime"]}}},
    {"function": {"name": "create_contact", "description": "Creates a contact in the phone's contact list.", "parameters": {"type": "OBJECT", "properties": {"first_name": {"type": "STRING", "description": "The first name of the contact."}, "last_name": {"type": "STRING", "description": "The last name of the contact."}, "phone_number": {"type": "STRING", "description": "The phone number of the contact."}, "email": {"type": "STRING", "description": "The email address of the contact."}}, "required": ["first_name", "last_name"]}}},
    {"function": {"name": "search_contact", "description": "Searches for a contact by name.", "parameters": {"type": "OBJECT", "properties": {"name": {"type": "STRING", "description": "The name of the contact to search for."}}, "required": ["name"]}}},
    {"function": {"name": "delete_contact", "description": "Deletes a contact from the phone's contact list.", "parameters": {"type": "OBJECT", "properties": {"name": {"type": "STRING", "description": "The name of the contact to delete."}}, "required": ["name"]}}},
    {"function": {"name": "send_email", "description": "Sends an email.", "parameters": {"type": "OBJECT", "properties": {"to": {"type": "STRING", "description": "The email address of the recipient."}, "subject": {"type": "STRING", "description": "The subject of the email."}, "body": {"type": "STRING", "description": "The body of the email."}}, "required": ["to", "subject"]}}},
    {"function": {"name": "play_music", "description": "Plays music or resumes media playback.", "parameters": {"type": "OBJECT", "properties": {"query": {"type": "STRING", "description": "Optional song name, artist, or playlist to play."}}}}},
    {"function": {"name": "pause_music", "description": "Pauses music or media playback.", "parameters": {"type": "OBJECT", "properties": {}}}},
    {"function": {"name": "next_track", "description": "Skips to the next track or song.", "parameters": {"type": "OBJECT", "properties": {}}}},
    {"function": {"name": "previous_track", "description": "Goes back to the previous track or song.", "parameters": {"type": "OBJECT", "properties": {}}}},
    {"function": {"name": "set_volume", "description": "Sets the device volume level.", "parameters": {"type": "OBJECT", "properties": {"level": {"type": "STRING", "description": "Volume level from 0 to 100, or keywords like 'max', 'mute', 'half'."}}, "required": ["level"]}}},
    {"function": {"name": "take_photo", "description": "Takes a photo using the camera.", "parameters": {"type": "OBJECT", "properties": {}}}},
    {"function": {"name": "record_video", "description": "Starts recording a video.", "parameters": {"type": "OBJECT", "properties": {}}}},
    {"function": {"name": "open_gallery", "description": "Opens the photo gallery or photos app.", "parameters": {"type": "OBJECT", "properties": {}}}},
    {"function": {"name": "open_wifi_settings", "description": "Opens the WiFi settings.", "parameters": {"type": "OBJECT", "properties": {}}}},
    {"function": {"name": "toggle_wifi", "description": "Turns WiFi on or off.", "parameters": {"type": "OBJECT", "properties": {"state": {"type": "STRING", "description": "Set to 'on' to enable WiFi, 'off' to disable it."}}, "required": ["state"]}}},
    {"function": {"name": "toggle_bluetooth", "description": "Turns Bluetooth on or off.", "parameters": {"type": "OBJECT", "properties": {"state": {"type": "STRING", "description": "Set to 'on' to enable Bluetooth, 'off' to disable it."}}, "required": ["state"]}}},
    {"function": {"name": "toggle_airplane_mode", "description": "Turns airplane mode on or off.", "parameters": {"type": "OBJECT", "properties": {"state": {"type": "STRING", "description": "Set to 'on' to enable airplane mode, 'off' to disable it."}}, "required": ["state"]}}},
    {"function": {"name": "set_brightness", "description": "Adjusts the screen brightness level.", "parameters": {"type": "OBJECT", "properties": {"level": {"type": "STRING", "description": "Brightness level from 0 to 100, or keywords like 'max', 'min', 'auto'."}}, "required": ["level"]}}},
    {"function": {"name": "toggle_do_not_disturb", "description": "Turns Do Not Disturb mode on or off.", "parameters": {"type": "OBJECT", "properties": {"state": {"type": "STRING", "description": "Set to 'on' to enable DND, 'off' to disable it."}}, "required": ["state"]}}},
    {"function": {"name": "set_ringer_mode", "description": "Sets the phone ringer mode.", "parameters": {"type": "OBJECT", "properties": {"mode": {"type": "STRING", "description": "Mode: 'silent', 'vibrate', or 'normal'."}}, "required": ["mode"]}}},
    {"function": {"name": "show_map", "description": "Shows a location on the map.", "parameters": {"type": "OBJECT", "properties": {"location": {"type": "STRING", "description": "The location to search for. May be the name of a place, a business, or an address."}}, "required": ["location"]}}},
    {"function": {"name": "get_directions", "description": "Gets navigation directions to a destination.", "parameters": {"type": "OBJECT", "properties": {"destination": {"type": "STRING", "description": "The destination address or place name."}, "mode": {"type": "STRING", "description": "Optional travel mode: 'driving', 'walking', 'transit', 'bicycling'."}}, "required": ["destination"]}}},
    {"function": {"name": "share_location", "description": "Shares the current location.", "parameters": {"type": "OBJECT", "properties": {}}}},
    {"function": {"name": "open_app", "description": "Opens or launches an application.", "parameters": {"type": "OBJECT", "properties": {"app_name": {"type": "STRING", "description": "The name of the app to open (e.g., 'Chrome', 'Gmail', 'YouTube')."}}, "required": ["app_name"]}}},
    {"function": {"name": "close_app", "description": "Closes or force stops an application.", "parameters": {"type": "OBJECT", "properties": {"app_name": {"type": "STRING", "description": "The name of the app to close."}}, "required": ["app_name"]}}},
    {"function": {"name": "search_web", "description": "Performs a web search.", "parameters": {"type": "OBJECT", "properties": {"query": {"type": "STRING", "description": "The search query."}}, "required": ["query"]}}},
    {"function": {"name": "open_url", "description": "Opens a URL in the default browser.", "parameters": {"type": "OBJECT", "properties": {"url": {"type": "STRING", "description": "The URL to open."}}, "required": ["url"]}}},
    {"function": {"name": "read_notifications", "description": "Reads recent notifications.", "parameters": {"type": "OBJECT", "properties": {"count": {"type": "INTEGER", "description": "Number of recent notifications to read. Default is 5."}}}}},
    {"function": {"name": "clear_notifications", "description": "Clears all notifications or notifications from a specific app.", "parameters": {"type": "OBJECT", "properties": {"app_name": {"type": "STRING", "description": "Optional app name to clear notifications from. Leave empty to clear all."}}}}},
    {"function": {"name": "reply_to_notification", "description": "Sends a quick reply to a notification.", "parameters": {"type": "OBJECT", "properties": {"target": {"type": "STRING", "description": "The app or contact to reply to."}, "message": {"type": "STRING", "description": "The reply message."}}, "required": ["target", "message"]}}}
]

def generate_example(intent, phrases, possible_args):
    phrase = random.choice(phrases)
    args = random.choice(possible_args)
    
    return {
        "metadata": "final_refinement",
        "tools": TOOLS,
        "messages": [
            {
                "role": "system",
                "content": f"Current date and time: {datetime.datetime.now().isoformat()}"
            },
            {
                "role": "user",
                "content": phrase
            },
            {
                "role": "assistant",
                "tool_calls": [{
                    "function": {
                        "name": intent,
                        "arguments": args
                    }
                }]
            }
        ]
    }

def main():
    examples = []
    print("Generating high-quality training examples (Schema Aligned)...")
    
    for intent, data in INTENT_MAP.items():
        priority = data.get("priority", "medium")
        count = HIGH_PRIORITY_COUNT if priority == "high" else MEDIUM_PRIORITY_COUNT
        
        phrases = data["phrases"]
        possible_args = data["args"]
        
        for _ in range(count):
            examples.append(generate_example(intent, phrases, possible_args))

    random.shuffle(examples)
    
    # Write to file
    with open(OUTPUT_FILE, 'w') as f:
        for ex in examples:
            f.write(json.dumps(ex) + '\n')
            
    print(f"Successfully generated {len(examples)} examples in {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
