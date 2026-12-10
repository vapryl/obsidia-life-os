# Metode Rekap Pasca-Sesi — Riset Emosi + Voice & Tone Supir

> **Yang kamu punya setelah lapangan:** rekaman audio + lembar tick emosi per supir.
> **Yang kamu butuh:** data terstruktur, detail per pertanyaan & konteks, siap ditarik jadi **Target Output**.
> Ini alur rekapnya — dikerjakan setelah semua sesi selesai.

**Alat:**
- 📊 **Google Sheet:** [Logkar — Rekap Ekstraksi Jawaban Supir](https://docs.google.com/spreadsheets/d/139OmINBCfROQhMgKvS4YArmHHbgc1TUTp83qCaLYP8U/edit) — tab `EKSTRAKSI` (isi) + `PETUNJUK`.
- Arsip: [[template-ekstraksi.csv]]

---

## Alur rekap

### 🌙 Malamnya (di rumah, ±10 menit) — jangan ditunda
1. **Label audio:** `S01_2026-09-18.m4a`, `S02_…` — samakan dengan urutan lembar tick.
2. **Foto/scan lembar tick** tiap supir → 1 folder bareng file audio.
3. **Backup ke cloud** (Drive).
4. Tulis hal yang kamu ingat tapi nggak kekejar dicatat (`S01 = Pak X, K3 dia bilang …`).

### ☀️ Besoknya di kantor

**Step 1 — Transkripsi (pakai mesin, jangan manual).**
Dengar ulang 10× audio 22 menit = ~4 jam. Pakai Whisper:
```bash
whisper S01_2026-09-18.m4a --model medium --language id --output_format txt
```
→ 22 menit audio ≈ 1–2 menit proses.

**Step 2 — Ekstraksi per supir (±15–20 mnt/supir).**
Buka tab `EKSTRAKSI`. Isi **1 kolom per supir** sambil baca transkrip + cek lembar tick. Urutnya sudah sama dengan alur wawancara — jalan dari atas ke bawah.
- Baris `tick` → pindahkan kode + intensitas dari lembar (mis. `F/3`, `B/2`).
- Baris `jawaban` → ringkas/verbatim.

**Step 3 — QC (±5 mnt/supir).**
Pastikan 75 baris terisi. Yang kosong tandai `ga dijawab` — itu tetap temuan.

**Step 4 — Baru agregasi.**
Setelah semua supir → [[template-rekap-agregat.md]], metodenya di [[cara-rangkum-data-jadi-output.md]].

---

## Format: 1 kolom = 1 supir

75 baris = 5 Fase 0 + 5 Fase 1 + 15 tick + 49 Fase 2 + 1 Fase 3.

| Kolom | Isi |
|---|---|
| `fase` | 0–3 |
| `kode` | K1–K15 (atau `-` untuk Fase 0/1/3) |
| `prioritas` | 🔴 / 🟡 / 🟢 |
| `tipe` | `tick` (emosi per konteks) atau `jawaban` (per pertanyaan) |
| `no_tanya` | nomor pertanyaan dalam konteks itu |
| `pertanyaan` | teks pertanyaan (sudah terisi) |
| `jenis_data` | kategori data (lihat peta di bawah) |
| `tarikan_output` | field output tujuan (sudah terisi) |
| `SUPIR-01…05` | **isi jawaban per supir** (tambah kolom kalau supir >5) |
| `catatan` | non-verbal: bahasa tubuh, nada, keraguan |

**Kedalaman per jenis data** (biar hemat tenaga):

| jenis_data | Cukup diisi |
|---|---|
| `pemahaman`, `motivasi`, `aksi` | 1 kalimat / `Ya·Sebagian·Tidak` + alasan singkat |
| **`pikiran_buruk`** | **verbatim** (→ reassurance copy) |
| **`tes_teman`** | **verbatim** (→ tone + empathy copy) |
| **`kata_pengganti`** | **kata/kalimat asli** (→ glossary) |
| **`ekspektasi`** | **verbatim** (→ gap ekspektasi) |
| `emosi` (tick) | kode + intensitas dari lembar |

---

## Peta: jenis_data → output

| `jenis_data` | Dari (kode) | `tarikan_output` | Dipakai untuk |
|---|---|---|---|
| `identitas` | Fase 0 | Segmen persona | Persona dasar (mis. long-haul) |
| `mental_state` | Fase 1 (Q1, Q2, Q5) | **Mental State Dominan** | Persona emosional |
| `emotional_trigger` | Fase 1 (Q3, Q4) | **Emotional Trigger** | Pemicu emosi persona |
| `emosi` (tick) | Fase 2 (K1–K15) | **Bukti + Prioritas** | Konteks mana yang paling menyakitkan |
| `pemahaman` / `pemahaman_istilah` | K1, K2, K3, K4, K5, K6, K9, K11, K13, K14, K15 | Validasi kejelasan | Copy mana yang harus diperjelas |
| `aksi` / `aksi_pilihan` | K1, K3, K6 | Validasi kejelasan | Kejelasan langkah & tombol |
| `kebutuhan_kejelasan` | K2 | Validasi kejelasan | Apa yang supir butuh biar paham |
| `ekspektasi` | K7, K9, K10, K11, K14 | **Gap ekspektasi** | Nyangka vs realita |
| `motivasi` | K7, K8 | Validasi kejelasan | Mau/males tekan |
| `trust` | K7 | **Sinyal kepercayaan** | Copy gamifikasi jujur vs gimmick |
| `kata_pengganti` / `_rasa` / `_info` | K5, K12, K13 | **Glossary / copy rule** | Kata ganti alami supir |
| `pikiran_buruk` | K3, K4, K6 | **Reassurance content** | Apa yang harus ditenangkan |
| `tes_teman` | K3, K4, K6 | **Tone & Voice + empathy copy** | Kata & tone alami supir |
| `blind_spot` | Fase 3 | Backlog revisi | Copy di luar 15 konteks |

---

## Aturan pengisian

- **Verbatim dulu, tafsir belakangan.** Kolom jawaban = kata supir. Tafsiran taruh di catatan analisis terpisah.
- **Kalau "ga ada"** di Fase 3 → isi `ga ada`, itu data valid.
- **Satu supir satu kolom.** Jangan gabung dua supir.
- **Simpan rekaman** minimal sampai analisis selesai.
- Detail perangkuman ada di [[cara-rangkum-data-jadi-output.md]] (alur **Kode → Kutipan → Keputusan**).
