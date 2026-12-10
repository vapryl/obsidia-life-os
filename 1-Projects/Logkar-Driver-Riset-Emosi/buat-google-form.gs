/**
 * Buat Google Form "Riset Emosi + Voice & Tone Supir — Logkar Driver" + link ke Google Sheets respons.
 * SATU form gabungan: identitas + item copy (K1-K16) + pemahaman + emosi + aksi + tone + persona.
 * Cara pakai:
 * 1. Buka https://script.new (masuk pakai akun Google kerja kamu)
 * 2. Hapus isi default, paste seluruh kode ini
 * 3. Klik Run (ikon play), pilih fungsi "buatFormLogkar", izinkan akses
 * 4. Lihat log (View > Logs) untuk URL Form (edit & isi) dan URL Google Sheets respons
 *
 * Catatan: kolom "Copy / Istilah yang Diuji" di Google Form TIDAK bisa auto-fill (VLOOKUP).
 * Pakai pilihan Kode Item (K1-K16) + lihat sheet DAFTAR COPY di file xlsx untuk copy existing-nya.
 */
function buatFormLogkar() {
  var form = FormApp.create('Riset Emosi + Voice & Tone Supir — Logkar Driver');
  form.setDescription(
    'SATU form gabungan: guide riset PO (emosi & aksi) + PDF Voice & Tone (16 item K1-K16) + ' +
    'Brand Voice & Tone (tone) + Brand Personality (persona). 1 baris = 1 supir = 1 item copy. ' +
    'BUKAN A/B — hanya uji copy existing. Jangan tanya "paham/tidak paham" langsung.'
  );
  form.setCollectEmail(FormApp.CollectEmailType.DO_NOT_COLLECT);
  form.setAllowResponseEdits(true);
  form.setLimitOneResponsePerUser(false);

  // ---- Identitas ----
  form.addTextItem().setTitle('Nama/Sapaan Supir').setRequired(true);
  form.addTextItem().setTitle('No Polisi');
  form.addMultipleChoiceItem()
    .setTitle('Jenis Truk')
    .setChoiceValues(['Tronton', 'CDD', 'Fuso', 'Wingbox', 'Engkel', 'Trailer', 'Lainnya']);
  form.addMultipleChoiceItem()
    .setTitle('Pengalaman jadi Supir')
    .setChoiceValues(['<1 tahun', '1-3 tahun', '3-5 tahun', '>5 tahun']);
  form.addMultipleChoiceItem()
    .setTitle('Rute')
    .setChoiceValues(['Long-haul', 'Short-haul']);
  form.addDateItem().setTitle('Tanggal Wawancara');

  // ---- Item copy ----
  form.addMultipleChoiceItem()
    .setTitle('Bagian')
    .setChoiceValues(['Pilihan Kata', 'Pilihan Kalimat', 'Pemahaman Istilah'])
    .setRequired(true);
  var kode = [];
  for (var i = 1; i <= 16; i++) kode.push('K' + i);
  form.addMultipleChoiceItem()
    .setTitle('Kode Item (K1-K16 — lihat DAFTAR COPY di file xlsx)')
    .setChoiceValues(kode)
    .setRequired(true);
  form.addParagraphTextItem()
    .setTitle('Copy / Istilah yang Diuji (salin dari DAFTAR COPY)');

  // ---- Pemahaman (penilaian PENELITI, bukan tanya langsung) ----
  form.addMultipleChoiceItem()
    .setTitle('Paham? (penilaian peneliti setelah supir jelaskan pakai kata sendiri)')
    .setChoiceValues(['Ya', 'Sebagian', 'Tidak']);
  form.addTextItem().setTitle('Kata yang Bikin Bingung');
  form.addTextItem()
    .setTitle('Pengganti Alami dari Supir (kalau nggak cocok, supir biasanya bilang gimana?)');

  // ---- Emosi (dari guide PO) ----
  var emosi = ['Tergesa-gesa', 'Khawatir/Cemas', 'Bingung', 'Senang', 'Skeptis', 'Netral'];
  form.addMultipleChoiceItem().setTitle('Emosi Dominan yang Terlihat').setChoiceValues(emosi);
  form.addMultipleChoiceItem().setTitle('Emosi Kedua (opsional)').setChoiceValues(['-'].concat(emosi));
  form.addMultipleChoiceItem()
    .setTitle('Intensitas Emosi')
    .setChoiceValues(['1 ringan', '2 sedang', '3 berat']);
  form.addMultipleChoiceItem()
    .setTitle('Bahasa Tubuh / Nada Suara')
    .setChoiceValues(['Diam lama', 'Nada meninggi/buru', 'Melongo/garuk kepala', 'Ketawa/antusias', 'Lainnya']);

  // ---- Verbatim & aksi ----
  form.addParagraphTextItem().setTitle('Verbatim — apa persis yang diucapkan (1-2 kalimat)');
  form.addMultipleChoiceItem()
    .setTitle('Aksi yang Disebut (tanpa disuruh)')
    .setChoiceValues(['Pencet tombol benar', 'Pencet tombol salah', 'Telepon kantor/tanya teman', 'Diam/batal', 'Lainnya']);
  form.addTextItem().setTitle('Solusi / Kepastian yang Mereka Butuhkan');

  // ---- Tone & persona (dari Brand Voice & Tone + Brand Personality) ----
  var tone = ['Concise', 'Clear', 'Detailed', 'Informative', 'Accurate',
              'Warmth', 'Formal', 'Empathetic', 'Gabungan (catat di Catatan)'];
  form.addMultipleChoiceItem().setTitle('Tone yang Dibutuhkan (dari Brand Voice & Tone Logkar)').setChoiceValues(tone);
  form.addTextItem().setTitle('Emotional Trigger (pemicu emosi, mis. "pesan error tanpa solusi")');
  form.addTextItem().setTitle('Mental State Dominan (ringkasan 1 frasa, mis. "cemas ringan soal gaji")');

  form.addParagraphTextItem().setTitle('Catatan Peneliti');

  // ---- Link ke Google Sheets ----
  var ss = SpreadsheetApp.create('Respons — Riset Emosi + Voice & Tone Logkar');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());

  Logger.log('=== FORM EDIT URL (buat kamu edit) ===');
  Logger.log(form.getEditUrl());
  Logger.log('=== FORM ISI URL (buat supir / scan QR) ===');
  Logger.log(form.shortenFormUrl(form.getPublishedUrl()));
  Logger.log('=== GOOGLE SHEETS RESPONS ===');
  Logger.log(ss.getUrl());
}
