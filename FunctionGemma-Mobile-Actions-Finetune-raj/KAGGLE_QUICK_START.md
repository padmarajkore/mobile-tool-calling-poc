# 🚀 Kaggle P100 Training - Quick Reference

## ⚡ 3-Step Setup

### 1️⃣ Upload Dataset
- Go to Kaggle → Datasets → New Dataset
- Upload: `combined-training-data.jsonl`
- Name: "mobile-actions-training-data"

### 2️⃣ Create Notebook
- Kaggle → New Notebook
- Settings → GPU P100 ✅
- Add Data → Your dataset

### 3️⃣ Upload & Run
- Upload: `kaggle_p100_training_notebook.ipynb`
- Update dataset path in Step 3
- Run All Cells

---

## 📊 Key Numbers

| Metric | Value |
|--------|-------|
| **Training Time** | 4-6 hours |
| **GPU Memory Used** | 12-14 GB / 16 GB |
| **Dataset Size** | 14,654 examples |
| **Model Size** | ~2 GB (quantized) |
| **Batch Size** | 1 (effective: 8) |
| **Epochs** | 3 |

---

## ✅ Memory Optimizations

- 4-bit Quantization (QLoRA) ✅
- Gradient Checkpointing ✅
- FP16 Mixed Precision ✅
- 8-bit Optimizer ✅
- Small Batch + Gradient Accumulation ✅

**Result**: Safe for 16GB GPU, no OOM!

---

## 📝 Important Paths

Update in notebook Step 3:

```python
# Change this line:
TRAINING_FILE = "/kaggle/input/mobile-actions-training-data/combined-training-data.jsonl"
#                              ^^^^^^^^^^^^^^^^^^^^^^^^
#                              Your dataset name here
```

---

## ⏱️ Training Progress

```
Epoch 1: Loss 2.5 → 1.5 ✅
Epoch 2: Loss 1.5 → 1.0 ✅
Epoch 3: Loss 1.0 → 0.8 ✅
```

If loss doesn't decrease → Check dataset path!

---

## 🎯 After Training

1. **Download**: `mobile-actions-gemma-finetuned.zip`
2. **Or Push to HF**: Uncomment Step 13
3. **Update Android**: Change model path
4. **Test**: All 42 functions

---

## 🆘 Quick Fixes

**OOM Error?**
```python
BATCH_SIZE = 1  # Keep
GRADIENT_ACCUMULATION_STEPS = 16  # Increase
MAX_SEQ_LENGTH = 256  # Reduce
```

**Too Slow?**
- Check GPU is P100 (not CPU)
- Normal: 3-4 sec/step

**Loss Not Decreasing?**
- Check dataset path
- Try higher learning rate: `5e-4`

---

## 📁 Files You Need

1. ✅ `combined-training-data.jsonl` (78 MB)
2. ✅ `kaggle_p100_training_notebook.ipynb`
3. ✅ `KAGGLE_TRAINING_GUIDE.md` (detailed guide)

---

**Ready to train? Upload to Kaggle and run!** 🎉
