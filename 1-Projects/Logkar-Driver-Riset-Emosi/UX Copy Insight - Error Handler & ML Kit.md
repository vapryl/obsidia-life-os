---
tags: [logkar, ux-writing, error-handler, ml-kit, insight]
---

# UX Copy Insight: Error Handler Unggah Foto & ML Kit

> Catatan kerja Logkar Driver — dipisah dari learning roadmap (`3-Resources`).

## Konteks

- Panduan (sebelum foto) dibuat sesuai ekspektasi PO: foto "terbaca jelas, tidak buram, tidak terpotong".
- Kemudian ditambah validasi **Google ML Kit**. Dev tidak bisa memenuhi ekspektasi tim product → kompromi: yang penting foto **dokumen** bisa terunggah (bahkan dokumen non-surat jalan tetap lolos), demi fleksibilitas karena kalau dikaku-kan malah sering gagal meski sudah foto surat jalan.
- Akibatnya error handler jadi vague: *"foto harus sesuai ketentuan"*.

## Diagnosis: kontrak yang nggak nyambung

| Lapisan | Isi | Masalah |
|---|---|---|
| Panduan (janji ke user) | "terbaca jelas, tidak buram, tidak terpotong" | over-promise |
| Sistem (ML Kit) | cuma cek "ada dokumen terdeteksi atau nggak" | under-enforce |
| Error | "tidak sesuai ketentuan" | vague (efek samping) |

Kata **"ketentuan"** menunjuk ke aturan yang sebenernya nggak ada di kode.

## Prinsip

> **Error copy cuma boleh ngakuin apa yang SISTEM beneran cek — bukan apa yang kita harapkan.**

Kalau ML Kit cuma cek "ada dokumen / nggak":
- ❌ "bukan foto surat jalan" → nggak dicek sistem
- ❌ "sesuai ketentuan" → aturan yang nggak ada
- ✅ "tidak terdeteksi sebagai dokumen" → akurat

## Copy rekomendasi

**Error:**
> **Title:** Foto tidak terbaca
> **Body:** Sistem tidak mendeteksi dokumen di foto ini. Pastikan dokumen terlihat penuh dan pencahayaan cukup, lalu unggah ulang.

**Panduan (re-align, jangan over-promise):**
> "Pastikan seluruh dokumen terlihat di kamera. Gunakan pencahayaan yang cukup."
> *(Tips "tidak buram/terpotong" boleh tetap ada sebagai saran biar hasil bagus, tapi bukan "ketentuan" yang kalau dilanggar ditolak sistem.)*

## Playbook buat situasi serupa

1. Sebelum nulis error, tanya developer: *"list semua kondisi yang bikin gagal unggah"*.
2. Petakan tiap kondisi → penyebab → aksi user.
3. Samakan panduan & error — jangan panduan janji A, error nyalahin B.
4. Escalate gap ke PO/PM: *"panduan janji kualitas foto, sistem cuma cek deteksi dokumen — mau align ke mana?"*

## Catatan product debt

"Flexible dulu" = product debt yang sah jangka pendek, tapi harus ditandai: kalau nanti diperketat (harus surat jalan beneran), **error + panduan + validasi** harus dirombak barengan.
