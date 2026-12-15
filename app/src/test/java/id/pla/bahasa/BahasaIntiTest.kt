package id.pla.bahasa

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Assert.fail
import org.junit.Test

class BahasaIntiTest {

    @Test
    fun kataKunciVersi04TigaPuluhSembilan() {
        assertEquals("0.4", BahasaSpesifikasi.VERSI_ATURAN)
        assertEquals(39, BahasaSpesifikasi.KATA_KUNCI.size)
        assertEquals(13, BahasaSpesifikasi.KATA_TAMPILAN.size)
        assertTrue(BahasaSpesifikasi.KATA_KUNCI.containsAll(BahasaSpesifikasi.KATA_TAMPILAN))
        assertEquals(
            BahasaSpesifikasi.KATA_KUNCI.size,
            BahasaSpesifikasi.KATA_KUNCI.toSet().size
        )
        assertTrue(BahasaSpesifikasi.KATA_KUNCI.contains("kalau tidak"))
        assertTrue(BahasaSpesifikasi.KATA_KUNCI.contains("sama dengan"))
        assertTrue(BahasaSpesifikasi.KATA_KUNCI.contains("berjenis"))
        assertTrue(BahasaSpesifikasi.KATA_KUNCI.contains("menghasilkan"))
        assertTrue(BahasaSpesifikasi.JENIS_NILAI.contains("daftar"))
    }

    @Test
    fun tujuhBelasProgramContohBerjalanPersis() {
        assertEquals(17, ContohProgramBahasa.semua.size)
        assertEquals(4, ContohProgramBahasa.semua.count { it.adaLayar })
        assertEquals("Jenis nilai terjaga", ContohProgramBahasa.semua.last().judul)
        ContohProgramBahasa.semua.forEach { contoh ->
            val host = BahasaHostSederhana(
                masukan = contoh.masukanUji,
                acakTetap = contoh.acakUji
            )
            if (contoh.adaLayar) {
                val sesi = Bahasa.bukaSesi(contoh.kode, host)
                assertTrue(contoh.judul, sesi.layar != null)
                assertEquals(
                    contoh.judul,
                    contoh.keluaranDiharapkan,
                    sesi.keluaranAwal
                )
            } else {
                val hasil = Bahasa.jalankan(contoh.kode, host)
                assertEquals(contoh.judul, contoh.keluaranDiharapkan, hasil.keluaran)
                assertEquals(contoh.judul, contoh.keluaranDiharapkan, host.keluaran)
            }
            Bahasa.periksa(contoh.kode)
        }
    }

    @Test
    fun jenisDinyatakanDanDisimpulkanDijagaSebelumJalan() {
        val hasil = jalankan(
            """
            fungsi hitungTotal harga berjenis angka ongkir berjenis angka menghasilkan angka
                kembali harga tambah ongkir
            selesai fungsi
            buat harga berjenis angka sama dengan 5000
            buat belanja berjenis daftar teks sama dengan daftar "beras"
            tambahKe belanja "gula"
            buat catatanTambahan berjenis teks atau kosong sama dengan kosong
            ucapkan hitungTotal harga 2000
            ucapkan ambil belanja 2
            ucapkan catatanTambahan sama dengan kosong
            """.trimIndent()
        )
        assertEquals(listOf("7000", "gula", "benar"), hasil)

        // Jenis disimpulkan dari nilai awal tetap dijaga.
        val galatSimpulan = galatDari(
            """
            buat harga sama dengan 5000
            buat harga sama dengan "lima ribu"
            """.trimIndent()
        )
        assertEquals(2, galatSimpulan.baris)
        assertTrue(galatSimpulan.message!!.contains("berjenis angka"))
        assertTrue(galatSimpulan.message!!.contains("diberi teks"))

        // Nilai awal yang tidak cocok dengan pernyataan ditolak.
        val galatAwal = galatDari(
            "buat harga berjenis angka sama dengan \"lima ribu\""
        )
        assertTrue(galatAwal.message!!.contains("dinyatakan berjenis angka"))
        assertTrue(galatAwal.message!!.contains("nilai awalnya teks"))

        // Kosong hanya masuk bila dinyatakan atau kosong.
        val galatKosong = galatDari(
            """
            buat nama berjenis teks sama dengan kosong
            """.trimIndent()
        )
        assertTrue(galatKosong.message!!.contains("nilai awalnya kosong"))
    }

    @Test
    fun jenisMasukanDanHasilFungsiDiperiksaSebelumJalan() {
        val galatMasukan = galatDari(
            """
            fungsi hitungTotal harga berjenis angka menghasilkan angka
                kembali harga tambah 2000
            selesai fungsi
            ucapkan hitungTotal "lima ribu"
            """.trimIndent()
        )
        assertEquals(4, galatMasukan.baris)
        assertTrue(galatMasukan.message!!.contains("Masukan ke-1"))
        assertTrue(galatMasukan.message!!.contains("berjenis angka"))

        val galatHasil = galatDari(
            """
            fungsi sapa nama berjenis teks menghasilkan angka
                kembali "Halo " tambah nama
            selesai fungsi
            ucapkan sapa "Rasa"
            """.trimIndent()
        )
        assertTrue(galatHasil.message!!.contains("menghasilkan angka"))
        assertTrue(galatHasil.message!!.contains("kembali memberi teks"))

        val galatTanpaKembali = galatDari(
            """
            fungsi hitung harga berjenis angka menghasilkan angka
                jika harga lebih dari 0
                    kembali harga
                selesai jika
            selesai fungsi
            ucapkan hitung 5000
            """.trimIndent()
        )
        assertTrue(galatTanpaKembali.message!!.contains("tanpa kembali"))
    }

    @Test
    fun jenisDaftarDanHitunganDiperiksaSebelumJalan() {
        val galatIsiDaftar = galatDari(
            """
            buat belanja berjenis daftar teks sama dengan daftar "beras"
            tambahKe belanja 5000
            """.trimIndent()
        )
        assertTrue(galatIsiDaftar.message!!.contains("berisi teks"))
        assertTrue(galatIsiDaftar.message!!.contains("diberi angka"))

        val galatCampuran = galatDari(
            """
            buat belanja berjenis daftar teks sama dengan daftar "beras", 5000
            """.trimIndent()
        )
        assertTrue(galatCampuran.message!!.contains("daftar campuran"))

        val galatHitung = galatDari(
            """
            buat harga sama dengan "lima ribu"
            ucapkan harga kurang 1000
            """.trimIndent()
        )
        assertTrue(galatHitung.message!!.contains("harus angka"))

        val galatBanding = galatDari(
            """
            buat harga sama dengan 5000
            jika harga sama dengan "5000"
                ucapkan "sama"
            selesai jika
            """.trimIndent()
        )
        assertTrue(galatBanding.message!!.contains("tidak akan pernah benar"))

        // Daftar kosong mengambil jenis dari pernyataannya.
        val hasil = jalankan(
            """
            buat belanja berjenis daftar teks sama dengan daftar
            tambahKe belanja "beras"
            ucapkan panjang belanja
            """.trimIndent()
        )
        assertEquals(listOf("1"), hasil)
    }

    @Test
    fun jenisNilaiLayarDiperiksaSebelumJalan() {
        val galat = galatDari(
            """
            buat status sama dengan 5000
            layar "Uji Jenis"
            tulisan status
            tombol "Tutup" ketuk tutupUji
            selesai layar
            fungsi tutupUji
                ucapkan "tutup"
            selesai fungsi
            """.trimIndent()
        )
        assertTrue(galat.message!!.contains("harus teks"))
        assertTrue(galat.message!!.contains("isinya angka"))

        val galatDaftarMenu = galatDari(
            """
            buat harga sama dengan daftar 5000, 2000
            layar "Uji Menu"
            daftar menu dalam harga ketuk pilihHarga
            selesai layar
            fungsi pilihHarga dipilih
                ucapkan dipilih
            selesai fungsi
            """.trimIndent()
        )
        assertTrue(galatDaftarMenu.message!!.contains("Isi daftar menu"))
    }

    @Test
    fun hitungDanUrutanOperatorBenar() {
        val hasil = jalankan(
            """
            ucapkan 2 tambah 3 kali 4
            ucapkan (2 tambah 3) kali 4
            ucapkan 10 kurang 6 bagi 2
            ucapkan sisaBagi 10 3
            ucapkan 3,5 tambah 1,5
            """.trimIndent()
        )
        assertEquals(listOf("14", "20", "7", "1", "5"), hasil)
    }

    @Test
    fun logikaDanPerbandinganBerupaKata() {
        val hasil = jalankan(
            """
            buat harga sama dengan 12000
            jika harga lebih dari 10000 dan bukan harga sama dengan 11000
                ucapkan "gratis ongkir"
            kalau tidak
                ucapkan "bayar ongkir"
            selesai jika
            ucapkan benar atau salah
            ucapkan bukan benar
            """.trimIndent()
        )
        assertEquals(listOf("gratis ongkir", "benar", "salah"), hasil)
    }

    @Test
    fun fungsiRekursifDanLingkupLokalBekerja() {
        val hasil = jalankan(
            """
            buat hasil sama dengan 99
            fungsi faktorial angkaAwal
                jika angkaAwal kurang dari 2
                    kembali 1
                selesai jika
                buat hasil sama dengan angkaAwal kali faktorial (angkaAwal kurang 1)
                kembali hasil
            selesai fungsi
            ucapkan faktorial 5
            ucapkan hasil
            """.trimIndent()
        )
        assertEquals(listOf("120", "99"), hasil)
    }

    @Test
    fun fungsiBisaDisimpanDanMembacaNilaiGlobal() {
        val hasil = jalankan(
            """
            fungsi totalDenganOngkir harga
                kembali harga tambah ongkir
            selesai fungsi
            tetap ongkir sama dengan 2000
            buat hitung sama dengan totalDenganOngkir
            ucapkan hitung 5000
            buat ukur sama dengan panjang
            ucapkan ukur "halo"
            """.trimIndent()
        )
        assertEquals(listOf("7000", "4"), hasil)
    }

    @Test
    fun daftarBisaDiubahDanDigabung() {
        val hasil = jalankan(
            """
            buat nama sama dengan daftar "Rasa", "Ana"
            tambahKe nama "Mawar"
            ubahIsi nama 2 "Ana Sekretaris"
            ucapkan ambil nama 1
            ucapkan panjang nama
            ucapkan gabung nama " dan "
            ucapkan hapusIsi nama 3
            ucapkan nama
            """.trimIndent()
        )
        assertEquals(
            listOf(
                "Rasa",
                "3",
                "Rasa dan Ana Sekretaris dan Mawar",
                "Mawar",
                "Rasa, Ana Sekretaris"
            ),
            hasil
        )
    }

    @Test
    fun nilaiTetapTidakBisaDiubah() {
        val galat = galatDari(
            """
            tetap ongkir sama dengan 2000
            buat ongkir sama dengan 3000
            """.trimIndent()
        )
        assertEquals(2, galat.baris)
        assertTrue(galat.message!!.contains("bersifat tetap"))
        assertTrue(galat.message!!.contains("Perbaikan:"))
    }

    @Test
    fun namaBelumDibuatMenyebutBarisDanSaranMirip() {
        val galat = galatDari(
            """
            buat ongkir sama dengan 2000
            ucapkan ongkr
            """.trimIndent()
        )
        assertEquals(2, galat.baris)
        assertTrue(galat.message!!.contains("Nama ongkr belum dibuat"))
        assertTrue(galat.message!!.contains("Mungkin maksud Bos ongkir"))
    }

    @Test
    fun blokBelumDitutupMenyebutPenutupBernama() {
        val galat = galatDari(
            """
            jika benar
                ucapkan "halo"
            """.trimIndent()
        )
        assertTrue(galat.message!!.contains("Blok jika dari baris 1 belum ditutup"))
        assertTrue(galat.message!!.contains("selesai jika"))
    }

    @Test
    fun simbolDitolakDenganPadananKata() {
        val galat = galatDari("buat harga = 5000")
        assertEquals(1, galat.baris)
        assertTrue(galat.message!!.contains("Tulis kata sama dengan"))

        val galatTambah = galatDari("ucapkan 2 + 3")
        assertTrue(galatTambah.message!!.contains("Tulis kata tambah"))
    }

    @Test
    fun satuPerintahSatuBarisDijaga() {
        val galat = galatDari("ucapkan \"halo\" ucapkan \"lagi\"")
        assertEquals(1, galat.baris)
        assertTrue(galat.message!!.contains("Satu perintah satu baris"))
    }

    @Test
    fun pembagianNolDanJenisSalahJelas() {
        val bagiNol = galatDari("ucapkan 10 bagi 0")
        assertTrue(bagiNol.message!!.contains("Pembagian dengan nol"))

        val jenisSalah = galatDari(
            """
            jika "halo"
                ucapkan "masuk"
            selesai jika
            """.trimIndent()
        )
        assertTrue(jenisSalah.message!!.contains("harus benar atau salah"))
    }

    @Test
    fun jumlahMasukanFungsiDiperiksaSebelumJalan() {
        val galat = galatDari(
            """
            fungsi tambahDua a b
                kembali a tambah b
            selesai fungsi
            ucapkan tambahDua 3
            """.trimIndent()
        )
        assertEquals(4, galat.baris)
        assertTrue(galat.message!!.contains("butuh 2 masukan"))
    }

    @Test
    fun kembaliDiLuarFungsiDitolak() {
        val galat = galatDari("kembali 5")
        assertTrue(galat.message!!.contains("hanya boleh ditulis di dalam fungsi"))
    }

    @Test
    fun pengulanganTanpaAkhirDihentikanBatasLangkah() {
        val host = BahasaHostSederhana()
        try {
            Bahasa.jalankan(
                """
                ulangi selama benar
                    buat angkaSama sama dengan 1
                selesai ulangi
                """.trimIndent(),
                host,
                PilihanBahasa(
                    langkahMaksimum = 100,
                    batasWaktuMilis = 10_000
                )
            )
            fail("Pengulangan tanpa akhir harus dihentikan")
        } catch (e: BahasaError) {
            assertTrue(e.message!!.contains("terlalu lama"))
            assertTrue(e.message!!.contains("pengulangan"))
        }
    }

    @Test
    fun angkaDariJawabanIndonesiaDibacaBenar() {
        val hasil = jalankan(
            """
            ucapkan angka "12.500"
            ucapkan angka "3,14"
            ucapkan rupiah 1234567
            """.trimIndent()
        )
        assertEquals(listOf("12500", "3,14", "Rp1.234.567"), hasil)
    }

    private fun jalankan(kode: String): List<String> {
        return Bahasa.jalankan(kode, BahasaHostSederhana()).keluaran
    }

    private fun galatDari(kode: String): BahasaError {
        try {
            Bahasa.jalankan(kode, BahasaHostSederhana())
        } catch (e: BahasaError) {
            return e
        }
        fail("Program seharusnya gagal")
        throw AssertionError("tidak tercapai")
    }
}
