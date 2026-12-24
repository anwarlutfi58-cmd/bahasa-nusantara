#!/usr/bin/env python3
"""Gerbang merah CI Nusantara 100% tanpa Java/XML/Gradle/JDK.

Dijalankan workflow Rabu sebagai `python3 ci/gerbang.py` dari akar
repo (atau `python3 gerbang.py <akar>` untuk simulasi lokal).
Keluar 1 (merah) bila masih ada berkas .java/.kt/.kts/.xml atau
sisa Gradle di mana pun di pohon (kecuali .git), atau workflow
melanggar pemakuan: action tidak dipin SHA penuh, action
JDK/Gradle, gradlew dijalankan, runner bergerak, pemicu berbahaya,
permissions workflow write. Keluar 0 hanya bila semuanya bersih.
Tidak membaca secret apa pun.
"""
import glob
import os
import re
import sys

EKSTENSI_TERLARANG = (".java", ".kt", ".kts", ".xml",
                      ".jar", ".class", ".dex", ".apk", ".aab",
                      ".pyc", ".so", ".o", ".bin")
NAMA_GRADLE = {"gradlew", "gradlew.bat", "gradle.properties",
               "gradle-wrapper.properties", "gradle-wrapper.jar"}


def periksa_pohon(akar):
    masalah = []
    for dirpath, dirnames, filenames in os.walk(akar):
        for d in dirnames:
            if os.path.islink(os.path.join(dirpath, d)):
                masalah.append("folder symlink dilarang: %s"
                               % os.path.relpath(
                                   os.path.join(dirpath, d), akar))
        dirnames[:] = [d for d in dirnames if d != ".git"]
        rel_dir = os.path.relpath(dirpath, akar)
        if os.path.basename(dirpath) == "gradle" and rel_dir != ".":
            masalah.append("folder Gradle masih ada: %s" % rel_dir)
        for nama in sorted(filenames):
            if os.path.islink(os.path.join(dirpath, nama)):
                masalah.append("berkas symlink dilarang: %s"
                               % os.path.relpath(
                                   os.path.join(dirpath, nama), akar))
            rel = os.path.normpath(os.path.join(rel_dir, nama))
            bawah = nama.lower()
            if bawah.endswith(EKSTENSI_TERLARANG):
                masalah.append("berkas lama masih ada: %s" % rel)
            elif bawah in NAMA_GRADLE or bawah.endswith(".gradle"):
                masalah.append("berkas Gradle masih ada: %s" % rel)
    return masalah


# Tambalan pohon final 2026-12-19: ukuran Bos folder java/xml hilang
# dijaga terang + daftar putih tepat 29 jalur (21 jalur pohon final
# + SERAH-TERIMA-AGEN.md + 7 berkas referensi jalur-lama/dsp,
# langkah gabungan pertama dan kedua 2026-12-24).
JALUR_WAJIB = ['.github/workflows/build.yml', '.gitignore', 'ATURAN-BAHASA.md', 'CATATAN-RILIS.md', 'PERBANDINGAN.md', 'README.md', 'ci/bangun.py', 'ci/gerbang.py', 'ci/gerbang_softfail.py', 'ci/periksa_apk.py', 'ci/susun_gabungan.py', 'nusantara/badan/badan-nusantara-app.nusantara', 'nusantara/badan/contoh-program.nusantara', 'nusantara/badan/jaringan-aman.nusantara', 'nusantara/badan/pla-desain.nusantara', 'nusantara/badan/runtime.nusantara', 'nusantara/penyusun/penyusun-umum5.nusantara', 'nusantara/sumber-daya/pembangkit-sumber-daya.nusantara', 'nusantara/uji/asersi-kesetaraan.nusantara', 'nusantara/uji/uji-kesetaraan.nusantara', 'program/teka-teki-cerdas.nusantara', 'SERAH-TERIMA-AGEN.md', 'jalur-lama/dsp/CATATAN.md', 'jalur-lama/dsp/dsp.c', 'jalur-lama/dsp/dsp.h', 'jalur-lama/dsp/gema.c', 'jalur-lama/dsp/gema.h', 'jalur-lama/dsp/uji_dsp.c', 'jalur-lama/dsp/HASIL-UJI.md']
FOLDER_TERLARANG = {"java", "xml", "gradle"}

def periksa_daftar_putih(akar):
    masalah = []
    terlihat = []
    for dirpath, dirnames, filenames in os.walk(akar):
        for d in list(dirnames):
            penuh = os.path.join(dirpath, d)
            if d == ".git":
                continue
            if d.lower() in FOLDER_TERLARANG:
                masalah.append("folder terlarang masih ada: %s"
                               % os.path.relpath(penuh, akar))
            if os.path.islink(penuh):
                masalah.append("folder symlink dilarang: %s"
                               % os.path.relpath(penuh, akar))
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for nama in filenames:
            penuh = os.path.join(dirpath, nama)
            rel = os.path.relpath(penuh, akar)
            terlihat.append(rel)
            if os.path.islink(penuh):
                masalah.append("berkas symlink dilarang: %s" % rel)
    for rel in sorted(set(terlihat) - set(JALUR_WAJIB)):
        masalah.append("berkas di luar daftar putih 29 jalur: %s" % rel)
    for rel in sorted(set(JALUR_WAJIB) - set(terlihat)):
        masalah.append("berkas wajib hilang: %s" % rel)
    return masalah

# Tambalan celah CI 2026-12-19 (pohon-final2): workflow wajib
# menjalankan gerbang/periksa sebagai langkah run: sungguhan.
# Substring di komentar YAML/shell, name:, env:, echo, heredoc,
# atau blok literal kunci lain TIDAK dihitung; panggilan yang
# ditopang ||/&&/pipa/latar belakang dan langkah if: false /
# continue-on-error: true juga tidak dihitung.
def _buang_komentar_shell(baris):
    kutip = None
    for i, c in enumerate(baris):
        if kutip:
            if c == kutip:
                kutip = None
        elif c in "\"'":
            kutip = c
        elif c == "#" and (i == 0 or baris[i - 1] in " \t;"):
            return baris[:i]
    return baris


def _langkah_run(isi):
    """[(nomor_baris, [perintah shell], dinonaktifkan)] tiap run:."""
    baris = isi.splitlines()
    hasil = []
    i = 0
    while i < len(baris):
        m = re.match(r"^(\s*)(-\s+)?([A-Za-z0-9_-]+):\s*(.*)$",
                     baris[i])
        if not m:
            i += 1
            continue
        kolom_kunci = len(m.group(1)) + (2 if m.group(2) else 0)
        kunci, sisa = m.group(3), m.group(4).strip()
        blok = re.fullmatch(r"[|>][+-]?[0-9]*\s*(#.*)?", sisa)
        if kunci != "run":
            if blok:  # isi blok literal kunci lain bukan perintah
                i += 1
                while i < len(baris) and (
                        not baris[i].strip()
                        or len(baris[i]) - len(baris[i].lstrip())
                        > kolom_kunci):
                    i += 1
                continue
            i += 1
            continue
        if blok:
            perintah, heredoc, j = [], None, i + 1
            while j < len(baris):
                b = baris[j]
                if b.strip():
                    if len(b) - len(b.lstrip()) <= kolom_kunci:
                        break
                    teks = b.strip()
                    if heredoc:
                        if teks == heredoc:
                            heredoc = None
                    else:
                        mh = None if "$((" in teks else re.search(
                            r"<<-?\s*['\"]?([A-Za-z_][A-Za-z0-9_]*)",
                            teks)
                        perintah.append(teks)
                        if mh:
                            heredoc = mh.group(1)
                j += 1
            akhir_langkah = j
        else:
            if len(sisa) >= 2 and sisa[0] == sisa[-1] \
                    and sisa[0] in "\"'":
                sisa = sisa[1:-1]
            perintah, akhir_langkah = [sisa], i + 1
        # Potongan langkah ini: dari "- " seinduk sampai langkah
        # berikutnya; hanya kunci selevel run: yang diperiksa.
        indent_dash = kolom_kunci - 2
        j = akhir_langkah
        while j < len(baris):
            b = baris[j]
            if b.strip():
                ind = len(b) - len(b.lstrip())
                if ind < indent_dash or (ind == indent_dash
                                         and b.strip().startswith("- ")):
                    break
            j += 1
        akhir_langkah = j
        awal = i
        if not m.group(2):
            k = i - 1
            while k >= 0:
                b = baris[k]
                if b.strip():
                    ind = len(b) - len(b.lstrip())
                    if ind == indent_dash and b.strip().startswith("- "):
                        awal = k
                        break
                    if ind < indent_dash:
                        break
                k -= 1
        dinonaktifkan = False
        for b in baris[awal:akhir_langkah]:
            if not b.strip():
                continue
            ind = len(b) - len(b.lstrip())
            if ind not in (indent_dash, kolom_kunci):
                continue
            teks = b.strip()
            if teks.startswith("- "):
                teks = teks[2:]
            mk = re.match(r"(if|continue-on-error):\s*(.+)$", teks)
            if mk:
                nilai = mk.group(2).strip().strip("\"'").lower()
                nilai = nilai.replace("${{", "").replace("}}", "")
                nilai = nilai.strip()
                if (mk.group(1) == "if" and nilai == "false") or \
                        (mk.group(1) == "continue-on-error"
                         and nilai == "true"):
                    dinonaktifkan = True
        hasil.append((i, perintah, dinonaktifkan))
        i = akhir_langkah
    return hasil


def _pisah_operator(baris):
    """Pisah ;/&&/|| di luar kutip; operator ikut disimpan."""
    potongan, buf, kutip, i = [], "", None, 0
    while i < len(baris):
        c = baris[i]
        if kutip:
            buf += c
            if c == kutip:
                kutip = None
            i += 1
        elif c in "\"'":
            kutip = c
            buf += c
            i += 1
        elif baris[i:i + 2] in ("||", "&&"):
            potongan += [buf, baris[i:i + 2]]
            buf = ""
            i += 2
        elif c == ";":
            potongan += [buf, ";"]
            buf = ""
            i += 1
        else:
            buf += c
            i += 1
    potongan.append(buf)
    return potongan


def _hitung_panggilan(isi, skrip):
    """Panggilan python3 <skrip> di posisi perintah langkah run:
    aktif; argumen echo/komentar/topangan ||/&& tidak dihitung."""
    pola = re.compile(
        r"^(?:[A-Za-z_][A-Za-z0-9_]*=\S+\s+)*python3?\s+"
        r"(?:\./)?" + re.escape(skrip) + r"(\s|$)")
    hitung = 0
    for _nomor, perintah, dinonaktifkan in _langkah_run(isi):
        if dinonaktifkan:
            continue
        logis, buf = [], ""
        for p in perintah:
            if p.endswith("\\") and not p.endswith("\\\\"):
                buf += p[:-1] + " "
            else:
                logis.append(buf + p)
                buf = ""
        if buf:
            logis.append(buf)
        tanpa_errexit = False
        for baris_logis in logis:
            bersih = _buang_komentar_shell(baris_logis)
            if re.match(r"\s*set\s+\+(e|o\s+errexit)\b", bersih):
                tanpa_errexit = True
                continue
            if re.match(r"\s*set\s+-(e|o\s+errexit)\b", bersih):
                tanpa_errexit = False
                continue
            if tanpa_errexit:
                continue  # kegagalan tidak lagi menggagalkan langkah
            potongan = _pisah_operator(bersih)
            for idx in range(0, len(potongan), 2):
                segmen = potongan[idx].strip()
                cocok = pola.match(segmen)
                if not cocok:
                    continue
                sesudah = re.sub(r"'[^']*'|\"[^\"]*\"", "",
                                 segmen[cocok.end():])
                operator = (potongan[idx + 1]
                            if idx + 1 < len(potongan) else "")
                if operator in ("||", "&&") or "|" in sesudah \
                        or segmen.endswith("&"):
                    continue  # kegagalan ditopang/dilatarbelakangkan
                hitung += 1
    return hitung


def periksa_workflow(akar):
    masalah = []
    pola = [os.path.join(akar, ".github", "workflows", "*.yml"),
            os.path.join(akar, ".github", "workflows", "*.yaml")]
    berkas = sorted(p for pola_satu in pola for p in glob.glob(pola_satu))
    if not berkas:
        masalah.append("tidak ada workflow di .github/workflows/")
    # Wajib langkah run: sungguhan, masing-masing minimal 2x
    # (job periksa + job rilis pohon final); komentar/echo saja
    # tidak cukup. Mengubah susunan job = ubah angka ini terang.
    for skrip in ("ci/gerbang.py", "ci/periksa_apk.py",
                  "ci/gerbang_softfail.py"):
        jumlah = sum(_hitung_panggilan(
            open(jalur, encoding="utf-8").read(), skrip)
            for jalur in berkas)
        if jumlah < 2:
            masalah.append(
                "workflow wajib menjalankan %s sebagai langkah "
                "run: sungguhan minimal 2x (periksa+rilis), "
                "ditemukan %d" % (skrip, jumlah))
    for jalur in berkas:
        isi = open(jalur, encoding="utf-8").read()
        nama = os.path.relpath(jalur, akar)
        for m in re.finditer(r"^\s*-?\s*uses:\s*(\S+)", isi, re.M):
            ref = m.group(1)
            if ref.startswith("./"):
                continue
            if not re.fullmatch(
                    r"[A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+@[0-9a-f]{40}", ref):
                masalah.append(
                    "%s: action tidak dipin SHA penuh: %s" % (nama, ref))
            if re.search(r"(setup-java|setup-gradle|gradle/actions)", ref):
                masalah.append(
                    "%s: action JDK/Gradle masih dipakai: %s" % (nama, ref))
        kepala = isi.split("\njobs:")[0]
        if re.search(r"^permissions:", kepala, re.M) \
                and "write" in kepala.split("permissions:")[1]:
            masalah.append(
                "%s: permissions workflow tidak boleh write" % nama)
        if re.search(r"runs-on:\s*ubuntu-latest", isi):
            masalah.append("%s: runner bergerak dilarang" % nama)
        for pemicu in ("pull_request_target", "workflow_run"):
            if re.search(r"^\s*%s:" % pemicu, isi, re.M):
                masalah.append("%s: pemicu berbahaya %s" % (nama, pemicu))
        if re.search(r"^\s*(run:.*)?\./gradlew\b", isi, re.M):
            masalah.append("%s: gradlew masih dijalankan" % nama)
    return masalah


def main():
    akar = sys.argv[1] if len(sys.argv) > 1 else "."
    masalah = (periksa_pohon(akar) + periksa_daftar_putih(akar)
               + periksa_workflow(akar))
    if masalah:
        print("GERBANG GAGAL (%d masalah):" % len(masalah))
        for m in masalah:
            print(" -", m)
        return 1
    print("GERBANG LULUS: tanpa .java/.kt/.kts/.xml/Gradle, "
          "action dipin SHA, runner tetap, tanpa JDK/Gradle.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
