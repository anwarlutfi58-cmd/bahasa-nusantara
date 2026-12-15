package id.pla.bahasa

import kotlin.math.abs
import kotlin.math.floor
import kotlin.math.pow
import kotlin.math.round
import kotlin.math.sqrt
import kotlin.random.Random

/**
 * Mesin bahasa pemrograman kita sendiri, versi aturan 0.4.
 *
 * Nama resmi bahasa ini Nusantara, diputuskan Bos rasa pada
 * 15 Desember 2026. Satu bahasa untuk tampilan dan perintah,
 * menggantikan XML dan Java.
 *
 * Rancangan mengikuti strategi Bos: mesinnya meniru pola penafsir
 * pohon yang sudah terbukti (pemindai kata, pengurai, pohon sintaks,
 * pemeriksa, penafsir), sedangkan aturan bahasanya identitas kita:
 * kata Indonesia, operator kata, satu perintah satu baris, blok
 * ditutup penutup bernama, dan kesalahan berbahasa Indonesia yang
 * menyebut baris serta perbaikannya.
 */
object BahasaSpesifikasi {
    const val VERSI_ATURAN = "0.4"

    /**
     * Tiga puluh sembilan kata kunci sintaks versi 0.4: dua puluh
     * empat kata perintah aturan 0.1, delapan kata tampilan dan
     * peristiwa aturan 0.2, lima kata keadaan lanjutan aturan
     * 0.3, dan dua kata jenis nilai aturan 0.4. Frasa seperti
     * "kalau tidak", "sama dengan",
     * "baris menu", "daftar menu", dan "pilih satu" adalah satu
     * kata kunci utuh karena selalu ditulis dan didengar sebagai
     * satu kesatuan.
     */
    val KATA_KUNCI: List<String> = listOf(
        "buat",
        "tetap",
        "jika",
        "kalau tidak",
        "selesai",
        "ulangi",
        "kali",
        "selama",
        "untuk setiap",
        "dalam",
        "fungsi",
        "kembali",
        "ucapkan",
        "tanya",
        "dan",
        "atau",
        "bukan",
        "tambah",
        "kurang",
        "bagi",
        "sama dengan",
        "lebih dari",
        "kurang dari",
        "daftar",
        "layar",
        "judul",
        "tulisan",
        "tombol",
        "isian",
        "baris menu",
        "ketuk",
        "ubah",
        "daftar menu",
        "centang",
        "pilih satu",
        "buka",
        "tutup",
        "berjenis",
        "menghasilkan"
    )

    /**
     * Nama jenis nilai aturan 0.4. Nama ini bukan kata kunci
     * sintaks baru: angka dan teks sudah nama fungsi bawaan,
     * daftar dan fungsi sudah kata kunci, benar salah dan kosong
     * sudah nilai bawaan. Jenis dinyatakan dengan kata berjenis,
     * misalnya buat harga berjenis angka sama dengan 5000.
     */
    val JENIS_NILAI: List<String> = listOf(
        "angka",
        "teks",
        "benar salah",
        "daftar",
        "kosong",
        "fungsi",
        "apa saja"
    )

    /** Kata tampilan, peristiwa, dan keadaan aturan 0.3. */
    val KATA_TAMPILAN: List<String> = listOf(
        "layar",
        "judul",
        "tulisan",
        "tombol",
        "isian",
        "baris menu",
        "ketuk",
        "ubah",
        "daftar menu",
        "centang",
        "pilih satu",
        "buka",
        "tutup"
    )

    /** Nilai bawaan yang selalu tersedia, bukan kata kunci sintaks. */
    val NILAI_BAWAAN: List<String> = listOf("benar", "salah", "kosong")

    /** Fungsi pustaka awal. Namanya kata Indonesia yang utuh. */
    val FUNGSI_BAWAAN: List<String> = listOf(
        "panjang",
        "ambil",
        "tambahKe",
        "ubahIsi",
        "hapusIsi",
        "sisaBagi",
        "acak",
        "angka",
        "teks",
        "bulatkan",
        "rupiah",
        "hurufBesar",
        "hurufKecil",
        "gabung",
        "jenis",
        "akar",
        "pangkat"
    )
}

/** Kesalahan bahasa yang siap dibacakan kepada pengguna. */
class BahasaError(
    val baris: Int,
    pesan: String,
    val perbaikan: String
) : RuntimeException("Baris $baris: $pesan Perbaikan: $perbaikan") {
    val pesanSingkat: String = pesan
}

/** Jembatan penafsir ke aplikasi: suara keluar, pertanyaan, dan acak. */
interface BahasaHost {
    fun ucapkan(teks: String)
    fun tanya(pertanyaan: String): String
    fun acak(minimum: Double, maksimum: Double): Double
}

/** Host sederhana untuk uji otomatis dan pemakaian tanpa antarmuka. */
class BahasaHostSederhana(
    masukan: List<String> = emptyList(),
    private val acakTetap: Double? = null,
    benihAcak: Long = 20261215L
) : BahasaHost {
    private val antreMasukan = ArrayDeque(masukan)
    private val pengacak = Random(benihAcak)
    val keluaran = mutableListOf<String>()

    override fun ucapkan(teks: String) {
        keluaran += teks
    }

    override fun tanya(pertanyaan: String): String {
        if (antreMasukan.isEmpty()) {
            throw IllegalStateException("Tidak ada jawaban untuk pertanyaan: $pertanyaan")
        }
        return antreMasukan.removeFirst()
    }

    override fun acak(minimum: Double, maksimum: Double): Double {
        acakTetap?.let { return it.coerceIn(minimum, maksimum) }
        val bawah = kotlin.math.ceil(minimum).toLong()
        val atas = floor(maksimum).toLong()
        return if (atas >= bawah) {
            pengacak.nextLong(bawah, atas + 1).toDouble()
        } else {
            minimum + pengacak.nextDouble() * (maksimum - minimum)
        }
    }
}

data class HasilBahasa(val keluaran: List<String>)

data class PilihanBahasa(
    val langkahMaksimum: Int = 200_000,
    val kedalamanPanggilanMaksimum: Int = 200,
    val batasWaktuMilis: Long = 15_000,
    val dibatalkan: () -> Boolean = { false }
)

/**
 * Unsur tampilan hasil kata tampilan Nusantara aturan 0.4.
 *
 * Satu baris program menjadi satu unsur. Label setiap unsur wajib
 * ada, tidak kosong, tidak mengandung emoji, dan tidak dobel:
 * pemeriksa menolak program yang melanggar sebelum layar dibuka,
 * mengikuti aturan tampilan tetap Bos rasa. Judul dan tulisan
 * boleh berisi teks tetap atau nama nilai keadaan; bila nama
 * nilai, isinya dibaca ulang dari sesi sesudah setiap peristiwa
 * ketuk, sehingga tampilan mengikuti keadaan secara deklaratif.
 */
sealed interface UnsurNusantara {
    val baris: Int
}

data class JudulNusantara(
    val teks: String?,
    val namaNilai: String?,
    override val baris: Int
) : UnsurNusantara

data class TulisanNusantara(
    val teks: String?,
    val namaNilai: String?,
    override val baris: Int
) : UnsurNusantara

data class BarisMenuNusantara(
    val judul: String,
    val keterangan: String?,
    val namaKeterangan: String?,
    val penangan: String,
    override val baris: Int
) : UnsurNusantara

data class TombolNusantara(
    val label: String,
    val penangan: String,
    override val baris: Int
) : UnsurNusantara

data class IsianNusantara(
    val nama: String,
    val label: String,
    val nilaiAwal: String,
    override val baris: Int
) : UnsurNusantara

/**
 * Daftar menu dinamis: barisnya lahir dari isi daftar program
 * saat layar digambar, jadi menambah isi daftar dengan tambahKe
 * langsung menambah baris menu sesudah peristiwa berikutnya.
 * Ini pola daftar dari data pada antarmuka deklaratif terbaru,
 * ditulis satu baris kata Indonesia.
 */
data class DaftarMenuNusantara(
    val namaDaftar: String,
    val penangan: String,
    override val baris: Int
) : UnsurNusantara

/** Centang terikat nama nilai benar salah program. */
data class CentangNusantara(
    val nama: String,
    val label: String,
    val nilaiAwal: Boolean,
    override val baris: Int
) : UnsurNusantara

/** Pilihan satu dari beberapa, terikat nama nilai teks program. */
data class PilihanNusantara(
    val nama: String,
    val label: String,
    val pilihan: List<String>,
    override val baris: Int
) : UnsurNusantara

/** Satu layar penuh yang ditulis dengan kata tampilan Nusantara. */
data class LayarNusantara(
    val judul: String,
    val unsur: List<UnsurNusantara>,
    val baris: Int
)

/**
 * Sesi program yang sedang hidup: keadaan nilai, isian, dan
 * penangan peristiwa ketuk tetap tersimpan selama layar terbuka.
 * Perintah awal program sudah dijalankan ketika sesi dibuka.
 * Setiap ketuk menjalankan fungsi Nusantara penangannya dan
 * mengembalikan pengumuman ucapkan dari fungsi itu, supaya
 * aplikasi bisa menampilkan dan membacakannya satu kali.
 */
class SesiNusantara internal constructor(
    val layar: LayarNusantara?,
    val semuaLayar: List<LayarNusantara>,
    val keluaranAwal: List<String>,
    private val jalanKetuk: (String, String?, Int) -> List<String>,
    private val bacaTeks: (String?, String?, Int) -> String,
    private val tulisIsian: (String, String) -> Unit,
    private val bacaIsian: (String) -> String,
    private val judulLayarSekarang: () -> String?,
    private val bacaIsiDaftar: (String, Int) -> List<String>,
    private val tulisCentang: (String, Boolean) -> Unit,
    private val bacaCentang: (String) -> Boolean,
    private val tulisPilihan: (String, String) -> Unit,
    private val bacaPilihan: (String) -> String,
    private val jalanKembaliLayar: () -> Boolean
) {
    /**
     * Menjalankan penangan ketuk. Argumen berisi judul baris menu
     * atau label tombol yang diketuk, untuk penangan bermasukan
     * satu. Mengembalikan pengumuman yang diucapkan penangan.
     */
    @Synchronized
    fun ketuk(penangan: String, argumen: String? = null, baris: Int = 0): List<String> =
        jalanKetuk(penangan, argumen, baris)

    /** Membaca teks unsur saat ini, mengikuti keadaan terbaru. */
    @Synchronized
    fun teksDari(namaNilai: String?, teksTetap: String?, baris: Int): String =
        bacaTeks(namaNilai, teksTetap, baris)

    /** Menyimpan ketikan pengguna ke nilai isian program. */
    @Synchronized
    fun ubahIsian(nama: String, nilai: String) = tulisIsian(nama, nilai)

    /** Membaca nilai isian saat ini, termasuk sesudah diubah program. */
    @Synchronized
    fun nilaiIsian(nama: String): String = bacaIsian(nama)

    /** Layar yang sedang terbuka menurut tumpukan layar program. */
    @Synchronized
    fun layarSekarang(): LayarNusantara? {
        val judul = judulLayarSekarang() ?: return layar
        return semuaLayar.firstOrNull { it.judul == judul } ?: layar
    }

    /** Isi daftar program sebagai baris daftar menu saat ini. */
    @Synchronized
    fun isiDaftarMenu(namaDaftar: String, baris: Int): List<String> =
        bacaIsiDaftar(namaDaftar, baris)

    @Synchronized
    fun ubahCentang(nama: String, nilai: Boolean) = tulisCentang(nama, nilai)

    @Synchronized
    fun nilaiCentang(nama: String): Boolean = bacaCentang(nama)

    @Synchronized
    fun ubahPilihan(nama: String, nilai: String) = tulisPilihan(nama, nilai)

    @Synchronized
    fun nilaiPilihan(nama: String): String = bacaPilihan(nama)

    /**
     * Kembali ke layar sebelumnya di dalam program. Mengembalikan
     * salah bila sudah di layar pertama, supaya aplikasi menutup
     * layar program seperti biasa.
     */
    @Synchronized
    fun kembaliLayar(): Boolean = jalanKembaliLayar()
}

/** Pintu masuk publik mesin bahasa. */
object Bahasa {
    fun jalankan(
        kode: String,
        host: BahasaHost,
        pilihan: PilihanBahasa = PilihanBahasa()
    ): HasilBahasa {
        val pohon = Pengurai(Pemindai(kode).pindai()).uraiProgram()
        Pemeriksa().periksa(pohon)
        return Penafsir(host, pilihan).jalankan(pohon)
    }

    /**
     * Membuka sesi program: memeriksa, menjalankan perintah awal,
     * dan menyiapkan layar beserta penangan ketuknya. Program
     * tanpa kata layar menghasilkan sesi dengan layar kosong.
     */
    fun bukaSesi(
        kode: String,
        host: BahasaHost,
        pilihan: PilihanBahasa = PilihanBahasa()
    ): SesiNusantara {
        val pohon = Pengurai(Pemindai(kode).pindai()).uraiProgram()
        Pemeriksa().periksa(pohon)
        val penafsir = Penafsir(host, pilihan)
        val keluaranAwal = penafsir.jalankanSesi(pohon)
        val semuaLayar = bangunSemuaModelLayar(pohon)
        return SesiNusantara(
            layar = semuaLayar.firstOrNull(),
            semuaLayar = semuaLayar,
            keluaranAwal = keluaranAwal,
            jalanKetuk = { penangan, argumen, baris ->
                penafsir.ketukPenangan(penangan, argumen, baris)
            },
            bacaTeks = { namaNilai, teksTetap, baris ->
                penafsir.bacaTeksUnsur(namaNilai, teksTetap, baris)
            },
            tulisIsian = { nama, nilai -> penafsir.aturIsian(nama, nilai) },
            bacaIsian = { nama -> penafsir.bacaIsian(nama) },
            judulLayarSekarang = { penafsir.judulLayarSekarang() },
            bacaIsiDaftar = { nama, baris -> penafsir.isiDaftarMenu(nama, baris) },
            tulisCentang = { nama, nilai -> penafsir.aturCentang(nama, nilai) },
            bacaCentang = { nama -> penafsir.bacaCentang(nama) },
            tulisPilihan = { nama, nilai -> penafsir.aturPilihan(nama, nilai) },
            bacaPilihan = { nama -> penafsir.bacaPilihan(nama) },
            jalanKembaliLayar = { penafsir.kembaliLayar() }
        )
    }

    /** Memeriksa tulisan dan makna dasar tanpa menjalankan program. */
    fun periksa(kode: String) {
        val pohon = Pengurai(Pemindai(kode).pindai()).uraiProgram()
        Pemeriksa().periksa(pohon)
    }
}

// ---------------------------------------------------------------------
// Token dan pemindai kata
// ---------------------------------------------------------------------

private enum class JenisToken {
    BUAT, TETAP, JIKA, KALAU_TIDAK, SELESAI, ULANGI, KALI, SELAMA,
    UNTUK_SETIAP, DALAM, FUNGSI, KEMBALI, UCAPKAN, TANYA,
    DAN, ATAU, BUKAN, TAMBAH, KURANG, BAGI,
    SAMA_DENGAN, LEBIH_DARI, KURANG_DARI, DAFTAR,
    LAYAR, JUDUL, TULISAN, TOMBOL, ISIAN, BARIS_MENU, KETUK, UBAH,
    DAFTAR_MENU, CENTANG, PILIH_SATU, BUKA, TUTUP,
    BERJENIS, MENGHASILKAN,
    NAMA, ANGKA, TEKS, KURUNG_BUKA, KURUNG_TUTUP, KOMA,
    BARIS_BARU, AKHIR
}

private data class Token(
    val jenis: JenisToken,
    val tulisan: String,
    val nilai: Any?,
    val baris: Int,
    val kolom: Int
)

private class Pemindai(private val sumber: String) {
    private val token = mutableListOf<Token>()
    private var mulai = 0
    private var posisi = 0
    private var baris = 1
    private var awalBaris = 0

    fun pindai(): List<Token> {
        while (!habis()) {
            mulai = posisi
            pindaiSatu()
        }
        token += Token(JenisToken.AKHIR, "", null, baris, kolom())
        return token
    }

    private fun pindaiSatu() {
        val c = maju()
        when {
            c == ' ' || c == '\r' || c == '\t' -> Unit
            c == '\n' -> {
                tambah(JenisToken.BARIS_BARU, "\n")
                baris++
                awalBaris = posisi
            }
            c == '(' -> tambah(JenisToken.KURUNG_BUKA)
            c == ')' -> tambah(JenisToken.KURUNG_TUTUP)
            c == ',' -> tambah(JenisToken.KOMA)
            c == '"' -> pindaiTeks()
            c.isDigit() -> pindaiAngka()
            c.isLetter() || c == '_' -> pindaiKata()
            c == ';' -> salah(
                "Titik koma tidak dipakai dalam bahasa kita.",
                "Hapus titik koma. Satu perintah cukup satu baris."
            )
            c == '=' -> salah(
                "Tanda sama dengan tidak dipakai.",
                "Tulis kata sama dengan."
            )
            c == '+' -> salah("Tanda tambah tidak dipakai.", "Tulis kata tambah.")
            c == '-' -> salah(
                "Tanda kurang tidak dipakai.",
                "Tulis kata kurang, misalnya 0 kurang 5 untuk angka negatif."
            )
            c == '*' -> salah("Tanda kali tidak dipakai.", "Tulis kata kali.")
            c == '/' -> salah("Tanda bagi tidak dipakai.", "Tulis kata bagi.")
            c == '{' || c == '}' -> salah(
                "Kurung kurawal tidak dipakai.",
                "Tutup blok dengan selesai jika, selesai ulangi, selesai fungsi, atau selesai layar."
            )
            c == '[' || c == ']' -> salah(
                "Kurung siku tidak dipakai.",
                "Buat daftar dengan kata daftar, lalu ambil isinya dengan ambil."
            )
            else -> salah(
                "Tanda '$c' tidak dikenal.",
                "Pakai kata Indonesia, angka, teks dalam tanda kutip, kurung biasa, atau koma."
            )
        }
    }

    private fun pindaiTeks() {
        val isi = StringBuilder()
        while (!habis() && lihat() != '"') {
            val c = maju()
            if (c == '\n') {
                salah(
                    "Teks belum ditutup sebelum baris berakhir.",
                    "Tutup teks dengan tanda kutip pada baris yang sama."
                )
            }
            if (c == '\\') {
                if (habis()) break
                when (val lolos = maju()) {
                    'n' -> isi.append('\n')
                    't' -> isi.append('\t')
                    '"' -> isi.append('"')
                    '\\' -> isi.append('\\')
                    else -> salah(
                        "Tanda lolos \\$lolos tidak dikenal.",
                        "Pakai \\n untuk baris baru, \\t untuk tab, \\\" untuk kutip, atau \\\\ untuk garis miring terbalik."
                    )
                }
            } else {
                isi.append(c)
            }
        }
        if (habis()) {
            salah(
                "Teks belum ditutup dengan tanda kutip.",
                "Tambahkan tanda kutip penutup pada baris ini."
            )
        }
        maju() // kutip penutup
        tambah(JenisToken.TEKS, isi.toString())
    }

    private fun pindaiAngka() {
        while (!habis() && lihat().isDigit()) maju()
        // Desimal Indonesia memakai koma, misalnya 3,14. Koma daftar
        // ditulis sesudah spasi atau sebelum nilai berikutnya dengan
        // spasi, misalnya daftar 1, 2, 3.
        if (!habis() && (lihat() == ',' || lihat() == '.') &&
            lihatBerikutnya().isDigit()
        ) {
            maju()
            while (!habis() && lihat().isDigit()) maju()
        }
        val tulisan = sumber.substring(mulai, posisi)
        val nilai = tulisan.replace(',', '.').toDoubleOrNull()
            ?: salah("Angka $tulisan tidak sah.", "Tulis angka seperti 5000 atau 3,14.")
        tambah(JenisToken.ANGKA, nilai)
    }

    private fun pindaiKata() {
        while (!habis() && (lihat().isLetterOrDigit() || lihat() == '_')) maju()
        val kata = sumber.substring(mulai, posisi)
        val kecil = kata.lowercase()

        if (kecil == "catatan") {
            while (!habis() && lihat() != '\n') maju()
            return
        }

        val frasa = when (kecil) {
            "kalau" -> bacaFrasa("tidak", JenisToken.KALAU_TIDAK, "kalau tidak")
            "sama" -> bacaFrasa("dengan", JenisToken.SAMA_DENGAN, "sama dengan")
            "lebih" -> bacaFrasa("dari", JenisToken.LEBIH_DARI, "lebih dari")
            "kurang" -> bacaFrasa("dari", JenisToken.KURANG_DARI, "kurang dari")
            "untuk" -> bacaFrasa("setiap", JenisToken.UNTUK_SETIAP, "untuk setiap")
            "baris" -> bacaFrasa("menu", JenisToken.BARIS_MENU, "baris menu")
            "daftar" -> bacaFrasa("menu", JenisToken.DAFTAR_MENU, "daftar menu")
            "pilih" -> bacaFrasa("satu", JenisToken.PILIH_SATU, "pilih satu")
            else -> null
        }
        if (frasa != null) {
            token += frasa
            return
        }

        val jenis = when (kecil) {
            "buat" -> JenisToken.BUAT
            "tetap" -> JenisToken.TETAP
            "jika" -> JenisToken.JIKA
            "selesai" -> JenisToken.SELESAI
            "ulangi" -> JenisToken.ULANGI
            "kali" -> JenisToken.KALI
            "selama" -> JenisToken.SELAMA
            "dalam" -> JenisToken.DALAM
            "fungsi" -> JenisToken.FUNGSI
            "kembali" -> JenisToken.KEMBALI
            "ucapkan" -> JenisToken.UCAPKAN
            "tanya" -> JenisToken.TANYA
            "dan" -> JenisToken.DAN
            "atau" -> JenisToken.ATAU
            "bukan" -> JenisToken.BUKAN
            "tambah" -> JenisToken.TAMBAH
            "kurang" -> JenisToken.KURANG
            "bagi" -> JenisToken.BAGI
            "daftar" -> JenisToken.DAFTAR
            "layar" -> JenisToken.LAYAR
            "judul" -> JenisToken.JUDUL
            "tulisan" -> JenisToken.TULISAN
            "tombol" -> JenisToken.TOMBOL
            "isian" -> JenisToken.ISIAN
            "ketuk" -> JenisToken.KETUK
            "ubah" -> JenisToken.UBAH
            "centang" -> JenisToken.CENTANG
            "buka" -> JenisToken.BUKA
            "tutup" -> JenisToken.TUTUP
            "berjenis" -> JenisToken.BERJENIS
            "menghasilkan" -> JenisToken.MENGHASILKAN
            else -> JenisToken.NAMA
        }
        tambah(jenis, if (jenis == JenisToken.NAMA) kata else null)
    }

    /**
     * Membaca kata kedua frasa hanya bila benar-benar menyusul pada
     * baris yang sama. Bila tidak, posisi dikembalikan dan kata
     * pertama diperlakukan sebagai nama biasa, supaya kesalahan
     * pengurai bisa menjelaskan frasa yang diharapkan.
     */
    private fun bacaFrasa(kataKedua: String, jenis: JenisToken, tulisan: String): Token? {
        val simpanPosisi = posisi
        var p = posisi
        while (p < sumber.length && (sumber[p] == ' ' || sumber[p] == '\t')) p++
        val awalKedua = p
        while (p < sumber.length && (sumber[p].isLetterOrDigit() || sumber[p] == '_')) p++
        val kedua = sumber.substring(awalKedua, p).lowercase()
        if (kedua != kataKedua) {
            posisi = simpanPosisi
            return null
        }
        posisi = p
        return Token(jenis, tulisan, null, baris, mulai - awalBaris + 1)
    }

    private fun tambah(jenis: JenisToken, nilai: Any? = null) {
        token += Token(
            jenis = jenis,
            tulisan = sumber.substring(mulai, posisi),
            nilai = nilai,
            baris = baris,
            kolom = mulai - awalBaris + 1
        )
    }

    private fun maju(): Char = sumber[posisi++]
    private fun habis(): Boolean = posisi >= sumber.length
    private fun lihat(): Char = if (habis()) '\u0000' else sumber[posisi]
    private fun lihatBerikutnya(): Char =
        if (posisi + 1 >= sumber.length) '\u0000' else sumber[posisi + 1]

    private fun kolom(): Int = posisi - awalBaris + 1

    private fun salah(pesan: String, perbaikan: String): Nothing {
        throw BahasaError(baris, pesan, perbaikan)
    }
}

// ---------------------------------------------------------------------
// Pohon sintaks
// ---------------------------------------------------------------------

/**
 * Jenis nilai aturan 0.4, diperiksa sebelum program berjalan.
 *
 * Meniru yang terbukti dari Java dan Kotlin: setiap nilai punya
 * jenis yang diketahui sebelum jalan, jenis disimpulkan dari
 * nilai awal bila tidak ditulis, dan kosong hanya boleh masuk
 * bila dinyatakan terang dengan frasa atau kosong. Identitas
 * kita: nama jenisnya kata Indonesia dan kosong tidak memakai
 * simbol tanda tanya.
 */
private enum class DasarJenis {
    ANGKA, TEKS, BENAR_SALAH, KOSONG, DAFTAR, FUNGSI, APA_SAJA,
    CAMPURAN
}

private data class JenisNilai(
    val dasar: DasarJenis,
    val isiDaftar: JenisNilai? = null,
    val bolehKosong: Boolean = false
) {
    fun nama(): String {
        val inti = when (dasar) {
            DasarJenis.ANGKA -> "angka"
            DasarJenis.TEKS -> "teks"
            DasarJenis.BENAR_SALAH -> "benar salah"
            DasarJenis.KOSONG -> "kosong"
            DasarJenis.DAFTAR -> "daftar ${isiDaftar?.nama() ?: "apa saja"}"
            DasarJenis.FUNGSI -> "fungsi"
            DasarJenis.APA_SAJA -> "apa saja"
            DasarJenis.CAMPURAN -> "campuran"
        }
        return if (bolehKosong && dasar != DasarJenis.KOSONG &&
            dasar != DasarJenis.APA_SAJA
        ) {
            "$inti atau kosong"
        } else {
            inti
        }
    }

    /** Benar bila nilai berjenis ini boleh masuk tempat berjenis tujuan. */
    fun bolehMasuk(tujuan: JenisNilai): Boolean {
        if (tujuan.dasar == DasarJenis.APA_SAJA ||
            tujuan.dasar == DasarJenis.CAMPURAN ||
            dasar == DasarJenis.APA_SAJA
        ) {
            return true
        }
        if (dasar == DasarJenis.CAMPURAN) return false
        if (dasar == DasarJenis.KOSONG) {
            return tujuan.bolehKosong ||
                tujuan.dasar == DasarJenis.KOSONG
        }
        if (tujuan.dasar == DasarJenis.KOSONG) return false
        if (dasar != tujuan.dasar) return false
        if (dasar == DasarJenis.DAFTAR) {
            val isiSaya = isiDaftar ?: JenisNilai(DasarJenis.APA_SAJA)
            val isiTujuan = tujuan.isiDaftar
                ?: JenisNilai(DasarJenis.APA_SAJA)
            return isiSaya.bolehMasuk(isiTujuan)
        }
        return true
    }

    /** Jenis gabungan paling sempit yang memuat dua jenis ini. */
    fun gabung(lain: JenisNilai): JenisNilai {
        if (this == lain) return this
        if (dasar == DasarJenis.APA_SAJA ||
            lain.dasar == DasarJenis.APA_SAJA
        ) {
            return JenisNilai(DasarJenis.APA_SAJA)
        }
        if (dasar == DasarJenis.KOSONG) {
            return lain.copy(bolehKosong = true)
        }
        if (lain.dasar == DasarJenis.KOSONG) {
            return copy(bolehKosong = true)
        }
        if (dasar == DasarJenis.DAFTAR && lain.dasar == DasarJenis.DAFTAR) {
            val isiSaya = isiDaftar ?: JenisNilai(DasarJenis.APA_SAJA)
            val isiLain = lain.isiDaftar ?: JenisNilai(DasarJenis.APA_SAJA)
            return JenisNilai(
                DasarJenis.DAFTAR,
                isiSaya.gabung(isiLain),
                bolehKosong || lain.bolehKosong
            )
        }
        if (dasar == lain.dasar) {
            return copy(bolehKosong = bolehKosong || lain.bolehKosong)
        }
        // Dua jenis berbeda yang dicampur dalam satu daftar
        // diketahui pasti campurannya, bukan apa saja yang belum
        // diketahui, jadi daftar campuran tidak bisa menyamar
        // menjadi daftar teks atau daftar angka.
        return JenisNilai(DasarJenis.CAMPURAN)
    }

    companion object {
        val ANGKA = JenisNilai(DasarJenis.ANGKA)
        val TEKS = JenisNilai(DasarJenis.TEKS)
        val BENAR_SALAH = JenisNilai(DasarJenis.BENAR_SALAH)
        val KOSONG = JenisNilai(DasarJenis.KOSONG)
        val FUNGSI = JenisNilai(DasarJenis.FUNGSI)
        val APA_SAJA = JenisNilai(DasarJenis.APA_SAJA)
        fun daftar(isi: JenisNilai) = JenisNilai(DasarJenis.DAFTAR, isi)
    }
}

private sealed interface Perintah {
    val baris: Int
}

private data class BuatNilai(
    val nama: Token,
    val nilai: Ungkapan,
    val tetap: Boolean,
    val jenisDinyatakan: JenisNilai? = null,
    override val baris: Int = nama.baris
) : Perintah

private data class Jika(
    val syarat: Ungkapan,
    val cabangBenar: List<Perintah>,
    val cabangSalah: List<Perintah>,
    override val baris: Int
) : Perintah

private data class UlangiKali(
    val jumlah: Ungkapan,
    val isi: List<Perintah>,
    override val baris: Int
) : Perintah

private data class UlangiSelama(
    val syarat: Ungkapan,
    val isi: List<Perintah>,
    override val baris: Int
) : Perintah

private data class UntukSetiap(
    val nama: Token,
    val daftar: Ungkapan,
    val isi: List<Perintah>,
    override val baris: Int
) : Perintah

private data class BuatFungsi(
    val nama: Token,
    val masukan: List<Token>,
    val isi: List<Perintah>,
    val jenisMasukan: List<JenisNilai?> = List(masukan.size) { null },
    val jenisHasil: JenisNilai? = null,
    override val baris: Int = nama.baris
) : Perintah

private data class Kembali(
    val nilai: Ungkapan?,
    override val baris: Int
) : Perintah

private data class Ucapkan(
    val nilai: Ungkapan,
    override val baris: Int
) : Perintah

private data class UngkapanSaja(
    val nilai: Ungkapan,
    override val baris: Int
) : Perintah

/** Mengubah nilai yang sudah ada, termasuk nilai keadaan layar. */
private data class UbahNilai(
    val nama: Token,
    val nilai: Ungkapan,
    override val baris: Int = nama.baris
) : Perintah

/** Membuka layar lain di atas tumpukan layar program. */
private data class BukaLayar(
    val judul: String,
    override val baris: Int
) : Perintah

/** Menutup layar teratas dan kembali ke layar sebelumnya. */
private data class TutupLayar(
    override val baris: Int
) : Perintah

/** Blok layar: satu baris satu unsur, ditutup selesai layar. */
private data class LayarBlok(
    val judul: String,
    val unsur: List<Unsur>,
    override val baris: Int
) : Perintah

private sealed interface Unsur {
    val baris: Int
}

/** Judul kelompok di dalam layar, dibaca sebagai judul. */
private data class JudulUnsur(
    val nilai: Ungkapan,
    override val baris: Int
) : Unsur

/** Tulisan penjelasan di dalam layar. */
private data class TulisanUnsur(
    val nilai: Ungkapan,
    override val baris: Int
) : Unsur

/** Baris menu seragam: judul, keterangan, penangan ketuk wajib. */
private data class BarisMenuUnsur(
    val judul: String,
    val keterangan: Ungkapan?,
    val penangan: Token,
    override val baris: Int
) : Unsur

/** Tombol berlabel tetap dengan penangan ketuk wajib. */
private data class TombolUnsur(
    val label: String,
    val penangan: Token,
    override val baris: Int
) : Unsur

/** Isian teks yang terikat ke nama nilai program. */
private data class IsianUnsur(
    val nama: Token,
    val label: String,
    val nilaiAwal: String,
    override val baris: Int = nama.baris
) : Unsur

/** Daftar menu yang barisnya lahir dari isi daftar program. */
private data class DaftarMenuUnsur(
    val namaDaftar: Token,
    val penangan: Token,
    override val baris: Int
) : Unsur

/** Centang terikat nama nilai benar salah. */
private data class CentangUnsur(
    val nama: Token,
    val label: String,
    val nilaiAwal: Boolean,
    override val baris: Int = nama.baris
) : Unsur

/** Pilihan satu terikat nama nilai teks. */
private data class PilihanUnsur(
    val nama: Token,
    val label: String,
    val pilihan: List<String>,
    override val baris: Int = nama.baris
) : Unsur

private sealed interface Ungkapan {
    val baris: Int
}

private data class NilaiTetap(val nilai: Any?, override val baris: Int) : Ungkapan
private data class NamaNilai(val nama: Token, override val baris: Int = nama.baris) : Ungkapan
private data class DaftarNilai(val isi: List<Ungkapan>, override val baris: Int) : Ungkapan
private data class Kelompok(val isi: Ungkapan, override val baris: Int) : Ungkapan
private data class Bukan(val isi: Ungkapan, override val baris: Int) : Ungkapan
private data class DuaSisi(
    val kiri: Ungkapan,
    val operator: Token,
    val kanan: Ungkapan,
    override val baris: Int = operator.baris
) : Ungkapan

private data class PanggilFungsi(
    val nama: Token,
    val masukan: List<Ungkapan>,
    override val baris: Int = nama.baris
) : Ungkapan

private data class TanyaNilai(
    val pertanyaan: Ungkapan,
    override val baris: Int
) : Ungkapan

// ---------------------------------------------------------------------
// Pengurai: recursive descent, satu perintah satu baris
// ---------------------------------------------------------------------

private class Pengurai(private val token: List<Token>) {
    private var posisi = 0

    fun uraiProgram(): List<Perintah> {
        val isi = mutableListOf<Perintah>()
        lewatiBarisKosong()
        while (!diAkhir()) {
            isi += perintah(tingkatAtas = true)
            lewatiBarisKosong()
        }
        return isi
    }

    private fun perintah(tingkatAtas: Boolean = false): Perintah {
        val awal = lihat()
        return when (awal.jenis) {
            JenisToken.BUAT -> buatNilai(tetap = false)
            JenisToken.UBAH -> ubahNilai()
            JenisToken.LAYAR -> {
                if (!tingkatAtas) {
                    salah(
                        awal,
                        "Layar hanya boleh ditulis di tingkat atas program.",
                        "Pindahkan blok layar keluar dari fungsi, jika, dan ulangi, lalu tutup dengan selesai layar."
                    )
                }
                layar()
            }
            JenisToken.BUKA -> bukaLayar()
            JenisToken.TUTUP -> tutupLayar()
            JenisToken.JUDUL, JenisToken.TULISAN, JenisToken.TOMBOL,
            JenisToken.ISIAN, JenisToken.BARIS_MENU, JenisToken.DAFTAR_MENU,
            JenisToken.CENTANG, JenisToken.PILIH_SATU -> salah(
                awal,
                "Unsur ${awal.tulisan.lowercase()} hanya boleh ditulis di dalam layar.",
                "Tulis layar dan judul layarnya dulu, lalu unsur ini, lalu selesai layar."
            )
            JenisToken.KETUK -> salah(
                awal,
                "Kata ketuk hanya dipakai sesudah tombol atau baris menu.",
                "Tulis tombol dan labelnya, lalu ketuk, lalu nama fungsi penangannya."
            )
            JenisToken.TETAP -> buatNilai(tetap = true)
            JenisToken.JIKA -> jika()
            JenisToken.ULANGI -> ulangi()
            JenisToken.UNTUK_SETIAP -> untukSetiap()
            JenisToken.FUNGSI -> fungsi()
            JenisToken.KEMBALI -> kembali()
            JenisToken.UCAPKAN -> ucapkan()
            JenisToken.KALAU_TIDAK -> salah(
                awal,
                "Kalau tidak muncul tanpa jika sebelumnya.",
                "Tulis jika dan syaratnya dulu, lalu cabang kalau tidak, lalu selesai jika."
            )
            JenisToken.SELESAI -> salah(
                awal,
                "Penutup blok ini tidak punya pembuka.",
                "Periksa pasangan jika, ulangi, atau fungsi sebelum baris ini."
            )
            JenisToken.NAMA -> {
                when (awal.tulisan.lowercase()) {
                    "berhenti", "lanjut" -> salah(
                        awal,
                        "Perintah ${awal.tulisan} belum tersedia pada aturan 0.4.",
                        "Atur syarat ulangi selama supaya pengulangan berhenti pada waktunya."
                    )
                    "pakai", "bentuk" -> salah(
                        awal,
                        "Perintah ${awal.tulisan} belum tersedia pada aturan 0.4.",
                        "Pakai fungsi dan daftar yang sudah tersedia pada versi ini."
                    )
                    else -> {
                        val nilai = ungkapan()
                        wajibAkhirBaris("perintah")
                        UngkapanSaja(nilai, awal.baris)
                    }
                }
            }
            else -> {
                val nilai = ungkapan()
                wajibAkhirBaris("perintah")
                UngkapanSaja(nilai, awal.baris)
            }
        }
    }

    private fun buatNilai(tetap: Boolean): Perintah {
        val kata = maju()
        val nama = wajibNama(
            if (tetap) "sesudah tetap" else "sesudah buat",
            if (tetap) "tetap ongkir sama dengan 2000" else "buat harga sama dengan 5000"
        )
        val jenis = if (cocok(JenisToken.BERJENIS)) {
            jenisNilai("sesudah berjenis")
        } else {
            null
        }
        if (!cocok(JenisToken.SAMA_DENGAN)) {
            salah(
                lihat(),
                "Sesudah nama ${nama.tulisan} harus ada kata sama dengan.",
                if (jenis == null) {
                    "Tulis ${kata.tulisan.lowercase()} ${nama.tulisan} sama dengan lalu nilainya, atau nyatakan jenisnya: ${kata.tulisan.lowercase()} ${nama.tulisan} berjenis angka sama dengan lalu nilainya."
                } else {
                    "Tulis ${kata.tulisan.lowercase()} ${nama.tulisan} berjenis ${jenis.nama()} sama dengan lalu nilainya."
                }
            )
        }
        val nilai = ungkapan()
        wajibAkhirBaris(if (tetap) "tetap" else "buat")
        return BuatNilai(nama, nilai, tetap, jenis)
    }

    /**
     * Membaca nama jenis nilai aturan 0.4: angka, teks,
     * benar salah, daftar diikuti jenis isinya, kosong, fungsi,
     * apa saja, dan tambahan atau kosong untuk nilai yang boleh
     * kosong. Semua kata Indonesia, tanpa simbol.
     */
    private fun jenisNilai(tempat: String): JenisNilai {
        val token = lihat()
        val inti = when {
            token.jenis == JenisToken.DAFTAR -> {
                maju()
                JenisNilai.daftar(jenisNilai(tempat))
            }
            token.jenis == JenisToken.FUNGSI -> {
                maju()
                JenisNilai.FUNGSI
            }
            token.jenis == JenisToken.NAMA &&
                token.tulisan.lowercase() == "angka" -> {
                maju()
                JenisNilai.ANGKA
            }
            token.jenis == JenisToken.NAMA &&
                token.tulisan.lowercase() == "teks" -> {
                maju()
                JenisNilai.TEKS
            }
            token.jenis == JenisToken.NAMA &&
                token.tulisan.lowercase() == "kosong" -> {
                maju()
                JenisNilai.KOSONG
            }
            token.jenis == JenisToken.NAMA &&
                token.tulisan.lowercase() == "benar" -> {
                maju()
                val kedua = lihat()
                if (kedua.jenis != JenisToken.NAMA ||
                    kedua.tulisan.lowercase() != "salah"
                ) {
                    salah(
                        kedua,
                        "Jenis benar harus diikuti kata salah.",
                        "Tulis jenisnya benar salah, misalnya buat suaraAktif berjenis benar salah sama dengan benar."
                    )
                }
                maju()
                JenisNilai.BENAR_SALAH
            }
            token.jenis == JenisToken.NAMA &&
                token.tulisan.lowercase() == "apa" -> {
                maju()
                val kedua = lihat()
                if (kedua.jenis != JenisToken.NAMA ||
                    kedua.tulisan.lowercase() != "saja"
                ) {
                    salah(
                        kedua,
                        "Jenis apa harus diikuti kata saja.",
                        "Tulis jenisnya apa saja bila nilai ini memang boleh berisi apa pun."
                    )
                }
                maju()
                JenisNilai.APA_SAJA
            }
            else -> salah(
                token,
                "Nama jenis nilai belum ditulis $tempat.",
                "Tulis salah satu: angka, teks, benar salah, daftar angka, daftar teks, kosong, fungsi, atau apa saja. Tambahkan atau kosong bila nilainya boleh kosong."
            )
        }
        if (lihat().jenis == JenisToken.ATAU) {
            val kataAtau = maju()
            val berikut = lihat()
            if (berikut.jenis != JenisToken.NAMA ||
                berikut.tulisan.lowercase() != "kosong"
            ) {
                salah(
                    kataAtau,
                    "Sesudah atau pada nama jenis harus ada kata kosong.",
                    "Tulis misalnya berjenis teks atau kosong. Jenis lain tidak digabung dengan atau."
                )
            }
            maju()
            if (inti.dasar == DasarJenis.KOSONG ||
                inti.dasar == DasarJenis.APA_SAJA
            ) {
                salah(
                    kataAtau,
                    "Jenis ${inti.nama()} tidak perlu ditambah atau kosong.",
                    "Tulis jenisnya ${inti.nama()} saja."
                )
            }
            return inti.copy(bolehKosong = true)
        }
        return inti
    }

    private fun jika(): Perintah {
        val kata = maju()
        val syarat = ungkapan()
        wajibAkhirBaris("jika")
        val benar = blok()
        val salahCabang = if (cocok(JenisToken.KALAU_TIDAK)) {
            wajibAkhirBaris("kalau tidak")
            blok()
        } else {
            emptyList()
        }
        wajibPenutup("jika", kata.baris)
        return Jika(syarat, benar, salahCabang, kata.baris)
    }

    private fun ulangi(): Perintah {
        val kata = maju()
        if (cocok(JenisToken.SELAMA)) {
            val syarat = ungkapan()
            wajibAkhirBaris("ulangi selama")
            val isi = blok()
            wajibPenutup("ulangi", kata.baris)
            return UlangiSelama(syarat, isi, kata.baris)
        }
        val jumlah = ungkapan(bolehKali = false)
        if (!cocok(JenisToken.KALI)) {
            salah(
                lihat(),
                "Pengulangan hitung harus ditutup kata kali.",
                "Tulis ulangi 3 kali, atau ulangi selama lalu syaratnya."
            )
        }
        wajibAkhirBaris("ulangi kali")
        val isi = blok()
        wajibPenutup("ulangi", kata.baris)
        return UlangiKali(jumlah, isi, kata.baris)
    }

    private fun untukSetiap(): Perintah {
        val kata = maju()
        val nama = wajibNama("sesudah untuk setiap", "untuk setiap nama dalam daftarNama")
        if (!cocok(JenisToken.DALAM)) {
            salah(
                lihat(),
                "Sesudah nama ${nama.tulisan} harus ada kata dalam.",
                "Tulis untuk setiap ${nama.tulisan} dalam lalu nama daftarnya."
            )
        }
        val daftar = ungkapan()
        wajibAkhirBaris("untuk setiap")
        val isi = blok()
        wajibPenutup("ulangi", kata.baris)
        return UntukSetiap(nama, daftar, isi, kata.baris)
    }

    private fun fungsi(): Perintah {
        val kata = maju()
        val nama = wajibNama("sesudah fungsi", "fungsi hitungTotal harga ongkir")
        val masukan = mutableListOf<Token>()
        val jenisMasukan = mutableListOf<JenisNilai?>()
        while (lihat().jenis == JenisToken.NAMA) {
            masukan += maju()
            jenisMasukan += if (cocok(JenisToken.BERJENIS)) {
                jenisNilai("sesudah berjenis pada masukan fungsi")
            } else {
                null
            }
        }
        val jenisHasil = if (cocok(JenisToken.MENGHASILKAN)) {
            jenisNilai("sesudah menghasilkan")
        } else {
            null
        }
        wajibAkhirBaris("fungsi")
        val isi = blok()
        wajibPenutup("fungsi", kata.baris)
        return BuatFungsi(nama, masukan, isi, jenisMasukan, jenisHasil)
    }

    private fun kembali(): Perintah {
        val kata = maju()
        val nilai = if (lihat().jenis == JenisToken.BARIS_BARU || diAkhir()) {
            null
        } else {
            ungkapan()
        }
        wajibAkhirBaris("kembali")
        return Kembali(nilai, kata.baris)
    }

    private fun ucapkan(): Perintah {
        val kata = maju()
        if (lihat().jenis == JenisToken.BARIS_BARU || diAkhir()) {
            salah(
                lihat(),
                "Ucapkan belum punya nilai yang diucapkan.",
                "Tulis ucapkan lalu teks atau nama nilai, misalnya ucapkan harga."
            )
        }
        val nilai = ungkapan()
        wajibAkhirBaris("ucapkan")
        return Ucapkan(nilai, kata.baris)
    }

    private fun ubahNilai(): Perintah {
        val kata = maju()
        val nama = wajibNama("sesudah ubah", "ubah pilihan sama dengan \"Nasi ayam\"")
        if (!cocok(JenisToken.SAMA_DENGAN)) {
            salah(
                lihat(),
                "Sesudah nama ${nama.tulisan} harus ada kata sama dengan.",
                "Tulis ubah ${nama.tulisan} sama dengan lalu nilai barunya."
            )
        }
        val nilai = ungkapan()
        wajibAkhirBaris("ubah")
        return UbahNilai(nama, nilai, kata.baris)
    }

    /** buka layar "Rincian": pindah ke layar lain program ini. */
    private fun bukaLayar(): Perintah {
        val kata = maju()
        if (!cocok(JenisToken.LAYAR)) {
            salah(
                lihat(),
                "Sesudah buka harus ada kata layar.",
                "Tulis buka layar lalu judul layarnya, misalnya buka layar \"Rincian\"."
            )
        }
        val judul = wajibTeksTetap(
            "judul layar yang dibuka",
            "buka layar \"Rincian\""
        )
        wajibAkhirBaris("buka layar")
        return BukaLayar(judul, kata.baris)
    }

    /** tutup layar: kembali ke layar sebelumnya. */
    private fun tutupLayar(): Perintah {
        val kata = maju()
        if (!cocok(JenisToken.LAYAR)) {
            salah(
                lihat(),
                "Sesudah tutup harus ada kata layar.",
                "Tulis tutup layar pada satu baris untuk kembali ke layar sebelumnya."
            )
        }
        wajibAkhirBaris("tutup layar")
        return TutupLayar(kata.baris)
    }

    /**
     * Blok layar aturan 0.4: satu baris satu unsur, ditutup
     * selesai layar. Label unsur berupa teks tetap supaya yang
     * didengar pembaca layar tidak berubah-ubah; judul, tulisan,
     * dan keterangan baris menu boleh nama nilai keadaan.
     */
    private fun layar(): Perintah {
        val kata = maju()
        val judul = wajibTeksTetap(
            "judul layar",
            "layar \"Warung Nusantara\""
        )
        wajibAkhirBaris("layar")
        val unsur = mutableListOf<Unsur>()
        lewatiBarisKosong()
        while (!diAkhir() && lihat().jenis != JenisToken.SELESAI) {
            unsur += unsurLayar()
            lewatiBarisKosong()
        }
        wajibPenutup("layar", kata.baris)
        return LayarBlok(judul, unsur, kata.baris)
    }

    private fun unsurLayar(): Unsur {
        val awal = lihat()
        return when (awal.jenis) {
            JenisToken.JUDUL -> {
                maju()
                val nilai = nilaiTeksUnsur("judul")
                wajibAkhirBaris("judul")
                JudulUnsur(nilai, awal.baris)
            }
            JenisToken.TULISAN -> {
                maju()
                val nilai = nilaiTeksUnsur("tulisan")
                wajibAkhirBaris("tulisan")
                TulisanUnsur(nilai, awal.baris)
            }
            JenisToken.TOMBOL -> {
                maju()
                val label = wajibTeksTetap(
                    "label tombol",
                    "tombol \"Pesan sekarang\" ketuk pesanSekarang"
                )
                val penangan = wajibPenanganKetuk("tombol", label)
                wajibAkhirBaris("tombol")
                TombolUnsur(label, penangan, awal.baris)
            }
            JenisToken.BARIS_MENU -> {
                maju()
                val judul = wajibTeksTetap(
                    "judul baris menu",
                    "baris menu \"Nasi ayam\" \"Rp15.000\" ketuk pilihMenu"
                )
                val keterangan = when (lihat().jenis) {
                    JenisToken.TEKS, JenisToken.NAMA -> nilaiTeksUnsur("keterangan baris menu")
                    else -> null
                }
                val penangan = wajibPenanganKetuk("baris menu", judul)
                wajibAkhirBaris("baris menu")
                BarisMenuUnsur(judul, keterangan, penangan, awal.baris)
            }
            JenisToken.ISIAN -> {
                maju()
                val nama = wajibNama(
                    "sesudah isian",
                    "isian namaPembeli \"Nama pembeli\""
                )
                val label = wajibTeksTetap(
                    "label isian",
                    "isian namaPembeli \"Nama pembeli\""
                )
                val nilaiAwal = if (lihat().jenis == JenisToken.TEKS) {
                    maju().nilai as String
                } else {
                    ""
                }
                wajibAkhirBaris("isian")
                IsianUnsur(nama, label, nilaiAwal, awal.baris)
            }
            JenisToken.DAFTAR_MENU -> {
                maju()
                if (!cocok(JenisToken.DALAM)) {
                    salah(
                        lihat(),
                        "Sesudah daftar menu harus ada kata dalam lalu nama daftarnya.",
                        "Tulis daftar menu dalam belanja ketuk pilihBarang."
                    )
                }
                val namaDaftar = wajibNama(
                    "sesudah daftar menu dalam",
                    "daftar menu dalam belanja ketuk pilihBarang"
                )
                val penangan = wajibPenanganKetuk("daftar menu", namaDaftar.tulisan)
                wajibAkhirBaris("daftar menu")
                DaftarMenuUnsur(namaDaftar, penangan, awal.baris)
            }
            JenisToken.CENTANG -> {
                maju()
                val nama = wajibNama(
                    "sesudah centang",
                    "centang suaraAktif \"Suara aktif\" benar"
                )
                val label = wajibTeksTetap(
                    "label centang",
                    "centang suaraAktif \"Suara aktif\" benar"
                )
                val nilaiAwal = when {
                    lihat().jenis == JenisToken.NAMA &&
                        lihat().tulisan == "benar" -> {
                        maju()
                        true
                    }
                    lihat().jenis == JenisToken.NAMA &&
                        lihat().tulisan == "salah" -> {
                        maju()
                        false
                    }
                    else -> false
                }
                wajibAkhirBaris("centang")
                CentangUnsur(nama, label, nilaiAwal, awal.baris)
            }
            JenisToken.PILIH_SATU -> {
                maju()
                val nama = wajibNama(
                    "sesudah pilih satu",
                    "pilih satu ukuranSuara \"Ukuran suara\" \"Kecil\" \"Besar\""
                )
                val label = wajibTeksTetap(
                    "label pilih satu",
                    "pilih satu ukuranSuara \"Ukuran suara\" \"Kecil\" \"Besar\""
                )
                val pilihan = mutableListOf<String>()
                while (lihat().jenis == JenisToken.TEKS) {
                    pilihan += maju().nilai as String
                }
                if (pilihan.size < 2) {
                    salah(
                        lihat(),
                        "Pilih satu \"$label\" butuh paling sedikit dua pilihan.",
                        "Tulis labelnya lalu pilihan-pilihannya dalam tanda kutip, misalnya \"Kecil\" \"Sedang\" \"Besar\"."
                    )
                }
                wajibAkhirBaris("pilih satu")
                PilihanUnsur(nama, label, pilihan, awal.baris)
            }
            else -> salah(
                awal,
                "Di dalam layar hanya boleh ada judul, tulisan, baris menu, daftar menu, isian, centang, pilih satu, dan tombol.",
                "Pindahkan perintah ${awal.tulisan} ke luar layar, atau ganti dengan unsur tampilan."
            )
        }
    }

    /** Teks tetap wajib untuk label yang tidak boleh berubah. */
    private fun wajibTeksTetap(tempat: String, contoh: String): String {
        val token = lihat()
        if (token.jenis != JenisToken.TEKS) {
            salah(
                token,
                "Label $tempat belum ditulis sebagai teks tetap.",
                "Tulis label dalam tanda kutip, misalnya $contoh."
            )
        }
        maju()
        return token.nilai as String
    }

    /** Nilai unsur: teks tetap atau nama nilai keadaan. */
    private fun nilaiTeksUnsur(tempat: String): Ungkapan {
        val token = lihat()
        return when (token.jenis) {
            JenisToken.TEKS -> {
                maju()
                NilaiTetap(token.nilai, token.baris)
            }
            JenisToken.NAMA -> {
                maju()
                NamaNilai(token)
            }
            else -> salah(
                token,
                "Isi $tempat belum ditulis.",
                "Tulis teks dalam tanda kutip atau nama nilai keadaan sesudah kata $tempat."
            )
        }
    }

    /** Penangan ketuk wajib: ketukan tidak boleh diam. */
    private fun wajibPenanganKetuk(jenisUnsur: String, label: String): Token {
        if (!cocok(JenisToken.KETUK)) {
            salah(
                lihat(),
                "$jenisUnsur \"$label\" belum punya perintah ketuk, jadi ketukannya akan diam.",
                "Tambahkan ketuk lalu nama fungsi penangannya, misalnya ketuk pilihMenu."
            )
        }
        return wajibNama("sesudah ketuk", "ketuk pilihMenu")
    }

    private fun blok(): List<Perintah> {
        val isi = mutableListOf<Perintah>()
        lewatiBarisKosong()
        while (!diAkhir() &&
            lihat().jenis != JenisToken.KALAU_TIDAK &&
            lihat().jenis != JenisToken.SELESAI
        ) {
            isi += perintah()
            lewatiBarisKosong()
        }
        return isi
    }

    private fun wajibPenutup(namaBlok: String, barisPembuka: Int) {
        val selesai = lihat()
        if (selesai.jenis != JenisToken.SELESAI) {
            salah(
                selesai,
                "Blok $namaBlok dari baris $barisPembuka belum ditutup.",
                "Tambahkan baris selesai $namaBlok sesudah isi bloknya."
            )
        }
        maju()
        val penutup = lihat()
        val cocokNama = when (namaBlok) {
            "jika" -> penutup.jenis == JenisToken.JIKA
            "ulangi" -> penutup.jenis == JenisToken.ULANGI
            "fungsi" -> penutup.jenis == JenisToken.FUNGSI
            "layar" -> penutup.jenis == JenisToken.LAYAR
            else -> false
        }
        if (!cocokNama) {
            salah(
                penutup,
                "Penutup blok harus berbunyi selesai $namaBlok.",
                "Ganti baris ini menjadi selesai $namaBlok."
            )
        }
        maju()
        wajibAkhirBaris("selesai $namaBlok")
    }

    private fun ungkapan(bolehKali: Boolean = true): Ungkapan = atau(bolehKali)

    private fun atau(bolehKali: Boolean): Ungkapan {
        var kiri = dan(bolehKali)
        while (lihat().jenis == JenisToken.ATAU) {
            val operator = maju()
            kiri = DuaSisi(kiri, operator, dan(bolehKali))
        }
        return kiri
    }

    private fun dan(bolehKali: Boolean): Ungkapan {
        var kiri = bukan(bolehKali)
        while (lihat().jenis == JenisToken.DAN) {
            val operator = maju()
            kiri = DuaSisi(kiri, operator, bukan(bolehKali))
        }
        return kiri
    }

    private fun bukan(bolehKali: Boolean): Ungkapan {
        if (lihat().jenis == JenisToken.BUKAN) {
            val kata = maju()
            return Bukan(bukan(bolehKali), kata.baris)
        }
        return banding(bolehKali)
    }

    private fun banding(bolehKali: Boolean): Ungkapan {
        var kiri = tambahKurang(bolehKali)
        while (lihat().jenis in setOf(
                JenisToken.SAMA_DENGAN,
                JenisToken.LEBIH_DARI,
                JenisToken.KURANG_DARI
            )
        ) {
            val operator = maju()
            kiri = DuaSisi(kiri, operator, tambahKurang(bolehKali))
        }
        return kiri
    }

    private fun tambahKurang(bolehKali: Boolean): Ungkapan {
        var kiri = kaliBagi(bolehKali)
        while (lihat().jenis == JenisToken.TAMBAH || lihat().jenis == JenisToken.KURANG) {
            val operator = maju()
            kiri = DuaSisi(kiri, operator, kaliBagi(bolehKali))
        }
        return kiri
    }

    private fun kaliBagi(bolehKali: Boolean): Ungkapan {
        var kiri = utama()
        while ((bolehKali && lihat().jenis == JenisToken.KALI) ||
            lihat().jenis == JenisToken.BAGI
        ) {
            val operator = maju()
            kiri = DuaSisi(kiri, operator, utama())
        }
        return kiri
    }

    /**
     * Nilai utama dan panggilan fungsi tanpa kurung. Masukan fungsi
     * adalah nilai sederhana berurutan, misalnya hitungTotal harga
     * ongkir. Ungkapan hitung sebagai masukan dibungkus kurung biasa,
     * misalnya hitungTotal (harga tambah 1000) ongkir, supaya batas
     * masukan selalu terdengar jelas.
     */
    private fun utama(): Ungkapan {
        val token = lihat()
        return when (token.jenis) {
            JenisToken.ANGKA -> {
                maju()
                NilaiTetap(token.nilai, token.baris)
            }
            JenisToken.TEKS -> {
                maju()
                NilaiTetap(token.nilai, token.baris)
            }
            JenisToken.DAFTAR -> daftar()
            JenisToken.TANYA -> {
                maju()
                if (!mulaiNilaiSederhana(lihat())) {
                    salah(
                        lihat(),
                        "Tanya belum punya pertanyaan.",
                        "Tulis tanya lalu pertanyaan dalam tanda kutip."
                    )
                }
                TanyaNilai(nilaiSederhana(), token.baris)
            }
            JenisToken.KURUNG_BUKA -> {
                maju()
                val isi = ungkapan()
                if (!cocok(JenisToken.KURUNG_TUTUP)) {
                    salah(
                        lihat(),
                        "Kurung buka dari baris ${token.baris} belum ditutup.",
                        "Tambahkan kurung tutup pada baris yang sama."
                    )
                }
                Kelompok(isi, token.baris)
            }
            JenisToken.NAMA -> {
                val nama = maju()
                val masukan = mutableListOf<Ungkapan>()
                while (mulaiNilaiSederhana(lihat())) {
                    masukan += nilaiSederhana()
                }
                if (masukan.isEmpty()) {
                    NamaNilai(nama)
                } else {
                    PanggilFungsi(nama, masukan)
                }
            }
            JenisToken.BARIS_BARU, JenisToken.AKHIR -> salah(
                token,
                "Nilai belum ditulis.",
                "Tulis angka, teks, nama nilai, daftar, atau panggilan fungsi."
            )
            else -> salah(
                token,
                "Kata ${token.tulisan} tidak bisa memulai nilai.",
                "Periksa urutan kata pada baris ini. Nilai dimulai angka, teks, nama, daftar, tanya, atau kurung buka."
            )
        }
    }

    private fun nilaiSederhana(): Ungkapan {
        val token = lihat()
        return when (token.jenis) {
            JenisToken.ANGKA, JenisToken.TEKS, JenisToken.DAFTAR,
            JenisToken.TANYA, JenisToken.KURUNG_BUKA -> utama()
            JenisToken.NAMA -> {
                val nama = maju()
                NamaNilai(nama)
            }
            else -> salah(
                token,
                "Masukan fungsi tidak sah di dekat kata ${token.tulisan}.",
                "Masukan fungsi berupa angka, teks, nama nilai, daftar, atau ungkapan dalam kurung."
            )
        }
    }

    private fun daftar(): Ungkapan {
        val kata = maju()
        if (!mulaiNilaiSederhana(lihat())) {
            return DaftarNilai(emptyList(), kata.baris)
        }
        val isi = mutableListOf<Ungkapan>()
        isi += nilaiSederhana()
        while (cocok(JenisToken.KOMA)) {
            if (!mulaiNilaiSederhana(lihat())) {
                salah(
                    lihat(),
                    "Sesudah koma daftar harus ada nilai berikutnya.",
                    "Tulis nilai berikutnya atau hapus koma terakhir."
                )
            }
            isi += nilaiSederhana()
        }
        return DaftarNilai(isi, kata.baris)
    }

    private fun mulaiNilaiSederhana(token: Token): Boolean =
        token.jenis in setOf(
            JenisToken.ANGKA,
            JenisToken.TEKS,
            JenisToken.NAMA,
            JenisToken.DAFTAR,
            JenisToken.TANYA,
            JenisToken.KURUNG_BUKA
        )

    private fun wajibNama(tempat: String, contoh: String): Token {
        val token = lihat()
        if (token.jenis != JenisToken.NAMA) {
            salah(
                token,
                "Nama belum ditulis $tempat.",
                "Tulis nama satu kata, misalnya $contoh."
            )
        }
        return maju()
    }

    private fun wajibAkhirBaris(namaPerintah: String) {
        if (diAkhir()) return
        if (cocok(JenisToken.BARIS_BARU)) return
        val token = lihat()
        salah(
            token,
            "Perintah $namaPerintah sudah selesai, tetapi masih ada kata ${token.tulisan}.",
            "Satu perintah satu baris. Pindahkan kata berikutnya ke baris baru atau periksa operatornya."
        )
    }

    private fun lewatiBarisKosong() {
        while (cocok(JenisToken.BARIS_BARU)) {
            // Baris kosong hanya pemisah yang enak didengar.
        }
    }

    private fun cocok(jenis: JenisToken): Boolean {
        if (lihat().jenis != jenis) return false
        maju()
        return true
    }

    private fun maju(): Token {
        val sekarang = lihat()
        if (posisi < token.size - 1) posisi++
        return sekarang
    }

    private fun lihat(): Token = token[posisi]
    private fun diAkhir(): Boolean = lihat().jenis == JenisToken.AKHIR

    private fun salah(token: Token, pesan: String, perbaikan: String): Nothing {
        throw BahasaError(token.baris, pesan, perbaikan)
    }
}

// ---------------------------------------------------------------------
// Pemeriksa makna sebelum program berjalan
// ---------------------------------------------------------------------

private data class KeteranganNama(
    val jenis: JenisNilai = JenisNilai.APA_SAJA,
    val tetap: Boolean = false,
    val fungsi: Boolean = false,
    val masukanMinimum: Int? = null,
    val masukanMaksimum: Int? = null,
    val jenisMasukan: List<JenisNilai> = emptyList(),
    val jenisHasil: JenisNilai? = null
)

private class LingkupPemeriksa(
    val induk: LingkupPemeriksa? = null,
    val batasFungsi: Boolean = false
) {
    val nama = mutableMapOf<String, KeteranganNama>()

    fun cari(namaDicari: String): KeteranganNama? =
        nama[namaDicari] ?: induk?.cari(namaDicari)

    /**
     * Nama yang akan diubah perintah buat: pencarian berhenti di
     * batas fungsi, karena buat di dalam fungsi membuat nilai
     * lokal dan tidak mengubah nilai global yang namanya sama.
     */
    fun cariUntukBuat(namaDicari: String): KeteranganNama? {
        nama[namaDicari]?.let { return it }
        if (batasFungsi) return null
        return induk?.cariUntukBuat(namaDicari)
    }

    fun semuaNama(): Set<String> {
        val hasil = mutableSetOf<String>()
        var lingkup: LingkupPemeriksa? = this
        while (lingkup != null) {
            hasil += lingkup.nama.keys
            lingkup = lingkup.induk
        }
        return hasil
    }
}

private val MASUKAN_FUNGSI_BAWAAN: Map<String, IntRange> = mapOf(
    "panjang" to 1..1,
    "ambil" to 2..2,
    "tambahKe" to 2..2,
    "ubahIsi" to 3..3,
    "hapusIsi" to 2..2,
    "sisaBagi" to 2..2,
    "acak" to 2..2,
    "angka" to 1..1,
    "teks" to 1..1,
    "bulatkan" to 1..2,
    "rupiah" to 1..1,
    "hurufBesar" to 1..1,
    "hurufKecil" to 1..1,
    "gabung" to 1..2,
    "jenis" to 1..1,
    "akar" to 1..1,
    "pangkat" to 2..2
)

/**
 * Pemeriksa sebelum program berjalan, aturan 0.4.
 *
 * Selain nama, lingkup, dan keamanan tampilan, pemeriksa ini
 * memeriksa jenis nilai: jenis yang dinyatakan dengan berjenis,
 * jenis yang disimpulkan dari nilai awal, masukan dan hasil
 * fungsi yang dinyatakan, syarat benar salah, hitungan angka,
 * isi daftar, dan nilai terikat layar. Kesalahan jenis disebut
 * sebelum program berjalan, berbahasa Indonesia, menyebut baris
 * dan perbaikannya, meniru ketegasan Java dan Kotlin dengan kata
 * kita sendiri. Nilai yang jenisnya belum diketahui, misalnya
 * masukan fungsi lama tanpa berjenis, diperlakukan apa saja
 * supaya program lama tetap berjalan; begitu jenisnya
 * dinyatakan atau bisa disimpulkan, pemeriksa menjaganya.
 */
private class Pemeriksa {
    private val global = LingkupPemeriksa(batasFungsi = true)
    private var namaGlobalMendatang: Set<String> = emptySet()
    private var jenisGlobalMendatang: Map<String, JenisNilai> = emptyMap()
    private var fungsiTingkatAtas: Map<String, BuatFungsi> = emptyMap()
    private val labelTerpakai = mutableMapOf<String, Int>()
    private var judulSemuaLayar: Set<String> = emptySet()
    private val namaPenanganKetuk = mutableSetOf<String>()
    private var namaFungsiSekarang: String? = null
    private var jenisHasilSekarang: JenisNilai? = null

    init {
        global.nama["benar"] = KeteranganNama(
            jenis = JenisNilai.BENAR_SALAH, tetap = true
        )
        global.nama["salah"] = KeteranganNama(
            jenis = JenisNilai.BENAR_SALAH, tetap = true
        )
        global.nama["kosong"] = KeteranganNama(
            jenis = JenisNilai.KOSONG, tetap = true
        )
        MASUKAN_FUNGSI_BAWAAN.forEach { (nama, rentang) ->
            global.nama[nama] = KeteranganNama(
                jenis = JenisNilai.FUNGSI,
                tetap = true,
                fungsi = true,
                masukanMinimum = rentang.first,
                masukanMaksimum = rentang.last
            )
        }
    }

    fun periksa(program: List<Perintah>) {
        // Fungsi tingkat atas boleh dipanggil sebelum baris
        // pembuatannya, seperti fungsi bantuan yang ditulis di bawah.
        program.filterIsInstance<BuatFungsi>().forEach { fungsi ->
            daftarkanFungsi(global, fungsi, tingkatAtas = true)
        }
        // Badan fungsi boleh membaca nilai global yang ditulis
        // sesudah fungsi, karena fungsi baru berjalan ketika
        // dipanggil. Jenis global yang dinyatakan dicatat lebih
        // dulu supaya layar dan fungsi bisa memeriksanya.
        namaGlobalMendatang = program.filterIsInstance<BuatNilai>()
            .map { it.nama.tulisan }
            .toSet()
        jenisGlobalMendatang = program.filterIsInstance<BuatNilai>()
            .mapNotNull { perintah ->
                perintah.jenisDinyatakan?.let {
                    perintah.nama.tulisan to it
                }
            }
            .toMap()
        fungsiTingkatAtas = program.filterIsInstance<BuatFungsi>()
            .associateBy { it.nama.tulisan }
        daftarkanLayarDanIsian(program)
        // Perintah tingkat atas diperiksa dulu, badan fungsi
        // sesudahnya, supaya jenis nilai global sudah diketahui
        // ketika badan fungsi diperiksa.
        periksaBlok(
            program, global, dalamFungsi = false,
            tingkatAtas = true, tundaFungsi = true
        )
        program.filterIsInstance<BuatFungsi>().forEach { fungsi ->
            periksaPerintah(fungsi, global, dalamFungsi = false)
        }
    }

    private fun periksaBlok(
        isi: List<Perintah>,
        lingkup: LingkupPemeriksa,
        dalamFungsi: Boolean,
        tingkatAtas: Boolean = false,
        tundaFungsi: Boolean = false
    ) {
        isi.filterIsInstance<BuatFungsi>().forEach { fungsi ->
            if (!tingkatAtas || lingkup !== global) {
                daftarkanFungsi(lingkup, fungsi, tingkatAtas = false)
            }
        }
        isi.forEach { perintah ->
            if (tundaFungsi && perintah is BuatFungsi) {
                return@forEach
            }
            periksaPerintah(perintah, lingkup, dalamFungsi)
        }
    }

    private fun daftarkanFungsi(
        lingkup: LingkupPemeriksa,
        fungsi: BuatFungsi,
        tingkatAtas: Boolean
    ) {
        val nama = fungsi.nama.tulisan
        larangNamaBawaan(fungsi.nama)
        val lama = lingkup.nama[nama]
        if (lama != null && !(tingkatAtas && lama.fungsi &&
                lama.masukanMinimum == fungsi.masukan.size)
        ) {
            salah(
                fungsi.nama,
                "Nama $nama sudah dipakai pada lingkup ini.",
                "Pilih nama fungsi lain yang belum dipakai."
            )
        }
        lingkup.nama[nama] = KeteranganNama(
            jenis = JenisNilai.FUNGSI,
            tetap = true,
            fungsi = true,
            masukanMinimum = fungsi.masukan.size,
            masukanMaksimum = fungsi.masukan.size,
            jenisMasukan = fungsi.jenisMasukan.map {
                it ?: JenisNilai.APA_SAJA
            },
            jenisHasil = fungsi.jenisHasil
        )
    }

    private fun periksaPerintah(
        perintah: Perintah,
        lingkup: LingkupPemeriksa,
        dalamFungsi: Boolean
    ) {
        when (perintah) {
            is BuatNilai -> periksaBuatNilai(perintah, lingkup)
            is Jika -> {
                val jenisSyarat = jenisUngkapan(perintah.syarat, lingkup)
                wajibJenis(
                    jenisSyarat, JenisNilai.BENAR_SALAH,
                    perintah.baris, "Syarat jika"
                )
                periksaBlok(
                    perintah.cabangBenar,
                    LingkupPemeriksa(lingkup), dalamFungsi
                )
                periksaBlok(
                    perintah.cabangSalah,
                    LingkupPemeriksa(lingkup), dalamFungsi
                )
            }
            is UlangiKali -> {
                val jenisJumlah = jenisUngkapan(perintah.jumlah, lingkup)
                wajibJenis(
                    jenisJumlah, JenisNilai.ANGKA,
                    perintah.baris, "Jumlah ulangi"
                )
                periksaBlok(
                    perintah.isi, LingkupPemeriksa(lingkup), dalamFungsi
                )
            }
            is UlangiSelama -> {
                val jenisSyarat = jenisUngkapan(perintah.syarat, lingkup)
                wajibJenis(
                    jenisSyarat, JenisNilai.BENAR_SALAH,
                    perintah.baris, "Syarat ulangi selama"
                )
                periksaBlok(
                    perintah.isi, LingkupPemeriksa(lingkup), dalamFungsi
                )
            }
            is UntukSetiap -> {
                val jenisDaftar = jenisUngkapan(perintah.daftar, lingkup)
                val jenisIsi = when {
                    jenisDaftar.dasar == DasarJenis.DAFTAR ->
                        jenisDaftar.isiDaftar ?: JenisNilai.APA_SAJA
                    jenisDaftar.dasar == DasarJenis.APA_SAJA ->
                        JenisNilai.APA_SAJA
                    else -> {
                        salahJenis(
                            perintah.baris,
                            "Nilai sesudah dalam pada untuk setiap",
                            JenisNilai.daftar(JenisNilai.APA_SAJA),
                            jenisDaftar,
                            "Tulis nama daftar sesudah kata dalam, misalnya untuk setiap barang dalam belanja."
                        )
                    }
                }
                larangNamaBawaan(perintah.nama)
                val anak = LingkupPemeriksa(lingkup)
                anak.nama[perintah.nama.tulisan] =
                    KeteranganNama(jenis = jenisIsi)
                periksaBlok(perintah.isi, anak, dalamFungsi)
            }
            is BuatFungsi -> periksaBuatFungsi(perintah, lingkup)
            is Kembali -> {
                if (!dalamFungsi) {
                    throw BahasaError(
                        perintah.baris,
                        "Kembali hanya boleh ditulis di dalam fungsi.",
                        "Pindahkan kembali ke dalam blok fungsi, atau pakai ucapkan untuk mengeluarkan hasil."
                    )
                }
                val jenisKembali = perintah.nilai?.let {
                    jenisUngkapan(it, lingkup)
                } ?: JenisNilai.KOSONG
                val hasil = jenisHasilSekarang
                if (hasil != null && !jenisKembali.bolehMasuk(hasil)) {
                    throw BahasaError(
                        perintah.baris,
                        "Fungsi $namaFungsiSekarang dinyatakan menghasilkan ${hasil.nama()}, tetapi kembali memberi ${jenisKembali.nama()}.",
                        "Beri nilai ${hasil.nama()} pada kembali, atau ubah pernyataan menghasilkan pada baris fungsi."
                    )
                }
            }
            is Ucapkan -> jenisUngkapan(perintah.nilai, lingkup)
            is UngkapanSaja -> jenisUngkapan(perintah.nilai, lingkup)
            is UbahNilai -> {
                val jenisBaru = jenisUngkapan(perintah.nilai, lingkup)
                val nama = perintah.nama.tulisan
                val keterangan = lingkup.cari(nama)
                when {
                    keterangan == null &&
                        nama !in namaGlobalMendatang -> salah(
                        perintah.nama,
                        "Nilai $nama belum dibuat, jadi belum bisa diubah.",
                        "Buat dulu dengan buat $nama sama dengan lalu nilainya, atau periksa ejaannya."
                    )
                    keterangan?.tetap == true -> salah(
                        perintah.nama,
                        "Nilai $nama bersifat tetap dan tidak bisa diubah.",
                        "Pakai buat untuk nilai keadaan yang boleh berubah, bukan tetap."
                    )
                    keterangan?.fungsi == true -> salah(
                        perintah.nama,
                        "Nama $nama adalah fungsi dan tidak bisa diubah menjadi nilai.",
                        "Pilih nama nilai keadaan lain untuk diubah."
                    )
                    else -> {
                        val jenisLama = keterangan?.jenis
                            ?: jenisGlobalMendatang[nama]
                            ?: JenisNilai.APA_SAJA
                        if (!jenisBaru.bolehMasuk(jenisLama)) {
                            throw BahasaError(
                                perintah.baris,
                                "Nilai $nama berjenis ${jenisLama.nama()}, tetapi diubah menjadi ${jenisBaru.nama()}.",
                                "Beri nilai ${jenisLama.nama()}, atau nyatakan jenis $nama sejak dibuatnya, misalnya buat $nama berjenis ${jenisLama.nama()} atau kosong sama dengan kosong bila nilainya boleh kosong."
                            )
                        }
                    }
                }
            }
            is LayarBlok -> periksaLayar(perintah)
            is BukaLayar -> {
                if (perintah.judul !in judulSemuaLayar) {
                    val pilihan = if (judulSemuaLayar.isEmpty()) {
                        "Program ini belum punya layar."
                    } else {
                        "Layar yang ada: ${judulSemuaLayar.joinToString(", ")}."
                    }
                    throw BahasaError(
                        perintah.baris,
                        "Layar \"${perintah.judul}\" yang dibuka tidak ada di program ini.",
                        "$pilihan Periksa ejaan judulnya, atau buat layarnya dulu dengan kata layar."
                    )
                }
            }
            is TutupLayar -> {
                if (judulSemuaLayar.isEmpty()) {
                    throw BahasaError(
                        perintah.baris,
                        "Tutup layar dipakai, tetapi program ini tidak punya layar.",
                        "Buat layar dulu dengan kata layar, atau hapus baris tutup layar ini."
                    )
                }
            }
        }
    }

    private fun periksaBuatNilai(
        perintah: BuatNilai,
        lingkup: LingkupPemeriksa
    ) {
        val jenisNilaiAwal = jenisUngkapan(perintah.nilai, lingkup)
        val nama = perintah.nama.tulisan
        larangNamaBawaan(perintah.nama)
        val dinyatakan = perintah.jenisDinyatakan
        if (dinyatakan != null &&
            !jenisNilaiAwal.bolehMasuk(dinyatakan)
        ) {
            throw BahasaError(
                perintah.baris,
                "Nilai $nama dinyatakan berjenis ${dinyatakan.nama()}, tetapi nilai awalnya ${jenisNilaiAwal.nama()}.",
                "Beri nilai awal ${dinyatakan.nama()}, atau ubah pernyataan berjenisnya menjadi ${jenisNilaiAwal.nama()}."
            )
        }
        val jenisEfektif = dinyatakan ?: jenisNilaiAwal
        val lama = lingkup.cariUntukBuat(nama)
        if (perintah.tetap) {
            if (lama != null) {
                salah(
                    perintah.nama,
                    "Nilai tetap $nama tidak bisa dibuat karena nama itu sudah dipakai.",
                    "Pilih nama lain, atau pakai buat bila nilainya memang boleh berubah."
                )
            }
            lingkup.nama[nama] = KeteranganNama(
                jenis = jenisEfektif, tetap = true
            )
            return
        }
        if (lama?.tetap == true) {
            salah(
                perintah.nama,
                "Nilai $nama bersifat tetap dan tidak bisa diubah.",
                "Buat nama baru untuk nilai yang berubah."
            )
        }
        if (lama?.fungsi == true) {
            salah(
                perintah.nama,
                "Nama $nama sudah dipakai fungsi.",
                "Pilih nama nilai lain."
            )
        }
        if (lama == null) {
            lingkup.nama[nama] = KeteranganNama(jenis = jenisEfektif)
            return
        }
        // Buat pada nama yang sudah ada adalah mengubah nilai itu,
        // jadi jenisnya harus tetap sama dengan jenis pertamanya.
        if (dinyatakan != null && dinyatakan != lama.jenis) {
            throw BahasaError(
                perintah.baris,
                "Nilai $nama sudah berjenis ${lama.jenis.nama()}, jadi tidak bisa dinyatakan ulang berjenis ${dinyatakan.nama()}.",
                "Hapus pernyataan berjenis pada baris ini, atau buat nama baru berjenis ${dinyatakan.nama()}."
            )
        }
        if (!jenisNilaiAwal.bolehMasuk(lama.jenis)) {
            throw BahasaError(
                perintah.baris,
                "Nilai $nama berjenis ${lama.jenis.nama()}, tetapi diberi ${jenisNilaiAwal.nama()}.",
                "Beri nilai ${lama.jenis.nama()}, atau buat nama baru untuk nilai ${jenisNilaiAwal.nama()} ini. Bila $nama boleh kosong, nyatakan sejak awal: buat $nama berjenis ${lama.jenis.nama()} atau kosong sama dengan kosong."
            )
        }
    }

    private fun periksaBuatFungsi(
        perintah: BuatFungsi,
        lingkup: LingkupPemeriksa
    ) {
        val anak = LingkupPemeriksa(lingkup, batasFungsi = true)
        namaGlobalMendatang.forEach { nama ->
            if (anak.cari(nama) == null) {
                anak.nama[nama] = KeteranganNama(
                    jenis = jenisGlobalMendatang[nama]
                        ?: JenisNilai.APA_SAJA
                )
            }
        }
        val terlihat = mutableSetOf<String>()
        perintah.masukan.forEachIndexed { nomor, masukan ->
            larangNamaBawaan(masukan)
            if (!terlihat.add(masukan.tulisan)) {
                salah(
                    masukan,
                    "Masukan ${masukan.tulisan} ditulis dua kali.",
                    "Setiap masukan fungsi harus punya nama berbeda."
                )
            }
            // Masukan penangan ketuk berisi judul unsur berupa
            // teks, jadi jenisnya diketahui walau tidak dinyatakan.
            val jenisMasukan = perintah.jenisMasukan.getOrNull(nomor)
                ?: if (nomor == 0 &&
                    perintah.nama.tulisan in namaPenanganKetuk
                ) {
                    JenisNilai.TEKS
                } else {
                    JenisNilai.APA_SAJA
                }
            anak.nama[masukan.tulisan] =
                KeteranganNama(jenis = jenisMasukan)
        }
        val namaSebelumnya = namaFungsiSekarang
        val hasilSebelumnya = jenisHasilSekarang
        namaFungsiSekarang = perintah.nama.tulisan
        jenisHasilSekarang = perintah.jenisHasil
        try {
            periksaBlok(perintah.isi, anak, dalamFungsi = true)
        } finally {
            namaFungsiSekarang = namaSebelumnya
            jenisHasilSekarang = hasilSebelumnya
        }
        val hasil = perintah.jenisHasil
        if (hasil != null &&
            hasil.dasar != DasarJenis.KOSONG &&
            hasil.dasar != DasarJenis.APA_SAJA &&
            !hasil.bolehKosong &&
            !pastiKembali(perintah.isi)
        ) {
            throw BahasaError(
                perintah.baris,
                "Fungsi ${perintah.nama.tulisan} dinyatakan menghasilkan ${hasil.nama()}, tetapi ada jalan yang selesai tanpa kembali.",
                "Tambahkan kembali dengan nilai ${hasil.nama()} pada setiap jalan, atau nyatakan menghasilkan ${hasil.nama()} atau kosong bila hasilnya boleh kosong."
            )
        }
    }

    /** Benar bila setiap jalan blok ini pasti melewati kembali. */
    private fun pastiKembali(isi: List<Perintah>): Boolean =
        isi.any { perintah ->
            when (perintah) {
                is Kembali -> true
                is Jika -> perintah.cabangSalah.isNotEmpty() &&
                    pastiKembali(perintah.cabangBenar) &&
                    pastiKembali(perintah.cabangSalah)
                else -> false
            }
        }

    /**
     * Memeriksa ungkapan dan mengembalikan jenis nilainya.
     * Kesalahan jenis yang sudah pasti disebut di sini, sebelum
     * program berjalan.
     */
    private fun jenisUngkapan(
        ungkapan: Ungkapan,
        lingkup: LingkupPemeriksa
    ): JenisNilai = when (ungkapan) {
        is NilaiTetap -> when (ungkapan.nilai) {
            null -> JenisNilai.KOSONG
            is Double -> JenisNilai.ANGKA
            is String -> JenisNilai.TEKS
            is Boolean -> JenisNilai.BENAR_SALAH
            else -> JenisNilai.APA_SAJA
        }
        is NamaNilai -> {
            val nama = ungkapan.nama.tulisan
            val keterangan = lingkup.cari(nama)
                ?: throw BahasaError(
                    ungkapan.baris,
                    "Nama $nama belum dibuat.",
                    namaMirip(nama, lingkup.semuaNama())?.let {
                        "Mungkin maksud Bos $it. Periksa ejaannya, atau buat dulu dengan buat $nama sama dengan lalu nilainya."
                    } ?: "Buat dulu dengan buat $nama sama dengan lalu nilainya."
                )
            keterangan.jenis
        }
        is DaftarNilai -> {
            if (ungkapan.isi.isEmpty()) {
                JenisNilai.daftar(JenisNilai.APA_SAJA)
            } else {
                val jenisIsi = ungkapan.isi
                    .map { jenisUngkapan(it, lingkup) }
                    .reduce { gabungan, satu -> gabungan.gabung(satu) }
                JenisNilai.daftar(jenisIsi)
            }
        }
        is Kelompok -> jenisUngkapan(ungkapan.isi, lingkup)
        is Bukan -> {
            val jenisIsi = jenisUngkapan(ungkapan.isi, lingkup)
            wajibJenis(
                jenisIsi, JenisNilai.BENAR_SALAH,
                ungkapan.baris, "Nilai sesudah bukan"
            )
            JenisNilai.BENAR_SALAH
        }
        is DuaSisi -> jenisDuaSisi(ungkapan, lingkup)
        is TanyaNilai -> {
            val jenisPertanyaan =
                jenisUngkapan(ungkapan.pertanyaan, lingkup)
            wajibJenis(
                jenisPertanyaan, JenisNilai.TEKS,
                ungkapan.baris, "Pertanyaan tanya"
            )
            JenisNilai.TEKS
        }
        is PanggilFungsi -> jenisPanggilan(ungkapan, lingkup)
    }

    private fun jenisDuaSisi(
        ungkapan: DuaSisi,
        lingkup: LingkupPemeriksa
    ): JenisNilai {
        val operator = ungkapan.operator
        val kiri = jenisUngkapan(ungkapan.kiri, lingkup)
        val kanan = jenisUngkapan(ungkapan.kanan, lingkup)
        return when (operator.jenis) {
            JenisToken.DAN, JenisToken.ATAU -> {
                val kata = if (operator.jenis == JenisToken.DAN) {
                    "dan"
                } else {
                    "atau"
                }
                wajibJenis(
                    kiri, JenisNilai.BENAR_SALAH,
                    operator.baris, "Nilai sebelum $kata"
                )
                wajibJenis(
                    kanan, JenisNilai.BENAR_SALAH,
                    operator.baris, "Nilai sesudah $kata"
                )
                JenisNilai.BENAR_SALAH
            }
            JenisToken.SAMA_DENGAN -> {
                val bisaDibandingkan =
                    kiri.dasar == DasarJenis.APA_SAJA ||
                        kanan.dasar == DasarJenis.APA_SAJA ||
                        kiri.dasar == DasarJenis.KOSONG ||
                        kanan.dasar == DasarJenis.KOSONG ||
                        kiri.dasar == kanan.dasar
                if (!bisaDibandingkan) {
                    throw BahasaError(
                        operator.baris,
                        "Perbandingan sama dengan antara ${kiri.nama()} dan ${kanan.nama()} tidak akan pernah benar.",
                        "Samakan jenis kedua nilai sebelum dibandingkan, misalnya ubah jawaban tanya menjadi angka dengan fungsi angka."
                    )
                }
                JenisNilai.BENAR_SALAH
            }
            JenisToken.LEBIH_DARI, JenisToken.KURANG_DARI -> {
                val sah = (kiri.bolehMasuk(JenisNilai.ANGKA) &&
                    kanan.bolehMasuk(JenisNilai.ANGKA) &&
                    kiri.dasar != DasarJenis.TEKS &&
                    kanan.dasar != DasarJenis.TEKS) ||
                    (kiri.dasar == DasarJenis.TEKS &&
                        kanan.dasar == DasarJenis.TEKS)
                if (!sah) {
                    throw BahasaError(
                        operator.baris,
                        "Perbandingan ${operator.tulisan.lowercase()} hanya untuk dua angka atau dua teks. Nilai kiri ${kiri.nama()}, nilai kanan ${kanan.nama()}.",
                        "Samakan jenis kedua nilai sebelum dibandingkan."
                    )
                }
                JenisNilai.BENAR_SALAH
            }
            JenisToken.TAMBAH -> when {
                kiri.dasar == DasarJenis.TEKS ||
                    kanan.dasar == DasarJenis.TEKS -> {
                    if (kiri.dasar == DasarJenis.FUNGSI ||
                        kanan.dasar == DasarJenis.FUNGSI
                    ) {
                        throw BahasaError(
                            operator.baris,
                            "Fungsi tidak bisa ditambah dengan teks.",
                            "Panggil fungsinya dulu, lalu tambahkan hasilnya."
                        )
                    }
                    JenisNilai.TEKS
                }
                kiri.dasar == DasarJenis.ANGKA &&
                    kanan.dasar == DasarJenis.ANGKA -> JenisNilai.ANGKA
                kiri.dasar == DasarJenis.DAFTAR &&
                    kanan.dasar == DasarJenis.DAFTAR ->
                    JenisNilai.daftar(
                        (kiri.isiDaftar ?: JenisNilai.APA_SAJA).gabung(
                            kanan.isiDaftar ?: JenisNilai.APA_SAJA
                        )
                    )
                kiri.dasar == DasarJenis.APA_SAJA ||
                    kanan.dasar == DasarJenis.APA_SAJA ->
                    JenisNilai.APA_SAJA
                else -> throw BahasaError(
                    operator.baris,
                    "Tambah hanya untuk dua angka, teks, atau dua daftar. Nilai kiri ${kiri.nama()}, nilai kanan ${kanan.nama()}.",
                    "Ubah salah satu nilai menjadi angka atau teks lebih dulu."
                )
            }
            JenisToken.KURANG, JenisToken.KALI, JenisToken.BAGI -> {
                val kata = operator.tulisan.lowercase()
                wajibJenis(
                    kiri, JenisNilai.ANGKA,
                    operator.baris, "Nilai sebelum $kata"
                )
                wajibJenis(
                    kanan, JenisNilai.ANGKA,
                    operator.baris, "Nilai sesudah $kata"
                )
                JenisNilai.ANGKA
            }
            else -> JenisNilai.APA_SAJA
        }
    }

    private fun jenisPanggilan(
        ungkapan: PanggilFungsi,
        lingkup: LingkupPemeriksa
    ): JenisNilai {
        val nama = ungkapan.nama.tulisan
        val keterangan = lingkup.cari(nama)
            ?: throw BahasaError(
                ungkapan.baris,
                "Fungsi $nama belum dibuat.",
                namaMirip(nama, lingkup.semuaNama())?.let {
                    "Mungkin maksud Bos $it. Periksa ejaannya."
                } ?: "Buat dulu dengan fungsi $nama, atau periksa ejaan nama fungsinya."
            )
        if (!keterangan.fungsi &&
            keterangan.jenis.dasar != DasarJenis.FUNGSI &&
            keterangan.jenis.dasar != DasarJenis.APA_SAJA
        ) {
            throw BahasaError(
                ungkapan.baris,
                "$nama berjenis ${keterangan.jenis.nama()}, bukan fungsi, jadi tidak bisa dipanggil dengan masukan.",
                "Hapus masukan sesudah $nama, atau panggil fungsi yang benar."
            )
        }
        val minimum = keterangan.masukanMinimum
        val maksimum = keterangan.masukanMaksimum
        if (minimum != null && maksimum != null &&
            ungkapan.masukan.size !in minimum..maksimum
        ) {
            val kebutuhan = if (minimum == maksimum) {
                "$minimum masukan"
            } else {
                "$minimum sampai $maksimum masukan"
            }
            throw BahasaError(
                ungkapan.baris,
                "Fungsi $nama butuh $kebutuhan, tetapi diberi ${ungkapan.masukan.size} masukan.",
                "Periksa jumlah nilai sesudah nama $nama."
            )
        }
        val jenisMasukan = ungkapan.masukan.map {
            jenisUngkapan(it, lingkup)
        }
        if (nama in MASUKAN_FUNGSI_BAWAAN && keterangan.fungsi &&
            keterangan.jenisMasukan.isEmpty()
        ) {
            return jenisFungsiBawaan(nama, jenisMasukan, ungkapan.baris)
        }
        jenisMasukan.forEachIndexed { nomor, jenisDiberi ->
            val jenisDiminta = keterangan.jenisMasukan.getOrNull(nomor)
                ?: JenisNilai.APA_SAJA
            if (!jenisDiberi.bolehMasuk(jenisDiminta)) {
                throw BahasaError(
                    ungkapan.baris,
                    "Masukan ke-${nomor + 1} fungsi $nama berjenis ${jenisDiminta.nama()}, tetapi diberi ${jenisDiberi.nama()}.",
                    "Beri nilai ${jenisDiminta.nama()} pada masukan ke-${nomor + 1} fungsi $nama."
                )
            }
        }
        return keterangan.jenisHasil ?: JenisNilai.APA_SAJA
    }

    /** Jenis masukan dan hasil fungsi bawaan, diperiksa sebelum jalan. */
    private fun jenisFungsiBawaan(
        nama: String,
        masukan: List<JenisNilai>,
        baris: Int
    ): JenisNilai {
        fun wajibSatu(
            nomor: Int,
            diharapkan: JenisNilai,
            tempat: String
        ) {
            val diberi = masukan.getOrNull(nomor) ?: return
            if (!diberi.bolehMasuk(diharapkan)) {
                throw BahasaError(
                    baris,
                    "$tempat berjenis ${diharapkan.nama()}, tetapi diberi ${diberi.nama()}.",
                    "Beri nilai ${diharapkan.nama()} kepada $nama."
                )
            }
        }
        fun jenisIsiDaftar(jenis: JenisNilai): JenisNilai =
            if (jenis.dasar == DasarJenis.DAFTAR) {
                jenis.isiDaftar ?: JenisNilai.APA_SAJA
            } else {
                JenisNilai.APA_SAJA
            }
        return when (nama) {
            "panjang" -> {
                val jenis = masukan[0]
                if (jenis.dasar != DasarJenis.TEKS &&
                    jenis.dasar != DasarJenis.DAFTAR &&
                    jenis.dasar != DasarJenis.APA_SAJA
                ) {
                    salahJenis(
                        baris, "Masukan panjang",
                        JenisNilai.TEKS, jenis,
                        "Beri teks atau daftar kepada panjang."
                    )
                }
                JenisNilai.ANGKA
            }
            "ambil" -> {
                wajibSatu(1, JenisNilai.ANGKA, "Nomor isi ambil")
                when (masukan[0].dasar) {
                    DasarJenis.DAFTAR -> jenisIsiDaftar(masukan[0])
                    DasarJenis.TEKS -> JenisNilai.TEKS
                    DasarJenis.APA_SAJA -> JenisNilai.APA_SAJA
                    else -> salahJenis(
                        baris, "Masukan pertama ambil",
                        JenisNilai.daftar(JenisNilai.APA_SAJA),
                        masukan[0],
                        "Beri daftar atau teks, lalu nomor isinya mulai dari 1."
                    )
                }
            }
            "tambahKe", "ubahIsi" -> {
                val jenisDaftar = masukan[0]
                if (jenisDaftar.dasar != DasarJenis.DAFTAR &&
                    jenisDaftar.dasar != DasarJenis.APA_SAJA
                ) {
                    salahJenis(
                        baris, "Masukan pertama $nama",
                        JenisNilai.daftar(JenisNilai.APA_SAJA),
                        jenisDaftar,
                        "Beri daftar kepada $nama."
                    )
                }
                if (nama == "ubahIsi") {
                    wajibSatu(1, JenisNilai.ANGKA, "Nomor isi ubahIsi")
                }
                val jenisIsi = jenisIsiDaftar(jenisDaftar)
                val jenisBaru = masukan.last()
                if (!jenisBaru.bolehMasuk(jenisIsi)) {
                    throw BahasaError(
                        baris,
                        "Daftar ini berisi ${jenisIsi.nama()}, tetapi $nama diberi ${jenisBaru.nama()}.",
                        "Beri nilai ${jenisIsi.nama()} supaya isi daftar tetap satu jenis."
                    )
                }
                jenisDaftar
            }
            "hapusIsi" -> {
                wajibSatu(1, JenisNilai.ANGKA, "Nomor isi hapusIsi")
                if (masukan[0].dasar != DasarJenis.DAFTAR &&
                    masukan[0].dasar != DasarJenis.APA_SAJA
                ) {
                    salahJenis(
                        baris, "Masukan pertama hapusIsi",
                        JenisNilai.daftar(JenisNilai.APA_SAJA),
                        masukan[0],
                        "Beri daftar kepada hapusIsi."
                    )
                }
                jenisIsiDaftar(masukan[0])
            }
            "sisaBagi", "acak", "pangkat" -> {
                wajibSatu(0, JenisNilai.ANGKA, "Masukan pertama $nama")
                wajibSatu(1, JenisNilai.ANGKA, "Masukan kedua $nama")
                JenisNilai.ANGKA
            }
            "angka" -> {
                val jenis = masukan[0]
                if (jenis.dasar != DasarJenis.TEKS &&
                    jenis.dasar != DasarJenis.ANGKA &&
                    jenis.dasar != DasarJenis.APA_SAJA
                ) {
                    salahJenis(
                        baris, "Masukan angka",
                        JenisNilai.TEKS, jenis,
                        "Beri teks jawaban tanya kepada angka, misalnya angka (tanya \"Berapa harganya\")."
                    )
                }
                JenisNilai.ANGKA
            }
            "teks", "jenis" -> JenisNilai.TEKS
            "bulatkan" -> {
                wajibSatu(0, JenisNilai.ANGKA, "Masukan bulatkan")
                if (masukan.size == 2) {
                    wajibSatu(1, JenisNilai.ANGKA, "Digit bulatkan")
                }
                JenisNilai.ANGKA
            }
            "rupiah", "akar" -> {
                wajibSatu(0, JenisNilai.ANGKA, "Masukan $nama")
                if (nama == "rupiah") JenisNilai.TEKS else JenisNilai.ANGKA
            }
            "hurufBesar", "hurufKecil" -> {
                wajibSatu(0, JenisNilai.TEKS, "Masukan $nama")
                JenisNilai.TEKS
            }
            "gabung" -> {
                if (masukan[0].dasar != DasarJenis.DAFTAR &&
                    masukan[0].dasar != DasarJenis.APA_SAJA
                ) {
                    salahJenis(
                        baris, "Masukan pertama gabung",
                        JenisNilai.daftar(JenisNilai.APA_SAJA),
                        masukan[0],
                        "Beri daftar kepada gabung."
                    )
                }
                if (masukan.size == 2) {
                    wajibSatu(1, JenisNilai.TEKS, "Pemisah gabung")
                }
                JenisNilai.TEKS
            }
            else -> JenisNilai.APA_SAJA
        }
    }

    private fun wajibJenis(
        diberi: JenisNilai,
        diharapkan: JenisNilai,
        baris: Int,
        tempat: String
    ) {
        if (!diberi.bolehMasuk(diharapkan)) {
            salahJenis(
                baris, tempat, diharapkan, diberi,
                when (diharapkan.dasar) {
                    DasarJenis.BENAR_SALAH ->
                        "Pakai perbandingan seperti nilai lebih dari 0, sama dengan, atau kurang dari."
                    DasarJenis.ANGKA ->
                        "Ubah nilai itu menjadi angka dengan fungsi angka bila berasal dari jawaban tanya."
                    DasarJenis.TEKS ->
                        "Bungkus teks dengan tanda kutip atau ubah nilai dengan fungsi teks."
                    else ->
                        "Beri nilai ${diharapkan.nama()} pada $tempat."
                }
            )
        }
    }

    private fun salahJenis(
        baris: Int,
        tempat: String,
        diharapkan: JenisNilai,
        diberi: JenisNilai,
        perbaikan: String
    ): Nothing {
        val harus = when (diharapkan.dasar) {
            DasarJenis.BENAR_SALAH -> "harus benar atau salah"
            DasarJenis.ANGKA -> "harus angka"
            DasarJenis.TEKS -> "harus teks"
            DasarJenis.DAFTAR ->
                if (diharapkan.isiDaftar?.dasar == DasarJenis.APA_SAJA) {
                    "harus daftar"
                } else {
                    "harus berjenis ${diharapkan.nama()}"
                }
            else -> "harus berjenis ${diharapkan.nama()}"
        }
        throw BahasaError(
            baris,
            "$tempat $harus, tetapi isinya ${diberi.nama()}.",
            perbaikan
        )
    }

    /**
     * Mendaftarkan nilai terikat layar (isian, centang, pilih
     * satu) sebagai nilai global sebelum fungsi diperiksa, supaya
     * penangan ketuk bisa membacanya. Jenisnya diketahui: isian
     * dan pilihan teks, centang benar salah. Judul setiap layar
     * wajib berbeda supaya buka layar tidak ambigu.
     */
    private fun daftarkanLayarDanIsian(program: List<Perintah>) {
        val layarSemua = program.filterIsInstance<LayarBlok>()
        if (layarSemua.size > 20) {
            throw BahasaError(
                layarSemua[20].baris,
                "Program ini punya ${layarSemua.size} layar, melewati batas aman 20 layar.",
                "Kurangi layarnya supaya perpindahan layar tetap mudah diikuti telinga."
            )
        }
        val judulTerlihat = mutableMapOf<String, Int>()
        layarSemua.forEach { layar ->
            val kunci = layar.judul.trim().lowercase()
            val barisPertama = judulTerlihat[kunci]
            if (barisPertama != null) {
                throw BahasaError(
                    layar.baris,
                    "Judul layar \"${layar.judul.trim()}\" sudah dipakai layar di baris $barisPertama, jadi buka layar ambigu.",
                    "Setiap layar harus punya judul berbeda. Ganti judul layar ini."
                )
            }
            judulTerlihat[kunci] = layar.baris
        }
        judulSemuaLayar = layarSemua.map { it.judul }.toSet()
        layarSemua.forEach { layar ->
            layar.unsur.forEach { unsur ->
                when (unsur) {
                    is TombolUnsur ->
                        namaPenanganKetuk += unsur.penangan.tulisan
                    is BarisMenuUnsur ->
                        namaPenanganKetuk += unsur.penangan.tulisan
                    is DaftarMenuUnsur ->
                        namaPenanganKetuk += unsur.penangan.tulisan
                    else -> Unit
                }
                val (namaToken, jenis) = when (unsur) {
                    is IsianUnsur -> unsur.nama to JenisNilai.TEKS
                    is CentangUnsur ->
                        unsur.nama to JenisNilai.BENAR_SALAH
                    is PilihanUnsur -> unsur.nama to JenisNilai.TEKS
                    else -> return@forEach
                }
                val nama = namaToken.tulisan
                larangNamaBawaan(namaToken)
                if (nama in namaGlobalMendatang) {
                    salah(
                        namaToken,
                        "Nama nilai layar $nama sudah dibuat dengan buat di program ini.",
                        "Unsur layar membuat nilainya sendiri. Hapus baris buat $nama, atau pilih nama lain."
                    )
                }
                if (global.nama.containsKey(nama)) {
                    salah(
                        namaToken,
                        "Nama nilai layar $nama dipakai dua kali.",
                        "Setiap isian, centang, dan pilih satu harus punya nama berbeda supaya nilainya tidak tertukar."
                    )
                }
                global.nama[nama] = KeteranganNama(jenis = jenis)
            }
        }
    }

    /**
     * Pemeriksaan keamanan tampilan sejak awal, mengikuti aturan
     * tetap Bos rasa: setiap nama dan label tampil dan terbaca
     * satu kali. Label kosong, label dobel, label beremoji, kata
     * yang terbaca dua kali, tombol tanpa penangan, dan penangan
     * yang belum dibuat semuanya ditolak sebelum layar dibuka.
     * Jenis nilai keadaan layar juga diperiksa di sini.
     */
    private fun periksaLayar(layar: LayarBlok) {
        // Label wajib satu kali di dalam layarnya sendiri. Label
        // yang sama di layar lain tidak terbaca dobel karena
        // layarnya tidak tampil bersamaan.
        labelTerpakai.clear()
        periksaLabel(layar.judul, layar.baris, "judul layar", 80)
        if (layar.unsur.isEmpty()) {
            throw BahasaError(
                layar.baris,
                "Layar \"${layar.judul}\" masih kosong.",
                "Tambahkan judul, tulisan, baris menu, daftar menu, isian, centang, pilih satu, atau tombol sebelum selesai layar."
            )
        }
        if (layar.unsur.size > 200) {
            throw BahasaError(
                layar.baris,
                "Layar ini punya ${layar.unsur.size} unsur, melewati batas aman 200 unsur.",
                "Kurangi unsur layar ini atau pecah programnya menjadi lebih sederhana."
            )
        }
        layar.unsur.forEach { unsur ->
            when (unsur) {
                is JudulUnsur -> periksaNilaiUnsur(unsur.nilai, "judul", 80)
                is TulisanUnsur ->
                    periksaNilaiUnsur(unsur.nilai, "tulisan", 500)
                is BarisMenuUnsur -> {
                    periksaLabel(unsur.judul, unsur.baris, "judul baris menu", 60)
                    unsur.keterangan?.let { keterangan ->
                        periksaNilaiUnsur(
                            keterangan,
                            "keterangan baris menu",
                            80,
                            daftarkanLabel = false
                        )
                        val teksKeterangan =
                            (keterangan as? NilaiTetap)?.nilai as? String
                        if (teksKeterangan != null &&
                            teksKeterangan.trim().equals(unsur.judul.trim(), true)
                        ) {
                            throw BahasaError(
                                unsur.baris,
                                "Keterangan baris menu sama dengan judulnya, jadi terbaca dobel.",
                                "Tulis keterangan yang menambah informasi, misalnya harganya, atau hapus keterangannya."
                            )
                        }
                    }
                    periksaPenangan(unsur.penangan)
                }
                is TombolUnsur -> {
                    periksaLabel(unsur.label, unsur.baris, "label tombol", 40)
                    periksaPenangan(unsur.penangan)
                }
                is DaftarMenuUnsur -> {
                    val nama = unsur.namaDaftar.tulisan
                    val keterangan = global.cari(nama)
                    if (keterangan == null && nama !in namaGlobalMendatang) {
                        salah(
                            unsur.namaDaftar,
                            "Daftar $nama belum dibuat, jadi daftar menu belum punya isi.",
                            "Buat dulu dengan buat $nama sama dengan daftar lalu isinya, sebelum blok layar."
                        )
                    }
                    if (keterangan?.fungsi == true) {
                        salah(
                            unsur.namaDaftar,
                            "Nama $nama adalah fungsi, bukan daftar.",
                            "Daftar menu memakai nama daftar, misalnya daftar menu dalam belanja ketuk pilihBarang."
                        )
                    }
                    val jenisDaftar = keterangan?.jenis
                        ?: jenisGlobalMendatang[nama]
                        ?: JenisNilai.APA_SAJA
                    if (jenisDaftar.dasar != DasarJenis.DAFTAR &&
                        jenisDaftar.dasar != DasarJenis.APA_SAJA
                    ) {
                        salahJenis(
                            unsur.baris,
                            "Daftar menu dalam $nama",
                            JenisNilai.daftar(JenisNilai.TEKS),
                            jenisDaftar,
                            "Daftar menu lahir dari daftar teks, misalnya buat $nama berjenis daftar teks sama dengan daftar \"Beras\", \"Gula\"."
                        )
                    }
                    if (jenisDaftar.dasar == DasarJenis.DAFTAR) {
                        val jenisIsi = jenisDaftar.isiDaftar
                            ?: JenisNilai.APA_SAJA
                        if (jenisIsi.dasar != DasarJenis.TEKS &&
                            jenisIsi.dasar != DasarJenis.APA_SAJA
                        ) {
                            salahJenis(
                                unsur.baris,
                                "Isi daftar menu $nama",
                                JenisNilai.TEKS,
                                jenisIsi,
                                "Baris menu dibacakan sebagai teks. Isi daftar $nama dengan teks, atau ubah angkanya menjadi teks dengan fungsi teks."
                            )
                        }
                    }
                    periksaPenangan(unsur.penangan)
                }
                is CentangUnsur -> periksaLabel(
                    unsur.label, unsur.baris, "label centang", 60
                )
                is PilihanUnsur -> {
                    periksaLabel(unsur.label, unsur.baris, "label pilih satu", 60)
                    if (unsur.pilihan.size > 10) {
                        throw BahasaError(
                            unsur.baris,
                            "Pilih satu \"${unsur.label}\" punya ${unsur.pilihan.size} pilihan, melewati batas aman 10 pilihan.",
                            "Kurangi pilihannya supaya enak didengar satu per satu."
                        )
                    }
                    unsur.pilihan.forEach { satuPilihan ->
                        periksaLabel(satuPilihan, unsur.baris, "pilihan", 40)
                    }
                }
                is IsianUnsur -> {
                    periksaLabel(unsur.label, unsur.baris, "label isian", 60)
                    if (unsur.nilaiAwal.length > 200) {
                        throw BahasaError(
                            unsur.baris,
                            "Nilai awal isian \"${unsur.label}\" terlalu panjang.",
                            "Nilai awal isian paling banyak 200 huruf."
                        )
                    }
                }
            }
        }
    }

    private fun periksaNilaiUnsur(
        nilai: Ungkapan,
        jenis: String,
        panjangMaksimum: Int,
        daftarkanLabel: Boolean = true
    ) {
        when (nilai) {
            is NilaiTetap -> {
                val teks = nilai.nilai as? String ?: throw BahasaError(
                    nilai.baris,
                    "Isi $jenis harus teks.",
                    "Tulis isi $jenis dalam tanda kutip atau nama nilai keadaan."
                )
                if (daftarkanLabel) {
                    periksaLabel(teks, nilai.baris, jenis, panjangMaksimum)
                } else {
                    periksaIsiLabel(teks, nilai.baris, jenis, panjangMaksimum)
                }
            }
            is NamaNilai -> {
                val nama = nilai.nama.tulisan
                val keterangan = global.cari(nama)
                if (keterangan == null && nama !in namaGlobalMendatang) {
                    throw BahasaError(
                        nilai.baris,
                        "Nilai keadaan $nama belum dibuat.",
                        "Buat dulu dengan buat $nama sama dengan lalu teks keadaannya."
                    )
                }
                val jenisNilai = keterangan?.jenis
                    ?: jenisGlobalMendatang[nama]
                    ?: JenisNilai.APA_SAJA
                if (!jenisNilai.bolehMasuk(JenisNilai.TEKS)) {
                    salahJenis(
                        nilai.baris,
                        "Nilai keadaan $nama pada $jenis",
                        JenisNilai.TEKS,
                        jenisNilai,
                        "Tulisan layar dibacakan sebagai teks. Buat $nama berjenis teks, atau ubah nilainya dengan fungsi teks."
                    )
                }
            }
            else -> throw BahasaError(
                nilai.baris,
                "Isi $jenis hanya boleh teks tetap atau nama nilai keadaan.",
                "Tulis teks dalam tanda kutip, atau nama nilai yang diubah dengan ubah."
            )
        }
    }

    private fun periksaLabel(
        teks: String,
        baris: Int,
        jenis: String,
        panjangMaksimum: Int
    ) {
        periksaIsiLabel(teks, baris, jenis, panjangMaksimum)
        val kunci = teks.trim().lowercase().replace(Regex("\\s+"), " ")
        val barisPertama = labelTerpakai[kunci]
        if (barisPertama != null) {
            throw BahasaError(
                baris,
                "Label \"${teks.trim()}\" sudah dipakai di baris $barisPertama, jadi nama itu terbaca dobel.",
                "Setiap nama dan label cukup satu kali. Ganti label $jenis ini dengan nama lain."
            )
        }
        labelTerpakai[kunci] = baris
    }

    private fun periksaIsiLabel(
        teks: String,
        baris: Int,
        jenis: String,
        panjangMaksimum: Int
    ) {
        if (teks.isBlank()) {
            throw BahasaError(
                baris,
                "Label $jenis kosong, jadi pembaca layar tidak bisa menyebutnya.",
                "Isi label $jenis dengan nama yang jelas dalam tanda kutip."
            )
        }
        if (teks.trim().length > panjangMaksimum) {
            throw BahasaError(
                baris,
                "Label $jenis terlalu panjang, ${teks.trim().length} huruf dari batas $panjangMaksimum huruf.",
                "Pendekkan label $jenis supaya enak didengar, dan pindahkan penjelasan panjang ke tulisan."
            )
        }
        if (teks.codePoints().anyMatch { titik ->
                titik > 0xFFFF || titik in 0x2600..0x27BF || titik == 0xFE0F
            }
        ) {
            throw BahasaError(
                baris,
                "Label $jenis mengandung emoji atau simbol gambar.",
                "Hapus emoji dari label. Nama unsur cukup kata yang jelas, tanpa gambar."
            )
        }
        val kata = teks.lowercase().split(Regex("[^\\p{L}\\p{N}]+"))
            .filter { it.isNotEmpty() }
        for (i in 0 until kata.size - 1) {
            if (kata[i] == kata[i + 1]) {
                throw BahasaError(
                    baris,
                    "Label $jenis terbaca dobel pada kata \"${kata[i]}\".",
                    "Tulis kata ${kata[i]} satu kali saja pada label ini."
                )
            }
        }
    }

    private fun periksaPenangan(penangan: Token) {
        val fungsi = fungsiTingkatAtas[penangan.tulisan]
            ?: salah(
                penangan,
                "Fungsi penangan ketuk ${penangan.tulisan} belum dibuat.",
                "Buat dulu fungsi ${penangan.tulisan} di program ini, atau periksa ejaan nama penangannya."
            )
        if (fungsi.masukan.size > 1) {
            salah(
                penangan,
                "Fungsi penangan ketuk ${penangan.tulisan} punya ${fungsi.masukan.size} masukan.",
                "Penangan ketuk boleh tanpa masukan, atau satu masukan berisi judul unsur yang diketuk."
            )
        }
        val jenisMasukan = fungsi.jenisMasukan.firstOrNull()
        if (jenisMasukan != null &&
            !JenisNilai.TEKS.bolehMasuk(jenisMasukan)
        ) {
            salah(
                penangan,
                "Masukan penangan ketuk ${penangan.tulisan} dinyatakan berjenis ${jenisMasukan.nama()}, padahal isinya judul unsur berupa teks.",
                "Nyatakan masukan penangan berjenis teks, atau hapus pernyataan berjenisnya."
            )
        }
    }

    private fun larangNamaBawaan(nama: Token) {
        if (nama.tulisan in BahasaSpesifikasi.NILAI_BAWAAN ||
            nama.tulisan in MASUKAN_FUNGSI_BAWAAN
        ) {
            salah(
                nama,
                "Nama ${nama.tulisan} sudah dipakai bahasa kita.",
                "Pilih nama lain supaya arti ${nama.tulisan} tidak berubah."
            )
        }
    }

    private fun namaMirip(nama: String, pilihan: Set<String>): String? {
        return pilihan
            .map { it to jarakKata(nama.lowercase(), it.lowercase()) }
            .filter { (_, jarak) -> jarak <= 2 }
            .minByOrNull { it.second }
            ?.first
    }

    private fun jarakKata(a: String, b: String): Int {
        val biaya = Array(a.length + 1) { it }
        for (j in 1..b.length) {
            var sebelumnya = biaya[0]
            biaya[0] = j
            for (i in 1..a.length) {
                val simpan = biaya[i]
                biaya[i] = minOf(
                    biaya[i] + 1,
                    biaya[i - 1] + 1,
                    sebelumnya + (if (a[i - 1] == b[j - 1]) 0 else 1)
                )
                sebelumnya = simpan
            }
        }
        return biaya[a.length]
    }

    private fun salah(token: Token, pesan: String, perbaikan: String): Nothing {
        throw BahasaError(token.baris, pesan, perbaikan)
    }
}

// ---------------------------------------------------------------------
// Penafsir pohon
// ---------------------------------------------------------------------

class BahasaDibatalkan : RuntimeException("Program dihentikan")

private class KembaliDariFungsi(val nilai: Any?) : RuntimeException()

private class Lingkungan(
    val induk: Lingkungan? = null,
    val batasFungsi: Boolean = false
) {
    val nilai = mutableMapOf<String, Any?>()
    val tetap = mutableSetOf<String>()

    fun buatTetap(nama: String, isi: Any?, baris: Int) {
        if (nilai.containsKey(nama)) {
            throw BahasaError(
                baris,
                "Nama $nama sudah dipakai pada lingkup ini.",
                "Pilih nama lain untuk nilai tetap ini."
            )
        }
        nilai[nama] = isi
        tetap += nama
    }

    fun buatAtauUbah(nama: String, isi: Any?, baris: Int) {
        var lingkup: Lingkungan? = this
        while (lingkup != null) {
            if (lingkup.nilai.containsKey(nama)) {
                if (nama in lingkup.tetap) {
                    throw BahasaError(
                        baris,
                        "Nilai $nama bersifat tetap dan tidak bisa diubah.",
                        "Buat nama baru untuk nilai yang berubah."
                    )
                }
                lingkup.nilai[nama] = isi
                return
            }
            if (lingkup.batasFungsi) break
            lingkup = lingkup.induk
        }
        nilai[nama] = isi
    }

    /**
     * Mengubah nilai yang sudah ada di lingkup mana pun, termasuk
     * nilai keadaan global dari dalam fungsi penangan ketuk. Ini
     * beda dari buat, yang membuat nilai lokal di dalam fungsi.
     */
    fun ubahYangAda(nama: String, isi: Any?, baris: Int) {
        var lingkup: Lingkungan? = this
        while (lingkup != null) {
            if (lingkup.nilai.containsKey(nama)) {
                if (nama in lingkup.tetap) {
                    throw BahasaError(
                        baris,
                        "Nilai $nama bersifat tetap dan tidak bisa diubah.",
                        "Pakai buat untuk nilai keadaan yang boleh berubah, bukan tetap."
                    )
                }
                lingkup.nilai[nama] = isi
                return
            }
            lingkup = lingkup.induk
        }
        throw BahasaError(
            baris,
            "Nilai $nama belum dibuat, jadi belum bisa diubah.",
            "Buat dulu dengan buat $nama sama dengan lalu nilainya."
        )
    }

    fun ambil(nama: String, baris: Int): Any? {
        var lingkup: Lingkungan? = this
        while (lingkup != null) {
            if (lingkup.nilai.containsKey(nama)) return lingkup.nilai[nama]
            lingkup = lingkup.induk
        }
        throw BahasaError(
            baris,
            "Nama $nama belum dibuat.",
            "Buat dulu dengan buat $nama sama dengan lalu nilainya."
        )
    }
}

private data class FungsiPengguna(
    val deklarasi: BuatFungsi,
    val lingkungan: Lingkungan
)

private data class FungsiBawaan(
    val nama: String,
    val jalan: (List<Any?>, Int) -> Any?
)

private class Penafsir(
    private val host: BahasaHost,
    private val pilihan: PilihanBahasa
) {
    private val global = Lingkungan(batasFungsi = true)
    private val keluaran = mutableListOf<String>()
    private var langkah = 0
    private val tumpukanLayar = mutableListOf<String>()
    private var judulLayarDikenal: Set<String> = emptySet()
    private var kedalamanPanggilan = 0
    private var mulaiMilis = 0L

    init {
        global.buatTetap("benar", true, 0)
        global.buatTetap("salah", false, 0)
        global.buatTetap("kosong", null, 0)
        daftarkanFungsiBawaan()
    }

    fun jalankan(program: List<Perintah>): HasilBahasa {
        mulaiMilis = System.currentTimeMillis()
        daftarkanIsian(program)
        jalankanBlok(program, global)
        return HasilBahasa(keluaran.toList())
    }

    /**
     * Menjalankan perintah awal sesi layar. Nilai isian didaftarkan
     * lebih dulu supaya perintah awal dan penangan ketuk bisa
     * membacanya. Mengembalikan keluaran perintah awal.
     */
    fun jalankanSesi(program: List<Perintah>): List<String> {
        mulaiMilis = System.currentTimeMillis()
        daftarkanIsian(program)
        jalankanBlok(program, global)
        return keluaran.toList()
    }

    private fun daftarkanIsian(program: List<Perintah>) {
        val layarSemua = program.filterIsInstance<LayarBlok>()
        judulLayarDikenal = layarSemua.map { it.judul }.toSet()
        tumpukanLayar.clear()
        layarSemua.firstOrNull()?.let { tumpukanLayar += it.judul }
        layarSemua.forEach { layar ->
            layar.unsur.forEach { unsur ->
                when (unsur) {
                    is IsianUnsur -> if (
                        !global.nilai.containsKey(unsur.nama.tulisan)
                    ) {
                        global.nilai[unsur.nama.tulisan] = unsur.nilaiAwal
                    }
                    is CentangUnsur -> if (
                        !global.nilai.containsKey(unsur.nama.tulisan)
                    ) {
                        global.nilai[unsur.nama.tulisan] = unsur.nilaiAwal
                    }
                    is PilihanUnsur -> if (
                        !global.nilai.containsKey(unsur.nama.tulisan)
                    ) {
                        global.nilai[unsur.nama.tulisan] =
                            unsur.pilihan.first()
                    }
                    else -> Unit
                }
            }
        }
    }

    fun judulLayarSekarang(): String? = tumpukanLayar.lastOrNull()

    /**
     * Isi daftar program sebagai baris daftar menu. Isi kosong
     * dan daftar bukan daftar ditolak dengan pesan Indonesia,
     * bukan ditampilkan sebagai baris diam.
     */
    fun isiDaftarMenu(namaDaftar: String, baris: Int): List<String> {
        val nilai = global.ambil(namaDaftar, baris)
        val daftar = wajibDaftar(nilai, baris, "isi daftar menu $namaDaftar")
        if (daftar.size > 200) {
            throw BahasaError(
                baris,
                "Daftar menu $namaDaftar punya ${daftar.size} baris, melewati batas aman 200 baris.",
                "Kurangi isi daftar $namaDaftar supaya layar tetap mudah diikuti."
            )
        }
        return daftar.mapIndexed { nomor, isi ->
            val teks = formatNilai(isi).trim()
            if (teks.isEmpty()) {
                throw BahasaError(
                    baris,
                    "Baris ke-${nomor + 1} daftar menu $namaDaftar kosong, jadi tidak bisa dibacakan.",
                    "Isi setiap baris daftar $namaDaftar dengan teks yang jelas."
                )
            }
            teks
        }
    }

    fun aturCentang(nama: String, nilai: Boolean) {
        global.nilai[nama] = nilai
    }

    fun bacaCentang(nama: String): Boolean =
        global.nilai[nama] as? Boolean ?: false

    fun aturPilihan(nama: String, nilai: String) {
        global.nilai[nama] = nilai
    }

    fun bacaPilihan(nama: String): String =
        formatNilai(global.nilai[nama] ?: "")

    /** Kembali satu layar; salah bila sudah di layar pertama. */
    fun kembaliLayar(): Boolean {
        if (tumpukanLayar.size <= 1) return false
        tumpukanLayar.removeAt(tumpukanLayar.lastIndex)
        return true
    }

    /**
     * Menjalankan fungsi penangan ketuk pada sesi yang hidup dan
     * mengembalikan pengumuman baru dari penangan itu saja.
     */
    fun ketukPenangan(penangan: String, argumen: String?, baris: Int): List<String> {
        langkah = 0
        mulaiMilis = System.currentTimeMillis()
        val jumlahSebelum = keluaran.size
        val calon = global.ambil(penangan, baris)
        val deklarasi = (calon as? FungsiPengguna)?.deklarasi
            ?: throw BahasaError(
                baris,
                "Fungsi penangan ketuk $penangan belum dibuat.",
                "Buat dulu fungsi $penangan di program ini."
            )
        val masukan = if (deklarasi.masukan.isEmpty()) {
            emptyList()
        } else {
            listOf<Ungkapan>(NilaiTetap(argumen ?: "", baris))
        }
        panggil(
            PanggilFungsi(
                Token(JenisToken.NAMA, penangan, null, baris, 1),
                masukan,
                baris
            ),
            global
        )
        return keluaran.drop(jumlahSebelum)
    }

    /** Membaca teks unsur dari teks tetap atau nilai keadaan kini. */
    fun bacaTeksUnsur(namaNilai: String?, teksTetap: String?, baris: Int): String {
        if (namaNilai == null) return teksTetap ?: ""
        return formatNilai(global.ambil(namaNilai, baris))
    }

    fun aturIsian(nama: String, nilai: String) {
        global.nilai[nama] = nilai
    }

    fun bacaIsian(nama: String): String =
        formatNilai(global.nilai[nama] ?: "")

    private fun jalankanBlok(isi: List<Perintah>, lingkungan: Lingkungan) {
        // Fungsi dalam satu blok dikenal sebelum perintah lain di blok
        // itu berjalan, sehingga urutan tulisnya lentur untuk telinga.
        isi.filterIsInstance<BuatFungsi>().forEach { fungsi ->
            lingkungan.buatTetap(
                fungsi.nama.tulisan,
                FungsiPengguna(fungsi, lingkungan),
                fungsi.baris
            )
        }
        isi.forEach { perintah ->
            if (perintah !is BuatFungsi) jalankanPerintah(perintah, lingkungan)
        }
    }

    private fun jalankanPerintah(perintah: Perintah, lingkungan: Lingkungan) {
        hitungLangkah(perintah.baris)
        when (perintah) {
            is BuatNilai -> {
                val nilai = nilaiUngkapan(perintah.nilai, lingkungan)
                if (perintah.tetap) {
                    lingkungan.buatTetap(perintah.nama.tulisan, nilai, perintah.baris)
                } else {
                    lingkungan.buatAtauUbah(perintah.nama.tulisan, nilai, perintah.baris)
                }
            }
            is Jika -> {
                val syarat = wajibBenarSalah(
                    nilaiUngkapan(perintah.syarat, lingkungan),
                    perintah.baris,
                    "syarat jika"
                )
                val cabang = if (syarat) perintah.cabangBenar else perintah.cabangSalah
                jalankanBlok(cabang, Lingkungan(lingkungan))
            }
            is UlangiKali -> {
                val jumlahNilai = wajibAngka(
                    nilaiUngkapan(perintah.jumlah, lingkungan),
                    perintah.baris,
                    "jumlah ulangi"
                )
                if (jumlahNilai < 0 || jumlahNilai != floor(jumlahNilai)) {
                    throw BahasaError(
                        perintah.baris,
                        "Jumlah ulangi harus angka bulat nol atau lebih.",
                        "Tulis misalnya ulangi 3 kali."
                    )
                }
                var ke = 0L
                while (ke < jumlahNilai.toLong()) {
                    hitungLangkah(perintah.baris)
                    jalankanBlok(perintah.isi, Lingkungan(lingkungan))
                    ke++
                }
            }
            is UlangiSelama -> {
                while (true) {
                    hitungLangkah(perintah.baris)
                    val syarat = wajibBenarSalah(
                        nilaiUngkapan(perintah.syarat, lingkungan),
                        perintah.baris,
                        "syarat ulangi selama"
                    )
                    if (!syarat) break
                    jalankanBlok(perintah.isi, Lingkungan(lingkungan))
                }
            }
            is UntukSetiap -> {
                val daftar = wajibDaftar(
                    nilaiUngkapan(perintah.daftar, lingkungan),
                    perintah.baris,
                    "nilai sesudah dalam"
                )
                // Salinan dipakai supaya menambah isi daftar di dalam
                // pengulangan tidak membuat program berputar tanpa akhir.
                daftar.toList().forEach { isi ->
                    hitungLangkah(perintah.baris)
                    val anak = Lingkungan(lingkungan)
                    anak.nilai[perintah.nama.tulisan] = isi
                    jalankanBlok(perintah.isi, anak)
                }
            }
            is BuatFungsi -> Unit // sudah didaftarkan oleh jalankanBlok
            is UbahNilai -> {
                val nilai = nilaiUngkapan(perintah.nilai, lingkungan)
                lingkungan.ubahYangAda(perintah.nama.tulisan, nilai, perintah.baris)
            }
            is LayarBlok -> Unit // layar digambar aplikasi dari model sesi
            is BukaLayar -> {
                if (perintah.judul !in judulLayarDikenal) {
                    throw BahasaError(
                        perintah.baris,
                        "Layar \"${perintah.judul}\" yang dibuka tidak ada di program ini.",
                        "Periksa ejaan judulnya, atau buat layarnya dulu dengan kata layar."
                    )
                }
                if (tumpukanLayar.size >= 20) {
                    throw BahasaError(
                        perintah.baris,
                        "Layar sudah bertumpuk 20 lapis, jadi layar baru tidak dibuka.",
                        "Tutup layar dengan tutup layar sebelum membuka layar lain."
                    )
                }
                tumpukanLayar += perintah.judul
            }
            is TutupLayar -> {
                if (!kembaliLayar()) {
                    throw BahasaError(
                        perintah.baris,
                        "Sudah di layar pertama, jadi tidak ada layar sebelumnya.",
                        "Hapus tutup layar ini, atau buka layar lain dulu dengan buka layar."
                    )
                }
            }
            is Kembali -> {
                throw KembaliDariFungsi(
                    perintah.nilai?.let { nilaiUngkapan(it, lingkungan) }
                )
            }
            is Ucapkan -> {
                val teks = formatNilai(nilaiUngkapan(perintah.nilai, lingkungan))
                keluaran += teks
                try {
                    host.ucapkan(teks)
                } catch (e: BahasaDibatalkan) {
                    throw e
                } catch (e: Exception) {
                    throw BahasaError(
                        perintah.baris,
                        "Suara keluaran tidak bisa dimainkan.",
                        "Periksa mesin teks ke suara di HP, lalu jalankan lagi."
                    )
                }
            }
            is UngkapanSaja -> nilaiUngkapan(perintah.nilai, lingkungan)
        }
    }

    private fun nilaiUngkapan(ungkapan: Ungkapan, lingkungan: Lingkungan): Any? {
        hitungLangkah(ungkapan.baris)
        return when (ungkapan) {
            is NilaiTetap -> ungkapan.nilai
            is NamaNilai -> lingkungan.ambil(ungkapan.nama.tulisan, ungkapan.baris)
            is DaftarNilai -> ungkapan.isi
                .map { nilaiUngkapan(it, lingkungan) }
                .toMutableList()
            is Kelompok -> nilaiUngkapan(ungkapan.isi, lingkungan)
            is Bukan -> !wajibBenarSalah(
                nilaiUngkapan(ungkapan.isi, lingkungan),
                ungkapan.baris,
                "nilai sesudah bukan"
            )
            is TanyaNilai -> {
                val pertanyaan = formatNilai(nilaiUngkapan(ungkapan.pertanyaan, lingkungan))
                try {
                    host.tanya(pertanyaan)
                } catch (e: BahasaDibatalkan) {
                    throw e
                } catch (e: Exception) {
                    throw BahasaError(
                        ungkapan.baris,
                        "Jawaban pertanyaan tidak diterima.",
                        "Jalankan lagi dan isi jawabannya, atau batalkan program."
                    )
                }
            }
            is PanggilFungsi -> panggil(ungkapan, lingkungan)
            is DuaSisi -> duaSisi(ungkapan, lingkungan)
        }
    }

    private fun duaSisi(ungkapan: DuaSisi, lingkungan: Lingkungan): Any? {
        val operator = ungkapan.operator
        if (operator.jenis == JenisToken.DAN) {
            val kiri = wajibBenarSalah(
                nilaiUngkapan(ungkapan.kiri, lingkungan),
                operator.baris,
                "nilai sebelum dan"
            )
            if (!kiri) return false
            return wajibBenarSalah(
                nilaiUngkapan(ungkapan.kanan, lingkungan),
                operator.baris,
                "nilai sesudah dan"
            )
        }
        if (operator.jenis == JenisToken.ATAU) {
            val kiri = wajibBenarSalah(
                nilaiUngkapan(ungkapan.kiri, lingkungan),
                operator.baris,
                "nilai sebelum atau"
            )
            if (kiri) return true
            return wajibBenarSalah(
                nilaiUngkapan(ungkapan.kanan, lingkungan),
                operator.baris,
                "nilai sesudah atau"
            )
        }

        val kiri = nilaiUngkapan(ungkapan.kiri, lingkungan)
        val kanan = nilaiUngkapan(ungkapan.kanan, lingkungan)
        return when (operator.jenis) {
            JenisToken.TAMBAH -> tambah(kiri, kanan, operator.baris)
            JenisToken.KURANG -> wajibAngka(kiri, operator.baris, "nilai sebelum kurang") -
                wajibAngka(kanan, operator.baris, "nilai sesudah kurang")
            JenisToken.KALI -> wajibAngka(kiri, operator.baris, "nilai sebelum kali") *
                wajibAngka(kanan, operator.baris, "nilai sesudah kali")
            JenisToken.BAGI -> {
                val pembagi = wajibAngka(kanan, operator.baris, "nilai sesudah bagi")
                if (pembagi == 0.0) {
                    throw BahasaError(
                        operator.baris,
                        "Pembagian dengan nol tidak bisa dilakukan.",
                        "Periksa nilai sesudah kata bagi, jangan sampai nol."
                    )
                }
                wajibAngka(kiri, operator.baris, "nilai sebelum bagi") / pembagi
            }
            JenisToken.SAMA_DENGAN -> samaNilai(kiri, kanan)
            JenisToken.LEBIH_DARI -> bandingkan(kiri, kanan, operator.baris) > 0
            JenisToken.KURANG_DARI -> bandingkan(kiri, kanan, operator.baris) < 0
            else -> throw BahasaError(
                operator.baris,
                "Operator ${operator.tulisan} tidak dikenal.",
                "Pakai tambah, kurang, kali, bagi, sama dengan, lebih dari, atau kurang dari."
            )
        }
    }

    private fun tambah(kiri: Any?, kanan: Any?, baris: Int): Any {
        if (kiri is Double && kanan is Double) return kiri + kanan
        if (kiri is String || kanan is String) {
            return formatNilai(kiri) + formatNilai(kanan)
        }
        if (kiri is List<*> && kanan is List<*>) {
            return (kiri + kanan).toMutableList()
        }
        throw BahasaError(
            baris,
            "Tambah hanya untuk dua angka, teks, atau dua daftar. Nilai kiri ${jenisNilai(kiri)}, nilai kanan ${jenisNilai(kanan)}.",
            "Ubah salah satu nilai menjadi angka atau teks lebih dulu."
        )
    }

    private fun bandingkan(kiri: Any?, kanan: Any?, baris: Int): Int {
        if (kiri is Double && kanan is Double) return kiri.compareTo(kanan)
        if (kiri is String && kanan is String) return kiri.compareTo(kanan)
        throw BahasaError(
            baris,
            "Perbandingan hanya untuk dua angka atau dua teks. Nilai kiri ${jenisNilai(kiri)}, nilai kanan ${jenisNilai(kanan)}.",
            "Samakan jenis kedua nilai sebelum dibandingkan."
        )
    }

    private fun samaNilai(kiri: Any?, kanan: Any?): Boolean {
        if (kiri is List<*> && kanan is List<*>) {
            return kiri.size == kanan.size &&
                kiri.indices.all { samaNilai(kiri[it], kanan[it]) }
        }
        return kiri == kanan
    }

    private fun panggil(panggilan: PanggilFungsi, lingkungan: Lingkungan): Any? {
        val calon = lingkungan.ambil(panggilan.nama.tulisan, panggilan.baris)
        val masukan = panggilan.masukan.map { nilaiUngkapan(it, lingkungan) }
        return when (calon) {
            is FungsiBawaan -> calon.jalan(masukan, panggilan.baris)
            is FungsiPengguna -> {
                val deklarasi = calon.deklarasi
                if (masukan.size != deklarasi.masukan.size) {
                    throw BahasaError(
                        panggilan.baris,
                        "Fungsi ${deklarasi.nama.tulisan} butuh ${deklarasi.masukan.size} masukan, tetapi diberi ${masukan.size}.",
                        "Periksa jumlah nilai sesudah nama ${deklarasi.nama.tulisan}."
                    )
                }
                if (kedalamanPanggilan >= pilihan.kedalamanPanggilanMaksimum) {
                    throw BahasaError(
                        panggilan.baris,
                        "Fungsi memanggil dirinya terlalu dalam.",
                        "Periksa syarat berhenti pada fungsi ${deklarasi.nama.tulisan}."
                    )
                }
                val anak = Lingkungan(calon.lingkungan, batasFungsi = true)
                deklarasi.masukan.zip(masukan).forEach { (nama, nilai) ->
                    anak.nilai[nama.tulisan] = nilai
                }
                kedalamanPanggilan++
                try {
                    jalankanBlok(deklarasi.isi, anak)
                    null
                } catch (kembali: KembaliDariFungsi) {
                    kembali.nilai
                } finally {
                    kedalamanPanggilan--
                }
            }
            else -> throw BahasaError(
                panggilan.baris,
                "${panggilan.nama.tulisan} adalah ${jenisNilai(calon)}, bukan fungsi.",
                "Hapus masukan sesudah ${panggilan.nama.tulisan}, atau panggil fungsi yang benar."
            )
        }
    }

    private fun hitungLangkah(baris: Int) {
        langkah++
        if (pilihan.dibatalkan()) throw BahasaDibatalkan()
        if (langkah > pilihan.langkahMaksimum) {
            throw BahasaError(
                baris,
                "Program berjalan terlalu lama dan dihentikan demi keamanan.",
                "Periksa pengulangan yang tidak pernah berhenti, lalu jalankan lagi."
            )
        }
        if (langkah % 1000 == 0 &&
            System.currentTimeMillis() - mulaiMilis > pilihan.batasWaktuMilis
        ) {
            throw BahasaError(
                baris,
                "Program melewati batas waktu dan dihentikan.",
                "Periksa pengulangan yang terlalu panjang, lalu jalankan lagi."
            )
        }
    }

    private fun daftarkanFungsiBawaan() {
        fun daftar(nama: String, jalan: (List<Any?>, Int) -> Any?) {
            global.buatTetap(nama, FungsiBawaan(nama, jalan), 0)
        }

        daftar("panjang") { masukan, baris ->
            when (val nilai = masukan[0]) {
                is String -> nilai.length.toDouble()
                is List<*> -> nilai.size.toDouble()
                else -> throw BahasaError(
                    baris,
                    "Panjang hanya untuk teks atau daftar, bukan ${jenisNilai(nilai)}.",
                    "Beri teks atau daftar kepada panjang."
                )
            }
        }
        daftar("ambil") { masukan, baris ->
            val nomor = wajibNomorIsi(masukan[1], baris)
            when (val nilai = masukan[0]) {
                is List<*> -> {
                    periksaNomorIsi(nomor, nilai.size, baris)
                    nilai[nomor - 1]
                }
                is String -> {
                    periksaNomorIsi(nomor, nilai.length, baris)
                    nilai[nomor - 1].toString()
                }
                else -> throw BahasaError(
                    baris,
                    "Ambil hanya untuk daftar atau teks, bukan ${jenisNilai(nilai)}.",
                    "Beri daftar atau teks, lalu nomor isinya mulai dari 1."
                )
            }
        }
        daftar("tambahKe") { masukan, baris ->
            @Suppress("UNCHECKED_CAST")
            val daftar = wajibDaftar(masukan[0], baris, "masukan pertama tambahKe")
                as MutableList<Any?>
            daftar += masukan[1]
            daftar
        }
        daftar("ubahIsi") { masukan, baris ->
            @Suppress("UNCHECKED_CAST")
            val daftar = wajibDaftar(masukan[0], baris, "masukan pertama ubahIsi")
                as MutableList<Any?>
            val nomor = wajibNomorIsi(masukan[1], baris)
            periksaNomorIsi(nomor, daftar.size, baris)
            daftar[nomor - 1] = masukan[2]
            daftar
        }
        daftar("hapusIsi") { masukan, baris ->
            @Suppress("UNCHECKED_CAST")
            val daftar = wajibDaftar(masukan[0], baris, "masukan pertama hapusIsi")
                as MutableList<Any?>
            val nomor = wajibNomorIsi(masukan[1], baris)
            periksaNomorIsi(nomor, daftar.size, baris)
            daftar.removeAt(nomor - 1)
        }
        daftar("sisaBagi") { masukan, baris ->
            val pembagi = wajibAngka(masukan[1], baris, "masukan kedua sisaBagi")
            if (pembagi == 0.0) {
                throw BahasaError(
                    baris,
                    "Sisa bagi dengan nol tidak bisa dilakukan.",
                    "Masukan kedua sisaBagi jangan sampai nol."
                )
            }
            wajibAngka(masukan[0], baris, "masukan pertama sisaBagi") % pembagi
        }
        daftar("acak") { masukan, baris ->
            val minimum = wajibAngka(masukan[0], baris, "masukan pertama acak")
            val maksimum = wajibAngka(masukan[1], baris, "masukan kedua acak")
            if (maksimum < minimum) {
                throw BahasaError(
                    baris,
                    "Batas atas acak lebih kecil dari batas bawahnya.",
                    "Tulis acak lalu batas bawah dan batas atas, misalnya acak 1 10."
                )
            }
            try {
                host.acak(minimum, maksimum)
            } catch (e: BahasaDibatalkan) {
                throw e
            } catch (e: Exception) {
                throw BahasaError(
                    baris,
                    "Angka acak tidak bisa dibuat.",
                    "Jalankan program lagi."
                )
            }
        }
        daftar("angka") { masukan, baris -> ubahJadiAngka(masukan[0], baris) }
        daftar("teks") { masukan, _ -> formatNilai(masukan[0]) }
        daftar("bulatkan") { masukan, baris ->
            val nilai = wajibAngka(masukan[0], baris, "masukan bulatkan")
            val digit = if (masukan.size == 2) {
                wajibNomorIsi(masukan[1], baris, bolehNol = true)
            } else {
                0
            }
            if (digit > 6) {
                throw BahasaError(
                    baris,
                    "Digit bulatkan paling banyak 6.",
                    "Pakai digit 0 sampai 6."
                )
            }
            val pengali = 10.0.pow(digit)
            round(nilai * pengali) / pengali
        }
        daftar("rupiah") { masukan, baris ->
            formatRupiah(wajibAngka(masukan[0], baris, "masukan rupiah"))
        }
        daftar("hurufBesar") { masukan, baris ->
            wajibTeks(masukan[0], baris, "masukan hurufBesar").uppercase()
        }
        daftar("hurufKecil") { masukan, baris ->
            wajibTeks(masukan[0], baris, "masukan hurufKecil").lowercase()
        }
        daftar("gabung") { masukan, baris ->
            val daftar = wajibDaftar(masukan[0], baris, "masukan pertama gabung")
            val pemisah = if (masukan.size == 2) {
                wajibTeks(masukan[1], baris, "masukan kedua gabung")
            } else {
                ", "
            }
            daftar.joinToString(pemisah) { formatNilai(it) }
        }
        daftar("jenis") { masukan, _ -> jenisNilai(masukan[0]) }
        daftar("akar") { masukan, baris ->
            val nilai = wajibAngka(masukan[0], baris, "masukan akar")
            if (nilai < 0) {
                throw BahasaError(
                    baris,
                    "Akar angka negatif tidak bisa dihitung.",
                    "Beri angka nol atau positif kepada akar."
                )
            }
            sqrt(nilai)
        }
        daftar("pangkat") { masukan, baris ->
            wajibAngka(masukan[0], baris, "masukan pertama pangkat")
                .pow(wajibAngka(masukan[1], baris, "masukan kedua pangkat"))
        }
    }

    private fun ubahJadiAngka(nilai: Any?, baris: Int): Double {
        if (nilai is Double) return nilai
        val teksAsli = wajibTeks(nilai, baris, "masukan angka")
        var teks = teksAsli.trim()
            .removePrefix("Rp")
            .removePrefix("rp")
            .trim()
            .replace(" ", "")
        if (teks.contains(',') && teks.contains('.')) {
            teks = teks.replace(".", "").replace(',', '.')
        } else if (teks.contains(',')) {
            teks = teks.replace(',', '.')
        } else if (teks.count { it == '.' } > 1 ||
            (teks.contains('.') && teks.substringAfter('.').length == 3 &&
                teks.substringBefore('.').length in 1..3)
        ) {
            // Tulisan uang Indonesia: 12.000 berarti dua belas ribu.
            teks = teks.replace(".", "")
        }
        return teks.toDoubleOrNull() ?: throw BahasaError(
            baris,
            "Teks \"$teksAsli\" tidak bisa diubah menjadi angka.",
            "Isi jawaban dengan angka saja, misalnya 5000 atau 3,14."
        )
    }

    private fun wajibAngka(nilai: Any?, baris: Int, tempat: String): Double {
        return nilai as? Double ?: throw BahasaError(
            baris,
            "$tempat harus angka, tetapi isinya ${jenisNilai(nilai)}.",
            "Ubah nilai itu menjadi angka dengan fungsi angka bila berasal dari jawaban tanya."
        )
    }

    private fun wajibTeks(nilai: Any?, baris: Int, tempat: String): String {
        return nilai as? String ?: throw BahasaError(
            baris,
            "$tempat harus teks, tetapi isinya ${jenisNilai(nilai)}.",
            "Bungkus teks dengan tanda kutip atau ubah nilai dengan fungsi teks."
        )
    }

    private fun wajibBenarSalah(nilai: Any?, baris: Int, tempat: String): Boolean {
        return nilai as? Boolean ?: throw BahasaError(
            baris,
            "$tempat harus benar atau salah, tetapi isinya ${jenisNilai(nilai)}.",
            "Pakai perbandingan seperti nilai lebih dari 0, sama dengan, atau kurang dari."
        )
    }

    private fun wajibDaftar(nilai: Any?, baris: Int, tempat: String): List<Any?> {
        @Suppress("UNCHECKED_CAST")
        return nilai as? List<Any?> ?: throw BahasaError(
            baris,
            "$tempat harus daftar, tetapi isinya ${jenisNilai(nilai)}.",
            "Buat daftar dengan kata daftar, misalnya daftar \"beras\", \"gula\"."
        )
    }

    private fun wajibNomorIsi(
        nilai: Any?,
        baris: Int,
        bolehNol: Boolean = false
    ): Int {
        val angka = wajibAngka(nilai, baris, "nomor isi")
        if (angka != floor(angka) || angka < (if (bolehNol) 0.0 else 1.0) ||
            angka > Int.MAX_VALUE.toDouble()
        ) {
            throw BahasaError(
                baris,
                "Nomor isi harus angka bulat ${if (bolehNol) "nol" else "1"} atau lebih.",
                "Nomor isi daftar dimulai dari 1."
            )
        }
        return angka.toInt()
    }

    private fun periksaNomorIsi(nomor: Int, jumlah: Int, baris: Int) {
        if (nomor > jumlah) {
            throw BahasaError(
                baris,
                "Nomor $nomor melewati isi yang hanya ada $jumlah.",
                "Pakai nomor 1 sampai $jumlah."
            )
        }
    }
}

private fun jenisNilai(nilai: Any?): String = when (nilai) {
    null -> "kosong"
    is Double -> "angka"
    is String -> "teks"
    is Boolean -> "benar salah"
    is List<*> -> "daftar"
    is FungsiPengguna, is FungsiBawaan -> "fungsi"
    else -> "nilai"
}

private fun formatNilai(nilai: Any?): String = when (nilai) {
    null -> "kosong"
    is Boolean -> if (nilai) "benar" else "salah"
    is Double -> formatAngka(nilai)
    is String -> nilai
    is List<*> -> nilai.joinToString(", ") { formatNilai(it) }
    is FungsiPengguna -> "fungsi ${nilai.deklarasi.nama.tulisan}"
    is FungsiBawaan -> "fungsi ${nilai.nama}"
    else -> nilai.toString()
}

private fun formatAngka(nilai: Double): String {
    if (!nilai.isFinite()) return if (nilai > 0) "tak hingga" else "negatif tak hingga"
    if (abs(nilai - round(nilai)) < 0.000000001 && abs(nilai) < 1e15) {
        return round(nilai).toLong().toString()
    }
    return nilai.toString().replace('.', ',')
}

private fun formatRupiah(nilai: Double): String {
    val negatif = nilai < 0
    val mutlak = abs(nilai)
    val bulat = floor(mutlak).toLong()
    val sen = round((mutlak - bulat) * 100).toInt()
    val kelompok = bulat.toString()
        .reversed()
        .chunked(3)
        .joinToString(".")
        .reversed()
    val hasil = if (sen == 0) {
        "Rp$kelompok"
    } else {
        "Rp$kelompok,${sen.toString().padStart(2, '0')}"
    }
    return if (negatif) "-$hasil" else hasil
}

/** Mengubah blok layar pohon sintaks menjadi model layar publik. */
private fun bangunSemuaModelLayar(program: List<Perintah>): List<LayarNusantara> {
    fun teksTetap(nilai: Ungkapan?): String? =
        ((nilai as? NilaiTetap)?.nilai as? String)
    fun namaNilai(nilai: Ungkapan?): String? =
        (nilai as? NamaNilai)?.nama?.tulisan
    return program.filterIsInstance<LayarBlok>().map { layar ->
        LayarNusantara(
            judul = layar.judul,
            unsur = layar.unsur.map { unsur ->
                when (unsur) {
                    is JudulUnsur -> JudulNusantara(
                        teks = teksTetap(unsur.nilai),
                        namaNilai = namaNilai(unsur.nilai),
                        baris = unsur.baris
                    )
                    is TulisanUnsur -> TulisanNusantara(
                        teks = teksTetap(unsur.nilai),
                        namaNilai = namaNilai(unsur.nilai),
                        baris = unsur.baris
                    )
                    is BarisMenuUnsur -> BarisMenuNusantara(
                        judul = unsur.judul,
                        keterangan = teksTetap(unsur.keterangan),
                        namaKeterangan = namaNilai(unsur.keterangan),
                        penangan = unsur.penangan.tulisan,
                        baris = unsur.baris
                    )
                    is TombolUnsur -> TombolNusantara(
                        label = unsur.label,
                        penangan = unsur.penangan.tulisan,
                        baris = unsur.baris
                    )
                    is IsianUnsur -> IsianNusantara(
                        nama = unsur.nama.tulisan,
                        label = unsur.label,
                        nilaiAwal = unsur.nilaiAwal,
                        baris = unsur.baris
                    )
                    is DaftarMenuUnsur -> DaftarMenuNusantara(
                        namaDaftar = unsur.namaDaftar.tulisan,
                        penangan = unsur.penangan.tulisan,
                        baris = unsur.baris
                    )
                    is CentangUnsur -> CentangNusantara(
                        nama = unsur.nama.tulisan,
                        label = unsur.label,
                        nilaiAwal = unsur.nilaiAwal,
                        baris = unsur.baris
                    )
                    is PilihanUnsur -> PilihanNusantara(
                        nama = unsur.nama.tulisan,
                        label = unsur.label,
                        pilihan = unsur.pilihan,
                        baris = unsur.baris
                    )
                }
            },
            baris = layar.baris
        )
    }
}
