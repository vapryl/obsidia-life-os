# -*- coding: utf-8 -*-
"""Generate lembar-catat-emosi.csv + .xlsx (editable di Google Sheets) dari 'Final Daftar Copy' (K1-K17)."""
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

# (kode, flow_short, label copy)
DATA = [
    ("K1", "F1", "Foto Bukti Pengiriman (Wajib) / Unggah foto surat jalan. / Unggah"),
    ("K2", "F1", "Panduan foto: tulisan jelas · terklip/buram · terpotong/gelap · pastikan sesuai panduan"),
    ("K3", "F1", "Gagal unggah foto / Foto terdeteksi tidak sesuai ketentuan, silakan unggah ulang"),
    ("K4", "F2", "Sedang offline, DO tetap bisa dijalankan"),
    ("K5", "F2", "Tidak tersedia di mode offline"),
    ("K6", "F2", "Gagal memperbarui data / Coba Lagi / Nanti Saja"),
    ("K7", "F3", "AMBIL POIN DI SINI →"),
    ("K8", "F3", "Ambil 5 Poin Hari Ini"),
    ("K9", "F4", "Pakai Hadiah"),
    ("K10", "F4", "Pakai"),
    ("K11", "F4", "Tukar Poin"),
    ("K12", "F4", "Pilihan Kado"),
    ("K13", "F4", "4.195"),
    ("K14", "F4", "-45.253"),
    ("K15", "F4", "Geser ke kiri"),
    ("K16", "F4", "Tukarkan"),
    ("K17", "F4", "Langsung Pakai Hadiah"),
]

FLOW_FULL = {
    "F1": "F1 Unggah Foto Surat Jalan",
    "F2": "F2 Mode Offline",
    "F3": "F3 Ambil Poin Harian",
    "F4": "F4 Tukar & Pakai Hadiah",
}

EMOSI = ["Tergesa-gesa", "Cemas/Khawatir", "Bingung", "Skeptis", "Senang", "Netral"]
INTENSITAS = ["1 ringan", "2 sedang", "3 berat"]

# ---------------- CSV ----------------
with open("lembar-catat-emosi.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["Kode", "Flow", "Copy yang diuji", "Emosi", "Intensitas", "Ekspresi/bahasa tubuh", "Verbatim singkat"])
    for kode, flow, label in DATA:
        w.writerow([kode, FLOW_FULL[flow], label, "", "", "", ""])
print("saved lembar-catat-emosi.csv")

# ---------------- XLSX ----------------
HEADER_FILL = PatternFill("solid", fgColor="1E3A5F")
HEADER_FONT = Font(bold=True, color="FFFFFF")
THIN = Side(style="thin", color="C0C0C0")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(vertical="top", wrap_text=True)

wb = Workbook()
ws = wb.active
ws.title = "LEMBAR"

ws["A1"] = "LEMBAR CATAT EMOSI — Logkar Driver"
ws["A1"].font = Font(bold=True, size=12)

# identitas block
ws["A3"] = "Nama Supir:"; ws["B3"] = ""
ws["A4"] = "No. Polisi:";  ws["B4"] = ""
ws["C4"] = "Jenis Truk:";  ws["D4"] = ""
ws["A5"] = "Pengalaman (thn):"; ws["B5"] = ""
ws["C5"] = "Tanggal:";   ws["D5"] = ""

# header table di row 7
headers = ["Kode", "Flow", "Copy yang diuji", "Emosi", "Intensitas", "Ekspresi/bahasa tubuh", "Verbatim singkat"]
for c, h in enumerate(headers, start=1):
    cell = ws.cell(row=7, column=c, value=h)
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.alignment = Alignment(vertical="center", horizontal="center", wrap_text=True)
    cell.border = BORDER

# data rows 8..24
for i, (kode, flow, label) in enumerate(DATA, start=8):
    ws.cell(row=i, column=1, value=kode)
    ws.cell(row=i, column=2, value=FLOW_FULL[flow])
    ws.cell(row=i, column=3, value=label)

# dropdowns: Emosi col D, Intensitas col E
dv_emo = DataValidation(type="list", formula1='"' + ",".join(EMOSI) + '"', allow_blank=True)
dv_emo.prompt = "Pilih emosi dominan"
dv_emo.showDropDown = False
ws.add_data_validation(dv_emo)
dv_emo.add("D8:D100")

dv_int = DataValidation(type="list", formula1='"' + ",".join(INTENSITAS) + '"', allow_blank=True)
dv_int.prompt = "Pilih intensitas"
dv_int.showDropDown = False
ws.add_data_validation(dv_int)
dv_int.add("E8:E100")

# formatting data area
widths = [7, 26, 55, 16, 12, 28, 30]
for c, wd in enumerate(widths, start=1):
    ws.column_dimensions[get_column_letter(c)].width = wd
for r in range(8, 101):
    for c in range(1, 8):
        cell = ws.cell(row=r, column=c)
        cell.alignment = WRAP
        cell.border = BORDER

ws.freeze_panes = "A8"

# ---------------- REKAP ----------------
rk = wb.create_sheet("REKAP")
rk["A1"] = "Rekap otomatis emosi per flow (dari sheet LEMBAR)"
rk["A1"].font = Font(bold=True, size=12)
rk["A3"] = "Flow"
for i, e in enumerate(EMOSI):
    rk.cell(row=3, column=2 + i, value=e)
for r, flow in enumerate(["F1", "F2", "F3", "F4"], start=4):
    rk.cell(row=r, column=1, value=FLOW_FULL[flow])
    for i, e in enumerate(EMOSI):
        rk.cell(row=r, column=2 + i,
                value=f'=COUNTIFS(LEMBAR!$B$8:$B$1000,$A{r},LEMBAR!$D$8:$D$1000,{chr(66+i)}$3)')
for row in [3]:
    for c in range(1, 2 + len(EMOSI)):
        cell = rk.cell(row=row, column=c)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.border = BORDER
for c in range(1, 2 + len(EMOSI)):
    rk.column_dimensions[get_column_letter(c)].width = 18

wb.save("lembar-catat-emosi.xlsx")
print("saved lembar-catat-emosi.xlsx")
