# 🔄 Cara Rangkum Data Supir → Target Output

> Jembatan antara **jawaban mentah supir di lapangan** dan **🎯 Target Output + 📊 Peta Data → Output** di [[panduan-wawancara.md]].
> Pertanyaan yang dijawab: *"jawaban-jawaban supir ini dirangkum gimana biar sampai ke target output?"*

---

## Masalah intinya

Satu sel kode emosi (`B`) itu **gejala**, bukan **keputusan**.
Target Output minta **keputusan**: segmen persona, mental state, prioritas revisi copy, reassurance content, Tone & Voice Matrix.

Jadi rangkuman **bukan** menghitung rata-rata kode. Rangkuman = **3 lapis**:

```
KODE (angka)      →      KUTIPAN (bukti)      →      KEPUTUSAN (output)
"7 dari 10 = B"        "Bingung, mana yang      "Ganti 'ketentuan' → 'syarat foto',
                        bener ya Pak?"           prioritas #1, tier 🔴"
```

> **Aturan mati:** tidak ada keputusan tanpa minimal 1 kutipan verbatim. Kalau cuma ada angka tanpa kutipan → tandai **"indikatif, belum bisa dipakai"**.

---

## ⚠️ PRASYARAT: seragamkan dulu penomoran K

| Sumber | Penomoran | Status |
|---|---|---|
| `lembar-catat-emosi.csv`, `buat-kartu-dan-form.py`, xlsx lama | **K1–K17** | ❌ usang |
| Dokumen wawancara terbaru (K1–K15) | **K1–K15** | ✅ pakai ini |

Beda yang paling berbahaya (item F4):
| Isi | Lama | Baru |
|---|---|---|
| Angka minus `-45.253` | K14 | **K13** |
| Tombol "Tukarkan" | K16 | **K14** |
| Tombol "Langsung Pakai Hadiah" | K17 | **K15** |
| Angka `4.195` & "Geser ke kiri" | K13, K15 | ❌ dihapus dari guide |

**Kalau tidak diseragamkan, data K13–K15 dari sesi lama akan tercampur dan kesimpulan jadi salah.**

### Tier prioritas resmi (dari dokumen)
| Tier | Kode | Jumlah | Kedalaman |
|---|---|---|---|
| 🔴 Tinggi | K2, K3, K4, K5, K6, K7, K9, K11, K12, K14 | 10 | tanya semua + probe |
| 🟡 Sedang | K1, K8, K10, K13 | 4 | 1–3 pertanyaan, tanpa probe |
| 🟢 Rendah | K15 | 1 | 1 pertanyaan |

> Catatan: `daftar-pertanyaan-per-kode.md` masih menandai **K10 = 🟢**, sedangkan dokumen utama menandai **K10 = 🟡**. Dokumen utama yang benar (angkanya cocok: 10/4/1 = ±15 menit).

---

## 🧱 Lapis 0 — Rapikan ≤24 jam setelah tiap sesi

1. **Transkrip** rekaman (Whisper / manual). Jangan tunggu semua sesi selesai — memori konteks hilang.
2. **Normalisasi ke bentuk lebar:** 1 baris = 1 supir, kolom `K1…K15` berisi 1 kode.
   Kalau form masih bentuk panjang (1 baris = 1 item), pivot dulu.
3. **Isi [[template-kartu-supir.md]]** (1 kartu per supir).
4. Tandai `?` (reaksi di luar 8 kode) — **jangan dibuang**, itu bahan blind spot.

Kode emosi: `F` Frustasi · `T` Takut/Cemas · `B` Bingung · `K` Kecewa · `L` Lega · `P` Penasaran · `S` Skeptis · `N` Netral · `?` Lainnya

---

## 🧱 Lapis 1 — Kartu Supir (per orang)

Lihat [[template-kartu-supir.md]]. Isinya: meta + Fase 1 + Fase 2 per K + Fase 3.
**Gunanya:** ini satu-satunya tempat kutipan verbatim hidup. Semua tabel agregat nanti hanya *merujuk* ke kartu ini.

---

## 🧱 Lapis 2 — Rekap Agregat (cross-supir)

Lihat [[template-rekap-agregat.md]] untuk tabel lengkapnya. Di Google Sheets:

**Cara tercepat = Pivot Table**
1. Blok data → **Insert → Pivot table**
2. Rows = `Kode` · Columns = `Emosi` · Values = `COUNTA(Emosi)`
3. Pindah ke sheet `REKAP`.

**Formula pembantu** (untuk 1 baris = 1 supir, kolom K di `B:K16`):

```gs
// n responden
=COUNTA(FORM!A2:A) - COUNTBLANK(FORM!A2:A)

// frekuensi emosi B untuk K1 (kolom C)
=COUNTIF(FORM!C2:C, "B")

// % paham untuk K2 (kolom D)
=COUNTIF(FORM!D2:D,"Ya") + 0.5*COUNTIF(FORM!D2:D,"Sebagian")

// emosi dominan (kalau 8 kolom tally ada di N:U)
=INDEX($N$1:$U$1, MATCH(MAX(N2:U2), N2:U2, 0))
```

**Skor Prioritas Revisi** (buat urutin backlog copy):

```
bobot emosi negatif:  T=3  F=3  B=2  K=2  S=1  P=0  L=0  N=0
skor = ( Σ bobot emosi negatif / n responden ) × bobot tier
bobot tier:  🔴=3   🟡=2   🟢=1
```

Contoh: K3 (🔴) dengan 7/10 supir bingung → `(7×2/10) × 3 = 4,2` → masuk backlog atas.

---

## 🧱 Lapis 3 — Konversi ke Target Output

Ini tabel inti. **Tiap baris Target Output = 1 bagian laporan.**

| Target Output (dokumen) | Sumber data | Cara olah | Bentuk akhir |
|---|---|---|---|
| **Fase 0** — Identitas supir | Kolom Nama, Nopol, Jenis truk, Pengalaman, Rute | Tabulasi + segmentasi | Tabel profil responden + definisi segmen |
| **Fase 1** — Mental state dominan | Jawaban "yang paling capek/dikhawatirkan" | Kode 8 emosi → modus + kumpulkan kutipan | `State: Cemas (T) — 6/10 supir · "takut telat, kena denda"` |
| **Fase 1** — Emotional trigger | Jawaban "kendala paling sering" | Frekuensi trigger + kutipan | Daftar trigger terurut |
| **Fase 1** — Kondisi lapangan | Jawaban sinyal/waktu/lingkungan | Catatan kualitatif | Paragraf konteks (dipakai utk realism skenario) |
| **Fase 2** — Reaksi emosi per konteks | Matriks `K1–K15` | Pivot K × emosi + intensitas | Tabel Emosi per K + emosi dominan |
| **Fase 2** — Pemahaman + ekspektasi aksi | K1, K2, K7–K15 (Paham? + "nyangka bakal apa") | Hitung % paham, inventaris gap | Tabel pemahaman + gap ekspektasi |
| **Fase 2** — Kata pengganti | K5, K12, K13 | Frekuensi usulan kata | Glossary + copy rule |
| **Fase 2** — Kebutuhan reassurance | probe K3/K4/K6 ("pikiran buruk") | Cluster ketakutan → tema | Reassurance content |
| **Fase 2** — Tone (tes teman) | tes teman K3/K4/K6 | Ekstrak pola kata & panjang kalimat | Tone & Voice + empathy copy |
| **Fase 3** — Blind spot | Pertanyaan penutup + catatan | Daftar tulisan di luar K1–K15 | Backlog revisi |
| **Semua** — Emotional & Behavioral Persona | Fase 0 + 1 + Fase 2 (emosi) | Gabung | Persona one-pager |
| **Semua** — Tone & Voice Matrix | Fase 2 (tone + reassurance) | Silang emosi × tujuan pesan | Matriks tone |

### Bentuk 5 sub-output Fase 2

**2a. Emosi per konteks → prioritas revisi**
| K | Prioritas | n | Emosi dominan | Intensitas | Skor | Arah revisi |
|---|---|---|---|---|---|---|
| K3 | 🔴 | 10 | B (7) | 4,1 | 4,2 | Sederhanakan "ketentuan" |
| K4 | 🔴 | 10 | L (6) | 3,2 | 1,8 | Aman, pertahankan |

**2b. Pemahaman + gap ekspektasi**
| K | % Paham | Yang dikira supir | Yang sebenarnya | Gap |
|---|---|---|---|---|
| K11 | 30% | "langsung pakai hadiah" | tukar poin dulu | 🔴 salah paham arah |

**2c. Glossary & copy rule**
| Istilah asli | Masalah | Pengganti terpilih | n | Keputusan |
|---|---|---|---|---|
| "Mode Offline" | tidak dipakai supir | "sinyal hilang" | 5/10 | ganti istilah |

**2d. Reassurance content**
| Ketakutan spesifik | n | Pesan penenang wajib |
|---|---|---|
| "laporan hilang" | 6 | "Data aman tersimpan di HP, terkirim otomatis saat sinyal ada" |

**2e. Tone & Voice (tes teman)**
| K | Kalimat asli ke teman | Pola | Draft empathy copy |
|---|---|---|---|
| K3 | "Tenang aja Bang, fotonya diulang aja, gak ilang" | sapaan + "aja" + jaminan tidak hilang | "Foto nggak hilang. Coba unggah ulang ya." |

### Bentuk Tone & Voice Matrix (output pamungkas)
| Emosi user | Tujuan pesan | Tone | Do | Don't | Contoh copy |
|---|---|---|---|---|---|
| Takut (T) | menenangkan | Empathetic + Clear | jaminan data aman | istilah teknis | "Data Bapak aman." |
| Bingung (B) | mengarahkan | Concise | 1 aksi per layar | paragraf panjang | "Unggah ulang foto." |
| Skeptis (S) | meyakinkan | Sincerity | tunjukkan bukti poin | hiperbola | "Poin langsung masuk." |

---

## ✅ Quality control sebelum laporan dianggap jadi

- [ ] Semua K sudah pakai penomoran **K1–K15** (bukan K1–K17)
- [ ] Tier prioritas sinkron dengan dokumen (K10 = 🟡)
- [ ] Tiap keputusan punya ≥1 **kutipan verbatim**
- [ ] Kutipan **tidak diparafrase** di output
- [ ] `n` ditulis di tiap tabel; **n < 5 → tandai "indikatif"**
- [ ] Long-haul vs short-haul **tidak digabung** tanpa dipisah
- [ ] Kode `?` dan jawaban "nggak nyambung" tetap dihitung sebagai temuan
- [ ] Observasi (fakta) dipisah dari interpretasi (tafsir peneliti)

---

## Alur singkat 1 halaman

```
SELESAI SESI
   ↓ transkrip + normalisasi K1–K15
KARTU SUPIR (per orang, ada kutipan)
   ↓ isi sel kode + kolom paham/kata/verbatim
REKAP AGREGAT (pivot K × emosi)
   ↓ hitung dominan, %, skor prioritas
LAPORAN (mirror tabel Target Output)
   ↓
Emotional & Behavioral Persona  +  Tone & Voice Matrix  +  Backlog Revisi Copy
```

---

## Terkait
- [[panduan-wawancara.md]] — guide wawancara Fase 0–3 (sumber 🎯 & 📊)
- [[Target-Output-Peta-Data.md]] — versi bersih 2 section tersebut
- [[daftar-pertanyaan-per-kode.md]] — referensi cepat pertanyaan per kartu
- [[template-kartu-supir.md]] — template per supir
- [[template-rekap-agregat.md]] — template tabel agregat + persona + tone matrix
