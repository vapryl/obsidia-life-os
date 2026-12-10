# -*- coding: utf-8 -*-
"""Generate kartu-stimulus.html + lembar-catat-emosi.html dari sheet 'Final Daftar Copy' (15 item, dengan prioritas)."""
import html

# (kode, flow, kategori, konteks, parts, prioritas)  prioritas: Tinggi/Sedang/Rendah
ITEMS = [
    ("K1", "F1 · Unggah Foto Surat Jalan", "Kalimat & Kata", "Title, body, button unggah foto di Ringkasan Pengiriman",
     [("title", "Foto Bukti Pengiriman (Wajib)"), ("body", "Unggah foto surat jalan."), ("btn", "Unggah")], "Sedang"),
    ("K2", "F1 · Unggah Foto Surat Jalan", "Kalimat", "Panduan unggah foto (contoh benar & salah)",
     [("title", "Panduan Foto Surat Jalan"), ("list", ["Tulisan terbaca jelas", "Terklip dan buram", "Terpotong dan gelap", "Pastikan unggah foto surat jalan sesuai panduan."])], "Tinggi"),
    ("K3", "F1 · Unggah Foto Surat Jalan", "Kalimat", "Handler gagal unggah foto (+ tombol unggah ulang)",
     [("title", "Gagal unggah foto"), ("body", "Foto terdeteksi tidak sesuai dengan ketentuan, silakan unggah foto ulang."), ("btn", "Unggah Foto Ulang")], "Tinggi"),

    ("K4", "F2 · Mode Offline", "Kalimat", "Info offline aktif tapi DO tetap bisa dijalankan",
     [("banner", "Sedang offline, DO tetap bisa dijalankan")], "Tinggi"),
    ("K5", "F2 · Mode Offline", "Istilah", "Empty state halaman tidak tersedia saat offline",
     [("title", "Tidak tersedia di mode offline")], "Tinggi"),
    ("K6", "F2 · Mode Offline", "Kalimat", "Bottom sheet gagal sinkronisasi data DO",
     [("title", "Gagal memperbarui data"), ("body", "Mohon maaf, terjadi kesalahan pada sistem kami. Silakan coba beberapa saat lagi."), ("btn", "Coba Lagi"), ("btn2", "Nanti Saja")], "Tinggi"),

    ("K7", "F3 · Ambil Poin Harian", "Kata", "CTA floating button ke Poin Harian",
     [("cta", "AMBIL POIN DI SINI →")], "Tinggi"),
    ("K8", "F3 · Ambil Poin Harian", "Kata", "Tombol klaim poin harian",
     [("btn", "Ambil 5 Poin Hari Ini")], "Sedang"),

    ("K9", "F4 · Tukar & Pakai Hadiah", "Istilah", "Tab menu Pakai Hadiah",
     [("term", "Pakai Hadiah")], "Tinggi"),
    ("K10", "F4 · Tukar & Pakai Hadiah", "Kata", "Tombol mulai pakai/kirim hadiah",
     [("btn", "Pakai")], "Rendah"),
    ("K11", "F4 · Tukar & Pakai Hadiah", "Istilah", "Tab menu Tukar Poin",
     [("term", "Tukar Poin")], "Tinggi"),
    ("K12", "F4 · Tukar & Pakai Hadiah", "Istilah", "Title Pilihan Kado",
     [("term", "Pilihan Kado")], "Tinggi"),
    ("K13", "F4 · Tukar & Pakai Hadiah", "Istilah", "Jumlah poin yang masih kurang",
     [("term", "-45,253")], "Sedang"),
    ("K14", "F4 · Tukar & Pakai Hadiah", "Kata", "Tombol tukarkan poin dengan hadiah",
     [("btn", "Tukarkan")], "Tinggi"),
    ("K15", "F4 · Tukar & Pakai Hadiah", "Kata", "Tombol langsung pakai hadiah",
     [("btn", "Langsung Pakai Hadiah")], "Rendah"),
]

FLOWS = ["F1 · Unggah Foto Surat Jalan", "F2 · Mode Offline", "F3 · Ambil Poin Harian", "F4 · Tukar & Pakai Hadiah"]
PRIO_ICON = {"Tinggi": "🔴", "Sedang": "🟡", "Rendah": "🟢"}

def short_label(parts):
    out = []
    for t, x in parts:
        if isinstance(x, list):
            out.append(" · ".join(x))
        else:
            out.append(x)
    return " ".join(out)[:60]

def esc(s):
    return html.escape(s)

def render_part(t, text):
    if t == "title":
        return f'<div class="t-title">{esc(text)}</div>'
    if t == "body":
        return f'<div class="t-body">{esc(text)}</div>'
    if t == "btn":
        return f'<div class="t-btn">{esc(text)}</div>'
    if t == "btn2":
        return f'<div class="t-btn t-btn2">{esc(text)}</div>'
    if t == "list":
        return '<div class="t-list">' + "".join(f"<div class='li'>• {esc(x)}</div>" for x in text) + '</div>'
    if t == "banner":
        return f'<div class="t-banner">{esc(text)}</div>'
    if t == "snack":
        return f'<div class="t-snack">{esc(text)}</div>'
    if t == "term":
        return f'<div class="t-term">{esc(text)}</div>'
    if t == "cta":
        return f'<div class="t-cta">{esc(text)}</div>'
    return f'<div class="t-body">{esc(text)}</div>'

def render_card(item):
    kode, flow, kategori, konteks, parts, prio = item
    inner = "".join(render_part(t, x) for t, x in parts)
    return f'''<div class="card">
  <div class="card-head"><span class="kode">{esc(kode)}</span> <span class="flow">{esc(flow)}</span> <span class="kat">{esc(kategori)}</span> <span class="prio p-{prio.lower()}">{PRIO_ICON[prio]} {esc(prio)}</span></div>
  <div class="konteks">{esc(konteks)}</div>
  <div class="screen">{inner}</div>
</div>'''

# ---------------- Kartu Stimulus ----------------
card_list = [render_card(i) for i in ITEMS]
pages = []
for i in range(0, len(card_list), 2):
    chunk = card_list[i:i+2]
    pages.append('<div class="page">' + "\n".join(chunk) + '</div>')

intro = '''<div class="page intro">
<h1>Kartu Stimulus — Riset Copy/Istilah Logkar Driver</h1>
<p>Cetak di kertas HVS (A4 portrait). Potong jadi 2 kartu per halaman. Tunjukkan <b>satu kartu</b> ke supir, biarkan dia baca <b>±3 detik</b>, lalu gali reaksinya.</p>
<p class="small">Kode K1–K15 · Prioritas: 🔴 Tinggi (ulik lebih dalam) · 🟡 Sedang · 🟢 Rendah (cukup 1 pertanyaan). Jangan tunjukkan dua kartu bersamaan.</p>
</div>'''

html_cards = f'''<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><title>Kartu Stimulus — Logkar Driver</title>
<style>
@page {{ size: A4 portrait; margin: 8mm; }}
* {{ box-sizing: border-box; }}
body {{ font-family: Arial, Helvetica, sans-serif; margin: 0; color: #111; }}
.page {{ display: flex; gap: 6mm; justify-content: center; align-items: flex-start; page-break-after: always; }}
.page:last-child {{ page-break-after: auto; }}
.card {{ width: 92mm; height: 165mm; border: 2px solid #333; border-radius: 12mm; padding: 6mm; display: flex; flex-direction: column; background: #fff; }}
.card-head {{ font-size: 10px; color: #555; display: flex; gap: 6px; margin-bottom: 2mm; flex-wrap: wrap; align-items: center; }}
.card-head .kode {{ font-weight: bold; background: #1e3a5f; color: #fff; padding: 1px 6px; border-radius: 8px; }}
.card-head .kat {{ color: #8a6d00; font-weight: bold; }}
.card-head .prio {{ font-weight: bold; }}
.p-tinggi {{ color: #c0392b; }} .p-sedang {{ color: #b7791f; }} .p-rendah {{ color: #2e7d32; }}
.konteks {{ font-size: 9px; color: #888; margin-bottom: 4mm; font-style: italic; }}
.screen {{ flex: 1; border: 1px solid #ddd; border-radius: 6mm; background: #fafafa; padding: 6mm; display: flex; flex-direction: column; justify-content: center; gap: 5mm; }}
.t-title {{ font-size: 17px; font-weight: bold; text-align: center; }}
.t-body {{ font-size: 14px; text-align: center; color: #333; }}
.t-btn {{ background: #1e3a5f; color: #fff; font-size: 15px; font-weight: bold; text-align: center; padding: 4mm; border-radius: 4mm; width: 80%; align-self: center; }}
.t-btn2 {{ background: #fff; color: #1e3a5f; border: 1.5px solid #1e3a5f; }}
.t-list {{ font-size: 13px; color: #333; display: flex; flex-direction: column; gap: 3mm; }}
.t-list .li {{ border-bottom: 1px dashed #ccc; padding-bottom: 2mm; }}
.t-banner {{ background: #fff3cd; border: 1px solid #d9a400; color: #5a4400; font-size: 13px; text-align: center; padding: 4mm; border-radius: 3mm; }}
.t-snack {{ background: #333; color: #fff; font-size: 13px; text-align: center; padding: 4mm; border-radius: 3mm; }}
.t-term {{ font-size: 30px; font-weight: bold; text-align: center; color: #1e3a5f; }}
.t-cta {{ font-size: 15px; font-weight: bold; text-align: center; color: #b06200; }}
.intro {{ display: block; }}
.intro h1 {{ font-size: 20px; }}
.intro p {{ font-size: 13px; }}
.intro .small {{ color: #666; font-size: 11px; }}
</style></head><body>
{intro}
{"".join(pages)}
</body></html>'''

with open("kartu-stimulus.html", "w") as f:
    f.write(html_cards)
print("saved kartu-stimulus.html (%d kartu)" % len(card_list))

# ---------------- Lembar Catat Emosi ----------------
emoji_opts = ["F", "T", "B", "K", "L", "P", "S", "N", "?"]
table_rows = []
for flow in FLOWS:
    table_rows.append(f'<tr class="fh"><td colspan="5">{esc(flow)}</td></tr>')
    for kode, f, kategori, konteks, parts, prio in ITEMS:
        if f == flow:
            label = short_label(parts)
            emo = " ".join(f'<span class="chk">☐{e}</span>' for e in emoji_opts)
            table_rows.append(f'''<tr>
<td class="k">{esc(kode)}<div class="lab">{esc(label)}</div></td>
<td class="prio">{PRIO_ICON[prio]} {esc(prio)}</td>
<td>{emo}</td>
<td class="int"><span class="chk">☐1</span><span class="chk">☐2</span><span class="chk">☐3</span></td>
<td class="eks"><span class="ln"></span></td>
</tr>''')

html_form = f'''<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><title>Lembar Catat Emosi — Logkar Driver</title>
<style>
@page {{ size: A4 landscape; margin: 10mm; }}
* {{ box-sizing: border-box; }}
body {{ font-family: Arial, Helvetica, sans-serif; font-size: 11px; color: #111; margin: 0; }}
h1 {{ font-size: 16px; margin: 0 0 2px; }}
.sub {{ color: #555; margin-bottom: 6px; }}
.idgrid {{ display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 6px; }}
.idgrid div {{ display: flex; gap: 4px; align-items: center; }}
.ln {{ border-bottom: 1px solid #999; display: inline-block; min-width: 90px; }}
table {{ width: 100%; border-collapse: collapse; }}
th, td {{ border: 1px solid #999; padding: 3px 5px; vertical-align: middle; }}
th {{ background: #eee; font-size: 10px; }}
.fh td {{ background: #1e3a5f; color: #fff; font-weight: bold; font-size: 11px; }}
td.k {{ width: 26%; }}
td.k .lab {{ color: #666; font-size: 9px; }}
td.prio {{ white-space: nowrap; width: 9%; font-size: 10px; }}
.chk {{ white-space: nowrap; margin-right: 4px; }}
td.int {{ white-space: nowrap; }}
td.eks {{ width: 20%; }}
.legend {{ font-size: 9px; color: #555; margin-bottom: 6px; }}
</style></head><body>
<h1>Lembar Catat Emosi — Riset Logkar Driver</h1>
<div class="sub">1 lembar per supir · verbatim/alasan sudah di voice record, di sini cukup emosi + ekspresi. Prioritas: 🔴 ulik dalam · 🟡 sedang · 🟢 cukup 1 pertanyaan.</div>
<div class="idgrid">
  <div>Nama: <span class="ln" style="min-width:150px"></span></div>
  <div>No. Polisi: <span class="ln" style="min-width:100px"></span></div>
  <div>Jenis Truk: <span class="ln"></span></div>
  <div>Pengalaman (thn): <span class="ln" style="min-width:40px"></span></div>
  <div>Tanggal: <span class="ln"></span></div>
</div>
<div class="legend"><b>Legenda emosi:</b> F=Frustasi/Kesal · T=Takut/Cemas · B=Bingung · K=Kecewa · L=Lega/Tenang · P=Penasaran · S=Skeptis · N=Netral · ?=Lainnya &nbsp;|&nbsp; <b>Intensitas:</b> 1/2/3</div>
<table>
<tr><th>Kode &amp; Copy</th><th>Prioritas</th><th>Emosi (centang dominan)</th><th>Intensitas</th><th>Ekspresi / bahasa tubuh</th></tr>
{''.join(table_rows)}
</table>
</body></html>'''

with open("lembar-catat-emosi.html", "w") as f:
    f.write(html_form)
print("saved lembar-catat-emosi.html")
