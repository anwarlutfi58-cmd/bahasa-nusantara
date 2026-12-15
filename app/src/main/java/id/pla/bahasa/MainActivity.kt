package id.pla.bahasa

import android.os.Bundle
import android.speech.tts.TextToSpeech
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateMapOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalClipboardManager
import androidx.compose.ui.text.AnnotatedString
import androidx.compose.ui.text.TextRange
import androidx.compose.ui.text.input.TextFieldValue
import androidx.compose.ui.unit.sp
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.unit.dp
import id.pla.design.PlaCheckRow
import id.pla.design.PlaChoiceRow
import id.pla.design.PlaHairline
import id.pla.design.PlaIcons
import id.pla.design.PlaInfoRow
import id.pla.design.PlaLiveStatus
import id.pla.design.PlaLoading
import id.pla.design.PlaMenuRow
import id.pla.design.PlaPrimaryButton
import id.pla.design.PlaScreen
import id.pla.design.PlaSecondaryButton
import id.pla.design.PlaSectionTitle
import id.pla.design.PlaSpacing
import id.pla.design.PlaTheme
import id.pla.design.PlaTopBar
import java.util.Locale
import java.util.concurrent.CompletableFuture
import java.util.concurrent.ExecutionException
import java.util.concurrent.atomic.AtomicBoolean
import kotlin.concurrent.thread
import kotlin.math.ceil
import kotlin.math.floor
import kotlin.random.Random

/**
 * Nusantara adalah aplikasi uji Bahasa Nusantara, bahasa
 * pemrograman kita sendiri. Nama resmi Nusantara diputuskan
 * Bos rasa pada 15 Desember 2026.
 *
 * Tampilan memakai sistem desain PLA yang sama dengan aplikasi lain:
 * beranda langsung daftar baris seragam, teks pendek, mode gelap
 * mengikuti sistem, dan satu baris satu perhentian pembaca layar.
 * Program berjalan penuh di HP tanpa internet. Keluaran ditampilkan
 * dan dibacakan; pertanyaan program dijawab lewat dialog yang jelas.
 */
class MainActivity : ComponentActivity() {

    private sealed interface Layar {
        data object Beranda : Layar
        data object DaftarContoh : Layar
        data class DetailContoh(val nomor: Int) : Layar
        data object Editor : Layar
        data object LayarProgram : Layar
        data object KataKunci : Layar
        data object Bantuan : Layar
    }

    private data class PermintaanMasukan(
        val pertanyaan: String,
        val jawaban: CompletableFuture<String?>
    )

    private var layar by mutableStateOf<Layar>(Layar.Beranda)
    private var isiEditor by mutableStateOf(TextFieldValue(""))
    private val kodeEditor: String get() = isiEditor.text
    private var ukuranHurufKode by mutableStateOf(17)
    private var dialogKataKunci by mutableStateOf(false)
    private var sedangJalan by mutableStateOf(false)
    private var status by mutableStateOf<String?>(null)
    private var statusSalah by mutableStateOf(false)
    private var permintaanMasukan by mutableStateOf<PermintaanMasukan?>(null)
    private var jawabanMasukan by mutableStateOf("")
    private val keluaran = mutableStateListOf<String>()
    private var sesiProgram by mutableStateOf<SesiNusantara?>(null)
    private var asalLayarProgram by mutableStateOf<Layar>(Layar.Beranda)
    private val nilaiIsianLayar = mutableStateMapOf<String, String>()
    private var penyegarLayar by mutableStateOf(0)

    private var mesinSuara: TextToSpeech? = null
    private var suaraSiap = false
    private var benangProgram: Thread? = null
    private val dibatalkan = AtomicBoolean(false)

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val draf = getSharedPreferences(PREFS, MODE_PRIVATE)
            .getString(KUNCI_DRAF, null)
            ?: ContohProgramBahasa.semua.first().kode
        isiEditor = TextFieldValue(draf, TextRange(draf.length))
        ukuranHurufKode = getSharedPreferences(PREFS, MODE_PRIVATE)
            .getInt(KUNCI_UKURAN_HURUF, 17)
        siapkanSuara()

        setContent {
            PlaTheme {
                Surface(
                    modifier = Modifier.fillMaxSize(),
                    color = MaterialTheme.colorScheme.background
                ) {
                    val layarSekarang = layar
                    key(layarSekarang.toString()) {
                        PlaScreen(title = judulLayar(layarSekarang)) {
                            when (layarSekarang) {
                                Layar.Beranda -> LayarBeranda()
                                Layar.DaftarContoh -> LayarDaftarContoh()
                                is Layar.DetailContoh -> LayarDetailContoh(layarSekarang.nomor)
                                Layar.Editor -> LayarEditor()
                                Layar.LayarProgram -> LayarProgramNusantara()
                                Layar.KataKunci -> LayarKataKunci()
                                Layar.Bantuan -> LayarBantuan()
                            }
                        }
                    }
                    DialogMasukan()
                    DialogSisipKataKunci()
                }
            }
        }
    }

    override fun onDestroy() {
        hentikanProgram(umumkan = false)
        mesinSuara?.stop()
        mesinSuara?.shutdown()
        mesinSuara = null
        super.onDestroy()
    }

    private fun judulLayar(layar: Layar): String = when (layar) {
        Layar.Beranda -> "Nusantara"
        Layar.DaftarContoh -> "Program contoh"
        is Layar.DetailContoh -> ContohProgramBahasa.semua[layar.nomor].judul
        Layar.Editor -> "Tulis program"
        Layar.LayarProgram -> sesiProgram?.layar?.judul ?: "Layar program"
        Layar.KataKunci -> "Kata kunci"
        Layar.Bantuan -> "Bantuan"
    }

    @Composable
    private fun LayarBeranda() {
        Column(modifier = Modifier.fillMaxSize()) {
            PlaTopBar(
                title = "Nusantara",
                actionIcon = PlaIcons.Help,
                actionLabel = "Buka Bantuan",
                onAction = { layar = Layar.Bantuan }
            )
            LazyColumn(
                modifier = Modifier.fillMaxSize(),
                contentPadding = PaddingValues(horizontal = PlaSpacing.screenMargin)
            ) {
                item {
                    PlaMenuRow(
                        icon = PlaIcons.Apps,
                        title = "Program contoh",
                        subtitle = "${ContohProgramBahasa.semua.size} program siap jalan",
                        onClickLabel = "Buka Program contoh"
                    ) { layar = Layar.DaftarContoh }
                    PlaHairline()
                }
                item {
                    PlaMenuRow(
                        icon = PlaIcons.FileApk,
                        title = "Tulis program",
                        subtitle = "Editor dan jalankan",
                        onClickLabel = "Buka Tulis program"
                    ) { layar = Layar.Editor }
                    PlaHairline()
                }
                item {
                    PlaMenuRow(
                        icon = PlaIcons.Search,
                        title = "Kata kunci",
                        subtitle = "${ARTI_KATA_KUNCI.size} kata aturan ${BahasaSpesifikasi.VERSI_ATURAN}",
                        onClickLabel = "Buka Kata kunci"
                    ) { layar = Layar.KataKunci }
                    PlaHairline()
                }
                item {
                    PlaMenuRow(
                        icon = PlaIcons.Help,
                        title = "Bantuan",
                        subtitle = "Cara memakai",
                        onClickLabel = "Buka Bantuan"
                    ) { layar = Layar.Bantuan }
                }
                item {
                    PlaSectionTitle("Keadaan")
                    PlaInfoRow("Aturan bahasa", "Versi ${BahasaSpesifikasi.VERSI_ATURAN}")
                    PlaInfoRow("Versi aplikasi", versiAplikasi())
                    PlaInfoRow("Internet", "Tidak perlu")
                    PlaLiveStatus(status, isError = statusSalah)
                }
            }
        }
    }

    @Composable
    private fun LayarDaftarContoh() {
        BackHandler { layar = Layar.Beranda }
        Column(modifier = Modifier.fillMaxSize()) {
            PlaTopBar(title = "Program contoh", onBack = { layar = Layar.Beranda })
            LazyColumn(
                modifier = Modifier.fillMaxSize(),
                contentPadding = PaddingValues(horizontal = PlaSpacing.screenMargin)
            ) {
                itemsIndexed(ContohProgramBahasa.semua) { nomor, contoh ->
                    PlaMenuRow(
                        icon = PlaIcons.Open,
                        title = contoh.judul,
                        subtitle = contoh.keterangan,
                        onClickLabel = "Buka ${contoh.judul}"
                    ) { layar = Layar.DetailContoh(nomor) }
                    if (nomor < ContohProgramBahasa.semua.lastIndex) PlaHairline()
                }
            }
        }
    }

    @Composable
    private fun LayarDetailContoh(nomor: Int) {
        val contoh = ContohProgramBahasa.semua[nomor]
        BackHandler { layar = Layar.DaftarContoh }
        Column(modifier = Modifier.fillMaxSize()) {
            PlaTopBar(title = contoh.judul, onBack = { layar = Layar.DaftarContoh })
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .verticalScroll(rememberScrollState())
                    .padding(horizontal = PlaSpacing.screenMargin)
            ) {
                Text(
                    contoh.keterangan,
                    style = MaterialTheme.typography.bodyMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant
                )
                PlaSectionTitle("Program")
                KotakKode(contoh.kode)
                Spacer(Modifier.height(PlaSpacing.m))
                PlaPrimaryButton(
                    text = "Jalankan program",
                    icon = PlaIcons.Check,
                    enabled = !sedangJalan,
                    onClick = { jalankanProgram(contoh.kode, contoh.judul, Layar.DetailContoh(nomor)) }
                )
                Spacer(Modifier.height(PlaSpacing.s))
                PlaSecondaryButton(
                    text = "Salin ke editor",
                    icon = PlaIcons.FileApk,
                    onClick = {
                        ubahKodeEditor(contoh.kode)
                        layar = Layar.Editor
                        umumkanStatus("Program disalin ke editor", salah = false)
                    }
                )
                BagianKeluaran()
                Spacer(Modifier.height(PlaSpacing.l))
            }
        }
    }

    @Composable
    private fun LayarEditor() {
        BackHandler { layar = Layar.Beranda }
        Column(modifier = Modifier.fillMaxSize()) {
            PlaTopBar(title = "Tulis program", onBack = { layar = Layar.Beranda })
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .verticalScroll(rememberScrollState())
                    .padding(horizontal = PlaSpacing.screenMargin)
            ) {
                val jumlahBaris = kodeEditor.count { it == '\n' } + 1
                val posisiKursor = isiEditor.selection.start
                    .coerceIn(0, kodeEditor.length)
                val barisKursor = kodeEditor.substring(0, posisiKursor)
                    .count { it == '\n' } + 1
                PlaInfoRow("Posisi kursor", "Baris $barisKursor dari $jumlahBaris")
                OutlinedTextField(
                    value = isiEditor,
                    onValueChange = { nilai ->
                        isiEditor = nilai
                        simpanDraf(nilai.text)
                    },
                    label = { Text("Isi program") },
                    placeholder = { Text("ucapkan \"Halo\"") },
                    supportingText = { Text("Satu perintah satu baris") },
                    modifier = Modifier
                        .fillMaxWidth()
                        .heightIn(min = 280.dp)
                        .semantics { contentDescription = "Isi program" },
                    textStyle = MaterialTheme.typography.bodyLarge.copy(
                        fontFamily = FontFamily.Monospace,
                        fontSize = ukuranHurufKode.sp,
                        lineHeight = (ukuranHurufKode + 7).sp
                    ),
                    minLines = 10
                )
                Spacer(Modifier.height(PlaSpacing.m))
                PlaPrimaryButton(
                    text = "Jalankan program",
                    icon = PlaIcons.Check,
                    enabled = !sedangJalan && kodeEditor.isNotBlank(),
                    onClick = { jalankanProgram(kodeEditor, "Program Bos", Layar.Editor) }
                )
                Spacer(Modifier.height(PlaSpacing.s))
                PlaSecondaryButton(
                    text = "Periksa program",
                    icon = PlaIcons.Search,
                    enabled = !sedangJalan && kodeEditor.isNotBlank(),
                    onClick = { periksaProgram() }
                )
                Spacer(Modifier.height(PlaSpacing.s))
                PlaSecondaryButton(
                    text = "Dengarkan program",
                    icon = PlaIcons.Open,
                    enabled = kodeEditor.isNotBlank(),
                    onClick = { dengarkanProgram() }
                )
                Spacer(Modifier.height(PlaSpacing.s))
                PlaSecondaryButton(
                    text = "Sisipkan kata kunci",
                    icon = PlaIcons.Apps,
                    onClick = { dialogKataKunci = true }
                )
                Spacer(Modifier.height(PlaSpacing.s))
                PlaSecondaryButton(
                    text = "Ukuran huruf kode: ${namaUkuranHuruf()}",
                    icon = PlaIcons.Refresh,
                    onClick = { gantiUkuranHuruf() }
                )
                Spacer(Modifier.height(PlaSpacing.s))
                PlaSecondaryButton(
                    text = "Isi contoh awal",
                    icon = PlaIcons.Refresh,
                    onClick = {
                        ubahKodeEditor(ContohProgramBahasa.semua.first().kode)
                        umumkanStatus("Contoh awal dimuat", salah = false)
                    }
                )
                Spacer(Modifier.height(PlaSpacing.s))
                PlaSecondaryButton(
                    text = "Bersihkan editor",
                    icon = PlaIcons.Trash,
                    onClick = {
                        ubahKodeEditor("")
                        umumkanStatus("Editor dibersihkan", salah = false)
                    }
                )
                BagianKeluaran()
                Spacer(Modifier.height(PlaSpacing.l))
            }
        }
    }

    private fun namaUkuranHuruf(): String = when (ukuranHurufKode) {
        14 -> "Kecil"
        20 -> "Besar"
        else -> "Sedang"
    }

    private fun gantiUkuranHuruf() {
        ukuranHurufKode = when (ukuranHurufKode) {
            14 -> 17
            17 -> 20
            else -> 14
        }
        getSharedPreferences(PREFS, MODE_PRIVATE)
            .edit()
            .putInt(KUNCI_UKURAN_HURUF, ukuranHurufKode)
            .apply()
        umumkanStatus("Ukuran huruf kode ${namaUkuranHuruf()}", salah = false)
    }

    /** Memeriksa tulisan program tanpa menjalankannya. */
    private fun periksaProgram() {
        try {
            Bahasa.periksa(kodeEditor)
            val pesan = "Program benar. Siap dijalankan."
            umumkanStatus(pesan, salah = false)
            bicarakan(pesan, potongAntrean = true)
        } catch (e: BahasaError) {
            val pesan = e.message ?: "Program belum benar"
            umumkanStatus(pesan, salah = true)
            bicarakan(pesan, potongAntrean = true)
        }
    }

    /** Membacakan program baris demi baris dengan nomor barisnya. */
    private fun dengarkanProgram() {
        val baris = kodeEditor.lines()
        bicarakan(
            "Program ${baris.size} baris. " +
                baris.mapIndexed { nomor, isi ->
                    "Baris ${nomor + 1}: ${isi.trim().ifBlank { "kosong" }}."
                }.joinToString(" "),
            potongAntrean = true
        )
    }

    /** Menyisipkan kata di posisi kursor editor. */
    private fun sisipkanKata(kata: String) {
        val teks = isiEditor.text
        val awal = isiEditor.selection.start.coerceIn(0, teks.length)
        val akhir = isiEditor.selection.end.coerceIn(awal, teks.length)
        val sebelum = teks.substring(0, awal)
        val sesudah = teks.substring(akhir)
        val awalan = if (sebelum.isEmpty() || sebelum.endsWith(" ") ||
            sebelum.endsWith("\n")
        ) "" else " "
        val sisipan = "$awalan$kata "
        val baru = sebelum + sisipan + sesudah
        isiEditor = TextFieldValue(
            baru,
            TextRange(sebelum.length + sisipan.length)
        )
        simpanDraf(baru)
        umumkanStatus("Kata $kata disisipkan di editor", salah = false)
    }

    @Composable
    private fun DialogSisipKataKunci() {
        if (!dialogKataKunci) return
        AlertDialog(
            onDismissRequest = { dialogKataKunci = false },
            title = { Text("Sisipkan kata kunci") },
            text = {
                LazyColumn {
                    items(ARTI_KATA_KUNCI) { (kata, arti) ->
                        PlaMenuRow(
                            icon = PlaIcons.Open,
                            title = kata,
                            subtitle = arti,
                            onClickLabel = "Sisipkan kata $kata"
                        ) {
                            dialogKataKunci = false
                            sisipkanKata(kata)
                        }
                    }
                }
            },
            confirmButton = {},
            dismissButton = {
                TextButton(onClick = { dialogKataKunci = false }) {
                    Text("Tutup")
                }
            }
        )
    }

    @Composable
    private fun BagianKeluaran() {
        PlaSectionTitle("Keluaran")
        if (sedangJalan) {
            PlaLoading("Program berjalan")
            PlaSecondaryButton(
                text = "Hentikan program",
                icon = PlaIcons.Close,
                onClick = { hentikanProgram(umumkan = true) }
            )
            Spacer(Modifier.height(PlaSpacing.s))
        }
        if (keluaran.isEmpty() && !sedangJalan) {
            Text(
                "Belum ada keluaran",
                style = MaterialTheme.typography.bodyMedium,
                color = MaterialTheme.colorScheme.onSurfaceVariant
            )
        } else {
            keluaran.forEach { baris ->
                Text(
                    baris,
                    style = MaterialTheme.typography.bodyLarge,
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(vertical = PlaSpacing.xs)
                        .semantics { contentDescription = baris }
                )
                PlaHairline(insetStart = false)
            }
        }
        if (keluaran.isNotEmpty()) {
            val papanKlip = LocalClipboardManager.current
            Spacer(Modifier.height(PlaSpacing.s))
            PlaSecondaryButton(
                text = "Salin keluaran",
                icon = PlaIcons.FileApk,
                onClick = {
                    papanKlip.setText(AnnotatedString(keluaran.joinToString("\n")))
                    umumkanStatus("Keluaran disalin", salah = false)
                }
            )
            Spacer(Modifier.height(PlaSpacing.s))
            PlaSecondaryButton(
                text = "Bersihkan keluaran",
                icon = PlaIcons.Trash,
                onClick = {
                    keluaran.clear()
                    umumkanStatus("Keluaran dibersihkan", salah = false)
                }
            )
        }
        PlaLiveStatus(status, isError = statusSalah)
    }

    @Composable
    private fun KotakKode(kode: String) {
        Surface(
            color = MaterialTheme.colorScheme.surfaceContainerLow,
            shape = MaterialTheme.shapes.medium,
            modifier = Modifier.fillMaxWidth()
        ) {
            Text(
                kode,
                style = MaterialTheme.typography.bodyMedium.copy(
                    fontFamily = FontFamily.Monospace
                ),
                modifier = Modifier
                    .padding(PlaSpacing.m)
                    .semantics { contentDescription = "Isi program. $kode" }
            )
        }
    }

    /**
     * Layar nyata hasil kata tampilan Nusantara. Setiap unsur
     * program menjadi satu unsur antarmuka PLA yang seragam:
     * baris menu satu perhentian pembaca layar, tombol berlabel
     * satu kali, isian berlabel satu kali, judul sebagai judul.
     * Judul layar hanya tampil di bilah atas, tidak diulang di
     * isi layar. Hasil ketukan diumumkan satu kali lewat status
     * dan suara, dan tulisan keadaan dibaca ulang dari sesi.
     */
    @Composable
    private fun LayarProgramNusantara() {
        val sesi = sesiProgram
        // Layar yang tampil mengikuti tumpukan layar program:
        // buka layar dan tutup layar di program memindahkannya.
        val penyegar = penyegarLayar
        val layarNusantara = if (penyegar < 0) null else sesi?.layarSekarang()
        BackHandler { kembaliDariLayarProgram() }
        Column(modifier = Modifier.fillMaxSize()) {
            PlaTopBar(
                title = layarNusantara?.judul ?: "Layar program",
                onBack = { kembaliDariLayarProgram() }
            )
            if (sesi == null || layarNusantara == null) {
                Column(
                    modifier = Modifier
                        .fillMaxSize()
                        .padding(horizontal = PlaSpacing.screenMargin)
                ) {
                    Text(
                        "Layar program belum dibuka",
                        style = MaterialTheme.typography.bodyLarge
                    )
                    Spacer(Modifier.height(PlaSpacing.m))
                    PlaPrimaryButton(
                        text = "Kembali",
                        icon = PlaIcons.Check,
                        onClick = { layar = asalLayarProgram }
                    )
                }
                return@Column
            }
            val barisTombolPertama = layarNusantara.unsur
                .filterIsInstance<TombolNusantara>()
                .firstOrNull()?.baris
            // Pengumuman hasil ketukan selalu terpasang di atas
            // daftar supaya pembaca layar mendengarnya satu kali
            // tanpa harus menggulir ke bawah.
            Column(
                modifier = Modifier.padding(
                    horizontal = PlaSpacing.screenMargin
                )
            ) {
                if (sedangJalan) {
                    PlaLoading("Program berjalan")
                }
                PlaLiveStatus(status, isError = statusSalah)
            }
            LazyColumn(
                modifier = Modifier.fillMaxSize(),
                contentPadding = PaddingValues(horizontal = PlaSpacing.screenMargin)
            ) {
                itemsIndexed(
                    layarNusantara.unsur,
                    key = { _, unsur -> unsur.baris }
                ) { nomor, unsur ->
                    UnsurLayarNusantara(
                        sesi = sesi,
                        unsur = unsur,
                        nomor = nomor,
                        nomorTerakhir = layarNusantara.unsur.lastIndex,
                        barisTombolPertama = barisTombolPertama
                    )
                }
                item {
                    Spacer(Modifier.height(PlaSpacing.l))
                }
            }
        }
    }

    @Composable
    private fun UnsurLayarNusantara(
        sesi: SesiNusantara,
        unsur: UnsurNusantara,
        nomor: Int,
        nomorTerakhir: Int,
        barisTombolPertama: Int?
    ) {
        // Keadaan penyegar dibaca di dalam unsur supaya tulisan
        // keadaan digambar ulang sesudah ketukan, tanpa mengganti
        // kunci unsur dan menghilangkan fokus pembaca layar.
        val penyegar = penyegarLayar
        if (penyegar < 0) return
        when (unsur) {
            is JudulNusantara -> Text(
                teksUnsur(sesi, unsur.namaNilai, unsur.teks, unsur.baris),
                style = MaterialTheme.typography.titleMedium,
                color = MaterialTheme.colorScheme.primary,
                modifier = Modifier
                    .padding(top = PlaSpacing.m, bottom = PlaSpacing.s)
                    .semantics { heading() }
            )
            is TulisanNusantara -> Text(
                teksUnsur(sesi, unsur.namaNilai, unsur.teks, unsur.baris),
                style = MaterialTheme.typography.bodyLarge,
                modifier = Modifier.padding(vertical = PlaSpacing.xs)
            )
            is BarisMenuNusantara -> {
                val keterangan = if (
                    unsur.keterangan == null && unsur.namaKeterangan == null
                ) {
                    null
                } else {
                    teksUnsur(
                        sesi,
                        unsur.namaKeterangan,
                        unsur.keterangan,
                        unsur.baris
                    )
                }
                PlaMenuRow(
                    icon = PlaIcons.Open,
                    title = unsur.judul,
                    subtitle = keterangan,
                    onClickLabel = "Pilih ${unsur.judul}"
                ) {
                    jalankanKetukan(
                        sesi,
                        unsur.penangan,
                        unsur.judul,
                        unsur.baris
                    )
                }
                if (nomor < nomorTerakhir) {
                    PlaHairline()
                }
            }
            is IsianNusantara -> {
                OutlinedTextField(
                    value = nilaiIsianLayar[unsur.nama] ?: unsur.nilaiAwal,
                    onValueChange = { nilai ->
                        nilaiIsianLayar[unsur.nama] = nilai
                        sesi.ubahIsian(unsur.nama, nilai)
                    },
                    label = { Text(unsur.label) },
                    singleLine = true,
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(vertical = PlaSpacing.s)
                )
            }
            is DaftarMenuNusantara -> {
                val isi = try {
                    sesi.isiDaftarMenu(unsur.namaDaftar, unsur.baris)
                } catch (e: BahasaError) {
                    listOf(e.pesanSingkat)
                }
                if (isi.isEmpty()) {
                    Text(
                        "Daftar masih kosong",
                        style = MaterialTheme.typography.bodyLarge,
                        modifier = Modifier.padding(vertical = PlaSpacing.s)
                    )
                }
                isi.forEachIndexed { nomorIsi, judulIsi ->
                    PlaMenuRow(
                        icon = PlaIcons.Open,
                        title = judulIsi,
                        subtitle = null,
                        onClickLabel = "Pilih $judulIsi"
                    ) {
                        jalankanKetukan(
                            sesi,
                            unsur.penangan,
                            judulIsi,
                            unsur.baris
                        )
                    }
                    if (nomorIsi < isi.lastIndex) {
                        PlaHairline()
                    }
                }
            }
            is CentangNusantara -> {
                PlaCheckRow(
                    text = unsur.label,
                    checked = sesi.nilaiCentang(unsur.nama)
                ) { nilai ->
                    sesi.ubahCentang(unsur.nama, nilai)
                    penyegarLayar++
                }
            }
            is PilihanNusantara -> {
                Text(
                    unsur.label,
                    style = MaterialTheme.typography.titleMedium,
                    color = MaterialTheme.colorScheme.primary,
                    modifier = Modifier
                        .padding(top = PlaSpacing.m, bottom = PlaSpacing.s)
                        .semantics { heading() }
                )
                unsur.pilihan.forEach { satuPilihan ->
                    PlaChoiceRow(
                        text = satuPilihan,
                        selected = sesi.nilaiPilihan(unsur.nama) == satuPilihan
                    ) {
                        sesi.ubahPilihan(unsur.nama, satuPilihan)
                        penyegarLayar++
                    }
                }
            }
            is TombolNusantara -> {
                Spacer(Modifier.height(PlaSpacing.s))
                if (unsur.baris == barisTombolPertama) {
                    PlaPrimaryButton(
                        text = unsur.label,
                        icon = PlaIcons.Check,
                        enabled = !sedangJalan,
                        onClick = {
                            jalankanKetukan(
                                sesi,
                                unsur.penangan,
                                unsur.label,
                                unsur.baris
                            )
                        }
                    )
                } else {
                    PlaSecondaryButton(
                        text = unsur.label,
                        icon = PlaIcons.Open,
                        enabled = !sedangJalan,
                        onClick = {
                            jalankanKetukan(
                                sesi,
                                unsur.penangan,
                                unsur.label,
                                unsur.baris
                            )
                        }
                    )
                }
            }
        }
    }

    /**
     * Tombol kembali: tutup layar program dulu bila layarnya
     * bertumpuk, baru keluar ke layar asal aplikasi.
     */
    private fun kembaliDariLayarProgram() {
        val sesi = sesiProgram
        if (sesi != null && sesi.kembaliLayar()) {
            penyegarLayar++
            val judul = sesi.layarSekarang()?.judul
            if (judul != null) {
                umumkanStatus(judul, salah = false)
            }
        } else {
            layar = asalLayarProgram
        }
    }

    private fun teksUnsur(
        sesi: SesiNusantara,
        namaNilai: String?,
        teksTetap: String?,
        baris: Int
    ): String {
        return try {
            sesi.teksDari(namaNilai, teksTetap, baris)
        } catch (e: BahasaError) {
            e.message ?: "Tulisan belum bisa dibaca"
        }
    }

    /**
     * Menjalankan penangan ketuk di benang program supaya perintah
     * tanya tetap bisa membuka dialog. Pengumuman penangan masuk
     * keluaran, dibacakan suara, dan status terakhir ditampilkan
     * satu kali. Ketukan saat program berjalan tetap dijawab,
     * tidak diam.
     */
    private fun jalankanKetukan(
        sesi: SesiNusantara,
        penangan: String,
        argumen: String,
        baris: Int
    ) {
        if (sedangJalan) {
            umumkanStatus("Program masih berjalan", salah = false)
            bicarakan("Program masih berjalan", potongAntrean = false)
            return
        }
        sedangJalan = true
        dibatalkan.set(false)
        val judulSebelum = sesi.layarSekarang()?.judul
        benangProgram = thread(name = "ketuk-nusantara", isDaemon = true) {
            try {
                val pengumuman = sesi.ketuk(penangan, argumen, baris)
                runOnUiThread {
                    sedangJalan = false
                    permintaanMasukan = null
                    sesi.semuaLayar.flatMap { it.unsur }
                        .filterIsInstance<IsianNusantara>()
                        .forEach { isian ->
                            nilaiIsianLayar[isian.nama] = sesi.nilaiIsian(isian.nama)
                        }
                    penyegarLayar++
                    val judulSesudah = sesi.layarSekarang()?.judul
                    if (pengumuman.isEmpty() && judulSesudah != judulSebelum &&
                        judulSesudah != null
                    ) {
                        umumkanStatus(judulSesudah, salah = false)
                        bicarakan(judulSesudah, potongAntrean = false)
                    } else if (pengumuman.isEmpty()) {
                        umumkanStatus("Selesai", salah = false)
                        bicarakan("Selesai", potongAntrean = false)
                    } else {
                        umumkanStatus(pengumuman.last(), salah = false)
                    }
                }
            } catch (e: BahasaDibatalkan) {
                runOnUiThread {
                    sedangJalan = false
                    permintaanMasukan = null
                    penyegarLayar++
                    umumkanStatus("Program dihentikan", salah = false)
                    bicarakan("Program dihentikan", potongAntrean = true)
                }
            } catch (e: BahasaError) {
                runOnUiThread {
                    sedangJalan = false
                    permintaanMasukan = null
                    penyegarLayar++
                    val pesan = e.message ?: "Program gagal"
                    keluaran += pesan
                    umumkanStatus(pesan, salah = true)
                    bicarakan(pesan, potongAntrean = true)
                }
            } catch (e: Exception) {
                runOnUiThread {
                    sedangJalan = false
                    permintaanMasukan = null
                    penyegarLayar++
                    val pesan = "Program gagal. Coba ketuk lagi."
                    umumkanStatus(pesan, salah = true)
                    bicarakan(pesan, potongAntrean = true)
                }
            }
        }
    }

    @Composable
    private fun LayarKataKunci() {
        BackHandler { layar = Layar.Beranda }
        Column(modifier = Modifier.fillMaxSize()) {
            PlaTopBar(title = "Kata kunci", onBack = { layar = Layar.Beranda })
            LazyColumn(
                modifier = Modifier.fillMaxSize(),
                contentPadding = PaddingValues(horizontal = PlaSpacing.screenMargin)
            ) {
                item {
                    Text(
                        "Aturan ${BahasaSpesifikasi.VERSI_ATURAN} memakai ${ARTI_KATA_KUNCI.size} kata kunci, termasuk kata tampilan. Ketuk kata untuk menyisipkannya ke editor.",
                        style = MaterialTheme.typography.bodyMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                }
                items(ARTI_KATA_KUNCI) { (kata, arti) ->
                    PlaMenuRow(
                        icon = PlaIcons.Open,
                        title = kata,
                        subtitle = arti,
                        onClickLabel = "Sisipkan kata $kata ke editor"
                    ) {
                        sisipkanKata(kata)
                        layar = Layar.Editor
                    }
                    PlaHairline(insetStart = false)
                }
                item {
                    PlaSectionTitle("Nilai bawaan")
                    Text(
                        "benar, salah, dan kosong selalu tersedia",
                        style = MaterialTheme.typography.bodyMedium
                    )
                    PlaSectionTitle("Fungsi bawaan")
                    Text(
                        BahasaSpesifikasi.FUNGSI_BAWAAN.joinToString(", "),
                        style = MaterialTheme.typography.bodyMedium
                    )
                    Spacer(Modifier.height(PlaSpacing.l))
                }
            }
        }
    }

    @Composable
    private fun LayarBantuan() {
        BackHandler { layar = Layar.Beranda }
        Column(modifier = Modifier.fillMaxSize()) {
            PlaTopBar(title = "Bantuan", onBack = { layar = Layar.Beranda })
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .verticalScroll(rememberScrollState())
                    .padding(horizontal = PlaSpacing.screenMargin),
                verticalArrangement = Arrangement.spacedBy(PlaSpacing.s)
            ) {
                JudulBantuan("Mencoba contoh")
                TeksBantuan("Buka Program contoh, pilih satu, lalu ketuk Jalankan program. Keluarannya tampil dan dibacakan.")
                JudulBantuan("Menulis program")
                TeksBantuan("Satu perintah satu baris. Blok ditutup selesai jika, selesai ulangi, selesai fungsi, atau selesai layar. Di editor ada Periksa program untuk memeriksa tanpa menjalankan, Dengarkan program untuk mendengar baris demi baris, dan Sisipkan kata kunci supaya tidak perlu mengetik kata yang panjang.")
                JudulBantuan("Contoh pendek")
                KotakKode(
                    """
                    buat harga sama dengan 5000
                    tetap ongkir sama dengan 2000
                    ucapkan harga tambah ongkir
                    """.trimIndent()
                )
                JudulBantuan("Jenis nilai")
                TeksBantuan("Jenis nilai diperiksa sebelum program berjalan. Tulis berjenis sesudah nama nilai, misalnya buat harga berjenis angka sama dengan 5000. Jenisnya angka, teks, benar salah, daftar angka, daftar teks, kosong, fungsi, atau apa saja. Bila nilai boleh kosong, tulis berjenis teks atau kosong. Masukan fungsi juga bisa dinyatakan, dan hasil fungsi dinyatakan dengan menghasilkan, misalnya fungsi hitungTotal harga berjenis angka ongkir berjenis angka menghasilkan angka. Bila jenis tidak ditulis, jenis disimpulkan dari nilai awalnya dan tetap dijaga: nilai angka tidak bisa diubah menjadi teks. Kesalahan jenis dibacakan sebelum program berjalan, menyebut baris dan perbaikannya. Contohnya ada di Program contoh urutan terakhir: Jenis nilai terjaga.")
                KotakKode(
                    """
                    fungsi hitungTotal harga berjenis angka ongkir berjenis angka menghasilkan angka
                        kembali harga tambah ongkir
                    selesai fungsi
                    buat harga berjenis angka sama dengan 5000
                    buat belanja berjenis daftar teks sama dengan daftar "beras", "gula"
                    buat catatanTambahan berjenis teks atau kosong sama dengan kosong
                    ucapkan hitungTotal harga 2000
                    """.trimIndent()
                )
                JudulBantuan("Layar tampilan")
                TeksBantuan("Kata tampilan membuat layar sungguhan. Blok layar dibuka kata layar dan judul layarnya, satu baris satu unsur, lalu ditutup selesai layar. Unsurnya judul, tulisan, baris menu, daftar menu dari data, isian, centang, pilih satu, dan tombol. Satu program boleh punya banyak layar; pindah dengan buka layar dan kembali dengan tutup layar. Contohnya ada di Program contoh urutan terakhir: Belanja dinamis dan Pengaturan dua layar. Ketuk Jalankan program pada contoh itu, lalu layarnya terbuka dan bisa diketuk sungguhan.")
                KotakKode(
                    """
                    buat pilihan sama dengan "belum dipilih"
                    layar "Warung Nusantara"
                    judul "Menu hari ini"
                    baris menu "Nasi ayam" "Rp15.000" ketuk pilihMenu
                    isian namaPembeli "Nama pembeli"
                    tombol "Pesan sekarang" ketuk pesanSekarang
                    selesai layar
                    """.trimIndent()
                )
                JudulBantuan("Ketuk dan isian")
                TeksBantuan("Tombol, baris menu, dan daftar menu wajib punya ketuk dan nama fungsi penangannya, supaya ketukan tidak diam. Fungsi penangan boleh tanpa masukan, atau satu masukan berisi judul unsur yang diketuk. Isian, centang, dan pilih satu terikat ke nama nilai: isian dan pilihan dibaca program sebagai teks, centang sebagai benar atau salah. Nilai keadaan diubah dengan ubah, dan tulisan yang berisi nama nilai keadaan ikut berubah di layar. Daftar menu lahir dari isi daftar program, jadi menambah isi daftar dengan tambahKe langsung menambah barisnya.")
                KotakKode(
                    """
                    buat belanja sama dengan daftar "beras", "gula"
                    layar "Belanja"
                    judul "Isi belanja"
                    daftar menu dalam belanja ketuk pilihBarang
                    centang suaraAktif "Suara aktif" benar
                    pilih satu ukuranSuara "Ukuran suara" "Kecil" "Besar"
                    tombol "Buka rincian" ketuk bukaRincian
                    selesai layar
                    layar "Rincian"
                    tulisan "Ini layar kedua."
                    tombol "Kembali" ketuk kembaliKeAwal
                    selesai layar
                    """.trimIndent()
                )
                JudulBantuan("Label wajib satu kali")
                TeksBantuan("Setiap label unsur wajib ada dan cukup satu kali. Program ditolak sebelum layar dibuka bila label kosong, label dobel, label mengandung emoji, kata terbaca dua kali, tombol tanpa penangan, atau penangannya belum dibuat. Pesan kesalahannya menyebut baris dan perbaikannya. Periksa program di editor ikut memeriksa kata tampilan.")
                JudulBantuan("Bertanya")
                TeksBantuan("Perintah tanya membuka kotak jawaban. Jawaban berupa teks. Ubah menjadi angka dengan fungsi angka.")
                JudulBantuan("Tanpa internet")
                TeksBantuan("Program berjalan di HP. Aplikasi ini tidak meminta izin internet.")
                JudulBantuan("Nama resmi")
                TeksBantuan("Bahasa Nusantara adalah satu bahasa untuk tampilan dan perintah, menggantikan XML dan Java. Keamanan ditanam sejak awal. Tujuan akhirnya aplikasi PLA dibangun dengan bahasa ini.")
                Spacer(Modifier.height(PlaSpacing.l))
            }
        }
    }

    @Composable
    private fun JudulBantuan(teks: String) {
        Text(
            teks,
            style = MaterialTheme.typography.titleMedium,
            color = MaterialTheme.colorScheme.primary,
            modifier = Modifier
                .padding(top = PlaSpacing.m)
                .semantics { heading() }
        )
    }

    @Composable
    private fun TeksBantuan(teks: String) {
        Text(teks, style = MaterialTheme.typography.bodyLarge)
    }

    @Composable
    private fun DialogMasukan() {
        val permintaan = permintaanMasukan ?: return
        AlertDialog(
            onDismissRequest = { jawabMasukan(null) },
            title = { Text("Pertanyaan program") },
            text = {
                Column(verticalArrangement = Arrangement.spacedBy(PlaSpacing.m)) {
                    Text(permintaan.pertanyaan, style = MaterialTheme.typography.bodyLarge)
                    OutlinedTextField(
                        value = jawabanMasukan,
                        onValueChange = { jawabanMasukan = it },
                        label = { Text("Jawaban") },
                        singleLine = true,
                        modifier = Modifier
                            .fillMaxWidth()
                            .semantics { contentDescription = "Jawaban" }
                    )
                }
            },
            confirmButton = {
                TextButton(onClick = { jawabMasukan(jawabanMasukan) }) {
                    Text("Kirim jawaban")
                }
            },
            dismissButton = {
                TextButton(onClick = { jawabMasukan(null) }) {
                    Text("Batalkan program")
                }
            }
        )
    }

    private fun ubahKodeEditor(kode: String) {
        isiEditor = TextFieldValue(kode, TextRange(kode.length))
        simpanDraf(kode)
    }

    private fun simpanDraf(kode: String) {
        getSharedPreferences(PREFS, MODE_PRIVATE)
            .edit()
            .putString(KUNCI_DRAF, kode)
            .apply()
    }

    private fun jalankanProgram(kode: String, judul: String, asal: Layar) {
        if (sedangJalan) return
        keluaran.clear()
        sesiProgram = null
        status = null
        statusSalah = false
        sedangJalan = true
        dibatalkan.set(false)
        bicarakan("$judul berjalan", potongAntrean = true)

        val host = object : BahasaHost {
            override fun ucapkan(teks: String) {
                runOnUiThread {
                    keluaran += teks
                    bicarakan(teks, potongAntrean = false)
                }
            }

            override fun tanya(pertanyaan: String): String {
                val masaDepan = CompletableFuture<String?>()
                runOnUiThread {
                    jawabanMasukan = ""
                    permintaanMasukan = PermintaanMasukan(pertanyaan, masaDepan)
                    bicarakan(pertanyaan, potongAntrean = false)
                }
                val jawaban = try {
                    masaDepan.get()
                } catch (e: InterruptedException) {
                    Thread.currentThread().interrupt()
                    throw BahasaDibatalkan()
                } catch (e: ExecutionException) {
                    throw BahasaDibatalkan()
                }
                return jawaban ?: throw BahasaDibatalkan()
            }

            override fun acak(minimum: Double, maksimum: Double): Double {
                val bawah = ceil(minimum).toLong()
                val atas = floor(maksimum).toLong()
                return if (atas >= bawah) {
                    Random.nextLong(bawah, atas + 1).toDouble()
                } else {
                    minimum + Random.nextDouble() * (maksimum - minimum)
                }
            }
        }

        benangProgram = thread(name = "program-nusantara", isDaemon = true) {
            try {
                val sesi = Bahasa.bukaSesi(
                    kode = kode,
                    host = host,
                    pilihan = PilihanBahasa(dibatalkan = { dibatalkan.get() })
                )
                runOnUiThread {
                    sedangJalan = false
                    permintaanMasukan = null
                    sesiProgram = sesi
                    val layarBaru = sesi.layar
                    if (layarBaru != null) {
                        nilaiIsianLayar.clear()
                        sesi.semuaLayar.flatMap { it.unsur }
                            .filterIsInstance<IsianNusantara>()
                            .forEach { isian ->
                                nilaiIsianLayar[isian.nama] = isian.nilaiAwal
                            }
                        asalLayarProgram = asal
                        status = null
                        penyegarLayar++
                        layar = Layar.LayarProgram
                    } else {
                        umumkanStatus("Program selesai", salah = false)
                        if (sesi.keluaranAwal.isEmpty()) {
                            bicarakan("Program selesai", potongAntrean = false)
                        }
                    }
                }
            } catch (e: BahasaDibatalkan) {
                runOnUiThread {
                    sedangJalan = false
                    permintaanMasukan = null
                    umumkanStatus("Program dihentikan", salah = false)
                    bicarakan("Program dihentikan", potongAntrean = true)
                }
            } catch (e: BahasaError) {
                runOnUiThread {
                    sedangJalan = false
                    permintaanMasukan = null
                    val pesan = e.message ?: "Program gagal"
                    keluaran += pesan
                    umumkanStatus(pesan, salah = true)
                    bicarakan(pesan, potongAntrean = true)
                }
            } catch (e: Exception) {
                runOnUiThread {
                    sedangJalan = false
                    permintaanMasukan = null
                    val pesan = "Program gagal. Jalankan lagi atau periksa isinya."
                    keluaran += pesan
                    umumkanStatus(pesan, salah = true)
                    bicarakan(pesan, potongAntrean = true)
                }
            }
        }
    }

    private fun jawabMasukan(jawaban: String?) {
        val permintaan = permintaanMasukan ?: return
        permintaanMasukan = null
        jawabanMasukan = ""
        if (jawaban == null) dibatalkan.set(true)
        permintaan.jawaban.complete(jawaban)
    }

    private fun hentikanProgram(umumkan: Boolean) {
        if (!sedangJalan && benangProgram == null) return
        dibatalkan.set(true)
        permintaanMasukan?.jawaban?.complete(null)
        permintaanMasukan = null
        benangProgram?.interrupt()
        benangProgram = null
        sedangJalan = false
        if (umumkan) {
            umumkanStatus("Program dihentikan", salah = false)
            bicarakan("Program dihentikan", potongAntrean = true)
        }
    }

    private fun umumkanStatus(pesan: String, salah: Boolean) {
        status = pesan
        statusSalah = salah
    }

    private fun siapkanSuara() {
        mesinSuara = TextToSpeech(this) { hasil ->
            suaraSiap = hasil == TextToSpeech.SUCCESS
            if (suaraSiap) {
                val bahasaIndonesia = Locale("id", "ID")
                val hasilBahasa = mesinSuara?.setLanguage(bahasaIndonesia)
                if (hasilBahasa == TextToSpeech.LANG_MISSING_DATA ||
                    hasilBahasa == TextToSpeech.LANG_NOT_SUPPORTED
                ) {
                    mesinSuara?.language = Locale.getDefault()
                }
            }
        }
    }

    private fun bicarakan(teks: String, potongAntrean: Boolean) {
        if (!suaraSiap) return
        mesinSuara?.speak(
            teks,
            if (potongAntrean) TextToSpeech.QUEUE_FLUSH else TextToSpeech.QUEUE_ADD,
            null,
            "nusantara-${System.nanoTime()}"
        )
    }

    private fun versiAplikasi(): String {
        return try {
            @Suppress("DEPRECATION")
            packageManager.getPackageInfo(packageName, 0).versionName ?: "0.4.0"
        } catch (e: Exception) {
            "0.4.0"
        }
    }

    companion object {
        private const val PREFS = "pla_bahasa"
        private const val KUNCI_DRAF = "draf_program"
        private const val KUNCI_UKURAN_HURUF = "ukuran_huruf_kode"

        private val ARTI_KATA_KUNCI = listOf(
            "buat" to "Membuat atau mengubah nilai",
            "tetap" to "Membuat nilai yang tidak berubah",
            "jika" to "Memulai pilihan syarat",
            "kalau tidak" to "Cabang bila syarat salah",
            "selesai" to "Menutup blok dengan namanya",
            "ulangi" to "Memulai pengulangan",
            "kali" to "Jumlah pengulangan atau perkalian",
            "selama" to "Mengulang selama syarat benar",
            "untuk setiap" to "Mengulang setiap isi daftar",
            "dalam" to "Daftar yang isinya diulang",
            "fungsi" to "Membuat fungsi sendiri",
            "kembali" to "Mengembalikan hasil fungsi",
            "ucapkan" to "Mengeluarkan dan membacakan nilai",
            "tanya" to "Meminta jawaban pengguna",
            "dan" to "Kedua syarat harus benar",
            "atau" to "Salah satu syarat cukup benar",
            "bukan" to "Membalik benar dan salah",
            "tambah" to "Penjumlahan atau gabung teks",
            "kurang" to "Pengurangan",
            "bagi" to "Pembagian",
            "sama dengan" to "Membuat nilai atau memeriksa kesamaan",
            "lebih dari" to "Memeriksa nilai lebih besar",
            "kurang dari" to "Memeriksa nilai lebih kecil",
            "daftar" to "Membuat daftar nilai",
            "layar" to "Membuka layar tampilan",
            "judul" to "Judul kelompok di layar",
            "tulisan" to "Tulisan penjelasan di layar",
            "tombol" to "Tombol berlabel di layar",
            "isian" to "Isian teks berlabel di layar",
            "baris menu" to "Baris menu seragam di layar",
            "ketuk" to "Peristiwa ketuk tombol atau baris menu",
            "ubah" to "Mengubah nilai keadaan yang sudah ada",
            "daftar menu" to "Baris menu lahir dari isi daftar program",
            "centang" to "Centang benar salah berlabel di layar",
            "pilih satu" to "Pilihan satu dari beberapa di layar",
            "buka" to "Membuka layar lain program ini",
            "tutup" to "Menutup layar dan kembali ke layar sebelumnya",
            "berjenis" to "Menyatakan jenis nilai atau masukan fungsi",
            "menghasilkan" to "Menyatakan jenis hasil fungsi"
        )
    }
}
