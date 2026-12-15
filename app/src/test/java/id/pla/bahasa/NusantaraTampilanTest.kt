package id.pla.bahasa

import android.graphics.Bitmap
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.semantics.SemanticsProperties
import androidx.compose.ui.test.SemanticsMatcher
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.hasClickAction
import androidx.compose.ui.test.hasContentDescription
import androidx.compose.ui.test.hasScrollAction
import androidx.compose.ui.test.hasSetTextAction
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.performScrollTo
import androidx.compose.ui.test.performScrollToNode
import androidx.compose.ui.test.performTextInput
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onAllNodesWithText
import androidx.compose.ui.test.onNodeWithContentDescription
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.performClick
import java.io.File
import java.io.FileOutputStream
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

/**
 * Bukti aturan tampilan tetap Bos rasa pada aplikasi Nusantara:
 * nama tampil dan terbaca satu kali, tidak ada sisa nama kerja
 * lama, label TalkBack bersih, dan tangkapan layar hasil render
 * disimpan untuk diperiksa sebelum bilang selesai.
 */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [34])
@GraphicsMode(GraphicsMode.Mode.NATIVE)
class NusantaraTampilanTest {

    @get:Rule
    val composeRule = createAndroidComposeRule<MainActivity>()

    private fun simpanTangkapanLayar(namaBerkas: String) {
        // Tangkapan layar adalah bukti pendukung. Pemeriksaan label
        // tetap wajib dan tidak ikut gugur bila render gagal.
        val gambar: Bitmap? = try {
            composeRule.onRoot().captureToImage().asAndroidBitmap()
        } catch (e: Throwable) {
            println("captureToImage gagal, mencoba gambar jendela: ${e.message}")
            try {
                val akar = composeRule.activity.window.decorView
                val lebar = if (akar.width > 0) akar.width else 1080
                val tinggi = if (akar.height > 0) akar.height else 1920
                akar.measure(
                    android.view.View.MeasureSpec.makeMeasureSpec(
                        lebar, android.view.View.MeasureSpec.EXACTLY
                    ),
                    android.view.View.MeasureSpec.makeMeasureSpec(
                        tinggi, android.view.View.MeasureSpec.EXACTLY
                    )
                )
                akar.layout(0, 0, lebar, tinggi)
                val bitmap = Bitmap.createBitmap(
                    lebar, tinggi, Bitmap.Config.ARGB_8888
                )
                akar.draw(android.graphics.Canvas(bitmap))
                bitmap
            } catch (e2: Throwable) {
                println("Tangkapan layar gagal dibuat: ${e2.message}")
                null
            }
        }
        if (gambar == null) return
        try {
            val folder = File("build/tangkapan-layar")
            folder.mkdirs()
            FileOutputStream(File(folder, namaBerkas)).use { aliran ->
                gambar.compress(Bitmap.CompressFormat.PNG, 100, aliran)
            }
            println("Tangkapan layar tersimpan: $namaBerkas")
        } catch (e: Throwable) {
            println("Tangkapan layar gagal disimpan: ${e.message}")
        }
    }

    @Test
    fun berandaNamaSatuKaliDanLabelBersih() {
        composeRule.waitForIdle()

        // Nama aplikasi tampil satu kali di beranda.
        assertEquals(
            1,
            composeRule.onAllNodesWithText("Nusantara").fetchSemanticsNodes().size
        )
        // Tidak ada sisa nama kerja lama di mana pun.
        assertEquals(
            0,
            composeRule.onAllNodesWithText("PLA Bahasa", substring = true)
                .fetchSemanticsNodes().size
        )
        // Nama panel yang diumumkan pembaca layar adalah Nusantara.
        composeRule.onNode(
            SemanticsMatcher.expectValue(
                SemanticsProperties.PaneTitle, "Nusantara"
            )
        ).assertExists()
        // Versi tampil satu kali.
        assertEquals(
            1,
            composeRule.onAllNodesWithText("Versi aplikasi")
                .fetchSemanticsNodes().size
        )

        periksaLabelKlikBersih()

        simpanTangkapanLayar("beranda-nusantara.png")
    }

    /** Setiap simpul bisa diklik berlabel bersih, tanpa dobel. */
    private fun periksaLabelKlikBersih() {
        val simpulKlik = composeRule.onAllNodes(hasClickAction())
            .fetchSemanticsNodes()
        assertTrue("harus ada simpul bisa diklik", simpulKlik.isNotEmpty())
        for (simpul in simpulKlik) {
            // Label yang didengar TalkBack bisa berupa keterangan
            // isi (baris menu) atau teks tombol itu sendiri.
            val keteranganIsi = simpul.config.getOrElse(
                SemanticsProperties.ContentDescription
            ) { emptyList() }
            val teksSimpul = simpul.config.getOrElse(
                SemanticsProperties.Text
            ) { emptyList() }.map { it.text }
            val label = (keteranganIsi + teksSimpul).joinToString(" ")
            assertTrue("simpul bisa diklik wajib berlabel", label.isNotBlank())
            assertFalse(
                "label tidak boleh berisi kata emoji: $label",
                label.contains("emoji", ignoreCase = true)
            )
            val kata = label.lowercase().split(Regex("[^a-z]+"))
                .filter { it.isNotEmpty() }
            for (i in 0 until kata.size - 1) {
                assertFalse(
                    "label terbaca dobel: $label",
                    kata[i] == kata[i + 1]
                )
            }
        }
    }

    private fun bukaContohLayar(judulContoh: String, keterangan: String) {
        composeRule.waitForIdle()
        composeRule.onNodeWithContentDescription(
            "Program contoh, ${ContohProgramBahasa.semua.size} program siap jalan"
        ).performClick()
        composeRule.waitForIdle()
        composeRule.onNode(hasScrollAction())
            .performScrollToNode(
                hasContentDescription("$judulContoh, $keterangan")
            )
        composeRule.onNodeWithContentDescription("$judulContoh, $keterangan")
            .performClick()
        composeRule.waitForIdle()
        composeRule.onAllNodesWithText("Jalankan program")[0]
            .performScrollTo()
            .performClick()
    }

    private fun tungguTeks(teks: String) {
        // Pengumuman status hidup terbaca sebagai keterangan isi,
        // tulisan biasa terbaca sebagai teks; keduanya diterima.
        try {
            composeRule.waitUntil(timeoutMillis = 10_000) {
                // Program berjalan di benang lain dan hasilnya
                // dikirim ke benang utama; jalankan antreannya.
                org.robolectric.Shadows.shadowOf(
                    android.os.Looper.getMainLooper()
                ).idle()
                composeRule.onAllNodesWithText(teks)
                    .fetchSemanticsNodes().isNotEmpty() ||
                    composeRule.onAllNodes(hasContentDescription(teks))
                        .fetchSemanticsNodes().isNotEmpty()
            }
        } catch (e: Throwable) {
            throw AssertionError("Menunggu teks tidak muncul: $teks", e)
        }
        composeRule.waitForIdle()
    }

    @Test
    fun layarWarungNusantaraNyataBisaDiketukDanDiisi() {
        bukaContohLayar("Warung Nusantara", "Layar menu bisa diketuk")
        tungguTeks("Menu hari ini")

        // Nama layar tampil satu kali di bilah atas.
        assertEquals(
            1,
            composeRule.onAllNodesWithText("Warung Nusantara")
                .fetchSemanticsNodes().size
        )
        composeRule.onNode(
            SemanticsMatcher.expectValue(
                SemanticsProperties.PaneTitle, "Warung Nusantara"
            )
        ).assertExists()
        for (label in listOf(
            "Menu hari ini",
            "Pilih menu, lalu isi nama pembeli."
        )) {
            assertEquals(
                "label $label harus tampil satu kali",
                1,
                composeRule.onAllNodesWithText(label).fetchSemanticsNodes().size
            )
        }
        assertEquals(
            1,
            composeRule.onAllNodes(
                hasContentDescription("Nasi ayam, Rp15.000")
            ).fetchSemanticsNodes().size
        )
        periksaLabelKlikBersih()
        simpanTangkapanLayar("layar-warung-nusantara.png")

        // Ketuk baris menu: keadaan berubah dan hasil diumumkan.
        composeRule.onNodeWithContentDescription("Nasi ayam, Rp15.000")
            .performClick()
        tungguTeks("Menu dipilih: Nasi ayam")
        composeRule.onNode(hasScrollAction())
            .performScrollToNode(hasText("Dipilih Nasi ayam"))
        composeRule.waitForIdle()
        assertEquals(
            1,
            composeRule.onAllNodesWithText("Dipilih Nasi ayam")
                .fetchSemanticsNodes().size
        )

        // Isi isian, lalu ketuk tombol: pesanan dibaca program.
        composeRule.onNode(hasScrollAction())
            .performScrollToNode(hasSetTextAction())
        composeRule.waitForIdle()
        // Label isian tidak dobel: paling banyak satu simpul teks
        // berlabel itu, dan kolomnya sendiri bisa diisi.
        assertTrue(
            composeRule.onAllNodesWithText("Nama pembeli")
                .fetchSemanticsNodes().size <= 1
        )
        composeRule.onNode(hasSetTextAction()).performTextInput("Rasa")
        composeRule.onNode(hasScrollAction())
            .performScrollToNode(hasText("Pesan sekarang"))
        composeRule.waitForIdle()
        assertEquals(
            1,
            composeRule.onAllNodesWithText("Pesan sekarang")
                .fetchSemanticsNodes().size
        )
        composeRule.onAllNodesWithText("Pesan sekarang")[0].performClick()
        tungguTeks("Pesanan diterima untuk Rasa")
        assertEquals(
            1,
            composeRule.onAllNodesWithText("Pesanan Nasi ayam untuk Rasa")
                .fetchSemanticsNodes().size
        )
        periksaLabelKlikBersih()
        // Bukti gambar diambil dari atas layar supaya tidak ada
        // tulisan terpotong di tepi guliran.
        composeRule.onNode(hasScrollAction())
            .performScrollToNode(hasText("Menu hari ini"))
        composeRule.waitForIdle()
        simpanTangkapanLayar("layar-warung-sesudah-pesan.png")
    }

    @Test
    fun layarPlaSederhanaNyataDariNusantara() {
        bukaContohLayar("Layar PLA sederhana", "Layar PLA ditulis Nusantara")
        tungguTeks("Menu utama")

        assertEquals(
            1,
            composeRule.onAllNodesWithText("PLA Sederhana")
                .fetchSemanticsNodes().size
        )
        for (menu in listOf(
            "Deteksi Warna, Kenali warna benda",
            "Deteksi Wajah, Foto wajah otomatis",
            "Cek Uang, Kenali pecahan uang"
        )) {
            assertEquals(
                "baris $menu harus tampil satu kali",
                1,
                composeRule.onAllNodes(hasContentDescription(menu))
                    .fetchSemanticsNodes().size
            )
        }
        composeRule.onNode(hasScrollAction())
            .performScrollToNode(
                hasContentDescription("Bantuan, Cara memakai aplikasi")
            )
        composeRule.waitForIdle()
        assertEquals(
            1,
            composeRule.onAllNodes(
                hasContentDescription("Bantuan, Cara memakai aplikasi")
            ).fetchSemanticsNodes().size
        )
        composeRule.onNode(hasScrollAction())
            .performScrollToNode(hasText("Menu utama"))
        composeRule.waitForIdle()
        periksaLabelKlikBersih()
        simpanTangkapanLayar("layar-pla-sederhana.png")

        composeRule.onNodeWithContentDescription("Cek Uang, Kenali pecahan uang")
            .performClick()
        tungguTeks("Cek Uang siap dibuka")
        composeRule.onNode(hasScrollAction())
            .performScrollToNode(hasText("Menu Cek Uang dipilih"))
        composeRule.waitForIdle()
        assertEquals(
            1,
            composeRule.onAllNodesWithText("Menu Cek Uang dipilih")
                .fetchSemanticsNodes().size
        )
    }

    @Test
    fun layarBelanjaDinamisBarisLahirDariData() {
        bukaContohLayar("Belanja dinamis", "Daftar menu lahir dari data")
        tungguTeks("Isi belanja")

        assertEquals(
            1,
            composeRule.onAllNodesWithText("Belanja Hari Ini")
                .fetchSemanticsNodes().size
        )
        for (barang in listOf("Beras", "Gula", "Kopi")) {
            assertEquals(
                "baris $barang harus tampil satu kali",
                1,
                composeRule.onAllNodes(hasContentDescription(barang))
                    .fetchSemanticsNodes().size
            )
        }
        periksaLabelKlikBersih()
        simpanTangkapanLayar("layar-belanja-dinamis.png")

        composeRule.onNodeWithContentDescription("Beras").performClick()
        tungguTeks("Barang dipilih: Beras")

        // Tambah data lewat isian: baris baru lahir di daftar menu.
        composeRule.onNode(hasScrollAction())
            .performScrollToNode(hasSetTextAction())
        composeRule.waitForIdle()
        composeRule.onNode(hasSetTextAction()).performTextInput("Susu")
        composeRule.onNode(hasScrollAction())
            .performScrollToNode(hasText("Tambah barang"))
        composeRule.waitForIdle()
        composeRule.onAllNodesWithText("Tambah barang")[0].performClick()
        tungguTeks("Susu ditambahkan ke belanja")
        composeRule.onNode(hasScrollAction())
            .performScrollToNode(hasContentDescription("Susu"))
        composeRule.waitForIdle()
        assertEquals(
            1,
            composeRule.onAllNodes(hasContentDescription("Susu"))
                .fetchSemanticsNodes().size
        )
        periksaLabelKlikBersih()
        composeRule.onNode(hasScrollAction())
            .performScrollToNode(hasText("Isi belanja"))
        composeRule.waitForIdle()
        simpanTangkapanLayar("layar-belanja-dinamis-sesudah-tambah.png")
    }

    @Test
    fun layarPengaturanCentangPilihanDanPindahLayar() {
        bukaContohLayar(
            "Pengaturan dua layar",
            "Centang, pilihan, pindah layar"
        )
        tungguTeks("Suara aplikasi")

        assertEquals(
            1,
            composeRule.onAllNodesWithText("Pengaturan Suara")
                .fetchSemanticsNodes().size
        )
        for (label in listOf("Suara aktif", "Ukuran suara", "Kecil", "Sedang", "Besar")) {
            assertEquals(
                "label $label harus tampil satu kali",
                1,
                composeRule.onAllNodes(hasContentDescription(label))
                    .fetchSemanticsNodes().size +
                    if (label == "Ukuran suara") {
                        composeRule.onAllNodesWithText(label)
                            .fetchSemanticsNodes().size
                    } else {
                        0
                    }
            )
        }
        periksaLabelKlikBersih()
        simpanTangkapanLayar("layar-pengaturan-dua-layar.png")

        // Matikan centang, pilih Besar, simpan: program membacanya.
        composeRule.onNodeWithContentDescription("Suara aktif").performClick()
        composeRule.onNode(hasScrollAction())
            .performScrollToNode(hasContentDescription("Besar"))
        composeRule.waitForIdle()
        composeRule.onNodeWithContentDescription("Besar").performClick()
        composeRule.onNode(hasScrollAction())
            .performScrollToNode(hasText("Simpan pengaturan"))
        composeRule.waitForIdle()
        composeRule.onAllNodesWithText("Simpan pengaturan")[0].performClick()
        tungguTeks("Suara mati, ukuran Besar")

        // Pindah ke layar kedua, lalu kembali.
        composeRule.onNode(hasScrollAction())
            .performScrollToNode(hasText("Buka rincian"))
        composeRule.waitForIdle()
        composeRule.onAllNodesWithText("Buka rincian")[0].performClick()
        tungguTeks("Rincian pilihan")
        assertEquals(
            1,
            composeRule.onAllNodesWithText("Rincian Pengaturan")
                .fetchSemanticsNodes().size
        )
        periksaLabelKlikBersih()
        simpanTangkapanLayar("layar-rincian-pengaturan.png")
        composeRule.onNode(hasScrollAction())
            .performScrollToNode(hasText("Kembali ke pengaturan"))
        composeRule.waitForIdle()
        composeRule.onAllNodesWithText("Kembali ke pengaturan")[0]
            .performClick()
        tungguTeks("Suara aplikasi")
        assertEquals(
            1,
            composeRule.onAllNodesWithText("Pengaturan Suara")
                .fetchSemanticsNodes().size
        )
    }

    @Test
    fun bantuanNamaResmiSatuKali() {
        composeRule.waitForIdle()
        composeRule.onNodeWithContentDescription("Bantuan, Cara memakai")
            .performClick()
        composeRule.waitForIdle()

        assertEquals(
            0,
            composeRule.onAllNodesWithText("nama kerja", substring = true)
                .fetchSemanticsNodes().size
        )
        assertEquals(
            0,
            composeRule.onAllNodesWithText("belum ditentukan", substring = true)
                .fetchSemanticsNodes().size
        )
        assertEquals(
            1,
            composeRule.onAllNodesWithText("Bahasa Nusantara", substring = true)
                .fetchSemanticsNodes().size
        )

        simpanTangkapanLayar("bantuan-nusantara.png")
    }

    @Test
    fun editorProfesionalLabelSatuKali() {
        composeRule.waitForIdle()
        composeRule.onNodeWithContentDescription("Tulis program, Editor dan jalankan")
            .performClick()
        composeRule.waitForIdle()

        for (label in listOf(
            "Posisi kursor",
            "Jalankan program",
            "Periksa program",
            "Dengarkan program",
            "Sisipkan kata kunci"
        )) {
            assertEquals(
                "label $label harus tampil satu kali",
                1,
                composeRule.onAllNodesWithText(label).fetchSemanticsNodes().size
            )
        }
        assertEquals(
            0,
            composeRule.onAllNodesWithText("PLA Bahasa", substring = true)
                .fetchSemanticsNodes().size
        )

        simpanTangkapanLayar("editor-nusantara.png")
    }
}
