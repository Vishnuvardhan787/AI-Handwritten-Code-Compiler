import cv2


img = cv2.imread("images/hello.jpeg")

# Convert to grayscale
gray = cv2.cvtColor(
    img,
    cv2.COLOR_BGR2GRAY
)

# Noise removal
gray = cv2.GaussianBlur(
    gray,
    (3, 3),
    0
)

# Adaptive threshold
processed = cv2.adaptiveThreshold(
    gray,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    11,
    2
)

cv2.imwrite(
    "images/processed_advanced.jpg",
    processed
)

print("Saved processed image!")