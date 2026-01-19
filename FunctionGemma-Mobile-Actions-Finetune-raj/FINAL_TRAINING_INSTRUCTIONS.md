# Combined Training Dataset - Final Instructions

## ✅ Dataset Created Successfully!

**File**: `combined-training-data.jsonl`

### 📊 Dataset Statistics

| Metric | Value |
|--------|-------|
| **Total Examples** | 14,654 |
| **File Size** | 78 MB |
| **Functions Covered** | 42 |
| **Original Dataset** | 9,654 examples |
| **Expanded Dataset** | 5,000 examples |

---

## 🎯 What to Do Next

### Step 1: Use This File for Training

In your training notebook, update the configuration:

```python
# Training Configuration
model_name = "google/gemma-2b-it"  # ✅ BASE MODEL (not your fine-tuned one)
training_file = "combined-training-data.jsonl"  # ✅ COMBINED DATASET

# Training Parameters (Recommended)
epochs = 3  # Can go up to 5 for better results
batch_size = 4  # Adjust based on your GPU memory
learning_rate = 2e-5
```

### Step 2: Run Your Training Notebook

```bash
# Navigate to your notebook directory
cd /Users/padamarajkore/Desktop/poc/Mobile-edge-gallery-1/FunctionGemma-Mobile-Actions-Finetune-raj

# Open your Jupyter notebook or Colab
jupyter notebook
# or
# Upload to Google Colab
```

### Step 3: Update Training Code

Make sure your notebook uses:

```python
from datasets import load_dataset

# Load the combined dataset
dataset = load_dataset('json', data_files='combined-training-data.jsonl', split='train')

# Load BASE model (not fine-tuned)
from transformers import AutoModelForCausalLM, AutoTokenizer

model = AutoModelForCausalLM.from_pretrained("google/gemma-2b-it")
tokenizer = AutoTokenizer.from_pretrained("google/gemma-2b-it")

# Continue with your existing training code...
```

---

## 📋 Training Checklist

- [x] Combined dataset created (`combined-training-data.jsonl`)
- [ ] Update notebook to use BASE model (`google/gemma-2b-it`)
- [ ] Update notebook to use combined dataset
- [ ] Set epochs to 3-5
- [ ] Run training (will take 3-6 hours depending on GPU)
- [ ] Evaluate model performance
- [ ] Push to HuggingFace (replace old model)
- [ ] Update Android app with new model

---

## ⚙️ Expected Training Time

| GPU Type | Approximate Time |
|----------|-----------------|
| **T4 (Colab Free)** | 6-8 hours |
| **V100** | 3-4 hours |
| **A100** | 1-2 hours |
| **Local CPU** | Not recommended (too slow) |

---

## 🎯 Training Tips

### 1. Monitor Loss
Watch the training loss - it should decrease steadily:
- Epoch 1: Loss ~2.5-3.0
- Epoch 2: Loss ~1.5-2.0
- Epoch 3: Loss ~1.0-1.5

### 2. Save Checkpoints
Save model every epoch in case training crashes:
```python
save_steps = len(dataset) // batch_size  # Save every epoch
```

### 3. Validation
Keep 10% of data for validation:
```python
dataset = dataset.train_test_split(test_size=0.1)
train_dataset = dataset['train']
eval_dataset = dataset['test']
```

---

## 🚨 Common Issues & Solutions

### Issue: Out of Memory
**Solution**: Reduce batch size to 2 or 1
```python
batch_size = 2  # or 1
gradient_accumulation_steps = 4  # Compensate for smaller batch
```

### Issue: Training Too Slow
**Solution**: Use Google Colab Pro or reduce dataset size
```python
# Use first 10,000 examples for faster testing
dataset = dataset.select(range(10000))
```

### Issue: Model Not Learning
**Solution**: Increase learning rate or epochs
```python
learning_rate = 5e-5  # Higher learning rate
epochs = 5  # More epochs
```

---

## ✅ After Training

### 1. Test the Model
```python
# Test with sample queries
test_queries = [
    "Call mom",
    "Turn on Bluetooth",
    "Set alarm for 7am",
    "Take a photo",
    "Open Chrome"
]

for query in test_queries:
    result = model.generate(query)
    print(f"Query: {query}")
    print(f"Result: {result}\n")
```

### 2. Push to HuggingFace
```python
# Login to HuggingFace
from huggingface_hub import login
login()

# Push model
model.push_to_hub("your-username/mobile-actions-gemma-v2")
tokenizer.push_to_hub("your-username/mobile-actions-gemma-v2")
```

### 3. Update Android App
Replace the model path in your Android app:
```kotlin
// Old
val modelPath = "your-username/finetuned-function-gemma"

// New
val modelPath = "your-username/mobile-actions-gemma-v2"
```

---

## 📊 Expected Results

After training with this combined dataset, your model should:

- ✅ Recognize all 42 functions
- ✅ Handle diverse phrasings naturally
- ✅ Extract parameters accurately
- ✅ Work reliably in production
- ✅ Perform 10x better than before

---

## 🎉 You're Ready!

Your combined dataset is ready for training. Just:
1. Open your training notebook
2. Update to use BASE model + combined dataset
3. Run training
4. Deploy the new model

**Good luck with training!** 🚀
