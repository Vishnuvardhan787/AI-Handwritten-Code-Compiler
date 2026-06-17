from transformers import TrOCRProcessor
from transformers import VisionEncoderDecoderModel
from PIL import Image

print("Loading TrOCR...")

processor = TrOCRProcessor.from_pretrained(
    "microsoft/trocr-base-handwritten"
)

model = VisionEncoderDecoderModel.from_pretrained(
    "microsoft/trocr-base-handwritten"
)

print("Model Loaded!")

image = Image.open(
    "images/hello.jpeg"
).convert("RGB")

pixel_values = processor(
    image,
    return_tensors="pt"
).pixel_values

generated_ids = model.generate(
    pixel_values,
    max_new_tokens=50
)

generated_text = processor.batch_decode(
    generated_ids,
    skip_special_tokens=True
)[0]

print("\nTrOCR Output:")
print(generated_text)