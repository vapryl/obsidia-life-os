# Contoh Dummy — Dari Jawaban Supir → Kesimpulan & Persona

> **Data karangan (6 supir)** buat memperagakan alurnya ([[cara-rangkum-data-jadi-output.md]]).
> Angka & kutipan fiktif, tapi **cara olahnya persis seperti data asli**.
> Kode: `F` Frustasi · `T` Takut · `B` Bingung · `K` Kecewa · `L` Lega · `P` Penasaran · `S` Skeptis · `N` Netral

---

## A. Data mentah — hasil rekap di Sheet

### Fase 0 — Identitas
| | S01 | S02 | S03 | S04 | S05 | S06 |
|---|---|---|---|---|---|---|
| Nama | Budi | Andi | Slamet | Joko | Hadi | Rudi |
| Truk | Tronton | CDD | Fuso | CDD | Tronton | Fuso |
| Pengalaman | 8 th | 3 th | 12 th | 2 th | 15 th | 5 th |
| **Rute** | **long** | **short** | **long** | **short** | **long** | **short** |

### Fase 1 — Mental state & Emotional trigger (kutipan pilihan)
| # | Kutipan | Calon state | Calon trigger |
|---|---|---|---|
| S01 | "paling takut laporan hilang pas sinyal jelek" | T (cemas) | sinyal hilang |
| S02 | "dikejar setoran, takut telat" | T (cemas) | waktu/telat |
| S03 | "takut data ilang, nanti harus ulang" | T (cemas) | data hilang |
| S04 | "buru-buru, gak paham tombolnya" | B (bingung) | istilah/tombol |
| S05 | "takut telat, kena denda" | T (cemas) | waktu/telat |
| S06 | "sering gak ngerti istilahnya" | B (bingung) | istilah |

### Fase 2 — Tick emosi K1–K15
| Kode | S01<br>(long) | S02<br>(short) | S03<br>(long) | S04<br>(short) | S05<br>(long) | S06<br>(short) | Dominan |
|---|---|---|---|---|---|---|---|
| K1 | N | N | N | B | N | N | N (5) |
| K2 | B | B | B | B | T | B | B (5) |
| K3 | B | B | T | B | T | B | B (4) |
| K4 | T | L | T | L | T | L | **T/L (3–3)** ⚠️ |
| K5 | B | B | B | B | B | B | B (6) |
| K6 | T | F | T | F | T | F | **T/F (3–3)** ⚠️ |
| K7 | P | P | S | P | S | P | P (4) |
| K8 | N | N | N | B | N | N | N (5) |
| K9 | B | B | B | B | B | B | B (6) |
| K10 | B | B | B | B | B | B | B (6) |
| K11 | B | B | B | B | B | B | B (6) |
| K12 | B | B | B | B | B | B | B (6) |
| K13 | K | K | K | B | K | B | K (4) |
| K14 | B | B | K | B | B | B | B (5) |
| K15 | N | N | N | B | N | N | N (5) |

> ⚠️ **K4 & K6 seri.** Jangan buru-buru "dianggap netral" — seri itu justru **petunjuk ada 2 kelompok**. Ternyata: **long-haul = T (takut data)**, **short-haul = L/F (lega soal offline, frustasi soal waktu)**.

### Jawaban verbatim pilihan (contoh 4 konteks)
| K | Label | S01 (long) | S02 (short) |
|---|---|---|---|
| K3 | Pikiran buruk saat gagal | "takut fotonya ilang, nanti gak bisa kirim" | "takut diomelin mandor" |
| K4 | Cemas laporan hilang | "iya takut laporan gak keirim" | "engga, nanti keirim sendiri kan?" |
| K11 | Langsung tukar atau ada proses | "nyangkanya langsung dapet hadiah" | "kira-kira langsung kepakai" |
| K13 | Arti angka minus | "berarti kurang sekian poin" | "belum cukup poin ya?" |
| K5 | Istilah ke teman | "bilangnya sinyal hilang" | "gak ada internet" |
| K3 | Kalimat ke teman (tes teman) | "Tenang Bang, fotonya diulang aja, gak ilang kok" | "Santai, ulang aja fotonya" |

---

## B. Langkah 1 — Prioritas revisi copy (dari tick)

**Rumus:** `skor = (Σ bobot emosi negatif / n) × bobot tier`
bobot: `T,F=3 · B,K=2 · S=1 · P,L,N=0` · tier: `🔴=3 🟡=2 🟢=1` · n=6
> `S=1` karena skeptis soal poin **nggak menghambat tugas inti** (kirim barang tetap jalan) — beda dengan `B` (bingung) yang bikin salah tekan.

| K | Tier | Emosi dominan | Σ bobot | Skor | Urutan |
|---|---|---|---|---|---|
| **K6** | 🔴 | T(3) F(3) | 18 | **9,0** | 1 |
| **K3** | 🔴 | B(4) T(2) | 14 | **7,0** | 2 |
| **K2** | 🔴 | B(5) T(1) | 13 | **6,5** | 3 |
| K5, K9, K11, K12, K14 | 🔴 | B(6) | 12 | **6,0** | 4 |
| K4 | 🔴 | T(3) L(3) | 9 | 4,5 | 5 |
| K10, K13 | 🟡 | B/K | 12 | 4,0 | 6 |
| K7 | 🔴 | P(4) S(2) | 2 | 1,0 | 7 |
| K1, K8 | 🟡 | N(5) | 2 | 0,67 | 8 |
| K15 | 🟢 | N(5) | 2 | 0,33 | 9 |

**Kesimpulan:** revisi paling urgent = **K6, K3, K2** (3 teratas).

---

## C. Langkah 2 — Output Fase 2 lainnya

### 2b. Pemahaman + Gap ekspektasi
| K | Yang dikira supir | Yang sebenarnya | Gap |
|---|---|---|---|
| K11 | "langsung dapet/pakai hadiah" | harus **tukar poin dulu** | 🔴 arah salah paham |
| K13 | "belum cukup poin" (4/6) | angka minus = **selisih** poin | 🟡 sebagian paham |
| K14 | "langsung kepakai" | nukar poin dulu | 🔴 arah salah paham |

### 2c. Glossary & copy rule
| Istilah asli | Masalah | Pengganti supir | n | Keputusan |
|---|---|---|---|---|
| "Mode Offline" | supir gak pakai istilah ini | "sinyal hilang" (3), "gak ada internet" (2) | 5/6 | **Ganti → "Sinyal Hilang"** |
| "Pilihan Kado" | "kado" bikin mikir ulang tahun | pakai "hadiah" lebih jelas | 4/6 | **Ganti → "Pilihan Hadiah"** |
| angka "-45.253" | dibaca "belum cukup poin" | butuh label "Kurang X poin" | 4/6 | **Tambah label** |

### 2d. Reassurance content (dari `pikiran_buruk`)
| Ketakutan | n | Konteks | Pesan penenang wajib |
|---|---|---|---|
| data/laporan hilang | 4 | K4, K6 | "Data aman di HP, terkirim otomatis saat sinyal ada" |
| dituduh / disalahkan | 3 | K3, K6 | "Bukan salah Bapak" |
| repot mengulang | 3 | K3 | "Tinggal coba lagi, cepat" |

### 2e. Tone & Voice (dari `tes_teman`)
| K | Kalimat asli ke teman | Pola | Draft empathy copy |
|---|---|---|---|
| K3 | "Tenang Bang, fotonya diulang aja, gak ilang kok" | sapaan + "aja" + jaminan | "Foto nggak hilang. Coba unggah ulang ya." |
| K4 | "Gak usah panik, nanti keirim sendiri" | menenangkan + jaminan otomatis | "Sinyal hilang? Tenang, data terkirim otomatis." |
| K6 | "Santai, bukan salah kamu, tinggal pencet Coba Lagi" | "bukan salah" + 1 aksi | "Bukan salah Bapak. Tekan Coba Lagi." |

---

## D. Langkah 3 — Tentukan Persona

**Cek segmen:** apakah long-haul vs short-haul beda?
Lihat **K4 & K6 yang seri**:
- K4 → long-haul `T` (takut data), short-haul `L` (lega)
- K6 → long-haul `T` (takut), short-haul `F` (frustasi)
→ **BEDA.** Jadi **2 persona**.

### 🧍 Persona A — "Pak Jaga Data" (long-haul)
| Elemen | Isi |
|---|---|
| Konteks | Long-haul, pengalaman 8–15 th, tronton/fuso |
| Mental state | **Cemas (T)** |
| Trigger | Sinyal hilang, takut data/laporan hilang |
| Perilaku di app | Ragu saat offline, cari kepastian data aman |
| Kebutuhan | Jaminan data tersimpan & terkirim otomatis |
| Kutipan | *"paling takut laporan hilang pas sinyal jelek"* |
| Tone cocok | **Empathetic + Clear** — jaminan dulu, baru aksi |

### 🧍 Persona B — "Pak Dikejar Setoran" (short-haul)
| Elemen          | Isi                                                  |
| --------------- | ---------------------------------------------------- |
| Konteks         | Short-haul, pengalaman 2–5 th, CDD/fuso              |
| Mental state    | **Cemas (T) + Frustasi (F)**                         |
| Trigger         | Waktu/telat, tombol & istilah yang gak jelas         |
| Perilaku di app | Buru-buru, malas baca panjang, tebak-tebakan         |
| Kebutuhan       | Solusi cepat 1 langkah + kepastian gak telat         |
| Kutipan         | *"dikejar setoran, takut telat"*                     |
| Tone cocok      | **Concise + Warmth** — pendek, langsung, tetap ramah |

---

## E. Langkah 4 — Tone & Voice Matrix (output pamungkas)

| Emosi user | Tujuan pesan | Tone | Do | Don't | Contoh copy |
|---|---|---|---|---|---|
| Takut (T) | menenangkan | Empathetic + Clear | jaminan data aman dulu | istilah teknis | "Data Bapak aman." |
| Frustasi (F) | menurunkan beban | Warmth + Concise | 1 aksi per layar | kalimat panjang | "Tekan Coba Lagi." |
| Bingung (B) | mengarahkan | Concise | kata sehari-hari | "mode offline" | "Sinyal hilang. Data tetap aman." |
| Kecewa (K) | memulihkan harapan | Sincerity | tunjukkan cara | menyalahkan | "Kurang 45 poin lagi ya." |
| Skeptis (S) | membuktikan | Sincerity | tunjukkan bukti poin | hiperbola | "Poin langsung masuk." |

---

## F. Kesimpulan akhir (backlog revisi)

**Top 5 prioritas revisi copy:**

| # | K | Masalah | Usulan |
|---|---|---|---|
| 1 | **K6** | Salah paham + takut dituduh | "Bukan salah Bapak. Data terkirim otomatis. Tekan Coba Lagi." |
| 2 | **K3** | Kata "ketentuan" gak jelas + takut data ilang | "Foto belum sesuai. Nggak hilang — coba unggah ulang." |
| 3 | **K2** | Bingung bedain contoh foto bener/salah | Perjelas label "Benar/Salah" di contoh |
| 4 | **K11** | Ngira langsung dapet hadiah | "Tukar poin dulu, lalu pakai hadiahnya." |
| 5 | **K5** | Istilah "Mode Offline" gak dipakai supir | Ganti → "Sinyal Hilang" |

**Output pamungkas:**
1. **2 Persona** (Pak Jaga Data · Pak Dikejar Setoran)
2. **Tone & Voice Matrix** (tabel E)
3. **Backlog revisi** (tabel F)
