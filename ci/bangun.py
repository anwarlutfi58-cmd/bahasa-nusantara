#!/usr/bin/env python3
"""Penjalan CI Nusantara tanpa Java/JDK/Gradle.

Tanpa --dua-tahap, sumber .nusantara disusun cermin
akhir F/G ci/susun_gabungan.py (benih Python CI).
Dengan --dua-tahap: tahap 1 benih cermin menyusun badan
gabungan akhir nusantara/penyusun/penyusun-umum5.nusantara
menjadi DEX penyusun Nusantara (--tahap1-saja berhenti di
sini, menulis DEX + .sha256); tahap 2 DEX penyusun itu
dijalankan simulator tahap 61 tertanam (pengganti ART di
CI) untuk menyusun aplikasi. --pakai-dex-penyusun melewati
tahap 1 memakai DEX tersimpan (sha pendamping + verifikator
DEX tetap diperiksa). Modul apk/axml/dex cermin, pembuka
PKCS#12, verifikator DEX, dan simulator61 terpangkas
ditanam di bawah (MODUL_TERTANAM, sha256 isi tercatat)
supaya pohon repo tetap 20 berkas.

Mode --uji: kunci uji tetap RSA 2048 bit di luar repo
(~/.pla-kunci-uji-tetap, atau folder env
PLA_KUNCI_UJI_TETAP) dipakai ulang supaya bangun uji
berikutnya bisa menimpa yang lama; bila belum ada,
dibuat openssl. Di CI folder itu tidak menetap, jadi
kunci uji CI hanya cadangan. APK diverifikasi blok v2
penuh sebelum ditulis. Program galat yang ditolak
penyusun atau pemeriksaan kepala keluar dengan tepat
satu baris "Ditolak: <pesan Indonesia>" di stderr dan
kode keluar 1, tanpa traceback dan tanpa APK keluaran;
galat sungguhan lain (misalnya berkas sumber hilang)
tetap terang apa adanya.
Mode --rilis-atau-uji (jalan mundur CI Rabu): empat
secret lengkap -> persis --rilis (kunci bersama + gerbang
sidik resmi) dan nama keluaran TIDAK boleh berakhiran
-uji.apk; tidak ada secret sama sekali -> persis --uji
(kunci uji RSA 2048 bit) dan nama keluaran WAJIB
berakhiran -uji.apk supaya tidak menyamar jadi rilis
kunci bersama; secret sebagian -> gagal terang menyebut
nama yang kurang saja (nilai tidak pernah dicetak).
Mode --rilis: empat secret kunci bersama hanya dari env
(PLA_KEYSTORE_BASE64, PLA_KEYSTORE_PASSWORD, PLA_KEY_ALIAS,
PLA_KEY_PASSWORD; nilai tidak dicetak). Base64 menjadi
PKCS#12 di tmp chmod 700/berkas 600, dibuka pembuka tertanam
(alias tepat satu, MAC, kata sandi kunci boleh beda dari
keystore, SPKI cocok), gerbang sidik sertifikat SHA-256
wajib sidik resmi PLA (env PLA_SIDIK_SERTIFIKAT_WAJIB hanya
menggantinya untuk uji lokal dan dicatat terang), tanda
lewat DER nama netral, verifikasi APK v2+sidik blok, baru
APK ditulis atomik. Tmp kunci selalu di-shred. Gagal terang
tanpa APK keluaran baru.
Kepala sumber menang di cermin, jadi --nama-versi/--kode-versi
rumus CI ditimpakan ke salinan sumber di memori, tepat sekali.
"""
import argparse, base64, hashlib, io, os, re, struct, subprocess, sys
import tempfile, time, types, zipfile, zlib
sys.dont_write_bytecode = True
DASAR = os.path.dirname(os.path.abspath(__file__))
AKAR = os.path.dirname(DASAR)
PENYUSUN_NUSANTARA = os.path.join(
    AKAR, "nusantara/penyusun/penyusun-umum5.nusantara")
ENTRI_APK = ["AndroidManifest.xml", "classes.dex",
             "resources.arsc", "res/drawable/ic_launcher.xml"]
SIDIK_RESMI = ("3CF4FFF173AF5E17D9F318F3B871E056"
               "227BA1CABA543FEF25E7A351E113C28F")
NAMA_SECRET = ("PLA_KEYSTORE_BASE64", "PLA_KEYSTORE_PASSWORD",
               "PLA_KEY_ALIAS", "PLA_KEY_PASSWORD")
MODUL_TERTANAM = {
    "apk": ("768798410067bdd40a58389a665a49da902b43fb7fad324030887a7e6720e09d",
        "c-pmC?{eG55&w>-*kPs}Ac7#0mK>LfIzz{4q>(MNR?-i3JeUJ<Bu@YV^zPtD`ILv~6ZT2Edw2Lta^mSsF%m)G_V4d@_jWm%Ojf+u@;y_qT-`y+3aEI&ij;w7#TFk`hO6*-j%!jtQRb275h+Vq&UWz6+ZCkTP^L8lp#=QO9z_Cmq3aA-m5Yqw%bYzk=_#Iaxnl)ez_LhXDbjbW5F4&^^t8{xPej3GV9Z$OOewCSls`q@%GzX2!o@vm6j`l>vHC%53#Mzy;bFbwdrsC$uJ*$7cUo6!adDx_TCRD-tkP&*?l01Etu7Q_*HY-`iw!pt)CH?Dh4MtP4HjOKml*-k!I7eeN>mvk!xNs@dweB%rb|Re6A%WI(32<uJvVfDE$ba5T;dBP-w9n8TLfA{RqE2noxwZt+G4E5mU#)=3ViJopd{}=O9*Sk1FZs<?SyPLA?KQ9-hoLes?3FgI!8Ak<G_ApIUKkbgkH|_8VG85CQ@YVkQd|wS=2fgqIXh@4Q{dyJ=!;>rATUx0{02St%j^r=pshVU0tljIJ~q-S%zAYnrXa&5`|bG(H@t#BFCNHlTNQw18;u#5JF~z)qBMMVRd(FUy}X}LaWAVybljcSlxa9@YM`H&!Q`MxLKahuU<y*21#X^*0||_7&*D9QZWqs)!U_KU{H06C}PZiOGeg@7|>;g2s$(HSz+K6nn@PHJ6;&DQ7PJ8;ARNoqJ-JQeT}dYU6Vl?QK}5E7|_MD#og0fRzl(Oe}4ZrthwBa0uUO97gATXWasqZY(t;~=9)kWkvEx4Jh87zsbR;|E*DAjsI;utx_SDIR=nFc@$0wm@8W;V;Ton--^`|edG*a~=`G*>7^4p{0XK^gGDOT!OlQ*<-p_YGe^}nftM@;>zyEQ0j|;Qu{1U!4H_!7@zJd5RQN_3g6^l(6#dbR=s$-iDm}Gz#8cdZ0y;f)%1-{{eJ;Ns*gf=1-e`JqL!X+fnnn&a%F=v=y`1aboWm2+dKQId}_zxF0rGx@EI5Y)|pluDZ_RvKHaf00RCE~@pOu0X)_2&H5BxtGDa*ZSeWQ1Q|%*nR^{){O7&0Q_2$xS5AdEr}|J279utrDGs3rHwRa#L||Zz;07jN%op*a(bT2`$4l_~*XWbp|h{_(2M-H$f1<pWw1(YGoou4o$kmrWM!WVa<Fuw8grKQAUy5@O;};_Yp6ZZI&>RnG!ybW3sF%1{o%A&oj%sV#T9LMORL(fE|;y0+Xz+0yajBbz_p}C5BFFN^*voQ*6)ejcm6u<*+qL)aUQvWHTtL*gEqk-`(6yLI*<Fst(|n0XJP|2=FgY)9C~=<iJE1!DmD10~wR=Zg1$iy}flhr<c<gm#?p;A<U=d`PG!}_U~yv3kUodoS_K>iqG*k7aaDX@ihpJ*yobstV86ClBWwOn{r>`iFL)?tv~bWtn+8+(?CGu-<SDxz}ovWSrQyE-ZFb_*2Zlq87HqjeNVXSTtz>vhcBmB*26~qpcIC^N-<op`(jK8!huC7$J!w|_AiAAV$~QJy2qB&80%_tdxpm@qntM1wjNz!{?K+ZpXUqAQ97+`cajR*zu4|2G##Ke)VeLsotn1SxrUFQ+A{14u$9;q8(K0w3a(L#av$;9vnRjX<Qe{t4xwOJt$G@f<s->k7@=ol#!myjLz^R3VMmer?lg_mj^SbGA7nY@IJ=slf?=7U2q()MdA;1~3PigYrDBUcu^$Y!_LOeYdBslaJoKigoyyWAdMw3py4I5BK&Q^b7Gkpti@t%!)e~9Zs)Q4Q(T2ynk8PrmLlLbpeML!N!XYtnVtAaOerp<kp7&Cw-<QTXbGU{vriL+ARVKm%{7uxE=5f%gba`-tb4*T07tI`~W-u4v$WiNhhi&c&IX+n$!1-T?^TenzHQcT_#a5ce1!{b-GmRQE%pF@zDZ+LXXo}Dm^jn@i4!<7^4|Z5<17P7=mGKzic!$FT9_n@RNVDG2ks|7<WNg&L-DK2n%nXIKt`|qKD0Jz9>8K1W121iy8AzIp>8Utb=h_JPI6~7F&7<mqPk}coYuK}<Y@<yB+C=upR`y{|9P6t4`Ph&AfnHjsXoyEM8TNZE`%&i3#8Y}&yN6lxDLBP|dFs~safYUxiu{q$jW=YJCH_C4H%Ma#U^5pYXnoR?CJqYpkfXEx4@gI)Cunl;UgS(r<+ujxIdn|+r+~)V?!9C6RmGLrD4NFUw+_nLVyk!OmE;@o#8a$*|Eh6n;ZSZI*8zpt((f%1{A7l$1otk(ZrT}x<EG<t-8`jwnX_yG_a#o96^)Qiiv95f%XD3&HscF&E;h~`jWp*Pg_zwKiq!3q4*T!TLDER1!{joAZffnf+h?s}^Qtxter&3e?cEwZB;^(U&t4irN8yijqw1ar;%WH3;eP)iUovq&Rl)1LTxW1OpE%ELp-FI%`JW0RF^;RCoB53HK@VY;$r^I^tZjG)C65FK-hTmrdp{Z"),
    "axml": ("7abcbc806977bf100908c5900b4eac441bb988740ae9f79a0c02025535755476",
        "c-o~|dsE{`4*%buqRUfv6(7cVz|Ll2GF1V>!Y*W{AZ*<hN2NM(lNdW~mmf3a9#!`t?i1c8IZ54q#fD|(vb6(rOKM3i{iIe*)BG%C7I+C8OE(TZ_nJ%ZQ6wo_cv8fyGyd!KmBm~hdrXFbV;Gu_rJl=uwh@~JUvjolYz(MbD*S}G9xw%b!^WR~J!V@jSBC2mDaZ9STL_tEzB)#3`4Nl4G?XhYS(3({T*2RAV6#Z1+(@#`0+ez2mfMVf<w2MGYcFPT26CC?8(4OMv$B=RB#Ry6T3H7NutZ4L12aGpk5iBFDDZrqcx(;-1aOetW=SU5G)uTldCZN{#4OF$J{$nNz(Q6ga4N|3dEl}C{`)`7lOCFtaP@DR8INJ$g4Sp|I|&oE@jxs%W(|aL1>(S)=V83zDV!l!o}YnMV0`AMS<G%ka=Ol>kDknZ-g%7qMtlupKj|)bA`Bo3vv?_H+ejqN+B$-3;Zf;I*F%?h>`6#3v03J4F|7I`0xfL=U8a{35oB?;20tBF{m<@Z=ljEBhPHvnU;|uXfEQ9P60CzaZNn9!JzUy&r#$YG3v9TYrwoj=9K$qC!`nn*oRWFV)G%)D#?znY)A99qKAxW4e7ZbiBWAACG&<^bljT}$c;awnwzCX3T^{+}SR`G&W*WvjHVrpn%qqc=YsfU!k#fH4McfDd^B{$*a)5oqpKo3NHxVaZC|U2h*N6WGKlXus$y2x$H}o^O85U(p3If1Msn|q31>TNc>)uSpXV(*F<5B=dm=18aUOLx@InmaFi~ufRPcoOUfg7T0CDOLTd&lfCjKwMrGwI%n_=~45H>ddFr=Rfj{`=wKVSo68m1mPASL6=6ad?`>POBueJdY;~JGipIYdTJ6JW2(3VGvR#zGJmqeBy3S)hiQA%TnnB@lG)gF26jRk7qZRCwDWr?0*;xK4!odA~26~`+B{;tu`R5MRol^uZw34B;i)}`aQh|8CE*ABpCEgHNh9PbsD-A*@ON`eS2CvdeG0gcdxBN^JAexHK?itxm~T7QWC-i+s3~rx+&)%r2s^DaWU=D5kVLz$b%@OWxVDyFC}PC#DcF-mQGaG`DHS_yq%w1UO^U)r<R?gS%jIb01@~(k5Z6|Fin_lx{wyPTe&oun=FnAcxeaWRf8o@5Y)G6EzbIffEDCCc5rAx*nQ<s-U0!Ya6|<d2*He!lt|v+JqZHNKiy1zzWH=FJ)7T7ZhpHwoy<SXE<aB`s>EJ~%g|>CoEV@PB-lP!u<;UfzGEQe{A&FBcsicK&)N89em40$o|e&97)1V8pZuaW0?_kwz_(Df{3^jf6GZD!ic=m0)y+e_8H9i#MF^<RQ12~6Da8_E_)OqcRY=N6ro-d#3Fzul206(RqBQ1}ox?H>mT^ehRd$E@?pp95U6(tMKzb(@n=lpEB1!lPDnLmxC`giR0vI@X1{^GMP@P>+K)R<oHp~5CxgUw8$Ah~>?H+31P|&NeoK1ecg)0Ki1EU_OwA%0GtCK0*=<WDwe4#c5hGDqkk<BA6pCCTwS^7BaQ0=mg=ydN<m$DB)KkTVR{KNukuB5<CI`>5LU>VIF<YND1N+|pIkqsev)E|Eak>}^Yl`El(aHm#$=eqbZFUgg9hrctb4cKgCR4U*Hotak+U9`*6KBR3e04i~;Qx9-E>G~l+J7k<nlVY=0|DiA=vtAp4z&#cS*+Io<C-D*v>z#c?VzEE5!>UU<s+c<w<VVN+aB*>I+N|AJeaIfkv<k1|XOFDkV+-?d5Gp47i>5J*Wx$h!>HbvrrOIRE-#NfWI-hr-b$PVPo5VjI-NKC6{X>1j12hFB0|0<<D?}wE#3n4Oh=OP#+>>Dn7*!Q;R5PKnagPiSARj$hQN?O9s11il(0RJlN?E(%*brRN8CsJl3ji;*?u7mo<yBX#Ycc#H0i8#Rs_qi79%;+Np~R@p+9o0MLWaIu74F~=y-{}tIE|R=tJTxYyoa-1Bx$yXFVj|atW${~5l7#_2PTlIY&2peB)uYu5T@q8Wwy-7Md0?9V5!_5Qd-qmq_CJ{_q`k1Sgqg=G4FXC^KGX*Gl1sIug5#8LE)Q+u995WhWPRr#F)i1thzf0O4cA8r8z<_p?m6>fUWz(ohu{-_eMJajA9$C{rCF|VOkdJcG=*qQj{iEJGoY~K$3z;Bj<=!@v0`m{BVgMfUn)OwOP-mnxo5C{uv-z9s*dkFqG;cvW@cdQ8Ckb3O%_4oOtfDMfdfLmqmAC0X<q)$V$VM2W>E2gKDBGk@}C&nyPc(26JqEKpRBA3e!d4;`?B(UI)8@`;OhhgIGTlbVG^nROPc{XgINhq;@iYW0tJ-w;V_(F*cn~Y&e#vd%SRTJ@Xn~FCQch^rreb+uMn+7xJh9)@8xRRvy|dHdIx<;v+)FIU1@_n{cLDa!CI_2vpF#Z&SCSK6VSV+Qu7k^%Xlb-uK@(?4UAIEj+e*G<;+Id6Tsl^l94MW<M3OolJ#`!2dC4a<o@jT}##fujol^DPD1MQ5C5sRa9>W+InGmp&q>|>a8VAmlSpKPVsEYsC3*fiYgT<yKSZE8)~zbL0olv5PV(<l_Fd&PEIgCWMa1$dRyCSH`s?168gHS3>G95+j*6&=Q+Fviv;<$7C_|?Qsv20&5OAjV}1t~yqFhnv*)0&N2y>{@}9;CI_=@99`Cl@m9~bqi`@l0DCv=LuQjSPIaaP_wSZX7`^nF!U??fvv&x=FjX;`hzjih%m3PX!y6x?PlUmQc)P8o~vR*1ZioMy=zf^?}s9sd7yQPY*eorpoU6>CQI}!Iqnj@8-W9vVC0na9z`Os<2X`VIexA>As)wbDpdZ0w&`tyw^M}tH4yPDUG4h~zmaXJIfFL+l<AUWrd%K)$(3N*a=Z~!G@wW<TeG)?_}qscgtLL-o3!B<rs`xh4y)aPpQ7>OX0OPt`7fJ-=#<p=6^!PV0(oNBQs4p%YXs0lQ_qH*9$tb79mGpOIk1rdOYgp!^@2eJ^ph@Uu4|Fbnqxr}&mjtYAmQmJLqA<Z0ir7UI2(iU}yGXf>#YUKrpI9uodAuZGw9XwHEIFhK{20!t=?n199i-XBodZ5P~eeA6|HJ^iy9?{WE&*Y69MRBU7$9fT7a{{9MfXDcS2f!bgemGEHnoz)iVv5z%^J^T$CHQ@a6K&OaF`q=zg`r?4zgy*J2>w}|3DvXd5pekhP0_{?amuP?$;e}>%v>lPwIHi>NU)qIW!~;Mm8sw5bT+w}PG<UP0)py+S(k)qf8QpiIe9c&65(x}^Rw}6Jiq;YdTJ``5Qnf`H+4Rzkbn1u^o~v_6G4Kn1Z+aCQ_5Fhu>;*zZJuqj`mn5u0Wa{;pqr$Zc%VriY8sh4vsKiW1j)Jtbg6}`5A|ADY+^yA*)E*{0M|GKu&3sYLg)H$ziF)ou${_5tc}5aJGUaM2vC+(d}l)71)iSlwrZ)q&nP{Tqw|i`I-|*#srSW8w+)$v+#N?#(zX;yqAk86v73FHO-Z`L`Otc-iODC^{YNi=Bt+F(=}HS)eDaDNMee9$93{cI9$!w)*7D!HkGcwQEn*eM+iy_fMY4u=xp3!dd^bJ4nB07;j=O8szcCRyyD_10|1BY5)@y_LeSx7W_6w}-Ut2ZusOgfIzJ$3izkGRU3CFs78Yr%w6hM{3Rc%;bpBZ;7M>VdhC;cDT7;lF"),
    "dex": ("3bff449a8f6be508c59007e8cc5d0db3e1cd07c268e742a16fe63ec40a8fb840",
        "c-qZ8{g2zmvA^rDSjcEW_INx==QxH^1#s#F@pI!EwF4AT1YsrZop=%{fgi4~ZvOW-A4_s~xztHX(f1CCPvY*(&d&GDE^jy-zE@ebPYSV8`A!z%_4oe}8<{5}JM2ZUR(YCa;{9W}J!GQF%4#Q$DtoMoDiiOjLT07RWf%_zKdJ0K*;QpCilZu$y9AIW;_i^AvLvLrD$+!}$~O5S*$jehSssh&%}sHr^0kU3Kabak^k#Ed7dPueu5NNzF-g_UMt#0!RN-{6Q%AX%VmzLR)nln5QOcFti=xbv?Ea=qj_T%^AIif`sx~r%f6K#0iBjcNUX{^cqwbO{0orzIFN+8^TgvuxCRVVAT<icQ79W$1+=*1Bawn6)u_{XVAdblvp6+FmeIvFqdz83#wJsz0R&4jlDiZ&Kf0>OMXaN6a@Ido$y;bX7QKjP5X0P(=+X*dAQ}Ew=`10Y$SJz{~n+5*9$r2dZ$|LYUFA{l#Df`1t?t#3ldZ<LTt8#cY9*zDWzB?4tMoxo9PB`@*XiWAym?@8Y7SbLTgn9S4@==Qak)PzvKYsdaJa`9SFnj>PO7RG@L?KftHc3euQz0OH1KRg872g4Mg>1EAP^fH^01JXfW77HqJ_p8y-w3T?AQI&Bs@j#XST<m3BX3tK1GeqeD%pxnwXeiR5r3+OglSqO1=2*+#Dn2*I7rgtAunrb)L&Uh^*5BzVDRzPyZ5h_Z{EHB{_O`b6Qj>R=%2v=6$Q4aR^!RbAWJ~ppnC#-KvycDXhzy6^ISd#Ar1U<o9vbNm{*D?;t$S&sRS?n2n&4uLo>z?zx{S5zHXi+cl@};&@LIvBXDvP5YB%Cu9u^*nWpxIdI~7C#&cCxc}5f#0Z$I~wu}FRZS!Jc22v1U2jG87MuXtbN1-_6;umWJ_|rmxu^^ZU@*m*G84_TYrB!+NGAPxq(941%{&d)YBUBsl^T!{qUy4G3>6Th+Hwmaccph|(!MmUTDjp<Q(&+PFMvOK_MLx-QFcGl@pLPevBXHq%yXd_D;*f6wnh~0e=0RYyk3HfF78?HYc|H0Cs2CdRRYU%n=sU$)oEG*%o&=@+|633WP!aJW3{TE}+0I6p-~JGuvWREmJ$NYc9sqxTPwow6Gk(!HH4qVaxw1l6`T~4Q8Cxjy(2O}Bt85Kx2SX4(Ah}+tVI+n{mFI_hS%T{>ilMy$6k37;17Cfwf>8vXEejZH7>S9av-neGNeK(G`-&@Y(d%6>{Pss!is9zTG!a)~vIys+MF-qv+4saULJABXPaF>SbGd<e5q6n<8k8U{m=n$iBHIHnX9+wVzc4LI!yv=(=~>JV#m$YF0OmCW_(J?d$pE9nwU$c=Jmqp36l#AL)oDNmQ7#gcL_|XF3I)$l$7b&inKC5wjOR>6@Sq^2SneQz$$b)uIe$-OQ9&?^<9N|>3RjA0ArLD4wuf+Wbe-_a9-y^ggnrvYL?aB*Z)YWT1@sFDev7{$<EaGhMQ0;AMM5DooO*kTPY+ePm)m8o?vnx%tL6c1xcSCnjXFAlHio`$8;SK{C0(u(+0F{E1Lui%I<4Q%rLW$JjZ?M0JN(vEBFpQKz(G=3QkCQgjLbm0T7AI%Od%h-g9Jzf@}F`ai4~@Zz!glAWVr;x0PWt%W5{`v0j-@2$%>uNH=>!2$&>z6sI-!Tbj*Mb*d8{^wJg`$C1j?UTh@8u2)023*K)rPV|%MeHjd*ja8UDwVK9)GwgC;l!L+PAY(<b{nAEP7fEc&mgd$BKp=6b=V_cnVqZMF4JInBBW7_asz4$GLL-<hE7Q;M-)95}T?^S*#GRZcm>e@T71ug4Lx_OYwN9i#Ds!W#5M^b-4ggJ8x?!s#hy?Y}vV1$03?GzkxVUqL2I~_OEPQ`ETw02iC&-lt(Wz$#h7-?)i+v=x_)7R>Aql0g&^jJ{=<E!|PG>EAZ>I9DGm|s<8wT)T#-a{=1kw2lbiR~0o86L1!-J_mI)(AVPlQFMylbzmUfk|Z?)}v`t5QA0c8s4mp1E!zqHvp`ypYsu@YGGUT7{P*wA?oQ}>+sY7vySTk#QWFLht*GSu%6EQplPI9^ocNP*U)dQu4?LCK!T#mzzK7-2k%H7%sfN2DzbxiwT88-XR!7Ts6jRHr39XAmrSNMVI!$<_7Tg?hI5V%2HcE>->71jC&%)TyI61%;V`E3u4B$=ncZmRl9;5IWZ@Voew}M*G5Zq(lXMNyl7qP@>kZ_i8jYQPc5u*iV?zlBq>}tGA%_GMGST5MemEpq@PJ=w6=Q{dc4%xqO`-9i*>hPP_bR9nhFw`1I@Fumbwp?J3TF3HiddY{j@WpOLF@8M&crwc4J>+iGH|Qj8h;-zLZ}Hw{q|Ak+5D)Tr!!@K>|suALcP(~N^&{sL#!`BRm>ny=^Z>N<UTWk0hU>iF2x_p$GwU_eEj?0-hN;E%#~bAQQWKY`mlOX>oUGf2B&oKX&JQ}uNfD3w%*kynq>0oN!5w%)v*Gm#}uZYurXt%ZL4jN1Z(11&7&u9HuG$Z#E=%78L^*0NK<1+L?>oC!tx1>C)$i-BFS<LD(&Ru%6^V{$@GbZaH6wPzai`Cjy<<F-NZ6$reVz1W3*{c&}w=o%+Uec(e?Fp6ZTb6ZJ+`%@(dVlqXxEwk!GImjnurcWgD;$d8sx*AFoi?A7@aZtTte>Q*ma&-N{dZoOaDGfGFWENF*rmKt__P9N>d4k>Ri29n@(>AN@FPQD06y)Xd9;pID9lOKFf=_LGX!fzSpOiep!0>%<BKZrAIH=xuoMz@=@jp%<RY0)FP5`48PFya)$g);4(=^R|t^%ui!qe%{saUycUzj{VGIRKJ?UU~M}Skh_<G8}Dq#z(EL5w`SxTKH|EXo$ojXM$-+;sxLtr>kyH~93)ch3D`IB^016wQ=6#o(^Xs}a@3+x*>vg=d<tHrN9w&s2SDQsfY?i=^T}e-W6RB+zNChX(|#H2?8Fdqom1#TIlC;0+PXx4>~uP~qT;^8GT9X3DA7k5#TAr&R+9rH#CeadIh=gpLdCi$b~*%bDr>~gNVJi!{#<7wex1_W@VdWdo&R^5rPn#7SiG_G^$O<KYK30cqHc-Dul{;ZJ62yvfX|B#LZsY8=Pmy{NNLCI<St_Ec?{Gi%M{NNjA4FuIT8AZK+Wx=!7T^8GysCRFO@dSaO}p^wJaX=%5q5uMJ?*#aA=O;u`vRL+)4qX=4N)8P&1UA5ZhksSY9`6n>t^r(<cCeoylBfvTf&LFBel9qe{yj)v7A(W(&8NbQ))p>y&^_4%TY9wJl1`21X%|C;Us@rk&xv2E)~T;Nx-$+P~$i3f+_N<Do$A<iLwExr+>F@}BpqP<cHUThb=F*qHsZ(Y~5CeI`z(bPm8K8te|m0kSi5sk-&%Uaue$?3E68ceRb8@1EH#u%?ma@gxW8N<0^T;={9U+Gyb*(hVdHPCp7t=PU$lAT5Fx;guLqJSd#}h;fjmw@6x~SK_4y2Rk<lN5k5gi?R=e-4#IDFG+`HHohxyYi+|ULdbp@#yx;$&8DIGg5t97-1DJIR4Zm$m3z4h?F^a60w*ul-le7Vim1Ym4t${=<O7vyE)Kqr(13|Qi09paOd46AQif(`@*0=b)ndC%qSh#5ezg(?3>!_pV5y?LvW13&4QBqD6$6(*OkL|6D4tVMKY(!&VQ^x{rU096$msKAG@3+xX4Mnw?Ok=@FtrFB9@7CCx43l$#C<-)qqg#O#bB3#jx4wWafHF=w07}sS6&butzo=~b1407Q9mhj!h-@Gb!KB;m}He2oQvY5PUx!ud=cQ!Z-y+erXAWzRZlm0`!UlMgHADt$QEwn#3L+yw5kt70e6)KV-}HDJjn7RCMjmy%tGQAlgdjz7E6;X_(YgLA?7Y$<4+KU6hvf1`6+bJSOzd2jmD9^Y*a60EAe;DML{bi@tl0R`m4|69mPGf>iC__FwIw;%n&7@8+hh8^;)-Ab9-g(+2}lJ`qRCNZQNNh2s=wly+niR!p|GD47$kKxvyY8<x2}*Jmxfgn}JM?p5tjbw&(qz&9pk%<eMmA@20HDK9Mzx`UUk&fU{MF*vh;rYUx0RgHfCAsp4&bCB*$6Xo<HGwwx_WzL~=}Sar&Xme2$0y?C(14o>Waz}tR({DE*inf8{HHM8)F+GvFT5505STND1Y#Xr{wx3-l1fHkYEb4b@<ml6KQcR$E%PfO9jTRSBrrM)x~_JUdasBdtNLb{exU;H=^xMl)V9ro_cx!|${YXJSiUH&UM2B-Q0EgPbGyW!JPf70$-`+xHz1}~dFpv}LR8h^tCGXfc|Y<eniOek=Wuv&;PqTpmaX+lxxO^Mnw9*QX(6N2&)N*1)I$T94&6I;w%6_*AWo%5VLTJkM5Z_m6gNPl_*$P?&)Lu%yg$de+Sf3|jEy3}B~AZ0RT*k(;;Zqv-@%WT@zsb?Ff(w+w7L~qZZbM?^`c1tYXy6GgtrCiq6I4;%S4vs#}u~nz;PU(U<;8^GJNA&8%6A`6QD@YVluNl<sZh!B#RW3?8{RxTH#`QD;dj)2kOLxyQ7TtZ=$)={<@1k|DZ1y|oX-{M$>r^%L2UZq@5veo@*ERe7e!i6r&p!{hriZU1o(E$3`+HReZ3>LnIl4%6+k@~7PPPF!o~Oo*jFZz_=VzWzgyGphR&{YH99AEp>-PNSVV$U)vX1U<F1HkHS6^x<x}ojy3O(xIyNILt{-d8oZ_GJg<)2h{7o|R*>MD9Y(Q=c16}b?ORK$#0y}rGZZH*$gWBEk5>V${BT<kqIHTC<D8z_KwTPXDH9`>pBl<tXk@)VUpg;tN+x&b>H(T>LGAR^D$xW6msw8p*Qo~9l(x+AM4?ghP#dK%o3-3|8we--t$r6Z?_?FE0)m9f>jHh}QrA@TM~%sHW9b{ax4tg6;Dv)gVfTq~_w?Yb|Y5slBIp5}dIH~I}v_)L6|WyMP{(fHaCS^iYq%T<L{NT$;<d<k-6oQpgYM|>R>7A@tjZcX8&AWe!`G_`{6gxa8OYKgCMUeo)W+#ci{&?qRF4nC3nwR>r_ZSylBbWB^btW#GsEyx;c*N<YcxomLa7e+j5V07=X1L=(8RV)J;D1^p(vSu_KMZ37(oD;;lZ<h5?VR5L>5d=PV_Lcbt`yK2ibK|5`DfqR8XUQ0&YhZ*&H5F<;F;c+OwN#5K41bqa^b}Ftw$sQ)9k#SLbm+8jsonJKsWT(}*0?`;*Mrnp+NjUJWTV@!?B<d=gGR)kpaiGhihh+lf>42{U63kMz&Hsy8BxQo^S<{PNP3$fAR^Dt(AIj3Ymt5O8lexE+&=&6#n&%ws1ZrR|MN`jlWga!!%*Zlo--rZX&_JBIt}2BR;NL<1Gnbbr?$QTLXN?02%j1LdVqXEuRE1=J!(zBIP)zE2oSmng0c?r)n7;K#%OCW{1%JfUM@NFWISGX;yDhr*J$s~xGSOL&tAuK(Z{%z6aJ>-!?SL1{=WAkdUrMO^gG}5Y*drrxu(^Bt+fAS(sNI4$;FFt?Z@SwC%HOzTM!L=O|^F6bN0pY*vlP4@zkcgDv=s*692b%#Rt|bk&Cu<s(E&SruhO(k481^x2W!_(hHO4g3?<M3+Mfb4luc0^G|t17qzS-8`gKCce1l+y`rNXu6?VEGZNx3`QOG-x9+ydV_JV($NX9}qSv)EFrl^ryn}r{o=k5in3?K7jS?4IIS%+Gd_CoMGF^mWyh-j=VZNHz{Kc9X{pplg;u+uV#0DM{Fum#D{2>*GgqPDXQPB0$^$MNWn9L=@!T$nxdpHm"),
    "pkcs12_der": ("da65df732850eafaf187ddfa2569cd28c80b32308cf09bc87a0dfa897b07a51b",
        "c-qZ<`&Z*e*5L2_6<X)yJ963>OR|k|hwL$6GJM^kSs<C2!#Ell3sC#{Niv~lCi}PVebiGALuYosvpo}IOLcGEcip;GDm5C7t9Uux&LijQ!|Ba8p6|@JtNX;6#%UHUBWJtHw{vF`uRceMXyu$<IG5WjTIEq1wfFWuM(}0m#Pcjqqj@-s)Ar_zlf_xWX!aS?Q@qL(Cy&!;_2^8KMdZu@a1Zdz65Zc4o<+_qN)x*4h`aHZEMKRw1DCey*B&%app!*BO`aGgi}I}#Es`i}0el*-BIoaGpgYSJ&Srj}dH&y>r)c#h+FQmefL=xnV)Qiw2J>VV&4I=&a+dKjSpa%M+ID_g&$f%bWR;*a9=B<fD3RSq0Qv~fUy#9B0=?fyt7r~aX35^^=obEWx&Ptk%hQYf(~I_U=1il<1nvgIy}f<sXTo*<7ia$mXSB^pTK7>N&u*fJ7%$@A)AcHc8`%N=IEfzj9LEK5z_%9hH@JC9*V|b<`yejf$7v2<n$A0rU7Ad{Ie<K*NxYgZzFbDj_&sw5ByNb$4X8ZHND9A2pOYylY!l@qC4dBqg{s~eH|TN(JtYqbNK%*!<4y8y8vsZ2V-Y1N46RQR6`9y9iKbD4!g6QH6F||8&r!1tviSv6g{VQ<KaEaFO0$?`U1cQhd;u-z(5qC<hqH6%=1-%2@4)xF2Y#=A5DdBpJ<osdJcHQ)o<9NJgR2v0=mXp=xnEDCmh%`rMhnYi*)s0e_v`rqf1f3DFtY{Gd1A|ftZ5M~9k7J-%La6LhUCtYSv*gZ4RFI;K#vuC44tc!@r^I20)dalHwS0%Uw|Lir+$mv0ognmgJ_r9dtG4G0|;vAi{|^DKcK(e4*cmhkx$?pJMkR%r?cLHfP(hTwsR(F%#vjcrjt3#Z3=dO^(B8=uSiJfuXEHfTy}xFmLth)IYb|Jqa5)Qc+AbsM<)Q-O}c&tDWqUIzePX<c;k8j!UQPh1Sw-f%eU!vC4CZ2aJ`71oMn`uiKUNQ07Y~VZraYzbMVL&nIm~Q5C|kjo5=ZaBK0G%f|<vQ?Q~17N}<n;69dz}pi?tQE#lumw||dU&%?hvt~3HkOUqGL7VF1m3xGdIGdr4btRp^ZA|6_VFoU*pf`%ullah)SkLxtam&j&I#U50P)EiobsWKumCs#-7eh)p&wj?Doa{xWI4c;x$oPjkzaS&Gh1Dxb|wuNSo<Ox?%#=($B0Lv*L#3XYFtv6R6F7~m1mZ;zmL)r$IKX~bNj+*bm{J_JUN(7r2*nfOX7BC21f{=i~_&$wuK@c=s0lC0#oFjceO_qbvrAnA=Q?mpZ-ewScK-O&0SqyT<;Z4{PNZ?_;K!eSf8{O}od;hdt&z!?f2kcyU1B;4p^gEsRx;aNw9D4S%r!<~PoDl7(hXmrt;)~<b%~0H&p$D!KkZPmR*h`k1b(#ZJ+0z10$)C&UUVdL^@*9kh;#>B#&4F6^YdZypxsS7KZ*T7&VrAz1h<bO&FZb~#Pu8pE5VQbZ8c~y3{J@mE*%uH=4ns{0+7*qG2WPbgq;!if;XfG7vRL5d=78xNXTR_dIN5A72V8#T94NgMTQLnR7M8LLnaDO3B!FOUw+o0+;2NO1t%w5Du;n~tUsm@m2rG*%_tr*1B3zz+(F6;qV-R2)2DYd6W1MHnKVs37YWG``KM|pPqvbTxchg4G0nKxd8YTYAFo`%8*sVLiJtd2n@BiR*Y$%fcI$x6u9Xrcp<zmB@)9>|yezVk;dv5;*9vQpS#@}8#ord$BLQw{wZugH>i@geL4~uQ~<l3+x9FnIi+W-%%wcF%YF&U8a>1Ld!>r}HuhE$R`;7a4=`q>ikP86mcuzR@tM;pQoITrZuHj)l$JFm6_aTWYqS%ffV(R`iKFKG}-21%XWAz6A1Llg_}0U#jZ1EUDR$z((bXVC-15*Q{C)o;;aUPgkDD;)Tel?_#}CesBZU7y!r9^5UW5V~NWZ>P&VjbqVa%Sj$rFs6ht3O75xO}BAVNcA2@pinrVtK}(Ok_M=&(e0l&>u^YAFuvqC7%ifIBufXzX~?M|79;3?n)jDDyTD{IS#B{mqtVmZXN1QGtMw{=NixiA|ITIt0ej={WW&v)6%64289jsfV+>cpn;OmI9CY1O8bmrn#7>S3Uy^jaLSJ?pS06{=r>pTLBq8C+#btx#bRR9&=wo*hvL!_a4toFON(nS*EI0l&4z^i(FilnmvPDZ=TdV=8eWwU&-kd1gVWENv5K&t7V3vFf#$v-9(fNe$(4D`P+#K3Q_ZaDAu!0MJ2|s;k+GfQj%zf+?qj$p^Egc*!ms_6Ikp3VS+itcir%~#?B%$|u4w)txuwg#3eR7n9g(*@CWsBl(OJ`U#o`jUEv>>;B4)bU^jbNlcz647WynW+*OjeJWkU(!Z55p)56TZbzW(hPKVWyJ#Hh(XZJ%r_~M<kJ$f6WpAhja*Lxf`H7$wk&;cHia*M#lHg2Fj)})Iu2IN8@)HXG}n?4Y=CgZe}p=bIk_La`c2005XbWV>EAr1G<(H?u6_nIQ^5-yN@=Y?KoU-^UXG=7+{+xBuUBY*uZ->{^j!Lj~_|a$K)Y7%n1PgxZkm&wkyJR%cSa-+m2s0FeRQfcccic(x#LUaoA?tykE~^=YJfV<K#ERY%ar;{c~j4DQ9&MBQO_lzpZ283*0&M0Hh1E%rVCZH!zEagkCxnn1W#GVa74X%njh@r|{3$pDsWC)%h3yI=vo`Zsm{L>z^-ATP4SFI%~)ro0UT*kMR#P?wWh%#L;SYzkn$bG~*U{0TWV5m%v|{k&SLH+aAp1uBF3Nq+^^l-ataRU2wNym@U?M7KR`Mw~<GW7!83!{6o3)6S_A=Xb@!>0_r>rU6_PDfH`5Q0vfj*ZfY0_HfY0rK$}y&!?=vapJRlxFEb8Io9K(~6{7(4*etuz-9%kl&~yQ8ZO=~C`1<$ocje0do5gGoCDKwTut0<bG1Xq&vXd&dwP*u|Gjkb*k#ADwEf5~tor7#qPZZtQ>Yt)1gjFu$G@6ARg*y_~tVn}k6A7}8JAxmx(|3;Ve9s+YQ`sqa7blNg(AhxD79Fy-u<adTm>4MW-hViq7w??B8U9Lia08NqJlUUq$>YM5QXm%e96KKUj3AY&=%~;N0tq$5UI#|__`F>%$V$}R!}EgBJD_aQ3<S`nF;>b%U)O>u_%ZRdiD1CP>QT%!RPmGf%g8Hqip%%Fq*r<SAzd#+ltt!h4u^L46A<1sc{Fe+=D7g}=S3C|D|$i3E3_>eROlQXZW+_SCyPG~D{8tN5?pfV3bF<6NkzzWjP}mH<N8W--;?HujVdtv9~R17L#54Tsq=!O3b&i4e_(nd9K@XSN;i+@Pf2RJIX4xNo5d>HSi%$&Vnc9@QFOgdW+7&yG8ULV$(J}Hq62mMWR~JGMVQ8v(z8z&XBfqWg2=0mjdpyME6@=B@cvzA;v5_}-A>DqKfi@v>{cr(u*j&0+3J)gE7;H*PPBo^hAw~k{(I-J3FDnRl^QYATAW`^OTMW|lTndy*-_Ibh^0g5kfMEWBCvuygd}vxvW>RUZtxr`%TxEINxZ!fZ$yGL2yn{yF;3sE8NW_57nir=AAugN9YIOK?`_Zohtv!vaPjQ;JOXEsgyoQvR!{}fEt2GohnP2={B(7br;r^N#|PbEdlqBL<u<nY!@k$wpT;<lr}1VH-N%gz(=7oFY=FvCW45!#T+TbbasI^RI0<)pa_YD^Da1;%Sa-ncuUYqXZsI(NHhVIupC#MRiSr!K^K~k#_u&2y$qS~%Dw~9s*p8O5AX#a%ti#8La2_oZ7u<X*1T9kt?HM6j57tm)chIz^acJw_usr%Zzd}4#m$72xx)J)0*K~eG&3PwHGU)Sjii^UyDJVMJP(e?fAAXRdU&X*5;#54$rt6n50wa?l4Swr12$@JU6MnDXG!yTO)iY!mJYK_W2<A;d(~sw_|LdSBDs4GHW`Jgi)BOlC)V3*xgzV9lLqhW=opjm5mTuwg*@H%gg%1eck60Xrv9sm)y>3ONO*APN+JGJjUQ&+TwbFiqlOXE4Tw0^cW@ABOO>^0`))}dTvVdo+KJ*x8F;xd#4|r@jLCfhD^G~!R7s*4DAOMQJc;Sa19CrXCD_?C&bJAUc1;}vgW@L5!K(-Qt2(W``EshM|ftdT+SX$0Ak`}LEl9}T4710^g5$N6X1o^U}2Q+K(U9iva=H$~~S`PgQPevavKA<2A2D=wtpMJU|GG00$3JkUM*`?0`etI4J^y#xppD+?=Q9*+fycqQHvww=8X9PH+>)o@7^cLtcq>_G^u2-|jrSF2V6$%5#b-qZ0r#TwUNn1b`bc3GJkhvAF5sbz+r9^OrrnAC)goR6MFu*EIJ#+5nE*awTYj@Htx@o6n5QD~1>CCG++yeEv(A7JLFNTuxc)3B2s4vXM60jF<(zIRoTjIOqzXJG<ly`@}?!3ta?1<C_s6aZaIU%e}{~QC*pG;cj@1XFzGnq_`K!J(G-1))bTu4*c-9_PaqO%yhqY)zO(i85K99Hwm-Dl*7DEQ3KpS4^;+}5}_r(AHAnua6?u5h|o&t3dzsdlPv^&yUCxF|YbFV@TbW%Om84xQ|78sPv5ivNyoOgNxsl)M3=y98+?YC*Bzfr{TbB=hd%4kgl^6b-@a8wNtgZ5T<4iUL<?Is0BQ_TM}u5Bc@_H>3uCZl@=huV^z;A;Rlh5sX<dBxdUen-FjHO$faf1$4o}z%ZeM#$Ba-Wfq+4a##CIRTD+jG_2|yXEd8#ueU4QOJT+3yWEg9%dJY>HVt*MS3><Mc{yD#w#!wv_Z9NM*pS^RISkb|iV*hLaA)4^pvYXE&VasJj@QL(!?@_-MX&klw95kW5hy5N3gF^Vv$=yJuZp6hDuTLygdneiAfR#=MSi7>f(nw3{s=|gDvG?F6a|$Oc~wFR{s2iwRTOmvMJ2C(#iQR~y??}$-|odC4)a{f^x0R#B2QP&#y3MJkEZbgkk7Zy`Nh?Z)9vpE?Y$80g%?*SkshQCJqVLs%*bG<_hGE};2LHiaH$V}dhoXkw=moA;g;XA20#yQLreJ6gTGy96+o*15%{P8${+ghrw4z#aI0%02%wb@w>?ZVpw%I?ID-Emeg^@j!*C0(!6mrTgFijbg6~4302=ww$ir41C6|3{jY%fl3gDIxw|oyx3$9xT`gjFeb)i)NtpZF?;hG264ks+FbCMS3VgqIZsYQm6a%2v<K;T2hgRqDb@D#g3^eCY|3kwB=f<s}U5K(YQZ;wg$Yy`*=a)I0-N2ru8>jxEqy27*(^@h4axdbI?p@e!KOA7^xk|X7_9iZ;fCeRMhKENg{eFdZm)Xx#C3e|&Z^Ls*CV-yxjM5p@95PkMZN&^DtPwWwi0v3#(P*cbh{q3?$QS8{A`a57YkZF{QZJcz)XKkXQ(3aHSJ~K`xeWd>e76wul(jYh^Gw_%L)#nk@i5Q3`CY3tv6URVh0jKb<fiQhxK%@wk$Px36*3c&=Ou=|0N+s^AQ;&Rkx93!Qx)q@WRl><?J<ARX7KWX^R2wC1B1FX4>Ax}(arjYk@JT&gp$AV$mjD8xAT~f>>L4K2Yyvo<`5cd=vW3F2d!J>DG9ddnwBeC=lmRk_5rah8W1Ud^>$09uJ{Uqk8x}lq-Dgdq#whS&dtdPR<M?KLO`J*(EBwFuqJX|ZNa~Oz)fEoLZF(%W0m;i_<D<YrX4FAZFs&V>Q(?cp!efAW93)u$(%4uf2s2=qK0^z?K{yVif`lG+%%JlAfR!L^o5Q6rPf~w}h(#&_F<-kQSniW8OtkOH?j#33!S)CXcN_4XE;S?HR(M2f&9?B9o*^dzC)#L%_ZW*W;R30HJr)1NP%Jp(5GrKFc4<(Hj3{PV07r^h0nRdzYznHnf+5}Qp@e3x`)0uEX~vbx4A8!msBpG`<)chhSd*s&BS6KaKq`(g2>TL!%CSozlFT0JF~S5Fg40xcE$Q1O8GCYM^2pj8rENj6rzw`vLhHMur6Eb_DV=pCz3BOdJ@u4@c9c$dH0)Z`3L3hSSzj~3-F1{X45X)dJtawt;;sma3dNymi^8S7jvRz2Nl`v4q+lrOP$~IH>9wykE}0eaMB1AbEwsRolye{p%8U)sb2q-^RL~Hp0HlI|R*!a=LlswqnzhMvR3wldaHR7M?dzP!uw!&Bt+Di#oB}0a?oG<n6Rfk^`h;j;1}H;2T_u-+VpGS(o{q7G8F!Qgs<<dkmWNEwS25nuEc?G_L<MG3hEXwK4rG`i9WZEL!wp&z5seXo^^SI3U+|zb8)&DHW*~xur$Uc#o{qF09V&V)Gdu<=P$(nxJj47I#X8`5%4h|3hBF2#a`m)P_{w$<6{7>g+kF`d0!;!it17XZI9+b@C`))Xu*GvTta-xRFQg{|YFA`<kryj{2vgqv;qn(=aQPQZD|vMhYvu-em}c_!4J?a$&Ds@~S)AbpP%6Y)1!K9=t}4dI$0&kAUHGh`F8mnLvkJ$i7z)dU1T1$1v>ch(;_OOnb!<5^+T>5DfHzF%#4jxKch31A7Z$fudp$@kKj;if%kiF8tnTeqhkKHrUs`mq`k^Hgf}YvXv$sM6rLtOU2#1OB2Z(E?q=DAmZ`$jZ+o`EHqcSU1D69Qq!MR=o3}z|d;!4YZo}>xZdsnpNt}G1aE&PMmS`7A3?x=`lrHC<P9xXT9)Fz0Ki>}9*@M1*=IaIanc(JABsm@+aX>w2~(uiF?pdryAs-^3LTKdj+P9n4toEKK_u||Vh72y9t%P~y^?vi@d^+I`(>p91&0RVVX@pePWi7UQ=x(PMs=y%CPREn@*<-8N+B`pX`8A5J&5ldi(Knb_BACjnPJf^`hE}#OX{x8visC|$TwDYwv6h*~A?cgy?uyU2aFhtpR!CYzCCXI1vHU?Ly2tv)K)la<oL;X}@ri$71sV^&Ln}myI*XO4&KkX0NxN7HzR~H~`mI2S8IxlA!^j{8X_3fO#pVC5}N8iuR@bd)6u$M7?_o?Mrq+|d?R}ZOmcSLJ=9lf4+M0ZbVo$qi=Ykr5c92iJ=pH}=1sRd3P;U2Z?)1qRR)&~1T(SR^^`TL3LpWsK-+9TXYL`9D%Iw#5pbp3>|ch9M%>c3A*m|beuCu#@u*&+A=-94l$0rhdhZO$b;FK>>CiUDzPLcJZ*l@5KLQ=22|!zYZgW&m_DhrI4doDZm<9`Sj`E2IQ@MD(AsbUG6LggGZHht#4+FsIZf<%cgLmN~UKr~c1QB|Oc)UJj{;Q<9uV5(<c-6Y6cuw6LV8eQ+k>&*)x2y^W~<fciNhDtxA&FrLt7hcKRvl>E2_NxMUI_UO~6&vWLEWPZdH5%#05f~P(^^m)#U&qU`b!xQ!+))Di?934vd4oi#R&sam$?v!x#>8{5#AL<3}@j$|lNoHqbvB-_|6U}3~a?X-xEl|rtx;s+x4|=@fO}$YIpFWScXU5JtBEEX8qn_fQ{g-;^l7x<k{xha!te56JUSX&2W7YpDQ_D;B)I*<P2uqJ;NqA35@;<>Ic@loa?O6ZR`kY!E(v^UyJ7O9MJ|OxBihiFYe?qjKFeJ4&Kh;|cc%MLzsPIW%Jq3S65)Rm_NQyoBJZCAgwm7cv6_)>4>7VeO5f}cE-n`I1)O!<72=bI8BHNqtzcJen!H<cGBa+{UdiL473C5$Ayk#O#@uSBS5>*50VZ^?`F^BF3tiKbzLn2V|>zsXyXg=X6LNFcbxyN@2;|c4MqqyS#l=weq`)7FKd`#Cz9C<jpu>Et4?<@VWw0Qg=&JWptsJ9WsiHREZ(tE!!a<!akl85m_JkOH{D@*s}4p@<@!!OS-C+qmgaxqyq5E$4ALkG<lhWy--SE~>##3&i1Y4pW~ZpG!hp(Y4d%II6wCJ%ET2!iXBZh;G7$Br0{@7#sh<N+BHe>HlLyMH)q$_JQinGC(dt(^x4&VcV@+D1Fn<W?iI?Y9o3;<y9OzQ#M))JCMmoktmeJ}`+iul@)0Q@O9j^AD*B?pP@7S}5?0eA0UJuMU3&yw;K-wD2*vonWFWzB2@5cZ1Ttn?CNek&{$N2GbC8Kd&$6sXTqLaw=Evj@2_BJ?DgkwX{(SBxLu2>E@d{0gS~?px;+IL073wM60|8_d>nuU`!rPEGwo?VrLVsL^l>mo-g8tA#1lIOV<7BjZIiYD5*ZZqc!t_%u-s~?lp_e=mtn-POI(-t+<y~p!cy^2QBe`r*}R$30<HK$MoBfrAF^pQh}@n&0;gUVNv1NP!R|!JV`}|sqkv3@G7am{Q`co*o=8Hsqkv3@C6keNkza^bZV&RR8m1(8Jfjr%#)&`h5}De5J(DqrXZ-KfOfH=MN!49Fx`b&3~lLIM%fe0F==OFv>H0s7(@1toey{LjklNggGt+dj<RS)f{=bNsUV|L<ARr65C!cBrSF0$NKz=M3?X++G{lDZ7d>P3i#|y^<Wpm0?Mi>Aha84#cN$Mi)jnd@@Mo(!SG(01o4KFC^fHwGJ4bAQgn^@Cl+pzuXxxI&&lB1m^_hMM(~$)~J-UkL4dI$i6g@G4=hXl^#vX2@h@7F+twrot5mkB!jQai+8n}XS1W==Kv%I~9pp`Nf@g{;PJD$+Ah*sjM6h4B0Lb;Xa;9c=(lXyS{#A`IBt)AxkYJ+8H9W=rZHq7HivH=W06#&W|t@0VIeQ#3Cj#l_#_JwqC<JEA2J&Rhw3b_BySy^OA{)hmTL0QL^(19iYvuQuDK=_CID>-JXQSN?v?|zO~Nv1}*<eAOc8pO<}j2n#xK@6QJ&JJeqUw|Jze!y7Rc7BS%s+S^)(4!j8X1!R8;}Gc4cFhMK-*adlMnJex3=Kfvs5q>`*kCF5kz#DE-n6VYW8--@$9U4t6e1l8e)xv{se5X(Et7>2v;mCbgC2qSi;Op#6@(6~huIZdGmEWVC30OFe~Qv=2ALz8M#C;1Rx-A`q-Jj;)|3TrBaPB|rY+FK`Q3kmy3!C=QLL-pK)sXGJFh?VyOU=1=4);;7<&ClQv!5`gGqD8^B7g~z&WOnhp*)UspkKG@*wv9h%^e80)F1uY4LKpW6uU@RZ5BOJEMK2Twck?tpwXvm35c{$3-16<s-I3=i96SfuGoF78a|LXVNXR2Kv4Dg)oSTFg}q*f!3P+?ig0eBMLRn<5Vj3wK1h`6wl&myx8JAG<hzs{aH^*h(|G*BJ)8N8uF?hUgf5G#HKioL;#(njAmglk6&^e%r`KS{})lRX~7pD<R8h#CFqu<*x2=}c|e?2A-*uKn?t|ir20uad5W4mybtADeyl(Iba57*j;}9Ac!C8Fa9%rTdtLbO+kPL<v&fzzPaJ5{@Y`O$J?M7YUfb(n%PutQidMeg-Pz8Q?Rx#4?R?QL80^Luh;}{Cm+d^bOwGKY*FAzCJ#4d_^`OD;%r2h%XL4HrI4rVUYB4CYTWWJuX0_DD>y-H{H}Whdfrrb{Por@3@yA*oymqhck!<KZ!5Y*cNFP72-DVp9Imw^!IKa_r=J|t@B)>lG?uPWskloH(0E04M@FD(k3xQw}!w_<Ma=IHqw~WC5Dg?cHru|oe`?Y-UgzZ^;|8&*^xL0WH2@|n9Q$W9i-{X_crPCnye{ft1`}|n9s^H-Fi(e?U)x$>!;NeHGsU7yDEX9Sf541~zK7>`ui(fSo3DkQdOh7Oq!Ss30<Lgjeg7O(kY>a;$swe34H4s)$Uo`*;!yALTou*btHjhCU=D>DSqY_#$1r6MM7=uf5L#2d@h$qDv2_9?63@C;f5^T11p)_&6(za{14Se0d8Zo$M?s!m3pKnQ>WEY-{Zbvua#qIcdbc1Wgy$<~|_5$G%kRcxOLmM&pZ@GXkZs1oNr<H%mRv`2P91rmHPTW#3r2{ho9UgG}?F<tn*^~9$K3|i>;fyIH^@h{s#??RVBNO%Y;$d=Ffhj&p$SvFPs`y+!p6$y={?W02f{6L-A><Q}T|5*n#1kW7K06EPJgJs}61M=Q(Xu7EC}qU*U<@_mHILPGae@EPKk}WEw%=?+4~};%B8-2G;Uzc*iK<C$t>)<N7Bnr+wrsEB-!$pX_AGgfvpmEj8L8=WeN)Jr?&rGYOm8`m{8KgIS)UBFg>>rC<)gNSrSmE5Bf2WoB+DGn^h6S7my8ND^Nfotv`F$?I*x~1(WAK7z=HFd&ATC%D2NcI8c!M_LP=qaZd16m!}xZm&Q$Wk+*c*au3YGX)K_t_HRKc3sQ~wxy;D@blSE1-8fQutPD_w}h`p5`bgbzss=#X{;E_@JsNmc@;R!U*biQ|<3ulqkVY(YWPmD+0(`^m<`e}#|66EjCb^ERgD<$Rg3m8RVw(?v)9LV0yCBD5Y;-5-5E^?L+75vu0(E2?t@qrT+o>xR6sEH5tplis_60`9@xiVkTIe^!dH}8h(1RwQG_2My{MXPXw4iV>g(AMh*v*1>d#)!`^ep+74@TB#J1P`O83FpoDfBihZJRJ+c(cxO^;2b(atXZ{6jCW{}*ssA}T;mlCs>6N|0WO)e9RBJ}FaT-PSZw0eQp#hb2q+e)XsQHZNkCn7=#bo;Fwo>&-Lb@D4viXC&&j2Tc;t8|I=2O;F_&ak;0fsv%p0fYbYG>Ss&gS!iH?rWDGxd3Nj^f>dS~2b3S*~lnAHDUnbP6zyDV>qApMf@b-!Ag)PH%mF*Lv<!n7QDAQJKU_{~B!5(utH11w64mj+}Ihl@PP*1KNufZ{}G(l^hSqH~S1$UJDN5I76n6%KC7qC(Br#ugNgwLt&eqz_<5R9LSFI3_}^8v#cfre&R>s@T}Lx<0qnP%Oy_Ooh|04ACk4ccSTJN72@*2G$sYI2FnEsX~@$i@Bu<q5{+}cmkm|UEJidPlq*Ox;W@~gC@>_%xy4qhOpQr`pfwG<|6zs4o@y_aSG)1J41R9(DUI7JqbM+;>_&#;t~$bja}4{JfY1@bB%RL$VS!s4aV~23|DFL9Odzc_{+uWVSQk~v;o47IN8`<(Q)bYEm6!P8K{%-AshbDI8UE|m+|ULJl*CrHKc=ORr7-O->Y>YUMf=STX?cnnit-WvIK~Ef)zfh#Hw@~45DSIq0)l2yqd}@v8Ajm(do&A2tL&5tni(x-*wd{=Nq2u7S2@sH^OFlAh@ZCoYv8HmGRRajKo22G#s_ceN-LRh@J-Hgb*%%trjk$#&O*O6(-5Rti)a5<{3OXyf7RF7^7rRl2~N{qCV2_TtP2t8|$GV?dU$Xy1P>_Mj~viav0IRwD@N)oD^(Ca;L4NB6uph5wqhRmQ%1E8IWr2r#J$O9tt)jc(OB^@{u*q6b=hRkxcl?r}<m*D@8=|N5WVJWdWK93<0)kP6TN@m!q{k63F65O|Qwb%oRMHE7T7`HJPCImfYnPbym4*naYk$W!=i={{=g&CSEL{sqppb^mcsf+}vJYT>e-foQO72n}l;1=HOEkihUW1#jB0<znby9Wu+G7*<Ve5j6@V3<PqtYoV5!$d{;?%4r@&3Yl>Y1e58tLE^D^H1Fo&=h*eIUFx@m?uC)JccEAyE2W9Q;26A2(sGtZYe-@HSTOUEYk9AV4ntHt>`sT4hGD<FLjSf*%4v=`~E5aOi^A%AJ(O1N{qPza^#;Ha<Np+rDH}z2ZXgPS^BW=T~nsT%%f~;S+&QB*h7F!3CLQTUun7PmxkKwZhfFD3GWv`)myEe%R+4^cfl<$1^o#XSon92(&egu9^+@U5LZt^zKS5&tfyM31d%g(XOS0NG2k42DK9i!Tg(=vUV;|*lybCBP0rSp~{meI>HULN~BeEbmi(~Cd5+??q@Ft#{I_kHV332WW2rA}4|EM+>Rtis5QzFjCaT4R6B1`)ZD?F}2(b{+y|?#$-6Z)W$HSjyGFVKE^r%>Lw0?AK<&_63Cy^G2O9+G7zNo?27Z+AEr<vCtvb>G3J^uUOuwEgjVAvfC(DYI!3_X%nn{*qQkvhk_=HJ3GXDa$ssj87jYPgY2>vp)n!dvr>r)aru8tTw3ML|9-=Ct5?)pb<5^PZQUw5;Z_iV79!Xz!?%064ZzgokZn|@{-B-8`gVP&blx%ER~AK@#q-e_Z_T1e-GWP%hQtCbuObWw6Zw_)zwK6(*hQr@WW`Kf+Nj=d=D6Qx%|_Mw0#zHt%d9H*Gs)M0R=+9kS-meb#B3A(Qw1SNC&Fl(KY=P9V$<+-W$1&h?$9U#eZAlPDo|B!;h|jjS6Fm_8&pi%Rqi!_cNfkB17R_lN>&eR;mMkFHY4#{WLO4rgfZ!*@ybL|TTb3ZMJU)J?3E0uR>pFGx`q?Vx^B<Nwy{=6=1}bYEu}BrkDQ02_@ChZM$jA<r?oOawIuVk^>JGl&1P}fRr~O&!<N2p52F=h;$F=xD|ma*e|<q-hZhhZ#w7Sd&1KNHovwtWRFoqG_v<BSDh@>(xYW|>DZgz6Z9u&P*l<q!J*Kijqf{o-?=}_h4NSKg7-jh_I@}YzV;F;&)Hzp3tlbvo)`o(1v0QH+tNaVUhZyL~*XxC|T;rPwhxA@z^)6b{F3(uod#^48O!lk;?!T(+I^0<)2<=h<u5x@urNAB@%W1cPQ?Du5r%2<-he^PW=||0|wQGCC@ZT(7&?=GGUh`TK^)){AR=?UcQ15a%`MR~&eXcg$bjc^s^01U5){+dzs3oo1VVc!@*JU5CyLoko4FzX7yLbUOqQ!SiI=uP11_8cO?lZnZM8C)o-_0u*%Bqu}3W_Uck2Q&oc+q>^X6>`lE$-ATXT67QNL#51q!`zKy}BLmY}^-(KaBqxo{WC1Y=yfWX#=2Wd-JF3Pd}fH-v;D2)b8@zR~rYihtc^sJpFWeJHEWVc@?T}cJY^9=cuyvQQP+w3+LAt<IA&;f5o+~ab0t@r!GW)i(fX2<UYw=nOB)FhN|9hg6Gi~uY7uCM~Ph%uX<UONLVCQ<UkN^q9<G~;#5j)G!)BQBEkCJ2}*knRY_Z{9f-zvzL9z1=@yMBPZM0aq!;Xn4EDC6caO>Y{N^Nugc%$bMtIS<kRY2~R22x-qMigVlqxmDYCW&+&8TwQjb5O`=4Gp>S{P8Pa;Ai8%5$0?Y|r#k{nV>0);**N%tIGnE@7aot&s}N=@&m0J5cGYsbjf2b&GZf>Z4I3ykD>I#k-kH?+4Dd%PIclhf2)1oypgn@hj1=O#@@osQ?!ifv?%Z7S^Lcm2;sA;KGE6$NEP){LJ)~VZ{nA(+l?Pbr89DJ0C);$SbR!rOdCo45~C;LHCK_0i}|<aBqaHTyQRL+6fG_b!*L2dZ}V*vsme^Yj%thlNZ3x_if?<fzgXx_BX-_QCM7UnzA^m1GMcewYEmoh!=Ghjjp_&B8<Q_N2r!lIR-U{^>5bvXZZ!iRGY$QDk!09RIw-!*C$t8Cn5y<Ii9_?*y4$bjk0?;P_)n+{*fxd*9PJxQy^tPmJqb#FTd9a=~zz<Z_C;cFD0U$Y@5E1(|o5*Td|ih>|7)&Y^ad<>*AT-(oh$Y)tFuxG`TpNK`&JHp%o6Br@yoTw$ST(p2vB~WmG6_z5cREdc$p@C)=qE?y$F4m&ptsY_vO;h~I4F8aWn9O=GMuRl_)$bbbxtE=w%V<i2r`etONedwTt`C0@MUa%NfHZi14cX(S$t$Ff=xc$PdRIi5|riI;HuF<G=!`n-we5x$Fb1w$-8918Q}q`gBbS_nwau;ILuPP0qRI~;b}XzYY6%c(T{if9;OnaM40SPN;`vWMaw<Ea=+sT}r4HZt2=SPBR$YHPKlk=`4oW+=v+sVjX>4^!w*GhHIJovF@|N?<k4Qac=(22N;b`J_=AkvN;G;?kaE8JktJ<P~o1ZHD!1<NGyjjgKoJcWs123~${6XXCDl+i10%=5V+yl3S=In>cq_)@ya+UA5z2ubh4>8?{QkmUWgYiIs%1e9<}#O3g>s&3dtK72k|jS|r8y-Ol($e`Z^Ik5V0?Q8gmt5Fa!%b!3l;L(E3rx(1GTOpfDMjij{ZS=cCx589hscgs6_j1qiRaI}|M&81NXa(ehveBr0X5KS`;h6+`hDegh9uU$1}37ym+%d_PwGnIFC)V_$mH^irc)ON)si$BwTN89`fpGCQkKw&r!D3zkhlr~<gPHm!$#$M;<>cfRYF9ugH(5+sYlglC!GR!vf#1$|tFw+H$uVKF2$UUbx)!Z@A>YN5!RxaYvc1Te%6=w}$r-kj=w5YeID!&ItCdPt-X4B|CQv6Z%koca)vq&ugevTH~R6TpJ&f1$Oe_~HGnd1pV8<UBq0f)Wr1k+?0u=#e8WZ@=FrqL{M4GIh)*0)5It)d`#<_}_0tWdc#6x?f1m8w%0?iw4gf6OrV(R<TngWn!6uD~CYK&{%w{$@K}Zz(t3hrcGMk&KJOWdsZSUT^KK;F5-p8U`DXM1B<$FF0X%l?jqvfd|R`YK`2Oq#HK%7P>_jK>co$fCl@9T>z&$>;hZ2lt>H#3Df%nY6hN3B(`LzpPiZ{=PCJ_kOvl<3i1%yuVIwOnsjSv*tQXKl|Te*qgONRHC*A)Df+am>(i-S{~ZpH$1iz}>4=kan6Vv(Bj3Sph0LlKveO#`NF>KFezdbVO7EZCwDC9B{oCwa6Sv?10J3fhpCDS5<jj&hUUHI@h{O5eyCq#)o%*HsjJExluD2W4Yc~1OSgq)$es%dg!buxn#-!Cs3Pj8^y+d?aJus-?NUP<87ECB}5MI+ff(`n(6SGG;kWQ3}%8%@0J3T|h^d77LC%`<JFg#k+@@gF#?(bI*4{sb+_A%q##|q@`F@oe*BwRE%Gq)Pcue5&Y0U%E@<$S%F4}?)ux>)5H_5g2rNqLG60Vm2bjyUn^d3g14L{+-0(ap`DKV6@d(ebEajf=YilWD6Cae|eG^#Xk^66Zb_IsrPuJX+G~@9{qyC6b0EGyT1=l@W!HnuTud5xkL3!L8Fcnw6$NIzy_U_mPssx$@HaI$N(E%i9_1kysli$Pd|yt9KxxQn+rPtfIxjFrVxxjb|b6s?e6#+;!jBfccGc8qFwI9NK42W-$<!CXTyIvbOOY9UXr2MLuzdb)=khw@KH}2})VUgtqgca8xA3yFA+PW-kS;9>hDy@^m`~p*i-Wg6+Cxl2S~lOJo~04<UZ#s><G*G5$NXA-(T^$L6fM?u)ZTE6%(!I~23`ije<?QmtB>5u3T1dvBOAmS&4p<1fwu-?I6DK#iRT#V0>&;N%3YDK`rkvqtva3d<{sw0LH#=7sH{pe0R8qZ9-RhpL*9=oORvDjMu0L9zj!`$(A~27r4J7ld4-+0;x`VcbVeZF39{)sxc|j0e#I*q9}Ada&0%PaV^w?G$pPyI(u|N2C4oX#Zh?<A+F;@X3V+#A^9y0VAcHMeN4II^f3ht120<+cab?QT9r9bAl|2^Lbj%CRrp;3<m^4#sIp@w=Fpdr`c=eQ_ZvFJ~syjdvXZBQ9?|iF}Vh9IBBwaoa5Zy0Wq)k7wbpI<zsGn1yU>l7{}l8bs`cX@(J&~%VJs!OVPm$j^Fcn0&+b7hq-+kJwzKP$+rZ-Lr`H~ZpZna&s<?GhyxR>he#}Yl}WCw3dwVi>Ytz4JiJ(LsPwJ39_ffK(Ul@QU@4SNajWyrGa>-u4W~l{0#)_<Dk>jNl{=035m8M?APJD$&-4?Z21<3exX%NwQw@rd8FeZXtzb?gsUDbQQy!i6YU;nL+0Od!4$92hZ_P4>>Oxib3+QxVfA?BO0jy#@!`k|Xd81sy*sFRZIVkKS=Iw-qZStaW{WaSPOOJtZG^;v=*66pv_6N}$_r^7h?1{Q9dC(haX_QNxucl9gyLP~;Ls)P^oRC7m+D7&Z6V3HKy@`c;Ebe5fTNX5bRE!$0>PC^KDHTICS9|WJyv;^#+M>2KSaC9}r^56QPSsRsr;6UPO`?8HRj*%*H-L~)NzrHP6x8JY6NsdB+lkGZ=DWT}W>G*JJEg^BZG%BDs}P$ZQws$c6%A|?U2X}Vw&@l(H=jq~ALe<0jNN!^4NTV_=?#bV-R*q^6MIhe4mH)dy;%Q-iHjmzUYOWktO=`<wYd9xaZ{cN%6l7&3;t^Jd%Of$z?6-gO{6b;RDKLGg9P}#0Q-p5`PCz5CXlIR%S24(AVmTX+Byjx#RVg_y-z^tRFG!fv^92{Zq1#N3~7%ZM5~<rk3L?EZmO$e6;B~F+;3-s+0qKc441cIUc34dSr1Hot0l``UU2h*?J&iAU*XwR9xKd&!$m2I2zlBlv2JE~?_{sE_#7HX$QR!7AZH0%(BfQWvneOHe7?My+&1ik#qkC|nql|Ute^o&tRcZr#;bH#6fjX$bWm^d+;TI&=4Exd4+(=+K@ejl+PLv_HXSVO7FKZDPw|V~>u){nY~=M^@5Dr=P+2v14}{|U`^j5tt;KnPvFL`mYUK)GshnQ36j-@VCFW=UEG!a<tvVI!hz%PHZqu=6I7Ukpc4!#y(476SeMnYuUyx$ESi2`ap@s3Q+{UC^J^W3KR^Ti0Kt*#~JO&ixUScZ~reWp{G6KZ`|1>2)JD9X_AeV+!+{wL8lWG`Cbe3IL!12c2keo|!WJI@eL%=7R=}gCHMR-CQJ3<^gIFti~5!ku;?|c6Tnek7n"),
    "simulator61": ("16ace6acbfac857bd5ddf40a9a23ecdce937a6711fc95a1b9f24d66f64d64056",
        "c-rlKYj@i?vfy|93SRblB6eh1lAlrHKF6_>+qp@1vYqto-BD|JXo<ENJ%^9P?wQ`-zV!e|fCNY?$;{nz&*pT?5(yLvg+jeh09@Do^<(6u!CkO*PKIOWW3UX?&UKgsv3PoX>^ubPTX?q2R?a-45{qEn?{uz%d9dD}ZPw}LZhsqZZsTCpUuQ|MPJ=jby2Ig<{?Xvrxqe8)o-;f;b8fQrZ4&jI(Wt}K98t}=*~F_Lb+T2qI?h}6puHqZvbD1c*B^s<<XpUa-GSe?x7i)wxmkt)AzVLTnSH8TwBLiuX|SFL@NpZgBWIDVXHh4E{tgGDBd2?vK{xoR^L&$dJ!cs#Gi+ji{SZLyPhlM0M2jGaobF#<z3X*W0Olr4dd?!;0vVjE7ysFFWT|u$;{#`#C26n-5E{_TNug-kNy0_2gpOY?Hw%Zbau_Y=(+FC+i&E&6lL2XOd(K<v();&sp!e_|Kz8l`g(c%8$qy*3t^p)Ga*}8THKF}6j8YsevXsgOYf0oZjJMG;x^wP=I7@(HaS|oYER0vt+Ijbo-fh-UJO*GuEJ6LlCosaV!*#F?92jR9fdmTAus7HyGz5fkqIERJ5eROQD0Yyx%U~6Bx<6s*tML9g484b=M?>T!*$OH;!^8gBa726|$NCW3hN_)We=t1h0Zqa*T3|!mF4VdXZh?Tr1rm(HU!63X2McEvB-z3N@-J0di9Rq@pcN+x(#%N!a=&vi54J#`d=6lj5aBTX7_Ndltd8(!n|a8?EBex5R_)T*IK-v>?L!YhuL1xKG)~3D+Go&7NK*)q@H&#6c|OP?U?#y%2cLtbU`Hy-{eY_d&i}^Am=iP&QvfX|(a-tZ(<g-k>;){io<}kAAd-C^t|I=12tVaHK97JS0qr{?6;Zyk73~*PAdUm9VYGXBPcMG?fLPrU0Kl~)nWAr<pv2xJLmbJcIEI~hlwAjRD2lQeM+5lqJq!iH)wmFvi{h-xeS*Jx9T-;Thef!6VIl&KVN77++#M{k7`l8w6o)U1AaDH|24w-$<PbPCN}cWo;Gqn_AA(G>2yh`!=EITK>mY|7K+8zF74TpL*r(kE5FMIX2WyZpn=O%WaQ|e69JvhcIwXdkV?*mrx(_wHoT&3?0W1^5$b^!^m}-k&C%6sMeHuY%4d=a_Pm3I_9&mnE6xyVl^=;=2JJNIBr*X8t?T3HMf@PAA_zJOcd_N5riO-B8MjN})>tN#-aU49niITLRgy}&Ha6g66(>YXe*5PfCMmNL?D2Py`+`wRWn8o|f>kulz;0J46qJ$(2^RXl;f^=RGH#sY$+W!6`uYG(rmSR9ikTa<)IwdB#r74O~K(rH)_JO?nIrEFgS<3QcJwEFP+l3hI3}zvSXbD8avEO+Ik|~^He*|wN2<>AaNQ#mM#B$CV>&?>H!pL_7CoH3Mcya)rX9uHTK92$6Ww_dc`h7!x0I!QUO7B)64`(m#p;KuDqM|EV<UfK>Jdp&v>u9~%!Y8mhaAX3QA#azkE*kku7;mnkPcXon^@}(L6~+Vgw1Y?rbASnqa*>5BzQG=0XJB&v1nrJHj?)F6LqQwgW<Yh%Ie-Bp0Q+Q5KneW!ABu$mNM(29g0*w8#!`z!B<fgE6~!;;bVV{RLV<5D=RCm_chQoD1L((<6C@YuY0-<>X0}-fA<OOM&5uSxB8j?$h{7HxLt>A)U@6T~pg#3Q#pj?;6X$cV0Cl69Rv*J<kc@#o*Hqx@#fMj~K`?{Z&+$DS4F;?QpE}F%Goa07QOey0w*gufF_{Z&$IK%zzM$?tGIz8{0s-gG1!~nEq$nwY5kR~k%d(Zj^>SOMY~%>T2A+*_Q$<$FEfK{KIVc$+J(!sbWJBnWsHQV#woXB23)LuVf$U`Vl7l3wlF8I}eioxYkBC;0Ada&LVt@@KO0zp2Wu}oTNaR?dtkHy0!pcO&jYlF5LF3M|MG}d+$OX9=66(j<F0(=)F3_?frHkKS*1XxEk%DBGJp;q>PJWM}&x!o847Qt?xgG4(e&;!v;y=DSxO{c+Ay_V+2eXBfTgA|Dun1EgZ6})dx67bUUGH^nHp@9oj*lQT4(?Y=?8rt~_B>%EHw}ULupc4JMbeZVXu0R8x*7<)xC6R;0ILN*BIh!U=fI(ClaMJ%VqC~Y=tC;O2iqmHBnkLjtHPg*%^)1Se#dp)4zMRw#NOO3qigvy+Q@I4M1G4y`7McV*TFLXmB!gD&3|RrFnF^t$?GK#`PUSr;tjA+{ySRb-+zy^SHB}Ro$sLM@s?z4A{ciT9dJibqV4a`vw)}E7zPz=n1tpkRK(eSC$t3D#Hn3%z`!IW`mlNOood(Sw%O&Yr!Y@{K`IByM#rJwVHfJ$`FXPrJFkEJ`SO*I9+3a;_2v7a|Kp3-@8RX6N1Znp&tJTOuajwK9^N><#JBrB@aXs7FT63admMm{bAADwfjXo#x{vaS57?$TMaIq}F+nQ-9*Oy#8*MC<$z=;xkGu{rUF5TKcCH9-f6KP=IZ_kb2-ZGmFCW~fbLTf|4Sg*C8f{D@%{dTy7WmhM)JG(wc#_3gO7BH2e8#-(6GG5x1O}LR20wFpbUIfT?=OCVM=%>fP~7#wum-HduKXQbC-}GP`^YlB?|B{IGPIZCaF)fWZI{t1O1p;x_~&&xof#;E#Cd!DF<dZ}zXL059?eqUN0Aq-wi(&|!X-p+0+axlu3*N2baT29n1crqn0ul&>8xM@PL3>7Xo^|tJr%I<hnTU%grYVR9{L+X$CiZ<gdRoc!23R+6yV=2uqw!$d6Igp^?W~BZqfwsK6kqA0yUl6b6jc;zo2P}f7hGUCdMxSoGdW-QRNmF*kOUCK%|jKXCOG_Tl9dD$&K}}1lyiiUeeM9TH|ZtZy!t=cm}rA@&<i+z*Mj}8w|^vK0Snv&|m!()9>8*`ycvq?4O)$+6(G1ycy_^^X?lfVfT4Tmhh6)FxJw@W2jybM^={{D6P(JZfgpX7$~+uZY@)c9^%x%zW^5NU1u<Hml87360{UDj;Jjw5&v@muXw?vp16Y9+$of#Z!C_&G>g{-;*6DO*-s8f-8HDTNVG)Xoj<`S+`kn6R4Dv<AKnfJ;-3TBn;-vxwa(<@a0yb7UdXm^<h912X8N!V#WN?;CV08kqL;bz<xVTO$+no9KD%9A{-eofo#uIq?i*76sOt}2L9P3@S^D<o`6gS>lYGdZDl^KZQqJDo*?^eYz+h5Y*Vz+3pI1T&Jp&&+gYK^A82p^4ICl@gXLEiBM+GNu$N%}_rwjl6o3|f;3vS}g@8KH6YIi~)cN8~Ly2!dU5=Ij!)4b0p1$`l3efYla;uAUiY$+_lhtHdMt_>x+jsOr4LA@5nUC#lB9UQ8>IJ_3$7^F~B_>W4Wio)VxtrjGaXt9D@hSyz^)=QA@a-y<XD5cOX*ujNN`V2;3=zNH?uwYSglh1*7qX~g2Bnka=9-lkI{1F5H2MB(u_9vJxr!PI{*)wh^FNaeKaL)^!4aS-X7i1!E0{#3wqYTZSirxyn?xWuWO8>6Qu5d92g=-9y>JIJ);I+W#F@2ul=kSm|>B;bfKA#vg3O>J}x0m$!5<f=+`Xrbmf-`#JIUweL>*!TSSI)C@iODk*B!@#R2Y*MEH&-SIM@QvyCsz#N$)Nn^;-v|~Ri)gEQAHMw%v7Vk4Tw5}C)EEV`aGr2=jJ|FFdm&S#wRbzZ%#)h2&WYYr)L$64@(%IW4U3q+_5?Xhq=aky;*^W37mEn-g6yrJ2=#UHmD;*_h|$+5{M@bfvQmmG_|Or7S6?3S3rRww$ZyBGVg&u0v;hMz&N}SYHkJY-ol}v`6arZGR}=*>V?G5xyAreVg9q(ia?jqK1Yr@inb8#Cg6L<eRQI18XRVIS$|`!kEXl+*hgA)z0yO43SHH*qQY22fzE(s8~Njp*=iZwiAhf8R8KXjZh$L*_$2Ot6~lG50wJA--O2==xCw<cN$5x0kYs(lNjI80-~lvRjI2ARo-T?QzX>8R6<G2Q><oF9{S2J+*}?~9w5p=zK6~}bB}(_4;}hqxbLM>SL?uFUBLI=V=r6fjx)n!cL4u&d3cCVHNr7@7Ha9TVt<ja(a$j?pfclY+I$8TYgpS@(N$0>*y(C8qh_(7?Iox-z-QVs91J_Vi>32WaqQ*v`6DT((Fw_2=)*`xYmfq~2xn7B$IQ~d51<s_Y_tl;g7Zv@U45m}9hGh`AnpZNpi4|K7A~S7y4E>&5^6NRd>E4zB%RLiKK-Y$&>X_1^Nl@||gpB2;$CXyDF^;jYaG63{uJ2XqD{bZ@IBC;8?&6O+d>XUI4)*P1b=*|?e=O+FUGSz=P9$<kM(h^&i2(t*AkZ)Kq4W`(2b~2}dC*BD`MB&Et|R(F24~cI=zsjNJoKWWsvy#lHujc~nf7ck9mDLMFupD8P&1;d(<&`V^|m7>33)3uX*|CXHMyl)a$=FMq30J7RN>r-=x>FjGP+R?VJw)?B{e*&656aXg*)mCN1uXFJ>e~)$C@n!{d`&oUct;Mbq9o<FUw#c8Gd@Zh&%dM8Y+P+jMO2@g_%B7L{>?UVvN+D7z6`7pA>bcrpnagY00(~;#4i-{F@q;;P`?T+EF~Gf;3f8i~-ANo$2+q8|+w7P4A1eNU2a+lfzS;RvZy+T^yZzT%BlLVHG?CtqUV(`UPilS74ACNv}#CzcuLHN+Tk`1YoUi7UVS*{l*R%FcBFcT1e2+EeY5FMKB{Eb+=Q`*d~Li>92OK$9#lhV&|%|(~r+3*2ZEQpD)A;v-zKq-*uV45~6-3W&bLV`&&gP%k7E4*K9$6{}@t)hZ;f8vycV7ng+T$T1vpPQZf#2qXhgcVPjC7It${Su(<r$<{HJLMIQ*8rlssuH67?WU4qgmn30r`7d1{q#nHe#88@mbjiacJFy0t_GwreCRTEX=AB8}66l4Ibu6=9eyb)*58P#_)k6Mka#a5x9p`}YwETm<VmAdHFx6c`6oM$Lqw%?j<h#i=wq=bLWO>)t7GLTZQwmy>}x0NbLd-m#B*2i@!Tov3l_D)4gp<*rJt2B((0_A$*gD~`QU`seYMi{jfdF@?HD}pkuEe{MSs{C*cuH9Ml)Dy+`fiaIyT697S_tuC+i8<)Do=hRAt%hr^X)h<0qE8z8AQg^(SI=EIz!u)(<}K_cSD{N%d*#*Y1gaz=^tn}CrxaWnT-;#Z@Lr5dEL{TAv#C-6bwZ`k_^hf6DVuw(CN2#$Ysj9%szulcxa7fW!~6L^N5=ou^w2yfODU*?2Gx*ZDMHArq)1v3NIf@10_DoI5(-Q<aT?CMIXS$NEG)w<$mQPb&1og8SndeoD5*M`d8?JS^ronKKfF(o$MhJf&%?_js(NCaum;Hdws!j;H_^IFP&|+i_(&%YPbHr#`3n6}g#ktBc|TlRqGNH!84!PWX(iGf^NM88apn3cJd$5cK~h{$g(CO|m(^)?ZOlub#^TyKC6?44)K!t|h)N~-$W%>RV1zo_?}CfM`*7BsQAj-$)PjCIn}_!@G42Np6Js&g>oL7bUUR{mG?Zg5#6jUsjr!oJoQJZ@T-lG(aFukuKMa#a@{Y(<AP!R3H*9mB=dw1FE1Iz^Me>)FvQ{!2yY92S`Hv)-klkcMo^x>EU<!1-V3DQsV&6Hx;u4E|F?O~yXa5IBtl)8~`lu&Y_=<Y8Fr!HasHnP8ypjnIpV73yu9RcqVzG$2IoZypv=Aw>0n~Qr-FbmiUjBz4oHKimZL5;HC<hEdquR=LN;(BQd0up=C)ESI=oOE}LX2dhG>C6Qm<qu2LE7EUjC9CJjafUg*X6*2y1r(zEyU6q_K6pON6tQ)6=WyVPqs?xxrE{#RNS*5z)O;&Cq2);f?CB+TKZ!A(9EBjLNZ(~&-E~yP+VyLTqcUt(n4SRHWBlp9lFjxoNn=ZG{uGW;fdFx7lYP4`GVevx12{*O!id-QkF8L2D%nUZnaHu99-l-DGha`)9hnLx~{_1W%7!Wpv%z&L)5C>mnimw`Mk>&jI^X~%j`j`Krup9tJbsg;03L%Q&z!{vI>Sn$|pGG)DW}X*dDbOXjOe2Hj5F%su!&R#A=oP;X`OgY;J3homS7QX_Sq26UzxRZOi<I9mrqefJ!ba>QZ`;Puuf=VYg!^k_P8iH#Q|4ui$A)I3)#CUYh7J4a@+>#^q7@dJ^%J#~?9&6ZFe#8yJElXHMi!$wjJQn5#|1QG2RrPeQ9YUJOq<Q|0+rXf~-zCL_IFK{91=*H?iA^FYjPL~s4jt;~0IX4~}%OPlIwZ*g}PK-+AE-7N6&oF5!Y%PA1hl_{87-SWr@@#n_uORV)88TtA??aS%X+E$PEQaQXQY+Rl-REG3|Rl~Y_7~$Sa*h5r+Sz!%pVeRh(Yg7yC`<-AN+F{||Ie>Qn@Vxc_j~Y6vLM?DLyZzi=(Q0Gk$JNGp_(^9W0)J|xPPkMdo-{)I$BqzB8zKI6M~G*Q5W!68Qs)nc-Y$@zG(rX&yfx$`tOv({jz&+8o}8SHo*a8s=yiNjZBj5^*X?%wPtN!pfqA7STysLhzSGT1k^Kw+z?d5ik4}%y4o{BGY!yid3_L<tcFwa)B!9bEZjxrX^qoVy6LF)Wz9VWZ_9*F_W_zW|i*S}<f?Af`#SE#mleTZ3Q_t!qbdzMYm`pkFe*^JDrd9s)h*hY$UQ=_sNCibC{b?t8c~T4OA3MQ1t%dd1onW2S!fHSN8)m-(v;EAkPDA5Nw@j$Kk$>gP)jFe0UrLDf4Kd2K*s)}ebSidF9IP<S9c!a4BSS}^8F{Px<8ls*E!&NXE6Gv{YSOB6QQGV!-4%$vaaDfu4kA~?JTdBqPKjc%OJqGIXtJbjlLGt5D`QpekAff!1y$C$%7ivP-$Mf1tOFO-1*1(MJ-~gShFNV;W%4~*t!{I1_;$;ZGvDW<)PfFGy)r8(ijV2F3oE!C4B;IO+;W6TMk%p?z86J{i%a*anpJ3Cqb(}sXizuU&Mq7!YH+HvE$0EU&m)X`Sx|4hl6}F>PbB=U9FECpMc{dXNmLCdnS&g*5F2?uP#96Ba2Z7;dop(RgL70R5pT2B@nFZ%s{K@Vvgn>A--z}1JHYxDHwd%ZmYFS}zxj{{JOW}r4wGz|8fxQlF*x!G*$X@eauAC!k6#<Aa#Ticg#H8!L5J!v3_O>EP7>)?YH~ea&Nr97R0S`)c$5J+G(~>22+avaXig|Xb4n4KQ;N`>j+)lia3ceiq&+65w2R`Dc21n0HP;;-aRf+?wc`2KM27P4wWv0o45l*FMB7*f&*}5h62>Y~5XG$yZaB5%1{E|N)lF&hB3T{+x39!<2%dx9r3r?!r`On>o)Ycp>7m44qv_W(*w2P_;|QZ4k`#@sWe@(fV2?B2c0`{ShK)FS@pi#-#cnEwtVdhJIt^uB1|Uc}<*i;eU4xMyu7@iRx+WQTR<$IU$7OB&*h$C`!1Jhbh+Zq5ro^sY&$<VVD|VE1tE&iic+c)gvW=bX1{b`6CBXEcV>)=VFN?iw8$1L`-4w(YovFj8f$_mrpv~5EJTmBJpPXQ!EBczIrDlZCu11auf$mviKH`)fsVzVx7$bW;AlLGQhjX)r?^ts7WWBLf0WlVZ7Lw67d%B9mic?|u>*IzLpNT7Ku)WYNn)S@<wB`^&Jqi<7<)Ep}W05uV)ePLObtfW_a^P?wwNnl+U|d)k`pKB9mLxE_3+19*ay&KrL=zX+=CCWzfJ|hhYxSm6=W)kOT*K5uRP7aryzXuQu}4$I+(bHxur2p;36?{bZGV-MRF`2VJ6YKR>$a01G?MW{U2#=f6+Q&?v?(V?6KdG+_9%t4hdR&Ya6l&cZTe(zcGPreIyDJx`0gDp4|!tIsOQj6gKz5s_Ioie2cf><RfW&EzB8q1Nx2DL`;IA+hOyaYpmP4lP3d1tjFNlihkW?K*MgN&E17^w=yD%DFt?^v;_l(0ak(j@5V0!CzK-F`9Bk0JI(yo*r=Hf5TYE}ki^z2`Sb24`MKu6*W3R5(j&@*Mb8!5XYev{}UmoITcBuJ83XvXQa%{~9S{M$q&<?Utv7ju~!%_S8^Yny5(;8D0YR=j)Zjxy_eZ!JfF)$x0Fmbm*lDN~3)fgw!dq5uB;MB7KQ3FIc!kCVOf3H2S26W}{0exeA+r~IOh8t89L~7fv^ZN9b*jt9iingX!Dqqz>QbnW=&^*IjQ^?ES_6tkfW}B=+5zXK7>R~bUTM%S8svX3+#xd8F8wDEiOyoVme1Pd<2Y%QRxa1IBlrWokHSmvigfE3eGvwnIkPYT@Lsx`+u{V3NTZfvnq|FqyurswX&^V{$fRyn){mKFOW{8}b1^%G2=}p-}ePnRqxZ*#wOg8xcBdLb&@PzhgcbY~1z?#M;6p5C?W=v&kBqkr!^vy{4<e$d!M`s2szW~FFS`6c64Arg4swSG&H2S<0xsXALT~i&6*xHbjs|0qmF6(H)CzCx=j;p%F(_@}K@|x8GYn$N}>6sUNc#yZNZNiD7gE}0C`GI4YXCO}-qZqMkV`;eu9O=g@XkgEDkb_^?I{DxFy_CG)y&ZduhIM^JCtoH6wJ^IF;;4CK_hPRlv+vZG!%C3O0t3stljp8=&0AoLs04TbcQX~Lm2nB+`yGr{?nB8WAejV}v<X{E@5>J;ndGI#T2?oIfa_VFcx>Swt?=0{g@+?q+9_?y5XV!SmXKv|?Rq->r;XZV4`h&ihUv=`xF*ia%<@p}`r!rGX3#r;EsuWLY@^fsE@(f3JTu%7&$x+}%W%HG4nOZxzYoYh$S)C@XA4~W6FYA7RcWpDlP_+a+uf&Qh<9$*W`uG3`B9T%3bv8{rBxaWd@W#I1Scky^w()kOXT5=Djr@t(j}iGTGePzG0`e%w-IT#5&2bz<X0V*{VEa8E_<$G_l-HAT`5fBpni9Vz{g;ae&@W?GuZh02Rwgz7UT!(Za2%oP!%tMxLIz3^l;R-PI|Ml^+nfN{_=eamV%<+q9o;>nu|(>Pq0bnN9%O#T1ry{S771$d_1M^cOUT<uSZ_K$;({*(X*RJJ#)qSY7tf=4Dm1~x3MprzSpWVf>Qtb-f(JGO?OBn?~_f&G=C=1B{RzcUMc^BR(@cUG*vyojbh#%el)g*$#i+a7S><xoM@TRO2V2Zn~W>YCHcyCsNhB+C_HxD^K+ME$02<GH}U-lzCW|j8s8to`yWKv6a3C!PqEs$`^SXapEk%{K@a|q2x4>7YNc~8H<S4u7PD39sfh^Ej;c`atZBVodgjI0)Jn!f(nN<(jFRy=9l}PbC3MdW{lq&<X!{D@MS(kg4HXxgWW)DuNaIgD;j_g9yo?6(e+*Si7phb;qKGvp53`*4vPW6FgBp8^Xe0gl>H$0tpvEzI%0;larh$!>jDbTDn!`(5DyiyPLBlS-q6M0cG`l!zT@UJc1E?R)+rzqSf@KF~S`XK|WW~cex4vdpaofGRYL;nKJw5lRKK7B=t?9Z5ytHG?Q@(1%RPcOW#`Adih0~oz|LBD+UM4rB3|sQi(aR=CqvPY2u#N{!uuhJT4_iYU)<C0VZ#?tu^n^S}0_-{a{G@?*nG0$%fxmY6rD!T~!Er@p9+$(hbOMPuUa~m0QFl)#!-^woIkB8Uc};%oUed4IF;$KYDUheNb4?(>7uU?VM!-zDCl$)Q{4b|mzc!m(vj=jB(uA;6t{_?igEj&t%AHhB2R|u!-%Ug-Q;drYIZCqFtog7ILry4OdxdjV23bM3$D3$QH%Eo*^xzWz-lrIBtx5uJWyHy?E}mKD{>Am`ni;q))Lc=VRuOC1ch%=Z2m7F|x_fai->_J#IK)_RGnKJ8t)BJ%6=RX(D^b;%Mqvxat|pGLdlGbA^0U`sC7^nQYfo$)kw+@4$MqR={PRB0g3_sBOBrp`t_f%wB8Os^dUX$q$w4#oSesDlHw>rl98%pOtontaRl%9%ByhRipgM)B4A7J9>Ulq&KBG=6cGVf(k)YZUPfC_@elima(OR$Sl%j5@6m>eK*>N`T>i3)O^Yr6ZtQL*{Pj^n7(&T$`*#P+ev;s_BJ{#78YK7YwCAFMUBFh;~@-v#`XH9rg98CsMTVZ=t3-Ajz+FG{lH54}O>dUw9)mD}L^qOc&0`iPp^)pJ`IeXqfP2Snwo|ab)yP?@`9*#&zjE>1>hF`7Wzi6=;KDY9X5F0maH<<S3^l)QiwP{`XKI)Q|Hr=~Yx;%pSvdYtLDB11FzysjJ;lDO2PUt-`L@4qdx5#)fhmXA4-5`@r-K^LX2Uj$Nt&8|=<<2O#riLvGPTQGXJN*pXwhem$6dv1Y)3-VYm>rHyF}CGqeXCvxoW|LD)}xh$;%4cSqrQEp%-iC38O>HB`URu<Wg}ZRx~-3`+<^^h`C_-4RwnuyM#`BfAMR7jCOsKA$LRN;!1ck%_dnn-hQ0sl{=t_iG$QB9khik;TwEaDjGcM+zoCWv6o8Y%h8_FW7M`?fAwLtKWec|LJ|&xi!(?YiM<=I8M}yPD)4`MD<KfA$(W)T6R*^Do?r%ovJ6>@-m~XP{Whig3clZW-hi-nN>$p*xRHX*rr*Tu#LKi2fg^oKmj+(fS(UacCkMHRgKKMXScq%UFxG^4{$JJrX%qOmu$4p&)TLtOeBd>q6+RTAo!i%==@cJgByBp&-reoU-h36GR;qv9UPEkKMC~9d-D1-QX@UK(nO?h75K%WPmX*WeHjb2J-@}`Y}%;qTOE~vCZqcq5u$L$9B`G4y{{zk*wLRq%wfG_2OFT>cbK+70cRcNa;O>1^w8I30`(WvOzuSY{~;|q1JLD#lIz^o!K4Jz_W)nl`2)Ctg}80*wxt1ef@v`~Ycra=@M(v&#bbjhee3|<+gt3382kHF!+zG^8-EjTx4$+r=$SA!PTSAOO!Y5D4MxJ1$5x7T8<x$Q<<iVD|V<iI5?cQ=?~4_9Z%(q}d2QBZ{Zh2^YZ3GxgNcvir^7+6m6%JmbaYlz<0ooqRA4ccYe*<FkybBZH<+skl8c8f3_-qsp-32{w`H)m72f<AlS-CMFL@m!oeI-hiJu21Ma<+O2aODyheH}0d&1Ln$I_LeAlt@aWmE5=8^`+`Agq4nZsgwok#<LaG~a;-)=ZN9wF3RqH_KW^(67*EDjxpaa7?_0+009eIyo^can)2c+V<9XoLoAh*6SzQiw&vwR|VLOg~ve`YYhTJ2m2xG5wEE^(_X4_@h<xBh2^L3=!>FNVZ)rwMc4kAjj4e0P-xhTVFfcjeIGN8kfWrg8*s_y{C`-i)^Q`2H^s-%(P2r1{D;Ef@eUW=#K(K%9Ea9!a~64C{?d`&Xm7E;lg=je!QH`k}(Z5Y$_@SlQZ7QVfKueAE>nen8q6qNCHYa?2xf5v98k-7$O1Pq{23`*Ep8Z8elFgN`T@Hjz#hIcamz_2aTvqf#&wg@JQef0Xp#rAYI8=V1SPfn)cCN_d{Jl@k<Vj55m=5x29qcjAV4=}?j?a-IA+-e{Jhf>do@sSJa`Z)ZG4&H`o13!YI;|sC19<-r7)}yQ>G`G-%qRc`Rg!sm*Jzi43eWh!ab!C|+=vDpV?M#{kNz<{js$*h+Z%IUd$!BFsI%09zElUka@m$X7WEj>n5;gc0%#=jGHwqq?_r)nx@FW?$UE7O8JkGC;JS|PXEqL=y&WS$%T8QEIw0-k=7A@yO7^~v42Dj>InfX@78u*qI_4s^MsL3LRi_v-ftb+~bZOIHo(buwpEOoxIyD0J+mbx(=THoynmTFzHf6kPvJ|<%M97V1lFfnLq7PZV+G%S6oU3%5r1GKCOb-f#)Yg=`r`zVdG@R6ET{OAVHo_plASie_Wyxwe<3_zgtB?Q@xJeN)6ac6h2l+TtFSQXx18sS-~)v^VnTCQ)h%4j>JnX7>0urwv>k}%rhrR?k5Y^|CDx#-z#b+3#}t(-5}z$AO8Un1br4L`H$$y&Mh=n=aeWpcDs2)YykyWwvcu*o+u*BHO9+;nt)UhF!mjq2?#=R_lPEge<U+G?+$cogO5&RUBI2wLJcy=$ewb9}#WtY&vXe37=&+?#k_G*@g&{+f<rwk}j`$19hB>U-d=a6Jo~I7TuIxKYK3irs2;L#Ykoj-3Gu{`o^1w(CrxwClQ2Yy!`FAunotL>Dza@@iRgcYa8~Dod096(Re5vu@}!tIutGhBn#`%UAN)EJ(j$ZwiLWFVy)O{OX<YE}j+8b4+#XJX}uie&iFbKC;oHsfb4>c5}t;&qI~Ddd{Ob+%AJz_~=`>$Ge08@);k@QW;T6-h?UqcpG0uw^7ZAUbbOJVJv~d3zq9_)osIvI|YM2+{K&E!Synf!r`YdNrKyEzf2AvZ4Q7T+=fZ8ezc2x|0P?e(JFjF=Xpk(bt^vGVIJr##`r0&?mvek3b!*6^LqR6_U0GNpKqExulS>-sHGiTW72PRGO1vOUJ(vezK@y&LAgUsW)t@XKAV|4pXb<K@uP*LHTSBONP9@qaK*to>=cgAZZ;qdlm$6^g_@BSyYa^2?z5@fq?tdc4`mf2S<vE8|K3>lNGV_9l*YO$HywT1MEcHo4+3ue5ID>5bHEodt#83aT4q6v(FnR#ejYg>oTBw*sGVc_os)#C07MDj!(iKWE$$#MFExlY3GB3pcvOyh&38kI#V8-K@}bczpj}axlW(NEB$v31htqUAGdyie>Dahf1@loB`o3KHqPv{~yb}I8j2A(2j^yk)x4~_&^wVq^CFgWRefi??ydtj8%I|s+28gPczu@E)-;|x{G%=N{iK(j6Jk(cy>BY8jc$4Ti8;e8CaNCyQ1q@5XSE}R$5%f1L1xk_@UC%GG)@dLvxt?gteg!9%R`X;fTG!L7sOx*J*7jPh>#1vcg9;}y?xO$S6PSWJWJA$8&7uH(H?4Tmi@xYh;gr{`ewN8Mw(fP3V`OOqW(&R1O%pDxEZ10Xx0Ow$akpHlLam|@?_@2JN<?p%Rvg<JYx)B{bAFy5IakT|a24CtMRHLEZqS+wpp=<t0PI`Hl))_>`B23aqkiT?nK4r47N<~htbu}MZpVb90eBvxK<Wxqa=P->^ua?A6Im5{(z3D$Q#+FdUmI^=FDhbDImngZSI*fda}VBNL%+f>2H<5()krj<ke`58v|YOIUh-;DKn=oA2+Figoz40(4udqzYl)Pp3QN+<ia=8p3bUis8C9|7y6!uv9rNS}O;7f8eVErI6>}BdAIm;~aUq{!L;!x$lt6ft$Z=fc1c9XvV)5$5e~Jr=vQ@S^?gK7`a53#)<!-cGsSryPa#`QJTtVEZI5_%Ykk#^)`B~I8O;Tl}XSrZ$rcRBwbZ8o2IM$_HzSJUEj8JBRps>TW^p3@#tSn}A>MT!#V^v!oe84c6KeajVrsMXB;e?v>RW|M#)pA*EDnN2kpT1gcmm!o+!?{&-78UC#TM^S`wky-qxO+_D09`fNw*Z){m@bBE!l>o~EMY<rVJ+7d7wLt$k#0=H!`UPf!Yn#2FU__Tl~wv?y$J`3*HWqivj`@@M7xVt+YF=}3e@Q?TOd@BowlPxvldefng+=-yT)}b<-&sk5H5Omzjf;UDS72lKFD}?xA_)38<KKLw?%Cc#vcPh&cZRRWOqA$J#2@RB5d=RU<2Vi85wjbGRSNG6d5#U$7$r$dnixp09*XvVwOgqqV(ZuRj}leCkfL_KGfsSQTVwf-GS%oXx<*n@_8bStNk#~-rogrIDZFzSs3GDMfn7ifO0@pw#16-Ea9sO=>SqaNF#kbHoL0WRa$&n8WsXjkcV2BN;N|-P4v-U)Dy^n!nkz6ZyIQ+hGlfD9DpQcC&#M25CVxfb0iLrZNS0ytZn2gQPw7gs^%I_`G^YW5(m|+fWvu|8i3;CO<_r!Lp#kx{vR(0PI<VC77SyKUm8oN*?P{!mGD7{B3!3#*e;e!L*KU{ae`##LQDS?Y)w7E@&#t(KNDu8U1;PN;X~3jT&XDeI8=JPBOB)wwo9mOX6H|%{AJos3TA57T_fxMm!btLf+9WZYp^rk^4cDQ*=Dse&I58+`HD{A7_Vz~aMs}4kJ4}jOkmyQF2FaLPImc3$!Y@EsxWD`pz5KEoNyp@HD5)QLY*d4mnIQushs*SJ>G|9>Pt(|I1{0Gc_zy81>(6aX=YzjU&Z7#-kK?(HFofFvs{KVG!T<=N0Uul?xxW+?PJ02u9i!I0<S<+ninfL)zhnc`3W2XosP+0$PZ+$^Sf#J1WV>2K+&papE@lfjkai`sik%qQ4^)(Q?Esb>oqSSqB<8giAfErB@GI?3>cxQ2Pb!0cmZ;8w}n9{SALDL!}2tdo*H{KUW4BH1UB&j8pi(~Z?bKRWYqcGU`8uA02T7P(-r&w3(e=x(Hy#S@BvI`Y_`G9$6~JKU{3N{+WFl@`6l06gIxSj2Ev{%rutDmrLtEi2rErhGbmNYu@I!nIRqC}sq22>K;?X-$~1G}3<m1eT;w$H7kKh^eYuQg3k<P@>o7LO#R^C6Dokc^L_WUj)p7*DueDnE&SWcBR0wK>S0yKbt$}3da4niRoA7en)~K3kRoliQO!0F2+hF}Qey=sj)ILlizkS>k6{=*}+I5w>jAYD0*xdrn7s{;T@9K-l6|}w9;dVQ%<jynu>BE+;G%j0Nw4r6Wt+LW&bze;;jm;|_P$Wa~ksEwtk>@(LN^;YBMD2kCN<_>S^0G3KUe`_%B}K9=S=5xrrbt^8(UR;sY2f6dVa1CZ7p~;g&McLXBBS$LLr`9A$36#f581tu`&XIH{iA6OGJ_Tp{3g=ummarJGpO5TRHJI+uumn7@ufOuNjJZOu!}E)By6R5GA!M#gZF0hc?Wn)EZwb*dtr8L3s88~fi;3%z~g*!D?CghH?qz28^`7p#2Y45p0{n#V8%%8uOD9SpSd<%ibO(X7(~*xh@N}RswCe^JpKxehVs1)lWv1J386&;B)q1+PT=AZqP8Z;tl>N5X)81xd0>G?ha+&7gS;xsZh9+p`k5A_UT)%5kk&5C%72eu;sL|!ZI(JLM#q>!=RUHe_o}3#)543r<HZ(lZ@hzHvh$+p?hB@E7fTb};IOSeYR2B&Wa&Z0CZEw5!!k@ovo(MV*|c+6nTouF8CMt0JXPAc+yXJ&w5v#@I>*F-rr0E02Sm`S6kBbM@h;2P;IxYF7QLd-rHueu&v4`LxXwZ{t>!jci{)b@G{%GpIWc<k$e?rz4BCQ7x7K#xP?`_4zx|vq0YxPESeanC?ABjDD&t@GmEe~%x$ij-Q_otT&g_69C@+4Gwuk~}!+TzX{W6rDKIc8aHKD6kF5L6YW*G+S=BSWGl~l6Z%1X7I;#MC7+5|@7mSeFB7NITT!8xlOs4iuksb%`jQ6g#4L23ImxZ9Xkn)CG8vak~o7^`40j~3~ZGL_y$YcL<)1P_}mwd%1-t>;;qqTVy-!E4QbU7FF(DMt46q80}tmGbbEb2pWQVfA<;ttYLrnZI*BlydV#PF~E}C^B6;PtohwO}l7w@G@G4Z?lva1;b!fKl_LWKF1LS5#5_*mfX?imgOd?*cCF%vuI0irv+lK)-CZOUH>Tn+Fvg%foq$uO}Q6%rh2<2p=Fo`3wQc0ktd>Jn$8ZS)PR4}Ar^+s%PTV(wZ%69Tn7F0m3=!hYWXHql85!o9sdi{VGzOODk_IaZ#EcMEU!L_4wV-lxp2WW{F@dYKY(&F^@fYIAYPqHGNwJ+I2miX?F_ogayn%_=bJ_B(CwzzJ-7}{F0$H+Oc5798=T~M2=g?w80S`~W*ZG)sf8v={b{XHXY1Rb#x{np;fIY|b4a6Nl-3d3&{>gO+}L3wnx!p56R~wmDrJ63hP%?F_eFUDUnH`Otlx_58wgpKuU7<5zG!j2q7v;hn{}>{pUb<izFo)y^~~E=VG8%>jgxGH8SZPkNuA9aX3eLll5S~<+8#9~QI{zHxHb<|k5Eqv@iuOg382JuA1iw&cgj9)fw|4S)fd*-8W`8kL_3q)^R#pvs^-uaa`VnMn{n2fmCLY|a@j@JwVo1s2f=-KxyjaZZNIuz=+%jjDq(nBY}%$7van78_TUSLP#eB+jiw4Lku{4wKz*(TS`c4Ljk2Y!2@tII!+AqUP4s$y_!UCv8n+`OiYsNU6}MIA;hKF$$LoAMIi$%T#=t(8Wt5Jv7&B?|TCK%X!8tmFI>K5?Y&R+1i+yguN_E19Q_p(C9@1+}r_T{A5Aou!oiFQ*0;?`uXe!cv?%=u%#l_od^_}eXCZnUyUT<Sc_!#z!qeYMIitH7fZ%P7e)N*xthnksSD`RoTq~O*s>ritPxTT`gm#gy8w8J(op4nQkreTPaC>rA%`7sryOB{LB{G^wkH$cDBhH>P=6D~XEKMgX6+v6$;S4k`aXO|>Zd9=v5W?{8BLS?5Rv7{AzWg1D@hVtx5o)wd?MdD@>&N7&(4+kP0^D4Rx>jTo5Ft$$8U_CR^C&FF9iIPEW3rx#`1t$l~+YR7Sa-8frKRF1ygHF9MNj}+>#VSxxG3>lpp*06J?}FrR8D002yI^#DV$UB@S_7os|9G(v#a$j91;((M+eF*l%20dFPDh`q(KRi!bJV?<Ccj79gNykxj1NaO@pirZ<u8|5+WUV@5oOzXU~_8!zl+#v3AmQNAP;!K-)5)p<OQl+shqx$^J2XX{yWa3fXlMk%om98zfN7PSv;$)^X2J{|D~xk{|!=+tO=0~DT=lcQx4E;GKR{h>y51&Ch+7u1&PWDdY#IYQdb8%oer+l(ajA$op#Z!oWCSEe}!jgz^p2caH<wPpGPy$5nPQ4BF`wH>V4(p6n@P!m7bWK>2$NY-Yn^y3R=mh)g;PqS%b}oV=I%+&z)g@HVU^TlLi>La)t?JiYrH$a2sO$lq?NwLartEB>vPjK{dYGCHol3eQxtG_T}kABz*ce@n&@w-gjUB`t#*0e>fN&`R`s|z90HOzIgqfTLe=!>^bwEv+X&5gD>!B4uAg^tv}(lqj3;1%x(^y>(N5(O|%HW22QpMy!h}s5qCTJG`r80GXC}<z1yt2qBX6vIpCg?zwb4}7gYEZ##Ahc{9wE2!v8Jm8Z|r9a~;l!ouWmSg2_GTIXKNXcXSHBvED3P;LGbEJ;&uIF&M7v{^iv>7`R{^-GtEk)r<e^<=EnO-)#og<RU=7@H$*NDe|-+E#AoqSS&XS=hMiUM|V+*7yo29k9*GBZMc5_{tfgk!bDbt1;9J`dcM;w@COyj_yhbHW=nJjc3hl937{RXfScdZz=-qYU;<!w0PvFTS5eP+6D#53z%L0cKb=O593Flq>DXaSoJ4qK6<A6)(K77+CE8+`uN!Upq#a(p#W54JHP;JJ2N*v|F=fV+xoy=VxSm5Bf60oOxEH)K`4iJT?ccAKEjFmRbT}MLmw9;aQYx<wn<up#M<_(bGnT<PUDwzuaPV)+!DU5ZwJnBxLpg{y8`ch35`S^ih2Rza##eo?II+Kq{w{?s^X8~H(j9x_8C1Lgd+kQ^{&pGkNeI&sKBB{FDZqI$J|ks)?ZS`W)`P?2-|h$E6iHD^Ge)q=a5SFkP3yi~lE&FA?Pu$4FkAR2v%2mxJj@X)_nb3N%2feh^&ANPA;QnCe1t7pJrrxMNMW92(62Wa&tJT$&=qR*XB%MgE)}d879`=tRLx=HHEalSa_zo}<_AE(1EQaHW){q2x0sJ6cD!~!X7g-$N%Qn|$Tjemqt}2!@zhi?iRRJbJsxSr<*4olkRJ|wM9yUx&x6FBR=O)OCkij*835loe^%rZCb<Y1CG%hQkxVS39um-S=^gMY0_=jE+=wT%ZzgZ>>f-&yFL)+nAM-B+JUTL@04WVO9C}rt<5c5&3`<X`G(Cc;sJ}vv(1Z!So&bqg%ixaB5(78j2WL<+g7k9WaN?LH0qtmp(n5B#S%6&NbH=blVB&HDqj>DL<~$Xc%7Rsv`_6fe8i7w-O?h`$MLh`d&Z9)}SwC3ZMRWiU8jK)ooqcD-hmK`*2ehB!cC<TG*wvX>9EnC#lJu(z_OUY@<ujCDd?mP(@`Q&%6Akh{6dJ2frn*46b}!z&cHT#~NU+($IU2cYcS)}{VfR0E?DCdJM+JHqoD;xGrMhZUk3oj1{V~eByuBQ%C$>-({ZfF^GcYkf!jSu03<mLDzm}aUP=8z%uq}s8g~5YHcQf9f4hK)pPKOsAZ7187L(;OsXfW36!$-M0j1-+xOSjiu2eZJ>;tW_{-Ki$9rUeEr%Tq^KG-=SIo6RKvkj0`QS)7ig6~};zNi41?ZBY-4a8+TCg96yGq9i-jIafPEaZftGE{BaJ(54lF2rb$?rC%kG+L31N!$DPn36fMeaBx2u4i1&JKaF~hZ|G?S*imJ$Bmf?*5#K7B$2QHqDmTN!ONe@UeKT5R@G5G#*ec5#P1FFNYEo0o928!@fUX7a3Sd-59#$wufyN*L%`L`2gVTd)p~?fc@JZJ9#Cjdg`Jz*pNB>E&1}E5hG0~u}jC4;1r_|=WsWwDK1Gv`?nNW#wp9?%XVi7l`oY`}7S$z4stH+6HunIe^hhwg_2y`Hi)o0`i26L~YTbI~myZK!7u2fz&E6bBtyDs(VbGM-ta%0w|)rN+as2m3DfV?Yqb3TM<w*>LSRTPIaFsB~CG6mM)M8vUnO(x|PbvY-QcR~Q2^pMNPV42}u&}=M*RlZXd|7}2ibg2%Y`1#uP`m`+B&7qs(IaEG>@saZ}88^4^sQZ{|sk+z&tdC$c*>F@LKrtnANs6WHdK+(MVUqO0GSnTKiHjXdk|o-W_s4@LbayuTHt`C-UcLB5Jb^!mc*$0F_cs|{Yl8^F9GC@L=y2$7XdRiI_C6DVuG~FW^E<$?kCt@U;qLf}Ch^BMyIzEqBk<k*^#)NhBZaf|Uf@>{Sw?uo$k5My)C@$|9wXdO(m6nqZj2HbMT=BtHU5_0G&-sH8S3!6l~{`5DEhAZX@u?@0nf#JDf+)<`?`U&74pt+la$EILWRDP0dBls;G+mELGkEz9Uz5G#fljS;@#aRl>65-fH`fv#(GK(nq-Dk{o9VRDzlhQWd^mK#LFIBICtK@CO2MIXNKsNeha_iy&6d3AktU~f^l3(4<m`1reG2ug-07GoWm#ViR7_bpF>pV&TIMPN_E=m!n|BH5BC234^<;l{=Vjf|47e8{yun$U8y?VXR{@*$k8!LCHR#Sk@RqG6-aS-YPtcn;4k<Bgd|&a(af3Q<sUTdX4sk%P1GudxJ!ji_`Kp_i;8r*eW~72i+VCJj<sf!lW9!_3Nm0({Oj}UZlx4)1tC&MkggW_aLC$HVynuODwkABL7kEFy|o@Y?0NWOg2hK#3F`23J)j~=79&=z@mdUtse*V_t@INQhoO!bsA?4o78xqg2x-L)(Vhu;67X0nNR0fBXS!On5EmmP>2Lu5@Idl{Z}DONq>8}|s8|3rM4BqZFV#q+d9VoZj6O8m^>Nf=V05a2!ezKDr`;fAs4^Or>Wqe!O2yGQjWvgQP4FcaYMrA}mBZ=exW0y=OXV8#K;efP+)k#3S)d0DMNN_krP_EOkv93N;YPp~O!O+kqY6chl}BJvj|OKd&sC9_><>+#w28;y4tvhA71k6<e`J89%|<b3)lO06X5PZIRM&0M^FwYTFI$8HwS9*@2Nz`Vic(b5EIpO09OzUqsVvPp$g(X{7!DeQbJ<w0WHfY3I4QMq1ciW)@q7n2G1&@xbLE-@-6l{M^j$U(R3*?IcvxF`us6piJ-s69puIU?pN$a`CYV=RtW$qj7k*0WL`qOkS_;LAp1L*ka;Jqcr6T&x!TPCcPyvAK4zF6$A(3=cYR)5C8b|%U2ypunV~P+~c>4t1FA;-Ti%vNspw<quHJNT~RL#(u0)0OZu;uG)kwyqO3Gtk1z7k4BIs}`1o-LqD7))hr?)a?O@Jhk@>?59uwSLHwZ0*Y}vm#_qtuiMmcU<sOrmkdcS*T0P5he3Z?9i0fQMBoE>dC9ON@5gJ&u5bs4V8yPwQr3_mlS1i$x^^C=VI7QMzs@kYmwm)BejSe#V+3^rQ42e?-Zt`i*v@Pydknqv`oy$hJK0m)B)_O5B1u+ni6{LwmL_1zMAxpsfiZ4$l8X~ONP8Rd3VcXg?Vl`fU62)mF{&hWmv96gjV=K=o79)Iu$a+)RaZa623G8MUzs)m`S4R9qIzeU-dQ?Lq4Xajby7<byQMIYORtwBF2x_!E#wQvlYS6DQHiM%$Dddc8<%!ymD2vYw~+tEv-dO7?6vHoU+1|WJ-*P^oavwC~~Jo(BuLtAF#g93`W-i^z&N+TmutR=m+HFxm?5Mi~z<_VN)3;R~~f>uTF{As~#U+h%(y2JLDrDikOe)e<-N{%}%p)QS?d;F02?6HI;`E?v*fm%#X!LB~h?l<f&;g6HOdXhpX3p{17yyLbXFEHRV2E>{L5^_2b7$C<y}Nq&9fq!-TwzgH@LwQ|gv{L=B3``8immnNNlEUO4;Qx7uE+*BqKdI1C@A&POm&?rNG4^N{I=HXvS)C34F560lJiNAAw{!TA_~!GuPqW*N$gbI`FXXRklJ0qTHh^OTChq!Eaa5fz%uQ3p)U{4OwYr;n@!l|%#j74vSnIrXJ5QF)ZhnIxs5F0GN6>-6u!`+VJ`Q`+OVCeruRab>5ke8_jXYVlsIXmQ{DqVJ^&`p80)bVP{~x)jq)NzA1F$b`j^ZOvePe5NLE(rGz)*4$5uu?hk|OJHc$w=_#}2vuWLcp4qK31lCB?=u&LTMSv3%xkcBvOHnUX1|_E`;`xR^_5$W^822&S6$A~ET|yJ7$nQcQkE|e)sr@RxJ69OT=e<BJfn^>J-M%P_wL_C_#ZPnX<=rpz$>e)0=8Pdc>0G3>0SYqWLGIqXdbR2@eNeaGFUj*3#U7S2Pruh>yMjQWF&k?{>F9iIlv=yz+k0iSMMn_!;S~koJTM=*FglP9xrR*=~kk)Xcp`Y=Ngy8(O<&3$T9#>3-;$3U13WTJHkPYWL+?+L0<(+<dJ>$vPenOeYGGu5G`E#q<HBq%wHM)Mg;n`QV;J>%@P_?sWHUxT5^{u6S+u8p#keT-+%viS6swZ2>-FlFn@TOv#m}U%a{}*Xp9FU>0-zrdV6YT40AY76UYmx2iCeoH}HZ$)v6hM=E5x6aZyz%(Sp!|#^02@f2iuOSu1IjCoG)pCW&CK)Ki?m%l<Zzx0YC3e7oQcSJ869VO?Q7zzdnAj$FRll6P#kJ-DtAaa7y0?Qe>&bz`GQ!$Pw!Z?31D2TuuCYM9|VoChSUO92jUf2`<IRNzaPnYp6vDK>z3kyP(}mdR|a>T;w?ohoTptYFurrNRYFwMr2sYGV3Ire7g93`1EWt?m^OdCk+G2wffAva_SI^VkCFV|E)<J)Mg7Ri$bd<T(p=Q#}^YWkqpNQ4g+F=8dVvs%<E6&@8eF5p>=&7--Bt4Lss$rVUMRVb82UZD>w`Ps=6-sRrIF>Fd+cU?ADY-QTCjv`ULUE4a{~3Z9WwkR<Z$M1JYh;o03Bgoi0~(~4`C`#4Il6F`>yPc08zEr|FY9UYFe`l3H`i@2%e{ZdiswF-B{?D^C>Jc{Xsw{esVWGW&uck>&`afIWL4*$j@K4bT<;uR)IBa|MV<o%Pba78=do{IJE3h(vk5ypmk6-R^{5M-CZfxUS(-fdt;aY1N>AI0+;7l28^sl)DXYt$ebEhHP1YN_j~HZ`RnMp=5pCr5*03Nw|c4eyT5$_A~nqo&Pvq2Kg7)P=#T%opLLTV@Qa%2pciWLTpCEBa4ij}@+w=7_L#D)etvPF1AhJSx)FvG-ey<g@?5`P)yOb$A<~nPI3)L3#>HLCNy_FA!?wjV(P>Qax^~(i2nK?XgmZzhhy%UNusq5L?D%#E@BZLC>IixJxwiFj9hl)ty&+@<M3%Vu<YJng4QY)(H>^Oq<(%{*!Oes?-%bvm7M}N37;6Mq~eL2F}2-SXcB|SVJ5SFm8M>)UVn2U`lzan$4{Cyvq1drUJUyj&!kw=e`JWKa#TrNAnKs2r$Phlw88Q#Ocy}6MW$H-SSQE9X%w)p#)zB;!4pwMUbc_hDDmx1uGb0O@E8Zno%qm*`dxE*r&=V79XxcaY2rvhjhcx`df9h9CffdS(Tu}KOsKxvyhJ%&B3cY;@~c~Xzw_lKc{s~S<#6BPZ^)!kdh2!uq1`DFwL`-@bj+2B#6Z}r<5Zw7B^I`QRYq^Z+u4=S;q)7W;xnGxZuUB%2ws##l%PjIu62p{_E?DpZDLt_~pZ^m#<!5d~n-fNKk8#EQmyF&mfOyn?-@G;B29i8py0bD8))OYP-6%k)PL0%FQQ(wu{-CxR2r{#(j(9(lOB=U@~m7)O1L+GJ?f)L%_nI28qw%T9{e%L?9qKs#d3&HWp$1TuJ9nD#I&VfH`p8rsJlnW)@|oF8lnaD}KFy_3syNe)*}VQbaEfji5k?WsO%KUj6jq7yp+R7jI-+wNVyrHN0iWMdj7Xx?3y620H~{7%e9MScCv1s%0{YDh!!d4aBNK5ub<ZA~y52AsH_2YWwhpqcgU5oEf~snakp~QZ08eIG07?63<pa*w|b_v%8flyGD(6vy-)51Zb0V%5e=%a&coqbgAb6n5u#CSg9a4IPGSfeuZILZ<HFO!!AbY7aOGQjZue}#!Brf8AlXlTV~X>(M;7UN*{z-^FR^uLY9l=CNbG`DVWc>2HW>5?B1`jdF$-mn*6a!(wLAYP3GC|#xR+OXzX@6Fa&fSYv}u=wS6ChPQEWrWZ?)@=l=pbVx=|"),
    "verifikasi_dex": ("f6418b767abf51e39187f0d27dfcca6877b80bbf6eb1f32796cb7a0c99f92864",
        "c-qxH{c{?(w!iaN?5yYAfdm}DiQ`f`Gfr&Z=Cw^TP4ec>xE>;4ZPvg-*`-O!<$r(YLt06@+7H~^-qtg1U{^XiI^Q}v629-h4WhfvT7=$2MBZ<~I=l^MB3Z7zQLvtg*t@v=m$wknBwUByCQ3Fl@1>ZESa@$Xv4|3}7Ke?-kHKOj#)29*Z<p(ZNWAXRvlak_Zqah?O-1xYcoP^5hFNXmM9hQ-|Bs+WyD=B@jkgFEF#HTa&w@>|fgac;4o1Ozvmnrua22e_0s)2hVlJYYhz5;D2N1jq$KJ<}li>3&zeF(d$B%7qGlO|Wavp7OJPpRP7$BWb=E1si)NkXI8=gl<;QtY|ci)|NdfrM*5Q`Oz@hyN)1mFPJuEXeV7)}6K@?{n9r`39yEcxSY7|bX9aS<fbC4YtykhJ5uh~wcTxQz$iJb>xL)45o9Bar}=C9$z#60A4tO#%~-HzI`IBB6Q2s~{%k#32#`@tQziiI(@{hxb>V6YNc#Ku9YQ-NURreA7GbAT`I!@p6V;B{~Rz1_S|UE&}X@{{i~TNzewgqDin8o|pkPKtgypT;ATc2m*cylVIUB*TG#F1DLiKMsY;5k;K0XBC%34{gMPo4Zt_xsjlE{bT@+*@aZlXZ^S%Aj)ij=aw2G$Rj>$wKOr@TnI>ZDZ5F`B=6D&!Nr$J8xZyXN77jw(?u<p8w7n?!)B(hR!(*6Jco!s3!qp~u662>BJ|W(}EoVUsI)W5JCm?eK4=2Ga_ST#G&5Q*J#lmD82?o#=RN(yWYj2Z?g&2SwDm{ur;P~ezlDYNqBfy4Pf~L#~{3IMF9wHCzMAU9TBUFNUuvm#T0Qo;qir{j+Uaq0*2>D8S_d1#^BM=3_bV9vYgDTDr8@}&18sTEKTqmG!@pK-J)K{R=W}K*RzvG+6`|~$%&xfzyTwH$t&O7tEpReR!<HPqKem;LQ{QmOo`48vts@Ll`8VBAF!3YpbLg3eOh3uEKh(SVOJ~MpMI|j58ui1reNjO0<4_Bb;;S&I$9?XF6^KU^uzs#3n0wZ_3@RT($^k&mdyomuS7?FkKe(SI?{NeKD`Om|j-oE<j;u4@=cW=B$UjNx~0}PHgT&~*Qa84M8k=F!H@?R67x4mAgZ9VGIBl-x2pf5ijwY?+wnEoAji{)>D)$ytB_)K>^c6RK13MY2&=eqZa?){Cs_i}U}0MpF==eqw({qdFlc#)s#rG9&re(ZJiM@b79b{&ANiOk-;zHWDvV%&Sm7~@At1?WvGXmvi;J)Y|xF!N{f<2QEa9Km|$8p6vAl{}MRrZH$fx!){C%a#S`l?HU7rzB~U1H^U&*bs%_3oSrbDWHB=f7J5SXL&OF^fl%BnsWVT`s1<w_&mqK{)q<ujfQldlbSnlMOMd`8tkhw>cyYJWIQ#yUIFx{-1X`ue{^?c%h_2i=U*1f^=cZ9EikWA46ZK9Fpyxz5E(2N7KF=m##co8)}TxR*ztBA5eUm<T!V?Y0lUFQf{ljwB<5f?#B3U_3(ZF#5bu6I>Pb<>p%$x0W($lZ;Q!Bci}1E%w>Y5|7j}!^%_dKuVv}daFarIP0RLn*dq!hDyD}gthh{cA?qaiJW5CqgS<No7+4H_)P09!h`{#t(^OJn5C*b7oERB8s65F0!DaASfUjdFY#^^DyH0c{c@!Xh+YB>rsO<z*eR}P@m^hsY#CRT?F>TvPA0QQr4nDmaV4#c3#zLGFUhZAZqoefF}&An*}k@pxd9HfBD1Q7h;PwYj%V34MqXfWAOs4UR8PO~uxyH{|AKY#e&58s22e)s<8*Khs_P`79-clyQq*KaT7<5xH}v|DVl*hH~aVuOUX$msgx<;D3M=o<$~ljo?!?)b9RGTXgpS8O(v5_QySdH=RvNFn+LAT%0eU%jDPd@#izIQE9a5KQiH*o=euZJQ!ogP!3nEG7~!j8!;Cp%oYhj4i=l<3D1(7GGLMC;Wpk;=t1pRnxz~&=-TJsetf_Le`Za0I{z<2V!wZQSuqT<5<pq58eh?HC(Cn3-AfTse(2#ge_{I7>(~6Y}h)Tjt8=k05M`PPw+LR)`|y|#EQSbY7Bx|SSX0dAV3k4k0G+ll9pjq5RV6Fq-bn<#}b9rG6v?fAr_1hklQR03g51GdM4X?u=-LTAA5a#F%P0<N_fK+T7S3xRt~a**wLGBfHc-xiq>!v@RtAG8Jy)%M+U}+n`kA*v*GP}xoG;Q-}!CLc{QmP1f0f{kNRI}%1{3iQ+{1z%3!y8{gcXR!_p(1TLOL;#KGEnLRM7U&}SKSwJ0YibXt!{OsEfFcmY>W6AYH8D+rIk(gNw&Rx{NM0^uKOIhiy$&NUBzV>MFDGZjcr{oiM7ki37O!MkdCr>9H;tF2VHwBbp2keiX@7=cwJw;C~J0gva6LTz<X16UbOIXm-=Q1A_Pj{ioCe)rdBw1Y==`44T<_fH+~H7Xsz&^>&m961E$-F^Zi891bLh!mShEWnPi*U>`6X`$h0lZ0#AuX9W941}jzM6i_ylBFc(Y#)(%PuaXJBDe#oj!{&SAQ7uj!o%>3Qx&n8W~3&wLUtkdKVZ@k!9pu;As`0|?!`Tr^QVfo&H?PaOzKbE<5*5cQumR?fIS?Kg>rMt;C3GK5rS6oMI;@jLo#J#B5o709wy-`s5C6T?^A+x9>&SQ+d#ymlDU*9-o#VPV#&}LAs%At%Md0*Oa>12dDl08jDr_685-KOJmsuZ63#<n0HG)V7MiCwalth}D2r?0j|Mi>29^iOSXoIaH8MnNM)ZL}*CQ`1Q5iYumn1V)DCTG?2RE!b_AOV@*P6B7mI3TIy2(dCei<MmP0P@lTN{mCD}y_c_)x4?K{S!L=OQR-V}|E;4&IE=F&RIUX(?Omqvc|0+CZ7DA8wLc%$u!Jc1drng+=A{<){Z+0%bBmE+#EO`7{mZf%ksB3Cis2e%|-O*nm)INHxH0IXPds=kw;n50wu1rr~mac`YV#<()DCT?b<31an&8W0_Wp<Jh!SXRu&yI_JwSq51ihYXF<TkI_-rCo&USN>+~4D%SDyIFI@^adF_Aa^#@PKWGv>nUn5A@uCfh%yMMsz%dHv0?f46)L~SQ!>D6SA1H*5uJT<Eym!F34ss9u^(dgdNu?Sxr7|6$+`#}arIYSq`Ro~)7d&%}E(obM5VD2zXd+=Kx7B?xzi@MD27^d!{VFilbc#Zfyb#k&3Z%GSBE?sd@t1X^xc?_fF)-lBA<6B`lm5Q4O#u>s{;x}XmnFW}Cy_T~Uh2UwPLxnPjtaG-Sg^Z)W7$2*$Zi}smdx4JOk>YkqPLoC;2ALple-0Tz4g;s0cE$?e9-OxYgZx#7F$SpXzpZRZ2w;rdA_yw^mFJ>aPfk*6;Tm`ZvCw_(oU^?<iclbptX~{F=hbt;q>Lm_Yd!vA++Um5+;+H{tHT-wJ0i$F)Edi(*6ktq73G65?}(n=>sNMp)d-dw;ykSZ+9XIRw6bR?FZgl+$g`}!ht*ZHwjs~uv!GBekVr2w{Q6wkRe>)uJUq@d*kV1oZ8rtQD|i>I8IV&h|J1_BE-#lbBo*C@aj6u#Voj&(4}nOay@BM;}(8{=P$3WDhz9Aga?TgdKRwn0PZV29wS8-QjL0bbycbJ?~2tx)4EdSrBD*-9g5DhSBgHKu4x|{{wkIp`1cqrqe0J(Br{viZmS-I9DzELdaYI-Lg@0AE{kK^+GUdAh$R7kQC={PZW8pes~@HK45HPR%51KObZroq`Q%G@9J?4pEFjr0sa|)zuJNh8T30nq`BgJ6!PMJ$7>B>R7s3k>gPU}%x%&tqj7s{-go<;)j-8jAq@=gp>KQLb!U^ISK~NP|F^owt+T3BSS3X|>5Ka&RHwmNLCAD)wp>i-D#093OC{acWi{VUE(51BGtcc}#`oh|uy6;+4Wi<+?VX>3UFu1u@53GcNg_}V#nV!^7PU|Mxiiqmm@G&sKIAzGycV{~7XY6s)VmxhOG=FSz>5*aatjRU)MlH~}KFzZ@`Dl(<KhwzVO{VFQRXmbr91Gd!N=4?ABdKaw<luA|MzG3Q73H~{890q@E1P8`E12#9%P315xqLdDbhtQOL$6b-q$klfSX!0WGX`>CB2E4_)dzo|RnPNDpWqSwn;*$%HbDdafWaNjnM^%AE<@8dFoUMXw_Secfe2x{j=jj?q=J!~tEn=;IO7edh|N1*fTNQfVd?Z7q)^;pGIjlhy_4;YbkIx{v(;%|!aozO(gMabzG%Lcgr@@^Y{Olln2)d^#dc*1h;m5v08POx%!9S%Rx;3z+ciSD+5_4d0G`GRkC*;Ln8#{zV4!O0OyS5F1&zgQvr_h@G%vly(RYW3TMG+q<yp>3L0E<{o5d!HNuxVW_Kd^O1=wev;({Sc*@z---u8aYrl)g4XSTkT%4}48SGxM_n8>)Q4H*Y`wZn&t@+r_7*XBeWV_d4ow}^p-ORWlJOWS8OE(7gQOeW1=VX0vg#pV}pZy97&d+@)qBT|@^N_%FnU5w%;!_8Jh={+IZkE`OQ`XgNKgD8yYv;^P-VqWGO9s58u;69r{`3)gsYy;-5dP!6iOzG_*#~iT29gC`RBqD0?+lP=t_B^fcs&D;s?qf(fLov-zB^7KFQ))%PoymPyT)k3NB&yF?B;#pE%;$7QWrAw05;G(n52K-m`e)G480|ktLsUr9=YeXH=_%QO%QVl}l2XTHcHJ6ZcDY4wsb2v<wu$axl|`;e%i2Oj!dq=3tMDTm(Q+MPCaxXS%CyPQ-loka3KJ9>dY4VM$wMe-+=@0ZuJV-4R$k_I@<7TJq%%H?g5d$deDT6N$(v3t6PKb)UxxB1OB&LLj##=d;m7dQ5{b!BDaUW+;hFp*h4atVQHV5(;f|KWpG2a{rAV6nf^-lUFK1tkVeBy41PvFR>?&xc^-Zw~aJOP_&v?t)Y3oQ4rr{a9k%%vk!&0J2dTqn<Vut<M1*}pm%AmJ5$7*v+i!|7fY^^vLCC5vu7k6(pxjS%`_<lXGUc4w2G1T0>Rb4hIcWE5CcP>Tqj06O4nzV2=N}uu+r)|*!BJDL4M>n2N!A0$1h_ri+Lq|7pAo}1M$(6Y-1&Aj=86tl2-DWIPweBp*a90EIxRq9}Qg!yTbA+g>V>?Joi)z#o<?D%>Tl$uZnoO>eN9nyBWRIxv3AMHo{i8k}>!_(1xb<s1=-<#D$Z_jyb10`TRm90p&~w?>YAP!}rMsJ1J~10A;V3?3XOa(ewP#CXn~Y<(A{*z<1h0&YV1>emM&&+VxeL*r-t8`spsoT6%po#D6x8$vY7-SVYJ*9KkNgd|0Pqoq`L0q)RUqiL&6!d9=_v6^tm7aZrH_fCl2Pb=-BFIxQEtQeyh8_mI+#^1_uEIc=xx(HGk~kiJR?dhHe6p@=FxOg%~EAsw~w5<ZE!{<wH{gH;vqEe$rB?n>8SBmQ_MwBL~1g#5DGsygfe#n^<4w5Z9jZ5oCVORa`SKH<!YX#eTx%_h+<dSWSa~M?n82$@-4F{Sx(ELaGNqHb67FO8@!aD2o8EwPc<t8wGdxK1sH7N-hd=@b6I1c^m4IU&Qx(eop){eOdP*$6SP$$9ozJoB)TtuZxvM`cXL^*`-%c)sn5Xo3g&Fp>~^JD1bLr@8xp<r6ue>}W>qy}MrMll{xIB9?;or8<!<*r-8EF;%2z<Lim7ncQm@r*B9*=}65*^~3eOA;WZd}&&{V#@Mo@q-iedqF^_4)3Sb$N_g#xMOsO<UH=MibU3O_(hOd<jgSdJ=G#8=bieK1zOsy-N@LVF`>xz<=;Ga@(F{hOPesqhKsL+WX~vOijH)suQ!kA_G0#czMM#?y4arpilz#Zc4@I7NWe`@ezVC?sBWl2At1(zHC(a_|E4k082-?I0ju(|8c}PU|6;(hk+dKBn%vQXDLbR2TfLD|7B603*f;-4cN{Z%<&1B>XMli(Cq--z@s4a#>O)<)k~0J$oVtlq+Yy4uq^gjh6FZiWy|Ohl=rWkZ;B|?9DO?T=Y>r2YXC<&q8&hW(<2Pv%piYy-Q&46cp5=I3{itcu+}P;W*kFX=|9l(&^o><yUiWZvU2gFggcX2_lt;fiWpxR*B$0yIf5QdBV1wjeS?bX3bY|S<4M|VI0YU;cevY4ykk$7i*L3U>&`64zqCG{!(9{2d0uvE+WN)*?^0z3EYmaMJujk;#=roZFLV(zBTZ!^sFcyj2N8UpvI4UyciGf#rx%Rx9b;R?Egr&=pnu%$`z%z=^10l^P@(cxlvn!_u%-}wR`dsy&@zX&^QNKUL*Fw8Uj>I5^0-*SK-WV{TRhW9#NB+<BfxnSf|DC%qL?C=}m&h)K6gM>GSeQ>+WZC6WgJ{ojQO)EbH|LH!ZoD#eYTYdX>G<P?3SBOjrG>sX<&&Dkw1OQJ-W*UL1EAPeqU49U(@ClkhHxlV%Z9{P+1=6zig+#6aEDD8F*|wg);BqNWe$VKn1SUilfVghpo}R%|!!hw4&5_?mvcm$eS~j6Ug}_d~kHk>AOW_d{u5@R|IG&-h|Qen_89FqFmMxALQsNV-)6pR*A;bKSyWQPw~0ckxmV?s?QN*C441UqyTP#eYO|T&T;@&+3|0iGBuY{<_0cVRWGn;?V2$i^gV|lIi*W(bH$g&rgaZ`z>yPgKWz_Y#VhquQ?BsWFB<*eXF>1d1Vy`=MM9$2B(!g^i|V}=)xLb2_LL0453u}n5DyAh+r+I>?tMPtB(Aub)Neg2u@R47p>`arM_p?FVf|w4pf`Ix|G#-D0@Md^!8TjleYrBzO!3;)2r_`6erGJ`chcGz?Kwr)OW{H$Gnv}>bFWRR+0B|l(52J+JSM;Er<&7oX^U&(_|8sh|m?aobctNCWp4z$-NsZ8NmldhU!Y+Opu?gvXk7-OiW$vpk1#P47rIwrLB4v*V}M+Q?{vZ-8)l#=sg43OABVyl}r0vP2gM+Bov0HN9_n%^CAJoyRc+Z8Cr)i5gQFp=FO>mP~*-NNo6~;$eU5=PF;4zk>j~MEtEr?L8xU3m(CbcsgzqSQ`C@?AfBzmRkB=b`NWJwMjWYf@XWsWLt)hE70V!P;FsQ}AtjIoFyv3+TPb~MY9uvvrPaqKSg&lOv{d+V$&cn%4WG+txUhYp$X7#ZxM(vkGvyRg%;5p^2+_4KQdrDXi%hRrvXff*LC%EnzT%8;W#;Q;=rDtbG6F;}YzdleqH$Q;nh}7km8RRDleR(t%(7UEMXW01D`G^B6JNj9aboJa=yVmzVhJzh=ygRer6S87UBdGvD}tp`cd(U1IumeZVy75%syzE1h}tYx_>xpsU@QB$(}k!pRCt`#7b!nFr=TxB(%fz5@GP5trhwsElJTacB7Qk$3)%hvCaSZL>dbz5fvB7x43)u|6ap_dNX1#<Rl-?Ii3~Sozc}UZHOvi*zr)^?k~^!*^xc6q!qBNR$%pJljpR<9%o)*1^+y@Gmd|SRmc)hL*SdRhL#79>$5PbCJtD&zrorm~8Ab6UsR$Q=wX_?hmmPfAp#~X?=-6N0&m!^;oNW>F2-UWO-+gD>LB>xWEh@DwFl1_3sQ8ynMlEBLQq%Ux1gdtqk}g#$uqpN#bEHa5qg{ZWwAKXapgO6a&0|-_42C6`tMWq0)j!h~un0J8flZc&*#c{q*riF9*6GEcRy(=KELJ-<H(9mI@AB@eceHusR6GNvKcIMo;l7&JE<cr^$mh^AhO_sDaP_o}{mE&X9(V|r4C7!+|2{A}=e}RfFchKs-?0oF9RI17A<@SNEYslcLA8e(4s!#}WehCKp|d}rQo5E-n+5E`nV@XC1;@dYFX`Lu&MprtdP$Fl^_IxgHe*fHX+JqPS$qKxH#7K#KO41x$b<voc(WMgE^-jjGQpqEp%zpj$Ze@AjZU)GHcuzEb>i7R#+vJL>ts%$o{`d=au_MKIA?$lRH|xoWnuloW@HV$0OZ36vtbNiU;W5XAgdo4sWNdboe^H7a^_h-ScFnYFCN4h?&=KIzLNVemwg$5zxC4xUOB<+<vQt!ixBcnP0OF9h1>{|K=xVB?`itgegIQ}Z>8f>G!db?C*d+8-S*q2{<msf382&D(pdP~Zq$ZA=4Cwm4eO*8CWgsr4eDI9r#5)_TfMBZn=@NQt-VjEIMd2HRjP6mv|=>1&@M^Rjzu{u4I+2oOc8tFE~jkk@<eNI!l?dsPEFf>tc5_EwAD!Laz}4m$DFd`U*EJ%H|cPO*Ln#2#g^;EHJ7vS+Im52YwVE)V*A?+6thyrsAJjM+rDY}HJwZw6sWXnM(4@~P7A1-P+UQ69Pz7a#K*=4>1I|zql61`?(=)!Ml+f_wPNqz$Q8DxP4t&cD``DbDj4Y%cS}i#RH`$rvaEro+kE92z8N^V&7<TC_GEc2#yIj~>@dp7!69B35;t4B98#9h;XOL`lT3S<{Wyg8j>%*n6^Md7O*fo`d~#b+Ec4#oTOJ`B(ywr$?q+(+_eDdezdMr~G<~DH?i!5-7HzqHNRbuX_vvsT{#+>j8m7wcVq!A=O+}A>Qc?b(qCWhR-WD%4F#Q=KhJTn=inSX54-F(4)B"),
}

def pasang_modul():
    for nama, (sidik, data) in MODUL_TERTANAM.items():
        if nama in sys.modules:
            continue
        isi = zlib.decompress(base64.b85decode(data))
        assert hashlib.sha256(isi).hexdigest() == sidik, nama
        modul = types.ModuleType(nama)
        modul.__file__ = os.path.join(DASAR, nama + ".py")
        sys.modules[nama] = modul
        exec(compile(isi, modul.__file__, "exec"), modul.__dict__)
    sys.path.insert(0, DASAR)

def siapkan_kode(a):
    # Sumber boleh satu berkas, atau folder bagian:
    # berkas .nusantara di folder itu digabung urut
    # nama berkas sebelum penyusun bekerja. Begini
    # badan aplikasi terpisah per bagian (pemilih
    # lagu, pemutar, equalizer/crossover) tanpa
    # mengubah aturan bahasa; penyusun sendiri belum
    # mendukung impor antar berkas.
    if os.path.isdir(a.sumber):
        bagian = sorted(
            nama for nama in os.listdir(a.sumber)
            if nama.endswith(".nusantara"))
        assert bagian, "folder sumber tanpa berkas .nusantara"
        kode = "".join(
            open(os.path.join(a.sumber, nama),
                 encoding="utf-8").read()
            for nama in bagian)
        print("sumber bagian digabung urut: %s"
              % ", ".join(bagian), flush=True)
    else:
        kode = open(a.sumber, encoding="utf-8").read()
    kode, n = re.subn(r'^versi aplikasi "[^"]*"$',
                      'versi aplikasi "%s"' % a.nama_versi,
                      kode, count=1, flags=re.M)
    assert n == 1, "kepala versi aplikasi tidak tepat sekali"
    kode, n = re.subn(r"^kode versi aplikasi \d+$",
                      "kode versi aplikasi %d" % a.kode_versi,
                      kode, count=1, flags=re.M)
    assert n == 1, "kepala kode versi tidak tepat sekali"
    # Info versi di layar dan ucapan buka dingin wajib ikut
    # versi CI, jangan tertinggal versi kepala sumber.
    kode, n = re.subn(r'info "Versi aplikasi" nilai "[^"]*"',
                      'info "Versi aplikasi" nilai "%s"'
                      % a.nama_versi, kode)
    assert n >= 1, "info Versi aplikasi tidak ditemukan"
    kode, n = re.subn(r'ucapkan "[^"]* versi [^"]*"',
                      'ucapkan "%s versi %s"'
                      % (a.label, a.nama_versi), kode)
    assert n == 1, "ucapan versi buka tidak tepat sekali"
    return kode

def tulis_keluaran(jalur, apk):
    folder = os.path.dirname(os.path.abspath(jalur))
    os.makedirs(folder, exist_ok=True)
    sidik = hashlib.sha256(apk).hexdigest()
    fd, sementara = tempfile.mkstemp(prefix=".apk-sementara-",
                                     dir=folder)
    try:
        with os.fdopen(fd, "wb") as berkas:
            berkas.write(apk)
            berkas.flush()
            os.fsync(berkas.fileno())
        os.replace(sementara, jalur)
    except BaseException:
        try:
            os.remove(sementara)
        except OSError:
            pass
        raise
    with open(jalur + ".sha256", "w") as berkas:
        berkas.write("%s  %s\n" % (sidik, os.path.basename(jalur)))
    print("APK %s %d byte sha256 %s" % (jalur, len(apk), sidik))

def kepala_sumber(kode):
    hasil = {}
    for kunci, pola in (
            ("nama", r'^nama aplikasi "([^"]*)"$'),
            ("paket", r'^paket aplikasi "([^"]*)"$')):
        cocok = re.findall(pola, kode, flags=re.M)
        assert len(cocok) == 1, \
            "kepala %s tidak tepat sekali: %r" % (kunci, cocok)
        hasil[kunci] = cocok[0]
    hasil["izin_internet"] = len(re.findall(
        r'^izin internet alasan "[^"]*"$', kode, flags=re.M))
    assert hasil["izin_internet"] <= 1, "izin internet dobel"
    # Jalur D: INTERNET manifes tepat sekali bila kepala
    # izin internet dinyatakan ATAU program memakai
    # ambilTeks/ambilTeksAman di luar catatan dan tulisan
    # berkutip (izin dibangkitkan penyusun dengan alasan
    # tercatat); tanpa keduanya tidak ada INTERNET.
    memakai = 0
    memakai_server = 0
    for baris in kode.splitlines():
        potong = baris.lstrip(" ")
        if potong.startswith("catatan ") or \
                potong == "catatan":
            continue
        bersih = re.sub(r'"[^"]*"', '""', potong)
        if re.search(r"\b(ambilTeks(Aman)?|kirimTeksAman|"
                     r"ambilByteAman)\b", bersih):
            memakai = 1
        # Kata server pilihan 10 dan 117 (sajikan katalog,
        # nyalakan/matikan/alamat server) dan kepala izin
        # layanan latar depan menyalakan LayananServer:
        # manifesnya INTERNET tepat sekali dengan alasan
        # tercatat dibangkitkan penyusun, sama kata jaringan.
        if potong.startswith("izin layanan latar depan") or \
                any(potong == kata_server or
                    potong.startswith(kata_server + " ")
                    for kata_server in ("sajikan katalog",
                                        "nyalakan server",
                                        "matikan server",
                                        "alamat server")):
            memakai_server = 1
    hasil["izin_internet_harap"] = max(
        hasil["izin_internet"], memakai, memakai_server)
    hasil["tanpa_internet"] = len(re.findall(
        r"^tanpa internet$", kode, flags=re.M))
    assert hasil["tanpa_internet"] <= 1, \
        "tanpa internet dobel"
    if hasil["tanpa_internet"]:
        # Kata server melawan tanpa internet ditolak
        # penyusun sendiri dengan pesan Indonesia bernomor
        # baris; di sini hanya kepala izin internet dan
        # kata jaringan yang ditolak lebih dulu.
        assert hasil["izin_internet"] == 0 and memakai == 0, \
            "tanpa internet tetapi izin internet/kata jaringan ada"
    return hasil

def gerbang_dexdump(dex, nama):
    """Dexdump resmi tanpa -j exit 0 wajib (gerbang
    crash buka v0.8.6 di ci/periksa_apk.py, gagal-
    tertutup). DEX penyusun tahap1 dan DEX tersimpan
    ikut digerbang, bukan hanya APK akhir."""
    pasang_modul()
    import periksa_apk
    try:
        hasil = periksa_apk.periksa_dexdump_resmi(dex, nama)
    except periksa_apk.Gagal as galat:
        sys.exit("gagal terang: gerbang dexdump resmi: %s"
                 % galat)
    print("gerbang dexdump resmi %s: %s" % (nama, hasil),
          flush=True)


def tahap1(jalur_dex):
    """Benih cermin akhir menyusun penyusun gabungan akhir."""
    mulai = time.time()
    pasang_modul()
    import susun_gabungan, verifikasi_dex
    badan = open(PENYUSUN_NUSANTARA, encoding="utf-8").read()
    # Urutkan selalu tabel definisi kelas sebelum menulis:
    # bawaan cermin hanya mengurutkan untuk izin berbahaya/
    # layanan server demi byte lama, badan berizin internet
    # saja menghasilkan class_defs tak terurut yang ditolak
    # verifikator (temuan CI dua tahap).
    penyusun = susun_gabungan.Penyusun(
        susun_gabungan.urai_program(badan), "id/pla/bahasa")
    penyusun.siapkan()
    penyusun.daftarkan()
    penyusun.penulis.kelas.sort(key=lambda kelas: kelas.nama)
    dex = penyusun.penulis.tulis(
        lambda penulis: susun_gabungan._isi_kode(penyusun))
    gerbang_dexdump(dex, "DEX penyusun tahap1")
    verif = verifikasi_dex.verifikasi_dex(dex)
    if jalur_dex:
        folder = os.path.dirname(os.path.abspath(jalur_dex))
        os.makedirs(folder, exist_ok=True)
        with open(jalur_dex, "wb") as f:
            f.write(dex)
        with open(jalur_dex + ".sha256", "w") as f:
            # Jalur apa adanya (relatif di workflow) supaya
            # sha256sum -c dari akar repo menemukan DEX.
            f.write("%s  %s\n" % (
                hashlib.sha256(dex).hexdigest(), jalur_dex))
    print("tahap1 cermin benih akhir -> DEX penyusun "
          "Nusantara %d byte sha256 %s kelas %d metode %d "
          "pemeriksaan verifikator %d (%.1f detik)"
          % (len(dex), hashlib.sha256(dex).hexdigest(),
             verif["jumlah_kelas"], verif["jumlah_metode"],
             verif["jumlah_pemeriksaan"],
             time.time() - mulai), flush=True)
    return dex

def dex_penyusun_tersimpan(jalur_dex):
    pasang_modul()
    import verifikasi_dex
    dex = open(jalur_dex, "rb").read()
    pendamping = jalur_dex + ".sha256"
    assert os.path.exists(pendamping), \
        "sha pendamping DEX penyusun hilang: " + pendamping
    tercatat = open(pendamping).read().split()[0]
    assert tercatat == hashlib.sha256(dex).hexdigest(), \
        "sha DEX penyusun tersimpan tidak cocok"
    gerbang_dexdump(dex, "DEX penyusun tersimpan")
    verif = verifikasi_dex.verifikasi_dex(dex)
    print("tahap1 dilewati terang: DEX penyusun tersimpan "
          "%d byte sha256 %s kelas %d metode %d pemeriksaan "
          "verifikator %d"
          % (len(dex), hashlib.sha256(dex).hexdigest(),
             verif["jumlah_kelas"], verif["jumlah_metode"],
             verif["jumlah_pemeriksaan"]), flush=True)
    return dex

def periksa_apk_tahap2(apk, kepala):
    pasang_modul()
    import verifikasi_dex
    arsip = zipfile.ZipFile(io.BytesIO(apk))
    assert arsip.namelist() == ENTRI_APK, \
        "entri APK bukan 4 urut: %r" % arsip.namelist()
    assert arsip.testzip() is None, "ZIP APK rusak"
    isi = {n: arsip.read(n) for n in ENTRI_APK}
    for info in arsip.infolist():
        assert info.CRC == zlib.crc32(
            isi[info.filename]) & 0xFFFFFFFF, \
            "CRC salah " + info.filename
    assert len(isi["res/drawable/ic_launcher.xml"]) == 884, \
        "ikon bukan 884 cap/join"
    dex = isi["classes.dex"]
    assert dex[:8] == b"dex\n035\x00", "header DEX salah"
    assert zlib.adler32(dex[12:]) & 0xFFFFFFFF == \
        int.from_bytes(dex[8:12], "little"), "adler DEX salah"
    assert hashlib.sha1(dex[32:]).digest() == dex[12:32], \
        "sha1 DEX salah"
    assert b"APK Sig Block 42" in apk, "blok tanda v2 hilang"
    manifes = isi["AndroidManifest.xml"]
    assert kepala["paket"].encode() in manifes, \
        "paket kepala tidak ada di manifes"
    assert manifes.count(b"android.permission.INTERNET") == \
        kepala["izin_internet_harap"], \
        "INTERNET manifes != kepala/ambilTeks"
    label = kepala["nama"]
    mentah = label.encode("utf-8")
    pola_arsc = bytes([len(label), len(mentah)]) + mentah + b"\x00"
    assert isi["resources.arsc"].count(pola_arsc) == 1, \
        "label arsc tidak tepat sekali"
    # Label tepat sekali sebagai string DEX persis;
    # substring di teks lain (mis. "Warung Nusantara"
    # dalam data contoh) bukan label dobel.
    jml_string, letak_string = struct.unpack_from(
        "<II", dex, 56)
    tepat = 0
    for i in range(jml_string):
        off, = struct.unpack_from(
            "<I", dex, letak_string + 4 * i)
        # uleb128 panjang lalu byte string lalu nol
        j = off
        while dex[j] >= 128:
            j += 1
        akhir = dex.index(b"\x00", j + 1)
        if dex[j + 1:akhir] == mentah:
            tepat += 1
    assert tepat <= 1, "label dobel di DEX"
    assert manifes.count(label.encode("utf-16-le")) == 0, \
        "label dobel di manifes"
    gerbang_dexdump(dex, "classes.dex tahap2")
    verif = verifikasi_dex.verifikasi_dex(dex)
    print("tahap2 APK %d byte sha256 %s entri 4 dex %d "
          "ikon 884 label tepat sekali internet manifes %d "
          "kelas %d metode %d pemeriksaan verifikator %d"
          % (len(apk), hashlib.sha256(apk).hexdigest(),
             len(dex), kepala["izin_internet_harap"],
             verif["jumlah_kelas"], verif["jumlah_metode"],
             verif["jumlah_pemeriksaan"]), flush=True)

def tahap2(dex_penyusun, kode, kepala,
           kunci_der, sertifikat_der):
    """DEX penyusun Nusantara menyusun sumber jadi APK."""
    mulai = time.time()
    pasang_modul()
    import simulator61
    KompilasiDex = simulator61.KompilasiDex
    MesinCepat = simulator61.MesinCepat
    Objek = simulator61.Objek

    class MesinCi(MesinCepat):
        PENAMPIL = (
            "setAccessibilityHeading",
            "setAccessibilityLiveRegion", "setFocusable",
            "setBackgroundColor", "setMinimumHeight",
            "setImportantForAccessibility",
            "setStateDescription", "setPadding",
            "setLayoutParams", "setVisibility",
            "setEnabled", "setClickable")

        def panggil_luar_semua(self, metode, argumen):
            kelas, nama, _proto = metode
            if kelas == "Landroid/view/View;" and \
                    nama in self.PENAMPIL:
                if len(argumen) > 1:
                    argumen[0].medan["__fg_" + nama] = argumen[1]
                return None
            if nama == "getResources":
                return Objek(
                    "Landroid/content/res/Resources;")
            if nama == "getConfiguration":
                konfigurasi = Objek(
                    "Landroid/content/res/Configuration;")
                konfigurasi.uiMode = 0x10
                return konfigurasi
            if nama == "getContentResolver":
                return Objek(
                    "Landroid/content/ContentResolver;")
            if kelas == "Landroid/provider/Settings$Global;" \
                    and nama == "getFloat":
                return float(argumen[2]) \
                    if len(argumen) > 2 else 1.0
            return super().panggil_luar_semua(metode, argumen)

    mesin = MesinCi(KompilasiDex(dex_penyusun), berkas={
        "kunci.der": kunci_der,
        "sertifikat.der": sertifikat_der,
        "sumber.nusantara": kode.encode("utf-8")})
    layar = mesin.buat_layar()
    isi = layar.medan["__isi"]
    # Susunan tegak layar kini dibungkus ScrollView satu
    # anak; turun ke susunan tegak di dalamnya supaya
    # tombol Jalan dan status tetap ketemu tepat sekali.
    if len(getattr(isi, "anak", [])) == 1 and \
            getattr(isi.anak[0], "anak", None):
        isi = isi.anak[0]
    tombol = [x for x in isi.anak if x.nomor == 1]
    assert len(tombol) == 1, \
        "tombol Jalan penyusun tidak tepat satu"
    mesin.panggil(layar.kelas, "onClick", [layar, tombol[0]])
    status = isi.anak[0].teks
    print("tahap2 penyusun Nusantara -> status %r "
          "(%.1f detik)" % (status, time.time() - mulai),
          flush=True)
    assert status.startswith("umum5 "), "tahap2 gagal: " + status
    assert "peringatan" not in status, \
        "tahap2 ada peringatan: " + status
    assert "hasil-umum5.apk" in mesin.berkas, \
        "tahap2 tanpa hasil-umum5.apk"
    apk = mesin.berkas["hasil-umum5.apk"]
    periksa_apk_tahap2(apk, kepala)
    return apk

def susun_dengan_der(a, kode, kunci_der, sertifikat_der):
    if a.dua_tahap:
        kepala = kepala_sumber(kode)
        assert kepala["nama"] == a.label, \
            "label argumen != kepala sumber"
        assert kepala["paket"] == a.paket, \
            "paket argumen != kepala sumber"
        if a.pakai_dex_penyusun:
            dex = dex_penyusun_tersimpan(a.dex_penyusun)
        else:
            dex = tahap1(a.dex_penyusun)
        return tahap2(dex, kode, kepala,
                      kunci_der, sertifikat_der)
    pasang_modul()
    import pkcs12_der, susun_gabungan
    folder_tmp = tempfile.mkdtemp(prefix="pla-der-")
    os.chmod(folder_tmp, 0o700)
    try:
        pkcs12_der.tulis_pribadi(
            os.path.join(folder_tmp, "kunci.der"), kunci_der)
        pkcs12_der.tulis_pribadi(
            os.path.join(folder_tmp, "sertifikat.der"),
            sertifikat_der)
        try:
            return susun_gabungan.susun_jadi_apk_dari_der(
                kode, folder_tmp, paket=a.paket,
                kode_versi=a.kode_versi,
                nama_versi=a.nama_versi)
        except ValueError as galat:
            # Penolakan program oleh cermin: pesan
            # Indonesianya diteruskan ke penangan
            # Ditolak satu baris di bawah.
            raise AssertionError(str(galat)) from None
    finally:
        pkcs12_der.shred_folder(folder_tmp)

def verifikasi_dan_tulis(a, apk, sidik_wajib=None):
    pasang_modul()
    import periksa_apk
    try:
        hasil = periksa_apk.periksa(apk, a.paket, a.label,
                                    sidik_wajib)
    except periksa_apk.Gagal as galat:
        sys.exit("gagal terang: verifikasi APK: %s" % galat)
    print("verifikasi APK v2 lulus: tanda %d byte, bit kunci "
          "%d, sidik blok %s, entri %s"
          % (hasil["panjang_tanda"], hasil["bit_kunci"],
             hasil["sidik_sertifikat_sha256"], hasil["entri"]))
    tulis_keluaran(a.keluaran, apk)

def mode_uji(a, kode):
    pasang_modul()
    import pkcs12_der
    openssl = pkcs12_der.cari_openssl()
    folder_tmp = tempfile.mkdtemp(prefix="pla-uji-")
    os.chmod(folder_tmp, 0o700)
    try:
        # Kunci uji TETAP di komputer ana (di luar repo/ZIP)
        # supaya bangun uji berikutnya menimpa yang lama tanpa
        # bentrok tanda tangan. Di CI folder ini tidak ada dan
        # dibuat baru; hasil CI hanya cadangan.
        folder_tetap = os.environ.get(
            "PLA_KUNCI_UJI_TETAP",
            os.path.expanduser("~/.pla-kunci-uji-tetap"))
        kunci_tetap = os.path.join(folder_tetap, "kunci.pem")
        sertifikat_tetap = os.path.join(
            folder_tetap, "sertifikat.der")
        if os.path.exists(kunci_tetap) and os.path.exists(
                sertifikat_tetap):
            kunci_pem = kunci_tetap
            perintah = []
        else:
            os.makedirs(folder_tetap, mode=0o700, exist_ok=True)
            kunci_pem = kunci_tetap
            perintah = [
                [openssl, "genrsa", "-traditional", "-out",
                 kunci_pem, "2048"]]
        for argumen in perintah + [
                [openssl, "rsa", "-in", kunci_pem, "-outform",
                 "DER", "-out",
                 os.path.join(folder_tmp, "kunci.der")],
                [openssl, "req", "-new", "-x509", "-key",
                 kunci_pem, "-days", "3650", "-subj",
                 "/CN=Nusantara Uji", "-outform", "DER",
                 "-out",
                 os.path.join(folder_tmp, "sertifikat.der")]]:
            subprocess.run(argumen, check=True,
                           capture_output=True)
        kunci_der = open(os.path.join(
            folder_tmp, "kunci.der"), "rb").read()
        if perintah:
            import shutil
            shutil.copyfile(os.path.join(
                folder_tmp, "sertifikat.der"), sertifikat_tetap)
            os.chmod(kunci_tetap, 0o600)
            os.chmod(sertifikat_tetap, 0o600)
        sertifikat_der = open(sertifikat_tetap, "rb").read()
    finally:
        pkcs12_der.shred_folder(folder_tmp)
    apk = susun_dengan_der(a, kode, kunci_der, sertifikat_der)
    verifikasi_dan_tulis(a, apk)

def keadaan_secret(env=None):
    # Hanya keberadaan nama yang dinilai; nilai tidak
    # dikembalikan, dicetak, atau dicatat di mana pun.
    env = os.environ if env is None else env
    kurang = [n for n in NAMA_SECRET if not env.get(n)]
    if not kurang:
        return "lengkap", []
    if len(kurang) == len(NAMA_SECRET):
        return "kosong", kurang
    return "sebagian", kurang

def mode_rilis_atau_uji(a, kode):
    keadaan, kurang = keadaan_secret()
    nama = os.path.basename(a.keluaran or "")
    if keadaan == "sebagian":
        sys.exit("rilis gagal terang: secret kunci bersama "
                 "sebagian, kurang: " + ", ".join(kurang) +
                 " (nama saja; lengkapi keempatnya atau "
                 "kosongkan semuanya untuk APK uji)")
    if keadaan == "kosong":
        if not nama.endswith("-uji.apk"):
            sys.exit("rilis gagal terang: tanpa secret hanya "
                     "APK uji yang boleh dibuat dan nama "
                     "keluaran wajib berakhiran -uji.apk, "
                     "bukan %s" % nama)
        print("rilis-atau-uji: tidak ada secret kunci "
              "bersama; membuat APK UJI bertanda kunci "
              "uji/debug sementara, BUKAN kunci bersama "
              "PLA, tidak masuk PLA Store")
        mode_uji(a, kode)
        return
    if nama.endswith("-uji.apk"):
        sys.exit("rilis gagal terang: secret lengkap tetapi "
                 "nama keluaran %s berakhiran -uji.apk; "
                 "rilis kunci bersama tidak boleh berlabel "
                 "uji" % nama)
    print("rilis-atau-uji: secret lengkap 4/4; rilis "
          "kunci bersama PLA")
    mode_rilis(a, kode)

def mode_rilis(a, kode):
    keadaan, kurang = keadaan_secret()
    if kurang:
        sys.exit("rilis gagal terang: secret kunci bersama "
                 "kurang: " + ", ".join(kurang))
    print("rilis: secret lengkap 4/4 (nilai tidak dicetak)")
    pasang_modul()
    import pkcs12_der
    sidik_env = os.environ.get("PLA_SIDIK_SERTIFIKAT_WAJIB")
    if sidik_env:
        sidik_wajib = pkcs12_der.normal_sidik(sidik_env)
        print("rilis: sidik wajib dari env "
              "PLA_SIDIK_SERTIFIKAT_WAJIB (uji lokal, bukan "
              "sidik resmi)")
    else:
        sidik_wajib = SIDIK_RESMI
        print("rilis: sidik wajib resmi PLA")
    if len(sidik_wajib) != 64:
        sys.exit("rilis gagal terang: sidik wajib bukan "
                 "SHA-256 64 heksa")
    teks_base64 = "".join(
        os.environ["PLA_KEYSTORE_BASE64"].split())
    try:
        isi_p12 = base64.b64decode(teks_base64, validate=True)
    except Exception:
        sys.exit("rilis gagal terang: PLA_KEYSTORE_BASE64 "
                 "bukan base64 sah")
    folder_tmp = tempfile.mkdtemp(prefix="pla-pkcs12-")
    os.chmod(folder_tmp, 0o700)
    try:
        jalur_p12 = os.path.join(folder_tmp, "pla-release.p12")
        pkcs12_der.tulis_pribadi(jalur_p12, isi_p12)
        print("rilis: PKCS#12 %d byte di tmp chmod 700/600"
              % len(isi_p12))
        hasil = pkcs12_der.buka_pkcs12(
            isi_p12, os.environ["PLA_KEYSTORE_PASSWORD"],
            os.environ["PLA_KEY_PASSWORD"],
            os.environ["PLA_KEY_ALIAS"], folder_tmp,
            pkcs12_der.cari_openssl())
        print("rilis: PKCS#12 terbuka: %s; alias tepat satu "
              "dari %d alias (%d bag)%s; kunci %d bit; bag "
              "kunci %s, bag sertifikat %s; metode kunci %s; "
              "SPKI cocok %d byte"
              % (hasil["mac"], hasil["jumlah_alias"],
                 hasil["jumlah_bag"],
                 " (cocok tanpa beda huruf besar/kecil)"
                 if hasil["alias_tanpa_beda_huruf"] else "",
                 hasil["bit_kunci"],
                 hasil["sumber_bag_kunci"],
                 hasil["sumber_bag_sertifikat"],
                 hasil["metode_kunci"], hasil["ukuran_spki"]))
        print("rilis: sidik sertifikat %s"
              % hasil["sidik_sertifikat"])
        if hasil["sidik_sertifikat"] != sidik_wajib:
            sys.exit("rilis gagal terang: sidik sertifikat "
                     "tidak cocok wajib %s; berhenti sebelum "
                     "susun" % sidik_wajib)
        print("rilis: sidik sertifikat cocok wajib")
        kunci_der = hasil["kunci_der"]
        sertifikat_der = hasil["sertifikat_der"]
    except pkcs12_der.Gagal as galat:
        sys.exit("rilis gagal terang: %s" % galat)
    finally:
        pkcs12_der.shred_folder(folder_tmp)
    print("rilis: tmp PKCS#12 di-shred")
    apk = susun_dengan_der(a, kode, kunci_der, sertifikat_der)
    verifikasi_dan_tulis(a, apk, sidik_wajib)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--uji", action="store_true")
    ap.add_argument("--rilis", action="store_true")
    ap.add_argument("--rilis-atau-uji", action="store_true")
    ap.add_argument("--dua-tahap", action="store_true")
    ap.add_argument("--tahap1-saja", action="store_true")
    ap.add_argument("--pakai-dex-penyusun", action="store_true")
    ap.add_argument("--dex-penyusun", default=os.path.join(
        AKAR, "hasil-ci/penyusun-nusantara.dex"))
    ap.add_argument("--sumber")
    ap.add_argument("--keluaran")
    ap.add_argument("--paket", default="id.pla.bahasa")
    ap.add_argument("--label", default="Nusantara")
    ap.add_argument("--kode-versi", type=int, default=10001)
    ap.add_argument("--nama-versi", default="0.8.0")
    a = ap.parse_args()
    if sum((a.uji, a.rilis, a.rilis_atau_uji)) > 1:
        sys.exit("pilih salah satu --uji, --rilis, atau "
                 "--rilis-atau-uji")
    if a.tahap1_saja and not a.dua_tahap:
        sys.exit("--tahap1-saja wajib bersama --dua-tahap")
    if a.pakai_dex_penyusun and not a.dua_tahap:
        sys.exit("--pakai-dex-penyusun wajib --dua-tahap")
    if a.tahap1_saja:
        if a.uji or a.rilis or a.rilis_atau_uji:
            sys.exit("--tahap1-saja tanpa "
                     "--uji/--rilis/--rilis-atau-uji")
        tahap1(a.dex_penyusun)
        print("CI DUA TAHAP TAHAP1 SAJA LULUS")
        return
    if not a.uji and not a.rilis and not a.rilis_atau_uji:
        sys.exit("pilih --uji, --tahap1-saja, --rilis, "
                 "atau --rilis-atau-uji")
    if not a.sumber or not a.keluaran:
        sys.exit("--sumber dan --keluaran wajib untuk "
                 "--uji/--rilis/--rilis-atau-uji")
    kode = siapkan_kode(a)
    if a.dua_tahap:
        kepala = kepala_sumber(kode)
        print("sumber %s %d byte sha256 %s kepala %r"
              % (a.sumber, len(kode.encode("utf-8")),
                 hashlib.sha256(
                     kode.encode("utf-8")).hexdigest(),
                 kepala), flush=True)
    if a.rilis:
        mode_rilis(a, kode)
    elif a.rilis_atau_uji:
        mode_rilis_atau_uji(a, kode)
    else:
        mode_uji(a, kode)
    if a.dua_tahap:
        print("CI DUA TAHAP LULUS")

if __name__ == "__main__":
    try:
        main()
    except AssertionError as galat:
        # Penolakan program/pemeriksaan: satu baris saja,
        # tanpa traceback; APK belum ditulis pada titik ini.
        pesan = " ".join(str(galat).split()) or \
            "pemeriksaan gagal"
        print("Ditolak: " + pesan, file=sys.stderr)
        sys.exit(1)
    except ValueError as galat:
        # Cermin menolak program galat dengan pesan
        # Indonesia berawalan "galat"; ValueError lain
        # adalah galat sungguhan dan tetap terang.
        pesan = " ".join(str(galat).split())
        if not pesan.startswith("galat"):
            raise
        print("Ditolak: " + pesan, file=sys.stderr)
        sys.exit(1)
