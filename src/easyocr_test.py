import easyocr

print("Loading EasyOCR...")

reader = easyocr.Reader(['en'])

result = reader.readtext("images/hello.jpeg")

print("\nExtracted Text:")
print("----------------")

for item in result:
    print(item[1])