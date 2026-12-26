"""Penyusun Nusantara langsung jadi aplikasi (tahap kesembilan).

Salinan cermin akhir selaras badan gabungan-akhir
(F+gabungan4+cap/join+G1+G3), dari cermin F/G pohon calon
butir 101: ikon peluncur cap/join round 884 byte, baris
menu PlaDesign G1 (ikon compound, keadaan
stateDescription, label klik ACTION_CLICK, aksi khusus
maks tiga AccessibilityAction lewat AksesBaris/
AksesPemilik), bilah atas dan tombol berikon, ikon
banner/keadaan menyatu, tombol biasa dialog/suara G3
tanpa gaya utama/kedua, ikon tombol dialog/suara ditolak
terang, label ya/tidak ikut cek kata peran, gerbang izin
per fitur gabungan4 tetap. Beda arsitektur sadar lawan
badan Nusantara: satu kelas LayarUtama bersyarat, bukan
kelas per layar + pustaka selalu ikut, jadi ukuran APK
contoh beda terukur (CATATAN-CERMIN-AKHIR.md).

Salinan cermin gabungan4 dari susun_gabungan.py cermin
gabungan3 (hanya dibaca): gerbang izin per fitur
(izinTerpenuhi(fitur)/mintaIzinJalan(fitur, masukan) hanya
izin fitur itu, peta fitur dari frasa penangan dan pembantu
transitif, kelanjutan penangan otomatis tepat sekali
sesudah diberi, penolakan tepat sekali hanya izin fitur,
izin kepala tanpa pemakai fitur diperingatkan dan tidak
diminta saat jalan) dan runtime frasa inti (buka kamera
belakang, mulai rekam suara, berhenti rekam suara,
hubungkan bluetooth dibangkitkan sungguhan ke DEX sebagai
kelas RuntimeFrasa Camera2/MediaStore Pictures/PLA Mata
Netra, MediaRecorder Recordings/PLA Mata Netra, Bluetooth
CONNECT/SCAN API 31 ke atas, hanya kelompok yang dipakai;
frasa asing atau mirip ditolak bernomor baris). Kepala
identitas dan izin gabungan3 sebelumnya tetap: kepala identitas paket/kode
versi/SDK dan kepala izin beralasan dua belas kata
(kamera, mikrofon, lokasi, internet, berkas, notifikasi,
sensor gerak, telepon, kontak, kalender, layanan latar
depan, bluetooth) menyalakan format umum5 gabungan3
(atribut application/activity, resources.arsc + ikon +
tema, ZIP empat entri); kunci DER nama netral lewat
baca_kunci_der. Sepuluh kata berbahaya wajib alasan dan
ketika perbuatan pengguna, frasa pemakai tanpa izin
kepala beralasan cocok ditolak bernomor baris, izin
tanpa pemakai diperingatkan di status akhir program
(status_izin), manifes uses-permission tepat sekali
termasuk BLUETOOTH_CONNECT/SCAN dan nama lama bluetooth
maxSdkVersion 30, dan DEX memuat jalur izin saat jalan
izinTerpenuhi/mintaIzinJalan/onRequestPermissionsResult
dengan medan izinTahap: alasan dan ketika ditampilkan
dan diumumkan sebelum tepat satu requestPermissions
berkode 7101, bluetooth hanya diminta saat jalan pada
Android 12 API 31 ke atas, penolakan diumumkan tepat
sekali tanpa minta ulang, internet dan layanan latar
depan izin biasa tidak diminta saat jalan, onCreate
tidak meminta izin, gerbang ketuk sebelum penangan
tombol (tombol tutup layar tetap finish tanpa gerbang).
Tanpa kepala baru perilaku lama persis.

Masukan: program Nusantara satu layar dengan nilai keadaan
(buat/tetap), unsur judul/tulisan/tombol/baris menu, penangan
ketuk, dan fungsi buatan sendiri berisi hitungan tambah/kurang/
kali/bagi, perbandingan, jika/kalau tidak, ulangi kali, ulangi
selama, kembali, dan ucapkan. Keluaran: APK utuh — DEX hasil
bytecode buatan sendiri, manifes biner, tanda tangan v2 — tanpa
berkas Java dan tanpa berkas XML.

Nilai keadaan menjadi medan contoh kelas layar; tulisan yang
terikat nama nilai diperbarui sesudah setiap ketukan; tombol
memakai View.OnClickListener yang dilaksanakan kelas layar
sendiri dan membagi ketukan menurut nomor unsur. Ucapkan menjadi
Toast sistem supaya tidak diam.

Tahap keempat menambah daftar teks dan daftar angka (daftar
literal, tambahKe, ambil, ubahIsi, hapusIsi, panjang daftar,
untuk setiap) dan daftar menu dinamis yang barisnya lahir dari
isi daftar teks program. Tahap ketiga menambah banyak layar (buka layar/tutup layar
dengan tumpukan paling banyak 20 lapis, tombol kembali HP
menutup layar program dulu) dan pilih satu (RadioGroup asli,
label tampil satu kali, nilai awal pilihan pertama). Keadaan
isian, centang, dan pilihan awet saat pindah layar dan kembali.

Jujur soal batas tahap ini: jenis angka (bilangan bulat),
desimal (float32, literal berkoma 3,5), teks, dan benar salah;
bagi selalu desimal selaras bk (7 bagi 2 adalah 3,5, pembagi
nol melempar Kesalahan Indonesia bernomor baris), tambah/
kurang/kali campuran angka-desimal naik ke desimal, dan di
batas berjenis angka desimal dipotong menjadi bulat (sebaliknya
angka naik ke desimal), sama bk. Masukan fungsi tanpa berjenis
dianggap angka,
kecuali masukan penangan ketuk yang berjenis teks; daftar,
fungsi bawaan selain yang
disebut di atas ditambah panjang, sisaBagi, bagiBulat,
mutlak, teks,
angka, hurufBesar, hurufKecil
belum masuk bytecode. Tahap ketujuh menambah gambar ikon garis
buatan sendiri (kelas IkonNusantara turunan View, onDraw Canvas
dan Paint, keterangan aksesibilitas satu kali atau hiasan yang
dilewati pembaca layar) dan animasi unsur memudar/geser/
membesar sekali jalan 250 milidetik yang menghormati skala
animasi sistem. Tahap kedelapan menambah ambilTeks jaringan
aman di bytecode (hanya https port 443, tanpa IP mentah dan
nama lokal, DNS diperiksa tidak pribadi, pengalihan paling
banyak tiga kali diperiksa ulang, batas waktu dan ukuran,
hanya isi teks, izin internet manifes hanya bila dipakai,
jaringan berjalan di utas pekerja). Tahap kesembilan memaku
sambungan TLS ke alamat DNS yang sudah diperiksa (anti
DNS-rebinding): soket TCP dibuka ke alamat terperiksa satu
per satu, dibungkus SSLSocket dengan nama host asli untuk SNI
dan verifikasi nama host, permintaan HTTP/1.1 ditulis manual,
balasan dibaca menurut Content-Length atau chunked. Tahap
keempat puluh enam menyambungkan kebijakan jaringan-aman
tahap 40 ke jalur yang sama lewat pintu ambilTeksAman
(alamat, daftar tuan): tuan wajib persis ada di daftar
(subtuan didaftar sendiri-sendiri, daftar kosong menolak
semua) dan diperiksa sebelum DNS dan soket, pengalihan
301/302/303/307/308 ditolak dan tidak diikuti (soket
pertama ditutup, tujuan pengalihan tidak pernah disambung),
protokol TLS hanya TLSv1.3 dan TLSv1.2, kepala balasan
paling banyak 65536 byte, isi paling banyak 262144 byte,
dan penunggu utas pekerja dibatasi total 20000 milidetik.
Pintu lama ambilTeks tidak berubah: tanpa daftar tuan dan
pengalihan paling banyak tiga kali diperiksa ulang.
Perintah di luar batas
ditolak terang
dengan pesan Indonesia dan nomor baris, tidak diam-diam dibuang.

Layanan latar depan server (tahap 45, menyambung manifes
tahap 42): bila pemanggil menyalakan layanan_server — keputusan
itu datang dari daftar_layanan pembangkit manifes, yang membaca
izin kepala layanan latar depan atau kata server — DEX ikut
memuat kelas LayananServer turunan android.app.Service dengan
onCreate (saluran pemberitahuan server-pla dibuat di API 26+),
onStartCommand (pemberitahuan tetap lalu startForeground
bertipe dataSync di API 29+, bentuk lama di bawahnya, kembali
START_STICKY), dan onBind yang mengembalikan kosong. Kelas ini
menjaga proses server hidup dan terlihat; soket penyajiannya
sendiri belum dibangkitkan tahap ini.

Fondasi byte dan berkas biner (draf aturan 0.10, syarat
penyusun ditulis ulang di dalam Nusantara): jenis nilai byte
adalah susunan byte mentah asli (larik byte, bukan daftar
angka), dibuat buatByte, dibaca ambilByte, ditulis ubahByte
(nomor mulai 1, nilai 0 sampai 255, di luar itu Kesalahan
Indonesia), panjang byte memakai panjang yang sama,
gabungByte dan potongByte menyalin, teksByte dan byteTeks
mengubah teks UTF-8, sha256Byte dan sha1Byte menghasilkan
teks heksadesimal kecil, adler32Byte dan crc32Byte
menghasilkan pola bit 32 dalam angka. Operasi bit angka:
danBit, atauBit, xorBit, bukanBit, geserKiri, geserKanan
(tanda ikut), geserKananLogis (nol masuk); jarak geser
dipotong 31 seperti Java. Berkas biner pribadi aplikasi:
tulisBerkas, bacaBerkas, adaBerkas, hapusBerkas di folder
pribadi aplikasi (getFilesDir), nama berkas ketat (1 sampai
64 huruf/angka/titik/strip/garis bawah, tanpa garis miring,
tanpa titik ganda, tidak diawali titik), tulis lewat berkas
sementara lalu diganti nama supaya tidak separuh tertulis.
"""
import difflib
import hashlib
import os
import re
import struct
import zlib

import apk
import axml
import dex

AKTIVITAS = "Landroid/app/Activity;"
LAYANAN = "Landroid/app/Service;"
MAKSUD = "Landroid/content/Intent;"
IKATAN = "Landroid/os/IBinder;"
PEMBERITAHUAN = "Landroid/app/Notification;"
PEMBANGUN_PEMBERITAHUAN = "Landroid/app/Notification$Builder;"
SALURAN_PEMBERITAHUAN = "Landroid/app/NotificationChannel;"
PENGELOLA_PEMBERITAHUAN = "Landroid/app/NotificationManager;"
VERSI_ANDROID = "Landroid/os/Build$VERSION;"
BUNDEL = "Landroid/os/Bundle;"
KONTEKS = "Landroid/content/Context;"
TAMPILAN = "Landroid/view/View;"
PENDENGAR_KETUK = "Landroid/view/View$OnClickListener;"
GRUP_TAMPILAN = "Landroid/view/ViewGroup;"
SUSUNAN_TEGAK = "Landroid/widget/LinearLayout;"
GULIR = "Landroid/widget/ScrollView;"
TULISAN = "Landroid/widget/TextView;"
TOMBOL = "Landroid/widget/Button;"
ISIAN = "Landroid/widget/EditText;"
CENTANG = "Landroid/widget/CheckBox;"
GESER = "Landroid/widget/SeekBar;"
PENDENGAR_GESER = ("Landroid/widget/SeekBar$"
                  "OnSeekBarChangeListener;")
GRUP_PILIHAN = "Landroid/widget/RadioGroup;"
DAFTAR_JAVA = "Ljava/util/ArrayList;"
TOMBOL_PILIHAN = "Landroid/widget/RadioButton;"
TOMBOL_CAMPURAN = "Landroid/widget/CompoundButton;"
TOAST = "Landroid/widget/Toast;"
KEMAJUAN = "Landroid/widget/ProgressBar;"
DIALOG_PEMBANGUN = "Landroid/app/AlertDialog$Builder;"
DIALOG_ANTARMUKA = "Landroid/content/DialogInterface;"
PENDENGAR_DIALOG = "Landroid/content/DialogInterface$OnClickListener;"
SUARA_SISTEM = "Landroid/speech/tts/TextToSpeech;"
PENDENGAR_SUARA = "Landroid/speech/tts/TextToSpeech$OnInitListener;"
BAHASA_JAVA = "Ljava/util/Locale;"
PENDENGAR_TEKS = "Landroid/text/TextWatcher;"
# Selaras gabungan-akhir G1: delegate baris menu dan ikon
# compound drawable di dalam baris/tombol/bilah/banner.
DELEGATE_AKSES = "Landroid/view/View$AccessibilityDelegate;"
INFO_AKSES = "Landroid/view/accessibility/AccessibilityNodeInfo;"
AKSI_AKSES = ("Landroid/view/accessibility/"
              "AccessibilityNodeInfo$AccessibilityAction;")
BITMAP = "Landroid/graphics/Bitmap;"
KONFIG_BITMAP = "Landroid/graphics/Bitmap$Config;"
DRAWABLE = "Landroid/graphics/drawable/Drawable;"
BITMAP_DRAWABLE = "Landroid/graphics/drawable/BitmapDrawable;"
TEKS_SUNTING = "Landroid/text/Editable;"
SUMBER_DAYA = "Landroid/content/res/Resources;"
KONFIGURASI = "Landroid/content/res/Configuration;"
OBJEK_INDUK = "Ljava/lang/Object;"
KESALAHAN_INDUK = "Ljava/lang/RuntimeException;"
LEMPARAN = "Ljava/lang/Throwable;"
OBJEK_UTIL = "Ljava/util/Objects;"
KOLEKSI = "Ljava/util/Collection;"
PREFS = "Landroid/content/SharedPreferences;"
PREFS_EDITOR = "Landroid/content/SharedPreferences$Editor;"
PETA = "Ljava/util/Map;"
HIMPUNAN = "Ljava/util/Set;"
PENGURUT = "Ljava/util/Collections;"
KANVAS = "Landroid/graphics/Canvas;"
CAT = "Landroid/graphics/Paint;"
GAYA_CAT = "Landroid/graphics/Paint$Style;"
PENGANIMASI = "Landroid/view/ViewPropertyAnimator;"
PENGATURAN_GLOBAL = "Landroid/provider/Settings$Global;"
PENGURAI_ISI = "Landroid/content/ContentResolver;"
PEKERJA = "Ljava/lang/Runnable;"
UTAS = "Ljava/lang/Thread;"
URI_JAVA = "Ljava/net/URI;"
SAMBUNGAN_HTTPS = "Ljavax/net/ssl/HttpsURLConnection;"
ALAMAT_INET = "Ljava/net/InetAddress;"
SOKET = "Ljava/net/Socket;"
ALAMAT_SOKET = "Ljava/net/InetSocketAddress;"
ALAMAT_SOKET_INDUK = "Ljava/net/SocketAddress;"
SOKET_SSL = "Ljavax/net/ssl/SSLSocket;"
PABRIK_SSL = "Ljavax/net/ssl/SSLSocketFactory;"
PABRIK_SOKET = "Ljavax/net/SocketFactory;"
PARAMETER_SSL = "Ljavax/net/ssl/SSLParameters;"
NAMA_SNI = "Ljavax/net/ssl/SNIHostName;"
SESI_SSL = "Ljavax/net/ssl/SSLSession;"
PEMERIKSA_NAMA = "Ljavax/net/ssl/HostnameVerifier;"
DAFTAR_JAVA_UMUM = "Ljava/util/List;"
ALIRAN_MASUK = "Ljava/io/InputStream;"
ALIRAN_KELUAR = "Ljava/io/OutputStream;"
PENAMPUNG_BYTE = "Ljava/io/ByteArrayOutputStream;"
PEMBACA_TEKS = "Ljava/io/InputStreamReader;"
PEMBACA = "Ljava/io/Reader;"
BERKAS = "Ljava/io/File;"
ALIRAN_BERKAS_MASUK = "Ljava/io/FileInputStream;"
ALIRAN_BERKAS_KELUAR = "Ljava/io/FileOutputStream;"
LARIK_UTIL = "Ljava/util/Arrays;"
RINGKASAN_PESAN = "Ljava/security/MessageDigest;"
BASE64_JAVA = "Ljava/util/Base64;"
PENGURAI_BASE64 = "Ljava/util/Base64$Decoder;"
PABRIK_KUNCI = "Ljava/security/KeyFactory;"
SPESIFIKASI_KUNCI = "Ljava/security/spec/KeySpec;"
SPESIFIKASI_X509 = "Ljava/security/spec/X509EncodedKeySpec;"
KUNCI_UMUM = "Ljava/security/PublicKey;"
TANDA_TANGAN = "Ljava/security/Signature;"
ADLER32 = "Ljava/util/zip/Adler32;"
CRC32 = "Ljava/util/zip/CRC32;"
SISTEM = "Ljava/lang/System;"
HURUF = "Ljava/lang/Character;"
LARIK_BYTE = "[B"
LARIK_CHAR = "[C"
LARIK_ALAMAT = "[Ljava/net/InetAddress;"
DESIMAL = "F"
PANJANG_JAVA = "J"
RANGKAIAN = "Ljava/lang/CharSequence;"
TEKS_JAVA = "Ljava/lang/String;"
OBJEK = "Ljava/lang/Object;"
PEMBANGUN_TEKS = "Ljava/lang/StringBuilder;"
BILANGAN_JAVA = "Ljava/lang/Integer;"
DESIMAL_JAVA = "Ljava/lang/Float;"
BENAR_SALAH_JAVA = "Ljava/lang/Boolean;"
KOSONG = "V"
BILANGAN = "I"
BENAR_SALAH = "Z"

JENIS_KE_DESKRIPTOR = {
    "angka": BILANGAN,
    "desimal": DESIMAL,
    "teks": TEKS_JAVA,
    "benarsalah": BENAR_SALAH,
    "kosong": KOSONG,
    "daftarteks": DAFTAR_JAVA,
    "daftarangka": DAFTAR_JAVA,
    "daftardesimal": DAFTAR_JAVA,
    "byte": LARIK_BYTE,
}
NAMA_JENIS = {"angka": "angka", "desimal": "desimal",
              "teks": "teks",
              "benarsalah": "benar salah", "kosong": "kosong",
              "daftarteks": "daftar teks",
              "daftarangka": "daftar angka",
              "daftardesimal": "daftar desimal",
              "daftarkosong": "daftar kosong",
              "byte": "byte"}
JENIS_OBJEK = ("teks", "daftarteks", "daftarangka",
               "daftardesimal", "byte")

# Fungsi fondasi byte dan berkas biner (draf aturan 0.10).
FUNGSI_BYTE = ("buatByte", "ambilByte", "ubahByte",
               "gabungByte", "potongByte", "teksByte",
               "byteTeks", "sha256Byte", "sha1Byte",
               "adler32Byte", "crc32Byte", "tulisBerkas",
               "bacaBerkas", "sidikBerkas", "ukuranBerkas",
               "salinBerkas", "crc32Berkas",
               "pindahBerkas", "samaBerkas",
               "periksaTandaKatalog",
               "adaBerkas", "hapusBerkas",
               "simpanTeksAtomik", "bacaTeks",
               "daftarBerkas", "simpanAngka",
               "bacaAngka", "simpanBenar",
               "bacaBenar")
FUNGSI_BIT = ("danBit", "atauBit", "xorBit", "bukanBit",
              "geserKiri", "geserKanan", "geserKananLogis")


def _objek(jenis):
    return jenis in JENIS_OBJEK or jenis.startswith(
        ("bentuk:", "daftarbentuk:"))


def _adalah_daftar(jenis):
    return jenis in ("daftarteks", "daftarangka",
                     "daftardesimal") or \
        jenis.startswith("daftarbentuk:")


def _numerik(jenis):
    return jenis in ("angka", "desimal")


def _cocok(jenis_wajib, jenis_nilai):
    """Sama persis, atau angka/desimal saling mengisi dengan
    konversi di batasnya, sama bkJenisCocok: desimal ke angka
    dipotong, angka ke desimal naik."""
    return jenis_wajib == jenis_nilai or jenis_wajib == "apa" or \
        (_numerik(jenis_wajib) and _numerik(jenis_nilai))


def _jenis_isi(jenis_daftar):
    if jenis_daftar == "daftarteks":
        return "teks"
    if jenis_daftar == "daftarangka":
        return "angka"
    if jenis_daftar == "daftardesimal":
        return "desimal"
    return "bentuk:" + jenis_daftar.split(":", 1)[1]


def nama_jenis(jenis):
    if jenis.startswith("bentuk:"):
        return jenis.split(":", 1)[1]
    if jenis.startswith("daftarbentuk:"):
        return "daftar " + jenis.split(":", 1)[1]
    return NAMA_JENIS.get(jenis, jenis)


def deskriptor_jenis(jenis, paket_kelas):
    if jenis.startswith("bentuk:"):
        return "L%s/%s;" % (paket_kelas, jenis.split(":", 1)[1])
    if _adalah_daftar(jenis):
        return DAFTAR_JAVA
    return JENIS_KE_DESKRIPTOR[jenis]

AKSES_UMUM = 0x0001
AKSES_PRIBADI = 0x0002
AKSES_TERLINDUNG = 0x0004
AKSES_PEMBUAT = 0x00010000
AKSES_STATIS = 0x0008
AKSES_FINAL = 0x0010

GAMBAR_SAH = ("mata", "suara", "uang", "kamera", "baca",
              "simpan", "rumah", "pengaturan", "aman", "toko",
              "pasang", "cari", "bantuan", "selesai",
              "segarkan", "aplikasi",
              # Ikon PlaDesign jalur F (28 nama); urutan lama
              # dipertahankan supaya nomor ikon lama tidak
              # berubah, nama baru ditambah di belakang.
              "berkas", "riwayat", "colokan", "arsip", "tutup",
              "peringatan", "panah-kanan", "kembali", "hapus",
              "buka", "kunci", "putus")
ANIMASI_SAH = {"memudar": 1, "geser": 2, "membesar": 3}

FUNGSI_BAWAAN = {
    "panjang": (["teks"], "angka"),
    "sisaBagi": (["angka", "angka"], "angka"),
    "bagiBulat": (["angka", "angka"], "angka"),
    "teks": (["apa"], "teks"),
    "angka": (["teks"], "angka"),
    "hurufBesar": (["teks"], "teks"),
    "hurufKecil": (["teks"], "teks"),
    "mutlak": (["angka"], "angka"),
    "tambahKe": (["daftar", "isi"], "kosong"),
    "ambil": (["daftar", "angka"], "isi"),
    "ubahIsi": (["daftar", "angka", "isi"], "kosong"),
    "hapusIsi": (["daftar", "angka"], "kosong"),
    "simpanData": (["teks", "apa"], "benarsalah"),
    "bacaData": (["teks", "apa"], "apa"),
    "adaData": (["teks"], "benarsalah"),
    "hapusData": (["teks"], "benarsalah"),
    "kunciData": (["teks"], "daftarteks"),
    "ambilTeks": (["teks"], "teks"),
    "ambilTeksAman": (["teks", "daftarteks"], "teks"),
    "kirimTeksAman": (["teks", "teks", "daftarteks"], "teks"),
    "ambilByteAman": (["teks", "daftarteks"], "byte"),
    "danBit": (["angka", "angka"], "angka"),
    "atauBit": (["angka", "angka"], "angka"),
    "xorBit": (["angka", "angka"], "angka"),
    "bukanBit": (["angka"], "angka"),
    "geserKiri": (["angka", "angka"], "angka"),
    "geserKanan": (["angka", "angka"], "angka"),
    "geserKananLogis": (["angka", "angka"], "angka"),
    "buatByte": (["angka"], "byte"),
    "ambilByte": (["byte", "angka"], "angka"),
    "ubahByte": (["byte", "angka", "angka"], "kosong"),
    "gabungByte": (["byte", "byte"], "byte"),
    "potongByte": (["byte", "angka", "angka"], "byte"),
    "teksByte": (["teks"], "byte"),
    "byteTeks": (["byte"], "teks"),
    "sha256Byte": (["byte"], "teks"),
    "sha1Byte": (["byte"], "teks"),
    "adler32Byte": (["byte"], "angka"),
    "crc32Byte": (["byte"], "angka"),
    "tulisBerkas": (["teks", "byte"], "benarsalah"),
    "bacaBerkas": (["teks"], "byte"),
    "sidikBerkas": (["teks"], "teks"),
    "ukuranBerkas": (["teks"], "angka"),
    "salinBerkas": (["teks", "teks"], "benarsalah"),
    "crc32Berkas": (["teks"], "angka"),
    "pindahBerkas": (["teks", "teks"], "benarsalah"),
    "samaBerkas": (["teks", "teks"], "benarsalah"),
    "periksaTandaKatalog": (["teks", "teks", "teks"],
                            "benarsalah"),
    "adaBerkas": (["teks"], "benarsalah"),
    "hapusBerkas": (["teks"], "benarsalah"),
    "simpanTeksAtomik": (["teks", "teks"], "benarsalah"),
    "bacaTeks": (["teks"], "teks"),
    "daftarBerkas": ([], "daftarteks"),
    "simpanAngka": (["teks", "angka"],
                    "benarsalah"),
    "bacaAngka": (["teks", "angka"], "angka"),
    "simpanBenar": (["teks", "benarsalah"],
                    "benarsalah"),
    "bacaBenar": (["teks", "benarsalah"],
                  "benarsalah"),
    # Suara sintesis sendiri: blok PCM 16 bit mono urutan
    # kecil (byte) dan laju sampel; diputar lewat jalur
    # audio rf yang sama dengan frasa suara. Hasil 1 bila
    # diterima, 0 bila ditolak (sedang memutar/data tidak
    # sah). Tanpa internet, tanpa izin tambahan.
    "putarPCM": (["byte", "angka"], "angka"),
    # Pintu runtime frasa inti: baris frasa di dalam fungsi
    # diteruskan jadi buat rfHasilFrasa<N> sama dengan rf*
    # di titik frasa itu, hasil angka, tanpa masukan.
    "rfKamera": ([], "angka"),
    "rfRekamMulai": ([], "angka"),
    "rfRekamBerhenti": ([], "angka"),
    "rfBluetooth": ([], "angka"),
    "rfPilihLagu": ([], "angka"),
    "rfPutarLagu": ([], "angka"),
    "rfJedaLagu": ([], "angka"),
    "rfLanjutLagu": ([], "angka"),
    "rfBerhentiLagu": ([], "angka"),
    "rfPutarNadaContoh": ([], "angka"),
    "rfTerapkanSuaraGlobal": ([], "angka"),
    "rfMatikanSuaraGlobal": ([], "angka"),
}


# Kata cadangan: 111 nama yang tidak boleh dipakai sebagai
# nama fungsi, masukan fungsi, nilai buat/tetap, bentuk,
# medan bentuk, nilai untuk setiap, atau nilai tangkap.
# Daftar ini sama persis dengan bkApakahKataCadangan di
# penyusun Nusantara (bkKataCadanganDasar + nama bawaan
# bkUraiDasarNama + lima fungsi data simpanData dan
# kawan-kawannya). Audit 22 Desember 2026 menemukan cermin
# menerima nama seperti jenis sebagai masukan sedangkan
# penyusun menolaknya; sekarang keduanya menolak terang.
KATA_CADANGAN = frozenset((
    "adaBerkas", "adaData", "adler32Byte", "ambil",
    "ambilByte", "ambilByteAman", "ambilTeks", "ambilTeksAman",
    "angka", "atau", "atauBit", "bacaAngka",
    "bacaBenar", "bacaBerkas", "bacaData", "bacaTeks",
    "bagi", "bagiBulat", "benar", "bentuk",
    "berjenis", "bicarakan", "buat", "buatByte",
    "bukan", "bukanBit", "byteDari", "byteTeks",
    "coba", "crc32Berkas", "crc32Byte", "daftar",
    "daftarAngka", "daftarBerkas", "daftarTeks", "dan",
    "danBit", "dengan", "fungsi", "gabung",
    "gabungByte", "geserKanan", "geserKananLogis", "geserKiri",
    "hapusBerkas", "hapusData", "hapusIsi", "hentikanSuara",
    "hurufBesar", "hurufKecil", "isiKlip", "jenis",
    "jika", "kalau", "kali", "kembali",
    "kirimTeksAman", "kunciData", "kurang", "lebih",
    "lempar", "menghasilkan", "mutlak", "panjang",
    "periksaTandaKatalog", "pindahBerkas", "potongByte", "punya",
    "putarPCM", "rfBerhentiLagu", "rfBluetooth", "rfJedaLagu",
    "rfKamera", "rfLanjutLagu", "rfMatikanSuaraGlobal", "rfPilihLagu",
    "rfPutarLagu", "rfPutarNadaContoh", "rfRekamBerhenti", "rfRekamMulai",
    "rfTerapkanSuaraGlobal", "rupiah", "salah", "salinBerkas",
    "salinKlip", "sama", "samaBerkas", "selesai",
    "sha1Byte", "sha256Byte", "sidikBerkas", "simpanAngka",
    "simpanBenar", "simpanData", "simpanTeks", "simpanTeksAtomik",
    "sisaBagi", "tambah", "tambahKe", "tangkap",
    "teks", "teksByte", "tidak", "tulisBerkas",
    "ubah", "ubahByte", "ubahIsi", "ucapkan",
    "ukuranBerkas", "ulangi", "xorBit",
))


def _periksa_nama_cadangan(nama, nomor, posisi):
    if nama in KATA_CADANGAN:
        raise ValueError(
            "Baris %d: nama %s adalah kata cadangan dan "
            "tidak boleh dipakai sebagai %s; ganti dengan "
            "nama lain." % (nomor, nama, posisi))


def _tolak(nomor, bersih, sebab=""):
    raise ValueError(
        "Baris %d: perintah %r belum bisa disusun langsung ke "
        "aplikasi pada tahap ini.%s" % (nomor, bersih, sebab))


# ----------------------------------------------------------------
# Pengurai program
# ----------------------------------------------------------------

TOKEN_RE = re.compile(
    r'"([^"]*)"|(\d+,\d+|\d+\.\d+|\d+)|([A-Za-z_][A-Za-z0-9_]*)|([(),])')


def _tokenkan(teks, nomor):
    token = []
    letak = 0
    for cocok in TOKEN_RE.finditer(teks):
        if teks[letak:cocok.start()].strip():
            _tolak(nomor, teks)
        letak = cocok.end()
        if cocok.group(1) is not None:
            token.append(("teks", cocok.group(1)))
        elif cocok.group(2) is not None:
            token.append(("angka", cocok.group(2)))
        elif cocok.group(3) is not None:
            token.append(("nama", cocok.group(3)))
        else:
            token.append((cocok.group(4), cocok.group(4)))
    if teks[letak:].strip():
        _tolak(nomor, teks)
    return token


class PenguraiUngkapan:
    """Ungkapan Nusantara: kata operator, kurung, panggilan tanpa
    kurung dengan jumlah masukan yang sudah diketahui."""

    def __init__(self, token, nomor, baris, jumlah_masukan):
        self.token = token
        self.letak = 0
        self.nomor = nomor
        self.baris = baris
        self.jumlah_masukan = jumlah_masukan  # nama fungsi -> jumlah

    def lihat(self, geser=0):
        i = self.letak + geser
        return self.token[i] if i < len(self.token) else (None, None)

    def ambil(self):
        token = self.lihat()
        self.letak += 1
        return token

    def kata(self, *kata):
        jenis, nilai = self.lihat()
        return jenis == "nama" and nilai in kata

    def wajib_kata(self, kata):
        if not self.kata(kata):
            _tolak(self.nomor, self.baris,
                   " Seharusnya ada kata %s." % kata)
        self.letak += 1

    def urai(self):
        hasil = self.urai_atau()
        if self.letak != len(self.token):
            _tolak(self.nomor, self.baris)
        return hasil

    def urai_atau(self):
        kiri = self.urai_dan()
        while self.kata("atau"):
            self.letak += 1
            kiri = ("atau", kiri, self.urai_dan())
        return kiri

    def urai_dan(self):
        kiri = self.urai_banding()
        while self.kata("dan"):
            self.letak += 1
            kiri = ("dan", kiri, self.urai_banding())
        return kiri

    def urai_banding(self):
        kiri = self.urai_tambah()
        while True:
            if self.kata("tidak") and \
                    self.lihat(1) == ("nama", "sama") and \
                    self.lihat(2) == ("nama", "dengan"):
                self.letak += 3
                kiri = ("tidaksamadengan", kiri,
                        self.urai_tambah())
            elif self.kata("sama") and self.lihat(1) == ("nama", "dengan"):
                self.letak += 2
                kiri = ("samadengan", kiri, self.urai_tambah())
            elif self.kata("lebih") and self.lihat(1) == ("nama", "dari"):
                self.letak += 2
                kiri = ("lebihdari", kiri, self.urai_tambah())
            elif self.kata("kurang") and self.lihat(1) == ("nama", "dari"):
                self.letak += 2
                kiri = ("kurangdari", kiri, self.urai_tambah())
            else:
                return kiri

    def urai_tambah(self):
        kiri = self.urai_kali()
        while self.kata("tambah", "kurang"):
            # "kurang dari" adalah perbandingan, bukan pengurangan.
            if self.kata("kurang") and \
                    self.lihat(1) == ("nama", "dari"):
                break
            operator = self.ambil()[1]
            kiri = (operator, kiri, self.urai_kali())
        return kiri

    def urai_kali(self):
        kiri = self.urai_tunggal()
        while self.kata("kali", "bagi"):
            operator = self.ambil()[1]
            kiri = (operator, kiri, self.urai_tunggal())
        return kiri

    def urai_tunggal(self):
        if self.kata("bukan"):
            self.letak += 1
            return ("bukan", self.urai_tunggal())
        if self.kata("kurang"):
            self.letak += 1
            return ("negatif", self.urai_tunggal())
        return self.urai_dasar()

    def urai_dasar(self):
        jenis, nilai = self.ambil()
        if jenis == "teks":
            return ("teks", nilai)
        if jenis == "angka":
            if "," in nilai:
                return ("desimal", float(nilai.replace(",", ".")))
            if "." in nilai:
                _tolak(self.nomor, self.baris,
                       " Angka desimal ditulis dengan koma, "
                       "misalnya 3,5, bukan dengan titik.")
            return ("angka", int(nilai))
        if jenis == "(":
            hasil = self.urai_atau()
            if self.ambil()[0] != ")":
                _tolak(self.nomor, self.baris)
            return hasil
        if jenis == "nama":
            if nilai == "daftar":
                isi = []
                # Isi dipisah koma; tanpa isi berarti daftar kosong.
                if self.lihat()[0] in ("teks", "angka", "nama", "("):
                    isi.append(self.urai_tambah())
                    while self.lihat()[0] == ",":
                        self.letak += 1
                        isi.append(self.urai_tambah())
                return ("daftar", isi)
            if nilai == "benar":
                return ("benarsalah", 1)
            if nilai == "salah":
                return ("benarsalah", 0)
            if nilai in self.jumlah_masukan:
                masukan = [self.urai_dasar()
                           for _ in range(self.jumlah_masukan[nilai])]
                hasil = ("panggil", nilai, masukan)
            else:
                hasil = ("nama", nilai)
            while self.kata("punya"):
                self.letak += 1
                jenis_isi, nama_isi = self.ambil()
                if jenis_isi != "nama":
                    _tolak(self.nomor, self.baris,
                           " Sesudah punya harus nama isi bentuk.")
                hasil = ("punya", hasil, nama_isi)
            return hasil
        _tolak(self.nomor, self.baris)


def _urai_jenis(token, letak, nomor, baris, bentuk=()):
    """Baca jenis sesudah berjenis/menghasilkan; kembalikan
    (jenis, letak_baru)."""
    if letak < len(token) and token[letak] == ("nama", "angka"):
        return "angka", letak + 1
    if letak < len(token) and token[letak] == ("nama", "desimal"):
        return "desimal", letak + 1
    if letak < len(token) and token[letak] == ("nama", "teks"):
        return "teks", letak + 1
    if (letak + 1 < len(token) and token[letak] == ("nama", "benar")
            and token[letak + 1] == ("nama", "salah")):
        return "benarsalah", letak + 2
    if letak < len(token) and token[letak] == ("nama", "kosong"):
        return "kosong", letak + 1
    if letak < len(token) and token[letak] == ("nama", "byte"):
        return "byte", letak + 1
    if (letak + 1 < len(token)
            and token[letak] == ("nama", "daftar")
            and token[letak + 1][0] == "nama"):
        isi = token[letak + 1][1]
        if isi in ("teks", "angka", "desimal"):
            return "daftar" + isi, letak + 2
        if isi == "byte":
            _tolak(nomor, baris,
                   " Byte adalah susunan byte sendiri, bukan "
                   "daftar; tulis berjenis byte saja.")
        if isi in bentuk:
            return "daftarbentuk:" + isi, letak + 2
    if letak < len(token) and token[letak][0] == "nama" and \
            token[letak][1] in bentuk:
        return "bentuk:" + token[letak][1], letak + 1
    _tolak(nomor, baris,
           " Jenis ini belum bisa disusun langsung; yang bisa "
           "angka, desimal, teks, benar salah, byte, daftar "
           "teks, daftar angka, daftar desimal, dan nama "
           "bentuk yang sudah dibuat.")


class Program:
    def __init__(self):
        self.judul_layar = None
        # Kepala layar format baru tahap 67 (bootstrap saja):
        # nama/versi aplikasi dari kepala sumber.
        self.nama_aplikasi = None
        self.versi_aplikasi = None
        # Kepala identitas gabungan + izin internet.
        self.paket_aplikasi = None
        self.kode_versi_aplikasi = None
        self.sdk_minimal_aplikasi = None
        self.sdk_target_aplikasi = None
        self.sdk_minimal_baris = 0
        self.sdk_target_baris = 0
        self.sdk_minimal_bersih = ""
        self.sdk_target_bersih = ""
        self.izin_internet_alasan = None
        self.tanpa_internet_baris = 0
        # Kepala izin gabungan3: daftar dict kata/alasan/
        # pemicu/baris menurut urutan penulisan, kata yang
        # frasa pemakainya ditemukan, teks status akhir
        # (alasan + peringatan tanpa pemakai) persis akhiran
        # status umum5 gabungan3, dan pemicu layanan server
        # dari izin layanan latar depan atau kata server.
        self.izin = []
        self.izin_dipakai = set()
        self.ada_izin_berbahaya = False
        self.teks_alasan_izin = ""
        self.peringatan_izin = ""
        self.status_izin = ""
        self.ada_layanan_server_kepala = False
        # Gabungan4: jenis frasa inti runtime yang dipakai
        # (1 kamera, 2 mulai rekam, 3 berhenti rekam,
        # 4 bluetooth), izin berbahaya tiap fungsi dari
        # frasa penangan + pembantu transitif, dan peta
        # fitur bergerbang (unsur tombol/daftar/baris).
        self.frasa_runtime = set()
        self.fungsi_izin = {}
        self.fitur = []
        self.ada_gerbang_fitur = False
        self.izin_fitur = []
        self.layar = []       # dict judul/unsur, urutan penulisan
        self.unsur = []       # semua unsur, tiap unsur tahu layarnya
        self.nilai = []       # dict nama/jenis/tetap/ungkapan/nomor
        self.fungsi = {}      # nama -> dict masukan/hasil/badan/nomor
        self.urutan_fungsi = []
        self.bentuk = {}      # nama -> [(isi, jenis), ...]
        self.urutan_bentuk = []


def _periksa_paket_kepala(nomor, bersih, nilai):
    # Paket aplikasi: segmen huruf kecil diawali huruf,
    # dipisah titik, minimal satu titik, paling banyak 255
    # huruf. Sama ly2PeriksaPaketAplikasi umum5 gabungan.
    if not nilai:
        _tolak(nomor, bersih, " Paket aplikasi kosong.")
    if len(nilai.encode("utf-8")) > 255:
        _tolak(nomor, bersih,
               " Paket aplikasi terlalu panjang, paling "
               "banyak 255 huruf.")
    awal_segmen = True
    ada_titik = False
    for huruf in nilai:
        if huruf == ".":
            if awal_segmen:
                _tolak(nomor, bersih,
                       " Paket aplikasi segmen kosong, titik "
                       "tidak boleh dobel atau di awal.")
            awal_segmen = True
            ada_titik = True
        elif awal_segmen:
            if not "a" <= huruf <= "z":
                _tolak(nomor, bersih,
                       " Paket aplikasi tiap segmen harus "
                       "diawali huruf kecil.")
            awal_segmen = False
        elif not ("a" <= huruf <= "z" or huruf.isdigit()
                  and huruf.isascii() or huruf == "_"):
            _tolak(nomor, bersih,
                   " Paket aplikasi hanya boleh huruf kecil, "
                   "angka, garis bawah, dan titik.")
    if awal_segmen:
        _tolak(nomor, bersih,
               " Paket aplikasi tidak boleh berakhir titik.")
    if not ada_titik:
        _tolak(nomor, bersih,
               " Paket aplikasi harus memakai titik, contoh "
               "id.pla.bahasa.")


def _angka_kepala(nomor, bersih, sisa, maks, pesan):
    # Angka kepala tanpa tanda 1..maks; bukan angka, nol,
    # negatif, desimal, kata tambahan, terlalu besar ditolak.
    inti = sisa.lstrip("0")
    if not re.fullmatch(r"[0-9]+", sisa) or \
            len(inti) > len(str(maks)):
        _tolak(nomor, bersih, pesan)
    nilai = int(sisa)
    if nilai < 1 or nilai > maks:
        _tolak(nomor, bersih, pesan)
    return nilai


def _baris_bersih(kode):
    hasil = []
    for nomor, baris in enumerate(kode.splitlines(), 1):
        bersih = baris.strip()
        if bersih and not bersih.startswith("catatan "):
            hasil.append((nomor, bersih))
    return hasil


# ----------------------------------------------------------------
# Kepala izin beralasan gabungan3 (kamus dua belas kata)
# ----------------------------------------------------------------
# Meniru u5UraiBarisIzin/u5PeriksaPemakaiIzin/mfTambahIzinKata
# dan jalur izin saat jalan ij* umum5 gabungan3: sepuluh kata
# berbahaya wajib ketika, internet dan layanan latar depan
# izin biasa. Galat izin berbunyi persis status umum5:
# "galat izin baris N: ..." dengan nomor baris sumber asli.

KATA_IZIN = ("kamera", "mikrofon", "lokasi", "internet",
             "berkas", "notifikasi", "sensor gerak", "telepon",
             "kontak", "kalender", "layanan latar depan",
             "bluetooth")
KATA_IZIN_BERBAHAYA = ("kamera", "mikrofon", "lokasi", "berkas",
                       "notifikasi", "sensor gerak", "telepon",
                       "kontak", "kalender", "bluetooth")
_DAFTAR_KATA_IZIN = ", ".join("izin " + k for k in KATA_IZIN)

# Kata izin -> uses-permission manifes (nama, maxSdkVersion
# atau None), tepat sekali, urutan mfTambahIzinKata.
IZIN_MANIFES = {
    "kamera": [("android.permission.CAMERA", None)],
    "mikrofon": [("android.permission.RECORD_AUDIO", None)],
    "lokasi": [("android.permission.ACCESS_FINE_LOCATION", None),
               ("android.permission.ACCESS_COARSE_LOCATION", None)],
    "internet": [("android.permission.INTERNET", None)],
    "berkas": [("android.permission.READ_MEDIA_IMAGES", None),
               ("android.permission.READ_MEDIA_VIDEO", None),
               ("android.permission.READ_MEDIA_AUDIO", None),
               ("android.permission.READ_EXTERNAL_STORAGE", 32)],
    "notifikasi": [("android.permission.POST_NOTIFICATIONS", None)],
    "sensor gerak": [("android.permission.ACTIVITY_RECOGNITION",
                      None)],
    "telepon": [("android.permission.CALL_PHONE", None)],
    "kontak": [("android.permission.READ_CONTACTS", None)],
    "kalender": [("android.permission.READ_CALENDAR", None)],
    "layanan latar depan": [
        ("android.permission.FOREGROUND_SERVICE", None),
        ("android.permission.FOREGROUND_SERVICE_DATA_SYNC", None)],
    "bluetooth": [("android.permission.BLUETOOTH_CONNECT", None),
                  ("android.permission.BLUETOOTH_SCAN", None),
                  ("android.permission.BLUETOOTH", 30),
                  ("android.permission.BLUETOOTH_ADMIN", 30)],
}

# Izin Android yang dicek/diminta saat jalan per kata
# berbahaya (ijDaftarkanStringKata); nama lama bluetooth dan
# internet tidak pernah masuk DEX hasil.
IZIN_JALAN_ANDROID = {
    "kamera": ["android.permission.CAMERA"],
    "mikrofon": ["android.permission.RECORD_AUDIO"],
    "lokasi": ["android.permission.ACCESS_FINE_LOCATION",
               "android.permission.ACCESS_COARSE_LOCATION"],
    "berkas": ["android.permission.READ_MEDIA_IMAGES",
               "android.permission.READ_MEDIA_VIDEO",
               "android.permission.READ_MEDIA_AUDIO",
               "android.permission.READ_EXTERNAL_STORAGE"],
    "notifikasi": ["android.permission.POST_NOTIFICATIONS"],
    "sensor gerak": ["android.permission.ACTIVITY_RECOGNITION"],
    "telepon": ["android.permission.CALL_PHONE"],
    "kontak": ["android.permission.READ_CONTACTS"],
    "kalender": ["android.permission.READ_CALENDAR"],
    "bluetooth": ["android.permission.BLUETOOTH_CONNECT",
                  "android.permission.BLUETOOTH_SCAN"],
}

# Frasa pemakai per kata (u5FrasaPemakai, urutan sama):
# frasa utuh berbatas kata di baris tanpa tulisan berkutip.
FRASA_PEMAKAI = {
    "kamera": ("minta izin kamera", "buka kamera",
               "tutup kamera", "mulai kamera", "ambil foto",
               "panduan kamera", "lampu kilat"),
    "mikrofon": ("minta izin mikrofon", "buka mikrofon",
                 "tutup mikrofon", "mulai rekam suara",
                 "berhenti rekam suara", "rekam suara",
                 "dengarkan suara"),
    "lokasi": ("minta izin lokasi", "ambil lokasi",
               "baca lokasi", "lokasi sekarang", "lokasi saya"),
    "kontak": ("minta izin kontak", "baca kontak",
               "daftar kontak", "ambil kontak"),
    "kalender": ("minta izin kalender", "baca kalender",
                 "baca jadwal", "ambil kalender"),
    "telepon": ("minta izin telepon", "telpon nomor",
                "telepon nomor", "panggil nomor"),
    "notifikasi": ("minta izin notifikasi", "kirim notifikasi",
                   "tampilkan notifikasi"),
    "berkas": ("minta izin berkas", "baca berkas pilihan",
               "ambil berkas pilihan", "pilih berkas",
               "pilih foto", "pilih media"),
    "sensor gerak": ("minta izin sensor gerak",
                     "minta izin langkah",
                     "mulai hitung langkah",
                     "berhenti hitung langkah",
                     "hitung langkah"),
    "bluetooth": ("minta izin bluetooth", "buka bluetooth",
                  "tutup bluetooth", "cari bluetooth",
                  "hubungkan bluetooth", "putuskan bluetooth",
                  "daftar bluetooth", "kirim bluetooth",
                  "terima bluetooth", "bluetooth"),
    "internet": ("kirimteksaman", "ambilbyteaman",
                 "ambilteksaman", "ambilteks",
                 "ambil teks internet"),
    "layanan latar depan": ("nyalakan server", "matikan server",
                            "sajikan katalog", "alamat server"),
}
# Urutan pemeriksaan pemakai u5PeriksaPemakaiIzin.
_URUTAN_PEMAKAI = ("kamera", "mikrofon", "lokasi", "kontak",
                   "kalender", "telepon", "notifikasi", "berkas",
                   "sensor gerak", "bluetooth", "internet",
                   "layanan latar depan")

# Baris perintah frasa pemakai yang ditelan sebar baris
# (u5BarisFrasaPemakai): runtime frasanya belum dibangkitkan,
# izinnya yang ditegakkan, sama gabungan3.
FRASA_TELAN = (
    "minta izin kamera", "buka kamera", "tutup kamera",
    "mulai kamera", "ambil foto", "panduan kamera",
    "lampu kilat", "minta izin mikrofon", "buka mikrofon",
    "tutup mikrofon", "mulai rekam suara",
    "berhenti rekam suara", "rekam suara", "dengarkan suara",
    "minta izin lokasi", "ambil lokasi", "baca lokasi",
    "minta izin kontak", "baca kontak", "ambil kontak",
    "minta izin kalender", "baca kalender", "baca jadwal",
    "ambil kalender", "minta izin telepon", "telpon nomor",
    "telepon nomor", "panggil nomor", "minta izin notifikasi",
    "kirim notifikasi", "tampilkan notifikasi",
    "minta izin berkas", "baca berkas pilihan",
    "ambil berkas pilihan", "pilih berkas", "pilih foto",
    "pilih media", "minta izin sensor gerak",
    "minta izin langkah", "mulai hitung langkah",
    "berhenti hitung langkah", "hitung langkah",
    "minta izin bluetooth", "buka bluetooth", "tutup bluetooth",
    "cari bluetooth", "hubungkan bluetooth",
    "putuskan bluetooth", "kirim bluetooth", "terima bluetooth",
    "bluetooth")


def _kecil_ascii(nilai):
    # ly2Kecil: hanya A-Z yang dikecilkan.
    return "".join(chr(ord(h) + 32) if "A" <= h <= "Z" else h
                   for h in nilai)


def _tanpa_kutip(baris):
    # u5TanpaKutip: tulisan berkutip diganti spasi supaya kata
    # di dalam label tidak dianggap pemakai izin.
    hasil = []
    dalam_kutip = False
    for huruf in baris:
        if huruf == '"':
            dalam_kutip = not dalam_kutip
            hasil.append(" ")
        elif dalam_kutip:
            hasil.append(" ")
        else:
            hasil.append(huruf)
    return "".join(hasil)


def _huruf_kata(huruf):
    return huruf.isascii() and (huruf.isalnum() or huruf == "_")


def _ada_frasa(isi, frasa):
    # u5AdaFrasa: frasa utuh berbatas kata; kameraku tidak
    # cocok dengan kamera.
    letak = 0
    while True:
        posisi = isi.find(frasa, letak)
        if posisi < 0:
            return False
        sebelum = isi[posisi - 1] if posisi > 0 else " "
        sesudah_letak = posisi + len(frasa)
        sesudah = isi[sesudah_letak] \
            if sesudah_letak < len(isi) else " "
        if not _huruf_kata(sebelum) and \
                not _huruf_kata(sesudah):
            return True
        letak = posisi + 1


def _awalan_frasa(isi, frasa):
    # u5AwalanFrasa: frasa di awal baris berbatas kata.
    if not isi.startswith(frasa):
        return False
    if len(isi) == len(frasa):
        return True
    return not _huruf_kata(isi[len(frasa)])


def _galat_izin(nomor, pesan):
    raise ValueError("galat izin baris %d: %s" % (nomor, pesan))


def _kalimat_alasan_izin(izin):
    # u5KalimatAlasanIzin: alasan + ketika diumumkan sebelum
    # kotak sistem.
    hasil = "Izin %s diperlukan: %s" % (izin["kata"],
                                        izin["alasan"])
    if izin["pemicu"]:
        hasil += " ketika " + izin["pemicu"]
    return hasil + ". "


def _kalimat_penolakan_izin(izin):
    # u5KalimatPenolakanIzin.
    hasil = "Izin %s ditolak: %s. " % (izin["kata"],
                                       izin["alasan"])
    if izin["pemicu"]:
        hasil += "Fitur %s tidak dapat dipakai. " % izin["pemicu"]
    else:
        hasil += ("Fitur yang membutuhkan izin %s tidak dapat "
                  "dipakai. " % izin["kata"])
    return hasil


def _periksa_ekor_izin(ekor, kata, nomor):
    # u5PeriksaEkorIzin: sesudah alasan hanya boleh ketika
    # perbuatan pengguna, bukan saat aplikasi dibuka.
    if ekor == "":
        return ""
    if not ekor.startswith("ketika "):
        _galat_izin(
            nomor, "sesudah alasan izin %s hanya boleh ketika "
            "perbuatan pengguna" % kata)
    pemicu = ekor[len("ketika "):].strip(" ")
    if len(pemicu) < 3:
        _galat_izin(
            nomor, "pemicu izin %s terlalu pendek; sebut "
            "perbuatan penggunanya" % kata)
    kecil = _kecil_ascii(pemicu)
    if kecil.startswith("membuka aplikasi") or \
            kecil.startswith("aplikasi dibuka") or \
            kecil == "mulai":
        _galat_izin(
            nomor, "izin %s tidak boleh diminta saat aplikasi "
            "dibuka; izin diminta saat fitur dipakai" % kata)
    return pemicu


def _urai_baris_izin(baris, nomor, sudah_layar, program):
    # u5UraiBarisIzin persis: kata kamus, alasan berkutip
    # minimal 10 huruf, ekor ketika, berbahaya wajib ketika,
    # izin dan alasan tidak boleh dobel.
    if sudah_layar:
        _galat_izin(
            nomor, "izin harus di kepala program sebelum "
            "layar pertama")
    bersih = baris.lstrip(" ")
    sisa = bersih[len("izin"):].strip(" ")
    if sisa == "":
        _galat_izin(
            nomor, "kata izin kosong; kata izin yang sah: "
            + _DAFTAR_KATA_IZIN)
    posisi = sisa.find(" alasan")
    if posisi < 0:
        kata_tanpa = _kecil_ascii(sisa)
        if kata_tanpa in KATA_IZIN:
            _galat_izin(
                nomor, 'izin %s tanpa alasan; bentuknya izin %s '
                'alasan "alasan minimal 10 huruf"'
                % (kata_tanpa, kata_tanpa))
        _galat_izin(
            nomor, "izin %s tidak dikenal; kata izin yang sah: "
            "%s" % (kata_tanpa, _DAFTAR_KATA_IZIN))
    kata = _kecil_ascii(sisa[:posisi].strip(" "))
    if kata not in KATA_IZIN:
        _galat_izin(
            nomor, "izin %s tidak dikenal; kata izin yang sah: "
            "%s" % (kata, _DAFTAR_KATA_IZIN))
    sesudah = sisa[posisi + len(" alasan"):].lstrip(" ")
    if not sesudah.startswith('"'):
        _galat_izin(
            nomor, 'izin %s tanpa alasan; bentuknya izin %s '
            'alasan "alasan minimal 10 huruf"' % (kata, kata))
    tutup = sesudah.find('"', 1)
    alasan = sesudah[1:tutup].strip(" ") if tutup > 1 else ""
    if alasan == "":
        if sesudah.startswith('""'):
            _galat_izin(
                nomor, "alasan izin %s kosong; alasan minimal "
                "10 huruf" % kata)
        _galat_izin(
            nomor, "alasan izin %s kutipnya tidak ditutup" % kata)
    if len(alasan) < 10:
        _galat_izin(
            nomor, "alasan izin %s terlalu pendek; alasan "
            "minimal 10 huruf" % kata)
    ekor = sesudah[tutup + 1:].lstrip(" ")
    pemicu = _periksa_ekor_izin(ekor, kata, nomor)
    if kata in KATA_IZIN_BERBAHAYA and pemicu == "":
        _galat_izin(
            nomor, "izin %s berbahaya belum menyebut kapan "
            "diminta; tambahkan ketika perbuatan pengguna "
            "sesudah alasan karena izin diminta saat fitur "
            "dipakai, bukan saat aplikasi dibuka" % kata)
    if kata == "internet" and program.tanpa_internet_baris:
        _galat_izin(
            nomor, "izin internet bertentangan dengan tanpa "
            "internet baris %d; hapus salah satu"
            % program.tanpa_internet_baris)
    for lama in program.izin:
        if lama["kata"] == kata:
            _galat_izin(
                nomor, "izin %s ditulis dua kali, pertama baris "
                "%d; setiap izin cukup satu kali"
                % (kata, lama["baris"]))
        if _kecil_ascii(lama["alasan"]) == _kecil_ascii(alasan):
            _galat_izin(
                nomor, "alasan izin %s sama persis dengan alasan "
                "baris %d; setiap izin alasannya sendiri"
                % (kata, lama["baris"]))
    program.izin.append({"kata": kata, "alasan": alasan,
                         "pemicu": pemicu, "baris": nomor})
    if kata == "internet":
        program.izin_internet_alasan = alasan
    if kata == "layanan latar depan":
        program.ada_layanan_server_kepala = True


def _periksa_pemakai_izin(baris_sumber, program):
    # u5PeriksaPemakaiIzin: frasa pemakai berbahaya tanpa izin
    # kepala beralasan cocok ditolak pada baris pemakainya;
    # izin kepala tanpa pemakai diperingatkan status akhir.
    dinyatakan = {izin["kata"] for izin in program.izin}
    dipakai = set()
    for nomor, baris in enumerate(baris_sumber, 1):
        potong = baris.lstrip(" ")
        awal = _kecil_ascii(potong)
        if awal.startswith("catatan ") or awal == "catatan" or \
                awal.startswith("izin ") or awal == "izin":
            continue
        bersih = _kecil_ascii(_tanpa_kutip(potong))
        for kata in _URUTAN_PEMAKAI:
            frasa = None
            for calon in FRASA_PEMAKAI[kata]:
                if _ada_frasa(bersih, calon):
                    frasa = calon
                    break
            if frasa is None:
                continue
            dipakai.add(kata)
            if kata == "internet" and \
                    program.tanpa_internet_baris:
                _galat_izin(
                    nomor, 'frasa "%s" memakai internet, '
                    "bertentangan dengan tanpa internet baris "
                    "%d; hapus tanpa internet atau hapus frasa "
                    "itu" % (frasa, program.tanpa_internet_baris))
            # Jalur D: ambilTeks/Aman tanpa kepala izin
            # internet dibangkitkan izinnya dengan alasan
            # tercatat tepat sekali, sama penyusun umum5;
            # kepala pengguna tetap menang.
            if kata == "internet" and frasa in (
                    "ambilteks", "ambilteksaman",
                    "kirimteksaman", "ambilbyteaman") and \
                    "internet" not in dinyatakan:
                alasan_otomatis = (
                    "Mengirim dan mengambil data dari "
                    "internet dengan kata jaringan aman atas "
                    "pilihan pengguna"
                    if frasa in ("kirimteksaman",
                                 "ambilbyteaman") else
                    "Mengambil teks dari internet "
                    "dengan ambilTeks atas pilihan "
                    "pengguna")
                program.izin.append({
                    "kata": "internet",
                    "alasan": alasan_otomatis,
                    "pemicu": "", "baris": nomor,
                    "otomatis": True})
                program.izin_internet_alasan = \
                    program.izin[-1]["alasan"]
                dinyatakan.add("internet")
            if kata in KATA_IZIN_BERBAHAYA and \
                    kata not in dinyatakan:
                _galat_izin(
                    nomor, 'frasa "%s" memakai %s tanpa izin '
                    'kepala beralasan yang cocok; tambahkan izin '
                    '%s alasan "alasan minimal 10 huruf" ketika '
                    "perbuatan pengguna di kepala sebelum layar "
                    "pertama" % (frasa, kata, kata))
    # Kata server pilihan 10 dan 117 tanpa kepala izin
    # internet dibangkitkan izinnya dengan alasan tercatat
    # tepat sekali, sama penyusun umum5; kepala pengguna
    # tetap menang, tanpa internet sudah menolak kata
    # server sebelum pemeriksaan ini.
    if program.ada_layanan_server_kepala and \
            not program.tanpa_internet_baris:
        dipakai.add("internet")
        dipakai.add("layanan latar depan")
        if "internet" not in dinyatakan:
            baris_server = 0
            for nomor, baris in enumerate(baris_sumber, 1):
                potong = baris.lstrip(" ")
                if potong.startswith(
                        "izin layanan latar depan") or any(
                        potong == kata_server or
                        potong.startswith(kata_server + " ")
                        for kata_server in (
                            "sajikan katalog",
                            "nyalakan server",
                            "matikan server",
                            "alamat server")):
                    baris_server = nomor
                    break
            program.izin.append({
                "kata": "internet",
                "alasan": "Menyajikan katalog dan aplikasi "
                          "PLA dari HP sendiri dengan kata "
                          "server atas pilihan pengguna",
                "pemicu": "", "baris": baris_server,
                "otomatis": True})
            program.izin_internet_alasan = \
                program.izin[-1]["alasan"]
            dinyatakan.add("internet")
    program.izin_dipakai = dipakai
    # u5TeksAlasanIzin + peringatan: akhiran status akhir.
    if program.izin:
        teks = " izin %d alasan" % len(program.izin)
        for izin in program.izin:
            teks += " %s=%s" % (izin["kata"], izin["alasan"])
            if izin["pemicu"]:
                teks += " ketika " + izin["pemicu"]
        program.teks_alasan_izin = teks
    peringatan = ""
    for izin in program.izin:
        if izin["kata"] not in dipakai:
            if peringatan == "":
                peringatan = " peringatan izin tanpa pemakai:"
            peringatan += " %s baris %d;" % (izin["kata"],
                                             izin["baris"])
    if peringatan:
        peringatan += (" hapus izin berlebih itu bila tidak ada "
                       "fitur yang memakainya")
    program.peringatan_izin = peringatan
    program.status_izin = program.teks_alasan_izin + peringatan
    if program.tanpa_internet_baris:
        program.status_izin += " tanpa internet"



# Frasa inti runtime gabungan4 (rfJenisFrasaBaris): baris
# persis frasa inti diteruskan jadi panggilan pintu runtime
# di titiknya di dalam fungsi; frasa mirip asing ditolak.
FRASA_RUNTIME = {
    1: "rfKamera",
    2: "rfRekamMulai",
    3: "rfRekamBerhenti",
    4: "rfBluetooth",
    5: "rfPilihLagu",
    6: "rfPutarLagu",
    7: "rfJedaLagu",
    8: "rfLanjutLagu",
    9: "rfBerhentiLagu",
    10: "rfPutarNadaContoh",
    11: "rfTerapkanSuaraGlobal",
    12: "rfMatikanSuaraGlobal",
}
FRASA_AUDIO = {
    "pilih lagu": 5, "putar lagu": 6, "jeda lagu": 7,
    "lanjut lagu": 8, "berhenti lagu": 9,
    "putar nada contoh": 10, "terapkan suara global": 11,
    "matikan suara global": 12,
}


def _jenis_frasa_inti(baris):
    # 1 kamera belakang (buka kamera juga), 2 mulai rekam,
    # 3 berhenti rekam, 4 hubungkan bluetooth, 0 bukan frasa
    # inti, -1 frasa mirip yang tidak dikenal. Tulisan
    # berkutip dan catatan tidak cocok.
    bersih = _kecil_ascii(_tanpa_kutip(baris.strip())).strip()
    if bersih in ("buka kamera belakang", "buka kamera"):
        return 1
    if bersih == "mulai rekam suara":
        return 2
    if bersih == "berhenti rekam suara":
        return 3
    if bersih == "hubungkan bluetooth":
        return 4
    if bersih in FRASA_AUDIO:
        return FRASA_AUDIO[bersih]
    if bersih.startswith(("buka kamera ", "mulai rekam ",
                          "berhenti rekam ", "hubungkan ",
                          "pilih lagu ", "putar ", "jeda ",
                          "lanjut ", "berhenti lagu ",
                          "terapkan suara ", "matikan suara ")):
        return -1
    return 0


def _galat_frasa(nomor, pesan):
    raise ValueError("galat frasa baris %d: %s" % (nomor, pesan))


def _periksa_galat_frasa(baris_sumber):
    # Galat frasa dilaporkan sebelum galat izin, sama urutan
    # jalanUmum5 runtime-frasa: frasa asing/mirip dan frasa
    # inti di layar atau tingkat atas ditolak bernomor baris.
    dalam_fungsi = False
    dalam_layar = False
    for nomor, baris in enumerate(baris_sumber, 1):
        potong = baris.lstrip(" ")
        if potong.startswith("fungsi "):
            dalam_fungsi = True
        elif potong == "selesai fungsi":
            dalam_fungsi = False
        elif potong.startswith("layar "):
            dalam_layar = True
        elif potong == "selesai layar":
            dalam_layar = False
        jenis = _jenis_frasa_inti(baris)
        if jenis < 0:
            _galat_frasa(
                nomor, "frasa tidak dikenal; frasa inti yang "
                "dibangkitkan adalah buka kamera belakang, "
                "mulai rekam suara, berhenti rekam suara, "
                "hubungkan bluetooth, pilih lagu, putar lagu, "
                "jeda lagu, lanjut lagu, berhenti lagu, putar "
                "nada contoh, terapkan suara global, dan "
                "matikan suara global")
        if jenis > 0 and (not dalam_fungsi or dalam_layar):
            _galat_frasa(
                nomor, "frasa inti runtime harus di dalam "
                "fungsi, bukan di layar atau tingkat atas")


def _hitung_fungsi_izin(baris_sumber):
    # gfBangunPeta: izin berbahaya tiap fungsi dari frasa
    # pemakai kamus tertutup di badan fungsi itu, termasuk
    # fungsi pembantu yang dipanggil secara transitif
    # (telusur tumpukan panggilan nama fungsi kata utuh).
    # Frasa di catatan/tulisan berkutip tidak dihitung.
    nama_fungsi = []
    for baris in baris_sumber:
        cocok = re.match(r"\s*fungsi\s+([A-Za-z_]\w*)", baris)
        if cocok and cocok.group(1) not in nama_fungsi:
            nama_fungsi.append(cocok.group(1))
    langsung = {nama: set() for nama in nama_fungsi}
    panggil = {nama: set() for nama in nama_fungsi}
    nama_kecil = {}
    for nama in nama_fungsi:
        nama_kecil.setdefault(_kecil_ascii(nama),
                              []).append(nama)
    fungsi_kini = None
    for baris in baris_sumber:
        potong = baris.lstrip(" ")
        cocok = re.match(r"fungsi\s+([A-Za-z_]\w*)", potong)
        if cocok:
            fungsi_kini = cocok.group(1)
            continue
        if potong == "selesai fungsi":
            fungsi_kini = None
            continue
        if fungsi_kini is None:
            continue
        awal = _kecil_ascii(potong)
        if awal.startswith("catatan ") or awal == "catatan":
            continue
        bersih = _kecil_ascii(_tanpa_kutip(potong))
        for kata in KATA_IZIN_BERBAHAYA:
            if any(_ada_frasa(bersih, frasa)
                   for frasa in FRASA_PEMAKAI[kata]):
                langsung[fungsi_kini].add(kata)
        # Kata utuh lewat himpunan token baris: sama makna
        # _ada_frasa untuk nama fungsi, tetapi badan besar
        # ratusan fungsi tidak dipindai nama demi nama.
        for token in set(re.findall(
                r"[a-z_][a-z0-9_]*", bersih)):
            for nama in nama_kecil.get(token, ()):
                if nama != fungsi_kini:
                    panggil[fungsi_kini].add(nama)
    hasil = {}
    for nama in nama_fungsi:
        terkumpul = set()
        tumpuk = [nama]
        dikunjungi = set()
        while tumpuk:
            kini = tumpuk.pop()
            if kini in dikunjungi:
                continue
            dikunjungi.add(kini)
            terkumpul |= langsung.get(kini, set())
            tumpuk.extend(panggil.get(kini, ()))
        hasil[nama] = terkumpul
    return hasil


def _hitung_fitur(program):
    # Peta fitur gerbang: unsur tombol/daftar/baris format
    # baru identitasnya nomor unsur global termasuk judul
    # tiap layar (sama ly2U umum5; baris animasi tidak
    # dihitung cermin), tombol tunggal format lama identitas
    # 1. Izin fitur dari penangan + pembantu transitif;
    # penangan tanpa frasa tidak digerbang.
    dinyatakan = {izin["kata"]: izin for izin in program.izin
                  if izin["kata"] in KATA_IZIN_BERBAHAYA}
    ada_format_baru = any("nama" in layar
                          for layar in program.layar)
    penangan_unsur = [u for u in program.unsur if u["ketuk"]]
    nomor = 0
    fitur = []
    for indeks_layar, layar in enumerate(program.layar):
        if "nama" in layar:
            nomor += 1  # judul unsur pertama layar itu
        for unsur in layar["unsur"]:
            nomor += 1
            unsur["fitur_id"] = nomor
            unsur["izin_fitur"] = []
            if not unsur["ketuk"] or unsur["jenis"] not in (
                    "tombol", "daftarmenu", "baris",
                    "daftarbutir", "bilah", "kosong"):
                continue
            kata_fitur = program.fungsi_izin.get(
                unsur["ketuk"], set())
            izin_fitur = [dinyatakan[kata]
                          for kata in (i["kata"]
                                       for i in program.izin)
                          if kata in kata_fitur
                          and kata in dinyatakan]
            unsur["izin_fitur"] = [i["kata"] for i in izin_fitur]
            if izin_fitur:
                fitur.append({
                    "id": nomor, "unsur": unsur,
                    "penangan": unsur["ketuk"],
                    "izin": izin_fitur, "layar": indeks_layar})
    if not ada_format_baru and len(penangan_unsur) == 1:
        penangan_unsur[0]["fitur_id"] = 1
        for butir in fitur:
            butir["id"] = 1
    program.fitur = fitur
    program.ada_gerbang_fitur = bool(fitur)
    kata_semua = []
    for butir in fitur:
        for izin in butir["izin"]:
            if izin["kata"] not in kata_semua:
                kata_semua.append(izin["kata"])
    program.izin_fitur = [dinyatakan[kata] for kata in
                          (i["kata"] for i in program.izin)
                          if kata in kata_semua]
    if not program.ada_gerbang_fitur:
        for unsur in program.unsur:
            if unsur["jenis"] == "status":
                unsur["jenis"] = "tulisan"

def _urai_izin_program(kode, program):
    """Sebar baris izin/frasa/server seperti u5SebarBaris.

    Mengembalikan (nomor baris yang ditelan, pengganti baris
    frasa inti runtime): kepala izin, baris perintah frasa
    pemakai kamus lain, dan kata server ditelan supaya
    pengurai utama tidak melihatnya lagi; frasa inti runtime
    di dalam fungsi diganti panggilan pintu rf* unik per
    nomor sumber di titik frasa itu. Nomor baris asli
    dipertahankan untuk galat lain. Pemeriksaan pemakai
    jalan sesudah semua kepala izin terkumpul, sebelum
    pengurai utama, sama urutan jalanUmum5 gabungan4.
    """
    baris_sumber = kode.splitlines()
    _periksa_galat_frasa(baris_sumber)
    buang = set()
    pengganti = {}
    sudah_layar = False
    dalam_fungsi = False
    for nomor, baris in enumerate(baris_sumber, 1):
        potong = baris.lstrip(" ")
        if potong.startswith("fungsi "):
            dalam_fungsi = True
        elif potong == "selesai fungsi":
            dalam_fungsi = False
        if potong == "tanpa internet":
            if sudah_layar:
                _galat_izin(
                    nomor, "tanpa internet harus di kepala "
                    "program sebelum layar pertama")
            if program.tanpa_internet_baris:
                _galat_izin(
                    nomor, "tanpa internet ditulis dua kali, "
                    "pertama baris %d; cukup satu kali"
                    % program.tanpa_internet_baris)
            if any(izin["kata"] == "internet"
                   for izin in program.izin):
                _galat_izin(
                    nomor, "tanpa internet bertentangan dengan "
                    "izin internet di kepala; hapus salah satu")
            program.tanpa_internet_baris = nomor
            buang.add(nomor)
            continue
        if potong == "izin" or potong.startswith("izin "):
            _urai_baris_izin(baris, nomor, sudah_layar, program)
            buang.add(nomor)
            continue
        jenis_frasa = _jenis_frasa_inti(baris)
        awalan_tugas = None
        if jenis_frasa == 0 and dalam_fungsi:
            # Bentuk bertugas: buat/ubah nama sama dengan
            # <frasa inti> menyimpan hasil angka frasa itu
            # (1 diterima, 0 ditolak) supaya label/status
            # pemanggil mengikuti hasil nyata, bukan andaian.
            cocok = re.match(
                r"^(buat|ubah) ([A-Za-z_]\w*) sama dengan (.+)$",
                potong.strip())
            if cocok:
                jenis_coba = _jenis_frasa_inti(cocok.group(3))
                if jenis_coba != 0:
                    jenis_frasa = jenis_coba
                    awalan_tugas = "%s %s" % (
                        cocok.group(1), cocok.group(2))
        if jenis_frasa > 0 and dalam_fungsi:
            program.frasa_runtime.add(jenis_frasa)
            if awalan_tugas:
                pengganti[nomor] = (
                    "%s sama dengan %s"
                    % (awalan_tugas, FRASA_RUNTIME[jenis_frasa]))
            else:
                pengganti[nomor] = (
                    "buat rfHasilFrasa%d sama dengan %s"
                    % (nomor, FRASA_RUNTIME[jenis_frasa]))
            continue
        bersih = _kecil_ascii(_tanpa_kutip(potong))
        if any(_awalan_frasa(bersih, frasa)
               for frasa in FRASA_TELAN):
            buang.add(nomor)
            continue
        # u5JenisBarisServer: kata server berdiri sendiri
        # menyalakan layanan latar depan dan ditelan.
        if any(potong == kata_server or
               potong.startswith(kata_server + " ")
               for kata_server in ("sajikan katalog",
                                   "nyalakan server",
                                   "matikan server",
                                   "alamat server")):
            if program.tanpa_internet_baris:
                _galat_izin(
                    nomor, "kata server memakai internet, "
                    "bertentangan dengan tanpa internet baris "
                    "%d; hapus tanpa internet atau hapus kata "
                    "server itu" % program.tanpa_internet_baris)
            program.ada_layanan_server_kepala = True
            buang.add(nomor)
            continue
        if potong.startswith("layar "):
            sudah_layar = True
    program.ada_izin_berbahaya = any(
        izin["kata"] in KATA_IZIN_BERBAHAYA
        for izin in program.izin)
    _periksa_pemakai_izin(baris_sumber, program)
    program.fungsi_izin = _hitung_fungsi_izin(baris_sumber)
    return buang, pengganti


def urai_program(kode):
    """Urai program satu layar; tolak yang di luar batas tahap ini."""
    program = Program()
    buang_izin, pengganti_frasa = _urai_izin_program(kode, program)
    baris = [(nomor, pengganti_frasa.get(nomor, bersih))
             for nomor, bersih in _baris_bersih(kode)
             if nomor not in buang_izin]

    # Lewatan pertama: nama dan jumlah masukan semua fungsi,
    # supaya panggilan tanpa kurung bisa diurai.
    jumlah_masukan = {nama: len(masukan)
                      for nama, (masukan, _) in FUNGSI_BAWAAN.items()}
    # Lewatan bentuk: nama dan jumlah isinya, supaya pembuat
    # bentuk dan jenis bernama bisa diurai di mana pun.
    nama_bentuk = {"Kesalahan"}
    jumlah_masukan["Kesalahan"] = 2
    i_bentuk = 0
    while i_bentuk < len(baris):
        nomor_b, bersih_b = baris[i_bentuk]
        cocok_b = re.match(r"bentuk\s+([A-Za-z_]\w*)$", bersih_b)
        if not cocok_b:
            i_bentuk += 1
            continue
        nama_b = cocok_b.group(1)
        _periksa_nama_cadangan(nama_b, nomor_b, "nama bentuk")
        if nama_b in nama_bentuk:
            _tolak(nomor_b, bersih_b, " Nama bentuk ini dobel.")
        nama_bentuk.add(nama_b)
        isi_b = []
        i_bentuk += 1
        while i_bentuk < len(baris) and \
                baris[i_bentuk][1] != "selesai bentuk":
            isi_b.append(baris[i_bentuk])
            i_bentuk += 1
        if i_bentuk >= len(baris):
            raise ValueError(
                "Blok bentuk %s belum ditutup selesai bentuk."
                % nama_b)
        i_bentuk += 1
        jumlah_masukan[nama_b] = len(isi_b)
        program.bentuk[nama_b] = isi_b  # diurai jenisnya di bawah
        program.urutan_bentuk.append(nama_b)
    for nama_b in program.urutan_bentuk:
        isi = []
        for nomor_b, bersih_b in program.bentuk[nama_b]:
            cocok_i = re.match(
                r"([A-Za-z_]\w*)\s+berjenis\s+(.+)$", bersih_b)
            if not cocok_i:
                _tolak(nomor_b, bersih_b,
                       " Isi bentuk ditulis: nama berjenis jenis.")
            token_i = _tokenkan(cocok_i.group(2), nomor_b)
            jenis_i, letak_i = _urai_jenis(
                token_i, 0, nomor_b, bersih_b, nama_bentuk)
            if letak_i != len(token_i):
                _tolak(nomor_b, bersih_b)
            _periksa_nama_cadangan(
                cocok_i.group(1), nomor_b, "medan bentuk")
            isi.append((cocok_i.group(1), jenis_i))
        program.bentuk[nama_b] = isi
    for nomor, bersih in baris:
        cocok = re.match(r"fungsi\s+([A-Za-z_]\w*)\s*(.*)$", bersih)
        if cocok:
            sisa = cocok.group(2)
            _periksa_nama_cadangan(
                cocok.group(1), nomor, "nama fungsi")
            jumlah_masukan[cocok.group(1)] = _hitung_masukan(
                sisa, nomor, bersih, nama_bentuk)

    def ungkapan(teks, nomor, baris_asli):
        return PenguraiUngkapan(
            _tokenkan(teks, nomor), nomor, baris_asli,
            jumlah_masukan).urai()

    i = 0
    di_layar = False
    daftar_kini = None   # unsur daftarbutir yang sedang diisi
    pilih_kini = None    # unsur pilihfg yang sedang diisi
    while i < len(baris):
        nomor, bersih = baris[i]
        # Kepala layar format baru tahap 67: subset bootstrap
        # untuk kepala penyusun umum5 sendiri. Format baru
        # penuh (banyak layar, daftar butir buka, isian ketika
        # berubah) disusun umum5/bk, bukan susun.py; baris di
        # luar subset ini ditolak terang di bawah.
        cocok = re.match(
            r"(paket|kode versi|sdk minimal|sdk target)"
            r" aplikasi(?:\s+(.*))?$", bersih)
        if cocok:
            # Kepala identitas gabungan: paket/kode versi/sdk
            # dari sumber sendiri, sejajar nama/versi.
            jenis_kepala = cocok.group(1)
            sisa_kepala = cocok.group(2) or ""
            if program.layar:
                _tolak(nomor, bersih,
                       " Kepala aplikasi harus sebelum layar "
                       "pertama.")
            if jenis_kepala == "paket":
                if program.paket_aplikasi is not None:
                    _tolak(nomor, bersih,
                           " Paket aplikasi dobel.")
                cocok_p = re.match(r'"([^"]*)"$', sisa_kepala)
                if not cocok_p:
                    _tolak(nomor, bersih,
                           " Paket aplikasi harus ditulis "
                           "dalam kutip, contoh id.pla.bahasa.")
                _periksa_paket_kepala(nomor, bersih,
                                      cocok_p.group(1))
                program.paket_aplikasi = cocok_p.group(1)
            elif jenis_kepala == "kode versi":
                if program.kode_versi_aplikasi is not None:
                    _tolak(nomor, bersih,
                           " Kode versi aplikasi dobel.")
                program.kode_versi_aplikasi = _angka_kepala(
                    nomor, bersih, sisa_kepala, 2100000000,
                    " Kode versi aplikasi harus angka 1 "
                    "sampai 2100000000.")
            elif jenis_kepala == "sdk minimal":
                if program.sdk_minimal_aplikasi is not None:
                    _tolak(nomor, bersih,
                           " Sdk minimal aplikasi dobel.")
                nilai_sdk = _angka_kepala(
                    nomor, bersih, sisa_kepala, 36,
                    " Sdk minimal aplikasi harus angka 21 "
                    "sampai 36.")
                if nilai_sdk < 21:
                    _tolak(nomor, bersih,
                           " Sdk minimal aplikasi harus angka "
                           "21 sampai 36.")
                program.sdk_minimal_aplikasi = nilai_sdk
                program.sdk_minimal_baris = nomor
                program.sdk_minimal_bersih = bersih
            else:
                if program.sdk_target_aplikasi is not None:
                    _tolak(nomor, bersih,
                           " Sdk target aplikasi dobel.")
                nilai_sdk = _angka_kepala(
                    nomor, bersih, sisa_kepala, 36,
                    " Sdk target aplikasi harus angka 21 "
                    "sampai 36.")
                if nilai_sdk < 21:
                    _tolak(nomor, bersih,
                           " Sdk target aplikasi harus angka "
                           "21 sampai 36.")
                program.sdk_target_aplikasi = nilai_sdk
                program.sdk_target_baris = nomor
                program.sdk_target_bersih = bersih
            i += 1
            continue
        cocok = re.match(
            r'(nama|versi) aplikasi\s+"([^"]*)"$', bersih)
        if cocok and not di_layar:
            if cocok.group(1) == "nama":
                if program.nama_aplikasi is not None:
                    _tolak(nomor, bersih,
                           " Nama aplikasi dobel.")
                if not cocok.group(2):
                    _tolak(nomor, bersih,
                           " Nama aplikasi kosong.")
                program.nama_aplikasi = cocok.group(2)
            else:
                if program.versi_aplikasi is not None:
                    _tolak(nomor, bersih,
                           " Versi aplikasi dobel.")
                if not cocok.group(2):
                    _tolak(nomor, bersih,
                           " Versi aplikasi kosong.")
                program.versi_aplikasi = cocok.group(2)
            i += 1
            continue
        cocok = re.match(
            r'layar\s+([A-Za-z_]\w*)(\s+utama)?$', bersih)
        if cocok:
            if any(l.get("nama") == cocok.group(1)
                   for l in program.layar):
                _tolak(nomor, bersih,
                       " Nama layar ini dobel.")
            if len(program.layar) >= 31:
                _tolak(nomor, bersih,
                       " Layar paling banyak 31 pada tahap ini.")
            program.layar.append(
                {"judul": None, "unsur": [],
                 "nama": cocok.group(1),
                 "utama": bool(cocok.group(2))})
            di_layar = True
            i += 1
            continue
        cocok = re.match(r'layar\s+"([^"]*)"$', bersih)
        if cocok:
            if any(l["judul"] == cocok.group(1)
                   for l in program.layar):
                _tolak(nomor, bersih,
                       " Judul layar ini dobel.")
            if len(program.layar) >= 31:
                _tolak(nomor, bersih,
                       " Layar paling banyak 31 pada tahap ini.")
            program.layar.append(
                {"judul": cocok.group(1), "unsur": []})
            if program.judul_layar is None:
                program.judul_layar = cocok.group(1)
            di_layar = True
            i += 1
            continue
        if bersih == "selesai layar":
            if daftar_kini is not None:
                _tolak(nomor, bersih,
                       " Daftar belum ditutup selesai daftar.")
            if pilih_kini is not None:
                _tolak(nomor, bersih,
                       " Pilih satu belum ditutup selesai "
                       "pilih.")
            di_layar = False
            i += 1
            continue
        # Blok banyak baris kata layar F/G: daftar butir dan
        # pilih satu kelompok. Butir/pilihan bukan unsur
        # sendiri; mereka isi unsur daftarbutir/pilihfg.
        if di_layar and daftar_kini is not None:
            if bersih == "selesai daftar":
                if not daftar_kini["butir"]:
                    _tolak(nomor, bersih,
                           " Daftar tidak boleh kosong.")
                program.unsur.append(daftar_kini)
                program.layar[-1]["unsur"].append(daftar_kini)
                daftar_kini = None
                i += 1
                continue
            cocok_b = re.match(r'butir\s+"([^"]*)"(.*)$', bersih)
            if not cocok_b:
                _tolak(nomor, bersih,
                       " Di dalam daftar hanya butir dan "
                       "selesai daftar.")
            judul_b = cocok_b.group(1)
            _periksa_label_klik(nomor, bersih, judul_b)
            sisa_b = cocok_b.group(2)
            butir = {"teks": judul_b, "keterangan": None,
                     "buka": None, "keadaan": None,
                     "ikon": None, "label_klik": None,
                     "aksi": [], "nomor": nomor}
            while sisa_b.strip():
                sisa_b = sisa_b.lstrip()
                cocok_s = re.match(
                    r'keterangan\s+"([^"]*)"(.*)$', sisa_b)
                if cocok_s and butir["keterangan"] is None:
                    _periksa_label_klik(
                        nomor, bersih, cocok_s.group(1))
                    butir["keterangan"] = cocok_s.group(1)
                    sisa_b = cocok_s.group(2)
                    continue
                cocok_s = re.match(
                    r'keadaan\s+"([^"]*)"(.*)$', sisa_b)
                if cocok_s and butir["keadaan"] is None:
                    if not cocok_s.group(1).strip():
                        _tolak(nomor, bersih,
                               " Keadaan butir kosong.")
                    butir["keadaan"] = cocok_s.group(1)
                    sisa_b = cocok_s.group(2)
                    continue
                cocok_s = re.match(
                    r'ikon\s+([A-Za-z][\w-]*)(.*)$', sisa_b)
                if cocok_s and butir["ikon"] is None:
                    if cocok_s.group(1) not in GAMBAR_SAH:
                        _tolak(nomor, bersih,
                               " Ikon butir %r tidak dikenal; "
                               "ikon yang ada: %s."
                               % (cocok_s.group(1),
                                  ", ".join(GAMBAR_SAH)))
                    butir["ikon"] = cocok_s.group(1)
                    sisa_b = cocok_s.group(2)
                    continue
                cocok_s = re.match(
                    r'label klik\s+"([^"]*)"(.*)$', sisa_b)
                if cocok_s and butir["label_klik"] is None:
                    _periksa_label_klik(
                        nomor, bersih, cocok_s.group(1))
                    butir["label_klik"] = cocok_s.group(1)
                    sisa_b = cocok_s.group(2)
                    continue
                cocok_s = re.match(
                    r'aksi\s+"([^"]*)"\s+ketika aksi\s+'
                    r'([A-Za-z_]\w*)(.*)$', sisa_b)
                if cocok_s:
                    if len(butir["aksi"]) >= 3:
                        _tolak(nomor, bersih,
                               " Aksi khusus butir paling "
                               "banyak tiga.")
                    _periksa_label_klik(
                        nomor, bersih, cocok_s.group(1))
                    if cocok_s.group(1).lower() in (
                            judul_b.lower(),) or any(
                            a[0].lower()
                            == cocok_s.group(1).lower()
                            for a in butir["aksi"]):
                        _tolak(nomor, bersih,
                               " Label aksi butir dobel.")
                    butir["aksi"].append(
                        (cocok_s.group(1), cocok_s.group(2)))
                    sisa_b = cocok_s.group(3)
                    continue
                cocok_s = re.match(
                    r'buka\s+([A-Za-z_]\w*)$', sisa_b)
                if cocok_s and butir["buka"] is None:
                    butir["buka"] = cocok_s.group(1)
                    sisa_b = ""
                    continue
                _tolak(nomor, bersih,
                       " Segmen butir tidak dikenal atau "
                       "dobel; yang ada keterangan, ikon, "
                       "keadaan, label klik, aksi paling "
                       "banyak tiga, dan buka Layar "
                       "terakhir.")
            daftar_kini["butir"].append(butir)
            i += 1
            continue
        if di_layar and pilih_kini is not None:
            if bersih == "selesai pilih":
                if len(pilih_kini["pilihan_fg"]) < 2:
                    _tolak(nomor, bersih,
                           " Pilih satu butuh paling sedikit "
                           "dua pilihan.")
                if sum(1 for pl in pilih_kini["pilihan_fg"]
                       if pl["terpilih"]) > 1:
                    _tolak(nomor, bersih,
                           " Pilihan terpilih paling banyak "
                           "satu.")
                program.unsur.append(pilih_kini)
                program.layar[-1]["unsur"].append(pilih_kini)
                pilih_kini = None
                i += 1
                continue
            cocok_p = re.match(
                r'pilihan\s+"([^"]*)"\s+'
                r'(terpilih|tidak terpilih)'
                r'(?:\s+ketika berubah\s+([A-Za-z_]\w*))?$',
                bersih)
            if not cocok_p:
                _tolak(nomor, bersih,
                       " Di dalam pilih satu hanya pilihan "
                       "dan selesai pilih.")
            _periksa_label_klik(nomor, bersih, cocok_p.group(1))
            pilih_kini["pilihan_fg"].append({
                "teks": cocok_p.group(1),
                "terpilih": cocok_p.group(2) == "terpilih",
                "berubah": cocok_p.group(3), "nomor": nomor})
            i += 1
            continue
        if di_layar:
            cocok_d = re.match(
                r'daftar ketika dipilih\s+([A-Za-z_]\w*)$',
                bersih)
            if cocok_d:
                daftar_kini = _unsur_fg(
                    "daftarbutir", None, nomor,
                    ketuk=cocok_d.group(1), butir=[])
                daftar_kini["layar"] = len(program.layar) - 1
                i += 1
                continue
            cocok_p = re.match(
                r'pilih satu\s+"([^"]*)"$', bersih)
            if cocok_p:
                if not cocok_p.group(1).strip():
                    _tolak(nomor, bersih,
                           " Label kelompok pilih kosong.")
                pilih_kini = _unsur_fg(
                    "pilihfg", cocok_p.group(1), nomor,
                    pilihan_fg=[])
                pilih_kini["layar"] = len(program.layar) - 1
                i += 1
                continue
            if bersih == "animasi hormati pengaturan":
                # Hormati pengaturan animasi HP: kemajuan
                # dan memuat layar ini membaca skala sistem.
                program.layar[-1]["animasi_hormati"] = True
                i += 1
                continue
        if re.match(r"bentuk\s+[A-Za-z_]\w*$", bersih):
            while i < len(baris) and baris[i][1] != "selesai bentuk":
                i += 1
            i += 1
            continue
        if di_layar and "nama" in program.layar[-1]:
            layar_kini = program.layar[-1]
            cocok_j = re.match(r'judul\s+"([^"]*)"$', bersih)
            if cocok_j:
                if layar_kini["judul"] is not None:
                    _tolak(nomor, bersih,
                           " Judul layar ini dobel.")
                layar_kini["judul"] = cocok_j.group(1)
                if layar_kini["utama"] or \
                        program.judul_layar is None:
                    program.judul_layar = cocok_j.group(1)
                i += 1
                continue
            if re.match(
                    r'animasi\s+(hormati pengaturan|mati)$',
                    bersih):
                i += 1
                continue
            cocok_s = re.match(r'status\s+"([^"]*)"$', bersih)
            if cocok_s:
                # Bootstrap: awalan status tampil sebagai
                # tulisan tetap; angka ketukan sesudahnya
                # hanya di hasil umum5/bk. Bila ada izin
                # berbahaya status jadi medan statusTeks
                # tempat alasan dan penolakan ditampilkan.
                unsur = {"jenis": "status"
                         if program.ada_izin_berbahaya
                         else "tulisan",
                         "teks": cocok_s.group(1),
                         "nama": None, "ketuk": None,
                         "keterangan": None, "nomor": nomor}
                unsur["layar"] = len(program.layar) - 1
                program.unsur.append(unsur)
                layar_kini["unsur"].append(unsur)
                i += 1
                continue
            unsur = _urai_unsur(nomor, bersih)
            unsur["layar"] = len(program.layar) - 1
            program.unsur.append(unsur)
            layar_kini["unsur"].append(unsur)
            i += 1
            continue
        if di_layar:
            unsur = _urai_unsur(nomor, bersih)
            unsur["layar"] = len(program.layar) - 1
            program.unsur.append(unsur)
            program.layar[-1]["unsur"].append(unsur)
            i += 1
            continue
        cocok = re.match(r"(buat|tetap)\s+(.+)$", bersih)
        if cocok:
            program.nilai.append(_urai_nilai(
                cocok.group(1) == "tetap", cocok.group(2),
                nomor, bersih, ungkapan, nama_bentuk))
            i += 1
            continue
        cocok = re.match(r"fungsi\s+([A-Za-z_]\w*)\s*(.*)$", bersih)
        if cocok:
            nama, sisa = cocok.group(1), cocok.group(2)
            if nama in program.fungsi or nama in FUNGSI_BAWAAN:
                _tolak(nomor, bersih, " Nama fungsi ini dobel.")
            masukan, hasil = _urai_kepala_fungsi(
                sisa, nomor, bersih, nama_bentuk)
            badan, i = _urai_badan(baris, i + 1, "fungsi", ungkapan,
                                   nama_bentuk)
            program.fungsi[nama] = {
                "masukan": masukan, "hasil": hasil,
                "badan": badan, "nomor": nomor}
            program.urutan_fungsi.append(nama)
            continue
        _tolak(nomor, bersih)
    for layar in program.layar:
        if "nama" in layar and layar["judul"] is None:
            raise ValueError(
                "Layar %r belum punya judul." % layar["nama"])
    if program.judul_layar is None:
        raise ValueError("Program belum punya layar.")
    if (program.sdk_minimal_aplikasi is None) != \
            (program.sdk_target_aplikasi is None):
        if program.sdk_minimal_aplikasi is not None:
            _tolak(program.sdk_minimal_baris,
                   program.sdk_minimal_bersih,
                   " Sdk minimal dan sdk target aplikasi"
                   " harus ditulis berpasangan.")
        _tolak(program.sdk_target_baris,
               program.sdk_target_bersih,
               " Sdk minimal dan sdk target aplikasi"
               " harus ditulis berpasangan.")
    if program.sdk_minimal_aplikasi is not None and \
            program.sdk_minimal_aplikasi > \
            program.sdk_target_aplikasi:
        _tolak(program.sdk_target_baris,
               program.sdk_target_bersih,
               " Sdk minimal aplikasi tidak boleh lebih"
               " dari sdk target aplikasi.")
    _hitung_fitur(program)
    return program


def _hitung_masukan(sisa, nomor, baris, bentuk=()):
    token = _tokenkan(sisa, nomor)
    jumlah = 0
    letak = 0
    while letak < len(token):
        if token[letak] == ("nama", "menghasilkan"):
            break
        if token[letak][0] != "nama":
            _tolak(nomor, baris)
        _periksa_nama_cadangan(
            token[letak][1], nomor, "masukan fungsi")
        jumlah += 1
        letak += 1
        if letak < len(token) and token[letak] == ("nama", "berjenis"):
            _, letak = _urai_jenis(token, letak + 1, nomor, baris,
                                   bentuk)
    return jumlah


def _urai_kepala_fungsi(sisa, nomor, baris, bentuk=()):
    token = _tokenkan(sisa, nomor)
    masukan = []
    hasil = None
    letak = 0
    while letak < len(token):
        if token[letak] == ("nama", "menghasilkan"):
            hasil, letak = _urai_jenis(token, letak + 1, nomor, baris,
                                       bentuk)
            break
        if token[letak][0] != "nama":
            _tolak(nomor, baris)
        nama = token[letak][1]
        _periksa_nama_cadangan(nama, nomor, "masukan fungsi")
        letak += 1
        jenis = None
        if letak < len(token) and token[letak] == ("nama", "berjenis"):
            jenis, letak = _urai_jenis(token, letak + 1, nomor, baris,
                                       bentuk)
        masukan.append((nama, jenis))
    if letak != len(token):
        _tolak(nomor, baris)
    return masukan, hasil


def _urai_nilai(tetap, sisa, nomor, baris, ungkapan, bentuk=()):
    cocok = re.match(r"([A-Za-z_]\w*)\s+(.*)$", sisa)
    if not cocok:
        _tolak(nomor, baris)
    nama, ekor = cocok.group(1), cocok.group(2)
    _periksa_nama_cadangan(nama, nomor, "nama nilai")
    jenis = None
    if ekor.startswith("berjenis "):
        token = _tokenkan(ekor, nomor)
        jenis, letak = _urai_jenis(token, 1, nomor, baris, bentuk)
        # Bangun ulang sisa teks sesudah jenis dari token.
        kata = []
        for jenis_token, nilai in token[letak:]:
            kata.append('"%s"' % nilai if jenis_token == "teks"
                        else nilai)
        ekor = " ".join(kata)
    cocok = re.match(r"sama dengan\s+(.+)$", ekor)
    if not cocok:
        _tolak(nomor, baris)
    return {"nama": nama, "jenis": jenis, "tetap": tetap,
            "ungkapan": ungkapan(cocok.group(1), nomor, baris),
            "nomor": nomor, "baris": baris}


KATA_PERAN_LABEL = ("tombol", "button", "checkbox",
                    "radiobutton", "switch", "slider",
                    "toggle", "combobox", "spinbutton")


def _periksa_label_klik(nomor, bersih, label):
    # Jalur G1: label yang bisa diklik tidak boleh memuat
    # kata peran utuh, supaya pembaca layar tidak membaca
    # peran dua kali. Kata turunan seperti ketombolan lolos.
    if not label.strip():
        _tolak(nomor, bersih, " Label tidak boleh kosong.")
    kata = re.findall(r"[A-Za-z]+", label.lower())
    if any(k in KATA_PERAN_LABEL for k in kata) or \
            "check box" in label.lower() or \
            "radio button" in label.lower():
        _tolak(nomor, bersih,
               " Label %r memuat kata peran; peran sudah "
               "dibacakan pembaca layar, tulis perbuatannya "
               "saja." % label)


def _unsur_fg(jenis, teks, nomor, **tambahan):
    unsur = {"jenis": jenis, "teks": teks, "nama": None,
             "ketuk": None, "keterangan": None, "nomor": nomor,
             "fg": True}
    unsur.update(tambahan)
    return unsur


def _urai_unsur(nomor, bersih):
    # Akhiran animasi aturan 0.8 boleh menempel pada unsur apa
    # pun; nama animasi lain ditolak terang sebelum disusun.
    animasi = None
    cocok_animasi = re.search(r"\s+animasi\s+([A-Za-z_]\w*)$",
                              bersih)
    if cocok_animasi:
        nama_animasi = cocok_animasi.group(1)
        if nama_animasi not in ANIMASI_SAH:
            _tolak(nomor, bersih,
                   " Animasi yang ada: memudar, geser, membesar.")
        animasi = nama_animasi
        bersih = bersih[:cocok_animasi.start()].rstrip()
    unsur = _urai_unsur_dasar(nomor, bersih)
    unsur["animasi"] = animasi
    return unsur


def _urai_unsur_dasar(nomor, bersih):
    cocok = re.match(
        r'geser\s+"([^"]*)"\s+nilai\s+([A-Za-z_]\w*)\s+'
        r'minimal\s+(-?\d+)\s+maksimal\s+(-?\d+)\s+'
        r'ketika berubah\s+([A-Za-z_]\w*)$', bersih)
    if cocok:
        _periksa_label_klik(nomor, bersih, cocok.group(1))
        return {"jenis": "geser", "teks": cocok.group(1),
                "nama": cocok.group(2), "ketuk": None,
                "keterangan": None, "nomor": nomor,
                "minimal": int(cocok.group(3)),
                "maksimal": int(cocok.group(4)),
                "berubah": cocok.group(5)}
    if bersih.startswith("geser "):
        _tolak(nomor, bersih,
               ' Geser ditulis: geser "Label" nilai namaGlobal '
               "minimal -12 maksimal 12 ketika berubah "
               "namaFungsi.")
    cocok = re.match(
        r'gambar\s+([A-Za-z_]\w*)\s+(?:"([^"]*)"|(hiasan))$',
        bersih)
    if cocok:
        nama_gambar = cocok.group(1)
        if nama_gambar not in GAMBAR_SAH:
            usulan = difflib.get_close_matches(
                nama_gambar, GAMBAR_SAH, n=1)
            _tolak(nomor, bersih,
                   " Gambar yang ada: %s.%s" % (
                       ", ".join(GAMBAR_SAH),
                       " Maksudnya %r?" % usulan[0]
                       if usulan else ""))
        keterangan = cocok.group(2)
        if keterangan is not None and not keterangan.strip():
            _tolak(nomor, bersih,
                   " Keterangan gambar tidak boleh kosong; "
                   "tulis maknanya atau kata hiasan.")
        return {"jenis": "gambar", "teks": keterangan,
                "nama": None, "ketuk": None,
                "keterangan": keterangan, "nomor": nomor,
                "gambar": nama_gambar,
                "hiasan": cocok.group(3) is not None}
    if bersih.startswith("gambar"):
        _tolak(nomor, bersih,
               " Gambar ditulis: gambar nama \"Keterangan\" "
               "atau gambar nama hiasan.")
    # Kata layar PlaDesign jalur F + dialog/suara/isian
    # dua arah jalur G. Label tepat sekali diperiksa di
    # Penyusun.siapkan; di sini bentuknya saja.
    cocok = re.match(r'bagian\s+"([^"]*)"$', bersih)
    if cocok:
        if not cocok.group(1).strip():
            _tolak(nomor, bersih, " Label bagian kosong.")
        return _unsur_fg("bagian", cocok.group(1), nomor)
    if bersih == "garis":
        return _unsur_fg("garis", None, nomor)
    cocok = re.match(
        r'info\s+"([^"]*)"\s+nilai\s+"([^"]*)"$', bersih)
    if cocok:
        if not cocok.group(1).strip():
            _tolak(nomor, bersih, " Label info kosong.")
        return _unsur_fg("info", cocok.group(1), nomor,
                         nilai=cocok.group(2))
    cocok = re.match(
        r'keadaan\s+"([^"]*)"\s+(benar|salah)\s+'
        r'"([^"]*)"\s+(benar|salah)\s+"([^"]*)"$', bersih)
    if cocok:
        if cocok.group(2) == cocok.group(4):
            _tolak(nomor, bersih,
                   " Keadaan ditulis benar dan salah, "
                   "masing-masing sekali.")
        nilai = {cocok.group(2): cocok.group(3),
                 cocok.group(4): cocok.group(5)}
        return _unsur_fg(
            "keadaan", cocok.group(1), nomor,
            nilai_benar=nilai["benar"],
            nilai_salah=nilai["salah"],
            nilai_awal=cocok.group(3),
            # Ikon menyatu G1: keadaan awal benar ikon
            # selesai, salah ikon tutup.
            ikon=("selesai" if cocok.group(2) == "benar"
                  else "tutup"))
    cocok = re.match(
        r'banner\s+(hijau|kuning|merah)\s+"([^"]*)"\s+'
        r'pesan\s+"([^"]*)"(\s+umumkan)?$', bersih)
    if cocok:
        return _unsur_fg(
            "banner", cocok.group(2), nomor,
            warna=cocok.group(1), pesan=cocok.group(3),
            umumkan=bool(cocok.group(4)),
            # Ikon menyatu G1: hijau selesai, kuning dan
            # merah peringatan.
            ikon=("selesai" if cocok.group(1) == "hijau"
                  else "peringatan"))
    if bersih.startswith("banner "):
        _tolak(nomor, bersih,
               " Banner ditulis: banner hijau|kuning|merah "
               '\"judul\" pesan \"pesan\" [umumkan].')
    cocok = re.match(
        r'kemajuan\s+"([^"]*)"\s+'
        r'(?:persen\s+(\d+)|tidak terukur)$', bersih)
    if cocok:
        if not cocok.group(1).strip():
            _tolak(nomor, bersih, " Label kemajuan kosong.")
        persen = (int(cocok.group(2))
                  if cocok.group(2) is not None else None)
        if persen is not None and not 0 <= persen <= 100:
            _tolak(nomor, bersih,
                   " Persen kemajuan harus 0 sampai 100.")
        return _unsur_fg("kemajuan", cocok.group(1), nomor,
                         persen=persen)
    cocok = re.match(r'memuat\s+"([^"]*)"$', bersih)
    if cocok:
        if not cocok.group(1).strip():
            _tolak(nomor, bersih, " Label memuat kosong.")
        return _unsur_fg("memuat", cocok.group(1), nomor)
    cocok = re.match(r'ikon\s+"([^"]*)"$', bersih)
    if cocok:
        nama_ikon = cocok.group(1)
        if nama_ikon not in GAMBAR_SAH:
            _tolak(nomor, bersih,
                   " Ikon yang ada: %s."
                   % ", ".join(GAMBAR_SAH))
        return {"jenis": "gambar", "teks": None, "nama": None,
                "ketuk": None, "keterangan": None,
                "nomor": nomor, "gambar": nama_ikon,
                "hiasan": True, "fg": True}
    cocok = re.match(
        r'bilah atas\s+"([^"]*)"'
        r'(?:\s+ikon\s+([A-Za-z][\w-]*))?\s+'
        r'(?:tutup layar|ketika ditekan\s+([A-Za-z_]\w*))$',
        bersih)
    if cocok:
        _periksa_label_klik(nomor, bersih, cocok.group(1))
        if cocok.group(2) and cocok.group(2) not in GAMBAR_SAH:
            _tolak(nomor, bersih,
                   " Ikon bilah atas %r tidak dikenal; ikon "
                   "yang ada: %s."
                   % (cocok.group(2), ", ".join(GAMBAR_SAH)))
        return _unsur_fg(
            "bilah", cocok.group(1), nomor,
            ikon=cocok.group(2), ketuk=cocok.group(3),
            tutup=cocok.group(3) is None)
    cocok = re.match(
        r'centang\s+"([^"]*)"\s+'
        r'(tercentang|tidak tercentang)'
        r'(?:\s+ketika berubah\s+([A-Za-z_]\w*))?$', bersih)
    if cocok:
        _periksa_label_klik(nomor, bersih, cocok.group(1))
        return _unsur_fg(
            "centangfg", cocok.group(1), nomor,
            awal=1 if cocok.group(2) == "tercentang" else 0,
            berubah=cocok.group(3))
    cocok = re.match(
        r'kosong\s+"([^"]*)"'
        r'(?:\s+tombol\s+"([^"]*)"\s+'
        r'(?:ketika ditekan\s+([A-Za-z_]\w*)|tutup layar))?$',
        bersih)
    if cocok:
        if cocok.group(2):
            _periksa_label_klik(nomor, bersih, cocok.group(2))
        return _unsur_fg(
            "kosong", cocok.group(1), nomor,
            label_tombol=cocok.group(2),
            ketuk=cocok.group(3),
            tutup=bool(cocok.group(2)) and not cocok.group(3))
    cocok = re.match(
        r'isian\s+"([^"]*)"\s+jenis teks\s+'
        r'petunjuk\s+"([^"]*)"\s+nilai\s+([A-Za-z_]\w*)\s+'
        r'ketika berubah\s+([A-Za-z_]\w*)$', bersih)
    if cocok:
        _periksa_label_klik(nomor, bersih, cocok.group(1))
        return _unsur_fg(
            "isianfg", cocok.group(1), nomor,
            petunjuk=cocok.group(2), nilai_global=cocok.group(3),
            berubah=cocok.group(4))
    # Tombol gabungan-akhir: gaya utama/kedua boleh ada
    # boleh tidak (tombol biasa dialog/suara campuran),
    # segmen ikon sesudah label; ikon tombol dialog atau
    # suara ditolak terang sama badan gabungan-akhir.
    cocok = re.match(
        r'tombol\s+(?:(utama|kedua)\s+)?"([^"]*)"'
        r'(?:\s+ikon\s+([A-Za-z][\w-]*))?\s+tanya\s+'
        r'"([^"]*)"\s+pesan\s+"([^"]*)"\s+ya\s+'
        r'"([^"]*)"\s+ketika ditekan\s+([A-Za-z_]\w*)\s+'
        r'tidak\s+"([^"]*)"'
        r'(?:\s+ketika ditekan\s+([A-Za-z_]\w*))?$', bersih)
    if cocok:
        if cocok.group(3):
            _tolak(nomor, bersih,
                   " ikon tombol dialog atau suara belum "
                   "didukung")
        label = cocok.group(2)
        _periksa_label_klik(nomor, bersih, label)
        judul_d, pesan_d = cocok.group(4), cocok.group(5)
        ya_d, tidak_d = cocok.group(6), cocok.group(8)
        for nama_d, nilai_d in (("judul dialog", judul_d),
                                ("label ya", ya_d),
                                ("label tidak", tidak_d)):
            if not nilai_d.strip():
                _tolak(nomor, bersih,
                       " %s dialog tidak boleh kosong." % nama_d)
        # Label ya/tidak ikut cek kata peran gabungan-akhir.
        _periksa_label_klik(nomor, bersih, ya_d)
        _periksa_label_klik(nomor, bersih, tidak_d)
        if len({label.lower(), judul_d.lower(), ya_d.lower(),
                tidak_d.lower()}) != 4:
            _tolak(nomor, bersih,
                   " Label tombol, judul dialog, ya, dan tidak "
                   "tidak boleh dobel; setiap label tepat "
                   "sekali.")
        return _unsur_fg(
            "tombol", label, nomor, gaya=cocok.group(1),
            ketuk=cocok.group(7),
            dialog={"judul": judul_d, "pesan": pesan_d,
                    "ya": ya_d, "tidak": tidak_d,
                    "fungsi_ya": cocok.group(7),
                    "fungsi_tidak": cocok.group(9)})
    cocok = re.match(
        r'tombol\s+(?:(utama|kedua)\s+)?"([^"]*)"'
        r'(?:\s+ikon\s+([A-Za-z][\w-]*))?\s+suara\s+'
        r'(berhenti|([A-Za-z_]\w*))'
        r'(?:\s+kecepatan\s+([A-Za-z_]\w*))?'
        r'(?:\s+ketika ditekan\s+([A-Za-z_]\w*))?$', bersih)
    if cocok:
        if cocok.group(3):
            _tolak(nomor, bersih,
                   " ikon tombol dialog atau suara belum "
                   "didukung")
        _periksa_label_klik(nomor, bersih, cocok.group(2))
        berhenti = cocok.group(4) == "berhenti"
        if berhenti and cocok.group(6):
            _tolak(nomor, bersih,
                   " Suara berhenti tidak memakai kecepatan.")
        return _unsur_fg(
            "tombol", cocok.group(2), nomor,
            gaya=cocok.group(1), ketuk=cocok.group(7),
            suara_berhenti=berhenti,
            suara_global=None if berhenti else cocok.group(5),
            suara_kecepatan=cocok.group(6))
    cocok = re.match(
        r'tombol\s+(?:(utama|kedua)\s+)?"([^"]*)"'
        r'(?:\s+ikon\s+([A-Za-z][\w-]*))?'
        r'(?:\s+nilai\s+([A-Za-z_]\w*))?\s+'
        r'(?:ketika ditekan\s+([A-Za-z_]\w*)|tutup layar)$',
        bersih)
    if cocok and (cocok.group(1) or cocok.group(3)
                  or cocok.group(4)):
        _periksa_label_klik(nomor, bersih, cocok.group(2))
        if cocok.group(3) and cocok.group(3) not in GAMBAR_SAH:
            _tolak(nomor, bersih,
                   " Ikon tombol %r tidak dikenal; ikon yang "
                   "ada: %s."
                   % (cocok.group(3), ", ".join(GAMBAR_SAH)))
        if cocok.group(4) and cocok.group(5) is None:
            _tolak(nomor, bersih,
                   " Tombol nilai terikat hanya untuk ketika "
                   "ditekan, bukan tutup layar.")
        return _unsur_fg(
            "tombol", cocok.group(2), nomor,
            gaya=cocok.group(1), ikon=cocok.group(3),
            nama=cocok.group(4),
            ketuk=cocok.group(5),
            tutup=cocok.group(5) is None)
    if bersih.startswith(("butir ", "pilihan ")):
        _tolak(nomor, bersih,
               " Butir hanya di dalam daftar ketika dipilih "
               "dan pilihan hanya di dalam pilih satu.")
    cocok = re.match(
        r'(judul|tulisan)\s+(?:"([^"]*)"|([A-Za-z_]\w*))$', bersih)
    if cocok:
        return {"jenis": cocok.group(1), "teks": cocok.group(2),
                "nama": cocok.group(3), "ketuk": None,
                "keterangan": None, "nomor": nomor}
    cocok = re.match(
        r'tombol\s+"([^"]*)"\s+ketika ditekan\s+'
        r'([A-Za-z_]\w*)$', bersih)
    if cocok:
        return {"jenis": "tombol", "teks": cocok.group(1),
                "nama": None, "ketuk": cocok.group(2),
                "keterangan": None, "nomor": nomor}
    cocok = re.match(r'tombol\s+"([^"]*)"\s+tutup layar$',
                     bersih)
    if cocok:
        # Tombol tutup format baru: finish tanpa gerbang izin,
        # sama ly2EmitBlokTombol gabungan3.
        return {"jenis": "tombol", "teks": cocok.group(1),
                "nama": None, "ketuk": None, "tutup": True,
                "keterangan": None, "nomor": nomor}
    cocok = re.match(
        r'tombol\s+"([^"]*)"(?:\s+ketuk\s+([A-Za-z_]\w*))?$', bersih)
    if cocok:
        return {"jenis": "tombol", "teks": cocok.group(1),
                "nama": None, "ketuk": cocok.group(2),
                "keterangan": None, "nomor": nomor}
    cocok = re.match(
        r'baris menu\s+"([^"]*)"\s+"([^"]*)"\s+ketuk\s+'
        r"([A-Za-z_]\w*)$", bersih)
    if cocok:
        return {"jenis": "baris", "teks": cocok.group(1),
                "nama": None, "ketuk": cocok.group(3),
                "keterangan": cocok.group(2), "nomor": nomor}
    cocok = re.match(r'isian\s+([A-Za-z_]\w*)\s+"([^"]*)"$', bersih)
    if cocok:
        return {"jenis": "isian", "teks": cocok.group(2),
                "nama": cocok.group(1), "ketuk": None,
                "keterangan": None, "nomor": nomor}
    cocok = re.match(
        r'centang\s+([A-Za-z_]\w*)\s+"([^"]*)"'
        r"(?:\s+(benar|salah))?$", bersih)
    if cocok:
        return {"jenis": "centang", "teks": cocok.group(2),
                "nama": cocok.group(1), "ketuk": None,
                "keterangan": None, "nomor": nomor,
                "awal": 1 if cocok.group(3) == "benar" else 0}
    cocok = re.match(
        r'daftar menu dalam\s+([A-Za-z_]\w*)\s+ketuk\s+'
        r"([A-Za-z_]\w*)$", bersih)
    if cocok:
        return {"jenis": "daftarmenu", "teks": None,
                "nama": cocok.group(1), "ketuk": cocok.group(2),
                "keterangan": None, "nomor": nomor}
    cocok = re.match(
        r'pilih satu\s+([A-Za-z_]\w*)\s+((?:"[^"]*"\s*)+)$',
        bersih)
    if cocok:
        teks = re.findall(r'"([^"]*)"', cocok.group(2))
        if not 2 <= len(teks) - 1 <= 10:
            _tolak(nomor, bersih,
                   " Pilih satu butuh label dan 2 sampai 10 "
                   "pilihan.")
        if len(set(teks[1:])) != len(teks[1:]):
            _tolak(nomor, bersih,
                   " Pilihan yang sama tidak boleh dobel.")
        return {"jenis": "pilih", "teks": teks[0],
                "nama": cocok.group(1), "ketuk": None,
                "keterangan": None, "nomor": nomor,
                "pilihan": teks[1:]}
    _tolak(nomor, bersih)


def _urai_badan(baris, i, penutup, ungkapan, bentuk=()):
    """Urai pernyataan sampai 'selesai <penutup>'."""
    pernyataan = []
    while i < len(baris):
        nomor, bersih = baris[i]
        if bersih == "selesai " + penutup:
            return pernyataan, i + 1
        if bersih == "coba":
            isi_coba, i = _urai_badan_coba(baris, i + 1, ungkapan,
                                           bentuk)
            pernyataan.append(("coba", isi_coba[0], isi_coba[1],
                               isi_coba[2], nomor))
            continue
        if bersih.startswith("lempar "):
            pernyataan.append((
                "lempar",
                ungkapan(bersih[len("lempar "):], nomor, bersih),
                nomor))
            i += 1
            continue
        if bersih.startswith("jika "):
            syarat = ungkapan(bersih[5:], nomor, bersih)
            isi, i = _urai_badan_jika(baris, i + 1, ungkapan, bentuk)
            pernyataan.append(("jika", syarat, isi[0], isi[1], nomor))
            continue
        cocok = re.match(r"ulangi\s+(.+)\s+kali$", bersih)
        if cocok and not bersih.startswith("ulangi selama"):
            jumlah = ungkapan(cocok.group(1), nomor, bersih)
            isi, i = _urai_badan(baris, i + 1, "ulangi", ungkapan, bentuk)
            pernyataan.append(("ulangikali", jumlah, isi, nomor))
            continue
        if bersih.startswith("ulangi selama "):
            syarat = ungkapan(bersih[len("ulangi selama "):],
                              nomor, bersih)
            isi, i = _urai_badan(baris, i + 1, "ulangi", ungkapan, bentuk)
            pernyataan.append(("ulangiselama", syarat, isi, nomor))
            continue
        cocok = re.match(
            r"untuk setiap\s+([A-Za-z_]\w*)\s+dalam\s+(.+)$",
            bersih)
        if cocok:
            _periksa_nama_cadangan(
                cocok.group(1), nomor, "nilai untuk setiap")
            daftar = ungkapan(cocok.group(2), nomor, bersih)
            isi, i = _urai_badan(baris, i + 1, "ulangi", ungkapan, bentuk)
            pernyataan.append(
                ("untuksetiap", cocok.group(1), daftar, isi, nomor))
            continue
        cocok = re.match(r"(buat|tetap)\s+(.+)$", bersih)
        if cocok:
            nilai = _urai_nilai(cocok.group(1) == "tetap",
                                cocok.group(2), nomor, bersih,
                                ungkapan, bentuk)
            pernyataan.append(("buat", nilai, nomor))
            i += 1
            continue
        cocok = re.match(r"ubah\s+([A-Za-z_]\w*)\s+sama dengan\s+(.+)$",
                         bersih)
        if cocok:
            pernyataan.append((
                "ubah", cocok.group(1),
                ungkapan(cocok.group(2), nomor, bersih), nomor))
            i += 1
            continue
        if bersih == "kembali":
            pernyataan.append(("kembali", None, nomor))
            i += 1
            continue
        if bersih.startswith("kembali "):
            pernyataan.append((
                "kembali",
                ungkapan(bersih[len("kembali "):], nomor, bersih),
                nomor))
            i += 1
            continue
        cocok = re.match(r'buka layar\s+"([^"]*)"$', bersih)
        if cocok:
            pernyataan.append(("bukalayar", cocok.group(1), nomor))
            i += 1
            continue
        if bersih == "tutup layar":
            pernyataan.append(("tutuplayar", nomor))
            i += 1
            continue
        if bersih.startswith("ucapkan "):
            pernyataan.append((
                "ucapkan",
                ungkapan(bersih[len("ucapkan "):], nomor, bersih),
                nomor))
            i += 1
            continue
        # Pernyataan panggilan fungsi.
        hasil = ungkapan(bersih, nomor, bersih)
        if hasil[0] != "panggil":
            _tolak(nomor, bersih)
        pernyataan.append(("panggil", hasil, nomor))
        i += 1
    raise ValueError("Blok %s belum ditutup selesai %s."
                     % (penutup, penutup))


def _urai_badan_jika(baris, i, ungkapan, bentuk=()):
    isi = []
    while i < len(baris):
        nomor, bersih = baris[i]
        if bersih == "kalau tidak":
            lain, i = _urai_badan(baris, i + 1, "jika", ungkapan, bentuk)
            return (isi, lain), i
        if bersih == "selesai jika":
            return (isi, []), i + 1
        # Urai satu pernyataan dengan memakai _urai_badan pada
        # potongan yang diakhiri penutup buatan tidak aman untuk
        # blok bersarang; jadi tangani lewat penanda: kumpulkan
        # sampai penutup seimbang pada tingkat ini.
        potongan, i = _ambil_satu_pernyataan(baris, i)
        sub, _ = _urai_badan(potongan + [(0, "selesai penanda")],
                             0, "penanda", ungkapan, bentuk)
        isi.extend(sub)
    raise ValueError("Blok jika belum ditutup selesai jika.")


def _urai_badan_coba(baris, i, ungkapan, bentuk=()):
    isi = []
    while i < len(baris):
        nomor, bersih = baris[i]
        cocok = re.match(r"tangkap\s+([A-Za-z_]\w*)$", bersih)
        if cocok:
            _periksa_nama_cadangan(
                cocok.group(1), nomor, "nilai tangkap")
            lain, i = _urai_badan(baris, i + 1, "coba", ungkapan,
                                  bentuk)
            return (isi, cocok.group(1), lain), i
        potongan, i = _ambil_satu_pernyataan(baris, i)
        sub, _ = _urai_badan(potongan + [(0, "selesai penanda")],
                             0, "penanda", ungkapan, bentuk)
        isi.extend(sub)
    raise ValueError("Blok coba belum ditutup tangkap dan selesai coba.")


def _ambil_satu_pernyataan(baris, i):
    nomor, bersih = baris[i]
    if bersih.startswith("jika "):
        kedalaman = 0
        j = i
        while j < len(baris):
            teks = baris[j][1]
            if teks.startswith("jika "):
                kedalaman += 1
            elif teks == "selesai jika":
                kedalaman -= 1
                if kedalaman == 0:
                    return baris[i:j + 1], j + 1
            j += 1
        raise ValueError("Blok jika belum ditutup selesai jika.")
    if bersih == "coba":
        kedalaman = 0
        j = i
        while j < len(baris):
            teks = baris[j][1]
            if teks == "coba":
                kedalaman += 1
            elif teks == "selesai coba":
                kedalaman -= 1
                if kedalaman == 0:
                    return baris[i:j + 1], j + 1
            j += 1
        raise ValueError("Blok coba belum ditutup selesai coba.")
    if bersih.startswith("ulangi ") or \
            bersih.startswith("untuk setiap "):
        kedalaman = 0
        j = i
        while j < len(baris):
            teks = baris[j][1]
            if teks.startswith("ulangi ") or \
                    teks.startswith("untuk setiap "):
                kedalaman += 1
            elif teks == "selesai ulangi":
                kedalaman -= 1
                if kedalaman == 0:
                    return baris[i:j + 1], j + 1
            j += 1
        raise ValueError("Blok ulangi belum ditutup selesai ulangi.")
    return baris[i:i + 1], i + 1


def urai_layar(kode):
    """Bentuk lama tahap pertama: (judul, [(jenis, teks)])."""
    program = urai_program(kode)
    if program.nilai or program.fungsi or len(program.layar) > 1:
        raise ValueError("Program ini memakai nilai atau fungsi.")
    unsur = []
    for butir in program.unsur:
        if butir["nama"] is not None or butir["ketuk"]:
            raise ValueError("Unsur ini bukan unsur statis.")
        unsur.append((butir["jenis"], butir["teks"]))
    return program.judul_layar, unsur


# ----------------------------------------------------------------
# Perakit bytecode dengan label
# ----------------------------------------------------------------

class Perakit:
    def __init__(self):
        self.perintah = bytearray()
        self.label = {}
        self.perbaikan = []  # (letak, nama_label, jenis)
        self.nomor_label = 0
        self.coba = []  # (awal, label_akhir, label_penangkap)
        self.coba_terurai = []
        # outs_size code_item wajib >= kata argumen invoke
        # terbesar (termasuk this dan pasangan lebar);
        # verifier ART menolak cnt > outsSize saat kelas
        # diinisialisasi. Dilacak di titik emisi invoke.
        self.outs_maks = 0

    @property
    def letak(self):
        return len(self.perintah) // 2

    def label_baru(self):
        self.nomor_label += 1
        return "L%d" % self.nomor_label

    def tandai(self, nama):
        self.label[nama] = self.letak

    def mentah(self, data):
        self.perintah += data

    def kata(self, nilai):
        self.perintah += struct.pack("<H", nilai & 0xFFFF)

    def const_bilangan(self, register, nilai):
        if -8 <= nilai <= 7:
            self.perintah += struct.pack(
                "<BB", 0x12, ((nilai & 0xF) << 4) | register)
        elif -32768 <= nilai <= 32767:
            self.perintah += struct.pack("<BBh", 0x13, register, nilai)
        else:
            self.perintah += struct.pack("<BBi", 0x14, register, nilai)

    def const_desimal(self, register, nilai):
        # const 32 bit membawa pola bit float.
        pola = struct.unpack("<i", struct.pack("<f", nilai))[0]
        self.perintah += struct.pack("<BBi", 0x14, register, pola)

    def const_panjang(self, register, nilai):
        # const-wide/16: pasangan register, nilai 16 bit.
        self.perintah += struct.pack(
            "<BBh", 0x16, register, nilai)

    def ambil_medan_statis_objek(self, register, indeks_medan):
        # sget-object, format 21c.
        self.perintah += struct.pack(
            "<BBH", 0x62, register, indeks_medan)

    def ambil_medan_statis_bilangan(self, register, indeks_medan):
        # sget, format 21c (mis. Build.VERSION.SDK_INT).
        self.perintah += struct.pack(
            "<BBH", 0x60, register, indeks_medan)

    def panggil_rentang(self, opcode, indeks_metode, awal, banyak):
        # invoke-*/range, format 3rc: register berurutan,
        # untuk panggilan lebih dari lima register.
        self.outs_maks = max(self.outs_maks, banyak)
        self.perintah += struct.pack(
            "<BBHH", opcode, banyak, indeks_metode, awal)

    def const_teks(self, register, indeks_string):
        self.perintah += struct.pack(
            "<BBH", 0x1A, register, indeks_string)

    def pindah(self, tujuan, asal, objek=False):
        # objek False move kategori1, True move-object,
        # 2 move-wide. Menyalin referensi/wide dengan
        # move kategori1 ditolak verifier ART (eqfix2).
        opcode = 0x04 if objek == 2 else 0x07 if objek else 0x01
        self.perintah += struct.pack(
            "<BB", opcode, (asal << 4) | tujuan)

    def pindah16(self, tujuan, asal, objek=False):
        # move-object/from16 atau move/from16, format
        # 22x dua satuan, untuk
        # register masukan di atas 15.
        opcode = 0x08 if objek else 0x02
        self.perintah += struct.pack(
            "<BBH", opcode, tujuan, asal)

    def hasil_panggilan(self, register, objek=False,
                        lebar=False):
        # lebar: move-result-wide 0x0B untuk hasil panjang
        # (long/J, misalnya getValue Adler32/CRC32);
        # move-result 0x0A hanya kategori I, objek 0x0C.
        opcode = 0x0B if lebar else 0x0C if objek else 0x0A
        self.perintah += struct.pack(
            "<BB", opcode, register)

    def kembali(self, register=None, objek=False):
        if register is None:
            self.kata(0x000E)
        else:
            self.perintah += struct.pack(
                "<BB", 0x11 if objek else 0x0F, register)

    def panggil(self, opcode, indeks_metode, register):
        self.outs_maks = max(self.outs_maks, len(register))
        if len(register) > 5:
            raise ValueError("Terlalu banyak register untuk panggilan.")
        if any(r > 15 for r in register):
            raise ValueError(
                "Register panggilan melewati 15 pada tahap ini.")
        terisi = list(register) + [0] * (5 - len(register))
        kata_register = (terisi[0] | (terisi[1] << 4)
                         | (terisi[2] << 8) | (terisi[3] << 12))
        # Format 35c resmi A|G|op: jumlah register A di nibble
        # tinggi byte kedua, register kelima G di nibble rendah.
        self.perintah += struct.pack(
            "<BBHH", opcode, (len(register) << 4) | terisi[4],
            indeks_metode, kata_register)

    def cek_jenis(self, register, indeks_tipe):
        # check-cast, format 21c.
        self.mentah(struct.pack("<BBH", 0x1F, register, indeks_tipe))

    def buat_objek(self, register, indeks_tipe):
        self.perintah += struct.pack("<BBH", 0x22, register, indeks_tipe)

    def lempar(self, register):
        self.perintah += struct.pack("<BB", 0x27, register)

    def pindah_pengecualian(self, register):
        self.perintah += struct.pack("<BB", 0x0D, register)

    def contoh_dari(self, tujuan, asal, indeks_tipe):
        self.perintah += struct.pack(
            "<BBH", 0x20, (asal << 4) | tujuan, indeks_tipe)

    def panjang_larik(self, tujuan, asal):
        self.perintah += struct.pack(
            "<BB", 0x21, (asal << 4) | tujuan)

    def buat_larik(self, tujuan, ukuran, indeks_tipe):
        # new-array, format 22c.
        self.perintah += struct.pack(
            "<BBH", 0x23, (ukuran << 4) | tujuan, indeks_tipe)

    def ambil_larik_byte(self, tujuan, larik, indeks):
        # aget-byte, format 23x.
        self.perintah += struct.pack(
            "<BBBB", 0x48, tujuan, larik, indeks)

    def ambil_larik_objek(self, tujuan, larik, indeks):
        self.perintah += struct.pack(
            "<BBBB", 0x46, tujuan, larik, indeks)

    def simpan_larik_byte(self, asal, larik, indeks):
        # aput-byte, format 23x.
        self.perintah += struct.pack(
            "<BBBB", 0x4F, asal, larik, indeks)

    def panjang_ke_bilangan(self, tujuan, asal):
        # long-to-int, format 12x: ambil 32 bit bawah pola
        # panjang (hasil adler32/crc32 muat persis di situ).
        self.perintah += struct.pack(
            "<BB", 0x84, (asal << 4) | tujuan)

    def ambil_medan(self, tujuan, objek, indeks_medan, jenis):
        opcode = 0x55 if jenis == "benarsalah" else \
            0x54 if _objek(jenis) else 0x52
        self.perintah += struct.pack(
            "<BBH", opcode, (objek << 4) | tujuan, indeks_medan)

    def simpan_medan(self, asal, objek, indeks_medan, jenis):
        opcode = 0x5C if jenis == "benarsalah" else \
            0x5B if _objek(jenis) else 0x59
        self.perintah += struct.pack(
            "<BBH", opcode, (objek << 4) | asal, indeks_medan)

    def hitung(self, opcode, tujuan, kiri, kanan):
        self.perintah += struct.pack(
            "<BBBB", opcode, tujuan, kiri, kanan)

    def lompat(self, label):
        self.perbaikan.append((self.letak, label, "goto16"))
        self.perintah += struct.pack("<BBh", 0x29, 0, 0)

    def lompat_jika(self, opcode, kiri, kanan, label):
        # Format 22t: B|A|op, geseran 16 bit.
        self.perbaikan.append((self.letak, label, "22t"))
        self.perintah += struct.pack(
            "<BBh", opcode, (kanan << 4) | kiri, 0)

    def lompat_jika_nol(self, opcode, register, label):
        # Format 21t: AA|op, geseran 16 bit.
        self.perbaikan.append((self.letak, label, "21t"))
        self.perintah += struct.pack("<BBh", opcode, register, 0)

    def selesai(self):
        # try_item DEX wajib terurut dan TIDAK tumpang
        # tindih; verifikator ART menolak daerah luar yang
        # menelan daerah dalam (crash buka v0.8.6, try
        # ambilLangsung$jaringan 0..1166 menelan try
        # 594..597 dan seterusnya). Pecah semua daerah
        # menjadi segmen tak tumpang tindih mengelilingi
        # daerah dalam; tiap segmen memakai penangkap
        # daerah terkecil yang menutupinya, jadi handler
        # luar tetap menjaga sisa daerahnya termasuk kode
        # penangkap dalam. Seri ukuran sama: yang dicatat
        # terakhir menang, seperti coba dalam. Berlaku
        # semua metode, bukan hanya jaringan.
        daerah = [(awal, self.label[akhir],
                   self.label[penangkap])
                  for awal, akhir, penangkap in self.coba
                  if self.label[akhir] > awal]
        titik = sorted({t for awal, akhir, _ in daerah
                        for t in (awal, akhir)})
        segmen = []
        for awal, akhir in zip(titik, titik[1:]):
            penutup = [(akhir_d - awal_d, urutan, penangkap)
                       for urutan, (awal_d, akhir_d, penangkap)
                       in enumerate(daerah)
                       if awal_d <= awal and akhir <= akhir_d]
            if not penutup:
                continue
            penangkap = min(
                penutup,
                key=lambda x: (x[0], -x[1]))[2]
            if segmen and segmen[-1][0] + segmen[-1][1] == awal \
                    and segmen[-1][2] == penangkap:
                segmen[-1] = (segmen[-1][0],
                              akhir - segmen[-1][0],
                              penangkap)
            else:
                segmen.append((awal, akhir - awal, penangkap))
        self.coba_terurai = segmen
        for letak, label, jenis in self.perbaikan:
            geseran = self.label[label] - letak
            if not -32768 <= geseran <= 32767:
                raise ValueError("Lompatan terlalu jauh pada tahap ini.")
            struct.pack_into("<h", self.perintah, letak * 2 + 2, geseran)
        return bytes(self.perintah)



def _singkat_proto(kembali, masukan):
    # Shorty proto DEX: objek dan larik sama-sama L,
    # bukan huruf pertama deskriptor. Kurung siku larik
    # ditolak verifikator ART (Bad shorty character).
    # Dipakai pendaftaran string dan penulisan proto
    # supaya keduanya persis sama sebelum pengurutan.
    def huruf(jenis):
        return "L" if jenis[0] in "L[" else jenis[0]
    return huruf(kembali) + "".join(
        huruf(jenis) for jenis in masukan)


def _betulkan_outs_semua(daftar_kelas):
    """outs_size = maksimum kata argumen invoke per metode.

    Memindai perintah tiap metode (panjang opcode standar
    DEX, termasuk payload switch/fill-array-data) dan
    menaikkan jumlah_keluar yang kurang dari cnt invoke
    terbesar (format 35c/3rc). Tidak pernah menurunkan.
    """
    panjang = [1] * 256
    for opcode in (0x02, 0x05, 0x08, 0x13, 0x15, 0x16, 0x19,
                   0x1A, 0x1C, 0x1F, 0x20, 0x22, 0x23, 0x29):
        panjang[opcode] = 2
    for opcode in (0x03, 0x06, 0x09, 0x14, 0x17, 0x1B, 0x24,
                   0x25, 0x26, 0x2A, 0x2B, 0x2C):
        panjang[opcode] = 3
    for awal, akhir in ((0x2D, 0x3E), (0x44, 0x6E),
                        (0x6E, 0x79), (0x90, 0xB0),
                        (0xD0, 0xE3)):
        for opcode in range(awal, akhir):
            panjang[opcode] = 3 if awal == 0x6E else 2
    panjang[0x18] = 5
    for kelas in daftar_kelas:
        for metode in kelas.metode_langsung + kelas.metode_maya:
            kode = metode.kode
            if kode is None:
                continue
            perintah = kode.perintah
            kata = len(perintah) // 2
            pc = 0
            terbesar = kode.jumlah_keluar
            while pc < kata:
                unit = perintah[2 * pc] | (perintah[2 * pc + 1] << 8)
                opcode = unit & 0xFF
                if opcode == 0 and (unit >> 8) in (1, 2, 3):
                    jenis = unit >> 8
                    if jenis == 1:
                        ukuran = (perintah[2 * pc + 2]
                                  | (perintah[2 * pc + 3] << 8))
                        pc += 4 + ukuran * 2
                    elif jenis == 2:
                        ukuran = (perintah[2 * pc + 2]
                                  | (perintah[2 * pc + 3] << 8))
                        pc += 2 + ukuran * 4
                    else:
                        lebar = (perintah[2 * pc + 2]
                                 | (perintah[2 * pc + 3] << 8))
                        ukuran = int.from_bytes(
                            perintah[2 * pc + 4:2 * pc + 8],
                            "little")
                        pc += 4 + (ukuran * lebar + 1) // 2
                    continue
                if 0x6E <= opcode <= 0x72:
                    terbesar = max(terbesar, (unit >> 12) & 0xF)
                elif 0x74 <= opcode <= 0x78:
                    terbesar = max(terbesar, (unit >> 8) & 0xFF)
                pc += panjang[opcode]
            kode.jumlah_keluar = terbesar


class _PenulisDexStatis(dex.PenulisDex):
    """Penulis DEX cermin gabungan4 dengan medan statis.

    Selalu dipakai (bukan dex.PenulisDex bersama) sejak
    tambalan crash v0.8.6: pendaftaran shorty proto di
    penulis bersama menulis kurung siku larik dan daftar
    metode privat di daftar maya tidak disaring di sana.
    Medan statis kelas didaftarkan lewat medan_luar supaya
    tabel field_ids terurut sama, lalu ditulis di data
    kelas sebelum medan contoh.
    """

    def _daftarkan_proto(self, proto):
        kembali, masukan = proto
        self.tambah_tipe(kembali)
        for jenis in masukan:
            self.tambah_tipe(jenis)
        self.string.add(_singkat_proto(kembali, masukan))
        self.proto.add((kembali, tuple(masukan)))

    def tambah_kelas(self, kelas):
        # Jaring sah daftar metode DEX: metode maya tidak
        # boleh privat/statis/konstruktor dan metode
        # langsung wajib privat/statis/konstruktor;
        # verifikator ART menolak yang melanggar (privat
        # $jaringan di daftar virtual, crash v0.8.6).
        # Privat maya dinaikkan umum tetap maya supaya
        # invoke-virtual yang ada tetap sah; statis atau
        # konstruktor maya dipindah langsung; umum
        # langsung bukan konstruktor dipindah maya.
        maya_sah = []
        for metode in kelas.metode_maya:
            if metode.nama in ("<init>", "<clinit>") or \
                    metode.akses & AKSES_STATIS:
                kelas.metode_langsung.append(metode)
                continue
            if metode.akses & AKSES_PRIBADI:
                metode.akses = (metode.akses
                                & ~AKSES_PRIBADI) | AKSES_UMUM
            maya_sah.append(metode)
        kelas.metode_maya = maya_sah
        langsung_sah = []
        for metode in kelas.metode_langsung:
            if metode.nama in ("<init>", "<clinit>") or \
                    metode.akses & (AKSES_PRIBADI
                                    | AKSES_STATIS):
                langsung_sah.append(metode)
            else:
                kelas.metode_maya.append(metode)
        kelas.metode_langsung = langsung_sah
        for medan in getattr(kelas, "medan_statis", []):
            self.tambah_tipe(medan.kelas)
            self.tambah_tipe(medan.jenis)
            self.string.add(medan.nama)
            self.medan_luar.append(
                (medan.kelas, medan.nama, medan.jenis))
        super().tambah_kelas(kelas)

    def tulis(self, pembuat_kode):
        """Sama penulis bersama, ditambah medan statis kelas
        runtime frasa (medan_statis pada objek kelas)."""
        self._siapkan_indeks()
        pembuat_kode(self)
        _betulkan_outs_semua(self.kelas)

        kepala_ukuran = 112
        # Susun daerah data lebih dulu dengan posisi relatif,
        # lalu geser dengan awal daerah data.
        # Urutan tabel: string, tipe, proto, medan (kosong),
        # metode, definisi kelas, lalu data.
        off_string_ids = kepala_ukuran
        off_tipe_ids = off_string_ids + 4 * len(self.daftar_string)
        off_proto_ids = off_tipe_ids + 4 * len(self.daftar_tipe)
        off_medan_ids = off_proto_ids + 12 * len(self.daftar_proto)
        off_metode_ids = off_medan_ids + 8 * len(self.daftar_medan)
        off_definisi = off_metode_ids + 8 * len(self.daftar_metode)
        awal_data = off_definisi + 32 * len(self.kelas)

        data = bytearray()
        peta = []  # (jenis, jumlah, posisi mutlak)

        def posisi():
            return awal_data + len(data)

        def sejajarkan():
            while len(data) % 4:
                data.append(0)

        # Data string.
        posisi_string = {}
        for teks in self.daftar_string:
            posisi_string[teks] = posisi()
            data += dex.uleb128(dex.panjang_utf16(teks))
            data += dex.mutf8(teks)
            data.append(0)
        peta.append((0x2002, len(self.daftar_string),
                     posisi_string[self.daftar_string[0]]))

        # Daftar tipe masukan proto.
        sejajarkan()
        posisi_daftar_tipe = {}
        for proto in self.daftar_proto:
            masukan = proto[1]
            if not masukan:
                posisi_daftar_tipe[proto] = 0
                continue
            posisi_daftar_tipe[proto] = posisi()
            data += struct.pack("<I", len(masukan))
            for jenis in masukan:
                data += struct.pack("<H", self.indeks_tipe[jenis])
            sejajarkan()
        jumlah_daftar = sum(1 for p in self.daftar_proto if p[1])
        if jumlah_daftar:
            pertama = min(v for v in posisi_daftar_tipe.values() if v)
            peta.append((0x1001, jumlah_daftar, pertama))

        # Daftar antarmuka tiap kelas (type_list) ditulis
        # langsung sesudah daftar tipe proto, SEBELUM butir
        # kode: map_list hanya punya satu entri type_list
        # (jumlah + offset pertama) dan verifikator ART
        # membaca type_list berurutan dari offset itu.
        # Menulis antarmuka sesudah kode membuat pembaca
        # menafsirkan byte kode sebagai type_list dan DEX
        # ditolak (Bad index for type_list.type), cacat
        # lama yang baru terlihat sesudah gerbang dexdump.
        posisi_antarmuka = {}
        for kelas in self.kelas:
            if not kelas.antarmuka:
                posisi_antarmuka[kelas.nama] = 0
                continue
            sejajarkan()
            posisi_antarmuka[kelas.nama] = posisi()
            data += struct.pack("<I", len(kelas.antarmuka))
            for antarmuka in kelas.antarmuka:
                data += struct.pack("<H", self.indeks_tipe[antarmuka])
            sejajarkan()
        jumlah_antarmuka = sum(1 for v in posisi_antarmuka.values() if v)
        if jumlah_antarmuka:
            peta.append((0x1001, jumlah_antarmuka,
                         min(v for v in posisi_antarmuka.values() if v)))

        # Butir kode tiap metode yang didefinisikan.
        posisi_kode = {}
        for kelas in self.kelas:
            for metode in kelas.metode_langsung + kelas.metode_maya:
                if metode.kode is None:
                    continue
                sejajarkan()
                posisi_kode[id(metode)] = posisi()
                kode = metode.kode
                data += struct.pack(
                    "<HHHHII", kode.jumlah_register, kode.jumlah_masuk,
                    kode.jumlah_keluar, len(kode.coba), 0,
                    len(kode.perintah) // 2)
                data += kode.perintah
                if kode.coba:
                    # tries harus sejajar 4 byte; handler_off
                    # adalah geseran byte dari awal daftar
                    # encoded_catch_handler_list.
                    if (len(kode.perintah) // 2) % 2:
                        data += b"\x00\x00"
                    penangkap = bytearray()
                    penangkap += dex.uleb128(len(kode.coba))
                    geseran = []
                    for _, _, alamat in kode.coba:
                        geseran.append(len(penangkap))
                        penangkap += dex.sleb128(0)  # catch-all
                        penangkap += dex.uleb128(alamat)
                    for (awal, banyak, _), off in zip(
                            kode.coba, geseran):
                        data += struct.pack(
                            "<IHH", awal, banyak, off)
                    data += penangkap
        if posisi_kode:
            peta.append((0x2001, len(posisi_kode), min(posisi_kode.values())))

        # Data kelas.
        posisi_data_kelas = {}
        for kelas in self.kelas:
            posisi_data_kelas[kelas.nama] = posisi()

            def tulis_metode(daftar):
                hasil = bytearray()
                sebelum = 0
                terurut = sorted(
                    daftar,
                    key=lambda m: self.indeks_metode[
                        (kelas.nama, m.nama, m.proto)])
                for metode in terurut:
                    indeks = self.indeks_metode[
                        (kelas.nama, metode.nama, metode.proto)]
                    hasil += dex.uleb128(indeks - sebelum)
                    sebelum = indeks
                    hasil += dex.uleb128(metode.akses)
                    hasil += dex.uleb128(posisi_kode.get(id(metode), 0))
                return hasil

            medan_statis = getattr(kelas, "medan_statis", [])
            data += dex.uleb128(len(medan_statis))
            data += dex.uleb128(len(kelas.medan_contoh))
            data += dex.uleb128(len(kelas.metode_langsung))
            data += dex.uleb128(len(kelas.metode_maya))
            sebelum = 0
            for medan in sorted(
                    medan_statis,
                    key=lambda m: self.indeks_medan[
                        (kelas.nama, m.nama, m.jenis)]):
                indeks = self.indeks_medan[
                    (kelas.nama, medan.nama, medan.jenis)]
                data += dex.uleb128(indeks - sebelum)
                sebelum = indeks
                data += dex.uleb128(medan.akses)
            sebelum = 0
            for medan in sorted(
                    kelas.medan_contoh,
                    key=lambda m: self.indeks_medan[
                        (kelas.nama, m.nama, m.jenis)]):
                indeks = self.indeks_medan[
                    (kelas.nama, medan.nama, medan.jenis)]
                data += dex.uleb128(indeks - sebelum)
                sebelum = indeks
                data += dex.uleb128(medan.akses)
            data += tulis_metode(kelas.metode_langsung)
            data += tulis_metode(kelas.metode_maya)
        if self.kelas:
            peta.append((0x2000, len(self.kelas),
                         min(posisi_data_kelas.values())))

        # Peta berkas di akhir data.
        sejajarkan()
        posisi_peta = posisi()
        entri_peta = [
            (0x0000, 1, 0),
            (0x0001, len(self.daftar_string), off_string_ids),
            (0x0002, len(self.daftar_tipe), off_tipe_ids),
            (0x0003, len(self.daftar_proto), off_proto_ids),
            (0x0005, len(self.daftar_metode), off_metode_ids),
            (0x0006, len(self.kelas), off_definisi),
        ] + peta + [(0x1000, 1, posisi_peta)]
        if self.daftar_medan:
            entri_peta.append(
                (0x0004, len(self.daftar_medan), off_medan_ids))
        # Satu entri peta per jenis: gabungkan jumlahnya dan
        # pakai letak pertamanya (mis. type_list proto dan
        # antarmuka sama-sama jenis 0x1001).
        gabungan = {}
        for jenis, jumlah, letak in entri_peta:
            if jenis in gabungan:
                lama_jumlah, lama_letak = gabungan[jenis]
                gabungan[jenis] = (lama_jumlah + jumlah,
                                   min(lama_letak, letak))
            else:
                gabungan[jenis] = (jumlah, letak)
        entri_peta = [(jenis, jumlah, letak)
                      for jenis, (jumlah, letak) in gabungan.items()]
        entri_peta.sort(key=lambda e: e[2])
        data += struct.pack("<I", len(entri_peta))
        for jenis, jumlah, letak in entri_peta:
            data += struct.pack("<HHII", jenis, 0, jumlah, letak)

        ukuran_berkas = awal_data + len(data)

        kepala = bytearray()
        kepala += b"dex\n035\x00"
        kepala += b"\x00" * 4   # checksum, diisi terakhir
        kepala += b"\x00" * 20  # tanda tangan SHA-1, diisi terakhir
        kepala += struct.pack(
            "<IIIIIIIIIIIIIIIIIIII",
            ukuran_berkas, kepala_ukuran, 0x12345678,
            0, 0,                       # link
            posisi_peta,
            len(self.daftar_string), off_string_ids,
            len(self.daftar_tipe), off_tipe_ids,
            len(self.daftar_proto), off_proto_ids,
            len(self.daftar_medan),
            off_medan_ids if self.daftar_medan else 0,
            len(self.daftar_metode), off_metode_ids,
            len(self.kelas), off_definisi,
            len(data), awal_data)
        assert len(kepala) == kepala_ukuran, len(kepala)

        tabel = bytearray()
        for teks in self.daftar_string:
            tabel += struct.pack("<I", posisi_string[teks])
        for deskriptor in self.daftar_tipe:
            tabel += struct.pack("<I", self.indeks_string[deskriptor])
        for proto in self.daftar_proto:
            kembali, masukan = proto
            singkat = _singkat_proto(kembali, masukan)
            tabel += struct.pack(
                "<III", self.indeks_string[singkat],
                self.indeks_tipe[kembali], posisi_daftar_tipe[proto])
        for kelas_nama, nama, jenis in self.daftar_medan:
            tabel += struct.pack(
                "<HHI", self.indeks_tipe[kelas_nama],
                self.indeks_tipe[jenis], self.indeks_string[nama])
        for kelas_nama, nama, proto in self.daftar_metode:
            tabel += struct.pack(
                "<HHI", self.indeks_tipe[kelas_nama],
                self.indeks_proto[proto], self.indeks_string[nama])
        for kelas in self.kelas:
            tabel += struct.pack(
                "<IIIIIIII",
                self.indeks_tipe[kelas.nama], kelas.akses,
                self.indeks_tipe[kelas.induk] if kelas.induk
                else dex.TANPA_INDEKS,
                posisi_antarmuka[kelas.nama], dex.TANPA_INDEKS, 0,
                posisi_data_kelas[kelas.nama], 0)
        assert kepala_ukuran + len(tabel) == awal_data

        berkas = bytearray(kepala + tabel + data)
        assert len(berkas) == ukuran_berkas
        berkas[12:32] = hashlib.sha1(bytes(berkas[32:])).digest()
        checksum = zlib.adler32(bytes(berkas[12:])) & 0xFFFFFFFF
        berkas[8:12] = struct.pack("<I", checksum)
        return bytes(berkas)


# ----------------------------------------------------------------
# Pemeriksaan jenis dan pembangkitan kode
# ----------------------------------------------------------------

def _program_memakai(program, nama_fungsi):
    """Benar bila program memanggil fungsi bawaan itu di mana pun."""
    ditemukan = []

    def cari(node):
        if isinstance(node, tuple):
            if len(node) >= 2 and node[0] == "panggil" and \
                    node[1] == nama_fungsi:
                ditemukan.append(True)
            for bagian in node:
                cari(bagian)
        elif isinstance(node, list):
            for bagian in node:
                cari(bagian)
        elif isinstance(node, dict):
            for bagian in node.values():
                cari(bagian)

    for nilai in program.nilai:
        cari(nilai["ungkapan"])
    for fungsi in program.fungsi.values():
        cari(fungsi["badan"])
    return bool(ditemukan)


class Penyusun:
    def __init__(self, program, paket_kelas, layanan_server=False):
        self.program = program
        self.paket_kelas = paket_kelas
        self.nama_kelas = "L%s/LayarUtama;" % paket_kelas
        # Kelas .LayananServer yang ditunjuk manifes tahap 42;
        # hanya dibangkitkan bila pemanggil menyalakannya (dari
        # daftar_layanan pembangkit manifes), supaya program
        # tanpa server tidak dibebani kelas/izin apa pun.
        self.ada_layanan_server = layanan_server
        self.kelas_layanan = "L%s/LayananServer;" % paket_kelas
        # Kepala izin gabungan3 program ini; jalur izin saat
        # jalan hanya lahir bila ada kata berbahaya.
        self.izin = list(program.izin)
        self.izin_berbahaya = [
            izin for izin in self.izin
            if izin["kata"] in KATA_IZIN_BERBAHAYA]
        self.ada_izin_berbahaya = bool(self.izin_berbahaya)
        # Gabungan4: jalur izin jalan hanya lahir bila ada
        # fitur bergerbang; izin berbahaya kepala tanpa
        # pemakai fitur diperingatkan dan tidak diminta.
        self.fitur = list(program.fitur)
        self.ada_gerbang = program.ada_gerbang_fitur
        self.izin_fitur = list(program.izin_fitur)
        self.frasa_runtime = set(program.frasa_runtime)
        # Kata putarPCM memakai runtime audio rf yang sama;
        # gerbangnya pemakaian kata itu sendiri, jadi program
        # tanpa frasa suara tetap bisa memutar PCM sintesis
        # dan program tanpa keduanya tidak dibebani runtime.
        self.ada_putar_pcm = _program_memakai(
            program, "putarPCM")
        self.ada_runtime = bool(self.frasa_runtime) or \
            self.ada_putar_pcm
        self.ada_geser = any(u["jenis"] == "geser"
                             for u in program.unsur)
        self.ada_rf_kamera = 1 in self.frasa_runtime
        self.ada_rf_rekam = bool(self.frasa_runtime & {2, 3})
        self.ada_rf_bluetooth = 4 in self.frasa_runtime
        self.ada_rf_audio = bool(
            self.frasa_runtime & {5, 6, 7, 8, 9, 10, 11, 12}) \
            or self.ada_putar_pcm
        self.ada_rf_pilih = 5 in self.frasa_runtime
        self.ada_geser = any(u["jenis"] == "geser"
                             for u in program.unsur)
        # Delegate dialog hanya bila geser dipakai; tanpa
        # geser layar pendengar dialog langsung seperti lama.
        self.pakai_delegate_dialog = None  # diisi sesudah ada_dialog
        self.kelas_runtime = "L%s/RuntimeFrasa;" % paket_kelas
        self.metode_runtime = {}
        self.ada_tutup = any(u.get("tutup")
                             for u in program.unsur)
        # Kata layar F/G di program ini.
        self.ada_fg = any(u.get("fg") for u in program.unsur)
        self.ada_dialog = any(u.get("dialog")
                              for u in program.unsur)
        self.pakai_delegate_dialog =             self.ada_dialog and self.ada_geser
        self.ada_suara = any(
            u.get("suara_global") or u.get("suara_berhenti")
            for u in program.unsur)
        self.ada_isianfg = any(u["jenis"] == "isianfg"
                               for u in program.unsur)
        self.ada_daftar_butir = any(
            u["jenis"] == "daftarbutir" for u in program.unsur)
        # Ikon compound G1 di butir/bilah/tombol/banner/
        # keadaan; delegate akses baris menu G1.
        self.ada_ikon_fg = any(
            u.get("ikon") for u in program.unsur) or any(
            b.get("ikon") for u in program.unsur
            for b in u.get("butir", []))
        self.jumlah_aksi_akses = 0
        self.kelas_akses = "L%s/AksesBaris;" % paket_kelas
        self.kelas_pemilik = "L%s/AksesPemilik;" % paket_kelas
        self.kelas_penanggap_dialog = (
            "L%s/PenanggapDialog;" % paket_kelas)
        self.bentuk = {"Kesalahan": [("pesan", "teks"),
                                     ("baris", "angka")]}
        self.bentuk.update(program.bentuk)
        # Selalu penulis statis: shorty larik L dan jaring
        # akses daftar metode hanya ada di sana.
        self.penulis = _PenulisDexStatis()
        self.nilai = {}       # nama -> dict jenis/tetap
        self.fungsi = {}      # nama -> (jenis masukan, jenis hasil)
        self.unsur_dinamis = []  # (medan, nama, jenis, layar, unsur)
        self.ada_ketuk = any(
            u["ketuk"] or u.get("tutup") or u.get("dialog")
            or u.get("suara_global") or u.get("suara_berhenti")
            or u["jenis"] in ("centangfg", "pilihfg",
                              "daftarbutir")
            for u in program.unsur)
        self.banyak_layar = len(program.layar) > 1
        self.indeks_layar = {l["judul"]: i for i, l
                             in enumerate(program.layar)}
        self.indeks_nama_layar = {
            l["nama"]: i for i, l in enumerate(program.layar)
            if "nama" in l}
        self.ada_daftar_menu = any(
            u["jenis"] == "daftarmenu" for u in program.unsur)
        self.perlu_gambar = self.banyak_layar or \
            self.ada_daftar_menu or self.ada_fg
        self.ada_gambar_ikon = any(
            u["jenis"] == "gambar" for u in program.unsur)
        self.ada_animasi = any(
            u.get("animasi") for u in program.unsur)
        self.ada_jaringan_baru = \
            _program_memakai(program, "kirimTeksAman") or \
            _program_memakai(program, "ambilByteAman")
        self.ada_jaringan = _program_memakai(program, "ambilTeks") or \
            _program_memakai(program, "ambilTeksAman") or \
            self.ada_jaringan_baru
        self.ada_tanda_katalog = _program_memakai(
            program, "periksaTandaKatalog")
        self.ada_simpan_data = any(
            _program_memakai(program, nama)
            for nama in ("daftarBerkas", "simpanAngka",
                         "bacaAngka", "simpanBenar",
                         "bacaBenar"))
        self.ada_byte = any(
            _program_memakai(program, nama)
            for nama in FUNGSI_BYTE) or any(
            nilai["jenis"] == "byte" for nilai in program.nilai
        ) or any(
            jenis == "byte"
            for fungsi in program.fungsi.values()
            for jenis in [j for _, j in fungsi["masukan"]]
            + [fungsi["hasil"]])
        self.kelas_ikon = "L%s/IkonNusantara;" % paket_kelas
        self.ada_pindah = any(
            pernyataan[0] in ("bukalayar", "tutuplayar")
            for fungsi in program.fungsi.values()
            for pernyataan in _semua_pernyataan(fungsi["badan"]))

    def deskriptor(self, jenis):
        return deskriptor_jenis(jenis, self.paket_kelas)

    def kelas_bentuk(self, nama):
        return "L%s/%s;" % (self.paket_kelas, nama)

    # --- jenis ungkapan ---
    def jenis_ungkapan(self, ungkapan, lokal):
        jenis_node = ungkapan[0]
        if jenis_node in ("angka", "desimal", "teks",
                          "benarsalah"):
            return jenis_node
        if jenis_node == "nama":
            nama = ungkapan[1]
            if nama in lokal:
                return lokal[nama][1]
            if nama in self.nilai:
                return self.nilai[nama]["jenis"]
            raise ValueError(
                "Nama %r belum dibuat dengan buat." % nama)
        if jenis_node == "daftar":
            if not ungkapan[1]:
                return "daftarkosong"
            jenis_semua = [self.jenis_ungkapan(isi, lokal)
                           for isi in ungkapan[1]]
            if all(_numerik(j) for j in jenis_semua):
                # Campuran angka/desimal naik daftar desimal,
                # sama bkPeriksaLiteralDaftar.
                return "daftardesimal" if "desimal" in jenis_semua \
                    else "daftarangka"
            jenis_isi = jenis_semua[0]
            if jenis_isi != "teks" and not \
                    jenis_isi.startswith("bentuk:"):
                raise ValueError(
                    "Isi daftar tahap ini teks, angka, desimal, "
                    "atau bentuk.")
            if any(j != jenis_isi for j in jenis_semua[1:]):
                raise ValueError(
                    "Isi daftar tidak boleh dicampur jenisnya "
                    "pada tahap ini.")
            if jenis_isi.startswith("bentuk:"):
                return "daftarbentuk:" + jenis_isi.split(":", 1)[1]
            return "daftar" + jenis_isi
        if jenis_node == "negatif":
            jenis_anak = self.jenis_ungkapan(ungkapan[1], lokal)
            if not _numerik(jenis_anak):
                raise ValueError(
                    "Negatif hanya untuk angka atau desimal.")
            return jenis_anak
        if jenis_node == "bukan":
            if self.jenis_ungkapan(ungkapan[1], lokal) != "benarsalah":
                raise ValueError("Bukan hanya untuk benar salah.")
            return "benarsalah"
        if jenis_node in ("dan", "atau"):
            for sisi in ungkapan[1:]:
                if self.jenis_ungkapan(sisi, lokal) != "benarsalah":
                    raise ValueError(
                        "Gabungan dan/atau hanya untuk benar salah.")
            return "benarsalah"
        if jenis_node in ("samadengan", "tidaksamadengan",
                          "lebihdari", "kurangdari"):
            kiri = self.jenis_ungkapan(ungkapan[1], lokal)
            kanan = self.jenis_ungkapan(ungkapan[2], lokal)
            if _numerik(kiri) and _numerik(kanan):
                return "benarsalah"
            if kiri != kanan:
                raise ValueError(
                    "Perbandingan antara %s dan %s tidak akan pernah "
                    "benar." % (nama_jenis(kiri), nama_jenis(kanan)))
            if jenis_node not in ("samadengan",
                                  "tidaksamadengan"):
                raise ValueError(
                    "Lebih dari dan kurang dari hanya untuk "
                    "angka atau desimal.")
            return "benarsalah"
        if jenis_node == "tambah":
            kiri = self.jenis_ungkapan(ungkapan[1], lokal)
            kanan = self.jenis_ungkapan(ungkapan[2], lokal)
            if kiri == "byte" or kanan == "byte":
                raise ValueError(
                    "Byte tidak bisa ditambah; pakai gabungByte "
                    "untuk menyambung, byteTeks untuk jadi teks, "
                    "atau panjang untuk jumlahnya.")
            if _adalah_daftar(kiri) or _adalah_daftar(kanan):
                if kiri == "teks" or kanan == "teks":
                    return "teks"
                raise ValueError(
                    "Daftar tidak bisa ditambah; pakai tambahKe.")
            if kiri == "teks" or kanan == "teks":
                return "teks"
            if _numerik(kiri) and _numerik(kanan):
                return "desimal" if "desimal" in (kiri, kanan) \
                    else "angka"
            raise ValueError(
                "Tambah hanya untuk angka, desimal, atau teks.")
        if jenis_node in ("kurang", "kali", "bagi"):
            jenis_sisi = [self.jenis_ungkapan(sisi, lokal)
                          for sisi in ungkapan[1:]]
            for jenis_satu in jenis_sisi:
                if not _numerik(jenis_satu):
                    raise ValueError(
                        "Hitungan %s hanya untuk angka atau "
                        "desimal, bukan %s."
                        % (jenis_node, nama_jenis(jenis_satu)))
            # Bagi selalu desimal, sama bkPeriksaHitungan.
            if jenis_node == "bagi" or "desimal" in jenis_sisi:
                return "desimal"
            return "angka"
        if jenis_node == "punya":
            jenis_pemilik = self.jenis_ungkapan(ungkapan[1], lokal)
            if not jenis_pemilik.startswith("bentuk:"):
                raise ValueError(
                    "Punya hanya untuk data bernama, bukan %s."
                    % nama_jenis(jenis_pemilik))
            nama_bentuk = jenis_pemilik.split(":", 1)[1]
            for nama_isi, jenis_isi in self.bentuk[nama_bentuk]:
                if nama_isi == ungkapan[2]:
                    return jenis_isi
            raise ValueError(
                "Bentuk %s tidak punya isi %r; isinya: %s."
                % (nama_bentuk, ungkapan[2],
                   ", ".join(n for n, _ in
                             self.bentuk[nama_bentuk])))
        if jenis_node == "panggil":
            nama, masukan = ungkapan[1], ungkapan[2]
            if nama in self.bentuk:
                isi_bentuk = self.bentuk[nama]
                if len(masukan) != len(isi_bentuk):
                    raise ValueError(
                        "Bentuk %s butuh %d isi: %s."
                        % (nama, len(isi_bentuk),
                           ", ".join(n for n, _ in isi_bentuk)))
                for nilai, (nama_isi, jenis_wajib) in zip(
                        masukan, isi_bentuk):
                    jenis_nilai = self.jenis_ungkapan(nilai, lokal)
                    if jenis_nilai == "daftarkosong" and \
                            _adalah_daftar(jenis_wajib):
                        continue
                    if not _cocok(jenis_wajib, jenis_nilai):
                        raise ValueError(
                            "Isi %s bentuk %s harus %s, bukan %s."
                            % (nama_isi, nama,
                               nama_jenis(jenis_wajib),
                               nama_jenis(jenis_nilai)))
                return "bentuk:" + nama
            if nama in ("simpanData", "bacaData", "adaData",
                        "hapusData", "kunciData"):
                if self.jenis_ungkapan(masukan[0], lokal) != "teks":
                    raise ValueError(
                        "Kunci %s harus teks." % nama)
                if nama == "simpanData":
                    jenis_nilai = self.jenis_ungkapan(
                        masukan[1], lokal)
                    if jenis_nilai not in ("angka", "desimal",
                                           "teks", "benarsalah",
                                           "daftarteks",
                                           "daftarangka"):
                        raise ValueError(
                            "Yang bisa disimpan tahap ini angka, "
                            "desimal, teks, benar salah, daftar "
                            "teks, dan daftar angka; bukan %s."
                            % nama_jenis(jenis_nilai))
                    return "benarsalah"
                if nama == "bacaData":
                    jenis_cadangan = self.jenis_ungkapan(
                        masukan[1], lokal)
                    if jenis_cadangan not in ("angka", "desimal",
                                              "teks",
                                              "benarsalah",
                                              "daftarteks",
                                              "daftarangka"):
                        raise ValueError(
                            "Cadangan bacaData tahap ini angka, "
                            "desimal, teks, benar salah, daftar "
                            "teks, atau daftar angka.")
                    return jenis_cadangan
                if nama == "kunciData":
                    return "daftarteks"
                return "benarsalah"
            if nama in ("tambahKe", "ambil", "ubahIsi", "hapusIsi"):
                jenis_daftar = self.jenis_ungkapan(masukan[0], lokal)
                if not _adalah_daftar(jenis_daftar):
                    raise ValueError(
                        "Fungsi %s butuh daftar, bukan %s."
                        % (nama, NAMA_JENIS.get(jenis_daftar,
                                               jenis_daftar)))
                jenis_isi = _jenis_isi(jenis_daftar)
                if nama == "ambil":
                    if not _numerik(self.jenis_ungkapan(
                            masukan[1], lokal)):
                        raise ValueError(
                            "Nomor ambil harus angka.")
                    return jenis_isi
                if nama == "hapusIsi":
                    if not _numerik(self.jenis_ungkapan(
                            masukan[1], lokal)):
                        raise ValueError(
                            "Nomor hapusIsi harus angka.")
                    return "kosong"
                letak_isi = 1 if nama == "tambahKe" else 2
                if nama == "ubahIsi" and not _numerik(
                        self.jenis_ungkapan(masukan[1], lokal)):
                    raise ValueError("Nomor ubahIsi harus angka.")
                if not _cocok(jenis_isi, self.jenis_ungkapan(
                        masukan[letak_isi], lokal)):
                    raise ValueError(
                        "Isi yang dimasukkan ke %s harus %s."
                        % (nama_jenis(jenis_daftar),
                           nama_jenis(jenis_isi)))
                return "kosong"
            if nama == "panjang":
                jenis_nilai = self.jenis_ungkapan(masukan[0], lokal)
                if jenis_nilai not in ("teks", "byte") and not \
                        _adalah_daftar(jenis_nilai):
                    raise ValueError(
                        "Panjang hanya untuk teks, byte, atau "
                        "daftar.")
                return "angka"
            if nama == "teks" and self.jenis_ungkapan(
                    masukan[0], lokal) == "byte":
                raise ValueError(
                    "Byte tidak diubah jadi teks dengan teks; "
                    "pakai byteTeks bila isinya teks UTF-8, "
                    "atau sha256Byte untuk sidik heksnya.")
            if nama in ("sisaBagi", "bagiBulat", "mutlak"):
                jenis_arg = [self.jenis_ungkapan(nilai, lokal)
                             for nilai in masukan]
                for jenis_satu in jenis_arg:
                    if not _numerik(jenis_satu):
                        raise ValueError(
                            "Masukan fungsi %s harus angka atau "
                            "desimal, bukan %s."
                            % (nama, nama_jenis(jenis_satu)))
                if nama == "mutlak":
                    return jenis_arg[0]
                if nama == "bagiBulat":
                    # Selalu angka: desimal dipotong ke
                    # angka dulu, lalu div-int.
                    return "angka"
                return "desimal" if "desimal" in jenis_arg \
                    else "angka"
            if nama in FUNGSI_BAWAAN:
                jenis_masukan, hasil = FUNGSI_BAWAAN[nama]
            elif nama in self.fungsi:
                jenis_masukan, hasil = self.fungsi[nama]
            else:
                raise ValueError("Fungsi %r belum dibuat." % nama)
            if len(masukan) != len(jenis_masukan):
                raise ValueError(
                    "Fungsi %s butuh %d masukan."
                    % (nama, len(jenis_masukan)))
            for nilai, jenis_wajib in zip(masukan, jenis_masukan):
                jenis_nilai = self.jenis_ungkapan(nilai, lokal)
                if nama in FUNGSI_BIT:
                    cocok = jenis_nilai == jenis_wajib
                else:
                    cocok = _cocok(jenis_wajib, jenis_nilai)
                if not cocok:
                    raise ValueError(
                        "Masukan fungsi %s harus %s, bukan %s."
                        % (nama, nama_jenis(jenis_wajib),
                           nama_jenis(jenis_nilai)))
            return hasil
        raise ValueError("Ungkapan tidak dikenal: %r" % (ungkapan,))

    def siapkan(self):
        program = self.program
        for nama_b, isi_b in program.bentuk.items():
            if not 1 <= len(isi_b) <= 20:
                raise ValueError(
                    "Bentuk %s isinya 1 sampai 20." % nama_b)
            nama_isi = [n for n, _ in isi_b]
            if len(set(nama_isi)) != len(nama_isi):
                raise ValueError(
                    "Isi bentuk %s ada yang dobel." % nama_b)
            for nama_i, jenis_i in isi_b:
                if jenis_i == "byte":
                    raise ValueError(
                        "Isi bentuk %s belum bisa berjenis byte "
                        "pada tahap ini; simpan byte sebagai "
                        "nilai sendiri." % nama_b)
                if jenis_i == "bentuk:" + nama_b:
                    raise ValueError(
                        "Bentuk %s tidak bisa berisi dirinya "
                        "sendiri langsung; pakai daftar %s."
                        % (nama_b, nama_b))
        # Jenis nilai keadaan dari pernyataan atau nilai awal.
        # Nilai awal boleh memakai nilai sebelumnya dan fungsi;
        # fungsi disiapkan lebih dulu di bawah, jadi jenis nilai
        # yang bergantung fungsi ditunda sampai fungsi dikenal.
        for nilai in program.nilai:
            if nilai["nama"] in self.nilai:
                raise ValueError(
                    "Baris %d: nama %r dobel."
                    % (nilai["nomor"], nilai["nama"]))
            if self.ada_gerbang and nilai["nama"] in (
                    "izinTahap", "izinPenangan", "izinMasukan",
                    "statusTeks"):
                raise ValueError(
                    "Baris %d: nama %r dipakai jalur izin saat "
                    "jalan." % (nilai["nomor"], nilai["nama"]))
            self.nilai[nilai["nama"]] = {
                "jenis": nilai["jenis"], "tetap": nilai["tetap"],
                "ungkapan": nilai["ungkapan"], "nomor": nilai["nomor"]}
        penangan = {u["ketuk"] for u in program.unsur if u["ketuk"]}
        penangan_angka = {u["berubah"] for u in program.unsur
                          if u["jenis"] == "geser"
                          and u.get("berubah")}
        for unsur in program.unsur:
            for nama_h in (unsur.get("berubah"),):
                if nama_h:
                    penangan.add(nama_h)
            if unsur.get("dialog"):
                penangan.add(unsur["dialog"]["fungsi_ya"])
                if unsur["dialog"]["fungsi_tidak"]:
                    penangan.add(unsur["dialog"]["fungsi_tidak"])
            for butir in unsur.get("butir", []):
                for _, nama_h in butir["aksi"]:
                    penangan.add(nama_h)
            for pilihan in unsur.get("pilihan_fg", []):
                if pilihan["berubah"]:
                    penangan.add(pilihan["berubah"])
        for nama in program.urutan_fungsi:
            fungsi = program.fungsi[nama]
            if nama in ("onCreate", "onClick", "segarkanTampilan",
                     "gambarLayar", "bukaLayar", "tutupLayar",
                     "onBackPressed"):
                raise ValueError(
                    "Nama fungsi %r dipakai mesin layar." % nama)
            if self.ada_gerbang and nama in (
                    "izinTerpenuhi", "mintaIzinJalan",
                    "onRequestPermissionsResult"):
                raise ValueError(
                    "Nama fungsi %r dipakai jalur izin saat "
                    "jalan." % nama)
            if self.ada_runtime and nama in (
                    "onPause", "onDestroy"):
                raise ValueError(
                    "Nama fungsi %r dipakai siklus runtime "
                    "frasa." % nama)
            masukan = []
            for nama_masukan, jenis in fungsi["masukan"]:
                if jenis is None:
                    jenis = ("angka" if nama in penangan_angka
                             else "teks" if nama in penangan
                             and len(fungsi["masukan"]) == 1
                             else "angka")
                masukan.append(jenis)
            self.fungsi[nama] = (masukan, fungsi["hasil"])
        # Simpulkan jenis nilai yang belum dinyatakan.
        for nilai in program.nilai:
            catatan = self.nilai[nilai["nama"]]
            jenis_awal = self.jenis_ungkapan(nilai["ungkapan"], {})
            if jenis_awal == "daftarkosong":
                if _adalah_daftar(catatan["jenis"] or ""):
                    jenis_awal = catatan["jenis"]
                else:
                    raise ValueError(
                        "Baris %d: daftar kosong %r harus dinyatakan "
                        "berjenis daftar teks, daftar angka, atau "
                        "daftar desimal."
                        % (nilai["nomor"], nilai["nama"]))
            if catatan["jenis"] is None:
                catatan["jenis"] = jenis_awal
            elif not _cocok(catatan["jenis"], jenis_awal):
                raise ValueError(
                    "Baris %d: nilai %r dinyatakan %s tetapi nilai "
                    "awalnya %s." % (nilai["nomor"], nilai["nama"],
                                     nama_jenis(catatan["jenis"]),
                                     nama_jenis(jenis_awal)))
        # Simpulkan hasil fungsi yang belum dinyatakan.
        for nama in program.urutan_fungsi:
            fungsi = program.fungsi[nama]
            masukan, hasil = self.fungsi[nama]
            if hasil is not None:
                continue
            lokal = {nama_masukan: (0, jenis) for (nama_masukan, _),
                     jenis in zip(fungsi["masukan"], masukan)}
            hasil = "kosong"
            for pernyataan in _semua_pernyataan(fungsi["badan"]):
                if pernyataan[0] == "kembali" and pernyataan[1]:
                    hasil = self.jenis_ungkapan(pernyataan[1], lokal)
                    break
            self.fungsi[nama] = (masukan, hasil)
        # Panggilan pintu rf* hanya sah dari baris frasa inti
        # yang dipakai program; panggilan manual tanpa frasa
        # ditolak terang, bukan dibangkitkan diam-diam.
        for nama_f, fungsi_f in program.fungsi.items():
            for pernyataan in _semua_pernyataan(fungsi_f["badan"]):
                tumpuk = [pernyataan]
                while tumpuk:
                    node = tumpuk.pop()
                    if isinstance(node, tuple):
                        if len(node) >= 2 and node[0] == "panggil" \
                                and node[1] in FRASA_RUNTIME.values():
                            jenis_rf = [j for j, n in
                                        FRASA_RUNTIME.items()
                                        if n == node[1]][0]
                            if jenis_rf not in self.frasa_runtime:
                                raise ValueError(
                                    "Panggilan %r hanya lahir dari "
                                    "baris frasa inti di dalam "
                                    "fungsi." % node[1])
                        tumpuk.extend(node)
                    elif isinstance(node, list):
                        tumpuk.extend(node)
                    elif isinstance(node, dict):
                        tumpuk.extend(node.values())
        # Keterangan gambar adalah label: tidak boleh dobel
        # dengan judul layarnya atau keterangan gambar lain,
        # supaya tidak terbaca dua kali (aturan tetap Bos).
        for layar in program.layar:
            keterangan_terlihat = set()
            for unsur in layar["unsur"]:
                if unsur["jenis"] != "gambar" or unsur["hiasan"]:
                    continue
                if unsur["keterangan"] == layar["judul"] or \
                        unsur["keterangan"] in keterangan_terlihat:
                    raise ValueError(
                        "Baris %d: keterangan gambar %r dobel; "
                        "setiap label cukup terbaca satu kali."
                        % (unsur["nomor"], unsur["keterangan"]))
                keterangan_terlihat.add(unsur["keterangan"])
        # Periksa penangan ketuk dan unsur dinamis.
        for unsur in program.unsur:
            if unsur["ketuk"]:
                if unsur["ketuk"] not in self.fungsi:
                    raise ValueError(
                        "Baris %d: fungsi penangan %r belum dibuat."
                        % (unsur["nomor"], unsur["ketuk"]))
                masukan, _ = self.fungsi[unsur["ketuk"]]
                if len(masukan) > 1 or (masukan and masukan[0]
                                        not in ("teks", "angka")):
                    raise ValueError(
                        "Baris %d: penangan ketuk tanpa masukan atau "
                        "satu masukan teks atau angka."
                        % unsur["nomor"])
            if unsur["jenis"] == "daftarmenu":
                if unsur["nama"] not in self.nilai or \
                        self.nilai[unsur["nama"]]["jenis"] != \
                        "daftarteks":
                    raise ValueError(
                        "Baris %d: daftar menu harus dari nilai "
                        "berjenis daftar teks." % unsur["nomor"])
            elif unsur["jenis"] in ("isian", "centang", "pilih"):
                # Nama isian/centang menyatakan nilainya sendiri;
                # tidak boleh sama dengan nilai buat atau dobel.
                if unsur["nama"] in self.nilai:
                    raise ValueError(
                        "Baris %d: nama %s %r sudah dipakai nilai "
                        "lain." % (unsur["nomor"], unsur["jenis"],
                                   unsur["nama"]))
                self.nilai[unsur["nama"]] = {
                    "jenis": "benarsalah"
                    if unsur["jenis"] == "centang" else "teks",
                    "tetap": False, "ungkapan": None,
                    "nomor": unsur["nomor"]}
                medan = "tampil%d" % len(self.unsur_dinamis)
                unsur["medan"] = medan
                self.unsur_dinamis.append(
                    (medan, unsur["nama"], unsur["jenis"],
                     unsur.get("layar", 0), unsur))
            elif unsur["jenis"] == "geser":
                pass  # divalidasi di pemeriksaan layar di bawah
            elif unsur["nama"] is not None:
                if unsur["nama"] not in self.nilai:
                    raise ValueError(
                        "Baris %d: nilai %r belum dibuat."
                        % (unsur["nomor"], unsur["nama"]))
                if self.nilai[unsur["nama"]]["jenis"] != "teks":
                    raise ValueError(
                        "Baris %d: tulisan terikat harus berjenis teks."
                        % unsur["nomor"])
                medan = "tampil%d" % len(self.unsur_dinamis)
                unsur["medan"] = medan
                self.unsur_dinamis.append(
                    (medan, unsur["nama"], unsur["jenis"],
                     unsur.get("layar", 0), unsur))

        # Pemeriksaan kata layar F/G: penangan ada, global
        # isian/suara benar jenisnya, tujuan buka ada, bilah
        # atas paling banyak dua per layar, dan label unsur
        # F/G tepat sekali per layar (beda huruf tetap
        # dobel), termasuk judul layar itu.
        def periksa_penagan(nama_h, nomor_h):
            if nama_h and nama_h not in self.fungsi:
                raise ValueError(
                    "Baris %d: fungsi penangan %r belum dibuat."
                    % (nomor_h, nama_h))
            if nama_h:
                masukan_h, _ = self.fungsi[nama_h]
                if len(masukan_h) > 1 or (masukan_h and
                        masukan_h[0] not in ("teks", "angka")):
                    raise ValueError(
                        "Baris %d: penangan tanpa masukan atau "
                        "satu masukan teks atau angka."
                        % nomor_h)
        for layar in program.layar:
            label_terlihat = {}
            if layar.get("judul"):
                label_terlihat[layar["judul"].lower()] = \
                    layar["judul"]
            jumlah_bilah = 0
            for unsur in layar["unsur"]:
                unsur["animasi_hormati"] = bool(
                    layar.get("animasi_hormati"))
                if unsur["jenis"] == "bilah":
                    jumlah_bilah += 1
                    if jumlah_bilah > 2:
                        raise ValueError(
                            "Baris %d: bilah atas paling "
                            "banyak dua per layar."
                            % unsur["nomor"])
                periksa_penagan(unsur.get("berubah"),
                                unsur["nomor"])
                if unsur.get("dialog"):
                    periksa_penagan(
                        unsur["dialog"]["fungsi_tidak"],
                        unsur["nomor"])
                if unsur["jenis"] == "isianfg":
                    nama_g = unsur["nilai_global"]
                    if nama_g not in self.nilai or \
                            self.nilai[nama_g]["jenis"] != "teks":
                        raise ValueError(
                            "Baris %d: nilai isian %r harus "
                            "global teks yang sudah dibuat."
                            % (unsur["nomor"], nama_g))
                    medan = "tampil%d" % len(self.unsur_dinamis)
                    unsur["medan"] = medan
                    self.unsur_dinamis.append(
                        (medan, nama_g, "isianfg",
                         unsur.get("layar", 0), unsur))
                if unsur["jenis"] == "geser":
                    nama_g = unsur["nama"]
                    if nama_g not in self.nilai or \
                            self.nilai[nama_g]["jenis"] not in \
                            ("angka", "desimal"):
                        raise ValueError(
                            "Baris %d: nilai geser %r harus "
                            "global angka atau desimal yang "
                            "sudah dibuat."
                            % (unsur["nomor"], nama_g))
                    if unsur["minimal"] >= unsur["maksimal"]:
                        raise ValueError(
                            "Baris %d: minimal geser harus "
                            "kurang dari maksimal."
                            % unsur["nomor"])
                    label_sama = [
                        u for u in layar["unsur"]
                        if u is not unsur and u.get("teks")
                        and u["teks"].lower()
                        == unsur["teks"].lower()]
                    if label_sama or (
                            layar.get("judul")
                            and layar["judul"].lower()
                            == unsur["teks"].lower()):
                        raise ValueError(
                            "Baris %d: label %r dobel di layar "
                            "ini; setiap label cukup terbaca "
                            "satu kali."
                            % (unsur["nomor"], unsur["teks"]))
                    medan = "tampil%d" % len(self.unsur_dinamis)
                    unsur["medan"] = medan
                    self.unsur_dinamis.append(
                        (medan, nama_g, "geser",
                         unsur.get("layar", 0), unsur))
                if unsur.get("suara_global"):
                    nama_g = unsur["suara_global"]
                    if nama_g not in self.nilai or \
                            self.nilai[nama_g]["jenis"] != "teks":
                        raise ValueError(
                            "Baris %d: suara %r harus global "
                            "teks yang sudah dibuat."
                            % (unsur["nomor"], nama_g))
                if unsur.get("suara_kecepatan"):
                    nama_g = unsur["suara_kecepatan"]
                    if nama_g not in self.nilai or \
                            self.nilai[nama_g]["jenis"] != "angka":
                        raise ValueError(
                            "Baris %d: kecepatan suara %r "
                            "harus global angka yang sudah "
                            "dibuat." % (unsur["nomor"], nama_g))
                if unsur["jenis"] == "daftarbutir":
                    for butir in unsur["butir"]:
                        if butir["buka"] and butir["buka"] \
                                not in self.indeks_nama_layar:
                            raise ValueError(
                                "Baris %d: layar tujuan %r "
                                "tidak ada."
                                % (butir["nomor"], butir["buka"]))
                        for _, nama_h in butir["aksi"]:
                            periksa_penagan(nama_h,
                                            butir["nomor"])
                if unsur["jenis"] == "pilihfg":
                    medan = "tampil%d" % len(self.unsur_dinamis)
                    unsur["medan"] = medan
                    self.unsur_dinamis.append(
                        (medan, unsur["teks"], "pilihfg",
                         unsur.get("layar", 0), unsur))
                    for pilihan in unsur["pilihan_fg"]:
                        periksa_penagan(pilihan["berubah"],
                                        pilihan["nomor"])
                if not unsur.get("fg"):
                    continue
                label_fg = []
                if unsur["jenis"] in (
                        "bagian", "info", "keadaan", "banner",
                        "kemajuan", "memuat", "bilah",
                        "centangfg", "pilihfg", "isianfg",
                        "tombol", "kosong"):
                    label_fg.append(unsur["teks"])
                if unsur["jenis"] == "kosong" and \
                        unsur.get("label_tombol"):
                    label_fg.append(unsur["label_tombol"])
                if unsur.get("dialog"):
                    # Judul/ya/tidak dialog tepat sekali di
                    # layar, tidak dobel label lain.
                    label_fg += [unsur["dialog"]["judul"],
                                 unsur["dialog"]["ya"],
                                 unsur["dialog"]["tidak"]]
                if unsur["jenis"] == "daftarbutir":
                    for butir in unsur["butir"]:
                        gabung = butir["teks"]
                        if butir["keterangan"]:
                            gabung += ", " + butir["keterangan"]
                        label_fg.append(gabung)
                        # Label klik G1: khusus atau bawaan
                        # sesuai aksi butir, tepat sekali.
                        # Butir buka layar: Buka <judul>.
                        # Butir aksi daftar (memilih contoh,
                        # menyisipkan kata, menerapkan
                        # preset): Pilih <judul>.
                        bawaan_klik = (
                            "Buka " if butir.get("buka")
                            else "Pilih ")
                        butir["label_klik_akhir"] = (
                            butir.get("label_klik")
                            or bawaan_klik + butir["teks"])
                        label_fg.append(
                            butir["label_klik_akhir"])
                        label_fg += [a[0]
                                     for a in butir["aksi"]]
                if unsur["jenis"] == "pilihfg":
                    label_fg += [pl["teks"] for pl in
                                 unsur["pilihan_fg"]]
                for label in label_fg:
                    kunci = label.lower()
                    if kunci in label_terlihat:
                        raise ValueError(
                            "Baris %d: label %r dobel di layar "
                            "ini; setiap label cukup terbaca "
                            "satu kali."
                            % (unsur["nomor"], label))
                    label_terlihat[kunci] = label
        if "utama" in self.fungsi:
            masukan_u, hasil_u = self.fungsi["utama"]
            if masukan_u or hasil_u not in ("angka", "kosong"):
                raise ValueError(
                    "Fungsi utama tanpa masukan dan "
                    "menghasilkan angka atau kosong.")

        nomor_ketuk = 0
        nomor_menu = 0
        for unsur in program.unsur:
            if unsur["jenis"] == "daftarmenu":
                unsur["nomor_menu"] = nomor_menu
                nomor_menu += 1
            elif unsur["ketuk"] or unsur.get("tutup") or \
                    unsur.get("dialog") or \
                    unsur.get("suara_global") or \
                    unsur.get("suara_berhenti") or \
                    unsur["jenis"] in ("centangfg", "kosong"):
                nomor_ketuk += 1
                unsur["nomor_ketuk"] = nomor_ketuk
            if unsur["jenis"] == "daftarbutir":
                unsur["nomor_butir"] = []
                unsur["nomor_aksi"] = []
                for butir in unsur["butir"]:
                    nomor_ketuk += 1
                    unsur["nomor_butir"].append(nomor_ketuk)
                    # Id aksi khusus akses G1 mulai 20001,
                    # bukan id tampilan tombol terlihat.
                    nomor_aksi_butir = []
                    for _ in butir["aksi"]:
                        nomor_aksi_butir.append(
                            20001 + self.jumlah_aksi_akses)
                        self.jumlah_aksi_akses += 1
                    unsur["nomor_aksi"].append(nomor_aksi_butir)
            if unsur["jenis"] == "pilihfg":
                unsur["nomor_pilihan_fg"] = []
                for _ in unsur["pilihan_fg"]:
                    nomor_ketuk += 1
                    unsur["nomor_pilihan_fg"].append(nomor_ketuk)
        nomor_geser = 10000
        for unsur in program.unsur:
            if unsur["jenis"] == "geser":
                nomor_geser += 1
                unsur["nomor_geser"] = nomor_geser
        nomor_pilihan = 0
        for unsur in program.unsur:
            if unsur["jenis"] == "pilih":
                unsur["nomor_pilihan"] = list(range(
                    nomor_pilihan,
                    nomor_pilihan + len(unsur["pilihan"])))
                nomor_pilihan += len(unsur["pilihan"])
        for fungsi in program.fungsi.values():
            for pernyataan in _semua_pernyataan(fungsi["badan"]):
                if pernyataan[0] == "bukalayar" and \
                        pernyataan[1] not in self.indeks_layar:
                    raise ValueError(
                        "Baris %d: layar %r tidak ada."
                        % (pernyataan[2], pernyataan[1]))

    def _kebutuhan_pembantu(self):
        butuh = set()

        # Jenis desimal bisa lahir dari nilai/fungsi/bentuk
        # berjenis desimal tanpa literal/bagi di ungkapan.
        for catatan in self.nilai.values():
            if catatan["jenis"] in ("desimal", "daftardesimal"):
                butuh.add("desimal")
        for masukan_f, hasil_f in self.fungsi.values():
            if hasil_f in ("desimal", "daftardesimal") or \
                    "desimal" in masukan_f or \
                    "daftardesimal" in masukan_f:
                butuh.add("desimal")
        for isi_b in self.bentuk.values():
            for _nama_i, jenis_i in isi_b:
                if jenis_i in ("desimal", "daftardesimal"):
                    butuh.add("desimal")

        def dari_ungkapan(ungkapan):
            if not isinstance(ungkapan, tuple) or not ungkapan:
                return
            if ungkapan[0] in ("desimal", "bagi"):
                butuh.add("desimal")
            if ungkapan[0] == "bagi":
                butuh.add("baginol")
                butuh.add("coba")
                butuh.add("bentuk")
            if ungkapan[0] == "tambah":
                try:
                    if self.jenis_ungkapan(ungkapan, {}) == "teks":
                        butuh.add("gabung")
                except ValueError:
                    butuh.add("gabung")
            if ungkapan[0] in ("samadengan", "tidaksamadengan"):
                butuh.add("equals")
                butuh.add("daftar")
            if ungkapan[0] == "daftar":
                butuh.add("daftar")
            if ungkapan[0] == "punya":
                butuh.add("bentuk")
            if ungkapan[0] == "panggil":
                nama = ungkapan[1]
                if nama in self.bentuk:
                    butuh.add("bentuk")
                if nama in ("simpanData", "bacaData", "adaData",
                            "hapusData", "kunciData"):
                    butuh.add("simpan")
                    butuh.add("daftar")
                    butuh.add("gabung")
                    butuh.add("coba")
                    butuh.add("bentuk")
                if nama in ("ambilTeks", "ambilTeksAman",
                            "kirimTeksAman", "ambilByteAman"):
                    butuh.add("jaringan")
                    butuh.add("daftar")
                    butuh.add("coba")
                    butuh.add("bentuk")
                    butuh.add("gabung")
                if nama in FUNGSI_BYTE:
                    butuh.add("byte")
                    butuh.add("coba")
                    butuh.add("bentuk")
                    butuh.add("gabung")
                if nama in ("panjang", "hurufBesar", "hurufKecil",
                            "angka"):
                    butuh.add(nama)
                if nama in ("sisaBagi", "bagiBulat"):
                    butuh.add("baginol")
                    butuh.add("coba")
                    butuh.add("bentuk")
                if nama in ("tambahKe", "ambil", "ubahIsi",
                            "hapusIsi"):
                    butuh.add("daftar")
                if nama == "teks":
                    butuh.add("angkaKeTeks")
                    butuh.add("benarSalahKeTeks")
                    butuh.add("nilaiKeTeks")
            for bagian in ungkapan[1:]:
                if isinstance(bagian, tuple):
                    dari_ungkapan(bagian)
                elif isinstance(bagian, list):
                    for butir in bagian:
                        dari_ungkapan(butir)

        for nilai in self.program.nilai:
            dari_ungkapan(nilai["ungkapan"])
        if self.program.bentuk:
            butuh.add("bentuk")
        if self.ada_daftar_menu:
            butuh.add("daftar")
        for fungsi in self.program.fungsi.values():
            for pernyataan in _semua_pernyataan(fungsi["badan"]):
                if pernyataan[0] == "untuksetiap":
                    butuh.add("daftar")
                if pernyataan[0] in ("coba", "lempar"):
                    butuh.add("coba")
                    butuh.add("bentuk")
                if pernyataan[0] == "ucapkan":
                    butuh.add("ucapkan")
                    butuh.add("nilaiKeTeks")
                    butuh.add("angkaKeTeks")
                    butuh.add("benarSalahKeTeks")
                for bagian in pernyataan[1:]:
                    if isinstance(bagian, tuple):
                        dari_ungkapan(bagian)
                    elif isinstance(bagian, dict):
                        dari_ungkapan(bagian["ungkapan"])
        return butuh

    # --- pendaftaran metode luar dan kelas ---
    def daftarkan(self):
        p = self.penulis
        luar = [
            (AKTIVITAS, "<init>", (KOSONG, [])),
            (AKTIVITAS, "onCreate", (KOSONG, [BUNDEL])),
            (AKTIVITAS, "setContentView", (KOSONG, [TAMPILAN])),
            (SUSUNAN_TEGAK, "<init>", (KOSONG, [KONTEKS])),
            (SUSUNAN_TEGAK, "setOrientation", (KOSONG, [BILANGAN])),
            (GULIR, "<init>", (KOSONG, [KONTEKS])),
            (GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])),
            (TULISAN, "<init>", (KOSONG, [KONTEKS])),
            (TOMBOL, "<init>", (KOSONG, [KONTEKS])),
            (TULISAN, "setText", (KOSONG, [RANGKAIAN])),
        ]
        if self.ada_ketuk:
            luar += [
                (TAMPILAN, "setOnClickListener",
                 (KOSONG, [PENDENGAR_KETUK])),
                (TAMPILAN, "setId", (KOSONG, [BILANGAN])),
                (TAMPILAN, "getId", (BILANGAN, [])),
            ]
        if self.ada_geser:
            luar += [
                (GESER, "<init>", (KOSONG, [KONTEKS])),
                (GESER, "setMax", (KOSONG, [BILANGAN])),
                (GESER, "setProgress", (KOSONG, [BILANGAN])),
                (GESER, "setOnSeekBarChangeListener",
                 (KOSONG, [PENDENGAR_GESER])),
                (TAMPILAN, "setContentDescription",
                 (KOSONG, [RANGKAIAN])),
                (TAMPILAN, "setStateDescription",
                 (KOSONG, [RANGKAIAN])),
                (TAMPILAN, "setImportantForAccessibility",
                 (KOSONG, [BILANGAN])),
                (TAMPILAN, "setId", (KOSONG, [BILANGAN])),
                (TAMPILAN, "getId", (BILANGAN, [])),
                (BILANGAN_JAVA, "toString",
                 (TEKS_JAVA, [BILANGAN])),
            ]
        if self.ada_rf_pilih:
            luar.append((AKTIVITAS, "onActivityResult",
                         (KOSONG, [BILANGAN, BILANGAN, MAKSUD])))
        if any(u["keterangan"] for u in self.program.unsur):
            luar.append((TAMPILAN, "setContentDescription",
                         (KOSONG, [RANGKAIAN])))
        if any(u["jenis"] == "isian" for u in self.program.unsur):
            luar += [
                (ISIAN, "<init>", (KOSONG, [KONTEKS])),
                (TULISAN, "getText",
                 ("Ljava/lang/CharSequence;", [])),
                (TEKS_JAVA, "valueOf", (TEKS_JAVA, [OBJEK])),
                (TAMPILAN, "setContentDescription",
                 (KOSONG, [RANGKAIAN])),
            ]
        if any(u["jenis"] == "pilih" for u in self.program.unsur):
            luar += [
                (GRUP_PILIHAN, "<init>", (KOSONG, [KONTEKS])),
                (GRUP_PILIHAN, "check", (KOSONG, [BILANGAN])),
                (GRUP_PILIHAN, "getCheckedRadioButtonId",
                 (BILANGAN, [])),
                (TOMBOL_PILIHAN, "<init>", (KOSONG, [KONTEKS])),
                (TAMPILAN, "setId", (KOSONG, [BILANGAN])),
                (TEKS_JAVA, "equals", (BENAR_SALAH, [OBJEK])),
            ]
        if self.perlu_gambar:
            luar.append((AKTIVITAS, "setTitle",
                         (KOSONG, [RANGKAIAN])))
        if self.banyak_layar:
            luar.append((AKTIVITAS, "onBackPressed", (KOSONG, [])))
        if self.ada_daftar_menu:
            luar += [
                (TAMPILAN, "setOnClickListener",
                 (KOSONG, [PENDENGAR_KETUK])),
                (TAMPILAN, "setId", (KOSONG, [BILANGAN])),
                (TAMPILAN, "getId", (BILANGAN, [])),
                (TULISAN, "getText",
                 ("Ljava/lang/CharSequence;", [])),
                (TEKS_JAVA, "valueOf", (TEKS_JAVA, [OBJEK])),
            ]
        if any(u["jenis"] == "centang" for u in self.program.unsur):
            luar += [
                (CENTANG, "<init>", (KOSONG, [KONTEKS])),
                (TOMBOL_CAMPURAN, "setChecked",
                 (KOSONG, [BENAR_SALAH])),
                (TOMBOL_CAMPURAN, "isChecked", (BENAR_SALAH, [])),
            ]
        if self.ada_fg:
            luar += [
                (TAMPILAN, "setOnClickListener",
                 (KOSONG, [PENDENGAR_KETUK])),
                (TAMPILAN, "setId", (KOSONG, [BILANGAN])),
                (TAMPILAN, "getId", (BILANGAN, [])),
                (TAMPILAN, "setContentDescription",
                 (KOSONG, [RANGKAIAN])),
                (TAMPILAN, "setStateDescription",
                 (KOSONG, [RANGKAIAN])),
                (TAMPILAN, "setAccessibilityHeading",
                 (KOSONG, [BENAR_SALAH])),
                (TAMPILAN, "setAccessibilityLiveRegion",
                 (KOSONG, [BILANGAN])),
                (TAMPILAN, "setFocusable", (KOSONG, [BENAR_SALAH])),
                (TAMPILAN, "setBackgroundColor",
                 (KOSONG, [BILANGAN])),
                (TAMPILAN, "setMinimumHeight",
                 (KOSONG, [BILANGAN])),
                (TAMPILAN, "<init>", (KOSONG, [KONTEKS])),
                (TAMPILAN, "setImportantForAccessibility",
                 (KOSONG, [BILANGAN])),
                (TULISAN, "setTextColor", (KOSONG, [BILANGAN])),
                (KONTEKS, "getResources", (SUMBER_DAYA, [])),
                (SUMBER_DAYA, "getConfiguration",
                 (KONFIGURASI, [])),
                (KONTEKS, "getContentResolver",
                 (PENGURAI_ISI, [])),
                (PENGATURAN_GLOBAL, "getFloat",
                 (DESIMAL, [PENGURAI_ISI, TEKS_JAVA, DESIMAL])),
            ]
            p.tambah_medan_luar(KONFIGURASI, "uiMode", BILANGAN)
            p.tambah_string("animator_duration_scale")
            p.tambah_string("transition_animation_scale")
            p.tambah_string("sedang berjalan")
            if any(u["jenis"] in ("kemajuan", "memuat")
                   for u in self.program.unsur):
                luar += [
                    (KEMAJUAN, "<init>", (KOSONG, [KONTEKS])),
                    (KEMAJUAN, "setMax", (KOSONG, [BILANGAN])),
                    (KEMAJUAN, "setProgress",
                     (KOSONG, [BILANGAN])),
                    (KEMAJUAN, "setIndeterminate",
                     (KOSONG, [BENAR_SALAH])),
                ]
            if any(u["jenis"] == "centangfg"
                   for u in self.program.unsur):
                luar += [
                    (CENTANG, "<init>", (KOSONG, [KONTEKS])),
                    (TOMBOL_CAMPURAN, "setChecked",
                     (KOSONG, [BENAR_SALAH])),
                    (TOMBOL_CAMPURAN, "isChecked",
                     (BENAR_SALAH, [])),
                ]
            if any(u["jenis"] == "pilihfg"
                   for u in self.program.unsur):
                luar += [
                    (GRUP_PILIHAN, "<init>", (KOSONG, [KONTEKS])),
                    (GRUP_PILIHAN, "check", (KOSONG, [BILANGAN])),
                    (TOMBOL_PILIHAN, "<init>",
                     (KOSONG, [KONTEKS])),
                    (TOMBOL_CAMPURAN, "setChecked",
                     (KOSONG, [BENAR_SALAH])),
                ]
            if self.ada_isianfg:
                luar += [
                    (ISIAN, "<init>", (KOSONG, [KONTEKS])),
                    (TULISAN, "getText",
                     ("Ljava/lang/CharSequence;", [])),
                    (TEKS_JAVA, "valueOf", (TEKS_JAVA, [OBJEK])),
                    (TEKS_JAVA, "equals", (BENAR_SALAH, [OBJEK])),
                    (TULISAN, "setHint", (KOSONG, [RANGKAIAN])),
                    (TULISAN, "addTextChangedListener",
                     (KOSONG, [PENDENGAR_TEKS])),
                ]
            if self.ada_dialog:
                luar += [
                    (DIALOG_PEMBANGUN, "<init>",
                     (KOSONG, [KONTEKS])),
                    (DIALOG_PEMBANGUN, "setTitle",
                     (DIALOG_PEMBANGUN, [RANGKAIAN])),
                    (DIALOG_PEMBANGUN, "setMessage",
                     (DIALOG_PEMBANGUN, [RANGKAIAN])),
                    (DIALOG_PEMBANGUN, "setPositiveButton",
                     (DIALOG_PEMBANGUN,
                      [RANGKAIAN, PENDENGAR_DIALOG])),
                    (DIALOG_PEMBANGUN, "setNegativeButton",
                     (DIALOG_PEMBANGUN,
                      [RANGKAIAN, PENDENGAR_DIALOG])),
                    (DIALOG_PEMBANGUN, "show",
                     ("Landroid/app/AlertDialog;", [])),
                ]
            if self.ada_suara:
                luar += [
                    (SUARA_SISTEM, "<init>",
                     (KOSONG, [KONTEKS, PENDENGAR_SUARA])),
                    (SUARA_SISTEM, "setLanguage",
                     (BILANGAN, [BAHASA_JAVA])),
                    (SUARA_SISTEM, "setSpeechRate",
                     (BILANGAN, [DESIMAL])),
                    (SUARA_SISTEM, "speak",
                     (BILANGAN,
                      [RANGKAIAN, BILANGAN, BUNDEL, TEKS_JAVA])),
                    (SUARA_SISTEM, "stop", (BILANGAN, [])),
                    (BAHASA_JAVA, "<init>",
                     (KOSONG, [TEKS_JAVA, TEKS_JAVA])),
                    (TEKS_JAVA, "length", (BILANGAN, [])),
                ]
                p.tambah_string("id")
                p.tambah_string("ID")
                p.tambah_string("nusantara-suara")
        if self.ada_ikon_fg:
            # Ikon compound G1 digambar ke Bitmap sendiri
            # (bentuk IKON_BENTUK sama ikon unsur), dipasang
            # kiri label dengan padding, tanpa label sendiri.
            luar += [
                (BITMAP, "createBitmap",
                 (BITMAP, [BILANGAN, BILANGAN, KONFIG_BITMAP])),
                (KANVAS, "<init>", (KOSONG, [BITMAP])),
                (CAT, "<init>", (KOSONG, [BILANGAN])),
                (CAT, "setStyle", (KOSONG, [GAYA_CAT])),
                (CAT, "setStrokeWidth", (KOSONG, [DESIMAL])),
                (CAT, "setColor", (KOSONG, [BILANGAN])),
                (KANVAS, "drawCircle",
                 (KOSONG, [DESIMAL, DESIMAL, DESIMAL, CAT])),
                (KANVAS, "drawLine",
                 (KOSONG, [DESIMAL, DESIMAL, DESIMAL, DESIMAL,
                           CAT])),
                (KANVAS, "drawRect",
                 (KOSONG, [DESIMAL, DESIMAL, DESIMAL, DESIMAL,
                           CAT])),
                (BITMAP_DRAWABLE, "<init>",
                 (KOSONG, [SUMBER_DAYA, BITMAP])),
                (KONTEKS, "getResources", (SUMBER_DAYA, [])),
                (TULISAN, "setCompoundDrawablesWithIntrinsicBounds",
                 (KOSONG, [DRAWABLE, DRAWABLE, DRAWABLE,
                           DRAWABLE])),
                (TULISAN, "setCompoundDrawablePadding",
                 (KOSONG, [BILANGAN])),
            ]
            p.tambah_medan_luar(GAYA_CAT, "STROKE", GAYA_CAT)
            p.tambah_medan_luar(KONFIG_BITMAP, "ARGB_8888",
                                KONFIG_BITMAP)
        if self.ada_daftar_butir:
            # Delegate baris menu G1: peran Button, label
            # klik ACTION_CLICK, aksi khusus maks tiga.
            luar += [
                (TAMPILAN, "setAccessibilityDelegate",
                 (KOSONG, [DELEGATE_AKSES])),
                (DELEGATE_AKSES, "<init>", (KOSONG, [])),
                (DELEGATE_AKSES, "onInitializeAccessibilityNodeInfo",
                 (KOSONG, [TAMPILAN, INFO_AKSES])),
                (DELEGATE_AKSES, "performAccessibilityAction",
                 (BENAR_SALAH, [TAMPILAN, BILANGAN, BUNDEL])),
                (INFO_AKSES, "setClassName",
                 (KOSONG, [RANGKAIAN])),
                (INFO_AKSES, "setClickable",
                 (KOSONG, [BENAR_SALAH])),
                (INFO_AKSES, "addAction", (KOSONG, [AKSI_AKSES])),
                (AKSI_AKSES, "<init>",
                 (KOSONG, [BILANGAN, RANGKAIAN])),
            ]
            p.tambah_string("android.widget.Button")
        if self.ada_gambar_ikon:
            luar += [
                (TAMPILAN, "<init>", (KOSONG, [KONTEKS])),
                (TAMPILAN, "setImportantForAccessibility",
                 (KOSONG, [BILANGAN])),
                (TAMPILAN, "setContentDescription",
                 (KOSONG, [RANGKAIAN])),
                (TAMPILAN, "setMeasuredDimension",
                 (KOSONG, [BILANGAN, BILANGAN])),
                (TAMPILAN, "resolveSize",
                 (BILANGAN, [BILANGAN, BILANGAN])),
                (CAT, "<init>", (KOSONG, [BILANGAN])),
                (CAT, "setStyle", (KOSONG, [GAYA_CAT])),
                (CAT, "setStrokeWidth", (KOSONG, [DESIMAL])),
                (CAT, "setColor", (KOSONG, [BILANGAN])),
                (KANVAS, "drawCircle",
                 (KOSONG, [DESIMAL, DESIMAL, DESIMAL, CAT])),
                (KANVAS, "drawLine",
                 (KOSONG, [DESIMAL, DESIMAL, DESIMAL, DESIMAL,
                           CAT])),
                (KANVAS, "drawRect",
                 (KOSONG, [DESIMAL, DESIMAL, DESIMAL, DESIMAL,
                           CAT])),
            ]
            p.tambah_medan_luar(GAYA_CAT, "STROKE", GAYA_CAT)
        if self.ada_layanan_server:
            luar += [
                (LAYANAN, "<init>", (KOSONG, [])),
                (LAYANAN, "onCreate", (KOSONG, [])),
                (KONTEKS, "getSystemService",
                 (OBJEK, [TEKS_JAVA])),
                (PENGELOLA_PEMBERITAHUAN, "createNotificationChannel",
                 (KOSONG, [SALURAN_PEMBERITAHUAN])),
                (SALURAN_PEMBERITAHUAN, "<init>",
                 (KOSONG, [TEKS_JAVA, RANGKAIAN, BILANGAN])),
                (PEMBANGUN_PEMBERITAHUAN, "<init>",
                 (KOSONG, [KONTEKS, TEKS_JAVA])),
                (PEMBANGUN_PEMBERITAHUAN, "<init>",
                 (KOSONG, [KONTEKS])),
                (PEMBANGUN_PEMBERITAHUAN, "setContentTitle",
                 (PEMBANGUN_PEMBERITAHUAN, [RANGKAIAN])),
                (PEMBANGUN_PEMBERITAHUAN, "setContentText",
                 (PEMBANGUN_PEMBERITAHUAN, [RANGKAIAN])),
                (PEMBANGUN_PEMBERITAHUAN, "setSmallIcon",
                 (PEMBANGUN_PEMBERITAHUAN, [BILANGAN])),
                (PEMBANGUN_PEMBERITAHUAN, "setOngoing",
                 (PEMBANGUN_PEMBERITAHUAN, [BENAR_SALAH])),
                (PEMBANGUN_PEMBERITAHUAN, "build",
                 (PEMBERITAHUAN, [])),
                (LAYANAN, "startForeground",
                 (KOSONG, [BILANGAN, PEMBERITAHUAN, BILANGAN])),
                (LAYANAN, "startForeground",
                 (KOSONG, [BILANGAN, PEMBERITAHUAN])),
            ]
            p.tambah_medan_luar(VERSI_ANDROID, "SDK_INT", BILANGAN)
            for teks_l in ("notification", "server-pla",
                           "Server PLA", "Server PLA hidup",
                           "Menyajikan katalog dan aplikasi PLA."):
                p.tambah_string(teks_l)
        if self.ada_animasi:
            luar += [
                (KONTEKS, "getContentResolver",
                 (PENGURAI_ISI, [])),
                (PENGATURAN_GLOBAL, "getFloat",
                 (DESIMAL, [PENGURAI_ISI, TEKS_JAVA, DESIMAL])),
                (TAMPILAN, "setAlpha", (KOSONG, [DESIMAL])),
                (TAMPILAN, "setTranslationY", (KOSONG, [DESIMAL])),
                (TAMPILAN, "setScaleX", (KOSONG, [DESIMAL])),
                (TAMPILAN, "setScaleY", (KOSONG, [DESIMAL])),
                (TAMPILAN, "animate", (PENGANIMASI, [])),
                (PENGANIMASI, "alpha", (PENGANIMASI, [DESIMAL])),
                (PENGANIMASI, "translationY",
                 (PENGANIMASI, [DESIMAL])),
                (PENGANIMASI, "scaleX", (PENGANIMASI, [DESIMAL])),
                (PENGANIMASI, "scaleY", (PENGANIMASI, [DESIMAL])),
                (PENGANIMASI, "setDuration",
                 (PENGANIMASI, [PANJANG_JAVA])),
                (PENGANIMASI, "start", (KOSONG, [])),
            ]
            p.tambah_string("animator_duration_scale")
        if self.ada_jaringan:
            luar += [
                (UTAS, "<init>", (KOSONG, [PEKERJA])),
                (UTAS, "start", (KOSONG, [])),
                (UTAS, "join", (KOSONG, [])),
                # Tahap 46: batas total ambilTeksAman menunggu
                # utas pekerja paling lama 20000 milidetik.
                (UTAS, "join", (KOSONG, [PANJANG_JAVA])),
                (UTAS, "isAlive", (BENAR_SALAH, [])),
                (URI_JAVA, "<init>", (KOSONG, [TEKS_JAVA])),
                (URI_JAVA, "getScheme", (TEKS_JAVA, [])),
                (URI_JAVA, "getHost", (TEKS_JAVA, [])),
                (URI_JAVA, "getPort", (BILANGAN, [])),
                (URI_JAVA, "getUserInfo", (TEKS_JAVA, [])),
                (URI_JAVA, "getFragment", (TEKS_JAVA, [])),
                (URI_JAVA, "getRawPath", (TEKS_JAVA, [])),
                (URI_JAVA, "getRawQuery", (TEKS_JAVA, [])),
                (URI_JAVA, "resolve", (URI_JAVA, [TEKS_JAVA])),
                (URI_JAVA, "toString", (TEKS_JAVA, [])),
                # Tahap kesembilan: soket TCP ke alamat DNS
                # terperiksa, TLS berlapis di atasnya dengan
                # nama host asli (SNI + verifikasi nama).
                (SOKET, "<init>", (KOSONG, [])),
                (SOKET, "connect",
                 (KOSONG, [ALAMAT_SOKET_INDUK, BILANGAN])),
                (SOKET, "setSoTimeout", (KOSONG, [BILANGAN])),
                (SOKET, "close", (KOSONG, [])),
                (ALAMAT_SOKET, "<init>",
                 (KOSONG, [ALAMAT_INET, BILANGAN])),
                (PABRIK_SSL, "getDefault", (PABRIK_SOKET, [])),
                (PABRIK_SSL, "createSocket",
                 (SOKET, [SOKET, TEKS_JAVA, BILANGAN,
                          BENAR_SALAH])),
                (SOKET_SSL, "getSSLParameters",
                 (PARAMETER_SSL, [])),
                (SOKET_SSL, "setSSLParameters",
                 (KOSONG, [PARAMETER_SSL])),
                (SOKET_SSL, "startHandshake", (KOSONG, [])),
                # Tahap 46: protokol TLS yang dihidupkan hanya
                # TLSv1.3 dan TLSv1.2 (rencana jaRencanaBytecode
                # langkah 4), dipasang sebelum jabat tangan.
                (SOKET_SSL, "setEnabledProtocols",
                 (KOSONG, ["[Ljava/lang/String;"])),
                (SOKET_SSL, "getSession", (SESI_SSL, [])),
                (SOKET_SSL, "getInputStream", (ALIRAN_MASUK, [])),
                (SOKET_SSL, "getOutputStream",
                 (ALIRAN_KELUAR, [])),
                (PARAMETER_SSL, "setServerNames",
                 (KOSONG, [DAFTAR_JAVA_UMUM])),
                (PARAMETER_SSL,
                 "setEndpointIdentificationAlgorithm",
                 (KOSONG, [TEKS_JAVA])),
                (NAMA_SNI, "<init>", (KOSONG, [TEKS_JAVA])),
                (DAFTAR_JAVA, "<init>", (KOSONG, [])),
                (DAFTAR_JAVA, "add", (BENAR_SALAH, [OBJEK])),
                # Tahap 46: daftar tuan disalin dan dibaca
                # persis sebelum DNS/soket.
                (DAFTAR_JAVA, "<init>", (KOSONG, [KOLEKSI])),
                (DAFTAR_JAVA, "size", (BILANGAN, [])),
                (DAFTAR_JAVA, "get", (OBJEK, [BILANGAN])),
                (SAMBUNGAN_HTTPS, "getDefaultHostnameVerifier",
                 (PEMERIKSA_NAMA, [])),
                (PEMERIKSA_NAMA, "verify",
                 (BENAR_SALAH, [TEKS_JAVA, SESI_SSL])),
                (ALIRAN_KELUAR, "write", (KOSONG, [LARIK_BYTE])),
                (ALIRAN_KELUAR, "flush", (KOSONG, [])),
                (ALIRAN_KELUAR, "close", (KOSONG, [])),
                (ALAMAT_INET, "getAllByName",
                 (LARIK_ALAMAT, [TEKS_JAVA])),
                (ALAMAT_INET, "isAnyLocalAddress",
                 (BENAR_SALAH, [])),
                (ALAMAT_INET, "isLoopbackAddress",
                 (BENAR_SALAH, [])),
                (ALAMAT_INET, "isLinkLocalAddress",
                 (BENAR_SALAH, [])),
                (ALAMAT_INET, "isSiteLocalAddress",
                 (BENAR_SALAH, [])),
                (ALAMAT_INET, "isMulticastAddress",
                 (BENAR_SALAH, [])),
                (ALAMAT_INET, "getAddress", (LARIK_BYTE, [])),
                (PENAMPUNG_BYTE, "<init>", (KOSONG, [])),
                (PENAMPUNG_BYTE, "write",
                 (KOSONG, [LARIK_BYTE, BILANGAN, BILANGAN])),
                (PENAMPUNG_BYTE, "write", (KOSONG, [BILANGAN])),
                (PENAMPUNG_BYTE, "size", (BILANGAN, [])),
                (PENAMPUNG_BYTE, "toString",
                 (TEKS_JAVA, [TEKS_JAVA])),
            ] + ([(PENAMPUNG_BYTE, "toByteArray",
                   (LARIK_BYTE, []))]
                 if self.ada_jaringan_baru else []) + [
                (ALIRAN_MASUK, "read", (BILANGAN, [])),
                (ALIRAN_MASUK, "read",
                 (BILANGAN, [LARIK_BYTE, BILANGAN, BILANGAN])),
                (ALIRAN_MASUK, "close", (KOSONG, [])),
                (TEKS_JAVA, "trim", (TEKS_JAVA, [])),
                (TEKS_JAVA, "length", (BILANGAN, [])),
                (TEKS_JAVA, "equalsIgnoreCase",
                 (BENAR_SALAH, [TEKS_JAVA])),
                (TEKS_JAVA, "equals", (BENAR_SALAH, [OBJEK])),
                (TEKS_JAVA, "toLowerCase", (TEKS_JAVA, [])),
                (TEKS_JAVA, "endsWith", (BENAR_SALAH, [TEKS_JAVA])),
                (TEKS_JAVA, "startsWith",
                 (BENAR_SALAH, [TEKS_JAVA])),
                (TEKS_JAVA, "split",
                 ("[Ljava/lang/String;", [TEKS_JAVA])),
                (TEKS_JAVA, "contains",
                 (BENAR_SALAH, [RANGKAIAN])),
                (TEKS_JAVA, "indexOf", (BILANGAN, [TEKS_JAVA])),
                (TEKS_JAVA, "substring",
                 (TEKS_JAVA, [BILANGAN])),
                (TEKS_JAVA, "substring",
                 (TEKS_JAVA, [BILANGAN, BILANGAN])),
                (TEKS_JAVA, "getBytes",
                 (LARIK_BYTE, [TEKS_JAVA])),
                (TEKS_JAVA, "charAt", ("C", [BILANGAN])),
                ("Ljava/lang/Character;", "isDigit",
                 (BENAR_SALAH, ["C"])),
                ("Ljava/lang/Character;", "isWhitespace",
                 (BENAR_SALAH, ["C"])),
                (TEKS_JAVA, "valueOf", (TEKS_JAVA, [OBJEK])),
            ]
            for teks_j in (
                    "https", "localhost", ".local", ".internal",
                    ".home", ".lan", ".intranet", ".corp",
                    "UTF-8", "/", "?", "text/",
                    "application/json", "-", "https://", "\\.",
                    "HTTPS", "HTTP/", ":", " ", "\r",
                    "location", "content-type",
                    "TLSv1.3,TLSv1.2", ",",
                    "content-length", "transfer-encoding",
                    "content-encoding", "chunked", "identity",
                    "GET ", " HTTP/1.1\r\nHost: ",
                    "\r\nAccept: text/plain, application/json"
                    "\r\nAccept-Encoding: identity"
                    "\r\nConnection: close\r\n\r\n",
                    "Alamat jaringan kosong atau terlalu panjang.",
                    "Alamat jaringan mengandung spasi.",
                    "Alamat jaringan harus memakai https.",
                    "Alamat jaringan tidak boleh membawa nama "
                    "pengguna atau kata sandi.",
                    "Alamat jaringan tidak boleh membawa tanda "
                    "pagar.",
                    "Alamat jaringan hanya boleh memakai port 443.",
                    "Nama alamat jaringan tidak terbaca.",
                    "Alamat jaringan lokal tidak boleh diambil.",
                    "Nama alamat jaringan tidak sah.",
                    "Alamat jaringan tidak boleh berupa nomor "
                    "IP mentah.",
                    "Akhiran nama alamat jaringan tidak sah.",
                    "Alamat jaringan menunjuk ke jaringan "
                    "pribadi, jadi ditolak.",
                    "Pengalihan jaringan tidak membawa tujuan.",
                    "Pengalihan jaringan terlalu banyak.",
                    "Tuan alamat tidak ada di daftar tuan yang "
                    "diizinkan.",
                    "Server mengalihkan alamat, dan pengalihan "
                    "ditolak.",
                    "Kepala jawaban server terlalu besar.",
                    "Jaringan melewati batas waktu total 20000 "
                    "milidetik.",
                    "Server menjawab kode ",
                    ".",
                    "Isi jaringan bukan teks.",
                    "Isi jaringan terlalu besar.",
                    "Isi jaringan memakai pengkodean yang belum "
                    "didukung.",
                    "Nama server tidak cocok dengan "
                    "sertifikatnya.",
                    "Balasan jaringan tidak sah.",
                    "Balasan jaringan terputus.",
                    "Server tidak menjawab.",
                    "Server tidak bisa disambung.",
                    "Jaringan gagal: ",
                    "Jaringan gagal tanpa pesan.") + ((
                    "POST ",
                    "\r\nAccept: */*\r\nAccept-Encoding: "
                    "identity\r\nConnection: close\r\n\r\n",
                    "\r\nAccept: text/plain, "
                    "application/json\r\nContent-Type: "
                    "text/plain; charset=utf-8\r\n"
                    "Content-Length: ",
                    "\r\nAccept-Encoding: identity"
                    "\r\nConnection: close\r\n\r\n",
                    "Isi kiriman terlalu besar, paling "
                    "banyak 262144 byte.",
                    "Jaringan melewati batas waktu total "
                    "120000 milidetik.")
                    if self.ada_jaringan_baru else ()):
                p.tambah_string(teks_j)
        if self.ada_byte:
            # Perbandingan byte sama dengan memakai
            # Arrays.equals (isi dibandingkan, bukan alamat).
            luar.append((LARIK_UTIL, "equals",
                         (BENAR_SALAH, [LARIK_BYTE, LARIK_BYTE])))
        # Metode pembantu hanya didaftarkan bila program benar
        # memakainya, supaya DEX program sederhana tetap kecil.
        butuh = self._kebutuhan_pembantu()
        if "byte" in butuh:
            luar += [
                (KONTEKS, "getFilesDir", (BERKAS, [])),
                (BERKAS, "<init>", (KOSONG, [BERKAS, TEKS_JAVA])),
                (BERKAS, "exists", (BENAR_SALAH, [])),
                (BERKAS, "delete", (BENAR_SALAH, [])),
                (BERKAS, "renameTo", (BENAR_SALAH, [BERKAS])),
                (ALIRAN_BERKAS_KELUAR, "<init>",
                 (KOSONG, [BERKAS])),
                (ALIRAN_KELUAR, "write", (KOSONG, [LARIK_BYTE])),
                (ALIRAN_KELUAR, "flush", (KOSONG, [])),
                (ALIRAN_KELUAR, "close", (KOSONG, [])),
                (ALIRAN_BERKAS_MASUK, "<init>",
                 (KOSONG, [BERKAS])),
                (ALIRAN_MASUK, "read", (BILANGAN, [LARIK_BYTE])),
                (ALIRAN_MASUK, "close", (KOSONG, [])),
                (PENAMPUNG_BYTE, "<init>", (KOSONG, [])),
                (PENAMPUNG_BYTE, "write",
                 (KOSONG, [LARIK_BYTE, BILANGAN, BILANGAN])),
                (PENAMPUNG_BYTE, "size", (BILANGAN, [])),
                (PENAMPUNG_BYTE, "toByteArray", (LARIK_BYTE, [])),
                (SISTEM, "arraycopy",
                 (KOSONG, [OBJEK, BILANGAN, OBJEK, BILANGAN,
                           BILANGAN])),
                (LARIK_UTIL, "copyOfRange",
                 (LARIK_BYTE, [LARIK_BYTE, BILANGAN, BILANGAN])),
                (RINGKASAN_PESAN, "getInstance",
                 (RINGKASAN_PESAN, [TEKS_JAVA])),
                (RINGKASAN_PESAN, "digest",
                 (LARIK_BYTE, [LARIK_BYTE])),
                (ADLER32, "<init>", (KOSONG, [])),
                (ADLER32, "update", (KOSONG, [LARIK_BYTE])),
                (ADLER32, "getValue", (PANJANG_JAVA, [])),
                (CRC32, "<init>", (KOSONG, [])),
                (CRC32, "update", (KOSONG, [LARIK_BYTE])),
                (CRC32, "getValue", (PANJANG_JAVA, [])),
                (TEKS_JAVA, "getBytes", (LARIK_BYTE, [TEKS_JAVA])),
                (TEKS_JAVA, "<init>",
                 (KOSONG, [LARIK_BYTE, TEKS_JAVA])),
                (TEKS_JAVA, "length", (BILANGAN, [])),
                (TEKS_JAVA, "charAt", ("C", [BILANGAN])),
                (TEKS_JAVA, "contains", (BENAR_SALAH, [RANGKAIAN])),
                (HURUF, "isLetterOrDigit", (BENAR_SALAH, ["C"])),
                (PEMBANGUN_TEKS, "append",
                 (PEMBANGUN_TEKS, ["C"])),
            ]
            if self.ada_tanda_katalog:
                luar += [
                    (BASE64_JAVA, "getDecoder",
                     (PENGURAI_BASE64, [])),
                    (PENGURAI_BASE64, "decode",
                     (LARIK_BYTE, [TEKS_JAVA])),
                    (SPESIFIKASI_X509, "<init>",
                     (KOSONG, [LARIK_BYTE])),
                    (PABRIK_KUNCI, "getInstance",
                     (PABRIK_KUNCI, [TEKS_JAVA])),
                    (PABRIK_KUNCI, "generatePublic",
                     (KUNCI_UMUM, [SPESIFIKASI_KUNCI])),
                    (TANDA_TANGAN, "getInstance",
                     (TANDA_TANGAN, [TEKS_JAVA])),
                    (TANDA_TANGAN, "initVerify",
                     (KOSONG, [KUNCI_UMUM])),
                    (TANDA_TANGAN, "update",
                     (KOSONG, [LARIK_BYTE])),
                    (TANDA_TANGAN, "verify",
                     (BENAR_SALAH, [LARIK_BYTE])),
                ]
                p.tambah_string("RSA")
                p.tambah_string("SHA256withRSA")
            if self.ada_simpan_data:
                luar += [
                    (BERKAS, "list",
                     ("[Ljava/lang/String;", [])),
                    (BERKAS, "isFile",
                     (BENAR_SALAH, [])),
                    (LARIK_UTIL, "sort",
                     (KOSONG, ["[Ljava/lang/Object;"])),
                    (TEKS_JAVA, "endsWith",
                     (BENAR_SALAH, [TEKS_JAVA])),
                    (TEKS_JAVA, "trim", (TEKS_JAVA, [])),
                    (TEKS_JAVA, "equals",
                     (BENAR_SALAH, [OBJEK])),
                    (BILANGAN_JAVA, "parseInt",
                     (BILANGAN, [TEKS_JAVA])),
                    (BILANGAN_JAVA, "toString",
                     (TEKS_JAVA, [BILANGAN])),
                    (DAFTAR_JAVA, "<init>", (KOSONG, [])),
                    (DAFTAR_JAVA, "add",
                     (BENAR_SALAH, [OBJEK])),
                ]
                p.tambah_string("benar")
                p.tambah_string("salah")
            for teks_b in (
                    "UTF-8", "SHA-256", "SHA-1",
                    "0123456789abcdef", "..", ".sementara",
                    "Nama berkas tidak sah; pakai 1 sampai 64 "
                    "huruf, angka, titik, strip, atau garis "
                    "bawah, tanpa garis miring dan tanpa titik "
                    "ganda.",
                    "Jumlah byte tidak sah; pakai 0 sampai "
                    "67108864.",
                    "Nomor byte di luar isi.",
                    "Nilai byte harus 0 sampai 255.",
                    "Potongan byte di luar isi.",
                    "Byte terlalu besar untuk digabung.",
                    "Teks gagal diubah menjadi byte.",
                    "Byte gagal diubah menjadi teks.",
                    "Sidik byte gagal dibuat.",
                    "Berkas tidak ada: ",
                    "Berkas terlalu besar: ",
                    "Berkas gagal ditulis: ",
                    "Berkas gagal dibaca: "):
                p.tambah_string(teks_b)
        if "gabung" in butuh or "bentuk" in butuh:
            luar += [
                (PEMBANGUN_TEKS, "<init>", (KOSONG, [])),
                (PEMBANGUN_TEKS, "append",
                 (PEMBANGUN_TEKS, [TEKS_JAVA])),
                (PEMBANGUN_TEKS, "append",
                 (PEMBANGUN_TEKS, [BILANGAN])),
                (PEMBANGUN_TEKS, "append",
                 (PEMBANGUN_TEKS, [BENAR_SALAH])),
                (PEMBANGUN_TEKS, "append",
                 (PEMBANGUN_TEKS, [OBJEK])),
                (PEMBANGUN_TEKS, "toString", (TEKS_JAVA, [])),
            ]
        if "bentuk" in butuh:
            luar += [
                (OBJEK_INDUK, "<init>", (KOSONG, [])),
                (OBJEK_UTIL, "equals",
                 (BENAR_SALAH, [OBJEK, OBJEK])),
                (DAFTAR_JAVA, "<init>", (KOSONG, [KOLEKSI])),
            ]
        if "coba" in butuh:
            luar += [
                (KESALAHAN_INDUK, "<init>", (KOSONG, [TEKS_JAVA])),
                (LEMPARAN, "getMessage", (TEKS_JAVA, [])),
            ]
        if "simpan" in butuh:
            luar += [
                (KONTEKS, "getSharedPreferences",
                 (PREFS, [TEKS_JAVA, BILANGAN])),
                (PREFS, "getString",
                 (TEKS_JAVA, [TEKS_JAVA, TEKS_JAVA])),
                (PREFS, "contains", (BENAR_SALAH, [TEKS_JAVA])),
                (PREFS, "edit", (PREFS_EDITOR, [])),
                (PREFS, "getAll", (PETA, [])),
                (PREFS_EDITOR, "putString",
                 (PREFS_EDITOR, [TEKS_JAVA, TEKS_JAVA])),
                (PREFS_EDITOR, "remove",
                 (PREFS_EDITOR, [TEKS_JAVA])),
                (PREFS_EDITOR, "commit", (BENAR_SALAH, [])),
                (PETA, "keySet", (HIMPUNAN, [])),
                (DAFTAR_JAVA, "<init>", (KOSONG, [KOLEKSI])),
                (TEKS_JAVA, "equals", (BENAR_SALAH, [OBJEK])),
                (TEKS_JAVA, "startsWith",
                 (BENAR_SALAH, [TEKS_JAVA])),
                (TEKS_JAVA, "substring",
                 (TEKS_JAVA, [BILANGAN])),
                (TEKS_JAVA, "substring",
                 (TEKS_JAVA, [BILANGAN, BILANGAN])),
                (TEKS_JAVA, "indexOf", (BILANGAN, [TEKS_JAVA])),
                (TEKS_JAVA, "indexOf",
                 (BILANGAN, [TEKS_JAVA, BILANGAN])),
                (TEKS_JAVA, "split",
                 ("[Ljava/lang/String;", [TEKS_JAVA])),
                (TEKS_JAVA, "length", (BILANGAN, [])),
                (BILANGAN_JAVA, "parseInt",
                 (BILANGAN, [TEKS_JAVA])),
                (BILANGAN_JAVA, "toString",
                 (TEKS_JAVA, [BILANGAN])),
                (PENGURUT, "sort", (KOSONG, ["Ljava/util/List;"])),
                ("[Ljava/lang/String;", "clone", (OBJEK, [])),
            ]
            p.tambah_string("nusantara-data")
            for awalan in ("A", "T", "B1", "B0", "D", "N", ";",
                           ":", ",", "1", "0"):
                p.tambah_string(awalan)
        if "desimal" in butuh:
            luar += [
                (DESIMAL_JAVA, "toString", (TEKS_JAVA, [DESIMAL])),
                (DESIMAL_JAVA, "valueOf",
                 (DESIMAL_JAVA, [DESIMAL])),
                (DESIMAL_JAVA, "floatValue", (DESIMAL, [])),
                (DESIMAL_JAVA, "parseFloat",
                 (DESIMAL, [TEKS_JAVA])),
                (TEKS_JAVA, "equals", (BENAR_SALAH, [OBJEK])),
                (TEKS_JAVA, "endsWith",
                 (BENAR_SALAH, [TEKS_JAVA])),
                (TEKS_JAVA, "length", (BILANGAN, [])),
                (TEKS_JAVA, "substring",
                 (TEKS_JAVA, [BILANGAN, BILANGAN])),
                (TEKS_JAVA, "replace",
                 (TEKS_JAVA, [RANGKAIAN, RANGKAIAN])),
                (PEMBANGUN_TEKS, "append",
                 (PEMBANGUN_TEKS, [TEKS_JAVA])),
            ]
            for teks_d in ("Infinity", "-Infinity", "NaN",
                           "tak hingga", "negatif tak hingga",
                           "bukan angka", ".0", ".", ",", "F"):
                p.tambah_string(teks_d)
        if "baginol" in butuh:
            p.tambah_string(
                "Pembagian dengan nol tidak bisa dihitung.")
        if "coba" in butuh:
            p.tambah_string("Kesalahan tanpa pesan.")
            p.tambah_string(
                "Data tersimpan jenisnya berbeda dari cadangan.")
        if "equals" in butuh:
            luar.append((TEKS_JAVA, "equals",
                         (BENAR_SALAH, [OBJEK])))
        if "panjang" in butuh:
            luar.append((TEKS_JAVA, "length", (BILANGAN, [])))
            luar.append((DAFTAR_JAVA, "size", (BILANGAN, [])))
        if "daftar" in butuh:
            luar += [
                (DAFTAR_JAVA, "<init>", (KOSONG, [])),
                (DAFTAR_JAVA, "add", (BENAR_SALAH, [OBJEK])),
                (DAFTAR_JAVA, "get", (OBJEK, [BILANGAN])),
                (DAFTAR_JAVA, "set", (OBJEK, [BILANGAN, OBJEK])),
                (DAFTAR_JAVA, "remove", (OBJEK, [BILANGAN])),
                (DAFTAR_JAVA, "size", (BILANGAN, [])),
                (BILANGAN_JAVA, "valueOf",
                 (BILANGAN_JAVA, [BILANGAN])),
                (BILANGAN_JAVA, "intValue", (BILANGAN, [])),
                (DAFTAR_JAVA, "equals", (BENAR_SALAH, [OBJEK])),
            ]
        if "hurufBesar" in butuh:
            luar.append((TEKS_JAVA, "toUpperCase", (TEKS_JAVA, [])))
        if "hurufKecil" in butuh:
            luar.append((TEKS_JAVA, "toLowerCase", (TEKS_JAVA, [])))
        if "angkaKeTeks" in butuh:
            luar.append((BILANGAN_JAVA, "toString",
                         (TEKS_JAVA, [BILANGAN])))
        if "benarSalahKeTeks" in butuh:
            luar.append((BENAR_SALAH_JAVA, "toString",
                         (TEKS_JAVA, [BENAR_SALAH])))
        if "nilaiKeTeks" in butuh:
            luar.append((TEKS_JAVA, "valueOf", (TEKS_JAVA, [OBJEK])))
        if "angka" in butuh:
            luar.append((BILANGAN_JAVA, "parseInt",
                         (BILANGAN, [TEKS_JAVA])))
        if "ucapkan" in butuh or self.ada_pindah or \
                self.banyak_layar:
            luar += [
                (TOAST, "makeText",
                 (TOAST, [KONTEKS, RANGKAIAN, BILANGAN])),
                (TOAST, "show", (KOSONG, [])),
            ]
        if self.ada_tutup:
            luar.append((AKTIVITAS, "finish", (KOSONG, [])))
        if self.ada_gerbang:
            # u5DaftarkanIzinJalan gerbang per fitur:
            # metode/medan/tipe/string jalur izin saat jalan
            # hanya bila ada fitur bergerbang, dan hanya
            # string izin yang dipakai fitur yang didaftarkan.
            luar += [
                (KONTEKS, "checkSelfPermission",
                 (BILANGAN, [TEKS_JAVA])),
                (AKTIVITAS, "requestPermissions",
                 (KOSONG, ["[Ljava/lang/String;", BILANGAN])),
                (AKTIVITAS, "onRequestPermissionsResult",
                 (KOSONG, [BILANGAN, "[Ljava/lang/String;",
                           "[I"])),
                (TAMPILAN, "announceForAccessibility",
                 (KOSONG, [RANGKAIAN])),
                (TAMPILAN, "setAccessibilityLiveRegion",
                 (KOSONG, [BILANGAN])),
                (TAMPILAN, "setFocusable", (KOSONG, [BENAR_SALAH])),
                (PEMBANGUN_TEKS, "<init>", (KOSONG, [])),
                (PEMBANGUN_TEKS, "append",
                 (PEMBANGUN_TEKS, [TEKS_JAVA])),
                (PEMBANGUN_TEKS, "toString", (TEKS_JAVA, [])),
                (LARIK_UTIL, "copyOf",
                 ("[Ljava/lang/Object;",
                  ["[Ljava/lang/Object;", BILANGAN])),
            ]
            p.tambah_medan_luar(VERSI_ANDROID, "SDK_INT", BILANGAN)
            p.tambah_tipe("[Ljava/lang/String;")
            for teks_izin in (
                    "Izin diperlukan. ",
                    "Ketuk tombol yang sama sekali lagi untuk "
                    "melanjutkan permintaan izin. Abaikan bila "
                    "Anda tidak ingin memberi izin.",
                    "Izin ditolak. ",
                    "Anda dapat mengizinkan nanti di Pengaturan "
                    "aplikasi. Permintaan tidak diulang otomatis; "
                    "ketuk tombol fitur lagi bila ingin mencoba "
                    "lagi.",
                    "Keadaan izin: belum diminta."):
                p.tambah_string(teks_izin)
            for izin in self.izin_fitur:
                for nama_android in IZIN_JALAN_ANDROID[izin["kata"]]:
                    p.tambah_string(nama_android)
                p.tambah_string(_kalimat_alasan_izin(izin))
                p.tambah_string(_kalimat_penolakan_izin(izin))
        if self.ada_runtime:
            luar += _rf_ref_luar(self)
            for teks_rf in _rf_teks(self):
                p.tambah_string(teks_rf)
            for kelas_rf, nama_rf, jenis_rf in _rf_medan_luar(self):
                p.tambah_medan_luar(kelas_rf, nama_rf, jenis_rf)
            for tipe_rf in _rf_tipe(self):
                p.tambah_tipe(tipe_rf)
        for kelas, nama, proto in luar:
            p.tambah_metode_luar(kelas, nama, proto)
        for layar in self.program.layar:
            p.tambah_string(layar["judul"])
        p.tambah_string("")
        if self.ada_daftar_menu:
            p.tambah_string("Daftar masih kosong")
        if self.ada_pindah or self.banyak_layar:
            p.tambah_string("Sudah di layar pertama.")
            p.tambah_string("Tumpukan layar sudah penuh.")
            p.tambah_string("Layar ini sudah terbuka.")
        for unsur in self.program.unsur:
            if unsur["teks"]:
                p.tambah_string(unsur["teks"])
            if unsur["keterangan"]:
                p.tambah_string(unsur["keterangan"])
            for pilihan in unsur.get("pilihan", []):
                p.tambah_string(pilihan)
            for butir in unsur.get("butir", []):
                gabung = butir["teks"]
                if butir["keterangan"]:
                    gabung += ", " + butir["keterangan"]
                    p.tambah_string(butir["keterangan"])
                p.tambah_string(butir["teks"])
                p.tambah_string(gabung)
                if butir["keadaan"]:
                    p.tambah_string(butir["keadaan"])
                p.tambah_string(
                    butir.get("label_klik_akhir")
                    or butir.get("label_klik")
                    or ("Buka " if butir.get("buka")
                        else "Pilih ") + butir["teks"])
                for label_aksi, _ in butir["aksi"]:
                    p.tambah_string(label_aksi)
            for pilihan in unsur.get("pilihan_fg", []):
                p.tambah_string(pilihan["teks"])
            if unsur.get("dialog"):
                for kunci_d in ("judul", "pesan", "ya", "tidak"):
                    p.tambah_string(unsur["dialog"][kunci_d])
            if unsur["jenis"] == "info":
                p.tambah_string(unsur["nilai"])
                p.tambah_string("%s: %s" % (unsur["teks"],
                                            unsur["nilai"]))
            if unsur["jenis"] == "keadaan":
                if unsur.get("nilai_awal"):
                    p.tambah_string(unsur["nilai_awal"])
                p.tambah_string(unsur["nilai_benar"])
                p.tambah_string(unsur["nilai_salah"])
                p.tambah_string("%s: %s" % (
                    unsur["teks"], unsur["nilai_benar"]))
                p.tambah_string("%s: %s" % (
                    unsur["teks"], unsur["nilai_salah"]))
            if unsur["jenis"] == "banner":
                p.tambah_string(unsur["pesan"])
                p.tambah_string("%s, %s. %s" % (
                    unsur["warna"].upper(), unsur["teks"],
                    unsur["pesan"]))
            if unsur["jenis"] == "kemajuan" and \
                    unsur["persen"] is not None:
                p.tambah_string("%d persen" % unsur["persen"])
            if unsur["jenis"] == "kosong" and \
                    unsur.get("label_tombol"):
                p.tambah_string(unsur["label_tombol"])
            if unsur["jenis"] == "isianfg":
                p.tambah_string(unsur["petunjuk"])
        for teks in _semua_teks_program(self.program):
            p.tambah_string(teks)
        if "bentuk" in butuh:
            for nama_b, isi_b in self.program.bentuk.items():
                p.tambah_string(nama_b + "(")
                for nama_i, _ in isi_b:
                    p.tambah_string(nama_i + "=")
                p.tambah_string(", ")
                p.tambah_string(")")

        medan = [dex.Medan(self.nama_kelas, nama,
                           self.deskriptor(catatan["jenis"]),
                           AKSES_PRIBADI)
                 for nama, catatan in self.nilai.items()]
        kelas_medan = {"isian": ISIAN, "centang": CENTANG,
                       "pilih": GRUP_PILIHAN, "isianfg": ISIAN,
                       "pilihfg": GRUP_PILIHAN, "geser": GESER}
        medan += [dex.Medan(self.nama_kelas, nama,
                            kelas_medan.get(jenis_unsur, TULISAN),
                            AKSES_PRIBADI)
                  for nama, _, jenis_unsur, _, _
                  in self.unsur_dinamis]
        if self.perlu_gambar:
            medan += [dex.Medan(self.nama_kelas, nama, BILANGAN,
                                AKSES_PRIBADI)
                      for nama in ("layarKini", "tumpukanLayar",
                                   "kedalamanLayar")]
        if self.ada_jaringan:
            medan += [dex.Medan(self.nama_kelas, nama, TEKS_JAVA,
                                AKSES_PRIBADI)
                      for nama in ("alamatJaringan",
                                   "hasilJaringan",
                                   "galatJaringan")]
            # Tahap 46: salinan daftar tuan ambilTeksAman
            # (kosong/null berarti pintu lama ambilTeks) dan
            # penampung total byte kepala balasan, karena
            # register ambilLangsung$jaringan sudah penuh.
            medan += [
                dex.Medan(self.nama_kelas, "daftarTuanJaringan",
                          DAFTAR_JAVA, AKSES_PRIBADI),
                dex.Medan(self.nama_kelas, "totalKepalaJaringan",
                          BILANGAN, AKSES_PRIBADI),
            ]
            if self.ada_jaringan_baru:
                # Pilihan 23: cara 0 GET teks lama, 1 GET
                medan += [
                # teks aman, 2 POST teks aman, 3 GET byte
                # aman; batas isi jawaban per cara.
                dex.Medan(self.nama_kelas, "caraJaringan",
                          BILANGAN, AKSES_PRIBADI),
                dex.Medan(self.nama_kelas, "batasIsiJaringan",
                          BILANGAN, AKSES_PRIBADI),
                dex.Medan(self.nama_kelas, "isiKirimJaringan",
                          TEKS_JAVA, AKSES_PRIBADI),
                dex.Medan(self.nama_kelas, "hasilByteJaringan",
                          LARIK_BYTE, AKSES_PRIBADI),
                ]

        if self.ada_fg:
            medan += [
                dex.Medan(self.nama_kelas, "ketukan", BILANGAN,
                          AKSES_PRIBADI),
                dex.Medan(self.nama_kelas, "gelapFg",
                          BENAR_SALAH, AKSES_PRIBADI),
            ]
            if self.ada_dialog:
                medan.append(dex.Medan(
                    self.nama_kelas, "dialogKini", BILANGAN,
                    AKSES_PRIBADI))
            if self.ada_suara:
                medan += [
                    dex.Medan(self.nama_kelas, "mesinSuara",
                              SUARA_SISTEM, AKSES_PRIBADI),
                    dex.Medan(self.nama_kelas, "teksSuaraTunda",
                              TEKS_JAVA, AKSES_PRIBADI),
                    dex.Medan(self.nama_kelas,
                              "kecepatanSuaraTunda", BILANGAN,
                              AKSES_PRIBADI),
                ]
            if self.ada_isianfg:
                medan.append(dex.Medan(
                    self.nama_kelas, "segarIsian", BENAR_SALAH,
                    AKSES_PRIBADI))
            for unsur in self.program.unsur:
                if unsur["jenis"] == "pilihfg":
                    medan.append(dex.Medan(
                        self.nama_kelas,
                        "pilihanKini" + unsur["medan"], BILANGAN,
                        AKSES_PRIBADI))
                if unsur["jenis"] == "centangfg":
                    medan.append(dex.Medan(
                        self.nama_kelas,
                        "centangKini%d" % unsur["nomor_ketuk"],
                        BENAR_SALAH, AKSES_PRIBADI))
        if self.ada_gerbang:
            medan += [
                dex.Medan(self.nama_kelas, "izinTahap", BILANGAN,
                          AKSES_PRIBADI),
                dex.Medan(self.nama_kelas, "izinPenangan", BILANGAN,
                          AKSES_PRIBADI),
                dex.Medan(self.nama_kelas, "izinMasukan", BILANGAN,
                          AKSES_PRIBADI),
                dex.Medan(self.nama_kelas, "statusTeks", TULISAN,
                          AKSES_PRIBADI),
            ]
        pembuat = dex.Metode(self.nama_kelas, "<init>", (KOSONG, []),
                             AKSES_UMUM | AKSES_PEMBUAT)
        # izinTerpenuhi(fitur)/mintaIzinJalan(fitur, masukan)
        # private langsung dan onRequestPermissionsResult
        # public maya, sama gerbang per fitur gabungan4.
        langsung = [pembuat]
        if self.ada_gerbang:
            langsung += [
                dex.Metode(self.nama_kelas, "izinTerpenuhi",
                           (BENAR_SALAH, [BILANGAN]),
                           AKSES_PRIBADI),
                dex.Metode(self.nama_kelas, "mintaIzinJalan",
                           (BENAR_SALAH, [BILANGAN, BILANGAN]),
                           AKSES_PRIBADI),
            ]
        maya = [dex.Metode(self.nama_kelas, "onCreate",
                           (KOSONG, [BUNDEL]), AKSES_TERLINDUNG)]
        if self.ada_runtime:
            maya += [
                dex.Metode(self.nama_kelas, "onResume",
                           (KOSONG, []), AKSES_TERLINDUNG),
                dex.Metode(self.nama_kelas, "onPause",
                           (KOSONG, []), AKSES_TERLINDUNG),
                dex.Metode(self.nama_kelas, "onDestroy",
                           (KOSONG, []), AKSES_TERLINDUNG),
            ]
        if self.ada_gerbang:
            maya.append(dex.Metode(
                self.nama_kelas, "onRequestPermissionsResult",
                (KOSONG, [BILANGAN, "[Ljava/lang/String;", "[I"]),
                AKSES_UMUM))
        self.metode_on_click = None
        if self.ada_ketuk:
            # Disimpan terpisah: kamus self.metode berkunci nama
            # saja, onClick dialog (overload) akan menimpa
            # onClick View di kamus dan kodenya salah alamat,
            # menyisakan onClick View tanpa kode (ditolak
            # dexdump resmi: has no code).
            self.metode_on_click = dex.Metode(
                self.nama_kelas, "onClick", (KOSONG, [TAMPILAN]),
                AKSES_UMUM)
            maya.append(self.metode_on_click)
        if self.ada_geser:
            maya += [
                dex.Metode(self.nama_kelas, "onProgressChanged",
                           (KOSONG, [GESER, BILANGAN,
                                     BENAR_SALAH]), AKSES_UMUM),
                dex.Metode(self.nama_kelas, "onStartTrackingTouch",
                           (KOSONG, [GESER]), AKSES_UMUM),
                dex.Metode(self.nama_kelas, "onStopTrackingTouch",
                           (KOSONG, [GESER]), AKSES_UMUM),
            ]
        if self.ada_rf_pilih:
            maya.append(dex.Metode(
                self.nama_kelas, "onActivityResult",
                (KOSONG, [BILANGAN, BILANGAN, MAKSUD]),
                AKSES_TERLINDUNG))
        if self.unsur_dinamis or self.ada_daftar_menu or \
                self.ada_fg:
            maya.append(dex.Metode(
                self.nama_kelas, "segarkanTampilan", (KOSONG, []),
                AKSES_PRIBADI))
        if self.ada_daftar_butir:
            maya.append(dex.Metode(
                self.nama_kelas, "aksiAkses",
                (BENAR_SALAH, [BILANGAN]), AKSES_UMUM))
        if self.ada_ikon_fg:
            maya.append(dex.Metode(
                self.nama_kelas, "ikonDrawableFg",
                (DRAWABLE, [BILANGAN]), AKSES_PRIBADI))
        self.metode_dialog = None
        if self.ada_dialog:
            # onClick dialog overload nama sama dengan
            # onClick tombol; disimpan terpisah dari kamus
            # metode yang berkunci nama saja.
            self.metode_dialog = dex.Metode(
                self.nama_kelas,
                "tanganiDialog" if self.pakai_delegate_dialog
                else "onClick",
                (KOSONG, [DIALOG_ANTARMUKA, BILANGAN]),
                AKSES_UMUM)
            maya.append(self.metode_dialog)
        if self.ada_suara:
            maya.append(dex.Metode(
                self.nama_kelas, "onInit",
                (KOSONG, [BILANGAN]), AKSES_UMUM))
            maya.append(dex.Metode(
                self.nama_kelas, "bicaraFg",
                (KOSONG, [TEKS_JAVA, BILANGAN]), AKSES_PRIBADI))
        if self.ada_isianfg:
            maya += [
                dex.Metode(
                    self.nama_kelas, "beforeTextChanged",
                    (KOSONG, [RANGKAIAN, BILANGAN, BILANGAN,
                              BILANGAN]), AKSES_UMUM),
                dex.Metode(
                    self.nama_kelas, "onTextChanged",
                    (KOSONG, [RANGKAIAN, BILANGAN, BILANGAN,
                              BILANGAN]), AKSES_UMUM),
                dex.Metode(
                    self.nama_kelas, "afterTextChanged",
                    (KOSONG, [TEKS_SUNTING]), AKSES_UMUM),
            ]
        if self.perlu_gambar:
            maya.append(dex.Metode(
                self.nama_kelas, "gambarLayar",
                (KOSONG, [BILANGAN]), AKSES_PRIBADI))
        if self.banyak_layar:
            maya += [
                dex.Metode(self.nama_kelas, "bukaLayar",
                           (KOSONG, [BILANGAN]), AKSES_PRIBADI),
                dex.Metode(self.nama_kelas, "tutupLayar",
                           (KOSONG, []), AKSES_PRIBADI),
                dex.Metode(self.nama_kelas, "onBackPressed",
                           (KOSONG, []), AKSES_UMUM),
            ]
        for nama in self.program.urutan_fungsi:
            masukan, hasil = self.fungsi[nama]
            maya.append(dex.Metode(
                self.nama_kelas, nama,
                (self.deskriptor(hasil),
                 [self.deskriptor(j) for j in masukan]),
                AKSES_PRIBADI))
        if self.ada_animasi:
            maya.append(dex.Metode(
                self.nama_kelas, "animasiUnsur$animasi",
                (KOSONG, [TAMPILAN, BILANGAN]), AKSES_PRIBADI))
        if self.ada_jaringan:
            # Metode $jaringan umum tetap maya: privat di
            # daftar virtual ditolak verifikator ART dan
            # ambilTeks dipanggil lintas kelas, jadi bukan
            # privat langsung. Invoke-virtual tetap sah.
            maya += [
                dex.Metode(self.nama_kelas, "run", (KOSONG, []),
                           AKSES_UMUM),
                dex.Metode(self.nama_kelas,
                           "ambilTeks$jaringan",
                           (TEKS_JAVA, [TEKS_JAVA]),
                           AKSES_UMUM),
                dex.Metode(self.nama_kelas,
                           "ambilTeksAman$jaringan",
                           (TEKS_JAVA, [TEKS_JAVA, DAFTAR_JAVA]),
                           AKSES_UMUM),
            ]
            if self.ada_jaringan_baru:
                maya += [
                dex.Metode(self.nama_kelas,
                           "kirimTeksAman$jaringan",
                           (TEKS_JAVA, [TEKS_JAVA, TEKS_JAVA,
                                        DAFTAR_JAVA]),
                           AKSES_UMUM),
                dex.Metode(self.nama_kelas,
                           "ambilByteAman$jaringan",
                           (LARIK_BYTE, [TEKS_JAVA,
                                         DAFTAR_JAVA]),
                           AKSES_UMUM),
                ]
            maya += [
                # Masukan kedua ambilLangsung: daftar tuan
                # ambilTeksAman, atau kosong (null) untuk pintu
                # lama ambilTeks yang perilakunya tidak berubah.
                dex.Metode(self.nama_kelas,
                           "ambilLangsung$jaringan",
                           (TEKS_JAVA, [TEKS_JAVA, DAFTAR_JAVA]),
                           AKSES_UMUM),
                dex.Metode(self.nama_kelas,
                           "periksaDaftarTuan$jaringan",
                           (BENAR_SALAH, [TEKS_JAVA, DAFTAR_JAVA]),
                           AKSES_UMUM),
                dex.Metode(self.nama_kelas,
                           "periksaAlamat$jaringan",
                           (URI_JAVA, [TEKS_JAVA]),
                           AKSES_UMUM),
                dex.Metode(self.nama_kelas,
                           "alamatTerlarang$jaringan",
                           (BENAR_SALAH, [ALAMAT_INET]),
                           AKSES_UMUM),
                dex.Metode(self.nama_kelas,
                           "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA]), AKSES_UMUM),
                dex.Metode(self.nama_kelas,
                           "sambungTls$jaringan",
                           (SOKET_SSL, [TEKS_JAVA, LARIK_ALAMAT]),
                           AKSES_UMUM),
                dex.Metode(self.nama_kelas,
                           "bacaBaris$jaringan",
                           (TEKS_JAVA, [ALIRAN_MASUK]),
                           AKSES_UMUM),
                dex.Metode(self.nama_kelas,
                           "bacaTepat$jaringan",
                           (KOSONG, [ALIRAN_MASUK,
                                     PENAMPUNG_BYTE, BILANGAN]),
                           AKSES_UMUM),
            ]
        if "desimal" in butuh:
            langsung.append(dex.Metode(
                self.nama_kelas, "desimalKeTeks$bagi",
                (TEKS_JAVA, [DESIMAL]),
                AKSES_PRIBADI | AKSES_STATIS))
        self.metode = {m.nama: m for m in langsung[1:] + maya}
        self.pembuat = pembuat
        if "simpan" in butuh:
            pembantu = [
                ("prefs$simpan", (PREFS, [])),
                ("simpanTeks$simpan",
                 (BENAR_SALAH, [TEKS_JAVA, TEKS_JAVA])),
                ("bacaTeks$simpan", (TEKS_JAVA, [TEKS_JAVA])),
                ("kodeDaftarTeks$simpan",
                 (TEKS_JAVA, [DAFTAR_JAVA])),
                ("bacaDaftarTeks$simpan",
                 (DAFTAR_JAVA, [TEKS_JAVA])),
                ("kodeDaftarAngka$simpan",
                 (TEKS_JAVA, [DAFTAR_JAVA])),
                ("bacaDaftarAngka$simpan",
                 (DAFTAR_JAVA, [TEKS_JAVA])),
                ("kunci$simpan", (DAFTAR_JAVA, [TEKS_JAVA])),
            ]
            for nama_m, proto_m in pembantu:
                metode_m = dex.Metode(
                    self.nama_kelas, nama_m, proto_m, AKSES_PRIBADI)
                maya.append(metode_m)
                self.metode[nama_m] = metode_m
        if "byte" in butuh:
            pembantu_byte = [
                ("lemparByte$byte", (KOSONG, [TEKS_JAVA])),
                ("periksaNamaBerkas$byte", (KOSONG, [TEKS_JAVA])),
                ("berkasPribadi$byte", (BERKAS, [TEKS_JAVA])),
                ("buatByte$byte", (LARIK_BYTE, [BILANGAN])),
                ("ambilByte$byte",
                 (BILANGAN, [LARIK_BYTE, BILANGAN])),
                ("ubahByte$byte",
                 (KOSONG, [LARIK_BYTE, BILANGAN, BILANGAN])),
                ("gabungByte$byte",
                 (LARIK_BYTE, [LARIK_BYTE, LARIK_BYTE])),
                ("potongByte$byte",
                 (LARIK_BYTE, [LARIK_BYTE, BILANGAN, BILANGAN])),
                ("teksByte$byte", (LARIK_BYTE, [TEKS_JAVA])),
                ("byteTeks$byte", (TEKS_JAVA, [LARIK_BYTE])),
                ("ringkasan$byte",
                 (TEKS_JAVA, [LARIK_BYTE, TEKS_JAVA])),
                ("tulisBerkas$byte",
                 (BENAR_SALAH, [TEKS_JAVA, LARIK_BYTE])),
                ("bacaBerkas$byte", (LARIK_BYTE, [TEKS_JAVA])),
                ("adaBerkas$byte", (BENAR_SALAH, [TEKS_JAVA])),
                ("hapusBerkas$byte", (BENAR_SALAH, [TEKS_JAVA])),
                ("simpanTeksAtomik$byte",
                 (BENAR_SALAH, [TEKS_JAVA, TEKS_JAVA])),
                ("bacaTeks$byte", (TEKS_JAVA, [TEKS_JAVA])),
            ]
            if self.ada_tanda_katalog:
                pembantu_byte += [
                    ("periksaTandaKatalog$byte",
                     (BENAR_SALAH,
                      [TEKS_JAVA, TEKS_JAVA, TEKS_JAVA])),
                ]
            if self.ada_simpan_data:
                pembantu_byte += [
                    ("daftarBerkas$byte",
                     (DAFTAR_JAVA, [])),
                    ("simpanAngka$byte",
                     (BENAR_SALAH,
                      [TEKS_JAVA, BILANGAN])),
                    ("bacaAngka$byte",
                     (BILANGAN,
                      [TEKS_JAVA, BILANGAN])),
                    ("simpanBenar$byte",
                     (BENAR_SALAH,
                      [TEKS_JAVA, BENAR_SALAH])),
                    ("bacaBenar$byte",
                     (BENAR_SALAH,
                      [TEKS_JAVA, BENAR_SALAH])),
                ]
            for nama_m, proto_m in pembantu_byte:
                metode_m = dex.Metode(
                    self.nama_kelas, nama_m, proto_m, AKSES_PRIBADI)
                maya.append(metode_m)
                self.metode[nama_m] = metode_m
        p.tambah_kelas(dex.Kelas(
            self.nama_kelas, AKTIVITAS, AKSES_UMUM, langsung, maya,
            medan_contoh=medan,
            antarmuka=(
                ([PENDENGAR_KETUK]
                 if self.ada_ketuk or self.ada_daftar_menu
                 else [])
                + []
                + ([PENDENGAR_SUARA] if self.ada_suara
                   else [])
                + ([PENDENGAR_TEKS] if self.ada_isianfg
                   else [])
                + ([self.kelas_pemilik]
                   if self.ada_daftar_butir else [])
                + ([PENDENGAR_GESER] if self.ada_geser
                   else [])
                + ([PENDENGAR_DIALOG]
                   if self.ada_dialog
                   and not self.pakai_delegate_dialog
                   else [])
                + ([PEKERJA] if self.ada_jaringan else []))))
        if self.pakai_delegate_dialog:
            buat_dialog = dex.Metode(
                self.kelas_penanggap_dialog, "<init>",
                (KOSONG, [self.nama_kelas]),
                AKSES_UMUM | AKSES_PEMBUAT)
            klik_dialog = dex.Metode(
                self.kelas_penanggap_dialog, "onClick",
                (KOSONG, [DIALOG_ANTARMUKA, BILANGAN]),
                AKSES_UMUM)
            self.metode_penanggap_dialog = (
                buat_dialog, klik_dialog)
            p.tambah_kelas(dex.Kelas(
                self.kelas_penanggap_dialog, OBJEK_INDUK,
                AKSES_UMUM, [buat_dialog], [klik_dialog],
                medan_contoh=[dex.Medan(
                    self.kelas_penanggap_dialog, "pemilik",
                    self.nama_kelas, AKSES_PRIBADI)],
                antarmuka=[PENDENGAR_DIALOG]))
            p.tambah_tipe(self.kelas_penanggap_dialog)
            p.tambah_metode_luar(
                self.kelas_penanggap_dialog, "<init>",
                (KOSONG, [self.nama_kelas]))
            p.tambah_metode_luar(
                self.nama_kelas, "tanganiDialog",
                (KOSONG, [DIALOG_ANTARMUKA, BILANGAN]))
        if self.ada_daftar_butir:
            # AksesPemilik: antarmuka pemilik baris menu;
            # AksesBaris: delegate per butir G1.
            p.tambah_kelas(dex.Kelas(
                self.kelas_pemilik, OBJEK_INDUK,
                AKSES_UMUM | 0x0200 | 0x0400, [],
                [dex.Metode(self.kelas_pemilik, "aksiAkses",
                            (BENAR_SALAH, [BILANGAN]),
                            AKSES_UMUM | 0x0400)]))
            buat_akses = dex.Metode(
                self.kelas_akses, "<init>",
                (KOSONG, [self.kelas_pemilik, TEKS_JAVA]),
                AKSES_UMUM | AKSES_PEMBUAT)
            maya_akses = [
                dex.Metode(
                    self.kelas_akses,
                    "onInitializeAccessibilityNodeInfo",
                    (KOSONG, [TAMPILAN, INFO_AKSES]),
                    AKSES_UMUM),
                dex.Metode(
                    self.kelas_akses,
                    "performAccessibilityAction",
                    (BENAR_SALAH, [TAMPILAN, BILANGAN, BUNDEL]),
                    AKSES_UMUM),
            ]
            self.metode_akses = (buat_akses, maya_akses)
            p.tambah_kelas(dex.Kelas(
                self.kelas_akses, DELEGATE_AKSES, AKSES_UMUM,
                [buat_akses], maya_akses,
                medan_contoh=[
                    dex.Medan(self.kelas_akses, "pemilik",
                              self.kelas_pemilik, AKSES_PRIBADI),
                    dex.Medan(self.kelas_akses, "labelKlik",
                              TEKS_JAVA, AKSES_PRIBADI),
                    dex.Medan(self.kelas_akses, "aksiId",
                              BILANGAN, AKSES_UMUM),
                    dex.Medan(self.kelas_akses, "aksiLabel",
                              TEKS_JAVA, AKSES_UMUM),
                    dex.Medan(self.kelas_akses, "aksiId2",
                              BILANGAN, AKSES_UMUM),
                    dex.Medan(self.kelas_akses, "aksiLabel2",
                              TEKS_JAVA, AKSES_UMUM),
                    dex.Medan(self.kelas_akses, "aksiId3",
                              BILANGAN, AKSES_UMUM),
                    dex.Medan(self.kelas_akses, "aksiLabel3",
                              TEKS_JAVA, AKSES_UMUM)]))
        if self.ada_gambar_ikon:
            buat_ikon = dex.Metode(
                self.kelas_ikon, "<init>",
                (KOSONG, [KONTEKS, BILANGAN]),
                AKSES_UMUM | AKSES_PEMBUAT)
            maya_ikon = [
                dex.Metode(self.kelas_ikon, "onMeasure",
                           (KOSONG, [BILANGAN, BILANGAN]),
                           AKSES_TERLINDUNG),
                dex.Metode(self.kelas_ikon, "onDraw",
                           (KOSONG, [KANVAS]),
                           AKSES_TERLINDUNG),
            ]
            self.metode_ikon = (buat_ikon, maya_ikon)
            p.tambah_kelas(dex.Kelas(
                self.kelas_ikon, TAMPILAN, AKSES_UMUM,
                [buat_ikon], maya_ikon,
                medan_contoh=[
                    dex.Medan(self.kelas_ikon, "nomorIkon",
                              BILANGAN, AKSES_PRIBADI),
                    dex.Medan(self.kelas_ikon, "catIkon", CAT,
                              AKSES_PRIBADI)]))
        if self.ada_layanan_server:
            buat_layanan = dex.Metode(
                self.kelas_layanan, "<init>", (KOSONG, []),
                AKSES_UMUM | AKSES_PEMBUAT)
            maya_layanan = [
                dex.Metode(self.kelas_layanan, "onCreate",
                           (KOSONG, []), AKSES_UMUM),
                dex.Metode(self.kelas_layanan, "onStartCommand",
                           (BILANGAN, [MAKSUD, BILANGAN, BILANGAN]),
                           AKSES_UMUM),
                dex.Metode(self.kelas_layanan, "onBind",
                           (IKATAN, [MAKSUD]), AKSES_UMUM),
            ]
            self.metode_layanan = (buat_layanan, maya_layanan)
            p.tambah_kelas(dex.Kelas(
                self.kelas_layanan, LAYANAN, AKSES_UMUM,
                [buat_layanan], maya_layanan))
        # Kelas bentuk program dan Kesalahan.
        self.metode_bentuk = {}
        nama_kelas_bentuk = list(self.program.urutan_bentuk)
        if "coba" in butuh and "Kesalahan" not in nama_kelas_bentuk:
            nama_kelas_bentuk.append("Kesalahan")
        for nama_b in nama_kelas_bentuk:
            isi_b = self.bentuk[nama_b]
            kelas_b = self.kelas_bentuk(nama_b)
            medan_b = [dex.Medan(kelas_b, nama_i,
                                 self.deskriptor(jenis_i),
                                 AKSES_UMUM)
                       for nama_i, jenis_i in isi_b]
            if nama_b == "Kesalahan":
                proto_buat = (KOSONG, [TEKS_JAVA, BILANGAN])
                induk_b = KESALAHAN_INDUK
            else:
                proto_buat = (KOSONG, [])
                induk_b = OBJEK_INDUK
            buat_b = dex.Metode(kelas_b, "<init>", proto_buat,
                                AKSES_UMUM | AKSES_PEMBUAT)
            maya_b = []
            if nama_b != "Kesalahan":
                maya_b = [
                    dex.Metode(kelas_b, "equals",
                               (BENAR_SALAH, [OBJEK]), AKSES_UMUM),
                    dex.Metode(kelas_b, "toString",
                               (TEKS_JAVA, []), AKSES_UMUM),
                ]
            self.metode_bentuk[nama_b] = (buat_b, maya_b)
            p.tambah_kelas(dex.Kelas(
                kelas_b, induk_b, AKSES_UMUM, [buat_b], maya_b,
                medan_contoh=medan_b))
        if self.ada_runtime:
            _rf_daftarkan_kelas(self)


def _semua_pernyataan(badan):
    for pernyataan in badan:
        yield pernyataan
        if pernyataan[0] == "jika":
            yield from _semua_pernyataan(pernyataan[2])
            yield from _semua_pernyataan(pernyataan[3])
        elif pernyataan[0] in ("ulangikali", "ulangiselama"):
            yield from _semua_pernyataan(pernyataan[2])
        elif pernyataan[0] == "untuksetiap":
            yield from _semua_pernyataan(pernyataan[3])
        elif pernyataan[0] == "coba":
            yield from _semua_pernyataan(pernyataan[1])
            yield from _semua_pernyataan(pernyataan[3])


def _semua_teks_program(program):
    teks = []

    def dari_ungkapan(ungkapan):
        if ungkapan[0] == "teks":
            teks.append(ungkapan[1])
        for bagian in ungkapan[1:]:
            if isinstance(bagian, tuple):
                dari_ungkapan(bagian)
            elif isinstance(bagian, list):
                for butir in bagian:
                    dari_ungkapan(butir)

    for nilai in program.nilai:
        dari_ungkapan(nilai["ungkapan"])
    for fungsi in program.fungsi.values():
        for pernyataan in _semua_pernyataan(fungsi["badan"]):
            for bagian in pernyataan[1:]:
                if isinstance(bagian, dict):
                    dari_ungkapan(bagian["ungkapan"])
                elif isinstance(bagian, tuple) and bagian and \
                        isinstance(bagian[0], str):
                    dari_ungkapan(bagian)
    return teks


class Bingkai:
    """Satu metode yang sedang dibangkitkan: register lokal,
    register sementara sesudahnya, lalu this dan masukan."""

    # Enam register sementara bawaan; fungsi pengguna dicoba
    # delapan lebih dulu karena ungkapan byte bersarang
    # seperti adler32Byte (potongByte b 13 112) di dalam
    # rantai tambah teks butuh lebih dari enam, lalu mundur
    # ke enam bila lokalnya banyak (lihat _isi_fungsi).
    JUMLAH_SEMENTARA = 6

    def __init__(self, penyusun, jumlah_lokal, jumlah_masukan,
                 jenis_hasil="kosong", jumlah_sementara=6):
        self.penyusun = penyusun
        self.p = penyusun.penulis
        self.perakit = Perakit()
        self.lokal = {}
        self.jumlah_lokal = jumlah_lokal
        self.jumlah_sementara = jumlah_sementara
        self.dasar_sementara = jumlah_lokal
        self.register_diri = jumlah_lokal + jumlah_sementara
        self.register_masukan = [self.register_diri + 1 + i
                                 for i in range(jumlah_masukan)]
        self.jumlah_register = (self.register_diri + 1
                                + jumlah_masukan)
        if self.jumlah_register > 16:
            raise ValueError(
                "Fungsi ini terlalu besar untuk penyusun langsung "
                "tahap ini (register melewati 16).")
        self.jenis_hasil = jenis_hasil
        self.baris_kini = 0
        self.lokal_berikutnya = 0
        self.slot_bebas = []
        self.kedalaman_pernyataan = 0
        self.nama_tetap = set()

    def alokasi_slot(self):
        if self.slot_bebas:
            return self.slot_bebas.pop()
        slot = self.lokal_berikutnya
        self.lokal_berikutnya += 1
        if slot >= self.jumlah_lokal:
            raise ValueError("register lokal penuh")
        return slot

    def bebaskan_slot_mati(self, sisa_pernyataan):
        """Slot lokal yang namanya tidak muncul lagi di sisa
        pernyataan tingkat atas boleh dipakai ulang. Perkiraan
        aman: nama yang muncul di mana pun dianggap masih hidup."""
        if self.kedalaman_pernyataan != 0:
            return
        hidup = set()

        def kumpulkan(node):
            if isinstance(node, str):
                hidup.add(node)
            elif isinstance(node, (tuple, list)):
                for bagian in node:
                    kumpulkan(bagian)
            elif isinstance(node, dict):
                for bagian in node.values():
                    kumpulkan(bagian)

        kumpulkan(sisa_pernyataan)
        for nama in list(self.lokal):
            if nama in self.nama_tetap or nama in hidup:
                continue
            slot, _ = self.lokal.pop(nama)
            if slot < self.jumlah_lokal:
                self.slot_bebas.append(slot)

    def sementara(self, geser):
        register = self.dasar_sementara + geser
        if geser >= self.jumlah_sementara:
            raise ValueError(
                "Ungkapan terlalu bertingkat untuk penyusun "
                "langsung tahap ini.")
        return register

    def indeks_metode(self, kelas, nama, proto):
        return self.p.indeks_metode_dari(kelas, nama, proto)

    def indeks_medan(self, nama, jenis):
        return self.p.indeks_medan_dari(
            self.penyusun.nama_kelas, nama,
            self.penyusun.deskriptor(jenis))

    def konversi(self, register, dari, ke):
        """angka <-> desimal di register sama, sama
        bkEmitKonversi: int-to-float 130, float-to-int 135."""
        if dari == ke or not (_numerik(dari) and _numerik(ke)):
            return
        opcode = 0x82 if ke == "desimal" else 0x87
        self.perakit.mentah(struct.pack(
            "<BB", opcode, (register << 4) | register))

    def lempar_pesan(self, pesan, register):
        """Lempar Kesalahan(pesan, baris kini); register
        (objek, pesan, baris) tiga register berbeda yang
        isinya sudah mati. Tidak kembali."""
        r = self.perakit
        objek, reg_pesan, reg_baris = register
        kelas_k = self.penyusun.kelas_bentuk("Kesalahan")
        r.buat_objek(objek, self.p.indeks_tipe_dari(kelas_k))
        r.const_teks(reg_pesan, self.p.indeks_string_dari(pesan))
        r.const_bilangan(reg_baris, self.baris_kini)
        r.panggil(0x70, self.indeks_metode(
            kelas_k, "<init>", (KOSONG, [TEKS_JAVA, BILANGAN])),
            [objek, reg_pesan, reg_baris])
        r.lempar(objek)

    def cek_bagi_nol_desimal(self, kanan, geser, reg_mati):
        """Sama bkEmitCekBagiNolDesimal: cmpl-float pembagi
        lawan 0 (NaN menghasilkan -1, jadi lolos dan hasil
        NaN, persis bk), nol melempar Kesalahan bernomor
        baris. reg_mati register ketiga lempar yang isinya
        mati bila melempar."""
        r = self.perakit
        scratch = self.sementara(geser)
        r.const_desimal(scratch, 0.0)
        r.hitung(0x2D, scratch, kanan, scratch)
        label_aman = r.label_baru()
        r.lompat_jika_nol(0x39, scratch, label_aman)
        self.lempar_pesan(
            "Pembagian dengan nol tidak bisa dihitung.",
            (scratch, kanan, reg_mati))
        r.tandai(label_aman)

    def cek_bagi_nol_angka(self, kanan, register):
        """Sama bkEmitCekBagiNolAngka untuk sisaBagi angka."""
        r = self.perakit
        label_aman = r.label_baru()
        r.lompat_jika_nol(0x39, kanan, label_aman)
        self.lempar_pesan(
            "Pembagian dengan nol tidak bisa dihitung.",
            register)
        r.tandai(label_aman)

    def desimal_ke_teks(self, register, tujuan):
        r = self.perakit
        r.panggil(0x71, self.indeks_metode(
            self.penyusun.nama_kelas, "desimalKeTeks$bagi",
            (TEKS_JAVA, [DESIMAL])), [register])
        r.hasil_panggilan(tujuan, objek=True)

    # --- ungkapan: hasil masuk register tujuan ---
    def nilai_ungkapan(self, ungkapan, tujuan, geser=0):
        jenis_node = ungkapan[0]
        r = self.perakit
        if jenis_node == "angka":
            r.const_bilangan(tujuan, ungkapan[1])
            return "angka"
        if jenis_node == "desimal":
            r.const_desimal(tujuan, ungkapan[1])
            return "desimal"
        if jenis_node == "benarsalah":
            r.const_bilangan(tujuan, ungkapan[1])
            return "benarsalah"
        if jenis_node == "teks":
            r.const_teks(tujuan,
                         self.p.indeks_string_dari(ungkapan[1]))
            return "teks"
        if jenis_node == "nama":
            nama = ungkapan[1]
            if nama in self.lokal:
                register, jenis = self.lokal[nama]
                r.pindah(tujuan, register, objek=_objek(jenis))
                return jenis
            jenis = self.penyusun.nilai[nama]["jenis"]
            r.ambil_medan(tujuan, self.register_diri,
                          self.indeks_medan(nama, jenis), jenis)
            return jenis
        if jenis_node == "negatif":
            jenis_nilai = self.nilai_ungkapan(
                ungkapan[1], tujuan, geser)
            if jenis_nilai == "desimal":
                r.mentah(struct.pack(
                    "<BB", 0x7F, (tujuan << 4) | tujuan))
            else:
                nol = self.sementara(geser)
                r.const_bilangan(nol, 0)
                r.hitung(0x91, tujuan, nol, tujuan)
            return jenis_nilai
        if jenis_node == "bukan":
            self.nilai_ungkapan(ungkapan[1], tujuan, geser)
            satu = self.sementara(geser)
            r.const_bilangan(satu, 1)
            r.hitung(0x97, tujuan, tujuan, satu)
            return "benarsalah"
        if jenis_node in ("dan", "atau"):
            self.nilai_ungkapan(ungkapan[1], tujuan, geser)
            akhir = r.label_baru()
            # dan: salah di kiri langsung selesai; atau: benar
            # di kiri langsung selesai.
            r.lompat_jika_nol(
                0x38 if jenis_node == "dan" else 0x39, tujuan, akhir)
            self.nilai_ungkapan(ungkapan[2], tujuan, geser)
            r.tandai(akhir)
            return "benarsalah"
        if jenis_node in ("samadengan", "tidaksamadengan",
                          "lebihdari", "kurangdari"):
            return self._nilai_banding(ungkapan, tujuan, geser)
        if jenis_node == "tambah":
            jenis_kiri = self.penyusun.jenis_ungkapan(
                ungkapan[1], self.lokal)
            jenis_kanan = self.penyusun.jenis_ungkapan(
                ungkapan[2], self.lokal)
            if jenis_kiri == "teks" or jenis_kanan == "teks":
                return self._nilai_gabung_teks(
                    ungkapan, tujuan, geser, jenis_kiri, jenis_kanan)
            kanan = self.sementara(geser)
            self.nilai_ungkapan(ungkapan[1], tujuan, geser + 1)
            self.nilai_ungkapan(ungkapan[2], kanan, geser + 1)
            if "desimal" in (jenis_kiri, jenis_kanan):
                self.konversi(tujuan, jenis_kiri, "desimal")
                self.konversi(kanan, jenis_kanan, "desimal")
                r.hitung(0xA6, tujuan, tujuan, kanan)
                return "desimal"
            r.hitung(0x90, tujuan, tujuan, kanan)
            return "angka"
        if jenis_node in ("kurang", "kali", "bagi"):
            jenis_kiri = self.penyusun.jenis_ungkapan(
                ungkapan[1], self.lokal)
            jenis_kanan = self.penyusun.jenis_ungkapan(
                ungkapan[2], self.lokal)
            kanan = self.sementara(geser)
            self.nilai_ungkapan(ungkapan[1], tujuan, geser + 1)
            self.nilai_ungkapan(ungkapan[2], kanan, geser + 1)
            if jenis_node == "bagi" or "desimal" in (
                    jenis_kiri, jenis_kanan):
                # bkBangkitHitungan: naikkan kedua sisi ke
                # desimal, cek pembagi nol, hitung float.
                self.konversi(tujuan, jenis_kiri, "desimal")
                self.konversi(kanan, jenis_kanan, "desimal")
                if jenis_node == "bagi":
                    self.cek_bagi_nol_desimal(
                        kanan, geser + 1, tujuan)
                opcode_f = {"kurang": 0xA7, "kali": 0xA8,
                            "bagi": 0xA9}[jenis_node]
                r.hitung(opcode_f, tujuan, tujuan, kanan)
                return "desimal"
            opcode = {"kurang": 0x91, "kali": 0x92}[jenis_node]
            r.hitung(opcode, tujuan, tujuan, kanan)
            return "angka"
        if jenis_node == "daftar":
            r.buat_objek(tujuan,
                         self.p.indeks_tipe_dari(DAFTAR_JAVA))
            r.panggil(0x70, self.indeks_metode(
                DAFTAR_JAVA, "<init>", (KOSONG, [])), [tujuan])
            jenis_daftar = self.penyusun.jenis_ungkapan(
                ungkapan, self.lokal)
            for isi in ungkapan[1]:
                register = self.sementara(geser)
                jenis_isi = self.nilai_ungkapan(
                    isi, register, geser + 1)
                if _adalah_daftar(jenis_daftar):
                    self.konversi(register, jenis_isi,
                                  _jenis_isi(jenis_daftar))
                    jenis_isi = _jenis_isi(jenis_daftar)
                if jenis_isi == "angka":
                    r.panggil(0x71, self.indeks_metode(
                        BILANGAN_JAVA, "valueOf",
                        (BILANGAN_JAVA, [BILANGAN])), [register])
                    r.hasil_panggilan(register, objek=True)
                elif jenis_isi == "desimal":
                    r.panggil(0x71, self.indeks_metode(
                        DESIMAL_JAVA, "valueOf",
                        (DESIMAL_JAVA, [DESIMAL])), [register])
                    r.hasil_panggilan(register, objek=True)
                r.panggil(0x6E, self.indeks_metode(
                    DAFTAR_JAVA, "add", (BENAR_SALAH, [OBJEK])),
                    [tujuan, register])
                r.hasil_panggilan(register)
            return self.penyusun.jenis_ungkapan(ungkapan, self.lokal)
        if jenis_node == "punya":
            jenis_pemilik = self.penyusun.jenis_ungkapan(
                ungkapan[1], self.lokal)
            nama_b = jenis_pemilik.split(":", 1)[1]
            jenis_isi = dict(self.penyusun.bentuk[nama_b])[
                ungkapan[2]]
            self.nilai_ungkapan(ungkapan[1], tujuan, geser)
            if nama_b == "Kesalahan":
                # Soft-fail ART: register tangkap bertipe
                # Throwable, iget medan Kesalahan wajib
                # didahului check-cast.
                r.cek_jenis(tujuan, self.p.indeks_tipe_dari(
                    self.penyusun.kelas_bentuk(nama_b)))
            indeks = self.p.indeks_medan_dari(
                self.penyusun.kelas_bentuk(nama_b), ungkapan[2],
                self.penyusun.deskriptor(jenis_isi))
            r.ambil_medan(tujuan, tujuan, indeks, jenis_isi)
            return jenis_isi
        if jenis_node == "panggil":
            return self._nilai_panggilan(ungkapan, tujuan, geser)
        raise ValueError("Ungkapan tidak dikenal: %r" % (ungkapan,))

    def _nilai_banding(self, ungkapan, tujuan, geser):
        r = self.perakit
        jenis_kiri = self.penyusun.jenis_ungkapan(
            ungkapan[1], self.lokal)
        kanan = self.sementara(geser)
        self.nilai_ungkapan(ungkapan[1], tujuan, geser + 1)
        self.nilai_ungkapan(ungkapan[2], kanan, geser + 1)
        benar = r.label_baru()
        akhir = r.label_baru()
        if ungkapan[0] in ("samadengan", "tidaksamadengan") and \
                jenis_kiri == "byte":
            r.panggil(0x71, self.indeks_metode(
                LARIK_UTIL, "equals",
                (BENAR_SALAH, [LARIK_BYTE, LARIK_BYTE])),
                [tujuan, kanan])
            r.hasil_panggilan(tujuan)
            if ungkapan[0] == "tidaksamadengan":
                r.const_bilangan(kanan, 1)
                r.hitung(0x97, tujuan, tujuan, kanan)
            return "benarsalah"
        if ungkapan[0] in ("samadengan", "tidaksamadengan") and \
                _objek(jenis_kiri):
            kelas_sama = self.penyusun.deskriptor(jenis_kiri)
            r.panggil(0x6E, self.indeks_metode(
                kelas_sama, "equals", (BENAR_SALAH, [OBJEK])),
                [tujuan, kanan])
            r.hasil_panggilan(tujuan)
            if ungkapan[0] == "tidaksamadengan":
                r.const_bilangan(kanan, 1)
                r.hitung(0x97, tujuan, tujuan, kanan)
            return "benarsalah"
        jenis_kanan = self.penyusun.jenis_ungkapan(
            ungkapan[2], self.lokal)
        if _numerik(jenis_kiri) and _numerik(jenis_kanan) and \
                "desimal" in (jenis_kiri, jenis_kanan):
            # bkBangkitBanding: cmpl-float lalu lompat nol.
            self.konversi(tujuan, jenis_kiri, "desimal")
            self.konversi(kanan, jenis_kanan, "desimal")
            banding = self.sementara(geser + 1)
            r.hitung(0x2D, banding, tujuan, kanan)
            opcode_z = {"samadengan": 0x38,
                        "tidaksamadengan": 0x39,
                        "lebihdari": 0x3C,
                        "kurangdari": 0x3A}[ungkapan[0]]
            r.lompat_jika_nol(opcode_z, banding, benar)
            r.const_bilangan(tujuan, 0)
            r.lompat(akhir)
            r.tandai(benar)
            r.const_bilangan(tujuan, 1)
            r.tandai(akhir)
            return "benarsalah"
        opcode = {"samadengan": 0x32, "tidaksamadengan": 0x33,
                  "lebihdari": 0x36,
                  "kurangdari": 0x34}[ungkapan[0]]
        r.lompat_jika(opcode, tujuan, kanan, benar)
        r.const_bilangan(tujuan, 0)
        r.lompat(akhir)
        r.tandai(benar)
        r.const_bilangan(tujuan, 1)
        r.tandai(akhir)
        return "benarsalah"

    def _nilai_gabung_teks(self, ungkapan, tujuan, geser,
                           jenis_kiri, jenis_kanan):
        # Ratakan rantai tambah menjadi satu StringBuilder:
        # "a" tambah x tambah "b" tambah y tidak bertingkat
        # registernya dan bytecode-nya lebih kecil.
        r = self.perakit
        bagian = []

        def kumpulkan(node):
            if node[0] == "tambah" and self.penyusun.jenis_ungkapan(
                    node, self.lokal) == "teks":
                kumpulkan(node[1])
                kumpulkan(node[2])
            else:
                bagian.append(node)

        kumpulkan(ungkapan)
        pembangun = self.sementara(geser)
        nilai_register = self.sementara(geser + 1)
        r.buat_objek(pembangun, self.p.indeks_tipe_dari(PEMBANGUN_TEKS))
        r.panggil(0x70, self.indeks_metode(
            PEMBANGUN_TEKS, "<init>", (KOSONG, [])), [pembangun])
        for node in bagian:
            jenis = self.penyusun.jenis_ungkapan(node, self.lokal)
            self.nilai_ungkapan(node, nilai_register, geser + 2)
            if jenis == "desimal":
                self.desimal_ke_teks(nilai_register,
                                     nilai_register)
                jenis = "teks"
            desk = self.penyusun.deskriptor(jenis)
            if _objek(jenis) and jenis != "teks":
                desk = OBJEK
            r.panggil(0x6E, self.indeks_metode(
                PEMBANGUN_TEKS, "append",
                (PEMBANGUN_TEKS, [desk])),
                [pembangun, nilai_register])
        r.panggil(0x6E, self.indeks_metode(
            PEMBANGUN_TEKS, "toString", (TEKS_JAVA, [])), [pembangun])
        r.hasil_panggilan(tujuan, objek=True)
        return "teks"

    def _nilai_panggilan(self, ungkapan, tujuan, geser):
        r = self.perakit
        nama, masukan = ungkapan[1], ungkapan[2]
        if nama in self.penyusun.bentuk:
            kelas_b = self.penyusun.kelas_bentuk(nama)
            r.buat_objek(tujuan, self.p.indeks_tipe_dari(kelas_b))
            if nama == "Kesalahan":
                reg_pesan = self.sementara(geser)
                reg_baris = self.sementara(geser + 1)
                self.nilai_ungkapan(masukan[0], reg_pesan, geser + 2)
                self.nilai_ungkapan(masukan[1], reg_baris, geser + 2)
                r.panggil(0x70, self.indeks_metode(
                    kelas_b, "<init>",
                    (KOSONG, [TEKS_JAVA, BILANGAN])),
                    [tujuan, reg_pesan, reg_baris])
                return "bentuk:Kesalahan"
            r.panggil(0x70, self.indeks_metode(
                kelas_b, "<init>", (KOSONG, [])), [tujuan])
            for nilai, (nama_i, jenis_i) in zip(
                    masukan, self.penyusun.bentuk[nama]):
                register = self.sementara(geser)
                jenis_nilai_i = self.nilai_ungkapan(
                    nilai, register, geser + 1)
                self.konversi(register, jenis_nilai_i, jenis_i)
                if _adalah_daftar(jenis_i):
                    salinan = self.sementara(geser + 1)
                    r.buat_objek(salinan,
                                 self.p.indeks_tipe_dari(DAFTAR_JAVA))
                    r.panggil(0x70, self.indeks_metode(
                        DAFTAR_JAVA, "<init>", (KOSONG, [KOLEKSI])),
                        [salinan, register])
                    register = salinan
                indeks = self.p.indeks_medan_dari(
                    kelas_b, nama_i,
                    self.penyusun.deskriptor(jenis_i))
                r.simpan_medan(register, tujuan, indeks, jenis_i)
            return "bentuk:" + nama
        if nama in ("simpanData", "bacaData", "adaData",
                    "hapusData", "kunciData"):
            return self._nilai_simpan(ungkapan, tujuan, geser)
        if nama == "ambilTeks":
            register = self.sementara(geser)
            self.nilai_ungkapan(masukan[0], register, geser + 1)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "ambilTeks$jaringan",
                (TEKS_JAVA, [TEKS_JAVA])),
                [self.register_diri, register])
            r.hasil_panggilan(tujuan, objek=True)
            return "teks"
        if nama == "ambilTeksAman":
            # Tahap 46: alamat + daftar tuan persis; daftar
            # disalin di ambilTeksAman$jaringan sebelum utas
            # pekerja jalan, jadi perubahan daftar sesudah
            # panggilan tidak mengubah kebijakan yang berjalan.
            reg_alamat = self.sementara(geser)
            reg_daftar = self.sementara(geser + 1)
            self.nilai_ungkapan(masukan[0], reg_alamat, geser + 2)
            self.nilai_ungkapan(masukan[1], reg_daftar, geser + 2)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "ambilTeksAman$jaringan",
                (TEKS_JAVA, [TEKS_JAVA, DAFTAR_JAVA])),
                [self.register_diri, reg_alamat, reg_daftar])
            r.hasil_panggilan(tujuan, objek=True)
            return "teks"
        if nama == "kirimTeksAman":
            # POST aman: alamat, isi, daftar tuan persis.
            reg_alamat = self.sementara(geser)
            reg_isi = self.sementara(geser + 1)
            reg_daftar = self.sementara(geser + 2)
            self.nilai_ungkapan(masukan[0], reg_alamat,
                                geser + 3)
            self.nilai_ungkapan(masukan[1], reg_isi, geser + 3)
            self.nilai_ungkapan(masukan[2], reg_daftar,
                                geser + 3)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas,
                "kirimTeksAman$jaringan",
                (TEKS_JAVA, [TEKS_JAVA, TEKS_JAVA,
                             DAFTAR_JAVA])),
                [self.register_diri, reg_alamat, reg_isi,
                 reg_daftar])
            r.hasil_panggilan(tujuan, objek=True)
            return "teks"
        if nama == "ambilByteAman":
            reg_alamat = self.sementara(geser)
            reg_daftar = self.sementara(geser + 1)
            self.nilai_ungkapan(masukan[0], reg_alamat,
                                geser + 2)
            self.nilai_ungkapan(masukan[1], reg_daftar,
                                geser + 2)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas,
                "ambilByteAman$jaringan",
                (LARIK_BYTE, [TEKS_JAVA, DAFTAR_JAVA])),
                [self.register_diri, reg_alamat, reg_daftar])
            r.hasil_panggilan(tujuan, objek=True)
            return "byte"
        if nama in FUNGSI_BYTE:
            return self._nilai_byte(ungkapan, tujuan, geser)
        if nama in FUNGSI_BIT:
            # Seperti tambah: kiri langsung ke tujuan, kanan
            # satu register sementara, supaya ungkapan bit
            # bersarang (danBit (geserKananLogis x 8) 255)
            # tidak kehabisan register sementara.
            if nama == "bukanBit":
                self.nilai_ungkapan(masukan[0], tujuan, geser)
                # not-int 0x7C format 12x.
                r.mentah(struct.pack(
                    "<BB", 0x7C, (tujuan << 4) | tujuan))
                return "angka"
            kanan = self.sementara(geser)
            self.nilai_ungkapan(masukan[0], tujuan, geser + 1)
            self.nilai_ungkapan(masukan[1], kanan, geser + 1)
            opcode_bit = {"danBit": 0x95, "atauBit": 0x96,
                          "xorBit": 0x97, "geserKiri": 0x98,
                          "geserKanan": 0x99,
                          "geserKananLogis": 0x9A}[nama]
            r.hitung(opcode_bit, tujuan, tujuan, kanan)
            return "angka"
        register_masukan = []
        jenis_masukan_nilai = []
        for i, nilai in enumerate(masukan):
            register = self.sementara(geser + i)
            jenis_masukan_nilai.append(self.nilai_ungkapan(
                nilai, register, geser + i + 1))
            register_masukan.append(register)
        self._jenis_masukan = jenis_masukan_nilai
        if nama in RF_PINTU:
            # Pintu frasa inti: pasang konteks layar dulu,
            # lalu pintu RuntimeFrasa tanpa masukan. Konteks
            # statis dipakai penanggap latar kamera dan
            # bluetooth yang tidak membawa Activity.
            r.panggil(0x71, self.indeks_metode(
                self.penyusun.kelas_runtime, "pasangKonteks",
                (KOSONG, [KONTEKS])), [self.register_diri])
            r.panggil(0x71, self.indeks_metode(
                self.penyusun.kelas_runtime, RF_PINTU[nama],
                (BILANGAN, [])), [])
            r.hasil_panggilan(tujuan)
            return "angka"
        if nama == "putarPCM":
            # Pintu PCM sintesis: konteks layar dulu seperti
            # pintu frasa, lalu RuntimeFrasa.putarPCM(byte,
            # laju) yang menjalankan utas audio rf mode 2.
            r.panggil(0x71, self.indeks_metode(
                self.penyusun.kelas_runtime, "pasangKonteks",
                (KOSONG, [KONTEKS])), [self.register_diri])
            r.panggil(0x71, self.indeks_metode(
                self.penyusun.kelas_runtime, "putarPCM",
                (BILANGAN, [LARIK_BYTE, BILANGAN])),
                register_masukan)
            r.hasil_panggilan(tujuan)
            return "angka"
        if nama in FUNGSI_BAWAAN:
            if nama in ("tambahKe", "ambil", "ubahIsi", "hapusIsi",
                        "panjang"):
                self._jenis_daftar = self.penyusun.jenis_ungkapan(
                    masukan[0], self.lokal)
            if nama == "teks":
                self._jenis_terakhir = \
                    self.penyusun.jenis_ungkapan(masukan[0], self.lokal)
            return self._panggilan_bawaan(
                nama, register_masukan, tujuan, geser)
        jenis_masukan, hasil = self.penyusun.fungsi[nama]
        for register, jenis_nilai_m, jenis_wajib_m in zip(
                register_masukan, jenis_masukan_nilai,
                jenis_masukan):
            self.konversi(register, jenis_nilai_m, jenis_wajib_m)
        proto = (self.penyusun.deskriptor(hasil),
                 [self.penyusun.deskriptor(j)
                  for j in jenis_masukan])
        r.panggil(0x6E, self.indeks_metode(
            self.penyusun.nama_kelas, nama, proto),
            [self.register_diri] + register_masukan)
        if hasil != "kosong":
            r.hasil_panggilan(tujuan, objek=_objek(hasil))
        return hasil

    def _nilai_simpan(self, ungkapan, tujuan, geser):
        r = self.perakit
        nama, masukan = ungkapan[1], ungkapan[2]
        kunci = self.sementara(geser)
        if nama == "kunciData":
            self.nilai_ungkapan(masukan[0], kunci, geser + 1)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "kunci$simpan",
                (DAFTAR_JAVA, [TEKS_JAVA])),
                [self.register_diri, kunci])
            r.hasil_panggilan(tujuan, objek=True)
            return "daftarteks"
        if nama in ("adaData", "hapusData"):
            self.nilai_ungkapan(masukan[0], kunci, geser + 1)
            prefs = self.sementara(geser + 1)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "prefs$simpan",
                (PREFS, [])), [self.register_diri])
            r.hasil_panggilan(prefs, objek=True)
            r.panggil(0x6E, self.indeks_metode(
                PREFS, "contains", (BENAR_SALAH, [TEKS_JAVA])),
                [prefs, kunci])
            r.hasil_panggilan(tujuan)
            if nama == "hapusData":
                editor = self.sementara(geser + 2)
                r.panggil(0x6E, self.indeks_metode(
                    PREFS, "edit", (PREFS_EDITOR, [])), [prefs])
                r.hasil_panggilan(editor, objek=True)
                r.panggil(0x6E, self.indeks_metode(
                    PREFS_EDITOR, "remove",
                    (PREFS_EDITOR, [TEKS_JAVA])), [editor, kunci])
                r.hasil_panggilan(editor, objek=True)
                r.panggil(0x6E, self.indeks_metode(
                    PREFS_EDITOR, "commit", (BENAR_SALAH, [])),
                    [editor])
                r.hasil_panggilan(editor)
            return "benarsalah"
        if nama == "simpanData":
            jenis_nilai = self.penyusun.jenis_ungkapan(
                masukan[1], self.lokal)
            self.nilai_ungkapan(masukan[0], kunci, geser + 1)
            nilai = self.sementara(geser + 1)
            self.nilai_ungkapan(masukan[1], nilai, geser + 2)
            terkode = self.sementara(geser + 2)
            if jenis_nilai in ("daftarteks", "daftarangka"):
                pembantu = "kodeDaftarTeks$simpan" \
                    if jenis_nilai == "daftarteks" \
                    else "kodeDaftarAngka$simpan"
                r.panggil(0x6E, self.indeks_metode(
                    self.penyusun.nama_kelas, pembantu,
                    (TEKS_JAVA, [DAFTAR_JAVA])),
                    [self.register_diri, nilai])
                r.hasil_panggilan(terkode, objek=True)
            elif jenis_nilai == "benarsalah":
                label_benar = r.label_baru()
                label_akhir = r.label_baru()
                r.lompat_jika_nol(0x39, nilai, label_benar)
                r.const_teks(terkode,
                             self.p.indeks_string_dari("B0"))
                r.lompat(label_akhir)
                r.tandai(label_benar)
                r.const_teks(terkode,
                             self.p.indeks_string_dari("B1"))
                r.tandai(label_akhir)
            else:
                pembangun = terkode
                r.buat_objek(pembangun,
                             self.p.indeks_tipe_dari(PEMBANGUN_TEKS))
                r.panggil(0x70, self.indeks_metode(
                    PEMBANGUN_TEKS, "<init>", (KOSONG, [])),
                    [pembangun])
                awalan = {"angka": "A", "desimal": "F"}.get(
                    jenis_nilai, "T")
                potongan = self.sementara(geser + 3)
                r.const_teks(potongan,
                             self.p.indeks_string_dari(awalan))
                r.panggil(0x6E, self.indeks_metode(
                    PEMBANGUN_TEKS, "append",
                    (PEMBANGUN_TEKS, [TEKS_JAVA])),
                    [pembangun, potongan])
                if jenis_nilai == "desimal":
                    r.panggil(0x71, self.indeks_metode(
                        DESIMAL_JAVA, "toString",
                        (TEKS_JAVA, [DESIMAL])), [nilai])
                    r.hasil_panggilan(nilai, objek=True)
                desk = BILANGAN if jenis_nilai == "angka" \
                    else TEKS_JAVA
                r.panggil(0x6E, self.indeks_metode(
                    PEMBANGUN_TEKS, "append",
                    (PEMBANGUN_TEKS, [desk])), [pembangun, nilai])
                r.panggil(0x6E, self.indeks_metode(
                    PEMBANGUN_TEKS, "toString", (TEKS_JAVA, [])),
                    [pembangun])
                r.hasil_panggilan(terkode, objek=True)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "simpanTeks$simpan",
                (BENAR_SALAH, [TEKS_JAVA, TEKS_JAVA])),
                [self.register_diri, kunci, terkode])
            r.hasil_panggilan(tujuan)
            return "benarsalah"
        # bacaData
        jenis_cadangan = self.penyusun.jenis_ungkapan(
            masukan[1], self.lokal)
        cadangan = self.sementara(geser + 1)
        self.nilai_ungkapan(masukan[1], cadangan, geser + 2)
        self.nilai_ungkapan(masukan[0], kunci, geser + 2)
        terkode = self.sementara(geser + 2)
        r.panggil(0x6E, self.indeks_metode(
            self.penyusun.nama_kelas, "bacaTeks$simpan",
            (TEKS_JAVA, [TEKS_JAVA])),
            [self.register_diri, kunci])
        r.hasil_panggilan(terkode, objek=True)
        label_ada = r.label_baru()
        label_akhir = r.label_baru()
        r.lompat_jika_nol(0x39, terkode, label_ada)
        r.pindah(tujuan, cadangan, objek=_objek(jenis_cadangan))
        r.lompat(label_akhir)
        r.tandai(label_ada)
        awalan = {"angka": "A", "desimal": "F", "teks": "T",
                  "benarsalah": "B",
                  "daftarteks": "D",
                  "daftarangka": "N"}[jenis_cadangan]
        cek = self.sementara(geser + 3)
        r.const_teks(cek, self.p.indeks_string_dari(awalan))
        r.panggil(0x6E, self.indeks_metode(
            TEKS_JAVA, "startsWith", (BENAR_SALAH, [TEKS_JAVA])),
            [terkode, cek])
        r.hasil_panggilan(cek)
        label_cocok = r.label_baru()
        r.lompat_jika_nol(0x39, cek, label_cocok)
        kelas_k = self.penyusun.kelas_bentuk("Kesalahan")
        r.buat_objek(cek, self.p.indeks_tipe_dari(kelas_k))
        pesan = self.sementara(geser + 4)
        r.const_teks(pesan, self.p.indeks_string_dari(
            "Data tersimpan jenisnya berbeda dari cadangan."))
        baris_reg = self.sementara(geser + 5)
        r.const_bilangan(baris_reg, 0)
        r.panggil(0x70, self.indeks_metode(
            kelas_k, "<init>", (KOSONG, [TEKS_JAVA, BILANGAN])),
            [cek, pesan, baris_reg])
        r.lempar(cek)
        r.tandai(label_cocok)
        if jenis_cadangan in ("daftarteks", "daftarangka"):
            pembantu = "bacaDaftarTeks$simpan" \
                if jenis_cadangan == "daftarteks" \
                else "bacaDaftarAngka$simpan"
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, pembantu,
                (DAFTAR_JAVA, [TEKS_JAVA])),
                [self.register_diri, terkode])
            r.hasil_panggilan(tujuan, objek=True)
        elif jenis_cadangan == "benarsalah":
            r.const_teks(cek, self.p.indeks_string_dari("B1"))
            r.panggil(0x6E, self.indeks_metode(
                TEKS_JAVA, "equals", (BENAR_SALAH, [OBJEK])),
                [terkode, cek])
            r.hasil_panggilan(tujuan)
        else:
            satu = self.sementara(geser + 3)
            r.const_bilangan(satu, 1)
            r.panggil(0x6E, self.indeks_metode(
                TEKS_JAVA, "substring", (TEKS_JAVA, [BILANGAN])),
                [terkode, satu])
            r.hasil_panggilan(tujuan, objek=True)
            if jenis_cadangan == "angka":
                r.panggil(0x71, self.indeks_metode(
                    BILANGAN_JAVA, "parseInt",
                    (BILANGAN, [TEKS_JAVA])), [tujuan])
                r.hasil_panggilan(tujuan)
            elif jenis_cadangan == "desimal":
                r.panggil(0x71, self.indeks_metode(
                    DESIMAL_JAVA, "parseFloat",
                    (DESIMAL, [TEKS_JAVA])), [tujuan])
                r.hasil_panggilan(tujuan)
        r.tandai(label_akhir)
        return jenis_cadangan

    def _nilai_byte(self, ungkapan, tujuan, geser):
        """Fungsi byte dan berkas biner: sebagian besar lewat
        pembantu $byte supaya pemeriksaan nama berkas, nomor
        byte, dan pengubahan kegagalan mesin menjadi Kesalahan
        Indonesia hanya ditulis sekali di bytecode."""
        r = self.perakit
        nama, masukan = ungkapan[1], ungkapan[2]
        register = []
        for i, nilai in enumerate(masukan):
            reg = self.sementara(geser + i)
            jenis_nilai_b = self.nilai_ungkapan(
                nilai, reg, geser + i + 1)
            jenis_wajib_b = FUNGSI_BAWAAN[nama][0][i]
            self.konversi(reg, jenis_nilai_b, jenis_wajib_b)
            register.append(reg)
        if nama in ("adler32Byte", "crc32Byte"):
            kelas_zip = ADLER32 if nama == "adler32Byte" else CRC32
            objek = self.sementara(geser + 1)
            r.buat_objek(objek, self.p.indeks_tipe_dari(kelas_zip))
            r.panggil(0x70, self.indeks_metode(
                kelas_zip, "<init>", (KOSONG, [])), [objek])
            r.panggil(0x6E, self.indeks_metode(
                kelas_zip, "update", (KOSONG, [LARIK_BYTE])),
                [objek, register[0]])
            r.panggil(0x6E, self.indeks_metode(
                kelas_zip, "getValue", (PANJANG_JAVA, [])),
                [objek])
            panjang = self.sementara(geser + 2)
            r.hasil_panggilan(panjang, lebar=True)
            r.panjang_ke_bilangan(tujuan, panjang)
            return "angka"
        if nama == "samaBerkas":
            isi_a = self.sementara(geser + 2)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "bacaBerkas$byte",
                (LARIK_BYTE, [TEKS_JAVA])),
                [self.register_diri, register[0]])
            r.hasil_panggilan(isi_a, objek=True)
            isi_b = self.sementara(geser + 3)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "bacaBerkas$byte",
                (LARIK_BYTE, [TEKS_JAVA])),
                [self.register_diri, register[1]])
            r.hasil_panggilan(isi_b, objek=True)
            r.panggil(0x71, self.indeks_metode(
                LARIK_UTIL, "equals",
                (BENAR_SALAH, [LARIK_BYTE, LARIK_BYTE])),
                [isi_a, isi_b])
            r.hasil_panggilan(tujuan)
            return "benarsalah"
        if nama == "pindahBerkas":
            isi = self.sementara(geser + 2)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "bacaBerkas$byte",
                (LARIK_BYTE, [TEKS_JAVA])),
                [self.register_diri, register[0]])
            r.hasil_panggilan(isi, objek=True)
            hasil_salin = self.sementara(geser + 3)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "tulisBerkas$byte",
                (BENAR_SALAH, [TEKS_JAVA, LARIK_BYTE])),
                [self.register_diri, register[1], isi])
            r.hasil_panggilan(hasil_salin)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "hapusBerkas$byte",
                (BENAR_SALAH, [TEKS_JAVA])),
                [self.register_diri, register[0]])
            r.hasil_panggilan(tujuan)
            r.hitung(0x95, tujuan, tujuan, hasil_salin)
            return "benarsalah"
        if nama == "salinBerkas":
            isi = self.sementara(geser + 2)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "bacaBerkas$byte",
                (LARIK_BYTE, [TEKS_JAVA])),
                [self.register_diri, register[0]])
            r.hasil_panggilan(isi, objek=True)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "tulisBerkas$byte",
                (BENAR_SALAH, [TEKS_JAVA, LARIK_BYTE])),
                [self.register_diri, register[1], isi])
            r.hasil_panggilan(tujuan)
            return "benarsalah"
        if nama == "crc32Berkas":
            isi = self.sementara(geser + 1)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "bacaBerkas$byte",
                (LARIK_BYTE, [TEKS_JAVA])),
                [self.register_diri, register[0]])
            r.hasil_panggilan(isi, objek=True)
            objek = self.sementara(geser + 2)
            r.buat_objek(objek, self.p.indeks_tipe_dari(CRC32))
            r.panggil(0x70, self.indeks_metode(
                CRC32, "<init>", (KOSONG, [])), [objek])
            r.panggil(0x6E, self.indeks_metode(
                CRC32, "update", (KOSONG, [LARIK_BYTE])),
                [objek, isi])
            r.panggil(0x6E, self.indeks_metode(
                CRC32, "getValue", (PANJANG_JAVA, [])),
                [objek])
            panjang = self.sementara(geser + 3)
            r.hasil_panggilan(panjang, lebar=True)
            r.panjang_ke_bilangan(tujuan, panjang)
            return "angka"
        if nama == "ukuranBerkas":
            isi = self.sementara(geser + 1)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "bacaBerkas$byte",
                (LARIK_BYTE, [TEKS_JAVA])),
                [self.register_diri, register[0]])
            r.hasil_panggilan(isi, objek=True)
            r.panjang_larik(tujuan, isi)
            return "angka"
        if nama == "sidikBerkas":
            isi = self.sementara(geser + 1)
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "bacaBerkas$byte",
                (LARIK_BYTE, [TEKS_JAVA])),
                [self.register_diri, register[0]])
            r.hasil_panggilan(isi, objek=True)
            algoritma = self.sementara(geser + 2)
            r.const_teks(algoritma, self.p.indeks_string_dari(
                "SHA-256"))
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "ringkasan$byte",
                (TEKS_JAVA, [LARIK_BYTE, TEKS_JAVA])),
                [self.register_diri, isi, algoritma])
            r.hasil_panggilan(tujuan, objek=True)
            return "teks"
        if nama in ("sha256Byte", "sha1Byte"):
            algoritma = self.sementara(geser + 1)
            r.const_teks(algoritma, self.p.indeks_string_dari(
                "SHA-256" if nama == "sha256Byte" else "SHA-1"))
            r.panggil(0x6E, self.indeks_metode(
                self.penyusun.nama_kelas, "ringkasan$byte",
                (TEKS_JAVA, [LARIK_BYTE, TEKS_JAVA])),
                [self.register_diri, register[0], algoritma])
            r.hasil_panggilan(tujuan, objek=True)
            return "teks"
        pembantu = {
            "buatByte": ("buatByte$byte",
                         (LARIK_BYTE, [BILANGAN]), "byte"),
            "ambilByte": ("ambilByte$byte",
                          (BILANGAN, [LARIK_BYTE, BILANGAN]),
                          "angka"),
            "ubahByte": ("ubahByte$byte",
                         (KOSONG, [LARIK_BYTE, BILANGAN,
                                   BILANGAN]), "kosong"),
            "gabungByte": ("gabungByte$byte",
                           (LARIK_BYTE, [LARIK_BYTE, LARIK_BYTE]),
                           "byte"),
            "potongByte": ("potongByte$byte",
                           (LARIK_BYTE, [LARIK_BYTE, BILANGAN,
                                         BILANGAN]), "byte"),
            "teksByte": ("teksByte$byte",
                         (LARIK_BYTE, [TEKS_JAVA]), "byte"),
            "byteTeks": ("byteTeks$byte",
                         (TEKS_JAVA, [LARIK_BYTE]), "teks"),
            "tulisBerkas": ("tulisBerkas$byte",
                            (BENAR_SALAH, [TEKS_JAVA, LARIK_BYTE]),
                            "benarsalah"),
            "bacaBerkas": ("bacaBerkas$byte",
                           (LARIK_BYTE, [TEKS_JAVA]), "byte"),
            "adaBerkas": ("adaBerkas$byte",
                          (BENAR_SALAH, [TEKS_JAVA]),
                          "benarsalah"),
            "hapusBerkas": ("hapusBerkas$byte",
                            (BENAR_SALAH, [TEKS_JAVA]),
                            "benarsalah"),
            "simpanTeksAtomik": (
                "simpanTeksAtomik$byte",
                (BENAR_SALAH, [TEKS_JAVA, TEKS_JAVA]),
                "benarsalah"),
            "bacaTeks": ("bacaTeks$byte",
                         (TEKS_JAVA, [TEKS_JAVA]), "teks"),
            "periksaTandaKatalog": (
                "periksaTandaKatalog$byte",
                (BENAR_SALAH,
                 [TEKS_JAVA, TEKS_JAVA, TEKS_JAVA]),
                "benarsalah"),
            "daftarBerkas": ("daftarBerkas$byte",
                             (DAFTAR_JAVA, []),
                             "daftarteks"),
            "simpanAngka": (
                "simpanAngka$byte",
                (BENAR_SALAH,
                 [TEKS_JAVA, BILANGAN]),
                "benarsalah"),
            "bacaAngka": (
                "bacaAngka$byte",
                (BILANGAN,
                 [TEKS_JAVA, BILANGAN]),
                "angka"),
            "simpanBenar": (
                "simpanBenar$byte",
                (BENAR_SALAH,
                 [TEKS_JAVA, BENAR_SALAH]),
                "benarsalah"),
            "bacaBenar": (
                "bacaBenar$byte",
                (BENAR_SALAH,
                 [TEKS_JAVA, BENAR_SALAH]),
                "benarsalah"),
        }[nama]
        nama_pembantu, proto, hasil = pembantu
        r.panggil(0x6E, self.indeks_metode(
            self.penyusun.nama_kelas, nama_pembantu, proto),
            [self.register_diri] + register)
        if hasil != "kosong":
            r.hasil_panggilan(tujuan, objek=_objek(hasil))
        return hasil

    def _panggilan_bawaan(self, nama, register, tujuan, geser):
        r = self.perakit
        if nama == "panjang":
            if getattr(self, "_jenis_daftar", None) == "byte":
                r.panjang_larik(tujuan, register[0])
                return "angka"
            if getattr(self, "_jenis_daftar", None) in (
                    "daftarteks", "daftarangka",
                    "daftardesimal"):
                r.panggil(0x6E, self.indeks_metode(
                    DAFTAR_JAVA, "size", (BILANGAN, [])), register)
            else:
                r.panggil(0x6E, self.indeks_metode(
                    TEKS_JAVA, "length", (BILANGAN, [])), register)
            r.hasil_panggilan(tujuan)
            return "angka"
        if nama in ("tambahKe", "ambil", "ubahIsi", "hapusIsi"):
            jenis_daftar = self._jenis_daftar
            jenis_isi = _jenis_isi(jenis_daftar)
            bantu = tujuan
            if nama == "tambahKe":
                isi = register[1]
                self.konversi(isi, self._jenis_masukan[1],
                              jenis_isi)
                if jenis_isi == "angka":
                    r.panggil(0x71, self.indeks_metode(
                        BILANGAN_JAVA, "valueOf",
                        (BILANGAN_JAVA, [BILANGAN])), [isi])
                    r.hasil_panggilan(isi, objek=True)
                elif jenis_isi == "desimal":
                    r.panggil(0x71, self.indeks_metode(
                        DESIMAL_JAVA, "valueOf",
                        (DESIMAL_JAVA, [DESIMAL])), [isi])
                    r.hasil_panggilan(isi, objek=True)
                r.panggil(0x6E, self.indeks_metode(
                    DAFTAR_JAVA, "add", (BENAR_SALAH, [OBJEK])),
                    [register[0], isi])
                r.hasil_panggilan(bantu)
                return "kosong"
            # Nomor isi Nusantara mulai 1; nomor desimal
            # dipotong ke angka di batas ini, sama bk.
            self.konversi(register[1], self._jenis_masukan[1],
                          "angka")
            r.const_bilangan(bantu, 1)
            r.hitung(0x91, register[1], register[1], bantu)
            if nama == "ambil":
                r.panggil(0x6E, self.indeks_metode(
                    DAFTAR_JAVA, "get", (OBJEK, [BILANGAN])),
                    [register[0], register[1]])
                r.hasil_panggilan(tujuan, objek=True)
                if jenis_isi == "angka":
                    r.cek_jenis(tujuan, self.p.indeks_tipe_dari(
                        BILANGAN_JAVA))
                    r.panggil(0x6E, self.indeks_metode(
                        BILANGAN_JAVA, "intValue", (BILANGAN, [])),
                        [tujuan])
                    r.hasil_panggilan(tujuan)
                elif jenis_isi == "desimal":
                    r.cek_jenis(tujuan, self.p.indeks_tipe_dari(
                        DESIMAL_JAVA))
                    r.panggil(0x6E, self.indeks_metode(
                        DESIMAL_JAVA, "floatValue", (DESIMAL, [])),
                        [tujuan])
                    r.hasil_panggilan(tujuan)
                else:
                    r.cek_jenis(tujuan, self.p.indeks_tipe_dari(
                        self.penyusun.deskriptor(jenis_isi)))
                return jenis_isi
            if nama == "hapusIsi":
                r.panggil(0x6E, self.indeks_metode(
                    DAFTAR_JAVA, "remove", (OBJEK, [BILANGAN])),
                    [register[0], register[1]])
                r.hasil_panggilan(bantu, objek=True)
                return "kosong"
            isi = register[2]
            self.konversi(isi, self._jenis_masukan[2], jenis_isi)
            if jenis_isi == "angka":
                r.panggil(0x71, self.indeks_metode(
                    BILANGAN_JAVA, "valueOf",
                    (BILANGAN_JAVA, [BILANGAN])), [isi])
                r.hasil_panggilan(isi, objek=True)
            elif jenis_isi == "desimal":
                r.panggil(0x71, self.indeks_metode(
                    DESIMAL_JAVA, "valueOf",
                    (DESIMAL_JAVA, [DESIMAL])), [isi])
                r.hasil_panggilan(isi, objek=True)
            r.panggil(0x6E, self.indeks_metode(
                DAFTAR_JAVA, "set", (OBJEK, [BILANGAN, OBJEK])),
                [register[0], register[1], isi])
            r.hasil_panggilan(bantu, objek=True)
            return "kosong"
        if nama == "sisaBagi":
            # bkBangkitSisaBagi: desimal bila ada sisi
            # desimal (rem-float 170), selain itu rem-int
            # 148; keduanya cek pembagi nol bernomor baris.
            if "desimal" in self._jenis_masukan:
                self.konversi(register[0],
                              self._jenis_masukan[0], "desimal")
                self.konversi(register[1],
                              self._jenis_masukan[1], "desimal")
                self.cek_bagi_nol_desimal(
                    register[1], geser + 2, register[0])
                r.hitung(0xAA, tujuan, register[0], register[1])
                return "desimal"
            self.cek_bagi_nol_angka(
                register[1],
                (tujuan, register[0], register[1]))
            r.hitung(0x94, tujuan, register[0], register[1])
            return "angka"
        if nama == "bagiBulat":
            # bkBangkitBagiBulat: kedua sisi dipotong ke
            # angka (float-to-int 0x87 ke arah nol), cek
            # pembagi nol bernomor baris, lalu div-int
            # 0x93 (147) memotong ke arah nol.
            self.konversi(register[0],
                          self._jenis_masukan[0], "angka")
            self.konversi(register[1],
                          self._jenis_masukan[1], "angka")
            self.cek_bagi_nol_angka(
                register[1],
                (tujuan, register[0], register[1]))
            r.hitung(0x93, tujuan, register[0], register[1])
            return "angka"
        if nama == "mutlak":
            akhir = r.label_baru()
            r.pindah(tujuan, register[0])
            if self._jenis_masukan[0] == "desimal":
                # bkBangkitMutlakNilai desimal.
                scratch = self.sementara(geser + 1)
                r.const_desimal(scratch, 0.0)
                r.hitung(0x2D, scratch, tujuan, scratch)
                r.lompat_jika_nol(0x3B, scratch, akhir)
                r.mentah(struct.pack(
                    "<BB", 0x7F, (tujuan << 4) | tujuan))
                r.tandai(akhir)
                return "desimal"
            r.lompat_jika_nol(0x3C, tujuan, akhir)
            nol = self.sementara(geser + 1)
            r.const_bilangan(nol, 0)
            r.hitung(0x91, tujuan, nol, tujuan)
            r.tandai(akhir)
            return "angka"
        if nama == "teks":
            # Jenis masukan diketahui dari register asal tidak
            # tersimpan; pemanggil menyimpan jenisnya di catatan.
            jenis = self._jenis_terakhir
            if _adalah_daftar(jenis) or \
                    jenis.startswith("bentuk:"):
                r.panggil(0x71, self.indeks_metode(
                    TEKS_JAVA, "valueOf", (TEKS_JAVA, [OBJEK])),
                    register)
                r.hasil_panggilan(tujuan, objek=True)
            elif jenis == "teks":
                r.pindah(tujuan, register[0], objek=True)
            elif jenis == "angka":
                r.panggil(0x71, self.indeks_metode(
                    BILANGAN_JAVA, "toString",
                    (TEKS_JAVA, [BILANGAN])), register)
                r.hasil_panggilan(tujuan, objek=True)
            elif jenis == "desimal":
                self.desimal_ke_teks(register[0], tujuan)
            else:
                r.panggil(0x71, self.indeks_metode(
                    BENAR_SALAH_JAVA, "toString",
                    (TEKS_JAVA, [BENAR_SALAH])), register)
                r.hasil_panggilan(tujuan, objek=True)
            return "teks"
        if nama == "angka":
            r.panggil(0x71, self.indeks_metode(
                BILANGAN_JAVA, "parseInt", (BILANGAN, [TEKS_JAVA])),
                register)
            r.hasil_panggilan(tujuan)
            return "angka"
        if nama in ("hurufBesar", "hurufKecil"):
            metode = "toUpperCase" if nama == "hurufBesar" \
                else "toLowerCase"
            r.panggil(0x6E, self.indeks_metode(
                TEKS_JAVA, metode, (TEKS_JAVA, [])), register)
            r.hasil_panggilan(tujuan, objek=True)
            return "teks"
        raise ValueError("Fungsi bawaan %r belum masuk." % nama)

    # --- pernyataan ---
    def pernyataan(self, daftar):
        for i, butir in enumerate(daftar):
            self.bebaskan_slot_mati(daftar[i:])
            self.kedalaman_pernyataan += 1
            try:
                self._pernyataan(butir)
            finally:
                self.kedalaman_pernyataan -= 1

    def _pernyataan(self, butir):
        r = self.perakit
        jenis = butir[0]
        if jenis == "buat":
            self.baris_kini = butir[1]["nomor"]
        elif isinstance(butir[-1], int):
            self.baris_kini = butir[-1]
        if jenis == "buat":
            nilai = butir[1]
            jenis_nilai = self.penyusun.jenis_ungkapan(
                nilai["ungkapan"], self.lokal)
            if nilai["jenis"] and not (
                    _cocok(nilai["jenis"], jenis_nilai) or
                    (jenis_nilai == "daftarkosong" and
                     _adalah_daftar(nilai["jenis"]))):
                raise ValueError(
                    "Baris %d: nilai %r dinyatakan %s tetapi nilai "
                    "awalnya %s." % (nilai["nomor"], nilai["nama"],
                                     nama_jenis(nilai["jenis"]),
                                     nama_jenis(jenis_nilai)))
            jenis_register = nilai["jenis"] or jenis_nilai
            register = self.alokasi_slot()
            self._siapkan_jenis_bawaan(nilai["ungkapan"])
            self.nilai_ungkapan(nilai["ungkapan"], register)
            self.konversi(register, jenis_nilai, jenis_register)
            self.lokal[nilai["nama"]] = (register, jenis_register)
            return
        if jenis == "ubah":
            _, nama, ungkapan, nomor = butir
            jenis_nilai = self.penyusun.jenis_ungkapan(
                ungkapan, self.lokal)
            tujuan = self.sementara(0)
            self._siapkan_jenis_bawaan(ungkapan)
            self.nilai_ungkapan(ungkapan, tujuan, 1)
            if nama in self.lokal:
                register, jenis_lama = self.lokal[nama]
                if not _cocok(jenis_lama, jenis_nilai):
                    raise ValueError(
                        "Baris %d: nilai %r berjenis %s, tidak bisa "
                        "diubah menjadi %s."
                        % (nomor, nama, nama_jenis(jenis_lama),
                           nama_jenis(jenis_nilai)))
                self.konversi(tujuan, jenis_nilai, jenis_lama)
                r.pindah(register, tujuan,
                         objek=_objek(jenis_lama))
            elif nama in self.penyusun.nilai:
                catatan = self.penyusun.nilai[nama]
                if catatan["tetap"]:
                    raise ValueError(
                        "Baris %d: nilai tetap %r tidak bisa diubah."
                        % (nomor, nama))
                if not _cocok(catatan["jenis"], jenis_nilai):
                    raise ValueError(
                        "Baris %d: nilai %r berjenis %s, tidak bisa "
                        "diubah menjadi %s."
                        % (nomor, nama, nama_jenis(catatan["jenis"]),
                           nama_jenis(jenis_nilai)))
                self.konversi(tujuan, jenis_nilai,
                              catatan["jenis"])
                r.simpan_medan(tujuan, self.register_diri,
                               self.indeks_medan(
                                   nama, catatan["jenis"]),
                               catatan["jenis"])
            else:
                raise ValueError(
                    "Baris %d: nilai %r belum dibuat." % (nomor, nama))
            return
        if jenis == "jika":
            _, syarat, isi, lain, nomor = butir
            if self.penyusun.jenis_ungkapan(
                    syarat, self.lokal) != "benarsalah":
                raise ValueError(
                    "Baris %d: syarat jika harus benar salah." % nomor)
            register = self.sementara(0)
            self._siapkan_jenis_bawaan(syarat)
            self.nilai_ungkapan(syarat, register, 1)
            label_lain = r.label_baru()
            label_akhir = r.label_baru()
            r.lompat_jika_nol(0x38, register, label_lain)
            self.pernyataan(isi)
            r.lompat(label_akhir)
            r.tandai(label_lain)
            self.pernyataan(lain)
            r.tandai(label_akhir)
            return
        if jenis == "ulangikali":
            _, jumlah, isi, nomor = butir
            jenis_jumlah = self.penyusun.jenis_ungkapan(
                jumlah, self.lokal)
            if not _numerik(jenis_jumlah):
                raise ValueError(
                    "Baris %d: jumlah ulangi harus angka." % nomor)
            penghitung = self.alokasi_slot()
            batas = self.alokasi_slot()
            self._siapkan_jenis_bawaan(jumlah)
            self.nilai_ungkapan(jumlah, batas)
            self.konversi(batas, jenis_jumlah, "angka")
            r.const_bilangan(penghitung, 0)
            awal = r.label_baru()
            akhir = r.label_baru()
            r.tandai(awal)
            r.lompat_jika(0x35, penghitung, batas, akhir)
            self.pernyataan(isi)
            satu = self.sementara(0)
            r.const_bilangan(satu, 1)
            r.hitung(0x90, penghitung, penghitung, satu)
            r.lompat(awal)
            r.tandai(akhir)
            self.slot_bebas += [penghitung, batas]
            return
        if jenis == "ulangiselama":
            _, syarat, isi, nomor = butir
            if self.penyusun.jenis_ungkapan(
                    syarat, self.lokal) != "benarsalah":
                raise ValueError(
                    "Baris %d: syarat ulangi selama harus benar "
                    "salah." % nomor)
            awal = r.label_baru()
            akhir = r.label_baru()
            r.tandai(awal)
            register = self.sementara(0)
            self._siapkan_jenis_bawaan(syarat)
            self.nilai_ungkapan(syarat, register, 1)
            r.lompat_jika_nol(0x38, register, akhir)
            self.pernyataan(isi)
            r.lompat(awal)
            r.tandai(akhir)
            return
        if jenis == "untuksetiap":
            _, nama_isi, ungkapan_daftar, isi, nomor = butir
            jenis_daftar = self.penyusun.jenis_ungkapan(
                ungkapan_daftar, self.lokal)
            if not _adalah_daftar(jenis_daftar):
                raise ValueError(
                    "Baris %d: untuk setiap butuh daftar."
                    % nomor)
            jenis_isi = _jenis_isi(jenis_daftar)
            reg_daftar = self.alokasi_slot()
            reg_nomor = self.alokasi_slot()
            reg_isi = self.alokasi_slot()
            self._siapkan_jenis_bawaan(ungkapan_daftar)
            self.nilai_ungkapan(ungkapan_daftar, reg_daftar)
            r.const_bilangan(reg_nomor, 0)
            awal = r.label_baru()
            akhir = r.label_baru()
            r.tandai(awal)
            ukuran = self.sementara(0)
            r.panggil(0x6E, self.indeks_metode(
                DAFTAR_JAVA, "size", (BILANGAN, [])), [reg_daftar])
            r.hasil_panggilan(ukuran)
            r.lompat_jika(0x35, reg_nomor, ukuran, akhir)
            r.panggil(0x6E, self.indeks_metode(
                DAFTAR_JAVA, "get", (OBJEK, [BILANGAN])),
                [reg_daftar, reg_nomor])
            r.hasil_panggilan(reg_isi, objek=True)
            if jenis_isi == "angka":
                r.cek_jenis(reg_isi,
                            self.p.indeks_tipe_dari(BILANGAN_JAVA))
                r.panggil(0x6E, self.indeks_metode(
                    BILANGAN_JAVA, "intValue", (BILANGAN, [])),
                    [reg_isi])
                r.hasil_panggilan(reg_isi)
            elif jenis_isi == "desimal":
                r.cek_jenis(reg_isi,
                            self.p.indeks_tipe_dari(DESIMAL_JAVA))
                r.panggil(0x6E, self.indeks_metode(
                    DESIMAL_JAVA, "floatValue", (DESIMAL, [])),
                    [reg_isi])
                r.hasil_panggilan(reg_isi)
            else:
                r.cek_jenis(reg_isi, self.p.indeks_tipe_dari(
                    self.penyusun.deskriptor(jenis_isi)))
            lama = self.lokal.get(nama_isi)
            self.lokal[nama_isi] = (reg_isi, jenis_isi)
            self.pernyataan(isi)
            if lama is None:
                del self.lokal[nama_isi]
            else:
                self.lokal[nama_isi] = lama
            satu = self.sementara(0)
            r.const_bilangan(satu, 1)
            r.hitung(0x90, reg_nomor, reg_nomor, satu)
            r.lompat(awal)
            r.tandai(akhir)
            self.slot_bebas += [reg_daftar, reg_nomor, reg_isi]
            return
        if jenis == "kembali":
            _, ungkapan, nomor = butir
            if ungkapan is None:
                if self.jenis_hasil != "kosong":
                    raise ValueError(
                        "Baris %d: fungsi ini harus kembali %s."
                        % (nomor, nama_jenis(self.jenis_hasil)))
                r.kembali()
            else:
                jenis_nilai = self.penyusun.jenis_ungkapan(
                    ungkapan, self.lokal)
                if not _cocok(self.jenis_hasil, jenis_nilai):
                    raise ValueError(
                        "Baris %d: kembali %s, seharusnya %s."
                        % (nomor, nama_jenis(jenis_nilai),
                           nama_jenis(self.jenis_hasil)))
                register = self.sementara(0)
                self._siapkan_jenis_bawaan(ungkapan)
                self.nilai_ungkapan(ungkapan, register, 1)
                self.konversi(register, jenis_nilai,
                              self.jenis_hasil)
                r.kembali(register,
                          objek=_objek(self.jenis_hasil))
            return
        if jenis == "ucapkan":
            _, ungkapan, nomor = butir
            jenis_nilai = self.penyusun.jenis_ungkapan(
                ungkapan, self.lokal)
            if jenis_nilai == "byte":
                raise ValueError(
                    "Baris %d: byte tidak diucapkan langsung; "
                    "ucapkan panjangnya, sha256Byte-nya, atau "
                    "byteTeks-nya." % nomor)
            register = self.sementara(0)
            self._siapkan_jenis_bawaan(ungkapan)
            self.nilai_ungkapan(ungkapan, register, 1)
            if jenis_nilai != "teks":
                teks_register = self.sementara(1)
                if _adalah_daftar(jenis_nilai) or \
                        jenis_nilai.startswith("bentuk:"):
                    r.panggil(0x71, self.indeks_metode(
                        TEKS_JAVA, "valueOf", (TEKS_JAVA, [OBJEK])),
                        [register])
                    r.hasil_panggilan(teks_register, objek=True)
                elif jenis_nilai == "angka":
                    r.panggil(0x71, self.indeks_metode(
                        BILANGAN_JAVA, "toString",
                        (TEKS_JAVA, [BILANGAN])), [register])
                    r.hasil_panggilan(teks_register, objek=True)
                elif jenis_nilai == "desimal":
                    self.desimal_ke_teks(register, teks_register)
                else:
                    r.panggil(0x71, self.indeks_metode(
                        BENAR_SALAH_JAVA, "toString",
                        (TEKS_JAVA, [BENAR_SALAH])), [register])
                    r.hasil_panggilan(teks_register, objek=True)
                register = teks_register
            durasi = self.sementara(2)
            r.const_bilangan(durasi, 0)
            r.panggil(0x71, self.indeks_metode(
                TOAST, "makeText", (TOAST, [KONTEKS, RANGKAIAN,
                                            BILANGAN])),
                [self.register_diri, register, durasi])
            roti = self.sementara(3)
            r.hasil_panggilan(roti, objek=True)
            r.panggil(0x6E, self.indeks_metode(
                TOAST, "show", (KOSONG, [])), [roti])
            return
        if jenis in ("bukalayar", "tutuplayar"):
            if not self.penyusun.banyak_layar:
                # Satu layar: tutup layar berarti sudah di layar
                # pertama; buka layar sendiri tidak mengubah apa
                # pun. Keduanya diucapkan, tidak diam.
                pesan = ("Sudah di layar pertama."
                         if jenis == "tutuplayar"
                         else "Layar ini sudah terbuka.")
                register = self.sementara(0)
                r.const_teks(register, self.p.indeks_string_dari(
                    pesan))
                durasi = self.sementara(1)
                r.const_bilangan(durasi, 0)
                r.panggil(0x71, self.indeks_metode(
                    TOAST, "makeText",
                    (TOAST, [KONTEKS, RANGKAIAN, BILANGAN])),
                    [self.register_diri, register, durasi])
                roti = self.sementara(2)
                r.hasil_panggilan(roti, objek=True)
                r.panggil(0x6E, self.indeks_metode(
                    TOAST, "show", (KOSONG, [])), [roti])
                return
            if jenis == "bukalayar":
                register = self.sementara(0)
                r.const_bilangan(
                    register,
                    self.penyusun.indeks_layar[butir[1]])
                r.panggil(0x6E, self.indeks_metode(
                    self.penyusun.nama_kelas, "bukaLayar",
                    (KOSONG, [BILANGAN])),
                    [self.register_diri, register])
            else:
                r.panggil(0x6E, self.indeks_metode(
                    self.penyusun.nama_kelas, "tutupLayar",
                    (KOSONG, [])), [self.register_diri])
            return
        if jenis == "lempar":
            _, ungkapan, nomor = butir
            jenis_nilai = self.penyusun.jenis_ungkapan(
                ungkapan, self.lokal)
            register = self.sementara(0)
            self._siapkan_jenis_bawaan(ungkapan)
            if jenis_nilai == "teks":
                pesan = self.sementara(1)
                self.nilai_ungkapan(ungkapan, pesan, 2)
                kelas_k = self.penyusun.kelas_bentuk("Kesalahan")
                r.buat_objek(register,
                             self.p.indeks_tipe_dari(kelas_k))
                baris_reg = self.sementara(2)
                r.const_bilangan(baris_reg, nomor)
                r.panggil(0x70, self.indeks_metode(
                    kelas_k, "<init>",
                    (KOSONG, [TEKS_JAVA, BILANGAN])),
                    [register, pesan, baris_reg])
            elif jenis_nilai == "bentuk:Kesalahan":
                self.nilai_ungkapan(ungkapan, register, 1)
            else:
                raise ValueError(
                    "Baris %d: lempar hanya pesan teks atau "
                    "Kesalahan, bukan %s."
                    % (nomor, nama_jenis(jenis_nilai)))
            r.lempar(register)
            return
        if jenis == "coba":
            _, isi, nama_tangkap, lain, nomor = butir
            register_tangkap = self.alokasi_slot()
            label_akhir_coba = r.label_baru()
            label_penangkap = r.label_baru()
            label_selesai = r.label_baru()
            awal = r.letak
            self.pernyataan(isi)
            if r.letak == awal:
                r.kata(0)  # nop: daerah coba tidak boleh kosong
            r.tandai(label_akhir_coba)
            r.coba.append((awal, label_akhir_coba,
                           label_penangkap))
            r.lompat(label_selesai)
            r.tandai(label_penangkap)
            mentah = self.sementara(0)
            r.pindah_pengecualian(mentah)
            kelas_k = self.penyusun.kelas_bentuk("Kesalahan")
            r.contoh_dari(register_tangkap, mentah,
                          self.p.indeks_tipe_dari(kelas_k))
            label_buat = r.label_baru()
            label_pakai = r.label_baru()
            r.lompat_jika_nol(0x38, register_tangkap, label_buat)
            r.pindah(register_tangkap, mentah, objek=True)
            r.lompat(label_pakai)
            r.tandai(label_buat)
            pesan = self.sementara(1)
            r.panggil(0x6E, self.indeks_metode(
                LEMPARAN, "getMessage", (TEKS_JAVA, [])), [mentah])
            r.hasil_panggilan(pesan, objek=True)
            label_pesan_ada = r.label_baru()
            r.lompat_jika_nol(0x39, pesan, label_pesan_ada)
            r.const_teks(pesan, self.p.indeks_string_dari(
                "Kesalahan tanpa pesan."))
            r.tandai(label_pesan_ada)
            r.buat_objek(register_tangkap,
                         self.p.indeks_tipe_dari(kelas_k))
            baris_reg = self.sementara(2)
            r.const_bilangan(baris_reg, 0)
            r.panggil(0x70, self.indeks_metode(
                kelas_k, "<init>",
                (KOSONG, [TEKS_JAVA, BILANGAN])),
                [register_tangkap, pesan, baris_reg])
            r.tandai(label_pakai)
            lama = self.lokal.get(nama_tangkap)
            self.lokal[nama_tangkap] = (register_tangkap,
                                        "bentuk:Kesalahan")
            self.pernyataan(lain)
            if lama is None:
                del self.lokal[nama_tangkap]
            else:
                self.lokal[nama_tangkap] = lama
            r.tandai(label_selesai)
            self.slot_bebas.append(register_tangkap)
            return
        if jenis == "panggil":
            self.penyusun.jenis_ungkapan(butir[1], self.lokal)
            self._siapkan_jenis_bawaan(butir[1])
            self.nilai_ungkapan(butir[1], self.sementara(0), 1)
            return
        raise ValueError("Pernyataan tidak dikenal: %r" % (butir,))

    def _siapkan_jenis_bawaan(self, ungkapan):
        """Fungsi bawaan teks nilai butuh jenis masukan aslinya."""
        self._jenis_terakhir = None
        if ungkapan[0] == "panggil" and ungkapan[1] == "teks":
            self._jenis_terakhir = self.penyusun.jenis_ungkapan(
                ungkapan[2][0], self.lokal)


def _hitung_lokal(badan):
    jumlah = 0
    for pernyataan in _semua_pernyataan(badan):
        if pernyataan[0] == "buat":
            jumlah += 1
        elif pernyataan[0] == "ulangikali":
            jumlah += 2
        elif pernyataan[0] == "untuksetiap":
            jumlah += 3
        elif pernyataan[0] == "coba":
            jumlah += 1
    return jumlah


# Bentuk ikon garis buatan sendiri di kotak 144x144: lingkaran
# (cx, cy, r), garis (x1, y1, x2, y2), kotak (kiri, atas,
# kanan, bawah). Satu gaya garis untuk semua nama gambar
# aturan 0.8, tanpa berkas gambar dan tanpa pustaka ikon lain.
IKON_BENTUK = {
    "mata": [("garis", 18, 72, 50, 44), ("garis", 50, 44, 94, 44),
             ("garis", 94, 44, 126, 72), ("garis", 126, 72, 94, 100),
             ("garis", 94, 100, 50, 100), ("garis", 50, 100, 18, 72),
             ("lingkaran", 72, 72, 15)],
    "suara": [("kotak", 28, 58, 52, 86), ("garis", 52, 58, 84, 34),
              ("garis", 84, 34, 84, 110), ("garis", 84, 110, 52, 86),
              ("garis", 98, 52, 110, 72), ("garis", 110, 72, 98, 92),
              ("garis", 112, 40, 128, 72), ("garis", 128, 72, 112, 104)],
    "uang": [("kotak", 18, 42, 126, 102), ("lingkaran", 72, 72, 20),
             ("garis", 18, 58, 34, 58), ("garis", 110, 86, 126, 86)],
    "kamera": [("kotak", 22, 48, 122, 108), ("kotak", 52, 34, 92, 48),
               ("lingkaran", 72, 78, 20)],
    "baca": [("garis", 72, 38, 40, 28), ("garis", 40, 28, 40, 104),
             ("garis", 40, 104, 72, 112), ("garis", 72, 38, 104, 28),
             ("garis", 104, 28, 104, 104), ("garis", 104, 104, 72, 112),
             ("garis", 72, 38, 72, 112)],
    "simpan": [("kotak", 30, 26, 114, 118), ("kotak", 48, 26, 96, 58),
               ("kotak", 48, 84, 96, 118)],
    "rumah": [("garis", 24, 72, 72, 30), ("garis", 72, 30, 120, 72),
              ("kotak", 40, 66, 104, 118), ("kotak", 62, 88, 82, 118)],
    "pengaturan": [("lingkaran", 72, 72, 18),
                   ("garis", 72, 28, 72, 46), ("garis", 72, 98, 72, 116),
                   ("garis", 28, 72, 46, 72), ("garis", 98, 72, 116, 72),
                   ("garis", 41, 41, 54, 54), ("garis", 90, 90, 103, 103),
                   ("garis", 103, 41, 90, 54), ("garis", 54, 90, 41, 103)],
    "aman": [("garis", 72, 24, 112, 38), ("garis", 112, 38, 112, 74),
             ("garis", 112, 74, 72, 120), ("garis", 72, 120, 32, 74),
             ("garis", 32, 74, 32, 38), ("garis", 32, 38, 72, 24),
             ("garis", 56, 72, 68, 86), ("garis", 68, 86, 92, 56)],
    "toko": [("garis", 28, 52, 38, 30), ("garis", 38, 30, 106, 30),
             ("garis", 106, 30, 116, 52), ("garis", 28, 52, 116, 52),
             ("kotak", 36, 52, 108, 118), ("kotak", 60, 84, 84, 118)],
    "pasang": [("garis", 72, 26, 72, 88), ("garis", 48, 64, 72, 90),
               ("garis", 96, 64, 72, 90), ("garis", 34, 112, 110, 112)],
    "cari": [("lingkaran", 62, 62, 34), ("garis", 88, 88, 120, 120)],
    "bantuan": [("lingkaran", 72, 72, 48), ("garis", 56, 58, 64, 44),
                ("garis", 64, 44, 82, 44), ("garis", 82, 44, 90, 58),
                ("garis", 90, 58, 72, 74), ("garis", 72, 74, 72, 88),
                ("lingkaran", 72, 104, 3)],
    "selesai": [("lingkaran", 72, 72, 48), ("garis", 48, 74, 66, 92),
                ("garis", 66, 92, 98, 52)],
    "segarkan": [("garis", 104, 44, 88, 32), ("garis", 88, 32, 56, 32),
                 ("garis", 56, 32, 34, 54), ("garis", 34, 54, 34, 90),
                 ("garis", 34, 90, 56, 112), ("garis", 56, 112, 88, 112),
                 ("garis", 88, 112, 110, 90), ("garis", 104, 44, 118, 30),
                 ("garis", 118, 30, 118, 58), ("garis", 118, 58, 104, 44)],
    "aplikasi": [("kotak", 30, 30, 66, 66), ("kotak", 78, 30, 114, 66),
                 ("kotak", 30, 78, 66, 114), ("kotak", 78, 78, 114, 114)],
    "berkas": [("kotak", 40, 24, 104, 120),
               ("garis", 56, 52, 88, 52), ("garis", 56, 72, 88, 72),
               ("garis", 56, 92, 80, 92)],
    "riwayat": [("lingkaran", 72, 72, 44),
                ("garis", 72, 44, 72, 72), ("garis", 72, 72, 94, 86)],
    "colokan": [("garis", 52, 24, 52, 58), ("garis", 92, 24, 92, 58),
                ("kotak", 40, 58, 104, 88),
                ("garis", 72, 88, 72, 120)],
    "arsip": [("kotak", 28, 36, 116, 62),
              ("kotak", 36, 62, 108, 116),
              ("garis", 60, 84, 84, 84)],
    "tutup": [("garis", 44, 44, 100, 100),
              ("garis", 100, 44, 44, 100)],
    "peringatan": [("garis", 72, 28, 118, 112),
                   ("garis", 118, 112, 26, 112),
                   ("garis", 26, 112, 72, 28),
                   ("garis", 72, 64, 72, 88),
                   ("lingkaran", 72, 100, 3)],
    "panah-kanan": [("garis", 36, 72, 104, 72),
                    ("garis", 80, 44, 108, 72),
                    ("garis", 108, 72, 80, 100)],
    "kembali": [("garis", 108, 72, 40, 72),
                ("garis", 64, 44, 36, 72),
                ("garis", 36, 72, 64, 100)],
    "hapus": [("kotak", 44, 44, 100, 118),
              ("garis", 34, 44, 110, 44),
              ("garis", 60, 44, 60, 30), ("garis", 84, 44, 84, 30),
              ("garis", 60, 64, 60, 98), ("garis", 84, 64, 84, 98)],
    "buka": [("kotak", 36, 64, 108, 118),
             ("garis", 52, 64, 52, 48), ("garis", 52, 48, 92, 48),
             ("garis", 92, 48, 92, 64), ("lingkaran", 72, 90, 8)],
    "kunci": [("kotak", 36, 64, 108, 118),
              ("garis", 52, 64, 52, 48), ("garis", 52, 48, 92, 48),
              ("garis", 92, 48, 92, 64), ("lingkaran", 72, 88, 7),
              ("garis", 72, 95, 72, 106)],
    "putus": [("garis", 52, 92, 92, 52),
              ("garis", 36, 64, 64, 36), ("garis", 80, 108, 108, 80),
              ("garis", 44, 44, 100, 100)],
}


def _isi_ikon(penyusun):
    """Kelas IkonNusantara: View yang menggambar ikon garis."""
    p = penyusun.penulis
    buat_ikon, maya_ikon = penyusun.metode_ikon
    kelas = penyusun.kelas_ikon

    def indeks(kelas_m, nama, proto):
        return p.indeks_metode_dari(kelas_m, nama, proto)

    # Pembuat(Context, nomor): cat anti-alias bergaya garis.
    r = Perakit()
    # register: 0 cat, 1 gaya/sementara, 2 sementara,
    # 3 diri, 4 konteks, 5 nomor
    r.panggil(0x70, indeks(TAMPILAN, "<init>", (KOSONG, [KONTEKS])),
              [3, 4])
    r.simpan_medan(5, 3, p.indeks_medan_dari(
        kelas, "nomorIkon", BILANGAN), "angka")
    r.buat_objek(0, p.indeks_tipe_dari(CAT))
    r.const_bilangan(1, 1)  # Paint.ANTI_ALIAS_FLAG
    r.panggil(0x70, indeks(CAT, "<init>", (KOSONG, [BILANGAN])),
              [0, 1])
    r.ambil_medan_statis_objek(1, p.indeks_medan_dari(
        GAYA_CAT, "STROKE", GAYA_CAT))
    r.panggil(0x6E, indeks(CAT, "setStyle", (KOSONG, [GAYA_CAT])),
              [0, 1])
    r.const_desimal(1, 6.0)
    r.panggil(0x6E, indeks(CAT, "setStrokeWidth",
                           (KOSONG, [DESIMAL])), [0, 1])
    r.const_bilangan(1, -15658771)  # 0xFF14532D hijau tua PLA
    r.panggil(0x6E, indeks(CAT, "setColor", (KOSONG, [BILANGAN])),
              [0, 1])
    r.simpan_medan(0, 3, p.indeks_medan_dari(kelas, "catIkon", CAT),
                   "teks")
    r.kembali()
    buat_ikon.kode = dex.Kode(6, 3, 3, r.selesai())

    # onMeasure: kotak 144 piksel, menghormati batas induk.
    r = Perakit()
    # register: 0 lebar, 1 tinggi/sementara, 2 diri,
    # 3 spec lebar, 4 spec tinggi
    r.const_bilangan(1, 144)
    r.panggil(0x71, indeks(TAMPILAN, "resolveSize",
                           (BILANGAN, [BILANGAN, BILANGAN])),
              [1, 3])
    r.hasil_panggilan(0)
    r.const_bilangan(1, 144)
    r.panggil(0x71, indeks(TAMPILAN, "resolveSize",
                           (BILANGAN, [BILANGAN, BILANGAN])),
              [1, 4])
    r.hasil_panggilan(1)
    r.panggil(0x6E, indeks(TAMPILAN, "setMeasuredDimension",
                           (KOSONG, [BILANGAN, BILANGAN])),
              [2, 0, 1])
    r.kembali()
    maya_ikon[0].kode = dex.Kode(5, 3, 3, r.selesai())

    # onDraw: pilih bentuk menurut nomor ikon.
    r = Perakit()
    # register: 0 cat, 1 nomor, 2 banding, 3 kanvas, 4-7 angka
    # desimal berurutan, 8 cat untuk panggilan rentang,
    # 9 bebas, 10 diri, 11 kanvas masukan
    r.ambil_medan(0, 10, p.indeks_medan_dari(kelas, "catIkon", CAT),
                  "teks")
    r.ambil_medan(1, 10, p.indeks_medan_dari(
        kelas, "nomorIkon", BILANGAN), "angka")
    r.pindah(3, 11, objek=True)
    r.pindah(8, 0, objek=True)
    selesai = r.label_baru()
    for nomor, nama in enumerate(GAMBAR_SAH):
        berikut = r.label_baru()
        r.const_bilangan(2, nomor)
        r.lompat_jika(0x33, 1, 2, berikut)  # if-ne
        for bentuk in IKON_BENTUK[nama]:
            jenis_bentuk, angka = bentuk[0], bentuk[1:]
            for i, nilai in enumerate(angka):
                r.const_desimal(4 + i, float(nilai))
            if jenis_bentuk == "lingkaran":
                r.pindah(7, 0, objek=True)
                r.panggil_rentang(0x74, indeks(
                    KANVAS, "drawCircle",
                    (KOSONG, [DESIMAL, DESIMAL, DESIMAL, CAT])),
                    3, 5)
            elif jenis_bentuk == "garis":
                r.panggil_rentang(0x74, indeks(
                    KANVAS, "drawLine",
                    (KOSONG, [DESIMAL] * 4 + [CAT])), 3, 6)
            else:
                r.panggil_rentang(0x74, indeks(
                    KANVAS, "drawRect",
                    (KOSONG, [DESIMAL] * 4 + [CAT])), 3, 6)
        r.lompat(selesai)
        r.tandai(berikut)
    r.tandai(selesai)
    r.kembali()
    maya_ikon[1].kode = dex.Kode(12, 2, 6, r.selesai())


def _isi_layanan_server(penyusun):
    """Kelas LayananServer: Service latar depan tipe dataSync.

    onCreate membuat saluran pemberitahuan server-pla (API 26+;
    di bawahnya saluran belum dikenal Android). onStartCommand
    membangun pemberitahuan tetap dan memanggil startForeground
    bertipe dataSync (nilai 1, sama dengan foregroundServiceType
    manifes tahap 42) di API 29+, bentuk dua masukan di bawahnya,
    lalu kembali START_STICKY (1) supaya server dihidupkan lagi
    sistem bila prosesnya mati. onBind mengembalikan kosong:
    layanan ini dinyalakan, bukan diikat. Soket penyajiannya
    belum dibangkitkan tahap ini.
    """
    p = penyusun.penulis
    buat_layanan, maya_layanan = penyusun.metode_layanan

    def indeks(kelas_m, nama, proto):
        return p.indeks_metode_dari(kelas_m, nama, proto)

    def teks(register, isi):
        r.const_teks(register, p.indeks_string_dari(isi))

    def sdk_ke(register):
        r.ambil_medan_statis_bilangan(
            register,
            p.indeks_medan_dari(VERSI_ANDROID, "SDK_INT", BILANGAN))

    # Pembuat: panggil pembuat Service, lalu kembali.
    r = Perakit()
    r.panggil(0x70, indeks(LAYANAN, "<init>", (KOSONG, [])), [0])
    r.kembali()
    buat_layanan.kode = dex.Kode(1, 1, 1, r.selesai())

    # onCreate: register 0 pengelola, 1 saluran, 2 teks/banding,
    # 3 nama saluran, 4 kepentingan/sdk, 5 diri.
    r = Perakit()
    r.panggil(0x6F, indeks(LAYANAN, "onCreate", (KOSONG, [])), [5])
    sdk_ke(4)
    r.const_bilangan(2, 26)
    selesai = r.label_baru()
    r.lompat_jika(0x34, 4, 2, selesai)  # if-lt: sdk < 26
    teks(2, "notification")
    r.panggil(0x6E, indeks(KONTEKS, "getSystemService",
                           (OBJEK, [TEKS_JAVA])), [5, 2])
    r.hasil_panggilan(0, objek=True)
    r.cek_jenis(0, p.indeks_tipe_dari(PENGELOLA_PEMBERITAHUAN))
    r.buat_objek(1, p.indeks_tipe_dari(SALURAN_PEMBERITAHUAN))
    teks(2, "server-pla")
    teks(3, "Server PLA")
    r.const_bilangan(4, 2)  # NotificationManager.IMPORTANCE_LOW
    r.panggil(0x70, indeks(
        SALURAN_PEMBERITAHUAN, "<init>",
        (KOSONG, [TEKS_JAVA, RANGKAIAN, BILANGAN])), [1, 2, 3, 4])
    r.panggil(0x6E, indeks(
        PENGELOLA_PEMBERITAHUAN, "createNotificationChannel",
        (KOSONG, [SALURAN_PEMBERITAHUAN])), [0, 1])
    r.tandai(selesai)
    r.kembali()
    maya_layanan[0].kode = dex.Kode(6, 1, 4, r.selesai())

    # onStartCommand: register 0 pembangun/hasil, 1 pemberitahuan,
    # 2 teks/sdk/nomor, 3 banding/tipe, 4 diri, 5 maksud,
    # 6 bendera, 7 nomor mulai.
    r = Perakit()
    sdk_ke(2)
    r.const_bilangan(3, 26)
    pembangun_lama = r.label_baru()
    isi = r.label_baru()
    r.lompat_jika(0x34, 2, 3, pembangun_lama)  # if-lt: sdk < 26
    r.buat_objek(0, p.indeks_tipe_dari(PEMBANGUN_PEMBERITAHUAN))
    teks(2, "server-pla")
    r.panggil(0x70, indeks(
        PEMBANGUN_PEMBERITAHUAN, "<init>",
        (KOSONG, [KONTEKS, TEKS_JAVA])), [0, 4, 2])
    r.lompat(isi)
    r.tandai(pembangun_lama)
    r.buat_objek(0, p.indeks_tipe_dari(PEMBANGUN_PEMBERITAHUAN))
    r.panggil(0x70, indeks(
        PEMBANGUN_PEMBERITAHUAN, "<init>", (KOSONG, [KONTEKS])),
        [0, 4])
    r.tandai(isi)
    teks(2, "Server PLA hidup")
    r.panggil(0x6E, indeks(
        PEMBANGUN_PEMBERITAHUAN, "setContentTitle",
        (PEMBANGUN_PEMBERITAHUAN, [RANGKAIAN])), [0, 2])
    r.hasil_panggilan(0, objek=True)
    teks(2, "Menyajikan katalog dan aplikasi PLA.")
    r.panggil(0x6E, indeks(
        PEMBANGUN_PEMBERITAHUAN, "setContentText",
        (PEMBANGUN_PEMBERITAHUAN, [RANGKAIAN])), [0, 2])
    r.hasil_panggilan(0, objek=True)
    # android.R.drawable.ic_dialog_info; APK hasil penyusun
    # belum punya sumber daya gambar sendiri.
    r.const_bilangan(2, 17301659)
    r.panggil(0x6E, indeks(
        PEMBANGUN_PEMBERITAHUAN, "setSmallIcon",
        (PEMBANGUN_PEMBERITAHUAN, [BILANGAN])), [0, 2])
    r.hasil_panggilan(0, objek=True)
    r.const_bilangan(2, 1)
    r.panggil(0x6E, indeks(
        PEMBANGUN_PEMBERITAHUAN, "setOngoing",
        (PEMBANGUN_PEMBERITAHUAN, [BENAR_SALAH])), [0, 2])
    r.hasil_panggilan(0, objek=True)
    r.panggil(0x6E, indeks(
        PEMBANGUN_PEMBERITAHUAN, "build", (PEMBERITAHUAN, [])), [0])
    r.hasil_panggilan(1, objek=True)
    sdk_ke(2)
    r.const_bilangan(3, 29)
    latar_lama = r.label_baru()
    pulang = r.label_baru()
    r.lompat_jika(0x34, 2, 3, latar_lama)  # if-lt: sdk < 29
    r.const_bilangan(2, 1)  # nomor pemberitahuan
    r.const_bilangan(3, 1)  # FOREGROUND_SERVICE_TYPE_DATA_SYNC
    r.panggil(0x6E, indeks(
        LAYANAN, "startForeground",
        (KOSONG, [BILANGAN, PEMBERITAHUAN, BILANGAN])),
        [4, 2, 1, 3])
    r.lompat(pulang)
    r.tandai(latar_lama)
    r.const_bilangan(2, 1)
    r.panggil(0x6E, indeks(
        LAYANAN, "startForeground",
        (KOSONG, [BILANGAN, PEMBERITAHUAN])), [4, 2, 1])
    r.tandai(pulang)
    r.const_bilangan(0, 1)  # Service.START_STICKY
    r.kembali(0)
    maya_layanan[1].kode = dex.Kode(8, 4, 4, r.selesai())

    # onBind: tidak diikat, kembalikan kosong.
    # register 0 kosong, 1 diri, 2 maksud.
    r = Perakit()
    r.const_bilangan(0, 0)
    r.kembali(0, objek=True)
    maya_layanan[2].kode = dex.Kode(3, 2, 0, r.selesai())


def _isi_animasi(penyusun):
    """animasiUnsur$animasi(View, jenis): masuk sekali 250 ms.

    Bila skala animasi sistem dimatikan pengguna, unsur langsung
    tampil penuh tanpa gerakan, mengikuti pilihan pengguna.
    """
    p = penyusun.penulis
    r = Perakit()
    # register: 0 pengurai isi, 1 skala, 2 sementara,
    # 3 banding, 4 penganimasi, 5 desimal, 6-7 panjang,
    # 8 diri, 9 unsur, 10 jenis
    def indeks(kelas_m, nama, proto):
        return p.indeks_metode_dari(kelas_m, nama, proto)

    selesai = r.label_baru()
    r.panggil(0x6E, indeks(KONTEKS, "getContentResolver",
                           (PENGURAI_ISI, [])), [8])
    r.hasil_panggilan(0, objek=True)
    r.const_teks(2, p.indeks_string_dari("animator_duration_scale"))
    r.const_desimal(5, 1.0)
    r.panggil(0x71, indeks(PENGATURAN_GLOBAL, "getFloat",
                           (DESIMAL, [PENGURAI_ISI, TEKS_JAVA,
                                      DESIMAL])), [0, 2, 5])
    r.hasil_panggilan(1)
    r.const_desimal(2, 0.0)
    r.hitung(0x2D, 3, 1, 2)  # cmpl-float
    r.lompat_jika_nol(0x3D, 3, selesai)  # if-lez: skala mati
    r.const_desimal(5, 0.0)
    r.panggil(0x6E, indeks(TAMPILAN, "setAlpha", (KOSONG, [DESIMAL])),
              [9, 5])
    geser = r.label_baru()
    membesar = r.label_baru()
    mulai = r.label_baru()
    r.const_bilangan(2, 2)
    r.lompat_jika(0x32, 10, 2, geser)
    r.const_bilangan(2, 3)
    r.lompat_jika(0x32, 10, 2, membesar)
    r.lompat(mulai)
    r.tandai(geser)
    r.const_desimal(5, 24.0)
    r.panggil(0x6E, indeks(TAMPILAN, "setTranslationY",
                           (KOSONG, [DESIMAL])), [9, 5])
    r.lompat(mulai)
    r.tandai(membesar)
    r.const_desimal(5, 0.94)
    r.panggil(0x6E, indeks(TAMPILAN, "setScaleX", (KOSONG, [DESIMAL])),
              [9, 5])
    r.panggil(0x6E, indeks(TAMPILAN, "setScaleY", (KOSONG, [DESIMAL])),
              [9, 5])
    r.tandai(mulai)
    r.panggil(0x6E, indeks(TAMPILAN, "animate", (PENGANIMASI, [])),
              [9])
    r.hasil_panggilan(4, objek=True)
    r.const_desimal(5, 1.0)
    r.panggil(0x6E, indeks(PENGANIMASI, "alpha",
                           (PENGANIMASI, [DESIMAL])), [4, 5])
    r.hasil_panggilan(4, objek=True)
    sasaran_membesar = r.label_baru()
    r.const_bilangan(2, 2)
    r.lompat_jika(0x33, 10, 2, sasaran_membesar)
    r.const_desimal(5, 0.0)
    r.panggil(0x6E, indeks(PENGANIMASI, "translationY",
                           (PENGANIMASI, [DESIMAL])), [4, 5])
    r.hasil_panggilan(4, objek=True)
    durasi = r.label_baru()
    r.lompat(durasi)
    r.tandai(sasaran_membesar)
    r.const_bilangan(2, 3)
    r.lompat_jika(0x33, 10, 2, durasi)
    r.const_desimal(5, 1.0)
    r.panggil(0x6E, indeks(PENGANIMASI, "scaleX",
                           (PENGANIMASI, [DESIMAL])), [4, 5])
    r.hasil_panggilan(4, objek=True)
    r.panggil(0x6E, indeks(PENGANIMASI, "scaleY",
                           (PENGANIMASI, [DESIMAL])), [4, 5])
    r.hasil_panggilan(4, objek=True)
    r.tandai(durasi)
    r.const_panjang(6, 250)
    r.panggil(0x6E, indeks(PENGANIMASI, "setDuration",
                           (PENGANIMASI, [PANJANG_JAVA])), [4, 6, 7])
    r.hasil_panggilan(4, objek=True)
    r.panggil(0x6E, indeks(PENGANIMASI, "start", (KOSONG, [])), [4])
    r.tandai(selesai)
    r.kembali()
    penyusun.metode["animasiUnsur$animasi"].kode = dex.Kode(
        11, 3, 3, r.selesai())


def _isi_jaringan(penyusun):
    """ambilTeks aturan 0.9 di bytecode.

    Satu pintu: hanya https port 443, tanpa nama pengguna,
    tanda pagar, IP mentah, dan nama lokal; semua alamat DNS
    diperiksa tidak pribadi; pengalihan paling banyak tiga kali
    dan setiap tujuan diperiksa ulang dari awal; batas sambung
    5 detik, baca 10 detik, isi paling banyak 262.144 huruf dan
    hanya teks/json. Jaringan berjalan di utas pekerja (run)
    supaya tidak menyentuh utas layar; pemanggil menunggu hasil.
    Tahap kesembilan memaku sambungan ke alamat DNS yang
    diperiksa itu (anti DNS-rebinding): TCP ke alamat
    terperiksa satu per satu, TLS berlapis dengan nama host
    asli untuk SNI dan verifikasi nama, HTTP/1.1 manual
    dengan Content-Length dan chunked. Tanpa Accept-Encoding
    gzip; pengkodean isi lain ditolak terang. Tahap keempat
    puluh enam: ambilLangsung menerima daftar tuan; kosong
    (null, pintu lama ambilTeks) berarti tanpa daftar dan
    pengalihan diikuti paling banyak tiga kali seperti
    semula, sedangkan daftar terisi (pintu ambilTeksAman,
    kebijakan jaringan-aman tahap 40) berarti tuan wajib
    persis ada di daftar sebelum DNS/soket dan pengalihan
    ditolak tidak diikuti. Kedua pintu berbagi bytecode TLS
    yang sama: DNS diperiksa semua lalu dipaku, SSLSocket
    berlapis nama tuan asli, SNI + endpoint HTTPS, protokol
    hanya TLSv1.3/TLSv1.2, jabat tangan, verifikasi nama
    pemeriksa bawaan, batas sambung 5000, baca 10000, kepala
    65536 byte, isi 262144 byte; ambilTeksAman juga membatasi
    menunggu utas pekerja total 20000 milidetik.
    """
    p = penyusun.penulis
    kelas = penyusun.nama_kelas
    kelas_k = penyusun.kelas_bentuk("Kesalahan")

    def indeks(kelas_m, nama, proto):
        return p.indeks_metode_dari(kelas_m, nama, proto)

    def lempar(r, pesan, reg_sementara=2):
        r.const_teks(reg_sementara, p.indeks_string_dari(pesan))
        r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                               (KOSONG, [TEKS_JAVA])),
                  [11, reg_sementara])
        r.const_bilangan(reg_sementara, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali

    # lemparJaringan$jaringan(pesan): lempar Kesalahan(pesan, 0)
    r = Perakit()
    # register: 0 kesalahan, 1 nol, 2 diri, 3 pesan
    r.buat_objek(0, p.indeks_tipe_dari(kelas_k))
    r.const_bilangan(1, 0)
    r.panggil(0x70, indeks(kelas_k, "<init>",
                           (KOSONG, [TEKS_JAVA, BILANGAN])),
              [0, 3, 1])
    r.lempar(0)
    penyusun.metode["lemparJaringan$jaringan"].kode = dex.Kode(
        4, 2, 3, r.selesai())

    # alamatTerlarang$jaringan(InetAddress) -> benar salah
    r = Perakit()
    # register: 0 byte larik, 1 a, 2 b, 3 c, 4 d, 5 sementara,
    # 6 banding, 7 diri, 8 alamat
    for nama_periksa in ("isAnyLocalAddress", "isLoopbackAddress",
                         "isLinkLocalAddress", "isSiteLocalAddress",
                         "isMulticastAddress"):
        berikut = r.label_baru()
        r.panggil(0x6E, indeks(ALAMAT_INET, nama_periksa,
                               (BENAR_SALAH, [])), [8])
        r.hasil_panggilan(6)
        r.lompat_jika_nol(0x38, 6, berikut)
        r.const_bilangan(6, 1)
        r.kembali(6)
        r.tandai(berikut)
    r.panggil(0x6E, indeks(ALAMAT_INET, "getAddress",
                           (LARIK_BYTE, [])), [8])
    r.hasil_panggilan(0, objek=True)
    r.panjang_larik(6, 0)
    # ambil empat byte pertama (cukup untuk IPv4 dan awalan IPv6)
    for i, reg in enumerate((1, 2, 3, 4)):
        r.const_bilangan(5, i)
        r.ambil_larik_byte(reg, 0, 5)
        r.const_bilangan(5, 255)
        r.hitung(0x95, reg, reg, 5)  # and-int
    bukan4 = r.label_baru()
    r.const_bilangan(5, 4)
    r.lompat_jika(0x33, 6, 5, bukan4)
    # IPv4: jaringan pribadi, cadangan, dokumentasi, khusus
    aturan4 = [
        (1, "sama", (0, 10, 127)),
        (1, "min", (240,)),
    ]
    for reg, jenis_aturan, nilai_nilai in aturan4:
        for nilai in nilai_nilai:
            berikut = r.label_baru()
            r.const_bilangan(5, nilai)
            if jenis_aturan == "sama":
                r.lompat_jika(0x33, reg, 5, berikut)
            else:
                r.lompat_jika(0x34, reg, 5, berikut)  # if-lt
            r.const_bilangan(6, 1)
            r.kembali(6)
            r.tandai(berikut)
    # pasangan a.b dan a.b.c
    pasangan = [
        (100, 64, 127), (169, 254, None), (172, 16, 31),
        (192, 168, None), (198, 18, 19),
    ]
    for a, b_awal, b_akhir in pasangan:
        berikut = r.label_baru()
        r.const_bilangan(5, a)
        r.lompat_jika(0x33, 1, 5, berikut)
        if b_akhir is None:
            r.const_bilangan(5, b_awal)
            r.lompat_jika(0x33, 2, 5, berikut)
        else:
            r.const_bilangan(5, b_awal)
            r.lompat_jika(0x34, 2, 5, berikut)
            r.const_bilangan(5, b_akhir)
            r.lompat_jika(0x36, 2, 5, berikut)  # if-gt
        r.const_bilangan(6, 1)
        r.kembali(6)
        r.tandai(berikut)
    tigaan = [(192, 0, 0), (192, 0, 2), (192, 88, 99),
              (198, 51, 100), (203, 0, 113)]
    for a, b, c in tigaan:
        berikut = r.label_baru()
        for reg, nilai in ((1, a), (2, b), (3, c)):
            r.const_bilangan(5, nilai)
            r.lompat_jika(0x33, reg, 5, berikut)
        r.const_bilangan(6, 1)
        r.kembali(6)
        r.tandai(berikut)
    r.const_bilangan(6, 0)
    r.kembali(6)
    r.tandai(bukan4)
    # IPv6: unik lokal fc00::/7 dan dokumentasi 2001:db8::/32
    berikut = r.label_baru()
    r.const_bilangan(5, 254)
    r.hitung(0x95, 6, 1, 5)
    r.const_bilangan(5, 252)
    r.lompat_jika(0x33, 6, 5, berikut)
    r.const_bilangan(6, 1)
    r.kembali(6)
    r.tandai(berikut)
    berikut = r.label_baru()
    for reg, nilai in ((1, 0x20), (2, 0x01), (3, 0x0D), (4, 0xB8)):
        r.const_bilangan(5, nilai)
        r.lompat_jika(0x33, reg, 5, berikut)
    r.const_bilangan(6, 1)
    r.kembali(6)
    r.tandai(berikut)
    r.const_bilangan(6, 0)
    r.kembali(6)
    penyusun.metode["alamatTerlarang$jaringan"].kode = dex.Kode(
        9, 2, 2, r.selesai())

    # periksaDaftarTuan$jaringan(host, daftar) -> benar salah.
    # Tahap 46, kebijakan jaTuanDiizinkan jaringan-aman:
    # persis sama (huruf besar/kecil diabaikan), subtuan wajib
    # didaftar sendiri-sendiri, daftar kosong menolak semua.
    # Entri tidak sah tidak pernah cocok dengan host yang
    # sudah lolos periksaAlamat, jadi tetap tertutup (beda
    # jaGalatDaftarTuan yang menolak seluruh daftar berisi
    # nama tidak sah dengan pesan khusus; di sini entri itu
    # hanya tidak memberi izin).
    r = Perakit()
    # register: 0 urutan, 1 banyak entri, 2 entri,
    # 3 sementara angka, 4 diri, 5 host, 6 daftar
    ada_daftar = r.label_baru()
    r.lompat_jika_nol(0x39, 6, ada_daftar)
    r.const_bilangan(3, 0)
    r.kembali(3)
    r.tandai(ada_daftar)
    r.panggil(0x6E, indeks(DAFTAR_JAVA, "size", (BILANGAN, [])),
              [6])
    r.hasil_panggilan(1)
    r.const_bilangan(0, 0)
    putaran = r.label_baru()
    tidak_ada = r.label_baru()
    r.tandai(putaran)
    r.lompat_jika(0x35, 0, 1, tidak_ada)  # urutan >= banyak
    r.panggil(0x6E, indeks(DAFTAR_JAVA, "get",
                           (OBJEK, [BILANGAN])), [6, 0])
    r.hasil_panggilan(2, objek=True)
    r.cek_jenis(2, p.indeks_tipe_dari(TEKS_JAVA))
    berikut = r.label_baru()
    r.lompat_jika_nol(0x38, 2, berikut)  # entri kosong dilewati
    r.panggil(0x6E, indeks(TEKS_JAVA, "equalsIgnoreCase",
                           (BENAR_SALAH, [TEKS_JAVA])), [5, 2])
    r.hasil_panggilan(3)
    r.lompat_jika_nol(0x38, 3, berikut)
    r.const_bilangan(3, 1)
    r.kembali(3)
    r.tandai(berikut)
    r.const_bilangan(3, 1)
    r.hitung(0x90, 0, 0, 3)
    r.lompat(putaran)
    r.tandai(tidak_ada)
    r.const_bilangan(3, 0)
    r.kembali(3)
    penyusun.metode["periksaDaftarTuan$jaringan"].kode = dex.Kode(
        7, 3, 2, r.selesai())

    # periksaAlamat$jaringan(teks) -> URI bersih
    r = Perakit()
    # register: 0 teks, 1 uri, 2 host, 3 sementara objek,
    # 4 sementara angka, 5 label larik, 6 urutan, 7 label,
    # 8 banding, 9 jalur, 10 tanya, 11 diri, 12 alamat
    r.panggil(0x6E, indeks(TEKS_JAVA, "trim", (TEKS_JAVA, [])), [12])
    r.hasil_panggilan(0, objek=True)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [0])
    r.hasil_panggilan(8)
    cukup = r.label_baru()
    r.const_bilangan(4, 1)
    r.lompat_jika(0x35, 8, 4, cukup)  # if-ge panjang >= 1
    lempar(r, "Alamat jaringan kosong atau terlalu panjang.")
    r.tandai(cukup)
    cukup = r.label_baru()
    r.const_bilangan(4, 2048)
    r.lompat_jika(0x37, 8, 4, cukup)  # if-le
    lempar(r, "Alamat jaringan kosong atau terlalu panjang.")
    r.tandai(cukup)
    # tanpa spasi dan huruf kendali
    r.const_bilangan(6, 0)
    awal = r.label_baru()
    akhir = r.label_baru()
    r.tandai(awal)
    r.lompat_jika(0x35, 6, 8, akhir)
    r.panggil(0x6E, indeks(TEKS_JAVA, "charAt", ("C", [BILANGAN])),
              [0, 6])
    r.hasil_panggilan(4)
    r.const_bilangan(7, 32)
    aman = r.label_baru()
    r.lompat_jika(0x36, 4, 7, aman)  # if-gt huruf > spasi
    lempar(r, "Alamat jaringan mengandung spasi.")
    r.tandai(aman)
    r.const_bilangan(7, 127)
    aman = r.label_baru()
    r.lompat_jika(0x33, 4, 7, aman)
    lempar(r, "Alamat jaringan mengandung spasi.")
    r.tandai(aman)
    r.const_bilangan(4, 1)
    r.hitung(0x90, 6, 6, 4)
    r.lompat(awal)
    r.tandai(akhir)
    r.buat_objek(1, p.indeks_tipe_dari(URI_JAVA))
    r.panggil(0x70, indeks(URI_JAVA, "<init>", (KOSONG, [TEKS_JAVA])),
              [1, 0])
    r.panggil(0x6E, indeks(URI_JAVA, "getScheme", (TEKS_JAVA, [])), [1])
    r.hasil_panggilan(3, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 3, ada)
    lempar(r, "Alamat jaringan harus memakai https.")
    r.tandai(ada)
    r.const_teks(7, p.indeks_string_dari("https"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "equalsIgnoreCase",
                           (BENAR_SALAH, [TEKS_JAVA])), [3, 7])
    r.hasil_panggilan(8)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 8, ada)
    lempar(r, "Alamat jaringan harus memakai https.")
    r.tandai(ada)
    for nama_ambil, pesan in (
            ("getUserInfo",
             "Alamat jaringan tidak boleh membawa nama pengguna "
             "atau kata sandi."),
            ("getFragment",
             "Alamat jaringan tidak boleh membawa tanda pagar.")):
        r.panggil(0x6E, indeks(URI_JAVA, nama_ambil, (TEKS_JAVA, [])),
                  [1])
        r.hasil_panggilan(3, objek=True)
        ada = r.label_baru()
        r.lompat_jika_nol(0x38, 3, ada)
        lempar(r, pesan)
        r.tandai(ada)
    r.panggil(0x6E, indeks(URI_JAVA, "getPort", (BILANGAN, [])), [1])
    r.hasil_panggilan(8)
    ada = r.label_baru()
    r.const_bilangan(4, -1)
    r.lompat_jika(0x32, 8, 4, ada)
    r.const_bilangan(4, 443)
    r.lompat_jika(0x32, 8, 4, ada)
    lempar(r, "Alamat jaringan hanya boleh memakai port 443.")
    r.tandai(ada)
    r.panggil(0x6E, indeks(URI_JAVA, "getHost", (TEKS_JAVA, [])), [1])
    r.hasil_panggilan(2, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 2, ada)
    lempar(r, "Nama alamat jaringan tidak terbaca.")
    r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "toLowerCase", (TEKS_JAVA, [])),
              [2])
    r.hasil_panggilan(2, objek=True)
    r.const_teks(3, p.indeks_string_dari("localhost"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "equals",
                           (BENAR_SALAH, [OBJEK])), [2, 3])
    r.hasil_panggilan(8)
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 8, ada)
    lempar(r, "Alamat jaringan lokal tidak boleh diambil.")
    r.tandai(ada)
    for akhiran in (".local", ".internal", ".home", ".lan",
                    ".intranet", ".corp"):
        r.const_teks(3, p.indeks_string_dari(akhiran))
        r.panggil(0x6E, indeks(TEKS_JAVA, "endsWith",
                               (BENAR_SALAH, [TEKS_JAVA])), [2, 3])
        r.hasil_panggilan(8)
        ada = r.label_baru()
        r.lompat_jika_nol(0x38, 8, ada)
        lempar(r, "Alamat jaringan lokal tidak boleh diambil.")
        r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [2])
    r.hasil_panggilan(8)
    ada = r.label_baru()
    r.const_bilangan(4, 253)
    r.lompat_jika(0x37, 8, 4, ada)
    lempar(r, "Nama alamat jaringan tidak sah.")
    r.tandai(ada)
    r.const_teks(3, p.indeks_string_dari("\\."))
    r.panggil(0x6E, indeks(TEKS_JAVA, "split",
                           ("[Ljava/lang/String;", [TEKS_JAVA])),
              [2, 3])
    r.hasil_panggilan(5, objek=True)
    r.panjang_larik(8, 5)
    ada = r.label_baru()
    r.const_bilangan(4, 2)
    r.lompat_jika(0x35, 8, 4, ada)
    lempar(r, "Nama alamat jaringan tidak sah.")
    r.tandai(ada)
    # periksa tiap label; 9 = semua label angka (calon IP mentah)
    r.const_bilangan(9, 1)
    r.const_bilangan(6, 0)
    awal = r.label_baru()
    akhir = r.label_baru()
    r.tandai(awal)
    r.lompat_jika(0x35, 6, 8, akhir)
    r.ambil_larik_objek(7, 5, 6)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [7])
    r.hasil_panggilan(10)
    ada = r.label_baru()
    r.const_bilangan(4, 1)
    r.lompat_jika(0x35, 10, 4, ada)
    lempar(r, "Nama alamat jaringan tidak sah.")
    r.tandai(ada)
    ada = r.label_baru()
    r.const_bilangan(4, 63)
    r.lompat_jika(0x37, 10, 4, ada)
    lempar(r, "Nama alamat jaringan tidak sah.")
    r.tandai(ada)
    r.const_teks(3, p.indeks_string_dari("-"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "startsWith",
                           (BENAR_SALAH, [TEKS_JAVA])), [7, 3])
    r.hasil_panggilan(4)
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 4, ada)
    lempar(r, "Nama alamat jaringan tidak sah.")
    r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "endsWith",
                           (BENAR_SALAH, [TEKS_JAVA])), [7, 3])
    r.hasil_panggilan(4)
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 4, ada)
    lempar(r, "Nama alamat jaringan tidak sah.")
    r.tandai(ada)
    # huruf label: a-z, 0-9, strip; catat bila ada bukan angka
    r.const_bilangan(3, 0)
    awal_h = r.label_baru()
    akhir_h = r.label_baru()
    r.tandai(awal_h)
    r.lompat_jika(0x35, 3, 10, akhir_h)
    r.panggil(0x6E, indeks(TEKS_JAVA, "charAt", ("C", [BILANGAN])),
              [7, 3])
    r.hasil_panggilan(4)
    sah = r.label_baru()
    # angka?
    r.const_bilangan(10, 48)
    bukan_angka = r.label_baru()
    r.lompat_jika(0x34, 4, 10, bukan_angka)
    r.const_bilangan(10, 57)
    r.lompat_jika(0x36, 4, 10, bukan_angka)
    r.lompat(sah)
    r.tandai(bukan_angka)
    r.const_bilangan(9, 0)
    r.const_bilangan(10, 97)
    bukan_huruf = r.label_baru()
    r.lompat_jika(0x34, 4, 10, bukan_huruf)
    r.const_bilangan(10, 122)
    r.lompat_jika(0x36, 4, 10, bukan_huruf)
    r.lompat(sah)
    r.tandai(bukan_huruf)
    r.const_bilangan(10, 45)
    r.lompat_jika(0x32, 4, 10, sah)
    lempar(r, "Nama alamat jaringan tidak sah.")
    r.tandai(sah)
    # panjang label dipulihkan untuk syarat putaran
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [7])
    r.hasil_panggilan(10)
    r.const_bilangan(4, 1)
    r.hitung(0x90, 3, 3, 4)
    r.lompat(awal_h)
    r.tandai(akhir_h)
    r.const_bilangan(4, 1)
    r.hitung(0x90, 6, 6, 4)
    r.lompat(awal)
    r.tandai(akhir)
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 9, ada)
    lempar(r, "Alamat jaringan tidak boleh berupa nomor IP mentah.")
    r.tandai(ada)
    # label terakhir: panjang >= 2 dan tidak semua angka
    r.const_bilangan(4, 1)
    r.hitung(0x91, 6, 8, 4)
    r.ambil_larik_objek(7, 5, 6)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [7])
    r.hasil_panggilan(10)
    ada = r.label_baru()
    r.const_bilangan(4, 2)
    r.lompat_jika(0x35, 10, 4, ada)
    lempar(r, "Akhiran nama alamat jaringan tidak sah.")
    r.tandai(ada)
    r.const_bilangan(9, 1)
    r.const_bilangan(6, 0)
    awal = r.label_baru()
    akhir = r.label_baru()
    r.tandai(awal)
    r.lompat_jika(0x35, 6, 10, akhir)
    r.panggil(0x6E, indeks(TEKS_JAVA, "charAt", ("C", [BILANGAN])),
              [7, 6])
    r.hasil_panggilan(4)
    r.panggil(0x71, indeks("Ljava/lang/Character;", "isDigit",
                           (BENAR_SALAH, ["C"])), [4])
    r.hasil_panggilan(4)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 4, ada)
    r.const_bilangan(9, 0)
    r.tandai(ada)
    r.const_bilangan(4, 1)
    r.hitung(0x90, 6, 6, 4)
    r.lompat(awal)
    r.tandai(akhir)
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 9, ada)
    lempar(r, "Akhiran nama alamat jaringan tidak sah.")
    r.tandai(ada)
    # URI bersih: https://host + jalur + ?tanya
    r.panggil(0x6E, indeks(URI_JAVA, "getRawPath", (TEKS_JAVA, [])),
              [1])
    r.hasil_panggilan(9, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 9, ada)
    r.const_teks(9, p.indeks_string_dari("/"))
    r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [9])
    r.hasil_panggilan(8)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 8, ada)
    r.const_teks(9, p.indeks_string_dari("/"))
    r.tandai(ada)
    r.panggil(0x6E, indeks(URI_JAVA, "getRawQuery", (TEKS_JAVA, [])),
              [1])
    r.hasil_panggilan(10, objek=True)
    r.buat_objek(3, p.indeks_tipe_dari(PEMBANGUN_TEKS))
    r.panggil(0x70, indeks(PEMBANGUN_TEKS, "<init>", (KOSONG, [])), [3])
    for reg in (None, 2, 9):
        if reg is None:
            r.const_teks(7, p.indeks_string_dari("https://"))
            reg = 7
        r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                               (PEMBANGUN_TEKS, [TEKS_JAVA])),
                  [3, reg])
        r.hasil_panggilan(3, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 10, ada)
    r.const_teks(7, p.indeks_string_dari("?"))
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [3, 7])
    r.hasil_panggilan(3, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [3, 10])
    r.hasil_panggilan(3, objek=True)
    r.tandai(ada)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "toString",
                           (TEKS_JAVA, [])), [3])
    r.hasil_panggilan(0, objek=True)
    r.buat_objek(1, p.indeks_tipe_dari(URI_JAVA))
    r.panggil(0x70, indeks(URI_JAVA, "<init>", (KOSONG, [TEKS_JAVA])),
              [1, 0])
    r.kembali(1, objek=True)
    penyusun.metode["periksaAlamat$jaringan"].kode = dex.Kode(
        13, 2, 3, r.selesai())

    def lempar_diri(r, diri, pesan, reg_sementara):
        r.const_teks(reg_sementara, p.indeks_string_dari(pesan))
        r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                               (KOSONG, [TEKS_JAVA])),
                  [diri, reg_sementara])
        r.const_bilangan(reg_sementara, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali

    def tutup_aman(r, reg_soket, reg_galat):
        """Tutup soket; galat saat menutup tidak menutupi galat
        utama yang sedang ditangani."""
        label_akhir = r.label_baru()
        label_penangkap = r.label_baru()
        awal = r.letak
        r.panggil(0x6E, indeks(SOKET, "close", (KOSONG, [])),
                  [reg_soket])
        r.tandai(label_akhir)
        r.coba.append((awal, label_akhir, label_penangkap))
        label_lanjut = r.label_baru()
        r.lompat(label_lanjut)
        r.tandai(label_penangkap)
        r.pindah_pengecualian(reg_galat)
        r.tandai(label_lanjut)

    # bacaBaris$jaringan(InputStream) -> teks atau kosong.
    # Satu baris balasan HTTP, paling banyak 8.192 byte; akhir
    # baris \n dan \r di ujung dibuang. Kosong (null) bila
    # aliran habis sebelum byte pertama.
    r = Perakit()
    # register: 0 penampung, 1 byte dibaca, 2 sementara objek,
    # 3 sementara angka, 4 diri, 5 aliran
    r.buat_objek(0, p.indeks_tipe_dari(PENAMPUNG_BYTE))
    r.panggil(0x70, indeks(PENAMPUNG_BYTE, "<init>", (KOSONG, [])),
              [0])
    putaran = r.label_baru()
    selesai_baris = r.label_baru()
    r.tandai(putaran)
    r.panggil(0x6E, indeks(ALIRAN_MASUK, "read", (BILANGAN, [])),
              [5])
    r.hasil_panggilan(1)
    habis = r.label_baru()
    r.const_bilangan(3, -1)
    r.lompat_jika(0x32, 1, 3, habis)
    r.const_bilangan(3, 10)
    r.lompat_jika(0x32, 1, 3, selesai_baris)
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "write",
                           (KOSONG, [BILANGAN])), [0, 1])
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "size", (BILANGAN, [])),
              [0])
    r.hasil_panggilan(3)
    aman = r.label_baru()
    r.const_bilangan(1, 8192)
    r.lompat_jika(0x37, 3, 1, aman)
    lempar_diri(r, 4, "Balasan jaringan tidak sah.", 2)
    r.tandai(aman)
    r.lompat(putaran)
    r.tandai(habis)
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "size", (BILANGAN, [])),
              [0])
    r.hasil_panggilan(3)
    ada_isi = r.label_baru()
    r.lompat_jika_nol(0x39, 3, ada_isi)
    r.const_bilangan(2, 0)
    r.kembali(2, objek=True)
    r.tandai(ada_isi)
    r.tandai(selesai_baris)
    r.const_teks(2, p.indeks_string_dari("UTF-8"))
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "toString",
                           (TEKS_JAVA, [TEKS_JAVA])), [0, 2])
    r.hasil_panggilan(2, objek=True)
    r.const_teks(0, p.indeks_string_dari("\r"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "endsWith",
                           (BENAR_SALAH, [TEKS_JAVA])), [2, 0])
    r.hasil_panggilan(3)
    pulang = r.label_baru()
    r.lompat_jika_nol(0x38, 3, pulang)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [2])
    r.hasil_panggilan(3)
    r.const_bilangan(1, 1)
    r.hitung(0x91, 3, 3, 1)
    r.const_bilangan(1, 0)
    r.panggil(0x6E, indeks(TEKS_JAVA, "substring",
                           (TEKS_JAVA, [BILANGAN, BILANGAN])),
              [2, 1, 3])
    r.hasil_panggilan(2, objek=True)
    r.tandai(pulang)
    r.kembali(2, objek=True)
    penyusun.metode["bacaBaris$jaringan"].kode = dex.Kode(
        6, 2, 3, r.selesai())

    # bacaTepat$jaringan(InputStream, penampung, jumlah):
    # baca tepat sejumlah byte isi; terputus atau melewati
    # batas byte menjadi Kesalahan Indonesia.
    r = Perakit()
    # register: 0 buf, 1 mau baca, 2 dibaca, 3 sementara angka,
    # 4 sementara objek, 5 diri, 6 aliran, 7 penampung, 8 jumlah
    r.const_bilangan(3, 8192)
    r.buat_larik(0, 3, p.indeks_tipe_dari(LARIK_BYTE))
    putaran = r.label_baru()
    akhir = r.label_baru()
    r.tandai(putaran)
    r.lompat_jika_nol(0x3D, 8, akhir)  # jumlah <= 0
    r.pindah(1, 8)
    r.const_bilangan(3, 8192)
    cukup = r.label_baru()
    r.lompat_jika(0x37, 1, 3, cukup)
    r.pindah(1, 3)
    r.tandai(cukup)
    r.const_bilangan(3, 0)
    r.panggil(0x6E, indeks(ALIRAN_MASUK, "read",
                           (BILANGAN, [LARIK_BYTE, BILANGAN,
                                       BILANGAN])),
              [6, 0, 3, 1])
    r.hasil_panggilan(2)
    bukan_habis = r.label_baru()
    r.const_bilangan(3, -1)
    r.lompat_jika(0x33, 2, 3, bukan_habis)
    lempar_diri(r, 5, "Balasan jaringan terputus.", 4)
    r.tandai(bukan_habis)
    r.const_bilangan(3, 0)
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "write",
                           (KOSONG, [LARIK_BYTE, BILANGAN,
                                     BILANGAN])), [7, 0, 3, 2])
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "size", (BILANGAN, [])),
              [7])
    r.hasil_panggilan(3)
    aman = r.label_baru()
    r.ambil_medan(4, 5, p.indeks_medan_dari(
        kelas, "batasIsiJaringan", BILANGAN), "angka")
    r.lompat_jika(0x37, 3, 4, aman)
    lempar_diri(r, 5, "Isi jaringan terlalu besar.", 4)
    r.tandai(aman)
    r.hitung(0x91, 8, 8, 2)
    r.lompat(putaran)
    r.tandai(akhir)
    r.kembali()
    penyusun.metode["bacaTepat$jaringan"].kode = dex.Kode(
        9, 4, 4, r.selesai())

    # sambungTls$jaringan(host, larik alamat terperiksa) ->
    # SSLSocket terpaku ke alamat itu. Soket TCP dibuka ke
    # alamat terperiksa satu per satu (alamat berikutnya
    # dicoba bila gagal sambung, tetap hanya alamat
    # terperiksa), lalu dibungkus TLS dengan nama host asli:
    # SNI dan endpoint identification HTTPS dipasang sebelum
    # jabat tangan, dan nama host diperiksa lagi sesudahnya
    # dengan pemeriksa bawaan sistem. Nama tidak cocok
    # langsung ditolak, tidak mencoba alamat lain.
    r = Perakit()
    # register: 0 urutan, 1 soket TCP, 2 soket TLS,
    # 3 parameter SSL, 4 daftar SNI, 5 nama SNI/sesi,
    # 6 sementara objek, 7 sementara angka,
    # 8 pesan gagal terakhir, 9 alamat satu, 10 pengecualian,
    # 11 diri, 12 host, 13 larik alamat
    r.const_bilangan(0, 0)
    r.const_bilangan(8, 0)
    putaran = r.label_baru()
    gagal_semua = r.label_baru()
    r.tandai(putaran)
    r.panjang_larik(7, 13)
    r.lompat_jika(0x35, 0, 7, gagal_semua)
    r.const_bilangan(1, 0)
    r.const_bilangan(2, 0)
    label_akhir_coba = r.label_baru()
    label_penangkap = r.label_baru()
    awal_coba = r.letak
    r.ambil_larik_objek(9, 13, 0)
    # Soft-fail ART: soket dibuat di v3, dipindah ke v1
    # sesudah konstruktor; v1 tak pernah uninitialized.
    r.buat_objek(3, p.indeks_tipe_dari(SOKET))
    r.panggil(0x70, indeks(SOKET, "<init>", (KOSONG, [])), [3])
    r.pindah(1, 3, objek=True)
    r.buat_objek(6, p.indeks_tipe_dari(ALAMAT_SOKET))
    r.const_bilangan(7, 443)
    r.panggil(0x70, indeks(ALAMAT_SOKET, "<init>",
                           (KOSONG, [ALAMAT_INET, BILANGAN])),
              [6, 9, 7])
    r.const_bilangan(7, 5000)
    r.panggil(0x6E, indeks(SOKET, "connect",
                           (KOSONG, [ALAMAT_SOKET_INDUK,
                                     BILANGAN])), [1, 6, 7])
    r.panggil(0x71, indeks(PABRIK_SSL, "getDefault",
                           (PABRIK_SOKET, [])), [])
    r.hasil_panggilan(6, objek=True)
    r.cek_jenis(6, p.indeks_tipe_dari(PABRIK_SSL))
    r.const_bilangan(7, 443)
    r.const_bilangan(5, 1)
    r.panggil(0x6E, indeks(PABRIK_SSL, "createSocket",
                           (SOKET, [SOKET, TEKS_JAVA, BILANGAN,
                                    BENAR_SALAH])),
              [6, 1, 12, 7, 5])
    r.hasil_panggilan(2, objek=True)
    r.cek_jenis(2, p.indeks_tipe_dari(SOKET_SSL))
    r.const_bilangan(7, 10000)
    r.panggil(0x6E, indeks(SOKET, "setSoTimeout",
                           (KOSONG, [BILANGAN])), [2, 7])
    r.panggil(0x6E, indeks(SOKET_SSL, "getSSLParameters",
                           (PARAMETER_SSL, [])), [2])
    r.hasil_panggilan(3, objek=True)
    r.buat_objek(4, p.indeks_tipe_dari(DAFTAR_JAVA))
    r.panggil(0x70, indeks(DAFTAR_JAVA, "<init>", (KOSONG, [])), [4])
    r.buat_objek(5, p.indeks_tipe_dari(NAMA_SNI))
    r.panggil(0x70, indeks(NAMA_SNI, "<init>", (KOSONG, [TEKS_JAVA])),
              [5, 12])
    r.panggil(0x6E, indeks(DAFTAR_JAVA, "add",
                           (BENAR_SALAH, [OBJEK])), [4, 5])
    r.hasil_panggilan(7)
    r.panggil(0x6E, indeks(PARAMETER_SSL, "setServerNames",
                           (KOSONG, [DAFTAR_JAVA_UMUM])), [3, 4])
    r.const_teks(6, p.indeks_string_dari("HTTPS"))
    r.panggil(0x6E, indeks(
        PARAMETER_SSL, "setEndpointIdentificationAlgorithm",
        (KOSONG, [TEKS_JAVA])), [3, 6])
    r.panggil(0x6E, indeks(SOKET_SSL, "setSSLParameters",
                           (KOSONG, [PARAMETER_SSL])), [2, 3])
    # Tahap 46: hanya TLSv1.3 dan TLSv1.2 yang dihidupkan,
    # sebelum jabat tangan; sertifikat sistem tidak pernah
    # dimatikan. Larik teksnya lahir dari split supaya tidak
    # butuh perintah isi larik baru.
    r.const_teks(6, p.indeks_string_dari("TLSv1.3,TLSv1.2"))
    r.const_teks(7, p.indeks_string_dari(","))
    r.panggil(0x6E, indeks(TEKS_JAVA, "split",
                           ("[Ljava/lang/String;", [TEKS_JAVA])),
              [6, 7])
    r.hasil_panggilan(6, objek=True)
    r.panggil(0x6E, indeks(SOKET_SSL, "setEnabledProtocols",
                           (KOSONG, ["[Ljava/lang/String;"])),
              [2, 6])
    r.panggil(0x6E, indeks(SOKET_SSL, "startHandshake",
                           (KOSONG, [])), [2])
    r.panggil(0x71, indeks(SAMBUNGAN_HTTPS,
                           "getDefaultHostnameVerifier",
                           (PEMERIKSA_NAMA, [])), [])
    r.hasil_panggilan(6, objek=True)
    r.panggil(0x6E, indeks(SOKET_SSL, "getSession",
                           (SESI_SSL, [])), [2])
    r.hasil_panggilan(5, objek=True)
    r.panggil(0x72, indeks(PEMERIKSA_NAMA, "verify",
                           (BENAR_SALAH, [TEKS_JAVA, SESI_SSL])),
              [6, 12, 5])
    r.hasil_panggilan(7)
    cocok = r.label_baru()
    r.lompat_jika_nol(0x39, 7, cocok)
    lempar_diri(r, 11, "Nama server tidak cocok dengan "
                "sertifikatnya.", 6)
    r.tandai(cocok)
    r.kembali(2, objek=True)
    r.tandai(label_akhir_coba)
    r.coba.append((awal_coba, label_akhir_coba, label_penangkap))
    r.lompat(gagal_semua)
    r.tandai(label_penangkap)
    r.pindah_pengecualian(10)
    r.contoh_dari(7, 10, p.indeks_tipe_dari(kelas_k))
    bukan_kesalahan = r.label_baru()
    r.lompat_jika_nol(0x38, 7, bukan_kesalahan)
    # Kesalahan kita (nama sertifikat tidak cocok): berhenti,
    # jangan mencoba alamat lain.
    ada_tls = r.label_baru()
    r.lompat_jika_nol(0x38, 2, ada_tls)
    tutup_aman(r, 2, 6)
    r.tandai(ada_tls)
    r.lempar(10)
    r.tandai(bukan_kesalahan)
    r.panggil(0x6E, indeks(LEMPARAN, "getMessage", (TEKS_JAVA, [])),
              [10])
    r.hasil_panggilan(8, objek=True)
    ada_tls = r.label_baru()
    lanjut = r.label_baru()
    r.lompat_jika_nol(0x38, 2, ada_tls)
    tutup_aman(r, 2, 6)
    r.lompat(lanjut)
    r.tandai(ada_tls)
    ada_tcp = r.label_baru()
    r.lompat_jika_nol(0x38, 1, ada_tcp)
    tutup_aman(r, 1, 6)
    r.tandai(ada_tcp)
    r.tandai(lanjut)
    r.const_bilangan(7, 1)
    r.hitung(0x90, 0, 0, 7)
    r.lompat(putaran)
    r.tandai(gagal_semua)
    ada_pesan = r.label_baru()
    r.lompat_jika_nol(0x39, 8, ada_pesan)
    lempar_diri(r, 11, "Server tidak bisa disambung.", 6)
    r.tandai(ada_pesan)
    r.buat_objek(6, p.indeks_tipe_dari(PEMBANGUN_TEKS))
    r.panggil(0x70, indeks(PEMBANGUN_TEKS, "<init>", (KOSONG, [])),
              [6])
    r.const_teks(7, p.indeks_string_dari("Jaringan gagal: "))
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [6, 7])
    r.hasil_panggilan(6, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [6, 8])
    r.hasil_panggilan(6, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "toString",
                           (TEKS_JAVA, [])), [6])
    r.hasil_panggilan(6, objek=True)
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [11, 6])
    r.const_bilangan(6, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.const_bilangan(2, 0)
    r.kembali(2, objek=True)
    penyusun.metode["sambungTls$jaringan"].kode = dex.Kode(
        14, 3, 5, r.selesai(), coba=r.coba_terurai)

    # ambilLangsung$jaringan(teks, daftar tuan) -> teks, di
    # utas pekerja. Permintaan HTTP/1.1 ditulis manual di
    # atas soket TLS terpaku; balasan dibaca menurut
    # Content-Length atau chunked (RFC 9112), tanpa
    # Accept-Encoding gzip. Daftar tuan kosong (null) adalah
    # pintu lama ambilTeks; daftar terisi adalah ambilTeksAman
    # tahap 46 (tuan persis sebelum DNS/soket, pengalihan
    # ditolak tidak diikuti).
    r = Perakit()
    # register: 0 alamat kini, 1 uri, 2 host/sementara,
    # 3 larik alamat DNS/sementara, 4 banyak pengalihan,
    # 5 soket TLS, 6 kode status, 7 lokasi pengalihan,
    # 8 aliran, 9 penampung isi, 10 baris/buf,
    # 11 panjang isi (-1 sampai tutup, -2 chunked)/ukuran,
    # 12 sementara objek, 13 sementara angka,
    # 14 jenis isi/hasil, 15 diri, 16 alamat masukan,
    # 17 daftar tuan masukan (null untuk ambilTeks lama)
    def lempar15(pesan, reg=12):
        r.const_teks(reg, p.indeks_string_dari(pesan))
        r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                               (KOSONG, [TEKS_JAVA])), [15, reg])
        r.const_bilangan(reg, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali

    label_akhir_coba = r.label_baru()
    label_penangkap = r.label_baru()
    awal_coba = r.letak
    r.pindah16(0, 16, objek=True)
    r.const_bilangan(4, 0)  # banyak pengalihan
    r.const_bilangan(5, 0)  # belum ada soket
    putaran = r.label_baru()
    r.tandai(putaran)
    r.panggil(0x6E, indeks(kelas, "periksaAlamat$jaringan",
                           (URI_JAVA, [TEKS_JAVA])), [15, 0])
    r.hasil_panggilan(1, objek=True)
    r.panggil(0x6E, indeks(URI_JAVA, "getHost", (TEKS_JAVA, [])), [1])
    r.hasil_panggilan(2, objek=True)
    # Tahap 46: daftar tuan diperiksa persis sebelum DNS dan
    # sebelum soket apa pun dibuka; http/port/IP mentah/nama
    # lokal sudah ditolak periksaAlamat di atas, jadi alamat
    # buruk tidak pernah menyentuh jaringan.
    r.pindah16(3, 17, objek=True)
    tanpa_daftar = r.label_baru()
    r.lompat_jika_nol(0x38, 3, tanpa_daftar)
    r.panggil(0x6E, indeks(kelas, "periksaDaftarTuan$jaringan",
                           (BENAR_SALAH, [TEKS_JAVA, DAFTAR_JAVA])),
              [15, 2, 3])
    r.hasil_panggilan(12)
    tuan_sah = r.label_baru()
    r.lompat_jika_nol(0x39, 12, tuan_sah)
    lempar15("Tuan alamat tidak ada di daftar tuan yang "
             "diizinkan.")
    r.tandai(tuan_sah)
    r.tandai(tanpa_daftar)
    r.panggil(0x71, indeks(ALAMAT_INET, "getAllByName",
                           (LARIK_ALAMAT, [TEKS_JAVA])), [2])
    r.hasil_panggilan(3, objek=True)
    r.panjang_larik(13, 3)
    r.const_bilangan(11, 0)
    awal_dns = r.label_baru()
    akhir_dns = r.label_baru()
    r.tandai(awal_dns)
    r.lompat_jika(0x35, 11, 13, akhir_dns)
    r.ambil_larik_objek(12, 3, 11)
    r.panggil(0x6E, indeks(kelas, "alamatTerlarang$jaringan",
                           (BENAR_SALAH, [ALAMAT_INET])), [15, 12])
    r.hasil_panggilan(12)
    aman = r.label_baru()
    r.lompat_jika_nol(0x38, 12, aman)
    lempar15("Alamat jaringan menunjuk ke jaringan pribadi, "
             "jadi ditolak.")
    r.tandai(aman)
    r.const_bilangan(12, 1)
    r.hitung(0x90, 11, 11, 12)
    r.lompat(awal_dns)
    r.tandai(akhir_dns)
    # Sambungan terpaku ke alamat terperiksa di atas.
    r.panggil(0x6E, indeks(kelas, "sambungTls$jaringan",
                           (SOKET_SSL, [TEKS_JAVA, LARIK_ALAMAT])),
              [15, 2, 3])
    r.hasil_panggilan(5, objek=True)
    # Permintaan manual: GET jalur?tanya, Host nama asli.
    r.panggil(0x6E, indeks(URI_JAVA, "getRawPath", (TEKS_JAVA, [])),
              [1])
    r.hasil_panggilan(10, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 10, ada)
    r.const_teks(10, p.indeks_string_dari("/"))
    r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [10])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 13, ada)
    r.const_teks(10, p.indeks_string_dari("/"))
    r.tandai(ada)
    r.panggil(0x6E, indeks(URI_JAVA, "getRawQuery", (TEKS_JAVA, [])),
              [1])
    r.hasil_panggilan(12, objek=True)
    r.buat_objek(14, p.indeks_tipe_dari(PEMBANGUN_TEKS))
    r.panggil(0x70, indeks(PEMBANGUN_TEKS, "<init>", (KOSONG, [])),
              [14])
    # Pilihan 23: cara 2 kirimTeksAman memakai POST,
    # cara lain GET; isi kiriman disiapkan byte UTF-8
    # di register 9 dan panjangnya di 11 sebelum kepala
    # ditulis, berbatas 262144 byte.
    r.ambil_medan(13, 15, p.indeks_medan_dari(
        kelas, "caraJaringan", BILANGAN), "angka")
    bukan_post = r.label_baru()
    r.const_bilangan(3, 2)
    r.lompat_jika(0x33, 13, 3, bukan_post)
    r.ambil_medan(9, 15, p.indeks_medan_dari(
        kelas, "isiKirimJaringan", TEKS_JAVA), "teks")
    ada_isi = r.label_baru()
    r.lompat_jika_nol(0x39, 9, ada_isi)
    r.const_teks(9, p.indeks_string_dari(""))
    r.tandai(ada_isi)
    r.const_teks(12, p.indeks_string_dari("UTF-8"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "getBytes",
                           (LARIK_BYTE, [TEKS_JAVA])),
              [9, 12])
    r.hasil_panggilan(9, objek=True)
    r.panjang_larik(11, 9)
    isi_cukup = r.label_baru()
    r.const_bilangan(3, 262144)
    r.lompat_jika(0x37, 11, 3, isi_cukup)
    lempar15("Isi kiriman terlalu besar, paling banyak "
             "262144 byte.")
    r.tandai(isi_cukup)
    r.const_teks(13, p.indeks_string_dari("POST "))
    r.lompat(bukan_post)
    # (label bukan_post dipakai dua arti di bawah)
    r.tandai(bukan_post)
    r.ambil_medan(3, 15, p.indeks_medan_dari(
        kelas, "caraJaringan", BILANGAN), "angka")
    cara_post = r.label_baru()
    r.const_bilangan(12, 2)
    r.lompat_jika(0x32, 3, 12, cara_post)
    r.const_teks(13, p.indeks_string_dari("GET "))
    r.tandai(cara_post)
    for reg in (13, 10):
        if True:
            pass
        else:
            reg = 13
        r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                               (PEMBANGUN_TEKS, [TEKS_JAVA])),
                  [14, reg])
        r.hasil_panggilan(14, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 12, ada)
    r.const_teks(13, p.indeks_string_dari("?"))
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [14, 13])
    r.hasil_panggilan(14, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [14, 12])
    r.hasil_panggilan(14, objek=True)
    r.tandai(ada)
    for potongan, reg in ((" HTTP/1.1\r\nHost: ", None),
                          (None, 2)):
        if reg is None:
            r.const_teks(13, p.indeks_string_dari(potongan))
            reg = 13
        r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                               (PEMBANGUN_TEKS, [TEKS_JAVA])),
                  [14, reg])
        r.hasil_panggilan(14, objek=True)
    # Ekor kepala per cara: byte menerima apa pun,
    # POST membawa jenis dan panjang isi, teks lama
    # persis seperti semula.
    r.ambil_medan(13, 15, p.indeks_medan_dari(
        kelas, "caraJaringan", BILANGAN), "angka")
    ekor_cek = r.label_baru()
    ekor_teks = r.label_baru()
    r.const_bilangan(3, 3)
    r.lompat_jika(0x33, 13, 3, ekor_cek)
    r.const_teks(13, p.indeks_string_dari(
        "\r\nAccept: */*\r\nAccept-Encoding: identity"
        "\r\nConnection: close\r\n\r\n"))
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])),
              [14, 13])
    r.hasil_panggilan(14, objek=True)
    ekor_selesai = r.label_baru()
    r.lompat(ekor_selesai)
    r.tandai(ekor_cek)
    r.const_bilangan(3, 2)
    r.lompat_jika(0x33, 13, 3, ekor_teks)
    r.const_teks(13, p.indeks_string_dari(
        "\r\nAccept: text/plain, application/json"
        "\r\nContent-Type: text/plain; charset=utf-8"
        "\r\nContent-Length: "))
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])),
              [14, 13])
    r.hasil_panggilan(14, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [BILANGAN])),
              [14, 11])
    r.hasil_panggilan(14, objek=True)
    r.const_teks(13, p.indeks_string_dari(
        "\r\nAccept-Encoding: identity"
        "\r\nConnection: close\r\n\r\n"))
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])),
              [14, 13])
    r.hasil_panggilan(14, objek=True)
    r.lompat(ekor_selesai)
    r.tandai(ekor_teks)
    r.const_teks(13, p.indeks_string_dari(
        "\r\nAccept: text/plain, "
        "application/json\r\nAccept-Encoding: "
        "identity\r\nConnection: close\r\n\r\n"))
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])),
              [14, 13])
    r.hasil_panggilan(14, objek=True)
    r.tandai(ekor_selesai)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "toString",
                           (TEKS_JAVA, [])), [14])
    r.hasil_panggilan(14, objek=True)
    r.panggil(0x6E, indeks(SOKET_SSL, "getOutputStream",
                           (ALIRAN_KELUAR, [])), [5])
    r.hasil_panggilan(8, objek=True)
    r.const_teks(12, p.indeks_string_dari("UTF-8"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "getBytes",
                           (LARIK_BYTE, [TEKS_JAVA])), [14, 12])
    r.hasil_panggilan(10, objek=True)
    r.panggil(0x6E, indeks(ALIRAN_KELUAR, "write",
                           (KOSONG, [LARIK_BYTE])), [8, 10])
    r.ambil_medan(13, 15, p.indeks_medan_dari(
        kelas, "caraJaringan", BILANGAN), "angka")
    tanpa_isi = r.label_baru()
    r.const_bilangan(3, 2)
    r.lompat_jika(0x33, 13, 3, tanpa_isi)
    r.panggil(0x6E, indeks(ALIRAN_KELUAR, "write",
                           (KOSONG, [LARIK_BYTE])), [8, 9])
    r.tandai(tanpa_isi)
    r.panggil(0x6E, indeks(ALIRAN_KELUAR, "flush", (KOSONG, [])), [8])
    r.panggil(0x6E, indeks(SOKET_SSL, "getInputStream",
                           (ALIRAN_MASUK, [])), [5])
    r.hasil_panggilan(8, objek=True)
    # Baris status dan kepala; balasan sementara 1xx (selain
    # 101) dibuang dan status berikutnya dibaca.
    status_putaran = r.label_baru()
    r.tandai(status_putaran)
    r.const_bilangan(7, 0)
    r.const_bilangan(14, 0)
    r.const_bilangan(11, -1)
    r.const_bilangan(13, 0)
    r.simpan_medan(13, 15, p.indeks_medan_dari(
        kelas, "totalKepalaJaringan", BILANGAN), "angka")
    r.panggil(0x6E, indeks(kelas, "bacaBaris$jaringan",
                           (TEKS_JAVA, [ALIRAN_MASUK])), [15, 8])
    r.hasil_panggilan(10, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 10, ada)
    lempar15("Server tidak menjawab.")
    r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [10])
    r.hasil_panggilan(13)
    r.const_bilangan(12, 2)
    r.hitung(0x90, 13, 13, 12)
    r.simpan_medan(13, 15, p.indeks_medan_dari(
        kelas, "totalKepalaJaringan", BILANGAN), "angka")
    r.const_teks(12, p.indeks_string_dari("HTTP/"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "startsWith",
                           (BENAR_SALAH, [TEKS_JAVA])), [10, 12])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 13, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.const_teks(12, p.indeks_string_dari(" "))
    r.panggil(0x6E, indeks(TEKS_JAVA, "indexOf",
                           (BILANGAN, [TEKS_JAVA])), [10, 12])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.const_bilangan(3, 0)
    r.lompat_jika(0x35, 13, 3, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.pindah(6, 13)
    r.const_bilangan(3, 4)
    r.hitung(0x90, 6, 6, 3)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [10])
    r.hasil_panggilan(3)
    ada = r.label_baru()
    r.lompat_jika(0x37, 6, 3, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.const_bilangan(6, 0)
    for geser in (1, 2, 3):
        r.const_bilangan(3, geser)
        r.hitung(0x90, 12, 13, 3)
        r.panggil(0x6E, indeks(TEKS_JAVA, "charAt",
                               ("C", [BILANGAN])), [10, 12])
        r.hasil_panggilan(12)
        ada = r.label_baru()
        r.const_bilangan(3, 48)
        r.lompat_jika(0x35, 12, 3, ada)
        lempar15("Balasan jaringan tidak sah.")
        r.tandai(ada)
        ada = r.label_baru()
        r.const_bilangan(3, 57)
        r.lompat_jika(0x37, 12, 3, ada)
        lempar15("Balasan jaringan tidak sah.")
        r.tandai(ada)
        r.const_bilangan(3, 48)
        r.hitung(0x91, 12, 12, 3)
        r.const_bilangan(3, 10)
        r.hitung(0x92, 6, 6, 3)
        r.hitung(0x90, 6, 6, 12)
    # Kepala balasan sampai baris kosong.
    kepala_putaran = r.label_baru()
    kepala_selesai = r.label_baru()
    r.tandai(kepala_putaran)
    r.panggil(0x6E, indeks(kelas, "bacaBaris$jaringan",
                           (TEKS_JAVA, [ALIRAN_MASUK])), [15, 8])
    r.hasil_panggilan(10, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 10, ada)
    lempar15("Balasan jaringan terputus.")
    r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [10])
    r.hasil_panggilan(13)
    r.lompat_jika_nol(0x38, 13, kepala_selesai)
    # Tahap 46: total kepala (status + semua baris kepala)
    # paling banyak 65536; baris tunggal sudah dibatasi
    # 8192 oleh bacaBaris, ini menutup kepala banyak baris.
    r.ambil_medan(12, 15, p.indeks_medan_dari(
        kelas, "totalKepalaJaringan", BILANGAN), "angka")
    r.hitung(0x90, 12, 12, 13)
    r.const_bilangan(13, 2)
    r.hitung(0x90, 12, 12, 13)
    r.simpan_medan(12, 15, p.indeks_medan_dari(
        kelas, "totalKepalaJaringan", BILANGAN), "angka")
    ada = r.label_baru()
    r.const_bilangan(13, 65536)
    r.lompat_jika(0x37, 12, 13, ada)
    lempar15("Kepala jawaban server terlalu besar.")
    r.tandai(ada)
    r.const_teks(12, p.indeks_string_dari(":"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "indexOf",
                           (BILANGAN, [TEKS_JAVA])), [10, 12])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.const_bilangan(3, 0)
    r.lompat_jika(0x36, 13, 3, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.const_bilangan(3, 0)
    r.panggil(0x6E, indeks(TEKS_JAVA, "substring",
                           (TEKS_JAVA, [BILANGAN, BILANGAN])),
              [10, 3, 13])
    r.hasil_panggilan(12, objek=True)
    r.panggil(0x6E, indeks(TEKS_JAVA, "trim", (TEKS_JAVA, [])), [12])
    r.hasil_panggilan(12, objek=True)
    r.panggil(0x6E, indeks(TEKS_JAVA, "toLowerCase", (TEKS_JAVA, [])),
              [12])
    r.hasil_panggilan(12, objek=True)
    r.const_bilangan(3, 1)
    r.hitung(0x90, 13, 13, 3)
    r.panggil(0x6E, indeks(TEKS_JAVA, "substring",
                           (TEKS_JAVA, [BILANGAN])), [10, 13])
    r.hasil_panggilan(10, objek=True)
    r.panggil(0x6E, indeks(TEKS_JAVA, "trim", (TEKS_JAVA, [])), [10])
    r.hasil_panggilan(10, objek=True)

    def kepala_bernama(nama_kepala):
        """Lompat ke label berikut bila nama kepala bukan ini."""
        bukan = r.label_baru()
        r.const_teks(13, p.indeks_string_dari(nama_kepala))
        r.panggil(0x6E, indeks(TEKS_JAVA, "equals",
                               (BENAR_SALAH, [OBJEK])), [12, 13])
        r.hasil_panggilan(13)
        r.lompat_jika_nol(0x38, 13, bukan)
        return bukan

    bukan = kepala_bernama("location")
    r.pindah(7, 10, objek=True)
    r.lompat(kepala_putaran)
    r.tandai(bukan)
    bukan = kepala_bernama("content-type")
    r.pindah(14, 10, objek=True)
    r.lompat(kepala_putaran)
    r.tandai(bukan)
    bukan = kepala_bernama("content-length")
    # Urai angka panjang isi; dobel berbeda atau bersama
    # chunked ditolak (RFC 9112: keduanya rawan selundupan).
    r.const_bilangan(9, 0)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [10])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 13, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.const_bilangan(12, 0)
    urai_putaran = r.label_baru()
    urai_selesai = r.label_baru()
    r.tandai(urai_putaran)
    r.lompat_jika(0x35, 12, 13, urai_selesai)
    r.panggil(0x6E, indeks(TEKS_JAVA, "charAt",
                           ("C", [BILANGAN])), [10, 12])
    r.hasil_panggilan(2)
    ada = r.label_baru()
    r.const_bilangan(3, 48)
    r.lompat_jika(0x35, 2, 3, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    ada = r.label_baru()
    r.const_bilangan(3, 57)
    r.lompat_jika(0x37, 2, 3, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.const_bilangan(3, 48)
    r.hitung(0x91, 2, 2, 3)
    r.const_bilangan(3, 10)
    r.hitung(0x92, 9, 9, 3)
    r.hitung(0x90, 9, 9, 2)
    ada = r.label_baru()
    r.ambil_medan(3, 15, p.indeks_medan_dari(
        kelas, "batasIsiJaringan", BILANGAN), "angka")
    r.lompat_jika(0x37, 9, 3, ada)
    lempar15("Isi jaringan terlalu besar.")
    r.tandai(ada)
    r.const_bilangan(3, 1)
    r.hitung(0x90, 12, 12, 3)
    r.lompat(urai_putaran)
    r.tandai(urai_selesai)
    ada = r.label_baru()
    r.const_bilangan(3, -2)
    r.lompat_jika(0x33, 11, 3, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    ada = r.label_baru()
    r.const_bilangan(3, 0)
    r.lompat_jika(0x34, 11, 3, ada)
    r.lompat_jika(0x32, 11, 9, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.pindah(11, 9)
    r.lompat(kepala_putaran)
    r.tandai(bukan)
    bukan = kepala_bernama("transfer-encoding")
    r.panggil(0x6E, indeks(TEKS_JAVA, "toLowerCase", (TEKS_JAVA, [])),
              [10])
    r.hasil_panggilan(10, objek=True)
    r.const_teks(13, p.indeks_string_dari("chunked"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "contains",
                           (BENAR_SALAH, [RANGKAIAN])), [10, 13])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 13, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    ada = r.label_baru()
    r.const_bilangan(3, 0)
    r.lompat_jika(0x34, 11, 3, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.const_bilangan(11, -2)
    r.lompat(kepala_putaran)
    r.tandai(bukan)
    bukan = kepala_bernama("content-encoding")
    r.panggil(0x6E, indeks(TEKS_JAVA, "toLowerCase", (TEKS_JAVA, [])),
              [10])
    r.hasil_panggilan(10, objek=True)
    r.const_teks(13, p.indeks_string_dari("identity"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "equals",
                           (BENAR_SALAH, [OBJEK])), [10, 13])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 13, ada)
    lempar15("Isi jaringan memakai pengkodean yang belum "
            "didukung.")
    r.tandai(ada)
    r.lompat(kepala_putaran)
    r.tandai(bukan)
    r.lompat(kepala_putaran)
    r.tandai(kepala_selesai)
    # Balasan sementara 1xx selain 101: buang, baca lagi.
    bukan_sementara = r.label_baru()
    r.const_bilangan(13, 100)
    r.lompat_jika(0x34, 6, 13, bukan_sementara)
    r.const_bilangan(13, 200)
    r.lompat_jika(0x35, 6, 13, bukan_sementara)
    r.const_bilangan(13, 101)
    r.lompat_jika(0x32, 6, 13, bukan_sementara)
    r.lompat(status_putaran)
    r.tandai(bukan_sementara)
    # Pengalihan 301/302/303/307/308: pintu lama memeriksa
    # ulang dari awal (paling banyak tiga kali); ambilTeksAman
    # tahap 46 menolaknya dan tidak mengikuti, soket pertama
    # ditutup dan tujuan pengalihan tidak pernah disambung.
    for kode_alih in (301, 302, 303, 307, 308):
        cocok = r.label_baru()
        r.const_bilangan(13, kode_alih)
        r.lompat_jika(0x32, 6, 13, cocok)
        berikut = r.label_baru()
        r.lompat(berikut)
        r.tandai(cocok)
        r.pindah16(12, 17, objek=True)
        ikut_lama = r.label_baru()
        r.lompat_jika_nol(0x38, 12, ikut_lama)
        tutup_aman(r, 5, 13)
        r.const_bilangan(5, 0)
        lempar15("Server mengalihkan alamat, dan pengalihan "
                 "ditolak.")
        r.tandai(ikut_lama)
        tutup_aman(r, 5, 12)
        r.const_bilangan(5, 0)
        ada = r.label_baru()
        r.lompat_jika_nol(0x39, 7, ada)
        lempar15("Pengalihan jaringan tidak membawa tujuan.")
        r.tandai(ada)
        r.const_bilangan(13, 1)
        r.hitung(0x90, 4, 4, 13)
        ada = r.label_baru()
        r.const_bilangan(13, 3)
        r.lompat_jika(0x37, 4, 13, ada)
        lempar15("Pengalihan jaringan terlalu banyak.")
        r.tandai(ada)
        r.panggil(0x6E, indeks(URI_JAVA, "resolve",
                               (URI_JAVA, [TEKS_JAVA])), [1, 7])
        r.hasil_panggilan(1, objek=True)
        r.panggil(0x6E, indeks(URI_JAVA, "toString",
                               (TEKS_JAVA, [])), [1])
        r.hasil_panggilan(0, objek=True)
        r.lompat(putaran)
        r.tandai(berikut)
    ada = r.label_baru()
    r.const_bilangan(13, 200)
    r.lompat_jika(0x32, 6, 13, ada)
    # POST aman menerima 201-299 juga (dibuat/diterima).
    r.ambil_medan(13, 15, p.indeks_medan_dari(
        kelas, "caraJaringan", BILANGAN), "angka")
    bukan_2xx = r.label_baru()
    r.const_bilangan(3, 2)
    r.lompat_jika(0x33, 13, 3, bukan_2xx)
    r.const_bilangan(13, 200)
    r.lompat_jika(0x34, 6, 13, bukan_2xx)
    r.const_bilangan(13, 300)
    r.lompat_jika(0x34, 6, 13, ada)
    r.tandai(bukan_2xx)
    r.buat_objek(12, p.indeks_tipe_dari(PEMBANGUN_TEKS))
    r.panggil(0x70, indeks(PEMBANGUN_TEKS, "<init>", (KOSONG, [])),
              [12])
    r.const_teks(14, p.indeks_string_dari("Server menjawab kode "))
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [12, 14])
    r.hasil_panggilan(12, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [BILANGAN])), [12, 6])
    r.hasil_panggilan(12, objek=True)
    r.const_teks(14, p.indeks_string_dari("."))
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [12, 14])
    r.hasil_panggilan(12, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "toString",
                           (TEKS_JAVA, [])), [12])
    r.hasil_panggilan(12, objek=True)
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [15, 12])
    r.const_bilangan(12, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.tandai(ada)
    # Jenis isi hanya teks atau json; cara byte
    # menerima jenis apa pun (katalog/APK).
    r.ambil_medan(13, 15, p.indeks_medan_dari(
        kelas, "caraJaringan", BILANGAN), "angka")
    jenis_byte = r.label_baru()
    r.const_bilangan(3, 3)
    r.lompat_jika(0x32, 13, 3, jenis_byte)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 14, ada)
    lempar15("Isi jaringan bukan teks.")
    r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "toLowerCase", (TEKS_JAVA, [])),
              [14])
    r.hasil_panggilan(14, objek=True)
    r.const_teks(12, p.indeks_string_dari("text/"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "startsWith",
                           (BENAR_SALAH, [TEKS_JAVA])), [14, 12])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 13, ada)
    r.const_teks(12, p.indeks_string_dari("application/json"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "contains",
                           (BENAR_SALAH, [RANGKAIAN])), [14, 12])
    r.hasil_panggilan(13)
    ada2 = r.label_baru()
    r.lompat_jika_nol(0x39, 13, ada2)
    lempar15("Isi jaringan bukan teks.")
    r.tandai(ada2)
    r.tandai(ada)
    r.tandai(jenis_byte)
    # Isi menurut panjang, chunked, atau sampai sambungan tutup.
    r.buat_objek(9, p.indeks_tipe_dari(PENAMPUNG_BYTE))
    r.panggil(0x70, indeks(PENAMPUNG_BYTE, "<init>", (KOSONG, [])),
              [9])
    isi_selesai = r.label_baru()
    chunked = r.label_baru()
    r.const_bilangan(13, -2)
    r.lompat_jika(0x32, 11, 13, chunked)
    tepat = r.label_baru()
    r.const_bilangan(13, 0)
    r.lompat_jika(0x35, 11, 13, tepat)
    # Tanpa panjang: baca sampai server menutup (Connection:
    # close sudah diminta), tetap berbatas byte.
    r.const_bilangan(13, 8192)
    r.buat_larik(10, 13, p.indeks_tipe_dari(LARIK_BYTE))
    awal_baca = r.label_baru()
    r.tandai(awal_baca)
    r.const_bilangan(12, 0)
    r.const_bilangan(13, 8192)
    r.panggil(0x6E, indeks(ALIRAN_MASUK, "read",
                           (BILANGAN, [LARIK_BYTE, BILANGAN,
                                       BILANGAN])),
              [8, 10, 12, 13])
    r.hasil_panggilan(11)
    r.const_bilangan(13, -1)
    r.lompat_jika(0x32, 11, 13, isi_selesai)
    r.const_bilangan(12, 0)
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "write",
                           (KOSONG, [LARIK_BYTE, BILANGAN,
                                     BILANGAN])), [9, 10, 12, 11])
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "size", (BILANGAN, [])),
              [9])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.ambil_medan(12, 15, p.indeks_medan_dari(
        kelas, "batasIsiJaringan", BILANGAN), "angka")
    r.lompat_jika(0x37, 13, 12, ada)
    lempar15("Isi jaringan terlalu besar.")
    r.tandai(ada)
    r.lompat(awal_baca)
    r.tandai(tepat)
    r.panggil(0x6E, indeks(kelas, "bacaTepat$jaringan",
                           (KOSONG, [ALIRAN_MASUK, PENAMPUNG_BYTE,
                                     BILANGAN])), [15, 8, 9, 11])
    r.lompat(isi_selesai)
    r.tandai(chunked)
    potongan_putaran = r.label_baru()
    r.tandai(potongan_putaran)
    r.panggil(0x6E, indeks(kelas, "bacaBaris$jaringan",
                           (TEKS_JAVA, [ALIRAN_MASUK])), [15, 8])
    r.hasil_panggilan(10, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 10, ada)
    lempar15("Balasan jaringan terputus.")
    r.tandai(ada)
    # Ukuran potongan heksadesimal, boleh berujung ;tambahan.
    r.const_bilangan(11, 0)
    r.const_bilangan(2, 0)   # banyak digit heksa
    r.const_bilangan(12, 0)  # urutan huruf
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [10])
    r.hasil_panggilan(13)
    heksa_putaran = r.label_baru()
    heksa_selesai = r.label_baru()
    r.tandai(heksa_putaran)
    r.lompat_jika(0x35, 12, 13, heksa_selesai)
    r.panggil(0x6E, indeks(TEKS_JAVA, "charAt",
                           ("C", [BILANGAN])), [10, 12])
    r.hasil_panggilan(3)
    r.const_bilangan(7, 59)  # ;
    r.lompat_jika(0x32, 3, 7, heksa_selesai)
    r.const_bilangan(7, 32)  # spasi
    r.lompat_jika(0x32, 3, 7, heksa_selesai)
    digit_angka = r.label_baru()
    r.const_bilangan(7, 48)
    r.lompat_jika(0x34, 3, 7, digit_angka)
    r.const_bilangan(7, 57)
    r.lompat_jika(0x36, 3, 7, digit_angka)
    r.const_bilangan(7, 48)
    r.hitung(0x91, 3, 3, 7)
    digit_siap = r.label_baru()
    r.lompat(digit_siap)
    r.tandai(digit_angka)
    digit_kecil = r.label_baru()
    r.const_bilangan(7, 97)
    r.lompat_jika(0x34, 3, 7, digit_kecil)
    r.const_bilangan(7, 102)
    r.lompat_jika(0x36, 3, 7, digit_kecil)
    r.const_bilangan(7, 87)
    r.hitung(0x91, 3, 3, 7)
    r.lompat(digit_siap)
    r.tandai(digit_kecil)
    r.const_bilangan(7, 65)
    ada = r.label_baru()
    r.lompat_jika(0x35, 3, 7, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.const_bilangan(7, 70)
    ada = r.label_baru()
    r.lompat_jika(0x37, 3, 7, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.const_bilangan(7, 55)
    r.hitung(0x91, 3, 3, 7)
    r.tandai(digit_siap)
    r.const_bilangan(7, 16)
    r.hitung(0x92, 11, 11, 7)
    r.hitung(0x90, 11, 11, 3)
    ada = r.label_baru()
    r.ambil_medan(7, 15, p.indeks_medan_dari(
        kelas, "batasIsiJaringan", BILANGAN), "angka")
    r.lompat_jika(0x37, 11, 7, ada)
    lempar15("Isi jaringan terlalu besar.")
    r.tandai(ada)
    r.const_bilangan(7, 1)
    r.hitung(0x90, 2, 2, 7)
    r.hitung(0x90, 12, 12, 7)
    r.lompat(heksa_putaran)
    r.tandai(heksa_selesai)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 2, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    trailer = r.label_baru()
    r.lompat_jika_nol(0x38, 11, trailer)
    r.panggil(0x6E, indeks(kelas, "bacaTepat$jaringan",
                           (KOSONG, [ALIRAN_MASUK, PENAMPUNG_BYTE,
                                     BILANGAN])), [15, 8, 9, 11])
    r.panggil(0x6E, indeks(kelas, "bacaBaris$jaringan",
                           (TEKS_JAVA, [ALIRAN_MASUK])), [15, 8])
    r.hasil_panggilan(10, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 10, ada)
    lempar15("Balasan jaringan terputus.")
    r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [10])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 13, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.lompat(potongan_putaran)
    r.tandai(trailer)
    # Kepala penutup sesudah potongan nol sampai baris kosong;
    # sambungan tutup di sini ditoleransi.
    r.panggil(0x6E, indeks(kelas, "bacaBaris$jaringan",
                           (TEKS_JAVA, [ALIRAN_MASUK])), [15, 8])
    r.hasil_panggilan(10, objek=True)
    r.lompat_jika_nol(0x38, 10, isi_selesai)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [10])
    r.hasil_panggilan(13)
    r.lompat_jika_nol(0x38, 13, isi_selesai)
    r.lompat(trailer)
    r.tandai(isi_selesai)
    tutup_aman(r, 5, 12)
    r.const_bilangan(5, 0)
    r.ambil_medan(13, 15, p.indeks_medan_dari(
        kelas, "caraJaringan", BILANGAN), "angka")
    akhir_teks = r.label_baru()
    r.const_bilangan(3, 3)
    r.lompat_jika(0x33, 13, 3, akhir_teks)
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "toByteArray",
                           (LARIK_BYTE, [])), [9])
    r.hasil_panggilan(14, objek=True)
    r.simpan_medan(14, 15, p.indeks_medan_dari(
        kelas, "hasilByteJaringan", LARIK_BYTE), "byte")
    r.const_teks(14, p.indeks_string_dari(""))
    r.kembali(14, objek=True)
    r.tandai(akhir_teks)
    r.const_teks(12, p.indeks_string_dari("UTF-8"))
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "toString",
                           (TEKS_JAVA, [TEKS_JAVA])), [9, 12])
    r.hasil_panggilan(14, objek=True)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [14])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.ambil_medan(12, 15, p.indeks_medan_dari(
        kelas, "batasIsiJaringan", BILANGAN), "angka")
    r.lompat_jika(0x37, 13, 12, ada)
    lempar15("Isi jaringan terlalu besar.")
    r.tandai(ada)
    r.kembali(14, objek=True)
    r.tandai(label_akhir_coba)
    r.coba.append((awal_coba, label_akhir_coba, label_penangkap))
    label_selesai = r.label_baru()
    r.lompat(label_selesai)
    r.tandai(label_penangkap)
    r.pindah_pengecualian(12)
    ada_soket = r.label_baru()
    r.lompat_jika_nol(0x38, 5, ada_soket)
    tutup_aman(r, 5, 13)
    r.tandai(ada_soket)
    r.contoh_dari(13, 12, p.indeks_tipe_dari(kelas_k))
    bukan_kesalahan = r.label_baru()
    r.lompat_jika_nol(0x38, 13, bukan_kesalahan)
    r.lempar(12)
    r.tandai(bukan_kesalahan)
    r.panggil(0x6E, indeks(LEMPARAN, "getMessage", (TEKS_JAVA, [])),
              [12])
    r.hasil_panggilan(12, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 12, ada)
    r.const_teks(12, p.indeks_string_dari(
        "Jaringan gagal tanpa pesan."))
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [15, 12])
    r.const_bilangan(12, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.tandai(ada)
    r.buat_objek(14, p.indeks_tipe_dari(PEMBANGUN_TEKS))
    r.panggil(0x70, indeks(PEMBANGUN_TEKS, "<init>", (KOSONG, [])),
              [14])
    r.const_teks(13, p.indeks_string_dari("Jaringan gagal: "))
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [14, 13])
    r.hasil_panggilan(14, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [14, 12])
    r.hasil_panggilan(14, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "toString",
                           (TEKS_JAVA, [])), [14])
    r.hasil_panggilan(12, objek=True)
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [15, 12])
    r.const_bilangan(12, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.tandai(label_selesai)
    r.const_teks(14, p.indeks_string_dari(""))
    r.kembali(14, objek=True)
    perintah = r.selesai()
    penyusun.metode["ambilLangsung$jaringan"].kode = dex.Kode(
        18, 3, 4, perintah, coba=r.coba_terurai)

    # run(): pekerja utas jaringan
    r = Perakit()
    # register: 0 hasil/pesan, 1 pengecualian,
    # 2 daftar tuan/sementara, 3 diri
    label_akhir_coba = r.label_baru()
    label_penangkap = r.label_baru()
    awal_coba = r.letak
    r.ambil_medan(0, 3, p.indeks_medan_dari(
        kelas, "alamatJaringan", TEKS_JAVA), "teks")
    r.ambil_medan(2, 3, p.indeks_medan_dari(
        kelas, "daftarTuanJaringan", DAFTAR_JAVA), "daftarteks")
    r.panggil(0x6E, indeks(kelas, "ambilLangsung$jaringan",
                           (TEKS_JAVA, [TEKS_JAVA, DAFTAR_JAVA])),
              [3, 0, 2])
    r.hasil_panggilan(0, objek=True)
    r.simpan_medan(0, 3, p.indeks_medan_dari(
        kelas, "hasilJaringan", TEKS_JAVA), "teks")
    r.const_bilangan(2, 0)
    r.simpan_medan(2, 3, p.indeks_medan_dari(
        kelas, "galatJaringan", TEKS_JAVA), "teks")
    r.tandai(label_akhir_coba)
    r.coba.append((awal_coba, label_akhir_coba, label_penangkap))
    selesai = r.label_baru()
    r.lompat(selesai)
    r.tandai(label_penangkap)
    r.pindah_pengecualian(1)
    r.panggil(0x6E, indeks(LEMPARAN, "getMessage", (TEKS_JAVA, [])),
              [1])
    r.hasil_panggilan(0, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 0, ada)
    r.const_teks(0, p.indeks_string_dari(
        "Jaringan gagal tanpa pesan."))
    r.tandai(ada)
    r.simpan_medan(0, 3, p.indeks_medan_dari(
        kelas, "galatJaringan", TEKS_JAVA), "teks")
    r.const_bilangan(2, 0)
    r.simpan_medan(2, 3, p.indeks_medan_dari(
        kelas, "hasilJaringan", TEKS_JAVA), "teks")
    r.tandai(selesai)
    r.kembali()
    perintah = r.selesai()
    penyusun.metode["run"].kode = dex.Kode(
        4, 1, 3, perintah, coba=r.coba_terurai)

    # ambilTeks$jaringan(teks) -> teks: utas pekerja + tunggu.
    # Pintu lama: daftar tuan dikosongkan (null), jadi tanpa
    # daftar tuan dan pengalihan diikuti seperti semula.
    r = Perakit()
    # register: 0 utas, 1 galat, 2 hasil, 3 diri, 4 alamat
    r.simpan_medan(4, 3, p.indeks_medan_dari(
        kelas, "alamatJaringan", TEKS_JAVA), "teks")
    r.const_bilangan(2, 0)
    r.simpan_medan(2, 3, p.indeks_medan_dari(
        kelas, "caraJaringan", BILANGAN), "angka")
    r.const_bilangan(2, 262144)
    r.simpan_medan(2, 3, p.indeks_medan_dari(
        kelas, "batasIsiJaringan", BILANGAN), "angka")
    r.const_bilangan(2, 0)
    r.simpan_medan(2, 3, p.indeks_medan_dari(
        kelas, "isiKirimJaringan", TEKS_JAVA), "teks")
    r.simpan_medan(2, 3, p.indeks_medan_dari(
        kelas, "hasilByteJaringan", LARIK_BYTE), "byte")
    r.simpan_medan(2, 3, p.indeks_medan_dari(
        kelas, "daftarTuanJaringan", DAFTAR_JAVA), "daftarteks")
    r.simpan_medan(2, 3, p.indeks_medan_dari(
        kelas, "hasilJaringan", TEKS_JAVA), "teks")
    r.simpan_medan(2, 3, p.indeks_medan_dari(
        kelas, "galatJaringan", TEKS_JAVA), "teks")
    r.buat_objek(0, p.indeks_tipe_dari(UTAS))
    r.panggil(0x70, indeks(UTAS, "<init>", (KOSONG, [PEKERJA])),
              [0, 3])
    r.panggil(0x6E, indeks(UTAS, "start", (KOSONG, [])), [0])
    r.panggil(0x6E, indeks(UTAS, "join", (KOSONG, [])), [0])
    r.ambil_medan(1, 3, p.indeks_medan_dari(
        kelas, "galatJaringan", TEKS_JAVA), "teks")
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 1, ada)
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [3, 1])
    r.const_bilangan(1, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.tandai(ada)
    r.ambil_medan(2, 3, p.indeks_medan_dari(
        kelas, "hasilJaringan", TEKS_JAVA), "teks")
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 2, ada)
    r.const_teks(2, p.indeks_string_dari(""))
    r.tandai(ada)
    r.kembali(2, objek=True)
    penyusun.metode["ambilTeks$jaringan"].kode = dex.Kode(
        5, 2, 2, r.selesai())

    # ambilTeksAman$jaringan(teks, daftar tuan) -> teks:
    # tahap 46. Daftar disalin lebih dulu, utas pekerja
    # ditunggu paling lama total 20000 milidetik
    # (jaBatasTotalMs); masih hidup sesudah itu berarti
    # Kesalahan batas total, bukan hasil kosong diam-diam.
    # Utas pekerja yang tertinggal tidak dipaksa mati di
    # sini; soketnya tetap berbatas sambung 5000 dan baca
    # 10000, dan panggilan berikutnya menimpa medan hasil.
    r = Perakit()
    # register: 0 utas, 1 galat/hidup, 2 hasil/salinan/batas,
    # 3 pasangan batas, 4 diri, 5 alamat, 6 daftar tuan
    r.buat_objek(2, p.indeks_tipe_dari(DAFTAR_JAVA))
    r.panggil(0x70, indeks(DAFTAR_JAVA, "<init>",
                           (KOSONG, [KOLEKSI])), [2, 6])
    r.simpan_medan(5, 4, p.indeks_medan_dari(
        kelas, "alamatJaringan", TEKS_JAVA), "teks")
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "daftarTuanJaringan", DAFTAR_JAVA), "daftarteks")
    r.const_bilangan(2, 1)
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "caraJaringan", BILANGAN), "angka")
    r.const_bilangan(2, 262144)
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "batasIsiJaringan", BILANGAN), "angka")
    r.const_bilangan(2, 0)
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "isiKirimJaringan", TEKS_JAVA), "teks")
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "hasilByteJaringan", LARIK_BYTE), "byte")
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "hasilJaringan", TEKS_JAVA), "teks")
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "galatJaringan", TEKS_JAVA), "teks")
    r.buat_objek(0, p.indeks_tipe_dari(UTAS))
    r.panggil(0x70, indeks(UTAS, "<init>", (KOSONG, [PEKERJA])),
              [0, 4])
    r.panggil(0x6E, indeks(UTAS, "start", (KOSONG, [])), [0])
    r.const_panjang(2, 20000)
    r.panggil(0x6E, indeks(UTAS, "join", (KOSONG, [PANJANG_JAVA])),
              [0, 2, 3])
    r.panggil(0x6E, indeks(UTAS, "isAlive", (BENAR_SALAH, [])),
              [0])
    r.hasil_panggilan(1)
    selesai_tunggu = r.label_baru()
    r.lompat_jika_nol(0x38, 1, selesai_tunggu)
    r.const_teks(1, p.indeks_string_dari(
        "Jaringan melewati batas waktu total 20000 milidetik."))
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [4, 1])
    r.const_bilangan(1, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.tandai(selesai_tunggu)
    r.ambil_medan(1, 4, p.indeks_medan_dari(
        kelas, "galatJaringan", TEKS_JAVA), "teks")
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 1, ada)
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [4, 1])
    r.const_bilangan(1, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.tandai(ada)
    r.ambil_medan(2, 4, p.indeks_medan_dari(
        kelas, "hasilJaringan", TEKS_JAVA), "teks")
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 2, ada)
    r.const_teks(2, p.indeks_string_dari(""))
    r.tandai(ada)
    r.kembali(2, objek=True)
    penyusun.metode["ambilTeksAman$jaringan"].kode = dex.Kode(
        7, 3, 3, r.selesai())

    # kirimTeksAman$jaringan(teks, teks, daftar tuan)
    # -> teks: pilihan 23, POST aman cara 2, daftar
    # disalin, tunggu total 20000 milidetik.
    # register: 0 utas, 1 galat/hidup, 2 hasil/salinan,
    # 3 pasangan batas, 4 diri, 5 alamat, 6 isi,
    # 7 daftar tuan
    r = Perakit()
    r.buat_objek(2, p.indeks_tipe_dari(DAFTAR_JAVA))
    r.panggil(0x70, indeks(DAFTAR_JAVA, "<init>",
                           (KOSONG, [KOLEKSI])), [2, 7])
    r.simpan_medan(5, 4, p.indeks_medan_dari(
        kelas, "alamatJaringan", TEKS_JAVA), "teks")
    r.simpan_medan(6, 4, p.indeks_medan_dari(
        kelas, "isiKirimJaringan", TEKS_JAVA), "teks")
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "daftarTuanJaringan", DAFTAR_JAVA),
        "daftarteks")
    r.const_bilangan(2, 2)
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "caraJaringan", BILANGAN), "angka")
    r.const_bilangan(2, 262144)
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "batasIsiJaringan", BILANGAN), "angka")
    r.const_bilangan(2, 0)
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "hasilByteJaringan", LARIK_BYTE), "byte")
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "hasilJaringan", TEKS_JAVA), "teks")
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "galatJaringan", TEKS_JAVA), "teks")
    r.buat_objek(0, p.indeks_tipe_dari(UTAS))
    r.panggil(0x70, indeks(UTAS, "<init>",
                           (KOSONG, [PEKERJA])), [0, 4])
    r.panggil(0x6E, indeks(UTAS, "start", (KOSONG, [])),
              [0])
    r.const_panjang(2, 20000)
    r.panggil(0x6E, indeks(UTAS, "join",
                           (KOSONG, [PANJANG_JAVA])),
              [0, 2, 3])
    r.panggil(0x6E, indeks(UTAS, "isAlive",
                           (BENAR_SALAH, [])), [0])
    r.hasil_panggilan(1)
    selesai_tunggu = r.label_baru()
    r.lompat_jika_nol(0x38, 1, selesai_tunggu)
    r.const_teks(1, p.indeks_string_dari(
        "Jaringan melewati batas waktu total 20000 "
        "milidetik."))
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [4, 1])
    r.const_bilangan(1, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.tandai(selesai_tunggu)
    r.ambil_medan(1, 4, p.indeks_medan_dari(
        kelas, "galatJaringan", TEKS_JAVA), "teks")
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 1, ada)
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [4, 1])
    r.const_bilangan(1, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.tandai(ada)
    r.ambil_medan(2, 4, p.indeks_medan_dari(
        kelas, "hasilJaringan", TEKS_JAVA), "teks")
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 2, ada)
    r.const_teks(2, p.indeks_string_dari(""))
    r.tandai(ada)
    r.kembali(2, objek=True)
    penyusun.metode["kirimTeksAman$jaringan"].kode = \
        dex.Kode(8, 4, 3, r.selesai())

    # ambilByteAman$jaringan(teks, daftar tuan) -> byte:
    # pilihan 23, GET byte aman cara 3, batas jawaban
    # 16777216 byte, tunggu total 120000 milidetik.
    # register sama ambilTeksAman.
    r = Perakit()
    r.buat_objek(2, p.indeks_tipe_dari(DAFTAR_JAVA))
    r.panggil(0x70, indeks(DAFTAR_JAVA, "<init>",
                           (KOSONG, [KOLEKSI])), [2, 6])
    r.simpan_medan(5, 4, p.indeks_medan_dari(
        kelas, "alamatJaringan", TEKS_JAVA), "teks")
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "daftarTuanJaringan", DAFTAR_JAVA),
        "daftarteks")
    r.const_bilangan(2, 3)
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "caraJaringan", BILANGAN), "angka")
    r.const_bilangan(2, 16777216)
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "batasIsiJaringan", BILANGAN), "angka")
    r.const_bilangan(2, 0)
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "isiKirimJaringan", TEKS_JAVA), "teks")
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "hasilByteJaringan", LARIK_BYTE), "byte")
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "hasilJaringan", TEKS_JAVA), "teks")
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "galatJaringan", TEKS_JAVA), "teks")
    r.buat_objek(0, p.indeks_tipe_dari(UTAS))
    r.panggil(0x70, indeks(UTAS, "<init>",
                           (KOSONG, [PEKERJA])), [0, 4])
    r.panggil(0x6E, indeks(UTAS, "start", (KOSONG, [])),
              [0])
    # const-wide/32 (0x17): 120000 melewati const-wide/16.
    r.mentah(struct.pack("<BBi", 0x17, 2, 120000))
    r.panggil(0x6E, indeks(UTAS, "join",
                           (KOSONG, [PANJANG_JAVA])),
              [0, 2, 3])
    r.panggil(0x6E, indeks(UTAS, "isAlive",
                           (BENAR_SALAH, [])), [0])
    r.hasil_panggilan(1)
    selesai_tunggu = r.label_baru()
    r.lompat_jika_nol(0x38, 1, selesai_tunggu)
    r.const_teks(1, p.indeks_string_dari(
        "Jaringan melewati batas waktu total 120000 "
        "milidetik."))
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [4, 1])
    r.const_bilangan(1, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.tandai(selesai_tunggu)
    r.ambil_medan(1, 4, p.indeks_medan_dari(
        kelas, "galatJaringan", TEKS_JAVA), "teks")
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 1, ada)
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [4, 1])
    r.const_bilangan(1, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.tandai(ada)
    r.ambil_medan(2, 4, p.indeks_medan_dari(
        kelas, "hasilByteJaringan", LARIK_BYTE), "byte")
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 2, ada)
    r.const_bilangan(2, 0)
    r.buat_larik(2, 2, p.indeks_tipe_dari(LARIK_BYTE))
    r.tandai(ada)
    r.kembali(2, objek=True)
    penyusun.metode["ambilByteAman$jaringan"].kode = \
        dex.Kode(7, 3, 3, r.selesai())


# Varian lama persis pohon gabungan 19.12: dipakai bila
# program hanya ambilTeks/ambilTeksAman, supaya APK lama
# tidak berubah byte-per-byte oleh kata jaringan baru.
def _isi_jaringan_lama(penyusun):
    """ambilTeks aturan 0.9 di bytecode.

    Satu pintu: hanya https port 443, tanpa nama pengguna,
    tanda pagar, IP mentah, dan nama lokal; semua alamat DNS
    diperiksa tidak pribadi; pengalihan paling banyak tiga kali
    dan setiap tujuan diperiksa ulang dari awal; batas sambung
    5 detik, baca 10 detik, isi paling banyak 262.144 huruf dan
    hanya teks/json. Jaringan berjalan di utas pekerja (run)
    supaya tidak menyentuh utas layar; pemanggil menunggu hasil.
    Tahap kesembilan memaku sambungan ke alamat DNS yang
    diperiksa itu (anti DNS-rebinding): TCP ke alamat
    terperiksa satu per satu, TLS berlapis dengan nama host
    asli untuk SNI dan verifikasi nama, HTTP/1.1 manual
    dengan Content-Length dan chunked. Tanpa Accept-Encoding
    gzip; pengkodean isi lain ditolak terang. Tahap keempat
    puluh enam: ambilLangsung menerima daftar tuan; kosong
    (null, pintu lama ambilTeks) berarti tanpa daftar dan
    pengalihan diikuti paling banyak tiga kali seperti
    semula, sedangkan daftar terisi (pintu ambilTeksAman,
    kebijakan jaringan-aman tahap 40) berarti tuan wajib
    persis ada di daftar sebelum DNS/soket dan pengalihan
    ditolak tidak diikuti. Kedua pintu berbagi bytecode TLS
    yang sama: DNS diperiksa semua lalu dipaku, SSLSocket
    berlapis nama tuan asli, SNI + endpoint HTTPS, protokol
    hanya TLSv1.3/TLSv1.2, jabat tangan, verifikasi nama
    pemeriksa bawaan, batas sambung 5000, baca 10000, kepala
    65536 byte, isi 262144 byte; ambilTeksAman juga membatasi
    menunggu utas pekerja total 20000 milidetik.
    """
    p = penyusun.penulis
    kelas = penyusun.nama_kelas
    kelas_k = penyusun.kelas_bentuk("Kesalahan")

    def indeks(kelas_m, nama, proto):
        return p.indeks_metode_dari(kelas_m, nama, proto)

    def lempar(r, pesan, reg_sementara=2):
        r.const_teks(reg_sementara, p.indeks_string_dari(pesan))
        r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                               (KOSONG, [TEKS_JAVA])),
                  [11, reg_sementara])
        r.const_bilangan(reg_sementara, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali

    # lemparJaringan$jaringan(pesan): lempar Kesalahan(pesan, 0)
    r = Perakit()
    # register: 0 kesalahan, 1 nol, 2 diri, 3 pesan
    r.buat_objek(0, p.indeks_tipe_dari(kelas_k))
    r.const_bilangan(1, 0)
    r.panggil(0x70, indeks(kelas_k, "<init>",
                           (KOSONG, [TEKS_JAVA, BILANGAN])),
              [0, 3, 1])
    r.lempar(0)
    penyusun.metode["lemparJaringan$jaringan"].kode = dex.Kode(
        4, 2, 3, r.selesai())

    # alamatTerlarang$jaringan(InetAddress) -> benar salah
    r = Perakit()
    # register: 0 byte larik, 1 a, 2 b, 3 c, 4 d, 5 sementara,
    # 6 banding, 7 diri, 8 alamat
    for nama_periksa in ("isAnyLocalAddress", "isLoopbackAddress",
                         "isLinkLocalAddress", "isSiteLocalAddress",
                         "isMulticastAddress"):
        berikut = r.label_baru()
        r.panggil(0x6E, indeks(ALAMAT_INET, nama_periksa,
                               (BENAR_SALAH, [])), [8])
        r.hasil_panggilan(6)
        r.lompat_jika_nol(0x38, 6, berikut)
        r.const_bilangan(6, 1)
        r.kembali(6)
        r.tandai(berikut)
    r.panggil(0x6E, indeks(ALAMAT_INET, "getAddress",
                           (LARIK_BYTE, [])), [8])
    r.hasil_panggilan(0, objek=True)
    r.panjang_larik(6, 0)
    # ambil empat byte pertama (cukup untuk IPv4 dan awalan IPv6)
    for i, reg in enumerate((1, 2, 3, 4)):
        r.const_bilangan(5, i)
        r.ambil_larik_byte(reg, 0, 5)
        r.const_bilangan(5, 255)
        r.hitung(0x95, reg, reg, 5)  # and-int
    bukan4 = r.label_baru()
    r.const_bilangan(5, 4)
    r.lompat_jika(0x33, 6, 5, bukan4)
    # IPv4: jaringan pribadi, cadangan, dokumentasi, khusus
    aturan4 = [
        (1, "sama", (0, 10, 127)),
        (1, "min", (240,)),
    ]
    for reg, jenis_aturan, nilai_nilai in aturan4:
        for nilai in nilai_nilai:
            berikut = r.label_baru()
            r.const_bilangan(5, nilai)
            if jenis_aturan == "sama":
                r.lompat_jika(0x33, reg, 5, berikut)
            else:
                r.lompat_jika(0x34, reg, 5, berikut)  # if-lt
            r.const_bilangan(6, 1)
            r.kembali(6)
            r.tandai(berikut)
    # pasangan a.b dan a.b.c
    pasangan = [
        (100, 64, 127), (169, 254, None), (172, 16, 31),
        (192, 168, None), (198, 18, 19),
    ]
    for a, b_awal, b_akhir in pasangan:
        berikut = r.label_baru()
        r.const_bilangan(5, a)
        r.lompat_jika(0x33, 1, 5, berikut)
        if b_akhir is None:
            r.const_bilangan(5, b_awal)
            r.lompat_jika(0x33, 2, 5, berikut)
        else:
            r.const_bilangan(5, b_awal)
            r.lompat_jika(0x34, 2, 5, berikut)
            r.const_bilangan(5, b_akhir)
            r.lompat_jika(0x36, 2, 5, berikut)  # if-gt
        r.const_bilangan(6, 1)
        r.kembali(6)
        r.tandai(berikut)
    tigaan = [(192, 0, 0), (192, 0, 2), (192, 88, 99),
              (198, 51, 100), (203, 0, 113)]
    for a, b, c in tigaan:
        berikut = r.label_baru()
        for reg, nilai in ((1, a), (2, b), (3, c)):
            r.const_bilangan(5, nilai)
            r.lompat_jika(0x33, reg, 5, berikut)
        r.const_bilangan(6, 1)
        r.kembali(6)
        r.tandai(berikut)
    r.const_bilangan(6, 0)
    r.kembali(6)
    r.tandai(bukan4)
    # IPv6: unik lokal fc00::/7 dan dokumentasi 2001:db8::/32
    berikut = r.label_baru()
    r.const_bilangan(5, 254)
    r.hitung(0x95, 6, 1, 5)
    r.const_bilangan(5, 252)
    r.lompat_jika(0x33, 6, 5, berikut)
    r.const_bilangan(6, 1)
    r.kembali(6)
    r.tandai(berikut)
    berikut = r.label_baru()
    for reg, nilai in ((1, 0x20), (2, 0x01), (3, 0x0D), (4, 0xB8)):
        r.const_bilangan(5, nilai)
        r.lompat_jika(0x33, reg, 5, berikut)
    r.const_bilangan(6, 1)
    r.kembali(6)
    r.tandai(berikut)
    r.const_bilangan(6, 0)
    r.kembali(6)
    penyusun.metode["alamatTerlarang$jaringan"].kode = dex.Kode(
        9, 2, 2, r.selesai())

    # periksaDaftarTuan$jaringan(host, daftar) -> benar salah.
    # Tahap 46, kebijakan jaTuanDiizinkan jaringan-aman:
    # persis sama (huruf besar/kecil diabaikan), subtuan wajib
    # didaftar sendiri-sendiri, daftar kosong menolak semua.
    # Entri tidak sah tidak pernah cocok dengan host yang
    # sudah lolos periksaAlamat, jadi tetap tertutup (beda
    # jaGalatDaftarTuan yang menolak seluruh daftar berisi
    # nama tidak sah dengan pesan khusus; di sini entri itu
    # hanya tidak memberi izin).
    r = Perakit()
    # register: 0 urutan, 1 banyak entri, 2 entri,
    # 3 sementara angka, 4 diri, 5 host, 6 daftar
    ada_daftar = r.label_baru()
    r.lompat_jika_nol(0x39, 6, ada_daftar)
    r.const_bilangan(3, 0)
    r.kembali(3)
    r.tandai(ada_daftar)
    r.panggil(0x6E, indeks(DAFTAR_JAVA, "size", (BILANGAN, [])),
              [6])
    r.hasil_panggilan(1)
    r.const_bilangan(0, 0)
    putaran = r.label_baru()
    tidak_ada = r.label_baru()
    r.tandai(putaran)
    r.lompat_jika(0x35, 0, 1, tidak_ada)  # urutan >= banyak
    r.panggil(0x6E, indeks(DAFTAR_JAVA, "get",
                           (OBJEK, [BILANGAN])), [6, 0])
    r.hasil_panggilan(2, objek=True)
    r.cek_jenis(2, p.indeks_tipe_dari(TEKS_JAVA))
    berikut = r.label_baru()
    r.lompat_jika_nol(0x38, 2, berikut)  # entri kosong dilewati
    r.panggil(0x6E, indeks(TEKS_JAVA, "equalsIgnoreCase",
                           (BENAR_SALAH, [TEKS_JAVA])), [5, 2])
    r.hasil_panggilan(3)
    r.lompat_jika_nol(0x38, 3, berikut)
    r.const_bilangan(3, 1)
    r.kembali(3)
    r.tandai(berikut)
    r.const_bilangan(3, 1)
    r.hitung(0x90, 0, 0, 3)
    r.lompat(putaran)
    r.tandai(tidak_ada)
    r.const_bilangan(3, 0)
    r.kembali(3)
    penyusun.metode["periksaDaftarTuan$jaringan"].kode = dex.Kode(
        7, 3, 2, r.selesai())

    # periksaAlamat$jaringan(teks) -> URI bersih
    r = Perakit()
    # register: 0 teks, 1 uri, 2 host, 3 sementara objek,
    # 4 sementara angka, 5 label larik, 6 urutan, 7 label,
    # 8 banding, 9 jalur, 10 tanya, 11 diri, 12 alamat
    r.panggil(0x6E, indeks(TEKS_JAVA, "trim", (TEKS_JAVA, [])), [12])
    r.hasil_panggilan(0, objek=True)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [0])
    r.hasil_panggilan(8)
    cukup = r.label_baru()
    r.const_bilangan(4, 1)
    r.lompat_jika(0x35, 8, 4, cukup)  # if-ge panjang >= 1
    lempar(r, "Alamat jaringan kosong atau terlalu panjang.")
    r.tandai(cukup)
    cukup = r.label_baru()
    r.const_bilangan(4, 2048)
    r.lompat_jika(0x37, 8, 4, cukup)  # if-le
    lempar(r, "Alamat jaringan kosong atau terlalu panjang.")
    r.tandai(cukup)
    # tanpa spasi dan huruf kendali
    r.const_bilangan(6, 0)
    awal = r.label_baru()
    akhir = r.label_baru()
    r.tandai(awal)
    r.lompat_jika(0x35, 6, 8, akhir)
    r.panggil(0x6E, indeks(TEKS_JAVA, "charAt", ("C", [BILANGAN])),
              [0, 6])
    r.hasil_panggilan(4)
    r.const_bilangan(7, 32)
    aman = r.label_baru()
    r.lompat_jika(0x36, 4, 7, aman)  # if-gt huruf > spasi
    lempar(r, "Alamat jaringan mengandung spasi.")
    r.tandai(aman)
    r.const_bilangan(7, 127)
    aman = r.label_baru()
    r.lompat_jika(0x33, 4, 7, aman)
    lempar(r, "Alamat jaringan mengandung spasi.")
    r.tandai(aman)
    r.const_bilangan(4, 1)
    r.hitung(0x90, 6, 6, 4)
    r.lompat(awal)
    r.tandai(akhir)
    r.buat_objek(1, p.indeks_tipe_dari(URI_JAVA))
    r.panggil(0x70, indeks(URI_JAVA, "<init>", (KOSONG, [TEKS_JAVA])),
              [1, 0])
    r.panggil(0x6E, indeks(URI_JAVA, "getScheme", (TEKS_JAVA, [])), [1])
    r.hasil_panggilan(3, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 3, ada)
    lempar(r, "Alamat jaringan harus memakai https.")
    r.tandai(ada)
    r.const_teks(7, p.indeks_string_dari("https"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "equalsIgnoreCase",
                           (BENAR_SALAH, [TEKS_JAVA])), [3, 7])
    r.hasil_panggilan(8)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 8, ada)
    lempar(r, "Alamat jaringan harus memakai https.")
    r.tandai(ada)
    for nama_ambil, pesan in (
            ("getUserInfo",
             "Alamat jaringan tidak boleh membawa nama pengguna "
             "atau kata sandi."),
            ("getFragment",
             "Alamat jaringan tidak boleh membawa tanda pagar.")):
        r.panggil(0x6E, indeks(URI_JAVA, nama_ambil, (TEKS_JAVA, [])),
                  [1])
        r.hasil_panggilan(3, objek=True)
        ada = r.label_baru()
        r.lompat_jika_nol(0x38, 3, ada)
        lempar(r, pesan)
        r.tandai(ada)
    r.panggil(0x6E, indeks(URI_JAVA, "getPort", (BILANGAN, [])), [1])
    r.hasil_panggilan(8)
    ada = r.label_baru()
    r.const_bilangan(4, -1)
    r.lompat_jika(0x32, 8, 4, ada)
    r.const_bilangan(4, 443)
    r.lompat_jika(0x32, 8, 4, ada)
    lempar(r, "Alamat jaringan hanya boleh memakai port 443.")
    r.tandai(ada)
    r.panggil(0x6E, indeks(URI_JAVA, "getHost", (TEKS_JAVA, [])), [1])
    r.hasil_panggilan(2, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 2, ada)
    lempar(r, "Nama alamat jaringan tidak terbaca.")
    r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "toLowerCase", (TEKS_JAVA, [])),
              [2])
    r.hasil_panggilan(2, objek=True)
    r.const_teks(3, p.indeks_string_dari("localhost"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "equals",
                           (BENAR_SALAH, [OBJEK])), [2, 3])
    r.hasil_panggilan(8)
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 8, ada)
    lempar(r, "Alamat jaringan lokal tidak boleh diambil.")
    r.tandai(ada)
    for akhiran in (".local", ".internal", ".home", ".lan",
                    ".intranet", ".corp"):
        r.const_teks(3, p.indeks_string_dari(akhiran))
        r.panggil(0x6E, indeks(TEKS_JAVA, "endsWith",
                               (BENAR_SALAH, [TEKS_JAVA])), [2, 3])
        r.hasil_panggilan(8)
        ada = r.label_baru()
        r.lompat_jika_nol(0x38, 8, ada)
        lempar(r, "Alamat jaringan lokal tidak boleh diambil.")
        r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [2])
    r.hasil_panggilan(8)
    ada = r.label_baru()
    r.const_bilangan(4, 253)
    r.lompat_jika(0x37, 8, 4, ada)
    lempar(r, "Nama alamat jaringan tidak sah.")
    r.tandai(ada)
    r.const_teks(3, p.indeks_string_dari("\\."))
    r.panggil(0x6E, indeks(TEKS_JAVA, "split",
                           ("[Ljava/lang/String;", [TEKS_JAVA])),
              [2, 3])
    r.hasil_panggilan(5, objek=True)
    r.panjang_larik(8, 5)
    ada = r.label_baru()
    r.const_bilangan(4, 2)
    r.lompat_jika(0x35, 8, 4, ada)
    lempar(r, "Nama alamat jaringan tidak sah.")
    r.tandai(ada)
    # periksa tiap label; 9 = semua label angka (calon IP mentah)
    r.const_bilangan(9, 1)
    r.const_bilangan(6, 0)
    awal = r.label_baru()
    akhir = r.label_baru()
    r.tandai(awal)
    r.lompat_jika(0x35, 6, 8, akhir)
    r.ambil_larik_objek(7, 5, 6)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [7])
    r.hasil_panggilan(10)
    ada = r.label_baru()
    r.const_bilangan(4, 1)
    r.lompat_jika(0x35, 10, 4, ada)
    lempar(r, "Nama alamat jaringan tidak sah.")
    r.tandai(ada)
    ada = r.label_baru()
    r.const_bilangan(4, 63)
    r.lompat_jika(0x37, 10, 4, ada)
    lempar(r, "Nama alamat jaringan tidak sah.")
    r.tandai(ada)
    r.const_teks(3, p.indeks_string_dari("-"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "startsWith",
                           (BENAR_SALAH, [TEKS_JAVA])), [7, 3])
    r.hasil_panggilan(4)
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 4, ada)
    lempar(r, "Nama alamat jaringan tidak sah.")
    r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "endsWith",
                           (BENAR_SALAH, [TEKS_JAVA])), [7, 3])
    r.hasil_panggilan(4)
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 4, ada)
    lempar(r, "Nama alamat jaringan tidak sah.")
    r.tandai(ada)
    # huruf label: a-z, 0-9, strip; catat bila ada bukan angka
    r.const_bilangan(3, 0)
    awal_h = r.label_baru()
    akhir_h = r.label_baru()
    r.tandai(awal_h)
    r.lompat_jika(0x35, 3, 10, akhir_h)
    r.panggil(0x6E, indeks(TEKS_JAVA, "charAt", ("C", [BILANGAN])),
              [7, 3])
    r.hasil_panggilan(4)
    sah = r.label_baru()
    # angka?
    r.const_bilangan(10, 48)
    bukan_angka = r.label_baru()
    r.lompat_jika(0x34, 4, 10, bukan_angka)
    r.const_bilangan(10, 57)
    r.lompat_jika(0x36, 4, 10, bukan_angka)
    r.lompat(sah)
    r.tandai(bukan_angka)
    r.const_bilangan(9, 0)
    r.const_bilangan(10, 97)
    bukan_huruf = r.label_baru()
    r.lompat_jika(0x34, 4, 10, bukan_huruf)
    r.const_bilangan(10, 122)
    r.lompat_jika(0x36, 4, 10, bukan_huruf)
    r.lompat(sah)
    r.tandai(bukan_huruf)
    r.const_bilangan(10, 45)
    r.lompat_jika(0x32, 4, 10, sah)
    lempar(r, "Nama alamat jaringan tidak sah.")
    r.tandai(sah)
    # panjang label dipulihkan untuk syarat putaran
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [7])
    r.hasil_panggilan(10)
    r.const_bilangan(4, 1)
    r.hitung(0x90, 3, 3, 4)
    r.lompat(awal_h)
    r.tandai(akhir_h)
    r.const_bilangan(4, 1)
    r.hitung(0x90, 6, 6, 4)
    r.lompat(awal)
    r.tandai(akhir)
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 9, ada)
    lempar(r, "Alamat jaringan tidak boleh berupa nomor IP mentah.")
    r.tandai(ada)
    # label terakhir: panjang >= 2 dan tidak semua angka
    r.const_bilangan(4, 1)
    r.hitung(0x91, 6, 8, 4)
    r.ambil_larik_objek(7, 5, 6)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [7])
    r.hasil_panggilan(10)
    ada = r.label_baru()
    r.const_bilangan(4, 2)
    r.lompat_jika(0x35, 10, 4, ada)
    lempar(r, "Akhiran nama alamat jaringan tidak sah.")
    r.tandai(ada)
    r.const_bilangan(9, 1)
    r.const_bilangan(6, 0)
    awal = r.label_baru()
    akhir = r.label_baru()
    r.tandai(awal)
    r.lompat_jika(0x35, 6, 10, akhir)
    r.panggil(0x6E, indeks(TEKS_JAVA, "charAt", ("C", [BILANGAN])),
              [7, 6])
    r.hasil_panggilan(4)
    r.panggil(0x71, indeks("Ljava/lang/Character;", "isDigit",
                           (BENAR_SALAH, ["C"])), [4])
    r.hasil_panggilan(4)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 4, ada)
    r.const_bilangan(9, 0)
    r.tandai(ada)
    r.const_bilangan(4, 1)
    r.hitung(0x90, 6, 6, 4)
    r.lompat(awal)
    r.tandai(akhir)
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 9, ada)
    lempar(r, "Akhiran nama alamat jaringan tidak sah.")
    r.tandai(ada)
    # URI bersih: https://host + jalur + ?tanya
    r.panggil(0x6E, indeks(URI_JAVA, "getRawPath", (TEKS_JAVA, [])),
              [1])
    r.hasil_panggilan(9, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 9, ada)
    r.const_teks(9, p.indeks_string_dari("/"))
    r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [9])
    r.hasil_panggilan(8)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 8, ada)
    r.const_teks(9, p.indeks_string_dari("/"))
    r.tandai(ada)
    r.panggil(0x6E, indeks(URI_JAVA, "getRawQuery", (TEKS_JAVA, [])),
              [1])
    r.hasil_panggilan(10, objek=True)
    r.buat_objek(3, p.indeks_tipe_dari(PEMBANGUN_TEKS))
    r.panggil(0x70, indeks(PEMBANGUN_TEKS, "<init>", (KOSONG, [])), [3])
    for reg in (None, 2, 9):
        if reg is None:
            r.const_teks(7, p.indeks_string_dari("https://"))
            reg = 7
        r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                               (PEMBANGUN_TEKS, [TEKS_JAVA])),
                  [3, reg])
        r.hasil_panggilan(3, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 10, ada)
    r.const_teks(7, p.indeks_string_dari("?"))
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [3, 7])
    r.hasil_panggilan(3, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [3, 10])
    r.hasil_panggilan(3, objek=True)
    r.tandai(ada)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "toString",
                           (TEKS_JAVA, [])), [3])
    r.hasil_panggilan(0, objek=True)
    r.buat_objek(1, p.indeks_tipe_dari(URI_JAVA))
    r.panggil(0x70, indeks(URI_JAVA, "<init>", (KOSONG, [TEKS_JAVA])),
              [1, 0])
    r.kembali(1, objek=True)
    penyusun.metode["periksaAlamat$jaringan"].kode = dex.Kode(
        13, 2, 3, r.selesai())

    def lempar_diri(r, diri, pesan, reg_sementara):
        r.const_teks(reg_sementara, p.indeks_string_dari(pesan))
        r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                               (KOSONG, [TEKS_JAVA])),
                  [diri, reg_sementara])
        r.const_bilangan(reg_sementara, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali

    def tutup_aman(r, reg_soket, reg_galat):
        """Tutup soket; galat saat menutup tidak menutupi galat
        utama yang sedang ditangani."""
        label_akhir = r.label_baru()
        label_penangkap = r.label_baru()
        awal = r.letak
        r.panggil(0x6E, indeks(SOKET, "close", (KOSONG, [])),
                  [reg_soket])
        r.tandai(label_akhir)
        r.coba.append((awal, label_akhir, label_penangkap))
        label_lanjut = r.label_baru()
        r.lompat(label_lanjut)
        r.tandai(label_penangkap)
        r.pindah_pengecualian(reg_galat)
        r.tandai(label_lanjut)

    # bacaBaris$jaringan(InputStream) -> teks atau kosong.
    # Satu baris balasan HTTP, paling banyak 8.192 byte; akhir
    # baris \n dan \r di ujung dibuang. Kosong (null) bila
    # aliran habis sebelum byte pertama.
    r = Perakit()
    # register: 0 penampung, 1 byte dibaca, 2 sementara objek,
    # 3 sementara angka, 4 diri, 5 aliran
    r.buat_objek(0, p.indeks_tipe_dari(PENAMPUNG_BYTE))
    r.panggil(0x70, indeks(PENAMPUNG_BYTE, "<init>", (KOSONG, [])),
              [0])
    putaran = r.label_baru()
    selesai_baris = r.label_baru()
    r.tandai(putaran)
    r.panggil(0x6E, indeks(ALIRAN_MASUK, "read", (BILANGAN, [])),
              [5])
    r.hasil_panggilan(1)
    habis = r.label_baru()
    r.const_bilangan(3, -1)
    r.lompat_jika(0x32, 1, 3, habis)
    r.const_bilangan(3, 10)
    r.lompat_jika(0x32, 1, 3, selesai_baris)
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "write",
                           (KOSONG, [BILANGAN])), [0, 1])
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "size", (BILANGAN, [])),
              [0])
    r.hasil_panggilan(3)
    aman = r.label_baru()
    r.const_bilangan(1, 8192)
    r.lompat_jika(0x37, 3, 1, aman)
    lempar_diri(r, 4, "Balasan jaringan tidak sah.", 2)
    r.tandai(aman)
    r.lompat(putaran)
    r.tandai(habis)
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "size", (BILANGAN, [])),
              [0])
    r.hasil_panggilan(3)
    ada_isi = r.label_baru()
    r.lompat_jika_nol(0x39, 3, ada_isi)
    r.const_bilangan(2, 0)
    r.kembali(2, objek=True)
    r.tandai(ada_isi)
    r.tandai(selesai_baris)
    r.const_teks(2, p.indeks_string_dari("UTF-8"))
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "toString",
                           (TEKS_JAVA, [TEKS_JAVA])), [0, 2])
    r.hasil_panggilan(2, objek=True)
    r.const_teks(0, p.indeks_string_dari("\r"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "endsWith",
                           (BENAR_SALAH, [TEKS_JAVA])), [2, 0])
    r.hasil_panggilan(3)
    pulang = r.label_baru()
    r.lompat_jika_nol(0x38, 3, pulang)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [2])
    r.hasil_panggilan(3)
    r.const_bilangan(1, 1)
    r.hitung(0x91, 3, 3, 1)
    r.const_bilangan(1, 0)
    r.panggil(0x6E, indeks(TEKS_JAVA, "substring",
                           (TEKS_JAVA, [BILANGAN, BILANGAN])),
              [2, 1, 3])
    r.hasil_panggilan(2, objek=True)
    r.tandai(pulang)
    r.kembali(2, objek=True)
    penyusun.metode["bacaBaris$jaringan"].kode = dex.Kode(
        6, 2, 3, r.selesai())

    # bacaTepat$jaringan(InputStream, penampung, jumlah):
    # baca tepat sejumlah byte isi; terputus atau melewati
    # batas byte menjadi Kesalahan Indonesia.
    r = Perakit()
    # register: 0 buf, 1 mau baca, 2 dibaca, 3 sementara angka,
    # 4 sementara objek, 5 diri, 6 aliran, 7 penampung, 8 jumlah
    r.const_bilangan(3, 8192)
    r.buat_larik(0, 3, p.indeks_tipe_dari(LARIK_BYTE))
    putaran = r.label_baru()
    akhir = r.label_baru()
    r.tandai(putaran)
    r.lompat_jika_nol(0x3D, 8, akhir)  # jumlah <= 0
    r.pindah(1, 8)
    r.const_bilangan(3, 8192)
    cukup = r.label_baru()
    r.lompat_jika(0x37, 1, 3, cukup)
    r.pindah(1, 3)
    r.tandai(cukup)
    r.const_bilangan(3, 0)
    r.panggil(0x6E, indeks(ALIRAN_MASUK, "read",
                           (BILANGAN, [LARIK_BYTE, BILANGAN,
                                       BILANGAN])),
              [6, 0, 3, 1])
    r.hasil_panggilan(2)
    bukan_habis = r.label_baru()
    r.const_bilangan(3, -1)
    r.lompat_jika(0x33, 2, 3, bukan_habis)
    lempar_diri(r, 5, "Balasan jaringan terputus.", 4)
    r.tandai(bukan_habis)
    r.const_bilangan(3, 0)
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "write",
                           (KOSONG, [LARIK_BYTE, BILANGAN,
                                     BILANGAN])), [7, 0, 3, 2])
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "size", (BILANGAN, [])),
              [7])
    r.hasil_panggilan(3)
    aman = r.label_baru()
    r.const_bilangan(4, 262144)
    r.lompat_jika(0x37, 3, 4, aman)
    lempar_diri(r, 5, "Isi jaringan terlalu besar.", 4)
    r.tandai(aman)
    r.hitung(0x91, 8, 8, 2)
    r.lompat(putaran)
    r.tandai(akhir)
    r.kembali()
    penyusun.metode["bacaTepat$jaringan"].kode = dex.Kode(
        9, 4, 4, r.selesai())

    # sambungTls$jaringan(host, larik alamat terperiksa) ->
    # SSLSocket terpaku ke alamat itu. Soket TCP dibuka ke
    # alamat terperiksa satu per satu (alamat berikutnya
    # dicoba bila gagal sambung, tetap hanya alamat
    # terperiksa), lalu dibungkus TLS dengan nama host asli:
    # SNI dan endpoint identification HTTPS dipasang sebelum
    # jabat tangan, dan nama host diperiksa lagi sesudahnya
    # dengan pemeriksa bawaan sistem. Nama tidak cocok
    # langsung ditolak, tidak mencoba alamat lain.
    r = Perakit()
    # register: 0 urutan, 1 soket TCP, 2 soket TLS,
    # 3 parameter SSL, 4 daftar SNI, 5 nama SNI/sesi,
    # 6 sementara objek, 7 sementara angka,
    # 8 pesan gagal terakhir, 9 alamat satu, 10 pengecualian,
    # 11 diri, 12 host, 13 larik alamat
    r.const_bilangan(0, 0)
    r.const_bilangan(8, 0)
    putaran = r.label_baru()
    gagal_semua = r.label_baru()
    r.tandai(putaran)
    r.panjang_larik(7, 13)
    r.lompat_jika(0x35, 0, 7, gagal_semua)
    r.const_bilangan(1, 0)
    r.const_bilangan(2, 0)
    label_akhir_coba = r.label_baru()
    label_penangkap = r.label_baru()
    awal_coba = r.letak
    r.ambil_larik_objek(9, 13, 0)
    # Soft-fail ART: soket dibuat di v3, dipindah ke v1
    # sesudah konstruktor; v1 tak pernah uninitialized.
    r.buat_objek(3, p.indeks_tipe_dari(SOKET))
    r.panggil(0x70, indeks(SOKET, "<init>", (KOSONG, [])), [3])
    r.pindah(1, 3, objek=True)
    r.buat_objek(6, p.indeks_tipe_dari(ALAMAT_SOKET))
    r.const_bilangan(7, 443)
    r.panggil(0x70, indeks(ALAMAT_SOKET, "<init>",
                           (KOSONG, [ALAMAT_INET, BILANGAN])),
              [6, 9, 7])
    r.const_bilangan(7, 5000)
    r.panggil(0x6E, indeks(SOKET, "connect",
                           (KOSONG, [ALAMAT_SOKET_INDUK,
                                     BILANGAN])), [1, 6, 7])
    r.panggil(0x71, indeks(PABRIK_SSL, "getDefault",
                           (PABRIK_SOKET, [])), [])
    r.hasil_panggilan(6, objek=True)
    r.cek_jenis(6, p.indeks_tipe_dari(PABRIK_SSL))
    r.const_bilangan(7, 443)
    r.const_bilangan(5, 1)
    r.panggil(0x6E, indeks(PABRIK_SSL, "createSocket",
                           (SOKET, [SOKET, TEKS_JAVA, BILANGAN,
                                    BENAR_SALAH])),
              [6, 1, 12, 7, 5])
    r.hasil_panggilan(2, objek=True)
    r.cek_jenis(2, p.indeks_tipe_dari(SOKET_SSL))
    r.const_bilangan(7, 10000)
    r.panggil(0x6E, indeks(SOKET, "setSoTimeout",
                           (KOSONG, [BILANGAN])), [2, 7])
    r.panggil(0x6E, indeks(SOKET_SSL, "getSSLParameters",
                           (PARAMETER_SSL, [])), [2])
    r.hasil_panggilan(3, objek=True)
    r.buat_objek(4, p.indeks_tipe_dari(DAFTAR_JAVA))
    r.panggil(0x70, indeks(DAFTAR_JAVA, "<init>", (KOSONG, [])), [4])
    r.buat_objek(5, p.indeks_tipe_dari(NAMA_SNI))
    r.panggil(0x70, indeks(NAMA_SNI, "<init>", (KOSONG, [TEKS_JAVA])),
              [5, 12])
    r.panggil(0x6E, indeks(DAFTAR_JAVA, "add",
                           (BENAR_SALAH, [OBJEK])), [4, 5])
    r.hasil_panggilan(7)
    r.panggil(0x6E, indeks(PARAMETER_SSL, "setServerNames",
                           (KOSONG, [DAFTAR_JAVA_UMUM])), [3, 4])
    r.const_teks(6, p.indeks_string_dari("HTTPS"))
    r.panggil(0x6E, indeks(
        PARAMETER_SSL, "setEndpointIdentificationAlgorithm",
        (KOSONG, [TEKS_JAVA])), [3, 6])
    r.panggil(0x6E, indeks(SOKET_SSL, "setSSLParameters",
                           (KOSONG, [PARAMETER_SSL])), [2, 3])
    # Tahap 46: hanya TLSv1.3 dan TLSv1.2 yang dihidupkan,
    # sebelum jabat tangan; sertifikat sistem tidak pernah
    # dimatikan. Larik teksnya lahir dari split supaya tidak
    # butuh perintah isi larik baru.
    r.const_teks(6, p.indeks_string_dari("TLSv1.3,TLSv1.2"))
    r.const_teks(7, p.indeks_string_dari(","))
    r.panggil(0x6E, indeks(TEKS_JAVA, "split",
                           ("[Ljava/lang/String;", [TEKS_JAVA])),
              [6, 7])
    r.hasil_panggilan(6, objek=True)
    r.panggil(0x6E, indeks(SOKET_SSL, "setEnabledProtocols",
                           (KOSONG, ["[Ljava/lang/String;"])),
              [2, 6])
    r.panggil(0x6E, indeks(SOKET_SSL, "startHandshake",
                           (KOSONG, [])), [2])
    r.panggil(0x71, indeks(SAMBUNGAN_HTTPS,
                           "getDefaultHostnameVerifier",
                           (PEMERIKSA_NAMA, [])), [])
    r.hasil_panggilan(6, objek=True)
    r.panggil(0x6E, indeks(SOKET_SSL, "getSession",
                           (SESI_SSL, [])), [2])
    r.hasil_panggilan(5, objek=True)
    r.panggil(0x72, indeks(PEMERIKSA_NAMA, "verify",
                           (BENAR_SALAH, [TEKS_JAVA, SESI_SSL])),
              [6, 12, 5])
    r.hasil_panggilan(7)
    cocok = r.label_baru()
    r.lompat_jika_nol(0x39, 7, cocok)
    lempar_diri(r, 11, "Nama server tidak cocok dengan "
                "sertifikatnya.", 6)
    r.tandai(cocok)
    r.kembali(2, objek=True)
    r.tandai(label_akhir_coba)
    r.coba.append((awal_coba, label_akhir_coba, label_penangkap))
    r.lompat(gagal_semua)
    r.tandai(label_penangkap)
    r.pindah_pengecualian(10)
    r.contoh_dari(7, 10, p.indeks_tipe_dari(kelas_k))
    bukan_kesalahan = r.label_baru()
    r.lompat_jika_nol(0x38, 7, bukan_kesalahan)
    # Kesalahan kita (nama sertifikat tidak cocok): berhenti,
    # jangan mencoba alamat lain.
    ada_tls = r.label_baru()
    r.lompat_jika_nol(0x38, 2, ada_tls)
    tutup_aman(r, 2, 6)
    r.tandai(ada_tls)
    r.lempar(10)
    r.tandai(bukan_kesalahan)
    r.panggil(0x6E, indeks(LEMPARAN, "getMessage", (TEKS_JAVA, [])),
              [10])
    r.hasil_panggilan(8, objek=True)
    ada_tls = r.label_baru()
    lanjut = r.label_baru()
    r.lompat_jika_nol(0x38, 2, ada_tls)
    tutup_aman(r, 2, 6)
    r.lompat(lanjut)
    r.tandai(ada_tls)
    ada_tcp = r.label_baru()
    r.lompat_jika_nol(0x38, 1, ada_tcp)
    tutup_aman(r, 1, 6)
    r.tandai(ada_tcp)
    r.tandai(lanjut)
    r.const_bilangan(7, 1)
    r.hitung(0x90, 0, 0, 7)
    r.lompat(putaran)
    r.tandai(gagal_semua)
    ada_pesan = r.label_baru()
    r.lompat_jika_nol(0x39, 8, ada_pesan)
    lempar_diri(r, 11, "Server tidak bisa disambung.", 6)
    r.tandai(ada_pesan)
    r.buat_objek(6, p.indeks_tipe_dari(PEMBANGUN_TEKS))
    r.panggil(0x70, indeks(PEMBANGUN_TEKS, "<init>", (KOSONG, [])),
              [6])
    r.const_teks(7, p.indeks_string_dari("Jaringan gagal: "))
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [6, 7])
    r.hasil_panggilan(6, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [6, 8])
    r.hasil_panggilan(6, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "toString",
                           (TEKS_JAVA, [])), [6])
    r.hasil_panggilan(6, objek=True)
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [11, 6])
    r.const_bilangan(6, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.const_bilangan(2, 0)
    r.kembali(2, objek=True)
    penyusun.metode["sambungTls$jaringan"].kode = dex.Kode(
        14, 3, 5, r.selesai(), coba=r.coba_terurai)

    # ambilLangsung$jaringan(teks, daftar tuan) -> teks, di
    # utas pekerja. Permintaan HTTP/1.1 ditulis manual di
    # atas soket TLS terpaku; balasan dibaca menurut
    # Content-Length atau chunked (RFC 9112), tanpa
    # Accept-Encoding gzip. Daftar tuan kosong (null) adalah
    # pintu lama ambilTeks; daftar terisi adalah ambilTeksAman
    # tahap 46 (tuan persis sebelum DNS/soket, pengalihan
    # ditolak tidak diikuti).
    r = Perakit()
    # register: 0 alamat kini, 1 uri, 2 host/sementara,
    # 3 larik alamat DNS/sementara, 4 banyak pengalihan,
    # 5 soket TLS, 6 kode status, 7 lokasi pengalihan,
    # 8 aliran, 9 penampung isi, 10 baris/buf,
    # 11 panjang isi (-1 sampai tutup, -2 chunked)/ukuran,
    # 12 sementara objek, 13 sementara angka,
    # 14 jenis isi/hasil, 15 diri, 16 alamat masukan,
    # 17 daftar tuan masukan (null untuk ambilTeks lama)
    def lempar15(pesan, reg=12):
        r.const_teks(reg, p.indeks_string_dari(pesan))
        r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                               (KOSONG, [TEKS_JAVA])), [15, reg])
        r.const_bilangan(reg, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali

    label_akhir_coba = r.label_baru()
    label_penangkap = r.label_baru()
    awal_coba = r.letak
    r.pindah16(0, 16, objek=True)
    r.const_bilangan(4, 0)  # banyak pengalihan
    r.const_bilangan(5, 0)  # belum ada soket
    putaran = r.label_baru()
    r.tandai(putaran)
    r.panggil(0x6E, indeks(kelas, "periksaAlamat$jaringan",
                           (URI_JAVA, [TEKS_JAVA])), [15, 0])
    r.hasil_panggilan(1, objek=True)
    r.panggil(0x6E, indeks(URI_JAVA, "getHost", (TEKS_JAVA, [])), [1])
    r.hasil_panggilan(2, objek=True)
    # Tahap 46: daftar tuan diperiksa persis sebelum DNS dan
    # sebelum soket apa pun dibuka; http/port/IP mentah/nama
    # lokal sudah ditolak periksaAlamat di atas, jadi alamat
    # buruk tidak pernah menyentuh jaringan.
    r.pindah16(3, 17, objek=True)
    tanpa_daftar = r.label_baru()
    r.lompat_jika_nol(0x38, 3, tanpa_daftar)
    r.panggil(0x6E, indeks(kelas, "periksaDaftarTuan$jaringan",
                           (BENAR_SALAH, [TEKS_JAVA, DAFTAR_JAVA])),
              [15, 2, 3])
    r.hasil_panggilan(12)
    tuan_sah = r.label_baru()
    r.lompat_jika_nol(0x39, 12, tuan_sah)
    lempar15("Tuan alamat tidak ada di daftar tuan yang "
             "diizinkan.")
    r.tandai(tuan_sah)
    r.tandai(tanpa_daftar)
    r.panggil(0x71, indeks(ALAMAT_INET, "getAllByName",
                           (LARIK_ALAMAT, [TEKS_JAVA])), [2])
    r.hasil_panggilan(3, objek=True)
    r.panjang_larik(13, 3)
    r.const_bilangan(11, 0)
    awal_dns = r.label_baru()
    akhir_dns = r.label_baru()
    r.tandai(awal_dns)
    r.lompat_jika(0x35, 11, 13, akhir_dns)
    r.ambil_larik_objek(12, 3, 11)
    r.panggil(0x6E, indeks(kelas, "alamatTerlarang$jaringan",
                           (BENAR_SALAH, [ALAMAT_INET])), [15, 12])
    r.hasil_panggilan(12)
    aman = r.label_baru()
    r.lompat_jika_nol(0x38, 12, aman)
    lempar15("Alamat jaringan menunjuk ke jaringan pribadi, "
             "jadi ditolak.")
    r.tandai(aman)
    r.const_bilangan(12, 1)
    r.hitung(0x90, 11, 11, 12)
    r.lompat(awal_dns)
    r.tandai(akhir_dns)
    # Sambungan terpaku ke alamat terperiksa di atas.
    r.panggil(0x6E, indeks(kelas, "sambungTls$jaringan",
                           (SOKET_SSL, [TEKS_JAVA, LARIK_ALAMAT])),
              [15, 2, 3])
    r.hasil_panggilan(5, objek=True)
    # Permintaan manual: GET jalur?tanya, Host nama asli.
    r.panggil(0x6E, indeks(URI_JAVA, "getRawPath", (TEKS_JAVA, [])),
              [1])
    r.hasil_panggilan(10, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 10, ada)
    r.const_teks(10, p.indeks_string_dari("/"))
    r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [10])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 13, ada)
    r.const_teks(10, p.indeks_string_dari("/"))
    r.tandai(ada)
    r.panggil(0x6E, indeks(URI_JAVA, "getRawQuery", (TEKS_JAVA, [])),
              [1])
    r.hasil_panggilan(12, objek=True)
    r.buat_objek(14, p.indeks_tipe_dari(PEMBANGUN_TEKS))
    r.panggil(0x70, indeks(PEMBANGUN_TEKS, "<init>", (KOSONG, [])),
              [14])
    for potongan in ("GET ", None):
        if potongan is None:
            reg = 10
        else:
            r.const_teks(13, p.indeks_string_dari(potongan))
            reg = 13
        r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                               (PEMBANGUN_TEKS, [TEKS_JAVA])),
                  [14, reg])
        r.hasil_panggilan(14, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 12, ada)
    r.const_teks(13, p.indeks_string_dari("?"))
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [14, 13])
    r.hasil_panggilan(14, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [14, 12])
    r.hasil_panggilan(14, objek=True)
    r.tandai(ada)
    for potongan, reg in ((" HTTP/1.1\r\nHost: ", None),
                          (None, 2),
                          ("\r\nAccept: text/plain, "
                           "application/json\r\nAccept-Encoding: "
                           "identity\r\nConnection: close\r\n\r\n",
                           None)):
        if reg is None:
            r.const_teks(13, p.indeks_string_dari(potongan))
            reg = 13
        r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                               (PEMBANGUN_TEKS, [TEKS_JAVA])),
                  [14, reg])
        r.hasil_panggilan(14, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "toString",
                           (TEKS_JAVA, [])), [14])
    r.hasil_panggilan(14, objek=True)
    r.panggil(0x6E, indeks(SOKET_SSL, "getOutputStream",
                           (ALIRAN_KELUAR, [])), [5])
    r.hasil_panggilan(8, objek=True)
    r.const_teks(12, p.indeks_string_dari("UTF-8"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "getBytes",
                           (LARIK_BYTE, [TEKS_JAVA])), [14, 12])
    r.hasil_panggilan(10, objek=True)
    r.panggil(0x6E, indeks(ALIRAN_KELUAR, "write",
                           (KOSONG, [LARIK_BYTE])), [8, 10])
    r.panggil(0x6E, indeks(ALIRAN_KELUAR, "flush", (KOSONG, [])), [8])
    r.panggil(0x6E, indeks(SOKET_SSL, "getInputStream",
                           (ALIRAN_MASUK, [])), [5])
    r.hasil_panggilan(8, objek=True)
    # Baris status dan kepala; balasan sementara 1xx (selain
    # 101) dibuang dan status berikutnya dibaca.
    status_putaran = r.label_baru()
    r.tandai(status_putaran)
    r.const_bilangan(7, 0)
    r.const_bilangan(14, 0)
    r.const_bilangan(11, -1)
    r.const_bilangan(13, 0)
    r.simpan_medan(13, 15, p.indeks_medan_dari(
        kelas, "totalKepalaJaringan", BILANGAN), "angka")
    r.panggil(0x6E, indeks(kelas, "bacaBaris$jaringan",
                           (TEKS_JAVA, [ALIRAN_MASUK])), [15, 8])
    r.hasil_panggilan(10, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 10, ada)
    lempar15("Server tidak menjawab.")
    r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [10])
    r.hasil_panggilan(13)
    r.const_bilangan(12, 2)
    r.hitung(0x90, 13, 13, 12)
    r.simpan_medan(13, 15, p.indeks_medan_dari(
        kelas, "totalKepalaJaringan", BILANGAN), "angka")
    r.const_teks(12, p.indeks_string_dari("HTTP/"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "startsWith",
                           (BENAR_SALAH, [TEKS_JAVA])), [10, 12])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 13, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.const_teks(12, p.indeks_string_dari(" "))
    r.panggil(0x6E, indeks(TEKS_JAVA, "indexOf",
                           (BILANGAN, [TEKS_JAVA])), [10, 12])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.const_bilangan(3, 0)
    r.lompat_jika(0x35, 13, 3, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.pindah(6, 13)
    r.const_bilangan(3, 4)
    r.hitung(0x90, 6, 6, 3)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [10])
    r.hasil_panggilan(3)
    ada = r.label_baru()
    r.lompat_jika(0x37, 6, 3, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.const_bilangan(6, 0)
    for geser in (1, 2, 3):
        r.const_bilangan(3, geser)
        r.hitung(0x90, 12, 13, 3)
        r.panggil(0x6E, indeks(TEKS_JAVA, "charAt",
                               ("C", [BILANGAN])), [10, 12])
        r.hasil_panggilan(12)
        ada = r.label_baru()
        r.const_bilangan(3, 48)
        r.lompat_jika(0x35, 12, 3, ada)
        lempar15("Balasan jaringan tidak sah.")
        r.tandai(ada)
        ada = r.label_baru()
        r.const_bilangan(3, 57)
        r.lompat_jika(0x37, 12, 3, ada)
        lempar15("Balasan jaringan tidak sah.")
        r.tandai(ada)
        r.const_bilangan(3, 48)
        r.hitung(0x91, 12, 12, 3)
        r.const_bilangan(3, 10)
        r.hitung(0x92, 6, 6, 3)
        r.hitung(0x90, 6, 6, 12)
    # Kepala balasan sampai baris kosong.
    kepala_putaran = r.label_baru()
    kepala_selesai = r.label_baru()
    r.tandai(kepala_putaran)
    r.panggil(0x6E, indeks(kelas, "bacaBaris$jaringan",
                           (TEKS_JAVA, [ALIRAN_MASUK])), [15, 8])
    r.hasil_panggilan(10, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 10, ada)
    lempar15("Balasan jaringan terputus.")
    r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [10])
    r.hasil_panggilan(13)
    r.lompat_jika_nol(0x38, 13, kepala_selesai)
    # Tahap 46: total kepala (status + semua baris kepala)
    # paling banyak 65536; baris tunggal sudah dibatasi
    # 8192 oleh bacaBaris, ini menutup kepala banyak baris.
    r.ambil_medan(12, 15, p.indeks_medan_dari(
        kelas, "totalKepalaJaringan", BILANGAN), "angka")
    r.hitung(0x90, 12, 12, 13)
    r.const_bilangan(13, 2)
    r.hitung(0x90, 12, 12, 13)
    r.simpan_medan(12, 15, p.indeks_medan_dari(
        kelas, "totalKepalaJaringan", BILANGAN), "angka")
    ada = r.label_baru()
    r.const_bilangan(13, 65536)
    r.lompat_jika(0x37, 12, 13, ada)
    lempar15("Kepala jawaban server terlalu besar.")
    r.tandai(ada)
    r.const_teks(12, p.indeks_string_dari(":"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "indexOf",
                           (BILANGAN, [TEKS_JAVA])), [10, 12])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.const_bilangan(3, 0)
    r.lompat_jika(0x36, 13, 3, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.const_bilangan(3, 0)
    r.panggil(0x6E, indeks(TEKS_JAVA, "substring",
                           (TEKS_JAVA, [BILANGAN, BILANGAN])),
              [10, 3, 13])
    r.hasil_panggilan(12, objek=True)
    r.panggil(0x6E, indeks(TEKS_JAVA, "trim", (TEKS_JAVA, [])), [12])
    r.hasil_panggilan(12, objek=True)
    r.panggil(0x6E, indeks(TEKS_JAVA, "toLowerCase", (TEKS_JAVA, [])),
              [12])
    r.hasil_panggilan(12, objek=True)
    r.const_bilangan(3, 1)
    r.hitung(0x90, 13, 13, 3)
    r.panggil(0x6E, indeks(TEKS_JAVA, "substring",
                           (TEKS_JAVA, [BILANGAN])), [10, 13])
    r.hasil_panggilan(10, objek=True)
    r.panggil(0x6E, indeks(TEKS_JAVA, "trim", (TEKS_JAVA, [])), [10])
    r.hasil_panggilan(10, objek=True)

    def kepala_bernama(nama_kepala):
        """Lompat ke label berikut bila nama kepala bukan ini."""
        bukan = r.label_baru()
        r.const_teks(13, p.indeks_string_dari(nama_kepala))
        r.panggil(0x6E, indeks(TEKS_JAVA, "equals",
                               (BENAR_SALAH, [OBJEK])), [12, 13])
        r.hasil_panggilan(13)
        r.lompat_jika_nol(0x38, 13, bukan)
        return bukan

    bukan = kepala_bernama("location")
    r.pindah(7, 10, objek=True)
    r.lompat(kepala_putaran)
    r.tandai(bukan)
    bukan = kepala_bernama("content-type")
    r.pindah(14, 10, objek=True)
    r.lompat(kepala_putaran)
    r.tandai(bukan)
    bukan = kepala_bernama("content-length")
    # Urai angka panjang isi; dobel berbeda atau bersama
    # chunked ditolak (RFC 9112: keduanya rawan selundupan).
    r.const_bilangan(9, 0)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [10])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 13, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.const_bilangan(12, 0)
    urai_putaran = r.label_baru()
    urai_selesai = r.label_baru()
    r.tandai(urai_putaran)
    r.lompat_jika(0x35, 12, 13, urai_selesai)
    r.panggil(0x6E, indeks(TEKS_JAVA, "charAt",
                           ("C", [BILANGAN])), [10, 12])
    r.hasil_panggilan(2)
    ada = r.label_baru()
    r.const_bilangan(3, 48)
    r.lompat_jika(0x35, 2, 3, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    ada = r.label_baru()
    r.const_bilangan(3, 57)
    r.lompat_jika(0x37, 2, 3, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.const_bilangan(3, 48)
    r.hitung(0x91, 2, 2, 3)
    r.const_bilangan(3, 10)
    r.hitung(0x92, 9, 9, 3)
    r.hitung(0x90, 9, 9, 2)
    ada = r.label_baru()
    r.const_bilangan(3, 262144)
    r.lompat_jika(0x37, 9, 3, ada)
    lempar15("Isi jaringan terlalu besar.")
    r.tandai(ada)
    r.const_bilangan(3, 1)
    r.hitung(0x90, 12, 12, 3)
    r.lompat(urai_putaran)
    r.tandai(urai_selesai)
    ada = r.label_baru()
    r.const_bilangan(3, -2)
    r.lompat_jika(0x33, 11, 3, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    ada = r.label_baru()
    r.const_bilangan(3, 0)
    r.lompat_jika(0x34, 11, 3, ada)
    r.lompat_jika(0x32, 11, 9, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.pindah(11, 9)
    r.lompat(kepala_putaran)
    r.tandai(bukan)
    bukan = kepala_bernama("transfer-encoding")
    r.panggil(0x6E, indeks(TEKS_JAVA, "toLowerCase", (TEKS_JAVA, [])),
              [10])
    r.hasil_panggilan(10, objek=True)
    r.const_teks(13, p.indeks_string_dari("chunked"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "contains",
                           (BENAR_SALAH, [RANGKAIAN])), [10, 13])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 13, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    ada = r.label_baru()
    r.const_bilangan(3, 0)
    r.lompat_jika(0x34, 11, 3, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.const_bilangan(11, -2)
    r.lompat(kepala_putaran)
    r.tandai(bukan)
    bukan = kepala_bernama("content-encoding")
    r.panggil(0x6E, indeks(TEKS_JAVA, "toLowerCase", (TEKS_JAVA, [])),
              [10])
    r.hasil_panggilan(10, objek=True)
    r.const_teks(13, p.indeks_string_dari("identity"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "equals",
                           (BENAR_SALAH, [OBJEK])), [10, 13])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 13, ada)
    lempar15("Isi jaringan memakai pengkodean yang belum "
            "didukung.")
    r.tandai(ada)
    r.lompat(kepala_putaran)
    r.tandai(bukan)
    r.lompat(kepala_putaran)
    r.tandai(kepala_selesai)
    # Balasan sementara 1xx selain 101: buang, baca lagi.
    bukan_sementara = r.label_baru()
    r.const_bilangan(13, 100)
    r.lompat_jika(0x34, 6, 13, bukan_sementara)
    r.const_bilangan(13, 200)
    r.lompat_jika(0x35, 6, 13, bukan_sementara)
    r.const_bilangan(13, 101)
    r.lompat_jika(0x32, 6, 13, bukan_sementara)
    r.lompat(status_putaran)
    r.tandai(bukan_sementara)
    # Pengalihan 301/302/303/307/308: pintu lama memeriksa
    # ulang dari awal (paling banyak tiga kali); ambilTeksAman
    # tahap 46 menolaknya dan tidak mengikuti, soket pertama
    # ditutup dan tujuan pengalihan tidak pernah disambung.
    for kode_alih in (301, 302, 303, 307, 308):
        cocok = r.label_baru()
        r.const_bilangan(13, kode_alih)
        r.lompat_jika(0x32, 6, 13, cocok)
        berikut = r.label_baru()
        r.lompat(berikut)
        r.tandai(cocok)
        r.pindah16(12, 17, objek=True)
        ikut_lama = r.label_baru()
        r.lompat_jika_nol(0x38, 12, ikut_lama)
        tutup_aman(r, 5, 13)
        r.const_bilangan(5, 0)
        lempar15("Server mengalihkan alamat, dan pengalihan "
                 "ditolak.")
        r.tandai(ikut_lama)
        tutup_aman(r, 5, 12)
        r.const_bilangan(5, 0)
        ada = r.label_baru()
        r.lompat_jika_nol(0x39, 7, ada)
        lempar15("Pengalihan jaringan tidak membawa tujuan.")
        r.tandai(ada)
        r.const_bilangan(13, 1)
        r.hitung(0x90, 4, 4, 13)
        ada = r.label_baru()
        r.const_bilangan(13, 3)
        r.lompat_jika(0x37, 4, 13, ada)
        lempar15("Pengalihan jaringan terlalu banyak.")
        r.tandai(ada)
        r.panggil(0x6E, indeks(URI_JAVA, "resolve",
                               (URI_JAVA, [TEKS_JAVA])), [1, 7])
        r.hasil_panggilan(1, objek=True)
        r.panggil(0x6E, indeks(URI_JAVA, "toString",
                               (TEKS_JAVA, [])), [1])
        r.hasil_panggilan(0, objek=True)
        r.lompat(putaran)
        r.tandai(berikut)
    ada = r.label_baru()
    r.const_bilangan(13, 200)
    r.lompat_jika(0x32, 6, 13, ada)
    r.buat_objek(12, p.indeks_tipe_dari(PEMBANGUN_TEKS))
    r.panggil(0x70, indeks(PEMBANGUN_TEKS, "<init>", (KOSONG, [])),
              [12])
    r.const_teks(14, p.indeks_string_dari("Server menjawab kode "))
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [12, 14])
    r.hasil_panggilan(12, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [BILANGAN])), [12, 6])
    r.hasil_panggilan(12, objek=True)
    r.const_teks(14, p.indeks_string_dari("."))
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [12, 14])
    r.hasil_panggilan(12, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "toString",
                           (TEKS_JAVA, [])), [12])
    r.hasil_panggilan(12, objek=True)
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [15, 12])
    r.const_bilangan(12, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.tandai(ada)
    # Jenis isi hanya teks atau json.
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 14, ada)
    lempar15("Isi jaringan bukan teks.")
    r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "toLowerCase", (TEKS_JAVA, [])),
              [14])
    r.hasil_panggilan(14, objek=True)
    r.const_teks(12, p.indeks_string_dari("text/"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "startsWith",
                           (BENAR_SALAH, [TEKS_JAVA])), [14, 12])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 13, ada)
    r.const_teks(12, p.indeks_string_dari("application/json"))
    r.panggil(0x6E, indeks(TEKS_JAVA, "contains",
                           (BENAR_SALAH, [RANGKAIAN])), [14, 12])
    r.hasil_panggilan(13)
    ada2 = r.label_baru()
    r.lompat_jika_nol(0x39, 13, ada2)
    lempar15("Isi jaringan bukan teks.")
    r.tandai(ada2)
    r.tandai(ada)
    # Isi menurut panjang, chunked, atau sampai sambungan tutup.
    r.buat_objek(9, p.indeks_tipe_dari(PENAMPUNG_BYTE))
    r.panggil(0x70, indeks(PENAMPUNG_BYTE, "<init>", (KOSONG, [])),
              [9])
    isi_selesai = r.label_baru()
    chunked = r.label_baru()
    r.const_bilangan(13, -2)
    r.lompat_jika(0x32, 11, 13, chunked)
    tepat = r.label_baru()
    r.const_bilangan(13, 0)
    r.lompat_jika(0x35, 11, 13, tepat)
    # Tanpa panjang: baca sampai server menutup (Connection:
    # close sudah diminta), tetap berbatas byte.
    r.const_bilangan(13, 8192)
    r.buat_larik(10, 13, p.indeks_tipe_dari(LARIK_BYTE))
    awal_baca = r.label_baru()
    r.tandai(awal_baca)
    r.const_bilangan(12, 0)
    r.const_bilangan(13, 8192)
    r.panggil(0x6E, indeks(ALIRAN_MASUK, "read",
                           (BILANGAN, [LARIK_BYTE, BILANGAN,
                                       BILANGAN])),
              [8, 10, 12, 13])
    r.hasil_panggilan(11)
    r.const_bilangan(13, -1)
    r.lompat_jika(0x32, 11, 13, isi_selesai)
    r.const_bilangan(12, 0)
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "write",
                           (KOSONG, [LARIK_BYTE, BILANGAN,
                                     BILANGAN])), [9, 10, 12, 11])
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "size", (BILANGAN, [])),
              [9])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.const_bilangan(12, 262144)
    r.lompat_jika(0x37, 13, 12, ada)
    lempar15("Isi jaringan terlalu besar.")
    r.tandai(ada)
    r.lompat(awal_baca)
    r.tandai(tepat)
    r.panggil(0x6E, indeks(kelas, "bacaTepat$jaringan",
                           (KOSONG, [ALIRAN_MASUK, PENAMPUNG_BYTE,
                                     BILANGAN])), [15, 8, 9, 11])
    r.lompat(isi_selesai)
    r.tandai(chunked)
    potongan_putaran = r.label_baru()
    r.tandai(potongan_putaran)
    r.panggil(0x6E, indeks(kelas, "bacaBaris$jaringan",
                           (TEKS_JAVA, [ALIRAN_MASUK])), [15, 8])
    r.hasil_panggilan(10, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 10, ada)
    lempar15("Balasan jaringan terputus.")
    r.tandai(ada)
    # Ukuran potongan heksadesimal, boleh berujung ;tambahan.
    r.const_bilangan(11, 0)
    r.const_bilangan(2, 0)   # banyak digit heksa
    r.const_bilangan(12, 0)  # urutan huruf
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [10])
    r.hasil_panggilan(13)
    heksa_putaran = r.label_baru()
    heksa_selesai = r.label_baru()
    r.tandai(heksa_putaran)
    r.lompat_jika(0x35, 12, 13, heksa_selesai)
    r.panggil(0x6E, indeks(TEKS_JAVA, "charAt",
                           ("C", [BILANGAN])), [10, 12])
    r.hasil_panggilan(3)
    r.const_bilangan(7, 59)  # ;
    r.lompat_jika(0x32, 3, 7, heksa_selesai)
    r.const_bilangan(7, 32)  # spasi
    r.lompat_jika(0x32, 3, 7, heksa_selesai)
    digit_angka = r.label_baru()
    r.const_bilangan(7, 48)
    r.lompat_jika(0x34, 3, 7, digit_angka)
    r.const_bilangan(7, 57)
    r.lompat_jika(0x36, 3, 7, digit_angka)
    r.const_bilangan(7, 48)
    r.hitung(0x91, 3, 3, 7)
    digit_siap = r.label_baru()
    r.lompat(digit_siap)
    r.tandai(digit_angka)
    digit_kecil = r.label_baru()
    r.const_bilangan(7, 97)
    r.lompat_jika(0x34, 3, 7, digit_kecil)
    r.const_bilangan(7, 102)
    r.lompat_jika(0x36, 3, 7, digit_kecil)
    r.const_bilangan(7, 87)
    r.hitung(0x91, 3, 3, 7)
    r.lompat(digit_siap)
    r.tandai(digit_kecil)
    r.const_bilangan(7, 65)
    ada = r.label_baru()
    r.lompat_jika(0x35, 3, 7, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.const_bilangan(7, 70)
    ada = r.label_baru()
    r.lompat_jika(0x37, 3, 7, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.const_bilangan(7, 55)
    r.hitung(0x91, 3, 3, 7)
    r.tandai(digit_siap)
    r.const_bilangan(7, 16)
    r.hitung(0x92, 11, 11, 7)
    r.hitung(0x90, 11, 11, 3)
    ada = r.label_baru()
    r.const_bilangan(7, 262144)
    r.lompat_jika(0x37, 11, 7, ada)
    lempar15("Isi jaringan terlalu besar.")
    r.tandai(ada)
    r.const_bilangan(7, 1)
    r.hitung(0x90, 2, 2, 7)
    r.hitung(0x90, 12, 12, 7)
    r.lompat(heksa_putaran)
    r.tandai(heksa_selesai)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 2, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    trailer = r.label_baru()
    r.lompat_jika_nol(0x38, 11, trailer)
    r.panggil(0x6E, indeks(kelas, "bacaTepat$jaringan",
                           (KOSONG, [ALIRAN_MASUK, PENAMPUNG_BYTE,
                                     BILANGAN])), [15, 8, 9, 11])
    r.panggil(0x6E, indeks(kelas, "bacaBaris$jaringan",
                           (TEKS_JAVA, [ALIRAN_MASUK])), [15, 8])
    r.hasil_panggilan(10, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 10, ada)
    lempar15("Balasan jaringan terputus.")
    r.tandai(ada)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [10])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 13, ada)
    lempar15("Balasan jaringan tidak sah.")
    r.tandai(ada)
    r.lompat(potongan_putaran)
    r.tandai(trailer)
    # Kepala penutup sesudah potongan nol sampai baris kosong;
    # sambungan tutup di sini ditoleransi.
    r.panggil(0x6E, indeks(kelas, "bacaBaris$jaringan",
                           (TEKS_JAVA, [ALIRAN_MASUK])), [15, 8])
    r.hasil_panggilan(10, objek=True)
    r.lompat_jika_nol(0x38, 10, isi_selesai)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [10])
    r.hasil_panggilan(13)
    r.lompat_jika_nol(0x38, 13, isi_selesai)
    r.lompat(trailer)
    r.tandai(isi_selesai)
    tutup_aman(r, 5, 12)
    r.const_bilangan(5, 0)
    r.const_teks(12, p.indeks_string_dari("UTF-8"))
    r.panggil(0x6E, indeks(PENAMPUNG_BYTE, "toString",
                           (TEKS_JAVA, [TEKS_JAVA])), [9, 12])
    r.hasil_panggilan(14, objek=True)
    r.panggil(0x6E, indeks(TEKS_JAVA, "length", (BILANGAN, [])), [14])
    r.hasil_panggilan(13)
    ada = r.label_baru()
    r.const_bilangan(12, 262144)
    r.lompat_jika(0x37, 13, 12, ada)
    lempar15("Isi jaringan terlalu besar.")
    r.tandai(ada)
    r.kembali(14, objek=True)
    r.tandai(label_akhir_coba)
    r.coba.append((awal_coba, label_akhir_coba, label_penangkap))
    label_selesai = r.label_baru()
    r.lompat(label_selesai)
    r.tandai(label_penangkap)
    r.pindah_pengecualian(12)
    ada_soket = r.label_baru()
    r.lompat_jika_nol(0x38, 5, ada_soket)
    tutup_aman(r, 5, 13)
    r.tandai(ada_soket)
    r.contoh_dari(13, 12, p.indeks_tipe_dari(kelas_k))
    bukan_kesalahan = r.label_baru()
    r.lompat_jika_nol(0x38, 13, bukan_kesalahan)
    r.lempar(12)
    r.tandai(bukan_kesalahan)
    r.panggil(0x6E, indeks(LEMPARAN, "getMessage", (TEKS_JAVA, [])),
              [12])
    r.hasil_panggilan(12, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 12, ada)
    r.const_teks(12, p.indeks_string_dari(
        "Jaringan gagal tanpa pesan."))
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [15, 12])
    r.const_bilangan(12, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.tandai(ada)
    r.buat_objek(14, p.indeks_tipe_dari(PEMBANGUN_TEKS))
    r.panggil(0x70, indeks(PEMBANGUN_TEKS, "<init>", (KOSONG, [])),
              [14])
    r.const_teks(13, p.indeks_string_dari("Jaringan gagal: "))
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [14, 13])
    r.hasil_panggilan(14, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "append",
                           (PEMBANGUN_TEKS, [TEKS_JAVA])), [14, 12])
    r.hasil_panggilan(14, objek=True)
    r.panggil(0x6E, indeks(PEMBANGUN_TEKS, "toString",
                           (TEKS_JAVA, [])), [14])
    r.hasil_panggilan(12, objek=True)
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [15, 12])
    r.const_bilangan(12, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.tandai(label_selesai)
    r.const_teks(14, p.indeks_string_dari(""))
    r.kembali(14, objek=True)
    perintah = r.selesai()
    penyusun.metode["ambilLangsung$jaringan"].kode = dex.Kode(
        18, 3, 4, perintah, coba=r.coba_terurai)

    # run(): pekerja utas jaringan
    r = Perakit()
    # register: 0 hasil/pesan, 1 pengecualian,
    # 2 daftar tuan/sementara, 3 diri
    label_akhir_coba = r.label_baru()
    label_penangkap = r.label_baru()
    awal_coba = r.letak
    r.ambil_medan(0, 3, p.indeks_medan_dari(
        kelas, "alamatJaringan", TEKS_JAVA), "teks")
    r.ambil_medan(2, 3, p.indeks_medan_dari(
        kelas, "daftarTuanJaringan", DAFTAR_JAVA), "daftarteks")
    r.panggil(0x6E, indeks(kelas, "ambilLangsung$jaringan",
                           (TEKS_JAVA, [TEKS_JAVA, DAFTAR_JAVA])),
              [3, 0, 2])
    r.hasil_panggilan(0, objek=True)
    r.simpan_medan(0, 3, p.indeks_medan_dari(
        kelas, "hasilJaringan", TEKS_JAVA), "teks")
    r.const_bilangan(2, 0)
    r.simpan_medan(2, 3, p.indeks_medan_dari(
        kelas, "galatJaringan", TEKS_JAVA), "teks")
    r.tandai(label_akhir_coba)
    r.coba.append((awal_coba, label_akhir_coba, label_penangkap))
    selesai = r.label_baru()
    r.lompat(selesai)
    r.tandai(label_penangkap)
    r.pindah_pengecualian(1)
    r.panggil(0x6E, indeks(LEMPARAN, "getMessage", (TEKS_JAVA, [])),
              [1])
    r.hasil_panggilan(0, objek=True)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 0, ada)
    r.const_teks(0, p.indeks_string_dari(
        "Jaringan gagal tanpa pesan."))
    r.tandai(ada)
    r.simpan_medan(0, 3, p.indeks_medan_dari(
        kelas, "galatJaringan", TEKS_JAVA), "teks")
    r.const_bilangan(2, 0)
    r.simpan_medan(2, 3, p.indeks_medan_dari(
        kelas, "hasilJaringan", TEKS_JAVA), "teks")
    r.tandai(selesai)
    r.kembali()
    perintah = r.selesai()
    penyusun.metode["run"].kode = dex.Kode(
        4, 1, 3, perintah, coba=r.coba_terurai)

    # ambilTeks$jaringan(teks) -> teks: utas pekerja + tunggu.
    # Pintu lama: daftar tuan dikosongkan (null), jadi tanpa
    # daftar tuan dan pengalihan diikuti seperti semula.
    r = Perakit()
    # register: 0 utas, 1 galat, 2 hasil, 3 diri, 4 alamat
    r.simpan_medan(4, 3, p.indeks_medan_dari(
        kelas, "alamatJaringan", TEKS_JAVA), "teks")
    r.const_bilangan(2, 0)
    r.simpan_medan(2, 3, p.indeks_medan_dari(
        kelas, "daftarTuanJaringan", DAFTAR_JAVA), "daftarteks")
    r.simpan_medan(2, 3, p.indeks_medan_dari(
        kelas, "hasilJaringan", TEKS_JAVA), "teks")
    r.simpan_medan(2, 3, p.indeks_medan_dari(
        kelas, "galatJaringan", TEKS_JAVA), "teks")
    r.buat_objek(0, p.indeks_tipe_dari(UTAS))
    r.panggil(0x70, indeks(UTAS, "<init>", (KOSONG, [PEKERJA])),
              [0, 3])
    r.panggil(0x6E, indeks(UTAS, "start", (KOSONG, [])), [0])
    r.panggil(0x6E, indeks(UTAS, "join", (KOSONG, [])), [0])
    r.ambil_medan(1, 3, p.indeks_medan_dari(
        kelas, "galatJaringan", TEKS_JAVA), "teks")
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 1, ada)
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [3, 1])
    r.const_bilangan(1, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.tandai(ada)
    r.ambil_medan(2, 3, p.indeks_medan_dari(
        kelas, "hasilJaringan", TEKS_JAVA), "teks")
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 2, ada)
    r.const_teks(2, p.indeks_string_dari(""))
    r.tandai(ada)
    r.kembali(2, objek=True)
    penyusun.metode["ambilTeks$jaringan"].kode = dex.Kode(
        5, 2, 2, r.selesai())

    # ambilTeksAman$jaringan(teks, daftar tuan) -> teks:
    # tahap 46. Daftar disalin lebih dulu, utas pekerja
    # ditunggu paling lama total 20000 milidetik
    # (jaBatasTotalMs); masih hidup sesudah itu berarti
    # Kesalahan batas total, bukan hasil kosong diam-diam.
    # Utas pekerja yang tertinggal tidak dipaksa mati di
    # sini; soketnya tetap berbatas sambung 5000 dan baca
    # 10000, dan panggilan berikutnya menimpa medan hasil.
    r = Perakit()
    # register: 0 utas, 1 galat/hidup, 2 hasil/salinan/batas,
    # 3 pasangan batas, 4 diri, 5 alamat, 6 daftar tuan
    r.buat_objek(2, p.indeks_tipe_dari(DAFTAR_JAVA))
    r.panggil(0x70, indeks(DAFTAR_JAVA, "<init>",
                           (KOSONG, [KOLEKSI])), [2, 6])
    r.simpan_medan(5, 4, p.indeks_medan_dari(
        kelas, "alamatJaringan", TEKS_JAVA), "teks")
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "daftarTuanJaringan", DAFTAR_JAVA), "daftarteks")
    r.const_bilangan(2, 0)
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "hasilJaringan", TEKS_JAVA), "teks")
    r.simpan_medan(2, 4, p.indeks_medan_dari(
        kelas, "galatJaringan", TEKS_JAVA), "teks")
    r.buat_objek(0, p.indeks_tipe_dari(UTAS))
    r.panggil(0x70, indeks(UTAS, "<init>", (KOSONG, [PEKERJA])),
              [0, 4])
    r.panggil(0x6E, indeks(UTAS, "start", (KOSONG, [])), [0])
    r.const_panjang(2, 20000)
    r.panggil(0x6E, indeks(UTAS, "join", (KOSONG, [PANJANG_JAVA])),
              [0, 2, 3])
    r.panggil(0x6E, indeks(UTAS, "isAlive", (BENAR_SALAH, [])),
              [0])
    r.hasil_panggilan(1)
    selesai_tunggu = r.label_baru()
    r.lompat_jika_nol(0x38, 1, selesai_tunggu)
    r.const_teks(1, p.indeks_string_dari(
        "Jaringan melewati batas waktu total 20000 milidetik."))
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [4, 1])
    r.const_bilangan(1, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.tandai(selesai_tunggu)
    r.ambil_medan(1, 4, p.indeks_medan_dari(
        kelas, "galatJaringan", TEKS_JAVA), "teks")
    ada = r.label_baru()
    r.lompat_jika_nol(0x38, 1, ada)
    r.panggil(0x6E, indeks(kelas, "lemparJaringan$jaringan",
                           (KOSONG, [TEKS_JAVA])), [4, 1])
    r.const_bilangan(1, 0)  # reset tipe register pesan: lempar selalu melempar, verifier menganggap bisa kembali
    r.tandai(ada)
    r.ambil_medan(2, 4, p.indeks_medan_dari(
        kelas, "hasilJaringan", TEKS_JAVA), "teks")
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 2, ada)
    r.const_teks(2, p.indeks_string_dari(""))
    r.tandai(ada)
    r.kembali(2, objek=True)
    penyusun.metode["ambilTeksAman$jaringan"].kode = dex.Kode(
        7, 3, 3, r.selesai())



def _isi_kode(penyusun):
    p = penyusun.penulis
    program = penyusun.program

    # Pembuat: panggil pembuat Activity, lalu kembali.
    perakit = Perakit()
    perakit.panggil(0x70, p.indeks_metode_dari(
        AKTIVITAS, "<init>", (KOSONG, [])), [0])
    perakit.kembali()
    penyusun.pembuat.kode = dex.Kode(1, 1, 1, perakit.selesai())

    _isi_on_create(penyusun)
    if penyusun.ada_ketuk or penyusun.ada_daftar_menu:
        _isi_on_click(penyusun)
    if penyusun.unsur_dinamis or penyusun.ada_daftar_menu or \
            penyusun.ada_fg:
        _isi_segarkan(penyusun)
    if penyusun.ada_fg:
        _isi_metode_fg(penyusun)
    if penyusun.ada_daftar_butir:
        _isi_akses_baris(penyusun)
    if penyusun.ada_ikon_fg:
        _isi_ikon_drawable(penyusun)
    if penyusun.perlu_gambar:
        _isi_gambar_layar(penyusun)
    if penyusun.banyak_layar:
        _isi_buka_tutup(penyusun)
    for nama in program.urutan_fungsi:
        _isi_fungsi(penyusun, nama)
    _isi_bentuk(penyusun)
    if penyusun.ada_gambar_ikon:
        _isi_ikon(penyusun)
    if penyusun.ada_layanan_server:
        _isi_layanan_server(penyusun)
    if penyusun.ada_animasi:
        _isi_animasi(penyusun)
    if penyusun.ada_gerbang:
        _isi_izin_jalan(penyusun)
    if penyusun.ada_geser:
        _isi_geser(penyusun)
    if penyusun.ada_runtime:
        _isi_siklus_runtime(penyusun)
        _isi_runtime(penyusun)
    if penyusun.ada_jaringan:
        if penyusun.ada_jaringan_baru:
            _isi_jaringan(penyusun)
        else:
            _isi_jaringan_lama(penyusun)
    if "prefs$simpan" in penyusun.metode:
        _isi_simpan(penyusun)
    if "lemparByte$byte" in penyusun.metode:
        _isi_byte(penyusun)
    if "desimalKeTeks$bagi" in penyusun.metode:
        _isi_desimal(penyusun)


def _medan_bilangan(penyusun, nama):
    return penyusun.penulis.indeks_medan_dari(
        penyusun.nama_kelas, nama, BILANGAN)


def _isi_on_create(penyusun):
    program = penyusun.program
    # Lokal: 0 susunan, 1 unsur, 2 nilai sementara, 3 grup pilihan.
    bingkai = Bingkai(penyusun, 4, 1)
    r = bingkai.perakit
    diri = bingkai.register_diri
    bundel = bingkai.register_masukan[0]
    r.panggil(0x6F, bingkai.indeks_metode(
        AKTIVITAS, "onCreate", (KOSONG, [BUNDEL])), [diri, bundel])

    # Nilai keadaan diisi menurut urutan penulisannya.
    for nilai in program.nilai:
        if nilai["ungkapan"] is None:
            continue
        jenis = penyusun.nilai[nilai["nama"]]["jenis"]
        jenis_awal = penyusun.jenis_ungkapan(
            nilai["ungkapan"], {})
        bingkai.baris_kini = nilai["nomor"]
        bingkai._siapkan_jenis_bawaan(nilai["ungkapan"])
        bingkai.nilai_ungkapan(nilai["ungkapan"], 2, 0)
        bingkai.konversi(2, jenis_awal, jenis)
        r.simpan_medan(2, diri,
                       bingkai.indeks_medan(nilai["nama"], jenis),
                       jenis)
    if penyusun.ada_fg:
        # Warna gelap adaptif: uiMode malam 0x20 dari topeng
        # 0x30 konfigurasi, disimpan sekali di onCreate.
        r.panggil(0x6E, bingkai.indeks_metode(
            KONTEKS, "getResources", (SUMBER_DAYA, [])), [diri])
        r.hasil_panggilan(2, objek=True)
        r.panggil(0x6E, bingkai.indeks_metode(
            SUMBER_DAYA, "getConfiguration",
            (KONFIGURASI, [])), [2])
        r.hasil_panggilan(2, objek=True)
        r.ambil_medan(
            2, 2,
            penyusun.penulis.indeks_medan_dari(
                KONFIGURASI, "uiMode", BILANGAN), "angka")
        r.const_bilangan(bingkai.sementara(0), 48)
        r.hitung(0x95, 2, 2, bingkai.sementara(0))
        r.const_bilangan(bingkai.sementara(0), 32)
        label_terang = r.label_baru()
        label_akhir = r.label_baru()
        r.lompat_jika(0x33, 2, bingkai.sementara(0),
                      label_terang)
        r.const_bilangan(2, 1)
        r.lompat(label_akhir)
        r.tandai(label_terang)
        r.const_bilangan(2, 0)
        r.tandai(label_akhir)
        r.simpan_medan(
            2, diri,
            penyusun.penulis.indeks_medan_dari(
                penyusun.nama_kelas, "gelapFg", BENAR_SALAH),
            "benarsalah")
        for unsur in program.unsur:
            if unsur["jenis"] == "pilihfg":
                awal_p = next(
                    (i for i, pl in enumerate(
                        unsur["pilihan_fg"]) if pl["terpilih"]),
                    -1)
                r.const_bilangan(2, awal_p)
                r.simpan_medan(
                    2, diri,
                    penyusun.penulis.indeks_medan_dari(
                        penyusun.nama_kelas,
                        "pilihanKini" + unsur["medan"], BILANGAN),
                    "angka")
            if unsur["jenis"] == "centangfg":
                r.const_bilangan(2, unsur["awal"])
                r.simpan_medan(
                    2, diri,
                    penyusun.penulis.indeks_medan_dari(
                        penyusun.nama_kelas,
                        "centangKini%d" % unsur["nomor_ketuk"],
                        BENAR_SALAH), "benarsalah")
    if "utama" in penyusun.fungsi:
        # utama jalur G dipanggil sekali di awal onCreate
        # sesudah nilai keadaan terisi, sebelum unsur dibuat:
        # draf dan kecepatan tersimpan dimuat di sini.
        masukan_u, hasil_u = penyusun.fungsi["utama"]
        r.panggil(0x6E, bingkai.indeks_metode(
            penyusun.nama_kelas, "utama",
            (JENIS_KE_DESKRIPTOR[hasil_u], [])), [diri])
        if hasil_u != "kosong":
            r.hasil_panggilan(2)
    # Nilai awal unsur yang menyatakan dirinya sendiri.
    for unsur in program.unsur:
        if unsur["jenis"] == "isian":
            r.const_teks(2, penyusun.penulis.indeks_string_dari(""))
            r.simpan_medan(2, diri, bingkai.indeks_medan(
                unsur["nama"], "teks"), "teks")
        elif unsur["jenis"] == "centang":
            r.const_bilangan(2, unsur["awal"])
            r.simpan_medan(2, diri, bingkai.indeks_medan(
                unsur["nama"], "benarsalah"), "benarsalah")
        elif unsur["jenis"] == "pilih":
            r.const_teks(2, penyusun.penulis.indeks_string_dari(
                unsur["pilihan"][0]))
            r.simpan_medan(2, diri, bingkai.indeks_medan(
                unsur["nama"], "teks"), "teks")

    if penyusun.perlu_gambar:
        for nama in ("layarKini", "tumpukanLayar", "kedalamanLayar"):
            r.const_bilangan(2, 0)
            r.simpan_medan(2, diri, _medan_bilangan(penyusun, nama),
                           "angka")
        r.const_bilangan(2, 0)
        r.panggil(0x6E, bingkai.indeks_metode(
            penyusun.nama_kelas, "gambarLayar",
            (KOSONG, [BILANGAN])), [diri, 2])
    elif penyusun.perlu_gambar:
        r.const_bilangan(2, 0)
        r.panggil(0x6E, bingkai.indeks_metode(
            penyusun.nama_kelas, "gambarLayar",
            (KOSONG, [BILANGAN])), [diri, 2])
    else:
        _gambar_unsur(penyusun, bingkai, program.unsur)
    r.kembali()
    penyusun.metode["onCreate"].kode = dex.Kode(
        bingkai.jumlah_register, 2, 2, r.selesai())


def _pasang_animasi(penyusun, bingkai, unsur, register_unsur):
    """Animasi masuk unsur; register 2 dipakai sementara."""
    if not unsur.get("animasi"):
        return
    r = bingkai.perakit
    r.const_bilangan(2, ANIMASI_SAH[unsur["animasi"]])
    r.panggil(0x6E, bingkai.indeks_metode(
        penyusun.nama_kelas, "animasiUnsur$animasi",
        (KOSONG, [TAMPILAN, BILANGAN])),
        [bingkai.register_diri, register_unsur, 2])


def _panggil_fg(bingkai, kelas, nama, proto, register):
    bingkai.perakit.panggil(
        0x6E, bingkai.indeks_metode(kelas, nama, proto), register)


def _teks_fg(penyusun, bingkai, register, isi):
    bingkai.perakit.const_teks(
        register, penyusun.penulis.indeks_string_dari(isi))


def _warna_fg(penyusun, bingkai, tujuan, terang, gelap):
    """Warna token PlaTheme terang/gelap menurut gelapFg."""
    r = bingkai.perakit
    cek = bingkai.sementara(0)
    r.ambil_medan(
        cek, bingkai.register_diri,
        penyusun.penulis.indeks_medan_dari(
            penyusun.nama_kelas, "gelapFg", BENAR_SALAH),
        "benarsalah")
    label_terang = r.label_baru()
    label_akhir = r.label_baru()
    r.lompat_jika_nol(0x38, cek, label_terang)
    r.const_bilangan(tujuan, gelap)
    r.lompat(label_akhir)
    r.tandai(label_terang)
    r.const_bilangan(tujuan, terang)
    r.tandai(label_akhir)


def _gambar_unsur(penyusun, bingkai, daftar_unsur,
                  judul_layar=None):
    """Gambar satu layar ke susunan tegak lalu pasang jadi isi.

    Register lokal bingkai: 0 susunan, 1 unsur, 2 sementara,
    3 grup pilihan. Keadaan isian/centang/pilihan dibaca dari
    medan nilai, jadi awet saat layar digambar ulang.
    """
    r = bingkai.perakit
    diri = bingkai.register_diri
    r.buat_objek(0, penyusun.penulis.indeks_tipe_dari(SUSUNAN_TEGAK))
    r.panggil(0x70, bingkai.indeks_metode(
        SUSUNAN_TEGAK, "<init>", (KOSONG, [KONTEKS])), [0, diri])
    r.const_bilangan(2, 1)
    r.panggil(0x6E, bingkai.indeks_metode(
        SUSUNAN_TEGAK, "setOrientation", (KOSONG, [BILANGAN])),
        [0, 2])
    if penyusun.ada_fg and judul_layar:
        # PlaScreen jalur F: judul tampil sebagai heading
        # tepat sekali; judul heading tepat sekali di wadah
        # gulir terluar pada akhir gambar layar.
        r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(TULISAN))
        r.panggil(0x70, bingkai.indeks_metode(
            TULISAN, "<init>", (KOSONG, [KONTEKS])), [1, diri])
        _teks_fg(penyusun, bingkai, 2, judul_layar)
        _panggil_fg(bingkai, TULISAN, "setText",
                    (KOSONG, [RANGKAIAN]), [1, 2])
        r.const_bilangan(2, 1)
        _panggil_fg(bingkai, TAMPILAN, "setAccessibilityHeading",
                    (KOSONG, [BENAR_SALAH]), [1, 2])
        _panggil_fg(bingkai, GRUP_TAMPILAN, "addView",
                    (KOSONG, [TAMPILAN]), [0, 1])
    if penyusun.ada_gerbang and penyusun.perlu_gambar:
        # Gambar ulang banyak layar/daftar menu: statusTeks
        # lama tidak lagi di susunan baru, kosongkan dulu
        # supaya pastikan status di akhir menggantinya.
        r.const_bilangan(2, 0)
        r.simpan_medan(
            2, diri,
            penyusun.penulis.indeks_medan_dari(
                penyusun.nama_kelas, "statusTeks", TULISAN),
            "teks")

    for unsur in daftar_unsur:
        if unsur["jenis"] == "daftarbutir":
            # Baris menu F/G1: tiap butir satu Button
            # berlabel gabungan judul dan keterangan tepat
            # sekali, keadaan terpisah sebagai
            # stateDescription, ikon compound dekoratif,
            # delegate AksesBaris membawa label klik
            # ACTION_CLICK dan aksi khusus maks tiga sebagai
            # AccessibilityAction (bukan tombol terlihat).
            for butir, nomor_butir, nomor_aksi in zip(
                    unsur["butir"], unsur["nomor_butir"],
                    unsur["nomor_aksi"]):
                r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(
                    TOMBOL))
                r.panggil(0x70, bingkai.indeks_metode(
                    TOMBOL, "<init>", (KOSONG, [KONTEKS])),
                    [1, diri])
                gabung = butir["teks"]
                if butir["keterangan"]:
                    gabung += ", " + butir["keterangan"]
                _teks_fg(penyusun, bingkai, 2, gabung)
                _panggil_fg(bingkai, TULISAN, "setText",
                            (KOSONG, [RANGKAIAN]), [1, 2])
                if butir["keadaan"]:
                    _teks_fg(penyusun, bingkai, 2,
                             butir["keadaan"])
                    _panggil_fg(
                        bingkai, TAMPILAN, "setStateDescription",
                        (KOSONG, [RANGKAIAN]), [1, 2])
                r.const_bilangan(2, 192)
                _panggil_fg(bingkai, TAMPILAN, "setMinimumHeight",
                            (KOSONG, [BILANGAN]), [1, 2])
                r.const_bilangan(2, nomor_butir)
                _panggil_fg(bingkai, TAMPILAN, "setId",
                            (KOSONG, [BILANGAN]), [1, 2])
                _panggil_fg(bingkai, TAMPILAN,
                            "setOnClickListener",
                            (KOSONG, [PENDENGAR_KETUK]), [1, diri])
                if butir.get("ikon"):
                    _pasang_ikon_fg(penyusun, bingkai,
                                    butir["ikon"])
                # Delegate akses baris ini.
                delegate = bingkai.sementara(0)
                r.buat_objek(
                    delegate,
                    penyusun.penulis.indeks_tipe_dari(
                        penyusun.kelas_akses))
                _teks_fg(penyusun, bingkai,
                         bingkai.sementara(1),
                         butir["label_klik_akhir"])
                r.panggil(0x70, bingkai.indeks_metode(
                    penyusun.kelas_akses, "<init>",
                    (KOSONG, [penyusun.kelas_pemilik,
                              TEKS_JAVA])),
                    [delegate, diri, bingkai.sementara(1)])
                slot_medan = (("aksiId", "aksiLabel"),
                              ("aksiId2", "aksiLabel2"),
                              ("aksiId3", "aksiLabel3"))
                for (label_aksi, _), nomor_a, (medan_id,
                        medan_label) in zip(
                        butir["aksi"], nomor_aksi, slot_medan):
                    r.const_bilangan(bingkai.sementara(1),
                                     nomor_a)
                    r.simpan_medan(
                        bingkai.sementara(1), delegate,
                        penyusun.penulis.indeks_medan_dari(
                            penyusun.kelas_akses, medan_id,
                            BILANGAN), "angka")
                    _teks_fg(penyusun, bingkai,
                             bingkai.sementara(1), label_aksi)
                    r.simpan_medan(
                        bingkai.sementara(1), delegate,
                        penyusun.penulis.indeks_medan_dari(
                            penyusun.kelas_akses, medan_label,
                            TEKS_JAVA), "teks")
                _panggil_fg(bingkai, TAMPILAN,
                            "setAccessibilityDelegate",
                            (KOSONG, [DELEGATE_AKSES]),
                            [1, delegate])
                _panggil_fg(bingkai, GRUP_TAMPILAN, "addView",
                            (KOSONG, [TAMPILAN]), [0, 1])
            _pasang_animasi(penyusun, bingkai, unsur, 1)
            continue
        if unsur["jenis"] == "pilihfg":
            r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(
                TULISAN))
            r.panggil(0x70, bingkai.indeks_metode(
                TULISAN, "<init>", (KOSONG, [KONTEKS])),
                [1, diri])
            _teks_fg(penyusun, bingkai, 2, unsur["teks"])
            _panggil_fg(bingkai, TULISAN, "setText",
                        (KOSONG, [RANGKAIAN]), [1, 2])
            r.const_bilangan(2, 1)
            _panggil_fg(bingkai, TAMPILAN,
                        "setAccessibilityHeading",
                        (KOSONG, [BENAR_SALAH]), [1, 2])
            _panggil_fg(bingkai, GRUP_TAMPILAN, "addView",
                        (KOSONG, [TAMPILAN]), [0, 1])
            r.buat_objek(3, penyusun.penulis.indeks_tipe_dari(
                GRUP_PILIHAN))
            r.panggil(0x70, bingkai.indeks_metode(
                GRUP_PILIHAN, "<init>", (KOSONG, [KONTEKS])),
                [3, diri])
            r.simpan_medan(
                3, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, unsur["medan"],
                    GRUP_PILIHAN), "teks")
            for pilihan, nomor_p in zip(
                    unsur["pilihan_fg"],
                    unsur["nomor_pilihan_fg"]):
                r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(
                    TOMBOL_PILIHAN))
                r.panggil(0x70, bingkai.indeks_metode(
                    TOMBOL_PILIHAN, "<init>",
                    (KOSONG, [KONTEKS])), [1, diri])
                _teks_fg(penyusun, bingkai, 2, pilihan["teks"])
                _panggil_fg(bingkai, TULISAN, "setText",
                            (KOSONG, [RANGKAIAN]), [1, 2])
                r.ambil_medan(
                    2, diri,
                    penyusun.penulis.indeks_medan_dari(
                        penyusun.nama_kelas,
                        "pilihanKini" + unsur["medan"], BILANGAN),
                    "angka")
                r.const_bilangan(
                    bingkai.sementara(0),
                    unsur["pilihan_fg"].index(pilihan))
                label_beda = r.label_baru()
                label_sama = r.label_baru()
                r.lompat_jika(0x33, 2, bingkai.sementara(0),
                              label_beda)
                r.const_bilangan(2, 1)
                r.lompat(label_sama)
                r.tandai(label_beda)
                r.const_bilangan(2, 0)
                r.tandai(label_sama)
                _panggil_fg(bingkai, TOMBOL_CAMPURAN,
                            "setChecked",
                            (KOSONG, [BENAR_SALAH]), [1, 2])
                r.const_bilangan(2, nomor_p)
                _panggil_fg(bingkai, TAMPILAN, "setId",
                            (KOSONG, [BILANGAN]), [1, 2])
                _panggil_fg(bingkai, TAMPILAN,
                            "setOnClickListener",
                            (KOSONG, [PENDENGAR_KETUK]), [1, diri])
                _panggil_fg(bingkai, GRUP_TAMPILAN, "addView",
                            (KOSONG, [TAMPILAN]), [3, 1])
            _panggil_fg(bingkai, GRUP_TAMPILAN, "addView",
                        (KOSONG, [TAMPILAN]), [0, 3])
            _pasang_animasi(penyusun, bingkai, unsur, 3)
            continue
        if unsur["jenis"] == "centangfg":
            r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(
                CENTANG))
            r.panggil(0x70, bingkai.indeks_metode(
                CENTANG, "<init>", (KOSONG, [KONTEKS])),
                [1, diri])
            _teks_fg(penyusun, bingkai, 2, unsur["teks"])
            _panggil_fg(bingkai, TULISAN, "setText",
                        (KOSONG, [RANGKAIAN]), [1, 2])
            r.ambil_medan(
                2, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas,
                    "centangKini%d" % unsur["nomor_ketuk"],
                    BENAR_SALAH), "benarsalah")
            _panggil_fg(bingkai, TOMBOL_CAMPURAN, "setChecked",
                        (KOSONG, [BENAR_SALAH]), [1, 2])
            r.const_bilangan(2, unsur["nomor_ketuk"])
            _panggil_fg(bingkai, TAMPILAN, "setId",
                        (KOSONG, [BILANGAN]), [1, 2])
            _panggil_fg(bingkai, TAMPILAN, "setOnClickListener",
                        (KOSONG, [PENDENGAR_KETUK]), [1, diri])
            _panggil_fg(bingkai, GRUP_TAMPILAN, "addView",
                        (KOSONG, [TAMPILAN]), [0, 1])
            _pasang_animasi(penyusun, bingkai, unsur, 1)
            continue
        if unsur["jenis"] == "isianfg":
            # Isian dua arah G: label keterangan aksesibilitas
            # tepat sekali, petunjuk hint, isi dari global,
            # perubahan kembali ke global lewat TextWatcher.
            r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(
                ISIAN))
            r.panggil(0x70, bingkai.indeks_metode(
                ISIAN, "<init>", (KOSONG, [KONTEKS])), [1, diri])
            r.simpan_medan(
                1, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, unsur["medan"], ISIAN),
                "teks")
            _teks_fg(penyusun, bingkai, 2, unsur["teks"])
            _panggil_fg(bingkai, TAMPILAN,
                        "setContentDescription",
                        (KOSONG, [RANGKAIAN]), [1, 2])
            _teks_fg(penyusun, bingkai, 2, unsur["petunjuk"])
            _panggil_fg(bingkai, TULISAN, "setHint",
                        (KOSONG, [RANGKAIAN]), [1, 2])
            r.ambil_medan(2, diri, bingkai.indeks_medan(
                unsur["nilai_global"], "teks"), "teks")
            _panggil_fg(bingkai, TULISAN, "setText",
                        (KOSONG, [RANGKAIAN]), [1, 2])
            _panggil_fg(bingkai, TULISAN,
                        "addTextChangedListener",
                        (KOSONG, [PENDENGAR_TEKS]), [1, diri])
            _panggil_fg(bingkai, GRUP_TAMPILAN, "addView",
                        (KOSONG, [TAMPILAN]), [0, 1])
            _pasang_animasi(penyusun, bingkai, unsur, 1)
            continue
        if unsur["jenis"] in ("bagian", "garis", "info",
                              "keadaan", "banner", "kemajuan",
                              "memuat", "bilah", "kosong"):
            jenis_fg = unsur["jenis"]
            if jenis_fg in ("kemajuan", "memuat"):
                r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(
                    KEMAJUAN))
                r.panggil(0x70, bingkai.indeks_metode(
                    KEMAJUAN, "<init>", (KOSONG, [KONTEKS])),
                    [1, diri])
                _teks_fg(penyusun, bingkai, 2, unsur["teks"])
                _panggil_fg(bingkai, TAMPILAN,
                            "setContentDescription",
                            (KOSONG, [RANGKAIAN]), [1, 2])
                if jenis_fg == "kemajuan" and \
                        unsur["persen"] is not None:
                    _teks_fg(penyusun, bingkai, 2,
                             "%d persen" % unsur["persen"])
                    _panggil_fg(bingkai, TAMPILAN,
                                "setStateDescription",
                                (KOSONG, [RANGKAIAN]), [1, 2])
                    r.const_bilangan(2, 0)
                    _panggil_fg(bingkai, KEMAJUAN,
                                "setIndeterminate",
                                (KOSONG, [BENAR_SALAH]), [1, 2])
                    r.const_bilangan(2, 100)
                    _panggil_fg(bingkai, KEMAJUAN, "setMax",
                                (KOSONG, [BILANGAN]), [1, 2])
                    r.const_bilangan(2, unsur["persen"])
                    _panggil_fg(bingkai, KEMAJUAN, "setProgress",
                                (KOSONG, [BILANGAN]), [1, 2])
                else:
                    _teks_fg(penyusun, bingkai, 2,
                             "sedang berjalan")
                    _panggil_fg(bingkai, TAMPILAN,
                                "setStateDescription",
                                (KOSONG, [RANGKAIAN]), [1, 2])
                    # Animasi hormati pengaturan: skala nol
                    # berarti bar tidak beranimasi.
                    r.const_bilangan(2, 1)
                    if unsur.get("animasi_hormati"):
                        r.panggil(0x6E, bingkai.indeks_metode(
                            KONTEKS, "getContentResolver",
                            (PENGURAI_ISI, [])), [diri])
                        r.hasil_panggilan(
                            bingkai.sementara(0), objek=True)
                        _teks_fg(penyusun, bingkai,
                                 bingkai.sementara(1),
                                 "animator_duration_scale")
                        r.const_desimal(bingkai.sementara(2), 1.0)
                        r.panggil(0x71, bingkai.indeks_metode(
                            PENGATURAN_GLOBAL, "getFloat",
                            (DESIMAL,
                             [PENGURAI_ISI, TEKS_JAVA, DESIMAL])),
                            [bingkai.sementara(0),
                             bingkai.sementara(1),
                             bingkai.sementara(2)])
                        r.hasil_panggilan(bingkai.sementara(0))
                        r.const_desimal(bingkai.sementara(1), 0.0)
                        r.mentah(struct.pack(
                            "<BBBB", 0x2D, bingkai.sementara(2),
                            bingkai.sementara(0),
                            bingkai.sementara(1)))
                        label_hidup = r.label_baru()
                        label_akhir = r.label_baru()
                        r.lompat_jika_nol(
                            0x38, bingkai.sementara(2),
                            label_hidup)
                        r.const_bilangan(2, 0)
                        r.lompat(label_akhir)
                        r.tandai(label_hidup)
                        r.const_bilangan(2, 1)
                        r.tandai(label_akhir)
                    _panggil_fg(bingkai, KEMAJUAN,
                                "setIndeterminate",
                                (KOSONG, [BENAR_SALAH]), [1, 2])
                _panggil_fg(bingkai, GRUP_TAMPILAN, "addView",
                            (KOSONG, [TAMPILAN]), [0, 1])
                _pasang_animasi(penyusun, bingkai, unsur, 1)
                continue
            kelas_fg = TOMBOL if jenis_fg == "bilah" else \
                TAMPILAN if jenis_fg == "garis" else TULISAN
            r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(
                kelas_fg))
            r.panggil(0x70, bingkai.indeks_metode(
                kelas_fg, "<init>", (KOSONG, [KONTEKS])),
                [1, diri])
            if jenis_fg == "garis":
                _warna_fg(penyusun, bingkai, 2,
                          -4011586, -12303292)
                _panggil_fg(bingkai, TAMPILAN,
                            "setBackgroundColor",
                            (KOSONG, [BILANGAN]), [1, 2])
                r.const_bilangan(2, 2)
                _panggil_fg(bingkai, TAMPILAN,
                            "setImportantForAccessibility",
                            (KOSONG, [BILANGAN]), [1, 2])
                r.const_bilangan(2, 2)
                _panggil_fg(bingkai, TAMPILAN, "setMinimumHeight",
                            (KOSONG, [BILANGAN]), [1, 2])
            elif jenis_fg == "bagian":
                _teks_fg(penyusun, bingkai, 2, unsur["teks"])
                _panggil_fg(bingkai, TULISAN, "setText",
                            (KOSONG, [RANGKAIAN]), [1, 2])
                r.const_bilangan(2, 1)
                _panggil_fg(bingkai, TAMPILAN,
                            "setAccessibilityHeading",
                            (KOSONG, [BENAR_SALAH]), [1, 2])
                _warna_fg(penyusun, bingkai, 2,
                          -13730510, -7690348)
                _panggil_fg(bingkai, TULISAN, "setTextColor",
                            (KOSONG, [BILANGAN]), [1, 2])
            elif jenis_fg in ("info", "keadaan"):
                nilai_fg = unsur["nilai"] if jenis_fg == "info" \
                    else unsur["nilai_awal"]
                _teks_fg(penyusun, bingkai, 2,
                         "%s: %s" % (unsur["teks"], nilai_fg))
                _panggil_fg(bingkai, TULISAN, "setText",
                            (KOSONG, [RANGKAIAN]), [1, 2])
                _teks_fg(penyusun, bingkai, 2, unsur["teks"])
                _panggil_fg(bingkai, TAMPILAN,
                            "setContentDescription",
                            (KOSONG, [RANGKAIAN]), [1, 2])
                _teks_fg(penyusun, bingkai, 2, nilai_fg)
                _panggil_fg(bingkai, TAMPILAN,
                            "setStateDescription",
                            (KOSONG, [RANGKAIAN]), [1, 2])
                if jenis_fg == "keadaan" and unsur.get("ikon"):
                    _pasang_ikon_fg(penyusun, bingkai,
                                    unsur["ikon"])
            elif jenis_fg == "banner":
                _teks_fg(penyusun, bingkai, 2, "%s, %s. %s" % (
                    unsur["warna"].upper(), unsur["teks"],
                    unsur["pesan"]))
                _panggil_fg(bingkai, TULISAN, "setText",
                            (KOSONG, [RANGKAIAN]), [1, 2])
                warna_banner = {
                    "hijau": (-3281717, -15400961),
                    "kuning": (-136248, -10682368),
                    "merah": (-9514, -14145406)}[unsur["warna"]]
                _warna_fg(penyusun, bingkai, 2,
                          warna_banner[0], warna_banner[1])
                _panggil_fg(bingkai, TAMPILAN,
                            "setBackgroundColor",
                            (KOSONG, [BILANGAN]), [1, 2])
                if unsur["umumkan"]:
                    r.const_bilangan(2, 1)
                    _panggil_fg(
                        bingkai, TAMPILAN,
                        "setAccessibilityLiveRegion",
                        (KOSONG, [BILANGAN]), [1, 2])
                if unsur.get("ikon"):
                    _pasang_ikon_fg(penyusun, bingkai,
                                    unsur["ikon"])
            elif jenis_fg == "bilah":
                _teks_fg(penyusun, bingkai, 2, unsur["teks"])
                _panggil_fg(bingkai, TULISAN, "setText",
                            (KOSONG, [RANGKAIAN]), [1, 2])
                r.const_bilangan(2, unsur["nomor_ketuk"])
                _panggil_fg(bingkai, TAMPILAN, "setId",
                            (KOSONG, [BILANGAN]), [1, 2])
                _panggil_fg(bingkai, TAMPILAN,
                            "setOnClickListener",
                            (KOSONG, [PENDENGAR_KETUK]), [1, diri])
                if unsur.get("ikon"):
                    _pasang_ikon_fg(penyusun, bingkai,
                                    unsur["ikon"])
            elif jenis_fg == "kosong":
                _teks_fg(penyusun, bingkai, 2, unsur["teks"])
                _panggil_fg(bingkai, TULISAN, "setText",
                            (KOSONG, [RANGKAIAN]), [1, 2])
            _panggil_fg(bingkai, GRUP_TAMPILAN, "addView",
                        (KOSONG, [TAMPILAN]), [0, 1])
            _pasang_animasi(penyusun, bingkai, unsur, 1)
            if jenis_fg == "kosong" and unsur.get("label_tombol"):
                r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(
                    TOMBOL))
                r.panggil(0x70, bingkai.indeks_metode(
                    TOMBOL, "<init>", (KOSONG, [KONTEKS])),
                    [1, diri])
                _teks_fg(penyusun, bingkai, 2,
                         unsur["label_tombol"])
                _panggil_fg(bingkai, TULISAN, "setText",
                            (KOSONG, [RANGKAIAN]), [1, 2])
                r.const_bilangan(2, unsur["nomor_ketuk"])
                _panggil_fg(bingkai, TAMPILAN, "setId",
                            (KOSONG, [BILANGAN]), [1, 2])
                _panggil_fg(bingkai, TAMPILAN,
                            "setOnClickListener",
                            (KOSONG, [PENDENGAR_KETUK]), [1, diri])
                _panggil_fg(bingkai, GRUP_TAMPILAN, "addView",
                            (KOSONG, [TAMPILAN]), [0, 1])
            continue
        if unsur["jenis"] == "geser":
            _gambar_geser(penyusun, bingkai, unsur)
            continue
        if unsur["jenis"] == "daftarmenu":
            _gambar_daftar_menu(penyusun, bingkai, unsur)
            continue
        if unsur["jenis"] == "pilih":
            _gambar_pilih(penyusun, bingkai, unsur)
            continue
        if unsur["jenis"] == "gambar":
            r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(
                penyusun.kelas_ikon))
            r.const_bilangan(
                2, GAMBAR_SAH.index(unsur["gambar"]))
            r.panggil(0x70, bingkai.indeks_metode(
                penyusun.kelas_ikon, "<init>",
                (KOSONG, [KONTEKS, BILANGAN])), [1, diri, 2])
            if unsur["hiasan"]:
                # Hiasan dilewati pembaca layar dengan sengaja
                # (IMPORTANT_FOR_ACCESSIBILITY_NO = 2), supaya
                # makna di tulisan dekatnya tidak terbaca dobel.
                r.const_bilangan(2, 2)
                r.panggil(0x6E, bingkai.indeks_metode(
                    TAMPILAN, "setImportantForAccessibility",
                    (KOSONG, [BILANGAN])), [1, 2])
            else:
                r.const_teks(2, penyusun.penulis.indeks_string_dari(
                    unsur["keterangan"]))
                r.panggil(0x6E, bingkai.indeks_metode(
                    TAMPILAN, "setContentDescription",
                    (KOSONG, [RANGKAIAN])), [1, 2])
            r.panggil(0x6E, bingkai.indeks_metode(
                GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])),
                [0, 1])
            _pasang_animasi(penyusun, bingkai, unsur, 1)
            continue
        if unsur["jenis"] == "status":
            # Status izin: awalan tampil, bisa difokuskan,
            # disimpan statusTeks untuk alasan/penolakan.
            r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(
                TULISAN))
            r.panggil(0x70, bingkai.indeks_metode(
                TULISAN, "<init>", (KOSONG, [KONTEKS])), [1, diri])
            r.const_teks(2, penyusun.penulis.indeks_string_dari(
                unsur["teks"]))
            r.panggil(0x6E, bingkai.indeks_metode(
                TULISAN, "setText", (KOSONG, [RANGKAIAN])), [1, 2])
            r.const_bilangan(2, 1)
            r.panggil(0x6E, bingkai.indeks_metode(
                TAMPILAN, "setFocusable", (KOSONG, [BENAR_SALAH])),
                [1, 2])
            r.simpan_medan(
                1, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, "statusTeks", TULISAN),
                "teks")
            r.panggil(0x6E, bingkai.indeks_metode(
                GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])),
                [0, 1])
            _pasang_animasi(penyusun, bingkai, unsur, 1)
            continue
        kelas_unsur = {
            "tombol": TOMBOL, "baris": TOMBOL,
            "isian": ISIAN, "centang": CENTANG,
        }.get(unsur["jenis"], TULISAN)
        r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(kelas_unsur))
        r.panggil(0x70, bingkai.indeks_metode(
            kelas_unsur, "<init>", (KOSONG, [KONTEKS])), [1, diri])
        if unsur["jenis"] in ("isian", "centang"):
            r.simpan_medan(
                1, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, unsur["medan"], kelas_unsur),
                "teks")
            if unsur["jenis"] == "isian":
                # Label sebagai keterangan aksesibilitas satu
                # kali; isi isian dari keadaan program.
                r.const_teks(2, penyusun.penulis.indeks_string_dari(
                    unsur["teks"]))
                r.panggil(0x6E, bingkai.indeks_metode(
                    TAMPILAN, "setContentDescription",
                    (KOSONG, [RANGKAIAN])), [1, 2])
                r.ambil_medan(2, diri, bingkai.indeks_medan(
                    unsur["nama"], "teks"), "teks")
                r.panggil(0x6E, bingkai.indeks_metode(
                    TULISAN, "setText", (KOSONG, [RANGKAIAN])),
                    [1, 2])
            else:
                r.const_teks(2, penyusun.penulis.indeks_string_dari(
                    unsur["teks"]))
                r.panggil(0x6E, bingkai.indeks_metode(
                    TULISAN, "setText", (KOSONG, [RANGKAIAN])),
                    [1, 2])
                r.ambil_medan(2, diri, bingkai.indeks_medan(
                    unsur["nama"], "benarsalah"), "benarsalah")
                r.panggil(0x6E, bingkai.indeks_metode(
                    TOMBOL_CAMPURAN, "setChecked",
                    (KOSONG, [BENAR_SALAH])), [1, 2])
            r.panggil(0x6E, bingkai.indeks_metode(
                GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])),
                [0, 1])
            _pasang_animasi(penyusun, bingkai, unsur, 1)
            continue
        if unsur["nama"] is not None:
            r.simpan_medan(
                1, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, unsur["medan"], TULISAN),
                "teks")
            r.ambil_medan(2, diri,
                          bingkai.indeks_medan(unsur["nama"], "teks"),
                          "teks")
        else:
            r.const_teks(2, penyusun.penulis.indeks_string_dari(
                unsur["teks"]))
        r.panggil(0x6E, bingkai.indeks_metode(
            TULISAN, "setText", (KOSONG, [RANGKAIAN])), [1, 2])
        if unsur["keterangan"]:
            r.const_teks(2, penyusun.penulis.indeks_string_dari(
                unsur["keterangan"]))
            r.panggil(0x6E, bingkai.indeks_metode(
                TAMPILAN, "setContentDescription",
                (KOSONG, [RANGKAIAN])), [1, 2])
        if unsur.get("gaya"):
            if unsur["gaya"] == "utama":
                _warna_fg(penyusun, bingkai, 2,
                          -13730510, -7690348)
                _panggil_fg(bingkai, TAMPILAN,
                            "setBackgroundColor",
                            (KOSONG, [BILANGAN]), [1, 2])
                _warna_fg(penyusun, bingkai, 2, -1, -15790320)
                _panggil_fg(bingkai, TULISAN, "setTextColor",
                            (KOSONG, [BILANGAN]), [1, 2])
            else:
                _warna_fg(penyusun, bingkai, 2,
                          -13730510, -7690348)
                _panggil_fg(bingkai, TULISAN, "setTextColor",
                            (KOSONG, [BILANGAN]), [1, 2])
            r.const_bilangan(2, 168)
            _panggil_fg(bingkai, TAMPILAN, "setMinimumHeight",
                        (KOSONG, [BILANGAN]), [1, 2])
        if unsur["nama"] is not None and penyusun.ada_fg \
                and unsur["jenis"] != "tombol":
            # Tulisan variabel jalur G adalah status live
            # region sopan, diumumkan tepat sekali.
            r.const_bilangan(2, 1)
            _panggil_fg(bingkai, TAMPILAN,
                        "setAccessibilityLiveRegion",
                        (KOSONG, [BILANGAN]), [1, 2])
            r.const_bilangan(2, 1)
            _panggil_fg(bingkai, TAMPILAN, "setFocusable",
                        (KOSONG, [BENAR_SALAH]), [1, 2])
        if unsur.get("ikon"):
            _pasang_ikon_fg(penyusun, bingkai, unsur["ikon"])
        if unsur["ketuk"] or unsur.get("tutup") or \
                unsur.get("dialog") or \
                unsur.get("suara_global") or \
                unsur.get("suara_berhenti"):
            r.const_bilangan(2, unsur["nomor_ketuk"])
            r.panggil(0x6E, bingkai.indeks_metode(
                TAMPILAN, "setId", (KOSONG, [BILANGAN])), [1, 2])
            r.panggil(0x6E, bingkai.indeks_metode(
                TAMPILAN, "setOnClickListener",
                (KOSONG, [PENDENGAR_KETUK])), [1, diri])
        r.panggil(0x6E, bingkai.indeks_metode(
            GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])), [0, 1])
        _pasang_animasi(penyusun, bingkai, unsur, 1)

    if penyusun.ada_gerbang:
        # ijEmitPastikanStatusLy2: status yang ada dijadikan
        # live region sopan, layar tanpa status diberi status
        # izin supaya alasan dan penolakan selalu punya
        # tempat tampil. onCreate tidak meminta izin.
        ada_status = r.label_baru()
        r.ambil_medan(
            1, diri,
            penyusun.penulis.indeks_medan_dari(
                penyusun.nama_kelas, "statusTeks", TULISAN),
            "teks")
        r.lompat_jika_nol(0x39, 1, ada_status)
        r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(TULISAN))
        r.panggil(0x70, bingkai.indeks_metode(
            TULISAN, "<init>", (KOSONG, [KONTEKS])), [1, diri])
        r.const_teks(2, penyusun.penulis.indeks_string_dari(
            "Keadaan izin: belum diminta."))
        r.panggil(0x6E, bingkai.indeks_metode(
            TULISAN, "setText", (KOSONG, [RANGKAIAN])), [1, 2])
        r.const_bilangan(2, 1)
        r.panggil(0x6E, bingkai.indeks_metode(
            TAMPILAN, "setFocusable", (KOSONG, [BENAR_SALAH])),
            [1, 2])
        r.simpan_medan(
            1, diri,
            penyusun.penulis.indeks_medan_dari(
                penyusun.nama_kelas, "statusTeks", TULISAN),
            "teks")
        r.panggil(0x6E, bingkai.indeks_metode(
            GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])), [0, 1])
        r.tandai(ada_status)
        r.const_bilangan(2, 1)
        r.panggil(0x6E, bingkai.indeks_metode(
            TAMPILAN, "setAccessibilityLiveRegion",
            (KOSONG, [BILANGAN])), [1, 2])
    # Susunan tegak dibungkus ScrollView satu anak supaya
    # layar panjang bisa digulir sampai unsur terakhir;
    # Judul heading tepat sekali tanpa paneTitle:
    # View.setPaneTitle tidak ada di Android (crash
    # NoSuchMethodError saat dibuka, terbukti emulator
    # 23 Des), jadi emisi itu dihapus.
    r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(GULIR))
    r.panggil(0x70, bingkai.indeks_metode(
        GULIR, "<init>", (KOSONG, [KONTEKS])), [1, diri])
    r.panggil(0x6E, bingkai.indeks_metode(
        GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])), [1, 0])
    r.panggil(0x6E, bingkai.indeks_metode(
        AKTIVITAS, "setContentView", (KOSONG, [TAMPILAN])), [diri, 1])


def _gambar_daftar_menu(penyusun, bingkai, unsur):
    """Baris menu lahir dari isi daftar teks saat layar digambar.

    Paling banyak 200 baris; daftar kosong tampil sebagai tulisan
    "Daftar masih kosong", bukan layar diam. Nomor unsur baris
    3000 + nomor menu*1000 + urutan baris.
    Register sementara: 0 urutan, 1 ukuran/isi, 2 daftar,
    3 batas.
    """
    r = bingkai.perakit
    diri = bingkai.register_diri
    urutan = bingkai.sementara(0)
    bantu = bingkai.sementara(1)
    daftar = bingkai.sementara(2)
    batas = bingkai.sementara(3)
    r.ambil_medan(daftar, diri,
                  bingkai.indeks_medan(unsur["nama"], "daftarteks"),
                  "daftarteks")
    r.panggil(0x6E, bingkai.indeks_metode(
        DAFTAR_JAVA, "size", (BILANGAN, [])), [daftar])
    r.hasil_panggilan(batas)
    # Batas 200 baris.
    r.const_bilangan(bantu, 200)
    cukup = r.label_baru()
    r.lompat_jika(0x37, batas, bantu, cukup)
    r.pindah(batas, bantu)
    r.tandai(cukup)
    # Daftar kosong tidak diam.
    ada_isi = r.label_baru()
    r.lompat_jika_nol(0x39, batas, ada_isi)
    r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(TULISAN))
    r.panggil(0x70, bingkai.indeks_metode(
        TULISAN, "<init>", (KOSONG, [KONTEKS])), [1, diri])
    r.const_teks(2, penyusun.penulis.indeks_string_dari(
        "Daftar masih kosong"))
    r.panggil(0x6E, bingkai.indeks_metode(
        TULISAN, "setText", (KOSONG, [RANGKAIAN])), [1, 2])
    r.panggil(0x6E, bingkai.indeks_metode(
        GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])), [0, 1])
    r.tandai(ada_isi)
    r.const_bilangan(urutan, 0)
    awal = r.label_baru()
    akhir = r.label_baru()
    r.tandai(awal)
    r.lompat_jika(0x35, urutan, batas, akhir)
    r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(TOMBOL))
    r.panggil(0x70, bingkai.indeks_metode(
        TOMBOL, "<init>", (KOSONG, [KONTEKS])), [1, diri])
    r.panggil(0x6E, bingkai.indeks_metode(
        DAFTAR_JAVA, "get", (OBJEK, [BILANGAN])), [daftar, urutan])
    r.hasil_panggilan(bantu, objek=True)
    r.cek_jenis(bantu, penyusun.penulis.indeks_tipe_dari(TEKS_JAVA))
    r.panggil(0x6E, bingkai.indeks_metode(
        TULISAN, "setText", (KOSONG, [RANGKAIAN])), [1, bantu])
    r.const_bilangan(bantu, 3000 + unsur["nomor_menu"] * 1000)
    r.hitung(0x90, bantu, bantu, urutan)
    r.panggil(0x6E, bingkai.indeks_metode(
        TAMPILAN, "setId", (KOSONG, [BILANGAN])), [1, bantu])
    r.panggil(0x6E, bingkai.indeks_metode(
        TAMPILAN, "setOnClickListener",
        (KOSONG, [PENDENGAR_KETUK])), [1, diri])
    r.panggil(0x6E, bingkai.indeks_metode(
        GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])), [0, 1])
    _pasang_animasi(penyusun, bingkai, unsur, 1)
    r.const_bilangan(bantu, 1)
    r.hitung(0x90, urutan, urutan, bantu)
    r.lompat(awal)
    r.tandai(akhir)


def _gambar_pilih(penyusun, bingkai, unsur):
    """Label satu kali, lalu RadioGroup berisi pilihan."""
    r = bingkai.perakit
    diri = bingkai.register_diri
    # Label kelompok tampil dan terbaca satu kali.
    r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(TULISAN))
    r.panggil(0x70, bingkai.indeks_metode(
        TULISAN, "<init>", (KOSONG, [KONTEKS])), [1, diri])
    r.const_teks(2, penyusun.penulis.indeks_string_dari(
        unsur["teks"]))
    r.panggil(0x6E, bingkai.indeks_metode(
        TULISAN, "setText", (KOSONG, [RANGKAIAN])), [1, 2])
    r.panggil(0x6E, bingkai.indeks_metode(
        GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])), [0, 1])
    # Grup pilihan.
    r.buat_objek(3, penyusun.penulis.indeks_tipe_dari(GRUP_PILIHAN))
    r.panggil(0x70, bingkai.indeks_metode(
        GRUP_PILIHAN, "<init>", (KOSONG, [KONTEKS])), [3, diri])
    r.simpan_medan(
        3, diri,
        penyusun.penulis.indeks_medan_dari(
            penyusun.nama_kelas, unsur["medan"], GRUP_PILIHAN),
        "teks")
    for pilihan, nomor in zip(unsur["pilihan"],
                              unsur["nomor_pilihan"]):
        r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(
            TOMBOL_PILIHAN))
        r.panggil(0x70, bingkai.indeks_metode(
            TOMBOL_PILIHAN, "<init>", (KOSONG, [KONTEKS])),
            [1, diri])
        r.const_teks(2, penyusun.penulis.indeks_string_dari(pilihan))
        r.panggil(0x6E, bingkai.indeks_metode(
            TULISAN, "setText", (KOSONG, [RANGKAIAN])), [1, 2])
        r.const_bilangan(2, 2000 + nomor)
        r.panggil(0x6E, bingkai.indeks_metode(
            TAMPILAN, "setId", (KOSONG, [BILANGAN])), [1, 2])
        r.panggil(0x6E, bingkai.indeks_metode(
            GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])), [3, 1])
    # Pilihan tercentang mengikuti keadaan program.
    _centang_pilihan(penyusun, bingkai, unsur, 3)
    r.panggil(0x6E, bingkai.indeks_metode(
        GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])), [0, 3])
    _pasang_animasi(penyusun, bingkai, unsur, 3)


def _centang_pilihan(penyusun, bingkai, unsur, register_grup):
    """check(id) untuk pilihan yang sama dengan keadaan teks.

    Memakai register sementara bingkai (dasar_sementara..+2);
    pemanggil memastikan register itu bebas.
    """
    r = bingkai.perakit
    diri = bingkai.register_diri
    keadaan = bingkai.sementara(0)
    pembanding = bingkai.sementara(1)
    hasil = bingkai.sementara(2)
    r.ambil_medan(keadaan, diri,
                  bingkai.indeks_medan(unsur["nama"], "teks"),
                  "teks")
    for pilihan, nomor in zip(unsur["pilihan"],
                              unsur["nomor_pilihan"]):
        berikutnya = r.label_baru()
        r.const_teks(pembanding,
                     penyusun.penulis.indeks_string_dari(pilihan))
        r.panggil(0x6E, bingkai.indeks_metode(
            TEKS_JAVA, "equals", (BENAR_SALAH, [OBJEK])),
            [keadaan, pembanding])
        r.hasil_panggilan(hasil)
        r.lompat_jika_nol(0x38, hasil, berikutnya)
        r.const_bilangan(pembanding, 2000 + nomor)
        r.panggil(0x6E, bingkai.indeks_metode(
            GRUP_PILIHAN, "check", (KOSONG, [BILANGAN])),
            [register_grup, pembanding])
        r.tandai(berikutnya)


def _isi_gambar_layar(penyusun):
    bingkai = Bingkai(penyusun, 4, 1)
    r = bingkai.perakit
    diri = bingkai.register_diri
    tujuan = bingkai.register_masukan[0]
    for indeks, layar in enumerate(penyusun.program.layar):
        berikutnya = r.label_baru()
        r.const_bilangan(2, indeks)
        r.lompat_jika(0x33, tujuan, 2, berikutnya)
        r.simpan_medan(tujuan, diri,
                       _medan_bilangan(penyusun, "layarKini"),
                       "angka")
        r.const_teks(2, penyusun.penulis.indeks_string_dari(
            layar["judul"]))
        r.panggil(0x6E, bingkai.indeks_metode(
            AKTIVITAS, "setTitle", (KOSONG, [RANGKAIAN])), [diri, 2])
        _gambar_unsur(penyusun, bingkai, layar["unsur"],
                      layar["judul"])
        r.kembali()
        r.tandai(berikutnya)
    r.kembali()
    penyusun.metode["gambarLayar"].kode = dex.Kode(
        bingkai.jumlah_register, 2, 2, r.selesai())


def _ucapkan_pesan(penyusun, bingkai, pesan):
    r = bingkai.perakit
    register = bingkai.sementara(0)
    r.const_teks(register,
                 penyusun.penulis.indeks_string_dari(pesan))
    durasi = bingkai.sementara(1)
    r.const_bilangan(durasi, 0)
    r.panggil(0x71, bingkai.indeks_metode(
        TOAST, "makeText", (TOAST, [KONTEKS, RANGKAIAN, BILANGAN])),
        [bingkai.register_diri, register, durasi])
    roti = bingkai.sementara(2)
    r.hasil_panggilan(roti, objek=True)
    r.panggil(0x6E, bingkai.indeks_metode(
        TOAST, "show", (KOSONG, [])), [roti])


def _isi_buka_tutup(penyusun):
    # bukaLayar(tujuan): dorong layar kini ke tumpukan berkode
    # basis 32 (paling banyak 31 layar, 20 lapis), lalu gambar.
    bingkai = Bingkai(penyusun, 3, 1)
    r = bingkai.perakit
    diri = bingkai.register_diri
    tujuan = bingkai.register_masukan[0]
    r.ambil_medan(0, diri,
                  _medan_bilangan(penyusun, "kedalamanLayar"),
                  "angka")
    r.const_bilangan(1, 20)
    boleh = r.label_baru()
    r.lompat_jika(0x34, 0, 1, boleh)
    _ucapkan_pesan(penyusun, bingkai, "Tumpukan layar sudah penuh.")
    r.kembali()
    r.tandai(boleh)
    r.ambil_medan(0, diri,
                  _medan_bilangan(penyusun, "tumpukanLayar"),
                  "angka")
    r.const_bilangan(1, 32)
    r.hitung(0x92, 0, 0, 1)
    r.ambil_medan(1, diri, _medan_bilangan(penyusun, "layarKini"),
                  "angka")
    r.hitung(0x90, 0, 0, 1)
    r.simpan_medan(0, diri,
                   _medan_bilangan(penyusun, "tumpukanLayar"),
                   "angka")
    r.ambil_medan(0, diri,
                  _medan_bilangan(penyusun, "kedalamanLayar"),
                  "angka")
    r.const_bilangan(1, 1)
    r.hitung(0x90, 0, 0, 1)
    r.simpan_medan(0, diri,
                   _medan_bilangan(penyusun, "kedalamanLayar"),
                   "angka")
    r.panggil(0x6E, bingkai.indeks_metode(
        penyusun.nama_kelas, "gambarLayar", (KOSONG, [BILANGAN])),
        [diri, tujuan])
    r.kembali()
    penyusun.metode["bukaLayar"].kode = dex.Kode(
        bingkai.jumlah_register, 2, 3, r.selesai())

    # tutupLayar(): ambil layar teratas tumpukan, gambar lagi.
    bingkai = Bingkai(penyusun, 3, 0)
    r = bingkai.perakit
    diri = bingkai.register_diri
    r.ambil_medan(0, diri,
                  _medan_bilangan(penyusun, "kedalamanLayar"),
                  "angka")
    boleh = r.label_baru()
    r.lompat_jika_nol(0x39, 0, boleh)
    _ucapkan_pesan(penyusun, bingkai, "Sudah di layar pertama.")
    r.kembali()
    r.tandai(boleh)
    r.const_bilangan(1, 1)
    r.hitung(0x91, 0, 0, 1)
    r.simpan_medan(0, diri,
                   _medan_bilangan(penyusun, "kedalamanLayar"),
                   "angka")
    r.ambil_medan(0, diri,
                  _medan_bilangan(penyusun, "tumpukanLayar"),
                  "angka")
    r.const_bilangan(1, 32)
    r.hitung(0x94, 2, 0, 1)
    r.hitung(0x93, 0, 0, 1)
    r.simpan_medan(0, diri,
                   _medan_bilangan(penyusun, "tumpukanLayar"),
                   "angka")
    r.panggil(0x6E, bingkai.indeks_metode(
        penyusun.nama_kelas, "gambarLayar", (KOSONG, [BILANGAN])),
        [diri, 2])
    r.kembali()
    penyusun.metode["tutupLayar"].kode = dex.Kode(
        bingkai.jumlah_register, 1, 3, r.selesai())

    # Tombol kembali HP menutup layar program dulu.
    bingkai = Bingkai(penyusun, 1, 0)
    r = bingkai.perakit
    diri = bingkai.register_diri
    r.ambil_medan(0, diri,
                  _medan_bilangan(penyusun, "kedalamanLayar"),
                  "angka")
    keluar = r.label_baru()
    r.lompat_jika_nol(0x38, 0, keluar)
    r.panggil(0x6E, bingkai.indeks_metode(
        penyusun.nama_kelas, "tutupLayar", (KOSONG, [])), [diri])
    r.kembali()
    r.tandai(keluar)
    r.panggil(0x6F, bingkai.indeks_metode(
        AKTIVITAS, "onBackPressed", (KOSONG, [])), [diri])
    r.kembali()
    penyusun.metode["onBackPressed"].kode = dex.Kode(
        bingkai.jumlah_register, 1, 1, r.selesai())


def _jaga_layar_kini(penyusun, bingkai, indeks_layar,
                    register_kini):
    """Label lewati bila unsur bukan di layar yang sedang tampil;
    None bila tidak perlu menjaga (satu layar)."""
    if not penyusun.banyak_layar:
        return None
    r = bingkai.perakit
    lewati = r.label_baru()
    r.const_bilangan(bingkai.sementara(5), indeks_layar)
    r.lompat_jika(0x33, register_kini, bingkai.sementara(5), lewati)
    return lewati


def _isi_on_click(penyusun):
    # Lokal: 0 nomor unsur, 1 pembanding/label, 2 layar kini.
    bingkai = Bingkai(penyusun, 3, 1)
    r = bingkai.perakit
    diri = bingkai.register_diri
    tampilan = bingkai.register_masukan[0]
    r.panggil(0x6E, bingkai.indeks_metode(
        TAMPILAN, "getId", (BILANGAN, [])), [tampilan])
    r.hasil_panggilan(0)
    if penyusun.banyak_layar:
        r.ambil_medan(2, diri,
                      _medan_bilangan(penyusun, "layarKini"),
                      "angka")
    # Baca isian, centang, dan pilihan layar kini ke nilai
    # keadaan sebelum penangan berjalan.
    for medan, nama, jenis_unsur, indeks_layar, unsur in \
            penyusun.unsur_dinamis:
        lewati = _jaga_layar_kini(penyusun, bingkai, indeks_layar, 2)
        if jenis_unsur in ("isian", "isianfg"):
            r.ambil_medan(
                1, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, medan, ISIAN), "teks")
            r.panggil(0x6E, bingkai.indeks_metode(
                TULISAN, "getText", ("Ljava/lang/CharSequence;", [])),
                [1])
            r.hasil_panggilan(1, objek=True)
            r.panggil(0x71, bingkai.indeks_metode(
                TEKS_JAVA, "valueOf", (TEKS_JAVA, [OBJEK])), [1])
            r.hasil_panggilan(1, objek=True)
            r.simpan_medan(1, diri,
                           bingkai.indeks_medan(nama, "teks"),
                           "teks")
        elif jenis_unsur == "centang":
            r.ambil_medan(
                1, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, medan, CENTANG), "teks")
            r.panggil(0x6E, bingkai.indeks_metode(
                TOMBOL_CAMPURAN, "isChecked", (BENAR_SALAH, [])),
                [1])
            r.hasil_panggilan(1)
            r.simpan_medan(1, diri,
                           bingkai.indeks_medan(nama, "benarsalah"),
                           "benarsalah")
        elif jenis_unsur in ("pilihfg", "geser"):
            pass
        elif jenis_unsur == "pilih":
            r.ambil_medan(
                1, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, medan, GRUP_PILIHAN),
                "teks")
            r.panggil(0x6E, bingkai.indeks_metode(
                GRUP_PILIHAN, "getCheckedRadioButtonId",
                (BILANGAN, [])), [1])
            r.hasil_panggilan(1)
            for pilihan, nomor in zip(unsur["pilihan"],
                                      unsur["nomor_pilihan"]):
                berikutnya = r.label_baru()
                r.const_bilangan(bingkai.sementara(0), 2000 + nomor)
                r.lompat_jika(0x33, 1, bingkai.sementara(0),
                              berikutnya)
                r.const_teks(bingkai.sementara(0),
                             penyusun.penulis.indeks_string_dari(
                                 pilihan))
                r.simpan_medan(bingkai.sementara(0), diri,
                               bingkai.indeks_medan(nama, "teks"),
                               "teks")
                r.tandai(berikutnya)
        if lewati is not None:
            r.tandai(lewati)
    for unsur in penyusun.program.unsur:
        if unsur["jenis"] != "daftarmenu":
            continue
        # v0 id hidup melewati gabung antarblok; badan
        # blok memakai ulang register lain dan penangan
        # bisa menimpa v0 lewat register sementara, jadi
        # id dibaca ulang dari View sebelum dibandingkan
        # supaya tidak campur tipe int/teks di gabung.
        r.panggil(0x6E, bingkai.indeks_metode(
            TAMPILAN, "getId", (BILANGAN, [])), [tampilan])
        r.hasil_panggilan(0)
        dasar = 3000 + unsur["nomor_menu"] * 1000
        berikutnya = r.label_baru()
        r.const_bilangan(1, dasar)
        r.lompat_jika(0x34, 0, 1, berikutnya)
        r.const_bilangan(1, dasar + 200)
        r.lompat_jika(0x35, 0, 1, berikutnya)
        if unsur.get("izin_fitur"):
            # Gerbang daftar per fitur: masukan posisi butir
            # tambah satu disimpan izinMasukan, penangan dan
            # kelanjutannya ditahan sampai izin fitur diberi.
            r.const_bilangan(3, dasar - 1)
            r.hitung(0x91, 4, 0, 3)
            r.const_bilangan(3, unsur["fitur_id"])
            r.panggil(0x70, bingkai.indeks_metode(
                penyusun.nama_kelas, "mintaIzinJalan",
                (BENAR_SALAH, [BILANGAN, BILANGAN])),
                [diri, 3, 4])
            r.hasil_panggilan(1)
            lanjut_daftar = r.label_baru()
            r.lompat_jika_nol(0x38, 1, lanjut_daftar)
            r.kembali()
            r.tandai(lanjut_daftar)
        # Judul baris yang diketuk dikirim ke penangan.
        r.panggil(0x6E, bingkai.indeks_metode(
            TULISAN, "getText", ("Ljava/lang/CharSequence;", [])),
            [tampilan])
        r.hasil_panggilan(1, objek=True)
        r.panggil(0x71, bingkai.indeks_metode(
            TEKS_JAVA, "valueOf", (TEKS_JAVA, [OBJEK])), [1])
        r.hasil_panggilan(1, objek=True)
        masukan, hasil = penyusun.fungsi[unsur["ketuk"]]
        register = [diri] + ([1] if masukan else [])
        proto = (JENIS_KE_DESKRIPTOR[hasil],
                 [JENIS_KE_DESKRIPTOR[j] for j in masukan])
        r.panggil(0x6E, bingkai.indeks_metode(
            penyusun.nama_kelas, unsur["ketuk"], proto), register)
        if hasil != "kosong":
            r.hasil_panggilan(1, objek=_objek(hasil))
        r.panggil(0x6E, bingkai.indeks_metode(
            penyusun.nama_kelas, "segarkanTampilan",
            (KOSONG, [])), [diri])
        r.kembali()
        r.tandai(berikutnya)
    # Dispatch kata layar F/G: butir kini nomor urut mulai
    # 1 lalu buka layar tujuan, aksi kini nomor butirnya,
    # centang kini keadaan centang, pilihan kini 1.
    for unsur in penyusun.program.unsur:
        if unsur["jenis"] in ("daftarbutir", "centangfg",
                              "pilihfg"):
            r.panggil(0x6E, bingkai.indeks_metode(
                TAMPILAN, "getId", (BILANGAN, [])), [tampilan])
            r.hasil_panggilan(0)
        if unsur["jenis"] == "daftarbutir":
            for urutan, (butir, nomor_butir, nomor_aksi) in \
                    enumerate(zip(unsur["butir"],
                                  unsur["nomor_butir"],
                                  unsur["nomor_aksi"])):
                berikutnya = r.label_baru()
                r.const_bilangan(1, nomor_butir)
                r.lompat_jika(0x33, 0, 1, berikutnya)
                if unsur.get("izin_fitur"):
                    r.const_bilangan(3, unsur["fitur_id"])
                    r.const_bilangan(4, urutan + 1)
                    r.panggil(0x70, bingkai.indeks_metode(
                        penyusun.nama_kelas, "mintaIzinJalan",
                        (BENAR_SALAH, [BILANGAN, BILANGAN])),
                        [diri, 3, 4])
                    r.hasil_panggilan(1)
                    lanjut_butir = r.label_baru()
                    r.lompat_jika_nol(0x38, 1, lanjut_butir)
                    r.kembali()
                    r.tandai(lanjut_butir)
                r.const_bilangan(1, urutan + 1)
                _panggil_penangan_fg(
                    penyusun, bingkai, unsur["ketuk"], 1,
                    butir["teks"])
                if butir["buka"]:
                    r.const_bilangan(
                        1, penyusun.indeks_nama_layar[
                            butir["buka"]])
                    r.panggil(0x6E, bingkai.indeks_metode(
                        penyusun.nama_kelas, "bukaLayar",
                        (KOSONG, [BILANGAN])), [diri, 1])
                else:
                    _segarkan_fg(penyusun, bingkai)
                r.kembali()
                r.tandai(berikutnya)
                # Aksi khusus bukan ketukan tampilan lagi:
                # jalurnya aksiAkses lewat delegate G1.
        elif unsur["jenis"] == "centangfg":
            berikutnya = r.label_baru()
            r.const_bilangan(1, unsur["nomor_ketuk"])
            r.lompat_jika(0x33, 0, 1, berikutnya)
            r.panggil(0x6E, bingkai.indeks_metode(
                TOMBOL_CAMPURAN, "isChecked",
                (BENAR_SALAH, [])), [tampilan])
            r.hasil_panggilan(1)
            r.simpan_medan(
                1, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas,
                    "centangKini%d" % unsur["nomor_ketuk"],
                    BENAR_SALAH), "benarsalah")
            _panggil_penangan_fg(
                penyusun, bingkai, unsur.get("berubah"), 1,
                unsur["teks"])
            _segarkan_fg(penyusun, bingkai)
            r.kembali()
            r.tandai(berikutnya)
        elif unsur["jenis"] == "pilihfg":
            for urutan, (pilihan, nomor_p) in enumerate(zip(
                    unsur["pilihan_fg"],
                    unsur["nomor_pilihan_fg"])):
                berikutnya = r.label_baru()
                r.const_bilangan(1, nomor_p)
                r.lompat_jika(0x33, 0, 1, berikutnya)
                r.const_bilangan(1, urutan)
                r.simpan_medan(
                    1, diri,
                    penyusun.penulis.indeks_medan_dari(
                        penyusun.nama_kelas,
                        "pilihanKini" + unsur["medan"], BILANGAN),
                    "angka")
                r.ambil_medan(
                    1, diri,
                    penyusun.penulis.indeks_medan_dari(
                        penyusun.nama_kelas, unsur["medan"],
                        GRUP_PILIHAN), "teks")
                r.const_bilangan(3, nomor_p)
                r.panggil(0x6E, bingkai.indeks_metode(
                    GRUP_PILIHAN, "check",
                    (KOSONG, [BILANGAN])), [1, 3])
                r.const_bilangan(1, 1)
                _panggil_penangan_fg(
                    penyusun, bingkai, pilihan["berubah"], 1,
                    pilihan["teks"])
                _segarkan_fg(penyusun, bingkai)
                r.kembali()
                r.tandai(berikutnya)
    for unsur in penyusun.program.unsur:
        if (not unsur["ketuk"] and not unsur.get("tutup")
                and not unsur.get("dialog")
                and not unsur.get("suara_global")
                and not unsur.get("suara_berhenti")) or \
                unsur["jenis"] in ("daftarmenu", "daftarbutir",
                                   "centangfg", "pilihfg"):
            continue
        berikutnya = r.label_baru()
        r.panggil(0x6E, bingkai.indeks_metode(
            TAMPILAN, "getId", (BILANGAN, [])), [tampilan])
        r.hasil_panggilan(0)
        r.const_bilangan(1, unsur["nomor_ketuk"])
        r.lompat_jika(0x33, 0, 1, berikutnya)
        if unsur.get("tutup"):
            # Tombol tutup tanpa gerbang izin. Banyak layar
            # satu Activity cermin: kembali ke layar
            # sebelumnya; satu layar: finish.
            if penyusun.banyak_layar:
                r.panggil(0x6E, bingkai.indeks_metode(
                    penyusun.nama_kelas, "tutupLayar",
                    (KOSONG, [])), [diri])
            else:
                r.panggil(0x6E, bingkai.indeks_metode(
                    AKTIVITAS, "finish", (KOSONG, [])), [diri])
            r.kembali()
            r.tandai(berikutnya)
            continue
        if unsur.get("izin_fitur"):
            # Gerbang ketuk per fitur sebelum penangan:
            # mintaIzinJalan(fitur, masukan) hanya memeriksa
            # dan meminta izin fitur itu; tombol tanpa izin
            # fitur dan tombol tutup tidak digerbang.
            r.const_bilangan(3, unsur["fitur_id"])
            r.const_bilangan(4, 0)
            r.panggil(0x70, bingkai.indeks_metode(
                penyusun.nama_kelas, "mintaIzinJalan",
                (BENAR_SALAH, [BILANGAN, BILANGAN])),
                [diri, 3, 4])
            r.hasil_panggilan(1)
            lanjut = r.label_baru()
            r.lompat_jika_nol(0x38, 1, lanjut)
            r.kembali()
            r.tandai(lanjut)
        if unsur.get("dialog"):
            # Dialog konfirmasi G: judul, pesan, ya, tidak
            # tepat sekali; pilihan diteruskan onClick
            # dialog menurut dialogKini.
            r.const_bilangan(1, unsur["nomor_ketuk"])
            r.simpan_medan(
                1, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, "dialogKini", BILANGAN),
                "angka")
            r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(
                DIALOG_PEMBANGUN))
            r.panggil(0x70, bingkai.indeks_metode(
                DIALOG_PEMBANGUN, "<init>", (KOSONG, [KONTEKS])),
                [1, diri])
            for nama_m, kunci_d in (
                    ("setTitle", "judul"),
                    ("setMessage", "pesan")):
                _teks_fg(penyusun, bingkai, 3,
                         unsur["dialog"][kunci_d])
                r.panggil(0x6E, bingkai.indeks_metode(
                    DIALOG_PEMBANGUN, nama_m,
                    (DIALOG_PEMBANGUN, [RANGKAIAN])), [1, 3])
                r.hasil_panggilan(1, objek=True)
            for nama_m, kunci_d in (
                    ("setPositiveButton", "ya"),
                    ("setNegativeButton", "tidak")):
                _teks_fg(penyusun, bingkai, 3,
                         unsur["dialog"][kunci_d])
                if penyusun.pakai_delegate_dialog:
                    r.buat_objek(
                        2, penyusun.penulis.indeks_tipe_dari(
                            penyusun.kelas_penanggap_dialog))
                    r.panggil(0x70, bingkai.indeks_metode(
                        penyusun.kelas_penanggap_dialog,
                        "<init>",
                        (KOSONG, [penyusun.nama_kelas])),
                        [2, diri])
                    reg_pendengar = 2
                else:
                    reg_pendengar = diri
                r.panggil(0x6E, bingkai.indeks_metode(
                    DIALOG_PEMBANGUN, nama_m,
                    (DIALOG_PEMBANGUN,
                     [RANGKAIAN, PENDENGAR_DIALOG])),
                    [1, 3, reg_pendengar])
                r.hasil_panggilan(1, objek=True)
            r.panggil(0x6E, bingkai.indeks_metode(
                DIALOG_PEMBANGUN, "show",
                ("Landroid/app/AlertDialog;", [])), [1])
            r.hasil_panggilan(1, objek=True)
            r.kembali()
            r.tandai(berikutnya)
            continue
        if not unsur["ketuk"]:
            # Tombol suara murni tanpa penangan: langsung
            # cabang suara di bawah.
            masukan, hasil = [], "kosong"
        else:
            masukan, hasil = penyusun.fungsi[unsur["ketuk"]]
        register = [diri]
        if unsur["ketuk"] and masukan:
            if masukan[0] == "angka":
                if penyusun.ada_fg:
                    _naikkan_ketukan_fg(penyusun, bingkai, 1)
                else:
                    # Penangan format baru menerima kini
                    # angka; bootstrap susun.py belum
                    # menghitung ketukan per layar, jadi
                    # kini selalu nol di sini.
                    r.const_bilangan(1, 0)
            else:
                r.const_teks(
                    1, penyusun.penulis.indeks_string_dari(
                        unsur["teks"]))
            register.append(1)
        if unsur["ketuk"]:
            proto = (JENIS_KE_DESKRIPTOR[hasil],
                     [JENIS_KE_DESKRIPTOR[j] for j in masukan])
            r.panggil(0x6E, bingkai.indeks_metode(
                penyusun.nama_kelas, unsur["ketuk"], proto),
                register)
            if hasil != "kosong":
                r.hasil_panggilan(1, objek=_objek(hasil))
        if penyusun.unsur_dinamis or penyusun.ada_daftar_menu \
                or penyusun.ada_fg:
            r.panggil(0x6E, bingkai.indeks_metode(
                penyusun.nama_kelas, "segarkanTampilan",
                (KOSONG, [])), [diri])
        if unsur.get("suara_berhenti"):
            r.ambil_medan(
                1, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, "mesinSuara",
                    SUARA_SISTEM), "teks")
            lewati_suara = r.label_baru()
            r.lompat_jika_nol(0x38, 1, lewati_suara)
            r.panggil(0x6E, bingkai.indeks_metode(
                SUARA_SISTEM, "stop", (BILANGAN, [])), [1])
            r.hasil_panggilan(1)
            r.tandai(lewati_suara)
        elif unsur.get("suara_global"):
            # Suara sistem G: teks global dibacakan id-ID
            # berkecepatan global; mesin dibuat sekali,
            # teks tertunda sampai onInit berhasil.
            r.ambil_medan(1, diri, bingkai.indeks_medan(
                unsur["suara_global"], "teks"), "teks")
            r.simpan_medan(
                1, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, "teksSuaraTunda",
                    TEKS_JAVA), "teks")
            if unsur.get("suara_kecepatan"):
                r.ambil_medan(1, diri, bingkai.indeks_medan(
                    unsur["suara_kecepatan"], "angka"), "angka")
            else:
                r.const_bilangan(1, 100)
            r.simpan_medan(
                1, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, "kecepatanSuaraTunda",
                    BILANGAN), "angka")
            r.ambil_medan(
                1, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, "mesinSuara",
                    SUARA_SISTEM), "teks")
            sudah_ada = r.label_baru()
            r.lompat_jika_nol(0x39, 1, sudah_ada)
            r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(
                SUARA_SISTEM))
            r.panggil(0x70, bingkai.indeks_metode(
                SUARA_SISTEM, "<init>",
                (KOSONG, [KONTEKS, PENDENGAR_SUARA])),
                [1, diri, diri])
            r.simpan_medan(
                1, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, "mesinSuara",
                    SUARA_SISTEM), "teks")
            r.lompat(berikutnya_suara := r.label_baru())
            r.tandai(sudah_ada)
            r.ambil_medan(
                1, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, "teksSuaraTunda",
                    TEKS_JAVA), "teks")
            r.ambil_medan(
                3, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, "kecepatanSuaraTunda",
                    BILANGAN), "angka")
            r.panggil(0x6E, bingkai.indeks_metode(
                penyusun.nama_kelas, "bicaraFg",
                (KOSONG, [TEKS_JAVA, BILANGAN])), [diri, 1, 3])
            r.tandai(berikutnya_suara)
        r.kembali()
        r.tandai(berikutnya)
    r.kembali()
    (penyusun.metode_on_click or penyusun.metode["onClick"]).kode = dex.Kode(
        bingkai.jumlah_register, 2, 2, r.selesai())


# ----------------------------------------------------------------
# Gerbang izin per fitur diminta saat jalan (ij* gabungan4)
# ----------------------------------------------------------------
# Register persis kodeIzinTerpenuhi/kodeMintaIzinJalan/
# kodeHasilIzinJalan gerbang-per-fitur. Medan izinTahap:
# 0 belum, 1 alasan fitur sudah ditampilkan menunggu ketuk
# lanjut, 2 kotak sistem sedang menunggu jawaban;
# izinPenangan dan izinMasukan menyimpan identitas fitur
# dan masukan penangan tertunda. izinTerpenuhi(fitur) dan
# mintaIzinJalan(fitur, masukan) hanya memeriksa/meminta
# izin fitur itu, bukan semua izin kepala: ketuk pertama
# menampilkan dan mengumumkan alasan+ketika fitur itu saja
# yang belum terpenuhi di status, ketuk tombol yang sama
# sekali lagi baru requestPermissions izin fitur itu saja
# berkode 7101 tepat satu situs. Sesudah diberi penangan
# asal dilanjutkan otomatis tepat sekali dengan masukan
# asalnya; penolakan hanya izin fitur itu diumumkan tepat
# sekali tanpa minta ulang. Izin kepala tanpa pemakai
# fitur diperingatkan dan tidak diminta saat jalan.
# Bluetooth CONNECT+SCAN hanya Android 12 API 31 ke atas;
# di bawahnya izin lama maxSdkVersion 30 manifes dianggap
# terpenuhi pasang dan nama lama tidak ada di DEX.
# Internet dan layanan latar depan tidak masuk sini.

def _ij_indeks(penyusun, kelas, nama, proto):
    return penyusun.penulis.indeks_metode_dari(kelas, nama, proto)


def _ij_cek_satu(penyusun, r, reg_diri, izin_android,
                 opcode_nol, label):
    # checkSelfPermission, hasil v0, lompat label bila
    # opcode_nol if-eqz hasil nol diberi atau if-nez belum.
    r.const_teks(1, penyusun.penulis.indeks_string_dari(
        izin_android))
    r.panggil(0x6E, _ij_indeks(
        penyusun, KONTEKS, "checkSelfPermission",
        (BILANGAN, [TEKS_JAVA])), [reg_diri, 1])
    r.hasil_panggilan(0)
    r.lompat_jika_nol(opcode_nol, 0, label)


def _ij_sdk_kurang(penyusun, r, batas, label):
    # Lompat label bila SDK_INT < batas; v2 sdk, v0 batas.
    r.ambil_medan_statis_bilangan(
        2, penyusun.penulis.indeks_medan_dari(
            VERSI_ANDROID, "SDK_INT", BILANGAN))
    r.const_bilangan(0, batas)
    r.lompat_jika(0x34, 2, 0, label)


def _ij_cek_kata(penyusun, r, izin, reg_diri,
                 label_terpenuhi, label_belum):
    # ijCekKata: lompat tepat satu label terpenuhi/belum.
    # Lokasi cukup tepat atau kasar, berkas cukup salah satu
    # media atau penyimpanan lama di bawah API 33, kata
    # bergerbang sdk terpenuhi di bawah batasnya, bluetooth
    # API 31 ke atas CONNECT dan SCAN dua-duanya.
    kata = izin["kata"]
    if kata == "notifikasi":
        _ij_sdk_kurang(penyusun, r, 33, label_terpenuhi)
    if kata == "sensor gerak":
        _ij_sdk_kurang(penyusun, r, 29, label_terpenuhi)
    if kata == "lokasi":
        _ij_cek_satu(penyusun, r, reg_diri,
                     "android.permission.ACCESS_FINE_LOCATION",
                     0x38, label_terpenuhi)
        _ij_cek_satu(penyusun, r, reg_diri,
                     "android.permission.ACCESS_COARSE_LOCATION",
                     0x38, label_terpenuhi)
        r.lompat(label_belum)
        return
    if kata == "berkas":
        label_lama = r.label_baru()
        _ij_sdk_kurang(penyusun, r, 33, label_lama)
        for nama_media in ("READ_MEDIA_IMAGES",
                           "READ_MEDIA_VIDEO",
                           "READ_MEDIA_AUDIO"):
            _ij_cek_satu(
                penyusun, r, reg_diri,
                "android.permission." + nama_media,
                0x38, label_terpenuhi)
        r.lompat(label_belum)
        r.tandai(label_lama)
        _ij_cek_satu(penyusun, r, reg_diri,
                     "android.permission.READ_EXTERNAL_STORAGE",
                     0x39, label_belum)
        r.lompat(label_terpenuhi)
        return
    if kata == "bluetooth":
        _ij_sdk_kurang(penyusun, r, 31, label_terpenuhi)
        _ij_cek_satu(penyusun, r, reg_diri,
                     "android.permission.BLUETOOTH_CONNECT",
                     0x39, label_belum)
        _ij_cek_satu(penyusun, r, reg_diri,
                     "android.permission.BLUETOOTH_SCAN",
                     0x39, label_belum)
        r.lompat(label_terpenuhi)
        return
    _ij_cek_satu(penyusun, r, reg_diri,
                 IZIN_JALAN_ANDROID[kata][0], 0x39, label_belum)
    r.lompat(label_terpenuhi)


def _ij_isi_satu(penyusun, r, izin_android):
    # Larik permintaan v3, penghitung v7, teks v1:
    # aput-object v1, v3, v7 lalu v7 tambah satu.
    r.const_teks(1, penyusun.penulis.indeks_string_dari(
        izin_android))
    r.mentah(struct.pack("<BBBB", 0x4D, 1, 3, 7))
    r.const_bilangan(0, 1)
    r.hitung(0x90, 7, 7, 0)


def _ij_isi_kata(penyusun, r, izin):
    # ijIsiKata: isi larik permintaan kata yang belum
    # terpenuhi; bluetooth dua slot hanya API 31 ke atas.
    kata = izin["kata"]
    if kata == "lokasi":
        _ij_isi_satu(penyusun, r,
                     "android.permission.ACCESS_FINE_LOCATION")
        _ij_isi_satu(penyusun, r,
                     "android.permission.ACCESS_COARSE_LOCATION")
        return
    if kata == "berkas":
        label_lama = r.label_baru()
        label_selesai = r.label_baru()
        _ij_sdk_kurang(penyusun, r, 33, label_lama)
        for nama_media in ("READ_MEDIA_IMAGES",
                           "READ_MEDIA_VIDEO",
                           "READ_MEDIA_AUDIO"):
            _ij_isi_satu(penyusun, r,
                         "android.permission." + nama_media)
        r.lompat(label_selesai)
        r.tandai(label_lama)
        _ij_isi_satu(penyusun, r,
                     "android.permission.READ_EXTERNAL_STORAGE")
        r.tandai(label_selesai)
        return
    if kata == "bluetooth":
        label_selesai = r.label_baru()
        _ij_sdk_kurang(penyusun, r, 31, label_selesai)
        _ij_isi_satu(penyusun, r,
                     "android.permission.BLUETOOTH_CONNECT")
        _ij_isi_satu(penyusun, r,
                     "android.permission.BLUETOOTH_SCAN")
        r.tandai(label_selesai)
        return
    _ij_isi_satu(penyusun, r, IZIN_JALAN_ANDROID[kata][0])


def _ij_jumlah_slot(penyusun):
    # Slot larik permintaan terbesar di antara fitur:
    # lokasi dua, berkas tiga media, bluetooth dua CONNECT
    # dan SCAN, kata lain satu. Hanya izin fitur itu yang
    # diisi, jadi larik tidak perlu semua izin kepala.
    terbesar = 0
    for fitur in penyusun.fitur:
        jumlah = 0
        for izin in fitur["izin"]:
            if izin["kata"] == "lokasi":
                jumlah += 2
            elif izin["kata"] == "berkas":
                jumlah += 3
            elif izin["kata"] == "bluetooth":
                jumlah += 2
            else:
                jumlah += 1
        terbesar = max(terbesar, jumlah)
    return terbesar


def _ij_tambah_teks(penyusun, r, reg_pembangun, isi_teks):
    r.const_teks(1, penyusun.penulis.indeks_string_dari(isi_teks))
    r.panggil(0x6E, _ij_indeks(
        penyusun, PEMBANGUN_TEKS, "append",
        (PEMBANGUN_TEKS, [TEKS_JAVA])), [reg_pembangun, 1])
    r.hasil_panggilan(reg_pembangun, objek=True)


def _ij_tampil(penyusun, r, reg_diri, reg_teks):
    # ijTampil: tampilkan di status dan umumkan tepat sekali;
    # live region dimatikan sesaat supaya setText tidak ikut
    # mengumumkan dobel, announceForAccessibility satu kali,
    # lalu live region sopan dipulihkan. Status kosong
    # dilewati begitu saja.
    label_selesai = r.label_baru()
    r.ambil_medan(
        0, reg_diri,
        penyusun.penulis.indeks_medan_dari(
            penyusun.nama_kelas, "statusTeks", TULISAN), "teks")
    r.lompat_jika_nol(0x38, 0, label_selesai)
    r.const_bilangan(1, 0)
    r.panggil(0x6E, _ij_indeks(
        penyusun, TAMPILAN, "setAccessibilityLiveRegion",
        (KOSONG, [BILANGAN])), [0, 1])
    r.panggil(0x6E, _ij_indeks(
        penyusun, TULISAN, "setText", (KOSONG, [RANGKAIAN])),
        [0, reg_teks])
    r.panggil(0x6E, _ij_indeks(
        penyusun, TAMPILAN, "announceForAccessibility",
        (KOSONG, [RANGKAIAN])), [0, reg_teks])
    r.const_bilangan(1, 1)
    r.panggil(0x6E, _ij_indeks(
        penyusun, TAMPILAN, "setAccessibilityLiveRegion",
        (KOSONG, [BILANGAN])), [0, 1])
    r.tandai(label_selesai)


def _ij_medan(penyusun, nama):
    return penyusun.penulis.indeks_medan_dari(
        penyusun.nama_kelas, nama, BILANGAN)


def _ij_dispatch(penyusun, r, reg_fitur, label_akhir):
    # Lompat ke blok fitur yang identitasnya sama dengan
    # reg_fitur (v0 gores banding); fitur tak dikenal lompat
    # label_akhir. Mengembalikan [(fitur, label_blok)].
    blok = []
    for fitur in penyusun.fitur:
        label = r.label_baru()
        blok.append((fitur, label))
        r.const_bilangan(0, fitur["id"])
        r.lompat_jika(0x32, reg_fitur, 0, label)
    r.lompat(label_akhir)
    return blok


def _ij_lanjut_fitur(penyusun, r, fitur):
    # Kelanjutan otomatis penangan asal tepat sekali sesudah
    # izin fitur diberi: masukan asal di v2, diri v8. Tombol
    # angka menerima masukan itu, tombol teks labelnya,
    # daftar menu teks judul butir asal dari daftarnya dan
    # angka posisi butir tambah satu.
    unsur = fitur["unsur"]
    masukan, hasil = penyusun.fungsi[fitur["penangan"]]
    register = [8]
    if masukan:
        if masukan[0] == "angka":
            register.append(2)
        elif unsur["jenis"] == "daftarmenu":
            r.ambil_medan(
                0, 8,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, unsur["nama"],
                    DAFTAR_JAVA), "teks")
            r.const_bilangan(1, 1)
            r.hitung(0x91, 1, 2, 1)
            r.panggil(0x6E, _ij_indeks(
                penyusun, DAFTAR_JAVA, "get",
                (OBJEK, [BILANGAN])), [0, 1])
            r.hasil_panggilan(1, objek=True)
            r.cek_jenis(1, penyusun.penulis.indeks_tipe_dari(
                TEKS_JAVA))
            register.append(1)
        else:
            r.const_teks(
                1, penyusun.penulis.indeks_string_dari(
                    unsur["teks"]))
            register.append(1)
    proto = (JENIS_KE_DESKRIPTOR[hasil],
             [JENIS_KE_DESKRIPTOR[j] for j in masukan])
    r.panggil(0x6E, _ij_indeks(
        penyusun, penyusun.nama_kelas, fitur["penangan"],
        proto), register)
    if hasil != "kosong":
        r.hasil_panggilan(1, objek=_objek(hasil))
    if penyusun.unsur_dinamis or penyusun.ada_daftar_menu:
        r.panggil(0x6E, _ij_indeks(
            penyusun, penyusun.nama_kelas, "segarkanTampilan",
            (KOSONG, [])), [8])


def _isi_izin_jalan(penyusun):
    # izinTerpenuhi(fitur): v0 hasil v1 teks izin v2 sdk
    # v3 diri v4 fitur. Hanya izin fitur itu dicek; fitur
    # tak dikenal tanpa izin dianggap terpenuhi. Di bawah
    # Android 6 izin pasang berlaku, dianggap terpenuhi.
    r = Perakit()
    label_gagal = r.label_baru()
    label_diberi = r.label_baru()
    _ij_sdk_kurang(penyusun, r, 23, label_diberi)
    for fitur, label_blok in _ij_dispatch(
            penyusun, r, 4, label_diberi):
        r.tandai(label_blok)
        for izin in fitur["izin"]:
            label_berikut = r.label_baru()
            _ij_cek_kata(penyusun, r, izin, 3,
                         label_berikut, label_gagal)
            r.tandai(label_berikut)
        r.lompat(label_diberi)
    r.tandai(label_diberi)
    r.const_bilangan(0, 1)
    r.kembali(0)
    r.tandai(label_gagal)
    r.const_bilangan(0, 0)
    r.kembali(0)
    penyusun.metode["izinTerpenuhi"].kode = dex.Kode(
        5, 2, 2, r.selesai())

    # mintaIzinJalan(fitur, masukan): hasil 1 penangan
    # ditahan, 0 boleh jalan. v0 v1 v2 cek, v3 larik,
    # v4 pembangun, v5 penangan tertunda/teks, v6 tahap,
    # v7 banding/penghitung, v8 diri, v9 fitur, v10
    # masukan. Tahap 2 menunggu kotak sistem: tidak diulang
    # dan tertunda tidak ditimpa. Izin fitur terpenuhi:
    # tertunda dikosongkan, penangan jalan. Tahap 1 hanya
    # lanjut meminta bila fitur yang sama diketuk lagi;
    # fitur lain mulai dari alasan fitur itu sendiri.
    r = Perakit()
    label_alasan = r.label_baru()
    label_minta = r.label_baru()
    label_diberi = r.label_baru()
    label_satu = r.label_baru()
    label_nol = r.label_baru()
    r.ambil_medan(6, 8, _ij_medan(penyusun, "izinTahap"),
                  "angka")
    r.const_bilangan(7, 2)
    r.lompat_jika(0x32, 6, 7, label_satu)
    r.panggil(0x70, _ij_indeks(
        penyusun, penyusun.nama_kelas, "izinTerpenuhi",
        (BENAR_SALAH, [BILANGAN])), [8, 9])
    r.hasil_panggilan(0)
    r.lompat_jika_nol(0x39, 0, label_diberi)
    r.const_bilangan(7, 1)
    r.lompat_jika(0x33, 6, 7, label_alasan)
    r.ambil_medan(5, 8, _ij_medan(penyusun, "izinPenangan"),
                  "angka")
    r.lompat_jika(0x32, 5, 9, label_minta)
    r.lompat(label_alasan)
    # Blok alasan: alasan hanya izin fitur itu yang belum
    # terpenuhi, tampil dan umum sekali, lalu identitas
    # fitur, masukan, dan tahap 1 disimpan menunggu ketuk
    # lanjut tombol yang sama.
    r.tandai(label_alasan)
    r.buat_objek(4, penyusun.penulis.indeks_tipe_dari(
        PEMBANGUN_TEKS))
    r.panggil(0x70, _ij_indeks(
        penyusun, PEMBANGUN_TEKS, "<init>", (KOSONG, [])), [4])
    _ij_tambah_teks(penyusun, r, 4, "Izin diperlukan. ")
    label_selesai_alasan = r.label_baru()
    for fitur, label_blok in _ij_dispatch(
            penyusun, r, 9, label_selesai_alasan):
        r.tandai(label_blok)
        for izin in fitur["izin"]:
            label_belum = r.label_baru()
            label_terpenuhi = r.label_baru()
            _ij_cek_kata(penyusun, r, izin, 8,
                         label_terpenuhi, label_belum)
            r.tandai(label_belum)
            _ij_tambah_teks(penyusun, r, 4,
                            _kalimat_alasan_izin(izin))
            r.tandai(label_terpenuhi)
        r.lompat(label_selesai_alasan)
    r.tandai(label_selesai_alasan)
    _ij_tambah_teks(
        penyusun, r, 4,
        "Ketuk tombol yang sama sekali lagi untuk melanjutkan "
        "permintaan izin. Abaikan bila Anda tidak ingin "
        "memberi izin.")
    r.panggil(0x6E, _ij_indeks(
        penyusun, PEMBANGUN_TEKS, "toString", (TEKS_JAVA, [])),
        [4])
    r.hasil_panggilan(5, objek=True)
    _ij_tampil(penyusun, r, 8, 5)
    r.simpan_medan(9, 8, _ij_medan(penyusun, "izinPenangan"),
                   "angka")
    r.simpan_medan(10, 8, _ij_medan(penyusun, "izinMasukan"),
                   "angka")
    r.const_bilangan(6, 1)
    r.simpan_medan(6, 8, _ij_medan(penyusun, "izinTahap"),
                   "angka")
    r.lompat(label_satu)
    # Blok minta sistem: larik v3 hanya izin Android fitur
    # itu yang belum terpenuhi dipadatkan copyOf, identitas
    # fitur, masukan, dan tahap 2 ditulis sebelum kotak
    # sistem, requestPermissions kode 7101 tepat satu situs.
    r.tandai(label_minta)
    r.const_bilangan(7, _ij_jumlah_slot(penyusun))
    r.buat_larik(3, 7, penyusun.penulis.indeks_tipe_dari(
        "[Ljava/lang/String;"))
    r.const_bilangan(7, 0)
    label_selesai_minta = r.label_baru()
    for fitur, label_blok in _ij_dispatch(
            penyusun, r, 9, label_selesai_minta):
        r.tandai(label_blok)
        for izin in fitur["izin"]:
            label_belum = r.label_baru()
            label_terpenuhi = r.label_baru()
            _ij_cek_kata(penyusun, r, izin, 8,
                         label_terpenuhi, label_belum)
            r.tandai(label_belum)
            _ij_isi_kata(penyusun, r, izin)
            r.tandai(label_terpenuhi)
        r.lompat(label_selesai_minta)
    r.tandai(label_selesai_minta)
    r.panggil(0x71, _ij_indeks(
        penyusun, LARIK_UTIL, "copyOf",
        ("[Ljava/lang/Object;",
         ["[Ljava/lang/Object;", BILANGAN])), [3, 7])
    r.hasil_panggilan(3, objek=True)
    r.cek_jenis(3, penyusun.penulis.indeks_tipe_dari(
        "[Ljava/lang/String;"))
    r.simpan_medan(9, 8, _ij_medan(penyusun, "izinPenangan"),
                   "angka")
    r.simpan_medan(10, 8, _ij_medan(penyusun, "izinMasukan"),
                   "angka")
    r.const_bilangan(6, 2)
    r.simpan_medan(6, 8, _ij_medan(penyusun, "izinTahap"),
                   "angka")
    r.const_bilangan(7, 7101)
    r.panggil(0x6E, _ij_indeks(
        penyusun, AKTIVITAS, "requestPermissions",
        (KOSONG, ["[Ljava/lang/String;", BILANGAN])), [8, 3, 7])
    r.lompat(label_satu)
    r.tandai(label_diberi)
    r.const_bilangan(6, 0)
    for nama_medan in ("izinTahap", "izinPenangan",
                       "izinMasukan"):
        r.simpan_medan(6, 8, _ij_medan(penyusun, nama_medan),
                       "angka")
    r.lompat(label_nol)
    r.tandai(label_satu)
    r.const_bilangan(0, 1)
    r.kembali(0)
    r.tandai(label_nol)
    r.const_bilangan(0, 0)
    r.kembali(0)
    penyusun.metode["mintaIzinJalan"].kode = dex.Kode(
        11, 3, 3, r.selesai())

    # onRequestPermissionsResult: v8 diri v9 kode minta
    # v10 daftar izin v11 hasil, v0 v1 v2 cek dan masukan,
    # v3 pembangun, v4 teks, v5 fitur tertunda, v6 tahap,
    # v7 ditolak dan banding. Kode lain dan panggilan basi
    # atau dobel diabaikan. Tahap dan penangan dikosongkan
    # sebelum kelanjutan atau pengumuman supaya tepat
    # sekali. Semua izin fitur tertunda diberi berarti
    # penangan asal dilanjutkan otomatis tepat sekali
    # dengan masukan asalnya; selain itu penolakan hanya
    # izin fitur itu diumumkan tepat sekali tanpa minta
    # ulang dan tanpa menjalankan penangan.
    r = Perakit()
    label_kembali = r.label_baru()
    label_periksa_kata = r.label_baru()
    label_kata_terpenuhi = r.label_baru()
    label_penolakan = r.label_baru()
    r.panggil(0x6F, _ij_indeks(
        penyusun, AKTIVITAS, "onRequestPermissionsResult",
        (KOSONG, [BILANGAN, "[Ljava/lang/String;", "[I"])),
        [8, 9, 10, 11])
    r.const_bilangan(7, 7101)
    r.lompat_jika(0x33, 9, 7, label_kembali)
    r.ambil_medan(6, 8, _ij_medan(penyusun, "izinTahap"),
                  "angka")
    r.const_bilangan(7, 2)
    r.lompat_jika(0x33, 6, 7, label_kembali)
    r.ambil_medan(5, 8, _ij_medan(penyusun, "izinPenangan"),
                  "angka")
    r.const_bilangan(6, 0)
    r.simpan_medan(6, 8, _ij_medan(penyusun, "izinTahap"),
                   "angka")
    r.simpan_medan(6, 8, _ij_medan(penyusun, "izinPenangan"),
                   "angka")
    r.const_bilangan(7, 1)
    r.lompat_jika_nol(0x38, 11, label_periksa_kata)
    r.panjang_larik(0, 11)
    r.lompat_jika_nol(0x38, 0, label_periksa_kata)
    r.const_bilangan(7, 0)
    r.tandai(label_periksa_kata)
    r.panggil(0x70, _ij_indeks(
        penyusun, penyusun.nama_kelas, "izinTerpenuhi",
        (BENAR_SALAH, [BILANGAN])), [8, 5])
    r.hasil_panggilan(0)
    r.lompat_jika_nol(0x39, 0, label_kata_terpenuhi)
    r.lompat(label_penolakan)
    r.tandai(label_kata_terpenuhi)
    r.lompat_jika_nol(0x39, 7, label_penolakan)
    r.ambil_medan(2, 8, _ij_medan(penyusun, "izinMasukan"),
                  "angka")
    r.const_bilangan(6, 0)
    r.simpan_medan(6, 8, _ij_medan(penyusun, "izinMasukan"),
                   "angka")
    for fitur, label_blok in _ij_dispatch(
            penyusun, r, 5, label_kembali):
        r.tandai(label_blok)
        _ij_lanjut_fitur(penyusun, r, fitur)
        r.lompat(label_kembali)
    # Blok penolakan: hanya izin fitur itu yang masih belum
    # terpenuhi disebut, tampil dan umum tepat sekali,
    # tanpa permintaan ulang dan tanpa penangan.
    r.tandai(label_penolakan)
    r.const_bilangan(6, 0)
    r.simpan_medan(6, 8, _ij_medan(penyusun, "izinMasukan"),
                   "angka")
    r.buat_objek(3, penyusun.penulis.indeks_tipe_dari(
        PEMBANGUN_TEKS))
    r.panggil(0x70, _ij_indeks(
        penyusun, PEMBANGUN_TEKS, "<init>", (KOSONG, [])), [3])
    _ij_tambah_teks(penyusun, r, 3, "Izin ditolak. ")
    label_selesai_tolak = r.label_baru()
    for fitur, label_blok in _ij_dispatch(
            penyusun, r, 5, label_selesai_tolak):
        r.tandai(label_blok)
        for izin in fitur["izin"]:
            label_belum = r.label_baru()
            label_terpenuhi = r.label_baru()
            _ij_cek_kata(penyusun, r, izin, 8,
                         label_terpenuhi, label_belum)
            r.tandai(label_belum)
            _ij_tambah_teks(penyusun, r, 3,
                            _kalimat_penolakan_izin(izin))
            r.tandai(label_terpenuhi)
        r.lompat(label_selesai_tolak)
    r.tandai(label_selesai_tolak)
    _ij_tambah_teks(
        penyusun, r, 3,
        "Anda dapat mengizinkan nanti di Pengaturan aplikasi. "
        "Permintaan tidak diulang otomatis; ketuk tombol fitur "
        "lagi bila ingin mencoba lagi.")
    r.panggil(0x6E, _ij_indeks(
        penyusun, PEMBANGUN_TEKS, "toString", (TEKS_JAVA, [])),
        [3])
    r.hasil_panggilan(4, objek=True)
    _ij_tampil(penyusun, r, 8, 4)
    r.tandai(label_kembali)
    r.kembali()
    penyusun.metode["onRequestPermissionsResult"].kode = \
        dex.Kode(12, 4, 5, r.selesai())

# ----------------------------------------------------------------
# Runtime frasa inti gabungan4 (RuntimeFrasa di DEX hasil)
# ----------------------------------------------------------------
# Frasa buka kamera belakang, mulai rekam suara, berhenti
# rekam suara, dan hubungkan bluetooth dibangkitkan menjadi
# kelas RuntimeFrasa dan penanggapnya di DEX hasil, hanya
# kelompok yang dipakai program. Pintu runtime memeriksa
# izinnya sendiri sebelum pengumuman dan aksi, sesudah
# gerbang izin per fitur di penangan. Pengumuman lewat
# Toast tepat sekali per kejadian, tanpa deskripsi isi
# dobel. onPause dan onDestroy layar menutup kamera,
# rekaman, dan pencarian bluetooth. Keadaan di medan
# statis privat RuntimeFrasa; konteks Activity dipasang
# pintu pemanggil lewat pasangKonteks sebelum pintu frasa.

RF_PINTU = {
    "rfKamera": "bukaKameraBelakang",
    "rfRekamMulai": "mulaiRekamSuara",
    "rfRekamBerhenti": "berhentiRekamSuara",
    "rfBluetooth": "hubungkanBluetooth",
    "rfPilihLagu": "pilihLagu",
    "rfPutarLagu": "putarLagu",
    "rfJedaLagu": "jedaLagu",
    "rfLanjutLagu": "lanjutLagu",
    "rfBerhentiLagu": "berhentiLagu",
    "rfPutarNadaContoh": "putarNadaContoh",
    "rfTerapkanSuaraGlobal": "terapkanSuaraGlobal",
    "rfMatikanSuaraGlobal": "matikanSuaraGlobal",
}

_KAMERA_MANAJER = "Landroid/hardware/camera2/CameraManager;"
_KAMERA_PERANGKAT = "Landroid/hardware/camera2/CameraDevice;"
_KAMERA_SESI = "Landroid/hardware/camera2/CameraCaptureSession;"
_KAMERA_PENANGGAP_PERANGKAT = (
    "Landroid/hardware/camera2/CameraDevice$StateCallback;")
_KAMERA_PENANGGAP_SESI = (
    "Landroid/hardware/camera2/CameraCaptureSession$"
    "StateCallback;")
_KAMERA_CIRI = "Landroid/hardware/camera2/CameraCharacteristics;"
_KAMERA_KUNCI_CIRI = (
    "Landroid/hardware/camera2/CameraCharacteristics$Key;")
_KAMERA_PEMBANGUN = (
    "Landroid/hardware/camera2/CaptureRequest$Builder;")
_KAMERA_PERMINTAAN = "Landroid/hardware/camera2/CaptureRequest;"
_KAMERA_KUNCI_PERMINTAAN = (
    "Landroid/hardware/camera2/CaptureRequest$Key;")
_PEMBACA_GAMBAR = "Landroid/media/ImageReader;"
_PENDENGAR_GAMBAR = (
    "Landroid/media/ImageReader$OnImageAvailableListener;")
_GAMBAR = "Landroid/media/Image;"
_BIDANG_GAMBAR = "Landroid/media/Image$Plane;"
_TEKS_PERMUKAAN = "Landroid/graphics/SurfaceTexture;"
_TAMPILAN_TEKTUR = "Landroid/view/TextureView;"
_PENDENGAR_TEKTUR = (
    "Landroid/view/TextureView$SurfaceTextureListener;")
_PERMUKAAN = "Landroid/view/Surface;"
_BENANG_PENANGAN = "Landroid/os/HandlerThread;"
_PENANGAN = "Landroid/os/Handler;"
_PENGULANG = "Landroid/os/Looper;"
_NILAI_ISI = "Landroid/content/ContentValues;"
_PENGURAI_ISI_RF = "Landroid/content/ContentResolver;"
_URI = "Landroid/net/Uri;"
_MEDIA_GAMBAR = "Landroid/provider/MediaStore$Images$Media;"
_MEDIA_SUARA = "Landroid/provider/MediaStore$Audio$Media;"
_PEREKAM = "Landroid/media/MediaRecorder;"
_DESKRIPTOR_PARCEL = "Landroid/os/ParcelFileDescriptor;"
_DESKRIPTOR_BERKAS = "Ljava/io/FileDescriptor;"
_PENYANGGA_BYTE = "Ljava/nio/ByteBuffer;"
_MANAJER_BLUETOOTH = "Landroid/bluetooth/BluetoothManager;"
_ADAPTOR_BLUETOOTH = "Landroid/bluetooth/BluetoothAdapter;"
_PERANGKAT_BLUETOOTH = "Landroid/bluetooth/BluetoothDevice;"
_PENANGGAP_SIARAN = "Landroid/content/BroadcastReceiver;"
_SARINGAN_MAKSUD = "Landroid/content/IntentFilter;"
_PARCELABLE = "Landroid/os/Parcelable;"
_TATA_LETAK = "Landroid/view/ViewGroup$LayoutParams;"
_INDUK_TAMPILAN = "Landroid/view/ViewParent;"


def _rf_kelas(penyusun, nama):
    return "L%s/%s;" % (penyusun.paket_kelas, nama)


def _rf_ref_luar(penyusun):
    luar = [
        (OBJEK_INDUK, "<init>", (KOSONG, [])),
        (KONTEKS, "checkSelfPermission", (BILANGAN, [TEKS_JAVA])),
        (KONTEKS, "getSystemService", (OBJEK, [TEKS_JAVA])),
        (KONTEKS, "getContentResolver", (_PENGURAI_ISI_RF, [])),
        (TOAST, "makeText",
         (TOAST, [KONTEKS, RANGKAIAN, BILANGAN])),
        (TOAST, "show", (KOSONG, [])),
        (AKTIVITAS, "onResume", (KOSONG, [])),
        (AKTIVITAS, "onPause", (KOSONG, [])),
        (AKTIVITAS, "onDestroy", (KOSONG, [])),
    ]
    if penyusun.ada_rf_kamera:
        luar += [
            (AKTIVITAS, "findViewById", (TAMPILAN, [BILANGAN])),
            (TAMPILAN, "setFocusable", (KOSONG, [BENAR_SALAH])),
            (TAMPILAN, "setLayoutParams", (KOSONG, [_TATA_LETAK])),
            (TAMPILAN, "getParent", (_INDUK_TAMPILAN, [])),
            (GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])),
            (GRUP_TAMPILAN, "removeView", (KOSONG, [TAMPILAN])),
            (_TATA_LETAK, "<init>",
             (KOSONG, [BILANGAN, BILANGAN])),
            (_TAMPILAN_TEKTUR, "<init>", (KOSONG, [KONTEKS])),
            (_TAMPILAN_TEKTUR, "isAvailable", (BENAR_SALAH, [])),
            (_TAMPILAN_TEKTUR, "getSurfaceTexture",
             (_TEKS_PERMUKAAN, [])),
            (_TAMPILAN_TEKTUR, "setSurfaceTextureListener",
             (KOSONG, [_PENDENGAR_TEKTUR])),
            (_TEKS_PERMUKAAN, "setDefaultBufferSize",
             (KOSONG, [BILANGAN, BILANGAN])),
            (_PERMUKAAN, "<init>", (KOSONG, [_TEKS_PERMUKAAN])),
            (_PERMUKAAN, "release", (KOSONG, [])),
            (_BENANG_PENANGAN, "<init>", (KOSONG, [TEKS_JAVA])),
            (_BENANG_PENANGAN, "getLooper", (_PENGULANG, [])),
            (_BENANG_PENANGAN, "quitSafely", (BENAR_SALAH, [])),
            (UTAS, "start", (KOSONG, [])),
            (_PENANGAN, "<init>", (KOSONG, [_PENGULANG])),
            (_PEMBACA_GAMBAR, "newInstance",
             (_PEMBACA_GAMBAR,
              [BILANGAN, BILANGAN, BILANGAN, BILANGAN])),
            (_PEMBACA_GAMBAR, "setOnImageAvailableListener",
             (KOSONG, [_PENDENGAR_GAMBAR, _PENANGAN])),
            (_PEMBACA_GAMBAR, "getSurface", (_PERMUKAAN, [])),
            (_PEMBACA_GAMBAR, "acquireNextImage", (_GAMBAR, [])),
            (_PEMBACA_GAMBAR, "close", (KOSONG, [])),
            (_KAMERA_MANAJER, "getCameraIdList",
             ("[Ljava/lang/String;", [])),
            (_KAMERA_MANAJER, "getCameraCharacteristics",
             (_KAMERA_CIRI, [TEKS_JAVA])),
            (_KAMERA_MANAJER, "openCamera",
             (KOSONG, [TEKS_JAVA, _KAMERA_PENANGGAP_PERANGKAT,
                       _PENANGAN])),
            (_KAMERA_CIRI, "get", (OBJEK, [_KAMERA_KUNCI_CIRI])),
            (BILANGAN_JAVA, "intValue", (BILANGAN, [])),
            (BILANGAN_JAVA, "valueOf",
             (BILANGAN_JAVA, [BILANGAN])),
            (_KAMERA_PERANGKAT, "close", (KOSONG, [])),
            (_KAMERA_PERANGKAT, "createCaptureSession",
             (KOSONG, [DAFTAR_JAVA_UMUM, _KAMERA_PENANGGAP_SESI,
                       _PENANGAN])),
            (_KAMERA_PERANGKAT, "createCaptureRequest",
             (_KAMERA_PEMBANGUN, [BILANGAN])),
            (DAFTAR_JAVA, "<init>", (KOSONG, [])),
            (DAFTAR_JAVA, "add", (BENAR_SALAH, [OBJEK])),
            (_KAMERA_PEMBANGUN, "addTarget",
             (KOSONG, [_PERMUKAAN])),
            (_KAMERA_PEMBANGUN, "set",
             (KOSONG, [_KAMERA_KUNCI_PERMINTAAN, OBJEK])),
            (_KAMERA_PEMBANGUN, "build",
             (_KAMERA_PERMINTAAN, [])),
            (_KAMERA_SESI, "setRepeatingRequest",
             (BILANGAN,
              [_KAMERA_PERMINTAAN,
               "Landroid/hardware/camera2/"
               "CameraCaptureSession$CaptureCallback;",
               _PENANGAN])),
            (_KAMERA_SESI, "capture",
             (BILANGAN,
              [_KAMERA_PERMINTAAN,
               "Landroid/hardware/camera2/"
               "CameraCaptureSession$CaptureCallback;",
               _PENANGAN])),
            (_KAMERA_SESI, "close", (KOSONG, [])),
            (_KAMERA_PENANGGAP_PERANGKAT, "<init>", (KOSONG, [])),
            (_KAMERA_PENANGGAP_SESI, "<init>", (KOSONG, [])),
            (_GAMBAR, "getPlanes",
             ("[Landroid/media/Image$Plane;", [])),
            (_GAMBAR, "close", (KOSONG, [])),
            (_BIDANG_GAMBAR, "getBuffer", (_PENYANGGA_BYTE, [])),
            (_PENYANGGA_BYTE, "remaining", (BILANGAN, [])),
            (_PENYANGGA_BYTE, "get",
             (_PENYANGGA_BYTE, [LARIK_BYTE])),
            (PEMBANGUN_TEKS, "<init>", (KOSONG, [])),
            (PEMBANGUN_TEKS, "append",
             (PEMBANGUN_TEKS, [TEKS_JAVA])),
            (PEMBANGUN_TEKS, "toString", (TEKS_JAVA, [])),
            (SISTEM, "currentTimeMillis", (PANJANG_JAVA, [])),
            (TEKS_JAVA, "valueOf", (TEKS_JAVA, [PANJANG_JAVA])),
            (_NILAI_ISI, "<init>", (KOSONG, [])),
            (_NILAI_ISI, "put",
             (KOSONG, [TEKS_JAVA, TEKS_JAVA])),
            (_NILAI_ISI, "put",
             (KOSONG, [TEKS_JAVA, BILANGAN_JAVA])),
            (_PENGURAI_ISI_RF, "insert",
             (_URI, [_URI, _NILAI_ISI])),
            (_PENGURAI_ISI_RF, "update",
             (BILANGAN,
              [_URI, _NILAI_ISI, TEKS_JAVA,
               "[Ljava/lang/String;"])),
            (_PENGURAI_ISI_RF, "openOutputStream",
             (ALIRAN_KELUAR, [_URI])),
            (ALIRAN_KELUAR, "write", (KOSONG, [LARIK_BYTE])),
            (ALIRAN_KELUAR, "flush", (KOSONG, [])),
            (ALIRAN_KELUAR, "close", (KOSONG, [])),
        ]
    if penyusun.ada_rf_rekam:
        luar += [
            (_PEREKAM, "<init>", (KOSONG, [])),
            (_PEREKAM, "setAudioSource", (KOSONG, [BILANGAN])),
            (_PEREKAM, "setOutputFormat", (KOSONG, [BILANGAN])),
            (_PEREKAM, "setAudioEncoder", (KOSONG, [BILANGAN])),
            (_PEREKAM, "setAudioSamplingRate",
             (KOSONG, [BILANGAN])),
            (_PEREKAM, "setAudioEncodingBitRate",
             (KOSONG, [BILANGAN])),
            (_PEREKAM, "setOutputFile",
             (KOSONG, [_DESKRIPTOR_BERKAS])),
            (_PEREKAM, "prepare", (KOSONG, [])),
            (_PEREKAM, "start", (KOSONG, [])),
            (_PEREKAM, "stop", (KOSONG, [])),
            (_PEREKAM, "release", (KOSONG, [])),
            (_NILAI_ISI, "<init>", (KOSONG, [])),
            (_NILAI_ISI, "put",
             (KOSONG, [TEKS_JAVA, TEKS_JAVA])),
            (_NILAI_ISI, "put",
             (KOSONG, [TEKS_JAVA, BILANGAN_JAVA])),
            (_PENGURAI_ISI_RF, "insert",
             (_URI, [_URI, _NILAI_ISI])),
            (_PENGURAI_ISI_RF, "update",
             (BILANGAN,
              [_URI, _NILAI_ISI, TEKS_JAVA,
               "[Ljava/lang/String;"])),
            (_PENGURAI_ISI_RF, "delete",
             (BILANGAN,
              [_URI, TEKS_JAVA, "[Ljava/lang/String;"])),
            (_PENGURAI_ISI_RF, "openFileDescriptor",
             (_DESKRIPTOR_PARCEL, [_URI, TEKS_JAVA])),
            (_DESKRIPTOR_PARCEL, "getFileDescriptor",
             (_DESKRIPTOR_BERKAS, [])),
            (_DESKRIPTOR_PARCEL, "close", (KOSONG, [])),
            (BILANGAN_JAVA, "valueOf",
             (BILANGAN_JAVA, [BILANGAN])),
            (PEMBANGUN_TEKS, "<init>", (KOSONG, [])),
            (PEMBANGUN_TEKS, "append",
             (PEMBANGUN_TEKS, [TEKS_JAVA])),
            (PEMBANGUN_TEKS, "toString", (TEKS_JAVA, [])),
            (SISTEM, "currentTimeMillis", (PANJANG_JAVA, [])),
            (TEKS_JAVA, "valueOf", (TEKS_JAVA, [PANJANG_JAVA])),
        ]
    if penyusun.ada_rf_bluetooth:
        luar += [
            (_MANAJER_BLUETOOTH, "getAdapter",
             (_ADAPTOR_BLUETOOTH, [])),
            (_ADAPTOR_BLUETOOTH, "isEnabled", (BENAR_SALAH, [])),
            (_ADAPTOR_BLUETOOTH, "isDiscovering",
             (BENAR_SALAH, [])),
            (_ADAPTOR_BLUETOOTH, "getBondedDevices",
             (HIMPUNAN, [])),
            (_ADAPTOR_BLUETOOTH, "startDiscovery",
             (BENAR_SALAH, [])),
            (_ADAPTOR_BLUETOOTH, "cancelDiscovery",
             (BENAR_SALAH, [])),
            (HIMPUNAN, "size", (BILANGAN, [])),
            (MAKSUD, "<init>", (KOSONG, [TEKS_JAVA])),
            (MAKSUD, "getAction", (TEKS_JAVA, [])),
            (MAKSUD, "getParcelableExtra",
             (_PARCELABLE, [TEKS_JAVA])),
            (AKTIVITAS, "startActivity", (KOSONG, [MAKSUD])),
            (KONTEKS, "registerReceiver",
             (MAKSUD, [_PENANGGAP_SIARAN, _SARINGAN_MAKSUD])),
            (KONTEKS, "registerReceiver",
             (MAKSUD,
              [_PENANGGAP_SIARAN, _SARINGAN_MAKSUD, BILANGAN])),
            (KONTEKS, "unregisterReceiver",
             (KOSONG, [_PENANGGAP_SIARAN])),
            (_SARINGAN_MAKSUD, "<init>", (KOSONG, [TEKS_JAVA])),
            (_SARINGAN_MAKSUD, "addAction",
             (KOSONG, [TEKS_JAVA])),
            (_PENANGGAP_SIARAN, "<init>", (KOSONG, [])),
            (_PERANGKAT_BLUETOOTH, "getName", (TEKS_JAVA, [])),
            (TEKS_JAVA, "equals", (BENAR_SALAH, [OBJEK])),
            (TEKS_JAVA, "length", (BILANGAN, [])),
            (PEMBANGUN_TEKS, "<init>", (KOSONG, [])),
            (PEMBANGUN_TEKS, "append",
             (PEMBANGUN_TEKS, [TEKS_JAVA])),
            (PEMBANGUN_TEKS, "append",
             (PEMBANGUN_TEKS, [BILANGAN])),
            (PEMBANGUN_TEKS, "toString", (TEKS_JAVA, [])),
        ]
    if penyusun.ada_rf_audio:
        luar += [('Ljava/lang/Object;', 'getClass', ('Ljava/lang/Class;', [])), ('Ljava/lang/Class;', 'getDeclaredField', ('Ljava/lang/reflect/Field;', ['Ljava/lang/String;'])), ('Ljava/lang/reflect/Field;', 'setAccessible', ('V', ['Z'])), ('Ljava/lang/reflect/Field;', 'get', ('Ljava/lang/Object;', ['Ljava/lang/Object;'])), ('Ljava/lang/Class;', 'getName', ('Ljava/lang/String;', [])), ('Ljava/lang/String;', 'lastIndexOf', ('I', ['I'])), ('Ljava/lang/String;', 'substring', ('Ljava/lang/String;', ['I', 'I'])), ('Ljava/lang/String;', 'concat', ('Ljava/lang/String;', ['Ljava/lang/String;'])), ('Ljava/lang/Class;', 'forName', ('Ljava/lang/Class;', ['Ljava/lang/String;'])), ('Ljava/lang/Number;', 'floatValue', ('F', [])), ('Ljava/lang/Boolean;', 'booleanValue', ('Z', [])), ('Ljava/lang/Math;', 'tan', ('D', ['D'])), ('Ljava/lang/Math;', 'pow', ('D', ['D', 'D'])), ('Ljava/lang/Math;', 'sin', ('D', ['D'])), ('Ljava/lang/Math;', 'cos', ('D', ['D'])), ('Landroid/content/Intent;', '<init>', ('V', ['Ljava/lang/String;'])), ('Landroid/content/Intent;', 'addCategory', ('Landroid/content/Intent;', ['Ljava/lang/String;'])), ('Landroid/content/Intent;', 'setType', ('Landroid/content/Intent;', ['Ljava/lang/String;'])), ('Landroid/app/Activity;', 'startActivityForResult', ('V', ['Landroid/content/Intent;', 'I'])), ('Landroid/content/Intent;', 'getData', ('Landroid/net/Uri;', [])), ('Landroid/content/Intent;', 'getFlags', ('I', [])), ('Landroid/content/Context;', 'getContentResolver', ('Landroid/content/ContentResolver;', [])), ('Landroid/content/ContentResolver;', 'takePersistableUriPermission', ('V', ['Landroid/net/Uri;', 'I'])), ('Ljava/lang/Thread;', '<init>', ('V', ['Ljava/lang/Runnable;', 'Ljava/lang/String;'])), ('Ljava/lang/Thread;', 'start', ('V', [])), ('Landroid/media/AudioTrack;', 'pause', ('V', [])), ('Landroid/media/AudioTrack;', 'play', ('V', [])), ('Landroid/media/AudioTrack;', 'flush', ('V', [])), ('Landroid/media/AudioTrack;', 'getMinBufferSize', ('I', ['I', 'I', 'I'])), ('Landroid/media/AudioTrack;', '<init>', ('V', ['I', 'I', 'I', 'I', 'I', 'I'])), ('Landroid/media/AudioTrack;', 'stop', ('V', [])), ('Landroid/media/AudioTrack;', 'release', ('V', [])), ('Landroid/os/Process;', 'setThreadPriority', ('V', ['I'])), ('Ljava/lang/Thread;', 'sleep', ('V', ['J'])), ('Landroid/media/MediaExtractor;', '<init>', ('V', [])), ('Landroid/media/MediaExtractor;', 'setDataSource', ('V', ['Landroid/content/Context;', 'Landroid/net/Uri;', 'Ljava/util/Map;'])), ('Landroid/media/MediaExtractor;', 'getTrackCount', ('I', [])), ('Landroid/media/MediaExtractor;', 'getTrackFormat', ('Landroid/media/MediaFormat;', ['I'])), ('Landroid/media/MediaFormat;', 'getString', ('Ljava/lang/String;', ['Ljava/lang/String;'])), ('Ljava/lang/String;', 'startsWith', ('Z', ['Ljava/lang/String;'])), ('Landroid/media/MediaExtractor;', 'release', ('V', [])), ('Landroid/media/MediaExtractor;', 'selectTrack', ('V', ['I'])), ('Landroid/media/MediaFormat;', 'getInteger', ('I', ['Ljava/lang/String;'])), ('Landroid/media/MediaCodec;', 'createDecoderByType', ('Landroid/media/MediaCodec;', ['Ljava/lang/String;'])), ('Landroid/media/MediaCodec;', 'configure', ('V', ['Landroid/media/MediaFormat;', 'Landroid/view/Surface;', 'Landroid/media/MediaCrypto;', 'I'])), ('Landroid/media/MediaCodec;', 'start', ('V', [])), ('Landroid/media/MediaCodec$BufferInfo;', '<init>', ('V', [])), ('Landroid/media/MediaCodec;', 'dequeueInputBuffer', ('I', ['J'])), ('Landroid/media/MediaCodec;', 'getInputBuffer', ('Ljava/nio/ByteBuffer;', ['I'])), ('Ljava/nio/ByteBuffer;', 'clear', ('Ljava/nio/Buffer;', [])), ('Landroid/media/MediaExtractor;', 'readSampleData', ('I', ['Ljava/nio/ByteBuffer;', 'I'])), ('Landroid/media/MediaCodec;', 'queueInputBuffer', ('V', ['I', 'I', 'I', 'J', 'I'])), ('Landroid/media/MediaExtractor;', 'getSampleTime', ('J', [])), ('Landroid/media/MediaExtractor;', 'advance', ('Z', [])), ('Landroid/media/MediaCodec;', 'dequeueOutputBuffer', ('I', ['Landroid/media/MediaCodec$BufferInfo;', 'J'])), ('Landroid/media/MediaCodec;', 'getOutputBuffer', ('Ljava/nio/ByteBuffer;', ['I'])), ('Ljava/nio/ByteBuffer;', 'position', ('Ljava/nio/Buffer;', ['I'])), ('Ljava/nio/ByteBuffer;', 'limit', ('Ljava/nio/Buffer;', ['I'])), ('Ljava/nio/ByteBuffer;', 'asShortBuffer', ('Ljava/nio/ShortBuffer;', [])), ('Ljava/nio/ShortBuffer;', 'get', ('Ljava/nio/ShortBuffer;', ['[S', 'I', 'I'])), ('Landroid/media/AudioTrack;', 'write', ('I', ['[S', 'I', 'I'])), ('Landroid/media/MediaCodec;', 'releaseOutputBuffer', ('V', ['I', 'Z'])), ('Landroid/media/MediaCodec;', 'stop', ('V', [])), ('Landroid/media/MediaCodec;', 'release', ('V', [])), ('Landroid/media/audiofx/DynamicsProcessing;', 'release', ('V', [])), ('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', '<init>', ('V', ['I', 'I', 'Z', 'I', 'Z', 'I', 'Z', 'I', 'Z'])), ('Landroid/media/audiofx/DynamicsProcessing$Eq;', '<init>', ('V', ['Z', 'Z', 'I'])), ('Landroid/media/audiofx/DynamicsProcessing$EqBand;', '<init>', ('V', ['Z', 'F', 'F'])), ('Landroid/media/audiofx/DynamicsProcessing$Eq;', 'setBand', ('V', ['I', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;'])), ('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', 'setPreEqAllChannelsTo', ('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', ['Landroid/media/audiofx/DynamicsProcessing$Eq;'])), ('Ljava/lang/Math;', 'log10', ('D', ['D'])), ('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', 'setInputGainByChannelIndex', ('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', ['I', 'F'])), ('Landroid/media/audiofx/DynamicsProcessing$Limiter;', '<init>', ('V', ['Z', 'Z', 'I', 'F', 'F', 'F', 'F', 'F'])), ('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', 'setLimiterAllChannelsTo', ('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', ['Landroid/media/audiofx/DynamicsProcessing$Limiter;'])), ('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', 'build', ('Landroid/media/audiofx/DynamicsProcessing$Config;', [])), ('Landroid/media/audiofx/DynamicsProcessing;', '<init>', ('V', ['I', 'I', 'Landroid/media/audiofx/DynamicsProcessing$Config;'])), ('Landroid/media/audiofx/DynamicsProcessing;', 'setEnabled', ('I', ['Z'])), ('Ljava/lang/Object;', '<init>', ('V', [])), ('Landroid/content/Context;', 'getFilesDir', ('Ljava/io/File;', [])), ('Ljava/io/File;', '<init>', ('V', ['Ljava/io/File;', 'Ljava/lang/String;'])), ('Ljava/io/File;', 'exists', ('Z', [])), ('Ljava/io/File;', 'delete', ('Z', [])), ('Ljava/io/FileOutputStream;', '<init>', ('V', ['Ljava/io/File;'])), ('Ljava/io/FileOutputStream;', 'write', ('V', ['[B'])), ('Ljava/io/FileOutputStream;', 'flush', ('V', [])), ('Ljava/io/FileOutputStream;', 'getFD', ('Ljava/io/FileDescriptor;', [])), ('Ljava/io/FileOutputStream;', 'close', ('V', [])), ('Ljava/io/FileDescriptor;', 'sync', ('V', [])), ('Ljava/io/FileInputStream;', '<init>', ('V', ['Ljava/io/File;'])), ('Ljava/io/FileInputStream;', 'read', ('I', ['[B', 'I', 'I'])), ('Ljava/io/FileInputStream;', 'close', ('V', [])), ('Ljava/lang/String;', 'getBytes', ('[B', [])), ('Ljava/lang/String;', 'equals', ('Z', ['Ljava/lang/Object;'])), ('Ljava/lang/String;', '<init>', ('V', ['[B', 'I', 'I'])), ('Ljava/lang/String;', 'equalsIgnoreCase', ('Z', ['Ljava/lang/String;'])), ('Ljava/lang/Throwable;', 'printStackTrace', ('V', ['Ljava/io/PrintWriter;'])), ('Ljava/io/StringWriter;', '<init>', ('V', [])), ('Ljava/io/StringWriter;', 'toString', ('Ljava/lang/String;', [])), ('Ljava/io/PrintWriter;', '<init>', ('V', ['Ljava/io/Writer;'])), ('Ljava/io/PrintWriter;', 'flush', ('V', [])), ('Ljava/lang/Thread;', 'setDefaultUncaughtExceptionHandler', ('V', ['Ljava/lang/Thread$UncaughtExceptionHandler;'])), ('Landroid/media/MediaCodecList;', '<init>', ('V', ['I'])), ('Landroid/media/MediaCodecList;', 'getCodecInfos', ('[Landroid/media/MediaCodecInfo;', [])), ('Landroid/media/MediaCodecInfo;', 'isEncoder', ('Z', [])), ('Landroid/media/MediaCodecInfo;', 'getName', ('Ljava/lang/String;', [])), ('Landroid/media/MediaCodecInfo;', 'getSupportedTypes', ('[Ljava/lang/String;', [])), ('Landroid/media/MediaCodec;', 'createByCodecName', ('Landroid/media/MediaCodec;', ['Ljava/lang/String;'])), ('Landroid/media/MediaCodec;', 'getOutputFormat', ('Landroid/media/MediaFormat;', [])), ('Landroid/media/AudioTrack;', 'getState', ('I', [])), ('Ljava/nio/ByteBuffer;', 'capacity', ('I', [])), ('Ljava/lang/reflect/Field;', 'set', ('V', ['Ljava/lang/Object;', 'Ljava/lang/Object;'])), ('Ljava/lang/Integer;', 'valueOf', ('Ljava/lang/Integer;', ['I'])), ('Landroid/app/Activity;', 'isFinishing', ('Z', [])), ('Landroid/app/Activity;', 'isChangingConfigurations', ('Z', []))]
    return luar


def _rf_teks(penyusun):
    teks = []
    if penyusun.ada_rf_kamera:
        teks += [
            "android.permission.CAMERA", "camera", "PLA Kamera",
            "_display_name", "mime_type", "image/jpeg",
            "relative_path", "Pictures/PLA Mata Netra",
            "is_pending", "PLA-Mata-Netra-", ".jpg",
            "Izin kamera belum diberikan. Kamera tidak dibuka.",
            "Kamera sedang mengambil foto. Tunggu sebentar.",
            "Kamera sedang dibuka. Tunggu sampai siap.",
            "Membuka kamera belakang.",
            "Kamera tidak tersedia di perangkat ini.",
            "Kamera gagal dibuka. Tutup kamera, lalu coba lagi.",
            "Mengambil foto.",
            "Kamera belum siap. Tunggu sampai pratinjau tampil.",
            "Foto gagal diambil. Coba lagi.",
            "Kamera gagal membuat sesi pratinjau. Tutup kamera, "
            "lalu coba lagi.",
            "Kamera belakang siap. Ketuk tombol yang sama untuk "
            "mengambil foto.",
            "Pratinjau kamera gagal dimulai. Tutup kamera, lalu "
            "coba lagi.",
            "Sesi kamera gagal dibuat. Tutup kamera, lalu coba "
            "lagi.",
            "Kamera terputus atau gagal. Tutup kamera, lalu "
            "coba lagi.",
            "Foto tersimpan di Pictures/PLA Mata Netra.",
            "Foto gagal disimpan. Periksa ruang penyimpanan, "
            "lalu coba lagi.",
            "Foto tidak tersimpan. Perlu Android 10 atau lebih "
            "baru untuk Pictures/PLA Mata Netra.",
            "Kamera ditutup.",
        ]
    if penyusun.ada_rf_rekam:
        teks += [
            "android.permission.RECORD_AUDIO",
            "_display_name", "mime_type", "audio/mp4",
            "relative_path", "Recordings/PLA Mata Netra",
            "is_pending", "suara-", ".m4a", "w",
            "Izin mikrofon belum diberikan. Suara tidak "
            "direkam.",
            "Rekaman sudah berjalan. Berhenti rekam suara dulu.",
            "Merekam ke Recordings/PLA Mata Netra perlu "
            "Android 10 atau lebih baru.",
            "Merekam suara. Ketuk Berhenti untuk berhenti.",
            "Rekaman gagal dimulai. Coba lagi.",
            "Tidak ada rekaman yang berjalan.",
            "Rekaman berhenti, tersimpan di Recordings/PLA "
            "Mata Netra.",
            "Rekaman gagal disimpan, mungkin terlalu pendek. "
            "Coba rekam lebih lama.",
        ]
    if penyusun.ada_rf_bluetooth:
        teks += [
            "android.permission.BLUETOOTH_CONNECT",
            "android.permission.BLUETOOTH_SCAN",
            "bluetooth",
            "android.bluetooth.device.action.FOUND",
            "android.bluetooth.adapter.action."
            "DISCOVERY_FINISHED",
            "android.bluetooth.adapter.action.REQUEST_ENABLE",
            "android.bluetooth.device.extra.DEVICE",
            "Mencari perangkat bluetooth. Perangkat "
            "tersimpan: ",
            ". Hasil ditemukan akan diumumkan.",
            "Ditemukan: ", ".",
            "Izin bluetooth belum diberikan. Bluetooth tidak "
            "dipindai.",
            "Bluetooth tidak tersedia di perangkat ini.",
            "Bluetooth mati. Nyalakan bluetooth, lalu ketuk "
            "lagi.",
            "Pencarian bluetooth sudah berjalan.",
            "Pencarian bluetooth gagal dimulai. Coba lagi.",
            "Perangkat bluetooth ditemukan.",
            "Pencarian bluetooth selesai.",
        ]
    if penyusun.ada_rf_audio:
        teks += ['Hitung', 'karakter31', 'karakter44', 'karakter60', 'karakter100', 'karakter160', 'karakter250', 'karakter400', 'karakter630', 'karakter1000', 'karakter1600', 'karakter2500', 'karakter4000', 'karakter6300', 'karakter10000', 'karakter16000', 'volumeKiri', 'volumeKanan', 'perSaluran', 'jalurRendah', 'jalurTengah', 'jalurTinggi', 'kehangatan', 'Layar belum siap. Coba lagi sebentar.', 'android.intent.action.OPEN_DOCUMENT', 'android.intent.category.OPENABLE', 'audio/*', 'Pilih berkas lagu.', 'android.intent.action.GET_CONTENT', 'memilih lagu', 'Pemilih lagu tidak bisa dibuka di HP ini.', 'Pemilih lagu gagal dibuka. Galat ', 'Hasil pilihan lagu gagal. Galat ', 'Lagu dipilih. Ketuk Putar untuk memutar.', 'Pemilihan lagu dibatalkan.', 'Lagu sudah diputar.', 'Belum ada lagu dipilih. Ketuk Pilih lagu dulu.', 'Sebentar, putaran lama sedang ditutup. Ketuk Putar lagi.', 'PLA Equalizer', 'Memutar lagu dengan equalizer PLA.', 'Putaran masih berjalan. Berhenti dulu.', 'Memutar nada contoh lewat equalizer PLA.', 'Tidak ada lagu yang sedang diputar.', 'Lagu dijeda.', 'Tidak ada lagu yang dijeda.', 'Lagu dilanjutkan.', 'Tidak ada putaran yang berjalan.', 'Putaran dihentikan.', 'mime', 'audio/', 'Berkas ini tidak berisi lagu yang bisa diputar.', 'sample-rate', 'channel-count', 'Keluaran suara tidak bisa dibuka di HP ini.', 'Lagu selesai.', 'Nada contoh selesai.', 'Lagu gagal diputar. Berkas mungkin tidak didukung HP ini.', 'Suara global perlu Android 9 ke atas. Pemutar PLA tetap bekerja penuh.', 'Suara global PLA aktif lewat efek sistem Android. Sebagian aplikasi bisa membatasinya.', 'Suara global ditolak HP ini. Pemutar PLA tetap bekerja penuh.', 'Suara global belum aktif.', 'Suara global PLA dimatikan.', 'Data suara PCM tidak sah.', 'Suara Nusantara', 'Memutar suara sintesis Nusantara.', 'Suara sintesis selesai.', 'pla-tahap-putar.txt', 'pla-crash-putar.txt', 'memulai putaran', 'membuka berkas lagu', 'membuat pembaca lagu', 'Pembaca lagu tidak tersedia di HP ini.', 'menyiapkan pembaca lagu', 'memulai pembaca lagu', 'membuka keluaran suara', 'membuat keluaran suara', 'memulai keluaran suara', 'menulis suara pertama', 'utas suara mulai', 'selesai', 'c2.android.', 'OMX.google.', 'Putaran sebelumnya berhenti saat ', '. Catatan tahap tersimpan di berkas pla-tahap-putar.txt.', 'Putaran sebelumnya berhenti karena galat. Catatan galat tersimpan di berkas pla-crash-putar.txt.', 'Nada contoh gagal diputar. Galat ', 'Lagu gagal diputar. Galat ', 'Putaran gagal. Galat ', 'versiPengaturan', 'laguBerbunyi', 'labelPutar', 'statusEqualizer', 'nadaBerbunyi', 'Putar', 'Berhenti', 'Lagu diputar', 'Nada contoh diputar', 'Lagu dijeda', 'Lagu selesai', 'Nada contoh selesai', 'Suara sintesis selesai', 'Keluaran suara gagal ditulis. Putaran dihentikan.', 'Nada contoh dihentikan']
    return teks


def _rf_medan_luar(penyusun):
    medan = [(VERSI_ANDROID, "SDK_INT", BILANGAN)]
    if penyusun.ada_rf_kamera:
        medan += [
            (_KAMERA_CIRI, "LENS_FACING", _KAMERA_KUNCI_CIRI),
            (_KAMERA_PERMINTAAN, "CONTROL_AF_MODE",
             _KAMERA_KUNCI_PERMINTAAN),
            (_MEDIA_GAMBAR, "EXTERNAL_CONTENT_URI", _URI),
        ]
    if penyusun.ada_rf_rekam:
        medan.append((_MEDIA_SUARA, "EXTERNAL_CONTENT_URI", _URI))
    if penyusun.ada_rf_audio:
        medan += [('Landroid/media/MediaCodec$BufferInfo;', 'size', 'I'), ('Landroid/media/MediaCodec$BufferInfo;', 'offset', 'I'), ('Landroid/media/MediaCodec$BufferInfo;', 'flags', 'I'), ('Landroid/os/Build$VERSION;', 'SDK_INT', 'I')]
    return medan


def _rf_tipe(penyusun):
    tipe = []
    if penyusun.ada_rf_kamera:
        tipe += [_KAMERA_MANAJER, AKTIVITAS, GRUP_TAMPILAN,
                 BILANGAN_JAVA, LARIK_BYTE, "[Ljava/lang/String;"]
    if penyusun.ada_rf_bluetooth:
        tipe += [_MANAJER_BLUETOOTH, AKTIVITAS,
                 _PERANGKAT_BLUETOOTH]
    if penyusun.ada_rf_audio:
        tipe += ['Ljava/lang/Number;', 'Ljava/lang/Boolean;', '[B', '[F', 'Landroid/content/Intent;', 'Landroid/app/Activity;', 'Ljava/lang/Thread;', 'Landroid/media/AudioTrack;', 'Landroid/media/MediaExtractor;', 'Landroid/media/MediaCodec$BufferInfo;', '[S', 'Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', 'Landroid/media/audiofx/DynamicsProcessing$Eq;', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;', 'Landroid/media/audiofx/DynamicsProcessing$Limiter;', 'Landroid/media/audiofx/DynamicsProcessing;', 'Ljava/io/File;', 'Ljava/io/FileOutputStream;', 'Ljava/io/FileInputStream;', 'Ljava/io/FileDescriptor;', 'Ljava/io/StringWriter;', 'Ljava/io/PrintWriter;', 'Ljava/io/Writer;', 'Ljava/lang/Throwable;', 'Ljava/lang/Thread$UncaughtExceptionHandler;', 'Landroid/media/MediaCodec;', 'Landroid/media/MediaCodecList;', 'Landroid/media/MediaCodecInfo;', '[Landroid/media/MediaCodecInfo;', '[Ljava/lang/String;', 'Landroid/media/MediaFormat;', 'Ljava/nio/ByteBuffer;', 'Landroid/os/Process;', '[Ljava/lang/reflect/Field;', '[I', 'Ljava/lang/Integer;']
    return tipe


def _rf_daftarkan_kelas(penyusun):
    p = penyusun.penulis
    kelas_rf = penyusun.kelas_runtime
    statis_umum = AKSES_UMUM | AKSES_STATIS
    statis_pribadi = AKSES_PRIBADI | AKSES_STATIS
    langsung = []

    def metode(kelas, nama, proto, akses):
        m = dex.Metode(kelas, nama, proto, akses)
        penyusun.metode_runtime[(kelas, nama)] = m
        return m

    langsung.append(metode(
        kelas_rf, "<init>", (KOSONG, []),
        AKSES_UMUM | AKSES_PEMBUAT))
    langsung.append(metode(
        kelas_rf, "pasangKonteks", (KOSONG, [KONTEKS]),
        statis_umum))
    langsung.append(metode(
        kelas_rf, "umumkan", (KOSONG, [TEKS_JAVA]),
        statis_umum))
    langsung.append(metode(
        kelas_rf, "izinDiberikan",
        (BENAR_SALAH, [TEKS_JAVA]), statis_pribadi))
    langsung.append(metode(
        kelas_rf, "ambilKonteks", (BENAR_SALAH, []),
        statis_pribadi))
    langsung.append(metode(
        kelas_rf, "tutupSemua", (KOSONG, []), statis_umum))
    medan_statis = [dex.Medan(
        kelas_rf, "konteks", KONTEKS, statis_umum)]
    if penyusun.ada_rf_kamera:
        for nama, jenis in (
                ("keadaanKamera", BILANGAN),
                ("permukaanSiap", BENAR_SALAH),
                ("perangkatKamera", _KAMERA_PERANGKAT),
                ("sesiKamera", _KAMERA_SESI),
                ("pembacaKamera", _PEMBACA_GAMBAR),
                ("teksturKamera", _TAMPILAN_TEKTUR),
                ("permukaanKamera", _PERMUKAAN),
                ("benangKamera", _BENANG_PENANGAN),
                ("penanganKamera", _PENANGAN),
                ("idKamera", TEKS_JAVA)):
            medan_statis.append(dex.Medan(
                kelas_rf, nama, jenis, statis_pribadi))
        for nama, proto, akses in (
                ("bukaKameraBelakang", (BILANGAN, []),
                 statis_umum),
                ("ambilFotoKamera", (KOSONG, []),
                 statis_pribadi),
                ("buatSesiKamera", (KOSONG, []),
                 statis_pribadi),
                ("saatPerangkatTerbuka",
                 (KOSONG, [_KAMERA_PERANGKAT]), statis_umum),
                ("saatPerangkatGagal", (KOSONG, []), statis_umum),
                ("saatSesiSiap", (KOSONG, [_KAMERA_SESI]),
                 statis_umum),
                ("saatSesiGagal", (KOSONG, []), statis_umum),
                ("saatFotoTersedia", (KOSONG, [_PEMBACA_GAMBAR]),
                 statis_umum),
                ("saatPermukaanSiap", (KOSONG, []), statis_umum),
                ("saatPermukaanHilang", (KOSONG, []),
                 statis_umum),
                ("tutupKamera", (KOSONG, []), statis_pribadi),
                ("tutupKameraInternal", (KOSONG, [BILANGAN]),
                 statis_pribadi),
                ("gagalKamera", (KOSONG, [TEKS_JAVA]),
                 statis_pribadi)):
            langsung.append(metode(kelas_rf, nama, proto, akses))
    if penyusun.ada_rf_rekam:
        for nama, jenis in (
                ("keadaanRekam", BILANGAN),
                ("perekamSuara", _PEREKAM),
                ("uriRekam", _URI),
                ("deskriptorRekam", _DESKRIPTOR_PARCEL)):
            medan_statis.append(dex.Medan(
                kelas_rf, nama, jenis, statis_pribadi))
        for nama, proto, akses in (
                ("mulaiRekamSuara", (BILANGAN, []), statis_umum),
                ("berhentiRekamSuara", (BILANGAN, []),
                 statis_umum),
                ("berhentiRekamJikaJalan", (KOSONG, []),
                 statis_pribadi),
                ("bersihkanPerekam", (KOSONG, []),
                 statis_pribadi),
                ("hapusEntriRekam", (KOSONG, []),
                 statis_pribadi)):
            langsung.append(metode(kelas_rf, nama, proto, akses))
    if penyusun.ada_rf_bluetooth:
        for nama, jenis in (
                ("adaptorBluetooth", _ADAPTOR_BLUETOOTH),
                ("penanggapBluetooth", _PENANGGAP_SIARAN),
                ("pindaiBluetooth", BENAR_SALAH)):
            medan_statis.append(dex.Medan(
                kelas_rf, nama, jenis, statis_pribadi))
        for nama, proto, akses in (
                ("hubungkanBluetooth", (BILANGAN, []),
                 statis_umum),
                ("berhentiPindaiBluetooth", (KOSONG, []),
                 statis_pribadi),
                ("saatBluetoothDitemukan", (KOSONG, [MAKSUD]),
                 statis_umum),
                ("saatPindaiSelesai", (KOSONG, []),
                 statis_umum)):
            langsung.append(metode(kelas_rf, nama, proto, akses))
    if penyusun.ada_rf_audio:
        for nama, jenis in [('uriLagu', 'Landroid/net/Uri;'), ('keadaanAudio', 'I'), ('mintaBerhenti', 'I'), ('modeAudio', 'I'), ('utasAudio', 'Ljava/lang/Thread;'), ('trekAudio', 'Landroid/media/AudioTrack;'), ('efekGlobal', 'Landroid/media/audiofx/DynamicsProcessing;'), ('pengaturanEq', '[F'), ('koefisienEq', '[F'), ('keadaanSaringan', '[F'), ('lajuSampel', 'I'), ('laguDipilih', 'I'), ('globalAktif', 'I'), ('dataPCM', '[B'), ('lajuPCM', 'I'), ('tulisPertama', 'I'), ('crashDiumumkan', 'I'), ('medanHitung', '[Ljava/lang/reflect/Field;'), ('milikMedan', '[I'), ('medanStatis', 'I'), ('versiTerakhir', 'I'), ('lajuTerakhir', 'I'), ('gagalPutaran', 'I'), ('pesanGagalPutaran', 'Ljava/lang/String;')]:
            # keadaanAudio dan mintaBerhenti ditulis
            # RfUtasAudio lintas kelas: wajib public,
            # private melempar IllegalAccessError.
            medan_statis.append(dex.Medan(
                kelas_rf, nama, jenis,
                statis_umum if nama in (
                    "keadaanAudio", "mintaBerhenti")
                else statis_pribadi))
        for nama, proto, akses in [('siapkanMedanHitung', ('V', []), 10), ('bacaMedanFloat', ('F', ['I', 'F']), 10), ('tulisMedanHitung', ('V', ['I', 'Ljava/lang/Object;']), 10), ('tandaiGagalPutaran', ('V', ['Ljava/lang/String;']), 10), ('sinkronStatusPutar', ('V', []), 10), ('segarkanStatusPutar', ('V', []), 9), ('tidurAudio', ('V', []), 10), ('bacaPengaturanEq', ('V', []), 10), ('hitungKoefisien', ('V', []), 10), ('saringBiquad', ('F', ['F', 'I', 'I']), 10), ('prosesSaluran', ('F', ['F', 'I']), 10), ('prosesPenampung', ('V', ['[S', 'I']), 10), ('pilihLagu', ('I', []), 9), ('saatHasilPilih', ('V', ['I', 'I', 'Landroid/content/Intent;']), 9), ('putarLagu', ('I', []), 9), ('putarNadaContoh', ('I', []), 9), ('jedaLagu', ('I', []), 9), ('lanjutLagu', ('I', []), 9), ('berhentiLagu', ('I', []), 9), ('buatTrek', ('Z', ['I']), 10), ('tutupTrek', ('V', []), 10), ('tungguJeda', ('I', []), 10), ('putarBerkas', ('V', []), 10), ('putarContoh', ('V', []), 10), ('jalankanAudio', ('V', []), 9), ('terapkanSuaraGlobal', ('I', []), 9), ('matikanSuaraGlobal', ('I', []), 9), ('putarPCM', ('I', ['[B', 'I']), 9), ('putarDataPCM', ('V', []), 10), ('tandaiTahap', ('V', ['Ljava/lang/String;']), 10), ('catatCrash', ('V', ['Ljava/lang/Throwable;']), 9), ('pasangPenangkapCrash', ('V', []), 10), ('umumkanCatatanCrash', ('V', []), 10), ('buatDecoder', ('Landroid/media/MediaCodec;', ['Ljava/lang/String;']), 10)]:
            langsung.append(metode(kelas_rf, nama, proto, akses))
    kelas_objek = dex.Kelas(
        kelas_rf, OBJEK_INDUK, AKSES_UMUM | AKSES_FINAL,
        langsung, [])
    kelas_objek.medan_statis = medan_statis
    p.tambah_kelas(kelas_objek)
    if penyusun.ada_rf_kamera:
        _rf_daftarkan_penanggap(
            penyusun, metode, "RfPenanggapPerangkat",
            _KAMERA_PENANGGAP_PERANGKAT, [
                ("onOpened", (KOSONG, [_KAMERA_PERANGKAT])),
                ("onDisconnected", (KOSONG, [_KAMERA_PERANGKAT])),
                ("onError",
                 (KOSONG, [_KAMERA_PERANGKAT, BILANGAN])),
            ])
        _rf_daftarkan_penanggap(
            penyusun, metode, "RfPenanggapSesi",
            _KAMERA_PENANGGAP_SESI, [
                ("onConfigured", (KOSONG, [_KAMERA_SESI])),
                ("onConfigureFailed", (KOSONG, [_KAMERA_SESI])),
            ])
        _rf_daftarkan_penanggap(
            penyusun, metode, "RfPendengarFoto", OBJEK_INDUK, [
                ("onImageAvailable",
                 (KOSONG, [_PEMBACA_GAMBAR])),
            ], antarmuka=[_PENDENGAR_GAMBAR])
        _rf_daftarkan_penanggap(
            penyusun, metode, "RfPendengarTekstur",
            OBJEK_INDUK, [
                ("onSurfaceTextureAvailable",
                 (KOSONG, [_TEKS_PERMUKAAN, BILANGAN,
                           BILANGAN])),
                ("onSurfaceTextureSizeChanged",
                 (KOSONG, [_TEKS_PERMUKAAN, BILANGAN,
                           BILANGAN])),
                ("onSurfaceTextureDestroyed",
                 (BENAR_SALAH, [_TEKS_PERMUKAAN])),
                ("onSurfaceTextureUpdated",
                 (KOSONG, [_TEKS_PERMUKAAN])),
            ], antarmuka=[_PENDENGAR_TEKTUR])
    if penyusun.ada_rf_bluetooth:
        _rf_daftarkan_penanggap(
            penyusun, metode, "RfPenanggapBluetooth",
            _PENANGGAP_SIARAN, [
                ("onReceive", (KOSONG, [KONTEKS, MAKSUD])),
            ])
    if penyusun.ada_rf_audio:
        _rf_daftarkan_penanggap(
            penyusun, metode, "RfUtasAudio", OBJEK_INDUK, [
                ("run", (KOSONG, [])),
                ("uncaughtException",
                 (KOSONG, ['Ljava/lang/Thread;',
                           'Ljava/lang/Throwable;'])),
            ], antarmuka=[PEKERJA,
                          'Ljava/lang/Thread$UncaughtExceptionHandler;'])


def _rf_daftarkan_penanggap(penyusun, metode, nama_kelas,
                            induk, daftar_maya, antarmuka=None):
    kelas = _rf_kelas(penyusun, nama_kelas)
    buat = metode(kelas, "<init>", (KOSONG, []),
                  AKSES_UMUM | AKSES_PEMBUAT)
    maya = [metode(kelas, nama, proto, AKSES_UMUM)
            for nama, proto in daftar_maya]
    penyusun.penulis.tambah_kelas(dex.Kelas(
        kelas, induk, AKSES_UMUM, [buat], maya,
        antarmuka=antarmuka or []))



class _RfEmit:
    """Perakit metode RuntimeFrasa dan penanggapnya."""

    def __init__(self, penyusun):
        self.penyusun = penyusun
        self.p = penyusun.penulis
        self.kelas_rf = penyusun.kelas_runtime
        self.r = None
        self.metode_kini = None
        self.jumlah_register = 0
        self.jumlah_masuk = 0
        self.jumlah_keluar = 0

    def mulai(self, kelas, nama, register, masuk, keluar):
        self.r = Perakit()
        self.metode_kini = self.penyusun.metode_runtime[
            (kelas, nama)]
        self.jumlah_register = register
        self.jumlah_masuk = masuk
        self.jumlah_keluar = keluar
        return self.r

    def selesai(self):
        self.metode_kini.kode = dex.Kode(
            self.jumlah_register, self.jumlah_masuk,
            self.jumlah_keluar, self.r.selesai(),
            coba=self.r.coba_terurai)

    def label(self):
        return self.r.label_baru()

    def tandai(self, label):
        self.r.tandai(label)

    def lompat(self, label):
        self.r.lompat(label)

    def lompat_nol(self, reg, label):
        self.r.lompat_jika_nol(0x38, reg, label)

    def lompat_tidak_nol(self, reg, label):
        self.r.lompat_jika_nol(0x39, reg, label)

    def lompat_jika(self, opcode, kiri, kanan, label):
        self.r.lompat_jika(opcode, kiri, kanan, label)

    def coba(self, akhir, tangkap):
        self.r.coba.append((self.r.letak, akhir, tangkap))

    def const(self, reg, nilai):
        self.r.const_bilangan(reg, nilai)

    def teks(self, reg, isi):
        self.r.const_teks(reg, self.p.indeks_string_dari(isi))

    def pindah(self, tujuan, asal, objek=False):
        self.r.pindah(tujuan, asal, objek=objek)

    def hasil(self, reg, objek=False):
        self.r.hasil_panggilan(reg, objek=objek)

    def hasil_lebar(self, reg):
        # move-result-wide, format 11x.
        self.r.mentah(struct.pack("<BB", 0x0B, reg))

    def kembali(self, reg=None, objek=False):
        self.r.kembali(reg, objek=objek)

    def panggil(self, opcode, kelas, nama, proto, register,
                hasil=None, objek=False):
        # Jumlah register invoke 35c adalah kata register:
        # argumen lebar J/D menempati dua register berurutan,
        # jadi daftar register diperluas reg, reg+1.
        masukan = proto[1]
        geser = len(register) - len(masukan)
        assert geser in (0, 1), (kelas, nama, register, proto)
        luas = list(register[:geser])
        for jenis, reg in zip(masukan, register[geser:]):
            luas.append(reg)
            if jenis in ("J", "D"):
                luas.append(reg + 1)
        self.r.panggil(
            opcode,
            self.p.indeks_metode_dari(kelas, nama, proto),
            luas)
        if hasil is not None:
            if proto[0] in ("J", "D"):
                self.hasil_lebar(hasil)
            else:
                self.hasil(hasil, objek=objek)

    def virtual(self, kelas, nama, proto, register,
                hasil=None, objek=False):
        self.panggil(0x6E, kelas, nama, proto, register,
                     hasil, objek)

    def langsung(self, kelas, nama, proto, register,
                 hasil=None, objek=False):
        self.panggil(0x70, kelas, nama, proto, register,
                     hasil, objek)

    def statis(self, kelas, nama, proto, register,
               hasil=None, objek=False):
        self.panggil(0x71, kelas, nama, proto, register,
                     hasil, objek)

    def super(self, kelas, nama, proto, register):
        self.panggil(0x6F, kelas, nama, proto, register)

    def antarmuka(self, kelas, nama, proto, register,
                  hasil=None, objek=False):
        self.panggil(0x72, kelas, nama, proto, register,
                     hasil, objek)

    def sendiri(self, nama, proto, register, hasil=None,
                objek=False):
        self.statis(self.kelas_rf, nama, proto, register,
                    hasil, objek)

    def umumkan(self, isi):
        # Pengumuman tepat sekali; register gores v9.
        self.teks(9, isi)
        self.sendiri("umumkan", (KOSONG, [TEKS_JAVA]), [9])

    def umumkan_reg(self, reg):
        self.sendiri("umumkan", (KOSONG, [TEKS_JAVA]), [reg])

    def ambil(self, reg, nama, jenis):
        opcode = 0x60 if jenis in (BILANGAN, BENAR_SALAH) \
            else 0x62
        self.r.mentah(struct.pack(
            "<BBH", opcode, reg,
            self.p.indeks_medan_dari(
                self.kelas_rf, nama, jenis)))

    def simpan(self, reg, nama, jenis):
        opcode = 0x67 if jenis in (BILANGAN, BENAR_SALAH) \
            else 0x69
        self.r.mentah(struct.pack(
            "<BBH", opcode, reg,
            self.p.indeks_medan_dari(
                self.kelas_rf, nama, jenis)))

    def ambil_luar(self, reg, kelas, nama, jenis):
        opcode = 0x60 if jenis in (BILANGAN, BENAR_SALAH) \
            else 0x62
        self.r.mentah(struct.pack(
            "<BBH", opcode, reg,
            self.p.indeks_medan_dari(kelas, nama, jenis)))

    def buat(self, reg, kelas):
        self.r.buat_objek(reg, self.p.indeks_tipe_dari(kelas))

    def cek(self, reg, kelas):
        self.r.cek_jenis(reg, self.p.indeks_tipe_dari(kelas))

    def contoh(self, tujuan, asal, kelas):
        self.r.contoh_dari(
            tujuan, asal, self.p.indeks_tipe_dari(kelas))

    def tangkap(self, reg):
        self.r.pindah_pengecualian(reg)

    def hitung(self, opcode, tujuan, kiri, kanan):
        self.r.hitung(opcode, tujuan, kiri, kanan)

    def sdk_kurang(self, batas, label):
        # Lompat label bila SDK_INT < batas; v0 sdk, v1 batas
        # kecuali pemanggil memakai register lain yang disebut.
        self.ambil_luar(0, VERSI_ANDROID, "SDK_INT", BILANGAN)
        self.const(1, batas)
        self.lompat_jika(0x34, 0, 1, label)


def _isi_hasil_pilih(penyusun):
    p = penyusun.penulis
    r = Perakit()
    r.panggil(0x6F, p.indeks_metode_dari(
        AKTIVITAS, "onActivityResult",
        (KOSONG, [BILANGAN, BILANGAN, MAKSUD])), [3, 4, 5, 6])
    akhir = r.label_baru()
    tangkap = r.label_baru()
    r.coba.append((r.letak, akhir, tangkap))
    r.panggil(0x71, p.indeks_metode_dari(
        penyusun.kelas_runtime, "pasangKonteks",
        (KOSONG, [KONTEKS])), [3])
    r.panggil(0x71, p.indeks_metode_dari(
        penyusun.kelas_runtime, "saatHasilPilih",
        (KOSONG, [BILANGAN, BILANGAN, MAKSUD])), [4, 5, 6])
    selesai = r.label_baru()
    r.tandai(akhir)
    r.lompat(selesai)
    r.tandai(tangkap)
    r.pindah_pengecualian(0)
    # Tanpa catatCrash: penangkap galat tidak boleh
    # memanggil diagnostik yang bisa gagal lagi.
    r.panggil(0x6E, p.indeks_metode_dari(
        'Ljava/lang/Object;', "getClass",
        ('Ljava/lang/Class;', [])), [0])
    r.hasil_panggilan(1, objek=True)
    r.panggil(0x6E, p.indeks_metode_dari(
        'Ljava/lang/Class;', "getName",
        (TEKS_JAVA, [])), [1])
    r.hasil_panggilan(1, objek=True)
    r.const_teks(2, p.indeks_string_dari(
        'Hasil pilihan lagu gagal. Galat '))
    r.panggil(0x6E, p.indeks_metode_dari(
        TEKS_JAVA, "concat", (TEKS_JAVA, [TEKS_JAVA])), [2, 1])
    r.hasil_panggilan(2, objek=True)
    r.panggil(0x71, p.indeks_metode_dari(
        penyusun.kelas_runtime, "umumkan",
        (KOSONG, [TEKS_JAVA])), [2])
    r.tandai(selesai)
    r.kembali()
    penyusun.metode["onActivityResult"].kode = dex.Kode(
        7, 4, 4, r.selesai(), coba=r.coba_terurai)


def _isi_siklus_runtime(penyusun):
    # onResume LayarUtama: super dulu, lalu pasang konteks
    # layar yang di depan untuk pengumuman dan baca
    # pengaturan. Konteks layar depan BUKAN sinyal
    # berhenti: akar v1.0.20, tungguJeda memeriksa
    # isFinishing konteks menu yang baru finish sebelum
    # Beranda onResume, lagu sunyi status tetap memutar.
    # Pemeriksaan itu dihapus; sinyal berhenti hanya
    # mintaBerhenti dari berhentiLagu. Model cermin satu
    # Activity, jadi di sini cukup pasangKonteks(this).
    # onPause/onDestroy LayarUtama: super dulu, lalu
    # RuntimeFrasa.tutupSemua() supaya kamera, rekaman, dan
    # pencarian bluetooth tidak bocor saat layar berhenti.
    # berhentiLagu hanya onDestroy layar utama ini, dan
    # hanya bila isFinishing dan bukan
    # isChangingConfigurations: rotasi atau sistem
    # menghancurkan layar di latar bukan perintah berhenti,
    # lagu wajib selamat dan status disegarkan onResume
    # layar baru dari keadaanAudio nyata. Di penyusun
    # onDestroy layar menu TIDAK boleh berhentiLagu:
    # itulah akar lagu mati sesudah keluar menu
    # Equalizer/Crossover/Preset v1.0.19, status badan
    # tetap Lagu diputar tetapi audio mati.
    # onResume menyegarkan status/label badan dari
    # keadaanAudio nyata lalu tampilan, supaya lagu yang
    # selesai atau gagal selagi di menu tidak meninggalkan
    # status Lagu diputar dan tombol Berhenti basi.
    p = penyusun.penulis
    r = Perakit()
    r.panggil(0x6F, p.indeks_metode_dari(
        AKTIVITAS, "onResume", (KOSONG, [])), [1])
    r.panggil(0x71, p.indeks_metode_dari(
        penyusun.kelas_runtime, "pasangKonteks",
        (KOSONG, [KONTEKS])), [1])
    if penyusun.ada_rf_audio:
        r.panggil(0x71, p.indeks_metode_dari(
            penyusun.kelas_runtime, "segarkanStatusPutar",
            (KOSONG, [])), [])
    if "segarkanTampilan" in penyusun.metode:
        r.panggil(0x70, p.indeks_metode_dari(
            penyusun.nama_kelas, "segarkanTampilan",
            (KOSONG, [])), [1])
    r.kembali()
    penyusun.metode["onResume"].kode = dex.Kode(
        2, 1, 1, r.selesai())
    for nama in ("onPause", "onDestroy"):
        r = Perakit()
        r.panggil(0x6F, p.indeks_metode_dari(
            AKTIVITAS, nama, (KOSONG, [])), [1])
        r.panggil(0x71, p.indeks_metode_dari(
            penyusun.kelas_runtime, "tutupSemua",
            (KOSONG, [])), [])
        if nama == "onDestroy" and penyusun.ada_rf_audio:
            # Hanya finish sungguhan yang menghentikan:
            # rotasi (isChangingConfigurations) dan
            # penghancuran latar oleh sistem membiarkan
            # lagu berbunyi. onPause sengaja tidak,
            # pemilih lagu dan layar mati tidak memutus lagu.
            lewati = r.label_baru()
            r.panggil(0x6E, p.indeks_metode_dari(
                AKTIVITAS, "isFinishing",
                (BENAR_SALAH, [])), [1])
            r.hasil_panggilan(0)
            r.lompat_jika_nol(0x38, 0, lewati)
            r.panggil(0x6E, p.indeks_metode_dari(
                AKTIVITAS, "isChangingConfigurations",
                (BENAR_SALAH, [])), [1])
            r.hasil_panggilan(0)
            r.lompat_jika_nol(0x39, 0, lewati)
            r.panggil(0x71, p.indeks_metode_dari(
                penyusun.kelas_runtime, "berhentiLagu",
                (BILANGAN, [])), [])
            r.tandai(lewati)
        r.kembali()
        penyusun.metode[nama].kode = dex.Kode(
            2, 1, 1, r.selesai())
    if penyusun.ada_rf_pilih:
        _isi_hasil_pilih(penyusun)


def _rf_isi_dasar(e):
    penyusun = e.penyusun
    kelas = e.kelas_rf
    # <init>
    e.mulai(kelas, "<init>", 1, 1, 1)
    e.langsung(OBJEK_INDUK, "<init>", (KOSONG, []), [0])
    e.kembali()
    e.selesai()
    # pasangKonteks: konteks Activity dari pintu pemanggil,
    # disimpan supaya penanggap latar tetap punya konteks.
    e.mulai(kelas, "pasangKonteks", 2, 1, 1)
    e.simpan(1, "konteks", KONTEKS)
    e.kembali()
    e.selesai()
    # umumkan: Toast tepat sekali; gagal dari utas latar
    # ditelan supaya penanggap kamera tidak runtuh karenanya.
    e.mulai(kelas, "umumkan", 3, 1, 3)
    akhir = e.label()
    tangkap = e.label()
    selesai = e.label()
    e.coba(akhir, tangkap)
    e.ambil(0, "konteks", KONTEKS)
    e.lompat_nol(0, selesai)
    e.const(1, 0)
    e.statis(TOAST, "makeText",
             (TOAST, [KONTEKS, RANGKAIAN, BILANGAN]),
             [0, 2, 1], hasil=0, objek=True)
    e.virtual(TOAST, "show", (KOSONG, []), [0])
    e.tandai(akhir)
    e.lompat(selesai)
    e.tandai(tangkap)
    e.tangkap(0)
    e.tandai(selesai)
    e.kembali()
    e.selesai()
    # izinDiberikan: di bawah Android 6 izin pasang berlaku;
    # konteks kosong berarti tidak diberikan.
    e.mulai(kelas, "izinDiberikan", 4, 1, 2)
    diberi = e.label()
    tolak = e.label()
    e.sdk_kurang(23, diberi)
    e.ambil(2, "konteks", KONTEKS)
    e.lompat_nol(2, tolak)
    e.virtual(KONTEKS, "checkSelfPermission",
              (BILANGAN, [TEKS_JAVA]), [2, 3], hasil=0)
    e.lompat_nol(0, diberi)
    e.tandai(tolak)
    e.const(0, 0)
    e.kembali(0)
    e.tandai(diberi)
    e.const(0, 1)
    e.kembali(0)
    e.selesai()
    # ambilKonteks
    e.mulai(kelas, "ambilKonteks", 2, 0, 1)
    kosong = e.label()
    e.ambil(0, "konteks", KONTEKS)
    e.lompat_nol(0, kosong)
    e.const(0, 1)
    e.kembali(0)
    e.tandai(kosong)
    e.const(0, 0)
    e.kembali(0)
    e.selesai()
    # tutupSemua: hanya penutup kelompok yang dipakai.
    e.mulai(kelas, "tutupSemua", 1, 0, 1)
    if penyusun.ada_rf_kamera:
        e.sendiri("tutupKamera", (KOSONG, []), [])
    if penyusun.ada_rf_rekam:
        e.sendiri("berhentiRekamJikaJalan", (KOSONG, []), [])
    if penyusun.ada_rf_bluetooth:
        e.sendiri("berhentiPindaiBluetooth", (KOSONG, []), [])
    e.kembali()
    e.selesai()



def _rf_isi_kamera(e):
    kelas = e.kelas_rf
    # bukaKameraBelakang: izin dicek sebelum pengumuman
    # membuka dan sebelum openCamera. Keadaan pratinjau
    # berarti ketukan yang sama mengambil foto.
    e.mulai(kelas, "bukaKameraBelakang", 12, 0, 5)
    ada_konteks = e.label()
    ada_izin = e.label()
    ambil_foto = e.label()
    sedang_foto = e.label()
    sedang_buka = e.label()
    buka = e.label()
    tidak_tersedia = e.label()
    akhir_coba = e.label()
    tangkap = e.label()
    e.sendiri("ambilKonteks", (BENAR_SALAH, []), [], hasil=0)
    e.lompat_tidak_nol(0, ada_konteks)
    e.const(0, 0)
    e.kembali(0)
    e.tandai(ada_konteks)
    e.teks(9, "android.permission.CAMERA")
    e.sendiri("izinDiberikan", (BENAR_SALAH, [TEKS_JAVA]),
              [9], hasil=0)
    e.lompat_tidak_nol(0, ada_izin)
    e.umumkan("Izin kamera belum diberikan. Kamera tidak "
              "dibuka.")
    e.const(0, 0)
    e.kembali(0)
    e.tandai(ada_izin)
    e.ambil(0, "keadaanKamera", BILANGAN)
    e.const(1, 2)
    e.lompat_jika(0x32, 0, 1, ambil_foto)
    e.const(1, 3)
    e.lompat_jika(0x32, 0, 1, sedang_foto)
    e.const(1, 0)
    e.lompat_jika(0x33, 0, 1, sedang_buka)
    e.lompat(buka)
    e.tandai(ambil_foto)
    e.sendiri("ambilFotoKamera", (KOSONG, []), [])
    e.const(0, 1)
    e.kembali(0)
    e.tandai(sedang_foto)
    e.umumkan("Kamera sedang mengambil foto. Tunggu "
              "sebentar.")
    e.const(0, 1)
    e.kembali(0)
    e.tandai(sedang_buka)
    e.umumkan("Kamera sedang dibuka. Tunggu sampai siap.")
    e.const(0, 1)
    e.kembali(0)
    e.tandai(buka)
    e.coba(akhir_coba, tangkap)
    e.umumkan("Membuka kamera belakang.")
    e.ambil(0, "konteks", KONTEKS)
    e.teks(9, "camera")
    e.virtual(KONTEKS, "getSystemService", (OBJEK, [TEKS_JAVA]),
              [0, 9], hasil=2, objek=True)
    e.lompat_nol(2, tidak_tersedia)
    e.cek(2, _KAMERA_MANAJER)
    e.virtual(_KAMERA_MANAJER, "getCameraIdList",
              ("[Ljava/lang/String;", []), [2], hasil=3,
              objek=True)
    e.lompat_nol(3, tidak_tersedia)
    e.r.panjang_larik(4, 3)
    e.lompat_nol(4, tidak_tersedia)
    e.const(5, 0)
    e.simpan(5, "idKamera", TEKS_JAVA)
    e.const(4, 0)
    # Pilih LENS_FACING_BACK bernilai 1; cadangan id pertama.
    awal_pilih = e.label()
    berikut_pilih = e.label()
    selesai_pilih = e.label()
    bukan_pertama = e.label()
    e.tandai(awal_pilih)
    e.r.panjang_larik(1, 3)
    e.lompat_jika(0x35, 4, 1, selesai_pilih)
    e.r.ambil_larik_objek(5, 3, 4)
    e.lompat_tidak_nol(4, bukan_pertama)
    e.simpan(5, "idKamera", TEKS_JAVA)
    e.tandai(bukan_pertama)
    e.virtual(_KAMERA_MANAJER, "getCameraCharacteristics",
              (_KAMERA_CIRI, [TEKS_JAVA]), [2, 5], hasil=6,
              objek=True)
    e.ambil_luar(7, _KAMERA_CIRI, "LENS_FACING",
                 _KAMERA_KUNCI_CIRI)
    e.virtual(_KAMERA_CIRI, "get",
              (OBJEK, [_KAMERA_KUNCI_CIRI]), [6, 7], hasil=7,
              objek=True)
    e.lompat_nol(7, berikut_pilih)
    e.cek(7, BILANGAN_JAVA)
    e.virtual(BILANGAN_JAVA, "intValue", (BILANGAN, []), [7],
              hasil=7)
    e.const(1, 1)
    e.lompat_jika(0x33, 7, 1, berikut_pilih)
    e.simpan(5, "idKamera", TEKS_JAVA)
    e.lompat(selesai_pilih)
    e.tandai(berikut_pilih)
    e.const(1, 1)
    e.hitung(0x90, 4, 4, 1)
    e.lompat(awal_pilih)
    e.tandai(selesai_pilih)
    e.ambil(5, "idKamera", TEKS_JAVA)
    e.lompat_nol(5, tidak_tersedia)
    # Benang penangan, ImageReader JPEG 1920x1440 format
    # 256, TextureView pratinjau tidak fokus tanpa label
    # dobel, lalu openCamera.
    e.buat(10, _BENANG_PENANGAN)
    e.teks(9, "PLA Kamera")
    e.langsung(_BENANG_PENANGAN, "<init>",
               (KOSONG, [TEKS_JAVA]), [10, 9])
    e.simpan(10, "benangKamera", _BENANG_PENANGAN)
    e.virtual(UTAS, "start", (KOSONG, []), [10])
    e.virtual(_BENANG_PENANGAN, "getLooper",
              (_PENGULANG, []), [10], hasil=11, objek=True)
    e.buat(10, _PENANGAN)
    e.langsung(_PENANGAN, "<init>", (KOSONG, [_PENGULANG]),
               [10, 11])
    e.simpan(10, "penanganKamera", _PENANGAN)
    e.const(4, 1920)
    e.const(5, 1440)
    e.const(6, 256)
    e.const(7, 2)
    e.statis(_PEMBACA_GAMBAR, "newInstance",
             (_PEMBACA_GAMBAR,
              [BILANGAN, BILANGAN, BILANGAN, BILANGAN]),
             [4, 5, 6, 7], hasil=11, objek=True)
    e.simpan(11, "pembacaKamera", _PEMBACA_GAMBAR)
    kelas_foto = _rf_kelas(e.penyusun, "RfPendengarFoto")
    e.buat(10, kelas_foto)
    e.langsung(kelas_foto, "<init>", (KOSONG, []), [10])
    e.ambil(9, "penanganKamera", _PENANGAN)
    e.virtual(_PEMBACA_GAMBAR, "setOnImageAvailableListener",
              (KOSONG, [_PENDENGAR_GAMBAR, _PENANGAN]),
              [11, 10, 9])
    e.ambil(0, "konteks", KONTEKS)
    e.buat(10, _TAMPILAN_TEKTUR)
    e.langsung(_TAMPILAN_TEKTUR, "<init>", (KOSONG, [KONTEKS]),
               [10, 0])
    e.simpan(10, "teksturKamera", _TAMPILAN_TEKTUR)
    e.const(1, 0)
    e.virtual(TAMPILAN, "setFocusable", (KOSONG, [BENAR_SALAH]),
              [10, 1])
    kelas_tekstur = _rf_kelas(e.penyusun, "RfPendengarTekstur")
    e.buat(11, kelas_tekstur)
    e.langsung(kelas_tekstur, "<init>", (KOSONG, []), [11])
    e.virtual(_TAMPILAN_TEKTUR, "setSurfaceTextureListener",
              (KOSONG, [_PENDENGAR_TEKTUR]), [10, 11])
    e.buat(11, _TATA_LETAK)
    e.const(4, -1)
    e.const(5, 720)
    e.langsung(_TATA_LETAK, "<init>",
               (KOSONG, [BILANGAN, BILANGAN]), [11, 4, 5])
    e.virtual(TAMPILAN, "setLayoutParams",
              (KOSONG, [_TATA_LETAK]), [10, 11])
    lewati_tampil = e.label()
    e.ambil(0, "konteks", KONTEKS)
    e.contoh(1, 0, AKTIVITAS)
    e.lompat_nol(1, lewati_tampil)
    e.cek(0, AKTIVITAS)
    e.const(1, 16908290)
    e.virtual(AKTIVITAS, "findViewById",
              (TAMPILAN, [BILANGAN]), [0, 1], hasil=11,
              objek=True)
    e.lompat_nol(11, lewati_tampil)
    e.cek(11, GRUP_TAMPILAN)
    e.virtual(GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN]),
              [11, 10])
    e.tandai(lewati_tampil)
    e.const(0, 5)
    e.simpan(0, "keadaanKamera", BILANGAN)
    e.virtual(_TAMPILAN_TEKTUR, "isAvailable",
              (BENAR_SALAH, []), [10], hasil=0)
    e.simpan(0, "permukaanSiap", BENAR_SALAH)
    kelas_perangkat = _rf_kelas(
        e.penyusun, "RfPenanggapPerangkat")
    e.buat(11, kelas_perangkat)
    e.langsung(kelas_perangkat, "<init>", (KOSONG, []), [11])
    e.ambil(9, "penanganKamera", _PENANGAN)
    e.ambil(5, "idKamera", TEKS_JAVA)
    e.virtual(_KAMERA_MANAJER, "openCamera",
              (KOSONG, [TEKS_JAVA, _KAMERA_PENANGGAP_PERANGKAT,
                        _PENANGAN]),
              [2, 5, 11, 9])
    e.tandai(akhir_coba)
    e.const(0, 1)
    e.kembali(0)
    e.tandai(tangkap)
    e.tangkap(0)
    e.teks(9, "Kamera gagal dibuka. Tutup kamera, lalu coba "
              "lagi.")
    e.sendiri("gagalKamera", (KOSONG, [TEKS_JAVA]), [9])
    e.const(0, 0)
    e.kembali(0)
    e.tandai(tidak_tersedia)
    e.umumkan("Kamera tidak tersedia di perangkat ini.")
    e.const(0, 0)
    e.kembali(0)
    e.selesai()

    # ambilFotoKamera: pengumuman Mengambil foto tepat
    # sekali sebelum capture TEMPLATE_STILL_CAPTURE 2.
    e.mulai(kelas, "ambilFotoKamera", 10, 0, 4)
    belum_siap = e.label()
    akhir = e.label()
    tangkap = e.label()
    e.ambil(0, "keadaanKamera", BILANGAN)
    e.const(1, 2)
    e.lompat_jika(0x33, 0, 1, belum_siap)
    e.ambil(2, "sesiKamera", _KAMERA_SESI)
    e.lompat_nol(2, belum_siap)
    e.ambil(3, "perangkatKamera", _KAMERA_PERANGKAT)
    e.lompat_nol(3, belum_siap)
    e.coba(akhir, tangkap)
    e.umumkan("Mengambil foto.")
    e.const(0, 3)
    e.simpan(0, "keadaanKamera", BILANGAN)
    e.const(4, 2)
    e.virtual(_KAMERA_PERANGKAT, "createCaptureRequest",
              (_KAMERA_PEMBANGUN, [BILANGAN]), [3, 4], hasil=5,
              objek=True)
    e.ambil(6, "pembacaKamera", _PEMBACA_GAMBAR)
    e.virtual(_PEMBACA_GAMBAR, "getSurface",
              (_PERMUKAAN, []), [6], hasil=6, objek=True)
    e.virtual(_KAMERA_PEMBANGUN, "addTarget",
              (KOSONG, [_PERMUKAAN]), [5, 6])
    e.virtual(_KAMERA_PEMBANGUN, "build",
              (_KAMERA_PERMINTAAN, []), [5], hasil=5,
              objek=True)
    e.const(7, 0)
    e.ambil(9, "penanganKamera", _PENANGAN)
    e.virtual(_KAMERA_SESI, "capture",
              (BILANGAN,
               [_KAMERA_PERMINTAAN,
                "Landroid/hardware/camera2/"
                "CameraCaptureSession$CaptureCallback;",
                _PENANGAN]),
              [2, 5, 7, 9], hasil=0)
    e.tandai(akhir)
    e.kembali()
    e.tandai(tangkap)
    e.tangkap(0)
    e.const(0, 2)
    e.simpan(0, "keadaanKamera", BILANGAN)
    e.umumkan("Foto gagal diambil. Coba lagi.")
    e.kembali()
    e.tandai(belum_siap)
    e.umumkan("Kamera belum siap. Tunggu sampai pratinjau "
              "tampil.")
    e.kembali()
    e.selesai()

    # buatSesiKamera: permukaan pratinjau 1280x720 dan
    # permukaan ImageReader dalam satu sesi tangkap.
    e.mulai(kelas, "buatSesiKamera", 12, 0, 4)
    lewati = e.label()
    akhir = e.label()
    tangkap = e.label()
    e.ambil(2, "perangkatKamera", _KAMERA_PERANGKAT)
    e.lompat_nol(2, lewati)
    e.ambil(3, "teksturKamera", _TAMPILAN_TEKTUR)
    e.lompat_nol(3, lewati)
    e.virtual(_TAMPILAN_TEKTUR, "isAvailable",
              (BENAR_SALAH, []), [3], hasil=0)
    e.lompat_nol(0, lewati)
    e.virtual(_TAMPILAN_TEKTUR, "getSurfaceTexture",
              (_TEKS_PERMUKAAN, []), [3], hasil=4, objek=True)
    e.lompat_nol(4, lewati)
    e.const(5, 1280)
    e.const(6, 720)
    e.virtual(_TEKS_PERMUKAAN, "setDefaultBufferSize",
              (KOSONG, [BILANGAN, BILANGAN]), [4, 5, 6])
    e.buat(7, _PERMUKAAN)
    e.langsung(_PERMUKAAN, "<init>",
               (KOSONG, [_TEKS_PERMUKAAN]), [7, 4])
    e.simpan(7, "permukaanKamera", _PERMUKAAN)
    e.coba(akhir, tangkap)
    e.buat(3, DAFTAR_JAVA)
    e.langsung(DAFTAR_JAVA, "<init>", (KOSONG, []), [3])
    e.virtual(DAFTAR_JAVA, "add", (BENAR_SALAH, [OBJEK]),
              [3, 7], hasil=0)
    e.ambil(4, "pembacaKamera", _PEMBACA_GAMBAR)
    e.virtual(_PEMBACA_GAMBAR, "getSurface",
              (_PERMUKAAN, []), [4], hasil=4, objek=True)
    e.virtual(DAFTAR_JAVA, "add", (BENAR_SALAH, [OBJEK]),
              [3, 4], hasil=0)
    kelas_sesi = _rf_kelas(e.penyusun, "RfPenanggapSesi")
    e.buat(5, kelas_sesi)
    e.langsung(kelas_sesi, "<init>", (KOSONG, []), [5])
    e.ambil(9, "penanganKamera", _PENANGAN)
    e.virtual(_KAMERA_PERANGKAT, "createCaptureSession",
              (KOSONG, [DAFTAR_JAVA_UMUM,
                        _KAMERA_PENANGGAP_SESI, _PENANGAN]),
              [2, 3, 5, 9])
    e.tandai(akhir)
    e.kembali()
    e.tandai(tangkap)
    e.tangkap(0)
    e.teks(9, "Kamera gagal membuat sesi pratinjau. Tutup "
              "kamera, lalu coba lagi.")
    e.sendiri("gagalKamera", (KOSONG, [TEKS_JAVA]), [9])
    e.kembali()
    e.tandai(lewati)
    e.kembali()
    e.selesai()

    # saatPerangkatTerbuka / Gagal
    e.mulai(kelas, "saatPerangkatTerbuka", 4, 1, 1)
    lewati = e.label()
    e.simpan(3, "perangkatKamera", _KAMERA_PERANGKAT)
    e.ambil(0, "permukaanSiap", BENAR_SALAH)
    e.lompat_nol(0, lewati)
    e.sendiri("buatSesiKamera", (KOSONG, []), [])
    e.tandai(lewati)
    e.kembali()
    e.selesai()
    e.mulai(kelas, "saatPerangkatGagal", 2, 0, 1)
    e.teks(0, "Kamera terputus atau gagal. Tutup kamera, "
              "lalu coba lagi.")
    e.sendiri("gagalKamera", (KOSONG, [TEKS_JAVA]), [0])
    e.kembali()
    e.selesai()

    # saatSesiSiap: pratinjau TEMPLATE_PREVIEW 1, fokus
    # otomatis berkelanjutan CONTROL_AF_MODE 4, siap
    # diumumkan tepat sekali.
    e.mulai(kelas, "saatSesiSiap", 12, 1, 4)
    gagal = e.label()
    akhir = e.label()
    tangkap = e.label()
    e.pindah(2, 11, objek=True)
    e.simpan(2, "sesiKamera", _KAMERA_SESI)
    e.ambil(3, "perangkatKamera", _KAMERA_PERANGKAT)
    e.lompat_nol(3, gagal)
    e.coba(akhir, tangkap)
    e.const(4, 1)
    e.virtual(_KAMERA_PERANGKAT, "createCaptureRequest",
              (_KAMERA_PEMBANGUN, [BILANGAN]), [3, 4], hasil=5,
              objek=True)
    e.ambil(6, "permukaanKamera", _PERMUKAAN)
    e.virtual(_KAMERA_PEMBANGUN, "addTarget",
              (KOSONG, [_PERMUKAAN]), [5, 6])
    e.ambil_luar(7, _KAMERA_PERMINTAAN, "CONTROL_AF_MODE",
                 _KAMERA_KUNCI_PERMINTAAN)
    e.const(6, 4)
    e.statis(BILANGAN_JAVA, "valueOf",
             (BILANGAN_JAVA, [BILANGAN]), [6], hasil=6,
             objek=True)
    e.virtual(_KAMERA_PEMBANGUN, "set",
              (KOSONG, [_KAMERA_KUNCI_PERMINTAAN, OBJEK]),
              [5, 7, 6])
    e.virtual(_KAMERA_PEMBANGUN, "build",
              (_KAMERA_PERMINTAAN, []), [5], hasil=5,
              objek=True)
    e.const(7, 0)
    e.ambil(9, "penanganKamera", _PENANGAN)
    e.virtual(_KAMERA_SESI, "setRepeatingRequest",
              (BILANGAN,
               [_KAMERA_PERMINTAAN,
                "Landroid/hardware/camera2/"
                "CameraCaptureSession$CaptureCallback;",
                _PENANGAN]),
              [2, 5, 7, 9], hasil=0)
    e.const(0, 2)
    e.simpan(0, "keadaanKamera", BILANGAN)
    e.umumkan("Kamera belakang siap. Ketuk tombol yang sama "
              "untuk mengambil foto.")
    e.tandai(akhir)
    e.kembali()
    e.tandai(tangkap)
    e.tangkap(0)
    e.teks(9, "Pratinjau kamera gagal dimulai. Tutup kamera, "
              "lalu coba lagi.")
    e.sendiri("gagalKamera", (KOSONG, [TEKS_JAVA]), [9])
    e.kembali()
    e.tandai(gagal)
    e.teks(9, "Pratinjau kamera gagal dimulai. Tutup kamera, "
              "lalu coba lagi.")
    e.sendiri("gagalKamera", (KOSONG, [TEKS_JAVA]), [9])
    e.kembali()
    e.selesai()
    e.mulai(kelas, "saatSesiGagal", 2, 0, 1)
    e.teks(0, "Sesi kamera gagal dibuat. Tutup kamera, lalu "
              "coba lagi.")
    e.sendiri("gagalKamera", (KOSONG, [TEKS_JAVA]), [0])
    e.kembali()
    e.selesai()

    # saatPermukaanSiap / Hilang
    e.mulai(kelas, "saatPermukaanSiap", 3, 0, 1)
    lewati = e.label()
    e.const(0, 1)
    e.simpan(0, "permukaanSiap", BENAR_SALAH)
    e.ambil(1, "perangkatKamera", _KAMERA_PERANGKAT)
    e.lompat_nol(1, lewati)
    e.sendiri("buatSesiKamera", (KOSONG, []), [])
    e.tandai(lewati)
    e.kembali()
    e.selesai()
    e.mulai(kelas, "saatPermukaanHilang", 6, 0, 1)
    lewati_sesi = e.label()
    akhir = e.label()
    tangkap = e.label()
    e.const(0, 0)
    e.simpan(0, "permukaanSiap", BENAR_SALAH)
    e.ambil(1, "sesiKamera", _KAMERA_SESI)
    e.lompat_nol(1, lewati_sesi)
    e.coba(akhir, tangkap)
    e.virtual(_KAMERA_SESI, "close", (KOSONG, []), [1])
    e.tandai(akhir)
    e.lompat(lewati_sesi)
    e.tandai(tangkap)
    e.tangkap(0)
    e.tandai(lewati_sesi)
    e.const(0, 0)
    e.simpan(0, "sesiKamera", _KAMERA_SESI)
    e.ambil(1, "perangkatKamera", _KAMERA_PERANGKAT)
    kosong = e.label()
    selesai = e.label()
    e.lompat_nol(1, kosong)
    e.const(0, 5)
    e.lompat(selesai)
    e.tandai(kosong)
    e.const(0, 0)
    e.tandai(selesai)
    e.simpan(0, "keadaanKamera", BILANGAN)
    e.kembali()
    e.selesai()

    # saatFotoTersedia: JPEG disimpan MediaStore ke
    # Pictures/PLA Mata Netra API 29 ke atas, is_pending
    # 1 lalu 0.
    e.mulai(kelas, "saatFotoTersedia", 14, 1, 5)
    kosong = e.label()
    akhir = e.label()
    tangkap = e.label()
    sdk_lama = e.label()
    tulis = e.label()
    uri_kosong = e.label()
    e.coba(akhir, tangkap)
    e.virtual(_PEMBACA_GAMBAR, "acquireNextImage",
              (_GAMBAR, []), [13], hasil=2, objek=True)
    e.lompat_nol(2, kosong)
    e.virtual(_GAMBAR, "getPlanes",
              ("[Landroid/media/Image$Plane;", []), [2],
              hasil=3, objek=True)
    e.const(12, 0)
    e.r.ambil_larik_objek(3, 3, 12)
    e.virtual(_BIDANG_GAMBAR, "getBuffer",
              (_PENYANGGA_BYTE, []), [3], hasil=4, objek=True)
    e.virtual(_PENYANGGA_BYTE, "remaining", (BILANGAN, []),
              [4], hasil=12)
    e.r.buat_larik(5, 12, e.p.indeks_tipe_dari(LARIK_BYTE))
    e.virtual(_PENYANGGA_BYTE, "get",
              (_PENYANGGA_BYTE, [LARIK_BYTE]), [4, 5], hasil=4,
              objek=True)
    e.virtual(_GAMBAR, "close", (KOSONG, []), [2])
    e.const(2, 0)
    e.buat(7, PEMBANGUN_TEKS)
    e.langsung(PEMBANGUN_TEKS, "<init>", (KOSONG, []), [7])
    e.teks(10, "PLA-Mata-Netra-")
    e.virtual(PEMBANGUN_TEKS, "append",
              (PEMBANGUN_TEKS, [TEKS_JAVA]), [7, 10], hasil=7,
              objek=True)
    e.statis(SISTEM, "currentTimeMillis", (PANJANG_JAVA, []),
             [])
    e.hasil_lebar(10)
    e.statis(TEKS_JAVA, "valueOf", (TEKS_JAVA, [PANJANG_JAVA]),
             [10, 11], hasil=10, objek=True)
    e.virtual(PEMBANGUN_TEKS, "append",
              (PEMBANGUN_TEKS, [TEKS_JAVA]), [7, 10], hasil=7,
              objek=True)
    e.teks(10, ".jpg")
    e.virtual(PEMBANGUN_TEKS, "append",
              (PEMBANGUN_TEKS, [TEKS_JAVA]), [7, 10], hasil=7,
              objek=True)
    e.virtual(PEMBANGUN_TEKS, "toString", (TEKS_JAVA, []),
              [7], hasil=10, objek=True)
    e.buat(6, _NILAI_ISI)
    e.langsung(_NILAI_ISI, "<init>", (KOSONG, []), [6])
    e.teks(11, "_display_name")
    e.virtual(_NILAI_ISI, "put",
              (KOSONG, [TEKS_JAVA, TEKS_JAVA]), [6, 11, 10])
    e.teks(11, "mime_type")
    e.teks(10, "image/jpeg")
    e.virtual(_NILAI_ISI, "put",
              (KOSONG, [TEKS_JAVA, TEKS_JAVA]), [6, 11, 10])
    e.ambil_luar(12, VERSI_ANDROID, "SDK_INT", BILANGAN)
    e.const(10, 29)
    e.lompat_jika(0x34, 12, 10, sdk_lama)
    e.teks(11, "relative_path")
    e.teks(10, "Pictures/PLA Mata Netra")
    e.virtual(_NILAI_ISI, "put",
              (KOSONG, [TEKS_JAVA, TEKS_JAVA]), [6, 11, 10])
    e.teks(11, "is_pending")
    e.const(10, 1)
    e.statis(BILANGAN_JAVA, "valueOf",
             (BILANGAN_JAVA, [BILANGAN]), [10], hasil=10,
             objek=True)
    e.virtual(_NILAI_ISI, "put",
              (KOSONG, [TEKS_JAVA, BILANGAN_JAVA]),
              [6, 11, 10])
    e.lompat(tulis)
    e.tandai(sdk_lama)
    e.const(0, 2)
    e.simpan(0, "keadaanKamera", BILANGAN)
    e.umumkan("Foto tidak tersimpan. Perlu Android 10 atau "
              "lebih baru untuk Pictures/PLA Mata Netra.")
    e.kembali()
    e.tandai(tulis)
    e.ambil(7, "konteks", KONTEKS)
    e.virtual(KONTEKS, "getContentResolver",
              (_PENGURAI_ISI_RF, []), [7], hasil=7, objek=True)
    e.ambil_luar(10, _MEDIA_GAMBAR, "EXTERNAL_CONTENT_URI",
                 _URI)
    e.virtual(_PENGURAI_ISI_RF, "insert",
              (_URI, [_URI, _NILAI_ISI]), [7, 10, 6], hasil=11,
              objek=True)
    e.lompat_nol(11, uri_kosong)
    e.virtual(_PENGURAI_ISI_RF, "openOutputStream",
              (ALIRAN_KELUAR, [_URI]), [7, 11], hasil=3,
              objek=True)
    e.virtual(ALIRAN_KELUAR, "write", (KOSONG, [LARIK_BYTE]),
              [3, 5])
    e.virtual(ALIRAN_KELUAR, "flush", (KOSONG, []), [3])
    e.virtual(ALIRAN_KELUAR, "close", (KOSONG, []), [3])
    e.buat(6, _NILAI_ISI)
    e.langsung(_NILAI_ISI, "<init>", (KOSONG, []), [6])
    e.teks(10, "is_pending")
    e.const(12, 0)
    e.statis(BILANGAN_JAVA, "valueOf",
             (BILANGAN_JAVA, [BILANGAN]), [12], hasil=12,
             objek=True)
    e.virtual(_NILAI_ISI, "put",
              (KOSONG, [TEKS_JAVA, BILANGAN_JAVA]),
              [6, 10, 12])
    e.const(10, 0)
    e.virtual(_PENGURAI_ISI_RF, "update",
              (BILANGAN, [_URI, _NILAI_ISI, TEKS_JAVA,
                          "[Ljava/lang/String;"]),
              [7, 11, 6, 10, 10], hasil=12)
    e.const(0, 2)
    e.simpan(0, "keadaanKamera", BILANGAN)
    e.umumkan("Foto tersimpan di Pictures/PLA Mata Netra.")
    e.tandai(akhir)
    e.kembali()
    e.tandai(tangkap)
    e.tangkap(0)
    lewati_tutup = e.label()
    akhir_tutup = e.label()
    tangkap_tutup = e.label()
    e.lompat_nol(2, lewati_tutup)
    e.coba(akhir_tutup, tangkap_tutup)
    e.virtual(_GAMBAR, "close", (KOSONG, []), [2])
    e.tandai(akhir_tutup)
    e.lompat(lewati_tutup)
    e.tandai(tangkap_tutup)
    e.tangkap(0)
    e.tandai(lewati_tutup)
    e.const(0, 2)
    e.simpan(0, "keadaanKamera", BILANGAN)
    e.umumkan("Foto gagal disimpan. Periksa ruang "
              "penyimpanan, lalu coba lagi.")
    e.kembali()
    e.tandai(uri_kosong)
    e.const(0, 2)
    e.simpan(0, "keadaanKamera", BILANGAN)
    e.umumkan("Foto gagal disimpan. Periksa ruang "
              "penyimpanan, lalu coba lagi.")
    e.kembali()
    e.tandai(kosong)
    e.const(0, 2)
    e.simpan(0, "keadaanKamera", BILANGAN)
    e.kembali()
    e.selesai()

    # tutupKameraInternal: sesi, perangkat, pembaca,
    # permukaan, benang, TextureView ditutup berurutan,
    # tiap sumber daya coba sendiri.
    e.mulai(kelas, "tutupKameraInternal", 8, 1, 2)
    e.ambil(0, "keadaanKamera", BILANGAN)
    e.const(2, 0)
    e.simpan(2, "keadaanKamera", BILANGAN)
    e.simpan(2, "permukaanSiap", BENAR_SALAH)
    for nama, jenis, kelas_sumber, metode_tutup, kembali_jenis \
            in (
                ("sesiKamera", _KAMERA_SESI, _KAMERA_SESI,
                 "close", KOSONG),
                ("perangkatKamera", _KAMERA_PERANGKAT,
                 _KAMERA_PERANGKAT, "close", KOSONG),
                ("pembacaKamera", _PEMBACA_GAMBAR,
                 _PEMBACA_GAMBAR, "close", KOSONG),
                ("permukaanKamera", _PERMUKAAN, _PERMUKAAN,
                 "release", KOSONG),
                ("benangKamera", _BENANG_PENANGAN,
                 _BENANG_PENANGAN, "quitSafely", BENAR_SALAH),
            ):
        lewati = e.label()
        akhir = e.label()
        tangkap = e.label()
        e.ambil(1, nama, jenis)
        e.lompat_nol(1, lewati)
        e.coba(akhir, tangkap)
        e.virtual(kelas_sumber, metode_tutup,
                  (kembali_jenis, []), [1],
                  hasil=0 if kembali_jenis != KOSONG else None)
        e.tandai(akhir)
        e.lompat(lewati)
        e.tandai(tangkap)
        e.tangkap(1)
        e.tandai(lewati)
        e.const(1, 0)
        e.simpan(1, nama, jenis)
    lewati_tekstur = e.label()
    akhir = e.label()
    tangkap = e.label()
    e.ambil(3, "teksturKamera", _TAMPILAN_TEKTUR)
    e.lompat_nol(3, lewati_tekstur)
    e.coba(akhir, tangkap)
    e.virtual(TAMPILAN, "getParent", (_INDUK_TAMPILAN, []),
              [3], hasil=1, objek=True)
    e.lompat_nol(1, akhir)
    e.cek(1, GRUP_TAMPILAN)
    e.virtual(GRUP_TAMPILAN, "removeView", (KOSONG, [TAMPILAN]),
              [1, 3])
    e.tandai(akhir)
    e.lompat(lewati_tekstur)
    e.tandai(tangkap)
    e.tangkap(1)
    e.tandai(lewati_tekstur)
    e.const(1, 0)
    e.simpan(1, "teksturKamera", _TAMPILAN_TEKTUR)
    e.const(2, 0)
    e.simpan(2, "penanganKamera", _PENANGAN)
    e.simpan(2, "idKamera", TEKS_JAVA)
    selesai = e.label()
    e.const(2, 1)
    e.lompat_jika(0x33, 7, 2, selesai)
    e.lompat_nol(0, selesai)
    # regs 8: umumkan memakai v9 di luar regs,
    # jadi umumkan lewat v1 yang sudah mati.
    e.teks(1, "Kamera ditutup.")
    e.umumkan_reg(1)
    e.tandai(selesai)
    e.kembali()
    e.selesai()
    e.mulai(kelas, "tutupKamera", 2, 0, 1)
    e.const(0, 1)
    e.sendiri("tutupKameraInternal", (KOSONG, [BILANGAN]),
              [0])
    e.kembali()
    e.selesai()
    e.mulai(kelas, "gagalKamera", 4, 1, 1)
    e.const(0, 0)
    e.sendiri("tutupKameraInternal", (KOSONG, [BILANGAN]),
              [0])
    e.sendiri("umumkan", (KOSONG, [TEKS_JAVA]), [3])
    e.kembali()
    e.selesai()

    # Penanggap kamera
    _rf_isi_penanggap(e, "RfPenanggapPerangkat",
                      _KAMERA_PENANGGAP_PERANGKAT)
    e.mulai(_rf_kelas(e.penyusun, "RfPenanggapPerangkat"),
            "onOpened", 3, 2, 1)
    e.sendiri("saatPerangkatTerbuka",
              (KOSONG, [_KAMERA_PERANGKAT]), [2])
    e.kembali()
    e.selesai()
    for nama, register, masuk in (
            ("onDisconnected", 4, 2), ("onError", 5, 3)):
        e.mulai(_rf_kelas(e.penyusun, "RfPenanggapPerangkat"),
                nama, register, masuk, 1)
        akhir = e.label()
        tangkap = e.label()
        selesai = e.label()
        e.coba(akhir, tangkap)
        e.virtual(_KAMERA_PERANGKAT, "close", (KOSONG, []),
                  [register - 1])
        e.tandai(akhir)
        e.lompat(selesai)
        e.tandai(tangkap)
        e.tangkap(0)
        e.tandai(selesai)
        e.sendiri("saatPerangkatGagal", (KOSONG, []), [])
        e.kembali()
        e.selesai()
    _rf_isi_penanggap(e, "RfPenanggapSesi",
                      _KAMERA_PENANGGAP_SESI)
    e.mulai(_rf_kelas(e.penyusun, "RfPenanggapSesi"),
            "onConfigured", 3, 2, 1)
    e.sendiri("saatSesiSiap", (KOSONG, [_KAMERA_SESI]), [2])
    e.kembali()
    e.selesai()
    e.mulai(_rf_kelas(e.penyusun, "RfPenanggapSesi"),
            "onConfigureFailed", 3, 2, 1)
    e.sendiri("saatSesiGagal", (KOSONG, []), [])
    e.kembali()
    e.selesai()
    _rf_isi_penanggap(e, "RfPendengarFoto", OBJEK_INDUK)
    e.mulai(_rf_kelas(e.penyusun, "RfPendengarFoto"),
            "onImageAvailable", 3, 2, 1)
    e.sendiri("saatFotoTersedia", (KOSONG, [_PEMBACA_GAMBAR]),
              [2])
    e.kembali()
    e.selesai()
    _rf_isi_penanggap(e, "RfPendengarTekstur", OBJEK_INDUK)
    e.mulai(_rf_kelas(e.penyusun, "RfPendengarTekstur"),
            "onSurfaceTextureAvailable", 5, 4, 1)
    e.sendiri("saatPermukaanSiap", (KOSONG, []), [])
    e.kembali()
    e.selesai()
    e.mulai(_rf_kelas(e.penyusun, "RfPendengarTekstur"),
            "onSurfaceTextureSizeChanged", 5, 4, 1)
    e.kembali()
    e.selesai()
    e.mulai(_rf_kelas(e.penyusun, "RfPendengarTekstur"),
            "onSurfaceTextureDestroyed", 3, 2, 1)
    e.sendiri("saatPermukaanHilang", (KOSONG, []), [])
    e.const(0, 1)
    e.kembali(0)
    e.selesai()
    e.mulai(_rf_kelas(e.penyusun, "RfPendengarTekstur"),
            "onSurfaceTextureUpdated", 3, 2, 1)
    e.kembali()
    e.selesai()


def _rf_isi_penanggap(e, nama_kelas, induk):
    kelas = _rf_kelas(e.penyusun, nama_kelas)
    e.mulai(kelas, "<init>", 1, 1, 1)
    e.langsung(induk, "<init>", (KOSONG, []), [0])
    e.kembali()
    e.selesai()



def _rf_isi_rekam(e):
    kelas = e.kelas_rf
    # mulaiRekamSuara: izin mikrofon dicek sebelum
    # pengumuman dan sebelum MediaRecorder dibuat. Urutan
    # wajib prepare, umumkan Merekam suara tepat sekali,
    # lalu start. Tujuan MediaStore Recordings/PLA Mata
    # Netra API 29 ke atas.
    e.mulai(kelas, "mulaiRekamSuara", 14, 0, 5)
    ada_konteks = e.label()
    ada_izin = e.label()
    belum_jalan = e.label()
    sdk_cukup = e.label()
    akhir = e.label()
    tangkap = e.label()
    gagal = e.label()
    e.sendiri("ambilKonteks", (BENAR_SALAH, []), [], hasil=0)
    e.lompat_tidak_nol(0, ada_konteks)
    e.const(0, 0)
    e.kembali(0)
    e.tandai(ada_konteks)
    e.teks(9, "android.permission.RECORD_AUDIO")
    e.sendiri("izinDiberikan", (BENAR_SALAH, [TEKS_JAVA]),
              [9], hasil=0)
    e.lompat_tidak_nol(0, ada_izin)
    e.umumkan("Izin mikrofon belum diberikan. Suara tidak "
              "direkam.")
    e.const(0, 0)
    e.kembali(0)
    e.tandai(ada_izin)
    e.ambil(0, "keadaanRekam", BILANGAN)
    e.const(1, 2)
    e.lompat_jika(0x33, 0, 1, belum_jalan)
    e.umumkan("Rekaman sudah berjalan. Berhenti rekam suara "
              "dulu.")
    e.const(0, 1)
    e.kembali(0)
    e.tandai(belum_jalan)
    e.ambil_luar(0, VERSI_ANDROID, "SDK_INT", BILANGAN)
    e.const(1, 29)
    e.lompat_jika(0x35, 0, 1, sdk_cukup)
    e.umumkan("Merekam ke Recordings/PLA Mata Netra perlu "
              "Android 10 atau lebih baru.")
    e.const(0, 0)
    e.kembali(0)
    e.tandai(sdk_cukup)
    e.coba(akhir, tangkap)
    e.buat(7, PEMBANGUN_TEKS)
    e.langsung(PEMBANGUN_TEKS, "<init>", (KOSONG, []), [7])
    e.teks(10, "suara-")
    e.virtual(PEMBANGUN_TEKS, "append",
              (PEMBANGUN_TEKS, [TEKS_JAVA]), [7, 10], hasil=7,
              objek=True)
    e.statis(SISTEM, "currentTimeMillis", (PANJANG_JAVA, []),
             [])
    e.hasil_lebar(10)
    e.statis(TEKS_JAVA, "valueOf", (TEKS_JAVA, [PANJANG_JAVA]),
             [10, 11], hasil=10, objek=True)
    e.virtual(PEMBANGUN_TEKS, "append",
              (PEMBANGUN_TEKS, [TEKS_JAVA]), [7, 10], hasil=7,
              objek=True)
    e.teks(10, ".m4a")
    e.virtual(PEMBANGUN_TEKS, "append",
              (PEMBANGUN_TEKS, [TEKS_JAVA]), [7, 10], hasil=7,
              objek=True)
    e.virtual(PEMBANGUN_TEKS, "toString", (TEKS_JAVA, []),
              [7], hasil=10, objek=True)
    e.buat(6, _NILAI_ISI)
    e.langsung(_NILAI_ISI, "<init>", (KOSONG, []), [6])
    e.teks(11, "_display_name")
    e.virtual(_NILAI_ISI, "put",
              (KOSONG, [TEKS_JAVA, TEKS_JAVA]), [6, 11, 10])
    e.teks(11, "mime_type")
    e.teks(10, "audio/mp4")
    e.virtual(_NILAI_ISI, "put",
              (KOSONG, [TEKS_JAVA, TEKS_JAVA]), [6, 11, 10])
    e.teks(11, "relative_path")
    e.teks(10, "Recordings/PLA Mata Netra")
    e.virtual(_NILAI_ISI, "put",
              (KOSONG, [TEKS_JAVA, TEKS_JAVA]), [6, 11, 10])
    e.teks(11, "is_pending")
    e.const(10, 1)
    e.statis(BILANGAN_JAVA, "valueOf",
             (BILANGAN_JAVA, [BILANGAN]), [10], hasil=10,
             objek=True)
    e.virtual(_NILAI_ISI, "put",
              (KOSONG, [TEKS_JAVA, BILANGAN_JAVA]),
              [6, 11, 10])
    e.ambil(2, "konteks", KONTEKS)
    e.virtual(KONTEKS, "getContentResolver",
              (_PENGURAI_ISI_RF, []), [2], hasil=2, objek=True)
    e.ambil_luar(10, _MEDIA_SUARA, "EXTERNAL_CONTENT_URI",
                 _URI)
    e.virtual(_PENGURAI_ISI_RF, "insert",
              (_URI, [_URI, _NILAI_ISI]), [2, 10, 6], hasil=3,
              objek=True)
    e.lompat_nol(3, gagal)
    e.simpan(3, "uriRekam", _URI)
    e.teks(10, "w")
    e.virtual(_PENGURAI_ISI_RF, "openFileDescriptor",
              (_DESKRIPTOR_PARCEL, [_URI, TEKS_JAVA]),
              [2, 3, 10], hasil=4, objek=True)
    e.lompat_nol(4, gagal)
    e.simpan(4, "deskriptorRekam", _DESKRIPTOR_PARCEL)
    e.virtual(_DESKRIPTOR_PARCEL, "getFileDescriptor",
              (_DESKRIPTOR_BERKAS, []), [4], hasil=5,
              objek=True)
    e.buat(6, _PEREKAM)
    e.langsung(_PEREKAM, "<init>", (KOSONG, []), [6])
    e.simpan(6, "perekamSuara", _PEREKAM)
    for metode_setter, nilai in (
            ("setAudioSource", 1), ("setOutputFormat", 2),
            ("setAudioEncoder", 3),
            ("setAudioSamplingRate", 44100),
            ("setAudioEncodingBitRate", 128000)):
        e.const(10, nilai)
        e.virtual(_PEREKAM, metode_setter,
                  (KOSONG, [BILANGAN]), [6, 10])
    e.virtual(_PEREKAM, "setOutputFile",
              (KOSONG, [_DESKRIPTOR_BERKAS]), [6, 5])
    e.virtual(_PEREKAM, "prepare", (KOSONG, []), [6])
    e.const(0, 2)
    e.simpan(0, "keadaanRekam", BILANGAN)
    e.umumkan("Merekam suara. Ketuk Berhenti untuk berhenti.")
    e.virtual(_PEREKAM, "start", (KOSONG, []), [6])
    e.tandai(akhir)
    e.const(0, 1)
    e.kembali(0)
    e.tandai(tangkap)
    e.tangkap(0)
    e.tandai(gagal)
    e.sendiri("bersihkanPerekam", (KOSONG, []), [])
    e.sendiri("hapusEntriRekam", (KOSONG, []), [])
    e.const(0, 0)
    e.simpan(0, "keadaanRekam", BILANGAN)
    e.umumkan("Rekaman gagal dimulai. Coba lagi.")
    e.const(0, 0)
    e.kembali(0)
    e.selesai()

    # berhentiRekamSuara: berhenti selalu boleh tanpa cek
    # izin supaya rekaman tidak terjebak. stop dulu,
    # lepaskan, terbitkan is_pending, baru umumkan
    # tersimpan; stop gagal menghapus entri dan mengumumkan
    # gagal simpan, tidak mengaku tersimpan.
    e.mulai(kelas, "berhentiRekamSuara", 12, 0, 5)
    jalan = e.label()
    gagal = e.label()
    akhir_stop = e.label()
    tangkap_stop = e.label()
    sesudah_stop = e.label()
    akhir_terbit = e.label()
    tangkap_terbit = e.label()
    konteks_kosong = e.label()
    terbit = e.label()
    e.ambil(0, "keadaanRekam", BILANGAN)
    e.const(1, 2)
    e.lompat_jika(0x32, 0, 1, jalan)
    e.umumkan("Tidak ada rekaman yang berjalan.")
    e.const(0, 0)
    e.kembali(0)
    e.tandai(jalan)
    e.ambil(2, "perekamSuara", _PEREKAM)
    e.lompat_nol(2, gagal)
    e.coba(akhir_stop, tangkap_stop)
    e.virtual(_PEREKAM, "stop", (KOSONG, []), [2])
    e.tandai(akhir_stop)
    e.lompat(sesudah_stop)
    e.tandai(tangkap_stop)
    e.tangkap(0)
    e.lompat(gagal)
    e.tandai(sesudah_stop)
    e.sendiri("bersihkanPerekam", (KOSONG, []), [])
    e.coba(akhir_terbit, tangkap_terbit)
    e.ambil(2, "konteks", KONTEKS)
    e.lompat_nol(2, konteks_kosong)
    e.virtual(KONTEKS, "getContentResolver",
              (_PENGURAI_ISI_RF, []), [2], hasil=2, objek=True)
    e.buat(6, _NILAI_ISI)
    e.langsung(_NILAI_ISI, "<init>", (KOSONG, []), [6])
    e.teks(10, "is_pending")
    e.const(11, 0)
    e.statis(BILANGAN_JAVA, "valueOf",
             (BILANGAN_JAVA, [BILANGAN]), [11], hasil=11,
             objek=True)
    e.virtual(_NILAI_ISI, "put",
              (KOSONG, [TEKS_JAVA, BILANGAN_JAVA]),
              [6, 10, 11])
    e.ambil(3, "uriRekam", _URI)
    e.const(10, 0)
    e.virtual(_PENGURAI_ISI_RF, "update",
              (BILANGAN, [_URI, _NILAI_ISI, TEKS_JAVA,
                          "[Ljava/lang/String;"]),
              [2, 3, 6, 10, 10], hasil=0)
    e.tandai(akhir_terbit)
    e.lompat(terbit)
    e.tandai(tangkap_terbit)
    e.tangkap(0)
    e.lompat(gagal)
    e.tandai(konteks_kosong)
    e.lompat(gagal)
    e.tandai(terbit)
    e.const(0, 0)
    e.simpan(0, "uriRekam", _URI)
    e.simpan(0, "keadaanRekam", BILANGAN)
    e.umumkan("Rekaman berhenti, tersimpan di "
              "Recordings/PLA Mata Netra.")
    e.const(0, 1)
    e.kembali(0)
    e.tandai(gagal)
    e.sendiri("bersihkanPerekam", (KOSONG, []), [])
    e.sendiri("hapusEntriRekam", (KOSONG, []), [])
    e.const(0, 0)
    e.simpan(0, "keadaanRekam", BILANGAN)
    e.umumkan("Rekaman gagal disimpan, mungkin terlalu "
              "pendek. Coba rekam lebih lama.")
    e.const(0, 0)
    e.kembali(0)
    e.selesai()
    e.mulai(kelas, "berhentiRekamJikaJalan", 3, 0, 1)
    lewati = e.label()
    e.ambil(0, "keadaanRekam", BILANGAN)
    e.const(1, 2)
    e.lompat_jika(0x33, 0, 1, lewati)
    e.sendiri("berhentiRekamSuara", (BILANGAN, []), [],
              hasil=0)
    e.tandai(lewati)
    e.kembali()
    e.selesai()
    # bersihkanPerekam
    e.mulai(kelas, "bersihkanPerekam", 3, 0, 1)
    for nama, jenis, kelas_sumber in (
            ("perekamSuara", _PEREKAM, _PEREKAM),
            ("deskriptorRekam", _DESKRIPTOR_PARCEL,
             _DESKRIPTOR_PARCEL)):
        lewati = e.label()
        akhir = e.label()
        tangkap = e.label()
        e.ambil(1, nama, jenis)
        e.lompat_nol(1, lewati)
        e.coba(akhir, tangkap)
        metode_tutup = "release" if nama == "perekamSuara" \
            else "close"
        e.virtual(kelas_sumber, metode_tutup, (KOSONG, []),
                  [1])
        e.tandai(akhir)
        e.lompat(lewati)
        e.tandai(tangkap)
        e.tangkap(0)
        e.tandai(lewati)
        e.const(1, 0)
        e.simpan(1, nama, jenis)
    e.kembali()
    e.selesai()
    # hapusEntriRekam
    e.mulai(kelas, "hapusEntriRekam", 5, 0, 4)
    lewati = e.label()
    akhir = e.label()
    tangkap = e.label()
    e.ambil(1, "uriRekam", _URI)
    e.lompat_nol(1, lewati)
    e.ambil(2, "konteks", KONTEKS)
    e.lompat_nol(2, lewati)
    e.coba(akhir, tangkap)
    e.virtual(KONTEKS, "getContentResolver",
              (_PENGURAI_ISI_RF, []), [2], hasil=2, objek=True)
    e.const(3, 0)
    e.virtual(_PENGURAI_ISI_RF, "delete",
              (BILANGAN,
               [_URI, TEKS_JAVA, "[Ljava/lang/String;"]),
              [2, 1, 3, 3], hasil=0)
    e.tandai(akhir)
    e.lompat(lewati)
    e.tandai(tangkap)
    e.tangkap(0)
    e.tandai(lewati)
    e.const(1, 0)
    e.simpan(1, "uriRekam", _URI)
    e.kembali()
    e.selesai()


def _rf_isi_bluetooth(e):
    kelas = e.kelas_rf
    # hubungkanBluetooth: CONNECT dan SCAN dicek hanya API
    # 31 ke atas sebelum pengumuman dan pencarian. Perangkat
    # tersimpan dihitung, hasil pencarian diumumkan
    # penanggap, tidak mengarang perangkat tujuan.
    e.mulai(kelas, "hubungkanBluetooth", 14, 0, 5)
    ada_konteks = e.label()
    izin_cukup = e.label()
    izin_tolak = e.label()
    tidak_tersedia = e.label()
    hidup = e.label()
    tidak_mencari = e.label()
    akhir = e.label()
    tangkap = e.label()
    e.sendiri("ambilKonteks", (BENAR_SALAH, []), [], hasil=0)
    e.lompat_tidak_nol(0, ada_konteks)
    e.const(0, 0)
    e.kembali(0)
    e.tandai(ada_konteks)
    e.ambil_luar(0, VERSI_ANDROID, "SDK_INT", BILANGAN)
    e.const(1, 31)
    e.lompat_jika(0x34, 0, 1, izin_cukup)
    e.teks(9, "android.permission.BLUETOOTH_CONNECT")
    e.sendiri("izinDiberikan", (BENAR_SALAH, [TEKS_JAVA]),
              [9], hasil=0)
    e.lompat_nol(0, izin_tolak)
    e.teks(9, "android.permission.BLUETOOTH_SCAN")
    e.sendiri("izinDiberikan", (BENAR_SALAH, [TEKS_JAVA]),
              [9], hasil=0)
    e.lompat_tidak_nol(0, izin_cukup)
    e.tandai(izin_tolak)
    e.umumkan("Izin bluetooth belum diberikan. Bluetooth "
              "tidak dipindai.")
    e.const(0, 0)
    e.kembali(0)
    e.tandai(izin_cukup)
    e.coba(akhir, tangkap)
    e.ambil(0, "konteks", KONTEKS)
    e.teks(9, "bluetooth")
    e.virtual(KONTEKS, "getSystemService", (OBJEK, [TEKS_JAVA]),
              [0, 9], hasil=2, objek=True)
    e.lompat_nol(2, tidak_tersedia)
    e.cek(2, _MANAJER_BLUETOOTH)
    e.virtual(_MANAJER_BLUETOOTH, "getAdapter",
              (_ADAPTOR_BLUETOOTH, []), [2], hasil=3,
              objek=True)
    e.lompat_nol(3, tidak_tersedia)
    e.simpan(3, "adaptorBluetooth", _ADAPTOR_BLUETOOTH)
    e.virtual(_ADAPTOR_BLUETOOTH, "isEnabled",
              (BENAR_SALAH, []), [3], hasil=0)
    e.lompat_tidak_nol(0, hidup)
    e.umumkan("Bluetooth mati. Nyalakan bluetooth, lalu "
              "ketuk lagi.")
    lewati_nyala = e.label()
    e.ambil(4, "konteks", KONTEKS)
    e.contoh(0, 4, AKTIVITAS)
    e.lompat_nol(0, lewati_nyala)
    e.cek(4, AKTIVITAS)
    e.buat(5, MAKSUD)
    e.teks(10, "android.bluetooth.adapter.action."
               "REQUEST_ENABLE")
    e.langsung(MAKSUD, "<init>", (KOSONG, [TEKS_JAVA]),
               [5, 10])
    e.virtual(AKTIVITAS, "startActivity", (KOSONG, [MAKSUD]),
              [4, 5])
    e.tandai(lewati_nyala)
    e.const(0, 0)
    e.kembali(0)
    e.tandai(tidak_tersedia)
    e.umumkan("Bluetooth tidak tersedia di perangkat ini.")
    e.const(0, 0)
    e.kembali(0)
    e.tandai(hidup)
    e.virtual(_ADAPTOR_BLUETOOTH, "isDiscovering",
              (BENAR_SALAH, []), [3], hasil=0)
    e.lompat_nol(0, tidak_mencari)
    e.umumkan("Pencarian bluetooth sudah berjalan.")
    e.const(0, 1)
    e.kembali(0)
    e.tandai(tidak_mencari)
    e.virtual(_ADAPTOR_BLUETOOTH, "getBondedDevices",
              (HIMPUNAN, []), [3], hasil=4, objek=True)
    e.const(5, 0)
    jumlah_ada = e.label()
    e.lompat_nol(4, jumlah_ada)
    e.antarmuka(HIMPUNAN, "size", (BILANGAN, []), [4],
                hasil=5)
    e.tandai(jumlah_ada)
    e.buat(6, PEMBANGUN_TEKS)
    e.langsung(PEMBANGUN_TEKS, "<init>", (KOSONG, []), [6])
    e.teks(10, "Mencari perangkat bluetooth. Perangkat "
               "tersimpan: ")
    e.virtual(PEMBANGUN_TEKS, "append",
              (PEMBANGUN_TEKS, [TEKS_JAVA]), [6, 10], hasil=6,
              objek=True)
    e.virtual(PEMBANGUN_TEKS, "append",
              (PEMBANGUN_TEKS, [BILANGAN]), [6, 5], hasil=6,
              objek=True)
    e.teks(10, ". Hasil ditemukan akan diumumkan.")
    e.virtual(PEMBANGUN_TEKS, "append",
              (PEMBANGUN_TEKS, [TEKS_JAVA]), [6, 10], hasil=6,
              objek=True)
    e.virtual(PEMBANGUN_TEKS, "toString", (TEKS_JAVA, []),
              [6], hasil=10, objek=True)
    e.umumkan_reg(10)
    e.ambil(7, "penanggapBluetooth", _PENANGGAP_SIARAN)
    penanggap_ada = e.label()
    e.lompat_tidak_nol(7, penanggap_ada)
    kelas_penanggap = _rf_kelas(
        e.penyusun, "RfPenanggapBluetooth")
    e.buat(7, kelas_penanggap)
    e.langsung(kelas_penanggap, "<init>", (KOSONG, []), [7])
    e.simpan(7, "penanggapBluetooth", _PENANGGAP_SIARAN)
    e.tandai(penanggap_ada)
    e.buat(8, _SARINGAN_MAKSUD)
    e.teks(10, "android.bluetooth.device.action.FOUND")
    e.langsung(_SARINGAN_MAKSUD, "<init>",
               (KOSONG, [TEKS_JAVA]), [8, 10])
    e.teks(10, "android.bluetooth.adapter.action."
               "DISCOVERY_FINISHED")
    e.virtual(_SARINGAN_MAKSUD, "addAction",
              (KOSONG, [TEKS_JAVA]), [8, 10])
    e.ambil(4, "konteks", KONTEKS)
    daftar_lama = e.label()
    daftar_selesai = e.label()
    e.ambil_luar(0, VERSI_ANDROID, "SDK_INT", BILANGAN)
    e.const(10, 33)
    e.lompat_jika(0x34, 0, 10, daftar_lama)
    e.const(10, 4)
    e.virtual(KONTEKS, "registerReceiver",
              (MAKSUD,
               [_PENANGGAP_SIARAN, _SARINGAN_MAKSUD, BILANGAN]),
              [4, 7, 8, 10], hasil=0, objek=True)
    e.lompat(daftar_selesai)
    e.tandai(daftar_lama)
    e.virtual(KONTEKS, "registerReceiver",
              (MAKSUD, [_PENANGGAP_SIARAN, _SARINGAN_MAKSUD]),
              [4, 7, 8], hasil=0, objek=True)
    e.tandai(daftar_selesai)
    e.const(0, 1)
    e.simpan(0, "pindaiBluetooth", BENAR_SALAH)
    e.virtual(_ADAPTOR_BLUETOOTH, "cancelDiscovery",
              (BENAR_SALAH, []), [3], hasil=0)
    e.virtual(_ADAPTOR_BLUETOOTH, "startDiscovery",
              (BENAR_SALAH, []), [3], hasil=0)
    e.lompat_tidak_nol(0, akhir)
    e.sendiri("berhentiPindaiBluetooth", (KOSONG, []), [])
    e.umumkan("Pencarian bluetooth gagal dimulai. Coba lagi.")
    e.const(0, 0)
    e.kembali(0)
    e.tandai(akhir)
    e.const(0, 1)
    e.kembali(0)
    e.tandai(tangkap)
    e.tangkap(0)
    e.sendiri("berhentiPindaiBluetooth", (KOSONG, []), [])
    e.umumkan("Pencarian bluetooth gagal dimulai. Coba lagi.")
    e.const(0, 0)
    e.kembali(0)
    e.selesai()

    # berhentiPindaiBluetooth: batalkan pencarian dan lepas
    # penanggap tepat sekali; diam bila tidak memindai.
    e.mulai(kelas, "berhentiPindaiBluetooth", 5, 0, 2)
    jalan = e.label()
    e.ambil(0, "pindaiBluetooth", BENAR_SALAH)
    e.lompat_tidak_nol(0, jalan)
    e.kembali()
    e.tandai(jalan)
    e.const(0, 0)
    e.simpan(0, "pindaiBluetooth", BENAR_SALAH)
    lewati_adaptor = e.label()
    akhir = e.label()
    tangkap = e.label()
    e.ambil(1, "adaptorBluetooth", _ADAPTOR_BLUETOOTH)
    e.lompat_nol(1, lewati_adaptor)
    e.coba(akhir, tangkap)
    e.virtual(_ADAPTOR_BLUETOOTH, "cancelDiscovery",
              (BENAR_SALAH, []), [1], hasil=0)
    e.tandai(akhir)
    e.lompat(lewati_adaptor)
    e.tandai(tangkap)
    e.tangkap(0)
    e.tandai(lewati_adaptor)
    lewati_penanggap = e.label()
    akhir2 = e.label()
    tangkap2 = e.label()
    e.ambil(2, "penanggapBluetooth", _PENANGGAP_SIARAN)
    e.lompat_nol(2, lewati_penanggap)
    e.ambil(3, "konteks", KONTEKS)
    e.lompat_nol(3, lewati_penanggap)
    e.coba(akhir2, tangkap2)
    e.virtual(KONTEKS, "unregisterReceiver",
              (KOSONG, [_PENANGGAP_SIARAN]), [3, 2])
    e.tandai(akhir2)
    e.lompat(lewati_penanggap)
    e.tandai(tangkap2)
    e.tangkap(0)
    e.tandai(lewati_penanggap)
    e.kembali()
    e.selesai()

    # saatBluetoothDitemukan: nama dibaca hanya sesudah
    # izin CONNECT pada awal pencarian; gagal baca nama
    # diumumkan generik sekali.
    e.mulai(kelas, "saatBluetoothDitemukan", 12, 1, 3)
    akhir = e.label()
    tangkap = e.label()
    generik = e.label()
    e.coba(akhir, tangkap)
    e.teks(0, "android.bluetooth.device.extra.DEVICE")
    e.virtual(MAKSUD, "getParcelableExtra",
              (_PARCELABLE, [TEKS_JAVA]), [11, 0], hasil=1,
              objek=True)
    e.lompat_nol(1, generik)
    e.cek(1, _PERANGKAT_BLUETOOTH)
    e.virtual(_PERANGKAT_BLUETOOTH, "getName",
              (TEKS_JAVA, []), [1], hasil=2, objek=True)
    e.lompat_nol(2, generik)
    e.virtual(TEKS_JAVA, "length", (BILANGAN, []), [2],
              hasil=0)
    e.lompat_nol(0, generik)
    e.buat(3, PEMBANGUN_TEKS)
    e.langsung(PEMBANGUN_TEKS, "<init>", (KOSONG, []), [3])
    e.teks(10, "Ditemukan: ")
    e.virtual(PEMBANGUN_TEKS, "append",
              (PEMBANGUN_TEKS, [TEKS_JAVA]), [3, 10], hasil=3,
              objek=True)
    e.virtual(PEMBANGUN_TEKS, "append",
              (PEMBANGUN_TEKS, [TEKS_JAVA]), [3, 2], hasil=3,
              objek=True)
    e.teks(10, ".")
    e.virtual(PEMBANGUN_TEKS, "append",
              (PEMBANGUN_TEKS, [TEKS_JAVA]), [3, 10], hasil=3,
              objek=True)
    e.virtual(PEMBANGUN_TEKS, "toString", (TEKS_JAVA, []),
              [3], hasil=10, objek=True)
    e.umumkan_reg(10)
    e.tandai(akhir)
    e.kembali()
    e.tandai(tangkap)
    e.tangkap(0)
    e.tandai(generik)
    e.umumkan("Perangkat bluetooth ditemukan.")
    e.kembali()
    e.selesai()
    e.mulai(kelas, "saatPindaiSelesai", 10, 0, 1)
    e.umumkan("Pencarian bluetooth selesai.")
    e.sendiri("berhentiPindaiBluetooth", (KOSONG, []), [])
    e.kembali()
    e.selesai()

    # Penanggap bluetooth
    _rf_isi_penanggap(e, "RfPenanggapBluetooth",
                      _PENANGGAP_SIARAN)
    e.mulai(_rf_kelas(e.penyusun, "RfPenanggapBluetooth"),
            "onReceive", 5, 3, 2)
    bukan_ditemukan = e.label()
    selesai = e.label()
    e.virtual(MAKSUD, "getAction", (TEKS_JAVA, []), [4],
              hasil=0, objek=True)
    e.lompat_nol(0, selesai)
    e.teks(1, "android.bluetooth.device.action.FOUND")
    e.virtual(TEKS_JAVA, "equals", (BENAR_SALAH, [OBJEK]),
              [0, 1], hasil=2)
    e.lompat_nol(2, bukan_ditemukan)
    e.sendiri("saatBluetoothDitemukan", (KOSONG, [MAKSUD]),
              [4])
    e.kembali()
    e.tandai(bukan_ditemukan)
    e.teks(1, "android.bluetooth.adapter.action."
              "DISCOVERY_FINISHED")
    e.virtual(TEKS_JAVA, "equals", (BENAR_SALAH, [OBJEK]),
              [0, 1], hasil=2)
    e.lompat_nol(2, selesai)
    e.sendiri("saatPindaiSelesai", (KOSONG, []), [])
    e.tandai(selesai)
    e.kembali()
    e.selesai()


def _isi_runtime(penyusun):
    e = _RfEmit(penyusun)
    _rf_isi_dasar(e)
    if penyusun.ada_rf_kamera:
        _rf_isi_kamera(e)
    if penyusun.ada_rf_rekam:
        _rf_isi_rekam(e)
    if penyusun.ada_rf_bluetooth:
        _rf_isi_bluetooth(e)
    if penyusun.ada_rf_audio:
        _rf_isi_audio(e)


def _rf_isi_audio(e):
    _rf_audio_runtimefrasa_siapkanmedanhitung(e)
    _rf_audio_runtimefrasa_bacamedanfloat(e)
    _rf_audio_runtimefrasa_tulismedanhitung(e)
    _rf_audio_runtimefrasa_tandaigagalputaran(e)
    _rf_audio_runtimefrasa_sinkronstatusputar(e)
    _rf_audio_runtimefrasa_segarkanstatusputar(e)
    _rf_audio_runtimefrasa_tiduraudio(e)
    _rf_audio_runtimefrasa_bacapengaturaneq(e)
    _rf_audio_runtimefrasa_hitungkoefisien(e)
    _rf_audio_runtimefrasa_saringbiquad(e)
    _rf_audio_runtimefrasa_prosessaluran(e)
    _rf_audio_runtimefrasa_prosespenampung(e)
    _rf_audio_runtimefrasa_pilihlagu(e)
    _rf_audio_runtimefrasa_saathasilpilih(e)
    _rf_audio_runtimefrasa_putarlagu(e)
    _rf_audio_runtimefrasa_putarnadacontoh(e)
    _rf_audio_runtimefrasa_jedalagu(e)
    _rf_audio_runtimefrasa_lanjutlagu(e)
    _rf_audio_runtimefrasa_berhentilagu(e)
    _rf_audio_runtimefrasa_buattrek(e)
    _rf_audio_runtimefrasa_tutuptrek(e)
    _rf_audio_runtimefrasa_tunggujeda(e)
    _rf_audio_runtimefrasa_putarberkas(e)
    _rf_audio_runtimefrasa_putarcontoh(e)
    _rf_audio_runtimefrasa_jalankanaudio(e)
    _rf_audio_runtimefrasa_terapkansuaraglobal(e)
    _rf_audio_runtimefrasa_matikansuaraglobal(e)
    _rf_audio_runtimefrasa_putarpcm(e)
    _rf_audio_runtimefrasa_putardatapcm(e)
    _rf_audio_runtimefrasa_tandaitahap(e)
    _rf_audio_runtimefrasa_catatcrash(e)
    _rf_audio_runtimefrasa_pasangpenangkapcrash(e)
    _rf_audio_runtimefrasa_umumkancatatancrash(e)
    _rf_audio_runtimefrasa_buatdecoder(e)
    _rf_audio_rfutasaudio_init(e)
    _rf_audio_rfutasaudio_run(e)
    _rf_audio_rfutasaudio_uncaughtexception(e)


# BAGIAN EQUALIZER/CROSSOVER: pengaturan, koefisien,
# saringan karakter, proses saluran/penampung, trek
# keluaran, dan suara global. Terpisah dari pemilih
# lagu dan pemutar di bawah.
def _rf_audio_runtimefrasa_siapkanmedanhitung(e):
    # Cache Field badan sekali saja: 22 pengaturan,
    # versiPengaturan, laguBerbunyi, labelPutar,
    # statusEqualizer, nadaBerbunyi. Dulu bacaGlobalFloat
    # mencari medan di kelas konteks layar (selalu gagal,
    # medan badan ada di Hitung) sehingga tiap baca
    # pengaturan melempar 22 NoSuchFieldException plus
    # Class.forName tanpa cache, berkala di utas audio.
    # Kini Hitung dicoba dulu, konteks cadangan untuk
    # model cermin satu Activity yang globalnya medan
    # contoh; hasil disimpan medanHitung/milikMedan dan
    # diterbitkan terakhir. Gagal menyiapkan tidak
    # di-cache, dicoba lagi panggilan berikut.
    kelas = e.kelas_rf
    e.mulai(kelas, 'siapkanMedanHitung', 12, 0, 4)
    L1 = e.label(); L2 = e.label(); L3 = e.label()
    L4 = e.label(); L5 = e.label(); L6 = e.label()
    L7 = e.label(); L8 = e.label(); L9 = e.label()
    L10 = e.label(); L11 = e.label(); L12 = e.label()
    L13 = e.label(); L14 = e.label(); L15 = e.label()
    e.ambil(0, 'medanHitung', '[Ljava/lang/reflect/Field;')
    e.lompat_tidak_nol(0, L1)
    e.ambil(0, 'konteks', 'Landroid/content/Context;')
    e.lompat_nol(0, L1)
    e.coba(L2, L3)
    e.virtual('Ljava/lang/Object;', 'getClass',
              ('Ljava/lang/Class;', []), [0],
              hasil=1, objek=True)
    e.virtual('Ljava/lang/Class;', 'getName',
              ('Ljava/lang/String;', []), [1],
              hasil=9, objek=True)
    e.const(10, 46)
    e.virtual('Ljava/lang/String;', 'lastIndexOf',
              ('I', ['I']), [9, 10], hasil=10)
    e.const(11, 1)
    e.hitung(144, 10, 10, 11)
    e.const(11, 0)
    e.virtual('Ljava/lang/String;', 'substring',
              ('Ljava/lang/String;', ['I', 'I']),
              [9, 11, 10], hasil=9, objek=True)
    e.teks(10, 'Hitung')
    e.virtual('Ljava/lang/String;', 'concat',
              ('Ljava/lang/String;', ['Ljava/lang/String;']),
              [9, 10], hasil=9, objek=True)
    e.tandai(L2)
    e.lompat(L4)
    e.tandai(L3)
    e.tangkap(9)
    e.lompat(L1)
    e.tandai(L4)
    e.const(2, 0)
    e.coba(L5, L6)
    e.statis('Ljava/lang/Class;', 'forName',
             ('Ljava/lang/Class;', ['Ljava/lang/String;']),
             [9], hasil=2, objek=True)
    e.tandai(L5)
    e.lompat(L7)
    e.tandai(L6)
    e.tangkap(9)
    e.const(2, 0)
    e.tandai(L7)
    e.const(9, 27)
    e.r.buat_larik(3, 9, e.p.indeks_tipe_dari(
        '[Ljava/lang/String;'))
    e.teks(7, 'karakter31')
    e.const(9, 0)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'karakter44')
    e.const(9, 1)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'karakter60')
    e.const(9, 2)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'karakter100')
    e.const(9, 3)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'karakter160')
    e.const(9, 4)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'karakter250')
    e.const(9, 5)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'karakter400')
    e.const(9, 6)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'karakter630')
    e.const(9, 7)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'karakter1000')
    e.const(9, 8)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'karakter1600')
    e.const(9, 9)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'karakter2500')
    e.const(9, 10)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'karakter4000')
    e.const(9, 11)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'karakter6300')
    e.const(9, 12)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'karakter10000')
    e.const(9, 13)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'karakter16000')
    e.const(9, 14)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'volumeKiri')
    e.const(9, 15)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'volumeKanan')
    e.const(9, 16)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'perSaluran')
    e.const(9, 17)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'jalurRendah')
    e.const(9, 18)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'jalurTengah')
    e.const(9, 19)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'jalurTinggi')
    e.const(9, 20)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'kehangatan')
    e.const(9, 21)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'versiPengaturan')
    e.const(9, 22)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'laguBerbunyi')
    e.const(9, 23)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'labelPutar')
    e.const(9, 24)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'statusEqualizer')
    e.const(9, 25)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.teks(7, 'nadaBerbunyi')
    e.const(9, 26)
    e.r.mentah(struct.pack('<BBBB', 77, 7, 3, 9))
    e.const(9, 27)
    e.r.buat_larik(4, 9, e.p.indeks_tipe_dari(
        '[Ljava/lang/reflect/Field;'))
    e.const(9, 27)
    e.r.buat_larik(5, 9, e.p.indeks_tipe_dari('[I'))
    e.const(6, 0)
    e.tandai(L8)
    e.const(9, 27)
    e.lompat_jika(53, 6, 9, L9)
    e.r.mentah(struct.pack('<BBBB', 70, 7, 3, 6))
    e.const(8, 0)
    e.coba(L10, L11)
    e.virtual('Ljava/lang/Class;', 'getDeclaredField',
              ('Ljava/lang/reflect/Field;',
               ['Ljava/lang/String;']), [2, 7],
              hasil=8, objek=True)
    e.const(9, 1)
    e.virtual('Ljava/lang/reflect/Field;', 'setAccessible',
              ('V', ['Z']), [8, 9])
    e.r.mentah(struct.pack('<BBBB', 77, 8, 4, 6))
    e.const(9, 0)
    e.r.mentah(struct.pack('<BBBB', 75, 9, 5, 6))
    e.const(9, 22)
    e.lompat_jika(51, 6, 9, L12)
    e.const(9, 1)
    e.simpan(9, 'medanStatis', 'I')
    e.tandai(L12)
    e.tandai(L10)
    e.lompat(L13)
    e.tandai(L11)
    e.tangkap(9)
    e.coba(L14, L15)
    e.virtual('Ljava/lang/Class;', 'getDeclaredField',
              ('Ljava/lang/reflect/Field;',
               ['Ljava/lang/String;']), [1, 7],
              hasil=8, objek=True)
    e.const(9, 1)
    e.virtual('Ljava/lang/reflect/Field;', 'setAccessible',
              ('V', ['Z']), [8, 9])
    e.r.mentah(struct.pack('<BBBB', 77, 8, 4, 6))
    e.const(9, 1)
    e.r.mentah(struct.pack('<BBBB', 75, 9, 5, 6))
    e.tandai(L14)
    e.lompat(L13)
    e.tandai(L15)
    e.tangkap(9)
    e.const(8, 0)
    e.r.mentah(struct.pack('<BBBB', 77, 8, 4, 6))
    e.tandai(L13)
    e.const(9, 1)
    e.hitung(144, 6, 6, 9)
    e.lompat(L8)
    e.tandai(L9)
    e.simpan(5, 'milikMedan', '[I')
    e.simpan(4, 'medanHitung',
             '[Ljava/lang/reflect/Field;')
    e.tandai(L1)
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_bacamedanfloat(e):
    # Baca medan badan ter-cache menurut indeks, tanpa
    # getDeclaredField dan tanpa exception berkala.
    kelas = e.kelas_rf
    e.mulai(kelas, 'bacaMedanFloat', 10, 2, 2)
    L1 = e.label(); L2 = e.label(); L3 = e.label()
    L4 = e.label(); L5 = e.label(); L6 = e.label()
    L7 = e.label()
    e.sendiri('siapkanMedanHitung', ('V', []), [])
    e.ambil(0, 'medanHitung', '[Ljava/lang/reflect/Field;')
    e.lompat_nol(0, L1)
    e.r.mentah(struct.pack('<BBBB', 70, 1, 0, 8))
    e.lompat_nol(1, L1)
    e.ambil(3, 'milikMedan', '[I')
    e.r.mentah(struct.pack('<BBBB', 68, 4, 3, 8))
    e.lompat_nol(4, L2)
    e.ambil(2, 'konteks', 'Landroid/content/Context;')
    e.lompat_nol(2, L1)
    e.lompat(L3)
    e.tandai(L2)
    e.const(2, 0)
    e.tandai(L3)
    e.coba(L4, L5)
    e.virtual('Ljava/lang/reflect/Field;', 'get',
              ('Ljava/lang/Object;', ['Ljava/lang/Object;']),
              [1, 2], hasil=2, objek=True)
    e.tandai(L4)
    e.lompat(L6)
    e.tandai(L5)
    e.tangkap(2)
    e.kembali(9)
    e.tandai(L6)
    e.lompat_nol(2, L1)
    e.contoh(0, 2, 'Ljava/lang/Number;')
    e.lompat_nol(0, L7)
    e.cek(2, 'Ljava/lang/Number;')
    e.virtual('Ljava/lang/Number;', 'floatValue',
              ('F', []), [2], hasil=0)
    e.kembali(0)
    e.tandai(L7)
    e.contoh(0, 2, 'Ljava/lang/Boolean;')
    e.lompat_nol(0, L1)
    e.cek(2, 'Ljava/lang/Boolean;')
    e.virtual('Ljava/lang/Boolean;', 'booleanValue',
              ('Z', []), [2], hasil=0)
    e.r.mentah(struct.pack('<BB', 130, 0))
    e.kembali(0)
    e.tandai(L1)
    e.kembali(9)
    e.selesai()

def _rf_audio_runtimefrasa_tulismedanhitung(e):
    # Tulis balik medan badan ter-cache; medan yang tidak
    # ada di program ini dilewati diam-diam.
    kelas = e.kelas_rf
    e.mulai(kelas, 'tulisMedanHitung', 8, 2, 3)
    L1 = e.label(); L2 = e.label(); L3 = e.label()
    L4 = e.label(); L5 = e.label()
    e.sendiri('siapkanMedanHitung', ('V', []), [])
    e.ambil(0, 'medanHitung', '[Ljava/lang/reflect/Field;')
    e.lompat_nol(0, L1)
    e.r.mentah(struct.pack('<BBBB', 70, 1, 0, 6))
    e.lompat_nol(1, L1)
    e.ambil(3, 'milikMedan', '[I')
    e.r.mentah(struct.pack('<BBBB', 68, 4, 3, 6))
    e.lompat_nol(4, L2)
    e.ambil(2, 'konteks', 'Landroid/content/Context;')
    e.lompat_nol(2, L1)
    e.lompat(L3)
    e.tandai(L2)
    e.const(2, 0)
    e.tandai(L3)
    e.coba(L4, L5)
    e.virtual('Ljava/lang/reflect/Field;', 'set',
              ('V', ['Ljava/lang/Object;',
                     'Ljava/lang/Object;']), [1, 2, 7])
    e.tandai(L4)
    e.lompat(L1)
    e.tandai(L5)
    e.tangkap(2)
    e.tandai(L1)
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_tandaigagalputaran(e):
    # Gagal putaran dicatat supaya ekor utas menyinkronkan
    # status badan dengan pesan yang sama, lalu diumumkan
    # tepat sekali. Register pesan v9 sama register gores
    # umumkan pemanggil.
    kelas = e.kelas_rf
    e.mulai(kelas, 'tandaiGagalPutaran', 10, 1, 1)
    e.const(0, 1)
    e.simpan(0, 'gagalPutaran', 'I')
    e.simpan(9, 'pesanGagalPutaran', 'Ljava/lang/String;')
    e.sendiri('umumkan', ('V', ['Ljava/lang/String;']), [9])
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_sinkronstatusputar(e):
    # Ekor utas audio: laguBerbunyi, nadaBerbunyi,
    # labelPutar, statusEqualizer ditulis balik dari
    # keadaan nyata sebelum keadaanAudio dinolkan, jadi
    # ketuk Putar berikutnya tidak ditimpa utas lama.
    # Berhenti dari Bos: status badan Lagu/Nada dihentikan
    # tidak ditimpa.
    kelas = e.kelas_rf
    e.mulai(kelas, 'sinkronStatusPutar', 4, 0, 2)
    L1 = e.label(); L2 = e.label(); L3 = e.label()
    L4 = e.label(); L5 = e.label()
    e.const(0, 0)
    e.statis('Ljava/lang/Integer;', 'valueOf',
             ('Ljava/lang/Integer;', ['I']), [0],
             hasil=2, objek=True)
    e.const(0, 23)
    e.sendiri('tulisMedanHitung',
              ('V', ['I', 'Ljava/lang/Object;']), [0, 2])
    e.const(0, 26)
    e.sendiri('tulisMedanHitung',
              ('V', ['I', 'Ljava/lang/Object;']), [0, 2])
    e.teks(1, 'Putar')
    e.const(0, 24)
    e.sendiri('tulisMedanHitung',
              ('V', ['I', 'Ljava/lang/Object;']), [0, 1])
    e.ambil(0, 'mintaBerhenti', 'I')
    e.lompat_tidak_nol(0, L1)
    e.ambil(0, 'gagalPutaran', 'I')
    e.lompat_nol(0, L2)
    e.ambil(1, 'pesanGagalPutaran', 'Ljava/lang/String;')
    e.lompat_nol(1, L1)
    e.const(0, 25)
    e.sendiri('tulisMedanHitung',
              ('V', ['I', 'Ljava/lang/Object;']), [0, 1])
    e.lompat(L1)
    e.tandai(L2)
    e.ambil(3, 'modeAudio', 'I')
    e.lompat_tidak_nol(3, L3)
    e.teks(1, 'Lagu selesai')
    e.lompat(L5)
    e.tandai(L3)
    e.const(0, 1)
    e.lompat_jika(51, 3, 0, L4)
    e.teks(1, 'Nada contoh selesai')
    e.lompat(L5)
    e.tandai(L4)
    e.teks(1, 'Suara sintesis selesai')
    e.tandai(L5)
    e.const(0, 25)
    e.sendiri('tulisMedanHitung',
              ('V', ['I', 'Ljava/lang/Object;']), [0, 1])
    e.tandai(L1)
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_segarkanstatusputar(e):
    # onResume tiap layar: status/label badan disamakan
    # dengan keadaanAudio nyata. Menutup (3) dibiarkan,
    # status berhenti dari Bos tidak ditimpa.
    kelas = e.kelas_rf
    e.mulai(kelas, 'segarkanStatusPutar', 4, 0, 2)
    L1 = e.label(); L2 = e.label(); L3 = e.label()
    L4 = e.label(); L5 = e.label(); L6 = e.label()
    L7 = e.label()
    e.ambil(3, 'keadaanAudio', 'I')
    e.const(0, 1)
    e.lompat_jika(50, 3, 0, L1)
    e.const(0, 2)
    e.lompat_jika(50, 3, 0, L1)
    e.lompat_nol(3, L2)
    e.kembali()
    e.tandai(L2)
    e.const(0, 0)
    e.statis('Ljava/lang/Integer;', 'valueOf',
             ('Ljava/lang/Integer;', ['I']), [0],
             hasil=2, objek=True)
    e.const(0, 23)
    e.sendiri('tulisMedanHitung',
              ('V', ['I', 'Ljava/lang/Object;']), [0, 2])
    e.const(0, 26)
    e.sendiri('tulisMedanHitung',
              ('V', ['I', 'Ljava/lang/Object;']), [0, 2])
    e.teks(1, 'Putar')
    e.const(0, 24)
    e.sendiri('tulisMedanHitung',
              ('V', ['I', 'Ljava/lang/Object;']), [0, 1])
    e.kembali()
    e.tandai(L1)
    e.const(0, 1)
    e.statis('Ljava/lang/Integer;', 'valueOf',
             ('Ljava/lang/Integer;', ['I']), [0],
             hasil=2, objek=True)
    e.const(0, 23)
    e.sendiri('tulisMedanHitung',
              ('V', ['I', 'Ljava/lang/Object;']), [0, 2])
    e.ambil(3, 'modeAudio', 'I')
    e.const(0, 1)
    e.lompat_jika(50, 3, 0, L3)
    e.const(0, 0)
    e.tandai(L3)
    e.statis('Ljava/lang/Integer;', 'valueOf',
             ('Ljava/lang/Integer;', ['I']), [0],
             hasil=2, objek=True)
    e.const(0, 26)
    e.sendiri('tulisMedanHitung',
              ('V', ['I', 'Ljava/lang/Object;']), [0, 2])
    e.teks(1, 'Berhenti')
    e.const(0, 24)
    e.sendiri('tulisMedanHitung',
              ('V', ['I', 'Ljava/lang/Object;']), [0, 1])
    e.ambil(3, 'keadaanAudio', 'I')
    e.const(0, 2)
    e.lompat_jika(51, 3, 0, L4)
    e.teks(1, 'Lagu dijeda')
    e.lompat(L6)
    e.tandai(L4)
    e.ambil(3, 'modeAudio', 'I')
    e.lompat_tidak_nol(3, L5)
    e.teks(1, 'Lagu diputar')
    e.lompat(L6)
    e.tandai(L5)
    e.const(0, 1)
    e.lompat_jika(51, 3, 0, L7)
    e.teks(1, 'Nada contoh diputar')
    e.lompat(L6)
    e.tandai(L7)
    e.teks(1, 'Memutar suara sintesis Nusantara.')
    e.tandai(L6)
    e.const(0, 25)
    e.sendiri('tulisMedanHitung',
              ('V', ['I', 'Ljava/lang/Object;']), [0, 1])
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_tiduraudio(e):
    # Tidur singkat write nol sesaat; interupsi ditelan.
    kelas = e.kelas_rf
    e.mulai(kelas, 'tidurAudio', 4, 0, 2)
    L1 = e.label(); L2 = e.label()
    e.coba(L1, L2)
    e.r.mentah(struct.pack('<BBh', 0x16, 0, 10))
    e.statis('Ljava/lang/Thread;', 'sleep',
             ('V', ['J']), [0])
    e.tandai(L1)
    e.kembali()
    e.tandai(L2)
    e.tangkap(0)
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_bacapengaturaneq(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'bacaPengaturanEq', 8, 0, 4)
    L0 = e.label()
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L5 = e.label()
    L6 = e.label()
    L7 = e.label()
    L8 = e.label()
    L9 = e.label()
    L10 = e.label()
    L11 = e.label()
    L12 = e.label()
    L13 = e.label()
    L14 = e.label()
    L15 = e.label()
    L16 = e.label()
    L17 = e.label()
    L18 = e.label()
    L19 = e.label()
    L20 = e.label()
    L21 = e.label()
    L22 = e.label()
    L23 = e.label()
    L24 = e.label()
    L25 = e.label()
    L26 = e.label()
    L27 = e.label()
    L28 = e.label()
    L29 = e.label()
    L30 = e.label()
    L31 = e.label()
    L32 = e.label()
    L33 = e.label()
    L34 = e.label()
    L35 = e.label()
    L36 = e.label()
    L37 = e.label()
    L38 = e.label()
    L39 = e.label()
    L40 = e.label()
    L41 = e.label()
    L42 = e.label()
    L43 = e.label()
    L44 = e.label()
    L45 = e.label()
    L46 = e.label()
    L59 = e.label()
    L61 = e.label()
    # Hanya baca ulang dan hitung koefisien bila
    # versiPengaturan badan berubah (dinaikkan penangan
    # geser/preset lewat simpanDanTerapkan) atau laju
    # sampel berubah. Tanpa medan versi, atau model
    # cermin medan contoh, selalu baca ter-cache.
    e.ambil(0, 'pengaturanEq', '[F')
    e.lompat_tidak_nol(0, L46)
    e.const(1, 22)
    e.r.buat_larik(0, 1, e.p.indeks_tipe_dari('[F'))
    e.simpan(0, 'pengaturanEq', '[F')
    e.const(6, 0)
    e.lompat(L1)
    e.tandai(L46)
    e.const(1, 22)
    e.r.const_desimal(2, -1.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']),
              [1, 2], hasil=6)
    e.r.const_desimal(4, 0.0)
    e.hitung(45, 4, 6, 4)
    e.r.lompat_jika_nol(58, 4, L1)
    e.ambil(4, 'medanStatis', 'I')
    e.lompat_nol(4, L1)
    e.ambil(4, 'versiTerakhir', 'I')
    e.r.mentah(struct.pack('<BB', 130, (4 << 4) | 4))
    e.hitung(45, 4, 6, 4)
    e.r.lompat_jika_nol(57, 4, L1)
    e.ambil(4, 'lajuSampel', 'I')
    e.ambil(5, 'lajuTerakhir', 'I')
    e.lompat_jika(51, 4, 5, L1)
    e.kembali()
    e.tandai(L1)
    e.const(1, 0)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L2)
    e.r.const_desimal(3, -12.0)
    e.tandai(L2)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L3)
    e.r.const_desimal(3, 12.0)
    e.tandai(L3)
    e.const(4, 0)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 1)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L4)
    e.r.const_desimal(3, -12.0)
    e.tandai(L4)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L5)
    e.r.const_desimal(3, 12.0)
    e.tandai(L5)
    e.const(4, 1)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 2)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L6)
    e.r.const_desimal(3, -12.0)
    e.tandai(L6)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L7)
    e.r.const_desimal(3, 12.0)
    e.tandai(L7)
    e.const(4, 2)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 3)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L8)
    e.r.const_desimal(3, -12.0)
    e.tandai(L8)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L9)
    e.r.const_desimal(3, 12.0)
    e.tandai(L9)
    e.const(4, 3)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 4)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L10)
    e.r.const_desimal(3, -12.0)
    e.tandai(L10)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L11)
    e.r.const_desimal(3, 12.0)
    e.tandai(L11)
    e.const(4, 4)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 5)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L12)
    e.r.const_desimal(3, -12.0)
    e.tandai(L12)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L13)
    e.r.const_desimal(3, 12.0)
    e.tandai(L13)
    e.const(4, 5)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 6)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L14)
    e.r.const_desimal(3, -12.0)
    e.tandai(L14)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L15)
    e.r.const_desimal(3, 12.0)
    e.tandai(L15)
    e.const(4, 6)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 7)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L16)
    e.r.const_desimal(3, -12.0)
    e.tandai(L16)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L17)
    e.r.const_desimal(3, 12.0)
    e.tandai(L17)
    e.const(4, 7)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 8)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L18)
    e.r.const_desimal(3, -12.0)
    e.tandai(L18)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L19)
    e.r.const_desimal(3, 12.0)
    e.tandai(L19)
    e.const(4, 8)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 9)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L20)
    e.r.const_desimal(3, -12.0)
    e.tandai(L20)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L21)
    e.r.const_desimal(3, 12.0)
    e.tandai(L21)
    e.const(4, 9)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 10)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L22)
    e.r.const_desimal(3, -12.0)
    e.tandai(L22)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L23)
    e.r.const_desimal(3, 12.0)
    e.tandai(L23)
    e.const(4, 10)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 11)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L24)
    e.r.const_desimal(3, -12.0)
    e.tandai(L24)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L25)
    e.r.const_desimal(3, 12.0)
    e.tandai(L25)
    e.const(4, 11)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 12)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L26)
    e.r.const_desimal(3, -12.0)
    e.tandai(L26)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L27)
    e.r.const_desimal(3, 12.0)
    e.tandai(L27)
    e.const(4, 12)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 13)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L28)
    e.r.const_desimal(3, -12.0)
    e.tandai(L28)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L29)
    e.r.const_desimal(3, 12.0)
    e.tandai(L29)
    e.const(4, 13)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 14)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L30)
    e.r.const_desimal(3, -12.0)
    e.tandai(L30)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L31)
    e.r.const_desimal(3, 12.0)
    e.tandai(L31)
    e.const(4, 14)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 15)
    e.r.const_desimal(2, 80.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, 0.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L32)
    e.r.const_desimal(3, 0.0)
    e.tandai(L32)
    e.r.const_desimal(4, 100.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L33)
    e.r.const_desimal(3, 100.0)
    e.tandai(L33)
    e.const(4, 15)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 16)
    e.r.const_desimal(2, 80.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, 0.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L34)
    e.r.const_desimal(3, 0.0)
    e.tandai(L34)
    e.r.const_desimal(4, 100.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L35)
    e.r.const_desimal(3, 100.0)
    e.tandai(L35)
    e.const(4, 16)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 17)
    e.r.const_desimal(2, 1.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, 0.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L36)
    e.r.const_desimal(3, 0.0)
    e.tandai(L36)
    e.r.const_desimal(4, 1.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L37)
    e.r.const_desimal(3, 1.0)
    e.tandai(L37)
    e.const(4, 17)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 18)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L38)
    e.r.const_desimal(3, -12.0)
    e.tandai(L38)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L39)
    e.r.const_desimal(3, 12.0)
    e.tandai(L39)
    e.const(4, 18)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 19)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L40)
    e.r.const_desimal(3, -12.0)
    e.tandai(L40)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L41)
    e.r.const_desimal(3, 12.0)
    e.tandai(L41)
    e.const(4, 19)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 20)
    e.r.const_desimal(2, 0.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, -12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L42)
    e.r.const_desimal(3, -12.0)
    e.tandai(L42)
    e.r.const_desimal(4, 12.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L43)
    e.r.const_desimal(3, 12.0)
    e.tandai(L43)
    e.const(4, 20)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.const(1, 21)
    e.r.const_desimal(2, 1.0)
    e.sendiri('bacaMedanFloat', ('F', ['I', 'F']), [1, 2], hasil=3)
    e.r.const_desimal(4, 0.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(59, 4, L44)
    e.r.const_desimal(3, 0.0)
    e.tandai(L44)
    e.r.const_desimal(4, 1.0)
    e.hitung(45, 4, 3, 4)
    e.r.lompat_jika_nol(61, 4, L45)
    e.r.const_desimal(3, 1.0)
    e.tandai(L45)
    e.const(4, 21)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 0, 4))
    e.r.mentah(struct.pack('<BB', 135, (4 << 4) | 6))
    e.simpan(4, 'versiTerakhir', 'I')
    e.ambil(4, 'lajuSampel', 'I')
    e.simpan(4, 'lajuTerakhir', 'I')
    e.sendiri('hitungKoefisien', ('V', []), [])
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_hitungkoefisien(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'hitungKoefisien', 14, 0, 5)
    L0 = e.label()
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L5 = e.label()
    L7 = e.label()
    L59 = e.label()
    e.ambil(0, 'pengaturanEq', '[F')
    e.lompat_tidak_nol(0, L1)
    e.kembali()
    e.tandai(L1)
    e.ambil(1, 'koefisienEq', '[F')
    e.lompat_tidak_nol(1, L2)
    e.const(2, 86)
    e.r.buat_larik(1, 2, e.p.indeks_tipe_dari('[F'))
    e.simpan(1, 'koefisienEq', '[F')
    e.tandai(L2)
    e.ambil(2, 'keadaanSaringan', '[F')
    e.lompat_tidak_nol(2, L3)
    e.const(3, 124)
    e.r.buat_larik(2, 3, e.p.indeks_tipe_dari('[F'))
    e.simpan(2, 'keadaanSaringan', '[F')
    e.tandai(L3)
    e.ambil(2, 'lajuSampel', 'I')
    e.lompat_tidak_nol(2, L4)
    e.const(2, 44100)
    e.simpan(2, 'lajuSampel', 'I')
    e.tandai(L4)
    e.r.mentah(struct.pack('<BB', 130, (2 << 4) | 3))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4636553584759147439))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    e.statis('Ljava/lang/Math;', 'tan', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.const_desimal(5, 0.3125)
    e.hitung(166, 6, 4, 5)
    e.hitung(168, 6, 4, 6)
    e.r.const_desimal(7, 1.0)
    e.hitung(166, 6, 6, 7)
    e.hitung(169, 6, 7, 6)
    e.const(2, 0)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(168, 7, 4, 6)
    e.const(2, 1)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.hitung(168, 7, 4, 7)
    e.const(2, 2)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 0)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 7, 7, 6)
    e.hitung(168, 7, 5, 7)
    e.const(2, 3)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4639067555018759936))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    e.statis('Ljava/lang/Math;', 'tan', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.const_desimal(5, 0.2)
    e.hitung(166, 6, 4, 5)
    e.hitung(168, 6, 4, 6)
    e.r.const_desimal(7, 1.0)
    e.hitung(166, 6, 6, 7)
    e.hitung(169, 6, 7, 6)
    e.const(2, 4)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(168, 7, 4, 6)
    e.const(2, 5)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.hitung(168, 7, 4, 7)
    e.const(2, 6)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 1)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 7, 7, 6)
    e.hitung(168, 7, 5, 7)
    e.const(2, 7)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4640836114456767046))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    e.statis('Ljava/lang/Math;', 'tan', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.const_desimal(5, 0.2777777777777778)
    e.hitung(166, 6, 4, 5)
    e.hitung(168, 6, 4, 6)
    e.r.const_desimal(7, 1.0)
    e.hitung(166, 6, 6, 7)
    e.hitung(169, 6, 7, 6)
    e.const(2, 8)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(168, 7, 4, 6)
    e.const(2, 9)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.hitung(168, 7, 4, 7)
    e.const(2, 10)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 2)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 7, 7, 6)
    e.hitung(168, 7, 5, 7)
    e.const(2, 11)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4644234364435383099))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    e.statis('Ljava/lang/Math;', 'tan', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.const_desimal(5, 0.35714285714285715)
    e.hitung(166, 6, 4, 5)
    e.hitung(168, 6, 4, 6)
    e.r.const_desimal(7, 1.0)
    e.hitung(166, 6, 6, 7)
    e.hitung(169, 6, 7, 6)
    e.const(2, 12)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(168, 7, 4, 6)
    e.const(2, 13)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.hitung(168, 7, 4, 7)
    e.const(2, 14)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 3)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 7, 7, 6)
    e.hitung(168, 7, 5, 7)
    e.const(2, 15)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4647550413381646430))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    e.statis('Ljava/lang/Math;', 'tan', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.const_desimal(5, 0.4347826086956522)
    e.hitung(166, 6, 4, 5)
    e.hitung(168, 6, 4, 6)
    e.r.const_desimal(7, 1.0)
    e.hitung(166, 6, 6, 7)
    e.hitung(169, 6, 7, 6)
    e.const(2, 16)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(168, 7, 4, 6)
    e.const(2, 17)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.hitung(168, 7, 4, 7)
    e.const(2, 18)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 4)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 7, 7, 6)
    e.hitung(168, 7, 5, 7)
    e.const(2, 19)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4650119651123696649))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    e.statis('Ljava/lang/Math;', 'tan', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.const_desimal(5, 0.45454545454545453)
    e.hitung(166, 6, 4, 5)
    e.hitung(168, 6, 4, 6)
    e.r.const_desimal(7, 1.0)
    e.hitung(166, 6, 6, 7)
    e.hitung(169, 6, 7, 6)
    e.const(2, 20)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(168, 7, 4, 6)
    e.const(2, 21)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.hitung(168, 7, 4, 7)
    e.const(2, 22)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 5)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 7, 7, 6)
    e.hitung(168, 7, 5, 7)
    e.const(2, 23)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4653241563690124091))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    e.statis('Ljava/lang/Math;', 'tan', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.const_desimal(5, 0.47619047619047616)
    e.hitung(166, 6, 4, 5)
    e.hitung(168, 6, 4, 6)
    e.r.const_desimal(7, 1.0)
    e.hitung(166, 6, 6, 7)
    e.hitung(169, 6, 7, 6)
    e.const(2, 24)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(168, 7, 4, 6)
    e.const(2, 25)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.hitung(168, 7, 4, 7)
    e.const(2, 26)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 6)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 7, 7, 6)
    e.hitung(168, 7, 5, 7)
    e.const(2, 27)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4656419443930293117))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    e.statis('Ljava/lang/Math;', 'tan', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.const_desimal(5, 0.5)
    e.hitung(166, 6, 4, 5)
    e.hitung(168, 6, 4, 6)
    e.r.const_desimal(7, 1.0)
    e.hitung(166, 6, 6, 7)
    e.hitung(169, 6, 7, 6)
    e.const(2, 28)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(168, 7, 4, 6)
    e.const(2, 29)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.hitung(168, 7, 4, 7)
    e.const(2, 30)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 7)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 7, 7, 6)
    e.hitung(168, 7, 5, 7)
    e.const(2, 31)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4659126850378437641))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    e.statis('Ljava/lang/Math;', 'tan', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.const_desimal(5, 0.5)
    e.hitung(166, 6, 4, 5)
    e.hitung(168, 6, 4, 6)
    e.r.const_desimal(7, 1.0)
    e.hitung(166, 6, 6, 7)
    e.hitung(169, 6, 7, 6)
    e.const(2, 32)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(168, 7, 4, 6)
    e.const(2, 33)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.hitung(168, 7, 4, 7)
    e.const(2, 34)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 8)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 7, 7, 6)
    e.hitung(168, 7, 5, 7)
    e.const(2, 35)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4662248762944865083))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    e.statis('Ljava/lang/Math;', 'tan', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.const_desimal(5, 0.5263157894736842)
    e.hitung(166, 6, 4, 5)
    e.hitung(168, 6, 4, 6)
    e.r.const_desimal(7, 1.0)
    e.hitung(166, 6, 6, 7)
    e.hitung(169, 6, 7, 6)
    e.const(2, 36)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(168, 7, 4, 6)
    e.const(2, 37)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.hitung(168, 7, 4, 7)
    e.const(2, 38)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 9)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 7, 7, 6)
    e.hitung(168, 7, 5, 7)
    e.const(2, 39)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4665357558831986956))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    e.statis('Ljava/lang/Math;', 'tan', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.const_desimal(5, 0.5405405405405405)
    e.hitung(166, 6, 4, 5)
    e.hitung(168, 6, 4, 6)
    e.r.const_desimal(7, 1.0)
    e.hitung(166, 6, 6, 7)
    e.hitung(169, 6, 7, 6)
    e.const(2, 40)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(168, 7, 4, 6)
    e.const(2, 41)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.hitung(168, 7, 4, 7)
    e.const(2, 42)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 10)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 7, 7, 6)
    e.hitung(168, 7, 5, 7)
    e.const(2, 43)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4668134049633178633))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    e.statis('Ljava/lang/Math;', 'tan', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.const_desimal(5, 0.5555555555555556)
    e.hitung(166, 6, 4, 5)
    e.hitung(168, 6, 4, 6)
    e.r.const_desimal(7, 1.0)
    e.hitung(166, 6, 6, 7)
    e.hitung(169, 6, 7, 6)
    e.const(2, 44)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(168, 7, 4, 6)
    e.const(2, 45)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.hitung(168, 7, 4, 7)
    e.const(2, 46)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 11)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 7, 7, 6)
    e.hitung(168, 7, 5, 7)
    e.const(2, 47)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4671169606758297134))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    e.statis('Ljava/lang/Math;', 'tan', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.const_desimal(5, 0.5882352941176471)
    e.hitung(166, 6, 4, 5)
    e.hitung(168, 6, 4, 6)
    e.r.const_desimal(7, 1.0)
    e.hitung(166, 6, 6, 7)
    e.hitung(169, 6, 7, 6)
    e.const(2, 48)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(168, 7, 4, 6)
    e.const(2, 49)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.hitung(168, 7, 4, 7)
    e.const(2, 50)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 12)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 7, 7, 6)
    e.hitung(168, 7, 5, 7)
    e.const(2, 51)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4674364758086727948))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    e.statis('Ljava/lang/Math;', 'tan', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.const_desimal(5, 0.625)
    e.hitung(166, 6, 4, 5)
    e.hitung(168, 6, 4, 6)
    e.r.const_desimal(7, 1.0)
    e.hitung(166, 6, 6, 7)
    e.hitung(169, 6, 7, 6)
    e.const(2, 52)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(168, 7, 4, 6)
    e.const(2, 53)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.hitung(168, 7, 4, 7)
    e.const(2, 54)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 13)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 7, 7, 6)
    e.hitung(168, 7, 5, 7)
    e.const(2, 55)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4677141248887919625))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    e.statis('Ljava/lang/Math;', 'tan', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.const_desimal(5, 0.6896551724137931)
    e.hitung(166, 6, 4, 5)
    e.hitung(168, 6, 4, 6)
    e.r.const_desimal(7, 1.0)
    e.hitung(166, 6, 6, 7)
    e.hitung(169, 6, 7, 6)
    e.const(2, 56)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(168, 7, 4, 6)
    e.const(2, 57)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.hitung(168, 7, 4, 7)
    e.const(2, 58)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 14)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 7, 7, 6)
    e.hitung(168, 7, 5, 7)
    e.const(2, 59)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4649843313711508038))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    # Salin double wajib move-wide, bukan dua move
    # kategori1 atas paruh wide (ditolak ART).
    e.pindah(10, 8, objek=2)
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [10], hasil=10)
    e.statis('Ljava/lang/Math;', 'cos', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BBq', 0x18, 12, 4604544271217802189))
    e.hitung(173, 10, 10, 12)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.mentah(struct.pack('<BB', 140, (10 << 4) | 5))
    e.r.const_desimal(6, 1.0)
    e.hitung(166, 7, 6, 5)
    e.hitung(167, 6, 6, 4)
    e.r.const_desimal(5, 2.0)
    e.hitung(169, 6, 6, 5)
    e.hitung(169, 6, 6, 7)
    e.const(2, 60)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(166, 6, 6, 6)
    e.const(2, 61)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.r.const_desimal(5, 2.0)
    e.hitung(169, 6, 6, 5)
    e.const(2, 62)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.r.mentah(struct.pack('<BB', 140, (10 << 4) | 5))
    e.r.const_desimal(6, 1.0)
    e.hitung(166, 7, 6, 5)
    e.hitung(166, 6, 4, 4)
    e.r.mentah(struct.pack('<BB', 127, (6 << 4) | 6))
    e.hitung(169, 6, 6, 7)
    e.const(2, 63)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 6, 6, 5)
    e.hitung(169, 6, 6, 7)
    e.const(2, 64)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4649843313711508038))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    # Salin double wajib move-wide, bukan dua move
    # kategori1 atas paruh wide (ditolak ART).
    e.pindah(10, 8, objek=2)
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [10], hasil=10)
    e.statis('Ljava/lang/Math;', 'cos', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BBq', 0x18, 12, 4604544271217802189))
    e.hitung(173, 10, 10, 12)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.mentah(struct.pack('<BB', 140, (10 << 4) | 5))
    e.r.const_desimal(6, 1.0)
    e.hitung(166, 7, 6, 5)
    e.hitung(166, 6, 6, 4)
    e.r.const_desimal(5, 2.0)
    e.hitung(169, 6, 6, 5)
    e.hitung(169, 6, 6, 7)
    e.const(2, 65)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(166, 6, 6, 6)
    e.r.mentah(struct.pack('<BB', 127, (6 << 4) | 6))
    e.const(2, 66)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.r.mentah(struct.pack('<BB', 127, (6 << 4) | 6))
    e.r.const_desimal(5, 2.0)
    e.hitung(169, 6, 6, 5)
    e.const(2, 67)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.r.mentah(struct.pack('<BB', 140, (10 << 4) | 5))
    e.r.const_desimal(6, 1.0)
    e.hitung(166, 7, 6, 5)
    e.hitung(166, 6, 4, 4)
    e.r.mentah(struct.pack('<BB', 127, (6 << 4) | 6))
    e.hitung(169, 6, 6, 7)
    e.const(2, 68)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 6, 6, 5)
    e.hitung(169, 6, 6, 7)
    e.const(2, 69)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4670910540434370311))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    # Salin double wajib move-wide, bukan dua move
    # kategori1 atas paruh wide (ditolak ART).
    e.pindah(10, 8, objek=2)
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [10], hasil=10)
    e.statis('Ljava/lang/Math;', 'cos', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BBq', 0x18, 12, 4604544271217802189))
    e.hitung(173, 10, 10, 12)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.mentah(struct.pack('<BB', 140, (10 << 4) | 5))
    e.r.const_desimal(6, 1.0)
    e.hitung(166, 7, 6, 5)
    e.hitung(167, 6, 6, 4)
    e.r.const_desimal(5, 2.0)
    e.hitung(169, 6, 6, 5)
    e.hitung(169, 6, 6, 7)
    e.const(2, 70)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(166, 6, 6, 6)
    e.const(2, 71)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.r.const_desimal(5, 2.0)
    e.hitung(169, 6, 6, 5)
    e.const(2, 72)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.r.mentah(struct.pack('<BB', 140, (10 << 4) | 5))
    e.r.const_desimal(6, 1.0)
    e.hitung(166, 7, 6, 5)
    e.hitung(166, 6, 4, 4)
    e.r.mentah(struct.pack('<BB', 127, (6 << 4) | 6))
    e.hitung(169, 6, 6, 7)
    e.const(2, 73)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 6, 6, 5)
    e.hitung(169, 6, 6, 7)
    e.const(2, 74)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.r.mentah(struct.pack('<BBq', 0x18, 8, 4670910540434370311))
    e.r.mentah(struct.pack('<BB', 137, (3 << 4) | 10))
    e.hitung(174, 8, 8, 10)
    # Salin double wajib move-wide, bukan dua move
    # kategori1 atas paruh wide (ditolak ART).
    e.pindah(10, 8, objek=2)
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [10], hasil=10)
    e.statis('Ljava/lang/Math;', 'cos', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BBq', 0x18, 12, 4604544271217802189))
    e.hitung(173, 10, 10, 12)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 4))
    e.r.mentah(struct.pack('<BB', 140, (10 << 4) | 5))
    e.r.const_desimal(6, 1.0)
    e.hitung(166, 7, 6, 5)
    e.hitung(166, 6, 6, 4)
    e.r.const_desimal(5, 2.0)
    e.hitung(169, 6, 6, 5)
    e.hitung(169, 6, 6, 7)
    e.const(2, 75)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.hitung(166, 6, 6, 6)
    e.r.mentah(struct.pack('<BB', 127, (6 << 4) | 6))
    e.const(2, 76)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.r.mentah(struct.pack('<BB', 127, (6 << 4) | 6))
    e.r.const_desimal(5, 2.0)
    e.hitung(169, 6, 6, 5)
    e.const(2, 77)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.r.mentah(struct.pack('<BB', 140, (10 << 4) | 5))
    e.r.const_desimal(6, 1.0)
    e.hitung(166, 7, 6, 5)
    e.hitung(166, 6, 4, 4)
    e.r.mentah(struct.pack('<BB', 127, (6 << 4) | 6))
    e.hitung(169, 6, 6, 7)
    e.const(2, 78)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.r.const_desimal(6, 1.0)
    e.hitung(167, 6, 6, 5)
    e.hitung(169, 6, 6, 7)
    e.const(2, 79)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 2))
    e.const(2, 18)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.const(2, 80)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 19)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.const(2, 81)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 20)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4626322717216342016))
    e.hitung(174, 8, 8, 10)
    e.r.mentah(struct.pack('<BBq', 0x18, 10, 4621819117588971520))
    e.statis('Ljava/lang/Math;', 'pow', ('D', ['D', 'D']), [10, 8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.const(2, 82)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 15)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.const_desimal(6, 100.0)
    e.hitung(169, 7, 7, 6)
    e.hitung(168, 7, 7, 7)
    e.const(2, 83)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 16)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.const_desimal(6, 100.0)
    e.hitung(169, 7, 7, 6)
    e.hitung(168, 7, 7, 7)
    e.const(2, 84)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.const(2, 17)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.r.const_desimal(6, 0.5)
    e.hitung(45, 7, 7, 6)
    e.r.lompat_jika_nol(59, 7, L5)
    e.const(2, 83)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 1, 2))
    e.const(2, 84)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.tandai(L5)
    e.const(2, 21)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 2))
    e.const(2, 85)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 2))
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_saringbiquad(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'saringBiquad', 8, 3, 3)
    e.ambil(0, 'koefisienEq', '[F')
    e.ambil(1, 'keadaanSaringan', '[F')
    e.r.mentah(struct.pack('<BBBB', 68, 2, 0, 6))
    e.hitung(168, 2, 2, 5)
    e.const(3, 1)
    e.hitung(144, 3, 6, 3)
    e.r.mentah(struct.pack('<BBBB', 68, 3, 0, 3))
    e.const(4, 0)
    e.hitung(144, 4, 7, 4)
    e.r.mentah(struct.pack('<BBBB', 68, 4, 1, 4))
    e.hitung(168, 3, 3, 4)
    e.hitung(166, 2, 2, 3)
    e.const(3, 2)
    e.hitung(144, 3, 6, 3)
    e.r.mentah(struct.pack('<BBBB', 68, 3, 0, 3))
    e.const(4, 1)
    e.hitung(144, 4, 7, 4)
    e.r.mentah(struct.pack('<BBBB', 68, 4, 1, 4))
    e.hitung(168, 3, 3, 4)
    e.hitung(166, 2, 2, 3)
    e.const(3, 3)
    e.hitung(144, 3, 6, 3)
    e.r.mentah(struct.pack('<BBBB', 68, 3, 0, 3))
    e.const(4, 2)
    e.hitung(144, 4, 7, 4)
    e.r.mentah(struct.pack('<BBBB', 68, 4, 1, 4))
    e.hitung(168, 3, 3, 4)
    e.hitung(167, 2, 2, 3)
    e.const(3, 4)
    e.hitung(144, 3, 6, 3)
    e.r.mentah(struct.pack('<BBBB', 68, 3, 0, 3))
    e.const(4, 3)
    e.hitung(144, 4, 7, 4)
    e.r.mentah(struct.pack('<BBBB', 68, 4, 1, 4))
    e.hitung(168, 3, 3, 4)
    e.hitung(167, 2, 2, 3)
    e.r.mentah(struct.pack('<BBBB', 68, 3, 1, 7))
    e.const(4, 1)
    e.hitung(144, 4, 7, 4)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 1, 4))
    e.r.mentah(struct.pack('<BBBB', 75, 5, 1, 7))
    e.const(4, 2)
    e.hitung(144, 4, 7, 4)
    e.r.mentah(struct.pack('<BBBB', 68, 3, 1, 4))
    e.const(4, 3)
    e.hitung(144, 4, 7, 4)
    e.r.mentah(struct.pack('<BBBB', 75, 3, 1, 4))
    e.const(4, 2)
    e.hitung(144, 4, 7, 4)
    e.r.mentah(struct.pack('<BBBB', 75, 2, 1, 4))
    e.kembali(2)
    e.selesai()

def _rf_audio_runtimefrasa_prosessaluran(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'prosesSaluran', 12, 2, 4)
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L5 = e.label()
    L53 = e.label()
    L58 = e.label()
    L59 = e.label()
    L61 = e.label()
    e.ambil(0, 'koefisienEq', '[F')
    e.ambil(1, 'keadaanSaringan', '[F')
    e.pindah(2, 10)
    e.const(3, 85)
    e.r.mentah(struct.pack('<BBBB', 68, 4, 0, 3))
    e.r.const_desimal(5, 0.5)
    e.hitung(45, 4, 4, 5)
    e.r.lompat_jika_nol(58, 4, L1)
    e.r.const_desimal(4, 1.35)
    e.hitung(168, 4, 4, 2)
    e.hitung(168, 5, 4, 4)
    e.r.const_desimal(6, 27.0)
    e.hitung(166, 7, 6, 5)
    e.hitung(168, 7, 4, 7)
    e.r.const_desimal(8, 9.0)
    e.hitung(168, 8, 8, 5)
    e.hitung(166, 8, 6, 8)
    e.hitung(169, 7, 7, 8)
    e.r.const_desimal(4, 1.35)
    e.hitung(169, 2, 7, 4)
    e.tandai(L1)
    e.pindah(10, 2)
    e.const(3, 0)
    e.tandai(L2)
    e.const(4, 15)
    e.lompat_jika(53, 3, 4, L3)
    e.const(4, 30)
    e.hitung(146, 4, 11, 4)
    e.hitung(144, 4, 4, 3)
    e.hitung(144, 4, 4, 3)
    e.r.mentah(struct.pack('<BBBB', 68, 5, 1, 4))
    e.const(6, 1)
    e.hitung(144, 6, 4, 6)
    e.r.mentah(struct.pack('<BBBB', 68, 6, 1, 6))
    e.hitung(167, 7, 10, 6)
    e.hitung(144, 8, 3, 3)
    e.hitung(144, 8, 8, 8)
    e.r.mentah(struct.pack('<BBBB', 68, 9, 0, 8))
    e.hitung(168, 9, 9, 5)
    e.const(6, 1)
    e.hitung(144, 6, 8, 6)
    e.r.mentah(struct.pack('<BBBB', 68, 6, 0, 6))
    e.hitung(168, 6, 6, 7)
    e.hitung(166, 9, 9, 6)
    e.const(6, 1)
    e.hitung(144, 6, 4, 6)
    e.r.mentah(struct.pack('<BBBB', 68, 6, 1, 6))
    e.const(7, 1)
    e.hitung(144, 7, 8, 7)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 7))
    e.hitung(168, 7, 7, 5)
    e.hitung(166, 6, 6, 7)
    e.const(7, 1)
    e.hitung(144, 7, 4, 7)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 1, 7))
    e.hitung(167, 7, 10, 7)
    e.const(5, 2)
    e.hitung(144, 5, 8, 5)
    e.r.mentah(struct.pack('<BBBB', 68, 5, 0, 5))
    e.hitung(168, 5, 5, 7)
    e.hitung(166, 6, 6, 5)
    e.r.mentah(struct.pack('<BBBB', 68, 5, 1, 4))
    e.hitung(166, 7, 9, 9)
    e.hitung(167, 7, 7, 5)
    e.r.mentah(struct.pack('<BBBB', 75, 7, 1, 4))
    e.const(5, 1)
    e.hitung(144, 5, 4, 5)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 1, 5))
    e.hitung(166, 6, 6, 6)
    e.hitung(167, 6, 6, 7)
    e.r.mentah(struct.pack('<BBBB', 75, 6, 1, 5))
    e.const(5, 3)
    e.hitung(144, 5, 8, 5)
    e.r.mentah(struct.pack('<BBBB', 68, 5, 0, 5))
    e.hitung(168, 5, 5, 9)
    e.hitung(166, 2, 2, 5)
    e.const(4, 1)
    e.hitung(144, 3, 3, 4)
    e.lompat(L2)
    e.tandai(L3)
    e.const(3, 32)
    e.hitung(146, 3, 11, 3)
    e.const(4, 60)
    e.hitung(144, 3, 3, 4)
    e.const(5, 60)
    e.sendiri('saringBiquad', ('F', ['F', 'I', 'I']), [2, 5, 3], hasil=4)
    e.const(5, 60)
    e.const(6, 4)
    e.hitung(144, 6, 3, 6)
    e.sendiri('saringBiquad', ('F', ['F', 'I', 'I']), [4, 5, 6], hasil=4)
    e.const(6, 65)
    e.const(7, 8)
    e.hitung(144, 7, 3, 7)
    e.sendiri('saringBiquad', ('F', ['F', 'I', 'I']), [2, 6, 7], hasil=5)
    e.const(6, 65)
    e.const(7, 12)
    e.hitung(144, 7, 3, 7)
    e.sendiri('saringBiquad', ('F', ['F', 'I', 'I']), [5, 6, 7], hasil=5)
    e.const(7, 70)
    e.const(8, 16)
    e.hitung(144, 8, 3, 8)
    e.sendiri('saringBiquad', ('F', ['F', 'I', 'I']), [5, 7, 8], hasil=6)
    e.const(7, 70)
    e.const(8, 20)
    e.hitung(144, 8, 3, 8)
    e.sendiri('saringBiquad', ('F', ['F', 'I', 'I']), [6, 7, 8], hasil=6)
    e.const(8, 75)
    e.const(9, 24)
    e.hitung(144, 9, 3, 9)
    e.sendiri('saringBiquad', ('F', ['F', 'I', 'I']), [5, 8, 9], hasil=7)
    e.const(8, 75)
    e.const(9, 28)
    e.hitung(144, 9, 3, 9)
    e.sendiri('saringBiquad', ('F', ['F', 'I', 'I']), [7, 8, 9], hasil=7)
    e.const(8, 80)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 8))
    e.hitung(168, 4, 4, 8)
    e.const(8, 81)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 8))
    e.hitung(168, 6, 6, 8)
    e.const(8, 82)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 8))
    e.hitung(168, 7, 7, 8)
    e.hitung(166, 2, 4, 6)
    e.hitung(166, 2, 2, 7)
    e.r.const_desimal(4, 0.89)
    e.hitung(45, 5, 2, 4)
    e.r.lompat_jika_nol(61, 5, L4)
    e.hitung(167, 5, 2, 4)
    e.r.const_desimal(6, 0.25)
    e.hitung(168, 5, 5, 6)
    e.hitung(166, 2, 4, 5)
    e.tandai(L4)
    e.r.const_desimal(4, -0.89)
    e.hitung(45, 5, 2, 4)
    e.r.lompat_jika_nol(59, 5, L5)
    e.hitung(167, 5, 2, 4)
    e.r.const_desimal(6, 0.25)
    e.hitung(168, 5, 5, 6)
    e.hitung(166, 2, 4, 5)
    e.tandai(L5)
    e.const(3, 83)
    e.hitung(144, 3, 3, 11)
    e.r.mentah(struct.pack('<BBBB', 68, 3, 0, 3))
    e.hitung(168, 2, 2, 3)
    e.kembali(2)
    e.selesai()

def _rf_audio_runtimefrasa_prosespenampung(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'prosesPenampung', 8, 2, 3)
    L0 = e.label()
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L5 = e.label()
    L6 = e.label()
    L7 = e.label()
    L53 = e.label()
    L59 = e.label()
    L61 = e.label()
    e.const(0, 0)
    e.tandai(L1)
    e.lompat_jika(53, 0, 7, L2)
    e.pindah(3, 0)
    e.r.mentah(struct.pack('<BBBB', 74, 1, 6, 3))
    e.r.mentah(struct.pack('<BB', 130, (1 << 4) | 1))
    e.r.const_desimal(2, 32768.0)
    e.hitung(169, 1, 1, 2)
    e.const(2, 0)
    e.sendiri('prosesSaluran', ('F', ['F', 'I']), [1, 2], hasil=1)
    e.r.const_desimal(2, -1.0)
    e.hitung(45, 2, 1, 2)
    e.r.lompat_jika_nol(59, 2, L3)
    e.r.const_desimal(1, -1.0)
    e.tandai(L3)
    e.r.const_desimal(2, 1.0)
    e.hitung(45, 2, 1, 2)
    e.r.lompat_jika_nol(61, 2, L4)
    e.r.const_desimal(1, 1.0)
    e.tandai(L4)
    e.r.const_desimal(2, 32767.0)
    e.hitung(168, 1, 1, 2)
    e.r.mentah(struct.pack('<BB', 135, (1 << 4) | 1))
    e.r.mentah(struct.pack('<BBBB', 81, 1, 6, 3))
    e.const(3, 1)
    e.hitung(144, 3, 0, 3)
    e.r.mentah(struct.pack('<BBBB', 74, 1, 6, 3))
    e.r.mentah(struct.pack('<BB', 130, (1 << 4) | 1))
    e.r.const_desimal(2, 32768.0)
    e.hitung(169, 1, 1, 2)
    e.const(2, 1)
    e.sendiri('prosesSaluran', ('F', ['F', 'I']), [1, 2], hasil=1)
    e.r.const_desimal(2, -1.0)
    e.hitung(45, 2, 1, 2)
    e.r.lompat_jika_nol(59, 2, L5)
    e.r.const_desimal(1, -1.0)
    e.tandai(L5)
    e.r.const_desimal(2, 1.0)
    e.hitung(45, 2, 1, 2)
    e.r.lompat_jika_nol(61, 2, L6)
    e.r.const_desimal(1, 1.0)
    e.tandai(L6)
    e.r.const_desimal(2, 32767.0)
    e.hitung(168, 1, 1, 2)
    e.r.mentah(struct.pack('<BB', 135, (1 << 4) | 1))
    e.r.mentah(struct.pack('<BBBB', 81, 1, 6, 3))
    e.const(3, 2)
    e.hitung(144, 0, 0, 3)
    e.lompat(L1)
    e.tandai(L2)
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_pilihlagu(e):
    # BAGIAN PEMILIH LAGU (terpisah dari pemutar dan
    # equalizer/crossover). Perilaku pemilih kembali
    # persis v1.0.12 yang terbukti bisa memilih di HP
    # Bos: satu intent OPEN_DOCUMENT tanpa addFlags,
    # tanpa cadangan GET_CONTENT, umumkan Pilih berkas
    # lagu, galat intent diumumkan tidak bisa dibuka.
    # Diagnostik v1.0.13 (pasangPenangkapCrash,
    # umumkanCatatanCrash, tandaiTahap, catatCrash)
    # dicabut dari jalur ini. Catch-all luar hanya
    # mengumumkan nama galat persis bila ambilKonteks
    # atau pengumuman sendiri gagal, tanpa keluar.
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'pilihLagu', 10, 0, 5)
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L5 = e.label()
    L6 = e.label()
    e.coba(L5, L6)
    e.sendiri('ambilKonteks', ('Z', []), [], hasil=0)
    e.lompat_tidak_nol(0, L1)
    e.umumkan('Layar belum siap. Coba lagi sebentar.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L1)
    e.coba(L2, L3)
    e.buat(1, 'Landroid/content/Intent;')
    e.teks(2, 'android.intent.action.OPEN_DOCUMENT')
    e.langsung('Landroid/content/Intent;', '<init>', ('V', ['Ljava/lang/String;']), [1, 2])
    e.teks(2, 'android.intent.category.OPENABLE')
    e.virtual('Landroid/content/Intent;', 'addCategory', ('Landroid/content/Intent;', ['Ljava/lang/String;']), [1, 2], hasil=1, objek=True)
    e.teks(2, 'audio/*')
    e.virtual('Landroid/content/Intent;', 'setType', ('Landroid/content/Intent;', ['Ljava/lang/String;']), [1, 2], hasil=1, objek=True)
    e.ambil(0, 'konteks', 'Landroid/content/Context;')
    e.cek(0, 'Landroid/app/Activity;')
    e.const(2, 7102)
    e.virtual('Landroid/app/Activity;', 'startActivityForResult', ('V', ['Landroid/content/Intent;', 'I']), [0, 1, 2])
    e.tandai(L2)
    e.umumkan('Pilih berkas lagu.')
    e.const(0, 1)
    e.kembali(0)
    e.tandai(L3)
    e.tangkap(0)
    e.umumkan('Pemilih lagu tidak bisa dibuka di HP ini.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L5)
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L6)
    e.tangkap(0)
    e.virtual('Ljava/lang/Object;', 'getClass', ('Ljava/lang/Class;', []), [0], hasil=1, objek=True)
    e.virtual('Ljava/lang/Class;', 'getName', ('Ljava/lang/String;', []), [1], hasil=1, objek=True)
    e.teks(9, 'Pemilih lagu gagal dibuka. Galat ')
    e.virtual('Ljava/lang/String;', 'concat', ('Ljava/lang/String;', ['Ljava/lang/String;']), [9, 1], hasil=9, objek=True)
    e.umumkan_reg(9)
    e.const(0, 0)
    e.kembali(0)
    e.selesai()

def _rf_audio_runtimefrasa_saathasilpilih(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'saatHasilPilih', 10, 3, 4)
    L0 = e.label()
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L5 = e.label()
    L7 = e.label()
    L8 = e.label()
    L9 = e.label()
    L50 = e.label()
    L51 = e.label()
    L6 = e.label()
    L7 = e.label()
    L8 = e.label()
    e.const(0, 7102)
    e.lompat_jika(50, 7, 0, L1)
    e.kembali()
    e.tandai(L1)
    # Konteks sudah dipasang sungguhan dari this oleh
    # onActivityResult; ambilKonteks tidak dipanggil
    # supaya konteks segar itu tidak ditimpa salinan
    # lama. Lagu disimpan dulu, baru diumumkan.
    e.coba(L6, L7)
    e.const(0, -1)
    e.lompat_jika(51, 8, 0, L2)
    e.lompat_nol(9, L2)
    e.virtual('Landroid/content/Intent;', 'getData', ('Landroid/net/Uri;', []), [9], hasil=1, objek=True)
    e.lompat_nol(1, L2)
    e.simpan(1, 'uriLagu', 'Landroid/net/Uri;')
    e.const(0, 1)
    e.simpan(0, 'laguDipilih', 'I')
    e.coba(L3, L4)
    e.virtual('Landroid/content/Intent;', 'getFlags', ('I', []), [9], hasil=2, objek=False)
    e.const(3, 64)
    e.hitung(0x95, 4, 2, 3)
    e.lompat_nol(4, L3)
    e.const(3, 1)
    e.hitung(0x95, 2, 2, 3)
    e.lompat_nol(2, L3)
    e.ambil(0, 'konteks', 'Landroid/content/Context;')
    e.virtual('Landroid/content/Context;', 'getContentResolver', ('Landroid/content/ContentResolver;', []), [0], hasil=0, objek=True)
    e.virtual('Landroid/content/ContentResolver;', 'takePersistableUriPermission', ('V', ['Landroid/net/Uri;', 'I']), [0, 1, 2])
    e.tandai(L3)
    e.lompat(L5)
    e.tandai(L4)
    e.tangkap(0)
    e.tandai(L5)
    e.umumkan('Lagu dipilih. Ketuk Putar untuk memutar.')
    e.tandai(L6)
    e.lompat(L8)
    e.tandai(L7)
    e.tangkap(0)
    e.virtual('Ljava/lang/Object;', 'getClass', ('Ljava/lang/Class;', []), [0], hasil=1, objek=True)
    e.virtual('Ljava/lang/Class;', 'getName', ('Ljava/lang/String;', []), [1], hasil=1, objek=True)
    e.teks(9, 'Hasil pilihan lagu gagal. Galat ')
    e.virtual('Ljava/lang/String;', 'concat', ('Ljava/lang/String;', ['Ljava/lang/String;']), [9, 1], hasil=9, objek=True)
    e.umumkan_reg(9)
    e.tandai(L8)
    e.kembali()
    e.tandai(L2)
    e.umumkan('Pemilihan lagu dibatalkan.')
    e.lompat(L6)
    e.selesai()

def _rf_audio_runtimefrasa_putarlagu(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'putarLagu', 10, 0, 6)
    # BAGIAN PEMUTAR: diagnostik dicabut, perkerasan
    # Putar v1.0.13 (keadaan menutup, catch-all utas
    # UI) tetap utuh.
    e.sendiri('ambilKonteks', ('Z', []), [], hasil=0)
    L0 = e.label()
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L5 = e.label()
    L6 = e.label()
    L51 = e.label()
    e.ambil(0, 'keadaanAudio', 'I')
    e.const(1, 1)
    e.lompat_jika(51, 0, 1, L1)
    e.umumkan('Lagu sudah diputar.')
    e.const(0, 1)
    e.kembali(0)
    e.tandai(L1)
    e.const(1, 2)
    e.lompat_jika(51, 0, 1, L2)
    e.sendiri('lanjutLagu', ('I', []), [], hasil=0)
    e.kembali(0)
    e.tandai(L2)
    e.const(1, 3)
    e.lompat_jika(51, 0, 1, L4)
    e.umumkan('Sebentar, putaran lama sedang ditutup. Ketuk Putar lagi.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L4)
    e.ambil(0, 'laguDipilih', 'I')
    e.lompat_tidak_nol(0, L3)
    e.umumkan('Belum ada lagu dipilih. Ketuk Pilih lagu dulu.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L3)
    e.coba(L5, L6)
    e.const(0, 0)
    e.simpan(0, 'modeAudio', 'I')
    e.const(0, 0)
    e.simpan(0, 'mintaBerhenti', 'I')
    e.buat(1, _rf_kelas(e.penyusun, 'RfUtasAudio'))
    e.langsung(_rf_kelas(e.penyusun, 'RfUtasAudio'), '<init>', ('V', []), [1])
    e.buat(2, 'Ljava/lang/Thread;')
    e.teks(3, 'PLA Equalizer')
    e.langsung('Ljava/lang/Thread;', '<init>', ('V', ['Ljava/lang/Runnable;', 'Ljava/lang/String;']), [2, 1, 3])
    e.simpan(2, 'utasAudio', 'Ljava/lang/Thread;')
    e.const(0, 1)
    e.simpan(0, 'keadaanAudio', 'I')
    e.virtual('Ljava/lang/Thread;', 'start', ('V', []), [2])
    e.umumkan('Memutar lagu dengan equalizer PLA.')
    e.tandai(L5)
    e.const(0, 1)
    e.kembali(0)
    e.tandai(L6)
    e.tangkap(0)
    e.const(1, 0)
    e.simpan(1, 'keadaanAudio', 'I')
    e.virtual('Ljava/lang/Object;', 'getClass', ('Ljava/lang/Class;', []), [0], hasil=1, objek=True)
    e.virtual('Ljava/lang/Class;', 'getName', ('Ljava/lang/String;', []), [1], hasil=1, objek=True)
    e.teks(9, 'Lagu gagal diputar. Galat ')
    e.virtual('Ljava/lang/String;', 'concat', ('Ljava/lang/String;', ['Ljava/lang/String;']), [9, 1], hasil=9, objek=True)
    e.umumkan_reg(9)
    e.const(0, 0)
    e.kembali(0)
    e.selesai()

def _rf_audio_runtimefrasa_putarnadacontoh(e):
    # BAGIAN PEMUTAR nada uji: bentuk v1.0.12 ditambah
    # catch-all UI; galat diumumkan nama persisnya,
    # keadaan dipulihkan, aplikasi tidak keluar.
    # Tanpa diagnostik apa pun di jalur ini.
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'putarNadaContoh', 10, 0, 5)
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    e.coba(L2, L3)
    e.sendiri('ambilKonteks', ('Z', []), [], hasil=0)
    e.ambil(0, 'keadaanAudio', 'I')
    e.lompat_nol(0, L1)
    e.umumkan('Putaran masih berjalan. Berhenti dulu.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L1)
    e.const(0, 1)
    e.simpan(0, 'modeAudio', 'I')
    e.const(0, 0)
    e.simpan(0, 'mintaBerhenti', 'I')
    e.buat(1, _rf_kelas(e.penyusun, 'RfUtasAudio'))
    e.langsung(_rf_kelas(e.penyusun, 'RfUtasAudio'), '<init>', ('V', []), [1])
    e.buat(2, 'Ljava/lang/Thread;')
    e.teks(3, 'PLA Equalizer')
    e.langsung('Ljava/lang/Thread;', '<init>', ('V', ['Ljava/lang/Runnable;', 'Ljava/lang/String;']), [2, 1, 3])
    e.simpan(2, 'utasAudio', 'Ljava/lang/Thread;')
    e.const(0, 1)
    e.simpan(0, 'keadaanAudio', 'I')
    e.virtual('Ljava/lang/Thread;', 'start', ('V', []), [2])
    e.tandai(L2)
    e.umumkan('Memutar nada contoh lewat equalizer PLA.')
    e.const(0, 1)
    e.kembali(0)
    e.tandai(L3)
    e.tangkap(0)
    e.const(1, 0)
    e.simpan(1, 'keadaanAudio', 'I')
    e.simpan(1, 'mintaBerhenti', 'I')
    e.virtual('Ljava/lang/Object;', 'getClass', ('Ljava/lang/Class;', []), [0], hasil=1, objek=True)
    e.virtual('Ljava/lang/Class;', 'getName', ('Ljava/lang/String;', []), [1], hasil=1, objek=True)
    e.teks(9, 'Nada contoh gagal diputar. Galat ')
    e.virtual('Ljava/lang/String;', 'concat', ('Ljava/lang/String;', ['Ljava/lang/String;']), [9, 1], hasil=9, objek=True)
    e.umumkan_reg(9)
    e.const(0, 0)
    e.kembali(0)
    e.selesai()

def _rf_audio_runtimefrasa_jedalagu(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'jedaLagu', 10, 0, 7)
    L0 = e.label()
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L50 = e.label()
    e.ambil(0, 'keadaanAudio', 'I')
    e.const(1, 1)
    e.lompat_jika(50, 0, 1, L1)
    e.umumkan('Tidak ada lagu yang sedang diputar.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L1)
    e.const(0, 2)
    e.simpan(0, 'keadaanAudio', 'I')
    e.ambil(1, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(1, L2)
    e.coba(L3, L4)
    e.virtual('Landroid/media/AudioTrack;', 'pause', ('V', []), [1])
    e.tandai(L3)
    e.lompat(L2)
    e.tandai(L4)
    e.tangkap(0)
    e.tandai(L2)
    e.umumkan('Lagu dijeda.')
    e.const(0, 1)
    e.kembali(0)
    e.selesai()

def _rf_audio_runtimefrasa_lanjutlagu(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'lanjutLagu', 10, 0, 7)
    L0 = e.label()
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L50 = e.label()
    e.ambil(0, 'keadaanAudio', 'I')
    e.const(1, 2)
    e.lompat_jika(50, 0, 1, L1)
    e.umumkan('Tidak ada lagu yang dijeda.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L1)
    e.const(0, 1)
    e.simpan(0, 'keadaanAudio', 'I')
    e.ambil(1, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(1, L2)
    e.coba(L3, L4)
    e.virtual('Landroid/media/AudioTrack;', 'play', ('V', []), [1])
    e.tandai(L3)
    e.lompat(L2)
    e.tandai(L4)
    e.tangkap(0)
    e.tandai(L2)
    e.umumkan('Lagu dilanjutkan.')
    e.const(0, 1)
    e.kembali(0)
    e.selesai()

def _rf_audio_runtimefrasa_berhentilagu(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'berhentiLagu', 10, 0, 5)
    L0 = e.label()
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L5 = e.label()
    e.ambil(0, 'keadaanAudio', 'I')
    e.lompat_tidak_nol(0, L1)
    # diam bila tidak ada putaran: onDestroy memanggil ini
    # selalu, badan mengumumkan statusnya sendiri.
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L1)
    e.const(0, 1)
    e.simpan(0, 'mintaBerhenti', 'I')
    # keadaan 3 = menutup: utas lama belum keluar, Putar
    # baru ditolak sampai jalankanAudio menolkan keadaan.
    # Tanpa ini ketuk Berhenti-Putar cepat menghidupkan
    # utas lama (mintaBerhenti ditimpa 0) dan dua utas
    # berebut trekAudio yang sama.
    e.const(0, 3)
    e.simpan(0, 'keadaanAudio', 'I')
    e.ambil(1, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(1, L2)
    e.coba(L3, L4)
    e.virtual('Landroid/media/AudioTrack;', 'pause', ('V', []), [1])
    e.virtual('Landroid/media/AudioTrack;', 'flush', ('V', []), [1])
    e.tandai(L3)
    e.lompat(L5)
    e.tandai(L4)
    e.tangkap(0)
    e.tandai(L5)
    e.tandai(L2)
    e.umumkan('Putaran dihentikan.')
    e.const(0, 1)
    e.kembali(0)
    e.selesai()

def _rf_audio_runtimefrasa_buattrek(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'buatTrek', 10, 1, 10)
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L5 = e.label()
    L6 = e.label()
    L7 = e.label()
    L8 = e.label()
    L9 = e.label()
    L10 = e.label()
    L11 = e.label()
    L12 = e.label()
    L13 = e.label()
    L14 = e.label()
    L15 = e.label()
    L16 = e.label()
    L17 = e.label()
    L53 = e.label()
    # Jepit laju sampel ke rentang waras sebelum native.
    e.const(8, 8000)
    e.lompat_jika(53, 9, 8, L9)
    e.const(9, 44100)
    e.lompat(L10)
    e.tandai(L9)
    e.const(8, 192000)
    e.lompat_jika(55, 9, 8, L10)
    e.const(9, 44100)
    e.tandai(L10)
    e.simpan(9, 'lajuSampel', 'I')
    e.const(8, 0)
    e.simpan(8, 'trekAudio', 'Landroid/media/AudioTrack;')
    # Trek baru belum berbunyi: play sesudah write
    # pertama, juga sesudah ganti laju sampel.
    e.simpan(8, 'tulisPertama', 'I')
    e.coba(L1, L2)
    e.const(1, 3)
    e.pindah(2, 9)
    e.const(3, 12)
    e.const(4, 2)
    e.statis('Landroid/media/AudioTrack;', 'getMinBufferSize', ('I', ['I', 'I', 'I']), [2, 3, 4], hasil=5)
    e.r.lompat_jika_nol(61, 5, L11)
    # Penampung anti patah-patah: max(4x minBuffer,
    # 65536) cap 131072 byte. Batas 32768 dulu supaya
    # kali empat tidak meluap.
    e.const(6, 32768)
    e.lompat_jika(55, 5, 6, L17)
    e.const(5, 131072)
    e.lompat(L12)
    e.tandai(L17)
    e.const(6, 4)
    e.hitung(146, 5, 5, 6)
    e.const(6, 65536)
    e.lompat_jika(53, 5, 6, L12)
    e.pindah(5, 6)
    e.tandai(L12)
    e.const(6, 1)
    e.buat(0, 'Landroid/media/AudioTrack;')
    e.r.panggil_rentang(118, e.p.indeks_metode_dari('Landroid/media/AudioTrack;', '<init>', ('V', ['I', 'I', 'I', 'I', 'I', 'I'])), 0, 7)
    e.simpan(0, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.virtual('Landroid/media/AudioTrack;', 'getState', ('I', []), [0], hasil=7)
    e.const(8, 1)
    e.lompat_jika(50, 7, 8, L13)
    e.lompat(L14)
    e.tandai(L13)
    # Tanpa play di sini: pra-isi dulu, play sesudah
    # write pertama berhasil di penulis chunk.
    e.tandai(L1)
    e.sendiri('hitungKoefisien', ('V', []), [])
    e.const(0, 1)
    e.kembali(0)
    e.tandai(L2)
    e.tangkap(0)
    # play() bisa gagal sesudah trek tersimpan; lepas dan
    # kosongkan supaya tidak bocor dan tidak dipakai lagi.
    e.ambil(0, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(0, L8)
    e.const(1, 0)
    e.simpan(1, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.coba(L6, L7)
    e.virtual('Landroid/media/AudioTrack;', 'release', ('V', []), [0])
    e.tandai(L6)
    e.lompat(L8)
    e.tandai(L7)
    e.tangkap(1)
    e.tandai(L8)
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L14)
    e.const(7, 0)
    e.simpan(7, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.coba(L15, L16)
    e.virtual('Landroid/media/AudioTrack;', 'release', ('V', []), [0])
    e.tandai(L15)
    e.lompat(L11)
    e.tandai(L16)
    e.tangkap(7)
    e.tandai(L11)
    e.const(0, 0)
    e.kembali(0)
    e.selesai()

def _rf_audio_runtimefrasa_tutuptrek(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'tutupTrek', 6, 0, 2)
    L0 = e.label()
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    e.ambil(0, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_tidak_nol(0, L1)
    e.kembali()
    e.tandai(L1)
    e.const(1, 0)
    e.simpan(1, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.coba(L2, L3)
    e.virtual('Landroid/media/AudioTrack;', 'pause', ('V', []), [0])
    e.virtual('Landroid/media/AudioTrack;', 'flush', ('V', []), [0])
    e.virtual('Landroid/media/AudioTrack;', 'stop', ('V', []), [0])
    e.virtual('Landroid/media/AudioTrack;', 'release', ('V', []), [0])
    e.tandai(L2)
    e.lompat(L4)
    e.tandai(L3)
    e.tangkap(1)
    e.tandai(L4)
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_tunggujeda(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'tungguJeda', 8, 0, 3)
    L0 = e.label()
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L5 = e.label()
    L6 = e.label()
    L7 = e.label()
    L8 = e.label()
    L51 = e.label()
    # Akar v1.0.20: konteks adalah layar depan, menu
    # yang finish adalah navigasi biasa, bukan perintah
    # berhenti. isFinishing konteks di sini membunuh
    # utas pada jendela finish sampai Beranda onResume.
    # Sinyal berhenti hanya mintaBerhenti.
    e.tandai(L1)
    e.ambil(0, 'mintaBerhenti', 'I')
    e.lompat_tidak_nol(0, L2)
    e.ambil(0, 'keadaanAudio', 'I')
    e.const(1, 2)
    e.lompat_jika(51, 0, 1, L6)
    e.coba(L7, L8)
    e.r.mentah(struct.pack('<BBh', 0x16, 2, 40))
    e.statis('Ljava/lang/Thread;', 'sleep', ('V', ['J']), [2])
    e.tandai(L7)
    e.lompat(L1)
    e.tandai(L8)
    e.tangkap(0)
    e.lompat(L1)
    e.tandai(L6)
    e.const(0, 1)
    e.kembali(0)
    e.tandai(L2)
    e.const(0, 0)
    e.kembali(0)
    e.selesai()

# BAGIAN PEMUTAR: pembaca berkas lagu (decoder lunak
# dijaga), nada contoh, PCM, dan utas audio.
def _rf_audio_runtimefrasa_putarberkas(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'putarBerkas', 17, 0, 8)
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L5 = e.label()
    L6 = e.label()
    L7 = e.label()
    L8 = e.label()
    L9 = e.label()
    L10 = e.label()
    L11 = e.label()
    L12 = e.label()
    L13 = e.label()
    L14 = e.label()
    L15 = e.label()
    L16 = e.label()
    L17 = e.label()
    L18 = e.label()
    L19 = e.label()
    L20 = e.label()
    L21 = e.label()
    L22 = e.label()
    L23 = e.label()
    L24 = e.label()
    L25 = e.label()
    L26 = e.label()
    L27 = e.label()
    L28 = e.label()
    L29 = e.label()
    L30 = e.label()
    L31 = e.label()
    L32 = e.label()
    L33 = e.label()
    L34 = e.label()
    L35 = e.label()
    L36 = e.label()
    L37 = e.label()
    L38 = e.label()
    L39 = e.label()
    L42 = e.label()
    L43 = e.label()
    L44 = e.label()
    L45 = e.label()
    L46 = e.label()
    L51 = e.label()
    L52 = e.label()
    L53 = e.label()
    L55 = e.label()
    L58 = e.label()
    L59 = e.label()
    L60 = e.label()
    L61 = e.label()
    L62 = e.label()
    L63 = e.label()
    L64 = e.label()
    L65 = e.label()
    e.const(13, 0)
    e.simpan(13, 'tulisPertama', 'I')
    e.sendiri('bacaPengaturanEq', ('V', []), [])
    e.buat(0, 'Landroid/media/MediaExtractor;')
    e.langsung('Landroid/media/MediaExtractor;', '<init>', ('V', []), [0])
    e.ambil(13, 'konteks', 'Landroid/content/Context;')
    e.ambil(14, 'uriLagu', 'Landroid/net/Uri;')
    e.const(15, 0)
    e.virtual('Landroid/media/MediaExtractor;', 'setDataSource', ('V', ['Landroid/content/Context;', 'Landroid/net/Uri;', 'Ljava/util/Map;']), [0, 13, 14, 15])
    e.virtual('Landroid/media/MediaExtractor;', 'getTrackCount', ('I', []), [0], hasil=14)
    e.const(13, 0)
    e.const(2, 0)
    e.const(3, 0)  # soft-fail ART: mime wajib terinisialisasi
    e.tandai(L1)
    e.lompat_jika(53, 13, 14, L2)
    e.virtual('Landroid/media/MediaExtractor;', 'getTrackFormat', ('Landroid/media/MediaFormat;', ['I']), [0, 13], hasil=2, objek=True)
    e.teks(15, 'mime')
    e.virtual('Landroid/media/MediaFormat;', 'getString', ('Ljava/lang/String;', ['Ljava/lang/String;']), [2, 15], hasil=3, objek=True)
    e.lompat_nol(3, L30)
    e.teks(15, 'audio/')
    e.virtual('Ljava/lang/String;', 'startsWith', ('Z', ['Ljava/lang/String;']), [3, 15], hasil=15)
    e.lompat_tidak_nol(15, L2)
    e.tandai(L30)
    e.const(15, 1)
    e.hitung(144, 13, 13, 15)
    e.const(2, 0)
    e.lompat(L1)
    e.tandai(L2)
    e.lompat_tidak_nol(2, L3)
    e.teks(9, 'Berkas ini tidak berisi lagu yang bisa diputar.')
    e.sendiri('tandaiGagalPutaran',
              ('V', ['Ljava/lang/String;']), [9])
    e.virtual('Landroid/media/MediaExtractor;', 'release', ('V', []), [0])
    e.kembali()
    e.tandai(L3)
    e.virtual('Landroid/media/MediaExtractor;', 'selectTrack', ('V', ['I']), [0, 13])
    e.const(4, 44100)
    e.const(5, 2)
    e.coba(L4, L5)
    e.teks(15, 'sample-rate')
    e.virtual('Landroid/media/MediaFormat;', 'getInteger', ('I', ['Ljava/lang/String;']), [2, 15], hasil=4)
    e.teks(15, 'channel-count')
    e.virtual('Landroid/media/MediaFormat;', 'getInteger', ('I', ['Ljava/lang/String;']), [2, 15], hasil=5)
    e.tandai(L4)
    e.lompat(L6)
    e.tandai(L5)
    e.tangkap(15)
    e.tandai(L6)
    # Jepit laju sampel dan saluran sebelum native.
    e.const(13, 8000)
    e.lompat_jika(53, 4, 13, L31)
    e.const(4, 44100)
    e.lompat(L32)
    e.tandai(L31)
    e.const(13, 192000)
    e.lompat_jika(55, 4, 13, L32)
    e.const(4, 44100)
    e.tandai(L32)
    e.const(13, 1)
    e.lompat_jika(50, 5, 13, L33)
    e.const(13, 2)
    e.lompat_jika(50, 5, 13, L33)
    e.const(5, 2)
    e.tandai(L33)
    e.sendiri('buatDecoder', ('Landroid/media/MediaCodec;', ['Ljava/lang/String;']), [3], hasil=1, objek=True)
    e.lompat_tidak_nol(1, L34)
    e.teks(9, 'Pembaca lagu tidak tersedia di HP ini.')
    e.sendiri('tandaiGagalPutaran',
              ('V', ['Ljava/lang/String;']), [9])
    e.lompat(L8)
    e.tandai(L34)
    e.const(13, 0)
    e.const(14, 0)
    e.const(15, 0)
    e.virtual('Landroid/media/MediaCodec;', 'configure', ('V', ['Landroid/media/MediaFormat;', 'Landroid/view/Surface;', 'Landroid/media/MediaCrypto;', 'I']), [1, 2, 13, 14, 15])
    e.virtual('Landroid/media/MediaCodec;', 'start', ('V', []), [1])
    e.sendiri('buatTrek', ('Z', ['I']), [4], hasil=13)
    e.lompat_tidak_nol(13, L7)
    e.teks(9, 'Keluaran suara tidak bisa dibuka di HP ini.')
    e.sendiri('tandaiGagalPutaran',
              ('V', ['Ljava/lang/String;']), [9])
    e.lompat(L8)
    e.tandai(L7)
    e.buat(7, 'Landroid/media/MediaCodec$BufferInfo;')
    e.langsung('Landroid/media/MediaCodec$BufferInfo;', '<init>', ('V', []), [7])
    e.const(13, 8192)
    e.r.buat_larik(6, 13, e.p.indeks_tipe_dari('[S'))
    # Penghitung berkala di v4 (sample-rate, mati
    # sesudah buatTrek): v12 tertindih wide
    # queueInputBuffer sehingga Conflict di gabung.
    e.const(4, 0)
    e.const(15, 0)
    e.tandai(L9)
    e.sendiri('tungguJeda', ('I', []), [], hasil=13)
    e.lompat_nol(13, L8)
    e.lompat_tidak_nol(15, L11)
    e.r.mentah(struct.pack('<BBh', 0x16, 13, 10000))
    e.virtual('Landroid/media/MediaCodec;', 'dequeueInputBuffer', ('I', ['J']), [1, 13], hasil=8)
    e.r.lompat_jika_nol(58, 8, L11)
    e.virtual('Landroid/media/MediaCodec;', 'getInputBuffer', ('Ljava/nio/ByteBuffer;', ['I']), [1, 8], hasil=10, objek=True)
    e.lompat_nol(10, L11)
    e.virtual('Ljava/nio/ByteBuffer;', 'clear', ('Ljava/nio/Buffer;', []), [10], hasil=13, objek=True)
    e.const(13, 0)
    e.virtual('Landroid/media/MediaExtractor;', 'readSampleData', ('I', ['Ljava/nio/ByteBuffer;', 'I']), [0, 10, 13], hasil=11)
    e.r.lompat_jika_nol(59, 11, L12)
    e.pindah(12, 8)
    # Codec referensi wajib move-object ke kepala
    # rentang queueInputBuffer (ditolak ART bila
    # move kategori1).
    e.pindah(8, 1, objek=True)
    e.pindah(9, 12)
    e.const(10, 0)
    e.const(11, 0)
    e.r.mentah(struct.pack('<BBh', 0x16, 12, 0))
    e.const(14, 4)
    e.r.panggil_rentang(116, e.p.indeks_metode_dari('Landroid/media/MediaCodec;', 'queueInputBuffer', ('V', ['I', 'I', 'I', 'J', 'I'])), 8, 7)
    e.const(15, 1)
    e.lompat(L11)
    e.tandai(L12)
    e.virtual('Ljava/nio/ByteBuffer;', 'capacity', ('I', []), [10], hasil=13)
    e.lompat_jika(55, 11, 13, L35)
    e.pindah(11, 13)
    e.tandai(L35)
    e.virtual('Landroid/media/MediaExtractor;', 'getSampleTime', ('J', []), [0], hasil=12)
    e.pindah(14, 8)
    # Codec referensi wajib move-object, lihat
    # jalur EOS di atas.
    e.pindah(8, 1, objek=True)
    e.pindah(9, 14)
    e.const(10, 0)
    e.const(14, 0)
    e.r.panggil_rentang(116, e.p.indeks_metode_dari('Landroid/media/MediaCodec;', 'queueInputBuffer', ('V', ['I', 'I', 'I', 'J', 'I'])), 8, 7)
    e.const(12, 0)
    e.virtual('Landroid/media/MediaExtractor;', 'advance', ('Z', []), [0], hasil=13)
    e.tandai(L11)
    e.r.mentah(struct.pack('<BBh', 0x16, 13, 10000))
    e.virtual('Landroid/media/MediaCodec;', 'dequeueOutputBuffer', ('I', ['Landroid/media/MediaCodec$BufferInfo;', 'J']), [1, 7, 13], hasil=9)
    e.const(13, -2)
    e.lompat_jika(51, 9, 13, L36)
    e.virtual('Landroid/media/MediaCodec;', 'getOutputFormat', ('Landroid/media/MediaFormat;', []), [1], hasil=10, objek=True)
    e.lompat_nol(10, L9)
    e.coba(L37, L38)
    e.teks(13, 'sample-rate')
    e.virtual('Landroid/media/MediaFormat;', 'getInteger', ('I', ['Ljava/lang/String;']), [10, 13], hasil=13)
    e.teks(14, 'channel-count')
    e.virtual('Landroid/media/MediaFormat;', 'getInteger', ('I', ['Ljava/lang/String;']), [10, 14], hasil=14)
    e.tandai(L37)
    e.lompat(L39)
    e.tandai(L38)
    e.tangkap(13)
    e.lompat(L9)
    e.tandai(L39)
    e.const(8, 8000)
    e.lompat_jika(52, 13, 8, L9)
    e.const(8, 192000)
    e.lompat_jika(54, 13, 8, L9)
    e.const(8, 1)
    e.lompat_jika(50, 14, 8, L42)
    e.const(8, 2)
    e.lompat_jika(50, 14, 8, L42)
    e.const(14, 2)
    e.tandai(L42)
    e.pindah(5, 14)
    e.ambil(8, 'lajuSampel', 'I')
    e.lompat_jika(50, 13, 8, L9)
    e.sendiri('tutupTrek', ('V', []), [])
    e.sendiri('buatTrek', ('Z', ['I']), [13], hasil=8)
    e.lompat_tidak_nol(8, L9)
    e.teks(9, 'Keluaran suara tidak bisa dibuka di HP ini.')
    e.sendiri('tandaiGagalPutaran',
              ('V', ['Ljava/lang/String;']), [9])
    e.lompat(L8)
    e.tandai(L36)
    e.r.lompat_jika_nol(58, 9, L9)
    e.r.mentah(struct.pack('<BBH', 82, (7 << 4) | 11, e.p.indeks_medan_dari('Landroid/media/MediaCodec$BufferInfo;', 'size', 'I')))
    e.lompat_nol(11, L13)
    e.r.lompat_jika_nol(58, 11, L13)
    e.virtual('Landroid/media/MediaCodec;', 'getOutputBuffer', ('Ljava/nio/ByteBuffer;', ['I']), [1, 9], hasil=10, objek=True)
    e.lompat_nol(10, L13)
    e.r.mentah(struct.pack('<BBH', 82, (7 << 4) | 13, e.p.indeks_medan_dari('Landroid/media/MediaCodec$BufferInfo;', 'offset', 'I')))
    e.const(14, 0)
    e.lompat_jika(53, 13, 14, L43)
    e.const(13, 0)
    e.tandai(L43)
    e.virtual('Ljava/nio/ByteBuffer;', 'capacity', ('I', []), [10], hasil=8)
    e.lompat_jika(55, 13, 8, L44)
    e.pindah(13, 8)
    e.tandai(L44)
    e.hitung(144, 14, 13, 11)
    e.lompat_jika(55, 14, 8, L45)
    e.hitung(145, 11, 8, 13)
    e.tandai(L45)
    e.virtual('Ljava/nio/ByteBuffer;', 'position', ('Ljava/nio/Buffer;', ['I']), [10, 13], hasil=14, objek=True)
    e.hitung(144, 13, 13, 11)
    e.virtual('Ljava/nio/ByteBuffer;', 'limit', ('Ljava/nio/Buffer;', ['I']), [10, 13], hasil=14, objek=True)
    e.virtual('Ljava/nio/ByteBuffer;', 'asShortBuffer', ('Ljava/nio/ShortBuffer;', []), [10], hasil=10, objek=True)
    e.const(13, 2)
    e.hitung(147, 11, 11, 13)
    # Iris keluaran codec sampai habis: chunk di atas
    # 4096 short (FLAC/WAV/blok besar) tidak dibuang.
    # v11 sisa short, v10 ShortBuffer, v8 irisan,
    # v12 jumlah tulis sesudah perluasan mono.
    e.tandai(L60)
    e.r.lompat_jika_nol(61, 11, L13)
    e.const(13, 4096)
    e.const(14, 1)
    e.lompat_jika(51, 5, 14, L14)
    e.const(13, 2048)
    e.tandai(L14)
    e.pindah(8, 11)
    e.lompat_jika(55, 8, 13, L15)
    e.pindah(8, 13)
    e.tandai(L15)
    e.const(13, 0)
    e.virtual('Ljava/nio/ShortBuffer;', 'get', ('Ljava/nio/ShortBuffer;', ['[S', 'I', 'I']), [10, 6, 13, 8], hasil=14, objek=True)
    e.hitung(145, 11, 11, 8)
    e.pindah(12, 8)
    e.const(14, 1)
    e.lompat_jika(51, 5, 14, L16)
    e.hitung(145, 13, 8, 14)
    e.tandai(L17)
    e.r.lompat_jika_nol(58, 13, L18)
    e.r.mentah(struct.pack('<BBBB', 74, 14, 6, 13))
    e.hitung(144, 12, 13, 13)
    e.r.mentah(struct.pack('<BBBB', 81, 14, 6, 12))
    e.const(12, 1)
    e.hitung(144, 12, 12, 13)
    e.hitung(144, 12, 12, 13)
    e.r.mentah(struct.pack('<BBBB', 81, 14, 6, 12))
    e.const(12, 1)
    e.hitung(145, 13, 13, 12)
    e.lompat(L17)
    e.tandai(L18)
    e.hitung(144, 12, 8, 8)
    e.tandai(L16)
    e.sendiri('prosesPenampung', ('V', ['[S', 'I']), [6, 12])
    # Tulis diulang sampai tuntas; berhenti membatalkan
    # sisa, play sesudah write pertama berhasil.
    e.const(13, 0)
    e.r.mentah(struct.pack('<BBh', 0x13, 16, 0))
    e.tandai(L61)
    e.lompat_jika(53, 13, 12, L62)
    e.ambil(14, 'mintaBerhenti', 'I')
    e.lompat_tidak_nol(14, L8)
    e.ambil(14, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(14, L63)
    e.hitung(145, 8, 12, 13)
    e.virtual('Landroid/media/AudioTrack;', 'write', ('I', ['[S', 'I', 'I']), [14, 6, 13, 8], hasil=14)
    # Write negatif atau trek hilang: berhenti terang.
    # Write nol sesaat ditunggu; jeda bukan gagal; lima
    # puluh nol berturut di luar jeda gagal terang.
    # Sisa chunk tidak pernah dibuang diam-diam.
    e.r.lompat_jika_nol(60, 14, L64)
    e.r.lompat_jika_nol(58, 14, L63)
    e.const(14, 1)
    e.hitung(144, 16, 16, 14)
    e.ambil(14, 'keadaanAudio', 'I')
    e.const(8, 2)
    e.lompat_jika(50, 14, 8, L65)
    e.const(14, 0)
    e.hitung(144, 8, 16, 14)
    e.const(14, 50)
    e.lompat_jika(53, 8, 14, L63)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L61)
    e.tandai(L65)
    e.r.mentah(struct.pack('<BBh', 0x13, 16, 0))
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L61)
    e.tandai(L64)
    e.hitung(144, 13, 13, 14)
    e.r.mentah(struct.pack('<BBh', 0x13, 16, 0))
    e.ambil(14, 'tulisPertama', 'I')
    e.lompat_tidak_nol(14, L61)
    e.const(14, 1)
    e.simpan(14, 'tulisPertama', 'I')
    e.ambil(14, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(14, L61)
    e.virtual('Landroid/media/AudioTrack;', 'play', ('V', []), [14])
    e.lompat(L61)
    e.tandai(L62)
    e.lompat(L60)
    e.tandai(L63)
    e.teks(9, 'Keluaran suara gagal ditulis. '
              'Putaran dihentikan.')
    e.sendiri('tandaiGagalPutaran',
              ('V', ['Ljava/lang/String;']), [9])
    e.lompat(L8)
    e.tandai(L19)
    e.tandai(L13)
    e.const(13, 0)
    e.virtual('Landroid/media/MediaCodec;', 'releaseOutputBuffer', ('V', ['I', 'Z']), [1, 9, 13])
    e.r.mentah(struct.pack('<BBH', 82, (7 << 4) | 13, e.p.indeks_medan_dari('Landroid/media/MediaCodec$BufferInfo;', 'flags', 'I')))
    e.const(14, 4)
    e.hitung(149, 13, 13, 14)
    e.lompat_tidak_nol(13, L10)
    e.const(13, 1)
    e.hitung(144, 4, 4, 13)
    e.const(13, 8)
    e.lompat_jika(52, 4, 13, L20)
    e.const(4, 0)
    e.sendiri('bacaPengaturanEq', ('V', []), [])
    e.tandai(L20)
    e.lompat(L9)
    e.tandai(L10)
    e.ambil(13, 'mintaBerhenti', 'I')
    e.lompat_tidak_nol(13, L21)
    e.umumkan('Lagu selesai.')
    e.tandai(L21)
    e.tandai(L8)
    # Pembersihan terpisah: stop melempar tidak membocorkan
    # release codec dan extractor.
    e.coba(L22, L23)
    e.virtual('Landroid/media/MediaCodec;', 'stop', ('V', []), [1])
    e.tandai(L22)
    e.lompat(L24)
    e.tandai(L23)
    e.tangkap(13)
    e.tandai(L24)
    e.coba(L25, L26)
    e.virtual('Landroid/media/MediaCodec;', 'release', ('V', []), [1])
    e.tandai(L25)
    e.lompat(L27)
    e.tandai(L26)
    e.tangkap(13)
    e.tandai(L27)
    e.coba(L28, L29)
    e.virtual('Landroid/media/MediaExtractor;', 'release', ('V', []), [0])
    e.tandai(L28)
    e.kembali()
    e.tandai(L29)
    e.tangkap(13)
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_putarcontoh(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'putarContoh', 16, 0, 5)
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L5 = e.label()
    L6 = e.label()
    L7 = e.label()
    L8 = e.label()
    L9 = e.label()
    L10 = e.label()
    L11 = e.label()
    L12 = e.label()
    L13 = e.label()
    L14 = e.label()
    L15 = e.label()
    L16 = e.label()
    L17 = e.label()
    L18 = e.label()
    L19 = e.label()
    L20 = e.label()
    L21 = e.label()
    L22 = e.label()
    L23 = e.label()
    L24 = e.label()
    L25 = e.label()
    L26 = e.label()
    L27 = e.label()
    L28 = e.label()
    L29 = e.label()
    L30 = e.label()
    L31 = e.label()
    L32 = e.label()
    L33 = e.label()
    L34 = e.label()
    L35 = e.label()
    L36 = e.label()
    L37 = e.label()
    L38 = e.label()
    L39 = e.label()
    L40 = e.label()
    L41 = e.label()
    L42 = e.label()
    L43 = e.label()
    L44 = e.label()
    L45 = e.label()
    L46 = e.label()
    L47 = e.label()
    L48 = e.label()
    L49 = e.label()
    L50 = e.label()
    L51 = e.label()
    L52 = e.label()
    L53 = e.label()
    L54 = e.label()
    L55 = e.label()
    L56 = e.label()
    L57 = e.label()
    L58 = e.label()
    L59 = e.label()
    L60 = e.label()
    L61 = e.label()
    L62 = e.label()
    L63 = e.label()
    L64 = e.label()
    L65 = e.label()
    L66 = e.label()
    L67 = e.label()
    L68 = e.label()
    L69 = e.label()
    L70 = e.label()
    L71 = e.label()
    L72 = e.label()
    L73 = e.label()
    L74 = e.label()
    L75 = e.label()
    L76 = e.label()
    L77 = e.label()
    L78 = e.label()
    L79 = e.label()
    L80 = e.label()
    L81 = e.label()
    L82 = e.label()
    L83 = e.label()
    L84 = e.label()
    L85 = e.label()
    L86 = e.label()
    L87 = e.label()
    L88 = e.label()
    L89 = e.label()
    L90 = e.label()
    L91 = e.label()
    L92 = e.label()
    L93 = e.label()
    L94 = e.label()
    L95 = e.label()
    L96 = e.label()
    L97 = e.label()
    L98 = e.label()
    L99 = e.label()
    L100 = e.label()
    L101 = e.label()
    L102 = e.label()
    L103 = e.label()
    L104 = e.label()
    L105 = e.label()
    L106 = e.label()
    L107 = e.label()
    L108 = e.label(); L109 = e.label(); L110 = e.label()
    L111 = e.label(); L112 = e.label(); L113 = e.label()
    L114 = e.label(); L115 = e.label(); L116 = e.label()
    L117 = e.label(); L118 = e.label(); L119 = e.label()
    L120 = e.label(); L121 = e.label(); L122 = e.label()
    L123 = e.label(); L124 = e.label(); L125 = e.label()
    L126 = e.label(); L127 = e.label(); L128 = e.label()
    L129 = e.label(); L130 = e.label(); L131 = e.label()
    e.sendiri('bacaPengaturanEq', ('V', []), [])
    e.const(13, 44100)
    e.sendiri('buatTrek', ('Z', ['I']), [13], hasil=13)
    e.lompat_tidak_nol(13, L1)
    e.teks(9, 'Keluaran suara tidak bisa dibuka di HP ini.')
    e.sendiri('tandaiGagalPutaran',
              ('V', ['Ljava/lang/String;']), [9])
    e.kembali()
    e.tandai(L1)
    e.const(13, 2048)
    e.r.buat_larik(0, 13, e.p.indeks_tipe_dari('[S'))
    e.r.const_desimal(6, 0.0)
    e.r.const_desimal(7, 0.0)
    e.r.const_desimal(5, 261.63)
    e.const(14, 450)
    e.const(13, 44100)
    e.hitung(146, 3, 14, 13)
    e.const(13, 1000)
    e.hitung(147, 3, 3, 13)
    e.r.const_desimal(12, 6.2831855)
    e.hitung(168, 12, 12, 5)
    e.r.const_desimal(13, 44100.0)
    e.hitung(169, 12, 12, 13)
    e.const(2, 0)
    e.tandai(L2)
    e.lompat_jika(53, 2, 3, L3)
    e.sendiri('tungguJeda', ('I', []), [], hasil=13)
    e.lompat_nol(13, L3)
    e.sendiri('bacaPengaturanEq', ('V', []), [])
    e.const(4, 0)
    e.tandai(L4)
    e.const(13, 1024)
    e.lompat_jika(53, 4, 13, L5)
    e.lompat_jika(53, 2, 3, L5)
    e.r.mentah(struct.pack('<BB', 130, (2 << 4) | 11))
    e.r.const_desimal(13, 2205.0)
    e.hitung(169, 11, 11, 13)
    e.r.const_desimal(13, 0.0)
    e.hitung(45, 13, 11, 13)
    e.r.lompat_jika_nol(59, 13, L6)
    e.r.const_desimal(11, 0.0)
    e.tandai(L6)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 11, 13)
    e.r.lompat_jika_nol(61, 13, L7)
    e.r.const_desimal(11, 1.0)
    e.tandai(L7)
    e.hitung(145, 13, 3, 2)
    e.r.mentah(struct.pack('<BB', 130, (13 << 4) | 10))
    e.r.const_desimal(13, 4410.0)
    e.hitung(169, 10, 10, 13)
    e.r.const_desimal(13, 0.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(59, 13, L8)
    e.r.const_desimal(10, 0.0)
    e.tandai(L8)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(61, 13, L9)
    e.r.const_desimal(10, 1.0)
    e.tandai(L9)
    e.hitung(45, 13, 10, 11)
    e.r.lompat_jika_nol(59, 13, L10)
    e.pindah(11, 10)
    e.tandai(L10)
    e.r.mentah(struct.pack('<BB', 137, (6 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 10))
    e.r.const_desimal(13, 0.5)
    e.hitung(168, 10, 10, 13)
    e.hitung(166, 13, 6, 6)
    e.r.mentah(struct.pack('<BB', 137, (13 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 13))
    e.r.const_desimal(8, 0.15)
    e.hitung(168, 13, 13, 8)
    e.hitung(166, 10, 10, 13)
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 13))
    e.r.const_desimal(8, 0.25)
    e.hitung(168, 13, 13, 8)
    e.hitung(166, 10, 10, 13)
    e.hitung(168, 10, 10, 11)
    e.r.const_desimal(13, -1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(59, 13, L11)
    e.r.const_desimal(10, -1.0)
    e.tandai(L11)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(61, 13, L12)
    e.r.const_desimal(10, 1.0)
    e.tandai(L12)
    e.r.const_desimal(13, 32767.0)
    e.hitung(168, 10, 10, 13)
    e.r.mentah(struct.pack('<BB', 135, (10 << 4) | 10))
    e.hitung(144, 13, 4, 4)
    e.r.mentah(struct.pack('<BBBB', 81, 10, 0, 13))
    e.const(8, 1)
    e.hitung(144, 13, 13, 8)
    e.r.mentah(struct.pack('<BBBB', 81, 10, 0, 13))
    e.hitung(166, 6, 6, 12)
    e.r.const_desimal(13, 0.0062699)
    e.hitung(166, 7, 7, 13)
    e.const(13, 1)
    e.hitung(144, 2, 2, 13)
    e.hitung(144, 4, 4, 13)
    e.lompat(L4)
    e.tandai(L5)
    e.hitung(144, 13, 4, 4)
    e.sendiri('prosesPenampung', ('V', ['[S', 'I']), [0, 13])
    e.const(11, 0)
    e.const(15, 0)
    e.tandai(L99)
    e.lompat_jika(53, 11, 13, L13)
    e.ambil(10, 'mintaBerhenti', 'I')
    e.lompat_tidak_nol(10, L2)
    e.ambil(10, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(10, L107)
    e.hitung(145, 14, 13, 11)
    e.virtual('Landroid/media/AudioTrack;', 'write', ('I', ['[S', 'I', 'I']), [10, 0, 11, 14], hasil=10)
    e.r.lompat_jika_nol(60, 10, L108)
    e.r.lompat_jika_nol(58, 10, L107)
    e.const(10, 1)
    e.hitung(144, 15, 15, 10)
    e.ambil(10, 'keadaanAudio', 'I')
    e.const(14, 2)
    e.lompat_jika(50, 10, 14, L109)
    e.const(10, 50)
    e.lompat_jika(53, 15, 10, L107)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L99)
    e.tandai(L109)
    e.const(15, 0)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L99)
    e.tandai(L108)
    e.hitung(144, 11, 11, 10)
    e.const(15, 0)
    e.ambil(10, 'tulisPertama', 'I')
    e.lompat_tidak_nol(10, L99)
    e.const(10, 1)
    e.simpan(10, 'tulisPertama', 'I')
    e.ambil(10, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(10, L99)
    e.virtual('Landroid/media/AudioTrack;', 'play', ('V', []), [10])
    e.lompat(L99)
    e.tandai(L13)
    e.lompat(L2)
    e.tandai(L3)
    e.r.const_desimal(5, 329.63)
    e.const(14, 450)
    e.const(13, 44100)
    e.hitung(146, 3, 14, 13)
    e.const(13, 1000)
    e.hitung(147, 3, 3, 13)
    e.r.const_desimal(12, 6.2831855)
    e.hitung(168, 12, 12, 5)
    e.r.const_desimal(13, 44100.0)
    e.hitung(169, 12, 12, 13)
    e.const(2, 0)
    e.tandai(L14)
    e.lompat_jika(53, 2, 3, L15)
    e.sendiri('tungguJeda', ('I', []), [], hasil=13)
    e.lompat_nol(13, L15)
    e.sendiri('bacaPengaturanEq', ('V', []), [])
    e.const(4, 0)
    e.tandai(L16)
    e.const(13, 1024)
    e.lompat_jika(53, 4, 13, L17)
    e.lompat_jika(53, 2, 3, L17)
    e.r.mentah(struct.pack('<BB', 130, (2 << 4) | 11))
    e.r.const_desimal(13, 2205.0)
    e.hitung(169, 11, 11, 13)
    e.r.const_desimal(13, 0.0)
    e.hitung(45, 13, 11, 13)
    e.r.lompat_jika_nol(59, 13, L18)
    e.r.const_desimal(11, 0.0)
    e.tandai(L18)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 11, 13)
    e.r.lompat_jika_nol(61, 13, L19)
    e.r.const_desimal(11, 1.0)
    e.tandai(L19)
    e.hitung(145, 13, 3, 2)
    e.r.mentah(struct.pack('<BB', 130, (13 << 4) | 10))
    e.r.const_desimal(13, 4410.0)
    e.hitung(169, 10, 10, 13)
    e.r.const_desimal(13, 0.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(59, 13, L20)
    e.r.const_desimal(10, 0.0)
    e.tandai(L20)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(61, 13, L21)
    e.r.const_desimal(10, 1.0)
    e.tandai(L21)
    e.hitung(45, 13, 10, 11)
    e.r.lompat_jika_nol(59, 13, L22)
    e.pindah(11, 10)
    e.tandai(L22)
    e.r.mentah(struct.pack('<BB', 137, (6 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 10))
    e.r.const_desimal(13, 0.5)
    e.hitung(168, 10, 10, 13)
    e.hitung(166, 13, 6, 6)
    e.r.mentah(struct.pack('<BB', 137, (13 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 13))
    e.r.const_desimal(8, 0.15)
    e.hitung(168, 13, 13, 8)
    e.hitung(166, 10, 10, 13)
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 13))
    e.r.const_desimal(8, 0.25)
    e.hitung(168, 13, 13, 8)
    e.hitung(166, 10, 10, 13)
    e.hitung(168, 10, 10, 11)
    e.r.const_desimal(13, -1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(59, 13, L23)
    e.r.const_desimal(10, -1.0)
    e.tandai(L23)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(61, 13, L24)
    e.r.const_desimal(10, 1.0)
    e.tandai(L24)
    e.r.const_desimal(13, 32767.0)
    e.hitung(168, 10, 10, 13)
    e.r.mentah(struct.pack('<BB', 135, (10 << 4) | 10))
    e.hitung(144, 13, 4, 4)
    e.r.mentah(struct.pack('<BBBB', 81, 10, 0, 13))
    e.const(8, 1)
    e.hitung(144, 13, 13, 8)
    e.r.mentah(struct.pack('<BBBB', 81, 10, 0, 13))
    e.hitung(166, 6, 6, 12)
    e.r.const_desimal(13, 0.0062699)
    e.hitung(166, 7, 7, 13)
    e.const(13, 1)
    e.hitung(144, 2, 2, 13)
    e.hitung(144, 4, 4, 13)
    e.lompat(L16)
    e.tandai(L17)
    e.hitung(144, 13, 4, 4)
    e.sendiri('prosesPenampung', ('V', ['[S', 'I']), [0, 13])
    e.const(11, 0)
    e.const(15, 0)
    e.tandai(L100)
    e.lompat_jika(53, 11, 13, L25)
    e.ambil(10, 'mintaBerhenti', 'I')
    e.lompat_tidak_nol(10, L14)
    e.ambil(10, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(10, L107)
    e.hitung(145, 14, 13, 11)
    e.virtual('Landroid/media/AudioTrack;', 'write', ('I', ['[S', 'I', 'I']), [10, 0, 11, 14], hasil=10)
    e.r.lompat_jika_nol(60, 10, L111)
    e.r.lompat_jika_nol(58, 10, L107)
    e.const(10, 1)
    e.hitung(144, 15, 15, 10)
    e.ambil(10, 'keadaanAudio', 'I')
    e.const(14, 2)
    e.lompat_jika(50, 10, 14, L112)
    e.const(10, 50)
    e.lompat_jika(53, 15, 10, L107)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L100)
    e.tandai(L112)
    e.const(15, 0)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L100)
    e.tandai(L111)
    e.hitung(144, 11, 11, 10)
    e.const(15, 0)
    e.ambil(10, 'tulisPertama', 'I')
    e.lompat_tidak_nol(10, L100)
    e.const(10, 1)
    e.simpan(10, 'tulisPertama', 'I')
    e.ambil(10, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(10, L100)
    e.virtual('Landroid/media/AudioTrack;', 'play', ('V', []), [10])
    e.lompat(L100)
    e.tandai(L25)
    e.lompat(L14)
    e.tandai(L15)
    e.r.const_desimal(5, 392.0)
    e.const(14, 450)
    e.const(13, 44100)
    e.hitung(146, 3, 14, 13)
    e.const(13, 1000)
    e.hitung(147, 3, 3, 13)
    e.r.const_desimal(12, 6.2831855)
    e.hitung(168, 12, 12, 5)
    e.r.const_desimal(13, 44100.0)
    e.hitung(169, 12, 12, 13)
    e.const(2, 0)
    e.tandai(L26)
    e.lompat_jika(53, 2, 3, L27)
    e.sendiri('tungguJeda', ('I', []), [], hasil=13)
    e.lompat_nol(13, L27)
    e.sendiri('bacaPengaturanEq', ('V', []), [])
    e.const(4, 0)
    e.tandai(L28)
    e.const(13, 1024)
    e.lompat_jika(53, 4, 13, L29)
    e.lompat_jika(53, 2, 3, L29)
    e.r.mentah(struct.pack('<BB', 130, (2 << 4) | 11))
    e.r.const_desimal(13, 2205.0)
    e.hitung(169, 11, 11, 13)
    e.r.const_desimal(13, 0.0)
    e.hitung(45, 13, 11, 13)
    e.r.lompat_jika_nol(59, 13, L30)
    e.r.const_desimal(11, 0.0)
    e.tandai(L30)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 11, 13)
    e.r.lompat_jika_nol(61, 13, L31)
    e.r.const_desimal(11, 1.0)
    e.tandai(L31)
    e.hitung(145, 13, 3, 2)
    e.r.mentah(struct.pack('<BB', 130, (13 << 4) | 10))
    e.r.const_desimal(13, 4410.0)
    e.hitung(169, 10, 10, 13)
    e.r.const_desimal(13, 0.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(59, 13, L32)
    e.r.const_desimal(10, 0.0)
    e.tandai(L32)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(61, 13, L33)
    e.r.const_desimal(10, 1.0)
    e.tandai(L33)
    e.hitung(45, 13, 10, 11)
    e.r.lompat_jika_nol(59, 13, L34)
    e.pindah(11, 10)
    e.tandai(L34)
    e.r.mentah(struct.pack('<BB', 137, (6 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 10))
    e.r.const_desimal(13, 0.5)
    e.hitung(168, 10, 10, 13)
    e.hitung(166, 13, 6, 6)
    e.r.mentah(struct.pack('<BB', 137, (13 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 13))
    e.r.const_desimal(8, 0.15)
    e.hitung(168, 13, 13, 8)
    e.hitung(166, 10, 10, 13)
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 13))
    e.r.const_desimal(8, 0.25)
    e.hitung(168, 13, 13, 8)
    e.hitung(166, 10, 10, 13)
    e.hitung(168, 10, 10, 11)
    e.r.const_desimal(13, -1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(59, 13, L35)
    e.r.const_desimal(10, -1.0)
    e.tandai(L35)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(61, 13, L36)
    e.r.const_desimal(10, 1.0)
    e.tandai(L36)
    e.r.const_desimal(13, 32767.0)
    e.hitung(168, 10, 10, 13)
    e.r.mentah(struct.pack('<BB', 135, (10 << 4) | 10))
    e.hitung(144, 13, 4, 4)
    e.r.mentah(struct.pack('<BBBB', 81, 10, 0, 13))
    e.const(8, 1)
    e.hitung(144, 13, 13, 8)
    e.r.mentah(struct.pack('<BBBB', 81, 10, 0, 13))
    e.hitung(166, 6, 6, 12)
    e.r.const_desimal(13, 0.0062699)
    e.hitung(166, 7, 7, 13)
    e.const(13, 1)
    e.hitung(144, 2, 2, 13)
    e.hitung(144, 4, 4, 13)
    e.lompat(L28)
    e.tandai(L29)
    e.hitung(144, 13, 4, 4)
    e.sendiri('prosesPenampung', ('V', ['[S', 'I']), [0, 13])
    e.const(11, 0)
    e.const(15, 0)
    e.tandai(L101)
    e.lompat_jika(53, 11, 13, L37)
    e.ambil(10, 'mintaBerhenti', 'I')
    e.lompat_tidak_nol(10, L26)
    e.ambil(10, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(10, L107)
    e.hitung(145, 14, 13, 11)
    e.virtual('Landroid/media/AudioTrack;', 'write', ('I', ['[S', 'I', 'I']), [10, 0, 11, 14], hasil=10)
    e.r.lompat_jika_nol(60, 10, L114)
    e.r.lompat_jika_nol(58, 10, L107)
    e.const(10, 1)
    e.hitung(144, 15, 15, 10)
    e.ambil(10, 'keadaanAudio', 'I')
    e.const(14, 2)
    e.lompat_jika(50, 10, 14, L115)
    e.const(10, 50)
    e.lompat_jika(53, 15, 10, L107)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L101)
    e.tandai(L115)
    e.const(15, 0)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L101)
    e.tandai(L114)
    e.hitung(144, 11, 11, 10)
    e.const(15, 0)
    e.ambil(10, 'tulisPertama', 'I')
    e.lompat_tidak_nol(10, L101)
    e.const(10, 1)
    e.simpan(10, 'tulisPertama', 'I')
    e.ambil(10, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(10, L101)
    e.virtual('Landroid/media/AudioTrack;', 'play', ('V', []), [10])
    e.lompat(L101)
    e.tandai(L37)
    e.lompat(L26)
    e.tandai(L27)
    e.r.const_desimal(5, 523.25)
    e.const(14, 700)
    e.const(13, 44100)
    e.hitung(146, 3, 14, 13)
    e.const(13, 1000)
    e.hitung(147, 3, 3, 13)
    e.r.const_desimal(12, 6.2831855)
    e.hitung(168, 12, 12, 5)
    e.r.const_desimal(13, 44100.0)
    e.hitung(169, 12, 12, 13)
    e.const(2, 0)
    e.tandai(L38)
    e.lompat_jika(53, 2, 3, L39)
    e.sendiri('tungguJeda', ('I', []), [], hasil=13)
    e.lompat_nol(13, L39)
    e.sendiri('bacaPengaturanEq', ('V', []), [])
    e.const(4, 0)
    e.tandai(L40)
    e.const(13, 1024)
    e.lompat_jika(53, 4, 13, L41)
    e.lompat_jika(53, 2, 3, L41)
    e.r.mentah(struct.pack('<BB', 130, (2 << 4) | 11))
    e.r.const_desimal(13, 2205.0)
    e.hitung(169, 11, 11, 13)
    e.r.const_desimal(13, 0.0)
    e.hitung(45, 13, 11, 13)
    e.r.lompat_jika_nol(59, 13, L42)
    e.r.const_desimal(11, 0.0)
    e.tandai(L42)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 11, 13)
    e.r.lompat_jika_nol(61, 13, L43)
    e.r.const_desimal(11, 1.0)
    e.tandai(L43)
    e.hitung(145, 13, 3, 2)
    e.r.mentah(struct.pack('<BB', 130, (13 << 4) | 10))
    e.r.const_desimal(13, 4410.0)
    e.hitung(169, 10, 10, 13)
    e.r.const_desimal(13, 0.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(59, 13, L44)
    e.r.const_desimal(10, 0.0)
    e.tandai(L44)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(61, 13, L45)
    e.r.const_desimal(10, 1.0)
    e.tandai(L45)
    e.hitung(45, 13, 10, 11)
    e.r.lompat_jika_nol(59, 13, L46)
    e.pindah(11, 10)
    e.tandai(L46)
    e.r.mentah(struct.pack('<BB', 137, (6 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 10))
    e.r.const_desimal(13, 0.5)
    e.hitung(168, 10, 10, 13)
    e.hitung(166, 13, 6, 6)
    e.r.mentah(struct.pack('<BB', 137, (13 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 13))
    e.r.const_desimal(8, 0.15)
    e.hitung(168, 13, 13, 8)
    e.hitung(166, 10, 10, 13)
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 13))
    e.r.const_desimal(8, 0.25)
    e.hitung(168, 13, 13, 8)
    e.hitung(166, 10, 10, 13)
    e.hitung(168, 10, 10, 11)
    e.r.const_desimal(13, -1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(59, 13, L47)
    e.r.const_desimal(10, -1.0)
    e.tandai(L47)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(61, 13, L48)
    e.r.const_desimal(10, 1.0)
    e.tandai(L48)
    e.r.const_desimal(13, 32767.0)
    e.hitung(168, 10, 10, 13)
    e.r.mentah(struct.pack('<BB', 135, (10 << 4) | 10))
    e.hitung(144, 13, 4, 4)
    e.r.mentah(struct.pack('<BBBB', 81, 10, 0, 13))
    e.const(8, 1)
    e.hitung(144, 13, 13, 8)
    e.r.mentah(struct.pack('<BBBB', 81, 10, 0, 13))
    e.hitung(166, 6, 6, 12)
    e.r.const_desimal(13, 0.0062699)
    e.hitung(166, 7, 7, 13)
    e.const(13, 1)
    e.hitung(144, 2, 2, 13)
    e.hitung(144, 4, 4, 13)
    e.lompat(L40)
    e.tandai(L41)
    e.hitung(144, 13, 4, 4)
    e.sendiri('prosesPenampung', ('V', ['[S', 'I']), [0, 13])
    e.const(11, 0)
    e.const(15, 0)
    e.tandai(L102)
    e.lompat_jika(53, 11, 13, L49)
    e.ambil(10, 'mintaBerhenti', 'I')
    e.lompat_tidak_nol(10, L38)
    e.ambil(10, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(10, L107)
    e.hitung(145, 14, 13, 11)
    e.virtual('Landroid/media/AudioTrack;', 'write', ('I', ['[S', 'I', 'I']), [10, 0, 11, 14], hasil=10)
    e.r.lompat_jika_nol(60, 10, L117)
    e.r.lompat_jika_nol(58, 10, L107)
    e.const(10, 1)
    e.hitung(144, 15, 15, 10)
    e.ambil(10, 'keadaanAudio', 'I')
    e.const(14, 2)
    e.lompat_jika(50, 10, 14, L118)
    e.const(10, 50)
    e.lompat_jika(53, 15, 10, L107)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L102)
    e.tandai(L118)
    e.const(15, 0)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L102)
    e.tandai(L117)
    e.hitung(144, 11, 11, 10)
    e.const(15, 0)
    e.ambil(10, 'tulisPertama', 'I')
    e.lompat_tidak_nol(10, L102)
    e.const(10, 1)
    e.simpan(10, 'tulisPertama', 'I')
    e.ambil(10, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(10, L102)
    e.virtual('Landroid/media/AudioTrack;', 'play', ('V', []), [10])
    e.lompat(L102)
    e.tandai(L49)
    e.lompat(L38)
    e.tandai(L39)
    e.r.const_desimal(5, 392.0)
    e.const(14, 450)
    e.const(13, 44100)
    e.hitung(146, 3, 14, 13)
    e.const(13, 1000)
    e.hitung(147, 3, 3, 13)
    e.r.const_desimal(12, 6.2831855)
    e.hitung(168, 12, 12, 5)
    e.r.const_desimal(13, 44100.0)
    e.hitung(169, 12, 12, 13)
    e.const(2, 0)
    e.tandai(L50)
    e.lompat_jika(53, 2, 3, L51)
    e.sendiri('tungguJeda', ('I', []), [], hasil=13)
    e.lompat_nol(13, L51)
    e.sendiri('bacaPengaturanEq', ('V', []), [])
    e.const(4, 0)
    e.tandai(L52)
    e.const(13, 1024)
    e.lompat_jika(53, 4, 13, L53)
    e.lompat_jika(53, 2, 3, L53)
    e.r.mentah(struct.pack('<BB', 130, (2 << 4) | 11))
    e.r.const_desimal(13, 2205.0)
    e.hitung(169, 11, 11, 13)
    e.r.const_desimal(13, 0.0)
    e.hitung(45, 13, 11, 13)
    e.r.lompat_jika_nol(59, 13, L54)
    e.r.const_desimal(11, 0.0)
    e.tandai(L54)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 11, 13)
    e.r.lompat_jika_nol(61, 13, L55)
    e.r.const_desimal(11, 1.0)
    e.tandai(L55)
    e.hitung(145, 13, 3, 2)
    e.r.mentah(struct.pack('<BB', 130, (13 << 4) | 10))
    e.r.const_desimal(13, 4410.0)
    e.hitung(169, 10, 10, 13)
    e.r.const_desimal(13, 0.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(59, 13, L56)
    e.r.const_desimal(10, 0.0)
    e.tandai(L56)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(61, 13, L57)
    e.r.const_desimal(10, 1.0)
    e.tandai(L57)
    e.hitung(45, 13, 10, 11)
    e.r.lompat_jika_nol(59, 13, L58)
    e.pindah(11, 10)
    e.tandai(L58)
    e.r.mentah(struct.pack('<BB', 137, (6 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 10))
    e.r.const_desimal(13, 0.5)
    e.hitung(168, 10, 10, 13)
    e.hitung(166, 13, 6, 6)
    e.r.mentah(struct.pack('<BB', 137, (13 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 13))
    e.r.const_desimal(8, 0.15)
    e.hitung(168, 13, 13, 8)
    e.hitung(166, 10, 10, 13)
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 13))
    e.r.const_desimal(8, 0.25)
    e.hitung(168, 13, 13, 8)
    e.hitung(166, 10, 10, 13)
    e.hitung(168, 10, 10, 11)
    e.r.const_desimal(13, -1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(59, 13, L59)
    e.r.const_desimal(10, -1.0)
    e.tandai(L59)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(61, 13, L60)
    e.r.const_desimal(10, 1.0)
    e.tandai(L60)
    e.r.const_desimal(13, 32767.0)
    e.hitung(168, 10, 10, 13)
    e.r.mentah(struct.pack('<BB', 135, (10 << 4) | 10))
    e.hitung(144, 13, 4, 4)
    e.r.mentah(struct.pack('<BBBB', 81, 10, 0, 13))
    e.const(8, 1)
    e.hitung(144, 13, 13, 8)
    e.r.mentah(struct.pack('<BBBB', 81, 10, 0, 13))
    e.hitung(166, 6, 6, 12)
    e.r.const_desimal(13, 0.0062699)
    e.hitung(166, 7, 7, 13)
    e.const(13, 1)
    e.hitung(144, 2, 2, 13)
    e.hitung(144, 4, 4, 13)
    e.lompat(L52)
    e.tandai(L53)
    e.hitung(144, 13, 4, 4)
    e.sendiri('prosesPenampung', ('V', ['[S', 'I']), [0, 13])
    e.const(11, 0)
    e.const(15, 0)
    e.tandai(L103)
    e.lompat_jika(53, 11, 13, L61)
    e.ambil(10, 'mintaBerhenti', 'I')
    e.lompat_tidak_nol(10, L50)
    e.ambil(10, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(10, L107)
    e.hitung(145, 14, 13, 11)
    e.virtual('Landroid/media/AudioTrack;', 'write', ('I', ['[S', 'I', 'I']), [10, 0, 11, 14], hasil=10)
    e.r.lompat_jika_nol(60, 10, L120)
    e.r.lompat_jika_nol(58, 10, L107)
    e.const(10, 1)
    e.hitung(144, 15, 15, 10)
    e.ambil(10, 'keadaanAudio', 'I')
    e.const(14, 2)
    e.lompat_jika(50, 10, 14, L121)
    e.const(10, 50)
    e.lompat_jika(53, 15, 10, L107)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L103)
    e.tandai(L121)
    e.const(15, 0)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L103)
    e.tandai(L120)
    e.hitung(144, 11, 11, 10)
    e.const(15, 0)
    e.ambil(10, 'tulisPertama', 'I')
    e.lompat_tidak_nol(10, L103)
    e.const(10, 1)
    e.simpan(10, 'tulisPertama', 'I')
    e.ambil(10, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(10, L103)
    e.virtual('Landroid/media/AudioTrack;', 'play', ('V', []), [10])
    e.lompat(L103)
    e.tandai(L61)
    e.lompat(L50)
    e.tandai(L51)
    e.r.const_desimal(5, 329.63)
    e.const(14, 450)
    e.const(13, 44100)
    e.hitung(146, 3, 14, 13)
    e.const(13, 1000)
    e.hitung(147, 3, 3, 13)
    e.r.const_desimal(12, 6.2831855)
    e.hitung(168, 12, 12, 5)
    e.r.const_desimal(13, 44100.0)
    e.hitung(169, 12, 12, 13)
    e.const(2, 0)
    e.tandai(L62)
    e.lompat_jika(53, 2, 3, L63)
    e.sendiri('tungguJeda', ('I', []), [], hasil=13)
    e.lompat_nol(13, L63)
    e.sendiri('bacaPengaturanEq', ('V', []), [])
    e.const(4, 0)
    e.tandai(L64)
    e.const(13, 1024)
    e.lompat_jika(53, 4, 13, L65)
    e.lompat_jika(53, 2, 3, L65)
    e.r.mentah(struct.pack('<BB', 130, (2 << 4) | 11))
    e.r.const_desimal(13, 2205.0)
    e.hitung(169, 11, 11, 13)
    e.r.const_desimal(13, 0.0)
    e.hitung(45, 13, 11, 13)
    e.r.lompat_jika_nol(59, 13, L66)
    e.r.const_desimal(11, 0.0)
    e.tandai(L66)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 11, 13)
    e.r.lompat_jika_nol(61, 13, L67)
    e.r.const_desimal(11, 1.0)
    e.tandai(L67)
    e.hitung(145, 13, 3, 2)
    e.r.mentah(struct.pack('<BB', 130, (13 << 4) | 10))
    e.r.const_desimal(13, 4410.0)
    e.hitung(169, 10, 10, 13)
    e.r.const_desimal(13, 0.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(59, 13, L68)
    e.r.const_desimal(10, 0.0)
    e.tandai(L68)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(61, 13, L69)
    e.r.const_desimal(10, 1.0)
    e.tandai(L69)
    e.hitung(45, 13, 10, 11)
    e.r.lompat_jika_nol(59, 13, L70)
    e.pindah(11, 10)
    e.tandai(L70)
    e.r.mentah(struct.pack('<BB', 137, (6 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 10))
    e.r.const_desimal(13, 0.5)
    e.hitung(168, 10, 10, 13)
    e.hitung(166, 13, 6, 6)
    e.r.mentah(struct.pack('<BB', 137, (13 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 13))
    e.r.const_desimal(8, 0.15)
    e.hitung(168, 13, 13, 8)
    e.hitung(166, 10, 10, 13)
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 13))
    e.r.const_desimal(8, 0.25)
    e.hitung(168, 13, 13, 8)
    e.hitung(166, 10, 10, 13)
    e.hitung(168, 10, 10, 11)
    e.r.const_desimal(13, -1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(59, 13, L71)
    e.r.const_desimal(10, -1.0)
    e.tandai(L71)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(61, 13, L72)
    e.r.const_desimal(10, 1.0)
    e.tandai(L72)
    e.r.const_desimal(13, 32767.0)
    e.hitung(168, 10, 10, 13)
    e.r.mentah(struct.pack('<BB', 135, (10 << 4) | 10))
    e.hitung(144, 13, 4, 4)
    e.r.mentah(struct.pack('<BBBB', 81, 10, 0, 13))
    e.const(8, 1)
    e.hitung(144, 13, 13, 8)
    e.r.mentah(struct.pack('<BBBB', 81, 10, 0, 13))
    e.hitung(166, 6, 6, 12)
    e.r.const_desimal(13, 0.0062699)
    e.hitung(166, 7, 7, 13)
    e.const(13, 1)
    e.hitung(144, 2, 2, 13)
    e.hitung(144, 4, 4, 13)
    e.lompat(L64)
    e.tandai(L65)
    e.hitung(144, 13, 4, 4)
    e.sendiri('prosesPenampung', ('V', ['[S', 'I']), [0, 13])
    e.const(11, 0)
    e.const(15, 0)
    e.tandai(L104)
    e.lompat_jika(53, 11, 13, L73)
    e.ambil(10, 'mintaBerhenti', 'I')
    e.lompat_tidak_nol(10, L62)
    e.ambil(10, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(10, L107)
    e.hitung(145, 14, 13, 11)
    e.virtual('Landroid/media/AudioTrack;', 'write', ('I', ['[S', 'I', 'I']), [10, 0, 11, 14], hasil=10)
    e.r.lompat_jika_nol(60, 10, L123)
    e.r.lompat_jika_nol(58, 10, L107)
    e.const(10, 1)
    e.hitung(144, 15, 15, 10)
    e.ambil(10, 'keadaanAudio', 'I')
    e.const(14, 2)
    e.lompat_jika(50, 10, 14, L124)
    e.const(10, 50)
    e.lompat_jika(53, 15, 10, L107)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L104)
    e.tandai(L124)
    e.const(15, 0)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L104)
    e.tandai(L123)
    e.hitung(144, 11, 11, 10)
    e.const(15, 0)
    e.ambil(10, 'tulisPertama', 'I')
    e.lompat_tidak_nol(10, L104)
    e.const(10, 1)
    e.simpan(10, 'tulisPertama', 'I')
    e.ambil(10, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(10, L104)
    e.virtual('Landroid/media/AudioTrack;', 'play', ('V', []), [10])
    e.lompat(L104)
    e.tandai(L73)
    e.lompat(L62)
    e.tandai(L63)
    e.r.const_desimal(5, 293.66)
    e.const(14, 450)
    e.const(13, 44100)
    e.hitung(146, 3, 14, 13)
    e.const(13, 1000)
    e.hitung(147, 3, 3, 13)
    e.r.const_desimal(12, 6.2831855)
    e.hitung(168, 12, 12, 5)
    e.r.const_desimal(13, 44100.0)
    e.hitung(169, 12, 12, 13)
    e.const(2, 0)
    e.tandai(L74)
    e.lompat_jika(53, 2, 3, L75)
    e.sendiri('tungguJeda', ('I', []), [], hasil=13)
    e.lompat_nol(13, L75)
    e.sendiri('bacaPengaturanEq', ('V', []), [])
    e.const(4, 0)
    e.tandai(L76)
    e.const(13, 1024)
    e.lompat_jika(53, 4, 13, L77)
    e.lompat_jika(53, 2, 3, L77)
    e.r.mentah(struct.pack('<BB', 130, (2 << 4) | 11))
    e.r.const_desimal(13, 2205.0)
    e.hitung(169, 11, 11, 13)
    e.r.const_desimal(13, 0.0)
    e.hitung(45, 13, 11, 13)
    e.r.lompat_jika_nol(59, 13, L78)
    e.r.const_desimal(11, 0.0)
    e.tandai(L78)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 11, 13)
    e.r.lompat_jika_nol(61, 13, L79)
    e.r.const_desimal(11, 1.0)
    e.tandai(L79)
    e.hitung(145, 13, 3, 2)
    e.r.mentah(struct.pack('<BB', 130, (13 << 4) | 10))
    e.r.const_desimal(13, 4410.0)
    e.hitung(169, 10, 10, 13)
    e.r.const_desimal(13, 0.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(59, 13, L80)
    e.r.const_desimal(10, 0.0)
    e.tandai(L80)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(61, 13, L81)
    e.r.const_desimal(10, 1.0)
    e.tandai(L81)
    e.hitung(45, 13, 10, 11)
    e.r.lompat_jika_nol(59, 13, L82)
    e.pindah(11, 10)
    e.tandai(L82)
    e.r.mentah(struct.pack('<BB', 137, (6 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 10))
    e.r.const_desimal(13, 0.5)
    e.hitung(168, 10, 10, 13)
    e.hitung(166, 13, 6, 6)
    e.r.mentah(struct.pack('<BB', 137, (13 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 13))
    e.r.const_desimal(8, 0.15)
    e.hitung(168, 13, 13, 8)
    e.hitung(166, 10, 10, 13)
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 13))
    e.r.const_desimal(8, 0.25)
    e.hitung(168, 13, 13, 8)
    e.hitung(166, 10, 10, 13)
    e.hitung(168, 10, 10, 11)
    e.r.const_desimal(13, -1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(59, 13, L83)
    e.r.const_desimal(10, -1.0)
    e.tandai(L83)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(61, 13, L84)
    e.r.const_desimal(10, 1.0)
    e.tandai(L84)
    e.r.const_desimal(13, 32767.0)
    e.hitung(168, 10, 10, 13)
    e.r.mentah(struct.pack('<BB', 135, (10 << 4) | 10))
    e.hitung(144, 13, 4, 4)
    e.r.mentah(struct.pack('<BBBB', 81, 10, 0, 13))
    e.const(8, 1)
    e.hitung(144, 13, 13, 8)
    e.r.mentah(struct.pack('<BBBB', 81, 10, 0, 13))
    e.hitung(166, 6, 6, 12)
    e.r.const_desimal(13, 0.0062699)
    e.hitung(166, 7, 7, 13)
    e.const(13, 1)
    e.hitung(144, 2, 2, 13)
    e.hitung(144, 4, 4, 13)
    e.lompat(L76)
    e.tandai(L77)
    e.hitung(144, 13, 4, 4)
    e.sendiri('prosesPenampung', ('V', ['[S', 'I']), [0, 13])
    e.const(11, 0)
    e.const(15, 0)
    e.tandai(L105)
    e.lompat_jika(53, 11, 13, L85)
    e.ambil(10, 'mintaBerhenti', 'I')
    e.lompat_tidak_nol(10, L74)
    e.ambil(10, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(10, L107)
    e.hitung(145, 14, 13, 11)
    e.virtual('Landroid/media/AudioTrack;', 'write', ('I', ['[S', 'I', 'I']), [10, 0, 11, 14], hasil=10)
    e.r.lompat_jika_nol(60, 10, L126)
    e.r.lompat_jika_nol(58, 10, L107)
    e.const(10, 1)
    e.hitung(144, 15, 15, 10)
    e.ambil(10, 'keadaanAudio', 'I')
    e.const(14, 2)
    e.lompat_jika(50, 10, 14, L127)
    e.const(10, 50)
    e.lompat_jika(53, 15, 10, L107)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L105)
    e.tandai(L127)
    e.const(15, 0)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L105)
    e.tandai(L126)
    e.hitung(144, 11, 11, 10)
    e.const(15, 0)
    e.ambil(10, 'tulisPertama', 'I')
    e.lompat_tidak_nol(10, L105)
    e.const(10, 1)
    e.simpan(10, 'tulisPertama', 'I')
    e.ambil(10, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(10, L105)
    e.virtual('Landroid/media/AudioTrack;', 'play', ('V', []), [10])
    e.lompat(L105)
    e.tandai(L85)
    e.lompat(L74)
    e.tandai(L75)
    e.r.const_desimal(5, 261.63)
    e.const(14, 900)
    e.const(13, 44100)
    e.hitung(146, 3, 14, 13)
    e.const(13, 1000)
    e.hitung(147, 3, 3, 13)
    e.r.const_desimal(12, 6.2831855)
    e.hitung(168, 12, 12, 5)
    e.r.const_desimal(13, 44100.0)
    e.hitung(169, 12, 12, 13)
    e.const(2, 0)
    e.tandai(L86)
    e.lompat_jika(53, 2, 3, L87)
    e.sendiri('tungguJeda', ('I', []), [], hasil=13)
    e.lompat_nol(13, L87)
    e.sendiri('bacaPengaturanEq', ('V', []), [])
    e.const(4, 0)
    e.tandai(L88)
    e.const(13, 1024)
    e.lompat_jika(53, 4, 13, L89)
    e.lompat_jika(53, 2, 3, L89)
    e.r.mentah(struct.pack('<BB', 130, (2 << 4) | 11))
    e.r.const_desimal(13, 2205.0)
    e.hitung(169, 11, 11, 13)
    e.r.const_desimal(13, 0.0)
    e.hitung(45, 13, 11, 13)
    e.r.lompat_jika_nol(59, 13, L90)
    e.r.const_desimal(11, 0.0)
    e.tandai(L90)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 11, 13)
    e.r.lompat_jika_nol(61, 13, L91)
    e.r.const_desimal(11, 1.0)
    e.tandai(L91)
    e.hitung(145, 13, 3, 2)
    e.r.mentah(struct.pack('<BB', 130, (13 << 4) | 10))
    e.r.const_desimal(13, 4410.0)
    e.hitung(169, 10, 10, 13)
    e.r.const_desimal(13, 0.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(59, 13, L92)
    e.r.const_desimal(10, 0.0)
    e.tandai(L92)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(61, 13, L93)
    e.r.const_desimal(10, 1.0)
    e.tandai(L93)
    e.hitung(45, 13, 10, 11)
    e.r.lompat_jika_nol(59, 13, L94)
    e.pindah(11, 10)
    e.tandai(L94)
    e.r.mentah(struct.pack('<BB', 137, (6 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 10))
    e.r.const_desimal(13, 0.5)
    e.hitung(168, 10, 10, 13)
    e.hitung(166, 13, 6, 6)
    e.r.mentah(struct.pack('<BB', 137, (13 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 13))
    e.r.const_desimal(8, 0.15)
    e.hitung(168, 13, 13, 8)
    e.hitung(166, 10, 10, 13)
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'sin', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 13))
    e.r.const_desimal(8, 0.25)
    e.hitung(168, 13, 13, 8)
    e.hitung(166, 10, 10, 13)
    e.hitung(168, 10, 10, 11)
    e.r.const_desimal(13, -1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(59, 13, L95)
    e.r.const_desimal(10, -1.0)
    e.tandai(L95)
    e.r.const_desimal(13, 1.0)
    e.hitung(45, 13, 10, 13)
    e.r.lompat_jika_nol(61, 13, L96)
    e.r.const_desimal(10, 1.0)
    e.tandai(L96)
    e.r.const_desimal(13, 32767.0)
    e.hitung(168, 10, 10, 13)
    e.r.mentah(struct.pack('<BB', 135, (10 << 4) | 10))
    e.hitung(144, 13, 4, 4)
    e.r.mentah(struct.pack('<BBBB', 81, 10, 0, 13))
    e.const(8, 1)
    e.hitung(144, 13, 13, 8)
    e.r.mentah(struct.pack('<BBBB', 81, 10, 0, 13))
    e.hitung(166, 6, 6, 12)
    e.r.const_desimal(13, 0.0062699)
    e.hitung(166, 7, 7, 13)
    e.const(13, 1)
    e.hitung(144, 2, 2, 13)
    e.hitung(144, 4, 4, 13)
    e.lompat(L88)
    e.tandai(L89)
    e.hitung(144, 13, 4, 4)
    e.sendiri('prosesPenampung', ('V', ['[S', 'I']), [0, 13])
    e.const(11, 0)
    e.const(15, 0)
    e.tandai(L106)
    e.lompat_jika(53, 11, 13, L97)
    e.ambil(10, 'mintaBerhenti', 'I')
    e.lompat_tidak_nol(10, L86)
    e.ambil(10, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(10, L107)
    e.hitung(145, 14, 13, 11)
    e.virtual('Landroid/media/AudioTrack;', 'write', ('I', ['[S', 'I', 'I']), [10, 0, 11, 14], hasil=10)
    e.r.lompat_jika_nol(60, 10, L129)
    e.r.lompat_jika_nol(58, 10, L107)
    e.const(10, 1)
    e.hitung(144, 15, 15, 10)
    e.ambil(10, 'keadaanAudio', 'I')
    e.const(14, 2)
    e.lompat_jika(50, 10, 14, L130)
    e.const(10, 50)
    e.lompat_jika(53, 15, 10, L107)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L106)
    e.tandai(L130)
    e.const(15, 0)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L106)
    e.tandai(L129)
    e.hitung(144, 11, 11, 10)
    e.const(15, 0)
    e.ambil(10, 'tulisPertama', 'I')
    e.lompat_tidak_nol(10, L106)
    e.const(10, 1)
    e.simpan(10, 'tulisPertama', 'I')
    e.ambil(10, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(10, L106)
    e.virtual('Landroid/media/AudioTrack;', 'play', ('V', []), [10])
    e.lompat(L106)
    e.tandai(L97)
    e.lompat(L86)
    e.tandai(L87)
    e.ambil(13, 'mintaBerhenti', 'I')
    e.lompat_tidak_nol(13, L98)
    e.umumkan('Nada contoh selesai.')
    e.tandai(L98)
    e.kembali()
    e.tandai(L107)
    e.teks(9, 'Keluaran suara gagal ditulis. '
              'Putaran dihentikan.')
    e.sendiri('tandaiGagalPutaran',
              ('V', ['Ljava/lang/String;']), [9])
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_jalankanaudio(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    # regs 10 wajib: umumkan memakai register gores
    # v9, regs 6 membuat v9 di luar regs.
    e.mulai(kelas, 'jalankanAudio', 10, 0, 2)
    L0 = e.label()
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L5 = e.label()
    L6 = e.label()
    L7 = e.label()
    L8 = e.label()
    L9 = e.label()
    L10 = e.label()
    # Prioritas utas audio -16 (THREAD_PRIORITY_AUDIO)
    # supaya tidak disela UI/TalkBack atau jatuh ke
    # inti kecil; gagal pun audio tetap jalan.
    e.coba(L8, L9)
    e.const(0, -16)
    e.statis('Landroid/os/Process;', 'setThreadPriority', ('V', ['I']), [0])
    e.tandai(L8)
    e.lompat(L10)
    e.tandai(L9)
    e.tangkap(0)
    e.tandai(L10)
    e.const(0, 0)
    e.simpan(0, 'gagalPutaran', 'I')
    e.simpan(0, 'pesanGagalPutaran', 'Ljava/lang/String;')
    e.coba(L1, L2)
    e.ambil(0, 'modeAudio', 'I')
    e.lompat_tidak_nol(0, L3)
    e.sendiri('putarBerkas', ('V', []), [])
    e.lompat(L4)
    e.tandai(L3)
    e.const(1, 1)
    e.lompat_jika(51, 0, 1, L7)
    e.sendiri('putarContoh', ('V', []), [])
    e.lompat(L4)
    e.tandai(L7)
    e.sendiri('putarDataPCM', ('V', []), [])
    e.tandai(L4)
    e.tandai(L1)
    e.lompat(L5)
    e.tandai(L2)
    e.tangkap(1)
    e.ambil(0, 'mintaBerhenti', 'I')
    e.lompat_tidak_nol(0, L6)
    e.virtual('Ljava/lang/Object;', 'getClass', ('Ljava/lang/Class;', []), [1], hasil=2, objek=True)
    e.virtual('Ljava/lang/Class;', 'getName', ('Ljava/lang/String;', []), [2], hasil=2, objek=True)
    e.teks(9, 'Putaran gagal. Galat ')
    e.virtual('Ljava/lang/String;', 'concat', ('Ljava/lang/String;', ['Ljava/lang/String;']), [9, 2], hasil=9, objek=True)
    e.sendiri('tandaiGagalPutaran',
              ('V', ['Ljava/lang/String;']), [9])
    e.tandai(L6)
    e.tandai(L5)
    e.sendiri('tutupTrek', ('V', []), [])
    # Sinkron status/label badan dari keadaan nyata
    # sebelum keadaanAudio dinolkan: EOS, gagal, dan
    # berhenti sendiri tidak meninggalkan status
    # Lagu diputar dan tombol Berhenti di atas sunyi.
    e.sendiri('sinkronStatusPutar', ('V', []), [])
    e.const(0, 0)
    e.simpan(0, 'keadaanAudio', 'I')
    e.simpan(0, 'mintaBerhenti', 'I')
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_terapkansuaraglobal(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'terapkanSuaraGlobal', 14, 0, 10)
    L0 = e.label()
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L5 = e.label()
    L6 = e.label()
    L7 = e.label()
    L8 = e.label()
    L9 = e.label()
    L10 = e.label()
    L11 = e.label()
    L12 = e.label()
    L13 = e.label()
    L14 = e.label()
    L15 = e.label()
    L16 = e.label()
    L17 = e.label()
    L18 = e.label()
    L19 = e.label()
    L20 = e.label()
    L21 = e.label()
    L22 = e.label()
    L23 = e.label()
    L24 = e.label()
    L25 = e.label()
    L26 = e.label()
    L27 = e.label()
    L28 = e.label()
    L29 = e.label()
    L30 = e.label()
    L31 = e.label()
    L32 = e.label()
    L33 = e.label()
    L34 = e.label()
    L35 = e.label()
    L36 = e.label()
    L37 = e.label()
    L38 = e.label()
    L53 = e.label()
    L59 = e.label()
    L60 = e.label()
    L61 = e.label()
    e.ambil_luar(0, 'Landroid/os/Build$VERSION;', 'SDK_INT', 'I')
    e.const(1, 28)
    e.lompat_jika(53, 0, 1, L1)
    e.umumkan('Suara global perlu Android 9 ke atas. Pemutar PLA tetap bekerja penuh.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L1)
    # bacaPengaturanEq di dalam coba: berkas pengaturan rusak
    # di utas UI tidak membunuh proses, penangan L3
    # mengumumkan suara global ditolak.
    e.coba(L2, L3)
    e.sendiri('bacaPengaturanEq', ('V', []), [])
    e.ambil(0, 'pengaturanEq', '[F')
    e.ambil(9, 'efekGlobal', 'Landroid/media/audiofx/DynamicsProcessing;')
    e.lompat_nol(9, L4)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing;', 'release', ('V', []), [9])
    e.tandai(L4)
    e.buat(1, 'Landroid/media/audiofx/DynamicsProcessing$Config$Builder;')
    e.const(2, 0)
    e.const(3, 2)
    e.const(4, 1)
    e.const(5, 15)
    e.const(6, 0)
    e.const(7, 0)
    e.const(8, 0)
    e.const(9, 0)
    e.const(10, 1)
    e.r.panggil_rentang(118, e.p.indeks_metode_dari('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', '<init>', ('V', ['I', 'I', 'Z', 'I', 'Z', 'I', 'Z', 'I', 'Z'])), 1, 10)
    e.buat(2, 'Landroid/media/audiofx/DynamicsProcessing$Eq;')
    e.const(3, 1)
    e.const(4, 1)
    e.const(5, 15)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing$Eq;', '<init>', ('V', ['Z', 'Z', 'I']), [2, 3, 4, 5])
    e.const(4, 0)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 18)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.hitung(166, 7, 7, 8)
    e.r.const_desimal(8, -15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(59, 8, L5)
    e.r.const_desimal(7, -15.0)
    e.tandai(L5)
    e.r.const_desimal(8, 15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(61, 8, L6)
    e.r.const_desimal(7, 15.0)
    e.tandai(L6)
    e.buat(3, 'Landroid/media/audiofx/DynamicsProcessing$EqBand;')
    e.const(4, 1)
    e.r.const_desimal(5, 31.0)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing$EqBand;', '<init>', ('V', ['Z', 'F', 'F']), [3, 4, 5, 7])
    e.const(4, 0)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Eq;', 'setBand', ('V', ['I', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;']), [2, 4, 3])
    e.const(4, 1)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 18)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.hitung(166, 7, 7, 8)
    e.r.const_desimal(8, -15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(59, 8, L7)
    e.r.const_desimal(7, -15.0)
    e.tandai(L7)
    e.r.const_desimal(8, 15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(61, 8, L8)
    e.r.const_desimal(7, 15.0)
    e.tandai(L8)
    e.buat(3, 'Landroid/media/audiofx/DynamicsProcessing$EqBand;')
    e.const(4, 1)
    e.r.const_desimal(5, 44.0)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing$EqBand;', '<init>', ('V', ['Z', 'F', 'F']), [3, 4, 5, 7])
    e.const(4, 1)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Eq;', 'setBand', ('V', ['I', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;']), [2, 4, 3])
    e.const(4, 2)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 18)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.hitung(166, 7, 7, 8)
    e.r.const_desimal(8, -15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(59, 8, L9)
    e.r.const_desimal(7, -15.0)
    e.tandai(L9)
    e.r.const_desimal(8, 15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(61, 8, L10)
    e.r.const_desimal(7, 15.0)
    e.tandai(L10)
    e.buat(3, 'Landroid/media/audiofx/DynamicsProcessing$EqBand;')
    e.const(4, 1)
    e.r.const_desimal(5, 60.0)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing$EqBand;', '<init>', ('V', ['Z', 'F', 'F']), [3, 4, 5, 7])
    e.const(4, 2)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Eq;', 'setBand', ('V', ['I', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;']), [2, 4, 3])
    e.const(4, 3)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 18)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.hitung(166, 7, 7, 8)
    e.r.const_desimal(8, -15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(59, 8, L11)
    e.r.const_desimal(7, -15.0)
    e.tandai(L11)
    e.r.const_desimal(8, 15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(61, 8, L12)
    e.r.const_desimal(7, 15.0)
    e.tandai(L12)
    e.buat(3, 'Landroid/media/audiofx/DynamicsProcessing$EqBand;')
    e.const(4, 1)
    e.r.const_desimal(5, 100.0)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing$EqBand;', '<init>', ('V', ['Z', 'F', 'F']), [3, 4, 5, 7])
    e.const(4, 3)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Eq;', 'setBand', ('V', ['I', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;']), [2, 4, 3])
    e.const(4, 4)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 18)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.hitung(166, 7, 7, 8)
    e.r.const_desimal(8, -15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(59, 8, L13)
    e.r.const_desimal(7, -15.0)
    e.tandai(L13)
    e.r.const_desimal(8, 15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(61, 8, L14)
    e.r.const_desimal(7, 15.0)
    e.tandai(L14)
    e.buat(3, 'Landroid/media/audiofx/DynamicsProcessing$EqBand;')
    e.const(4, 1)
    e.r.const_desimal(5, 160.0)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing$EqBand;', '<init>', ('V', ['Z', 'F', 'F']), [3, 4, 5, 7])
    e.const(4, 4)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Eq;', 'setBand', ('V', ['I', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;']), [2, 4, 3])
    e.const(4, 5)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 18)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.hitung(166, 7, 7, 8)
    e.r.const_desimal(8, -15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(59, 8, L15)
    e.r.const_desimal(7, -15.0)
    e.tandai(L15)
    e.r.const_desimal(8, 15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(61, 8, L16)
    e.r.const_desimal(7, 15.0)
    e.tandai(L16)
    e.buat(3, 'Landroid/media/audiofx/DynamicsProcessing$EqBand;')
    e.const(4, 1)
    e.r.const_desimal(5, 250.0)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing$EqBand;', '<init>', ('V', ['Z', 'F', 'F']), [3, 4, 5, 7])
    e.const(4, 5)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Eq;', 'setBand', ('V', ['I', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;']), [2, 4, 3])
    e.const(4, 6)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 19)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.hitung(166, 7, 7, 8)
    e.r.const_desimal(8, -15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(59, 8, L17)
    e.r.const_desimal(7, -15.0)
    e.tandai(L17)
    e.r.const_desimal(8, 15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(61, 8, L18)
    e.r.const_desimal(7, 15.0)
    e.tandai(L18)
    e.buat(3, 'Landroid/media/audiofx/DynamicsProcessing$EqBand;')
    e.const(4, 1)
    e.r.const_desimal(5, 400.0)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing$EqBand;', '<init>', ('V', ['Z', 'F', 'F']), [3, 4, 5, 7])
    e.const(4, 6)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Eq;', 'setBand', ('V', ['I', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;']), [2, 4, 3])
    e.const(4, 7)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 19)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.hitung(166, 7, 7, 8)
    e.r.const_desimal(8, -15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(59, 8, L19)
    e.r.const_desimal(7, -15.0)
    e.tandai(L19)
    e.r.const_desimal(8, 15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(61, 8, L20)
    e.r.const_desimal(7, 15.0)
    e.tandai(L20)
    e.buat(3, 'Landroid/media/audiofx/DynamicsProcessing$EqBand;')
    e.const(4, 1)
    e.r.const_desimal(5, 630.0)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing$EqBand;', '<init>', ('V', ['Z', 'F', 'F']), [3, 4, 5, 7])
    e.const(4, 7)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Eq;', 'setBand', ('V', ['I', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;']), [2, 4, 3])
    e.const(4, 8)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 19)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.hitung(166, 7, 7, 8)
    e.r.const_desimal(8, -15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(59, 8, L21)
    e.r.const_desimal(7, -15.0)
    e.tandai(L21)
    e.r.const_desimal(8, 15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(61, 8, L22)
    e.r.const_desimal(7, 15.0)
    e.tandai(L22)
    e.buat(3, 'Landroid/media/audiofx/DynamicsProcessing$EqBand;')
    e.const(4, 1)
    e.r.const_desimal(5, 1000.0)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing$EqBand;', '<init>', ('V', ['Z', 'F', 'F']), [3, 4, 5, 7])
    e.const(4, 8)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Eq;', 'setBand', ('V', ['I', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;']), [2, 4, 3])
    e.const(4, 9)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 19)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.hitung(166, 7, 7, 8)
    e.r.const_desimal(8, -15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(59, 8, L23)
    e.r.const_desimal(7, -15.0)
    e.tandai(L23)
    e.r.const_desimal(8, 15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(61, 8, L24)
    e.r.const_desimal(7, 15.0)
    e.tandai(L24)
    e.buat(3, 'Landroid/media/audiofx/DynamicsProcessing$EqBand;')
    e.const(4, 1)
    e.r.const_desimal(5, 1600.0)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing$EqBand;', '<init>', ('V', ['Z', 'F', 'F']), [3, 4, 5, 7])
    e.const(4, 9)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Eq;', 'setBand', ('V', ['I', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;']), [2, 4, 3])
    e.const(4, 10)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 19)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.hitung(166, 7, 7, 8)
    e.r.const_desimal(8, -15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(59, 8, L25)
    e.r.const_desimal(7, -15.0)
    e.tandai(L25)
    e.r.const_desimal(8, 15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(61, 8, L26)
    e.r.const_desimal(7, 15.0)
    e.tandai(L26)
    e.buat(3, 'Landroid/media/audiofx/DynamicsProcessing$EqBand;')
    e.const(4, 1)
    e.r.const_desimal(5, 2500.0)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing$EqBand;', '<init>', ('V', ['Z', 'F', 'F']), [3, 4, 5, 7])
    e.const(4, 10)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Eq;', 'setBand', ('V', ['I', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;']), [2, 4, 3])
    e.const(4, 11)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 20)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.hitung(166, 7, 7, 8)
    e.r.const_desimal(8, -15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(59, 8, L27)
    e.r.const_desimal(7, -15.0)
    e.tandai(L27)
    e.r.const_desimal(8, 15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(61, 8, L28)
    e.r.const_desimal(7, 15.0)
    e.tandai(L28)
    e.buat(3, 'Landroid/media/audiofx/DynamicsProcessing$EqBand;')
    e.const(4, 1)
    e.r.const_desimal(5, 4000.0)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing$EqBand;', '<init>', ('V', ['Z', 'F', 'F']), [3, 4, 5, 7])
    e.const(4, 11)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Eq;', 'setBand', ('V', ['I', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;']), [2, 4, 3])
    e.const(4, 12)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 20)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.hitung(166, 7, 7, 8)
    e.r.const_desimal(8, -15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(59, 8, L29)
    e.r.const_desimal(7, -15.0)
    e.tandai(L29)
    e.r.const_desimal(8, 15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(61, 8, L30)
    e.r.const_desimal(7, 15.0)
    e.tandai(L30)
    e.buat(3, 'Landroid/media/audiofx/DynamicsProcessing$EqBand;')
    e.const(4, 1)
    e.r.const_desimal(5, 6300.0)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing$EqBand;', '<init>', ('V', ['Z', 'F', 'F']), [3, 4, 5, 7])
    e.const(4, 12)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Eq;', 'setBand', ('V', ['I', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;']), [2, 4, 3])
    e.const(4, 13)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 20)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.hitung(166, 7, 7, 8)
    e.r.const_desimal(8, -15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(59, 8, L31)
    e.r.const_desimal(7, -15.0)
    e.tandai(L31)
    e.r.const_desimal(8, 15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(61, 8, L32)
    e.r.const_desimal(7, 15.0)
    e.tandai(L32)
    e.buat(3, 'Landroid/media/audiofx/DynamicsProcessing$EqBand;')
    e.const(4, 1)
    e.r.const_desimal(5, 10000.0)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing$EqBand;', '<init>', ('V', ['Z', 'F', 'F']), [3, 4, 5, 7])
    e.const(4, 13)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Eq;', 'setBand', ('V', ['I', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;']), [2, 4, 3])
    e.const(4, 14)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 20)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.hitung(166, 7, 7, 8)
    e.r.const_desimal(8, -15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(59, 8, L33)
    e.r.const_desimal(7, -15.0)
    e.tandai(L33)
    e.r.const_desimal(8, 15.0)
    e.hitung(45, 8, 7, 8)
    e.r.lompat_jika_nol(61, 8, L34)
    e.r.const_desimal(7, 15.0)
    e.tandai(L34)
    e.buat(3, 'Landroid/media/audiofx/DynamicsProcessing$EqBand;')
    e.const(4, 1)
    e.r.const_desimal(5, 16000.0)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing$EqBand;', '<init>', ('V', ['Z', 'F', 'F']), [3, 4, 5, 7])
    e.const(4, 14)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Eq;', 'setBand', ('V', ['I', 'Landroid/media/audiofx/DynamicsProcessing$EqBand;']), [2, 4, 3])
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', 'setPreEqAllChannelsTo', ('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', ['Landroid/media/audiofx/DynamicsProcessing$Eq;']), [1, 2], hasil=1, objek=True)
    e.const(4, 15)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 17)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.r.const_desimal(5, 0.5)
    e.hitung(45, 8, 8, 5)
    e.r.lompat_jika_nol(59, 8, L35)
    e.const(4, 15)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.tandai(L35)
    e.r.const_desimal(5, 1.0)
    e.hitung(45, 8, 7, 5)
    e.r.lompat_jika_nol(60, 8, L36)
    e.r.const_desimal(7, 1.0)
    e.tandai(L36)
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'log10', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(5, 40.0)
    e.hitung(168, 7, 7, 5)
    e.r.const_desimal(5, 80.0)
    e.hitung(167, 7, 7, 5)
    e.const(4, 0)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', 'setInputGainByChannelIndex', ('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', ['I', 'F']), [1, 4, 7], hasil=1, objek=True)
    e.const(4, 16)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.const(4, 17)
    e.r.mentah(struct.pack('<BBBB', 68, 8, 0, 4))
    e.r.const_desimal(5, 0.5)
    e.hitung(45, 8, 8, 5)
    e.r.lompat_jika_nol(59, 8, L37)
    e.const(4, 15)
    e.r.mentah(struct.pack('<BBBB', 68, 7, 0, 4))
    e.tandai(L37)
    e.r.const_desimal(5, 1.0)
    e.hitung(45, 8, 7, 5)
    e.r.lompat_jika_nol(60, 8, L38)
    e.r.const_desimal(7, 1.0)
    e.tandai(L38)
    e.r.mentah(struct.pack('<BB', 137, (7 << 4) | 8))
    e.statis('Ljava/lang/Math;', 'log10', ('D', ['D']), [8], hasil=8)
    e.r.mentah(struct.pack('<BB', 140, (8 << 4) | 7))
    e.r.const_desimal(5, 40.0)
    e.hitung(168, 7, 7, 5)
    e.r.const_desimal(5, 80.0)
    e.hitung(167, 7, 7, 5)
    e.const(4, 1)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', 'setInputGainByChannelIndex', ('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', ['I', 'F']), [1, 4, 7], hasil=1, objek=True)
    e.buat(3, 'Landroid/media/audiofx/DynamicsProcessing$Limiter;')
    e.const(4, 1)
    e.const(5, 1)
    e.const(6, 0)
    e.r.const_desimal(7, 5.0)
    e.r.const_desimal(8, 100.0)
    e.r.const_desimal(9, 4.0)
    e.r.const_desimal(10, -1.0)
    e.r.const_desimal(11, 0.0)
    e.r.panggil_rentang(118, e.p.indeks_metode_dari('Landroid/media/audiofx/DynamicsProcessing$Limiter;', '<init>', ('V', ['Z', 'Z', 'I', 'F', 'F', 'F', 'F', 'F'])), 3, 9)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', 'setLimiterAllChannelsTo', ('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', ['Landroid/media/audiofx/DynamicsProcessing$Limiter;']), [1, 3], hasil=1, objek=True)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing$Config$Builder;', 'build', ('Landroid/media/audiofx/DynamicsProcessing$Config;', []), [1], hasil=2, objek=True)
    e.buat(9, 'Landroid/media/audiofx/DynamicsProcessing;')
    e.const(3, 0)
    e.const(4, 0)
    e.langsung('Landroid/media/audiofx/DynamicsProcessing;', '<init>', ('V', ['I', 'I', 'Landroid/media/audiofx/DynamicsProcessing$Config;']), [9, 3, 4, 2])
    e.const(3, 1)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing;', 'setEnabled', ('I', ['Z']), [9, 3], hasil=3)
    e.simpan(9, 'efekGlobal', 'Landroid/media/audiofx/DynamicsProcessing;')
    e.const(3, 1)
    e.simpan(3, 'globalAktif', 'I')
    e.tandai(L2)
    e.umumkan('Suara global PLA aktif lewat efek sistem Android. Sebagian aplikasi bisa membatasinya.')
    e.const(0, 1)
    e.kembali(0)
    e.tandai(L3)
    e.tangkap(0)
    e.umumkan('Suara global ditolak HP ini. Pemutar PLA tetap bekerja penuh.')
    e.const(0, 0)
    e.kembali(0)
    e.selesai()

def _rf_audio_runtimefrasa_matikansuaraglobal(e):
    kelas = e.kelas_rf if 'RuntimeFrasa' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RuntimeFrasa')
    e.mulai(kelas, 'matikanSuaraGlobal', 10, 0, 6)
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L5 = e.label()
    e.ambil_luar(0, 'Landroid/os/Build$VERSION;', 'SDK_INT', 'I')
    e.const(2, 28)
    e.lompat_jika(53, 0, 2, L5)
    e.umumkan('Suara global belum aktif.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L5)
    e.ambil(1, 'efekGlobal', 'Landroid/media/audiofx/DynamicsProcessing;')
    e.lompat_tidak_nol(1, L1)
    e.umumkan('Suara global belum aktif.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L1)
    e.coba(L2, L3)
    e.const(2, 0)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing;', 'setEnabled', ('I', ['Z']), [1, 2], hasil=2)
    e.virtual('Landroid/media/audiofx/DynamicsProcessing;', 'release', ('V', []), [1])
    e.tandai(L2)
    e.lompat(L4)
    e.tandai(L3)
    e.tangkap(0)
    e.tandai(L4)
    e.const(0, 0)
    e.simpan(0, 'efekGlobal', 'Landroid/media/audiofx/DynamicsProcessing;')
    e.simpan(0, 'globalAktif', 'I')
    e.umumkan('Suara global PLA dimatikan.')
    e.const(0, 1)
    e.kembali(0)
    e.selesai()

def _rf_audio_runtimefrasa_putarpcm(e):
    # Pintu kata putarPCM(data, laju): v10 data byte PCM
    # 16 bit mono urutan kecil, v11 laju sampel. Validasi
    # terang, lalu utas audio rf mode 2 seperti nada
    # contoh; jeda/lanjut/berhenti lagu berlaku sama.
    # Hasil 1 diterima, 0 ditolak. Tanpa equalizer: sampel
    # sintesis diputar apa adanya, kanan sama dengan kiri.
    kelas = e.kelas_rf
    e.mulai(kelas, 'putarPCM', 12, 2, 5)
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L5 = e.label()
    L6 = e.label()
    L7 = e.label()
    e.ambil(0, 'keadaanAudio', 'I')
    e.lompat_nol(0, L1)
    e.umumkan('Putaran masih berjalan. Berhenti dulu.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L1)
    e.lompat_tidak_nol(10, L2)
    e.umumkan('Data suara PCM tidak sah.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L2)
    e.r.panjang_larik(0, 10)
    e.const(1, 2)
    e.lompat_jika(53, 0, 1, L3)
    e.umumkan('Data suara PCM tidak sah.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L3)
    e.const(1, 1)
    e.hitung(149, 1, 0, 1)
    e.lompat_nol(1, L4)
    e.umumkan('Data suara PCM tidak sah.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L4)
    e.const(1, 2000000)
    e.lompat_jika(55, 0, 1, L5)
    e.umumkan('Data suara PCM tidak sah.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L5)
    e.const(1, 8000)
    e.lompat_jika(53, 11, 1, L6)
    e.umumkan('Data suara PCM tidak sah.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L6)
    e.const(1, 48000)
    e.lompat_jika(55, 11, 1, L7)
    e.umumkan('Data suara PCM tidak sah.')
    e.const(0, 0)
    e.kembali(0)
    e.tandai(L7)
    e.simpan(10, 'dataPCM', '[B')
    e.simpan(11, 'lajuPCM', 'I')
    e.const(0, 2)
    e.simpan(0, 'modeAudio', 'I')
    e.const(0, 0)
    e.simpan(0, 'mintaBerhenti', 'I')
    e.buat(1, _rf_kelas(e.penyusun, 'RfUtasAudio'))
    e.langsung(_rf_kelas(e.penyusun, 'RfUtasAudio'),
               '<init>', ('V', []), [1])
    e.buat(2, 'Ljava/lang/Thread;')
    e.teks(3, 'Suara Nusantara')
    e.langsung('Ljava/lang/Thread;', '<init>',
               ('V', ['Ljava/lang/Runnable;',
                      'Ljava/lang/String;']), [2, 1, 3])
    e.simpan(2, 'utasAudio', 'Ljava/lang/Thread;')
    e.const(0, 1)
    e.simpan(0, 'keadaanAudio', 'I')
    e.virtual('Ljava/lang/Thread;', 'start', ('V', []), [2])
    e.umumkan('Memutar suara sintesis Nusantara.')
    e.const(0, 1)
    e.kembali(0)
    e.selesai()


def _rf_audio_runtimefrasa_putardatapcm(e):
    # Utas mode 2: blok PCM mono diperluas kanan=kiri ke
    # penampung stereo 1024 bingkai, ditulis ke trek rf
    # yang sama (buatTrek/tutupTrek). Sesudah tulisan
    # terakhir menunggu selama bunyi blok itu supaya
    # tutupTrek tidak memotong ekor; jeda membekukan
    # hitungan tunggu, berhenti membatalkannya.
    kelas = e.kelas_rf
    e.mulai(kelas, 'putarDataPCM', 14, 0, 5)
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L5 = e.label()
    L6 = e.label()
    L7 = e.label()
    L8 = e.label()
    L9 = e.label()
    L10 = e.label()
    L11 = e.label()
    L12 = e.label()
    L13 = e.label()
    L14 = e.label()
    L15 = e.label()
    L16 = e.label()
    L17 = e.label()
    L18 = e.label()
    e.ambil(0, 'dataPCM', '[B')
    e.lompat_tidak_nol(0, L1)
    e.teks(9, 'Data suara PCM tidak sah.')
    e.sendiri('tandaiGagalPutaran',
              ('V', ['Ljava/lang/String;']), [9])
    e.kembali()
    e.tandai(L1)
    e.ambil(1, 'lajuPCM', 'I')
    e.sendiri('buatTrek', ('Z', ['I']), [1], hasil=1)
    e.lompat_tidak_nol(1, L2)
    e.teks(9, 'Keluaran suara tidak bisa dibuka di HP ini.')
    e.sendiri('tandaiGagalPutaran',
              ('V', ['Ljava/lang/String;']), [9])
    e.kembali()
    e.tandai(L2)
    e.r.panjang_larik(1, 0)
    e.const(4, 2048)
    e.r.buat_larik(3, 4, e.p.indeks_tipe_dari('[S'))
    e.const(2, 0)
    e.tandai(L3)
    e.lompat_jika(53, 2, 1, L9)
    e.sendiri('tungguJeda', ('I', []), [], hasil=6)
    e.lompat_tidak_nol(6, L5)
    e.kembali()
    e.tandai(L5)
    e.const(4, 0)
    e.tandai(L6)
    e.const(6, 2048)
    e.lompat_jika(53, 4, 6, L8)
    e.lompat_jika(53, 2, 1, L8)
    e.r.mentah(struct.pack('<BBBB', 72, 5, 0, 2))
    e.const(6, 255)
    e.hitung(149, 5, 5, 6)
    e.const(6, 1)
    e.hitung(144, 6, 2, 6)
    e.r.mentah(struct.pack('<BBBB', 72, 7, 0, 6))
    e.const(6, 8)
    e.hitung(152, 7, 7, 6)
    e.hitung(144, 5, 5, 7)
    e.r.mentah(struct.pack('<BBBB', 81, 5, 3, 4))
    e.const(6, 1)
    e.hitung(144, 6, 4, 6)
    e.r.mentah(struct.pack('<BBBB', 81, 5, 3, 6))
    e.const(6, 2)
    e.hitung(144, 4, 4, 6)
    e.hitung(144, 2, 2, 6)
    e.lompat(L6)
    e.tandai(L8)
    e.const(6, 0)
    e.const(9, 0)
    e.tandai(L15)
    e.lompat_jika(53, 6, 4, L3)
    e.ambil(7, 'mintaBerhenti', 'I')
    e.lompat_tidak_nol(7, L3)
    e.ambil(7, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(7, L16)
    e.hitung(145, 8, 4, 6)
    e.virtual('Landroid/media/AudioTrack;', 'write',
              ('I', ['[S', 'I', 'I']), [7, 3, 6, 8], hasil=7)
    e.r.lompat_jika_nol(60, 7, L17)
    e.r.lompat_jika_nol(58, 7, L16)
    e.const(7, 1)
    e.hitung(144, 9, 9, 7)
    e.ambil(7, 'keadaanAudio', 'I')
    e.const(8, 2)
    e.lompat_jika(50, 7, 8, L18)
    e.const(7, 50)
    e.lompat_jika(53, 9, 7, L16)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L15)
    e.tandai(L18)
    e.const(9, 0)
    e.sendiri('tidurAudio', ('V', []), [])
    e.lompat(L15)
    e.tandai(L17)
    e.hitung(144, 6, 6, 7)
    e.const(9, 0)
    e.ambil(7, 'tulisPertama', 'I')
    e.lompat_tidak_nol(7, L15)
    e.const(7, 1)
    e.simpan(7, 'tulisPertama', 'I')
    e.ambil(7, 'trekAudio', 'Landroid/media/AudioTrack;')
    e.lompat_nol(7, L15)
    e.virtual('Landroid/media/AudioTrack;', 'play', ('V', []), [7])
    e.lompat(L15)
    e.tandai(L16)
    e.teks(9, 'Keluaran suara gagal ditulis. '
              'Putaran dihentikan.')
    e.sendiri('tandaiGagalPutaran',
              ('V', ['Ljava/lang/String;']), [9])
    e.kembali()
    e.tandai(L9)
    e.ambil(6, 'mintaBerhenti', 'I')
    e.lompat_nol(6, L10)
    e.kembali()
    e.tandai(L10)
    e.const(6, 500)
    e.hitung(146, 8, 1, 6)
    e.ambil(6, 'lajuPCM', 'I')
    e.hitung(147, 8, 8, 6)
    e.const(6, 100)
    e.hitung(144, 8, 8, 6)
    e.tandai(L11)
    e.const(6, 0)
    e.lompat_jika(55, 8, 6, L13)
    e.ambil(6, 'mintaBerhenti', 'I')
    e.lompat_nol(6, L12)
    e.kembali()
    e.tandai(L12)
    e.r.mentah(struct.pack('<BBh', 22, 6, 40))
    e.statis('Ljava/lang/Thread;', 'sleep', ('V', ['J']),
             [6])
    e.ambil(6, 'keadaanAudio', 'I')
    e.const(7, 2)
    e.lompat_jika(51, 6, 7, L14)
    e.lompat(L11)
    e.tandai(L14)
    e.const(6, 40)
    e.hitung(145, 8, 8, 6)
    e.lompat(L11)
    e.tandai(L13)
    e.umumkan('Suara sintesis selesai.')
    e.kembali()
    e.selesai()


def _rf_audio_runtimefrasa_tandaitahap(e):
    kelas = e.kelas_rf
    e.mulai(kelas, 'tandaiTahap', 10, 1, 3)
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    e.coba(L1, L2)
    e.ambil(0, 'konteks', 'Landroid/content/Context;')
    e.lompat_nol(0, L3)
    e.virtual('Landroid/content/Context;', 'getFilesDir', ('Ljava/io/File;', []), [0], hasil=1, objek=True)
    e.lompat_nol(1, L3)
    e.buat(2, 'Ljava/io/File;')
    e.teks(3, 'pla-tahap-putar.txt')
    e.langsung('Ljava/io/File;', '<init>', ('V', ['Ljava/io/File;', 'Ljava/lang/String;']), [2, 1, 3])
    e.buat(4, 'Ljava/io/FileOutputStream;')
    e.langsung('Ljava/io/FileOutputStream;', '<init>', ('V', ['Ljava/io/File;']), [4, 2])
    e.virtual('Ljava/lang/String;', 'getBytes', ('[B', []), [9], hasil=3, objek=True)
    e.virtual('Ljava/io/FileOutputStream;', 'write', ('V', ['[B']), [4, 3])
    e.virtual('Ljava/io/FileOutputStream;', 'flush', ('V', []), [4])
    e.virtual('Ljava/io/FileOutputStream;', 'getFD', ('Ljava/io/FileDescriptor;', []), [4], hasil=5, objek=True)
    e.virtual('Ljava/io/FileDescriptor;', 'sync', ('V', []), [5])
    e.virtual('Ljava/io/FileOutputStream;', 'close', ('V', []), [4])
    e.tandai(L1)
    e.lompat(L3)
    e.tandai(L2)
    e.tangkap(0)
    e.tandai(L3)
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_catatcrash(e):
    kelas = e.kelas_rf
    e.mulai(kelas, 'catatCrash', 12, 1, 3)
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    e.coba(L1, L2)
    e.lompat_nol(11, L3)
    e.ambil(0, 'konteks', 'Landroid/content/Context;')
    e.lompat_nol(0, L3)
    e.virtual('Landroid/content/Context;', 'getFilesDir', ('Ljava/io/File;', []), [0], hasil=1, objek=True)
    e.lompat_nol(1, L3)
    e.buat(2, 'Ljava/io/File;')
    e.teks(3, 'pla-crash-putar.txt')
    e.langsung('Ljava/io/File;', '<init>', ('V', ['Ljava/io/File;', 'Ljava/lang/String;']), [2, 1, 3])
    e.buat(4, 'Ljava/io/FileOutputStream;')
    e.langsung('Ljava/io/FileOutputStream;', '<init>', ('V', ['Ljava/io/File;']), [4, 2])
    e.buat(5, 'Ljava/io/StringWriter;')
    e.langsung('Ljava/io/StringWriter;', '<init>', ('V', []), [5])
    e.buat(6, 'Ljava/io/PrintWriter;')
    e.langsung('Ljava/io/PrintWriter;', '<init>', ('V', ['Ljava/io/Writer;']), [6, 5])
    e.virtual('Ljava/lang/Throwable;', 'printStackTrace', ('V', ['Ljava/io/PrintWriter;']), [11, 6])
    e.virtual('Ljava/io/PrintWriter;', 'flush', ('V', []), [6])
    e.virtual('Ljava/io/StringWriter;', 'toString', ('Ljava/lang/String;', []), [5], hasil=7, objek=True)
    e.virtual('Ljava/lang/String;', 'getBytes', ('[B', []), [7], hasil=7, objek=True)
    e.virtual('Ljava/io/FileOutputStream;', 'write', ('V', ['[B']), [4, 7])
    e.virtual('Ljava/io/FileOutputStream;', 'flush', ('V', []), [4])
    e.virtual('Ljava/io/FileOutputStream;', 'getFD', ('Ljava/io/FileDescriptor;', []), [4], hasil=8, objek=True)
    e.virtual('Ljava/io/FileDescriptor;', 'sync', ('V', []), [8])
    e.virtual('Ljava/io/FileOutputStream;', 'close', ('V', []), [4])
    e.tandai(L1)
    e.lompat(L3)
    e.tandai(L2)
    e.tangkap(0)
    e.tandai(L3)
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_pasangpenangkapcrash(e):
    kelas = e.kelas_rf
    e.mulai(kelas, 'pasangPenangkapCrash', 6, 0, 2)
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    e.coba(L1, L2)
    e.buat(0, _rf_kelas(e.penyusun, 'RfUtasAudio'))
    e.langsung(_rf_kelas(e.penyusun, 'RfUtasAudio'), '<init>', ('V', []), [0])
    e.statis('Ljava/lang/Thread;', 'setDefaultUncaughtExceptionHandler', ('V', ['Ljava/lang/Thread$UncaughtExceptionHandler;']), [0])
    e.tandai(L1)
    e.lompat(L3)
    e.tandai(L2)
    e.tangkap(0)
    e.tandai(L3)
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_umumkancatatancrash(e):
    kelas = e.kelas_rf
    e.mulai(kelas, 'umumkanCatatanCrash', 12, 0, 4)
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L5 = e.label()
    L6 = e.label()
    e.coba(L1, L2)
    e.ambil(0, 'crashDiumumkan', 'I')
    e.lompat_nol(0, L5)
    e.kembali()
    e.tandai(L5)
    e.const(0, 1)
    e.simpan(0, 'crashDiumumkan', 'I')
    e.ambil(0, 'konteks', 'Landroid/content/Context;')
    e.lompat_nol(0, L3)
    e.virtual('Landroid/content/Context;', 'getFilesDir', ('Ljava/io/File;', []), [0], hasil=1, objek=True)
    e.lompat_nol(1, L3)
    e.buat(2, 'Ljava/io/File;')
    e.teks(3, 'pla-tahap-putar.txt')
    e.langsung('Ljava/io/File;', '<init>', ('V', ['Ljava/io/File;', 'Ljava/lang/String;']), [2, 1, 3])
    e.virtual('Ljava/io/File;', 'exists', ('Z', []), [2], hasil=4, objek=False)
    e.lompat_nol(4, L6)
    e.buat(5, 'Ljava/io/FileInputStream;')
    e.langsung('Ljava/io/FileInputStream;', '<init>', ('V', ['Ljava/io/File;']), [5, 2])
    e.const(6, 256)
    e.r.buat_larik(7, 6, e.p.indeks_tipe_dari('[B'))
    e.const(8, 0)
    e.virtual('Ljava/io/FileInputStream;', 'read', ('I', ['[B', 'I', 'I']), [5, 7, 8, 6], hasil=8, objek=False)
    e.virtual('Ljava/io/FileInputStream;', 'close', ('V', []), [5])
    e.r.lompat_jika_nol(61, 8, L6)
    e.buat(10, 'Ljava/lang/String;')
    e.const(11, 0)
    e.langsung('Ljava/lang/String;', '<init>', ('V', ['[B', 'I', 'I']), [10, 7, 11, 8])
    e.teks(11, 'selesai')
    e.virtual('Ljava/lang/String;', 'equals', ('Z', ['Ljava/lang/Object;']), [10, 11], hasil=11, objek=False)
    e.lompat_tidak_nol(11, L6)
    e.teks(11, 'Putaran sebelumnya berhenti saat ')
    e.virtual('Ljava/lang/String;', 'concat', ('Ljava/lang/String;', ['Ljava/lang/String;']), [11, 10], hasil=10, objek=True)
    e.teks(11, '. Catatan tahap tersimpan di berkas pla-tahap-putar.txt.')
    e.virtual('Ljava/lang/String;', 'concat', ('Ljava/lang/String;', ['Ljava/lang/String;']), [10, 11], hasil=10, objek=True)
    e.umumkan_reg(10)
    e.virtual('Ljava/io/File;', 'delete', ('Z', []), [2], hasil=4, objek=False)
    e.buat(2, 'Ljava/io/File;')
    e.teks(3, 'pla-crash-putar.txt')
    e.langsung('Ljava/io/File;', '<init>', ('V', ['Ljava/io/File;', 'Ljava/lang/String;']), [2, 1, 3])
    e.virtual('Ljava/io/File;', 'delete', ('Z', []), [2], hasil=4, objek=False)
    e.lompat(L1)
    e.tandai(L6)
    e.buat(2, 'Ljava/io/File;')
    e.teks(3, 'pla-crash-putar.txt')
    e.langsung('Ljava/io/File;', '<init>', ('V', ['Ljava/io/File;', 'Ljava/lang/String;']), [2, 1, 3])
    e.virtual('Ljava/io/File;', 'exists', ('Z', []), [2], hasil=4, objek=False)
    e.lompat_nol(4, L1)
    e.umumkan('Putaran sebelumnya berhenti karena galat. Catatan galat tersimpan di berkas pla-crash-putar.txt.')
    e.virtual('Ljava/io/File;', 'delete', ('Z', []), [2], hasil=4, objek=False)
    e.lompat(L1)
    e.tandai(L1)
    e.lompat(L3)
    e.tandai(L2)
    e.tangkap(0)
    e.tandai(L3)
    e.kembali()
    e.selesai()

def _rf_audio_runtimefrasa_buatdecoder(e):
    kelas = e.kelas_rf
    e.mulai(kelas, 'buatDecoder', 14, 1, 2)
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    L4 = e.label()
    L5 = e.label()
    L6 = e.label()
    L7 = e.label()
    L8 = e.label()
    L9 = e.label()
    L11 = e.label()
    L12 = e.label()
    e.const(0, 0)
    e.coba(L1, L2)
    e.buat(10, 'Landroid/media/MediaCodecList;')
    e.const(11, 1)
    e.langsung('Landroid/media/MediaCodecList;', '<init>', ('V', ['I']), [10, 11])
    e.virtual('Landroid/media/MediaCodecList;', 'getCodecInfos', ('[Landroid/media/MediaCodecInfo;', []), [10], hasil=1, objek=True)
    e.lompat_nol(1, L1)
    e.r.panjang_larik(2, 1)
    e.const(3, 0)
    e.tandai(L3)
    e.lompat_jika(53, 3, 2, L1)
    e.r.mentah(struct.pack('<BBBB', 70, 4, 1, 3))
    e.lompat_nol(4, L4)
    e.virtual('Landroid/media/MediaCodecInfo;', 'isEncoder', ('Z', []), [4], hasil=10, objek=False)
    e.lompat_tidak_nol(10, L4)
    e.virtual('Landroid/media/MediaCodecInfo;', 'getName', ('Ljava/lang/String;', []), [4], hasil=5, objek=True)
    e.lompat_nol(5, L4)
    e.teks(11, 'c2.android.')
    e.virtual('Ljava/lang/String;', 'startsWith', ('Z', ['Ljava/lang/String;']), [5, 11], hasil=10, objek=False)
    e.lompat_tidak_nol(10, L12)
    e.teks(11, 'OMX.google.')
    e.virtual('Ljava/lang/String;', 'startsWith', ('Z', ['Ljava/lang/String;']), [5, 11], hasil=10, objek=False)
    e.lompat_nol(10, L4)
    e.tandai(L12)
    e.virtual('Landroid/media/MediaCodecInfo;', 'getSupportedTypes', ('[Ljava/lang/String;', []), [4], hasil=6, objek=True)
    e.lompat_nol(6, L4)
    e.r.panjang_larik(8, 6)
    e.const(7, 0)
    e.tandai(L5)
    e.lompat_jika(53, 7, 8, L4)
    e.r.mentah(struct.pack('<BBBB', 70, 9, 6, 7))
    e.lompat_nol(9, L6)
    e.virtual('Ljava/lang/String;', 'equalsIgnoreCase', ('Z', ['Ljava/lang/String;']), [9, 13], hasil=10, objek=False)
    e.lompat_nol(10, L6)
    e.statis('Landroid/media/MediaCodec;', 'createByCodecName', ('Landroid/media/MediaCodec;', ['Ljava/lang/String;']), [5], hasil=0, objek=True)
    e.lompat_nol(0, L6)
    e.kembali(0, objek=True)
    e.tandai(L6)
    e.const(10, 1)
    e.hitung(144, 7, 7, 10)
    e.lompat(L5)
    e.tandai(L4)
    e.const(10, 1)
    e.hitung(144, 3, 3, 10)
    e.lompat(L3)
    e.tandai(L1)
    e.lompat(L7)
    e.tandai(L2)
    e.tangkap(10)
    e.tandai(L7)
    e.coba(L8, L9)
    e.statis('Landroid/media/MediaCodec;', 'createDecoderByType', ('Landroid/media/MediaCodec;', ['Ljava/lang/String;']), [13], hasil=0, objek=True)
    e.tandai(L8)
    e.lompat(L11)
    e.tandai(L9)
    e.tangkap(10)
    e.const(0, 0)
    e.tandai(L11)
    e.kembali(0, objek=True)
    e.selesai()

def _rf_audio_rfutasaudio_uncaughtexception(e):
    # Penangkap global tidak lagi dipasang dari jalur
    # mana pun. Bila tetap terpanggil, ia hanya
    # mengumumkan nama galat persis dan memulihkan
    # keadaan; tanpa catatCrash dan tanpa killProcess.
    kelas = _rf_kelas(e.penyusun, 'RfUtasAudio')
    e.mulai(kelas, 'uncaughtException', 10, 3, 2)
    L1 = e.label()
    L2 = e.label()
    L3 = e.label()
    e.coba(L1, L2)
    e.pindah(0, 9, objek=True)
    e.const(1, 0)
    e.simpan(1, 'keadaanAudio', 'I')
    e.simpan(1, 'mintaBerhenti', 'I')
    e.virtual('Ljava/lang/Object;', 'getClass', ('Ljava/lang/Class;', []), [0], hasil=1, objek=True)
    e.virtual('Ljava/lang/Class;', 'getName', ('Ljava/lang/String;', []), [1], hasil=1, objek=True)
    e.teks(2, 'Putaran gagal. Galat ')
    e.virtual('Ljava/lang/String;', 'concat', ('Ljava/lang/String;', ['Ljava/lang/String;']), [2, 1], hasil=2, objek=True)
    e.umumkan_reg(2)
    e.tandai(L1)
    e.lompat(L3)
    e.tandai(L2)
    e.tangkap(0)
    e.tandai(L3)
    e.kembali()
    e.selesai()

def _rf_audio_rfutasaudio_init(e):
    kelas = e.kelas_rf if 'RfUtasAudio' == 'RuntimeFrasa' else _rf_kelas(e.penyusun, 'RfUtasAudio')
    e.mulai(kelas, '<init>', 1, 1, 1)
    e.langsung('Ljava/lang/Object;', '<init>', ('V', []), [0])
    e.kembali()
    e.selesai()

def _rf_audio_rfutasaudio_run(e):
    kelas = _rf_kelas(e.penyusun, 'RfUtasAudio')
    e.mulai(kelas, 'run', 10, 1, 1)
    L1 = e.label()
    L2 = e.label()
    e.coba(L1, L2)
    e.sendiri('jalankanAudio', ('V', []), [])
    e.tandai(L1)
    e.kembali()
    e.tandai(L2)
    e.tangkap(0)
    e.const(1, 0)
    e.simpan(1, 'keadaanAudio', 'I')
    e.simpan(1, 'mintaBerhenti', 'I')
    e.virtual('Ljava/lang/Object;', 'getClass', ('Ljava/lang/Class;', []), [0], hasil=1, objek=True)
    e.virtual('Ljava/lang/Class;', 'getName', ('Ljava/lang/String;', []), [1], hasil=1, objek=True)
    e.teks(9, 'Putaran gagal. Galat ')
    e.virtual('Ljava/lang/String;', 'concat', ('Ljava/lang/String;', ['Ljava/lang/String;']), [9, 1], hasil=9, objek=True)
    e.umumkan_reg(9)
    e.kembali()
    e.selesai()

def _isi_penanggap_dialog(penyusun):
    """PenanggapDialog: simpan pemilik, onClick meneruskan
    ke pemilik.tanganiDialog. Satu onClick per kelas."""
    buat_dialog, klik_dialog = \
        penyusun.metode_penanggap_dialog
    p = penyusun.penulis
    r = Perakit()
    r.panggil(0x70, p.indeks_metode_dari(
        OBJEK_INDUK, "<init>", (KOSONG, [])), [1])
    r.simpan_medan(
        2, 1,
        p.indeks_medan_dari(penyusun.kelas_penanggap_dialog,
                            "pemilik", penyusun.nama_kelas),
        "teks")
    r.kembali()
    buat_dialog.kode = dex.Kode(3, 2, 2, r.selesai())
    r = Perakit()
    r.ambil_medan(
        0, 2,
        p.indeks_medan_dari(penyusun.kelas_penanggap_dialog,
                            "pemilik", penyusun.nama_kelas),
        "teks")
    r.panggil(0x6E, p.indeks_metode_dari(
        penyusun.nama_kelas, "tanganiDialog",
        (KOSONG, [DIALOG_ANTARMUKA, BILANGAN])), [0, 3, 4])
    r.kembali()
    klik_dialog.kode = dex.Kode(5, 3, 3, r.selesai())


def _gambar_geser(penyusun, bingkai, unsur):
    """SeekBar: label keterangan tepat sekali, nilai keadaan
    terbaca, nilai awal dari global terikat."""
    r = bingkai.perakit
    diri = bingkai.register_diri
    # Label geser terlihat mata di atas SeekBar, tetapi
    # importantForAccessibility NO (2) supaya TalkBack
    # hanya membaca contentDescription SeekBar sekali.
    r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(TULISAN))
    r.panggil(0x70, bingkai.indeks_metode(
        TULISAN, "<init>", (KOSONG, [KONTEKS])), [1, diri])
    r.const_teks(2, penyusun.penulis.indeks_string_dari(
        unsur["teks"]))
    r.panggil(0x6E, bingkai.indeks_metode(
        TULISAN, "setText", (KOSONG, [RANGKAIAN])), [1, 2])
    r.const_bilangan(2, 2)
    r.panggil(0x6E, bingkai.indeks_metode(
        TAMPILAN, "setImportantForAccessibility",
        (KOSONG, [BILANGAN])), [1, 2])
    r.panggil(0x6E, bingkai.indeks_metode(
        GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])), [0, 1])
    r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(GESER))
    r.panggil(0x70, bingkai.indeks_metode(
        GESER, "<init>", (KOSONG, [KONTEKS])), [1, diri])
    r.simpan_medan(
        1, diri,
        penyusun.penulis.indeks_medan_dari(
            penyusun.nama_kelas, unsur["medan"], GESER), "teks")
    r.const_teks(2, penyusun.penulis.indeks_string_dari(
        unsur["teks"]))
    r.panggil(0x6E, bingkai.indeks_metode(
        TAMPILAN, "setContentDescription",
        (KOSONG, [RANGKAIAN])), [1, 2])
    r.const_bilangan(2, unsur["maksimal"] - unsur["minimal"])
    r.panggil(0x6E, bingkai.indeks_metode(
        GESER, "setMax", (KOSONG, [BILANGAN])), [1, 2])
    r.const_bilangan(2, unsur["nomor_geser"])
    r.panggil(0x6E, bingkai.indeks_metode(
        TAMPILAN, "setId", (KOSONG, [BILANGAN])), [1, 2])
    r.panggil(0x6E, bingkai.indeks_metode(
        GESER, "setOnSeekBarChangeListener",
        (KOSONG, [PENDENGAR_GESER])), [1, diri])
    _segarkan_geser(penyusun, bingkai, unsur, 1)
    r.panggil(0x6E, bingkai.indeks_metode(
        GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])), [0, 1])
    _pasang_animasi(penyusun, bingkai, unsur, 1)


def _nilai_geser_ke_register(penyusun, bingkai, unsur, tujuan):
    """Nilai global geser terpotong minimal..maksimal ke tujuan.
    Register gores sementara(0)."""
    r = bingkai.perakit
    diri = bingkai.register_diri
    jenis = penyusun.nilai[unsur["nama"]]["jenis"]
    r.ambil_medan(tujuan, diri,
                  bingkai.indeks_medan(unsur["nama"], jenis),
                  jenis)
    if jenis == "desimal":
        r.mentah(struct.pack(
            "<BB", 0x87, (tujuan << 4) | tujuan))
    gores = bingkai.sementara(0)
    r.const_bilangan(gores, unsur["minimal"])
    label = r.label_baru()
    r.lompat_jika(0x35, tujuan, gores, label)
    r.const_bilangan(tujuan, unsur["minimal"])
    r.tandai(label)
    r.const_bilangan(gores, unsur["maksimal"])
    label = r.label_baru()
    r.lompat_jika(0x37, tujuan, gores, label)
    r.const_bilangan(tujuan, unsur["maksimal"])
    r.tandai(label)


def _segarkan_geser(penyusun, bingkai, unsur, register_unsur):
    """Samakan progress dan stateDescription dengan global.
    Register gores sementara(0) dan sementara(1)."""
    r = bingkai.perakit
    nilai = bingkai.sementara(1)
    _nilai_geser_ke_register(penyusun, bingkai, unsur, nilai)
    gores = bingkai.sementara(0)
    r.const_bilangan(gores, unsur["minimal"])
    r.hitung(0x91, gores, nilai, gores)
    r.panggil(0x6E, bingkai.indeks_metode(
        GESER, "setProgress", (KOSONG, [BILANGAN])),
        [register_unsur, gores])
    r.panggil(0x71, bingkai.indeks_metode(
        BILANGAN_JAVA, "toString", (TEKS_JAVA, [BILANGAN])),
        [nilai])
    r.hasil_panggilan(gores, objek=True)
    r.panggil(0x6E, bingkai.indeks_metode(
        TAMPILAN, "setStateDescription",
        (KOSONG, [RANGKAIAN])), [register_unsur, gores])


def _isi_geser(penyusun):
    # onProgressChanged(seekBar, progress, fromUser):
    # lokal 0 id, 1 nilai; diri sementara+2, masukan sesudahnya
    bingkai = Bingkai(penyusun, 2, 3)
    r = bingkai.perakit
    diri = bingkai.register_diri
    seek = bingkai.register_masukan[0]
    progress = bingkai.register_masukan[1]
    dari_pengguna = bingkai.register_masukan[2]
    label_akhir = r.label_baru()
    r.lompat_jika_nol(0x38, dari_pengguna, label_akhir)
    r.panggil(0x6E, bingkai.indeks_metode(
        TAMPILAN, "getId", (BILANGAN, [])), [seek])
    r.hasil_panggilan(0)
    for unsur in penyusun.program.unsur:
        if unsur["jenis"] != "geser":
            continue
        berikutnya = r.label_baru()
        r.const_bilangan(bingkai.sementara(0),
                         unsur["nomor_geser"])
        r.lompat_jika(0x33, 0, bingkai.sementara(0), berikutnya)
        r.const_bilangan(1, unsur["minimal"])
        r.hitung(0x90, 1, progress, 1)
        jenis = penyusun.nilai[unsur["nama"]]["jenis"]
        if jenis == "desimal":
            r.pindah(bingkai.sementara(0), 1)
            r.mentah(struct.pack(
                "<BB", 0x82,
                (bingkai.sementara(0) << 4)
                | bingkai.sementara(0)))
            r.simpan_medan(
                bingkai.sementara(0), diri,
                bingkai.indeks_medan(unsur["nama"], jenis), jenis)
        else:
            r.simpan_medan(
                1, diri,
                bingkai.indeks_medan(unsur["nama"], jenis), jenis)
        r.panggil(0x71, bingkai.indeks_metode(
            BILANGAN_JAVA, "toString", (TEKS_JAVA, [BILANGAN])),
            [1])
        r.hasil_panggilan(bingkai.sementara(0), objek=True)
        r.panggil(0x6E, bingkai.indeks_metode(
            TAMPILAN, "setStateDescription",
            (KOSONG, [RANGKAIAN])), [seek, bingkai.sementara(0)])
        if unsur.get("berubah"):
            _panggil_penangan_fg(
                penyusun, bingkai, unsur["berubah"], 1,
                unsur["teks"])
        if "segarkanTampilan" in penyusun.metode:
            _segarkan_fg(penyusun, bingkai)
        r.lompat(label_akhir)
        r.tandai(berikutnya)
    r.tandai(label_akhir)
    r.kembali()
    penyusun.metode["onProgressChanged"].kode = dex.Kode(
        bingkai.jumlah_register, 4, 3, r.selesai())
    for nama in ("onStartTrackingTouch", "onStopTrackingTouch"):
        r = Perakit()
        r.kembali()
        penyusun.metode[nama].kode = dex.Kode(2, 2, 1, r.selesai())


def _naikkan_ketukan_fg(penyusun, bingkai, tujuan):
    """ketukan += 1, hasil masuk register tujuan."""
    r = bingkai.perakit
    r.ambil_medan(
        tujuan, bingkai.register_diri,
        penyusun.penulis.indeks_medan_dari(
            penyusun.nama_kelas, "ketukan", BILANGAN), "angka")
    r.const_bilangan(bingkai.sementara(5), 1)
    r.hitung(0x90, tujuan, tujuan, bingkai.sementara(5))
    r.simpan_medan(
        tujuan, bingkai.register_diri,
        penyusun.penulis.indeks_medan_dari(
            penyusun.nama_kelas, "ketukan", BILANGAN), "angka")


def _panggil_penangan_fg(penyusun, bingkai, nama, kini_register,
                         teks_label=None):
    """Panggil penangan F/G dengan kini angka atau label."""
    if not nama:
        return
    r = bingkai.perakit
    masukan, hasil = penyusun.fungsi[nama]
    register = [bingkai.register_diri]
    if masukan:
        if masukan[0] == "angka":
            register.append(kini_register)
        else:
            _teks_fg(penyusun, bingkai, bingkai.sementara(4),
                     teks_label or "")
            register.append(bingkai.sementara(4))
    proto = (JENIS_KE_DESKRIPTOR[hasil],
             [JENIS_KE_DESKRIPTOR[j] for j in masukan])
    r.panggil(0x6E, bingkai.indeks_metode(
        penyusun.nama_kelas, nama, proto), register)
    if hasil != "kosong":
        r.hasil_panggilan(bingkai.sementara(4),
                          objek=_objek(hasil))


def _segarkan_fg(penyusun, bingkai):
    bingkai.perakit.panggil(
        0x6E, bingkai.indeks_metode(
            penyusun.nama_kelas, "segarkanTampilan",
            (KOSONG, [])), [bingkai.register_diri])


def _isi_akses_baris(penyusun):
    """Kelas AksesBaris G1 + aksiAkses kelas utama.

    Delegate per butir: peran Button, dapat diklik, label
    klik sebagai label ACTION_CLICK (16), sampai tiga aksi
    khusus berlabel id 20001 ke atas. performAccessibility
    Action meneruskan id slot ke AksesPemilik.aksiAkses;
    aksiAkses memanggil fungsi Nusantara aksi itu dengan
    kini nomor butir, menyegarkan tampilan, kembali benar.
    Id asing kembali salah (super di delegate).
    """
    p = penyusun.penulis
    buat_akses, maya_akses = penyusun.metode_akses
    kelas = penyusun.kelas_akses
    slot = (("aksiId", "aksiLabel"), ("aksiId2", "aksiLabel2"),
            ("aksiId3", "aksiLabel3"))

    def indeks(kelas_m, nama, proto):
        return p.indeks_metode_dari(kelas_m, nama, proto)

    # Pembuat(pemilik, labelKlik): masukan 0 dan 1, diri 2.
    # Slot aksi khusus diisi emit lewat medan publik
    # aksiId/aksiLabel sampai aksiId3/aksiLabel3.
    r = Perakit()
    r.panggil(0x70, indeks(DELEGATE_AKSES, "<init>",
                           (KOSONG, [])), [2])
    r.simpan_medan(0, 2, p.indeks_medan_dari(
        kelas, "pemilik", penyusun.kelas_pemilik), "teks")
    r.simpan_medan(1, 2, p.indeks_medan_dari(
        kelas, "labelKlik", TEKS_JAVA), "teks")
    r.kembali()
    buat_akses.kode = dex.Kode(3, 3, 1, r.selesai())

    # onInitializeAccessibilityNodeInfo(tampilan, info):
    # lokal 0 objek aksi, 1 id, 2 label; diri 9 (sesudah
    # enam sementara bingkai), masukan 10 dan 11.
    bingkai = Bingkai(penyusun, 3, 2)
    r = bingkai.perakit
    diri = bingkai.register_diri
    info = bingkai.register_masukan[1]
    r.panggil(0x6F, indeks(
        DELEGATE_AKSES, "onInitializeAccessibilityNodeInfo",
        (KOSONG, [TAMPILAN, INFO_AKSES])),
        [diri, bingkai.register_masukan[0], info])
    r.const_teks(2, p.indeks_string_dari("android.widget.Button"))
    r.panggil(0x6E, indeks(INFO_AKSES, "setClassName",
                           (KOSONG, [RANGKAIAN])), [info, 2])
    r.const_bilangan(1, 1)
    r.panggil(0x6E, indeks(INFO_AKSES, "setClickable",
                           (KOSONG, [BENAR_SALAH])), [info, 1])

    def tambah_aksi(id_reg, label_reg):
        r.buat_objek(0, p.indeks_tipe_dari(AKSI_AKSES))
        r.panggil(0x70, indeks(AKSI_AKSES, "<init>",
                               (KOSONG, [BILANGAN, RANGKAIAN])),
                  [0, id_reg, label_reg])
        r.panggil(0x6E, indeks(INFO_AKSES, "addAction",
                               (KOSONG, [AKSI_AKSES])),
                  [info, 0])

    r.const_bilangan(1, 16)  # ACTION_CLICK
    r.ambil_medan(2, diri, p.indeks_medan_dari(
        kelas, "labelKlik", TEKS_JAVA), "teks")
    tambah_aksi(1, 2)
    for nama_id, nama_label in slot:
        lewati = r.label_baru()
        r.ambil_medan(1, diri, p.indeks_medan_dari(
            kelas, nama_id, BILANGAN), "angka")
        r.lompat_jika_nol(0x38, 1, lewati)
        r.ambil_medan(2, diri, p.indeks_medan_dari(
            kelas, nama_label, TEKS_JAVA), "teks")
        tambah_aksi(1, 2)
        r.tandai(lewati)
    r.kembali()
    maya_akses[0].kode = dex.Kode(
        bingkai.jumlah_register, 3, 3, r.selesai())

    # performAccessibilityAction(tampilan, aksi, bundel):
    # lokal 0 id slot/pemilik, 1 hasil; diri 8, masukan
    # 9 tampilan, 10 aksi, 11 bundel.
    bingkai = Bingkai(penyusun, 2, 3)
    r = bingkai.perakit
    diri = bingkai.register_diri
    aksi_reg = bingkai.register_masukan[1]
    for nama_id, _nama_label in slot:
        berikutnya = r.label_baru()
        r.ambil_medan(0, diri, p.indeks_medan_dari(
            kelas, nama_id, BILANGAN), "angka")
        r.lompat_jika(0x33, aksi_reg, 0, berikutnya)
        r.ambil_medan(0, diri, p.indeks_medan_dari(
            kelas, "pemilik", penyusun.kelas_pemilik), "teks")
        r.panggil(0x72, indeks(penyusun.kelas_pemilik,
                               "aksiAkses",
                               (BENAR_SALAH, [BILANGAN])),
                  [0, aksi_reg])
        r.hasil_panggilan(1)
        r.kembali(1)
        r.tandai(berikutnya)
    r.panggil(0x6F, indeks(
        DELEGATE_AKSES, "performAccessibilityAction",
        (BENAR_SALAH, [TAMPILAN, BILANGAN, BUNDEL])),
        [diri] + bingkai.register_masukan)
    r.hasil_panggilan(1)
    r.kembali(1)
    maya_akses[1].kode = dex.Kode(
        bingkai.jumlah_register, 4, 4, r.selesai())

    # aksiAkses(id) kelas utama: cocokkan id aksi khusus,
    # panggil penangannya kini nomor butir, segarkan.
    bingkai = Bingkai(penyusun, 3, 1)
    r = bingkai.perakit
    diri = bingkai.register_diri
    id_reg = bingkai.register_masukan[0]
    for unsur in penyusun.program.unsur:
        if unsur["jenis"] != "daftarbutir":
            continue
        for urutan, (butir, nomor_aksi) in enumerate(
                zip(unsur["butir"], unsur["nomor_aksi"])):
            for (label_aksi, nama_aksi), nomor_a in zip(
                    butir["aksi"], nomor_aksi):
                berikutnya = r.label_baru()
                r.const_bilangan(1, nomor_a)
                r.lompat_jika(0x33, id_reg, 1, berikutnya)
                r.const_bilangan(1, urutan + 1)
                _panggil_penangan_fg(
                    penyusun, bingkai, nama_aksi, 1, label_aksi)
                _segarkan_fg(penyusun, bingkai)
                r.const_bilangan(1, 1)
                r.kembali(1)
                r.tandai(berikutnya)
    r.const_bilangan(1, 0)
    r.kembali(1)
    penyusun.metode["aksiAkses"].kode = dex.Kode(
        bingkai.jumlah_register, 2, 2, r.selesai())


def _pasang_ikon_fg(penyusun, bingkai, nama_ikon):
    """Pasang ikon compound kiri pada tampilan register 1.

    Ikon dekoratif tanpa label sendiri; label unsur tetap
    tepat sekali. Padding 12 sama G1.
    """
    r = bingkai.perakit
    drawable = bingkai.sementara(0)
    r.const_bilangan(bingkai.sementara(1),
                     GAMBAR_SAH.index(nama_ikon))
    r.panggil(0x6E, bingkai.indeks_metode(
        penyusun.nama_kelas, "ikonDrawableFg",
        (DRAWABLE, [BILANGAN])),
        [bingkai.register_diri, bingkai.sementara(1)])
    r.hasil_panggilan(drawable, objek=True)
    for geser in (1, 2, 3):
        r.const_bilangan(bingkai.sementara(geser), 0)
    r.panggil(0x6E, bingkai.indeks_metode(
        TULISAN, "setCompoundDrawablesWithIntrinsicBounds",
        (KOSONG, [DRAWABLE, DRAWABLE, DRAWABLE, DRAWABLE])),
        [1, drawable, bingkai.sementara(1),
         bingkai.sementara(2), bingkai.sementara(3)])
    r.const_bilangan(drawable, 12)
    r.panggil(0x6E, bingkai.indeks_metode(
        TULISAN, "setCompoundDrawablePadding",
        (KOSONG, [BILANGAN])), [1, drawable])


def _isi_ikon_drawable(penyusun):
    """ikonDrawableFg(nomor): Bitmap 72x72 bentuk ikon garis.

    Bentuk IKON_BENTUK kotak 144 diskala separuh, cat garis
    hijau tua PLA sama IkonNusantara, dibungkus
    BitmapDrawable sumber daya layar ini.
    """
    p = penyusun.penulis
    # Lokal: 0 bitmap, 1 kanvas, 2-5 angka desimal, 6 cat,
    # 7 pembanding nomor, 8 sementara objek.
    bingkai = Bingkai(penyusun, 9, 1, jumlah_sementara=1)
    r = bingkai.perakit
    diri = bingkai.register_diri
    nomor_reg = bingkai.register_masukan[0]

    def indeks(kelas_m, nama, proto):
        return p.indeks_metode_dari(kelas_m, nama, proto)

    r.const_bilangan(2, 72)
    r.const_bilangan(3, 72)
    r.ambil_medan_statis_objek(8, p.indeks_medan_dari(
        KONFIG_BITMAP, "ARGB_8888", KONFIG_BITMAP))
    r.panggil(0x71, indeks(BITMAP, "createBitmap",
                           (BITMAP, [BILANGAN, BILANGAN,
                                     KONFIG_BITMAP])),
              [2, 3, 8])
    r.hasil_panggilan(0, objek=True)
    r.buat_objek(1, p.indeks_tipe_dari(KANVAS))
    r.panggil(0x70, indeks(KANVAS, "<init>", (KOSONG, [BITMAP])),
              [1, 0])
    r.buat_objek(6, p.indeks_tipe_dari(CAT))
    r.const_bilangan(7, 1)  # Paint.ANTI_ALIAS_FLAG
    r.panggil(0x70, indeks(CAT, "<init>", (KOSONG, [BILANGAN])),
              [6, 7])
    r.ambil_medan_statis_objek(8, p.indeks_medan_dari(
        GAYA_CAT, "STROKE", GAYA_CAT))
    r.panggil(0x6E, indeks(CAT, "setStyle", (KOSONG, [GAYA_CAT])),
              [6, 8])
    r.const_desimal(2, 3.0)
    r.panggil(0x6E, indeks(CAT, "setStrokeWidth",
                           (KOSONG, [DESIMAL])), [6, 2])
    r.const_bilangan(7, -15658771)  # hijau tua PLA
    r.panggil(0x6E, indeks(CAT, "setColor", (KOSONG, [BILANGAN])),
              [6, 7])
    selesai = r.label_baru()
    for nomor, nama in enumerate(GAMBAR_SAH):
        berikut = r.label_baru()
        r.const_bilangan(7, nomor)
        r.lompat_jika(0x33, nomor_reg, 7, berikut)
        for bentuk in IKON_BENTUK[nama]:
            jenis_bentuk, angka = bentuk[0], bentuk[1:]
            for i, nilai in enumerate(angka):
                r.const_desimal(2 + i, nilai / 2.0)
            if jenis_bentuk == "lingkaran":
                r.pindah(5, 6, objek=True)
                r.panggil_rentang(0x74, indeks(
                    KANVAS, "drawCircle",
                    (KOSONG, [DESIMAL, DESIMAL, DESIMAL, CAT])),
                    1, 5)
            elif jenis_bentuk == "garis":
                r.panggil_rentang(0x74, indeks(
                    KANVAS, "drawLine",
                    (KOSONG, [DESIMAL] * 4 + [CAT])), 1, 6)
            else:
                r.panggil_rentang(0x74, indeks(
                    KANVAS, "drawRect",
                    (KOSONG, [DESIMAL] * 4 + [CAT])), 1, 6)
        r.lompat(selesai)
        r.tandai(berikut)
    r.tandai(selesai)
    r.panggil(0x6E, indeks(KONTEKS, "getResources",
                           (SUMBER_DAYA, [])), [diri])
    r.hasil_panggilan(8, objek=True)
    r.buat_objek(1, p.indeks_tipe_dari(BITMAP_DRAWABLE))
    r.panggil(0x70, indeks(BITMAP_DRAWABLE, "<init>",
                           (KOSONG, [SUMBER_DAYA, BITMAP])),
              [1, 8, 0])
    r.kembali(1, objek=True)
    penyusun.metode["ikonDrawableFg"].kode = dex.Kode(
        bingkai.jumlah_register, 2, 6, r.selesai())


def _isi_metode_fg(penyusun):
    """onClick dialog, onInit/bicaraFg suara, pendengar teks."""
    if penyusun.ada_dialog:
        # onClick(DialogInterface, which): -1 ya, -2 tidak,
        # dialogKini menunjuk unsur tombol pemilik dialog.
        bingkai = Bingkai(penyusun, 3, 2)
        r = bingkai.perakit
        diri = bingkai.register_diri
        pilihan = bingkai.register_masukan[1]
        r.ambil_medan(
            0, diri,
            penyusun.penulis.indeks_medan_dari(
                penyusun.nama_kelas, "dialogKini", BILANGAN),
            "angka")
        for unsur in penyusun.program.unsur:
            if not unsur.get("dialog"):
                continue
            # v0 dialogKini dimuat ulang dari medan sebelum
            # dibandingkan: blok sebelumnya memakai ulang
            # register untuk teks/objek, jadi tanpa muat
            # ulang v0 campur tipe di titik gabung.
            r.ambil_medan(
                0, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, "dialogKini", BILANGAN),
                "angka")
            berikutnya = r.label_baru()
            r.const_bilangan(1, unsur["nomor_ketuk"])
            r.lompat_jika(0x33, 0, 1, berikutnya)
            for nilai_pilihan, nama_h in (
                    (-1, unsur["dialog"]["fungsi_ya"]),
                    (-2, unsur["dialog"]["fungsi_tidak"])):
                if not nama_h:
                    continue
                lewati = r.label_baru()
                r.const_bilangan(1, nilai_pilihan)
                r.lompat_jika(0x33, pilihan, 1, lewati)
                _naikkan_ketukan_fg(penyusun, bingkai, 2)
                _panggil_penangan_fg(
                    penyusun, bingkai, nama_h, 2,
                    unsur["teks"])
                _segarkan_fg(penyusun, bingkai)
                r.kembali()
                r.tandai(lewati)
            r.tandai(berikutnya)
        r.kembali()
        penyusun.metode_dialog.kode = dex.Kode(
            bingkai.jumlah_register, 3, 3, r.selesai())
        if penyusun.pakai_delegate_dialog:
            _isi_penanggap_dialog(penyusun)
    if penyusun.ada_suara:
        # bicaraFg(teks, kecepatanPersen): bahasa id-ID,
        # kecepatan persen jadi laju, QUEUE_FLUSH.
        bingkai = Bingkai(penyusun, 3, 2)
        r = bingkai.perakit
        diri = bingkai.register_diri
        teks_reg, kecepatan_reg = bingkai.register_masukan
        selesai = r.label_baru()
        r.lompat_jika_nol(0x38, teks_reg, selesai)
        r.panggil(0x6E, bingkai.indeks_metode(
            TEKS_JAVA, "length", (BILANGAN, [])), [teks_reg])
        r.hasil_panggilan(0)
        r.lompat_jika_nol(0x38, 0, selesai)
        r.ambil_medan(
            0, diri,
            penyusun.penulis.indeks_medan_dari(
                penyusun.nama_kelas, "mesinSuara", SUARA_SISTEM),
            "teks")
        r.lompat_jika_nol(0x38, 0, selesai)
        r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(
            BAHASA_JAVA))
        _teks_fg(penyusun, bingkai, 2, "id")
        _teks_fg(penyusun, bingkai, bingkai.sementara(0), "ID")
        r.panggil(0x70, bingkai.indeks_metode(
            BAHASA_JAVA, "<init>",
            (KOSONG, [TEKS_JAVA, TEKS_JAVA])),
            [1, 2, bingkai.sementara(0)])
        r.panggil(0x6E, bingkai.indeks_metode(
            SUARA_SISTEM, "setLanguage",
            (BILANGAN, [BAHASA_JAVA])), [0, 1])
        r.hasil_panggilan(1)
        # int-to-float lalu bagi 100.
        r.mentah(struct.pack(
            "<BB", 0x82, (kecepatan_reg << 4) | 1))
        r.const_desimal(2, 100.0)
        r.hitung(0xAE, 1, 1, 2)
        r.panggil(0x6E, bingkai.indeks_metode(
            SUARA_SISTEM, "setSpeechRate",
            (BILANGAN, [DESIMAL])), [0, 1])
        r.hasil_panggilan(1)
        r.const_bilangan(1, 0)  # QUEUE_FLUSH
        r.const_bilangan(2, 0)  # Bundle kosong
        _teks_fg(penyusun, bingkai, bingkai.sementara(0),
                 "nusantara-suara")
        r.panggil(0x6E, bingkai.indeks_metode(
            SUARA_SISTEM, "speak",
            (BILANGAN,
             [RANGKAIAN, BILANGAN, BUNDEL, TEKS_JAVA])),
            [0, teks_reg, 1, 2, bingkai.sementara(0)])
        r.hasil_panggilan(1)
        r.tandai(selesai)
        r.kembali()
        penyusun.metode["bicaraFg"].kode = dex.Kode(
            bingkai.jumlah_register, 3, 3, r.selesai())
        # onInit(status): teks tertunda dibacakan sesudah
        # mesin siap; gagal tidak diam-diam mengarang suara.
        bingkai = Bingkai(penyusun, 3, 1)
        r = bingkai.perakit
        diri = bingkai.register_diri
        selesai = r.label_baru()
        r.lompat_jika_nol(0x39, bingkai.register_masukan[0],
                          selesai)
        r.ambil_medan(
            0, diri,
            penyusun.penulis.indeks_medan_dari(
                penyusun.nama_kelas, "teksSuaraTunda",
                TEKS_JAVA), "teks")
        r.lompat_jika_nol(0x38, 0, selesai)
        r.ambil_medan(
            1, diri,
            penyusun.penulis.indeks_medan_dari(
                penyusun.nama_kelas, "kecepatanSuaraTunda",
                BILANGAN), "angka")
        r.panggil(0x6E, bingkai.indeks_metode(
            penyusun.nama_kelas, "bicaraFg",
            (KOSONG, [TEKS_JAVA, BILANGAN])), [diri, 0, 1])
        r.tandai(selesai)
        r.kembali()
        penyusun.metode["onInit"].kode = dex.Kode(
            bingkai.jumlah_register, 2, 2, r.selesai())
    if penyusun.ada_isianfg:
        for nama_m, jumlah_masukan in (
                ("beforeTextChanged", 4),
                ("onTextChanged", 4)):
            bingkai = Bingkai(penyusun, 1, jumlah_masukan)
            bingkai.perakit.kembali()
            penyusun.metode[nama_m].kode = dex.Kode(
                bingkai.jumlah_register, 1 + jumlah_masukan,
                1 + jumlah_masukan, bingkai.perakit.selesai())
        # afterTextChanged: simpan ke global, penangan
        # berubah, segarkan hanya bila global beda dari
        # isian (penjaga segarIsian mencegah putaran).
        bingkai = Bingkai(penyusun, 3, 1)
        r = bingkai.perakit
        diri = bingkai.register_diri
        r.ambil_medan(
            0, diri,
            penyusun.penulis.indeks_medan_dari(
                penyusun.nama_kelas, "segarIsian", BENAR_SALAH),
            "benarsalah")
        selesai = r.label_baru()
        r.lompat_jika_nol(0x39, 0, selesai)
        if penyusun.banyak_layar:
            r.ambil_medan(
                2, diri, _medan_bilangan(penyusun, "layarKini"),
                "angka")
        for unsur in penyusun.program.unsur:
            if unsur["jenis"] != "isianfg":
                continue
            berikutnya = r.label_baru()
            if penyusun.banyak_layar:
                r.const_bilangan(1, unsur.get("layar", 0))
                r.lompat_jika(0x33, 2, 1, berikutnya)
            r.ambil_medan(
                0, diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, unsur["medan"], ISIAN),
                "teks")
            r.lompat_jika_nol(0x38, 0, berikutnya)
            r.panggil(0x6E, bingkai.indeks_metode(
                TULISAN, "getText",
                ("Ljava/lang/CharSequence;", [])), [0])
            r.hasil_panggilan(0, objek=True)
            r.panggil(0x71, bingkai.indeks_metode(
                TEKS_JAVA, "valueOf", (TEKS_JAVA, [OBJEK])), [0])
            r.hasil_panggilan(0, objek=True)
            r.ambil_medan(1, diri, bingkai.indeks_medan(
                unsur["nilai_global"], "teks"), "teks")
            r.panggil(0x6E, bingkai.indeks_metode(
                TEKS_JAVA, "equals", (BENAR_SALAH, [OBJEK])),
                [0, 1])
            r.hasil_panggilan(1)
            r.lompat_jika_nol(0x39, 1, berikutnya)
            r.simpan_medan(0, diri, bingkai.indeks_medan(
                unsur["nilai_global"], "teks"), "teks")
            _naikkan_ketukan_fg(penyusun, bingkai, 2)
            _panggil_penangan_fg(
                penyusun, bingkai, unsur["berubah"], 2,
                unsur["teks"])
            _segarkan_fg(penyusun, bingkai)
            r.kembali()
            r.tandai(berikutnya)
        r.tandai(selesai)
        r.kembali()
        penyusun.metode["afterTextChanged"].kode = dex.Kode(
            bingkai.jumlah_register, 2, 2, r.selesai())


def _gambar_geser(penyusun, bingkai, unsur):
    """SeekBar: label keterangan tepat sekali, nilai keadaan
    terbaca, nilai awal dari global terikat."""
    r = bingkai.perakit
    diri = bingkai.register_diri
    # Label geser terlihat mata di atas SeekBar, tetapi
    # importantForAccessibility NO (2) supaya TalkBack
    # hanya membaca contentDescription SeekBar sekali.
    r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(TULISAN))
    r.panggil(0x70, bingkai.indeks_metode(
        TULISAN, "<init>", (KOSONG, [KONTEKS])), [1, diri])
    r.const_teks(2, penyusun.penulis.indeks_string_dari(
        unsur["teks"]))
    r.panggil(0x6E, bingkai.indeks_metode(
        TULISAN, "setText", (KOSONG, [RANGKAIAN])), [1, 2])
    r.const_bilangan(2, 2)
    r.panggil(0x6E, bingkai.indeks_metode(
        TAMPILAN, "setImportantForAccessibility",
        (KOSONG, [BILANGAN])), [1, 2])
    r.panggil(0x6E, bingkai.indeks_metode(
        GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])), [0, 1])
    r.buat_objek(1, penyusun.penulis.indeks_tipe_dari(GESER))
    r.panggil(0x70, bingkai.indeks_metode(
        GESER, "<init>", (KOSONG, [KONTEKS])), [1, diri])
    r.simpan_medan(
        1, diri,
        penyusun.penulis.indeks_medan_dari(
            penyusun.nama_kelas, unsur["medan"], GESER), "teks")
    r.const_teks(2, penyusun.penulis.indeks_string_dari(
        unsur["teks"]))
    r.panggil(0x6E, bingkai.indeks_metode(
        TAMPILAN, "setContentDescription",
        (KOSONG, [RANGKAIAN])), [1, 2])
    r.const_bilangan(2, unsur["maksimal"] - unsur["minimal"])
    r.panggil(0x6E, bingkai.indeks_metode(
        GESER, "setMax", (KOSONG, [BILANGAN])), [1, 2])
    r.const_bilangan(2, unsur["nomor_geser"])
    r.panggil(0x6E, bingkai.indeks_metode(
        TAMPILAN, "setId", (KOSONG, [BILANGAN])), [1, 2])
    r.panggil(0x6E, bingkai.indeks_metode(
        GESER, "setOnSeekBarChangeListener",
        (KOSONG, [PENDENGAR_GESER])), [1, diri])
    _segarkan_geser(penyusun, bingkai, unsur, 1)
    r.panggil(0x6E, bingkai.indeks_metode(
        GRUP_TAMPILAN, "addView", (KOSONG, [TAMPILAN])), [0, 1])
    _pasang_animasi(penyusun, bingkai, unsur, 1)


def _nilai_geser_ke_register(penyusun, bingkai, unsur, tujuan):
    """Nilai global geser terpotong minimal..maksimal ke tujuan.
    Register gores sementara(0)."""
    r = bingkai.perakit
    diri = bingkai.register_diri
    jenis = penyusun.nilai[unsur["nama"]]["jenis"]
    r.ambil_medan(tujuan, diri,
                  bingkai.indeks_medan(unsur["nama"], jenis),
                  jenis)
    if jenis == "desimal":
        r.mentah(struct.pack(
            "<BB", 0x87, (tujuan << 4) | tujuan))
    gores = bingkai.sementara(0)
    r.const_bilangan(gores, unsur["minimal"])
    label = r.label_baru()
    r.lompat_jika(0x35, tujuan, gores, label)
    r.const_bilangan(tujuan, unsur["minimal"])
    r.tandai(label)
    r.const_bilangan(gores, unsur["maksimal"])
    label = r.label_baru()
    r.lompat_jika(0x37, tujuan, gores, label)
    r.const_bilangan(tujuan, unsur["maksimal"])
    r.tandai(label)


def _segarkan_geser(penyusun, bingkai, unsur, register_unsur):
    """Samakan progress dan stateDescription dengan global.
    Register gores sementara(0) dan sementara(1)."""
    r = bingkai.perakit
    nilai = bingkai.sementara(1)
    _nilai_geser_ke_register(penyusun, bingkai, unsur, nilai)
    gores = bingkai.sementara(0)
    r.const_bilangan(gores, unsur["minimal"])
    r.hitung(0x91, gores, nilai, gores)
    r.panggil(0x6E, bingkai.indeks_metode(
        GESER, "setProgress", (KOSONG, [BILANGAN])),
        [register_unsur, gores])
    r.panggil(0x71, bingkai.indeks_metode(
        BILANGAN_JAVA, "toString", (TEKS_JAVA, [BILANGAN])),
        [nilai])
    r.hasil_panggilan(gores, objek=True)
    r.panggil(0x6E, bingkai.indeks_metode(
        TAMPILAN, "setStateDescription",
        (KOSONG, [RANGKAIAN])), [register_unsur, gores])


def _isi_geser(penyusun):
    # onProgressChanged(seekBar, progress, fromUser):
    # lokal 0 id, 1 nilai; diri sementara+2, masukan sesudahnya
    bingkai = Bingkai(penyusun, 2, 3)
    r = bingkai.perakit
    diri = bingkai.register_diri
    seek = bingkai.register_masukan[0]
    progress = bingkai.register_masukan[1]
    dari_pengguna = bingkai.register_masukan[2]
    label_akhir = r.label_baru()
    r.lompat_jika_nol(0x38, dari_pengguna, label_akhir)
    r.panggil(0x6E, bingkai.indeks_metode(
        TAMPILAN, "getId", (BILANGAN, [])), [seek])
    r.hasil_panggilan(0)
    for unsur in penyusun.program.unsur:
        if unsur["jenis"] != "geser":
            continue
        berikutnya = r.label_baru()
        r.const_bilangan(bingkai.sementara(0),
                         unsur["nomor_geser"])
        r.lompat_jika(0x33, 0, bingkai.sementara(0), berikutnya)
        r.const_bilangan(1, unsur["minimal"])
        r.hitung(0x90, 1, progress, 1)
        jenis = penyusun.nilai[unsur["nama"]]["jenis"]
        if jenis == "desimal":
            r.pindah(bingkai.sementara(0), 1)
            r.mentah(struct.pack(
                "<BB", 0x82,
                (bingkai.sementara(0) << 4)
                | bingkai.sementara(0)))
            r.simpan_medan(
                bingkai.sementara(0), diri,
                bingkai.indeks_medan(unsur["nama"], jenis), jenis)
        else:
            r.simpan_medan(
                1, diri,
                bingkai.indeks_medan(unsur["nama"], jenis), jenis)
        r.panggil(0x71, bingkai.indeks_metode(
            BILANGAN_JAVA, "toString", (TEKS_JAVA, [BILANGAN])),
            [1])
        r.hasil_panggilan(bingkai.sementara(0), objek=True)
        r.panggil(0x6E, bingkai.indeks_metode(
            TAMPILAN, "setStateDescription",
            (KOSONG, [RANGKAIAN])), [seek, bingkai.sementara(0)])
        if unsur.get("berubah"):
            _panggil_penangan_fg(
                penyusun, bingkai, unsur["berubah"], 1,
                unsur["teks"])
        if "segarkanTampilan" in penyusun.metode:
            _segarkan_fg(penyusun, bingkai)
        r.lompat(label_akhir)
        r.tandai(berikutnya)
    r.tandai(label_akhir)
    r.kembali()
    penyusun.metode["onProgressChanged"].kode = dex.Kode(
        bingkai.jumlah_register, 4, 3, r.selesai())
    for nama in ("onStartTrackingTouch", "onStopTrackingTouch"):
        r = Perakit()
        r.kembali()
        penyusun.metode[nama].kode = dex.Kode(2, 2, 1, r.selesai())


def _isi_segarkan(penyusun):
    # Lokal: 0 tampilan, 1 teks, 2 layar kini.
    bingkai = Bingkai(penyusun, 3, 0)
    r = bingkai.perakit
    diri = bingkai.register_diri
    kelas_medan = {"isian": ISIAN, "centang": CENTANG,
                   "pilih": GRUP_PILIHAN, "isianfg": ISIAN,
                   "pilihfg": GRUP_PILIHAN, "geser": GESER}
    if penyusun.ada_daftar_menu:
        # Baris daftar menu lahir dari isi daftar, jadi layar
        # kini digambar ulang; keadaan unsur lain awet di medan.
        r.ambil_medan(2, diri,
                      _medan_bilangan(penyusun, "layarKini"),
                      "angka")
        r.panggil(0x6E, bingkai.indeks_metode(
            penyusun.nama_kelas, "gambarLayar",
            (KOSONG, [BILANGAN])), [diri, 2])
        r.kembali()
        penyusun.metode["segarkanTampilan"].kode = dex.Kode(
            bingkai.jumlah_register, 1, 2, r.selesai())
        return
    if penyusun.banyak_layar:
        r.ambil_medan(2, diri,
                      _medan_bilangan(penyusun, "layarKini"),
                      "angka")
    for medan, nama, jenis_unsur, indeks_layar, unsur in \
            penyusun.unsur_dinamis:
        lewati = _jaga_layar_kini(penyusun, bingkai, indeks_layar, 2)
        r.ambil_medan(
            0, diri,
            penyusun.penulis.indeks_medan_dari(
                penyusun.nama_kelas, medan,
                kelas_medan.get(jenis_unsur, TULISAN)), "teks")
        if jenis_unsur == "centang":
            r.ambil_medan(
                1, diri, bingkai.indeks_medan(nama, "benarsalah"),
                "benarsalah")
            r.panggil(0x6E, bingkai.indeks_metode(
                TOMBOL_CAMPURAN, "setChecked",
                (KOSONG, [BENAR_SALAH])), [0, 1])
        elif jenis_unsur == "pilih":
            _centang_pilihan(penyusun, bingkai, unsur, 0)
        elif jenis_unsur == "geser":
            _segarkan_geser(penyusun, bingkai, unsur, 0)
        elif jenis_unsur == "pilihfg":
            pass  # keadaan pilihan sudah di medan + grup
        elif jenis_unsur == "isianfg":
            # Segarkan isian hanya bila global beda, dengan
            # penjaga supaya TextWatcher tidak berputar.
            r.ambil_medan(1, diri, bingkai.indeks_medan(
                nama, "teks"), "teks")
            r.panggil(0x6E, bingkai.indeks_metode(
                TULISAN, "getText",
                ("Ljava/lang/CharSequence;", [])), [0])
            r.hasil_panggilan(bingkai.sementara(0), objek=True)
            r.panggil(0x71, bingkai.indeks_metode(
                TEKS_JAVA, "valueOf", (TEKS_JAVA, [OBJEK])),
                [bingkai.sementara(0)])
            r.hasil_panggilan(bingkai.sementara(0), objek=True)
            r.panggil(0x6E, bingkai.indeks_metode(
                TEKS_JAVA, "equals", (BENAR_SALAH, [OBJEK])),
                [1, bingkai.sementara(0)])
            r.hasil_panggilan(bingkai.sementara(0))
            sama = r.label_baru()
            r.lompat_jika_nol(0x39, bingkai.sementara(0), sama)
            r.const_bilangan(bingkai.sementara(0), 1)
            r.simpan_medan(
                bingkai.sementara(0), diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, "segarIsian",
                    BENAR_SALAH), "benarsalah")
            r.panggil(0x6E, bingkai.indeks_metode(
                TULISAN, "setText", (KOSONG, [RANGKAIAN])),
                [0, 1])
            r.const_bilangan(bingkai.sementara(0), 0)
            r.simpan_medan(
                bingkai.sementara(0), diri,
                penyusun.penulis.indeks_medan_dari(
                    penyusun.nama_kelas, "segarIsian",
                    BENAR_SALAH), "benarsalah")
            r.tandai(sama)
        else:
            r.ambil_medan(1, diri,
                          bingkai.indeks_medan(nama, "teks"),
                          "teks")
            r.panggil(0x6E, bingkai.indeks_metode(
                TULISAN, "setText", (KOSONG, [RANGKAIAN])), [0, 1])
        if lewati is not None:
            r.tandai(lewati)
    r.kembali()
    penyusun.metode["segarkanTampilan"].kode = dex.Kode(
        bingkai.jumlah_register, 1, 2, r.selesai())


def _isi_fungsi(penyusun, nama):
    fungsi = penyusun.program.fungsi[nama]
    masukan, hasil = penyusun.fungsi[nama]
    # Kolam register lokal sekecil mungkin: slot yang sudah
    # mati dipakai ulang, jadi fungsi panjang tidak kehabisan
    # register hanya karena banyak buat berurutan.
    bingkai = None
    # Delapan sementara lebih dulu untuk ungkapan bersarang;
    # fungsi ber-lokal banyak mundur ke enam sementara supaya
    # tetap muat 16 register seperti sebelumnya.
    for jumlah_sementara in (8, 6):
        for jumlah_lokal in (4, 5, 6, 7, 8, 9, 10):
            if jumlah_lokal + jumlah_sementara + 1 + \
                    len(masukan) > 16:
                break
            calon = Bingkai(
                penyusun, jumlah_lokal, len(masukan),
                jenis_hasil=hasil,
                jumlah_sementara=jumlah_sementara)
            for (nama_masukan, _), jenis, register in zip(
                    fungsi["masukan"], masukan,
                    calon.register_masukan):
                calon.lokal[nama_masukan] = (register, jenis)
                calon.nama_tetap.add(nama_masukan)
            try:
                calon.pernyataan(fungsi["badan"])
            except ValueError as salah:
                if str(salah) not in (
                        "register lokal penuh",
                        "Ungkapan terlalu bertingkat untuk "
                        "penyusun langsung tahap ini."):
                    raise
                continue
            bingkai = calon
            break
        if bingkai is not None:
            break
    if bingkai is None:
        raise ValueError(
            "Fungsi %s terlalu besar untuk penyusun langsung "
            "tahap ini (register melewati 16)." % nama)
    # Jalan keluar tanpa kembali: hanya sah untuk hasil kosong;
    # untuk hasil lain pemeriksa jenis menolak kembali kosong,
    # dan di sini kita tetap menutup dengan nilai bawaan supaya
    # bytecode selalu sah bentuknya.
    if hasil == "kosong":
        bingkai.perakit.kembali()
    elif _adalah_daftar(hasil):
        register = bingkai.sementara(0)
        bingkai.perakit.buat_objek(
            register,
            penyusun.penulis.indeks_tipe_dari(DAFTAR_JAVA))
        bingkai.perakit.panggil(
            0x70, bingkai.indeks_metode(
                DAFTAR_JAVA, "<init>", (KOSONG, [])), [register])
        bingkai.perakit.kembali(register, objek=True)
    elif hasil == "teks":
        register = bingkai.sementara(0)
        bingkai.perakit.const_teks(
            register, penyusun.penulis.indeks_string_dari(""))
        bingkai.perakit.kembali(register, objek=True)
    elif hasil == "byte" or hasil.startswith("bentuk:"):
        # Hasil byte adalah larik [B: kembali jatuh-tembus
        # wajib return-object, sama bkBangkitSatuFungsi
        # penyusun (bkApakahObjekJenis byte = 1, opcode 17).
        # Return kategori1 di sini membuat ART menolak
        # seluruh kelas dengan VerifyError.
        register = bingkai.sementara(0)
        bingkai.perakit.const_bilangan(register, 0)
        bingkai.perakit.kembali(register, objek=True)
    else:
        register = bingkai.sementara(0)
        bingkai.perakit.const_bilangan(register, 0)
        bingkai.perakit.kembali(register)
    perintah = bingkai.perakit.selesai()
    penyusun.metode[nama].kode = dex.Kode(
        bingkai.jumlah_register, 1 + len(masukan),
        bingkai.perakit.outs_maks, perintah,
        coba=bingkai.perakit.coba_terurai)


def _isi_bentuk(penyusun):
    """Pembuat, equals, dan toString tiap kelas bentuk.

    Register masukan DEX di akhir: equals diri=2 lain=3,
    toString diri=2; register rendah sementara. Isi
    bentuk diisi pemanggil sesudah pembuat kosong; kemudahan
    tidak diubah dijaga pemeriksa jenis bahasa, bukan JVM.
    """
    p = penyusun.penulis
    for nama_b, (buat_b, maya_b) in penyusun.metode_bentuk.items():
        isi_b = penyusun.bentuk[nama_b]
        kelas_b = penyusun.kelas_bentuk(nama_b)
        r = Perakit()
        if nama_b == "Kesalahan":
            r.panggil(0x70, p.indeks_metode_dari(
                KESALAHAN_INDUK, "<init>", (KOSONG, [TEKS_JAVA])),
                [0, 1])
            for i, (nama_i, jenis_i) in enumerate(isi_b):
                r.simpan_medan(
                    1 + i, 0,
                    p.indeks_medan_dari(
                        kelas_b, nama_i,
                        penyusun.deskriptor(jenis_i)), jenis_i)
            r.kembali()
            buat_b.kode = dex.Kode(3, 3, 2, r.selesai())
            continue
        r.panggil(0x70, p.indeks_metode_dari(
            OBJEK_INDUK, "<init>", (KOSONG, [])), [0])
        r.kembali()
        buat_b.kode = dex.Kode(1, 1, 1, r.selesai())
        # equals: jenis sama dan semua isi sama.
        # Register: 0-1 sementara, 2 diri, 3 lain.
        r = Perakit()
        salah = r.label_baru()
        r.contoh_dari(0, 3, p.indeks_tipe_dari(kelas_b))
        r.lompat_jika_nol(0x38, 0, salah)
        r.cek_jenis(3, p.indeks_tipe_dari(kelas_b))
        for nama_i, jenis_i in isi_b:
            indeks = p.indeks_medan_dari(
                kelas_b, nama_i, penyusun.deskriptor(jenis_i))
            r.ambil_medan(0, 2, indeks, jenis_i)
            r.ambil_medan(1, 3, indeks, jenis_i)
            if _objek(jenis_i):
                r.panggil(0x71, p.indeks_metode_dari(
                    OBJEK_UTIL, "equals",
                    (BENAR_SALAH, [OBJEK, OBJEK])), [0, 1])
                r.hasil_panggilan(0)
                r.lompat_jika_nol(0x38, 0, salah)
            else:
                r.lompat_jika(0x33, 0, 1, salah)
        r.const_bilangan(0, 1)
        r.kembali(0)
        r.tandai(salah)
        r.const_bilangan(0, 0)
        r.kembali(0)
        maya_b[0].kode = dex.Kode(4, 2, 2, r.selesai())
        # toString: Nama(isi=nilai, isi=nilai)
        # Register: 0 pembangun, 1 sementara, 2 diri.
        r = Perakit()
        r.buat_objek(0, p.indeks_tipe_dari(PEMBANGUN_TEKS))
        r.panggil(0x70, p.indeks_metode_dari(
            PEMBANGUN_TEKS, "<init>", (KOSONG, [])), [0])
        for i, (nama_i, jenis_i) in enumerate(isi_b):
            for teks in ([nama_b + "("] if i == 0 else [", "]) + \
                    [nama_i + "="]:
                r.const_teks(1, p.indeks_string_dari(teks))
                r.panggil(0x6E, p.indeks_metode_dari(
                    PEMBANGUN_TEKS, "append",
                    (PEMBANGUN_TEKS, [TEKS_JAVA])), [0, 1])
            indeks = p.indeks_medan_dari(
                kelas_b, nama_i, penyusun.deskriptor(jenis_i))
            r.ambil_medan(1, 2, indeks, jenis_i)
            if jenis_i == "desimal":
                r.panggil(0x71, p.indeks_metode_dari(
                    penyusun.nama_kelas, "desimalKeTeks$bagi",
                    (TEKS_JAVA, [DESIMAL])), [1])
                r.hasil_panggilan(1, objek=True)
            desk = penyusun.deskriptor(jenis_i)
            if _objek(jenis_i) and jenis_i != "teks":
                desk = OBJEK
            if jenis_i == "desimal":
                desk = TEKS_JAVA
            r.panggil(0x6E, p.indeks_metode_dari(
                PEMBANGUN_TEKS, "append",
                (PEMBANGUN_TEKS, [desk])), [0, 1])
        r.const_teks(1, p.indeks_string_dari(")"))
        r.panggil(0x6E, p.indeks_metode_dari(
            PEMBANGUN_TEKS, "append",
            (PEMBANGUN_TEKS, [TEKS_JAVA])), [0, 1])
        r.panggil(0x6E, p.indeks_metode_dari(
            PEMBANGUN_TEKS, "toString", (TEKS_JAVA, [])), [0])
        r.hasil_panggilan(0, objek=True)
        r.kembali(0, objek=True)
        maya_b[1].kode = dex.Kode(3, 1, 2, r.selesai())

def _isi_desimal(penyusun):
    """desimalKeTeks$bagi(desimal) -> teks koma Indonesia,
    sama bkBangkitDesimalKeTeks: Float.toString, tak hingga/
    bukan angka berbahasa Indonesia, akhiran .0 dibuang,
    titik menjadi koma. Statis: register 0 teks, 1-2
    sementara, 3 masukan desimal."""
    p = penyusun.penulis
    r = Perakit()
    r.panggil(0x71, p.indeks_metode_dari(
        DESIMAL_JAVA, "toString", (TEKS_JAVA, [DESIMAL])), [3])
    r.hasil_panggilan(0, objek=True)
    for mentah, tampil in (("Infinity", "tak hingga"),
                           ("-Infinity", "negatif tak hingga"),
                           ("NaN", "bukan angka")):
        berikut = r.label_baru()
        r.const_teks(1, p.indeks_string_dari(mentah))
        r.panggil(0x6E, p.indeks_metode_dari(
            TEKS_JAVA, "equals", (BENAR_SALAH, [OBJEK])), [0, 1])
        r.hasil_panggilan(1)
        r.lompat_jika_nol(0x38, 1, berikut)
        r.const_teks(0, p.indeks_string_dari(tampil))
        r.kembali(0, objek=True)
        r.tandai(berikut)
    label_koma = r.label_baru()
    r.const_teks(1, p.indeks_string_dari(".0"))
    r.panggil(0x6E, p.indeks_metode_dari(
        TEKS_JAVA, "endsWith", (BENAR_SALAH, [TEKS_JAVA])),
        [0, 1])
    r.hasil_panggilan(1)
    r.lompat_jika_nol(0x38, 1, label_koma)
    r.panggil(0x6E, p.indeks_metode_dari(
        TEKS_JAVA, "length", (BILANGAN, [])), [0])
    r.hasil_panggilan(2)
    r.const_bilangan(1, 2)
    r.hitung(0x91, 2, 2, 1)
    r.const_bilangan(1, 0)
    r.panggil(0x6E, p.indeks_metode_dari(
        TEKS_JAVA, "substring",
        (TEKS_JAVA, [BILANGAN, BILANGAN])), [0, 1, 2])
    r.hasil_panggilan(0, objek=True)
    r.tandai(label_koma)
    r.const_teks(1, p.indeks_string_dari("."))
    r.const_teks(2, p.indeks_string_dari(","))
    r.panggil(0x6E, p.indeks_metode_dari(
        TEKS_JAVA, "replace",
        (TEKS_JAVA, [RANGKAIAN, RANGKAIAN])), [0, 1, 2])
    r.hasil_panggilan(0, objek=True)
    r.kembali(0, objek=True)
    penyusun.metode["desimalKeTeks$bagi"].kode = dex.Kode(
        4, 1, 3, r.selesai())


def _isi_simpan(penyusun):
    """Pembantu simpan data: SharedPreferences pribadi aplikasi,
    format berkode awalan jenis milik kita (A angka, T teks,
    B benar salah, D daftar teks berpanjang, N daftar angka),
    ditulis commit sungguhan sebelum program lanjut."""
    p = penyusun.penulis
    nama_kelas = penyusun.nama_kelas

    def bingkai_baru(lokal, masukan, hasil):
        return Bingkai(penyusun, lokal, masukan, jenis_hasil=hasil)

    def selesai(bingkai, nama, masukan):
        perintah = bingkai.perakit.selesai()
        penyusun.metode[nama].kode = dex.Kode(
            bingkai.jumlah_register, 1 + masukan,
            max(2, 1 + masukan), perintah,
            coba=bingkai.perakit.coba_terurai)

    def panggil(bingkai, kelas, nama, proto, register,
                hasil=None, objek=False, opcode=0x6E):
        bingkai.perakit.panggil(
            opcode, bingkai.indeks_metode(kelas, nama, proto),
            register)
        if hasil is not None:
            bingkai.perakit.hasil_panggilan(hasil, objek=objek)

    # prefs$simpan
    b = bingkai_baru(1, 0, "teks")
    r = b.perakit
    r.const_teks(0, p.indeks_string_dari("nusantara-data"))
    r.const_bilangan(b.sementara(0), 0)
    panggil(b, KONTEKS, "getSharedPreferences",
            (PREFS, [TEKS_JAVA, BILANGAN]),
            [b.register_diri, 0, b.sementara(0)], hasil=0,
            objek=True)
    r.kembali(0, objek=True)
    selesai(b, "prefs$simpan", 0)

    # simpanTeks$simpan(kunci, isi)
    b = bingkai_baru(2, 2, "benarsalah")
    r = b.perakit
    kunci, isi = b.register_masukan
    panggil(b, nama_kelas, "prefs$simpan", (PREFS, []),
            [b.register_diri], hasil=0, objek=True)
    panggil(b, PREFS, "edit", (PREFS_EDITOR, []), [0], hasil=1,
            objek=True)
    panggil(b, PREFS_EDITOR, "putString",
            (PREFS_EDITOR, [TEKS_JAVA, TEKS_JAVA]),
            [1, kunci, isi], hasil=1, objek=True)
    panggil(b, PREFS_EDITOR, "commit", (BENAR_SALAH, []), [1],
            hasil=0)
    r.kembali(0)
    selesai(b, "simpanTeks$simpan", 2)

    # bacaTeks$simpan(kunci)
    b = bingkai_baru(1, 1, "teks")
    r = b.perakit
    panggil(b, nama_kelas, "prefs$simpan", (PREFS, []),
            [b.register_diri], hasil=0, objek=True)
    r.const_bilangan(b.sementara(0), 0)
    panggil(b, PREFS, "getString",
            (TEKS_JAVA, [TEKS_JAVA, TEKS_JAVA]),
            [0, b.register_masukan[0], b.sementara(0)], hasil=0,
            objek=True)
    r.kembali(0, objek=True)
    selesai(b, "bacaTeks$simpan", 1)

    # kodeDaftarTeks$simpan(daftar): D<jumlah>;<panjang>:<isi>;...
    b = bingkai_baru(4, 1, "teks")
    r = b.perakit
    daftar = b.register_masukan[0]
    r.buat_objek(0, p.indeks_tipe_dari(PEMBANGUN_TEKS))
    panggil(b, PEMBANGUN_TEKS, "<init>", (KOSONG, []), [0],
            opcode=0x70)
    r.const_teks(3, p.indeks_string_dari("D"))
    panggil(b, PEMBANGUN_TEKS, "append",
            (PEMBANGUN_TEKS, [TEKS_JAVA]), [0, 3])
    panggil(b, DAFTAR_JAVA, "size", (BILANGAN, []), [daftar],
            hasil=2)
    panggil(b, PEMBANGUN_TEKS, "append",
            (PEMBANGUN_TEKS, [BILANGAN]), [0, 2])
    r.const_bilangan(1, 0)
    awal = r.label_baru()
    akhir = r.label_baru()
    r.tandai(awal)
    panggil(b, DAFTAR_JAVA, "size", (BILANGAN, []), [daftar],
            hasil=2)
    r.lompat_jika(0x35, 1, 2, akhir)
    r.const_teks(3, p.indeks_string_dari(";"))
    panggil(b, PEMBANGUN_TEKS, "append",
            (PEMBANGUN_TEKS, [TEKS_JAVA]), [0, 3])
    panggil(b, DAFTAR_JAVA, "get", (OBJEK, [BILANGAN]),
            [daftar, 1], hasil=3, objek=True)
    r.cek_jenis(3, p.indeks_tipe_dari(TEKS_JAVA))
    panggil(b, TEKS_JAVA, "length", (BILANGAN, []), [3], hasil=2)
    panggil(b, PEMBANGUN_TEKS, "append",
            (PEMBANGUN_TEKS, [BILANGAN]), [0, 2])
    r.const_teks(2, p.indeks_string_dari(":"))
    panggil(b, PEMBANGUN_TEKS, "append",
            (PEMBANGUN_TEKS, [TEKS_JAVA]), [0, 2])
    panggil(b, PEMBANGUN_TEKS, "append",
            (PEMBANGUN_TEKS, [TEKS_JAVA]), [0, 3])
    r.const_bilangan(2, 1)
    r.hitung(0x90, 1, 1, 2)
    r.lompat(awal)
    r.tandai(akhir)
    panggil(b, PEMBANGUN_TEKS, "toString", (TEKS_JAVA, []), [0],
            hasil=0, objek=True)
    r.kembali(0, objek=True)
    selesai(b, "kodeDaftarTeks$simpan", 1)

    # bacaDaftarTeks$simpan(terkode)
    b = bingkai_baru(6, 1, "daftarteks")
    r = b.perakit
    terkode = b.register_masukan[0]
    r.buat_objek(0, p.indeks_tipe_dari(DAFTAR_JAVA))
    panggil(b, DAFTAR_JAVA, "<init>", (KOSONG, []), [0],
            opcode=0x70)
    r.const_bilangan(1, 1)  # letak sesudah D
    r.const_teks(5, p.indeks_string_dari(";"))
    panggil(b, TEKS_JAVA, "indexOf",
            (BILANGAN, [TEKS_JAVA, BILANGAN]), [terkode, 5, 1],
            hasil=2)
    ada_isi = r.label_baru()
    r.lompat_jika_nol(0x3C, 2, ada_isi)  # titik > 0 berarti ada isi
    # Tanpa isi: D0 saja.
    r.kembali(0, objek=True)
    r.tandai(ada_isi)
    panggil(b, TEKS_JAVA, "substring",
            (TEKS_JAVA, [BILANGAN, BILANGAN]), [terkode, 1, 2],
            hasil=3, objek=True)
    panggil(b, BILANGAN_JAVA, "parseInt", (BILANGAN, [TEKS_JAVA]),
            [3], hasil=3, opcode=0x71)
    r.const_bilangan(4, 1)
    r.hitung(0x90, 1, 2, 4)  # letak sesudah ;
    r.const_bilangan(2, 0)  # penghitung isi
    awal = r.label_baru()
    akhir = r.label_baru()
    r.tandai(awal)
    r.lompat_jika(0x35, 2, 3, akhir)
    r.const_teks(5, p.indeks_string_dari(":"))
    panggil(b, TEKS_JAVA, "indexOf",
            (BILANGAN, [TEKS_JAVA, BILANGAN]), [terkode, 5, 1],
            hasil=4)
    panggil(b, TEKS_JAVA, "substring",
            (TEKS_JAVA, [BILANGAN, BILANGAN]), [terkode, 1, 4],
            hasil=5, objek=True)
    panggil(b, BILANGAN_JAVA, "parseInt", (BILANGAN, [TEKS_JAVA]),
            [5], hasil=5, opcode=0x71)
    r.const_bilangan(1, 1)
    r.hitung(0x90, 1, 4, 1)  # awal isi
    r.hitung(0x90, 4, 1, 5)  # akhir isi
    panggil(b, TEKS_JAVA, "substring",
            (TEKS_JAVA, [BILANGAN, BILANGAN]), [terkode, 1, 4],
            hasil=5, objek=True)
    panggil(b, DAFTAR_JAVA, "add", (BENAR_SALAH, [OBJEK]),
            [0, 5], hasil=5)
    r.const_bilangan(1, 1)
    r.hitung(0x90, 1, 4, 1)  # lewati ; berikutnya
    r.const_bilangan(5, 1)
    r.hitung(0x90, 2, 2, 5)
    r.lompat(awal)
    r.tandai(akhir)
    r.kembali(0, objek=True)
    selesai(b, "bacaDaftarTeks$simpan", 1)

    # kodeDaftarAngka$simpan(daftar): N,1,2,3
    b = bingkai_baru(4, 1, "teks")
    r = b.perakit
    daftar = b.register_masukan[0]
    r.buat_objek(0, p.indeks_tipe_dari(PEMBANGUN_TEKS))
    panggil(b, PEMBANGUN_TEKS, "<init>", (KOSONG, []), [0],
            opcode=0x70)
    r.const_teks(3, p.indeks_string_dari("N"))
    panggil(b, PEMBANGUN_TEKS, "append",
            (PEMBANGUN_TEKS, [TEKS_JAVA]), [0, 3])
    r.const_bilangan(1, 0)
    awal = r.label_baru()
    akhir = r.label_baru()
    r.tandai(awal)
    panggil(b, DAFTAR_JAVA, "size", (BILANGAN, []), [daftar],
            hasil=2)
    r.lompat_jika(0x35, 1, 2, akhir)
    r.const_teks(3, p.indeks_string_dari(","))
    panggil(b, PEMBANGUN_TEKS, "append",
            (PEMBANGUN_TEKS, [TEKS_JAVA]), [0, 3])
    panggil(b, DAFTAR_JAVA, "get", (OBJEK, [BILANGAN]),
            [daftar, 1], hasil=3, objek=True)
    r.cek_jenis(3, p.indeks_tipe_dari(BILANGAN_JAVA))
    panggil(b, BILANGAN_JAVA, "intValue", (BILANGAN, []), [3],
            hasil=3)
    panggil(b, PEMBANGUN_TEKS, "append",
            (PEMBANGUN_TEKS, [BILANGAN]), [0, 3])
    r.const_bilangan(2, 1)
    r.hitung(0x90, 1, 1, 2)
    r.lompat(awal)
    r.tandai(akhir)
    panggil(b, PEMBANGUN_TEKS, "toString", (TEKS_JAVA, []), [0],
            hasil=0, objek=True)
    r.kembali(0, objek=True)
    selesai(b, "kodeDaftarAngka$simpan", 1)

    # bacaDaftarAngka$simpan(terkode)
    b = bingkai_baru(4, 1, "daftarangka")
    r = b.perakit
    terkode = b.register_masukan[0]
    r.buat_objek(0, p.indeks_tipe_dari(DAFTAR_JAVA))
    panggil(b, DAFTAR_JAVA, "<init>", (KOSONG, []), [0],
            opcode=0x70)
    panggil(b, TEKS_JAVA, "length", (BILANGAN, []), [terkode],
            hasil=1)
    ada_isi = r.label_baru()
    r.const_bilangan(2, 1)
    r.lompat_jika(0x36, 1, 2, ada_isi)
    r.kembali(0, objek=True)
    r.tandai(ada_isi)
    r.const_teks(2, p.indeks_string_dari(","))
    panggil(b, TEKS_JAVA, "split",
            ("[Ljava/lang/String;", [TEKS_JAVA]), [terkode, 2],
            hasil=1, objek=True)
    r.panjang_larik(2, 1)
    r.const_bilangan(3, 1)
    awal = r.label_baru()
    akhir = r.label_baru()
    r.tandai(awal)
    r.lompat_jika(0x35, 3, 2, akhir)
    sementara = b.sementara(0)
    r.ambil_larik_objek(sementara, 1, 3)
    panggil(b, BILANGAN_JAVA, "parseInt", (BILANGAN, [TEKS_JAVA]),
            [sementara], hasil=sementara, opcode=0x71)
    panggil(b, BILANGAN_JAVA, "valueOf",
            (BILANGAN_JAVA, [BILANGAN]), [sementara],
            hasil=sementara, objek=True, opcode=0x71)
    panggil(b, DAFTAR_JAVA, "add", (BENAR_SALAH, [OBJEK]),
            [0, sementara], hasil=sementara)
    r.const_bilangan(sementara, 1)
    r.hitung(0x90, 3, 3, sementara)
    r.lompat(awal)
    r.tandai(akhir)
    r.kembali(0, objek=True)
    selesai(b, "bacaDaftarAngka$simpan", 1)

    # kunci$simpan(awalan)
    b = bingkai_baru(4, 1, "daftarteks")
    r = b.perakit
    awalan = b.register_masukan[0]
    panggil(b, nama_kelas, "prefs$simpan", (PREFS, []),
            [b.register_diri], hasil=0, objek=True)
    panggil(b, PREFS, "getAll", (PETA, []), [0], hasil=0,
            objek=True)
    panggil(b, PETA, "keySet", (HIMPUNAN, []), [0], hasil=0,
            objek=True)
    r.buat_objek(1, p.indeks_tipe_dari(DAFTAR_JAVA))
    panggil(b, DAFTAR_JAVA, "<init>", (KOSONG, [KOLEKSI]),
            [1, 0], opcode=0x70)
    r.buat_objek(0, p.indeks_tipe_dari(DAFTAR_JAVA))
    panggil(b, DAFTAR_JAVA, "<init>", (KOSONG, []), [0],
            opcode=0x70)
    r.const_bilangan(2, 0)
    awal = r.label_baru()
    akhir = r.label_baru()
    lanjut = r.label_baru()
    r.tandai(awal)
    panggil(b, DAFTAR_JAVA, "size", (BILANGAN, []), [1], hasil=3)
    r.lompat_jika(0x35, 2, 3, akhir)
    panggil(b, DAFTAR_JAVA, "get", (OBJEK, [BILANGAN]), [1, 2],
            hasil=3, objek=True)
    r.cek_jenis(3, p.indeks_tipe_dari(TEKS_JAVA))
    sementara = b.sementara(0)
    panggil(b, TEKS_JAVA, "startsWith",
            (BENAR_SALAH, [TEKS_JAVA]), [3, awalan],
            hasil=sementara)
    r.lompat_jika_nol(0x38, sementara, lanjut)
    panggil(b, DAFTAR_JAVA, "add", (BENAR_SALAH, [OBJEK]),
            [0, 3], hasil=sementara)
    r.tandai(lanjut)
    r.const_bilangan(sementara, 1)
    r.hitung(0x90, 2, 2, sementara)
    r.lompat(awal)
    r.tandai(akhir)
    panggil(b, PENGURUT, "sort", (KOSONG, ["Ljava/util/List;"]),
            [0], opcode=0x71)
    r.kembali(0, objek=True)
    selesai(b, "kunci$simpan", 1)


def _isi_byte(penyusun):
    """Pembantu byte dan berkas biner (draf aturan 0.10).

    Byte adalah larik byte asli: satu byte satu tempat, bukan
    daftar angka yang tiap isinya objek Integer. Nomor byte
    mulai 1 seperti nomor isi daftar; nilai yang dibaca selalu
    0 sampai 255 (aget-byte bertanda ditopeng 255). Berkas
    hanya di folder pribadi aplikasi (getFilesDir) dengan nama
    ketat tanpa garis miring, ditulis ke berkas sementara lalu
    diganti nama. Semua kegagalan mesin menjadi Kesalahan
    berbahasa Indonesia yang bisa ditangkap coba.
    """
    p = penyusun.penulis
    nama_kelas = penyusun.nama_kelas
    kelas_k = penyusun.kelas_bentuk("Kesalahan")
    batas_byte = 67108864

    def bingkai_baru(lokal, masukan, hasil):
        return Bingkai(penyusun, lokal, masukan, jenis_hasil=hasil)

    def selesai(bingkai, nama, masukan, outs=0):
        perintah = bingkai.perakit.selesai()
        penyusun.metode[nama].kode = dex.Kode(
            bingkai.jumlah_register, 1 + masukan,
            max(2, 1 + masukan, outs), perintah,
            coba=bingkai.perakit.coba_terurai)

    def panggil(bingkai, kelas, nama, proto, register,
                hasil=None, objek=False, opcode=0x6E):
        bingkai.perakit.panggil(
            opcode, bingkai.indeks_metode(kelas, nama, proto),
            register)
        if hasil is not None:
            bingkai.perakit.hasil_panggilan(hasil, objek=objek)

    def lempar(bingkai, pesan, reg=1):
        bingkai.perakit.const_teks(reg, p.indeks_string_dari(pesan))
        panggil(bingkai, nama_kelas, "lemparByte$byte",
                (KOSONG, [TEKS_JAVA]),
                [bingkai.register_diri, reg])

    def lempar_dengan_nama(bingkai, awalan, reg_nama,
                           reg_pembangun, reg_teks):
        r = bingkai.perakit
        r.buat_objek(reg_pembangun,
                     p.indeks_tipe_dari(PEMBANGUN_TEKS))
        panggil(bingkai, PEMBANGUN_TEKS, "<init>", (KOSONG, []),
                [reg_pembangun], opcode=0x70)
        r.const_teks(reg_teks, p.indeks_string_dari(awalan))
        panggil(bingkai, PEMBANGUN_TEKS, "append",
                (PEMBANGUN_TEKS, [TEKS_JAVA]),
                [reg_pembangun, reg_teks])
        panggil(bingkai, PEMBANGUN_TEKS, "append",
                (PEMBANGUN_TEKS, [TEKS_JAVA]),
                [reg_pembangun, reg_nama])
        panggil(bingkai, PEMBANGUN_TEKS, "toString",
                (TEKS_JAVA, []), [reg_pembangun],
                hasil=reg_teks, objek=True)
        panggil(bingkai, nama_kelas, "lemparByte$byte",
                (KOSONG, [TEKS_JAVA]),
                [bingkai.register_diri, reg_teks])

    # lemparByte$byte(pesan): lempar Kesalahan(pesan, 0)
    b = bingkai_baru(2, 1, "kosong")
    r = b.perakit
    r.buat_objek(0, p.indeks_tipe_dari(kelas_k))
    r.const_bilangan(1, 0)
    panggil(b, kelas_k, "<init>", (KOSONG, [TEKS_JAVA, BILANGAN]),
            [0, b.register_masukan[0], 1], opcode=0x70)
    r.lempar(0)
    selesai(b, "lemparByte$byte", 1)

    # periksaNamaBerkas$byte(nama)
    b = bingkai_baru(4, 1, "kosong")
    r = b.perakit
    nama = b.register_masukan[0]
    tolak = r.label_baru()
    panggil(b, TEKS_JAVA, "length", (BILANGAN, []), [nama],
            hasil=0)
    r.const_bilangan(2, 1)
    r.lompat_jika(0x34, 0, 2, tolak)
    r.const_bilangan(2, 64)
    r.lompat_jika(0x36, 0, 2, tolak)
    r.const_teks(2, p.indeks_string_dari(".."))
    panggil(b, TEKS_JAVA, "contains", (BENAR_SALAH, [RANGKAIAN]),
            [nama, 2], hasil=2)
    r.lompat_jika_nol(0x39, 2, tolak)
    r.const_bilangan(2, 0)
    panggil(b, TEKS_JAVA, "charAt", ("C", [BILANGAN]),
            [nama, 2], hasil=2)
    r.const_bilangan(3, 46)  # titik di awal ditolak
    r.lompat_jika(0x32, 2, 3, tolak)
    r.const_bilangan(1, 0)
    awal = r.label_baru()
    akhir = r.label_baru()
    lanjut = r.label_baru()
    r.tandai(awal)
    r.lompat_jika(0x35, 1, 0, akhir)
    panggil(b, TEKS_JAVA, "charAt", ("C", [BILANGAN]),
            [nama, 1], hasil=2)
    panggil(b, HURUF, "isLetterOrDigit", (BENAR_SALAH, ["C"]),
            [2], hasil=3, opcode=0x71)
    r.lompat_jika_nol(0x39, 3, lanjut)
    for kode_huruf in (46, 95, 45):  # titik, garis bawah, strip
        r.const_bilangan(3, kode_huruf)
        r.lompat_jika(0x32, 2, 3, lanjut)
    r.lompat(tolak)
    r.tandai(lanjut)
    r.const_bilangan(3, 1)
    r.hitung(0x90, 1, 1, 3)
    r.lompat(awal)
    r.tandai(akhir)
    r.kembali()
    r.tandai(tolak)
    lempar(b, "Nama berkas tidak sah; pakai 1 sampai 64 "
              "huruf, angka, titik, strip, atau garis "
              "bawah, tanpa garis miring dan tanpa titik "
              "ganda.", reg=2)
    r.kembali()
    selesai(b, "periksaNamaBerkas$byte", 1)

    # berkasPribadi$byte(nama) -> File di folder pribadi
    b = bingkai_baru(2, 1, "teks")
    r = b.perakit
    nama = b.register_masukan[0]
    panggil(b, nama_kelas, "periksaNamaBerkas$byte",
            (KOSONG, [TEKS_JAVA]), [b.register_diri, nama])
    panggil(b, KONTEKS, "getFilesDir", (BERKAS, []),
            [b.register_diri], hasil=0, objek=True)
    r.buat_objek(1, p.indeks_tipe_dari(BERKAS))
    panggil(b, BERKAS, "<init>", (KOSONG, [BERKAS, TEKS_JAVA]),
            [1, 0, nama], opcode=0x70)
    r.kembali(1, objek=True)
    selesai(b, "berkasPribadi$byte", 1)

    # buatByte$byte(jumlah) -> byte nol semua
    b = bingkai_baru(2, 1, "byte")
    r = b.perakit
    jumlah = b.register_masukan[0]
    tolak = r.label_baru()
    r.const_bilangan(1, 0)
    r.lompat_jika(0x34, jumlah, 1, tolak)
    r.const_bilangan(1, batas_byte)
    r.lompat_jika(0x36, jumlah, 1, tolak)
    r.buat_larik(0, jumlah, p.indeks_tipe_dari(LARIK_BYTE))
    r.kembali(0, objek=True)
    r.tandai(tolak)
    lempar(b, "Jumlah byte tidak sah; pakai 0 sampai "
              "67108864.")
    r.const_bilangan(1, 0)
    r.buat_larik(0, 1, p.indeks_tipe_dari(LARIK_BYTE))
    r.kembali(0, objek=True)
    selesai(b, "buatByte$byte", 1)

    # ambilByte$byte(byte, posisi) -> angka 0..255
    b = bingkai_baru(2, 2, "angka")
    r = b.perakit
    larik, posisi = b.register_masukan
    tolak = r.label_baru()
    r.panjang_larik(0, larik)
    r.const_bilangan(1, 1)
    r.lompat_jika(0x34, posisi, 1, tolak)
    r.lompat_jika(0x36, posisi, 0, tolak)
    r.hitung(0x91, 1, posisi, 1)
    r.ambil_larik_byte(1, larik, 1)
    r.const_bilangan(0, 255)
    r.hitung(0x95, 1, 1, 0)
    r.kembali(1)
    r.tandai(tolak)
    lempar(b, "Nomor byte di luar isi.")
    r.const_bilangan(1, 0)
    r.kembali(1)
    selesai(b, "ambilByte$byte", 2)

    # ubahByte$byte(byte, posisi, nilai)
    b = bingkai_baru(2, 3, "kosong")
    r = b.perakit
    larik, posisi, nilai = b.register_masukan
    tolak_nomor = r.label_baru()
    tolak_nilai = r.label_baru()
    r.const_bilangan(0, 0)
    r.lompat_jika(0x34, nilai, 0, tolak_nilai)
    r.const_bilangan(0, 255)
    r.lompat_jika(0x36, nilai, 0, tolak_nilai)
    r.panjang_larik(0, larik)
    r.const_bilangan(1, 1)
    r.lompat_jika(0x34, posisi, 1, tolak_nomor)
    r.lompat_jika(0x36, posisi, 0, tolak_nomor)
    r.hitung(0x91, 1, posisi, 1)
    r.simpan_larik_byte(nilai, larik, 1)
    r.kembali()
    r.tandai(tolak_nilai)
    lempar(b, "Nilai byte harus 0 sampai 255.")
    r.kembali()
    r.tandai(tolak_nomor)
    lempar(b, "Nomor byte di luar isi.")
    r.kembali()
    selesai(b, "ubahByte$byte", 3)

    # gabungByte$byte(a, b) -> byte baru salinan keduanya
    b = bingkai_baru(4, 2, "byte")
    r = b.perakit
    larik_a, larik_b = b.register_masukan
    tolak = r.label_baru()
    r.panjang_larik(1, larik_a)
    r.panjang_larik(2, larik_b)
    r.hitung(0x90, 3, 1, 2)
    r.const_bilangan(0, 0)
    r.lompat_jika(0x34, 3, 0, tolak)
    r.const_bilangan(0, batas_byte)
    r.lompat_jika(0x36, 3, 0, tolak)
    r.buat_larik(0, 3, p.indeks_tipe_dari(LARIK_BYTE))
    nol = b.sementara(0)
    r.const_bilangan(nol, 0)
    panggil(b, SISTEM, "arraycopy",
            (KOSONG, [OBJEK, BILANGAN, OBJEK, BILANGAN,
                      BILANGAN]),
            [larik_a, nol, 0, nol, 1], opcode=0x71)
    panggil(b, SISTEM, "arraycopy",
            (KOSONG, [OBJEK, BILANGAN, OBJEK, BILANGAN,
                      BILANGAN]),
            [larik_b, nol, 0, 1, 2], opcode=0x71)
    r.kembali(0, objek=True)
    r.tandai(tolak)
    lempar(b, "Byte terlalu besar untuk digabung.")
    r.const_bilangan(1, 0)
    r.buat_larik(0, 1, p.indeks_tipe_dari(LARIK_BYTE))
    r.kembali(0, objek=True)
    selesai(b, "gabungByte$byte", 2)

    # potongByte$byte(byte, awal, akhir) nomor mulai 1,
    # akhir ikut diambil, hasil salinan baru.
    b = bingkai_baru(2, 3, "byte")
    r = b.perakit
    larik, awal_pot, akhir_pot = b.register_masukan
    tolak = r.label_baru()
    r.panjang_larik(0, larik)
    r.const_bilangan(1, 1)
    r.lompat_jika(0x34, awal_pot, 1, tolak)
    r.lompat_jika(0x36, akhir_pot, 0, tolak)
    r.lompat_jika(0x36, awal_pot, akhir_pot, tolak)
    r.hitung(0x91, 1, awal_pot, 1)
    panggil(b, LARIK_UTIL, "copyOfRange",
            (LARIK_BYTE, [LARIK_BYTE, BILANGAN, BILANGAN]),
            [larik, 1, akhir_pot], hasil=1, objek=True,
            opcode=0x71)
    r.kembali(1, objek=True)
    r.tandai(tolak)
    lempar(b, "Potongan byte di luar isi.")
    r.const_bilangan(0, 0)
    r.buat_larik(1, 0, p.indeks_tipe_dari(LARIK_BYTE))
    r.kembali(1, objek=True)
    selesai(b, "potongByte$byte", 3)

    # teksByte$byte(teks) -> byte UTF-8
    b = bingkai_baru(2, 1, "byte")
    r = b.perakit
    label_akhir_coba = r.label_baru()
    label_penangkap = r.label_baru()
    label_selesai = r.label_baru()
    awal_coba = r.letak
    r.const_teks(1, p.indeks_string_dari("UTF-8"))
    panggil(b, TEKS_JAVA, "getBytes", (LARIK_BYTE, [TEKS_JAVA]),
            [b.register_masukan[0], 1], hasil=0, objek=True)
    r.tandai(label_akhir_coba)
    r.coba.append((awal_coba, label_akhir_coba, label_penangkap))
    r.lompat(label_selesai)
    r.tandai(label_penangkap)
    r.pindah_pengecualian(1)
    lempar(b, "Teks gagal diubah menjadi byte.")
    r.const_bilangan(1, 0)
    r.buat_larik(0, 1, p.indeks_tipe_dari(LARIK_BYTE))
    r.tandai(label_selesai)
    r.kembali(0, objek=True)
    selesai(b, "teksByte$byte", 1)

    # byteTeks$byte(byte) -> teks UTF-8
    b = bingkai_baru(2, 1, "teks")
    r = b.perakit
    label_akhir_coba = r.label_baru()
    label_penangkap = r.label_baru()
    label_selesai = r.label_baru()
    awal_coba = r.letak
    r.buat_objek(0, p.indeks_tipe_dari(TEKS_JAVA))
    r.const_teks(1, p.indeks_string_dari("UTF-8"))
    panggil(b, TEKS_JAVA, "<init>",
            (KOSONG, [LARIK_BYTE, TEKS_JAVA]),
            [0, b.register_masukan[0], 1], opcode=0x70)
    r.tandai(label_akhir_coba)
    r.coba.append((awal_coba, label_akhir_coba, label_penangkap))
    r.lompat(label_selesai)
    r.tandai(label_penangkap)
    r.pindah_pengecualian(1)
    lempar(b, "Byte gagal diubah menjadi teks.")
    r.const_teks(0, p.indeks_string_dari(""))
    r.tandai(label_selesai)
    r.kembali(0, objek=True)
    selesai(b, "byteTeks$byte", 1)

    # ringkasan$byte(byte, algoritma) -> teks heks kecil
    b = bingkai_baru(5, 2, "teks")
    r = b.perakit
    larik, algoritma = b.register_masukan
    label_akhir_coba = r.label_baru()
    label_penangkap = r.label_baru()
    label_lanjut = r.label_baru()
    awal_coba = r.letak
    panggil(b, RINGKASAN_PESAN, "getInstance",
            (RINGKASAN_PESAN, [TEKS_JAVA]), [algoritma],
            hasil=1, objek=True, opcode=0x71)
    panggil(b, RINGKASAN_PESAN, "digest",
            (LARIK_BYTE, [LARIK_BYTE]), [1, larik],
            hasil=1, objek=True)
    r.tandai(label_akhir_coba)
    r.coba.append((awal_coba, label_akhir_coba, label_penangkap))
    r.lompat(label_lanjut)
    r.tandai(label_penangkap)
    r.pindah_pengecualian(3)
    lempar(b, "Sidik byte gagal dibuat.", reg=3)
    r.const_teks(0, p.indeks_string_dari(""))
    r.kembali(0, objek=True)
    r.tandai(label_lanjut)
    r.buat_objek(0, p.indeks_tipe_dari(PEMBANGUN_TEKS))
    panggil(b, PEMBANGUN_TEKS, "<init>", (KOSONG, []), [0],
            opcode=0x70)
    r.const_bilangan(2, 0)
    awal = r.label_baru()
    akhir = r.label_baru()
    r.tandai(awal)
    r.panjang_larik(3, 1)
    r.lompat_jika(0x35, 2, 3, akhir)
    r.ambil_larik_byte(3, 1, 2)
    r.const_bilangan(4, 255)
    r.hitung(0x95, 3, 3, 4)
    tinggi = b.sementara(0)
    r.const_bilangan(4, 4)
    r.hitung(0x9A, tinggi, 3, 4)
    r.const_teks(4, p.indeks_string_dari("0123456789abcdef"))
    panggil(b, TEKS_JAVA, "charAt", ("C", [BILANGAN]),
            [4, tinggi], hasil=tinggi)
    panggil(b, PEMBANGUN_TEKS, "append",
            (PEMBANGUN_TEKS, ["C"]), [0, tinggi])
    r.const_bilangan(4, 15)
    r.hitung(0x95, 3, 3, 4)
    r.const_teks(4, p.indeks_string_dari("0123456789abcdef"))
    panggil(b, TEKS_JAVA, "charAt", ("C", [BILANGAN]),
            [4, 3], hasil=3)
    panggil(b, PEMBANGUN_TEKS, "append",
            (PEMBANGUN_TEKS, ["C"]), [0, 3])
    r.const_bilangan(4, 1)
    r.hitung(0x90, 2, 2, 4)
    r.lompat(awal)
    r.tandai(akhir)
    panggil(b, PEMBANGUN_TEKS, "toString", (TEKS_JAVA, []), [0],
            hasil=0, objek=True)
    r.kembali(0, objek=True)
    selesai(b, "ringkasan$byte", 2)

    # tulisBerkas$byte(nama, byte) -> benar, lewat sementara
    b = bingkai_baru(5, 2, "benarsalah")
    r = b.perakit
    nama, larik = b.register_masukan
    panggil(b, nama_kelas, "berkasPribadi$byte", (BERKAS,
            [TEKS_JAVA]), [b.register_diri, nama],
            hasil=0, objek=True)
    r.buat_objek(2, p.indeks_tipe_dari(PEMBANGUN_TEKS))
    panggil(b, PEMBANGUN_TEKS, "<init>", (KOSONG, []), [2],
            opcode=0x70)
    panggil(b, PEMBANGUN_TEKS, "append",
            (PEMBANGUN_TEKS, [TEKS_JAVA]), [2, nama])
    r.const_teks(3, p.indeks_string_dari(".sementara"))
    panggil(b, PEMBANGUN_TEKS, "append",
            (PEMBANGUN_TEKS, [TEKS_JAVA]), [2, 3])
    panggil(b, PEMBANGUN_TEKS, "toString", (TEKS_JAVA, []), [2],
            hasil=3, objek=True)
    panggil(b, KONTEKS, "getFilesDir", (BERKAS, []),
            [b.register_diri], hasil=4, objek=True)
    r.buat_objek(1, p.indeks_tipe_dari(BERKAS))
    panggil(b, BERKAS, "<init>", (KOSONG, [BERKAS, TEKS_JAVA]),
            [1, 4, 3], opcode=0x70)
    label_akhir_coba = r.label_baru()
    label_penangkap = r.label_baru()
    label_ganti = r.label_baru()
    awal_coba = r.letak
    r.buat_objek(2, p.indeks_tipe_dari(ALIRAN_BERKAS_KELUAR))
    panggil(b, ALIRAN_BERKAS_KELUAR, "<init>",
            (KOSONG, [BERKAS]), [2, 1], opcode=0x70)
    panggil(b, ALIRAN_KELUAR, "write", (KOSONG, [LARIK_BYTE]),
            [2, larik])
    panggil(b, ALIRAN_KELUAR, "flush", (KOSONG, []), [2])
    panggil(b, ALIRAN_KELUAR, "close", (KOSONG, []), [2])
    r.tandai(label_akhir_coba)
    r.coba.append((awal_coba, label_akhir_coba, label_penangkap))
    r.lompat(label_ganti)
    r.tandai(label_penangkap)
    r.pindah_pengecualian(2)
    panggil(b, BERKAS, "delete", (BENAR_SALAH, []), [1],
            hasil=2)
    lempar_dengan_nama(b, "Berkas gagal ditulis: ", nama, 2, 3)
    r.tandai(label_ganti)
    berhasil = r.label_baru()
    panggil(b, BERKAS, "renameTo", (BENAR_SALAH, [BERKAS]),
            [1, 0], hasil=2)
    r.lompat_jika_nol(0x39, 2, berhasil)
    panggil(b, BERKAS, "delete", (BENAR_SALAH, []), [0],
            hasil=2)
    panggil(b, BERKAS, "renameTo", (BENAR_SALAH, [BERKAS]),
            [1, 0], hasil=2)
    r.lompat_jika_nol(0x39, 2, berhasil)
    panggil(b, BERKAS, "delete", (BENAR_SALAH, []), [1],
            hasil=2)
    lempar_dengan_nama(b, "Berkas gagal ditulis: ", nama, 2, 3)
    r.tandai(berhasil)
    r.const_bilangan(2, 1)
    r.kembali(2)
    selesai(b, "tulisBerkas$byte", 2)

    # bacaBerkas$byte(nama) -> byte utuh, batas sama
    b = bingkai_baru(5, 1, "byte")
    r = b.perakit
    nama = b.register_masukan[0]
    panggil(b, nama_kelas, "berkasPribadi$byte", (BERKAS,
            [TEKS_JAVA]), [b.register_diri, nama],
            hasil=0, objek=True)
    panggil(b, BERKAS, "exists", (BENAR_SALAH, []), [0],
            hasil=4)
    ada = r.label_baru()
    r.lompat_jika_nol(0x39, 4, ada)
    lempar_dengan_nama(b, "Berkas tidak ada: ", nama, 2, 3)
    r.tandai(ada)
    label_akhir_coba = r.label_baru()
    label_penangkap = r.label_baru()
    label_tutup = r.label_baru()
    label_besar = r.label_baru()
    awal_coba = r.letak
    r.buat_objek(1, p.indeks_tipe_dari(ALIRAN_BERKAS_MASUK))
    panggil(b, ALIRAN_BERKAS_MASUK, "<init>",
            (KOSONG, [BERKAS]), [1, 0], opcode=0x70)
    r.buat_objek(2, p.indeks_tipe_dari(PENAMPUNG_BYTE))
    panggil(b, PENAMPUNG_BYTE, "<init>", (KOSONG, []), [2],
            opcode=0x70)
    r.const_bilangan(4, 8192)
    r.buat_larik(3, 4, p.indeks_tipe_dari(LARIK_BYTE))
    nol = b.sementara(0)
    ukuran = b.sementara(1)
    awal = r.label_baru()
    r.tandai(awal)
    panggil(b, ALIRAN_MASUK, "read", (BILANGAN, [LARIK_BYTE]),
            [1, 3], hasil=4)
    r.const_bilangan(nol, 0)
    r.lompat_jika(0x34, 4, nol, label_tutup)
    panggil(b, PENAMPUNG_BYTE, "write",
            (KOSONG, [LARIK_BYTE, BILANGAN, BILANGAN]),
            [2, 3, nol, 4])
    panggil(b, PENAMPUNG_BYTE, "size", (BILANGAN, []), [2],
            hasil=ukuran)
    r.const_bilangan(nol, batas_byte)
    r.lompat_jika(0x36, ukuran, nol, label_besar)
    r.lompat(awal)
    r.tandai(label_akhir_coba)
    r.coba.append((awal_coba, label_akhir_coba, label_penangkap))
    r.lompat(label_tutup)
    r.tandai(label_penangkap)
    r.pindah_pengecualian(4)
    lempar_dengan_nama(b, "Berkas gagal dibaca: ", nama, 2, 3)
    r.const_bilangan(4, 0)
    r.buat_larik(0, 4, p.indeks_tipe_dari(LARIK_BYTE))
    r.kembali(0, objek=True)
    r.tandai(label_besar)
    panggil(b, ALIRAN_MASUK, "close", (KOSONG, []), [1])
    lempar_dengan_nama(b, "Berkas terlalu besar: ", nama, 2, 3)
    r.const_bilangan(4, 0)
    r.buat_larik(0, 4, p.indeks_tipe_dari(LARIK_BYTE))
    r.kembali(0, objek=True)
    r.tandai(label_tutup)
    panggil(b, ALIRAN_MASUK, "close", (KOSONG, []), [1])
    panggil(b, PENAMPUNG_BYTE, "toByteArray", (LARIK_BYTE, []),
            [2], hasil=0, objek=True)
    r.kembali(0, objek=True)
    selesai(b, "bacaBerkas$byte", 1)

    # adaBerkas$byte dan hapusBerkas$byte
    for nama_pembantu, metode_berkas in (
            ("adaBerkas$byte", "exists"),
            ("hapusBerkas$byte", "delete")):
        b = bingkai_baru(2, 1, "benarsalah")
        r = b.perakit
        panggil(b, nama_kelas, "berkasPribadi$byte",
                (BERKAS, [TEKS_JAVA]),
                [b.register_diri, b.register_masukan[0]],
                hasil=0, objek=True)
        panggil(b, BERKAS, metode_berkas, (BENAR_SALAH, []),
                [0], hasil=1)
        r.kembali(1)
        selesai(b, nama_pembantu, 1)

    # simpanTeksAtomik$byte(nama, teks): tulis berkas teks
    # UTF-8 lewat sementara lalu ganti nama (tulisBerkas).
    b = bingkai_baru(2, 2, "benarsalah")
    r = b.perakit
    nama, isi = b.register_masukan
    panggil(b, nama_kelas, "teksByte$byte",
            (LARIK_BYTE, [TEKS_JAVA]), [b.register_diri, isi],
            hasil=0, objek=True)
    panggil(b, nama_kelas, "tulisBerkas$byte",
            (BENAR_SALAH, [TEKS_JAVA, LARIK_BYTE]),
            [b.register_diri, nama, 0], hasil=1)
    r.kembali(1)
    selesai(b, "simpanTeksAtomik$byte", 2)

    # bacaTeks$byte(nama): baca berkas teks UTF-8 utuh.
    b = bingkai_baru(2, 1, "teks")
    r = b.perakit
    panggil(b, nama_kelas, "bacaBerkas$byte",
            (LARIK_BYTE, [TEKS_JAVA]),
            [b.register_diri, b.register_masukan[0]],
            hasil=0, objek=True)
    panggil(b, nama_kelas, "byteTeks$byte",
            (TEKS_JAVA, [LARIK_BYTE]), [b.register_diri, 0],
            hasil=1, objek=True)
    r.kembali(1, objek=True)
    selesai(b, "bacaTeks$byte", 1)

    if penyusun.ada_tanda_katalog:
        # periksaTandaKatalog$byte(isi, tanda, kunci):
        # Base64, KeyFactory RSA + X509, Signature
        # SHA256withRSA atas byte UTF-8 isi; rusak
        # apa pun kembali salah, tidak crash.
        b = bingkai_baru(5, 3, "benarsalah")
        r = b.perakit
        isi, tanda, kunci = b.register_masukan
        label_akhir_coba = r.label_baru()
        label_penangkap = r.label_baru()
        label_selesai = r.label_baru()
        awal_coba = r.letak
        panggil(b, BASE64_JAVA, "getDecoder",
                (PENGURAI_BASE64, []), [], hasil=0,
                objek=True, opcode=0x71)
        panggil(b, PENGURAI_BASE64, "decode",
                (LARIK_BYTE, [TEKS_JAVA]), [0, tanda],
                hasil=1, objek=True)
        panggil(b, PENGURAI_BASE64, "decode",
                (LARIK_BYTE, [TEKS_JAVA]), [0, kunci],
                hasil=2, objek=True)
        r.buat_objek(3, p.indeks_tipe_dari(SPESIFIKASI_X509))
        panggil(b, SPESIFIKASI_X509, "<init>",
                (KOSONG, [LARIK_BYTE]), [3, 2], opcode=0x70)
        r.const_teks(0, p.indeks_string_dari("RSA"))
        panggil(b, PABRIK_KUNCI, "getInstance",
                (PABRIK_KUNCI, [TEKS_JAVA]), [0], hasil=0,
                objek=True, opcode=0x71)
        panggil(b, PABRIK_KUNCI, "generatePublic",
                (KUNCI_UMUM, [SPESIFIKASI_KUNCI]), [0, 3],
                hasil=3, objek=True)
        r.const_teks(0, p.indeks_string_dari("SHA256withRSA"))
        panggil(b, TANDA_TANGAN, "getInstance",
                (TANDA_TANGAN, [TEKS_JAVA]), [0], hasil=0,
                objek=True, opcode=0x71)
        panggil(b, TANDA_TANGAN, "initVerify",
                (KOSONG, [KUNCI_UMUM]), [0, 3])
        r.const_teks(2, p.indeks_string_dari("UTF-8"))
        panggil(b, TEKS_JAVA, "getBytes",
                (LARIK_BYTE, [TEKS_JAVA]), [isi, 2],
                hasil=4, objek=True)
        panggil(b, TANDA_TANGAN, "update",
                (KOSONG, [LARIK_BYTE]), [0, 4])
        panggil(b, TANDA_TANGAN, "verify",
                (BENAR_SALAH, [LARIK_BYTE]), [0, 1], hasil=0)
        r.tandai(label_akhir_coba)
        r.coba.append((awal_coba, label_akhir_coba,
                       label_penangkap))
        r.lompat(label_selesai)
        r.tandai(label_penangkap)
        r.pindah_pengecualian(0)
        r.const_bilangan(0, 0)
        r.tandai(label_selesai)
        r.kembali(0)
        selesai(b, "periksaTandaKatalog$byte", 3)

    if penyusun.ada_simpan_data:
        # daftarBerkas$byte() -> daftar teks nama berkas
        # internal terurut, tanpa path, tanpa berkas
        # sementara atomik, hanya berkas sungguhan.
        b = bingkai_baru(6, 0, "daftarteks")
        r = b.perakit
        s0 = b.sementara(0)
        s1 = b.sementara(1)
        s2 = b.sementara(2)
        label_akhir_coba = r.label_baru()
        label_penangkap = r.label_baru()
        label_selesai = r.label_baru()
        label_kembali = r.label_baru()
        label_gelung = r.label_baru()
        label_lanjut = r.label_baru()
        awal_coba = r.letak
        r.buat_objek(0, p.indeks_tipe_dari(DAFTAR_JAVA))
        panggil(b, DAFTAR_JAVA, "<init>", (KOSONG, []), [0],
                opcode=0x70)
        panggil(b, KONTEKS, "getFilesDir", (BERKAS, []),
                [b.register_diri], hasil=1, objek=True)
        panggil(b, BERKAS, "list", ("[Ljava/lang/String;", []),
                [1], hasil=2, objek=True)
        r.lompat_jika_nol(0x38, 2, label_selesai)
        panggil(b, LARIK_UTIL, "sort",
                (KOSONG, ["[Ljava/lang/Object;"]), [2],
                opcode=0x71)
        r.const_bilangan(3, 0)
        r.panjang_larik(4, 2)
        r.tandai(label_gelung)
        r.lompat_jika(0x35, 3, 4, label_selesai)
        r.ambil_larik_objek(5, 2, 3)
        r.const_teks(s0, p.indeks_string_dari(".sementara"))
        panggil(b, TEKS_JAVA, "endsWith",
                (BENAR_SALAH, [TEKS_JAVA]), [5, s0], hasil=s0)
        r.lompat_jika_nol(0x39, s0, label_lanjut)
        r.buat_objek(s1, p.indeks_tipe_dari(BERKAS))
        panggil(b, BERKAS, "<init>",
                (KOSONG, [BERKAS, TEKS_JAVA]), [s1, 1, 5],
                opcode=0x70)
        panggil(b, BERKAS, "isFile", (BENAR_SALAH, []), [s1],
                hasil=s0)
        r.lompat_jika_nol(0x38, s0, label_lanjut)
        panggil(b, DAFTAR_JAVA, "add", (BENAR_SALAH, [OBJEK]),
                [0, 5], hasil=s0)
        r.tandai(label_lanjut)
        r.const_bilangan(s0, 1)
        r.hitung(0x90, 3, 3, s0)
        r.lompat(label_gelung)
        r.tandai(label_selesai)
        r.tandai(label_akhir_coba)
        r.coba.append((awal_coba, label_akhir_coba,
                       label_penangkap))
        r.lompat(label_kembali)
        r.tandai(label_penangkap)
        r.pindah_pengecualian(s2)
        r.buat_objek(0, p.indeks_tipe_dari(DAFTAR_JAVA))
        panggil(b, DAFTAR_JAVA, "<init>", (KOSONG, []), [0],
                opcode=0x70)
        r.tandai(label_kembali)
        r.kembali(0, objek=True)
        selesai(b, "daftarBerkas$byte", 0, outs=3)

        # simpanAngka$byte(nama, nilai): periksa nama, angka
        # jadi teks, simpan atomik; gagal kembali salah.
        b = bingkai_baru(3, 2, "benarsalah")
        r = b.perakit
        nama, nilai = b.register_masukan
        label_akhir_coba = r.label_baru()
        label_penangkap = r.label_baru()
        label_selesai = r.label_baru()
        awal_coba = r.letak
        panggil(b, nama_kelas, "periksaNamaBerkas$byte",
                (KOSONG, [TEKS_JAVA]), [b.register_diri, nama])
        panggil(b, BILANGAN_JAVA, "toString",
                (TEKS_JAVA, [BILANGAN]), [nilai], hasil=0,
                objek=True, opcode=0x71)
        panggil(b, nama_kelas, "simpanTeksAtomik$byte",
                (BENAR_SALAH, [TEKS_JAVA, TEKS_JAVA]),
                [b.register_diri, nama, 0], hasil=1)
        r.tandai(label_akhir_coba)
        r.coba.append((awal_coba, label_akhir_coba,
                       label_penangkap))
        r.lompat(label_selesai)
        r.tandai(label_penangkap)
        r.pindah_pengecualian(2)
        r.const_bilangan(1, 0)
        r.tandai(label_selesai)
        r.kembali(1)
        selesai(b, "simpanAngka$byte", 2)

        # bacaAngka$byte(nama, bawaan): angka bertanda; belum
        # ada, rusak, atau nama tidak sah kembali bawaan.
        b = bingkai_baru(3, 2, "angka")
        r = b.perakit
        nama, bawaan = b.register_masukan
        label_akhir_coba = r.label_baru()
        label_penangkap = r.label_baru()
        label_selesai = r.label_baru()
        label_bawaan = r.label_baru()
        awal_coba = r.letak
        panggil(b, nama_kelas, "periksaNamaBerkas$byte",
                (KOSONG, [TEKS_JAVA]), [b.register_diri, nama])
        panggil(b, nama_kelas, "adaBerkas$byte",
                (BENAR_SALAH, [TEKS_JAVA]),
                [b.register_diri, nama], hasil=0)
        r.lompat_jika_nol(0x38, 0, label_bawaan)
        panggil(b, nama_kelas, "bacaTeks$byte",
                (TEKS_JAVA, [TEKS_JAVA]),
                [b.register_diri, nama], hasil=1, objek=True)
        panggil(b, TEKS_JAVA, "trim", (TEKS_JAVA, []), [1],
                hasil=1, objek=True)
        panggil(b, BILANGAN_JAVA, "parseInt",
                (BILANGAN, [TEKS_JAVA]), [1], hasil=0,
                opcode=0x71)
        r.lompat(label_selesai)
        r.tandai(label_bawaan)
        r.pindah(0, bawaan)
        r.tandai(label_akhir_coba)
        r.coba.append((awal_coba, label_akhir_coba,
                       label_penangkap))
        r.lompat(label_selesai)
        r.tandai(label_penangkap)
        r.pindah_pengecualian(2)
        r.pindah(0, bawaan)
        r.tandai(label_selesai)
        r.kembali(0)
        selesai(b, "bacaAngka$byte", 2)

        # simpanBenar$byte(nama, nilai): isi teks benar/salah.
        b = bingkai_baru(3, 2, "benarsalah")
        r = b.perakit
        nama, nilai = b.register_masukan
        label_akhir_coba = r.label_baru()
        label_penangkap = r.label_baru()
        label_selesai = r.label_baru()
        label_salah = r.label_baru()
        label_simpan = r.label_baru()
        awal_coba = r.letak
        panggil(b, nama_kelas, "periksaNamaBerkas$byte",
                (KOSONG, [TEKS_JAVA]), [b.register_diri, nama])
        r.lompat_jika_nol(0x38, nilai, label_salah)
        r.const_teks(0, p.indeks_string_dari("benar"))
        r.lompat(label_simpan)
        r.tandai(label_salah)
        r.const_teks(0, p.indeks_string_dari("salah"))
        r.tandai(label_simpan)
        panggil(b, nama_kelas, "simpanTeksAtomik$byte",
                (BENAR_SALAH, [TEKS_JAVA, TEKS_JAVA]),
                [b.register_diri, nama, 0], hasil=1)
        r.tandai(label_akhir_coba)
        r.coba.append((awal_coba, label_akhir_coba,
                       label_penangkap))
        r.lompat(label_selesai)
        r.tandai(label_penangkap)
        r.pindah_pengecualian(2)
        r.const_bilangan(1, 0)
        r.tandai(label_selesai)
        r.kembali(1)
        selesai(b, "simpanBenar$byte", 2)

        # bacaBenar$byte(nama, bawaan): isi selain benar atau
        # salah, belum ada, nama tidak sah kembali bawaan.
        b = bingkai_baru(4, 2, "benarsalah")
        r = b.perakit
        nama, bawaan = b.register_masukan
        label_akhir_coba = r.label_baru()
        label_penangkap = r.label_baru()
        label_selesai = r.label_baru()
        label_bawaan = r.label_baru()
        label_cek_salah = r.label_baru()
        awal_coba = r.letak
        panggil(b, nama_kelas, "periksaNamaBerkas$byte",
                (KOSONG, [TEKS_JAVA]), [b.register_diri, nama])
        panggil(b, nama_kelas, "adaBerkas$byte",
                (BENAR_SALAH, [TEKS_JAVA]),
                [b.register_diri, nama], hasil=0)
        r.lompat_jika_nol(0x38, 0, label_bawaan)
        panggil(b, nama_kelas, "bacaTeks$byte",
                (TEKS_JAVA, [TEKS_JAVA]),
                [b.register_diri, nama], hasil=1, objek=True)
        panggil(b, TEKS_JAVA, "trim", (TEKS_JAVA, []), [1],
                hasil=1, objek=True)
        r.const_teks(2, p.indeks_string_dari("benar"))
        panggil(b, TEKS_JAVA, "equals", (BENAR_SALAH, [OBJEK]),
                [1, 2], hasil=0)
        r.lompat_jika_nol(0x38, 0, label_cek_salah)
        r.const_bilangan(0, 1)
        r.lompat(label_selesai)
        r.tandai(label_cek_salah)
        r.const_teks(2, p.indeks_string_dari("salah"))
        panggil(b, TEKS_JAVA, "equals", (BENAR_SALAH, [OBJEK]),
                [1, 2], hasil=0)
        r.lompat_jika_nol(0x38, 0, label_bawaan)
        r.const_bilangan(0, 0)
        r.lompat(label_selesai)
        r.tandai(label_bawaan)
        r.pindah(0, bawaan)
        r.tandai(label_akhir_coba)
        r.coba.append((awal_coba, label_akhir_coba,
                       label_penangkap))
        r.lompat(label_selesai)
        r.tandai(label_penangkap)
        r.pindah_pengecualian(3)
        r.pindah(0, bawaan)
        r.tandai(label_selesai)
        r.kembali(0)
        selesai(b, "bacaBenar$byte", 2)


def buat_dex_program(program, paket_kelas="id/pla/hasil",
                     layanan_server=False):
    penyusun = Penyusun(program, paket_kelas,
                        layanan_server=layanan_server)
    penyusun.siapkan()
    penyusun.daftarkan()
    if (program.ada_izin_berbahaya
            or program.ada_layanan_server_kepala
            or penyusun.ada_daftar_butir
            or penyusun.ada_ikon_fg
            or len(penyusun.penulis.kelas) > 1
            or (layanan_server and program.izin)):
        # Definisi kelas DEX wajib terurut menurut indeks
        # tipe (deskriptor); cermin asal mendaftarkan
        # LayarUtama sebelum LayananServer/IkonNusantara
        # sehingga tabelnya tidak terurut dan ditolak
        # verifikator. Program izin berbahaya/layanan
        # diurutkan di sini; program lain termasuk badan
        # gabungan3 berizin internet saja byte lama persis.
        penyusun.penulis.kelas.sort(key=lambda kelas: kelas.nama)
    return penyusun.penulis.tulis(
        lambda penulis: _isi_kode(penyusun))


def buat_dex(judul_layar, unsur, paket_kelas="id/pla/hasil",
             layanan_server=False):
    program = Program()
    program.judul_layar = judul_layar
    program.layar = [{"judul": judul_layar, "unsur": []}]
    program.unsur = [{"jenis": jenis, "teks": teks, "nama": None,
                      "ketuk": None, "keterangan": None, "nomor": 0,
                      "animasi": None}
                     for jenis, teks in unsur]
    program.layar[0]["unsur"] = program.unsur
    return buat_dex_program(program, paket_kelas,
                            layanan_server=layanan_server)




# ---- Format gabungan: manifes berujukan + arsc + ikon ----
# Meniru byte penulis mf/sd umum5 gabungan (mfKumpulkanUmum,
# mfBuatManifesUmum, sdBuatArsc, sdBuatIkon) supaya manifes,
# resources.arsc, dan ikon cermin sama byte dengan umum5 untuk
# identitas yang sama, kecuali nama activity: umum5 menulis
# id.pla.bahasa.Layar<NamaLayar> (kelas per layar), cermin satu
# kelas <paket>.LayarUtama untuk semua layar, jadi nama itu
# yang ditulis supaya activity benar-benar ada di DEX cermin.

_RUANG_NAMA_ANDROID = "http://schemas.android.com/apk/res/android"

_NOMOR_ATRIBUT_GABUNGAN = {
    "theme": 0x01010000,
    "label": 0x01010001,
    "icon": 0x01010002,
    "name": 0x01010003,
    "exported": 0x01010010,
    "minSdkVersion": 0x0101020C,
    "versionCode": 0x0101021B,
    "versionName": 0x0101021C,
    "targetSdkVersion": 0x01010270,
    "allowBackup": 0x01010280,
    "required": 0x0101028E,
    "windowSoftInputMode": 0x0101022B,
    "supportsRtl": 0x010103AF,
    "usesCleartextTraffic": 0x010104EC,
    "foregroundServiceType": 0x01010599,
    "maxSdkVersion": 0x01010271,
}


def _panjang_kolam(nilai):
    # mfTulisPanjang: satu byte di bawah 128, dua byte di atas.
    if nilai < 128:
        return bytes([nilai])
    return bytes([0x80 | (nilai >> 8), nilai & 0xFF])


def _potongan_biner(jenis, kepala, isi):
    # mfPotongan: kepala 8 byte, bantalan nol ke kelipatan 4.
    ukuran = 8 + len(isi)
    sisa = (-ukuran) % 4
    return (struct.pack("<HHI", jenis, kepala, ukuran + sisa)
            + isi + b"\x00" * sisa)


def _kolam_string_gabungan(daftar, huruf):
    # Kolam string UTF-8. huruf=True: panjang pertama jumlah
    # huruf (sdKolamString/sdJumlahHuruf, untuk arsc/ikon);
    # huruf=False: panjang pertama panjang byte juga
    # (mfKolamString umum5, untuk manifes). Keduanya disengaja
    # persis umum5 supaya byte sama, termasuk nama non-ASCII.
    data = bytearray()
    letak = []
    for teks in daftar:
        letak.append(len(data))
        mentah = teks.encode("utf-8")
        pertama = len(teks) if huruf else len(mentah)
        data += _panjang_kolam(pertama)
        data += _panjang_kolam(len(mentah))
        data += mentah + b"\x00"
    isi = struct.pack("<IIIII", len(daftar), 0, 0x100,
                      28 + 4 * len(daftar), 0)
    isi += b"".join(struct.pack("<I", x) for x in letak)
    isi += bytes(data)
    return _potongan_biner(1, 28, isi)


def _buat_arsc_gabungan(nama_aplikasi, paket):
    # sdBuatArsc: satu paket 0x7f, string app_name, gaya
    # Theme.Nusantara terang/malam, drawable ic_launcher.
    mentah_nama = nama_aplikasi.encode("utf-8")
    if not mentah_nama:
        raise ValueError("nama aplikasi kosong")
    if len(nama_aplikasi) > 32767 or len(mentah_nama) > 32767:
        raise ValueError("nama aplikasi terlalu panjang")
    mentah_paket = paket.encode("utf-8")
    if not mentah_paket or len(mentah_paket) > 127 or \
            any(b < 33 or b > 126 for b in mentah_paket):
        # sdPaketSah umum5: paket arsc paling banyak 127 byte
        # tercetak; kepala paket boleh sampai 255 huruf, jadi
        # paket sangat panjang gagal terang di sini juga.
        raise ValueError("paket sumber daya tidak sah")

    def entri_sederhana(kunci, jenis, data):
        return struct.pack("<HHIHBBI", 8, 0, kunci, 8, 0,
                           jenis, data)

    def entri_gaya(kunci, induk, warna, terang):
        hasil = struct.pack("<HHIII", 16, 1, kunci, induk, 3)
        for nama_atr, jenis, data in (
                (16842836, 28, warna), (16843857, 28, warna),
                (16844000, 18, terang)):
            hasil += struct.pack("<IHBBI", nama_atr, 8, 0,
                                 jenis, data)
        return hasil

    def pot_jenis(id_jenis, malam, entri):
        isi = bytearray(80)
        isi[0] = id_jenis
        struct.pack_into("<I", isi, 4, 1)
        struct.pack_into("<I", isi, 8, 88)
        struct.pack_into("<I", isi, 12, 64)
        if malam:
            isi[41] = 32
        return _potongan_biner(513, 84, bytes(isi) + entri)

    def pot_spes(id_jenis):
        isi = bytearray(12)
        isi[0] = id_jenis
        struct.pack_into("<I", isi, 4, 1)
        return _potongan_biner(514, 16, bytes(isi))

    kolam_jenis = _kolam_string_gabungan(
        ["string", "style", "drawable"], True)
    kolam_kunci = _kolam_string_gabungan(
        ["app_name", "Theme.Nusantara", "ic_launcher"], True)
    isi_paket = bytearray(280)
    struct.pack_into("<I", isi_paket, 0, 127)
    nama_utf16 = paket.encode("utf-16-le")
    isi_paket[4:4 + len(nama_utf16)] = nama_utf16
    struct.pack_into("<I", isi_paket, 260, 288)
    struct.pack_into("<I", isi_paket, 264, 3)
    struct.pack_into("<I", isi_paket, 268,
                     288 + len(kolam_jenis))
    struct.pack_into("<I", isi_paket, 272, 3)
    badan = kolam_jenis + kolam_kunci
    badan += pot_spes(1) + pot_jenis(
        1, 0, entri_sederhana(0, 3, 0))
    badan += pot_spes(2)
    badan += pot_jenis(2, 0, entri_gaya(
        1, 16974401, 0xFFF7FAF5, 0xFFFFFFFF))
    badan += pot_jenis(2, 1, entri_gaya(
        1, 16974382, 0xFF101410, 0))
    badan += pot_spes(3) + pot_jenis(
        3, 0, entri_sederhana(2, 3, 1))
    potong_paket = _potongan_biner(
        512, 288, bytes(isi_paket) + badan)
    isi = _kolam_string_gabungan(
        [nama_aplikasi, "res/drawable/ic_launcher.xml"],
        True) + potong_paket
    return struct.pack("<HHII", 2, 12, 12 + len(isi), 1) + isi


def _buat_ikon_gabungan():
    # sdBuatIkon gabungan-akhir: vektor 108dp kotak hijau
    # garis putih ujung/sambungan bulat cap/join round=1,
    # ikon 884 byte sama persis jalur E.
    ruang = _RUANG_NAMA_ANDROID
    strings = ["vector", "android", ruang, "width", "height",
               "viewportWidth", "viewportHeight", "path",
               "fillColor", "pathData", "M0,0h108v108h-108z",
               "strokeColor", "strokeWidth",
               "M28,30 L48,54 L28,78 M56,78 L82,78",
               "strokeLineCap", "strokeLineJoin"]
    nomor = {"width": 16843097, "height": 16843093,
             "viewportWidth": 16843778,
             "viewportHeight": 16843779,
             "fillColor": 16843780, "pathData": 16843781,
             "strokeColor": 16843782, "strokeWidth": 16843783,
             "strokeLineCap": 16843787,
             "strokeLineJoin": 16843788}

    def idx(s):
        return strings.index(s)

    def atribut(nama, jenis, data, mentah=0xFFFFFFFF):
        return struct.pack("<IIIHBBI", idx(ruang), idx(nama),
                           mentah, 8, 0, jenis, data)

    def awal(nama, atribut_byte):
        isi = struct.pack("<IIIIHHHHHH", 1, 0xFFFFFFFF,
                          0xFFFFFFFF, idx(nama), 20, 20,
                          len(atribut_byte) // 20, 0, 0, 0)
        return _potongan_biner(258, 16, isi + atribut_byte)

    def akhir(nama):
        return _potongan_biner(259, 16, struct.pack(
            "<IIII", 1, 0xFFFFFFFF, 0xFFFFFFFF, idx(nama)))

    def ruang_nama(jenis):
        return _potongan_biner(jenis, 16, struct.pack(
            "<IIII", 1, 0xFFFFFFFF, idx("android"), idx(ruang)))

    peta = _potongan_biner(384, 8, b"".join(
        struct.pack("<I", nomor.get(s, 0)) for s in strings))
    isi = _kolam_string_gabungan(strings, True) + peta
    isi += ruang_nama(256)
    isi += awal("vector",
                atribut("width", 5, 27649)
                + atribut("height", 5, 27649)
                + atribut("viewportWidth", 4, 1121452032)
                + atribut("viewportHeight", 4, 1121452032))
    isi += awal("path",
                atribut("fillColor", 28, 0xFF2E7D32)
                + atribut("pathData", 3,
                          idx("M0,0h108v108h-108z"),
                          idx("M0,0h108v108h-108z")))
    isi += akhir("path")
    isi += awal("path",
                atribut("pathData", 3,
                        idx("M28,30 L48,54 L28,78 M56,78 L82,78"),
                        idx("M28,30 L48,54 L28,78 M56,78 L82,78"))
                + atribut("strokeColor", 28, 0xFFFFFFFF)
                + atribut("strokeWidth", 4, 1084227584)
                + atribut("strokeLineCap", 16, 1)
                + atribut("strokeLineJoin", 16, 1))
    isi += akhir("path") + akhir("vector") + ruang_nama(257)
    return struct.pack("<HHI", 3, 8, 8 + len(isi)) + isi


def _buat_manifes_gabungan(paket, nama_kelas, kode_versi,
                           nama_versi, sdk_min, sdk_target,
                           daftar_izin, layanan_server):
    # mfBuatManifesUmum: urutan unsur dan pengumpulan string
    # persis mfKumpulkanUmum, application enam atribut rujukan
    # theme/label/icon + allowBackup/supportsRtl/
    # usesCleartextTraffic, activity exported +
    # windowSoftInputMode adjustResize, uses-feature
    # touchscreen required=false.
    ruang = _RUANG_NAMA_ANDROID
    strings = []

    def idx(s):
        if s not in strings:
            strings.append(s)
        return strings.index(s)

    for s in ("manifest", "package", paket, "android", ruang,
              "versionCode", "versionName", nama_versi,
              "uses-sdk", "minSdkVersion", "targetSdkVersion",
              "uses-permission", "name"):
        idx(s)
    for nama_izin, _maks in daftar_izin:
        idx(nama_izin)
    if any(maks for _nama, maks in daftar_izin):
        # mfKumpulkanUmum: maxSdkVersion sesudah nama izin,
        # hanya bila ada izin berbatas sdk maksimum.
        idx("maxSdkVersion")
    for s in ("uses-feature", "android.hardware.touchscreen",
              "required", "application", "label", "icon",
              "theme", "allowBackup", "supportsRtl",
              "usesCleartextTraffic", "activity", "exported",
              "windowSoftInputMode", nama_kelas,
              "intent-filter", "action",
              "android.intent.action.MAIN", "category",
              "android.intent.category.LAUNCHER"):
        idx(s)
    if layanan_server:
        for s in ("service", ".LayananServer",
                  "foregroundServiceType"):
            idx(s)

    def atribut_android(nama, jenis, data, mentah=0xFFFFFFFF):
        return struct.pack("<IIIHBBI", idx(ruang), idx(nama),
                           mentah, 8, 0, jenis, data)

    def atribut_teks(nama, nilai):
        return atribut_android(nama, 3, idx(nilai), idx(nilai))

    def awal(nama, atribut_byte):
        isi = struct.pack("<IIIIHHHHHH", 1, 0xFFFFFFFF,
                          0xFFFFFFFF, idx(nama), 20, 20,
                          len(atribut_byte) // 20, 0, 0, 0)
        return _potongan_biner(258, 16, isi + atribut_byte)

    def akhir(nama):
        return _potongan_biner(259, 16, struct.pack(
            "<IIII", 1, 0xFFFFFFFF, 0xFFFFFFFF, idx(nama)))

    def ruang_nama(jenis):
        return _potongan_biner(jenis, 16, struct.pack(
            "<IIII", 1, 0xFFFFFFFF, idx("android"), idx(ruang)))

    peta = _potongan_biner(384, 8, b"".join(
        struct.pack("<I", _NOMOR_ATRIBUT_GABUNGAN.get(s, 0))
        for s in strings))
    isi = _kolam_string_gabungan(strings, False) + peta
    isi += ruang_nama(256)
    atribut_paket = struct.pack(
        "<IIIHBBI", 0xFFFFFFFF, idx("package"), idx(paket),
        8, 0, 3, idx(paket))
    isi += awal("manifest", atribut_paket
                + atribut_android("versionCode", 16, kode_versi)
                + atribut_teks("versionName", nama_versi))
    isi += awal("uses-sdk",
                atribut_android("minSdkVersion", 16, sdk_min)
                + atribut_android("targetSdkVersion", 16,
                                  sdk_target))
    isi += akhir("uses-sdk")
    for nama_izin, maks_izin in daftar_izin:
        atribut_izin = atribut_teks("name", nama_izin)
        if maks_izin:
            atribut_izin += atribut_android(
                "maxSdkVersion", 16, maks_izin)
        isi += awal("uses-permission", atribut_izin)
        isi += akhir("uses-permission")
    isi += awal("uses-feature",
                atribut_teks("name",
                             "android.hardware.touchscreen")
                + atribut_android("required", 18, 0))
    isi += akhir("uses-feature")
    isi += awal("application",
                atribut_android("theme", 1, 0x7F020000)
                + atribut_android("label", 1, 0x7F010000)
                + atribut_android("icon", 1, 0x7F030000)
                + atribut_android("allowBackup", 18, 0)
                + atribut_android("supportsRtl", 18, 0xFFFFFFFF)
                + atribut_android("usesCleartextTraffic", 18, 0))
    isi += awal("activity",
                atribut_teks("name", nama_kelas)
                + atribut_android("exported", 18, 0xFFFFFFFF)
                + atribut_android("windowSoftInputMode", 16, 16))
    isi += awal("intent-filter", b"")
    isi += awal("action", atribut_teks(
        "name", "android.intent.action.MAIN"))
    isi += akhir("action")
    isi += awal("category", atribut_teks(
        "name", "android.intent.category.LAUNCHER"))
    isi += akhir("category")
    isi += akhir("intent-filter")
    isi += akhir("activity")
    if layanan_server:
        isi += awal("service",
                    atribut_teks("name", ".LayananServer")
                    + atribut_android("exported", 18, 0)
                    + atribut_android("foregroundServiceType",
                                      16, 1))
        isi += akhir("service")
    isi += akhir("application")
    isi += akhir("manifest")
    isi += ruang_nama(257)
    return struct.pack("<HHI", 3, 8, 8 + len(isi)) + isi


# ---- Kunci DER nama netral (kunci-ci) ----
# Umum5 membaca kunci.der/sertifikat.der lebih dulu dan nama
# lama kunci-1024.der/sertifikat-1024.der hanya bila netral
# absen; netral rusak tidak jatuh ke lama. Cermin menerima
# PKCS#8 (hasil ekstrak_der.py) dan PKCS#1, generik ukuran
# kunci, memeriksa SPKI kunci ada di sertifikat, dan memberi
# fungsi tanda tangan RSA PKCS#1 v1.5 SHA-256.

_OID_RSA = bytes.fromhex("2a864886f70d010101")
_AWALAN_DIGESTINFO_SHA256 = bytes.fromhex(
    "3031300d060960864801650304020105000420")


def _baca_tlv_der(data, awal, akhir):
    if awal + 2 > akhir:
        raise ValueError("kunci tidak sah")
    tag = data[awal]
    panjang_byte = data[awal + 1]
    letak = awal + 2
    if panjang_byte & 0x80:
        jumlah = panjang_byte & 0x7F
        if jumlah == 0 or jumlah > 4 or letak + jumlah > akhir:
            raise ValueError("kunci tidak sah")
        panjang = int.from_bytes(
            data[letak:letak + jumlah], "big")
        letak += jumlah
    else:
        panjang = panjang_byte
    if panjang < 0 or letak + panjang > akhir:
        raise ValueError("kunci tidak sah")
    return tag, letak, letak + panjang, letak + panjang


def _anak_der(data, awal, akhir):
    hasil = []
    letak = awal
    while letak < akhir:
        tag, isi_awal, isi_akhir, berikut = _baca_tlv_der(
            data, letak, akhir)
        hasil.append((tag, isi_awal, isi_akhir))
        letak = berikut
    if letak != akhir:
        raise ValueError("kunci tidak sah")
    return hasil


def _integer_der(data, awal, akhir):
    if awal >= akhir or data[awal] & 0x80:
        raise ValueError("kunci tidak sah")
    isi = data[awal:akhir]
    if len(isi) > 1 and isi[0] == 0 and not isi[1] & 0x80:
        raise ValueError("kunci tidak sah")
    return int.from_bytes(isi, "big")


def _urai_kunci_der(data):
    tag, awal, akhir, berikut = _baca_tlv_der(data, 0, len(data))
    if tag != 0x30 or berikut != len(data):
        raise ValueError("kunci tidak sah")
    anak = _anak_der(data, awal, akhir)
    if len(anak) == 3 and anak[1][0] == 0x30 and \
            anak[2][0] == 0x04:
        # PKCS#8: versi, algoritma RSA, kunci PKCS#1 terbungkus.
        if _integer_der(data, anak[0][1], anak[0][2]) != 0:
            raise ValueError("kunci tidak sah")
        algoritma = _anak_der(data, anak[1][1], anak[1][2])
        if not algoritma or algoritma[0][0] != 0x06 or \
                data[algoritma[0][1]:algoritma[0][2]] != _OID_RSA:
            raise ValueError("kunci tidak sah")
        return _urai_kunci_der(data[anak[2][1]:anak[2][2]])
    if len(anak) < 9 or any(t != 0x02 for t, _a, _b in anak):
        raise ValueError("kunci tidak sah")
    nilai = [_integer_der(data, a, b) for _t, a, b in anak[:9]]
    versi, n, e, d, p, q, dp, dq, qinv = nilai
    if versi != 0 or n <= 0 or e < 3 or e % 2 == 0 or \
            d <= 0 or p <= 1 or q <= 1 or p * q != n or \
            dp <= 0 or dq <= 0 or qinv <= 0:
        raise ValueError("kunci tidak sah")
    return n, e, d


def _der_panjang(panjang):
    if panjang < 128:
        return bytes([panjang])
    mentah = panjang.to_bytes(
        (panjang.bit_length() + 7) // 8, "big")
    return bytes([0x80 | len(mentah)]) + mentah


def _der_bungkus(tag, isi):
    return bytes([tag]) + _der_panjang(len(isi)) + isi


def _der_integer(nilai):
    mentah = nilai.to_bytes(
        max(1, (nilai.bit_length() + 7) // 8), "big")
    if mentah[0] & 0x80:
        mentah = b"\x00" + mentah
    return _der_bungkus(0x02, mentah)


def _spki_der(n, e):
    algoritma = _der_bungkus(
        0x30, _der_bungkus(0x06, _OID_RSA) + b"\x05\x00")
    kunci_umum = _der_bungkus(
        0x30, _der_integer(n) + _der_integer(e))
    return _der_bungkus(
        0x30, algoritma + _der_bungkus(0x03, b"\x00" + kunci_umum))


def baca_kunci_der(folder):
    # Nama netral menang; nama lama hanya cadangan bila netral
    # absen. Netral ada tetapi rusak gagal terang, tidak jatuh
    # ke lama. Pesan sama status galat umum5.
    def pilih(netral, lama, pesan_hilang):
        for nama in (netral, lama):
            jalan = os.path.join(folder, nama)
            if os.path.isfile(jalan):
                try:
                    with open(jalan, "rb") as berkas:
                        return berkas.read()
                except OSError:
                    raise ValueError(pesan_hilang)
        raise ValueError(pesan_hilang)

    isi_kunci = pilih("kunci.der", "kunci-1024.der",
                      "kunci hilang")
    n, e, d = _urai_kunci_der(isi_kunci)
    sertifikat = pilih("sertifikat.der", "sertifikat-1024.der",
                       "sertifikat hilang")
    spki = _spki_der(n, e)
    if spki not in sertifikat:
        raise ValueError("sertifikat tidak cocok")
    panjang_tanda = (n.bit_length() + 7) // 8

    def fungsi_tanda_tangan(data):
        ringkasan = hashlib.sha256(data).digest()
        isi = _AWALAN_DIGESTINFO_SHA256 + ringkasan
        bantalan = panjang_tanda - len(isi) - 3
        if bantalan < 8:
            raise ValueError("kunci tidak sah")
        blok = b"\x00\x01" + b"\xff" * bantalan + b"\x00" + isi
        return pow(int.from_bytes(blok, "big"), d, n).to_bytes(
            panjang_tanda, "big")

    return sertifikat, spki, fungsi_tanda_tangan


def susun_jadi_apk_dari_der(kode, folder_kunci, **pilihan):
    # Susun memakai kunci.der/sertifikat.der nama netral di
    # folder_kunci (cadangan nama lama seperti umum5).
    sertifikat, spki, tanda = baca_kunci_der(folder_kunci)
    return susun_jadi_apk(kode, sertifikat, spki, tanda,
                          **pilihan)


def susun_jadi_apk(kode, sertifikat_der, kunci_umum_spki,
                   fungsi_tanda_tangan, paket="id.pla.hasil",
                   kode_versi=1, nama_versi="1.0",
                   layanan_server=False, sdk_minimal=24,
                   sdk_target=34):
    program = urai_program(kode)
    # Kepala sumber menang atas parameter pemanggil, sama
    # nama/versi aplikasi atas nama_versi. Tanpa kepala baru
    # parameter lama persis yang dipakai dan format lama
    # (manifes teks label, ZIP dua entri) dipertahankan.
    paket = program.paket_aplikasi or paket
    kode_versi = program.kode_versi_aplikasi or kode_versi
    sdk_minimal = program.sdk_minimal_aplikasi or sdk_minimal
    sdk_target = program.sdk_target_aplikasi or sdk_target
    if sdk_minimal > sdk_target:
        raise ValueError(
            "Sdk minimal tidak boleh lebih dari sdk target.")
    # Layanan server efektif dari parameter pemanggil atau
    # kepala izin layanan latar depan/kata server sumber
    # sendiri (u5AdaLayananServer gabungan3).
    layanan_server = layanan_server or \
        program.ada_layanan_server_kepala
    berkas_dex = buat_dex_program(
        program, paket.replace(".", "/"),
        layanan_server=layanan_server)
    izin_jaringan = _program_memakai(program, "ambilTeks") or \
        _program_memakai(program, "ambilTeksAman") or \
        _program_memakai(program, "kirimTeksAman") or \
        _program_memakai(program, "ambilByteAman")
    ada_kepala_baru = (
        11 in program.frasa_runtime
        or program.paket_aplikasi is not None
        or program.kode_versi_aplikasi is not None
        or program.sdk_minimal_aplikasi is not None
        or any(not izin.get("otomatis")
               for izin in program.izin)
        or program.ada_layanan_server_kepala)
    if not ada_kepala_baru:
        manifes = axml.buat_manifes(
            paket, program.nama_aplikasi or program.judul_layar,
            ".LayarUtama", kode_versi,
            program.versi_aplikasi or nama_versi,
            sdk_min=sdk_minimal, sdk_target=sdk_target,
            izin_internet=izin_jaringan,
            layanan_server=layanan_server)
        return apk.tandatangani_v2(
            [("AndroidManifest.xml", manifes),
             ("classes.dex", berkas_dex)],
            sertifikat_der, kunci_umum_spki, fungsi_tanda_tangan)
    # Format gabungan umum5 gabungan3 mfSiapkanData: INTERNET
    # tepat sekali bila ambilTeks atau kepala izin internet,
    # layanan server menambah INTERNET bila belum ada lalu
    # FOREGROUND_SERVICE(+DATA_SYNC), sesudah itu kata izin
    # kepala menurut urutan penulisan diperluas kamus
    # mfTambahIzinKata, tiap uses-permission tepat sekali
    # termasuk bluetooth CONNECT/SCAN dan nama lama
    # maxSdkVersion 30. Label arsc nama aplikasi atau bawaan
    # Nusantara seperti mfLabelSaya umum5.
    daftar_izin = []

    def tambah_izin(nama_izin, maks_izin=None):
        if all(nama_izin != nama for nama, _maks in daftar_izin):
            daftar_izin.append((nama_izin, maks_izin))

    if 11 in program.frasa_runtime:
        tambah_izin("android.permission.MODIFY_AUDIO_SETTINGS")
    if izin_jaringan or \
            program.izin_internet_alasan is not None:
        tambah_izin("android.permission.INTERNET")
    if layanan_server:
        if not izin_jaringan and \
                program.izin_internet_alasan is None:
            tambah_izin("android.permission.INTERNET")
        tambah_izin("android.permission.FOREGROUND_SERVICE")
        tambah_izin("android.permission."
                    "FOREGROUND_SERVICE_DATA_SYNC")
    for izin in program.izin:
        for nama_izin, maks_izin in IZIN_MANIFES[izin["kata"]]:
            tambah_izin(nama_izin, maks_izin)
    manifes = _buat_manifes_gabungan(
        paket, paket + ".LayarUtama", kode_versi,
        program.versi_aplikasi or nama_versi,
        sdk_minimal, sdk_target, daftar_izin, layanan_server)
    arsc = _buat_arsc_gabungan(
        program.nama_aplikasi or "Nusantara", paket)
    ikon = _buat_ikon_gabungan()
    return apk.tandatangani_v2(
        [("AndroidManifest.xml", manifes),
         ("classes.dex", berkas_dex),
         ("resources.arsc", arsc),
         ("res/drawable/ic_launcher.xml", ikon)],
        sertifikat_der, kunci_umum_spki, fungsi_tanda_tangan)
