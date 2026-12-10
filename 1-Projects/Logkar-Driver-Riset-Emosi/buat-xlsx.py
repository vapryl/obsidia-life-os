"""Generate SATU form riset Logkar Driver (.xlsx) yang menggabungkan SEMUA sumber:
1. Guide riset PO (Google Doc)  -> pendekatan action-based & empathy + pemetaan 4 emosi.
2. PDF "Format Koleksi Respon Lapangan — UX Writing (Voice & Tone)" -> 16 item copy (K1-K16),
   pilihan kata/kalimat/istilah, 4 flow (foto surat jalan, offline, cek-in, tukar hadiah).
3. Brand Voice & Tone Logkar -> kolom "Tone yang Dibutuhkan" (8 tone).
4. Brand Personality Logkar -> persona emosional (Mental State + Emotional Trigger).

STRUKTUR SATU FORM (per item K1-K16, BUKAN A/B — hanya copy existing yang diuji):
Sheet FORM        = 1 form utama: identitas + item + pemahaman + emosi + aksi + tone + persona.
Sheet DAFTAR COPY = referensi 16 item (copy existing + konteks + definisi buat peneliti).
Sheet REKAP       = auto summary (Paham?, Emosi, Tone, Kata Bingung — per Bagian).
Sheet PETUNJUK    = cara pakai + rubrik + peta tone.
Sheet CONTOH      = contoh isian lengkap (panduan).

Run: uv run --with openpyxl buat-xlsx.py
"""
from openpyxl import Workbook
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# ---------- data ----------
HEADERS = [
    "Tanggal", "Nama/Sapaan", "No Polisi", "Jenis Truk", "Pengalaman",
    "Rute", "Bagian", "Kode Item", "Copy / Istilah yang Diuji", "Paham?",
    "Kata Bingung", "Pengganti Alami", "Emosi Dominan", "Emosi Kedua",
    "Intensitas", "Bahasa Tubuh", "Verbatim", "Aksi Disebut",
    "Solusi Diminta", "Tone yang Dibutuhkan", "Emotional Trigger",
    "Mental State Dominan", "Catatan",
]

JENIS_TRUK = ["Tronton", "CDD", "Fuso", "Wingbox", "Engkel", "Trailer", "Lainnya"]
PENGALAMAN = ["<1 tahun", "1-3 tahun", "3-5 tahun", ">5 tahun"]
RUTE = ["Long-haul", "Short-haul"]
BAGIAN = ["Pilihan Kata", "Pilihan Kalimat", "Pemahaman Istilah"]
KODE_ITEM = [f"K{i}" for i in range(1, 17)]
PAHAM = ["Ya", "Sebagian", "Tidak"]
EMOSI = ["Tergesa-gesa", "Khawatir/Cemas", "Bingung", "Senang", "Skeptis", "Netral"]
EMOSI2 = ["-"] + EMOSI
INTENSITAS = ["1 ringan", "2 sedang", "3 berat"]
BAHASA = ["Diam lama", "Nada meninggi/buru", "Melongo/garuk kepala", "Ketawa/antusias", "Lainnya"]
AKSI = ["Pencet tombol benar", "Pencet tombol salah", "Telepon kantor/tanya teman", "Diam/batal", "Lainnya"]
# 8 tone dari dokumen Brand Voice & Tone Logkar.
TONE = ["Concise", "Clear", "Detailed", "Informative", "Accurate",
        "Warmth", "Formal", "Empathetic", "Gabungan (catat di Catatan)"]

# column index (1-based) -> dropdown list
DROPDOWNS = {
    4: JENIS_TRUK,
    5: PENGALAMAN,
    6: RUTE,
    7: BAGIAN,
    8: KODE_ITEM,
    10: PAHAM,
    13: EMOSI,
    14: EMOSI2,
    15: INTENSITAS,
    16: BAHASA,
    18: AKSI,
    20: TONE,
}

# ---------- daftar copy (reference) ----------
# columns: Kode, Bagian, Skenario, Flow Terkait, Konteks, Copy/Istilah (existing), Keterangan (peneliti)
DAFTAR_HEADERS = ["Kode", "Bagian", "Skenario", "Flow Terkait", "Konteks",
                  "Copy / Istilah yang Diuji (existing)", "Keterangan / Definisi (untuk peneliti)"]
DAFTAR = [
    ["K1", "Pilihan Kata", "S2", "F1 - Unggah Foto Surat Jalan", "Tombol mulai unggah foto Surat Jalan (bukti pengiriman)", "Unggah Foto", "⚠️ konfirmasi existing copy"],
    ["K2", "Pilihan Kata", "S4", "F4 - Tukar Hadiah", "Tombol menukarkan Logkar Poin dengan hadiah (tab Tukar Hadiah)", "Tukar hadiah ini", ""],
    ["K3", "Pilihan Kata", "S4", "F3 - Cek-In Harian", "Tombol Cek-In Harian untuk mendapatkan Logkar Poin", "Cek-In & dapatkan (nominal) Logkar Poin", ""],
    ["K4", "Pilihan Kata", "S2", "— (status pengiriman)", "Status saat supir mulai menurunkan barang di lokasi tujuan", "Unloading", "⚠️ konfirmasi existing copy (Bongkar / Unloading / Turunkan Barang)"],
    ["K5", "Pilihan Kalimat", "S1", "F2 - Mode Offline", "Floating label saat HP masuk mode offline", "Mode offline aktif, pengiriman DO tetap dapat dijalankan.", ""],
    ["K6", "Pilihan Kalimat", "S1", "F2 - Mode Offline", "Floating label saat sinyal kembali normal", "Koneksi internet terhubung kembali.", ""],
    ["K7", "Pilihan Kalimat", "S2", "F1 - Unggah Foto Surat Jalan", "Notifikasi saat penyimpanan HP penuh & foto POD gagal diunggah", "Memori penyimpanan perangkat kamu tidak mencukupi, gagal unggah foto.", ""],
    ["K8", "Pilihan Kalimat", "S1", "F2 - Mode Offline", "Status di header saat data pengiriman dikirim ke server (sync)", "Mengirim data / Perbarui data…", ""],
    ["K9", "Pilihan Kalimat", "S4", "F4 - Tukar Hadiah", "Modal konfirmasi sebelum supir menukar poin dengan hadiah", "Penukaran poin tidak dapat dibatalkan.", ""],
    ["K10", "Pilihan Kalimat", "S4", "F3 - Cek-In Harian", "Pesan sukses setelah Cek-In Harian & dapat Logkar Poin", "Hore! Kamu dapat (nominal) Logkar Poin.", ""],
    ["K11", "Pemahaman Istilah", "S2", "— (pengiriman)", "Istilah \"Nomor DO\"", "Nomor DO", "Definisi: daftar/tugas pengiriman yang harus dijalankan. JANGAN dibacakan ke supir."],
    ["K12", "Pemahaman Istilah", "S2", "F1 - Unggah Foto Surat Jalan", "Istilah \"Surat Jalan\"", "Surat Jalan", "Definisi: bukti foto dokumen & tanda tangan saat barang diserahkan. JANGAN dibacakan ke supir."],
    ["K13", "Pemahaman Istilah", "S1", "F2 - Mode Offline", "Istilah \"Perbarui data\"", "Perbarui data", "Definisi: data offline dikirim otomatis ke server saat sinyal kembali. JANGAN dibacakan ke supir."],
    ["K14", "Pemahaman Istilah", "S4", "F3 - Cek-In Harian", "Istilah \"Cek-In Harian\"", "Cek-In Harian", "Definisi: poin yang dikumpulkan supir dan bisa ditukar hadiah. JANGAN dibacakan ke supir."],
    ["K15", "Pemahaman Istilah", "S1", "F2 - Mode Offline", "Istilah \"Mode Offline\"", "Mode Offline", "Definisi: aplikasi tetap bisa dipakai tanpa sinyal. JANGAN dibacakan ke supir."],
    ["K16", "Pemahaman Istilah", "S4", "F4 - Tukar Hadiah", "Istilah \"Tukar Hadiah\"", "Tukar Hadiah", "Definisi: menukarkan Logkar Poin dengan hadiah katalog. JANGAN dibacakan ke supir."],
]

# ---------- styles ----------
HEADER_FILL = PatternFill("solid", fgColor="1E3A5F")
HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
THIN = Side(style="thin", color="C0C0C0")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(vertical="top", wrap_text=True)

wb = Workbook()

# ============ FORM sheet ============
ws = wb.active
ws.title = "FORM"
ws.append(HEADERS)
for c in range(1, len(HEADERS) + 1):
    cell = ws.cell(row=1, column=c)
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.alignment = Alignment(vertical="center", horizontal="center", wrap_text=True)
    cell.border = BORDER

# dropdowns
for col, values in DROPDOWNS.items():
    letter = get_column_letter(col)
    dv = DataValidation(type="list", formula1='"' + ",".join(values) + '"', allow_blank=True)
    dv.error = "Pilih dari daftar"
    dv.errorTitle = "Nilai tidak valid"
    dv.prompt = "Pilih salah satu"
    dv.promptTitle = "Pilihan cepat"
    dv.showDropDown = False  # False = show in-cell dropdown arrow (openpyxl quirk)
    ws.add_data_validation(dv)
    dv.add(f"{letter}2:{letter}2000")

# column widths
widths = [11, 16, 12, 12, 13, 12, 18, 10, 44, 10, 16, 18, 15, 15, 11, 22, 40, 22, 24, 20, 26, 24, 24]
for i, w in enumerate(widths, start=1):
    ws.column_dimensions[get_column_letter(i)].width = w

# pre-format data area + auto-fill copy text via VLOOKUP
# Kode Item = col 8 (H) -> DAFTAR COPY col 6 (Copy existing)
for r in range(2, 502):
    for c in range(1, len(HEADERS) + 1):
        cell = ws.cell(row=r, column=c)
        cell.alignment = WRAP
        cell.border = BORDER
    ws.cell(row=r, column=9,
            value=f'=IF($H{r}="","",VLOOKUP($H{r},\'DAFTAR COPY\'!$A$2:$G$17,6,FALSE))')

ws.freeze_panes = "A2"
ws.auto_filter.ref = f"A1:{get_column_letter(len(HEADERS))}2000"

# ============ DAFTAR COPY sheet ============
dc = wb.create_sheet("DAFTAR COPY")
dc.append(DAFTAR_HEADERS)
for c in range(1, len(DAFTAR_HEADERS) + 1):
    cell = dc.cell(row=1, column=c)
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.alignment = Alignment(vertical="center", horizontal="center", wrap_text=True)
    cell.border = BORDER
for r, row in enumerate(DAFTAR, start=2):
    for c, val in enumerate(row, start=1):
        cell = dc.cell(row=r, column=c, value=val)
        cell.alignment = WRAP
        cell.border = BORDER
for i, w in enumerate([8, 18, 10, 26, 46, 46, 50], start=1):
    dc.column_dimensions[get_column_letter(i)].width = w
dc.freeze_panes = "A2"

# ============ REKAP sheet ============
rk = wb.create_sheet("REKAP")
rk["A1"] = "Rekap Otomatis (jangan diedit — hasil dari sheet FORM)"
rk["A1"].font = Font(bold=True, size=12)

# --- Tabel Paham? per Bagian ---
rk["A3"] = "Paham? per Bagian"
rk["A3"].font = Font(bold=True)
rk["A4"] = "Bagian"
rk["B4"], rk["C4"], rk["D4"], rk["E4"] = "Ya", "Sebagian", "Tidak", "Total"
for c in range(1, 6):
    cell = rk.cell(row=4, column=c)
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.border = BORDER
for i, bagian in enumerate(BAGIAN):
    r = 5 + i
    rk.cell(row=r, column=1, value=bagian).border = BORDER
    rk.cell(row=r, column=2, value=f'=COUNTIFS(FORM!$G$2:$G$2000,$A{r},FORM!$J$2:$J$2000,"Ya")').border = BORDER
    rk.cell(row=r, column=3, value=f'=COUNTIFS(FORM!$G$2:$G$2000,$A{r},FORM!$J$2:$J$2000,"Sebagian")').border = BORDER
    rk.cell(row=r, column=4, value=f'=COUNTIFS(FORM!$G$2:$G$2000,$A{r},FORM!$J$2:$J$2000,"Tidak")').border = BORDER
    rk.cell(row=r, column=5, value=f'=COUNTIF(FORM!$G$2:$G$2000,$A{r})').border = BORDER

# --- Tabel Emosi per Bagian ---
estart = 5 + len(BAGIAN) + 2
rk.cell(row=estart, column=1, value="Emosi Dominan per Bagian").font = Font(bold=True)
rk.cell(row=estart + 1, column=1, value="Bagian")
for i, e in enumerate(EMOSI):
    rk.cell(row=estart + 1, column=2 + i, value=e)
ehdr = estart + 1
for i, bagian in enumerate(BAGIAN):
    r = estart + 2 + i
    rk.cell(row=r, column=1, value=bagian).border = BORDER
    for j, e in enumerate(EMOSI):
        rk.cell(row=r, column=2 + j,
                value=f'=COUNTIFS(FORM!$G$2:$G$2000,$A{r},FORM!$M$2:$M$2000,{chr(66+j)}${ehdr})').border = BORDER

# --- Tabel Tone per Bagian ---
tstart = estart + 2 + len(BAGIAN) + 2
rk.cell(row=tstart, column=1, value="Tone yang Dibutuhkan per Bagian").font = Font(bold=True)
rk.cell(row=tstart + 1, column=1, value="Bagian")
for i, t in enumerate(TONE):
    rk.cell(row=tstart + 1, column=2 + i, value=t)
thdr = tstart + 1
for i, bagian in enumerate(BAGIAN):
    r = tstart + 2 + i
    rk.cell(row=r, column=1, value=bagian).border = BORDER
    for j, t in enumerate(TONE):
        rk.cell(row=r, column=2 + j,
                value=f'=COUNTIFS(FORM!$G$2:$G$2000,$A{r},FORM!$T$2:$T$2000,{chr(66+j)}${thdr})').border = BORDER

# --- Tabel Kata Bingung per Bagian ---
kstart = tstart + 2 + len(BAGIAN) + 2
rk.cell(row=kstart, column=1, value="Kata Bingung per Bagian").font = Font(bold=True)
rk.cell(row=kstart + 1, column=1, value="Bagian")
rk.cell(row=kstart + 1, column=2, value="Jumlah Kata Bingung")
for c in range(1, 3):
    cell = rk.cell(row=kstart + 1, column=c)
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.border = BORDER
for i, bagian in enumerate(BAGIAN):
    r = kstart + 2 + i
    rk.cell(row=r, column=1, value=bagian).border = BORDER
    rk.cell(row=r, column=2,
            value=f'=COUNTIFS(FORM!$G$2:$G$2000,$A{r},FORM!$K$2:$K$2000,"<>")').border = BORDER

# header styling for recap tables (emoji + tone tables)
for row, ncol in [(ehdr, len(EMOSI)), (thdr, len(TONE))]:
    for c in range(1, 2 + ncol):
        cell = rk.cell(row=row, column=c)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.border = BORDER

for i in range(1, 2 + max(len(EMOSI), len(TONE))):
    rk.column_dimensions[get_column_letter(i)].width = 20

# ============ PETUNJUK sheet ============
pj = wb.create_sheet("PETUNJUK")
lines = [
    "CARA PAKAI (FORM sheet) — SATU FORM GABUNGAN (emosi + voice & tone + persona)",
    "",
    "1. Upload file ini ke Google Drive → klik kanan → Open with → Google Sheets.",
    "2. Aktifkan offline di HP: buka app Google Sheets → file ini → menu ⋮ → 'Make available offline'.",
    "3. 1 baris = 1 respon supir untuk 1 item copy/istilah (K1-K16).",
    "4. PENTING — BUKAN A/B: tiap item hanya menampilkan SATU copy existing (yang sudah ada di PRD).",
    "   Jangan pernah menampilkan copy alternatif/pembanding bersamaan.",
    "5. Kolom 'Copy / Istilah yang Diuji' terisi OTOMATIS setelah pilih Kode Item (VLOOKUP dari DAFTAR COPY).",
    "6. Sebelum bertanya, tunjukkan screenshot/konteks UI terkait (lihat kolom 'Konteks' di DAFTAR COPY).",
    "7. Kolom 'Paham?' (Ya/Sebagian/Tidak) = penilaian PENELITI setelah supir menjelaskan.",
    "   JANGAN tanya langsung 'paham nggak?' — minta supir jelaskan dulu pakai kata sendiri.",
    "8. Bagian Pemahaman Istilah (K11-K16): JANGAN bacakan definisi dari kolom Keterangan.",
    "   Minta supir jelaskan istilah pakai kata sendiri (isi Verbatim), baru nilai Paham?.",
    "9. 'Pengganti Alami' = kata/kalimat yang supir pakai sendiri.",
    "   Tanya: 'Kalau menurut kamu nggak cocok, kamu biasanya bilang gimana?'",
    "10. Kolom emosi (Dominan/Kedua/Intensitas/Bahasa tubuh) + Aksi = reaksi natural supir.",
    "    Tanya aksi: 'Kalau tulisan ini muncul pas nyetir, Mas bakal ngapain?'",
    "11. Sheet REKAP terisi otomatis (Paham?, Emosi, Tone, Kata Bingung per Bagian). Jangan ketik di REKAP.",
    "12. Sheet CONTOH = contoh isian lengkap. Lihat saja, jangan isi di sana.",
    "",
    "SUMBER YANG DIGABUNG (1 form, bukan form terpisah)",
    "- Guide riset PO (Google Doc): 4 emosi + pendekatan action-based & empathy.",
    "- PDF 'Format Koleksi Respon Lapangan (Voice & Tone)': 16 item K1-K16 + 4 flow.",
    "- Brand Voice & Tone Logkar: kolom 'Tone yang Dibutuhkan' (8 tone).",
    "- Brand Personality Logkar: persona emosional (Mental State + Emotional Trigger).",
    "",
    "RUBRIK OUTPUT",
    "- Paham? = Sebagian/Tidak -> copy/istilah yang harus diganti atau dijelaskan ulang",
    "- Emosi + Intensitas -> Mental State Dominan persona",
    "- Emotional Trigger -> pemicu emosi persona",
    "- Tone yang Dibutuhkan -> Tone Preference persona",
    "- Kata Bingung -> glossary / bahasa sehari-hari (tone)",
    "- Pengganti Alami -> kandidat copy baru",
    "- Aksi Disebut -> copy rule CTA (glanceability, max 2-3 kata)",
    "- Solusi Diminta -> reassurance & empathy copy",
    "",
    "PETA TONE (dari Brand Voice & Tone Logkar)",
    "- Accessible -> Concise, Clear",
    "- Competence -> Detailed, Informative, Accurate",
    "- Sincerity -> Warmth, Formal, Empathetic",
    "",
    "PETA EMOSI -> TONE (panduan cepat)",
    "- Tergesa-gesa -> Concise (max 2-3 kata)",
    "- Khawatir/Cemas -> Warmth + Empathetic (reassurance)",
    "- Bingung -> Clear + Detailed (langkah demi langkah)",
    "- Skeptis (poin) -> Accurate + Informative (lugas, tanpa lebay)",
    "",
    "HINDARI (jebakan data semu)",
    "- Jangan tanya 'paham/tidak paham' langsung (bias 'asal sopan').",
    "- Jangan tunjukkan dua copy bersamaan (bukan A/B).",
    "- Jangan bacakan definisi istilah sebelum supir menjelaskan.",
    "- Selalu catat verbatim + kata yang bikin bingung.",
]
for i, line in enumerate(lines, start=1):
    pj.cell(row=i, column=1, value=line)
pj.column_dimensions["A"].width = 100

# ============ CONTOH sheet ============
ct = wb.create_sheet("CONTOH")
ct["A1"] = "CONTOH pengisian — cukup dilihat. JANGAN isi di sini; isi di sheet FORM."
ct["A1"].font = Font(bold=True, size=11, color="9C0006")
ct.append([])  # spacer row 2
ct.append(HEADERS)
for c in range(1, len(HEADERS) + 1):
    cell = ct.cell(row=3, column=c)
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.alignment = Alignment(vertical="center", horizontal="center", wrap_text=True)
    cell.border = BORDER

examples = [
    ["08/09/2025", "Pak Heru", "B 9123 XY", "Tronton", ">5 tahun", "Long-haul",
     "Pilihan Kalimat", "K5", "Mode offline aktif, pengiriman DO tetap dapat dijalankan.",
     "Sebagian", "DO", "tugas pengiriman",
     "Khawatir/Cemas", "Bingung", "2 sedang", "Diam lama",
     "\"Kalau nggak ada sinyal, laporan gue aman nggak?\"",
     "Telepon kantor/tanya teman", "Tulis 'data aman, bisa dilanjutkan'",
     "Warmth", "Takut laporan/progres hilang", "Cemas ringan soal data",
     "Istilah DO bikin ragu; pengganti 'tugas pengiriman' lebih akrab."],
    ["08/09/2025", "Pak Budi", "B 4567 ZA", "CDD", "1-3 tahun", "Short-haul",
     "Pemahaman Istilah", "K14", "Cek-In Harian",
     "Ya", "-", "-",
     "Senang", "Netral", "1 ringan", "Ketawa/antusias",
     "\"Ya, tiap hari cek-in dapet poin, nanti bisa dituker hadiah.\"",
     "Pencet tombol benar", "-",
     "Informative", "Antusias soal poin", "Netral-senang ringan",
     "Paham penuh, penjelasan pakai kata sendiri."],
    ["08/09/2025", "Pak Joko", "B 7890 QQ", "Fuso", "3-5 tahun", "Long-haul",
     "Pilihan Kata", "K2", "Tukar hadiah ini",
     "Sebagian", "-", "Ambil hadiah",
     "Skeptis", "Netral", "2 sedang", "Melongo/garuk kepala",
     "\"Tukar sih ngerti, tapi 'ambil hadiah' lebih gampang.\"",
     "Diam/batal", "Jelasin hadiahnya apa, jangan cuma iming-iming",
     "Accurate", "Ragu hadiah beneran / tipu-tipu", "Skeptis sedang",
     "Kandidat copy: 'Ambil Hadiah'."],
]
for r, row in enumerate(examples, start=4):
    for c, val in enumerate(row, start=1):
        cell = ct.cell(row=r, column=c, value=val)
        cell.alignment = WRAP
        cell.border = BORDER
for i, w in enumerate(widths, start=1):
    ct.column_dimensions[get_column_letter(i)].width = w
ct.freeze_panes = "A4"

wb.save("form-riset-emosi-logkar.xlsx")
print("saved: form-riset-emosi-logkar.xlsx")
