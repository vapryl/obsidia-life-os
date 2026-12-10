---
tags: [project, logkar, research, ux-writing]
---

# 🚚 Logkar Driver — Riset Emosi + Voice & Tone Supir

> Tujuan: menggali **reaksi emosi supir** + **validasi copy/istilah** di app, untuk merumuskan ulang **user persona** dan **tone of voice**.

## Satu form gabungan (bukan form terpisah)
Semua sumber sudah dilebur jadi **1 set kolom** di `form-riset-emosi-logkar.xlsx`:
- **Guide riset PO (Google Doc)** → 4 emosi + pendekatan action-based & empathy
- **Google Sheets "Final Daftar Copy"** → 17 konteks (K1–K17), 3 bagian (pilihan kata / kalimat / istilah), 4 flow
- **Brand Voice & Tone Logkar** → kolom *Tone yang Dibutuhkan* (8 tone)
- **Brand Personality Logkar** → *Emotional Trigger* + *Mental State Dominan* (persona emosional)

## Pendekatan riset
Bukan tanya A/B copy + centang "paham/tidak paham" (bias "asal sopan" & jebakan "ya paham").
→ **Action-based & empathy inquiry**: uji reaksi + aksi alami, gali emosi. Copy diuji **satu-satu** (existing), bukan A/B.

## Fokus (flow + skenario)
| Flow | Skenario |
|---|---|
| F1 Unggah Foto Surat Jalan | S2 — Foto POD |
| F2 Mode Offline & perbarui data | S1 — Offline/sinyal |
| F3 Cek-In Harian | S4 — Poin/hadiah |
| F4 Tukar Hadiah Logkar Poin | S4 — Poin/hadiah |

## Emosi yang dipetakan
1. Tergesa-gesa (time pressure)
2. Khawatir/Cemas (anxiety/fear)
3. Bingung (confusion)
4. Senang/Skeptis (gamifikasi poin)

## Tone yang dipetakan (dari Brand Voice & Tone)
- **Accessible** → Concise, Clear
- **Competence** → Detailed, Informative, Accurate
- **Sincerity** → Warmth, Formal, Empathetic

## File
**Alat catat cepat (ke Google Sheets):**
- [[README.md|Cara pakai — pilih Sheets offline atau Google Form]]
- [[form-riset-emosi-logkar.xlsx|Google Sheets offline — SATU form gabungan (FORM + DAFTAR COPY + REKAP + PETUNJUK + CONTOH)]]
- [[buat-google-form.gs|Script pembuat Google Form (otomatis → Sheets)]]

**Lembar cetak (manual):**
- [[lembar-observasi-lapangan.md|Lembar Observasi Lapangan (Markdown)]]
- [[lembar-observasi-lapangan.html|Lembar Observasi (HTML — untuk cetak PDF)]]
- [[tabular-observasi.csv|Tabel Rekap (CSV → Google Sheets)]]

**Metode lapangan baru (voice + kertas):**
- [[panduan-wawancara.md|Panduan Wawancara — Fase 0–3 (guide utama: data diri, konteks persona, uji copy, tone)]]
- [[Target-Output-Peta-Data.md|Target Output & Peta Data → Output (revisi — tone pindah ke Fase 2 tes teman)]]
- [[daftar-pertanyaan-per-kode.md|Ringkasan Pertanyaan per Kode (Fase 2 — referensi cepat per kartu)]]
- [[kartu-stimulus.html|Kartu Stimulus (print HVS) — 17 layar mockup copy yang diuji]]
- [[lembar-catat-emosi.html|Lembar Catat Emosi (print) — ceklis ekspresi non-verbal per K1–K17]]

**Pencatatan & ekstraksi (rekap pasca-sesi):**
- 📊 [Google Sheet — Rekap Ekstraksi Jawaban Supir](https://docs.google.com/spreadsheets/d/139OmINBCfROQhMgKvS4YArmHHbgc1TUTp83qCaLYP8U/edit) — isi 1 kolom per supir
- [[template-ekstraksi.csv|Template Ekstraksi (arsip CSV) — detail PER PERTANYAAN (75 baris: 60 tanya + 15 tick)]]
- [[metode-pencatatan.md|Metode Rekap Pasca-Sesi — alur dari rekaman → data terstruktur]]

**Pengolahan data (setelah lapangan):**
- [[cara-rangkum-data-jadi-output.md|Cara Rangkum Data → Target Output — alur 3 lapis (Kode → Kutipan → Keputusan)]]
- [[template-kartu-supir.md|Template Kartu Supir (per orang — kutipan verbatim)]]
- [[template-rekap-agregat.md|Template Rekap Agregat (persona + Tone & Voice Matrix + backlog revisi)]]
- [[contoh-dummy-dari-jawaban-ke-kesimpulan.md|Contoh Dummy — dari jawaban supir → kesimpulan & persona (6 supir fiktif)]]

## Rubrik output
| Catatan lapangan | Jadi apa |
|---|---|
| Paham? = Sebagian/Tidak | Copy/istilah yang harus diganti / dijelaskan ulang |
| Emosi + intensitas | Mental State Dominan persona |
| Emotional Trigger | Pemicu emosi persona |
| Tone yang dibutuhkan | Tone Preference persona |
| Kata bikin bingung | Glossary / bahasa sehari-hari (tone) |
| Pengganti alami | Kandidat copy baru |
| Aksi yang disebut | Copy rule CTA (glanceability, max 2–3 kata) |
| Solusi diminta | Reassurance & empathy copy |
| Skeptis vs senang (poin) | Tone gamifikasi: lugas vs semangat |
