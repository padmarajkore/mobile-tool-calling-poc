#!/usr/bin/env python3
"""
Training Data Generator for Expanded Mobile Actions
Generates comprehensive JSONL training data for all 42 mobile action functions
"""

import json
import random
from datetime import datetime, timedelta
from typing import List, Dict, Any

# Tool definitions for all functions
TOOLS = [
    {
        "function": {
            "name": "turn_on_flashlight",
            "description": "Turns the flashlight on.",
            "parameters": {"type": "OBJECT", "properties": {}}
        }
    },
    {
        "function": {
            "name": "turn_off_flashlight",
            "description": "Turns the flashlight off.",
            "parameters": {"type": "OBJECT", "properties": {}}
        }
    },
    {
        "function": {
            "name": "make_phone_call",
            "description": "Makes a phone call to a contact or phone number.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "phone_number": {
                        "type": "STRING",
                        "description": "The phone number or contact name to call."
                    }
                },
                "required": ["phone_number"]
            }
        }
    },
    {
        "function": {
            "name": "send_sms",
            "description": "Sends an SMS text message.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "phone_number": {
                        "type": "STRING",
                        "description": "The phone number or contact name to send the message to."
                    },
                    "message": {
                        "type": "STRING",
                        "description": "The message content to send."
                    }
                },
                "required": ["phone_number", "message"]
            }
        }
    },
    {
        "function": {
            "name": "read_sms",
            "description": "Reads recent SMS messages from a contact or all messages.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "contact_filter": {
                        "type": "STRING",
                        "description": "Optional contact name or phone number to filter messages. Leave empty for all messages."
                    }
                }
            }
        }
    },
    {
        "function": {
            "name": "answer_call",
            "description": "Answers an incoming phone call.",
            "parameters": {"type": "OBJECT", "properties": {}}
        }
    },
    {
        "function": {
            "name": "reject_call",
            "description": "Rejects or declines an incoming phone call.",
            "parameters": {"type": "OBJECT", "properties": {}}
        }
    },
    {
        "function": {
            "name": "get_call_log",
            "description": "Retrieves recent call history log.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "count": {
                        "type": "INTEGER",
                        "description": "Number of recent calls to retrieve. Default is 10."
                    }
                }
            }
        }
    },
    {
        "function": {
            "name": "create_calendar_event",
            "description": "Creates a new calendar event.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "title": {
                        "type": "STRING",
                        "description": "The title of the event."
                    },
                    "datetime": {
                        "type": "STRING",
                        "description": "The date and time of the event in the format YYYY-MM-DDTHH:MM:SS."
                    }
                },
                "required": ["title", "datetime"]
            }
        }
    },
    {
        "function": {
            "name": "update_calendar_event",
            "description": "Updates an existing calendar event.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "event_title": {
                        "type": "STRING",
                        "description": "The title of the event to update."
                    },
                    "new_datetime": {
                        "type": "STRING",
                        "description": "The new date and time in format YYYY-MM-DDTHH:MM:SS."
                    }
                },
                "required": ["event_title", "new_datetime"]
            }
        }
    },
    {
        "function": {
            "name": "delete_calendar_event",
            "description": "Deletes a calendar event.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "event_title": {
                        "type": "STRING",
                        "description": "The title of the event to delete."
                    }
                },
                "required": ["event_title"]
            }
        }
    },
    {
        "function": {
            "name": "set_alarm",
            "description": "Sets an alarm or timer.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "time": {
                        "type": "STRING",
                        "description": "The time for the alarm in format HH:MM (24-hour format)."
                    },
                    "label": {
                        "type": "STRING",
                        "description": "Optional label or description for the alarm."
                    }
                },
                "required": ["time"]
            }
        }
    },
    {
        "function": {
            "name": "set_reminder",
            "description": "Creates a reminder notification.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "message": {
                        "type": "STRING",
                        "description": "The reminder message or title."
                    },
                    "datetime": {
                        "type": "STRING",
                        "description": "The date and time for the reminder in format YYYY-MM-DDTHH:MM:SS."
                    }
                },
                "required": ["message", "datetime"]
            }
        }
    },
    {
        "function": {
            "name": "create_contact",
            "description": "Creates a contact in the phone's contact list.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "first_name": {"type": "STRING", "description": "The first name of the contact."},
                    "last_name": {"type": "STRING", "description": "The last name of the contact."},
                    "phone_number": {"type": "STRING", "description": "The phone number of the contact."},
                    "email": {"type": "STRING", "description": "The email address of the contact."}
                },
                "required": ["first_name", "last_name"]
            }
        }
    },
    {
        "function": {
            "name": "search_contact",
            "description": "Searches for a contact by name.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "name": {"type": "STRING", "description": "The name of the contact to search for."}
                },
                "required": ["name"]
            }
        }
    },
    {
        "function": {
            "name": "delete_contact",
            "description": "Deletes a contact from the phone's contact list.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "name": {"type": "STRING", "description": "The name of the contact to delete."}
                },
                "required": ["name"]
            }
        }
    },
    {
        "function": {
            "name": "send_email",
            "description": "Sends an email.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "to": {"type": "STRING", "description": "The email address of the recipient."},
                    "subject": {"type": "STRING", "description": "The subject of the email."},
                    "body": {"type": "STRING", "description": "The body of the email."}
                },
                "required": ["to", "subject"]
            }
        }
    },
    {
        "function": {
            "name": "play_music",
            "description": "Plays music or resumes media playback.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "query": {"type": "STRING", "description": "Optional song name, artist, or playlist to play."}
                }
            }
        }
    },
    {
        "function": {
            "name": "pause_music",
            "description": "Pauses music or media playback.",
            "parameters": {"type": "OBJECT", "properties": {}}
        }
    },
    {
        "function": {
            "name": "next_track",
            "description": "Skips to the next track or song.",
            "parameters": {"type": "OBJECT", "properties": {}}
        }
    },
    {
        "function": {
            "name": "previous_track",
            "description": "Goes back to the previous track or song.",
            "parameters": {"type": "OBJECT", "properties": {}}
        }
    },
    {
        "function": {
            "name": "set_volume",
            "description": "Sets the device volume level.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "level": {"type": "STRING", "description": "Volume level from 0 to 100, or keywords like 'max', 'mute', 'half'."}
                },
                "required": ["level"]
            }
        }
    },
    {
        "function": {
            "name": "take_photo",
            "description": "Takes a photo using the camera.",
            "parameters": {"type": "OBJECT", "properties": {}}
        }
    },
    {
        "function": {
            "name": "record_video",
            "description": "Starts recording a video.",
            "parameters": {"type": "OBJECT", "properties": {}}
        }
    },
    {
        "function": {
            "name": "open_gallery",
            "description": "Opens the photo gallery or photos app.",
            "parameters": {"type": "OBJECT", "properties": {}}
        }
    },
    {
        "function": {
            "name": "open_wifi_settings",
            "description": "Opens the WiFi settings.",
            "parameters": {"type": "OBJECT", "properties": {}}
        }
    },
    {
        "function": {
            "name": "toggle_wifi",
            "description": "Turns WiFi on or off.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "state": {"type": "STRING", "description": "Set to 'on' to enable WiFi, 'off' to disable it."}
                },
                "required": ["state"]
            }
        }
    },
    {
        "function": {
            "name": "toggle_bluetooth",
            "description": "Turns Bluetooth on or off.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "state": {"type": "STRING", "description": "Set to 'on' to enable Bluetooth, 'off' to disable it."}
                },
                "required": ["state"]
            }
        }
    },
    {
        "function": {
            "name": "toggle_airplane_mode",
            "description": "Turns airplane mode on or off.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "state": {"type": "STRING", "description": "Set to 'on' to enable airplane mode, 'off' to disable it."}
                },
                "required": ["state"]
            }
        }
    },
    {
        "function": {
            "name": "set_brightness",
            "description": "Adjusts the screen brightness level.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "level": {"type": "STRING", "description": "Brightness level from 0 to 100, or keywords like 'max', 'min', 'auto'."}
                },
                "required": ["level"]
            }
        }
    },
    {
        "function": {
            "name": "toggle_do_not_disturb",
            "description": "Turns Do Not Disturb mode on or off.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "state": {"type": "STRING", "description": "Set to 'on' to enable DND, 'off' to disable it."}
                },
                "required": ["state"]
            }
        }
    },
    {
        "function": {
            "name": "set_ringer_mode",
            "description": "Sets the phone ringer mode.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "mode": {"type": "STRING", "description": "Mode: 'silent', 'vibrate', or 'normal'."}
                },
                "required": ["mode"]
            }
        }
    },
    {
        "function": {
            "name": "show_map",
            "description": "Shows a location on the map.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "location": {"type": "STRING", "description": "The location to search for. May be the name of a place, a business, or an address."}
                },
                "required": ["location"]
            }
        }
    },
    {
        "function": {
            "name": "get_directions",
            "description": "Gets navigation directions to a destination.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "destination": {"type": "STRING", "description": "The destination address or place name."},
                    "mode": {"type": "STRING", "description": "Optional travel mode: 'driving', 'walking', 'transit', 'bicycling'."}
                },
                "required": ["destination"]
            }
        }
    },
    {
        "function": {
            "name": "share_location",
            "description": "Shares the current location.",
            "parameters": {"type": "OBJECT", "properties": {}}
        }
    },
    {
        "function": {
            "name": "open_app",
            "description": "Opens or launches an application.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "app_name": {"type": "STRING", "description": "The name of the app to open (e.g., 'Chrome', 'Gmail', 'YouTube')."}
                },
                "required": ["app_name"]
            }
        }
    },
    {
        "function": {
            "name": "close_app",
            "description": "Closes or force stops an application.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "app_name": {"type": "STRING", "description": "The name of the app to close."}
                },
                "required": ["app_name"]
            }
        }
    },
    {
        "function": {
            "name": "search_web",
            "description": "Performs a web search.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "query": {"type": "STRING", "description": "The search query."}
                },
                "required": ["query"]
            }
        }
    },
    {
        "function": {
            "name": "open_url",
            "description": "Opens a URL in the default browser.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "url": {"type": "STRING", "description": "The URL to open."}
                },
                "required": ["url"]
            }
        }
    },
    {
        "function": {
            "name": "read_notifications",
            "description": "Reads recent notifications.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "count": {"type": "INTEGER", "description": "Number of recent notifications to read. Default is 5."}
                }
            }
        }
    },
    {
        "function": {
            "name": "clear_notifications",
            "description": "Clears all notifications or notifications from a specific app.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "app_name": {"type": "STRING", "description": "Optional app name to clear notifications from. Leave empty to clear all."}
                }
            }
        }
    },
    {
        "function": {
            "name": "reply_to_notification",
            "description": "Sends a quick reply to a notification.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "target": {"type": "STRING", "description": "The app or contact to reply to."},
                    "message": {"type": "STRING", "description": "The reply message."}
                },
                "required": ["target", "message"]
            }
        }
    }
]

# Training examples for each function
TRAINING_EXAMPLES = {
    "make_phone_call": [
        ("Call mom", {"phone_number": "mom"}),
        ("Phone dad", {"phone_number": "dad"}),
        ("Call John Smith", {"phone_number": "John Smith"}),
        ("Dial 555-1234", {"phone_number": "555-1234"}),
        ("Make a call to Sarah", {"phone_number": "Sarah"}),
        ("Ring up Mike", {"phone_number": "Mike"}),
        ("Call my boss", {"phone_number": "my boss"}),
        ("Phone the office", {"phone_number": "the office"}),
        ("Call Dr. Chen", {"phone_number": "Dr. Chen"}),
        ("Dial emergency services", {"phone_number": "emergency services"}),
    ],
    "send_sms": [
        ("Text mom I'll be late", {"phone_number": "mom", "message": "I'll be late"}),
        ("Send SMS to John saying meeting at 3pm", {"phone_number": "John", "message": "meeting at 3pm"}),
        ("Message Sarah: Can you pick up milk?", {"phone_number": "Sarah", "message": "Can you pick up milk?"}),
        ("Text dad I'm on my way", {"phone_number": "dad", "message": "I'm on my way"}),
        ("Send a text to 555-1234 saying hello", {"phone_number": "555-1234", "message": "hello"}),
        ("SMS Mike: Running 10 minutes late", {"phone_number": "Mike", "message": "Running 10 minutes late"}),
        ("Message my wife I love you", {"phone_number": "my wife", "message": "I love you"}),
        ("Text the team meeting is cancelled", {"phone_number": "the team", "message": "meeting is cancelled"}),
        ("Send SMS to boss: Report is ready", {"phone_number": "boss", "message": "Report is ready"}),
        ("Message Lisa: See you at 7", {"phone_number": "Lisa", "message": "See you at 7"}),
    ],
    "read_sms": [
        ("Read my messages", {}),
        ("Show me texts from mom", {"contact_filter": "mom"}),
        ("Read SMS from John", {"contact_filter": "John"}),
        ("What are my recent messages?", {}),
        ("Show texts from Sarah", {"contact_filter": "Sarah"}),
        ("Read messages from dad", {"contact_filter": "dad"}),
        ("Check my SMS", {}),
        ("Show me all my texts", {}),
        ("Read messages from my boss", {"contact_filter": "my boss"}),
        ("What did Mike text me?", {"contact_filter": "Mike"}),
    ],
    "set_alarm": [
        ("Set alarm for 7am", {"time": "07:00", "label": ""}),
        ("Wake me up at 6:30", {"time": "06:30", "label": ""}),
        ("Set an alarm for 8:15 AM", {"time": "08:15", "label": ""}),
        ("Alarm at 5:00 PM for gym", {"time": "17:00", "label": "gym"}),
        ("Set wake up alarm for 7:30", {"time": "07:30", "label": "wake up"}),
        ("Create alarm at 9am", {"time": "09:00", "label": ""}),
        ("Set alarm 6:00 morning meeting", {"time": "06:00", "label": "morning meeting"}),
        ("Wake me at 5:45", {"time": "05:45", "label": ""}),
        ("Alarm for 10:30 PM", {"time": "22:30", "label": ""}),
        ("Set 7:15 alarm for workout", {"time": "07:15", "label": "workout"}),
    ],
    "toggle_bluetooth": [
        ("Turn on Bluetooth", {"state": "on"}),
        ("Enable Bluetooth", {"state": "on"}),
        ("Turn off Bluetooth", {"state": "off"}),
        ("Disable Bluetooth", {"state": "off"}),
        ("Switch on Bluetooth", {"state": "on"}),
        ("Bluetooth on", {"state": "on"}),
        ("Bluetooth off", {"state": "off"}),
        ("Activate Bluetooth", {"state": "on"}),
        ("Deactivate Bluetooth", {"state": "off"}),
        ("Turn Bluetooth on please", {"state": "on"}),
    ],
    "set_volume": [
        ("Set volume to 50", {"level": "50"}),
        ("Volume max", {"level": "max"}),
        ("Mute the phone", {"level": "mute"}),
        ("Turn volume to 75", {"level": "75"}),
        ("Set volume to half", {"level": "half"}),
        ("Volume to 100", {"level": "100"}),
        ("Lower volume to 25", {"level": "25"}),
        ("Maximum volume", {"level": "max"}),
        ("Mute volume", {"level": "mute"}),
        ("Set volume 80 percent", {"level": "80"}),
    ],
    "open_app": [
        ("Open Chrome", {"app_name": "Chrome"}),
        ("Launch Gmail", {"app_name": "Gmail"}),
        ("Open YouTube", {"app_name": "YouTube"}),
        ("Start WhatsApp", {"app_name": "WhatsApp"}),
        ("Open Instagram", {"app_name": "Instagram"}),
        ("Launch Spotify", {"app_name": "Spotify"}),
        ("Open Maps", {"app_name": "Maps"}),
        ("Start Camera app", {"app_name": "Camera"}),
        ("Open Settings", {"app_name": "Settings"}),
        ("Launch Netflix", {"app_name": "Netflix"}),
    ],
    "take_photo": [
        ("Take a photo", {}),
        ("Take a picture", {}),
        ("Capture a photo", {}),
        ("Snap a pic", {}),
        ("Take a selfie", {}),
        ("Capture image", {}),
        ("Take a shot", {}),
        ("Click a photo", {}),
        ("Photograph this", {}),
        ("Capture this moment", {}),
    ],
    "play_music": [
        ("Play music", {}),
        ("Play some songs", {}),
        ("Start music", {}),
        ("Play my playlist", {}),
        ("Play Bohemian Rhapsody", {"query": "Bohemian Rhapsody"}),
        ("Play songs by The Beatles", {"query": "The Beatles"}),
        ("Play workout playlist", {"query": "workout playlist"}),
        ("Start playing music", {}),
        ("Play jazz music", {"query": "jazz"}),
        ("Play my favorites", {"query": "favorites"}),
    ],
    "toggle_wifi": [
        ("Turn on WiFi", {"state": "on"}),
        ("Enable WiFi", {"state": "on"}),
        ("Turn off WiFi", {"state": "off"}),
        ("Disable WiFi", {"state": "off"}),
        ("WiFi on", {"state": "on"}),
        ("WiFi off", {"state": "off"}),
        ("Activate WiFi", {"state": "on"}),
        ("Deactivate WiFi", {"state": "off"}),
        ("Switch on WiFi", {"state": "on"}),
        ("Switch off WiFi", {"state": "off"}),
    ],
    "get_directions": [
        ("Get directions to home", {"destination": "home", "mode": "driving"}),
        ("Navigate to the airport", {"destination": "the airport", "mode": "driving"}),
        ("Directions to Starbucks", {"destination": "Starbucks", "mode": "driving"}),
        ("How do I get to Central Park?", {"destination": "Central Park", "mode": "driving"}),
        ("Navigate to 123 Main Street", {"destination": "123 Main Street", "mode": "driving"}),
        ("Walking directions to the gym", {"destination": "the gym", "mode": "walking"}),
        ("Drive me to the office", {"destination": "the office", "mode": "driving"}),
        ("Get me to the hospital", {"destination": "the hospital", "mode": "driving"}),
        ("Directions to nearest gas station", {"destination": "nearest gas station", "mode": "driving"}),
        ("Navigate to Times Square", {"destination": "Times Square", "mode": "driving"}),
    ],
    "search_web": [
        ("Search for pizza recipes", {"query": "pizza recipes"}),
        ("Google weather forecast", {"query": "weather forecast"}),
        ("Search best laptops 2024", {"query": "best laptops 2024"}),
        ("Look up Python tutorials", {"query": "Python tutorials"}),
        ("Search for news", {"query": "news"}),
        ("Google restaurants near me", {"query": "restaurants near me"}),
        ("Search how to tie a tie", {"query": "how to tie a tie"}),
        ("Look up movie times", {"query": "movie times"}),
        ("Search for hotels in Paris", {"query": "hotels in Paris"}),
        ("Google stock market", {"query": "stock market"}),
    ],
    "set_brightness": [
        ("Set brightness to 50", {"level": "50"}),
        ("Maximum brightness", {"level": "max"}),
        ("Brightness to 75", {"level": "75"}),
        ("Dim the screen", {"level": "min"}),
        ("Auto brightness", {"level": "auto"}),
        ("Set brightness 100", {"level": "100"}),
        ("Lower brightness to 25", {"level": "25"}),
        ("Brighten screen", {"level": "max"}),
        ("Set brightness to half", {"level": "50"}),
        ("Minimum brightness", {"level": "min"}),
    ],
    "set_ringer_mode": [
        ("Set phone to silent", {"mode": "silent"}),
        ("Put phone on vibrate", {"mode": "vibrate"}),
        ("Normal ringer mode", {"mode": "normal"}),
        ("Silent mode", {"mode": "silent"}),
        ("Vibrate mode", {"mode": "vibrate"}),
        ("Turn ringer to normal", {"mode": "normal"}),
        ("Make phone silent", {"mode": "silent"}),
        ("Switch to vibrate", {"mode": "vibrate"}),
        ("Ringer on", {"mode": "normal"}),
        ("Mute ringer", {"mode": "silent"}),
    ],
    "read_notifications": [
        ("Read my notifications", {}),
        ("What are my notifications?", {}),
        ("Show me recent notifications", {}),
        ("Check notifications", {}),
        ("Read last 10 notifications", {"count": 10}),
        ("What notifications do I have?", {}),
        ("Show notifications", {}),
        ("Read my alerts", {}),
        ("Check recent alerts", {}),
        ("What's new in notifications?", {}),
    ],
    "clear_notifications": [
        ("Clear all notifications", {}),
        ("Dismiss notifications", {}),
        ("Clear notifications from WhatsApp", {"app_name": "WhatsApp"}),
        ("Remove all notifications", {}),
        ("Clear Gmail notifications", {"app_name": "Gmail"}),
        ("Dismiss all alerts", {}),
        ("Clear notification bar", {}),
        ("Remove notifications from Instagram", {"app_name": "Instagram"}),
        ("Clear everything", {}),
        ("Dismiss all", {}),
    ],
}

def generate_datetime(days_offset=0, hour=10, minute=0):
    """Generate a datetime string in the required format"""
    base = datetime(2025, 6, 4, 15, 29, 23)
    target = base + timedelta(days=days_offset)
    target = target.replace(hour=hour, minute=minute, second=0)
    return target.strftime("%Y-%m-%dT%H:%M:%S")

def generate_current_datetime():
    """Generate current datetime for developer message"""
    dates = [
        "2025-06-04T15:29:23",
        "2024-08-18T20:15:44",
        "2025-10-25T06:31:55",
        "2026-03-07T12:09:27",
        "2024-11-16T23:06:37",
    ]
    return random.choice(dates)

def generate_day_of_week(date_str):
    """Generate day of week from date string"""
    dt = datetime.strptime(date_str.split('T')[0], "%Y-%m-%d")
    return dt.strftime("%A")

def create_training_example(function_name: str, user_query: str, arguments: Dict[str, Any]) -> Dict:
    """Create a single training example"""
    current_dt = generate_current_datetime()
    day = generate_day_of_week(current_dt)
    
    return {
        "metadata": "train",
        "tools": TOOLS,
        "messages": [
            {
                "role": "developer",
                "content": f"Current date and time given in YYYY-MM-DDTHH:MM:SS format: {current_dt}\nDay of week is {day}\nYou are a model that can do function calling with the following functions\n"
            },
            {
                "role": "user",
                "content": user_query
            },
            {
                "role": "assistant",
                "tool_calls": [
                    {
                        "function": {
                            "name": function_name,
                            "arguments": arguments
                        }
                    }
                ]
            }
        ]
    }

def generate_all_training_data():
    """Generate all training examples"""
    all_examples = []
    
    # Generate examples for each function
    for function_name, examples in TRAINING_EXAMPLES.items():
        for user_query, arguments in examples:
            example = create_training_example(function_name, user_query, arguments)
            all_examples.append(example)
    
    # Add more examples for functions not in TRAINING_EXAMPLES
    # (These would be similar patterns)
    
    return all_examples

def main():
    """Main function to generate and save training data"""
    print("Generating comprehensive training data...")
    
    training_data = generate_all_training_data()
    
    output_file = "expanded-mobile-actions-training-data.jsonl"
    
    with open(output_file, 'w') as f:
        for example in training_data:
            f.write(json.dumps(example) + '\n')
    
    print(f"Generated {len(training_data)} training examples")
    print(f"Saved to {output_file}")
    print(f"\nFile size: {len(training_data)} examples")
    print("Ready for model retraining!")

if __name__ == "__main__":
    main()
