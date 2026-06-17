from rapidfuzz import process

ocr_words = [
    "pxint",
    "hilo"
]

python_keywords = [
    "print",
    "range",
    "input",
    "while",
    "for",
    "if",
    "else",
    "elif",
    "return",
    "int",
    "float",
    "str",
    "hello",
    "world",
    "def",
    "class",
    "import"
]

print("\nAUTO CORRECTION")
print("---------------")

corrected_words = []

for word in ocr_words:

    best_match = process.extractOne(
        word,
        python_keywords
    )

    corrected_word = best_match[0]

    corrected_words.append(
        corrected_word
    )

    print(
        f"{word} -> {corrected_word} (score={best_match[1]})"
    )

print("\nFinal Corrected Text:")
print(" ".join(corrected_words))