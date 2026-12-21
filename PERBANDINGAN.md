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
- Data bernama sejak aturan 0.5 meniru record Java: isi
  dinyatakan sekali dengan nama dan jenis, nilai tetap, sama
  menurut isi, dibaca dengan kata punya tanpa titik. Kesalahan
  terstruktur coba tangkap lempar menjadikannya nilai Kesalahan
  berisi pesan dan baris, meniru try catch dan gagasan Rust
  bahwa kesalahan adalah nilai, tanpa kurung kurawal.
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
- Milik kita sendiri: aturan, penafsir, dan penyusunnya
  kita yang menentukan, tidak bergantung Google, Apple, atau
  Meta.

## Keadaan Nusantara hari ini, jujur

Sudah ada di pohon ini dan hijau di CI GitHub Actions:

- 46 kata kunci sintaks aturan 0.9, satu perintah satu baris,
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
- Data bernama dan kesalahan terstruktur tahap keempat aturan
  0.5: bentuk menyatakan isi data dan jenisnya, punya membaca
  isi, coba tangkap lempar menangani kesalahan sebagai nilai
  Kesalahan, dan penghentian keamanan tidak bisa ditangkap.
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
- Pustaka aturan 0.7, 47 fungsi bawaan bersama ambilTeks
  aturan 0.9 ditambah enam kata berkas (sidikBerkas,
  ukuranBerkas, salinBerkas, crc32Berkas, pindahBerkas,
  samaBerkas) dan bukanBit sesudahnya, nama Indonesia untuk
  angka, teks, daftar, fungsi tingkat tinggi ubahSetiap serta
  saringIsi, dan menyimpan data di HP (simpanData, bacaData,
  adaData, hapusData, kunciData) dengan format NSD1 milik
  kita, meniru pustaka Kotlin, Java, dan Rust serta
  penyimpanan kunci nilai DataStore; operasi daftar
  menghasilkan daftar baru, jenisnya diperiksa sebelum jalan,
  kesalahannya Bahasa Indonesia, data bekerja tanpa internet.
- Jaringan aman aturan 0.9 ada di bahasa dan badan aplikasi
  menyatakan izin internet beralasan di kepalanya:
  ambilTeks hanya https port 443, alamat lokal dan nomor
  IP mentah ditolak sebelum jaringan disentuh, alamat hasil
  DNS diperiksa tidak pribadi lalu sambungan dipaku ke
  alamat itu dengan SNI dan pemeriksaan sertifikat sistem,
  pengalihan paling banyak tiga kali dan diperiksa ulang,
  isi teks atau json dibatasi 262.144 huruf, tanpa pustaka
  jaringan pihak lain. Program tanpa ambilTeks tetap penuh
  tanpa internet.
- Gambar dan animasi aturan 0.8: gambar memakai ikon garis
  buatan sendiri dengan keterangan wajib satu kali atau kata
  hiasan yang dilewati pembaca layar, dan setiap unsur boleh
  diakhiri animasi memudar, geser, atau membesar sekali jalan
  yang mati bila skala animasi sistem dimatikan pengguna.
- Program contoh berjumlah 22 di badan aplikasi. Uji
  perilaku, semantik TalkBack, dan tangkapan layar pohon
  ini belum terbukti di CI Actions maupun HP Galaxy A06.
- Keamanan jalan sejak awal: batas langkah, batas kedalaman
  panggilan, batas waktu, tombol hentikan; izin internet
  hanya dipakai saat program sendiri memanggil ambilTeks,
  lalu lintas tanpa enkripsi tetap dilarang.
- Penyusun langsung Nusantara: badan aplikasi dan
  penyusunnya ditulis Bahasa Nusantara di pohon 20 berkas
  tanpa Java, Kotlin, XML, dan Gradle. Kepala program
  menyatakan nama, versi, paket, dan izin beralasan dalam
  kata Indonesia; kata layar profesionalnya daftar butir,
  bagian, info, keadaan, banner, kemajuan, ikon, bilah atas,
  centang, pilih satu, dialog tanya, isian dua arah, dan
  suara sistem berbahasa Indonesia, dengan label tepat satu
  kali yang dijaga penyusun. Benih CI cermin Python
  diselaraskan dengan penyusun itu dan menyusun badan
  aplikasi lokal menjadi APK uji yang lulus pemeriksa APK.

Belum ada, dan tidak diklaim ada:

- Unsur tampilan lanjutan seperti tanggal dan peta.
- Keserempakan dan pustaka besar.
- Bukti terpasang dan terbaca rapi dengan TalkBack di HP
  Galaxy A06, hijau di CI Actions sungguhan, dan tanda
  tangan kunci bersama PLA. Selama bukti itu belum ada,
  keadaan ini tidak disebut 100 persen dan belum
  mengungguli bahasa lain untuk kebutuhan kita.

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
4. Data bernama dan kesalahan terstruktur. Selesai pada aturan
   0.5: bentuk dengan isi berjenis, punya, dan coba tangkap
   lempar dengan penutup selesai coba. Buktinya contoh Data
   barang dan kesalahan dan uji otomatisnya di CI.
5. Pustaka dasar kita. Bagian angka, teks, daftar, dan fungsi
   tingkat tinggi selesai pada aturan 0.6 dengan 41 fungsi
   bawaan. Bagian menyimpan data selesai pada aturan 0.7:
   simpanData, bacaData, adaData, hapusData, kunciData dengan
   format NSD1 milik kita di penyimpanan pribadi HP, bekerja
   penuh tanpa internet, buktinya contoh Simpan catatan yang
   nomor kunjungannya naik setiap dijalankan. Bagian waktu dan
   suara menyusul dengan izin dinyatakan terang di awal
   program dan ditolak bila tidak dinyatakan.
6. Penyusun langsung Nusantara. Badan aplikasi dan
   penyusunnya ditulis Bahasa Nusantara di pohon tanpa
   Java, Kotlin, XML, dan Gradle; benih CI cermin Python
   menyusunnya lokal menjadi APK uji yang lulus pemeriksa
   APK. Bukti selesai penuh tahap ini masih menunggu:
   hijau di CI Actions sungguhan, ditandatangani kunci
   bersama, terpasang di HP Bos, dan terbaca rapi dengan
   TalkBack tanpa label dobel.
7. Mandiri penuh. Penyusun menyusun dirinya sendiri,
   editor membacakan struktur program, dan aplikasi PLA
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
- Pembangkitan kode Kotlin, KotlinPoet Square:
  https://square.github.io/kotlinpoet/code-control-flow/
- Peta sumber, standar ECMA-426:
  https://tc39.es/ecma426/
- Pilihan penyusun Kotlin, dokumentasi Kotlin:
  https://kotlinlang.org/docs/compiler-reference.html
