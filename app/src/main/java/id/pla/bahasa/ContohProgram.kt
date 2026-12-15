package id.pla.bahasa

/**
 * Dua belas program contoh Bahasa Nusantara aturan 0.1.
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
    val acakUji: Double? = null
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
        )
    )
}
