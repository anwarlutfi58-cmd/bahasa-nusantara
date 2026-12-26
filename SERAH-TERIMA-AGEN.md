# Serah Terima Agen — Bahasa Nusantara

Disusun 24 Desember 2026 atas perintah Bos. Berkas ini pengait semua
agen yang mengerjakan Bahasa Nusantara, supaya saling berkait dan
saling bekerja sama, bukan berjalan sendiri-sendiri.

## Satu sumber kebenaran

Repo `anwarlutfi58-cmd/bahasa-nusantara` ini adalah satu-satunya
sumber kebenaran Bahasa Nusantara. Semua agen membaca dan menulis di
repo yang sama ini, bukan dari salinan zip. Zip hanya kiriman sesaat;
kalau isi zip dan isi repo berbeda, yang berlaku isi repo. Agen yang
baru memegang pekerjaan ini membaca berkas ini dulu, lalu
`ATURAN-BAHASA.md`, `README.md`, dan `CATATAN-RILIS.md`, sebelum
mengubah apa pun.

## Keadaan sekarang

- Aturan bahasa versi 0.9, 46 kata kunci sintaks, satu perintah satu
  baris, blok ditutup penutup bernama, pesan kesalahan Bahasa
  Indonesia menyebut baris dan perbaikannya.
- Badan aplikasi dan penyusunnya ditulis Bahasa Nusantara sendiri di
  pohon repo ini, tanpa Java, Kotlin, XML, atau Gradle. Benih CI
  masih cermin Python yang diselaraskan dengan penyusun Nusantara.
- Tanda tangan bersama PLA sudah terpasang di repo ini dan terbukti:
  rilis v0.8.19 terbit tanpa label uji dan sidik sertifikatnya cocok
  dengan kunci bersama PLA. Nilai rahasia tidak pernah ditulis di
  repo atau berkas ini.
- Uji coba di HP sudah Bos lakukan sendiri.

## Pembagian kekuatan dua jalur

Bahasa Nusantara tumbuh lewat dua jalur, dan keduanya berguna:

- Jalur repo ini: bahasa dan penyusun mandiri. Badan aplikasi dan
  penyusun ditulis Bahasa Nusantara, aturan bahasa satu untuk
  tampilan dan perintah, label TalkBack wajib tepat sekali. Kuatnya
  di kemandirian bahasa.
- Jalur zip lama 21 Desember 2026: kompiler Python, runtime asli
  bahasa C, mesin DSP, gema, crossover, equalizer, dan ratusan
  preset. Kuatnya di mesin suara dan runtime asli di HP. Lemahnya,
  kompiler dan runtime-nya belum ditulis Bahasa Nusantara sendiri.

## Arah gabungan

Bahasa dan penyusun resmi diambil dari repo ini. Mesin DSP dan
runtime asli dari jalur lama dimasukkan bertahap ke repo ini, satu
bagian sekali jalan, masing-masing dengan uji yang membuktikannya,
tanpa merusak aturan bahasa yang sudah beku. Tujuan akhirnya
aplikasi PLA dibangun dengan Bahasa Nusantara sebagai bahasa
utamanya, bukan lagi XML dan Java.

## Langkah gabungan yang sudah selesai

- Langkah pertama, 24 Desember 2026: mesin DSP dan gema jalur lama
  masuk repo ini sebagai referensi di `jalur-lama/dsp/`, berisi
  `dsp.c`, `dsp.h`, `gema.c`, `gema.h` apa adanya dari zip lama
  21 Desember 2026, dan `CATATAN.md` berisi asal-usul, sidik
  SHA-256, keadaan jujur, dan rencana pengaitannya. Berkas-berkas
  itu belum terhubung ke penyusun, belum dikompilasi CI, dan belum
  mengubah bunyi aplikasi apa pun. Daftar putih gerbang CI
  diperbarui sekalian supaya berkas serah terima ini dan folder
  referensi itu tidak membuat build merah.
- Langkah kedua, 24 Desember 2026: uji tuan rumah jalur lama
  `runtime/uji_dsp.c` masuk repo apa adanya sebagai
  `jalur-lama/dsp/uji_dsp.c` dan dijalankan sungguhan di komputer
  melawan mesin langkah pertama (sidik git berkas mesin di repo
  cocok persis dengan zip lama). Hasilnya `SEMUA LULUS
  (0 kegagalan)`, 16 kelompok uji, kompilasi bersih tanpa
  peringatan. Bukti angka lengkap di `jalur-lama/dsp/HASIL-UJI.md`:
  band +12 dB terukur +11,99 dB dan -12 dB terukur -12,01 dB,
  32 band semua +12 dB puncak keluaran 0,9651 tanpa NaN, gema
  pantulan 200 ms terukur 22,62059 dan ulangan 400 ms 0,58210
  dengan puncak 0,500, gema mati ekor 0,000000, equalizer kanal
  kiri saja RMS kiri 0,2815 kanan tetap 0,0707 (stereo tidak
  terbalik). Ini uji mesin di komputer, bukan penilaian kualitas
  suara di HP Bos. Mesin masih belum terhubung ke penyusun dan
  belum mengubah bunyi aplikasi apa pun. Daftar putih gerbang CI
  diperbarui menjadi 29 jalur sekalian.

## Langkah gabungan berikutnya

1. Kaitkan mesin itu ke kata suara Nusantara `putarPCM`, lalu ke
   frasa equalizer (`pilih lagu` sampai `matikan suara global`),
   satu bagian sekali jalan dengan uji yang membuktikannya.
2. Tulis ulang bertahap menjadi kata dan runtime Nusantara
   sendiri; berkas C pensiun hanya sesudah penggantinya terbukti
   sama bunyinya.
3. Berikutnya crossover, equalizer, dan preset `.nus` jalur lama,
   lalu runtime asli, dengan cara yang sama.

- Perbaikan sinkron status, rotasi, write, dan cache
  pengaturan, 26 Desember 2026: audit diam-diam atas
  Equalizer v1.0.21, vonis Bos belum ada. Ekor
  jalankanAudio menulis balik laguBerbunyi,
  nadaBerbunyi, labelPutar, statusEqualizer sebelum
  keadaanAudio dinolkan; onResume menyegarkan status
  dari keadaanAudio dan tulisan layar; nada contoh
  ikut sinkron. berhentiLagu onDestroy peluncur
  hanya bila isFinishing dan bukan
  isChangingConfigurations: cek isFinishing itu
  satu-satunya yang sah, hanya di onDestroy
  peluncur, tetap terlarang di tungguJeda dan
  runtime mana pun. Write AudioTrack negatif atau
  trek hilang gagal terang, write nol sesaat
  ditunggu terbatas, jeda bukan gagal. Medan badan
  di-cache sekali dari Hitung, 27 Field, dan
  bacaPengaturanEq serta hitungKoefisien hanya bila
  versiPengaturan atau laju sampel berubah, tanpa
  refleksi-exception berkala. Karakter, volume, DSP
  tidak diubah; kuras codec dilewati karena risiko.
  Gerbang periksa_apk menolak v1.0.21, menerima
  v1.0.22. Equalizer v1.0.22 uji dan Nusantara
  v0.8.30 menunggu vonis Bos di Galaxy A06; emulator
  rusak dini sesi ini, bunyi belum terbukti.
- Perbaikan kembali-dari-menu dan patah-patah, 26
  Desember 2026: akar lagu sunyi sesudah tombol
  Kembali Equalizer v1.0.20 adalah tungguJeda yang
  memeriksa isFinishing konteks layar depan; menu yang
  finish terbaca sebelum Beranda onResume. Peringatan
  umum: jangan memakai isFinishing atau konteks layar
  depan sebagai sinyal berhenti di runtime
  multi-Activity; sinyal berhenti hanya mintaBerhenti
  dari berhentiLagu. Blok itu dihapus berpasangan
  penyusun dan cermin kedua repo, gerbang periksa_apk
  menolaknya dan terbukti menolak v1.0.20. Sekalian
  penampung AudioTrack max(4x minBuffer, 65536) cap
  131072, prioritas utas audio -16, chunk codec besar
  diiris sampai habis, write sampai tuntas, play
  sesudah write pertama. Equalizer v1.0.21 uji dan
  Nusantara v0.8.29 menunggu vonis Bos di Galaxy A06;
  emulator repro rusak sesi ini, belum disebut
  terbukti bunyinya.
- Perbaikan pemilih berkas Equalizer, 24 Desember 2026:
  penyusun dan cermin berpasangan di repo ini dan repo
  pla-equalizer mendapat penangkap galat penuh jalur
  pilih lagu, cadangan pemilih isi audio, dan penanda
  tahap, sesudah Bos melaporkan pemilih v1.0.13 crash.
  Equalizer v1.0.14 uji menunggu uji Bos di Galaxy A06;
  belum disebut terbukti sebelum vonis Bos.

## Yang belum selesai

- Unsur tampilan lanjutan seperti tanggal dan peta.
- Keserempakan dan pustaka besar.
- Bagian waktu dan suara di pustaka.
- Penyusun menyusun dirinya sendiri, editor membacakan struktur
  program.
- Aplikasi PLA yang dipakai Bos sehari-hari dibangun dengan
  Nusantara.

## Aturan kerja bersama

- Satu versi aturan beku. Kata kunci dan aturan bahasa tidak berubah
  diam-diam; perubahan kata kunci menaikkan versi aturan dan dicatat
  di `CATATAN-RILIS.md`.
- Uji kesetaraan wajib hijau sebelum rilis, supaya penyusun dan
  cerminnya tidak berpisah jalan.
- Label TalkBack tepat sekali: setiap nama dan label tampil dan
  terbaca satu kali, tidak dobel.
- Jangan mengubah yang sudah Bos uji di HP tanpa mencatat perubahan
  dan alasannya di `CATATAN-RILIS.md`.
- Setiap agen yang selesai bekerja memperbarui berkas ini bila
  keadaan berubah, supaya agen berikutnya melanjutkan, bukan
  mengulang dari awal.
- Perbaikan pemilih berkas Equalizer kedua, 25 Desember
  2026: Bos melaporkan v1.0.14 masih error memilih lagu.
  Intent kembali ke bentuk terbukti v1.0.12 tanpa
  addFlags izin URI, izin persisten dimasker dari hasil,
  galat pemilih/hasil diumumkan persis namanya.
  Equalizer v1.0.15 uji menunggu vonis Bos.
- Perbaikan pemilih berkas Equalizer ketiga, 25 Desember
  2026: audit DEX menemukan hasil pilihan bisa gagal
  diam-diam (konteks tidak disegarkan, galat ditelan,
  catatan crash palsu, tahap selesai sebelum tersimpan).
  Konteks kini dipasang dari layar penerima hasil, galat
  diumumkan persis, catatan palsu dihapus. Equalizer
  v1.0.16 uji / Nusantara v0.8.25 menunggu vonis Bos;
  belum terbukti di Galaxy A06.

- Perbaikan pemilih berkas Equalizer keempat dan
  pemisahan berkas, 25 Desember 2026: Bos menekankan
  regresi v1.0.12 bisa memilih lagu, sesudahnya
  memilih crash, nada contoh juga crash. Banding
  persis v1.0.12 lawan v1.0.13 sampai v1.0.17:
  intent/DSP sama, yang baru hanya diagnostik dan
  handler global killProcess. Semua panggilan
  diagnostik dicabut dari jalur pemilih, pemutar,
  nada contoh, utas audio, buatTrek, dan pembaca
  berkas di penyusun umum5 dan cermin susun_gabungan
  kedua repo identik; definisi diagnostik masih ada
  tetapi tidak dipanggil dari jalur mana pun.
  Perilaku pemilih kembali persis v1.0.12, perkerasan
  Putar dan decoder lunak v1.0.13 dijaga, catch-all
  mengumumkan galat persis tanpa keluar, konteks
  onActivityResult dipasang sungguhan dari this di
  kedua sisi dan tidak ditimpa ambilKonteks.
  Pemisahan berkas atas arahan Bos: badan Equalizer
  terpisah di pla-equalizer nusantara/bagian
  (01 kepala-beranda, 02 layar equalizer/crossover,
  03 pengaturan-utama, 04 pemilih-lagu, 05 pemutar,
  06 fungsi equalizer/crossover), digabung
  ci/bangun.py urut nama berkas, gabungan persis
  badan lama byte-identik. Batas jujur: penyusun
  Bahasa Nusantara belum mendukung impor antar
  berkas dan bootstrap menyusun penyusun dari satu
  sumber, jadi penyusun-umum5 dan cerminnya masih
  satu berkas masing-masing dengan modul runtime
  pemilih, pemutar, dan equalizer/crossover terpisah
  jelas di dalamnya; jangan mengklaim berkas penyusun
  sudah terpisah penuh. Equalizer v1.0.18 uji /
  Nusantara v0.8.26 menunggu vonis Bos; belum
  terbukti di Galaxy A06 dan emulator.
- Perbaikan akar Equalizer kelima, 25 Desember 2026:
  reproduksi emulator resmi membuktikan akar crash
  sejak v1.0.13 bukan intent/diagnostik: buatDecoder
  mengembalikan MediaCodec tetapi emisi kembali
  memakai return 0x0F di dua titik, seharusnya
  return-object 0x11, ART menolak RuntimeFrasa
  dengan VerifyError saat Pilih lagu/Nada
  contoh/onPause pertama disentuh; v1.0.12 bisa
  memilih karena decoder lunak belum ada.
  Diperbaiki berpasangan penyusun umum5 dan cermin
  susun_gabungan kedua repo. Audit seluruh DEX:
  konteks, umumkan, jalankanAudio, keadaanAudio,
  mintaBerhenti diakses private lintas kelas (pasti
  IllegalAccessError), kelimanya kini public static
  kedua sisi. Kembali jatuh-tembus hasil byte cermin
  menjadi return-object sama penyusun (137 titik di
  DEX penyusun). Gerbang periksa_apk kedua repo
  menolak return kategori salah vs proto dan akses
  private lintas kelas, terbukti menolak APK
  v1.0.18 lama; audit DEX akhir 0 temuan, bootstrap
  gen1 sama gen2 byte-identik. Bukti ketuk emulator
  Android 14 x86_64 pada Equalizer v1.0.19 uji
  akhir: Beranda terbuka, Pilih lagu membuka
  pemilih tanpa FATAL, lagu contoh dipilih kembali
  ke Beranda, Putar menjadi Berhenti status Lagu
  diputar utas MediaCodec hidup, Berhenti
  mengembalikan Putar, Nada contoh diputar, menu
  Equalizer/Crossover/Preset/Pengaturan/Bantuan
  terbuka dan kembali, pid sama, logcat tanpa
  FATAL/VerifyError/IllegalAccessError. Emulator
  tanpa audio, bunyi tidak didengar di sini.
  Equalizer v1.0.19 uji / Nusantara v0.8.27
  menunggu vonis Bos di Galaxy A06; jangan klaim
  terbukti di HP Bos sebelum vonisnya.
- Perbaikan akar Equalizer keenam, 25 Desember 2026:
  Bos melaporkan v1.0.19 lagu mati sesudah keluar
  menu Equalizer/Crossover/Preset, status tetap
  membacakan sedang diputar. Akarnya model layar:
  penyusun membuat tiap layar Activity sendiri dan
  onDestroy semua layar memanggil berhentiLagu, jadi
  menutup menu membunuh lagu Beranda, sedangkan
  status dan label badan tidak disentuh runtime.
  Cermin memakai satu Activity LayarUtama dengan
  tumpukan internal, jadi onDestroy di sana memang
  hanya saat aplikasi ditutup; jangan menyamakan
  onDestroy dengan aplikasi ditutup di penyusun.
  Kini berhentiLagu di onDestroy hanya layar utama
  (layar pertama, jalur lama LayarUtama), layar menu
  hanya tutupSemua, dan onResume tiap layar
  menyegarkan konteks RuntimeFrasa lewat
  pasangKonteks, kini ada di penyusun sama cermin,
  serta konteks PustakaBerkas di penyusun, supaya
  isFinishing di tungguJeda tidak membunuh utas dari
  konteks menu yang sudah finish. Gerbang
  periksa_apk kedua repo menolak onDestroy layar
  bukan peluncur manifes yang memanggil berhentiLagu
  dan mewajibkan onResume pasangKonteks tiap
  Activity, terbukti menolak APK v1.0.19 lama.
  Bootstrap gen1 sama gen2 byte-identik. Bukti ketuk
  emulator urutan baru, Putar lalu buka dan kembali
  tiap menu selagi berbunyi, menyusul. Equalizer
  v1.0.20 uji / Nusantara v0.8.28 menunggu vonis Bos
  di Galaxy A06; jangan klaim bunyi sesudah keluar
  menu terbukti sebelum vonisnya.
