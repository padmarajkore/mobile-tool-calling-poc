# Kaggle P100 Training Guide

## 📋 Pre-Training Checklist

### 1. Upload Dataset to Kaggle

1. Go to [Kaggle Datasets](https://www.kaggle.com/datasets)
2. Click "New Dataset"
3. Upload `combined-training-data.jsonl` (78 MB)
4. Name it: "mobile-actions-training-data"
5. Make it public or private
6. Note the dataset path: `/kaggle/input/mobile-actions-training-data/combined-training-data.jsonl`

### 2. Create New Kaggle Notebook

1. Go to [Kaggle Notebooks](https://www.kaggle.com/code)
2. Click "New Notebook"
3. Select "Notebook" (not Script)
4. **Important**: Enable GPU
   - Settings → Accelerator → **GPU P100**
5. Add your dataset:
   - Add Data → Your Datasets → Select "mobile-actions-training-data"

### 3. Setup Hugging Face Token

1. Go to your [Hugging Face Settings](https://huggingface.co/settings/tokens).
2. Create a "Write" token if you want to push your model, or "Read" if only downloading.
3. In your Kaggle notebook, find **Step 0**.
4. Paste your token into `HF_TOKEN = "..."` or use Kaggle Secrets (recommended).
5. Ensure you have accepted the Gemma usage agreement on the [Google Gemma page](https://huggingface.co/google/gemma-2b-it).

### 4. Upload the Training Notebook

1. In Kaggle notebook, click File → Upload Notebook
2. Upload `kaggle_p100_training_notebook.ipynb`
3. Or copy-paste cells manually

---

## ⚙️ Memory Optimizations Applied

This notebook is specifically optimized for **Kaggle P100 GPU (16GB VRAM)**:

| Optimization | Benefit | Memory Saved |
|--------------|---------|--------------|
| **4-bit Quantization (QLoRA)** | Reduces model size by 75% | ~6 GB |
| **Gradient Checkpointing** | Trades compute for memory | ~3 GB |
| **Batch Size = 1** | Minimal memory per batch | ~2 GB |
| **Gradient Accumulation (8 steps)** | Effective batch size without memory cost | 0 GB |
| **FP16 Mixed Precision** | Faster training, less memory | ~1 GB |
| **8-bit Optimizer** | Reduces optimizer memory | ~1 GB |
| **Max Sequence Length = 512** | Shorter sequences | ~1 GB |

**Total Memory Usage**: ~12-14 GB (safe for 16GB GPU)

---

## 🚀 Training Configuration

```python
# Key Parameters (Already set in notebook)
MODEL_NAME = "google/gemma-2b-it"  # Base model
BATCH_SIZE = 1  # Small to prevent OOM
GRADIENT_ACCUMULATION_STEPS = 8  # Effective batch = 8
NUM_EPOCHS = 3
MAX_SEQ_LENGTH = 512  # Reduced from 1024
LEARNING_RATE = 2e-4

# LoRA Config
LORA_R = 16
LORA_ALPHA = 32
LORA_DROPOUT = 0.05
```

---

## ⏱️ Expected Training Time

| Metric | Value |
|--------|-------|
| **Total Examples** | 14,654 |
| **Training Examples** | ~13,189 (90%) |
| **Validation Examples** | ~1,465 (10%) |
| **Steps per Epoch** | ~1,649 |
| **Total Steps** | ~4,947 (3 epochs) |
| **Time per Step** | ~3-4 seconds |
| **Total Time** | **4-6 hours** |

---

## 📊 What to Expect During Training

### Normal Training Progress

```
Epoch 1/3
Step 100: loss=2.456, lr=0.0002
Step 200: loss=2.123, lr=0.0002
Step 500: loss=1.789, lr=0.0002
...
Epoch 1 complete: avg_loss=1.654

Epoch 2/3
Step 1749: loss=1.234, lr=0.0002
...
Epoch 2 complete: avg_loss=1.123

Epoch 3/3
...
Epoch 3 complete: avg_loss=0.987

✅ Training completed!
```

### Loss Should Decrease

- **Epoch 1**: Loss ~2.5 → ~1.5
- **Epoch 2**: Loss ~1.5 → ~1.0
- **Epoch 3**: Loss ~1.0 → ~0.8

If loss doesn't decrease, check:
- Dataset loaded correctly
- Learning rate not too low/high
- Model training (not frozen)

---

## 🔧 Troubleshooting

### Issue: Out of Memory (OOM)

**Solution 1**: Reduce batch size further
```python
BATCH_SIZE = 1  # Already minimal
GRADIENT_ACCUMULATION_STEPS = 16  # Increase this instead
```

**Solution 2**: Reduce sequence length
```python
MAX_SEQ_LENGTH = 256  # From 512
```

**Solution 3**: Clear cache between epochs
```python
# Add after each epoch
torch.cuda.empty_cache()
gc.collect()
```

### Issue: Training Too Slow

**Expected**: 3-4 seconds per step is normal for P100

If slower:
- Check GPU is actually being used: `nvidia-smi`
- Ensure GPU P100 is selected (not CPU)
- Reduce logging frequency

### Issue: Loss Not Decreasing

**Check**:
1. Dataset path is correct
2. Learning rate not too low (try 5e-4)
3. Model is not frozen
4. Data is properly formatted

---

## 📥 After Training

### 1. Download the Model

The notebook creates a zip file: `mobile-actions-gemma-finetuned.zip`

Download it from Kaggle:
- Click "Output" tab
- Download the zip file

### 2. Push to HuggingFace (Recommended)

Uncomment Step 13 in the notebook:

```python
from huggingface_hub import login

# Login with your token
login()

# Push model
HF_REPO_NAME = "your-username/mobile-actions-gemma-v2"
model.push_to_hub(HF_REPO_NAME)
tokenizer.push_to_hub(HF_REPO_NAME)
```

### 3. Update Android App

In your Android app, change the model path:

```kotlin
// Old
val modelPath = "your-username/finetuned-function-gemma"

// New
val modelPath = "your-username/mobile-actions-gemma-v2"
```

---

## ✅ Final Checklist

Before starting training:

- [ ] Dataset uploaded to Kaggle
- [ ] Notebook uploaded to Kaggle
- [ ] GPU P100 enabled in settings
- [ ] Dataset added to notebook
- [ ] Dataset path updated in notebook (Step 3)
- [ ] All cells run successfully (test first few)

During training:

- [ ] Monitor loss (should decrease)
- [ ] Check GPU usage (should be ~90-100%)
- [ ] Watch for OOM errors
- [ ] Save checkpoints every 500 steps

After training:

- [ ] Test model with sample queries
- [ ] Download or push to HuggingFace
- [ ] Update Android app
- [ ] Test all 42 functions

---

## 💡 Pro Tips

1. **Run a test first**: Train for 1 epoch on 1000 examples to verify everything works
2. **Monitor GPU**: Use `!nvidia-smi` in a cell to check GPU usage
3. **Save checkpoints**: Model saves every 500 steps automatically
4. **Use validation**: 10% of data is used for validation
5. **Keep Kaggle active**: Don't close browser during training

---

## 🎯 Success Criteria

Your training is successful if:

✅ Loss decreases from ~2.5 to ~0.8-1.0

✅ No OOM errors

✅ Validation loss follows training loss

✅ Model generates correct function calls in tests

✅ All 42 functions work in Android app

---

**You're ready to train!** 🚀

Just upload the notebook to Kaggle, enable P100 GPU, and run all cells!
