#!/usr/bin/env python3
"""Gerbang statis gagal-tertutup untuk kelas cacat soft-fail verifier ART.

Latar: dex2oat --compiler-filter=verify keluar 0 walau metode gagal
verifikasi (soft-fail); metode itu melempar VerifyError saat pertama
dipanggil. dexdump/apksigner/audit kategori kasar (I/W/R) tidak
menangkapnya. Gerbang ini menjalankan interpretasi abstrak bertipe
presisi per register di semua metode yang terjangkau, tanpa emulator:

  1. throw register yang bukan subtipe Throwable (mis. Object hasil
     gabungan String+Throwable);
  2. if-eqz/if-nez (dan if-eq/if-ne) atas register Conflict /
     Undefined / uninitialized, termasuk gabungan sesudah try/catch
     (state penangkap diambil dari state SEBELUM instruksi di try,
     jadi new-instance yang konstruktornya melempar tetap
     uninitialized di penangkap);
  3. iget/iput medan kelas X dari objek yang terbukti bukan subtipe X
     (mis. medan Kesalahan dari Throwable tanpa check-cast);
  4. opcode konversi/unary rf bergeser: tipe sumber presisi
     (int/float/long/double dibedakan, bukan sekadar I/W) tidak cocok
     dengan opcode, mis. long-to-float atas register Float;
  5. register dipakai sebelum diinisialisasi di semua jalur
     (Undefined), termasuk hanya diisi di satu cabang / di dalam try
     lalu dipakai di penangkap, dan register di luar regs;
  6. keluarga move menyalin kategori yang salah (eqfix2,
     ditolak ART atas Equalizer v1.0.8): move kategori1 atas
     paruh-bawah/paruh-atas wide atau atas referensi
     (wajib move-wide/move-object), dan move-wide atas
     nilai kategori1/referensi. Menulis kategori1 ke
     register yang di jalur lain paruh wide tidak ditolak
     di titik tulisnya (ART menerimanya); yang ditolak
     adalah pemakaian wide/referensi sesudah gabungan itu,
     tertangkap pemeriksaan operand presisi di atas.

Juga diperiksa sekeluarga: pemakaian Conflict/Undefined/uninitialized
di operand lain (invoke, binop, return, aput, ...), penerima invoke
yang terbukti bukan subtipe kelas metode, argumen invoke bertipe
presisi salah, dan register di luar regs.

Sikap gagal-tertutup: berkas tak terbaca / DEX rusak / analisis tidak
konvergen = DITOLAK (exit 2), bukan lulus. Tipe eksternal yang
hierarkinya tidak dikenal tidak ditolak hanya karena tidak dikenal
(subtipe "tidak diketahui" != terbukti salah), supaya tidak ada
positif palsu pada pustaka Android/Java; yang ditolak hanya yang
terbukti salah dari hierarki DEX + peta hierarki Java/Android umum.

Pakai:  gerbang_softfail.py berkas.dex|berkas.apk [...]
Keluar: 0 = semua lulus, 1 = ada temuan, 2 = galat masukan/analisis.
Hanya pustaka standar Python 3.
"""
import struct
import sys
import zipfile

# ---------------------------------------------------------------- DEX
class GalatDex(Exception):
    pass

class Dex:
    def __init__(self, data, nama):
        self.d = data
        self.nama = nama
        d = data
        if len(d) < 112 or d[:4] != b'dex\n':
            raise GalatDex(f'{nama}: bukan DEX')
        f = struct.unpack_from('<20I', d, 32)
        (self.file_size, self.header_size, self.endian, _ls, _lo,
         _mo, self.ns, self.so, self.nt, self.to, self.np, self.po,
         self.nf, self.fo, self.nm, self.mo, self.nc, self.co,
         _ds, _do) = f
        if self.endian != 0x12345678:
            raise GalatDex(f'{nama}: endian tidak dikenal')
        self.strings = [self._str(self._u32(self.so + 4 * i))
                        for i in range(self.ns)]
        self.types = [self.strings[self._u32(self.to + 4 * i)]
                      for i in range(self.nt)]
        self.protos = []
        for i in range(self.np):
            _shorty, ret, params = struct.unpack_from('<III', d, self.po + 12 * i)
            ps = []
            if params:
                n = self._u32(params)
                ps = [self.types[struct.unpack_from('<H', d, params + 4 + 2 * j)[0]]
                      for j in range(n)]
            self.protos.append((self.types[ret], ps))
        self.fields = []
        for i in range(self.nf):
            cls, typ, name = struct.unpack_from('<HHI', d, self.fo + 8 * i)
            self.fields.append((self.types[cls], self.types[typ], self.strings[name]))
        self.methods = []
        for i in range(self.nm):
            cls, proto, name = struct.unpack_from('<HHI', d, self.mo + 8 * i)
            self.methods.append((self.types[cls], self.protos[proto], self.strings[name]))
        self.classes = []
        for i in range(self.nc):
            cls, acc, superi, interfaces, src, _ann, classdata, _st = \
                struct.unpack_from('<IIIIIIII', d, self.co + 32 * i)
            ifaces = []
            if interfaces:
                n = self._u32(interfaces)
                ifaces = [self.types[struct.unpack_from('<H', d, interfaces + 4 + 2 * j)[0]]
                          for j in range(n)]
            self.classes.append(dict(
                type=self.types[cls], access=acc,
                super=self.types[superi] if superi != 0xffffffff else None,
                interfaces=ifaces, classdata=classdata))

    def _u32(self, off):
        return struct.unpack_from('<I', self.d, off)[0]

    def _str(self, off):
        d = self.d
        i = off
        while d[i] & 0x80:
            i += 1
        i += 1
        end = d.index(b'\x00', i)
        return d[i:end].decode('utf-8', 'replace')

    def uleb(self, off):
        r = s = 0
        while True:
            b = self.d[off]
            off += 1
            r |= (b & 0x7f) << s
            s += 7
            if not b & 0x80:
                return r, off

    def sleb(self, off):
        r = s = 0
        while True:
            b = self.d[off]
            off += 1
            r |= (b & 0x7f) << s
            s += 7
            if not b & 0x80:
                if b & 0x40:
                    r -= 1 << s
                return r, off

    def class_members(self, off):
        if not off:
            return [], [], [], []
        sf, off = self.uleb(off)
        inf, off = self.uleb(off)
        dm, off = self.uleb(off)
        vm, off = self.uleb(off)

        def fields(n, off):
            idx, out = 0, []
            for _ in range(n):
                diff, off = self.uleb(off)
                acc, off = self.uleb(off)
                idx += diff
                out.append((idx, acc))
            return out, off

        def methods(n, off):
            idx, out = 0, []
            for _ in range(n):
                diff, off = self.uleb(off)
                acc, off = self.uleb(off)
                code, off = self.uleb(off)
                idx += diff
                out.append((idx, acc, code))
            return out, off

        a, off = fields(sf, off)
        b, off = fields(inf, off)
        c, off = methods(dm, off)
        e, off = methods(vm, off)
        return a, b, c, e

    def code(self, off):
        regs, ins, outs, tries, _debug, insns = \
            struct.unpack_from('<HHHHII', self.d, off)
        units = list(struct.unpack_from('<%dH' % insns, self.d, off + 16))
        return dict(regs=regs, ins=ins, outs=outs, tries=tries,
                    units=units, off=off)

def mstr(m):
    return f"{m[0]}->{m[2]}({''.join(m[1][1])}){m[1][0]}"

# ------------------------------------------------------------- hierarki
# Peta induk umum Java/Android. Hanya dipakai untuk membuktikan
# "bukan subtipe"; tipe di luar peta dan di luar DEX = tidak diketahui.
INDUK = {
    'Ljava/lang/Object;': None,
    'Ljava/lang/Throwable;': 'Ljava/lang/Object;',
    'Ljava/lang/Exception;': 'Ljava/lang/Throwable;',
    'Ljava/lang/Error;': 'Ljava/lang/Throwable;',
    'Ljava/lang/RuntimeException;': 'Ljava/lang/Exception;',
    'Ljava/lang/String;': 'Ljava/lang/Object;',
    'Ljava/lang/CharSequence;': 'Ljava/lang/Object;',
    'Ljava/lang/Class;': 'Ljava/lang/Object;',
    'Ljava/lang/Number;': 'Ljava/lang/Object;',
    'Ljava/lang/StringBuilder;': 'Ljava/lang/Object;',
    'Ljava/lang/StringBuffer;': 'Ljava/lang/Object;',
    'Ljava/lang/Thread;': 'Ljava/lang/Object;',
    'Ljava/lang/Enum;': 'Ljava/lang/Object;',
    'Ljava/io/Serializable;': 'Ljava/lang/Object;',
    'Ljava/lang/Cloneable;': 'Ljava/lang/Object;',
    'Ljava/lang/Comparable;': 'Ljava/lang/Object;',
    'Ljava/lang/Iterable;': 'Ljava/lang/Object;',
    'Ljava/lang/Runnable;': 'Ljava/lang/Object;',
}
for _n in ('NullPointerException ClassCastException '
           'IllegalArgumentException IllegalStateException '
           'IndexOutOfBoundsException ArrayIndexOutOfBoundsException '
           'StringIndexOutOfBoundsException NumberFormatException '
           'ArithmeticException UnsupportedOperationException '
           'SecurityException NegativeArraySizeException '
           'ArrayStoreException').split():
    INDUK[f'Ljava/lang/{_n};'] = 'Ljava/lang/RuntimeException;'
for _n in ('IOException FileNotFoundException EOFException '
           'UnsupportedEncodingException InterruptedIOException').split():
    INDUK[f'Ljava/io/{_n};'] = 'Ljava/lang/Exception;'
for _n in ('SocketException UnknownHostException ConnectException '
           'SocketTimeoutException').split():
    INDUK[f'Ljava/net/{_n};'] = 'Ljava/io/IOException;'
for _n in ('OutOfMemoryError StackOverflowError NoClassDefFoundError '
           'VerifyError LinkageError AssertionError').split():
    INDUK[f'Ljava/lang/{_n};'] = 'Ljava/lang/Error;'
for _n in ('Byte Short Integer Long Float Double Character Boolean').split():
    INDUK[f'Ljava/lang/{_n};'] = 'Ljava/lang/Number;' if _n not in (
        'Character', 'Boolean') else 'Ljava/lang/Object;'
for _n in ('ArrayList LinkedList HashMap HashSet TreeMap TreeSet '
           'Hashtable Vector Stack').split():
    INDUK[f'Ljava/util/{_n};'] = 'Ljava/lang/Object;'
INDUK.update({
    'Landroid/content/Context;': 'Ljava/lang/Object;',
    'Landroid/content/ContextWrapper;': 'Landroid/content/Context;',
    'Landroid/view/ContextThemeWrapper;': 'Landroid/content/ContextWrapper;',
    'Landroid/app/Activity;': 'Landroid/view/ContextThemeWrapper;',
    'Landroid/app/Service;': 'Landroid/content/ContextWrapper;',
    'Landroid/view/View;': 'Ljava/lang/Object;',
    'Landroid/view/ViewGroup;': 'Landroid/view/View;',
    'Landroid/widget/TextView;': 'Landroid/view/View;',
    'Landroid/widget/EditText;': 'Landroid/widget/TextView;',
    'Landroid/widget/Button;': 'Landroid/widget/TextView;',
    'Landroid/widget/EditText;': 'Landroid/widget/TextView;',
    'Landroid/os/Handler;': 'Ljava/lang/Object;',
    'Landroid/os/Looper;': 'Ljava/lang/Object;',
    'Landroid/os/Bundle;': 'Ljava/lang/Object;',
    'Landroid/content/Intent;': 'Ljava/lang/Object;',
    'Landroid/media/AudioTrack;': 'Ljava/lang/Object;',
    'Landroid/media/AudioRecord;': 'Ljava/lang/Object;',
    'Landroid/media/MediaPlayer;': 'Ljava/lang/Object;',
    'Ljava/io/File;': 'Ljava/lang/Object;',
    'Ljava/io/InputStream;': 'Ljava/lang/Object;',
    'Ljava/io/FileInputStream;': 'Ljava/io/InputStream;',
    'Ljava/io/OutputStream;': 'Ljava/lang/Object;',
    'Ljava/io/FileOutputStream;': 'Ljava/io/OutputStream;',
    'Ljava/net/Socket;': 'Ljava/lang/Object;',
    'Ljava/net/ServerSocket;': 'Ljava/lang/Object;',
    'Ljava/net/InetAddress;': 'Ljava/lang/Object;',
})
IFACE_DIKENAL = {
    'Ljava/lang/String;': ('Ljava/lang/CharSequence;', 'Ljava/io/Serializable;',
                           'Ljava/lang/Comparable;'),
    'Ljava/lang/StringBuilder;': ('Ljava/lang/CharSequence;',),
    'Ljava/lang/StringBuffer;': ('Ljava/lang/CharSequence;',),
    'Ljava/util/ArrayList;': ('Ljava/util/List;', 'Ljava/util/Collection;'),
    'Ljava/util/LinkedList;': ('Ljava/util/List;', 'Ljava/util/Collection;'),
    'Ljava/util/Vector;': ('Ljava/util/List;', 'Ljava/util/Collection;'),
    'Ljava/util/HashSet;': ('Ljava/util/Set;', 'Ljava/util/Collection;'),
    'Ljava/util/TreeSet;': ('Ljava/util/Set;', 'Ljava/util/Collection;'),
    'Ljava/util/HashMap;': ('Ljava/util/Map;',),
    'Ljava/util/TreeMap;': ('Ljava/util/Map;',),
    'Ljava/util/Hashtable;': ('Ljava/util/Map;',),
}
INDUK.update({
    'Ljava/util/List;': 'Ljava/lang/Object;',
    'Ljava/util/Collection;': 'Ljava/lang/Object;',
    'Ljava/util/Set;': 'Ljava/lang/Object;',
    'Ljava/util/Map;': 'Ljava/lang/Object;',
    'Ljavax/net/ssl/SSLSocket;': 'Ljava/net/Socket;',
    'Landroid/widget/LinearLayout;': 'Landroid/view/ViewGroup;',
    'Landroid/widget/FrameLayout;': 'Landroid/view/ViewGroup;',
    'Landroid/widget/RelativeLayout;': 'Landroid/view/ViewGroup;',
    'Landroid/widget/ScrollView;': 'Landroid/view/ViewGroup;',
    'Landroid/widget/HorizontalScrollView;': 'Landroid/view/ViewGroup;',
    'Landroid/widget/ImageView;': 'Landroid/view/View;',
    'Landroid/widget/CompoundButton;': 'Landroid/widget/Button;',
    'Landroid/widget/CheckBox;': 'Landroid/widget/CompoundButton;',
    'Landroid/widget/ToggleButton;': 'Landroid/widget/CompoundButton;',
    'Landroid/widget/RadioButton;': 'Landroid/widget/CompoundButton;',
    'Landroid/widget/Switch;': 'Landroid/widget/CompoundButton;',
    'Landroid/widget/ProgressBar;': 'Landroid/view/View;',
    'Landroid/widget/SeekBar;': 'Landroid/widget/ProgressBar;',
    'Landroid/widget/Spinner;': 'Landroid/view/ViewGroup;',
    'Landroid/widget/ListView;': 'Landroid/view/ViewGroup;',
    'Landroid/webkit/WebView;': 'Landroid/view/ViewGroup;',
    'Ljava/io/BufferedInputStream;': 'Ljava/io/InputStream;',
    'Ljava/io/BufferedOutputStream;': 'Ljava/io/OutputStream;',
    'Ljava/io/ByteArrayInputStream;': 'Ljava/io/InputStream;',
    'Ljava/io/ByteArrayOutputStream;': 'Ljava/io/OutputStream;',
    'Ljava/io/DataInputStream;': 'Ljava/io/InputStream;',
    'Ljava/io/DataOutputStream;': 'Ljava/io/OutputStream;',
})

class Hierarki:
    def __init__(self, dex):
        self.induk = dict(INDUK)
        self.iface = dict(IFACE_DIKENAL)
        for c in dex.classes:
            self.induk[c['type']] = c['super']
            if c['interfaces']:
                self.iface[c['type']] = tuple(c['interfaces'])

    def leluhur(self, t):
        """(himpunan leluhur termasuk t, rantai_lengkap?)"""
        hasil, lengkap, antre = set(), True, [t]
        while antre:
            x = antre.pop()
            if x in hasil:
                continue
            hasil.add(x)
            if x.startswith('['):
                antre += ['Ljava/lang/Object;', 'Ljava/lang/Cloneable;',
                          'Ljava/io/Serializable;']
                continue
            if x in self.iface:
                antre += list(self.iface[x])
            if x in self.induk:
                if self.induk[x]:
                    antre.append(self.induk[x])
            else:
                lengkap = False  # induk eksternal tidak dikenal
        return hasil, lengkap

    def subtipe(self, a, b):
        """True terbukti, False terbukti bukan, None tidak diketahui."""
        if a == b:
            return True
        if b == 'Ljava/lang/Object;':
            return True
        if a.startswith('[') and b.startswith('['):
            ea, eb = a[1:], b[1:]
            if ea[0] in 'L[' and eb[0] in 'L[':
                return self.subtipe(ea, eb)
            return ea == eb
        lel, lengkap = self.leluhur(a)
        if b in lel:
            return True
        # Bukan subtipe terbukti bila rantai a lengkap sampai Object,
        # atau b dikenal dan seluruh leluhur a yang dikenal sudah
        # melewati titik di mana b masih mungkin muncul: cukup pakai
        # rantai lengkap, plus kasus b subtipe dari a (a induk b,
        # a != b) dengan rantai b lengkap.
        if lengkap:
            return False
        lel_b, lengkap_b = self.leluhur(b)
        if lengkap_b and a in lel_b:
            return False
        return None

    def lub(self, a, b):
        if a == b:
            return a
        if self.subtipe(a, b) is True:
            return b
        if self.subtipe(b, a) is True:
            return a
        # dua pengecualian bergabung tetap pengecualian
        if (self.subtipe(a, 'Ljava/lang/Throwable;') is True
                and self.subtipe(b, 'Ljava/lang/Throwable;') is True):
            lel_a, _ = self.leluhur(a)
            lel_b, _ = self.leluhur(b)
            bersama = lel_a & lel_b
            for calon in ('Ljava/lang/RuntimeException;',
                          'Ljava/lang/Exception;', 'Ljava/lang/Error;',
                          'Ljava/lang/Throwable;'):
                if calon in bersama:
                    return calon
            return 'Ljava/lang/Throwable;'
        lel_a, lengkap_a = self.leluhur(a)
        lel_b, lengkap_b = self.leluhur(b)
        bersama = (lel_a & lel_b) - {'Ljava/lang/Object;'}
        if bersama:
            # leluhur bersama terdalam yang dikenal
            for calon in sorted(bersama):
                if all(self.subtipe(calon, lain) is not False
                       for lain in bersama):
                    return calon
            return sorted(bersama)[0]
        if lengkap_a and lengkap_b:
            return 'Ljava/lang/Object;'
        # Satu rantai eksternal tidak dikenal: gabungannya mungkin
        # subtipe bersama yang tidak kita kenal, jadi jangan vonis
        # Object pasti (itu positif palsu, mis. View + LinearLayout
        # sebelum peta hierarki lengkap). Penanda '?' = referensi
        # tak-pasti; pemeriksaan subtipe atasnya tidak menolak.
        return '?Ljava/lang/Object;'

# ---------------------------------------------------------------- tipe
# Tipe register (tuple): ('U',) undefined, ('X',) conflict,
# ('Z',) konstanta nol, ('C',) konstanta int/float, ('CW',) konstanta
# long/double, ('I',) int dkk, ('F',) float, ('J',) long, ('D',) double,
# ('h',) paruh atas wide, ('R', deskriptor), ('N', deskriptor, pc)
# uninitialized hasil new-instance di pc itu / this konstruktor.
U, X, Z, C, CW = ('U',), ('X',), ('Z',), ('C',), ('CW',)
I, F, J, D, H = ('I',), ('F',), ('J',), ('D',), ('h',)

def tipe_deskriptor(t):
    if t in 'ZBCS I'.replace(' ', ''):
        return I
    if t == 'F':
        return F
    if t == 'J':
        return J
    if t == 'D':
        return D
    if t == 'V':
        return None
    return ('R', t)

def nama_tipe(t):
    if t == U:
        return 'Undefined'
    if t == X:
        return 'Conflict'
    if t == Z:
        return 'Zero/null'
    if t == C:
        return 'IntegerConstant'
    if t == CW:
        return 'WideConstant'
    if t == I:
        return 'Integer'
    if t == F:
        return 'Float'
    if t == J:
        return 'Long (Low Half)'
    if t == D:
        return 'Double (Low Half)'
    if t == H:
        return 'Wide (High Half)'
    if t[0] == 'R':
        return t[1].lstrip('?') + (' (tak-pasti)' if t[1].startswith('?') else '')
    if t[0] == 'N':
        return f'Uninitialized {t[1]}'
    return str(t)

def gabung(a, b, hier):
    if a == b:
        return a
    if a == X or b == X:
        return X
    if a == U or b == U:
        # Diisi di satu jalur saja: di jalur lain belum terinisialisasi.
        # ART menyebutnya Undefined/Conflict saat dipakai; dua-duanya
        # wajib ditolak, jadi gabungannya penanda buruk.
        return X
    if a == Z:
        return b if b in (I, F, J, D, C, CW) or b[0] == 'R' else X
    if b == Z:
        return a if a in (I, F, J, D, C, CW) or a[0] == 'R' else X
    if a == C and b in (I, F):
        return b
    if b == C and a in (I, F):
        return a
    if a == CW and b in (J, D):
        return b
    if b == CW and a in (J, D):
        return a
    if a[0] == 'R' and b[0] == 'R':
        if a[1].startswith('?') or b[1].startswith('?'):
            return ('R', '?Ljava/lang/Object;')
        return ('R', hier.lub(a[1], b[1]))
    return X

# ------------------------------------------------------------ instruksi
PANJANG = [1] * 256
for _ops, _n in (([0x02, 0x05, 0x08, 0x13, 0x15, 0x16, 0x19, 0x1a, 0x1c,
                   0x1f, 0x20, 0x22, 0x23, 0x29], 2),
                 ([0x03, 0x06, 0x09, 0x14, 0x17, 0x1b, 0x24, 0x25, 0x26,
                   0x2a, 0x2b, 0x2c], 3),
                 (range(0x2d, 0x3e), 2), (range(0x44, 0x6e), 2),
                 (range(0x6e, 0x79), 3), (range(0x90, 0xb0), 2),
                 (range(0xd0, 0xe3), 2)):
    for _o in _ops:
        PANJANG[_o] = _n
PANJANG[0x18] = 5

NAMA_OP = {
    0x27: 'throw', 0x38: 'if-eqz', 0x39: 'if-nez', 0x32: 'if-eq',
    0x33: 'if-ne', 0x1f: 'check-cast', 0x22: 'new-instance',
    0x7b: 'neg-int', 0x7c: 'not-int', 0x7d: 'neg-long', 0x7e: 'not-long',
    0x7f: 'neg-float', 0x80: 'neg-double', 0x81: 'int-to-long',
    0x82: 'int-to-float', 0x83: 'int-to-double', 0x84: 'long-to-int',
    0x85: 'long-to-float', 0x86: 'long-to-double', 0x87: 'float-to-int',
    0x88: 'float-to-long', 0x89: 'float-to-double', 0x8a: 'double-to-int',
    0x8b: 'double-to-long', 0x8c: 'double-to-float', 0x8d: 'int-to-byte',
    0x8e: 'int-to-char', 0x8f: 'int-to-short',
}
# opcode unary/konversi: (tipe sumber wajib, tipe hasil)
UNARY = {
    0x7b: (I, I), 0x7c: (I, I), 0x7d: (J, J), 0x7e: (J, J),
    0x7f: (F, F), 0x80: (D, D), 0x81: (I, J), 0x82: (I, F),
    0x83: (I, D), 0x84: (J, I), 0x85: (J, F), 0x86: (J, D),
    0x87: (F, I), 0x88: (F, J), 0x89: (F, D), 0x8a: (D, I),
    0x8b: (D, J), 0x8c: (D, F), 0x8d: (I, I), 0x8e: (I, I),
    0x8f: (I, I),
}

def daftar_insn(units):
    out, pc = [], 0
    while pc < len(units):
        u = units[pc]
        op = u & 0xff
        ln = PANJANG[op]
        if op == 0 and (u >> 8) in (1, 2, 3):
            k = u >> 8
            if pc + 1 >= len(units):
                raise GalatDex('payload terpotong')
            ln = (4 + units[pc + 1] * 2 if k == 1 else
                  2 + units[pc + 1] * 4 if k == 2 else
                  4 + ((units[pc + 2] | units[pc + 3] << 16)
                       * units[pc + 1] + 1) // 2)
        if pc + ln > len(units):
            raise GalatDex(f'instruksi terpotong di pc {pc}')
        out.append((pc, u, op, ln))
        pc += ln
    return out

def bisa_melempar(op):
    return (0x6e <= op <= 0x78          # invoke-*
            or 0x44 <= op <= 0x6d       # aget/aput/iget/iput/sget/sput
            or op in (0x1a, 0x1b, 0x1c, 0x1d, 0x1e, 0x1f, 0x21,
                      0x22, 0x23, 0x24, 0x25, 0x26, 0x27)
            or op in (0x93, 0x94, 0x9e, 0x9f,   # div/rem int/long
                      0xb3, 0xb4, 0xbe, 0xbf,   # div/rem 2addr
                      0xd3, 0xd4, 0xdb, 0xdc))  # div/rem lit

def s16(v):
    return v - 0x10000 if v >= 0x8000 else v

def s32(v):
    return v - 0x100000000 if v >= 0x80000000 else v

# ------------------------------------------------------------- analisis
class Analisis:
    def __init__(self, dex):
        self.dex = dex
        self.hier = Hierarki(dex)
        self.temuan = []          # (metode, pc, kelas, pesan)
        self._terlihat = set()

    def lapor(self, ms, pc, kelas, pesan):
        kunci = (ms, pc, kelas, pesan)
        if kunci not in self._terlihat:
            self._terlihat.add(kunci)
            self.temuan.append((ms, pc, kelas, pesan))

    def jalan(self):
        dex = self.dex
        for c in dex.classes:
            _sf, _inf, dm, vm = dex.class_members(c['classdata'])
            for idx, acc, codeoff in dm + vm:
                if codeoff:
                    self.metode(c, idx, acc, codeoff)
        return self.temuan

    def metode(self, kelas, idx, acc, codeoff):
        dex, hier = self.dex, self.hier
        m = dex.methods[idx]
        ms = mstr(m)
        code = dex.code(codeoff)
        units, regs = code['units'], code['regs']
        insns = daftar_insn(units)
        if not insns:
            return
        di_pc = {pc: (u, op, ln) for pc, u, op, ln in insns}
        urut = [pc for pc, _u, _op, _ln in insns]
        sebelum = {urut[i]: urut[i - 1] for i in range(1, len(urut))}

        # penerus normal + target cabang
        penerus = {}
        for pc, u, op, ln in insns:
            nxt, s = pc + ln, []
            if op == 0x28:
                s.append(pc + ((u >> 8) - 256 if (u >> 8) >= 128 else (u >> 8)))
            elif op == 0x29:
                s.append(pc + s16(units[pc + 1]))
            elif op == 0x2a:
                s.append(pc + s32(units[pc + 1] | units[pc + 2] << 16))
            elif 0x32 <= op <= 0x3d:
                s += [pc + s16(units[pc + 1]), nxt]
            elif op in (0x2b, 0x2c):
                poff = pc + s32(units[pc + 1] | units[pc + 2] << 16)
                if poff in di_pc:
                    size = units[poff + 1]
                    base = poff + 4 if op == 0x2b else poff + 2 + size * 4
                    for i in range(size):
                        s.append(pc + s32(units[base + 2 * i]
                                          | units[base + 2 * i + 1] << 16))
                s.append(nxt)
            elif op in (0x0e, 0x0f, 0x10, 0x11, 0x27):
                pass
            elif op == 0 and (u >> 8) in (1, 2, 3):
                pass
            elif nxt < len(units):
                s.append(nxt)
            penerus[pc] = [t for t in s if t in di_pc]

        # try/catch: pc -> daftar (pc penangkap, tipe tangkap|None)
        penangkap_di = {}
        tipe_penangkap = {}
        if code['tries']:
            p = codeoff + 16 + 2 * len(units) + (2 if len(units) % 2 else 0)
            hbase = p + 8 * code['tries']
            for i in range(code['tries']):
                st, cnt, hoff = struct.unpack_from('<IHH', dex.d, p + 8 * i)
                q = hbase + hoff
                sz, q = dex.sleb(q)
                pasangan = []
                for _k in range(abs(sz)):
                    t, q = dex.uleb(q)
                    a, q = dex.uleb(q)
                    pasangan.append((a, dex.types[t]))
                if sz <= 0:
                    a, q = dex.uleb(q)
                    pasangan.append((a, None))
                for a, t in pasangan:
                    if a in di_pc:
                        tipe_penangkap.setdefault(a, []).append(t)
                        for pc, _u, _op, _ln in insns:
                            if st <= pc < st + cnt:
                                penangkap_di.setdefault(pc, []).append(a)

        # state awal
        awal = [U] * regs
        pos = regs - code['ins']
        arg = []
        if not (acc & 0x8):
            if m[2] == '<init>':
                arg.append(('N', kelas['type'], -1))
            else:
                arg.append(('R', kelas['type']))
        arg += [tipe_deskriptor(t) for t in m[1][1]]
        for t in arg:
            if 0 <= pos < regs:
                awal[pos] = t
                if t in (J, D) and pos + 1 < regs:
                    awal[pos + 1] = H
            pos += 2 if t in (J, D) else 1

        masuk = {0: tuple(awal)}
        kerja = [0]
        putaran = 0
        while kerja:
            putaran += 1
            if putaran > 200000:
                raise GalatDex(f'analisis tidak konvergen: {ms}')
            pc = kerja.pop()
            st = list(masuk[pc])
            # Penangkap menerima state SEBELUM instruksi yang bisa
            # melempar. Instruksi yang tidak bisa melempar (const,
            # move, cabang, binop non-bagi) tidak menyumbang state:
            # kalau ikut, variabel yang diinisialisasi nol di awal
            # try akan tampak Undefined di penangkap padahal ART
            # meluluskannya (terbukti di DEX tambalan soft-fail).
            if bisa_melempar(di_pc[pc][1]):
                for h in penangkap_di.get(pc, ()):
                    self._gabung_ke(masuk, kerja, h, tuple(st))
            keluar = self.transfer(ms, kelas, m, code, pc, st,
                                   di_pc, sebelum, tipe_penangkap,
                                   lapor=False)
            for t in penerus[pc]:
                self._gabung_ke(masuk, kerja, t, keluar)
        # lintasan pelaporan dengan state masuk final
        for pc in urut:
            if pc in masuk:
                self.transfer(ms, kelas, m, code, pc, list(masuk[pc]),
                              di_pc, sebelum, tipe_penangkap, lapor=True)

    def _gabung_ke(self, masuk, kerja, pc, state):
        if pc in masuk:
            lama = masuk[pc]
            baru = tuple(gabung(a, b, self.hier) for a, b in zip(lama, state))
            if baru != lama:
                masuk[pc] = baru
                kerja.append(pc)
        else:
            masuk[pc] = state
            kerja.append(pc)

    # -- pemeriksaan operand -------------------------------------------
    def _cek(self, ms, pc, st, regs, r, mau, apa, lapor, kelas_cacat=None):
        """mau: 'I','F','J','D','R', deskriptor, atau 'ifz'."""
        if r >= regs or r < 0:
            if lapor:
                self.lapor(ms, pc, 'register-luar-regs',
                           f'v{r} di luar regs={regs} untuk {apa}')
            return None
        t = st[r]
        if not lapor:
            return t
        if t == U:
            self.lapor(ms, pc, kelas_cacat or 'belum-inisialisasi',
                       f'v{r} Undefined dipakai untuk {apa}')
            return t
        if t == X:
            self.lapor(ms, pc, kelas_cacat or 'conflict',
                       f'v{r} Conflict dipakai untuk {apa}')
            return t
        if t[0] == 'N':
            self.lapor(ms, pc, kelas_cacat or 'uninitialized',
                       f'v{r} {nama_tipe(t)} dipakai untuk {apa}')
            return t
        ok = True
        if mau == 'I':
            ok = t in (I, C, Z)
        elif mau == 'F':
            ok = t in (F, C, Z)
        elif mau == 'J':
            ok = t in (J, CW, Z)
        elif mau == 'D':
            ok = t in (D, CW, Z)
        elif mau == 'R':
            ok = t == Z or t[0] == 'R'
        elif mau == 'ifz':
            ok = t in (I, C, Z) or t[0] == 'R'
        elif isinstance(mau, str) and mau[0] in 'L[':
            if t == Z:
                ok = True
            elif t[0] == 'R' and t[1].startswith('?'):
                ok = True  # referensi tak-pasti: tidak terbukti salah
            elif t[0] == 'R':
                sub = self.hier.subtipe(t[1], mau)
                if sub is False:
                    self.lapor(ms, pc, kelas_cacat or 'bukan-subtipe',
                               f'v{r} bertipe {t[1]} bukan subtipe {mau} '
                               f'untuk {apa}')
                    return t
                ok = True
            else:
                ok = False
        if not ok:
            self.lapor(ms, pc, kelas_cacat or 'tipe-salah',
                       f'v{r} bertipe {nama_tipe(t)} tidak cocok untuk {apa}')
        return t

    def _cek_pindah(self, ms, pc, st, regs, src, op_dasar, nama,
                    lapor):
        """Kategori sumber keluarga move wajib presisi (eqfix2).

        move kategori1 (0x01) hanya int/float/konstanta/nol;
        atas paruh wide atau referensi ART menolaknya
        (Expected category1 register type not 'Double (Low
        Half)'; copy1 atas Precise Reference). move-wide
        (0x04) hanya long/double/konstanta-wide/nol.
        move-object (0x07) hanya referensi/nol.
        """
        if src >= regs or src < 0:
            self._cek(ms, pc, st, regs, src, 'I', nama, lapor)
            return
        t = st[src]
        if t in (U, X) or t[0] == 'N':
            self._cek(ms, pc, st, regs, src, 'I', nama, lapor)
            return
        if op_dasar == 0x07:
            self._cek(ms, pc, st, regs, src, 'R', nama, lapor)
            return
        if op_dasar == 0x01:
            sah = t in (I, F, C, Z)
            wajib = 'move-wide' if t in (J, D, CW, H) else 'move-object'
        else:
            sah = t in (J, D, CW, Z)
            wajib = 'move kategori1/move-object'
        if not sah and lapor:
            self.lapor(ms, pc, 'pindah-kategori-salah',
                       f'v{src} bertipe {nama_tipe(t)} disalin '
                       f'{nama}; verifier ART menolaknya, wajib '
                       f'{wajib}')

    def transfer(self, ms, kelas, m, code, pc, st, di_pc, sebelum,
                 tipe_penangkap, lapor):
        dex = self.dex
        units, regs = code['units'], code['regs']
        u, op, ln = di_pc[pc]
        A, B, AA = (u >> 8) & 0xf, (u >> 12) & 0xf, (u >> 8) & 0xff
        nama = NAMA_OP.get(op, f'opcode-0x{op:02x}')

        def cek(r, mau, apa, kelas_cacat=None):
            return self._cek(ms, pc, st, regs, r, mau, apa, lapor, kelas_cacat)

        def taruh(r, t):
            if r >= regs:
                if lapor:
                    self.lapor(ms, pc, 'register-luar-regs',
                               f'tujuan v{r} di luar regs={regs} ({nama})')
                return
            st[r] = t
            if t in (J, D, CW):
                if r + 1 < regs:
                    st[r + 1] = H
                elif lapor:
                    self.lapor(ms, pc, 'register-luar-regs',
                               f'wide v{r} di register terakhir')

        if op == 0x00:
            pass
        elif op in (0x01, 0x04, 0x07):            # move / move-wide / move-object
            self._cek_pindah(ms, pc, st, regs, B, op, nama, lapor)
            taruh(A, st[B] if B < regs else X)
        elif op in (0x02, 0x05, 0x08):
            src = units[pc + 1]
            self._cek_pindah(ms, pc, st, regs, src,
                             {0x02: 0x01, 0x05: 0x04, 0x08: 0x07}[op],
                             nama, lapor)
            taruh(AA, st[src] if src < regs else X)
        elif op in (0x03, 0x06, 0x09):
            dst, src = units[pc + 1], units[pc + 2]
            self._cek_pindah(ms, pc, st, regs, src,
                             {0x03: 0x01, 0x06: 0x04, 0x09: 0x07}[op],
                             nama, lapor)
            taruh(dst, st[src] if src < regs else X)
        elif op in (0x0a, 0x0b, 0x0c):            # move-result*
            t = C if op == 0x0a else CW if op == 0x0b else ('R', 'Ljava/lang/Object;')
            pp = sebelum.get(pc)
            if pp is not None:
                _pu, pop, _pln = di_pc[pp]
                if 0x6e <= pop <= 0x78:
                    rt = dex.methods[units[pp + 1]][1][0]
                    t = tipe_deskriptor(rt) or t
                elif pop == 0x24:
                    t = ('R', dex.types[units[pp + 1]])
            taruh(AA, t)
        elif op == 0x0d:                          # move-exception
            tipes = tipe_penangkap.get(pc) or [None]
            hasil = None
            for t in tipes:
                t = t or 'Ljava/lang/Throwable;'
                hasil = t if hasil is None else self.hier.lub(hasil, t)
            taruh(AA, ('R', hasil))
        elif op == 0x0e:
            pass
        elif op in (0x0f, 0x10, 0x11):            # return*
            mau = {0x0f: None, 0x10: None, 0x11: 'R'}[op]
            if mau:
                cek(AA, mau, 'return-object')
            elif AA < regs and lapor and st[AA] in (U, X) or \
                    (AA < regs and lapor and st[AA][0] == 'N'):
                cek(AA, 'I', 'return')
        elif op in (0x12, 0x13, 0x14, 0x15):      # const/4,/16,/32,high16
            if op == 0x12:
                v = B - 16 if B >= 8 else B
            elif op == 0x13:
                v = s16(units[pc + 1])
            elif op == 0x14:
                v = s32(units[pc + 1] | units[pc + 2] << 16)
            else:
                v = units[pc + 1]
            taruh(A if op == 0x12 else AA, Z if v == 0 else C)
        elif op in (0x16, 0x17, 0x18):            # const-wide*
            taruh(AA, CW)
        elif op == 0x19:                          # const-wide/high16
            taruh(AA, CW)
        elif op in (0x1a, 0x1b):                  # const-string*
            taruh(AA, ('R', 'Ljava/lang/String;'))
        elif op == 0x1c:                          # const-class
            taruh(AA, ('R', 'Ljava/lang/Class;'))
        elif op in (0x1d, 0x1e):                  # monitor-*
            cek(AA, 'R', nama)
        elif op == 0x1f:                          # check-cast
            t = dex.types[units[pc + 1]]
            cek(A, 'R', f'check-cast ke {t}')
            if A < regs and st[A] not in (U, X) and st[A][0] != 'N':
                st[A] = ('R', t)
        elif op == 0x20:                          # instance-of
            cek(B, 'R', 'instance-of')
            taruh(A, I)
        elif op == 0x21:                          # array-length
            cek(B, 'R', 'array-length')
            taruh(A, I)
        elif op == 0x22:                          # new-instance
            taruh(AA, ('N', dex.types[units[pc + 1]], pc))
        elif op == 0x23:                          # new-array
            cek(B, 'I', 'new-array ukuran')
            taruh(A, ('R', dex.types[units[pc + 1]]))
        elif op in (0x24, 0x25):                  # filled-new-array*
            t = dex.types[units[pc + 1]]
            unsur = t[1:] if t.startswith('[') else 'Ljava/lang/Object;'
            if op == 0x24:
                cnt = (u >> 8) & 0xf
                rlist = [units[pc + 2] & 0xf, (units[pc + 2] >> 4) & 0xf,
                         (units[pc + 2] >> 8) & 0xf,
                         (units[pc + 2] >> 12) & 0xf][:cnt]
            else:
                rlist = list(range(units[pc + 2], units[pc + 2] + AA))
            for r in rlist:
                self._cek_deskriptor(ms, pc, st, regs, r, unsur,
                                     'filled-new-array unsur', lapor)
        elif op == 0x26:                          # fill-array-data
            cek(AA, 'R', 'fill-array-data')
        elif op == 0x27:                          # throw
            cek(AA, 'Ljava/lang/Throwable;', 'throw',
                kelas_cacat='throw-bukan-throwable')
        elif op in (0x28, 0x29, 0x2a):
            pass
        elif op in (0x2b, 0x2c):                  # switch
            cek(AA, 'I', 'switch')
        elif 0x2d <= op <= 0x31:                  # cmp*
            mau = 'F' if op in (0x2d, 0x2e) else 'D' if op in (0x2f, 0x30) else 'J'
            cek(units[pc + 1] & 0xff, mau, 'cmp')
            cek((units[pc + 1] >> 8) & 0xff, mau, 'cmp')
            taruh(AA, I)
        elif 0x32 <= op <= 0x37:                  # if-eq..if-le (dua register)
            if op in (0x32, 0x33):
                ta = cek(A, 'ifz', nama, kelas_cacat='if-campuran')
                tb = cek(B, 'ifz', nama, kelas_cacat='if-campuran')
                if lapor and ta and tb and ta not in (U, X, Z) and tb not in (U, X, Z):
                    ka = 'R' if ta[0] == 'R' else ta
                    kb = 'R' if tb[0] == 'R' else tb
                    if ka != kb and not (ka == C and kb == I) and \
                            not (kb == C and ka == I):
                        self.lapor(ms, pc, 'if-campuran',
                                   f'{nama} membandingkan {nama_tipe(ta)} '
                                   f'dengan {nama_tipe(tb)}')
            else:
                cek(A, 'I', nama)
                cek(B, 'I', nama)
        elif 0x38 <= op <= 0x3d:                  # if-eqz..if-lez
            if op in (0x38, 0x39):
                cek(AA, 'ifz', nama, kelas_cacat='ifz-campuran')
            else:
                cek(AA, 'I', nama)
        elif 0x44 <= op <= 0x51:                  # aget*/aput*
            arr, ix = units[pc + 1] & 0xff, (units[pc + 1] >> 8) & 0xff
            tarr = cek(arr, 'R', 'array')
            cek(ix, 'I', 'indeks array')
            unsur = None
            if tarr and tarr[0] == 'R' and tarr[1].startswith('['):
                unsur = tarr[1][1:]
            varian = {0x44: None, 0x45: CW, 0x46: ('R', 'Ljava/lang/Object;'),
                      0x47: I, 0x48: I, 0x49: I, 0x4a: I}.get(op)
            if op <= 0x4a:                        # aget
                if unsur:
                    taruh(AA, tipe_deskriptor(unsur) or C)
                else:
                    taruh(AA, varian if varian is not None else C)
            else:                                 # aput
                if unsur:
                    self._cek_deskriptor(ms, pc, st, regs, AA, unsur,
                                         'aput nilai', lapor)
                elif op == 0x4d:
                    cek(AA, 'R', 'aput-object nilai')
                elif op == 0x4c:
                    if AA < regs and lapor and st[AA] not in (J, D, CW, Z, U, X):
                        cek(AA, 'J', 'aput-wide nilai')
                    elif AA < regs and lapor and st[AA] in (U, X):
                        cek(AA, 'J', 'aput-wide nilai')
                elif AA < regs and lapor and st[AA] in (U, X):
                    cek(AA, 'I', 'aput nilai')
        elif 0x52 <= op <= 0x5f:                  # iget*/iput*
            f = dex.fields[units[pc + 1]]
            if op <= 0x58:                        # iget: A nilai, B objek
                cek(B, f[0], f'iget {f[0]}->{f[2]}:{f[1]}',
                    kelas_cacat='iget-bukan-subtipe')
                taruh(A, tipe_deskriptor(f[1]) or C)
            else:                                 # iput: A nilai, B objek
                self._cek_deskriptor(ms, pc, st, regs, A, f[1],
                                     f'iput nilai {f[0]}->{f[2]}', lapor)
                cek(B, f[0], f'iput {f[0]}->{f[2]}:{f[1]}',
                    kelas_cacat='iget-bukan-subtipe')
        elif 0x60 <= op <= 0x6d:                  # sget*/sput*
            f = dex.fields[units[pc + 1]]
            if op <= 0x66:
                taruh(AA, tipe_deskriptor(f[1]) or C)
            else:
                self._cek_deskriptor(ms, pc, st, regs, AA, f[1],
                                     f'sput nilai {f[0]}->{f[2]}', lapor)
        elif 0x6e <= op <= 0x78:                  # invoke-*
            self._invoke(ms, pc, st, code, u, op, lapor)
        elif 0x7b <= op <= 0x8f:                  # unary / konversi
            sumber, hasil = UNARY[op]
            mau = {I: 'I', F: 'F', J: 'J', D: 'D'}[sumber]
            cek(B, mau, nama, kelas_cacat='konversi-bergeser')
            taruh(A, hasil)
        elif 0x90 <= op <= 0xaf:                  # binop
            mau, mau2 = self._tipe_binop(op)
            cek(units[pc + 1] & 0xff, mau, 'binop')
            cek((units[pc + 1] >> 8) & 0xff, mau2, 'binop')
            taruh(AA, {'I': I, 'F': F, 'J': J, 'D': D}[mau])
        elif 0xb0 <= op <= 0xcf:                  # binop/2addr
            mau, mau2 = self._tipe_binop(op - 0x20)
            cek(A, mau, 'binop/2addr')
            cek(B, mau2, 'binop/2addr')
            taruh(A, {'I': I, 'F': F, 'J': J, 'D': D}[mau])
        elif 0xd0 <= op <= 0xd7:                  # binop/lit16
            cek(B, 'I', 'binop/lit16')
            taruh(A, I)
        elif 0xd8 <= op <= 0xe2:                  # binop/lit8
            cek(units[pc + 1] & 0xff, 'I', 'binop/lit8')
            taruh(AA, I)
        elif op in (0xfa, 0xfb, 0xfc, 0xfd, 0xfe, 0xff):
            pass                                  # invoke-polymorphic/custom dsb: di luar fokus
        else:
            if lapor:
                self.lapor(ms, pc, 'opcode-tak-dikenal',
                           f'opcode 0x{op:02x} tidak dikenal gerbang')
        return tuple(st)

    @staticmethod
    def _tipe_binop(op):
        if 0x90 <= op <= 0x9a:
            return 'I', 'I'
        if 0x9b <= op <= 0xa5:
            return 'J', 'I' if op in (0xa3, 0xa4, 0xa5) else 'J'
        if 0xa6 <= op <= 0xaa:
            return 'F', 'F'
        return 'D', 'D'

    def _cek_deskriptor(self, ms, pc, st, regs, r, desk, apa, lapor):
        t = tipe_deskriptor(desk)
        if t in (I, F, J, D):
            self._cek(ms, pc, st, regs, r, {I: 'I', F: 'F', J: 'J', D: 'D'}[t],
                      apa, lapor)
        elif t is not None:
            self._cek(ms, pc, st, regs, r, desk, apa, lapor)

    def _invoke(self, ms, pc, st, code, u, op, lapor):
        dex, units, regs = self.dex, code['units'], code['regs']
        mm = dex.methods[units[pc + 1]]
        if op >= 0x74:
            rlist = list(range(units[pc + 2], units[pc + 2] + ((u >> 8) & 0xff)))
        else:
            cnt = (u >> 12) & 0xf
            rlist = [units[pc + 2] & 0xf, (units[pc + 2] >> 4) & 0xf,
                     (units[pc + 2] >> 8) & 0xf,
                     (units[pc + 2] >> 12) & 0xf][:cnt]
        ai = 0
        if op not in (0x71, 0x77):                # bukan invoke-static
            if rlist:
                r = rlist[0]
                t = st[r] if r < regs else None
                if mm[2] == '<init>' and t is not None and t[0] == 'N':
                    # konstruktor menginisialisasi semua alias token ini
                    for i in range(regs):
                        if st[i] == t:
                            st[i] = ('R', t[1])
                else:
                    self._cek(ms, pc, st, regs, r, mm[0],
                              f'penerima {mstr(mm)}', lapor)
            ai = 1
        for desk in mm[1][1]:
            if ai < len(rlist):
                self._cek_deskriptor(ms, pc, st, regs, rlist[ai], desk,
                                     f'argumen {mstr(mm)}', lapor)
            ai += 2 if desk in 'JD' else 1
        for r in rlist:
            if r >= regs and lapor:
                self.lapor(ms, pc, 'register-luar-regs',
                           f'v{r} di luar regs={regs} untuk invoke {mstr(mm)}')

# ----------------------------------------------------------------- utama
def muat(path):
    """Hasilkan (nama, bytes DEX) dari .dex atau semua classes*.dex .apk."""
    if path.lower().endswith('.apk'):
        with zipfile.ZipFile(path) as z:
            nama = sorted(n for n in z.namelist()
                          if n.startswith('classes') and n.endswith('.dex'))
            if not nama:
                raise GalatDex(f'{path}: tidak ada classes*.dex')
            return [(f'{path}!{n}', z.read(n)) for n in nama]
    with open(path, 'rb') as fh:
        return [(path, fh.read())]

def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    status = 0
    for path in argv[1:]:
        try:
            daftar = muat(path)
        except Exception as e:                    # gagal-tertutup
            print(f'DITOLAK {path}: tidak terbaca: {e}')
            status = 2
            continue
        for nama, data in daftar:
            try:
                dex = Dex(data, nama)
                temuan = Analisis(dex).jalan()
            except Exception as e:                # gagal-tertutup
                print(f'DITOLAK {nama}: analisis gagal: {e}')
                status = 2
                continue
            if temuan:
                if status == 0:
                    status = 1
                metode = sorted({t[0] for t in temuan})
                print(f'DITOLAK {nama}: {len(temuan)} temuan di '
                      f'{len(metode)} metode')
                per_metode = {}
                for t in sorted(temuan):
                    per_metode.setdefault(t[0], []).append(t)
                for ms in sorted(per_metode):
                    daftar_t = per_metode[ms]
                    for _ms, pc, kelas, pesan in daftar_t[:6]:
                        print(f'  [{kelas}] {ms} pc=0x{pc:x}: {pesan}')
                    if len(daftar_t) > 6:
                        print(f'  ... {len(daftar_t) - 6} temuan lanjutan '
                              f'di metode yang sama tidak ditampilkan')
            else:
                print(f'LULUS {nama}: 0 temuan soft-fail '
                      f'({len(dex.classes)} kelas)')
    return status

if __name__ == '__main__':
    sys.exit(main(sys.argv))
