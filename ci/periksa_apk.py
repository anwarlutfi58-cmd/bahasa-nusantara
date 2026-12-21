"""Pemeriksa APK mandiri tanpa JDK (python3 saja).

Salinan penjalan-ci gen2 yang diperkuat untuk jalur PKCS#12:
ZIP utuh, entri manifes+dex (arsc/ikon gabungan3 boleh ada),
header DEX 035 adler32+sha1, paket ada, dan blok tanda tangan
v2 diverifikasi penuh (ringkasan isi dihitung ulang menurut
APK Signature Scheme v2, tanda tangan RSA PKCS#1 v1.5 SHA-256
diverifikasi dari SPKI di blok, sidik sertifikat di blok),
bukan sekadar magic. Logika v2 mengikuti periksa_apk
fokus100-0712/ci-nusantara. --sidik-wajib menambah gerbang
sidik sertifikat blok v2.

Tidak membaca secret apa pun; hanya berkas APK yang diberikan.
"""
import argparse
import hashlib
import io
import struct
import sys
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


def periksa(apk, paket="id.pla.bahasa", label="Nusantara",
            sidik_wajib=None):
    hasil = {}
    arsip = zipfile.ZipFile(io.BytesIO(apk))
    wajib(arsip.testzip() is None, "ZIP rusak")
    nama = arsip.namelist()
    hasil["entri"] = nama
    wajib("AndroidManifest.xml" in nama, "manifes hilang")
    wajib("classes.dex" in nama, "classes.dex hilang")
    manifes = arsip.read("AndroidManifest.xml")
    dex = arsip.read("classes.dex")
    wajib(dex[:8] == b"dex\n035\x00", "header DEX salah")
    wajib(zlib.adler32(dex[12:]) & 0xFFFFFFFF
          == int.from_bytes(dex[8:12], "little"),
          "adler DEX salah")
    wajib(hashlib.sha1(dex[32:]).digest() == dex[12:32],
          "sha1 DEX salah")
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
