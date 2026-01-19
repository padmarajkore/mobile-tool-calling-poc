# Quick Start: Train Your Model

## ✅ Combined Dataset Ready!

**File**: `combined-training-data.jsonl`  
**Size**: 78 MB  
**Examples**: 14,654  
**Functions**: 42

---

## 🚀 3 Simple Steps to Train

### 1️⃣ Open Your Training Notebook

```bash
cd /Users/padamarajkore/Desktop/poc/Mobile-edge-gallery-1/FunctionGemma-Mobile-Actions-Finetune-raj
jupyter notebook
# or upload to Google Colab
```

### 2️⃣ Update These 2 Lines

```python
# Change these in your notebook:
model_name = "google/gemma-2b-it"  # ✅ Use BASE model
training_file = "combined-training-data.jsonl"  # ✅ Use combined dataset
```

### 3️⃣ Run Training

Click "Run All" in your notebook. Training will take 3-6 hours.

---

## 📊 What You Have

| File | Examples | Purpose |
|------|----------|---------|
| `mobile-actions-training-data.jsonl` | 9,654 | Original (7 functions) |
| `expanded-mobile-actions-training-data.jsonl` | 5,000 | New (42 functions) |
| **`combined-training-data.jsonl`** | **14,654** | **Use this for training!** |

---

## ⚠️ Important

- ✅ **DO** use the BASE model: `google/gemma-2b-it`
- ✅ **DO** use the combined dataset: `combined-training-data.jsonl`
- ❌ **DON'T** use your old fine-tuned model
- ❌ **DON'T** use only one dataset

---

## 🎯 After Training

1. Test the model with sample queries
2. Push to HuggingFace
3. Update your Android app
4. Deploy!

**See `FINAL_TRAINING_INSTRUCTIONS.md` for detailed guide.**

---

## 💡 Need Help?

Check these files:
- `FINAL_TRAINING_INSTRUCTIONS.md` - Detailed training guide
- `RETRAINING_INSTRUCTIONS.md` - General retraining info
- `ANDROID_IMPLEMENTATION_GUIDE.md` - Android integration

**You're all set! Happy training!** 🚀
