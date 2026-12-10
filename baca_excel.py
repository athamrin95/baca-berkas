from openpyxl import load_workbook

wb = load_workbook("stok.xlsx")
ws = wb["stok"]

print("code".ljust(10)+" | " + "nama".ljust(20)+" | " +"jumlah".ljust(10))
for code, name, number in ws.iter_rows(min_row=2, values_only=True):
    if code is None and name is None and number is None:
        continue
    print(f"{code:<10} | {name:<20} | {number:<10}")