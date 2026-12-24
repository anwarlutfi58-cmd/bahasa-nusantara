# Serah Terima Agen — Bahasa Nusantara

Disusun 24 Desember 2026 atas perintah Bos. Berkas ini pengait semua
agen yang mengerjakan Bahasa Nusantara, supaya saling berkait dan
saling bekerja sama, bukan berjalan sendiri-sendiri.

## Satu sumber kebenaran

Repo `anwarlutfi58-cmd/bahasa-nusantara` ini adalah satu-satunya
sumber kebenaran Bahasa Nusantara. Semua agen membaca dan menulis di
repo yang sama ini, bukan dari salinan zip. Zip hanya kiriman sesaat;
kalau isi zip dan isi repo berbeda, yang berlaku isi repo. Agen yang
baru memegang pekerjaan ini membaca berkas ini dulu, lalu
`ATURAN-BAHASA.md`, `README.md`, dan `CATATAN-RILIS.md`, sebelum
mengubah apa pun.

## Keadaan sekarang

- Aturan bahasa versi 0.9, 46 kata kunci sintaks, satu perintah satu
  baris, blok ditutup penutup bernama, pesan kesalahan Bahasa
  Indonesia menyebut baris dan perbaikannya.
- Badan aplikasi dan penyusunnya ditulis Bahasa Nusantara sendiri di
  pohon repo ini, tanpa Java, Kotlin, XML, atau Gradle. Benih CI
  masih cermin Python yang diselaraskan dengan penyusun Nusantara.
- Tanda tangan bersama PLA sudah terpasang di repo ini dan terbukti:
  rilis v0.8.19 terbit tanpa label uji dan sidik sertifikatnya cocok
  dengan kunci bersama PLA. Nilai rahasia tidak pernah ditulis di
  repo atau berkas ini.
- Uji coba di HP sudah Bos lakukan sendiri.

## Pembagian kekuatan dua jalur

Bahasa Nusantara tumbuh lewat dua jalur, dan keduanya berguna:

- Jalur repo ini: bahasa dan penyusun mandiri. Badan aplikasi dan
  penyusun ditulis Bahasa Nusantara, aturan bahasa satu untuk
  tampilan dan perintah, label TalkBack wajib tepat sekali. Kuatnya
  di kemandirian bahasa.
- Jalur zip lama 21 Desember 2026: kompiler Python, runtime asli
  bahasa C, mesin DSP, gema, crossover, equalizer, dan ratusan
  preset. Kuatnya di mesin suara dan runtime asli di HP. Lemahnya,
  kompiler dan runtime-nya belum ditulis Bahasa Nusantara sendiri.

## Arah gabungan

Bahasa dan penyusun resmi diambil dari repo ini. Mesin DSP dan
runtime asli dari jalur lama dimasukkan bertahap ke repo ini, satu
bagian sekali jalan, masing-masing dengan uji yang membuktikannya,
tanpa merusak aturan bahasa yang sudah beku. Tujuan akhirnya
aplikasi PLA dibangun dengan Bahasa Nusantara sebagai bahasa
utamanya, bukan lagi XML dan Java.

## Langkah gabungan yang sudah selesai

- Langkah pertama, 24 Desember 2026: mesin DSP dan gema jalur lama
  masuk repo ini sebagai referensi di `jalur-lama/dsp/`, berisi
  `dsp.c`, `dsp.h`, `gema.c`, `gema.h` apa adanya dari zip lama
  21 Desember 2026, dan `CATATAN.md` berisi asal-usul, sidik
  SHA-256, keadaan jujur, dan rencana pengaitannya. Berkas-berkas
  itu belum terhubung ke penyusun, belum dikompilasi CI, dan belum
  mengubah bunyi aplikasi apa pun. Daftar putih gerbang CI
  diperbarui sekalian supaya berkas serah terima ini dan folder
  referensi itu tidak membuat build merah.

## Langkah gabungan berikutnya

1. Masukkan uji tuan rumah `runtime/uji_dsp.c` jalur lama dan
   buktikan mesin DSP dan gema berbunyi benar di luar HP.
2. Kaitkan mesin itu ke kata `putarPCM`, lalu ke frasa equalizer
   (`pilih lagu` sampai `matikan suara global`), satu bagian
   sekali jalan dengan uji yang membuktikannya.
3. Tulis ulang bertahap menjadi kata dan runtime Nusantara
   sendiri; berkas C pensiun hanya sesudah penggantinya terbukti
   sama bunyinya.
4. Berikutnya crossover, equalizer, dan preset `.nus` jalur lama,
   lalu runtime asli, dengan cara yang sama.

## Yang belum selesai

- Unsur tampilan lanjutan seperti tanggal dan peta.
- Keserempakan dan pustaka besar.
- Bagian waktu dan suara di pustaka.
- Penyusun menyusun dirinya sendiri, editor membacakan struktur
  program.
- Aplikasi PLA yang dipakai Bos sehari-hari dibangun dengan
  Nusantara.

## Aturan kerja bersama

- Satu versi aturan beku. Kata kunci dan aturan bahasa tidak berubah
  diam-diam; perubahan kata kunci menaikkan versi aturan dan dicatat
  di `CATATAN-RILIS.md`.
- Uji kesetaraan wajib hijau sebelum rilis, supaya penyusun dan
  cerminnya tidak berpisah jalan.
- Label TalkBack tepat sekali: setiap nama dan label tampil dan
  terbaca satu kali, tidak dobel.
- Jangan mengubah yang sudah Bos uji di HP tanpa mencatat perubahan
  dan alasannya di `CATATAN-RILIS.md`.
- Setiap agen yang selesai bekerja memperbarui berkas ini bila
  keadaan berubah, supaya agen berikutnya melanjutkan, bukan
  mengulang dari awal.
