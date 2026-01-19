# Fixed Notebook Cells for Dataset Loading Issue

## Problem
The dataset loading fails with `DatasetGenerationError` because the JSONL file has a complex nested structure.

## Solution
Replace **Step 4** and **Step 7** in your Kaggle notebook with the code below.

---

## STEP 4: Load Dataset (FIXED)

Replace the existing Step 4 cell with this:

```python
# Step 4: Load Dataset (FIXED VERSION)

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
print(f"\nFirst example structure:")
print(f"- metadata: {training_examples[0].get('metadata')}")
print(f"- messages: {len(training_examples[0].get('messages', []))} messages")
print(f"- tools: {len(training_examples[0].get('tools', []))} tools")
```

---

## STEP 7: Prepare Dataset for Training (FIXED)

Replace the existing Step 7 cell with this:

```python
# Step 7: Prepare Dataset for Training (FIXED VERSION)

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
            text_parts.append(f"<|system|>\n{content}")
            
        elif role == 'user':
            # User query
            content = msg.get('content', '')
            text_parts.append(f"
