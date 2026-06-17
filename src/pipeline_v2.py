import easyocr
import re


# -----------------------
# OCR
# -----------------------

reader = easyocr.Reader(['en'])

result = reader.readtext("images/hello.jpeg")

ocr_text = ""

for item in result:
    ocr_text += item[1] + " "

ocr_text = ocr_text.strip()

print("\nOCR Output:")
print(ocr_text)


# -----------------------
# Smart Correction
# -----------------------

def correct_code(text):

    text = text.lower()

    corrections = {
        "pxint": "print",
        "xint": "print",
        "pr1nt": "print",
        "hilo": "hello",
        "rangc": "range"
    }

    for wrong, right in corrections.items():
        text = text.replace(
            wrong,
            right
        )

    match = re.search(
        r'print\s*\(?\s*(\w+)',
        text
    )

    if match:

        word = match.group(1)

        text = f'print("{word}")'

    return text


corrected_code = correct_code(
    ocr_text
)

print("\nCorrected Code:")
print(corrected_code)


# -----------------------
# Syntax Validation
# -----------------------

def validate_python(code):

    try:

        compile(
            code,
            "<string>",
            "exec"
        )

        return True

    except Exception:

        return False


is_valid = validate_python(
    corrected_code
)

print("\nSyntax Valid:")

print(is_valid)