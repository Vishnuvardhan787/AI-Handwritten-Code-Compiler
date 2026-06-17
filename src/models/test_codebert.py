from transformers import AutoTokenizer

print("Loading CodeBERT...")

tokenizer = AutoTokenizer.from_pretrained(
    "microsoft/codebert-base"
)

print("CodeBERT Loaded Successfully!")