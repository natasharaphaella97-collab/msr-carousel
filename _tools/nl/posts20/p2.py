from helpers import *
import sys; sys.path.insert(0,'posts20'); from altgen import alt
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/g-bottles.jpg"; POS="50% 50%"; TOP=0.16
OUT="/home/claude/nl-out/v20-12-26-pm-kerja-8-jam"
HEADLINE="<span>Kerja 8 jam,<br></span><span class='pk'>yang kebayar cuma 5</span>"
SLIDES=[
 hook2("3 jam sehari habis buat kerjaan yang <em>nggak ada harganya</em>.","Kali 26 hari, itu ± Rp 3,9 juta waktu kamu sebulan."),
 steps("3 jam yang nggak kebayar",["Bales chat & DM · 60 menit","Beres meja & steril · 40 menit","Konsultasi desain · 30 menit","Remove/repair gratis · 30 menit","Nunggu klien telat · 20 menit"]),
 item("=","180 menit sehari","3 jam × Rp 50rb × 26 hari = ± Rp 3,9 juta sebulan yang belum masuk harga."),
 ctx("Solusinya","Masukin ke harga:","4 klien sehari = ± Rp 37rb per klien. Atau potong waktunya: katalog sebelum datang, DP, remove berbayar."),
 cta("Dari 5 ini, mana yang <em>paling makan waktu</em> kamu?","Tulis jawabanmu di comment ↓"),
]
CAP="Nail studio Surabaya: Kerja 8 jam sehari, tapi 3 jam habis buat bales chat, beres meja, konsultasi, dan nunggu klien. Kali 26 hari, itu ± Rp 3,9 juta waktu kamu yang belum masuk harga. Ini contoh hitungan ya. Dari 5 ini, mana yang paling makan waktu kamu?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart"
TITLE="Kerja 8 jam, yang kebayar cuma 5"
ALT=alt("Nail studio Surabaya",["Kerja 8 jam yang kebayar cuma 5 jam","3 jam sehari nggak kebayar, Rp 3,9 juta sebulan","Chat 60 menit, steril 40, konsultasi 30, remove gratis 30, klien telat 20","180 menit kali Rp 50rb kali 26 hari","Masukin ke harga Rp 37rb per klien","Kerjaan yang paling makan waktu"])
