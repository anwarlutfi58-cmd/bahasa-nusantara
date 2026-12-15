# Nusantara

Bahasa Nusantara adalah bahasa pemrograman buatan kita sendiri.
Nama resmi Nusantara diputuskan Bos rasa pada 15 Desember 2026.

## Aturan tetap Bos rasa

- Bahasa Nusantara adalah satu bahasa untuk semuanya, tampilan
  dan perintah, menggantikan dua bahasa XML dan Java yang selama
  ini dipakai.
- Kata-katanya Bahasa Indonesia dan ramah TalkBack.
- Satu perintah satu baris.
- Blok ditutup penutup bernama, misalnya `selesai jika`.
- Pesan kesalahan berbahasa Indonesia, menyebut baris dan
  perbaikannya.
- Nama Nusantara dipakai di repo, aplikasi uji, dan semua
  dokumennya.
- Keamanan ditanam sejak awal.
- Tujuan akhirnya aplikasi PLA dibangun dengan Bahasa Nusantara.
- Pelajari hingga profesional, jangan sampai kalah dengan Java,
  XML, HTML, ataupun yang terbaru.

Tahap pertama ini mengikuti strategi Bos: mesinnya meniru pola
penafsir pohon yang terbukti, aturan bahasanya identitas kita.
Bahasa dirancang dari telinga tunanetra Indonesia:

- kata Indonesia, bukan simbol;
- operator berupa kata;
- tanpa titik koma dan tanpa indentasi bermakna;
- 24 kata kunci sintaks pada aturan 0.1;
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

Aplikasi uji Nusantara menyediakan 12 program contoh, editor,
daftar kata kunci, bantuan, keluaran yang ditampilkan dan
dibacakan, serta dialog untuk perintah `tanya`.

Aturan lengkap ada di [ATURAN-BAHASA.md](ATURAN-BAHASA.md).
Perbandingan jujur dengan Java, XML, HTML, dan bahasa antarmuka
terbaru, beserta peta jalan tahap berikutnya, ada di
[PERBANDINGAN.md](PERBANDINGAN.md).

## Keadaan tanda tangan

Repo ini belum tentu memiliki secret kunci bersama PLA.
Workflow memeriksa empat secret `PLA_KEYSTORE_*`:

- bila lengkap, APK rilis ditandatangani kunci bersama dan sidik
  jarinya diverifikasi;
- bila belum ada, workflow membuat APK uji bertanda tangan debug
  Android dan menyebutnya terus terang pada catatan rilis;
- bila hanya sebagian, build gagal supaya tidak ada tanda tangan
  setengah-setengah.

Aplikasi uji ini tidak dimasukkan ke katalog PLA Store.
