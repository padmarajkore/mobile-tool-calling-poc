import json
import random
# from tqdm import tqdm


INPUT_FILE = "expanded-mobile-actions-training-data.jsonl"
OUTPUT_FILE = "optimized-training-data.jsonl"

# Target: Reduce from 14,600 to ~3,000 examples
TARGET_PER_FUNCTION = 110  # ~29-42 functions * 110 = ~3200 examples total

def get_function_name(example):
    """Extract function name from an example"""
    for msg in example.get("messages", []):
        if msg.get("role") == "assistant":
            tool_calls = msg.get("tool_calls", [])
            if tool_calls:
                return tool_calls[0]["function"]["name"]
    return "unknown"

def filter_dataset():
    print(f"Loading {INPUT_FILE}...")
    
    # Group examples by function
    examples_by_function = {}
    
    with open(INPUT_FILE, 'r') as f:
        print("Reading file...")
        for line in f:
            try:
                example = json.loads(line)
                func_name = get_function_name(example)
                
                if func_name not in examples_by_function:
                    examples_by_function[func_name] = []
                
                examples_by_function[func_name].append(example)
            except:
                continue
    
    print(f"\nFound {len(examples_by_function)} unique functions.")
    
    # Select balanced subset
    selected_examples = []
    
    print("\nSelecting balanced subset...")
    for func_name, examples in examples_by_function.items():
        # Shuffle to get random variety
        random.shuffle(examples)
        
        # Take up to N examples
        selected = examples[:TARGET_PER_FUNCTION]
        selected_examples.extend(selected)
        
        print(f"- {func_name}: {len(examples)} -> {len(selected)}")
    
    # Final shuffle
    random.shuffle(selected_examples)
    
    # Save optimized dataset
    print(f"\nSaving {len(selected_examples)} examples to {OUTPUT_FILE}...")
    with open(OUTPUT_FILE, 'w') as f:
        for ex in selected_examples:
            f.write(json.dumps(ex) + '\n')
            
    print(f"✅ Optimization complete! Dataset reduced by {len(selected_examples)/14654*100:.1f}%")
    print(f"Estimated training time: ~1.5 hours")

if __name__ == "__main__":
    filter_dataset()
