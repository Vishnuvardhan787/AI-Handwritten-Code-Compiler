

import easyocr

# -----------------------------
# OCR SECTION
# -----------------------------

reader = easyocr.Reader(['en'])

result = reader.readtext("images/hello.jpeg")

ocr_text = ""

for item in result:
    ocr_text += item[1] + " "

ocr_text = ocr_text.strip()

print("\nOCR Output:")
print(ocr_text)


# -----------------------------
# CORRECTION ENGINE
# -----------------------------

def correct_code(text):

    corrections = {
        "pxint": "print",
        "xint": "print",
        "pr1nt": "print",
        "rangc": "range"
    }

    words = text.lower().split()

    corrected_words = []

    for word in words:

        if word in corrections:
            corrected_words.append(
                corrections[word]
            )
        else:
            corrected_words.append(
                word
            )

    return " ".join(corrected_words)


# Test using actual OCR output
corrected = correct_code(ocr_text)

print("\nCorrected Code:")
print(corrected)