from openpyxl import load_workbook
from PIL import Image
import pytesseract
import pdfplumber
from pdf2image import convert_from_path


files_to_read = "pindai.pdf"
ext = files_to_read.split(".")[1]

if ext == "xlsx":
    wb = load_workbook(files_to_read)
    ws = wb["stok"]

    print("code".ljust(10)+" | " + "nama".ljust(20)+" | " +"jumlah".ljust(10))
    for code, name, number in ws.iter_rows(min_row=2, values_only=True):
        if code is None and name is None and number is None:
            continue
        print(f"{code:<10} | {name:<20} | {number:<10}")

elif ext == "png":
    image_path = files_to_read

    with Image.open(image_path) as img:
        result = pytesseract.image_to_string(img, lang="ind")

    print(result)

elif ext == "pdf":
    with pdfplumber.open("catatan.pdf") as pdf:
        string_collected = ""
        for page in pdf.pages:
            string_collected += page.extract_text()
        if len(string_collected) >= 10:
            print(string_collected)
        else:
            poppler_bin = r"C:\Users\BBMA182-ADM\Documents\VSCode Projects\poppler-26.09.0\Library\bin"
            pages = convert_from_path(files_to_read, dpi=600, poppler_path=poppler_bin)
            for img in pages:
                result = pytesseract.image_to_string(img, lang="ind")
                print(result)
