import json
import random
import datetime

# Configuration
OUTPUT_FILE = "refinement_training_data.jsonl"
NUM_EXAMPLES_PER_INTENT = 100

# Targeted intents based on failure analysis
# We map colloquial phrases (that caused failures) to the CORRECT function call
TARGET_INTENTS = {
    "set_ringer_mode": {
        "phrases": [
            "mute phone", "silence phone", "turn off ringer", "put on silent", "shush phone",
            "mute calls", "silent mode", "go silent", "quiet mode", "vibrate only", "vibrate mode"
        ],
        "args": [
            {"mode": "silent"}, {"mode": "vibrate"}, {"mode": "normal"}
        ]
    },
    "set_brightness": {
        "phrases": [
            "dim screen", "lower brightness", "make screen darker", "brighten screen", "increase brightness",
            "max brightness", "min brightness", "screen too bright", "screen too dark", "adjust backlight"
        ],
        "args": [
            {"level": 0}, {"level": 50}, {"level": 100}, {"level": 25}, {"level": 75}
        ]
    },
    "set_volume": {
        "phrases": [
            "turn up volume", "turn down volume", "volume up", "volume down", "make it louder",
            "make it quieter", "mute media", "max volume", "min volume", "quiet down"
        ],
        "args": [
            {"level": 0, "stream": "music"}, {"level": 50, "stream": "music"}, 
            {"level": 100, "stream": "music"}, {"level": 10, "stream": "ring"},
            {"level": 0, "stream": "notification"}
        ]
    },
    "make_phone_call": {
        "phrases": [
            "call dad", "ring mom", "dial 555-0199", "phone home", "call emergency",
            "make a call to bob", "voice call alice", "connect me to john"
        ],
        "args": [ # Dynamic arg generation handled in loop
            {"phone_number": "555-1234"}, {"contact_name": "Mom"}, {"contact_name": "Dad"},
            {"contact_name": "John Doe"}, {"phone_number": "911"}
        ]
    },
    "turn_on_flashlight": {
        "phrases": [
             "flashlight on", "torch on", "enable flashlight", "light on", "I can't see",
             "shine light", "activate torch", "turn on the light"
        ],
        "args": [{}]
    },
    "turn_off_flashlight": {
         "phrases": [
             "flashlight off", "torch off", "disable flashlight", "light off", "kill the light",
             "deactivate torch", "stop shining"
        ],
        "args": [{}]
    },
    "set_alarm": {
        "phrases": [
            "wake me up at 7", "alarm for 6am", "set an alarm", "wake up call 8:00",
            "alert me in the morning", "buzz me at noon"
        ],
        "args": [
            {"time": "07:00"}, {"time": "06:00"}, {"time": "08:00"}, {"time": "12:00"}, {"time": "09:30"}
        ]
    }
}

# The full tool definition list is needed for the 'tools' field in training data. 
# We'll load a simplified version or just use the target tools to save token space if valid,
# BUT for fine-tuning it's often better to include the full context or at least a representative set.
# For this refinement, we will assume the model knows the tools, but we must provide the tool definitions
# in the system message or 'tools' field as per the previous format.
# Copying a subset of relevant tool definitions from MobileActionsTools.kt (converted to JSON schema)

TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "set_ringer_mode",
            "description": "Sets the ringer mode of the device (silent, vibrate, normal).",
            "parameters": {
                "type": "object",
                "properties": {
                    "mode": {"type": "string", "enum": ["silent", "vibrate", "normal"], "description": "The target ringer mode."}
                },
                "required": ["mode"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "set_brightness",
            "description": "Sets the screen brightness level (0-100).",
            "parameters": {
                "type": "object",
                "properties": {
                    "level": {"type": "integer", "description": "Brightness level from 0 to 100."}
                },
                "required": ["level"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "set_volume",
            "description": "Sets the volume level for a specific stream.",
            "parameters": {
                "type": "object",
                "properties": {
                    "level": {"type": "integer", "description": "Volume level (0-100)."},
                    "stream": {"type": "string", "enum": ["music", "ring", "notification", "alarm", "system"], "description": "The audio stream to adjust."}
                },
                "required": ["level", "stream"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "make_phone_call",
            "description": "Initiates a phone call to a number or contact.",
            "parameters": {
                "type": "object",
                "properties": {
                    "phone_number": {"type": "string", "description": "The phone number to call."},
                    "contact_name": {"type": "string", "description": "The name of the contact to call."}
                },
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "turn_on_flashlight",
            "description": "Turns on the device flashlight/torch.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "turn_off_flashlight",
            "description": "Turns off the device flashlight/torch.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "set_alarm",
            "description": "Sets an alarm for a specific time.",
            "parameters": {
                "type": "object",
                "properties": {
                    "time": {"type": "string", "description": "Time in HH:MM 24-hour format."},
                    "label": {"type": "string", "description": "Optional label for the alarm."}
                },
                "required": ["time"]
            }
        }
    }
]

def generate_example(intent, phrases, possible_args):
    phrase = random.choice(phrases)
    args = random.choice(possible_args)
    
    # Customize args based on phrase context if needed (super simple logic here)
    if intent == "set_ringer_mode":
        if "silent" in phrase or "shush" in phrase or "mute" in phrase:
            args = {"mode": "silent"}
        elif "vibrate" in phrase:
            args = {"mode": "vibrate"}
        else:
             args = {"mode": "normal"} # Fallback/Noise

    if intent == "make_phone_call":
        if "mom" in phrase.lower(): args = {"contact_name": "Mom"}
        elif "dad" in phrase.lower(): args = {"contact_name": "Dad"}
        elif "emergency" in phrase.lower() or "911" in phrase: args = {"phone_number": "911"}
        elif "dial" in phrase: 
            # extract number heuristic or just use random
            args = {"phone_number": "555-0199"}
        else:
            args = random.choice(possible_args)

    if intent == "set_alarm":
        # Extract time heuristic could go here, but random selection from valid list is fine for bulk
        pass

    return {
        "metadata": "refinement_train",
        "tools": TOOL_DEFINITIONS, # We provide the relevant tools to reinforce their definitions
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
    print(f"Generating {NUM_EXAMPLES_PER_INTENT} examples for each of {len(TARGET_INTENTS)} intents...")
    
    examples = []
    for intent, data in TARGET_INTENTS.items():
        phrases = data["phrases"]
        possible_args = data["args"]
        
        for _ in range(NUM_EXAMPLES_PER_INTENT):
            example = generate_example(intent, phrases, possible_args)
            examples.append(example)

    random.shuffle(examples)
    
    with open(OUTPUT_FILE, 'w') as f:
        for ex in examples:
            f.write(json.dumps(ex) + '\n')
            
    print(f"Successfully generated {len(examples)} refinement examples in {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
