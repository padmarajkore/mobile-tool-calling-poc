"""
Fix for Kaggle Training Notebook - Dataset Loading Issue

Replace Step 4 and Step 7 in your notebook with this code.
This properly handles the complex JSONL structure.
"""

# ============================================================
# STEP 4: Load Dataset (FIXED VERSION)
# ============================================================

import json
from datasets import Dataset

# Load the JSONL file manually to avoid schema issues
print("Loading dataset...")

training_examples = []
with open(TRAINING_FILE, 'r') as f:
    for line in f:
        example = json.loads(line)
        training_examples.append(example)

print(f"✅ Loaded {len(training_examples)} raw examples")

# ============================================================
# STEP 7: Prepare Dataset for Training (FIXED VERSION)
# ============================================================

def format_example_for_training(example):
    """Convert complex JSONL format to simple training text"""
    messages = example['messages']
    
    # Build training text from messages
    text_parts = []
    
    for msg in messages:
        role = msg['role']
        
        if role == 'developer':
            # System message
            content = msg.get('content', '')
            text_parts.append(f"<|system|>\n{content}\n")
            
        elif role == 'user':
            # User query
            content = msg.get('content', '')
            text_parts.append(f"
