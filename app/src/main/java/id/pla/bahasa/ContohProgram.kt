package id.pla.bahasa

/**
 * Tujuh belas program contoh Bahasa Nusantara aturan 0.4:
 * dua belas program perintah aturan 0.1, dua program layar kata
 * tampilan aturan 0.2, dua program keadaan lanjutan aturan
 * 0.3, dan satu program jenis nilai aturan 0.4 di urutan
 * terakhir supaya tatanan daftar contoh lama tidak berubah.
 *
 * Contoh ini bukan hiasan: uji otomatis menjalankan semuanya dan
 * memeriksa keluarannya persis. Bos bisa membuka, mendengar,
 * menjalankan, lalu menyalinnya ke editor untuk diubah.
 */
data class ContohProgram(
    val judul: String,
    val keterangan: String,
    val kode: String,
    val keluaranDiharapkan: List<String>,
    val masukanUji: List<String> = emptyList(),
    val acakUji: Double? = null,
    /** Benar bila program membuka layar kata tampilan. */
    val adaLayar: Boolean = false
)

object ContohProgramBahasa {
    val semua: List<ContohProgram> = listOf(
        ContohProgram(
            judul = "Hitung belanja",
            keterangan = "Harga, ongkir, dan total",
            kode = """
                catatan Hitung belanja dengan fungsi
                fungsi hitungTotal harga ongkir
                    kembali harga tambah ongkir
                selesai fungsi
                buat harga sama dengan 5000
                tetap ongkir sama dengan 2000
                buat total sama dengan hitungTotal harga ongkir
                ucapkan "Total belanja " tambah rupiah total
            """.trimIndent(),
            keluaranDiharapkan = listOf("Total belanja Rp7.000")
        ),
        ContohProgram(
            judul = "Uang kembalian",
            keterangan = "Bayar dan kembaliannya",
            kode = """
                fungsi kembalian total bayar
                    jika bayar kurang dari total
                        kembali 0 kurang 1
                    selesai jika
                    kembali bayar kurang total
                selesai fungsi
                buat total sama dengan 17500
                buat bayar sama dengan 20000
                buat kembaliUang sama dengan kembalian total bayar
                jika kembaliUang kurang dari 0
                    ucapkan "Uang bayar kurang"
                kalau tidak
                    ucapkan "Kembalian " tambah rupiah kembaliUang
                selesai jika
            """.trimIndent(),
            keluaranDiharapkan = listOf("Kembalian Rp2.500")
        ),
        ContohProgram(
            judul = "Pengingat minum",
            keterangan = "Daftar waktu dan pesan",
            kode = """
                buat waktu sama dengan daftar "pagi", "siang", "sore", "malam"
                untuk setiap saat dalam waktu
                    ucapkan "Minum air waktu " tambah saat
                selesai ulangi
                ucapkan "Selesai, badan segar"
            """.trimIndent(),
            keluaranDiharapkan = listOf(
                "Minum air waktu pagi",
                "Minum air waktu siang",
                "Minum air waktu sore",
                "Minum air waktu malam",
                "Selesai, badan segar"
            )
        ),
        ContohProgram(
            judul = "Tebak angka",
            keterangan = "Tanya sampai benar",
            kode = """
                buat jawabanBenar sama dengan acak 1 10
                buat tebakan sama dengan 0
                ulangi selama bukan tebakan sama dengan jawabanBenar
                    buat tebakan sama dengan angka (tanya "Tebak angka 1 sampai 10")
                    jika tebakan kurang dari jawabanBenar
                        ucapkan "Terlalu kecil"
                    kalau tidak
                        jika tebakan lebih dari jawabanBenar
                            ucapkan "Terlalu besar"
                        kalau tidak
                            ucapkan "Benar, angkanya " tambah jawabanBenar
                        selesai jika
                    selesai jika
                selesai ulangi
            """.trimIndent(),
            keluaranDiharapkan = listOf(
                "Terlalu kecil",
                "Terlalu besar",
                "Benar, angkanya 7"
            ),
            masukanUji = listOf("5", "9", "7"),
            acakUji = 7.0
        ),
        ContohProgram(
            judul = "Daftar belanja",
            keterangan = "Tambah dan baca isi daftar",
            kode = """
                buat belanja sama dengan daftar "beras", "gula", "kopi"
                tambahKe belanja "susu"
                ucapkan "Isi belanja ada " tambah panjang belanja tambah " macam"
                untuk setiap barang dalam belanja
                    ucapkan barang
                selesai ulangi
            """.trimIndent(),
            keluaranDiharapkan = listOf(
                "Isi belanja ada 4 macam",
                "beras",
                "gula",
                "kopi",
                "susu"
            )
        ),
        ContohProgram(
            judul = "Tabungan harian",
            keterangan = "Menabung tujuh hari",
            kode = """
                buat tabungan sama dengan 0
                buat hari sama dengan 0
                ulangi 7 kali
                    buat hari sama dengan hari tambah 1
                    buat tabungan sama dengan tabungan tambah 5000
                    ucapkan "Hari " tambah hari tambah ", tabungan " tambah rupiah tabungan
                selesai ulangi
            """.trimIndent(),
            keluaranDiharapkan = listOf(
                "Hari 1, tabungan Rp5.000",
                "Hari 2, tabungan Rp10.000",
                "Hari 3, tabungan Rp15.000",
                "Hari 4, tabungan Rp20.000",
                "Hari 5, tabungan Rp25.000",
                "Hari 6, tabungan Rp30.000",
                "Hari 7, tabungan Rp35.000"
            )
        ),
        ContohProgram(
            judul = "Nilai rata-rata",
            keterangan = "Jumlah dan hasil belajar",
            kode = """
                buat nilai sama dengan daftar 80, 90, 70, 100
                buat jumlah sama dengan 0
                untuk setiap satuNilai dalam nilai
                    buat jumlah sama dengan jumlah tambah satuNilai
                selesai ulangi
                buat rataRata sama dengan jumlah bagi panjang nilai
                ucapkan "Rata-rata " tambah rataRata
                jika rataRata lebih dari 84
                    ucapkan "Hasilnya sangat baik"
                kalau tidak
                    ucapkan "Terus berlatih"
                selesai jika
            """.trimIndent(),
            keluaranDiharapkan = listOf(
                "Rata-rata 85",
                "Hasilnya sangat baik"
            )
        ),
        ContohProgram(
            judul = "Diskon toko",
            keterangan = "Potongan harga belanja",
            kode = """
                fungsi hargaSesudahDiskon harga persen
                    buat potongan sama dengan harga kali persen bagi 100
                    kembali harga kurang potongan
                selesai fungsi
                buat harga sama dengan 100000
                buat bayar sama dengan hargaSesudahDiskon harga 20
                ucapkan "Harga awal " tambah rupiah harga
                ucapkan "Bayar " tambah rupiah bayar
            """.trimIndent(),
            keluaranDiharapkan = listOf(
                "Harga awal Rp100.000",
                "Bayar Rp80.000"
            )
        ),
        ContohProgram(
            judul = "Antrean loket",
            keterangan = "Nomor antrean berjalan",
            kode = """
                buat nomor sama dengan 1
                ulangi selama nomor kurang dari 6
                    ucapkan "Nomor " tambah nomor tambah ", silakan maju"
                    buat nomor sama dengan nomor tambah 1
                selesai ulangi
                ucapkan "Antrean selesai"
            """.trimIndent(),
            keluaranDiharapkan = listOf(
                "Nomor 1, silakan maju",
                "Nomor 2, silakan maju",
                "Nomor 3, silakan maju",
                "Nomor 4, silakan maju",
                "Nomor 5, silakan maju",
                "Antrean selesai"
            )
        ),
        ContohProgram(
            judul = "Kata sambutan",
            keterangan = "Tanya nama lalu menyapa",
            kode = """
                fungsi sapa nama
                    kembali "Halo, " tambah nama tambah ". Selamat belajar Bahasa Nusantara"
                selesai fungsi
                buat nama sama dengan tanya "Siapa nama Bos"
                ucapkan sapa nama
            """.trimIndent(),
            keluaranDiharapkan = listOf(
                "Halo, Rasa. Selamat belajar Bahasa Nusantara"
            ),
            masukanUji = listOf("Rasa")
        ),
        ContohProgram(
            judul = "Menu warung",
            keterangan = "Daftar menu bernomor",
            kode = """
                buat menu sama dengan daftar "Nasi", "Ayam", "Teh"
                buat nomor sama dengan 1
                untuk setiap isi dalam menu
                    ucapkan "Menu " tambah nomor tambah ": " tambah isi
                    buat nomor sama dengan nomor tambah 1
                selesai ulangi
                ucapkan "Silakan pilih nomor menu"
            """.trimIndent(),
            keluaranDiharapkan = listOf(
                "Menu 1: Nasi",
                "Menu 2: Ayam",
                "Menu 3: Teh",
                "Silakan pilih nomor menu"
            )
        ),
        ContohProgram(
            judul = "Nilai tertinggi",
            keterangan = "Mencari nilai paling besar",
            kode = """
                buat nilai sama dengan daftar 70, 85, 60, 92
                buat tertinggi sama dengan ambil nilai 1
                untuk setiap isi dalam nilai
                    jika isi lebih dari tertinggi
                        buat tertinggi sama dengan isi
                    selesai jika
                selesai ulangi
                ucapkan "Nilai tertinggi " tambah tertinggi
            """.trimIndent(),
            keluaranDiharapkan = listOf("Nilai tertinggi 92")
        ),
        ContohProgram(
            judul = "Warung Nusantara",
            keterangan = "Layar menu bisa diketuk",
            kode = """
                catatan Layar warung ditulis Nusantara
                buat pilihan sama dengan "belum dipilih"
                buat statusPesanan sama dengan "Belum ada pesanan"
                layar "Warung Nusantara"
                judul "Menu hari ini"
                tulisan "Pilih menu, lalu isi nama pembeli."
                baris menu "Nasi ayam" "Rp15.000" ketuk pilihMenu
                baris menu "Mie goreng" "Rp12.000" ketuk pilihMenu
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
                    jika namaPembeli sama dengan ""
                        ucapkan "Isi nama pembeli dulu"
                    kalau tidak
                        jika pilihan sama dengan "belum dipilih"
                            ucapkan "Pilih menu dulu"
                        kalau tidak
                            ubah statusPesanan sama dengan "Pesanan " tambah pilihan tambah " untuk " tambah namaPembeli
                            ucapkan "Pesanan diterima untuk " tambah namaPembeli
                        selesai jika
                    selesai jika
                selesai fungsi
            """.trimIndent(),
            keluaranDiharapkan = emptyList(),
            adaLayar = true
        ),
        ContohProgram(
            judul = "Layar PLA sederhana",
            keterangan = "Layar PLA ditulis Nusantara",
            kode = """
                catatan Satu layar PLA sederhana ditulis Nusantara
                buat statusPla sama dengan "Pilih menu PLA"
                layar "PLA Sederhana"
                judul "Menu utama"
                tulisan "Layar ini ditulis dengan kata tampilan Nusantara."
                baris menu "Deteksi Warna" "Kenali warna benda" ketuk bukaMenu
                baris menu "Deteksi Wajah" "Foto wajah otomatis" ketuk bukaMenu
                baris menu "Cek Uang" "Kenali pecahan uang" ketuk bukaMenu
                baris menu "Bantuan" "Cara memakai aplikasi" ketuk bukaMenu
                tulisan statusPla
                tombol "Ucapkan keadaan" ketuk ucapkanKeadaan
                selesai layar
                fungsi bukaMenu menuDipilih
                    ubah statusPla sama dengan "Menu " tambah menuDipilih tambah " dipilih"
                    ucapkan menuDipilih tambah " siap dibuka"
                selesai fungsi
                fungsi ucapkanKeadaan
                    ucapkan statusPla
                selesai fungsi
            """.trimIndent(),
            keluaranDiharapkan = emptyList(),
            adaLayar = true
        ),
        ContohProgram(
            judul = "Belanja dinamis",
            keterangan = "Daftar menu lahir dari data",
            kode = """
                catatan Baris menu lahir dari isi daftar program
                buat belanja sama dengan daftar "Beras", "Gula", "Kopi"
                buat statusBelanja sama dengan "Ketuk barang untuk memilih"
                layar "Belanja Hari Ini"
                judul "Isi belanja"
                tulisan "Baris di bawah lahir dari daftar program."
                daftar menu dalam belanja ketuk pilihBarang
                isian barangBaru "Barang baru"
                tulisan statusBelanja
                tombol "Tambah barang" ketuk tambahBarang
                selesai layar
                fungsi pilihBarang barangDipilih
                    ubah statusBelanja sama dengan "Dipilih " tambah barangDipilih
                    ucapkan "Barang dipilih: " tambah barangDipilih
                selesai fungsi
                fungsi tambahBarang
                    jika barangBaru sama dengan ""
                        ucapkan "Isi nama barang dulu"
                    kalau tidak
                        tambahKe belanja barangBaru
                        ubah statusBelanja sama dengan barangBaru tambah " ditambahkan"
                        ucapkan barangBaru tambah " ditambahkan ke belanja"
                    selesai jika
                selesai fungsi
            """.trimIndent(),
            keluaranDiharapkan = emptyList(),
            adaLayar = true
        ),
        ContohProgram(
            judul = "Pengaturan dua layar",
            keterangan = "Centang, pilihan, pindah layar",
            kode = """
                catatan Centang, pilih satu, dan pindah antar layar
                buat statusSuara sama dengan "Belum disimpan"
                layar "Pengaturan Suara"
                judul "Suara aplikasi"
                centang suaraAktif "Suara aktif" benar
                pilih satu ukuranSuara "Ukuran suara" "Kecil" "Sedang" "Besar"
                tulisan statusSuara
                tombol "Buka rincian" ketuk bukaRincian
                tombol "Simpan pengaturan" ketuk simpanPengaturan
                selesai layar
                layar "Rincian Pengaturan"
                judul "Rincian pilihan"
                tulisan "Layar kedua ini dibuka dari layar pertama."
                tulisan statusSuara
                tombol "Kembali ke pengaturan" ketuk kembaliKePengaturan
                selesai layar
                fungsi simpanPengaturan
                    jika suaraAktif
                        ubah statusSuara sama dengan "Suara aktif, ukuran " tambah ukuranSuara
                    kalau tidak
                        ubah statusSuara sama dengan "Suara mati, ukuran " tambah ukuranSuara
                    selesai jika
                    ucapkan statusSuara
                selesai fungsi
                fungsi bukaRincian
                    buka layar "Rincian Pengaturan"
                    ucapkan "Sudah pindah ke layar kedua"
                selesai fungsi
                fungsi kembaliKePengaturan
                    tutup layar
                    ucapkan "Sudah kembali ke layar pertama"
                selesai fungsi
            """.trimIndent(),
            keluaranDiharapkan = emptyList(),
            adaLayar = true
        ),
        ContohProgram(
            judul = "Jenis nilai terjaga",
            keterangan = "Berjenis dan menghasilkan",
            kode = """
                catatan Jenis nilai diperiksa sebelum program berjalan
                fungsi hitungTotal harga berjenis angka ongkir berjenis angka menghasilkan angka
                    kembali harga tambah ongkir
                selesai fungsi
                buat harga berjenis angka sama dengan 5000
                tetap ongkir berjenis angka sama dengan 2000
                buat belanja berjenis daftar teks sama dengan daftar "beras", "gula"
                tambahKe belanja "kopi"
                buat catatanTambahan berjenis teks atau kosong sama dengan kosong
                jika catatanTambahan sama dengan kosong
                    ucapkan "Belum ada catatan tambahan"
                selesai jika
                ucapkan "Total belanja " tambah rupiah (hitungTotal harga ongkir)
                ucapkan "Isi belanja ada " tambah panjang belanja tambah " macam"
            """.trimIndent(),
            keluaranDiharapkan = listOf(
                "Belum ada catatan tambahan",
                "Total belanja Rp7.000",
                "Isi belanja ada 3 macam"
            )
        )
    )
}
