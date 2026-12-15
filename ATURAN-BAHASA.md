# Aturan Bahasa Nusantara 0.1

Nama resmi bahasa ini Nusantara, diputuskan Bos rasa pada
15 Desember 2026. Dokumen ini membekukan aturan tahap pertama
supaya program contoh, penafsir, dan uji otomatis memakai aturan
yang sama.

## Aturan tetap Bos rasa

- Bahasa Nusantara adalah satu bahasa untuk semuanya, tampilan
  dan perintah, menggantikan dua bahasa XML dan Java yang selama
  ini dipakai.
- Kata-katanya Bahasa Indonesia dan ramah TalkBack.
- Satu perintah satu baris.
- Blok ditutup penutup bernama.
- Pesan kesalahan berbahasa Indonesia.
- Nama Nusantara dipakai di repo, aplikasi uji, dan semua
  dokumennya.
- Keamanan ditanam sejak awal.
- Tujuan akhirnya aplikasi PLA dibangun dengan Bahasa Nusantara.
- Pelajari hingga profesional, jangan sampai kalah dengan Java,
  XML, HTML, ataupun yang terbaru. Perbandingan jujur dan peta
  jalannya ada di PERBANDINGAN.md.

## Prinsip

1. Kata, bukan simbol, untuk struktur dan operator.
2. Satu perintah satu baris.
3. Blok ditutup penutup bernama: `selesai jika`, `selesai ulangi`,
   atau `selesai fungsi`.
4. Indentasi hanya membantu mata; artinya tidak bergantung spasi.
5. Tanpa titik koma.
6. Kesalahan berbahasa Indonesia, menyebut baris dan perbaikan.

## Kata kunci

Aturan 0.1 memakai 24 kata kunci sintaks:

`buat`, `tetap`, `jika`, `kalau tidak`, `selesai`, `ulangi`, `kali`,
`selama`, `untuk setiap`, `dalam`, `fungsi`, `kembali`, `ucapkan`,
`tanya`, `dan`, `atau`, `bukan`, `tambah`, `kurang`, `bagi`,
`sama dengan`, `lebih dari`, `kurang dari`, `daftar`.

Frasa seperti `kalau tidak` dan `sama dengan` adalah satu kata kunci
utuh. Nilai bawaan `benar`, `salah`, dan `kosong` selalu tersedia.

## Nilai

- Angka: `5000`, `3,14`
- Teks: `"Halo"`
- Benar salah: `benar`, `salah`
- Kosong: `kosong`
- Daftar: `daftar "beras", "gula", "kopi"`
- Fungsi buatan sendiri dan fungsi bawaan

Nomor isi daftar dimulai dari 1.

## Membuat dan mengubah nilai

```text
buat harga sama dengan 5000
tetap ongkir sama dengan 2000
buat harga sama dengan harga tambah 1000
```

`buat` membuat nilai baru atau mengubah nilai lama. `tetap` membuat
nilai yang tidak bisa diubah.

## Pilihan

```text
jika harga lebih dari 10000
    ucapkan "gratis ongkir"
kalau tidak
    ucapkan harga tambah ongkir
selesai jika
```

Syarat harus `benar` atau `salah`. Perbandingan memakai
`sama dengan`, `lebih dari`, dan `kurang dari`. Gabungan syarat
memakai `dan`, `atau`, dan `bukan`.

## Pengulangan

```text
ulangi 3 kali
    ucapkan "halo"
selesai ulangi
```

```text
buat nomor sama dengan 1
ulangi selama nomor kurang dari 6
    ucapkan nomor
    buat nomor sama dengan nomor tambah 1
selesai ulangi
```

```text
buat belanja sama dengan daftar "beras", "gula"
untuk setiap barang dalam belanja
    ucapkan barang
selesai ulangi
```

## Fungsi

```text
fungsi hitungTotal harga ongkir
    kembali harga tambah ongkir
selesai fungsi
ucapkan hitungTotal 5000 2000
```

Panggilan fungsi tidak memakai kurung. Masukan adalah nilai sederhana
berurutan. Ungkapan hitung sebagai masukan dibungkus kurung biasa:

```text
ucapkan hitungTotal (5000 tambah 1000) 2000
```

Fungsi boleh memanggil dirinya sendiri. Nilai di dalam fungsi tidak
mengubah nilai luar yang namanya sama, kecuali nilai luar itu memang
dibaca saja.

## Bertanya dan mengucapkan

```text
buat nama sama dengan tanya "Siapa nama Bos"
ucapkan "Halo, " tambah nama
```

Jawaban `tanya` berupa teks. Ubah menjadi angka dengan `angka`:

```text
buat tebakan sama dengan angka (tanya "Tebak angka")
```

## Hitung

Operator hitung adalah `tambah`, `kurang`, `kali`, dan `bagi`.
`kali` dan `bagi` dihitung sebelum `tambah` dan `kurang`. Kurung
biasa mengubah urutan.

Sisa pembagian memakai fungsi `sisaBagi`.

## Fungsi bawaan

- `panjang nilai`
- `ambil daftar nomor`
- `tambahKe daftar nilai`
- `ubahIsi daftar nomor nilai`
- `hapusIsi daftar nomor`
- `sisaBagi angka pembagi`
- `acak bawah atas`
- `angka teks`
- `teks nilai`
- `bulatkan nilai` atau `bulatkan nilai digit`
- `rupiah nilai`
- `hurufBesar teks`
- `hurufKecil teks`
- `gabung daftar` atau `gabung daftar pemisah`
- `jenis nilai`
- `akar nilai`
- `pangkat nilai pangkat`

## Catatan

Baris yang diawali `catatan` adalah penjelasan dan tidak dijalankan.

```text
catatan Ini penjelasan untuk manusia
ucapkan "Halo"
```

## Keamanan jalan

Penafsir membatasi jumlah langkah, kedalaman panggilan fungsi, dan
waktu jalan. Pengulangan tanpa akhir dihentikan dengan pesan
berbahasa Indonesia. Aplikasi juga menyediakan tombol hentikan.
