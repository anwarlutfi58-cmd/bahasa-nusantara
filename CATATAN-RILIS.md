# Nusantara

Versi 0.8.30 (26 Desember 2026, sekelas PLA Equalizer
v1.0.22): audit diam-diam atas Equalizer v1.0.21
menemukan status dan tombol tidak disinkronkan saat
utas audio mati sendiri, onDestroy Beranda membunuh
lagu saat rotasi dan penghancuran latar, write
AudioTrack gagal membuang chunk diam-diam, dan
bacaPengaturanEq melempar 22 NoSuchFieldException
plus refleksi tanpa cache tiap baca karena medan
badan dicari di kelas layar padahal ada di Hitung.
Kini ekor jalankanAudio menyinkronkan laguBerbunyi,
nadaBerbunyi, labelPutar, dan statusEqualizer
sebelum keadaanAudio dinolkan, onResume menyegarkan
status dari keadaan nyata dan tulisan layar,
berhentiLagu onDestroy peluncur hanya bila
isFinishing dan bukan isChangingConfigurations,
write negatif atau trek hilang gagal terang dan
write nol sesaat ditunggu terbatas, medan badan
di-cache sekali dan koefisien hanya dihitung ulang
bila versiPengaturan atau laju sampel berubah.
Berpasangan penyusun umum5 dan cermin susun_gabungan
kedua repo; karakter, volume, dan hasil DSP tidak
diubah, kuras codec tambahan dilewati karena risiko.
Gerbang periksa_apk kedua repo diperluas, terbukti
menolak APK Equalizer v1.0.21 dan menerima v1.0.22;
isFinishing tetap terlarang di tungguJeda dan
runtime, hanya penjaga onDestroy peluncur.
Bootstrap gen1 sama gen2 byte-identik, dexdump
resmi dan soft-fail bersih. Aturan bahasa 0.9 tidak
berubah. Ditandatangani kunci bersama PLA di CI.
Emulator rusak dini sesi ini; bunyi Galaxy A06
menunggu vonis Bos.

Versi 0.8.29 (26 Desember 2026, sekelas PLA Equalizer
v1.0.21): akar lagu sunyi sesudah tombol Kembali dari
menu pada Equalizer v1.0.20 adalah balapan isFinishing
di tungguJeda melawan onResume Beranda; konteks layar
depan bukan sinyal berhenti. Blok isFinishing di
tungguJeda dihapus berpasangan penyusun umum5 dan
cermin susun_gabungan kedua repo, sinyal berhenti
hanya mintaBerhenti dari berhentiLagu. Gerbang
periksa_apk kedua repo menolak tungguJeda yang
memanggil Activity.isFinishing, terbukti menolak APK
Equalizer v1.0.20, dan mewajibkan
Process.setThreadPriority di jalankanAudio. Sekalian
perbaikan patah-patah tanpa mengubah karakter,
volume, atau hasil DSP: penampung AudioTrack
max(4x minBuffer, 65536) cap 131072 byte, prioritas
utas audio -16, chunk codec di atas 4096 short diiris
sampai habis tidak dibuang, write diulang sampai
tuntas, play sesudah write pertama berhasil.
Bootstrap gen1 sama gen2 byte-identik. Aturan bahasa
0.9 tidak berubah. Ditandatangani kunci bersama PLA
di CI. Emulator repro rusak pada sesi ini; bunyi
sesudah kembali dari menu belum terbukti di Galaxy
A06, menunggu vonis Bos.

Versi 0.8.28 (25 Desember 2026, sekelas PLA Equalizer
v1.0.20): akar lagu mati sesudah keluar menu
Equalizer/Crossover/Preset v1.0.19, status badan
tetap Lagu diputar. Penyusun membuat tiap layar
Activity sendiri dan onDestroy semua layar memanggil
berhentiLagu, jadi menutup menu membunuh lagu
Beranda. Kini berhentiLagu di onDestroy hanya dari
layar utama, layar menu hanya tutupSemua, dan tiap
layar mendapat onResume yang menyegarkan konteks
RuntimeFrasa lewat pasangKonteks, metode yang kini
ada juga di penyusun sama cermin, serta konteks
PustakaBerkas ke layar yang di depan. Diperbaiki
berpasangan penyusun umum5 dan cermin
susun_gabungan kedua repo; model layar cermin satu
Activity mendapat onResume setara. Gerbang
periksa_apk kedua repo menolak onDestroy layar bukan
peluncur manifes yang memanggil berhentiLagu,
mewajibkan berhentiLagu di onDestroy peluncur bila
runtime audio ada, dan mewajibkan onResume
pasangKonteks tiap Activity, terbukti menolak APK
Equalizer v1.0.19 lama. Bootstrap gen1 sama gen2
byte-identik. Aturan bahasa 0.9 tidak berubah.
Ditandatangani kunci bersama PLA di CI. Bukti ketuk
emulator urutan baru menyusul; belum terbukti bunyi
sesudah keluar menu di Galaxy A06, menunggu vonis
Bos.

Versi 0.8.27 (25 Desember 2026, sekelas PLA Equalizer
v1.0.19): akar crash Pilih lagu sejak Equalizer
v1.0.13 terbukti di emulator resmi, bukan intent dan
bukan diagnostik. buatDecoder mengembalikan
MediaCodec tetapi emisi kembalinya memakai return
kategori 1 (0x0F) di dua titik, seharusnya
return-object (0x11), jadi ART menolak kelas
RuntimeFrasa dengan VerifyError saat pertama
disentuh. Diperbaiki berpasangan penyusun umum5
dan cermin susun_gabungan kedua repo. Audit seluruh
DEX menemukan akses private lintas kelas yang pasti
IllegalAccessError: konteks, umumkan,
jalankanAudio, keadaanAudio, mintaBerhenti;
kelimanya kini public static di penyusun dan
cermin. Kembali jatuh-tembus fungsi hasil byte di
cermin diperbaiki menjadi return-object sama
penyusun, 137 titik kelas cacat yang sama di DEX
penyusun. Gerbang periksa_apk kedua repo kini
menolak return berkategori salah terhadap proto dan
akses anggota private lintas kelas, terbukti
menolak APK Equalizer v1.0.18 lama. Bootstrap
gen1 sama gen2 byte-identik. Bukti ketuk emulator
Android 14 pada Equalizer v1.0.19 akhir: pemilih
terbuka, lagu dipilih, Putar menjadi Berhenti,
Nada contoh jalan, semua menu terbuka dan kembali,
logcat bersih dari FATAL dan VerifyError. Aturan
bahasa 0.9 tidak berubah. Ditandatangani kunci
bersama PLA di CI. Belum terbukti di Galaxy A06,
menunggu vonis Bos.

Versi 0.8.26 (25 Desember 2026, sekelas PLA Equalizer
v1.0.18): penyusun dan cermin berpasangan mencabut
semua panggilan diagnostik v1.0.13
(tandaiTahap/catatCrash/pasangPenangkapCrash/
umumkanCatatanCrash) dari jalur pilih lagu, hasil
pilihan, Putar, nada contoh, utas audio, buatTrek,
dan pembaca berkas, sesudah Bos melaporkan regresi
memilih lagu dan nada contoh langsung keluar
sedangkan v1.0.12 bisa memilih. Perilaku pemilih
kembali persis v1.0.12, handler global tidak lagi
dipasang dan tidak ada killProcess, catch-all
mengumumkan nama galat persisnya tanpa keluar,
konteks hasil pilihan dipasang sungguhan dari layar
penerima di penyusun dan cermin. Perkerasan Putar
dan decoder lunak v1.0.13 dijaga. Badan Equalizer
terpisah per bagian dan digabung ci/bangun.py;
penyusun belum mendukung impor antar berkas, batas
itu dicatat jujur di SERAH-TERIMA-AGEN.md. Aturan
bahasa 0.9 tidak berubah. Ditandatangani kunci
bersama PLA di CI. Belum terbukti pemilih dan nada
contoh Equalizer di Galaxy A06, menunggu uji Bos.

Versi 0.8.25 (25 Desember 2026, sekelas PLA Equalizer
v1.0.16): penyusun dan cermin berpasangan mendapat
perbaikan hasil pemilih berkas. Konteks disegarkan
dari layar penerima hasil, galat hasil pilihan
diumumkan dengan nama galat persisnya, catatan crash
palsu cadangan pemilih dihapus, penanda tahap selesai
hanya sesudah lagu tersimpan atau dibatalkan, outs
onActivityResult disamakan. Aturan bahasa 0.9 tidak
berubah. Ditandatangani kunci bersama PLA di CI.
Belum terbukti pemilih Equalizer di Galaxy A06,
menunggu uji Bos.

Versi 0.8.24 (25 Desember 2026, sekelas PLA Equalizer
v1.0.15): intent pemilih bentuk v1.0.12 tanpa
addFlags, izin menetap dimasker, galat diumumkan
persis. Digantikan v0.8.25.

Versi 0.8.23 (24 Desember 2026, sekelas PLA Equalizer
v1.0.14): penyusun dan cermin berpasangan mendapat
perbaikan pemilih berkas Equalizer. Seluruh jalur pilih
lagu dalam penangkap galat, penanda tahap memilih lagu,
izin baca pada intent, cadangan pemilih isi audio bila
pemilih dokumen ditolak, hasil pilihan ditangkap
galatnya, izin menetap hanya bila diberikan HP.
Perkerasan Putar tetap utuh, aturan bahasa 0.9 tidak
berubah. Ditandatangani kunci bersama PLA di CI.
Belum terbukti pemilih Equalizer di Galaxy A06,
menunggu uji Bos.

Versi uji 0.8.17 (24 Desember 2026, sekelas PLA
Equalizer v1.0.13): penyusun dan cermin berpasangan
mendapat perkerasan jalur Putar Equalizer. Kegagalan
di utas UI maupun utas audio ditangkap dan dicatat
tanpa aplikasi keluar, penanda tahap terakhir dan
catatan crash diumumkan sekali pada pembukaan
berikutnya, laju contoh/saluran/penyangga dijepit ke
rentang aman, keadaan AudioTrack wajib terinisialisasi
sebelum berbunyi, perubahan format keluaran dibaca,
dan decoder perangkat lunak Android dipilih lebih dulu
bila tersedia. Kunci uji tetap RSA 2048 bit di luar
repo, bukan kunci bersama PLA, tidak masuk PLA Store.

Versi uji 0.8.14 (23 Desember 2026, perbaikan mendesak
dari uji Bos di Galaxy A06): v0.8.12 sudah bisa dibuka,
tetapi menu Program contoh dan Tulis program crash saat
diketuk. Akarnya emisi ikon tombol dialog/suara memanggil
BitmapDrawable(Context,Bitmap) yang tidak ada di Android;
diperbaiki menjadi BitmapDrawable(Resources,Bitmap)
dengan getResources dari activity, di penyusun Nusantara
dan cermin berpasangan. Sekalian TextView.getText
diperbaiki dari Editable yang tidak ada menjadi
CharSequence. Gerbang periksa APK kini menolak tiga
rujukan yang tidak ada di Android: View.setPaneTitle,
BitmapDrawable(Context,Bitmap), dan
TextView.getText()Editable. Penyusun sama persis dengan
PLA Equalizer v1.0.11. Kunci uji tetap RSA 2048 bit di
luar repo, bukan kunci bersama PLA, tidak masuk PLA
Store.

Versi uji 0.8.12 (23 Desember 2026, penerapan Rabu):
perbaikan crash saat dibuka yang terbukti di emulator
Android resmi: emisi View.setPaneTitle dihapus karena
metode itu tidak ada di Android (NoSuchMethodError di
onCreate v0.8.11), judul heading tetap tepat sekali.
Isi lain sama dengan 0.8.11 di bawah.
layar panjang kini bisa digulir sampai unsur terakhir
karena susunan tegak setiap layar dibungkus ScrollView
satu anak dengan judul heading tepat sekali dan
urutan fokus tidak berubah. Label tidak dobel: label
klik butir aksi daftar menjadi Pilih judul sedangkan
butir buka layar tetap Buka judul, label geser terlihat
mata di atas SeekBar tetapi tidak terbaca dobel oleh
TalkBack, dan pengumuman pertanyaan serta henti di
Editor tidak lagi terdengar dua kali. Gerbang soft-fail
verifikator ART dan dexdump resmi tetap wajib lulus di
CI, tahap1, DEX tersimpan, tahap2, dan periksa APK.
Penyusun pohon ini sama persis dengan penyusun PLA
Equalizer v1.0.10. Rumus versi CI digeser 0.8.(run-21)
berkode 10013+run supaya run 33 berikutnya menerbitkan
0.8.12 kode 10046, di atas 0.8.11 kode 10045 yang
crash saat dibuka dan tidak dikirim ke Bos. Kunci uji tetap
RSA 2048 bit di luar repo untuk APK yang dikirim ke
Bos, bukan kunci bersama PLA, tidak masuk PLA Store.
Belum terbukti terpasang, terbuka, dan terbaca rapi
dengan TalkBack di HP Galaxy A06, jadi belum disebut
100 persen.

Versi uji 0.8.10 (23 Desember 2026, penerapan Rabu):
pohon gabungan sesudah semua tambalan crash DEX
(try tak tumpang tindih, shorty larik L, daftar metode
sah, register campur, outs invoke) dan tambalan
soft-fail verifikator ART (register tangkap kesalahan
tidak lagi campur tipe sesudah try, throw hanya
Kesalahan, medan Kesalahan dibaca sesudah check-cast,
konversi float dan long memakai register bertipe
benar, register audio dan kamera di dalam jumlah
register metode), dengan gerbang dexdump resmi tanpa
-j wajib lulus di CI, tahap1, DEX tersimpan, tahap2,
dan periksa APK. Penyusun pohon ini sama persis
dengan penyusun PLA Equalizer v1.0.8. Rumus versi
CI digeser 0.8.(run-22) berkode 10012+run supaya
run Rabu menerbitkan 0.8.10 kode 10044, di atas
perbaikan mendesak 0.8.9 kode 10043 yang disiapkan
lokal tetapi tautan unduhnya ditahan dan belum
terkirim ke Bos, tidak turun ke rencana lama 0.8.8
kode 10042. Kunci uji tetap RSA 2048 bit di luar
repo untuk APK yang dikirim ke Bos, bukan kunci
bersama PLA, tidak masuk PLA Store. Belum terbukti
terpasang, terbuka, dan terbaca rapi dengan TalkBack
di HP Galaxy A06, jadi belum disebut 100 persen.

Versi uji 0.8.9 (22 Desember 2026, perbaikan
mendesak disiapkan lokal tetapi tautan unduhnya
ditahan dan belum terkirim ke Bos; direncanakan
sebagai 0.8.8 untuk Rabu): lima kata simpan
data daftarBerkas, simpanAngka, bacaAngka, simpanBenar,
dan bacaBenar; kata bagiBulat membagi bilangan bulat
memotong ke arah nol dan bagi nol menjadi Kesalahan;
dua kata jaringan aman ambilByteAman dan kirimTeksAman;
delapan frasa suara equalizer pilih lagu, putar lagu,
jeda lagu, lanjut lagu, berhenti lagu, putar nada
contoh, terapkan suara global, dan matikan suara
global; kata putarPCM memutar blok PCM 16 bit mono
buatan program sendiri lewat jalur audio yang sama untuk
suara sintesis mandiri; kepala tanpa internet menolak
kata jaringan
dan server sejak sebelum program berjalan; unsur geser
SeekBar berlabel keterangan tepat sekali. Cacat lama
diperbaiki: register invoke lebar dan move-result
lebar pada runtime suara, serta move-result-wide
crc32 dan adler32 pada cermin. Kunci uji tetap RSA
2048 bit di luar repo, bukan kunci bersama PLA, tidak
masuk PLA Store. Belum terbukti terpasang, terbuka,
berbunyi, dan terbaca rapi dengan TalkBack di HP
Galaxy A06, jadi belum disebut 100 persen.

Versi uji 0.8.7 (21 Desember 2026): enam kata berkas untuk
katalog dan cadangan tanpa internet, yaitu sidikBerkas
menghasilkan teks heks SHA-256, ukuranBerkas dan
crc32Berkas menghasilkan angka, serta salinBerkas,
pindahBerkas, dan samaBerkas menghasilkan benar salah,
semuanya bermasukan nama berkas teks dan diperiksa
jenisnya sebelum program berjalan. Kata katalog
periksaTandaKatalog memeriksa tanda tangan RSA atas isi
katalog dan menghasilkan benar salah; isi, tanda, atau
kunci yang rusak menghasilkan salah. Kata bit bukanBit
angka menghasilkan angka. Program galat yang ditolak kini
keluar dengan satu baris Ditolak berpesan Indonesia dan
kode keluar 1, tanpa traceback dan tanpa APK keluaran.
Kunci uji tetap RSA 2048 bit di luar repo, bukan kunci
bersama PLA, tidak masuk PLA Store. Belum terbukti
terbaca rapi dengan TalkBack di HP Galaxy A06, jadi belum
disebut 100 persen.

Versi uji 0.8.6 (21 Desember 2026): perbaikan berhenti
saat dibuka pada v0.8.5. Perintah pembuka layar penyusun
memanggil dirinya sendiri tanpa henti; penyusun
diperbaiki dan pemeriksa APK kini menolak cacat DEX
sekelas itu sebelum aplikasi dikirim. Kunci uji tetap
RSA 2048 bit, bukan kunci bersama PLA, tidak masuk
PLA Store.

Versi uji 0.8.5 (21 Desember 2026): isi entri ZIP kini sejajar 4 byte. Android 11 ke atas menolak resources.arsc yang tidak sejajar 4 byte untuk aplikasi targetSdk 30 ke atas; itulah sebab v0.8.4 dan sebelumnya ditolak Galaxy A06 walau tanda tangan lulus. Pemeriksa APK kini menolak entri tersimpan yang tidak sejajar. Kunci uji kini tetap di komputer pembangun di luar repo supaya bangun uji berikutnya bisa menimpa. Kunci uji, bukan kunci bersama PLA, tidak masuk PLA Store.

Versi uji 0.8.4 (21 Desember 2026): kunci uji RSA naik dari 1024 ke 2048 bit, karena Android menolak kunci di bawah 2048 bit walau pemeriksa desktop meloloskan. Pemeriksa APK kini menolak kunci di bawah 2048 bit. Isi aplikasi sama dengan 0.8.3, hanya tanda tangan dan nomor versi yang berubah. Kunci uji, bukan kunci bersama PLA, tidak masuk PLA Store.

Bahasa Nusantara adalah bahasa pemrograman buatan kita sendiri,
dengan nama resmi yang diputuskan Bos rasa pada 15 Desember 2026.

Rilis gabungan ini adalah Nusantara (versi kepala sumber
0.8.0; nama versi rilis CI naik mengikuti nomor run) dan
menyelesaikan lima tahap sekaligus. Aturan
bahasa naik ke 0.9 dengan 46 kata kunci Indonesia. Aturan 0.5
menambah data bernama dan kesalahan terstruktur; aturan 0.6
menambah pustaka dasar; aturan 0.7 menambah menyimpan data
di HP; aturan 0.8 menambah gambar dan animasi; aturan 0.9
menambah jaringan aman.

Bentuk menyatakan data bernama sekali dengan nama dan jenis
isinya, misalnya bentuk Barang dengan nama berjenis teks dan
harga berjenis angka, ditutup selesai bentuk. Nilai dibuat
dengan nama bentuk dan isinya berurutan, dibaca dengan punya,
misalnya kopi punya harga. Isi data tetap sesudah dibuat, dua
data sama bila semua isinya sama, dan jumlah serta jenis isi
diperiksa sebelum program berjalan.

Kesalahan ditangani terstruktur: perintah di dalam coba yang
salah menjadi nilai Kesalahan berisi pesan dan baris, ditangkap
dengan tangkap, lalu program lanjut. Perintah lempar melempar
pesan kesalahan sendiri. Penghentian keamanan, yaitu batas
langkah, batas waktu, dan panggilan terlalu dalam, tidak bisa
ditangkap supaya pengulangan tanpa akhir tetap berhenti.

Pustaka dasar pada aturan 0.9 berisi 47 fungsi bawaan
nama Indonesia untuk angka, teks, dan daftar, termasuk mutlak, batasi, rapikan,
mengandung, pisahTeks, totalDaftar, rataRata, urutkan, berisi,
dan cariIsi. Fungsi tingkat tinggi ubahSetiap mengubah setiap
isi daftar dengan fungsi buatan sendiri, dan saringIsi
mempertahankan isi yang penyaringnya kembali benar. Operasi
daftar menghasilkan daftar baru dan tidak mengubah daftar asal.

Program sekarang bisa mengingat datanya di HP sendiri tanpa
internet. Simpan dengan simpanData, baca lagi dengan bacaData
beserta nilai cadangannya, periksa dengan adaData, hapus
dengan hapusData, dan dengar semua kunci dengan kunciData.
Yang bisa disimpan angka, teks, benar salah, kosong, daftar,
dan data bernama. Data setiap program terpisah menurut
judulnya dan tetap ada sesudah aplikasi ditutup.

Gambar memakai ikon garis buatan kita sendiri. Tulis gambar
lalu nama gambarnya dan keterangannya, misalnya gambar mata
dengan keterangan Mata untuk melihat; keterangan itu dibacakan
pembaca layar satu kali. Gambar yang hanya hiasan ditulis
dengan kata hiasan supaya dilewati pembaca layar dan tidak
terbaca dobel. Setiap unsur layar boleh diakhiri animasi
memudar, animasi geser, atau animasi membesar: gerakan halus
sekali jalan saat unsur tampil, dan mati bila animasi
dimatikan di pengaturan HP.

Empat program contoh ditambahkan di urutan terakhir daftar
Program contoh, yaitu Data barang dan kesalahan, Pustaka
dasar, Simpan catatan, lalu Gambar dan animasi, sehingga
jumlah contoh menjadi 21 program, lalu Teka Teki Cerdas
ditambahkan di urutan terakhir menjadi 22 program. Jalankan Simpan catatan dua
kali dan nomor kunjungannya naik, bukti datanya diingat.
Jalankan Gambar dan animasi untuk mendengar keterangan gambar
mata satu kali dan mengetuk menunya. Tatanan menu lama tidak
berubah. Program berjalan penuh tanpa internet, kecuali yang
sendiri memanggil ambilTeks.

Bahasa menyediakan ambilTeks untuk mengambil teks dari
internet, dan badan aplikasi menyatakan izin internet
beralasan di kepalanya; pemakaiannya tetap belum boleh
dijanjikan bekerja sebelum terbukti di HP.
Program bisa mengambil teks dari internet dengan ambilTeks
lalu alamat https, misalnya ambilTeks dengan alamat
https://contoh.id/data.txt. Hanya https yang diterima:
alamat http, alamat lokal di dalam rumah, nomor IP mentah,
dan port selain 443 ditolak dengan pesan yang jelas.
Pengalihan diperiksa ulang, isi dibatasi 262.144 huruf, dan
hanya teks atau data json yang diambil. Kegagalan jaringan
bisa ditangkap coba dan tangkap.

Pohon calon penerapan ini mengganti badan aplikasi lama
dengan badan yang ditulis Bahasa Nusantara sendiri, lengkap
dengan beranda menu, program contoh, editor, kata kunci,
pengaturan suara, dan bantuan. Penyusunnya juga Bahasa
Nusantara dan menyusun program langsung menjadi aplikasi
Android tanpa Java, XML, dan Gradle di pohon repo. Kata layar
profesionalnya meliputi daftar butir berketerangan, bagian,
garis, info, keadaan, banner, kemajuan, memuat, ikon, bilah
atas, centang, pilih satu, keadaan kosong, tombol utama dan
kedua, dialog tanya, isian dua arah, suara sistem berbahasa
Indonesia, dan animasi yang menghormati pengaturan HP. Nama tampil sekali, versi sekali di setiap layar yang
menampilkannya dan diucapkan bersama nama saat aplikasi
dibuka, dan setiap label tampil serta terbaca tepat satu
kali di layarnya;
label dobel ditolak sebelum aplikasi dibuat.

CI memakai benih cermin Python yang diselaraskan dengan
penyusun Nusantara, tanpa Java, JDK, dan Gradle, dan gerbang
CI menolak sisa berkas lama. Kepala program menyatakan nama,
versi, paket, dan izin beralasan dalam kata Indonesia.
Berkas program Teka Teki Cerdas tetap disimpan apa adanya dan
tidak dibangun CI; ia bukan bukti selesai sebelum Bahasa
Nusantara terbukti penuh di HP.

Badan aplikasi sudah tersusun dua tahap di CI GitHub
Actions menjadi APK uji hijau dan lulus pemeriksa APK,
tetapi belum terbukti terpasang dan terbaca rapi dengan
TalkBack di HP Galaxy A06 dan belum ditandatangani kunci bersama
PLA, jadi keadaan ini belum disebut 100 persen. Secret dinilai tiga keadaan: lengkap berarti rilis
kunci bersama dengan pembuka PKCS#12 tertanam dan sidik
terverifikasi; sebagian gagal terang tanpa APK; tidak
ada sama sekali berarti APK uji berlabel jujur belum
kunci bersama. Tidak berpura-pura memakai kunci bersama. Belum terbukti
dengan secret sungguhan di CI Actions.
Aplikasi ini belum dimasukkan ke katalog PLA Store.

Perbaikan tanda tangan: nilai blok tanda tangan v2 kini
memakai bungkus urutan berpanjang penanda berpanjang sesuai
spesifikasi resmi Android, sehingga APK diterima pemasang
Android. Pemeriksa APK diperketat dan menolak bentuk lama.

Perbaikan pemilih berkas Equalizer kedua, 25 Desember
2026: Bos melaporkan v1.0.14 masih error ketika memilih
lagu. Penyusun dan cermin berpasangan di repo ini dan
repo pla-equalizer: intent pemilih kembali ke bentuk
terbukti v1.0.12 tanpa addFlags izin URI pada intent
permintaan, izin persisten dimasker dari flag hasil,
kegagalan pemilih dan hasil pilihan dicatat serta
diumumkan dengan nama galat persisnya. Equalizer
v1.0.15 uji menunggu uji Bos di Galaxy A06.
