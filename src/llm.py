from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    pipeline
)
import torch

# ==========================================================
# Qwen Model (Generator)
# ==========================================================

QWEN_MODEL = "Qwen/Qwen2.5-1.5B-Instruct"

print("Loading Qwen model...")

tokenizer = AutoTokenizer.from_pretrained(QWEN_MODEL)

model = AutoModelForCausalLM.from_pretrained(
    QWEN_MODEL,
    torch_dtype=torch.float32,
    device_map="cpu"
)

model.eval()

print("Qwen model loaded successfully!")

# ==========================================================
# Zero-Shot Classifier (Triage)
# ==========================================================

print("Loading Zero-Shot Classifier...")

classifier = pipeline(
    "zero-shot-classification",
    model="MoritzLaurer/ModernBERT-base-zeroshot-v2.0",
    device=-1
)

print("Classifier loaded successfully!")