# FunctionGemma 270M - Mobile Actions Fine-tuning

Fine-tuning Google's FunctionGemma 270M model for mobile device actions using the Hugging Face TRL library.

## 🎯 Project Overview

This project demonstrates how to fine-tune [FunctionGemma 270M](https://huggingface.co/google/functiongemma-270m-it) to perform function calling for mobile device actions such as:

- 📱 Turn flashlight on/off
- 👤 Create contacts
- 📧 Send emails
- 🗺️ Show locations on map
- 📡 Open WiFi settings
- 📅 Create calendar events

## 📁 Repository Contents

```
FunctionGemma-Mobile-Actions-Finetune/
├── FunctionGemma_Finetune_Mobile_Actions.ipynb  # Main training notebook
├── mobile-actions-training-data.jsonl           # Complete training dataset (9,654 examples)
├── README.md                                     # This file
├── requirements.txt                              # Python dependencies
└── .gitignore                                    # Git ignore rules
```

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- NVIDIA GPU with CUDA support (recommended: 16GB+ VRAM)
- Hugging Face account with access to FunctionGemma

### Installation

1. Clone this repository:
```bash
git clone https://github.com/YOUR_USERNAME/FunctionGemma-Mobile-Actions-Finetune.git
cd FunctionGemma-Mobile-Actions-Finetune
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up Hugging Face authentication:
```bash
huggingface-cli login
```

### Training

Open and run the Jupyter notebook:
```bash
jupyter notebook FunctionGemma_Finetune_Mobile_Actions.ipynb
```

The notebook will:
1. Load the FunctionGemma 270M base model
2. Process the training dataset
3. Fine-tune the model (takes ~60 minutes on A100 GPU)
4. Save the fine-tuned model
5. Evaluate performance

## 📊 Dataset

The training dataset (`mobile-actions-training-data.jsonl`) contains:

- **Total Examples:** 9,654
- **Training Split:** ~8,000 examples
- **Evaluation Split:** ~1,600 examples
- **Format:** JSON Lines (one JSON object per line)
- **Source:** [Hugging Face - google/mobile-actions](https://huggingface.co/datasets/google/mobile-actions)

### Dataset Structure

Each example contains:
```json
{
  "metadata": "train" or "eval",
  "tools": [/* Available functions */],
  "messages": [
    {"role": "developer", "content": "System prompt..."},
    {"role": "user", "content": "User request"},
    {"role": "model", "content": "Function call response"}
  ]
}
```

## 🎓 Training Details

- **Base Model:** google/functiongemma-270m-it
- **Training Framework:** Hugging Face TRL (SFTTrainer)
- **Training Time:** ~60 minutes on A100 GPU
- **Precision:** FP16 mixed precision training
- **Batch Size:** 4 per device
- **Gradient Accumulation:** 8 steps
- **Learning Rate:** 1e-5 with cosine scheduler
- **Epochs:** 2

## 📈 Performance

The fine-tuned model demonstrates significant improvement in function calling accuracy for mobile actions compared to the base model.

**Before Fine-tuning:**
- Base model often fails to call appropriate functions
- Generic responses without proper function invocation

**After Fine-tuning:**
- Accurate function calling with correct parameters
- Proper handling of date/time formats
- Appropriate function selection based on user intent

## 🔄 Model Conversion (Optional)

To deploy the model on mobile devices, you can convert it to LiteRT format. See the notebook for conversion instructions.

**Note:** Conversion requires a Linux environment (use Google Colab or WSL on Windows).

## 💻 System Requirements

### Minimum (Training)
- GPU: NVIDIA GPU with 16GB VRAM
- RAM: 32GB
- Storage: 10GB free space
- CUDA: 12.1 or higher

### Recommended
- GPU: NVIDIA A100 (40GB VRAM)
- RAM: 64GB
- Storage: 20GB free space

## 📝 Usage Example

After fine-tuning, test the model:

```python
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

# Load your fine-tuned model
model = AutoModelForCausalLM.from_pretrained("./output/mobile-actions-functiongemma")
tokenizer = AutoTokenizer.from_pretrained("./output/mobile-actions-functiongemma")

# Create pipeline
pipe = pipeline("text-generation", model=model, tokenizer=tokenizer)

# Test with a prompt
messages = [
    {"role": "developer", "content": "Current date and time: 2024-11-15T14:00:00"},
    {"role": "user", "content": "Turn on the flashlight"}
]

# Generate response
output = pipe(messages, max_new_tokens=100)
print(output)
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest improvements
- Add new function types
- Improve documentation

## 📄 License

This project is based on Google's FunctionGemma model. Please refer to the [FunctionGemma license](https://huggingface.co/google/functiongemma-270m-it) for usage terms.

## 🙏 Acknowledgments

- Google for the FunctionGemma model and Mobile Actions dataset
- Hugging Face for the Transformers and TRL libraries
- The open-source AI community

## 📚 Resources

- [FunctionGemma Documentation](https://ai.google.dev/gemma/docs/function-calling)
- [Mobile Actions Dataset](https://huggingface.co/datasets/google/mobile-actions)
- [Hugging Face TRL Library](https://huggingface.co/docs/trl)
- [FunctionGemma Model Card](https://huggingface.co/google/functiongemma-270m-it)

## 📧 Contact

For questions or issues, please open an issue on GitHub.

---

**Built with ❤️ using Google's FunctionGemma and Hugging Face**


