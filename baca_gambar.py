from PIL import Image
import pytesseract

image_path = "catatan.png"

with Image.open(image_path) as img:
    result = pytesseract.image_to_string(img, lang="ind")

print(result)