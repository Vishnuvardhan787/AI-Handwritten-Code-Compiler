import cv2
import easyocr
from PIL import Image

reader = easyocr.Reader(['en'])

image_path = "images/hello.jpeg"

# -----------------------
# OCR Helper
# -----------------------

def run_ocr(img_path):

    result = reader.readtext(img_path)

    text = ""

    for item in result:
        text += item[1] + " "

    return text.strip()

# -----------------------
# Original
# -----------------------

print("\n===================")
print("ORIGINAL")
print("===================")

print(run_ocr(image_path))

# -----------------------
# Grayscale
# -----------------------

img = cv2.imread(image_path)

gray = cv2.cvtColor(
    img,
    cv2.COLOR_BGR2GRAY
)

gray_path = "images/test_gray.jpg"

cv2.imwrite(
    gray_path,
    gray
)

print("\n===================")
print("GRAYSCALE")
print("===================")

print(run_ocr(gray_path))

# -----------------------
# Threshold
# -----------------------

_, thresh = cv2.threshold(
    gray,
    150,
    255,
    cv2.THRESH_BINARY
)

thresh_path = "images/test_thresh.jpg"

cv2.imwrite(
    thresh_path,
    thresh
)

print("\n===================")
print("THRESHOLD")
print("===================")

print(run_ocr(thresh_path))

# -----------------------
# Upscaled 3x
# -----------------------

upscaled = cv2.resize(
    img,
    None,
    fx=3,
    fy=3,
    interpolation=cv2.INTER_CUBIC
)

upscaled_path = "images/test_upscaled.jpg"

cv2.imwrite(
    upscaled_path,
    upscaled
)

print("\n===================")
print("UPSCALED 3X")
print("===================")

print(run_ocr(upscaled_path))