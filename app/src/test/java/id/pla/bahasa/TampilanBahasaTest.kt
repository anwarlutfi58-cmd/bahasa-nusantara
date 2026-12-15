package id.pla.bahasa

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Assert.fail
import org.junit.Test

/**
 * Uji kata tampilan Nusantara aturan 0.2: mesin layar, peristiwa
 * ketuk, isian, keadaan deklaratif, dan penolakan keamanan
 * tampilan mengikuti aturan tetap Bos rasa. Label kosong, label
 * dobel, emoji, dan penangan yang hilang harus ditolak sebelum
 * layar dibuka, dengan pesan Indonesia menyebut barisnya.
 */
class TampilanBahasaTest {

    private fun contoh(judul: String): ContohProgram =
        ContohProgramBahasa.semua.first { it.judul == judul }

    @Test
    fun layarWarungTerbukaDenganUnsurLengkap() {
        val sesi = Bahasa.bukaSesi(
            contoh("Warung Nusantara").kode,
            BahasaHostSederhana()
        )
        val layar = sesi.layar ?: throw AssertionError("Layar warung harus terbuka")
        assertEquals("Warung Nusantara", layar.judul)
        assertEquals(
            listOf(
                "JudulNusantara",
                "TulisanNusantara",
                "BarisMenuNusantara",
                "BarisMenuNusantara",
                "BarisMenuNusantara",
                "IsianNusantara",
                "TulisanNusantara",
                "TombolNusantara"
            ),
            layar.unsur.map { it::class.simpleName }
        )
        val barisMenu = layar.unsur.filterIsInstance<BarisMenuNusantara>()
        assertEquals(
            listOf("Nasi ayam", "Mie goreng", "Teh manis"),
            barisMenu.map { it.judul }
        )
        assertEquals("Rp15.000", barisMenu.first().keterangan)
        val isian = layar.unsur.filterIsInstance<IsianNusantara>().single()
        assertEquals("namaPembeli", isian.nama)
        assertEquals("Nama pembeli", isian.label)
        assertEquals("", sesi.nilaiIsian("namaPembeli"))
    }

    @Test
    fun ketukBarisMenuMengubahKeadaanDanMengumumkan() {
        val host = BahasaHostSederhana()
        val sesi = Bahasa.bukaSesi(contoh("Warung Nusantara").kode, host)
        val pengumuman = sesi.ketuk("pilihMenu", "Nasi ayam", baris = 7)
        assertEquals(listOf("Menu dipilih: Nasi ayam"), pengumuman)
        assertEquals(listOf("Menu dipilih: Nasi ayam"), host.keluaran)
        assertEquals(
            "Dipilih Nasi ayam",
            sesi.teksDari("statusPesanan", null, baris = 11)
        )
    }

    @Test
    fun isianDibacaPerintahDanTombolMemesan() {
        val sesi = Bahasa.bukaSesi(
            contoh("Warung Nusantara").kode,
            BahasaHostSederhana()
        )
        // Belum pilih menu dan belum isi nama: penangan menjawab
        // jelas, tidak diam.
        assertEquals(
            listOf("Isi nama pembeli dulu"),
            sesi.ketuk("pesanSekarang", "Pesan sekarang", baris = 12)
        )
        sesi.ubahIsian("namaPembeli", "Rasa")
        assertEquals("Rasa", sesi.nilaiIsian("namaPembeli"))
        assertEquals(
            listOf("Pilih menu dulu"),
            sesi.ketuk("pesanSekarang", "Pesan sekarang", baris = 12)
        )
        sesi.ketuk("pilihMenu", "Teh manis", baris = 9)
        assertEquals(
            listOf("Pesanan diterima untuk Rasa"),
            sesi.ketuk("pesanSekarang", "Pesan sekarang", baris = 12)
        )
        assertEquals(
            "Pesanan Teh manis untuk Rasa",
            sesi.teksDari("statusPesanan", null, baris = 11)
        )
    }

    @Test
    fun layarPlaSederhanaDitulisNusantara() {
        val sesi = Bahasa.bukaSesi(
            contoh("Layar PLA sederhana").kode,
            BahasaHostSederhana()
        )
        val layar = sesi.layar ?: throw AssertionError("Layar PLA harus terbuka")
        assertEquals("PLA Sederhana", layar.judul)
        assertEquals(
            listOf("Deteksi Warna", "Deteksi Wajah", "Cek Uang", "Bantuan"),
            layar.unsur.filterIsInstance<BarisMenuNusantara>().map { it.judul }
        )
        assertEquals(
            listOf("Cek Uang siap dibuka"),
            sesi.ketuk("bukaMenu", "Cek Uang", baris = 8)
        )
        assertEquals(
            "Menu Cek Uang dipilih",
            sesi.teksDari("statusPla", null, baris = 10)
        )
        assertEquals(
            listOf("Menu Cek Uang dipilih"),
            sesi.ketuk("ucapkanKeadaan", "Ucapkan keadaan", baris = 11)
        )
    }

    @Test
    fun labelKosongDitolakMenyebutBaris() {
        val galat = galatDari(
            """
            layar "Warung"
            tombol "" ketuk pesan
            selesai layar
            fungsi pesan
                ucapkan "halo"
            selesai fungsi
            """.trimIndent()
        )
        assertEquals(2, galat.baris)
        assertTrue(galat.message!!.contains("Label label tombol kosong"))
        assertTrue(galat.message!!.contains("Perbaikan:"))
    }

    @Test
    fun labelDobelDitolakMenyebutBarisPertama() {
        val galat = galatDari(
            """
            layar "Warung"
            judul "Menu hari ini"
            tombol "Menu hari ini" ketuk pesan
            selesai layar
            fungsi pesan
                ucapkan "halo"
            selesai fungsi
            """.trimIndent()
        )
        assertEquals(3, galat.baris)
        assertTrue(galat.message!!.contains("sudah dipakai di baris 2"))
        assertTrue(galat.message!!.contains("terbaca dobel"))
    }

    @Test
    fun judulSamaDenganJudulLayarDitolak() {
        val galat = galatDari(
            """
            layar "Warung Nusantara"
            judul "Warung Nusantara"
            selesai layar
            """.trimIndent()
        )
        assertEquals(2, galat.baris)
        assertTrue(galat.message!!.contains("sudah dipakai di baris 1"))
    }

    @Test
    fun labelEmojiDanKataDobelDitolak() {
        val galatEmoji = galatDari(
            "layar \"Warung\"\ntombol \"Pesan 🍜\" ketuk pesan\nselesai layar\n" +
                "fungsi pesan\n    ucapkan \"halo\"\nselesai fungsi"
        )
        assertTrue(galatEmoji.message!!.contains("emoji"))

        val galatKata = galatDari(
            """
            layar "Warung"
            tombol "Pesan Pesan" ketuk pesan
            selesai layar
            fungsi pesan
                ucapkan "halo"
            selesai fungsi
            """.trimIndent()
        )
        assertTrue(galatKata.message!!.contains("terbaca dobel pada kata"))
    }

    @Test
    fun tombolTanpaKetukDanPenanganHilangDitolak() {
        val tanpaKetuk = galatDari(
            """
            layar "Warung"
            tombol "Pesan sekarang"
            selesai layar
            """.trimIndent()
        )
        assertEquals(2, tanpaKetuk.baris)
        assertTrue(tanpaKetuk.message!!.contains("belum punya perintah ketuk"))

        val penanganHilang = galatDari(
            """
            layar "Warung"
            tombol "Pesan sekarang" ketuk pesanSekarang
            selesai layar
            """.trimIndent()
        )
        assertEquals(2, penanganHilang.baris)
        assertTrue(
            penanganHilang.message!!.contains(
                "Fungsi penangan ketuk pesanSekarang belum dibuat"
            )
        )
    }

    @Test
    fun penanganMasukanDuaDitolak() {
        val galat = galatDari(
            """
            layar "Warung"
            tombol "Pesan sekarang" ketuk pesan
            selesai layar
            fungsi pesan menu nama
                ucapkan menu
            selesai fungsi
            """.trimIndent()
        )
        assertTrue(galat.message!!.contains("punya 2 masukan"))
    }

    @Test
    fun unsurDiLuarLayarDanJudulLayarDobelDitolak() {
        val diLuar = galatDari("tombol \"Pesan\" ketuk pesan")
        assertTrue(diLuar.message!!.contains("hanya boleh ditulis di dalam layar"))

        // Banyak layar sah sejak aturan 0.3, judulnya wajib beda.
        val judulDobel = galatDari(
            """
            layar "Satu"
            judul "Isi satu"
            selesai layar
            layar "Satu"
            judul "Isi dua"
            selesai layar
            """.trimIndent()
        )
        assertEquals(4, judulDobel.baris)
        assertTrue(judulDobel.message!!.contains("sudah dipakai layar"))
    }

    @Test
    fun daftarMenuDinamisBerubahDariData() {
        val sesi = Bahasa.bukaSesi(
            contoh("Belanja dinamis").kode,
            BahasaHostSederhana()
        )
        val daftarMenu = sesi.layar!!.unsur
            .filterIsInstance<DaftarMenuNusantara>().single()
        assertEquals(
            listOf("Beras", "Gula", "Kopi"),
            sesi.isiDaftarMenu(daftarMenu.namaDaftar, daftarMenu.baris)
        )
        sesi.ubahIsian("barangBaru", "Susu")
        val pengumuman = sesi.ketuk("tambahBarang", "Tambah barang", 1)
        assertEquals(listOf("Susu ditambahkan ke belanja"), pengumuman)
        assertEquals(
            listOf("Beras", "Gula", "Kopi", "Susu"),
            sesi.isiDaftarMenu(daftarMenu.namaDaftar, daftarMenu.baris)
        )
        assertEquals(
            listOf("Barang dipilih: Susu"),
            sesi.ketuk("pilihBarang", "Susu", 1)
        )
    }

    @Test
    fun centangDanPilihanDibacaPenangan() {
        val sesi = Bahasa.bukaSesi(
            contoh("Pengaturan dua layar").kode,
            BahasaHostSederhana()
        )
        assertEquals(2, sesi.semuaLayar.size)
        assertEquals(true, sesi.nilaiCentang("suaraAktif"))
        assertEquals("Kecil", sesi.nilaiPilihan("ukuranSuara"))
        sesi.ubahCentang("suaraAktif", false)
        sesi.ubahPilihan("ukuranSuara", "Besar")
        assertEquals(
            listOf("Suara mati, ukuran Besar"),
            sesi.ketuk("simpanPengaturan", "Simpan pengaturan", 1)
        )
    }

    @Test
    fun bukaDanTutupLayarBerpindah() {
        val sesi = Bahasa.bukaSesi(
            contoh("Pengaturan dua layar").kode,
            BahasaHostSederhana()
        )
        assertEquals("Pengaturan Suara", sesi.layarSekarang()!!.judul)
        assertEquals(false, sesi.kembaliLayar())
        sesi.ketuk("bukaRincian", "Buka rincian", 1)
        assertEquals("Rincian Pengaturan", sesi.layarSekarang()!!.judul)
        sesi.ketuk("kembaliKePengaturan", "Kembali ke pengaturan", 1)
        assertEquals("Pengaturan Suara", sesi.layarSekarang()!!.judul)
    }

    @Test
    fun bukaLayarTidakAdaDanPilihanDobelDitolak() {
        val tidakAda = galatDari(
            """
            layar "Satu"
            tombol "Buka" ketuk bukaDua
            selesai layar
            fungsi bukaDua
                buka layar "Dua"
            selesai fungsi
            """.trimIndent()
        )
        assertTrue(tidakAda.message!!.contains("tidak ada di program ini"))

        val pilihanDobel = galatDari(
            """
            layar "Pengaturan"
            pilih satu ukuran "Ukuran" "Besar" "Besar"
            selesai layar
            """.trimIndent()
        )
        assertTrue(pilihanDobel.message!!.contains("terbaca dobel"))

        val daftarHilang = galatDari(
            """
            layar "Belanja"
            daftar menu dalam belanja ketuk pilihBarang
            selesai layar
            fungsi pilihBarang barang
                ucapkan barang
            selesai fungsi
            """.trimIndent()
        )
        assertTrue(daftarHilang.message!!.contains("belum dibuat"))
    }

    @Test
    fun isianNamaDobelDanNamaBawaanDitolak() {
        val dobel = galatDari(
            """
            layar "Warung"
            isian nama "Nama pembeli"
            isian nama "Nama lain"
            selesai layar
            """.trimIndent()
        )
        assertTrue(dobel.message!!.contains("dipakai dua kali"))

        val bawaan = galatDari(
            """
            layar "Warung"
            isian panjang "Panjang"
            selesai layar
            """.trimIndent()
        )
        assertTrue(bawaan.message!!.contains("sudah dipakai bahasa kita"))
    }

    @Test
    fun ubahTetapDanUbahBelumDibuatDitolak() {
        val tetap = galatDari(
            """
            tetap ongkir sama dengan 2000
            ubah ongkir sama dengan 3000
            """.trimIndent()
        )
        assertEquals(2, tetap.baris)
        assertTrue(tetap.message!!.contains("bersifat tetap"))

        val belum = galatDari("ubah pilihan sama dengan \"Nasi\"")
        assertTrue(belum.message!!.contains("belum dibuat"))
    }

    @Test
    fun ubahKeadaanGlobalDariFungsiBekerja() {
        val hasil = Bahasa.jalankan(
            """
            buat pilihan sama dengan "belum dipilih"
            fungsi pilih menu
                ubah pilihan sama dengan menu
            selesai fungsi
            pilih "Nasi ayam"
            ucapkan pilihan
            """.trimIndent(),
            BahasaHostSederhana()
        ).keluaran
        assertEquals(listOf("Nasi ayam"), hasil)
    }

    @Test
    fun periksaIkutMemeriksaKataTampilan() {
        try {
            Bahasa.periksa(
                """
                layar "Warung"
                baris menu "Nasi ayam" "Nasi ayam" ketuk pilih
                selesai layar
                fungsi pilih menu
                    ucapkan menu
                selesai fungsi
                """.trimIndent()
            )
            fail("Keterangan sama dengan judul harus ditolak")
        } catch (e: BahasaError) {
            assertTrue(e.message!!.contains("terbaca dobel"))
        }
    }

    @Test
    fun layarKosongDanBlokBelumDitutupDitolak() {
        val kosong = galatDari(
            """
            layar "Warung"
            selesai layar
            """.trimIndent()
        )
        assertTrue(kosong.message!!.contains("masih kosong"))

        val belumDitutup = galatDari(
            """
            layar "Warung"
            judul "Menu hari ini"
            """.trimIndent()
        )
        assertTrue(belumDitutup.message!!.contains("selesai layar"))
    }

    private fun galatDari(kode: String): BahasaError {
        try {
            Bahasa.bukaSesi(kode, BahasaHostSederhana())
        } catch (e: BahasaError) {
            return e
        }
        fail("Program seharusnya gagal")
        throw AssertionError("tidak tercapai")
    }
}
