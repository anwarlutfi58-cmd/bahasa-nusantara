# PLA Bahasa

Nama kerja aplikasi uji bahasa pemrograman kita sendiri. Nama resmi
bahasanya belum ditentukan Bos rasa.

Tahap pertama ini mengikuti strategi Bos: mesinnya meniru pola
penafsir pohon yang terbukti, aturan bahasanya identitas kita.
Bahasa dirancang dari telinga tunanetra Indonesia:

- kata Indonesia, bukan simbol;
- operator berupa kata;
- satu perintah satu baris;
- blok ditutup penutup bernama, misalnya `selesai jika`;
- tanpa titik koma dan tanpa indentasi bermakna;
- 24 kata kunci sintaks pada aturan 0.1;
- pesan kesalahan berbahasa Indonesia, menyebut baris dan perbaikan;
- program berjalan penuh di HP tanpa internet.

Contoh:

```text
fungsi hitungTotal harga ongkir
    kembali harga tambah ongkir
selesai fungsi
buat harga sama dengan 5000
tetap ongkir sama dengan 2000
ucapkan hitungTotal harga ongkir
```

Aplikasi menyediakan 10 program contoh, editor, daftar kata kunci,
bantuan, keluaran yang ditampilkan dan dibacakan, serta dialog untuk
perintah `tanya`.

Aturan lengkap ada di [ATURAN-BAHASA.md](ATURAN-BAHASA.md).

## Keadaan tanda tangan

Repo baru ini belum tentu memiliki secret kunci bersama PLA.
Workflow memeriksa empat secret `PLA_KEYSTORE_*`:

- bila lengkap, APK rilis ditandatangani kunci bersama dan sidik
  jarinya diverifikasi;
- bila belum ada, workflow membuat APK uji bertanda tangan debug
  Android dan menyebutnya terus terang pada catatan rilis;
- bila hanya sebagian, build gagal supaya tidak ada tanda tangan
  setengah-setengah.

Aplikasi uji ini belum dimasukkan ke katalog PLA Store. Bos menilai
dulu apakah aplikasi ini perlu dibuat dan dilanjutkan.
