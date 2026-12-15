package id.pla.bahasa

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Assert.fail
import org.junit.Test

class BahasaIntiTest {

    @Test
    fun kataKunciVersi03TigaPuluhTujuh() {
        assertEquals("0.3", BahasaSpesifikasi.VERSI_ATURAN)
        assertEquals(37, BahasaSpesifikasi.KATA_KUNCI.size)
        assertEquals(13, BahasaSpesifikasi.KATA_TAMPILAN.size)
        assertTrue(BahasaSpesifikasi.KATA_KUNCI.containsAll(BahasaSpesifikasi.KATA_TAMPILAN))
        assertEquals(
            BahasaSpesifikasi.KATA_KUNCI.size,
            BahasaSpesifikasi.KATA_KUNCI.toSet().size
        )
        assertTrue(BahasaSpesifikasi.KATA_KUNCI.contains("kalau tidak"))
        assertTrue(BahasaSpesifikasi.KATA_KUNCI.contains("sama dengan"))
    }

    @Test
    fun enamBelasProgramContohBerjalanPersis() {
        assertEquals(16, ContohProgramBahasa.semua.size)
        assertEquals(4, ContohProgramBahasa.semua.count { it.adaLayar })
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
