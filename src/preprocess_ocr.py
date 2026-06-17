import cv2
import easyocr

# Load image
img = cv2.imread("images/hello.jpeg")

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Increase contrast
gray = cv2.equalizeHist(gray)

# Binary threshold
_, thresh = cv2.threshold(
    gray,
    150,
    255,
    cv2.THRESH_BINARY
)

# Save processed image
cv2.imwrite("images/processed.jpg", thresh)

# OCR
reader = easyocr.Reader(['en'])

result = reader.readtext("images/processed.jpg")

print("\nExtracted Text:")
print("----------------")

for item in result:
    print(item[1])