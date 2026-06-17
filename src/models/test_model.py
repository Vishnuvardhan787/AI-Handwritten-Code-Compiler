from transformers import AutoTokenizer

print("Loading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(
    "Salesforce/codet5-small"
)

print("Tokenizer Loaded Successfully!")