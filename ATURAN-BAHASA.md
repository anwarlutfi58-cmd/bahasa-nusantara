# Aturan Bahasa Nusantara 0.4

Nama resmi bahasa ini Nusantara, diputuskan Bos rasa pada
15 Desember 2026. Dokumen ini membekukan aturan tahap jenis nilai
supaya program contoh, penafsir, dan uji otomatis memakai aturan
yang sama. Aturan 0.2 menambah kata tampilan deklaratif di atas
kata perintah aturan 0.1. Aturan 0.3 menambah daftar dinamis
dari data, centang, pilih satu, dan pindah antar layar. Aturan
0.4 menambah jenis nilai yang diperiksa sebelum program berjalan.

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
2. Satu perintah satu baris, dan satu baris satu unsur tampilan.
3. Blok ditutup penutup bernama: `selesai jika`, `selesai ulangi`,
   `selesai fungsi`, atau `selesai layar`.
4. Indentasi hanya membantu mata; artinya tidak bergantung spasi.
5. Tanpa titik koma.
6. Kesalahan berbahasa Indonesia, menyebut baris dan perbaikan.

## Kata kunci

Aturan 0.4 memakai 39 kata kunci sintaks. Dua puluh empat kata
perintah aturan 0.1:

`buat`, `tetap`, `jika`, `kalau tidak`, `selesai`, `ulangi`, `kali`,
`selama`, `untuk setiap`, `dalam`, `fungsi`, `kembali`, `ucapkan`,
`tanya`, `dan`, `atau`, `bukan`, `tambah`, `kurang`, `bagi`,
`sama dengan`, `lebih dari`, `kurang dari`, `daftar`.

Delapan kata tampilan dan peristiwa aturan 0.2:

`layar`, `judul`, `tulisan`, `baris menu`, `isian`, `tombol`,
`ketuk`, `ubah`.

Lima kata keadaan lanjutan aturan 0.3:

`daftar menu`, `centang`, `pilih satu`, `buka`, `tutup`.

Dua kata jenis nilai aturan 0.4:

`berjenis`, `menghasilkan`.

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

## Jenis nilai

Jenis nilai diperiksa sebelum program berjalan. Jenis dinyatakan
dengan kata `berjenis` sesudah nama nilai:

```text
buat harga berjenis angka sama dengan 5000
tetap ongkir berjenis angka sama dengan 2000
buat belanja berjenis daftar teks sama dengan daftar "beras", "gula"
buat suaraAktif berjenis benar salah sama dengan benar
buat catatanTambahan berjenis teks atau kosong sama dengan kosong
```

Nama jenisnya: `angka`, `teks`, `benar salah`, `daftar` diikuti
jenis isinya seperti `daftar teks` dan `daftar angka`, `kosong`,
`fungsi`, dan `apa saja`. Tambahan `atau kosong` berarti nilai itu
boleh kosong; tanpa tambahan itu, kosong ditolak masuk, meniru
keamanan kosong Kotlin tanpa simbol tanda tanya.

Bila jenis tidak ditulis, jenis disimpulkan dari nilai awalnya dan
tetap dijaga, seperti Kotlin: `buat harga sama dengan 5000`
membuat harga berjenis angka, dan mengubahnya menjadi teks
ditolak sebelum program berjalan. Daftar kosong mengambil jenis
dari pernyataannya, misalnya `buat belanja berjenis daftar teks
sama dengan daftar`, lalu `tambahKe` hanya menerima teks. Daftar
yang isinya dicampur, misalnya teks dan angka, berjenis daftar
campuran dan tidak bisa menyamar menjadi daftar teks.

Pemeriksa juga menjaga: syarat `jika` dan `ulangi selama` harus
benar salah, jumlah `ulangi kali` harus angka, hitungan `kurang`,
`kali`, dan `bagi` harus angka, perbandingan `sama dengan` antara
dua jenis berbeda yang tidak akan pernah benar ditolak, isi
`untuk setiap` mengikuti jenis isi daftarnya, masukan dan hasil
fungsi bawaan, nilai keadaan layar harus teks, dan daftar menu
harus daftar teks. Isian dan pilih satu berjenis teks, centang
berjenis benar salah, dan masukan penangan ketuk berjenis teks.

Masukan fungsi lama tanpa `berjenis` diperlakukan apa saja supaya
program lama tetap berjalan. Begitu jenisnya dinyatakan atau bisa
disimpulkan, pemeriksa menjaganya. Kesalahan jenis berbahasa
Indonesia, menyebut baris dan perbaikannya, dan muncul pada
Periksa program sebelum program berjalan.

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

Masukan dan hasil fungsi bisa dinyatakan jenisnya. Masukan memakai
`berjenis` sesudah namanya, hasil memakai `menghasilkan` sesudah
masukan terakhir:

```text
fungsi hitungTotal harga berjenis angka ongkir berjenis angka menghasilkan angka
    kembali harga tambah ongkir
selesai fungsi
```

Panggilan dengan masukan salah jenis ditolak sebelum jalan.
`kembali` dengan nilai salah jenis ditolak. Fungsi yang dinyatakan
menghasilkan nilai bukan kosong wajib `kembali` pada setiap jalan;
bila hasilnya boleh kosong, nyatakan `menghasilkan angka atau
kosong`.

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

## Layar tampilan

Blok `layar` dibuka judul layarnya dan ditutup `selesai layar`.
Satu baris di dalamnya adalah satu unsur. Satu program boleh
memakai banyak layar sejak aturan 0.3, judul setiap layar wajib
berbeda, dan layar hanya ditulis di tingkat atas program. Layar
pertama adalah layar yang dibuka pertama.

```text
buat pilihan sama dengan "belum dipilih"
buat statusPesanan sama dengan "Belum ada pesanan"
layar "Warung Nusantara"
judul "Menu hari ini"
tulisan "Pilih menu, lalu isi nama pembeli."
baris menu "Nasi ayam" "Rp15.000" ketuk pilihMenu
baris menu "Teh manis" "Rp5.000" ketuk pilihMenu
isian namaPembeli "Nama pembeli"
tulisan statusPesanan
tombol "Pesan sekarang" ketuk pesanSekarang
selesai layar
fungsi pilihMenu menuDipilih
    ubah pilihan sama dengan menuDipilih
    ubah statusPesanan sama dengan "Dipilih " tambah menuDipilih
    ucapkan "Menu dipilih: " tambah menuDipilih
selesai fungsi
fungsi pesanSekarang
    ucapkan "Pesanan diterima untuk " tambah namaPembeli
selesai fungsi
```

Unsur layar:

- `judul` adalah judul kelompok, dibaca pembaca layar sebagai
  judul. Isinya teks tetap atau nama nilai keadaan.
- `tulisan` adalah tulisan penjelasan. Isinya teks tetap atau
  nama nilai keadaan; bila nama nilai, tulisan di layar berubah
  mengikuti nilai itu sesudah setiap ketukan.
- `baris menu` adalah baris menu seragam: judul, keterangan
  pilihan, lalu `ketuk` dan nama fungsi penangan. Keterangan
  boleh teks tetap atau nama nilai keadaan.
- `isian` adalah isian teks terikat nama nilai, dengan label
  tetap dan nilai awal pilihan. Ketikan pengguna dibaca program
  dari nama nilai itu.
- `tombol` adalah tombol berlabel tetap, lalu `ketuk` dan nama
  fungsi penangan.

Peristiwa `ketuk` wajib pada tombol dan baris menu, supaya
ketukan tidak diam. Fungsi penangan boleh tanpa masukan, atau
satu masukan berisi judul unsur yang diketuk. Pengumuman
`ucapkan` dari penangan ditampilkan dan dibacakan satu kali.

Perintah `ubah` mengubah nilai yang sudah ada, termasuk nilai
keadaan layar dari dalam fungsi penangan:

```text
ubah pilihan sama dengan "Nasi ayam"
```

`ubah` berbeda dari `buat`: `buat` di dalam fungsi membuat nilai
lokal fungsi, sedangkan `ubah` mengubah nilai keadaan yang sudah
dibuat. Nilai `tetap` tidak bisa diubah dengan `ubah`.

## Daftar dinamis, centang, pilihan, dan pindah layar

Aturan 0.3 menambah empat kemampuan keadaan lanjutan, meniru
pola antarmuka deklaratif terbaru dengan kata kita sendiri:

```text
buat belanja sama dengan daftar "Beras", "Gula", "Kopi"
layar "Belanja Hari Ini"
judul "Isi belanja"
daftar menu dalam belanja ketuk pilihBarang
centang suaraAktif "Suara aktif" benar
pilih satu ukuranSuara "Ukuran suara" "Kecil" "Sedang" "Besar"
tombol "Buka rincian" ketuk bukaRincian
selesai layar
layar "Rincian"
tulisan "Ini layar kedua."
tombol "Kembali" ketuk kembaliKeAwal
selesai layar
fungsi bukaRincian
    buka layar "Rincian"
selesai fungsi
fungsi kembaliKeAwal
    tutup layar
selesai fungsi
```

- `daftar menu dalam namaDaftar ketuk penangan`: baris menu
  lahir dari isi daftar program saat layar digambar. Menambah
  isi daftar dengan `tambahKe` langsung menambah barisnya
  sesudah peristiwa berikutnya. Ketukan baris mengirim judul
  baris itu ke fungsi penangan. Daftar kosong tampil sebagai
  tulisan "Daftar masih kosong", bukan layar diam. Baris kosong
  dan daftar melewati 200 baris ditolak dengan pesan Indonesia.
- `centang nama "Label"` atau `centang nama "Label" benar`:
  centang terikat nama nilai benar salah. Program membacanya
  langsung, misalnya `jika suaraAktif`. Nilai awalnya `salah`
  bila tidak ditulis.
- `pilih satu nama "Label" "Kecil" "Sedang" "Besar"`: pilihan
  satu terikat nama nilai teks, nilai awalnya pilihan pertama.
  Paling sedikit dua pilihan, paling banyak sepuluh, dan setiap
  pilihan cukup tampil satu kali di layarnya.
- `buka layar "Judul"` membuka layar lain di atas tumpukan
  layar program; `tutup layar` kembali ke layar sebelumnya.
  Tombol kembali HP menutup layar program dulu sebelum keluar
  dari layar program. Membuka layar yang tidak ada, judul layar
  dobel, dan menutup layar pertama ditolak dengan pesan
  Indonesia menyebut barisnya. Tumpukan layar dibatasi 20 lapis.

## Keamanan tampilan

Aturan tampilan tetap Bos rasa menjadi hukum bahasa. Pemeriksa
menolak program sebelum layar dibuka bila:

- label unsur kosong atau terlalu panjang;
- label sama dengan judul layar atau label unsur lain, sehingga
  nama terbaca dobel;
- label mengandung emoji atau kata yang terbaca dua kali;
- keterangan baris menu sama dengan judul barisnya;
- tombol atau baris menu tanpa `ketuk`;
- fungsi penangan ketuk belum dibuat atau masukannya lebih
  dari satu;
- unsur ditulis di luar layar, judul layar dobel, atau layar
  yang dibuka tidak ada;
- nama isian, centang, atau pilih satu dipakai dua kali, sama
  dengan nama bawaan, atau sama dengan nilai yang dibuat dengan
  `buat`;
- daftar menu memakai daftar yang belum dibuat, pilihan pilih
  satu dobel atau kurang dari dua;
- layar kosong atau unsurnya melewati batas aman 200 unsur.

Pesan penolakannya berbahasa Indonesia, menyebut baris, dan
menyebut perbaikannya. Periksa program ikut memeriksa kata
tampilan tanpa menjalankan program.

## Catatan

Baris yang diawali `catatan` adalah penjelasan dan tidak dijalankan.

```text
catatan Ini penjelasan untuk manusia
ucapkan "Halo"
```

## Keamanan jalan

Penafsir membatasi jumlah langkah, kedalaman panggilan fungsi, dan
waktu jalan, termasuk pada setiap peristiwa ketuk. Pengulangan
tanpa akhir dihentikan dengan pesan berbahasa Indonesia.
Aplikasi juga menyediakan tombol hentikan. Layar dibatasi 200
unsur, daftar menu 200 baris, pilihan 10, tumpukan layar 20
lapis, dan label dibatasi panjangnya, supaya program tampilan
tidak bisa membuat layar yang tidak terbaca.
