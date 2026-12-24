# Hasil Uji Mesin DSP dan Gema Jalur Lama

Langkah kedua penggabungan Bahasa Nusantara, dikerjakan
24 Desember 2026. Uji ini menjalankan mesinnya sungguhan di
komputer (bukan membaca string, bukan uji di HP Bos), memakai
`dsp.c`, `dsp.h`, `gema.c`, `gema.h` yang sudah masuk repo pada
langkah pertama, ditambah uji tuan rumah `uji_dsp.c` apa adanya
dari `runtime/uji_dsp.c` di `Bahasa_Nusantara.zip` kiriman Bos
21 Desember 2026 (39292 byte, sidik SHA-256
`a9018abd4ce0a8b5286a15a6bc857bd27b5904c4447c00f48bc235cb484b655d`).

Sebelum diuji, sidik git keempat berkas mesin di repo dicocokkan
dengan berkas zip lama dan cocok persis, jadi yang diuji memang
mesin yang sama dengan yang masuk repo.

## Cara menjalankan

Dari folder ini:

```text
gcc -O2 -std=c99 -Wall -Wextra -o uji_dsp uji_dsp.c dsp.c gema.c -lm
./uji_dsp
```

Kompilasi bersih tanpa peringatan. Program uji keluar dengan
kode 0 dan baris terakhir `SEMUA LULUS (0 kegagalan)`.
16 kelompok uji, semuanya lulus.

## Angka bukti terukur

- Equalizer tepat: band 796,2 Hz diatur +12 dB terukur
  +11,99 dB; diatur -12 dB terukur -12,01 dB; 0 dB terukur
  -0,005 dB (datar). Band tetangga 1261,9 Hz ikut +2,75 dB
  (wajar), band jauh 12619,1 Hz hanya +0,009 dB.
- Tidak pecah/clipping: 32 band semua +12 dB dengan noise
  stereo, puncak keluaran 0,9651 (di bawah 1,0), RMS 0,3202,
  tidak ada NaN. Diam masuk, diam keluar sesudah reset.
- Perubahan di tengah aliran tanpa klik: gain akhir +12,00 dB,
  lonjakan sampel saat berubah 0,0301 sebanding steady akhir
  0,0414.
- Kinerja: 10 detik audio stereo 48 kHz dengan 32 band aktif
  diproses dalam 902,6 ms di komputer ini, sekitar 11 kali
  lebih cepat dari real-time. Angka ini ukuran komputer,
  bukan janji kecepatan di HP.
- Bass panjang: nada 45 Hz pendek meninggalkan ekor RMS
  0,5-1,0 detik sesudah nada sebesar 0,0047 (pendek),
  0,0379 (sedang), 0,0816 (panjang), 0,1161 (sangat panjang);
  puncak tertahan 0,637-0,642. Ekor meluruh halus dari
  0,1469 ke 0,0542 sesudah 1 detik sampai 0,00284 di akhir,
  dan diam masuk tetap diam keluar (tidak berdengung).
  Harmonik ketiga ekor 45 Hz terukur 0,8 persen dari dasar.
- Spektrum: nada 1000 Hz terdeteksi di pita 1 kHz
  (level 0,154), nada 45 Hz di pita bass (level 0,326).
- Crossover: nada 40, 150, 1000, dan 8000 Hz masing-masing
  dominan di jalur Sub, Low, Mid, High yang benar. Semua
  jalur 0 keluar datar: RMS 0,3534 dari masuk 0,3536.
  Titik dan kemiringan pilihan pengguna terbukti mengubah
  hasil terukur.
- Potong frekuensi: potong bawah 60 Hz melemahkan nada
  30 Hz dari RMS 0,1414 menjadi 0,0283; potong atas 16 kHz
  melemahkan 18 kHz menjadi RMS 0,0481.
- Kompresor dan mixer: kompresor 4:1 menahan nada keras ke
  RMS 0,1531. Mixer kiri 100 kanan 0 menghasilkan RMS kiri
  0,1414 dan kanan 0,0000, jadi kiri-kanan terpisah dan
  tidak terbalik.
- 48 dan 64 band: gain terukur 12,00 dB pada keduanya.
  Equalizer kanal kiri +12 dB: RMS kiri 0,2815, kanan tetap
  datar 0,0707, jadi stereo tidak terbalik dan tidak bocor.
- Gema benar-benar menggema terukur: energi pantulan pada
  200 ms sebesar 22,62059 dan ulangan berikutnya pada 400 ms
  sebesar 0,58210 (ada dan lebih pelan), puncak 0,500,
  tidak clipping. Gema mati tidak meninggalkan ekor.
- Gema bawaan 150 ms/35 persen: pantulan 150-200 ms terukur
  6,63754 saat nyala dan 0,000000 saat mati. Pembatas akhir
  menahan gain 16 kali ke puncak 0,881.
- Gema dinyalakan/dimatikan di tengah aliran: ekor nyala
  terukur 6,84441, ekor mati 0,000000.
- Gain kompensasi: 1 kali RMS 0,0707, 2 kali RMS 0,1414.
  THD terukur 0,0000 persen pada kompensasi 150 dan
  0,2981 persen pada kompensasi 200, keluaran tetap besar
  dan tidak pecah.

## Keadaan jujur

Ini bukti mesin DSP dan gema berbunyi benar di luar HP.
Mesin ini masih referensi di folder `jalur-lama/dsp/`:
belum terhubung ke penyusun Nusantara, belum dikompilasi CI
sebagai bagian aplikasi, dan belum mengubah bunyi aplikasi
apa pun. Kualitas suara di HP Bos belum dinilai dari uji ini.

Langkah berikutnya: kaitkan mesin ini ke kata suara Nusantara
(`putarPCM`), lalu ke frasa equalizer, satu bagian sekali
jalan dengan uji yang membuktikannya.
