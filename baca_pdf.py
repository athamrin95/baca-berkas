import pdfplumber

with pdfplumber.open("catatan.pdf") as pdf:
    for page in pdf.pages:
        print(page.extract_text() or "")