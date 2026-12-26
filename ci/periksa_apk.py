"""Pemeriksa APK mandiri tanpa JDK (python3 saja).

Salinan penjalan-ci gen2 yang diperkuat untuk jalur PKCS#12:
ZIP utuh, entri manifes+dex (arsc/ikon gabungan3 boleh ada),
header DEX 035 adler32+sha1, paket ada, dan blok tanda tangan
v2 diverifikasi penuh (ringkasan isi dihitung ulang menurut
APK Signature Scheme v2, tanda tangan RSA PKCS#1 v1.5 SHA-256
diverifikasi dari SPKI di blok, sidik sertifikat di blok),
bukan sekadar magic. Logika v2 mengikuti periksa_apk
fokus100-0712/ci-nusantara. --sidik-wajib menambah gerbang
sidik sertifikat blok v2. Gerbang crash buka v0.8.6
(2026-12-22, jalur C): dexdump resmi TANPA -j wajib
exit 0 pada tiap classes*.dex (verifikator struktural
ART yang sama yang menolak DEX cacat di HP), gagal-
tertutup bila dexdump tidak ditemukan; audit mandiri
juga menolak shorty proto salah, try_item tumpang
tindih, dan metode privat/statis di daftar virtual.
Jangan pernah memakai dexdump -j sebagai bukti sehat:
-j mematikan verifikasi.

Tidak membaca secret apa pun; hanya berkas APK yang diberikan.
"""
import argparse
import glob
import hashlib
import io
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import zipfile
import zlib


class Gagal(Exception):
    pass


def wajib(syarat, pesan):
    if not syarat:
        raise Gagal(pesan)


# ---------- ASN.1 DER minimal (SPKI RSA) ----------
def baca_der(data, letak):
    wajib(letak < len(data), "DER terpotong")
    tag = data[letak]
    letak += 1
    wajib(letak < len(data), "DER terpotong di panjang")
    awal_panjang = data[letak]
    letak += 1
    if awal_panjang & 0x80:
        jumlah = awal_panjang & 0x7F
        wajib(0 < jumlah <= 4 and letak + jumlah <= len(data),
              "DER panjang tidak sah")
        panjang = int.from_bytes(data[letak:letak + jumlah], "big")
        letak += jumlah
    else:
        panjang = awal_panjang
    wajib(letak + panjang <= len(data), "DER isi melewati berkas")
    return tag, data[letak:letak + panjang], letak + panjang


def rsa_dari_spki(spki):
    tag, isi, akhir = baca_der(spki, 0)
    wajib(tag == 0x30 and akhir == len(spki),
          "SPKI bukan SEQUENCE utuh")
    tag_alg, _alg, letak = baca_der(isi, 0)
    wajib(tag_alg == 0x30, "SPKI algoritma bukan SEQUENCE")
    tag_bit, bit, akhir = baca_der(isi, letak)
    wajib(tag_bit == 0x03 and akhir == len(isi)
          and bit[:1] == b"\x00",
          "SPKI kunci bukan BIT STRING utuh")
    tag_rsa, rsa, akhir = baca_der(bit, 1)
    wajib(tag_rsa == 0x30 and akhir == len(bit),
          "SPKI kunci RSA bukan SEQUENCE utuh")
    tag_n, n_byte, letak = baca_der(rsa, 0)
    tag_e, e_byte, akhir = baca_der(rsa, letak)
    wajib(tag_n == 0x02 and tag_e == 0x02 and akhir == len(rsa),
          "SPKI modulus/eksponen bukan INTEGER")
    return (int.from_bytes(n_byte, "big"),
            int.from_bytes(e_byte, "big"))


# ---------- blok v2 ----------
def baca_berpanjang(data, letak):
    wajib(letak + 4 <= len(data), "v2 terpotong di panjang")
    panjang = struct.unpack_from("<I", data, letak)[0]
    letak += 4
    wajib(letak + panjang <= len(data), "v2 isi melewati blok")
    return data[letak:letak + panjang], letak + panjang


def baca_urutan(data):
    hasil = []
    letak = 0
    while letak < len(data):
        isi, letak = baca_berpanjang(data, letak)
        hasil.append(isi)
    wajib(letak == len(data), "v2 urutan tidak habis persis")
    return hasil


def ringkasan_isi_v2(bagian):
    ringkas_potongan = []
    for isi in bagian:
        for awal in range(0, len(isi), 1024 * 1024):
            potongan = isi[awal:awal + 1024 * 1024]
            ringkas_potongan.append(hashlib.sha256(
                b"\xa5" + struct.pack("<I", len(potongan))
                + potongan).digest())
    return hashlib.sha256(
        b"\x5a" + struct.pack("<I", len(ringkas_potongan))
        + b"".join(ringkas_potongan)).digest()


def periksa_v2(apk):
    wajib(len(apk) >= 22, "APK terlalu kecil untuk ZIP")
    letak_akhir = len(apk) - 22
    wajib(apk[letak_akhir:letak_akhir + 4] == b"PK\x05\x06",
          "akhir ZIP (EOCD) tidak ditemukan di ujung berkas")
    ukuran_tengah, letak_tengah = struct.unpack_from(
        "<II", apk, letak_akhir + 12)
    wajib(letak_tengah + ukuran_tengah == letak_akhir,
          "direktori tengah ZIP tidak menempel ke EOCD")
    wajib(apk[letak_tengah - 16:letak_tengah]
          == b"APK Sig Block 42",
          "magic blok tanda tangan v2 tidak ada")
    ukuran_blok = struct.unpack_from("<Q", apk,
                                     letak_tengah - 24)[0]
    awal_blok = letak_tengah - (ukuran_blok + 8)
    wajib(awal_blok >= 0, "blok v2 mulai sebelum awal berkas")
    wajib(struct.unpack_from("<Q", apk, awal_blok)[0]
          == ukuran_blok,
          "ukuran blok v2 awal/akhir tidak sama")
    panjang_pasangan = struct.unpack_from(
        "<Q", apk, awal_blok + 8)[0]
    id_pasangan = struct.unpack_from("<I", apk, awal_blok + 16)[0]
    wajib(id_pasangan == 0x7109871A,
          "id pasangan v2 bukan 0x7109871a: %#x" % id_pasangan)
    nilai = apk[awal_blok + 20:awal_blok + 16 + panjang_pasangan]
    # Spesifikasi resmi: nilai v2 adalah urutan
    # berpanjang berisi penanda berpanjang. APK lama
    # tanpa bungkus urutan (v1.0.2/v0.8.2) wajib gagal
    # di sini, seperti ditolak Android sungguhan.
    urutan_penanda, sisa_nilai = baca_berpanjang(nilai, 0)
    wajib(sisa_nilai == len(nilai),
          "nilai v2 punya sisa sesudah urutan penanda")
    penanda = baca_urutan(urutan_penanda)
    wajib(len(penanda) == 1, "penanda v2 harus tepat satu")
    data, sisa = baca_berpanjang(penanda[0], 0)
    daftar_tanda, sisa = baca_berpanjang(penanda[0], sisa)
    spki, sisa = baca_berpanjang(penanda[0], sisa)
    wajib(sisa == len(penanda[0]), "penanda v2 punya sisa byte")

    ringkasan_daftar = baca_urutan(baca_berpanjang(data, 0)[0])
    wajib(len(ringkasan_daftar) == 1,
          "ringkasan v2 harus tepat satu")
    wajib(struct.unpack_from("<I", ringkasan_daftar[0], 0)[0]
          == 0x0103,
          "algoritma ringkasan v2 bukan RSA PKCS#1 SHA-256 "
          "(0x0103)")
    ringkasan, _ = baca_berpanjang(ringkasan_daftar[0], 4)
    akhir_ringkas = bytearray(apk[letak_akhir:])
    struct.pack_into("<I", akhir_ringkas, 16, awal_blok)
    hitung = ringkasan_isi_v2([
        apk[:awal_blok],
        apk[letak_tengah:letak_tengah + ukuran_tengah],
        bytes(akhir_ringkas)])
    wajib(ringkasan == hitung,
          "ringkasan isi v2 tidak cocok dengan isi APK")

    sertifikat_daftar = baca_urutan(baca_berpanjang(
        data, len(baca_berpanjang(data, 0)[0]) + 4)[0])
    wajib(len(sertifikat_daftar) >= 1, "sertifikat v2 kosong")
    sertifikat = sertifikat_daftar[0]
    tanda_daftar = baca_urutan(daftar_tanda)
    wajib(len(tanda_daftar) == 1,
          "tanda tangan v2 harus tepat satu")
    wajib(struct.unpack_from("<I", tanda_daftar[0], 0)[0]
          == 0x0103, "algoritma tanda tangan v2 bukan 0x0103")
    tanda, _ = baca_berpanjang(tanda_daftar[0], 4)
    n, e = rsa_dari_spki(spki)
    wajib(n.bit_length() >= 2048,
          "kunci RSA v2 %d bit terlalu lemah, Android "
          "menolaknya: wajib sekurang-kurangnya 2048 bit"
          % n.bit_length())
    ukuran_kunci = (n.bit_length() + 7) // 8
    wajib(len(tanda) == ukuran_kunci,
          "panjang tanda tangan %d bukan ukuran kunci %d"
          % (len(tanda), ukuran_kunci))
    bantalan = pow(int.from_bytes(tanda, "big"), e, n).to_bytes(
        ukuran_kunci, "big")
    awalan_digest = bytes.fromhex(
        "3031300d060960864801650304020105000420")
    harap = (b"\x00\x01" + b"\xff" * (
        ukuran_kunci - len(awalan_digest) - 32 - 3) + b"\x00"
        + awalan_digest + hashlib.sha256(data).digest())
    wajib(bantalan == harap,
          "tanda tangan RSA v2 tidak sah atas data yang "
          "ditandatangani")
    return {
        "sidik_sertifikat_sha256": hashlib.sha256(
            sertifikat).hexdigest().upper(),
        "bit_kunci": n.bit_length(),
        "panjang_tanda": len(tanda),
        "ukuran_blok_v2": ukuran_blok + 8,
        "jumlah_sertifikat_v2": len(sertifikat_daftar),
    }


# Tambalan celah CI 2026-12-19 (pohon-final2): label wajib tepat
# sekali sebagai string DEX persis (tabel string_ids), bukan
# substring >=1. Substring di teks lain (mis. "Warung Nusantara"
# dalam data contoh) tidak dihitung; dua entri string persis
# sama = dobel dan ditolak.
def _mutf8(teks):
    hasil = bytearray()
    unit = teks.encode("utf-16-be", "surrogatepass")
    for i in range(0, len(unit), 2):
        u = (unit[i] << 8) | unit[i + 1]
        if u == 0:
            hasil += b"\xc0\x80"
        elif u < 0x80:
            hasil.append(u)
        elif u < 0x800:
            hasil += bytes([0xC0 | (u >> 6), 0x80 | (u & 0x3F)])
        else:
            hasil += bytes([0xE0 | (u >> 12),
                            0x80 | ((u >> 6) & 0x3F),
                            0x80 | (u & 0x3F)])
    return bytes(hasil)


def hitung_label_dex_tepat(dex, label):
    wajib(len(dex) >= 112, "DEX terlalu kecil untuk header")
    jml_string, letak_string = struct.unpack_from("<II", dex, 56)
    wajib(letak_string + 4 * jml_string <= len(dex),
          "tabel string DEX melewati berkas")
    target = _mutf8(label)
    panjang_utf16 = len(label.encode("utf-16-le")) // 2
    tepat = 0
    for i in range(jml_string):
        off, = struct.unpack_from("<I", dex, letak_string + 4 * i)
        wajib(off < len(dex), "offset string DEX di luar berkas")
        j, nilai, geser = off, 0, 0
        while True:
            wajib(j < len(dex) and geser < 35,
                  "uleb128 panjang string DEX rusak")
            b = dex[j]
            j += 1
            nilai |= (b & 0x7F) << geser
            geser += 7
            if not b & 0x80:
                break
        akhir = dex.find(b"\x00", j)
        wajib(akhir >= 0, "string DEX tanpa penutup nol")
        if dex[j:akhir] == target:
            wajib(nilai == panjang_utf16,
                  "panjang utf16 string label DEX salah")
            tepat += 1
    return tepat


def cari_dexdump():
    """Dexdump resmi: env PLA_DEXDUMP, alat lokal ana,
    PATH, lalu Android SDK CI (ANDROID_HOME/
    ANDROID_SDK_ROOT build-tools). None bila tidak ada."""
    calon = []
    dari_env = os.environ.get("PLA_DEXDUMP")
    if dari_env:
        calon.append(dari_env)
    calon.append(os.path.expanduser(
        "~/workspace/alat-android/android-14/dexdump"))
    di_path = shutil.which("dexdump")
    if di_path:
        calon.append(di_path)
    for akar in (os.environ.get("ANDROID_HOME"),
                 os.environ.get("ANDROID_SDK_ROOT"),
                 "/usr/local/lib/android/sdk",
                 os.path.expanduser("~/Android/Sdk")):
        if akar:
            calon += sorted(
                glob.glob(os.path.join(
                    akar, "build-tools", "*", "dexdump")),
                reverse=True)
    for jalur in calon:
        if jalur and os.path.isfile(jalur) and \
                os.access(jalur, os.X_OK):
            return jalur
    return None


def periksa_dexdump_resmi(dex, nama="classes.dex"):
    """Gerbang dexdump resmi tanpa -j, exit 0 wajib.

    Tanpa -j dexdump menjalankan verifikator struktural
    DEX resmi (libdexfile, sama dengan ART/dex2oat)
    sebelum membongkar; inilah yang menolak v0.8.6
    (try_item tumpang tindih, shorty larik, privat di
    daftar virtual) padahal audit lokal lama lulus.
    Gagal-tertutup: alat hilang atau exit bukan 0
    berarti APK ditolak, bukan dilewati."""
    dexdump = cari_dexdump()
    wajib(dexdump is not None,
          "dexdump resmi tidak ditemukan (PLA_DEXDUMP, "
          "~/workspace/alat-android/android-14, PATH, "
          "Android SDK) — gagal-tertutup, DEX belum "
          "terbukti diterima verifikator ART")
    fd, jalur = tempfile.mkstemp(
        prefix="periksa-", suffix=".dex")
    try:
        with os.fdopen(fd, "wb") as berkas:
            berkas.write(dex)
        jalan = subprocess.run(
            [dexdump, "-f", jalur],
            capture_output=True, text=True, timeout=300)
    except (OSError, subprocess.TimeoutExpired) as salah:
        raise Gagal("dexdump resmi gagal jalan: %s" % salah)
    finally:
        try:
            os.remove(jalur)
        except OSError:
            pass
    if jalan.returncode != 0:
        rincian = " ".join(
            (jalan.stderr or jalan.stdout or "").split())
        wajib(False,
              "dexdump resmi MENOLAK %s (exit %d): %s"
              % (nama, jalan.returncode, rincian[:300]))
    return "lulus exit 0 (%s)" % dexdump


def _peluncur_manifes(manifes):
    """Nama kelas Activity peluncur dari manifes biner:
    activity yang intent-filter-nya memuat action MAIN
    dan category LAUNCHER. Mengembalikan deskriptor DEX
    atau None bila tidak ditemukan."""
    if not manifes or len(manifes) < 8:
        return None
    def u16(o): return struct.unpack_from("<H", manifes, o)[0]
    def u32(o): return struct.unpack_from("<I", manifes, o)[0]
    strings = []
    unsur = []
    tumpukan = []
    off = 8
    while off + 8 <= len(manifes):
        jenis, _kepala, ukuran = struct.unpack_from(
            "<HHI", manifes, off)
        if ukuran < 8 or off + ukuran > len(manifes):
            break
        if jenis == 0x0001:
            # String pool: jumlah, gaya, bendera, awal
            # string, awal gaya, lalu offset tiap string.
            jumlah = u32(off + 8)
            bendera = u32(off + 16)
            awal = u32(off + 20)
            utf8 = bool(bendera & 0x100)
            for i in range(jumlah):
                p = off + awal + u32(off + 28 + 4 * i)
                if utf8:
                    # Panjang UTF-16 lalu UTF-8, masing-masing
                    # 1-2 byte, lalu byte UTF-8 dan nol.
                    for _ in range(2):
                        if manifes[p] & 0x80:
                            p += 2
                        else:
                            p += 1
                    akhir = manifes.index(b"\x00", p)
                    strings.append(manifes[p:akhir].decode(
                        "utf-8", "replace"))
                else:
                    n = u16(p); p += 2
                    if n & 0x8000:
                        n = ((n & 0x7FFF) << 16) | u16(p)
                        p += 2
                    strings.append(manifes[p:p + 2 * n].decode(
                        "utf-16-le", "replace"))
        elif jenis == 0x0102:
            # Start element: namespace, nama, awal atribut,
            # ukuran atribut, jumlah atribut, lalu atribut
            # 20 byte: namespace, nama, nilai mentah,
            # ukuran nilai, nol, jenis, data.
            nama_idx = u32(off + 20)
            nama = strings[nama_idx] \
                if nama_idx < len(strings) else ""
            awal_atribut = u16(off + 24)
            ukuran_atribut = u16(off + 26)
            jumlah_atribut = u16(off + 28)
            atribut = {}
            for i in range(jumlah_atribut):
                a = off + 16 + awal_atribut + \
                    i * ukuran_atribut
                an_idx = u32(a + 4)
                mentah = u32(a + 8)
                jenis_nilai = manifes[a + 15]
                data = u32(a + 16)
                an = strings[an_idx] \
                    if an_idx < len(strings) else ""
                nilai = None
                if mentah != 0xFFFFFFFF and \
                        mentah < len(strings):
                    nilai = strings[mentah]
                elif jenis_nilai == 0x03 and \
                        data < len(strings):
                    nilai = strings[data]
                atribut[an] = nilai
            tumpukan.append((nama, atribut))
            unsur.append((list(tumpukan), nama, atribut))
        elif jenis == 0x0103:
            if tumpukan:
                tumpukan.pop()
        off += ukuran
    for jalur, nama, atribut in unsur:
        if nama != "activity" or not atribut.get("name"):
            continue
        kelas = atribut["name"]
        # Anak intent-filter activity ini: action MAIN
        # dan category LAUNCHER di bawah jalur yang sama.
        ada_main = ada_launcher = False
        for jalur2, nama2, atribut2 in unsur:
            if len(jalur2) != len(jalur) + 2 or \
                    jalur2[:len(jalur)] != jalur or \
                    jalur2[-2][0] != "intent-filter":
                continue
            nilai = atribut2.get("name") or ""
            if nama2 == "action" and \
                    nilai == "android.intent.action.MAIN":
                ada_main = True
            if nama2 == "category" and nilai == \
                    "android.intent.category.LAUNCHER":
                ada_launcher = True
        if ada_main and ada_launcher:
            return "L" + kelas.replace(".", "/") + ";"
    return None


def periksa_dex_audit(dex, manifes=None):
    """Gerbang crash 2026-12-25: return berkategori salah
    terhadap proto (buatDecoder return 0x0F untuk hasil
    MediaCodec, VerifyError saat kelas RuntimeFrasa
    pertama disentuh, pemilih lagu crash v1.0.13-18)
    dan akses anggota private lintas kelas (konteks,
    umumkan, jalankanAudio, keadaanAudio, mintaBerhenti:
    IllegalAccessError) wajib ditolak sebelum rilis.
    Gerbang lagu mati keluar menu 2026-12-25: penyusun
    membuat tiap layar Activity sendiri, jadi onDestroy
    layar menu yang memanggil RuntimeFrasa.berhentiLagu
    memutus lagu Beranda sesudah keluar menu Equalizer/
    Crossover/Preset v1.0.19 (status tetap Lagu diputar).
    berhentiLagu hanya boleh dari onDestroy Activity
    peluncur manifes, wajib ada di sana bila runtime
    audio ada, dan tiap Activity wajib onResume yang
    memanggil pasangKonteks supaya konteks tidak menunjuk
    Activity menu yang sudah finish.
    Gerbang crash 2026-12-21: cacat yang lolos simulator
    tetapi ditolak ART saat aplikasi dibuka. Menolak
    deskriptor tipe rusak, move-result salah kategori,
    invoke jumlah register tidak sama kata argumen,
    konstruktor bukan invoke-direct, dan invoke-virtual
    ke metode induk yang ditimpa kelas sendiri (rekursi
    onCreate tanpa henti)."""
    import re as _re
    def u32(o): return struct.unpack_from("<I", dex, o)[0]
    def u16(o): return struct.unpack_from("<H", dex, o)[0]
    def teks_dex(off):
        i = off
        while dex[i] & 0x80: i += 1
        akhir = dex.index(b"\x00", i)
        return dex[i + 1:akhir].decode("utf-8", "replace")
    ns, so = u32(56), u32(60)
    nt, to = u32(64), u32(68)
    np_, po = u32(72), u32(76)
    nf, fo = u32(80), u32(84)
    nm, mo = u32(88), u32(92)
    nc, co = u32(96), u32(100)
    strings = [teks_dex(u32(so + 4 * i)) for i in range(ns)]
    types = [strings[u32(to + 4 * i)] for i in range(nt)]
    for t in types:
        wajib(t == "V" or _re.fullmatch(
            r"\[*(L[^;./][^;]*;|[ZBCSIFJD])", t) is not None,
            "deskriptor tipe DEX rusak: %r" % t)
    protos = []
    for i in range(np_):
        singkat_idx, ret, params = struct.unpack_from(
            "<III", dex, po + 12 * i)
        ps = []
        if params:
            ps = [types[u16(params + 4 + 2 * j)]
                  for j in range(u32(params))]
        # Shorty wajib persis turunan proto: objek dan
        # larik sama-sama L, bukan kurung siku.
        def huruf(t):
            return "L" if t[0] in "L[" else t[0]
        harap = huruf(types[ret]) + "".join(
            huruf(t) for t in ps)
        wajib(strings[singkat_idx] == harap,
              "shorty proto %d %r harus %r"
              % (i, strings[singkat_idx], harap))
        protos.append((types[ret], ps))
    fields = []
    for i in range(nf):
        cls_f, typ_f, name_f = struct.unpack_from(
            "<HHI", dex, fo + 8 * i)
        fields.append((types[cls_f], types[typ_f],
                       strings[name_f]))
    methods = []
    for i in range(nm):
        cls, proto, name = struct.unpack_from("<HHI", dex, mo + 8 * i)
        methods.append((types[cls], protos[proto], strings[name]))
    # Rujukan framework yang terbukti tidak ada di Android
    # (crash NoSuchMethodError di HP Bos): setPaneTitle
    # 2026-12-22, BitmapDrawable(Context,Bitmap) dan
    # TextView.getText()Editable 2026-12-23. Gerbang ini
    # menolaknya sebelum APK dikirim.
    terlarang = {
        ("Landroid/view/View;", "setPaneTitle"),
        ("Landroid/graphics/drawable/BitmapDrawable;",
         "<init>"),
        ("Landroid/widget/TextView;", "getText"),
    }
    for cls_m, (ret_m, ps_m), nama_m in methods:
        if (cls_m, nama_m) not in terlarang:
            continue
        if nama_m == "setPaneTitle":
            wajib(False, "rujukan tidak ada di Android: "
                  "View.setPaneTitle")
        if nama_m == "<init>" and ps_m[:1] == [
                "Landroid/content/Context;"]:
            wajib(False, "rujukan tidak ada di Android: "
                  "BitmapDrawable(Context,Bitmap), "
                  "wajib (Resources,Bitmap)")
        if nama_m == "getText" and ret_m == \
                "Landroid/text/Editable;":
            wajib(False, "rujukan tidak ada di Android: "
                  "TextView.getText()Editable, "
                  "wajib CharSequence")
    def uleb(off):
        r = s = 0
        while True:
            b = dex[off]; off += 1; r |= (b & 0x7f) << s; s += 7
            if not b & 0x80: return r, off
    classes = []
    for i in range(nc):
        cls, acc, sup = u32(co + 32 * i), u32(co + 32 * i + 4), u32(co + 32 * i + 8)
        classes.append((types[cls],
                        types[sup] if sup != 0xFFFFFFFF else None,
                        u32(co + 32 * i + 24)))
    def anggota(off):
        if not off: return [], [], []
        sf, off = uleb(off); inf, off = uleb(off)
        dm, off = uleb(off); vm, off = uleb(off)
        medan = []
        idx_medan = 0
        for _ in range(sf + inf):
            diff_m, off = uleb(off)
            acc_m, off = uleb(off)
            idx_medan += diff_m
            medan.append((idx_medan, acc_m))
        hasil = []
        for jenis_daftar, n in (("langsung", dm),
                                ("maya", vm)):
            idx = 0
            for _ in range(n):
                diff, off = uleb(off); acc, off = uleb(off)
                code, off = uleb(off); idx += diff
                hasil.append((idx, acc, code, jenis_daftar))
        return hasil, medan, off
    def kategori(t):
        return ("V" if t == "V" else "W" if t in ("J", "D")
                else "R" if t[0] in "L[" else "I")
    panjang = [1] * 256
    for ops, n in [([0x02,0x05,0x08,0x13,0x15,0x16,0x19,0x1a,0x1c,
                     0x1f,0x20,0x22,0x23,0x29], 2),
                   ([0x03,0x06,0x09,0x14,0x17,0x1b,0x24,0x25,0x26,
                     0x2a,0x2b,0x2c], 3),
                   (list(range(0x2d,0x3e)), 2),
                   (list(range(0x44,0x6e)), 2),
                   (list(range(0x6e,0x79)), 3),
                   (list(range(0x90,0xb0)), 2),
                   (list(range(0xd0,0xe3)), 2)]:
        for o in ops: panjang[o] = n
    panjang[0x18] = 5
    terdefinisi = {}
    akses_metode = {}
    akses_medan = {}
    panggilan = {}
    for nama_kelas, induk, classdata in classes:
        daftar, daftar_medan, _ = anggota(classdata)
        terdefinisi[nama_kelas] = {
            (methods[i][2], methods[i][1][0], tuple(methods[i][1][1]))
            for i, _a, _c, _j in daftar}
        for i, acc_m in daftar_medan:
            akses_medan[(fields[i][0], fields[i][2],
                         fields[i][1])] = acc_m
        for i, acc_mt, _c, _j in daftar:
            akses_metode[(methods[i][0], methods[i][2],
                          methods[i][1][0],
                          tuple(methods[i][1][1]))] = acc_mt
    for nama_kelas, induk, classdata in classes:
        daftar, _daftar_medan, _ = anggota(classdata)
        for idx, acc, code, jenis_daftar in daftar:
            # Daftar metode DEX sah: maya tidak boleh
            # privat/statis/konstruktor, langsung wajib
            # privat/statis/konstruktor.
            nama_m = methods[idx][2]
            if jenis_daftar == "maya":
                wajib(not acc & 0x0002 and not acc & 0x0008
                      and nama_m not in ("<init>", "<clinit>"),
                      "metode maya privat/statis/konstruktor "
                      "%s->%s akses %#x" % (nama_kelas, nama_m, acc))
            else:
                wajib(acc & 0x0002 or acc & 0x0008
                      or nama_m in ("<init>", "<clinit>"),
                      "metode langsung bukan privat/statis/"
                      "konstruktor %s->%s akses %#x"
                      % (nama_kelas, nama_m, acc))
            if not code: continue
            insns = u32(code + 12)
            # try_item terurut dan tidak tumpang tindih:
            # awal berikutnya >= akhir sebelumnya.
            jumlah_coba = u16(code + 6)
            if jumlah_coba:
                letak_coba = code + 16 + 2 * insns
                if insns % 2:
                    letak_coba += 2
                akhir_sebelum = 0
                for t in range(jumlah_coba):
                    awal_c, banyak_c, _off_h = \
                        struct.unpack_from(
                            "<IHH", dex, letak_coba + 8 * t)
                    wajib(banyak_c > 0
                          and awal_c + banyak_c <= insns,
                          "try_item di luar insns %s->%s "
                          "awal %d banyak %d insns %d"
                          % (nama_kelas, nama_m, awal_c,
                             banyak_c, insns))
                    wajib(awal_c >= akhir_sebelum,
                          "try_item tumpang tindih %s->%s "
                          "awal %d sebelum akhir %d"
                          % (nama_kelas, nama_m, awal_c,
                             akhir_sebelum))
                    akhir_sebelum = awal_c + banyak_c
            units = struct.unpack_from("<%dH" % insns, dex, code + 16)
            pc = 0; sebelum = None
            while pc < insns:
                u = units[pc]; op = u & 0xFF; ln = panjang[op]
                if op == 0 and (u >> 8) in (1, 2, 3):
                    k = u >> 8
                    ln = (4 + units[pc+1] * 2 if k == 1 else
                          2 + units[pc+1] * 4 if k == 2 else
                          4 + ((units[pc+2] | units[pc+3] << 16)
                               * units[pc+1] + 1) // 2)
                if op in (0x0E, 0x0F, 0x10, 0x11):
                    # Opcode kembali wajib sekategori hasil
                    # proto: void 0x0E, kategori1 0x0F,
                    # lebar J/D 0x10, objek/larik 0x11.
                    # Salah kategori = VerifyError ART.
                    mau_kembali = {0x0E: "V", 0x0F: "I",
                                   0x10: "W", 0x11: "R"}[op]
                    wajib(mau_kembali == kategori(
                        methods[idx][1][0]),
                        "return opcode %#x kategori %s "
                        "tidak sama hasil proto %s di "
                        "%s->%s pc=%d"
                        % (op, mau_kembali,
                           methods[idx][1][0], nama_kelas,
                           methods[idx][2], pc))
                    sebelum = None
                elif 0x52 <= op <= 0x6D:
                    medan_tuju = fields[units[pc + 1]]
                    akses_tuju = akses_medan.get(
                        (medan_tuju[0], medan_tuju[2],
                         medan_tuju[1]))
                    wajib(not (medan_tuju[0] != nama_kelas
                               and akses_tuju is not None
                               and akses_tuju & 0x0002),
                          "akses medan private lintas "
                          "kelas %s->%s:%s dari %s->%s pc=%d"
                          % (medan_tuju[0], medan_tuju[2],
                             medan_tuju[1], nama_kelas,
                             methods[idx][2], pc))
                    sebelum = None
                elif op in (0x0A, 0x0B, 0x0C):
                    mau = {0x0A: "I", 0x0B: "W", 0x0C: "R"}[op]
                    wajib(sebelum == mau,
                          "move-result kategori %s untuk hasil %s "
                          "di %s->%s pc=%d" % (mau, sebelum,
                          nama_kelas, methods[idx][2], pc))
                    sebelum = None
                elif 0x6E <= op <= 0x78:
                    mm = methods[units[pc + 1]]
                    panggilan.setdefault(
                        (nama_kelas, nama_m), set()).add(
                        (mm[0], mm[2]))
                    akses_tuju = akses_metode.get(
                        (mm[0], mm[2], mm[1][0],
                         tuple(mm[1][1])))
                    wajib(not (mm[0] != nama_kelas
                               and akses_tuju is not None
                               and akses_tuju & 0x0002),
                          "panggil metode private lintas "
                          "kelas %s->%s dari %s->%s pc=%d"
                          % (mm[0], mm[2], nama_kelas,
                             methods[idx][2], pc))
                    sebelum = kategori(mm[1][0])
                    kata = ((0 if op in (0x71, 0x77) else 1)
                            + sum(2 if t in "JD" else 1
                                  for t in mm[1][1]))
                    jumlah = (u >> 8) & 0xFF if op >= 0x74 else (u >> 12) & 0xF
                    wajib(jumlah == kata,
                          "invoke jumlah register %d tidak sama "
                          "kata argumen %d: %s->%s di %s->%s pc=%d"
                          % (jumlah, kata, mm[0], mm[2],
                             nama_kelas, methods[idx][2], pc))
                    wajib(mm[2] not in ("<init>", "<clinit>")
                          or op in (0x70, 0x76),
                          "konstruktor bukan invoke-direct: %s" % mm[0])
                    wajib(not (op in (0x6E, 0x74) and mm[0] == induk
                               and (mm[2], mm[1][0], tuple(mm[1][1]))
                               in terdefinisi[nama_kelas]),
                          "invoke-virtual ke metode induk yang "
                          "ditimpa (rekursi): %s->%s di %s"
                          % (mm[0], mm[2], nama_kelas))
                elif op in (0x24, 0x25):
                    sebelum = "R"
                else:
                    sebelum = None
                pc += ln
    # Siklus layar: hanya bila runtime frasa ada di DEX.
    kelas_runtime = [k for k, _i, _c in classes
                     if k.endswith("/RuntimeFrasa;")]
    if kelas_runtime:
        runtime = kelas_runtime[0]
        aktivitas = [k for k, induk, _c in classes
                     if induk == "Landroid/app/Activity;"]
        wajib(aktivitas,
              "runtime frasa tanpa kelas Activity")
        ada_audio = ("berhentiLagu", "I", ()) in \
            terdefinisi.get(runtime, set())
        if ada_audio:
            # Akar v1.0.20: konteks layar depan bukan
            # sinyal berhenti. tungguJeda yang memeriksa
            # isFinishing membunuh utas saat menu finish
            # sebelum Beranda onResume.
            wajib(("Landroid/app/Activity;",
                   "isFinishing") not in
                  panggilan.get((runtime, "tungguJeda"),
                                set()),
                  "tungguJeda memanggil Activity."
                  "isFinishing, lagu sunyi sesudah "
                  "kembali dari menu")
            wajib(("Landroid/os/Process;",
                   "setThreadPriority") in
                  panggilan.get((runtime,
                                 "jalankanAudio"),
                                set()),
                  "jalankanAudio tanpa prioritas utas "
                  "audio Process.setThreadPriority")
            peluncur = _peluncur_manifes(manifes)
            wajib(peluncur in aktivitas,
                  "Activity peluncur manifes %r tidak ada "
                  "di DEX" % peluncur)
            for kelas_a in aktivitas:
                memanggil = (runtime, "berhentiLagu") in \
                    panggilan.get((kelas_a, "onDestroy"),
                                  set())
                if kelas_a == peluncur:
                    wajib(memanggil,
                          "onDestroy peluncur %s wajib "
                          "berhentiLagu" % kelas_a)
                    # Akar rotasi v1.0.21: berhentiLagu
                    # tanpa syarat membunuh lagu saat
                    # rotasi atau Beranda dihancurkan
                    # sistem di latar. Wajib penjaga
                    # isFinishing dan bukan
                    # isChangingConfigurations, hanya
                    # di onDestroy peluncur ini.
                    for penjaga in ("isFinishing",
                                    "isChangingConfigurations"):
                        wajib(("Landroid/app/Activity;",
                               penjaga) in
                              panggilan.get(
                                  (kelas_a, "onDestroy"),
                                  set()),
                              "onDestroy peluncur %s tanpa "
                              "penjaga Activity.%s, rotasi "
                              "membunuh lagu"
                              % (kelas_a, penjaga))
                else:
                    wajib(not memanggil,
                          "onDestroy layar menu %s memanggil "
                          "berhentiLagu, lagu mati sesudah "
                          "keluar menu" % kelas_a)
            # Sinkron status akhir utas dan segarkan
            # onResume (akar status basi v1.0.21), cache
            # medan sekali dan versi pengaturan (akar
            # refleksi-exception berkala), write gagal
            # terang. getDeclaredField hanya di
            # siapkanMedanHitung, isFinishing tidak
            # boleh di runtime mana pun.
            def panggil_rt(nama):
                return panggilan.get((runtime, nama), set())
            for nama_wajib in ("sinkronStatusPutar",
                               "segarkanStatusPutar",
                               "siapkanMedanHitung",
                               "bacaMedanFloat",
                               "tulisMedanHitung",
                               "tandaiGagalPutaran",
                               "tidurAudio"):
                wajib(any(m[0] == nama_wajib for m in
                          terdefinisi.get(runtime, set())),
                      "RuntimeFrasa tanpa %s, status dan "
                      "pengaturan tidak sinkron" % nama_wajib)
            wajib((runtime, "sinkronStatusPutar") in
                  panggil_rt("jalankanAudio"),
                  "jalankanAudio tidak menyinkronkan "
                  "status di ekor utas")
            wajib((runtime, "tandaiGagalPutaran") in
                  panggil_rt("jalankanAudio"),
                  "jalankanAudio tidak mencatat gagal "
                  "putaran")
            wajib((runtime, "tulisMedanHitung") in
                  panggil_rt("sinkronStatusPutar"),
                  "sinkronStatusPutar tidak menulis "
                  "medan badan")
            wajib((runtime, "bacaMedanFloat") in
                  panggil_rt("bacaPengaturanEq"),
                  "bacaPengaturanEq tidak membaca medan "
                  "ter-cache")
            wajib((runtime, "bacaGlobalFloat") not in
                  panggil_rt("bacaPengaturanEq"),
                  "bacaPengaturanEq masih refleksi "
                  "bacaGlobalFloat berkala")
            wajib(("Ljava/lang/Class;",
                   "getDeclaredField") in
                  panggil_rt("siapkanMedanHitung"),
                  "siapkanMedanHitung tanpa "
                  "getDeclaredField cache")
            for nama_cek in ("bacaMedanFloat",
                             "tulisMedanHitung",
                             "sinkronStatusPutar",
                             "segarkanStatusPutar",
                             "bacaPengaturanEq"):
                wajib(("Ljava/lang/Class;",
                       "getDeclaredField") not in
                      panggil_rt(nama_cek),
                      "%s memanggil getDeclaredField "
                      "berkala" % nama_cek)
            for nama_tulis in ("putarBerkas", "putarContoh",
                               "putarDataPCM"):
                wajib((runtime, "tandaiGagalPutaran") in
                      panggil_rt(nama_tulis),
                      "%s membuang write gagal diam-diam"
                      % nama_tulis)
            wajib("Keluaran suara gagal ditulis. "
                  "Putaran dihentikan." in strings,
                  "pesan write gagal tidak ada di DEX")
            for (kelas_c, nama_c), tujuan in \
                    panggilan.items():
                if kelas_c == runtime:
                    wajib(("Landroid/app/Activity;",
                           "isFinishing") not in tujuan
                          and ("Landroid/app/Activity;",
                               "isChangingConfigurations")
                          not in tujuan,
                          "RuntimeFrasa.%s memeriksa "
                          "isFinishing, konteks layar "
                          "bukan sinyal berhenti" % nama_c)
        for kelas_a in aktivitas:
            wajib(("onResume", "V", ()) in
                  terdefinisi.get(kelas_a, set()),
                  "Activity %s tanpa onResume penyegar "
                  "konteks" % kelas_a)
            wajib((runtime, "pasangKonteks") in
                  panggilan.get((kelas_a, "onResume"),
                                set()),
                  "onResume %s tidak memanggil "
                  "pasangKonteks" % kelas_a)
            if ada_audio:
                wajib((runtime, "segarkanStatusPutar") in
                      panggilan.get((kelas_a, "onResume"),
                                    set()),
                      "onResume %s tidak menyegarkan "
                      "status putar dari keadaan nyata"
                      % kelas_a)
    return {"audit_dex": "lulus"}


def periksa(apk, paket="id.pla.bahasa", label="Nusantara",
            sidik_wajib=None):
    hasil = {}
    arsip = zipfile.ZipFile(io.BytesIO(apk))
    wajib(arsip.testzip() is None, "ZIP rusak")
    nama = arsip.namelist()
    hasil["entri"] = nama
    wajib("AndroidManifest.xml" in nama, "manifes hilang")
    wajib("classes.dex" in nama, "classes.dex hilang")
    # Android 11+ menolak resources.arsc tidak sejajar 4 byte
    # (targetSdk 30+); semua entri tersimpan wajib sejajar.
    for info in arsip.infolist():
        if info.compress_type == zipfile.ZIP_STORED:
            nlen, elen = struct.unpack_from(
                "<HH", apk, info.header_offset + 26)
            data_offset = info.header_offset + 30 + nlen + elen
            wajib(data_offset % 4 == 0,
                  "entri %s tidak sejajar 4 byte (offset %d)"
                  % (info.filename, data_offset))
    manifes = arsip.read("AndroidManifest.xml")
    dex = arsip.read("classes.dex")
    wajib(dex[:8] == b"dex\n035\x00", "header DEX salah")
    wajib(zlib.adler32(dex[12:]) & 0xFFFFFFFF
          == int.from_bytes(dex[8:12], "little"),
          "adler DEX salah")
    wajib(hashlib.sha1(dex[32:]).digest() == dex[12:32],
          "sha1 DEX salah")
    # Gerbang resmi dulu: dexdump tanpa -j exit 0 wajib
    # tiap classes*.dex, supaya penolakan v0.8.6 datang
    # dari verifikator ART resmi, bukan hanya audit lokal.
    for nama_dex in sorted(
            n for n in nama
            if n.startswith("classes") and n.endswith(".dex")):
        hasil["dexdump_resmi_" + nama_dex] = \
            periksa_dexdump_resmi(arsip.read(nama_dex), nama_dex)
    hasil.update(periksa_dex_audit(dex, manifes))
    wajib(a_paket_ada(manifes, dex, paket),
          "paket %s tidak ada di manifes/DEX" % paket)
    hasil["label_dex_tepat"] = hitung_label_dex_tepat(dex, label)
    hasil["label_manifes_utf16"] = manifes.count(
        label.encode("utf-16-le"))
    hasil["label_kemunculan"] = (hasil["label_dex_tepat"]
                                 + hasil["label_manifes_utf16"])
    # Label aplikasi hidup di resources.arsc (dirujuk manifes);
    # string DEX persis boleh 0 atau 1 (data program), dobel ditolak.
    arsc = arsip.read("resources.arsc") if "resources.arsc" in nama else b""
    mentah = label.encode("utf-8")
    hasil["label_arsc_utf16"] = arsc.count(bytes([len(label), len(mentah)]) + mentah + bytes([0]))
    wajib(hasil["label_arsc_utf16"] == 1,
          "label %s harus tepat sekali di resources.arsc, "
          "ditemukan %d" % (label, hasil["label_arsc_utf16"]))
    wajib(hasil["label_dex_tepat"] <= 1,
          "label %s dobel sebagai string DEX persis, "
          "ditemukan %d" % (label, hasil["label_dex_tepat"]))
    wajib(hasil["label_manifes_utf16"] == 0,
          "label %s dobel di manifes" % label)
    hasil.update(periksa_v2(apk))
    if sidik_wajib:
        wajib_wajib = "".join(
            c for c in sidik_wajib if c in
            "0123456789abcdefABCDEF").upper()
        wajib(hasil["sidik_sertifikat_sha256"] == wajib_wajib,
              "sidik sertifikat blok v2 %s tidak cocok wajib %s"
              % (hasil["sidik_sertifikat_sha256"], wajib_wajib))
    hasil["ukuran_apk"] = len(apk)
    hasil["sha256_apk"] = hashlib.sha256(apk).hexdigest()
    return hasil


def a_paket_ada(manifes, dex, paket):
    return (paket.encode() in manifes
            or paket.replace(".", "/").encode() in dex)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("apk")
    ap.add_argument("--paket", default="id.pla.bahasa")
    ap.add_argument("--label", default="Nusantara")
    ap.add_argument("--sidik-wajib", default=None)
    a = ap.parse_args()
    try:
        apk = open(a.apk, "rb").read()
        hasil = periksa(apk, a.paket, a.label, a.sidik_wajib)
    except (Gagal, zipfile.BadZipFile, struct.error,
            IndexError, OSError) as salah:
        print("PERIKSA APK GAGAL: %s" % salah, file=sys.stderr)
        return 1
    for kunci in sorted(hasil):
        print("%s=%s" % (kunci, hasil[kunci]))
    print("PERIKSA APK LULUS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
