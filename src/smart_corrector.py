import re

ocr_text = "Pxint (Hilo"

text = ocr_text.lower()

# Common OCR mistakes
corrections = {
    "pxint": "print",
    "xint": "print",
    "pr1nt": "print",
    "hilo": "hello"
}

for wrong, right in corrections.items():
    text = text.replace(wrong, right)

# If print is followed by a word,
# convert it into print("word")

match = re.search(r'print\s*\(?\s*(\w+)', text)

if match:

    word = match.group(1)

    text = f'print("{word}")'

print("OCR Output:")
print(ocr_text)

print("\nCorrected Code:")
print(text)