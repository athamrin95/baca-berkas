from pdf2image import convert_from_path
import pytesseract

pdf_path = "pindai.pdf"
poppler_bin = r"C:\Users\BBMA182-ADM\Documents\VSCode Projects\poppler-26.09.0\Library\bin"

pages = convert_from_path(pdf_path, dpi=600, poppler_path=poppler_bin)
for img in pages:
    result = pytesseract.image_to_string(img, lang="ind")
    print(result)