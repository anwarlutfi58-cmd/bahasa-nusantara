# Mesin DSP dan Gema Jalur Lama — Referensi

Folder ini langkah pertama penggabungan Bahasa Nusantara, dikerjakan
24 Desember 2026 atas kebebasan yang Bos berikan supaya semua agen
saling berkait.

## Asal-usul

Empat berkas di folder ini diambil apa adanya, tanpa diubah, dari
`Bahasa_Nusantara.zip` kiriman Bos 21 Desember 2026, jalur lama:

- `dsp.c` dan `dsp.h` dari `runtime/dsp.c` dan `runtime/dsp.h`:
  mesin DSP equalizer murni, deretan filter biquad peaking sampai
  64 band, pembatas lunak, bass panjang, crossover, potong
  frekuensi, mixer kiri-kanan, kompresor, spektrum, dan pengatur
  gema. Real-time aman: tanpa malloc, lock, maupun IO saat
  memproses sampel.
- `gema.c` dan `gema.h` dari `runtime/gema.c` dan `runtime/gema.h`:
  mesin gema satu garis tunda berumpan-balik per kanal dengan
  peredaman nada tinggi, tiga tap pantulan, waktu dan campuran
  diatur pengguna.

Sidik SHA-256 berkas asal saat dimasukkan:

- `dsp.c` 39200 byte:
  `2fe1b578708d8485ef183bd639d5d40eabbb6b6be7bfa7c41f22641c82a5bb97`
- `dsp.h` 9833 byte:
  `ff59e5074d7902bb91f5ae4d4c54dfc265cb34df79a847e439f6206edd3bb0b7`
- `gema.c` 5206 byte:
  `918a97b79a42ffed28fd3ae407043cc5da42170a2de2a7bbd59555ca65d0d48f`
- `gema.h` 1593 byte:
  `7290b58a6abdc61bc24a1168d02833f0cc612dccec522367abc955285a72bd53`

## Keadaan jujur

Berkas-berkas ini referensi di dalam repo resmi, supaya semua agen
membaca mesin yang sama. Mereka BELUM terhubung ke penyusun
Nusantara, belum dikompilasi CI sebagai bagian aplikasi, dan belum
mengubah bunyi aplikasi apa pun. Build yang hijau tidak diubah
oleh langkah ini.

Langkah kedua, 24 Desember 2026: uji tuan rumah `uji_dsp.c`
(apa adanya dari `runtime/uji_dsp.c` zip lama) masuk folder ini
dan dijalankan sungguhan di komputer melawan mesin di atas.
Hasilnya semua lulus, 0 kegagalan, dengan bukti angka di
`HASIL-UJI.md`. Itu bukti mesin berbunyi benar di luar HP,
bukan penilaian kualitas suara di HP Bos.

## Rencana pengaitan ke kata suara Nusantara

1. Uji tuan rumah: SELESAI 24 Desember 2026, lihat `HASIL-UJI.md`.
2. Kaitkan ke kata `putarPCM`: blok PCM buatan program Nusantara
   dilewatkan `nus_dsp_proses()` sebelum berbunyi, supaya equalizer
   dan gema bekerja pada suara sintesis mandiri.
3. Kaitkan ke frasa equalizer (`pilih lagu` sampai
   `matikan suara global`): pengaturan band, crossover, dan gema
   dari frasa itu diterjemahkan ke `nus_dsp_atur_band()`,
   `nus_dsp_atur_crossover()`, dan `nus_dsp_atur_gema()`.
4. Sesudah terbukti, tulis ulang bertahap menjadi kata dan runtime
   Nusantara sendiri, satu bagian sekali jalan, masing-masing
   dengan uji kesetaraan. Berkas C ini pensiun hanya sesudah
   penggantinya terbukti sama bunyinya.
5. Berikutnya dari jalur lama: crossover, equalizer, dan preset
   `.nus`, lalu runtime asli, dengan cara yang sama.
