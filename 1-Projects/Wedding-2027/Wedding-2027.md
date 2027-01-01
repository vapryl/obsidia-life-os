---
tags: [project, wedding]
status: 🔵 Aktif
deadline: 2027-07-17
goal: "Akad & resepsi terselenggara sesuai rencana, budget terkendali, kedua keluarga senang"
tanggal_akad: 2027-07-17
tanggal_resepsi: 2027-07-17
kota: 
budget_total: 138000000
estimasi_tamu: 300
konsep: 
---

# 💍 Wedding 2027

> [!info] Cara pakai
> Ini **dashboard**-nya. Isi frontmatter di atas dulu (tanggal, kota, budget, jumlah tamu) — angka di bawah otomatis ikut.
> Checklist kerjaannya ada di **[[Timeline-Master]]**.

```dataviewjs
const raw = dv.current().tanggal_resepsi;
const t = raw?.toMillis ? raw : (raw ? dv.date(String(raw)) : null);
if (t) {
  const sisa = Math.ceil(t.diffNow("days").days);
  const bar = sisa > 180 ? "🧊 masih santai" : sisa > 90 ? "🌤️ mulai serius" : sisa > 30 ? "🔥 gas pol" : sisa > 7 ? "🚨 sprint akhir" : "🎯 hari H!";
  dv.paragraph(`### ⏳ **${sisa} hari** lagi  ·  ${t.toFormat("d LLLL yyyy")}\n${bar}`);
} else {
  dv.paragraph("_Set `tanggal_resepsi` di frontmatter untuk hitungan mundur._");
}
```

## 📌 Keputusan Kunci

Isi ini dulu — semua file lain bergantung ke sini.

| # | Keputusan | Isi | Status |
|---|---|---|---|
| 1 | Tanggal (akad / resepsi) | **Sabtu, 17 Juli 2027** — revisi 28 Okt 2026 (April: adik Reza · Mei: sepupu Vely). Dasar & verifikasi di [[Tanggal-Pernikahan]] | ✅ fix |
| 2 | Kota / lokasi | **Kandidat: Serang / Jakarta / Bekasi** — belum diputuskan | 🤔 |
| 3 | Budget total | **Rp 138.000.000** (follow baseline [[Budget-Awal-Sebelum-Pilih-Vendor]], 17 Des 2026; naik dari Rp 120 jt). Terkumpul **Rp 97 jt**, kurang **Rp 41 jt** → ±Rp 6,3 jt/bulan sampai 3 Jul 2027. Termasuk mahar, prenup, MCU, **cincin kawin sepasang + engagement ring Rp 4 jt**, **photobooth**, seserahan, prewedding, akad+resepsi 1 hari. Honeymoon dari angpao | ✅ fix |
| 4 | Estimasi jumlah tamu | **300 kepala — di luar crew** (total ±335 orang di lokasi) → **300 porsi prasmanan + 35 nasi box crew** (lihat [[Tamu]]) | ✅ fix |
| 5 | Konsep / adat | **Akad adat Sunda · resepsi internasional**, indoor. Orang tua **tidak di pelaminan** (duduk di meja dekat pengantin). Waktu: belum diputuskan | 🤔 |
| 6 | Venue | — | ⬜ belum |
| 7 | WO / planner (atau panitia keluarga) | **WO + WP** (WP opsional) — vendor belum dipilih | 🤔 |
| 8 | Lamaran / pertemuan keluarga | **Januari 2027** (usulan Sabtu, 16 Jan) — **10–15 orang, resto di Serang, tanpa dekorasi** *(revisi 12 Des 2026, sebelumnya 20–25 orang + dekor)*. Pos budget turun ke **Rp 1,5–3 jt** (konsumsi + makeup). Vendor: survey + soft hold Des, DP setelah lamaran | 🤔 tanggal usulan |

> Setiap keputusan yang **sudah fix**, catat di [[Log-Keputusan]] — biar tidak dibahas ulang 5 kali.

> [!note] Konteks keluarga 2027
> **Masing-masing keluarga menghadiri 2 hajatan:** keluarga Reza → adiknya (**April**) + kita (**Juli**); keluarga Vely → sepupunya (**Mei**) + kita (**Juli**).
> Konsekuensinya: uang amplop tiap keluarga terbagi dua, dan orang tua sibuk di bulan hajatan sisi masing-masing. Jangan andalkan bantuan penuh di April–Mei.
>
> **Fase awal murni berdua.** Tidak ada uji weton dan tidak ada konsultasi ke sesepuh. Keluarga baru dilibatkan saat **lamaran Januari 2027**.
> **Vendor dua langkah:** Desember cuma survey + *soft hold* tanggal (tanpa DP). DP venue & catering baru dibayar **19–21 Jan**, setelah lamaran.

## 🗂️ File Projek

| File | Isi |
|---|---|
| [[Timeline-Master]] | ⭐ **Checklist utama** — semua tugas per fase, ada deadline |
| [[Budget]] | Plafon, alokasi per pos, jadwal bayar (1 halaman) |
| [[Budget-Awal-Sebelum-Pilih-Vendor]] | **Baseline acuan** — disusun sebelum memilih vendor (17 Des 2026) |
| [[Skenario-F-Zhalova-350-Tamu-2027-01-01-rev2]] | ⭐ **Skenario aktif (v2027-01-01 rev.2)**: Zhalova LYDIA + 350 tamu / 840 pax, mahar 19,5 jt sudah termasuk cincin nikah & engagement, seserahan & undangan digital masuk kembali — total **Rp 150,42 jt** (kurang Rp 12,42 jt) |
| [[Skenario-F-Zhalova-350-Tamu-2027-01-01]] | Rev.1 (arsip, v2027-01-01) — total Rp 145,12 jt (kurang Rp 7,12 jt) |
| [[Skenario-F-Zhalova-350-Tamu-2026-12-28]] | Versi sebelumnya (arsip, v2026-12-28) — total Rp 154,12 jt |
| [[Pertanyaan-Konfirmasi-Zhalova-2027-01-01]] | 📋 **Semua pertanyaan ke Zhalova** — per section (harga, venue, katering, dekor, MUA, entertainment, dokumentasi, MC/WO, bonus, kontrak) |
| [[Nego-Zhalova-LYDIA-2027-01-01]] | 🤝 **Strategi nego Zhalova**: buka Rp 103,5 jt → target Rp 110,4 jt → maks Rp 116,4 jt (kontrak 117,52 jt) · peluang per level diskon · script WA |
| [[Skenario-Zhalova-LYDIA]] | Skenario A–F, coverage paket LYDIA vs baseline, target nego |
| [[Katering]] | Hitungan porsi: 300 kepala, no-show, biaya per pax |
| [[Honeymoon]] | Dipisah dari budget, statusnya nanti |
| [[Vendors]] | Database vendor + status DP + pelunasan |
| [[00 - Index Riset Vendor\|Riset Vendor]] 📚 | Rangkuman 7 brosur harga vendor (Zhalova, Aurora, OMIRA, Haddin, Platinum) + perbandingan |
| [[Tamu]] | Daftar tamu + RSVP + rekap per kelompok |
| [[Konsep]] | Tema, palet warna, adat, prioritas |
| [[Rundown-Hari-H]] | Susunan acara & pembagian tugas hari H |
| [[Log-Keputusan]] | Jejak keputusan (anti debat ulang) |
| [[Tanggal-Pernikahan]] | Dasar pemilihan 17 Juli 2027, riwayat revisi, + verifikasi kalender |
| [[Weton-BaZi-Vely-Reza]] | Weton, wedal Sunda, dan 4 pilar BaZi kalian berdua + hitungan jodoh |
| [[Presentasi-Wedding-2027.pptx|Presentasi (PPTX)]] | Deck 13 slide untuk keluarga / vendor — bisa di-import ke Canva |

> [!warning] Lihat dashboard ini di **Reading View**, bukan mode edit
> Query Tasks di bawah hanya ter-render di Reading View. Tekan **Ctrl+E** untuk ganti mode.

## 🔥 Tugas Mendesak

**Terlambat / jatuh tempo hari ini:**
```tasks
not done
path includes 1-Projects/Wedding-2027
due before tomorrow
sort by due
hide backlinks
```

**10 tugas terdekat:**
```tasks
not done
path includes 1-Projects/Wedding-2027
sort by due
limit 10
hide backlinks
hide task count
```

## 📊 Progress

```dataviewjs
const pages = dv.pages('"1-Projects/Wedding-2027"').sort(p => p.file.name);
let total = 0, done = 0;
const rows = [];
for (const p of pages) {
  const ts = p.file.tasks ?? [];
  const d = ts.where(t => t.completed).length;
  total += ts.length; done += d;
  if (ts.length) rows.push([p.file.link, d, ts.length - d, ts.length, Math.round(d / ts.length * 100) + "%"]);
}
if (!total) {
  dv.paragraph("_Belum ada tugas. Buka [[Timeline-Master]] dan mulai dari Fase 0._");
} else {
  const pct = Math.round(done / total * 100);
  dv.paragraph(`### ${done} / ${total} selesai — **${pct}%**`);
  dv.table(["File", "✅ Selesai", "⬜ Sisa", "Total", "Progress"], rows);
}
```

## 📝 Catatan / Progress

- **2026-10-01** — Projek dibentuk, struktur & timeline awal disusun.
- **2026-10-01** — Tanggal ditetapkan: **Minggu, 9 Mei 2027**. Dasar: hitungan BaZi + Islam + Jawa dari sesi riset sebelumnya → [[Tanggal-Pernikahan]]. Timeline digeser +8 hari.
- **2026-10-28** — **Tanggal direvisi ke Sabtu, 17 Juli 2027.** Alasan: April 2027 dipakai adik Reza menikah, Mei 2027 dipakai sepupu Vely. Juli paling bersih. Seluruh timeline digeser ulang (D-262), budget & target tamu tidak berubah. → [[Log-Keputusan]] #5

## 🔗 Terkait

- [[1-Projects]]
- [[Home]]
