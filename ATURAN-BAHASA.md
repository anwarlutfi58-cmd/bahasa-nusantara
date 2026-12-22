# Aturan Bahasa Nusantara 0.9

Nama resmi bahasa ini Nusantara, diputuskan Bos rasa pada
15 Desember 2026. Dokumen ini membekukan aturan tahap jaringan aman supaya
program contoh, penafsir, dan uji otomatis
memakai aturan yang sama. Aturan 0.2 menambah kata tampilan
deklaratif di atas kata perintah aturan 0.1. Aturan 0.3 menambah
daftar dinamis dari data, centang, pilih satu, dan pindah antar
layar. Aturan 0.4 menambah jenis nilai yang diperiksa sebelum
program berjalan. Aturan 0.5 menambah data bernama dan
penanganan kesalahan terstruktur. Aturan 0.6 menambah pustaka
dasar: 24 fungsi bawaan baru nama Indonesia untuk angka, teks,
daftar, dan fungsi tingkat tinggi, tanpa kata kunci baru.
Aturan 0.7 menambah menyimpan data di HP: lima fungsi bawaan
baru simpanData, bacaData, adaData, hapusData, dan kunciData,
tetap tanpa kata kunci baru, bekerja penuh tanpa internet.
Aturan 0.8 menambah gambar dan animasi: dua kata kunci baru
gambar dan animasi, ikon garis buatan sendiri, dan gerakan
halus yang aman untuk pembaca layar. Aturan 0.9 menambah
jaringan aman: satu fungsi ambilTeks, tanpa kata kunci baru,
sehingga kata kunci tetap 46 dan fungsi bawaan aturan 0.9
menjadi 47. Sesudah aturan 0.9 penyusun menambah enam kata
berkas dan kata bit bukanBit, tanpa kata kunci baru; lihat
bagian Berkas dan operasi bit. Penyusun juga menambah kata
bagiBulat untuk hitungan titik tetap; lihat bagian Hitung.
Penyusun juga menambah dua kata jaringan aman pilihan 23,
kirimTeksAman dan ambilByteAman; lihat bagian Jaringan aman.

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
   `selesai fungsi`, `selesai layar`, `selesai bentuk`, atau
   `selesai coba`.
4. Indentasi hanya membantu mata; artinya tidak bergantung spasi.
5. Tanpa titik koma.
6. Kesalahan berbahasa Indonesia, menyebut baris dan perbaikan.

## Kata kunci

Aturan 0.8 memakai 46 kata kunci sintaks. Dua puluh empat kata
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

Lima kata data bernama dan kesalahan terstruktur aturan 0.5:

`bentuk`, `punya`, `coba`, `tangkap`, `lempar`.

Dua kata gambar dan animasi aturan 0.8:

`gambar`, `animasi`.

Frasa seperti `kalau tidak` dan `sama dengan` adalah satu kata kunci
utuh. Nilai bawaan `benar`, `salah`, dan `kosong` selalu tersedia.

## Kata cadangan

Seratus sebelas nama berikut adalah kata cadangan: kata
kunci perintah, nilai bawaan `benar` dan `salah`, dan nama
fungsi bawaan yang sudah terwujud. Kata cadangan tidak
boleh dipakai sebagai nama fungsi, masukan fungsi, nama
nilai `buat` atau `tetap` (lokal maupun global), nama
`bentuk`, medan `bentuk`, nilai `untuk setiap`, atau nilai
`tangkap`. Penyusun Nusantara dan cerminnya menolaknya
sebelum program berjalan dengan pesan Bahasa Indonesia
yang menyebut kata itu, misalnya: nama jenis adalah kata
cadangan dan tidak boleh dipakai sebagai masukan fungsi;
ganti dengan nama lain.

`adaBerkas`, `adaData`, `adler32Byte`, `ambil`, `ambilByte`,
`ambilByteAman`, `ambilTeks`, `ambilTeksAman`, `angka`, `atau`,
`atauBit`, `bacaAngka`, `bacaBenar`, `bacaBerkas`, `bacaData`,
`bacaTeks`, `bagi`, `bagiBulat`, `benar`, `bentuk`, `berjenis`,
`bicarakan`, `buat`, `buatByte`, `bukan`, `bukanBit`,
`byteDari`, `byteTeks`, `coba`, `crc32Berkas`, `crc32Byte`,
`daftar`, `daftarAngka`, `daftarBerkas`, `daftarTeks`, `dan`,
`danBit`, `dengan`, `fungsi`, `gabung`, `gabungByte`,
`geserKanan`, `geserKananLogis`, `geserKiri`, `hapusBerkas`,
`hapusData`, `hapusIsi`, `hentikanSuara`, `hurufBesar`,
`hurufKecil`, `isiKlip`, `jenis`, `jika`, `kalau`, `kali`,
`kembali`, `kirimTeksAman`, `kunciData`, `kurang`, `lebih`,
`lempar`, `menghasilkan`, `mutlak`, `panjang`,
`periksaTandaKatalog`, `pindahBerkas`, `potongByte`, `punya`,
`putarPCM`, `rfBerhentiLagu`, `rfBluetooth`, `rfJedaLagu`,
`rfKamera`, `rfLanjutLagu`, `rfMatikanSuaraGlobal`,
`rfPilihLagu`, `rfPutarLagu`, `rfPutarNadaContoh`,
`rfRekamBerhenti`, `rfRekamMulai`, `rfTerapkanSuaraGlobal`,
`rupiah`, `salah`, `salinBerkas`, `salinKlip`, `sama`,
`samaBerkas`, `selesai`, `sha1Byte`, `sha256Byte`,
`sidikBerkas`, `simpanAngka`, `simpanBenar`, `simpanData`,
`simpanTeks`, `simpanTeksAtomik`, `sisaBagi`, `tambah`,
`tambahKe`, `tangkap`, `teks`, `teksByte`, `tidak`,
`tulisBerkas`, `ubah`, `ubahByte`, `ubahIsi`, `ucapkan`,
`ukuranBerkas`, `ulangi`, `xorBit`.

Nama yang hanya mirip tetap bebas, misalnya `jenisBenda`
dan `macam`. Kata konteks layar dan kepala seperti
`baris`, `judul`, `nama`, dan `nilai`, nilai bawaan
`kosong`, dan nama layar bukan kata cadangan; nama layar
seperti `layar Beranda utama` tetap bebas. Fungsi bawaan
pustaka yang belum terwujud di penyusun maupun cermin,
misalnya `acak` dan `terkecil`, belum menjadi kata
cadangan sampai fungsi itu terwujud; sesudah terwujud
namanya wajib masuk daftar ini di kedua sisi sekaligus.

## Nilai

- Angka: `5000`; desimal berkoma: `3,14` (jenis `desimal`
  di penyusun pohon ini; batas dan bawaan desimal wajib
  ditulis dari uji, bukan ditebak)
- Teks: `"Halo"`
- Benar salah: `benar`, `salah`
- Kosong: `kosong`
- Daftar: `daftar "beras", "gula", "kopi"`
- Data bernama: nilai dari `bentuk`, misalnya `Barang`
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

`ucapkan nilai` menampilkan nilai sebagai
pengumuman singkat (Toast) tepat sekali. Teks tampil
apa adanya; angka dan desimal menjadi teksnya; benar
salah menjadi kata benar atau salah; daftar digabung
dengan pemisah koma dan spasi. Byte tidak diucapkan
langsung dan ditolak dengan pesan Indonesia; ucapkan
panjangnya, sha256Byte-nya, atau byteTeks-nya.
Jawaban `tanya` berupa teks. Ubah menjadi angka dengan `angka`:

```text
buat tebakan sama dengan angka (tanya "Tebak angka")
```

## Hitung

Operator hitung adalah `tambah`, `kurang`, `kali`, dan `bagi`.
`kali` dan `bagi` dihitung sebelum `tambah` dan `kurang`. Kurung
biasa mengubah urutan.

Sisa pembagian memakai fungsi `sisaBagi`.

Pembagian bulat memakai fungsi `bagiBulat a b` dan selalu
menghasilkan angka. Hasilnya dipotong ke arah nol, sama
div-int mesin: `bagiBulat 7 2` adalah 3, `bagiBulat (0 kurang 7) 2`
adalah -3, dan `bagiBulat 7 (0 kurang 2)` adalah -3; ini
bukan pembulatan ke bawah. Masukan wajib angka atau desimal,
sama `sisaBagi`; masukan desimal dipotong ke angka dulu ke
arah nol sebelum dibagi, jadi `bagiBulat 7,9 2` adalah 3 dan
pembagi desimal di bawah 1 menjadi 0. Masukan bukan angka
atau desimal, misalnya teks, ditolak sebelum program berjalan
dengan pesan Indonesia. Pembagi nol sesudah pemotongan
melempar `Kesalahan` berisi pesan "Pembagian dengan nol
tidak bisa dihitung." dan nomor barisnya, sama `bagi` dan
`sisaBagi`, sehingga bisa ditangkap `coba` dan `tangkap`.
Kata ini untuk program titik tetap, misalnya kali berskala:
`bagiBulat (a kali b) skala` tetap angka bulat, sedangkan
`bagi` selalu menghasilkan desimal.

## Fungsi bawaan

- `panjang nilai`
- `ambil daftar nomor`
- `tambahKe daftar nilai`
- `ubahIsi daftar nomor nilai`
- `hapusIsi daftar nomor`
- `sisaBagi angka pembagi`
- `bagiBulat angka pembagi` menghasilkan angka bulat
  dipotong ke arah nol; masukan desimal dipotong ke
  angka dulu, pembagi nol melempar Kesalahan bernomor baris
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

Pustaka dasar aturan 0.6 menambah 24 fungsi, jadi seluruhnya 41
fungsi bawaan. Angka: `mutlak nilai`, `terkecil a b`,
`terbesar a b`, `batasi nilai bawah atas`, `lantai nilai`,
`atap nilai`. Teks: `rapikan teks`, `mengandung teks potongan`,
`diawali teks potongan`, `diakhiri teks potongan`,
`gantiTeks teks lama baru`, `potongTeks teks awal akhir`
(nomor huruf mulai 1, nomor akhir ikut diambil),
`pisahTeks teks pemisah` menghasilkan daftar teks, dan
`ulangiTeks teks jumlah`. Daftar: `totalDaftar daftar`,
`rataRata daftar`, `urutkan daftar`, `balikDaftar daftar`,
`berisi daftar nilai`, `cariIsi daftar nilai` menghasilkan
nomor isi mulai 1 atau 0 bila tidak ada, `ambilAwal daftar
jumlah`, dan `lewatiAwal daftar jumlah`. Fungsi tingkat tinggi:
`ubahSetiap daftar fungsiPengolah` mengubah setiap isi dengan
fungsi buatan sendiri, dan `saringIsi daftar fungsiPenyaring`
mempertahankan isi yang fungsi penyaringnya kembali `benar`;
penyaring yang kembali bukan benar salah ditolak berpesan
Indonesia. `urutkan`, `balikDaftar`, `ambilAwal`, `lewatiAwal`,
`ubahSetiap`, dan `saringIsi` menghasilkan daftar baru dan tidak
mengubah daftar asal. Jenis masukan dan hasil fungsi pustaka
diperiksa sebelum program berjalan. Kesalahan pustaka, misalnya
rata-rata daftar kosong, adalah kesalahan biasa yang bisa
ditangkap `coba` dan `tangkap`; batas langkah, waktu, dan
kedalaman panggilan tetap tidak bisa ditangkap.

## Byte mentah

Jenis `byte` adalah susunan byte mentah asli, bukan daftar
angka. `buatByte jumlah` membuat byte kosong, `panjang`
menghitung isinya, `gabungByte a b` dan `potongByte b awal
akhir` menyalin, `teksByte teks` dan `byteTeks b` mengubah
teks UTF-8. Nomor byte mulai 1 seperti nomor isi daftar.

`ambilByte b nomor` selalu menghasilkan angka 0 sampai 255,
termasuk byte 128 sampai 255; tidak pernah negatif.
`ubahByte b nomor nilai` hanya menerima nilai 0 sampai 255.
Nomor di luar isi melempar `Kesalahan` berisi pesan "Nomor
byte di luar isi." dan nilai di luar 0 sampai 255 melempar
`Kesalahan` berisi pesan "Nilai byte harus 0 sampai 255.";
keduanya bisa ditangkap `coba` dan `tangkap`. Arti ini sama
persis di penyusun Nusantara dan cerminnya.

## Menyimpan data di HP

Aturan 0.7 menambah lima fungsi, jadi seluruhnya 46 fungsi
bawaan. Program mengingat datanya di HP sendiri tanpa
internet, meniru penyimpanan kunci nilai profesional seperti
DataStore dan SharedPreferences, tetapi formatnya milik kita:

- `simpanData kunci nilai` menyimpan dan menghasilkan `benar`
  bila tersimpan sungguhan.
- `bacaData kunci cadangan` membaca data; bila belum pernah
  disimpan, nilai cadangan yang dipakai. Jenis hasil mengikuti
  jenis cadangan, jadi `buat kunjungan sama dengan bacaData
  "kunjungan" 0` berjenis angka dan terjaga sebelum jalan.
  Tanpa cadangan, hasilnya `kosong` bila belum ada.
- `adaData kunci` menghasilkan benar salah.
- `hapusData kunci` menghapus dan menghasilkan benar bila ada
  yang terhapus.
- `kunciData awalan` menghasilkan daftar teks kunci yang
  diawali awalan itu, terurut; awalan kosong berarti semua.

Yang bisa disimpan angka, teks, benar salah, kosong, daftar
(termasuk bertingkat), dan data bernama; fungsi tidak bisa.
Nilai dikodekan format NSD1 milik kita yang berversi dan
membawa tanda jenis serta nama isi bentuk, jadi data tetap
terbaca sesudah aplikasi diperbarui dan perubahan bentuk
ketahuan dengan pesan jelas, bukan rusak diam-diam. Kunci
cukup 1 sampai 64 huruf, angka, spasi, strip, titik, atau
garis bawah. Batas aman: satu data paling besar 65.536 huruf
berkode, daftar paling banyak 10.000 isi, bertingkat paling
dalam 32. Data setiap program terpisah menurut judul
programnya di penyimpanan pribadi aplikasi, ditulis
sungguhan sebelum program lanjut, dan tetap ada sesudah
aplikasi ditutup. Kesalahan data adalah kesalahan biasa yang
bisa ditangkap `coba` dan `tangkap`.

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
- `geser "Label" nilai namaGlobal minimal -12 maksimal 12
  ketika berubah namaFungsi` adalah penggeser terikat global
  angka atau desimal yang sudah dibuat. Labelnya keterangan
  aksesibilitas tepat sekali dan nilai kini terbaca sebagai
  keadaan penggeser, jadi pembaca layar menyebut label dan
  nilainya satu kali. Nilai awal global dipotong ke batas
  minimal sampai maksimal; menggeser dari pengguna mengubah
  globalnya, memperbarui keadaan terbaca, lalu memanggil
  fungsi penangan dengan nilai angka kini. Minimal wajib
  kurang dari maksimal dan label tidak boleh dobel di
  layarnya; keduanya ditolak berpesan Indonesia.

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

## Gambar dan animasi

Aturan 0.8 menambah gambar ikon buatan sendiri dan animasi
halus, meniru pola gambar deklaratif dan animasi antarmuka
terbaru dengan kata kita sendiri:

```text
layar "Beranda PLA"
gambar mata "Mata untuk melihat" animasi membesar
judul "Menu utama" animasi memudar
baris menu "Cek uang" "Kenali uang kertas" ketuk cekUang animasi geser
gambar suara hiasan
selesai layar
```

- `gambar nama "Keterangan"`: ikon garis buatan kita sendiri
  digambar tuan rumah, bukan berkas gambar dan bukan pustaka
  ikon pihak lain. Nama gambar yang ada: mata, suara, uang,
  kamera, baca, simpan, rumah, pengaturan, aman, toko, pasang,
  cari, bantuan, selesai, segarkan, dan aplikasi. Nama yang
  belum ada ditolak dengan daftar gambar yang ada dan usulan
  nama terdekat bila ada.
- Keterangan gambar wajib ditulis dan dibacakan pembaca layar
  satu kali sebagai makna gambar. Keterangan adalah label:
  kosong, dobel dengan label lain, beremoji, atau kata terbaca
  dua kali ditolak sebelum layar dibuka.
- `gambar nama hiasan`: gambar hanya hiasan. Pembaca layar
  melewatinya dengan sengaja karena tulisan di dekatnya sudah
  menyebut maknanya, jadi tidak ada yang terbaca dobel. Gambar
  tanpa keterangan dan tanpa kata hiasan ditolak, supaya
  keterangan tidak lupa ditulis.
- Setiap unsur layar boleh diakhiri `animasi memudar`,
  `animasi geser`, atau `animasi membesar`: gerakan halus
  sekali jalan 250 milidetik saat unsur tampil. Geser hanya
  bergerak pendek dari bawah, membesar hanya sedikit. Tidak
  ada animasi berputar terus, berkedip, atau bergerak jauh.
  Nama animasi lain ditolak sebelum program berjalan.
- Bila skala animasi sistem dimatikan pengguna di pengaturan
  HP, unsur langsung tampil penuh tanpa gerakan. Animasi
  mengikuti pilihan pengguna, bukan memaksa.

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
- gambar yang namanya belum ada, gambar tanpa keterangan
  dan tanpa kata hiasan, keterangan gambar dobel, atau
  animasi yang namanya tidak dikenal;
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

## Data bernama dan kesalahan terstruktur

Aturan 0.5 meniru record Java dan data class Kotlin serta
penanganan kesalahan Java, Kotlin, dan Rust, dengan kata kita
sendiri. Bentuk hanya ditulis di tingkat atas program:

```text
bentuk Barang
    nama berjenis teks
    harga berjenis angka
    stok berjenis angka
selesai bentuk
buat kopi sama dengan Barang "Kopi" 5000 10
ucapkan kopi punya harga
```

- Setiap isi bentuk wajib berjenis, namanya berbeda, paling
  banyak 20 isi. Isi boleh berjenis bentuk lain, termasuk
  `daftar Barang`.
- Nilai dibuat dengan nama bentuk dan isinya berurutan seperti
  dinyatakan. Jumlah dan jenis isi diperiksa sebelum jalan.
- Isi dibaca dengan `punya`: `kopi punya harga`. Isi yang tidak
  ada ditolak sebelum jalan dengan daftar isi yang benar.
- Isi data tetap sesudah dibuat, tidak ada perintah mengubahnya.
  Nilai baru dibuat sebagai data baru. Daftar di dalam data
  disalin saat data dibuat, jadi daftar asal yang berubah tidak
  ikut mengubah data.
- Dua data sama bila bentuknya sama dan semua isinya sama.
  Membandingkan dua bentuk berbeda dengan `sama dengan` ditolak
  sebelum jalan karena tidak akan pernah benar.
- Nama bentuk adalah jenisnya: `buat kopi berjenis Barang`,
  masukan `barang berjenis Barang`, hasil `menghasilkan Barang`.

Kesalahan ditangani terstruktur:

```text
coba
    lempar "Stok habis"
tangkap kesalahan
    ucapkan kesalahan punya pesan
    ucapkan kesalahan punya baris
selesai coba
```

- Kesalahan mesin di dalam `coba`, misalnya bagi nol, menjadi
  nilai `Kesalahan` berisi `pesan` teks dan `baris` angka,
  ditangkap nama sesudah `tangkap`, lalu program lanjut sesudah
  `selesai coba`.
- `lempar` melempar pesan teks atau nilai `Kesalahan`.
  Melempar jenis lain ditolak sebelum jalan.
- `kembali` di dalam `coba` tetap kembali dari fungsi.
- Penghentian keamanan tidak bisa ditangkap: batas langkah,
  batas waktu, dan panggilan terlalu dalam tetap menghentikan
  program, supaya pengulangan tanpa akhir tidak menghidupkan
  dirinya lagi dari dalam `tangkap`.

## Catatan

Baris yang diawali `catatan` adalah penjelasan dan tidak dijalankan.

```text
catatan Ini penjelasan untuk manusia
ucapkan "Halo"
```

## Jaringan aman

Aturan 0.9 menambah satu fungsi, jadi seluruhnya 47 fungsi
bawaan pada aturan 0.9: `ambilTeks` mengambil teks dari
internet lewat satu
pintu yang dijaga berlapis, pilihan Bos nomor 23.

```text
coba
    buat isi berjenis teks sama dengan ambilTeks "https://contoh.id/data.txt"
    ucapkan isi
tangkap kesalahan
    ucapkan kesalahan punya pesan
selesai coba
```

- Hanya `https` dan port 443. Alamat `http`, nama pengguna
  atau kata sandi di alamat, tanda pagar, nama lokal seperti
  `localhost` dan akhiran `.local`, serta nomor IP mentah
  ditolak sebelum jaringan disentuh, dengan pesan dan
  perbaikannya.
- Nama alamat dicari ke DNS, semua alamat hasilnya diperiksa
  tidak pribadi, tidak lokal, dan tidak khusus, lalu
  sambungan dipaku ke alamat yang sudah diperiksa itu.
  Sertifikat diperiksa sistem terhadap nama alamatnya dan
  tidak pernah dimatikan.
- Pengalihan paling banyak tiga kali dan setiap tujuan baru
  diperiksa ulang dari awal, jadi alamat umum tidak bisa
  mengalihkan program ke jaringan pribadi.
- Isi dibatasi 262.144 huruf, hanya teks atau data json,
  batas sambung, baca, dan total dijaga. Kegagalan menjadi
  kesalahan berbahasa Indonesia yang bisa ditangkap
  `coba` dan `tangkap`.
- Program yang tidak memakai kata jaringan tetap bekerja
  penuh tanpa internet dan manifesnya tanpa izin internet.
  Program yang memanggil `ambilTeks` atau `ambilTeksAman`
  mendapat izin internet tepat sekali di manifes: dari
  kepala `izin internet alasan "..."` bila dinyatakan,
  atau dibangkitkan penyusun dengan alasan tercatat
  "Mengambil teks dari internet dengan ambilTeks atas
  pilihan pengguna" bila tidak dinyatakan. Badan aplikasi
  menyatakan izin itu di kepalanya karena penafsirnya
  menyediakan `ambilTeks` untuk program pengguna.

Dua kata jaringan aman pilihan 23 memakai ulang jalur TLS
`ambilTeksAman` yang sama persis, tanpa jalur baru: daftar
tuan persis diperiksa sebelum DNS dan soket (subtuan
didaftar sendiri-sendiri, daftar kosong menolak semua),
alamat pribadi dan terlarang ditolak, hanya https port
443, pengalihan ditolak tidak diikuti, kepala jawaban
paling banyak 65.536 byte, sambung 5.000 milidetik, baca
10.000 milidetik, tanpa cleartext, dan verifikasi TLS
tidak pernah dilemahkan. Jenis masukan dan hasil diperiksa
sebelum program berjalan; masukan salah jenis ditolak
berpesan Indonesia menyebut baris, fungsi, dan jenis yang
wajib. Kegagalan jaringan menjadi Kesalahan yang bisa
ditangkap `coba` dan `tangkap`:

- `kirimTeksAman alamat isi daftarTuan` menghasilkan
  teks: POST, isi teks UTF-8 paling banyak 262.144 byte
  (lebih besar ditolak sebelum kirim), jawaban hanya teks
  atau json paling banyak 262.144 byte, kode 200 sampai
  299 diterima, tunggu total 20.000 milidetik.
- `ambilByteAman alamat daftarTuan` menghasilkan byte:
  GET, jawaban byte jenis apa pun (katalog atau APK)
  paling banyak 16.777.216 byte, kode 200, tunggu total
  120.000 milidetik.

```text
buat tuan berjenis daftar teks sama dengan daftar "contoh.id"
buat jawaban sama dengan kirimTeksAman "https://contoh.id/katalog" "isi uji" tuan
buat isiByte sama dengan ambilByteAman "https://contoh.id/katalog.apk" tuan
```

Program yang memanggil kedua kata ini mendapat izin
internet tepat sekali di manifes dengan alasan tercatat
"Mengirim dan mengambil data dari internet dengan kata
jaringan aman atas pilihan pengguna" bila kepala izin
tidak dinyatakan; kepala pengguna tetap menang.

Kepala `tanpa internet` ditulis satu baris persis begitu
di kepala program sebelum layar pertama untuk menyatakan
program bekerja penuh tanpa internet (pilihan Bos 118):

```text
tanpa internet
```

Sesudah kepala itu, `izin internet`, kata jaringan
`ambilTeks`, `ambilTeksAman`, `kirimTeksAman`, dan
`ambilByteAman`, serta kata server ditolak dengan galat
Bahasa Indonesia bernomor baris yang menyebut baris
kepalanya, bukan diam-diam mendapat izin internet.
Kepala itu sendiri ditulis dua kali atau sesudah layar
pertama juga ditolak. Manifes program berkepala itu tanpa
izin internet, dan status akhir penyusunan membuktikan
"tanpa internet". Tanpa kepala itu perilaku lama tetap:
izin internet hanya lahir bila kepala izin dinyatakan
atau kata jaringan dipakai, tepat sekali.

## Server dari HP sendiri

Kata server pilihan 10 dan 117 menyajikan berkas folder
aplikasi sendiri lewat HTTP, tanpa langganan dan tanpa
perantara, supaya orang lain bisa mengambil katalog dan
aplikasi PLA dari HP Bos:

```text
sajikan katalog
nyalakan server
matikan server
```

- Keempat kata `sajikan katalog`, `nyalakan server`,
  `matikan server`, dan `alamat server` adalah pernyataan
  berdiri sendiri. Bila salah satunya dipakai, penyusun
  membangkitkan kelas layanan latar depan dan soket server
  hanya untuk program itu; program tanpa kata server tidak
  membawa keduanya. Manifesnya mendapat izin internet tepat
  sekali dengan alasan tercatat "Menyajikan katalog dan
  aplikasi PLA dari HP sendiri dengan kata server atas
  pilihan pengguna" bila kepala izin internet tidak
  dinyatakan (kepala pengguna tetap menang), ditambah izin
  layanan latar depan dan jenisnya. Kepala `tanpa internet`
  menolak kata server dengan galat Indonesia bernomor baris.
- Ketukan tombol menyalakan dan mematikan bergantian: ketuk
  ganjil menyalakan layanan, ketuk genap mematikannya,
  masing-masing diumumkan sekali. Mematikan menutup soket
  dengar bersih; layanan yang dimatikan sistem juga menutup
  soketnya.
- Server mendengar di porta 8765 dan menyajikan berkas dari
  folder aplikasi sendiri: `/` dan `/katalog.json` memberi
  katalog, `/sehat` menjawab teks sehat, berkas katalog,
  apk, txt, dan json disajikan apa adanya. Hanya GET dan
  HEAD; metode lain ditolak 405, kepala terlalu besar 431,
  permintaan rusak 400, berkas tidak ada 404, jalur keluar
  folder ditolak. Jawaban mendukung Range satu rentang dan
  ETag dari ukuran serta waktu ubah, dialirkan potongan
  8.192 byte, tanpa catatan pengunjung.
- Jangkauan antar-provinsi belum terbukti: internet seluler
  di belakang CGNAT menghalangi sambungan masuk IPv4, jadi
  jalan yang disiapkan adalah IPv6 langsung bila operator
  memberi alamat global dan tidak memblokir masuk, atau
  jembatan relay buatan sendiri di VPS Indonesia yang
  ditelepon keluar dari HP. Keduanya masih harus dibuktikan
  di HP Bos; kata `alamat server` saat ini baru memicu
  layanan dan belum mengumumkan alamat IP yang bisa
  dibagikan.

## Berkas dan operasi bit

Sesudah aturan 0.9 ada enam kata berkas untuk katalog dan
cadangan mandiri tanpa internet, tanpa kata kunci baru dan
tanpa izin internet. Nama berkasnya teks, jenis masukan dan
hasilnya diperiksa sebelum program berjalan, dan masukan
salah jenis ditolak dengan pesan Indonesia menyebut baris,
fungsi, dan jenis yang wajib, misalnya masukan ke-2
`salinBerkas` yang angka ditolak karena harus teks:

- `sidikBerkas nama` menghasilkan teks: sidik SHA-256 isi
  berkas sebagai teks heks 64 huruf, untuk membuktikan isi
  katalog atau cadangan tidak berubah.
- `ukuranBerkas nama` menghasilkan angka: ukuran isi berkas
  dalam byte.
- `salinBerkas asal tujuan` menghasilkan benar salah:
  benar bila isi berkas asal tersalin utuh ke tujuan.
- `crc32Berkas nama` menghasilkan angka: nilai CRC32 isi
  berkas, pemeriksaan cepat isi salinan sama dengan asal.
- `pindahBerkas asal tujuan` menghasilkan benar salah:
  benar bila isi tersalin ke tujuan dan berkas asal
  terhapus, jadi berkas berpindah tempat.
- `samaBerkas namaPertama namaKedua` menghasilkan benar
  salah: benar bila isi kedua berkas sama persis byte demi
  byte, untuk membuktikan hasil salin atau pindah utuh.

Lima kata simpan data langsung melengkapi enam kata di atas
untuk cadangan dan keadaan aplikasi tanpa internet:

- `daftarBerkas` menghasilkan daftar teks: nama berkas
  internal terurut, tanpa path, tanpa berkas sementara
  atomik, hanya berkas sungguhan; gagal apa pun daftar
  kosong.
- `simpanAngka nama nilai` menghasilkan benar salah:
  angka disimpan sebagai teks secara atomik sesudah nama
  diperiksa.
- `bacaAngka nama bawaan` menghasilkan angka: angka yang
  tersimpan, atau bawaan bila berkas belum ada, isinya
  rusak, atau namanya tidak sah; tidak pernah berhenti
  mendadak.
- `simpanBenar nama nilai` menghasilkan benar salah: isi
  berkas teks `benar` atau `salah`, disimpan atomik.
- `bacaBenar nama bawaan` menghasilkan benar salah: isi
  selain `benar` atau `salah`, berkas belum ada, atau nama
  tidak sah menghasilkan bawaan.

```text
buat tersimpan sama dengan simpanAngka "cadangan-tertinggi.txt" 7
buat tertinggi sama dengan bacaAngka "cadangan-tertinggi.txt" 0
buat utuh sama dengan simpanBenar "cadangan-utuh.txt" benar
buat keadaan sama dengan bacaBenar "cadangan-utuh.txt" salah
buat berkas sama dengan daftarBerkas
```

Empat kata simpan teks dan berkas melengkapi kata di atas
untuk isi katalog dan cadangan yang berupa teks utuh,
tanpa internet dan tanpa izin internet. Semuanya bekerja
di folder pribadi aplikasi sendiri, jadi aplikasi lain
tidak bisa membaca atau mengubahnya:

- `simpanTeksAtomik nama isi` menghasilkan benar salah:
  isi teks disimpan sebagai UTF-8 ke berkas bernama nama.
  Penulisannya atomik: isi ditulis utuh dulu ke berkas
  sementara `nama.sementara`, ditutup, lalu diganti nama
  menjadi nama, jadi berkas lama tidak pernah tertimpa
  separuh; bila ganti nama pertama gagal, berkas lama
  dihapus lalu ganti nama dicoba sekali lagi. Hasilnya
  benar bila berkas tujuan sudah berisi isi baru. Bila
  menulis gagal, berkas sementara dihapus dan kegagalan
  menjadi Kesalahan berbahasa Indonesia
  "Berkas gagal ditulis: nama" yang bisa ditangkap
  `coba` dan `tangkap`; berkas lama tetap utuh.
- `bacaTeks nama` menghasilkan teks: seluruh isi berkas
  dibaca sebagai teks UTF-8, paling banyak 67.108.864
  byte. Berkas yang belum ada menjadi Kesalahan
  "Berkas tidak ada: nama", berkas yang gagal dibaca
  menjadi "Berkas gagal dibaca: nama", dan berkas yang
  terlalu besar menjadi "Berkas terlalu besar: nama";
  ketiganya bisa ditangkap `coba` dan `tangkap`. Periksa
  dulu dengan `adaBerkas` bila belum adanya berkas adalah
  keadaan biasa, bukan kesalahan.
- `adaBerkas nama` menghasilkan benar salah: benar bila
  berkas bernama nama ada di folder pribadi aplikasi.
- `hapusBerkas nama` menghasilkan benar salah: benar
  bila berkas terhapus; salah bila berkas memang belum
  ada atau tidak bisa dihapus, tanpa Kesalahan.

Nama berkas untuk keempatnya wajib 1 sampai 64 huruf,
angka, titik, strip, atau garis bawah, tidak diawali
titik, tanpa garis miring dan tanpa titik ganda, jadi
nama tidak bisa keluar dari folder pribadi aplikasi.
Nama yang tidak sah menjadi Kesalahan berbahasa Indonesia
yang bisa ditangkap `coba` dan `tangkap`.

```text
buat tersimpan sama dengan simpanTeksAtomik "katalog-sementara.txt" isiKatalog
jika adaBerkas "katalog-sementara.txt"
    buat isi sama dengan bacaTeks "katalog-sementara.txt"
    ucapkan isi
selesai jika
buat terhapus sama dengan hapusBerkas "katalog-sementara.txt"
```

Contoh katalog dan cadangan:

```text
buat sidikKatalog sama dengan sidikBerkas "katalog.txt"
buat ukuranKatalog sama dengan ukuranBerkas "katalog.txt"
buat crcKatalog sama dengan crc32Berkas "katalog.txt"
buat tersalin sama dengan salinBerkas "katalog.txt" "katalog-cadangan.txt"
buat isiSama sama dengan samaBerkas "katalog.txt" "katalog-cadangan.txt"
buat terpindah sama dengan pindahBerkas "katalog-cadangan.txt" "katalog-tetap.txt"
```

Kata bit `bukanBit angka` menghasilkan angka: membalik
semua bit masukannya, misalnya `bukanBit 5` menghasilkan
kurang 6. Masukannya wajib angka; teks ditolak sebelum
program berjalan dengan pesan Indonesia. Ia melengkapi
kata bit dua masukan yang sudah ada, seperti `danBit`,
`atauBit`, dan `xorBit`.

Kata katalog bertanda tangan
`periksaTandaKatalog isi tandaBase64 kunciUmumBase64`
menghasilkan benar salah: benar hanya bila tanda tangan
RSA SHA256withRSA atas byte UTF-8 isi persis cocok dengan
kunci umum X.509 yang diberikan, keduanya dalam Base64.
Isi yang diubah, tanda yang rusak, atau kunci yang rusak
menghasilkan salah, bukan membuat program berhenti.
Katalog hanya dipercaya sesudah kata ini menghasilkan
benar; kunci katalog sungguhannya keputusan pemilik
katalog, kata ini kemampuannya saja.

## Penyusun langsung Nusantara

Program Nusantara disusun langsung menjadi aplikasi Android
oleh penyusun Bahasa Nusantara sendiri di
`nusantara/penyusun/penyusun-umum5.nusantara`, tanpa berkas
Java, Kotlin, XML, dan Gradle di pohon repo. Kepala program
menyatakan nama, versi, paket, kode versi, SDK, dan izin
beralasan dalam kata Indonesia, misalnya izin internet dengan
alasan dan pemicunya; penyusun yang menuliskannya ke manifes
aplikasi. Kata layar profesional satu bahasa dengan
perintahnya: daftar butir berketerangan, bagian, garis, info,
keadaan, banner, kemajuan, memuat, ikon, bilah atas, centang,
pilih satu, keadaan kosong, tombol utama dan kedua, dialog
tanya dengan ya dan tidak, isian dua arah, suara sistem
berbahasa Indonesia, dan animasi yang menghormati pengaturan
HP. Label setiap layar tepat satu kali; label dobel, label
berkata peran, pilihan terpilih lebih dari satu, persen
kemajuan di luar 0 sampai 100, dan blok yang tidak ditutup
penutup bernama ditolak dengan pesan Indonesia menyebut
barisnya sebelum aplikasi dibuat.

Benih penjalan CI adalah cermin Python
`ci/susun_gabungan.py` yang diselaraskan dengan penyusun
Nusantara, termasuk kata layar di atas, dijalankan
`ci/bangun.py` tanpa Java, JDK, dan Gradle. Keadaan jujurnya:
hasil susunan lokal sudah lulus pemeriksa APK, tetapi belum
terbukti terpasang dan terbaca rapi dengan TalkBack di HP
Galaxy A06 dan belum
ditandatangani kunci bersama PLA, jadi belum disebut
100 persen.

## Keamanan jalan

Penafsir membatasi jumlah langkah, kedalaman panggilan fungsi, dan
waktu jalan, termasuk pada setiap peristiwa ketuk. Pengulangan
tanpa akhir dihentikan dengan pesan berbahasa Indonesia, dan
penghentian keamanan itu tidak bisa ditangkap blok `coba`.
Aplikasi juga menyediakan tombol hentikan. Layar dibatasi 200
unsur, daftar menu 200 baris, pilihan 10, tumpukan layar 20
lapis, dan label dibatasi panjangnya, supaya program tampilan
tidak bisa membuat layar yang tidak terbaca.

## Suara equalizer

Delapan frasa di dalam fungsi membangkitkan pemutar dan
mesin suara equalizer buatan sendiri, hanya bila dipakai:
`pilih lagu`, `putar lagu`, `jeda lagu`, `lanjut lagu`,
`berhenti lagu`, `putar nada contoh`, `terapkan suara
global`, dan `matikan suara global`. Pengaturan dibaca
dari global tetap `karakter31` sampai `karakter16000`
(karakter pita 31 Hz sampai 16 kHz termasuk 44 Hz, bukan
volume per pita), `volumeKiri` dan `volumeKanan` (satu
volume per saluran, `perSaluran` 1 berarti sendiri-sendiri
dan 0 berarti kanan mengikuti kiri), `jalurRendah`,
`jalurTengah`, dan `jalurTinggi` (volume per jalur
crossover saja), serta `kehangatan`. Lagu dipilih lewat
pemilih berkas sistem, diuraikan dan dimainkan mesin
sendiri dengan penyaring karakter dan crossover; nada
contoh melodi dan bass 44 Hz lewat mesin yang sama.
Suara global memakai efek sistem Android 9 ke atas dan
izin `MODIFY_AUDIO_SETTINGS` hanya masuk manifes bila
frasa global dipakai; tanpa frasa suara tidak ada izin
tambahan dan tidak ada izin internet. Frasa mirip yang
tidak dikenal ditolak dengan pesan Indonesia menyebut
barisnya. Belum terbukti bunyinya di HP Galaxy A06.

Kata `putarPCM blok laju` memutar blok PCM buatan program
sendiri lewat jalur audio yang sama, untuk suara sintesis
mandiri tanpa internet: `blok` berjenis byte berisi sampel
16 bit mono urutan kecil (byte rendah dulu), `laju` angka
8000 sampai 48000 sampel per detik, blok genap paling
banyak 2000000 byte. Hasilnya angka 1 bila diterima dan
0 bila ditolak karena putaran lain berjalan atau data
tidak sah, dengan pengumuman Indonesia tepat sekali.
Sampel diputar apa adanya tanpa equalizer, saluran kanan
sama dengan kiri; frasa `jeda lagu`, `lanjut lagu`, dan
`berhenti lagu` mengendalikan putaran ini juga. Runtime
audio hanya dibangkitkan bila frasa suara atau kata ini
dipakai, dan tidak ada izin tambahan maupun internet.
Belum terbukti bunyinya di HP Galaxy A06.
