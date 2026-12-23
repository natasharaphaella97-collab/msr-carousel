from helpers2 import *
import sys; sys.path.insert(0,'posts21'); from altgen import alt
THEME=THEMES['butter']
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-emboss-floral.jpg"; POS="100% 100%"; STRIPSIZE="150% auto"
OUT="/home/claude/nl-out/v21-12-30-am-extension-120"
TAG="CONTOH HITUNGAN"
HEADLINE="Extension dijual Rp&nbsp;120rb?"
BIG="−Rp&nbsp;1,1&nbsp;jt"; BIGSIZE=170; BIGSUB="kurang tiap bulan"
SLIDES=[
 hook("20 klien extension sebulan, masing-masing <em>kurang Rp 55rb</em>.","Kecil per klien. Sebulan jadi ± Rp 1,1 juta."),
 notes("1 set extension",[("Waktu 2 jam × Rp 50rb","Rp 100rb"),("Tips + gel + top","Rp 35rb"),("Untung 30%","Rp 40rb")],("Harga sehat","± Rp 175rb"),"Contoh hitungan"),
 versus("Selisih sebulan",("Dijual Rp 120rb","Rp 2,4 jt","20 klien"),("Harga sehat Rp 175rb","Rp 3,5 jt","20 klien"),"Selisihnya ± Rp 1,1 juta, dengan kerjaan yang sama persis."),
 ask("Extension di studio kamu sekarang <em>berapa</em>?"),
]
CAP="Harga extension kuku: Extension dijual Rp 120rb kelihatan wajar. Tapi kalau dihitung waktu 2 jam + bahan + untung, harga sehatnya ± Rp 175rb. Kali 20 klien sebulan, selisihnya ± Rp 1,1 juta. Ini contoh hitungan ya, ganti pakai angka studio kamu. Extension kamu sekarang berapa?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #nailextension #bisnisnailart"
TITLE="Extension Rp 120rb? Kurang Rp 1,1 juta sebulan"
ALT=alt("Harga extension kuku",["Extension dijual Rp 120rb kurang Rp 1,1 juta sebulan","20 klien kurang Rp 55rb per klien","Harga sehat extension Rp 175rb","Rp 2,4 juta vs Rp 3,5 juta sebulan","Harga extension di studio kamu"])
