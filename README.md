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
- 46 kata kunci sintaks pada aturan 0.9, termasuk kata tampilan, kata jenis nilai, kata data bernama, dan kata gambar serta animasi;
- 47 fungsi pustaka nama Indonesia pada aturan 0.9 untuk angka, teks, daftar, fungsi tingkat tinggi, menyimpan data di HP, dan jaringan aman, ditambah enam kata berkas dan `bukanBit` sesudahnya;
- program berjalan penuh di HP tanpa internet. `ambilTeks`
  memakai izin internet tepat sekali di manifes, dari
  kepala izin internet beralasan atau dibangkitkan
  penyusun dengan alasan tercatat bila program memakainya;
  badan aplikasi menyatakannya di kepala. Terbukti di HP
  tetap wajib sebelum dijanjikan bekerja di HP.

Contoh:

```text
fungsi hitungTotal harga ongkir
    kembali harga tambah ongkir
selesai fungsi
buat harga sama dengan 5000
tetap ongkir sama dengan 2000
ucapkan hitungTotal harga ongkir
```

Aturan 0.2 menambah kata tampilan deklaratif: `layar`, `judul`,
`tulisan`, `baris menu`, `isian`, `tombol`, `ketuk`, dan `ubah`.
Aturan 0.3 menambah keadaan lanjutan: `daftar menu` yang barisnya
lahir dari isi daftar program, `centang`, `pilih satu`, serta
`buka` dan `tutup` untuk pindah antar layar dalam satu program.
Aturan 0.4 menambah jenis nilai yang diperiksa sebelum program
berjalan: `berjenis` menyatakan jenis nilai dan masukan fungsi,
`menghasilkan` menyatakan jenis hasil fungsi, jenis disimpulkan
dari nilai awal bila tidak ditulis, dan kosong hanya boleh masuk
bila dinyatakan dengan `atau kosong`. Aturan 0.5 menambah data
bernama dan kesalahan terstruktur: `bentuk` menyatakan isi data
bernama dan jenisnya, `punya` membaca isinya, dan `coba`,
`tangkap`, serta `lempar` menangani kesalahan sebagai nilai
`Kesalahan` berisi pesan dan baris. Aturan 0.6 menambah pustaka
dasar: 24 fungsi baru seperti `mutlak`, `batasi`, `rapikan`,
`mengandung`, `pisahTeks`, `totalDaftar`, `rataRata`, `urutkan`,
`berisi`, `cariIsi`, `ubahSetiap`, dan `saringIsi`, seluruhnya
41 fungsi bawaan. Operasi daftar menghasilkan daftar baru dan
tidak mengubah daftar asal. Aturan 0.7 menambah menyimpan data
di HP tanpa internet: `simpanData`, `bacaData` dengan nilai
cadangan yang jenisnya menjaga hasil, `adaData`, `hapusData`,
dan `kunciData`, seluruhnya 46 fungsi bawaan. Nilai dikodekan
format NSD1 milik kita, data setiap program terpisah menurut
judulnya, dan tetap ada sesudah aplikasi ditutup. Aturan 0.8
menambah gambar dan animasi: `gambar mata "Mata untuk melihat"`
menggambar ikon garis buatan kita sendiri dengan keterangan yang
dibacakan pembaca layar satu kali, `gambar suara hiasan` untuk
gambar hiasan yang dilewati pembaca layar, dan setiap unsur
boleh diakhiri `animasi memudar`, `animasi geser`, atau
`animasi membesar` sekali jalan yang mengikuti pengaturan
animasi HP pengguna. Aturan 0.9 menambah jaringan aman:
`ambilTeks "https://contoh.id/data.txt"` mengambil teks hanya
lewat https port 443, alamat lokal dan nomor IP mentah
ditolak, alamat hasil DNS diperiksa tidak pribadi lalu
sambungan dipaku ke alamat itu, pengalihan diperiksa ulang,
isi dibatasi 262.144 huruf dan hanya teks atau json, dan
kegagalannya bisa ditangkap `coba` dan `tangkap`.
Sesudah aturan 0.9 penyusun menambah enam kata berkas
tanpa izin internet untuk katalog dan cadangan:
`sidikBerkas` menghasilkan teks heks SHA-256,
`ukuranBerkas` dan `crc32Berkas` menghasilkan angka, serta
`salinBerkas`, `pindahBerkas`, dan `samaBerkas`
menghasilkan benar salah, semuanya bermasukan nama berkas
teks. Kata bit `bukanBit angka` menghasilkan angka.
Lima kata simpan data langsung: `daftarBerkas`
menghasilkan daftar teks nama berkas internal terurut,
`simpanAngka` dan `bacaAngka` menyimpan dan membaca angka
dengan nilai bawaan bila belum ada atau rusak, serta
`simpanBenar` dan `bacaBenar` untuk benar salah, semuanya
tanpa izin internet. Empat kata simpan teks dan berkas:
`simpanTeksAtomik nama isi` dan `hapusBerkas nama`
menghasilkan benar salah, `bacaTeks nama` menghasilkan
teks, dan `adaBerkas nama` menghasilkan benar salah,
semuanya di folder pribadi aplikasi tanpa izin internet.
Jenisnya diperiksa sebelum jalan dan masukan salah jenis
ditolak berpesan Indonesia. Rinciannya di ATURAN-BAHASA.md
bagian Berkas dan operasi bit. Kata `bagiBulat a b`
menghasilkan angka bulat dipotong ke arah nol untuk
hitungan titik tetap, misalnya kali berskala suara;
masukan wajib angka atau desimal (desimal dipotong ke
angka dulu), masukan teks ditolak sebelum jalan, dan
pembagi nol melempar Kesalahan bernomor baris sama `bagi`
dan `sisaBagi`. Rinciannya di ATURAN-BAHASA.md bagian
Hitung. Dua kata jaringan aman pilihan 23:
`kirimTeksAman alamat isi daftarTuan` menghasilkan teks
lewat POST https dan `ambilByteAman alamat daftarTuan`
menghasilkan byte lewat GET https, keduanya daftar tuan
persis dan jalur TLS `ambilTeksAman` yang sama, izin
internet tepat sekali hanya bila kata itu dipakai.
Kepala `tanpa internet` sebelum layar pertama menyatakan
program bekerja penuh tanpa internet dan menolak izin
internet, kata jaringan, dan kata server berpesan
Indonesia bernomor baris. Unsur layar `geser "Label" nilai
namaGlobal minimal -12 maksimal 12 ketika berubah
namaFungsi` adalah penggeser terikat global angka atau
desimal, label dan nilai kini terbaca satu kali.
Rinciannya di ATURAN-BAHASA.md bagian Jaringan aman dan
Layar tampilan.
Satu baris satu unsur, ditutup `selesai layar`. Label unsur wajib
ada dan cukup satu kali di layarnya; label kosong, label dobel,
label beremoji, tombol tanpa penangan, penangan yang belum
dibuat, dan layar tujuan yang tidak ada ditolak sebelum layar
dibuka. Ketukan menjalankan fungsi Nusantara, isian, centang,
dan pilihan dibaca program, dan tulisan keadaan mengikuti nilai
yang diubah dengan `ubah`.

```text
buat pilihan sama dengan "belum dipilih"
layar "Warung Nusantara"
judul "Menu hari ini"
baris menu "Nasi ayam" "Rp15.000" ketuk pilihMenu
isian namaPembeli "Nama pembeli"
tombol "Pesan sekarang" ketuk pesanSekarang
selesai layar
```

## Keadaan pohon ini

Pohon repo ini berisi 20 berkas dan tidak lagi memuat berkas
Java, Kotlin, XML, atau Gradle. Badan aplikasinya ditulis
Bahasa Nusantara di
`nusantara/badan/badan-nusantara-app.nusantara`: beranda menu,
program contoh, editor, kata kunci, pengaturan suara, dan
bantuan, dengan nama Nusantara sekali dan versi sekali di
setiap layar yang menampilkannya, serta nama dan versi
diucapkan saat aplikasi dibuka. Penyusunnya juga Bahasa Nusantara di
`nusantara/penyusun/penyusun-umum5.nusantara`, disertai badan
contoh program, jaringan aman, runtime, desain layar PLA,
pembangkit sumber daya, dan uji kesetaraan, semuanya berkas
`.nusantara`.

Kata layar profesionalnya satu bahasa dengan perintahnya:
daftar menu berisi butir berketerangan, bagian, garis, info,
keadaan, banner, kemajuan, memuat, ikon, bilah atas, centang,
pilih satu, kosong, tombol utama dan kedua, dialog tanya
dengan ya dan tidak, isian dua arah, suara sistem berbahasa
Indonesia, dan animasi yang menghormati pengaturan HP. Label
setiap layar wajib tepat satu kali; label dobel dan label yang
memuat kata peran ditolak penyusun sebelum aplikasi dibuat.

CI tidak memakai Java, JDK, atau Gradle. Benih penjalannya
cermin Python `ci/susun_gabungan.py` yang diselaraskan dengan
penyusun Nusantara, dijalankan `ci/bangun.py`, dijaga
`ci/gerbang.py` yang menolak sisa berkas lama, dan hasilnya
diperiksa `ci/periksa_apk.py`. Kepala program menyatakan nama,
versi, paket, dan izin beralasan dalam kata Indonesia;
penyusun yang menuliskannya ke manifes aplikasi, penulis
program tidak menyentuh XML.

Berkas `program/teka-teki-cerdas.nusantara` tetap disimpan apa
adanya dan tidak dibangun CI. Ia bukan bukti selesai sebelum
Bahasa Nusantara terbukti penuh di HP.

Keadaan jujurnya: badan dan penyusun Nusantara sudah
tersusun dua tahap di CI GitHub Actions menjadi APK uji
hijau dan lulus pemeriksa APK, tetapi belum terbukti
terpasang dan terbaca rapi dengan TalkBack di HP Galaxy
A06 dan belum ditandatangani kunci bersama
PLA. Selama bukti itu belum ada, keadaan ini tidak disebut
100 persen.

Frasa suara equalizer (`pilih lagu` sampai `matikan suara
global`) membangkitkan pemutar dan mesin equalizer sendiri
hanya bila dipakai, tanpa izin internet. Kata `putarPCM`
memutar blok PCM 16 bit mono buatan program sendiri lewat
jalur audio yang sama untuk suara sintesis mandiri. Aturan lengkap
ada di [ATURAN-BAHASA.md](ATURAN-BAHASA.md).
Perbandingan jujur dengan Java, XML, HTML, dan bahasa antarmuka
terbaru, beserta peta jalan tahap berikutnya, ada di
[PERBANDINGAN.md](PERBANDINGAN.md).

## Keadaan tanda tangan

CI menilai secret dalam tiga keadaan. Empat secret
lengkap (`PLA_KEYSTORE_BASE64`, `PLA_KEYSTORE_PASSWORD`,
`PLA_KEY_ALIAS`, `PLA_KEY_PASSWORD`) berarti rilis kunci
bersama PLA: kunci dibuka dengan pembuka PKCS#12 yang
sudah tertanam di penjalan ini dan sidiknya diverifikasi.
Secret sebagian gagal terang tanpa APK, menyebut nama
yang kurang. Tidak ada secret sama sekali berarti APK
uji bertanda kunci uji/debug diterbitkan berlabel jujur
belum kunci bersama dan tidak masuk PLA Store, supaya
tetap bisa diuji coba; tidak berpura-pura memakai kunci
bersama. Belum terbukti dengan secret sungguhan di
CI Actions. Aplikasi ini
tidak dimasukkan ke katalog PLA Store.
