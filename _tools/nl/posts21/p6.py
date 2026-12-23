from helpers2 import *
import sys; sys.path.insert(0,'posts21'); from altgen import alt
THEME=THEMES['ink']
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/g-bottles.jpg"; POS="50% 50%"
OUT="/home/claude/nl-out/v21-12-31-pm-7-cairan"
TAG="CONTOH HITUNGAN"
HEADLINE="7 cairan wajib, tiap klien kepake"
BIG="Rp&nbsp;8,6rb"
SLIDES=[
 hook("Cairan kecil yang kamu pakai tiap klien itu <em>nggak gratis</em>.","100 klien sebulan = ± Rp 860rb. Udah masuk harga belum?"),
 notes("Biaya per klien",[("Cleanser","Rp 500"),("Dehydrator","Rp 700"),("Primer","Rp 800"),("Base gel","Rp 2.000"),("Top gel","Rp 2.500"),("Cuticle oil","Rp 600"),("Aseton (remove)","Rp 1.500")],("Total","± Rp 8,6rb"),"Contoh hitungan"),
 versus("Sebulan",("50 klien","Rp 430rb","cairan saja"),("100 klien","Rp 860rb","cairan saja"),"Belum termasuk gel warna, kapas, dan alat sekali pakai."),
 ask("Cairan apa yang <em>paling cepat habis</em> di studio kamu?"),
]
CAP="Nail supply Surabaya: Cleanser, dehydrator, primer, base, top, cuticle oil, dan aseton kepake di tiap klien. Kalau dihitung, ± Rp 8,6rb per klien atau ± Rp 860rb buat 100 klien sebulan. Ini contoh hitungan ya, harga bisa beda di supplier kamu. Cairan apa yang paling cepat habis di studio kamu?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #nailartsupply #bisnisnailart"
TITLE="7 cairan wajib: Rp 8,6rb tiap klien"
ALT=alt("Nail supply Surabaya",["7 cairan wajib nail art Rp 8,6rb tiap klien","Cairan tiap klien nggak gratis, Rp 860rb sebulan","Cleanser, dehydrator, primer, base, top, cuticle oil, aseton per klien","50 klien Rp 430rb, 100 klien Rp 860rb","Cairan yang paling cepat habis"])
