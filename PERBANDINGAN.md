# Perbandingan Bahasa Nusantara

Dokumen ini perbandingan jujur dan terukur, sesuai perintah
Bos rasa: pelajari hingga profesional, jangan sampai kita kalah
dengan Java, XML, HTML, ataupun yang terbaru. Yang mereka bisa
ditulis apa adanya. Kelemahan mereka untuk tunanetra ditulis
apa adanya. Kemampuan penting yang belum dimiliki Nusantara
ditulis sebagai peta jalan konkret di bagian akhir, bukan janji
kosong.

## Ukuran contoh yang sama

Layar yang sama, warung dengan judul layar, judul kelompok, dua
baris menu berharga yang bisa diketuk, satu isian nama, tulisan
keadaan, dan satu tombol pesan beserta penangan ketuknya, diukur
ulang pada 15 Desember 2026 sesudah kata tampilan aturan 0.2
selesai:

| Bahasa | Baris | Huruf | Simbol struktur |
| --- | ---: | ---: | ---: |
| Nusantara | 19 | 738 | 0 |
| HTML dan JavaScript | 23 | 727 | 90 |
| Jetpack Compose dan Kotlin | 21 | 837 | 66 |
| XML Android dan Java | 35 | 1957 | 114 |

Catatan jujur atas ukuran itu: HTML dan JavaScript sedikit
lebih pendek hurufnya, tetapi memakai dua bahasa dan 90 simbol
struktur. Nusantara paling sedikit barisnya dan nol simbol
struktur, dalam satu bahasa untuk tampilan dan perintah.
Simbol struktur yang dihitung adalah kurung kurawal, kurung
biasa, titik koma, tanda lebih kecil, lebih besar, sama dengan,
tambah, dan dolar, di luar tanda kutip teks. Bagi pembaca
layar, setiap simbol itu dibacakan atau harus dilewati satu per
satu, jadi nol simbol berarti yang didengar hanya kata dan
isinya. Contoh Nusantara yang diukur adalah program layar
warung yang sama dengan contoh Warung Nusantara di aplikasi,
dipadatkan menjadi dua baris menu.

## Java

Yang Java bisa:

- Bahasa perintah umum yang matang puluhan tahun: kelas,
  antarmuka, pewarisan, generik, pengecualian, benang dan
  keserempakan, pustaka sangat besar.
- Berjalan di banyak tempat lewat mesin virtualnya, dan menjadi
  bahasa lama Android.
- Pemeriksaan jenis yang kuat sebelum program berjalan, alat
  bantu dan dokumentasi sangat banyak.

Kelemahannya untuk tunanetra:

- Kata kuncinya Bahasa Inggris dan simbolnya banyak: kurung
  kurawal, titik koma, tanda sama dengan, panah, dan anotasi.
  Dibacakan pembaca layar, struktur tenggelam di antara simbol.
- Blok ditutup kurung kurawal yang tidak bernama. Mendengar
  kurung tutup tidak memberi tahu blok apa yang berakhir.
- Pesan kesalahan Bahasa Inggris dan sering menyebut istilah
  mesin, bukan perbaikan dalam bahasa pengguna.
- Untuk tampilan Android cara lama, Java tidak cukup sendiri:
  harus ditambah XML, jadi dua bahasa untuk satu layar.

Bagaimana Nusantara menyamai atau melampaui:

- Satu bahasa kata Indonesia untuk perintah dan tampilan,
  dibuktikan layar warung dan layar PLA sederhana aturan 0.2.
- Blok ditutup penutup bernama: `selesai jika`,
  `selesai ulangi`, `selesai fungsi`. Yang didengar adalah
  nama bloknya, bukan simbol.
- Kesalahan berbahasa Indonesia, menyebut baris dan perbaikan.
- Jenis nilai diperiksa sebelum jalan sejak aturan 0.4, dengan
  nama jenis kata Indonesia dan kosong yang dinyatakan terang.
- Yang belum menyamai Java ditulis di peta jalan:
  pengelompokan data, penanganan kesalahan terstruktur,
  keserempakan, dan pustaka.

## XML

Yang XML bisa:

- Bahasa penanda umum untuk data dan tata letak. Tata letak
  Android cara lama ditulis XML: setiap tampilan, ukuran,
  warna, dan label aksesibilitas dinyatakan sebagai atribut.
- Ketat dan bisa diperiksa mesin, dipakai luas untuk pertukaran
  data antar sistem.

Kelemahannya untuk tunanetra:

- Paling banyak simbol di antara yang dibandingkan di sini:
  tanda lebih kecil dan lebih besar di setiap penanda, garis
  miring penutup, petik di setiap nilai, dan nama atribut
  panjang Bahasa Inggris seperti `android:layout_width`.
- Penanda penutup mengulang nama penanda pembuka, jadi nama yang
  sama terbaca dua kali untuk satu unsur. Itu persis tulisan
  dobel yang dilarang aturan tampilan Bos rasa.
- XML hanya tampilan dan data, tidak bisa memberi perintah.
  Satu layar Android cara lama berarti XML ditambah Java atau
  Kotlin, dua bahasa yang harus dijaga cocok satu sama lain.
- Label TalkBack adalah atribut tambahan yang mudah lupa
  ditulis, dan tidak ada yang memaksa label itu ada.

Bagaimana Nusantara menyamai atau melampaui:

- Kata tampilan Nusantara satu baris satu unsur sejak aturan
  0.2, tanpa penanda pembuka dan penutup yang mengulang nama.
- Label yang dibacakan TalkBack adalah bagian wajib dari kata
  tampilan, bukan atribut tambahan. Unsur tanpa label tidak
  lolos pemeriksaan, mengikuti aturan Bos: setiap nama dan
  label tampil dan terbaca satu kali.
- Tampilan dan perintah dalam satu berkas dan satu bahasa,
  jadi tidak ada dua bahasa yang harus dijaga cocok. Ini sudah
  berjalan: contoh Warung Nusantara dan Layar PLA sederhana
  membuka layar nyata yang bisa diketuk dan diisi.

## HTML

Yang HTML bisa:

- Bahasa tampilan web yang berjalan di semua peramban, dengan
  unsur semantik seperti judul, daftar, tombol, dan formulir
  yang dipahami pembaca layar.
- Standar aksesibilitas web yang matang: urutan judul, label
  formulir, dan peran unsur.

Kelemahannya untuk tunanetra:

- Sama seperti XML, penanda pembuka dan penutup mengulang nama
  unsur, dan atributnya Bahasa Inggris.
- HTML tidak bisa memberi perintah sendiri. Harus ditambah
  JavaScript, dan untuk gaya ditambah CSS: tiga bahasa untuk
  satu halaman.
- Semantik yang baik bergantung kedisiplinan penulis. Unsur
  yang salah pakai membuat pembaca layar mengumumkan peran
  yang salah, dan tidak ada pemeriksaan yang memaksa benar.

Bagaimana Nusantara menyamai atau melampaui:

- Pelajaran semantik HTML diambil dan sudah berjalan: judul
  adalah judul, tombol adalah tombol, baris menu adalah baris
  menu, dan peran itu dinyatakan oleh kata tampilannya sendiri,
  bukan atribut terpisah.
- Satu bahasa menggantikan tiga: tampilan, gaya dasar, dan
  perintah ditulis dengan kata Indonesia yang sama.
- Pemeriksaan aturan menolak tampilan tanpa label dan nama
  yang terbaca dua kali sebelum program berjalan.

## Yang terbaru: antarmuka deklaratif

Yang terbaru untuk tampilan adalah cara deklaratif: Jetpack
Compose dengan Kotlin di Android, SwiftUI dengan Swift di
perangkat Apple, Flutter dengan Dart, dan React Native dengan
TypeScript. Keadaan menentukan tampilan, dan kerangka kerja
memperbarui bagian yang berubah. Cara ini sudah mengalahkan
cara lama XML ditambah perintah di semua platform besar.

Yang mereka bisa:

- Satu bahasa untuk tampilan dan perintah di dalam satu
  kerangka, tanpa XML. Ini membuktikan arah satu bahasa yang
  diperintahkan Bos rasa adalah arah yang benar.
- Keadaan layar dinyatakan sebagai nilai, daftar panjang
  digambar seperlunya, dan semantik aksesibilitas menyatu
  dengan unsur: label ikon wajib di Compose, judul bisa
  ditandai sebagai judul, pengumuman status bisa sopan.
- Pustaka unsur siap pakai, pratinjau visual, dan alat uji
  semantik yang matang.

Kelemahannya untuk tunanetra:

- Kata kuncinya tetap Bahasa Inggris dan simbolnya tetap
  banyak: kurung kurawal, kurung biasa, titik, panah, dan
  tanda dolar. Dibacakan, yang terdengar campuran kata asing
  dan simbol.
- Semantik yang baik tetap pilihan penulis, bukan kewajiban
  bahasa. Label bisa kosong, nama bisa dobel, dan tidak ada
  aturan bahasa yang menolaknya.
- Masing-masing terikat pemiliknya: Compose milik Google,
  SwiftUI milik Apple, Flutter milik Google, React Native
  milik Meta. Aturan dan masa depannya ditentukan pihak lain,
  persis ketergantungan yang ingin dilepas Bos rasa.

Bagaimana Nusantara menyamai atau melampaui:

- Cara deklaratifnya ditiru dan tahap pertama serta kedua
  selesai: tulisan keadaan mengikuti nilai yang diubah perintah
  ubah, satu kata tampilan satu unsur, baris menu seragam,
  daftar menu yang barisnya lahir dari isi daftar program,
  centang dan pilih satu terikat nama nilai, dan pindah antar
  layar dengan tumpukan layar milik program. Mesinnya meniru
  pola yang terbukti, aturannya identitas kita.
- Kata Indonesia dan penutup bernama membuat yang didengar
  hanya isi dan struktur, tanpa simbol dan tanpa kata asing.
- Aturan aksesibilitas Bos rasa menjadi hukum bahasa, bukan
  pilihan penulis: label wajib, nama dan versi satu kali,
  catatan tidak terpotong, urutan fokus sama dengan urutan
  tampilan. Program yang melanggar tidak berjalan.
- Milik kita sendiri: aturan, penafsir, dan nanti penyusunnya
  kita yang menentukan, tidak bergantung Google, Apple, atau
  Meta.

## Keadaan Nusantara hari ini, jujur

Sudah ada dan hijau di CI:

- 39 kata kunci sintaks aturan 0.4, satu perintah satu baris,
  penutup blok bernama termasuk selesai layar, pesan kesalahan
  Bahasa Indonesia.
- Nilai angka, teks, benar salah, kosong, daftar, dan fungsi,
  termasuk fungsi memanggil dirinya sendiri.
- Kata tampilan deklaratif tahap pertama: layar, judul,
  tulisan, baris menu, isian, tombol, ketuk, dan ubah. Layar
  menjadi layar nyata di aplikasi uji, ketukan menjalankan
  fungsi Nusantara dan hasilnya diumumkan, isian dibaca
  program, dan tulisan keadaan mengikuti nilai terbaru.
- Keadaan lanjutan tahap kedua aturan 0.3: daftar menu dalam
  nama daftar, centang, pilih satu, buka layar, dan tutup
  layar. Baris daftar lahir dari data program dan bertambah
  saat data ditambah, centang dan pilihan dibaca penangan,
  dan satu program berpindah antar layar dengan tombol kembali
  HP menutup layar program dulu.
- Jenis nilai tahap ketiga aturan 0.4: berjenis menyatakan
  jenis nilai dan masukan fungsi, menghasilkan menyatakan jenis
  hasil fungsi, jenis disimpulkan dari nilai awal, kosong hanya
  masuk bila dinyatakan atau kosong, daftar menjaga jenis
  isinya, dan kesalahan jenis ditolak sebelum program berjalan
  dengan pesan Indonesia menyebut barisnya.
- Pemeriksaan keamanan tampilan sebelum layar dibuka: label
  kosong, label dobel, label beremoji, kata terbaca dua kali,
  tombol tanpa penangan, dan penangan yang belum dibuat
  ditolak dengan pesan Indonesia menyebut barisnya.
- Uji otomatis lolos di CI, termasuk 17 program contoh, uji
  mesin tampilan dan penolakannya, uji semantik TalkBack layar
  hasil render, dan tangkapan layar hasil render yang diperiksa
  sebelum rilis.
- Keamanan jalan sejak awal: batas langkah, batas kedalaman
  panggilan, batas waktu, tombol hentikan, tanpa izin
  internet.

Belum ada, dan tidak diklaim ada:

- Unsur tampilan lanjutan seperti gambar dan tanggal. Aplikasi
  uji hari ini kerangkanya masih ditulis Kotlin; layar program
  contohnya yang ditulis Nusantara.
- Pengelompokan data bernama, penanganan kesalahan
  terstruktur, keserempakan, dan pustaka besar.
- Penyusun sendiri dan jalan di luar aplikasi uji.

## Peta jalan tahap berikutnya

Setiap tahap selesai hanya bila hijau di CI, ada uji otomatis
yang membuktikannya, dan Bos bisa mencobanya di HP.

1. Kata tampilan deklaratif. Selesai pada aturan 0.2: kata
   layar, judul, tulisan, baris menu, isian, dan tombol, satu
   baris satu unsur, label TalkBack wajib, nama satu kali.
   Buktinya contoh Layar PLA sederhana dan Warung Nusantara
   membuka layar nyata, dengan uji semantik dan tangkapan
   layar hasil render di CI.
2. Keadaan dan peristiwa lanjutan. Selesai pada aturan 0.3:
   daftar menu yang barisnya lahir dari isi daftar program,
   centang, pilih satu, buka layar, dan tutup layar. Buktinya
   contoh Belanja dinamis dan Pengaturan dua layar, dengan uji
   mesin, uji semantik TalkBack, dan tangkapan layar hasil
   render di CI.
3. Jenis nilai dan pemeriksaan sebelum jalan. Selesai pada
   aturan 0.4: berjenis dan menghasilkan dengan nama jenis kata
   Indonesia, jenis disimpulkan dari nilai awal, kosong
   dinyatakan terang dengan atau kosong, dan kesalahan jenis
   ditolak sebelum jalan. Buktinya contoh Jenis nilai terjaga
   dan uji penolakan salah jenis di CI.
4. Data bernama dan kesalahan terstruktur. Kelompok data
   dengan nama isinya, dan blok coba tangani kesalahan dengan
   penutup bernama. Bukti selesai: program contoh memakai
   keduanya dan uji otomatisnya hijau.
5. Pustaka dasar kita. Berkas, waktu, teks, angka, dan suara
   dengan nama Indonesia, izin dinyatakan terang di awal
   program dan ditolak bila tidak dinyatakan. Bukti selesai:
   program contoh membaca dan menulis berkasnya sendiri.
6. Penyusun ke Kotlin. Program Nusantara disusun menjadi
   Kotlin lalu APK lewat rantai build yang sama, ditandatangani
   kunci bersama, diedarkan lewat PLA Store. Bukti selesai:
   satu aplikasi PLA kecil hasil susunan Nusantara hijau dan
   terpasang di HP Bos.
7. Mandiri penuh. Mesin bytecode dan penyusun milik sendiri,
   editor yang membacakan struktur program, dan aplikasi PLA
   dibangun dengan Nusantara sebagai bahasa utamanya. Bukti
   selesai: aplikasi PLA yang dipakai Bos sehari-hari lahir
   dari Nusantara, bukan lagi dari XML dan Java.

## Sumber bacaan

- Semantik dan aksesibilitas Jetpack Compose, Android
  Developers: https://developer.android.com/develop/ui/compose/accessibility/semantics
- Codelab aksesibilitas Jetpack Compose, Android Developers:
  https://developer.android.com/codelabs/jetpack-compose-accessibility/index.html
- Perbandingan empat kerangka deklaratif pada layar yang sama,
  November 2026: https://medium.com/@praveenpali89/same-feature-four-codebases-building-one-screen-in-swiftui-jetpack-compose-react-native-and-faa5f575cf1d
- Keadaan dan daftar dinamis Jetpack Compose, Android
  Developers: https://developer.android.com/develop/ui/compose/state-hoisting
- Jenis, nilai, dan variabel Java, Java Language Specification:
  https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html
- Keamanan kosong Kotlin, dokumentasi Kotlin:
  https://kotlinlang.org/docs/null-safety.html
