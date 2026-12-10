from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.title = "stok"

rows = [
    ["kode", "nama", "jumlah"],
    ["LP-01", "Laptop 14 inci", 2],
    ["PR-01", "Proyektor", 1],
]
for row in rows:
    ws.append(row)

wb.save("stok.xlsx")
print("Saved stok.xlsx successfully.")