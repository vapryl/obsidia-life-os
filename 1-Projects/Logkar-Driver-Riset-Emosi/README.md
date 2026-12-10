# Alat Catat Lapangan — Logkar Driver

> **Satu form gabungan** dari semua sumber: guide riset PO (emosi & aksi) + PDF Voice & Tone (16 item K1–K16) + Brand Voice & Tone (tone) + Brand Personality (persona). Semua medium di bawah memakai **1 set kolom yang sama**.

Dua cara menampung jawaban supir dengan cepat, keduanya masuk ke Google Sheets.

## 1. Google Sheets offline (utama di lapangan, sinyal jelek)
File: `form-riset-emosi-logkar.xlsx`

1. Upload ke Google Drive → klik kanan → **Open with → Google Sheets**.
2. Di HP: buka app **Google Sheets** → buka file → menu **⋮ → Make available offline**.
3. Buka sheet **FORM**. **1 baris = 1 supir = 1 item copy (K1–K16)**.
4. Pilih **Kode Item** → kolom "Copy / Istilah yang Diuji" terisi **otomatis** (VLOOKUP dari sheet DAFTAR COPY).
5. Kolom dropdown tinggal tap: Jenis Truk, Pengalaman, Rute, Bagian, Kode Item, Paham?, Emosi, Intensitas, Bahasa tubuh, Aksi, Tone.
6. Kolom teks bebas: Kata bingung, Pengganti alami, Verbatim, Solusi, Emotional Trigger, Mental State Dominan, Catatan.
7. Sheet **DAFTAR COPY** = referensi 16 item (copy existing + konteks + definisi buat peneliti). Jangan ketik di sini kecuali mau koreksi copy.
8. Sheet **REKAP** terisi otomatis (Paham?, Emosi, Tone, Kata Bingung — per Bagian). Jangan ketik di REKAP.
9. Sheet **PETUNJUK** berisi ringkasan cara pakai + rubrik + peta tone.

> Dropdown pilihan sudah tertanam di file. Kalau mau ubah pilihan, edit sheet FORM → Data → Data validation.

## 2. Google Form (online, otomatis → Sheets)
File: `buat-google-form.gs`

1. Buka https://script.new (akun Google kerja).
2. Paste seluruh isi file `.gs`, klik **Run → buatFormLogkar**, izinkan akses.
3. Buka **View → Logs** → muncul 3 URL:
   - **Edit URL** = buat kamu edit pertanyaan
   - **Isi URL** = buat supir isi sendiri (kirim / tempel ke QR)
   - **Sheets URL** = tempat jawaban terkumpul otomatis

> Catatan: di Google Form, kolom "Copy / Istilah yang Diuji" **tidak bisa auto-fill** (VLOOKUP tidak ada di Form). Pilih Kode Item (K1–K16) lalu salin copy-nya dari sheet DAFTAR COPY di file xlsx.

Cara buat QR untuk URL isi: buka Form → **Send** → ikon link → **Shorten URL** lalu copy; tempel ke pembuat QR (mis. qr-code-generator.com) → print dan tempel di pangkalan/gudang.

## Kapan pakai yang mana
| Kondisi | Pakai |
|---|---|
| Sinyal jelek / pangkalan terpencil | **Sheets offline** (researcher isi sendiri) |
| Ada sinyal, banyak supir sekaligus | **Google Form** (bagikan QR, supir isi sendiri) |
| Butuh rekam verbatim presisi | Tambah **rekaman audio** (voice memo) sebagai cadangan |
