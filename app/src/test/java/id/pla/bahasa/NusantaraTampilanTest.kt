package id.pla.bahasa

import android.graphics.Bitmap
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.semantics.SemanticsProperties
import androidx.compose.ui.test.SemanticsMatcher
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.hasClickAction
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

        // Setiap simpul bisa diklik berlabel, dan tidak ada label
        // yang terbaca dobel seperti "emoji emoji".
        val simpulKlik = composeRule.onAllNodes(hasClickAction())
            .fetchSemanticsNodes()
        assertTrue("harus ada simpul bisa diklik", simpulKlik.isNotEmpty())
        for (simpul in simpulKlik) {
            val label = simpul.config.getOrElse(
                SemanticsProperties.ContentDescription
            ) { emptyList() }.joinToString(" ")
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

        simpanTangkapanLayar("beranda-nusantara.png")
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
