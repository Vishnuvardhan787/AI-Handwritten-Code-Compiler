from PIL import Image
from transformers import TrOCRProcessor, VisionEncoderDecoderModel

print("Loading TrOCR model...")

processor = TrOCRProcessor.from_pretrained(
    "microsoft/trocr-base-handwritten"
)

model = VisionEncoderDecoderModel.from_pretrained(
    "microsoft/trocr-base-handwritten"
)

print("Model loaded!")

image = Image.open("images/hello.jpeg").convert("RGB")

pixel_values = processor(
    image,
    return_tensors="pt"
).pixel_values

generated_ids = model.generate(pixel_values)

generated_text = processor.batch_decode(
    generated_ids,
    skip_special_tokens=True
)[0]

print("\nExtracted Text:")
print(generated_text)