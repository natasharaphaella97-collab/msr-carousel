from helpers2 import *
import sys; sys.path.insert(0,'posts21'); from altgen import alt
THEME=THEMES['mint']
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/katalog/gel-color.jpg"; POS="50% 50%"
OUT="/home/claude/nl-out/v21-12-30-pm-gaji-4-klien"
TAG="CONTOH HITUNGAN"
HEADLINE="4 klien sehari, gaji kamu sebenarnya"
BIG="±&nbsp;Rp&nbsp;5,1&nbsp;jt"; BIGSIZE=150
SLIDES=[
 hook("Omzet Rp 12 juta sebulan <em>bukan gaji kamu</em>.","Potong bahan, sewa, alat, dan tabungan dulu. Baru ketahuan sisanya."),
 notes("Omzet sebulan",[("4 klien × Rp 120rb","Rp 480rb/hari"),("× 26 hari kerja","Rp 12,48 jt")],("Omzet","Rp 12,48 jt"),"Contoh hitungan"),
 notes("Potongan",[("Bahan 25%","−Rp 3,12 jt"),("Sewa + listrik","−Rp 2,5 jt"),("Alat & lain-lain","−Rp 0,5 jt"),("Tabungan 20% sisa","−Rp 1,27 jt")],("Gaji kamu","± Rp 5,1 jt"),"Contoh hitungan"),
 ask("Kamu udah <em>gaji diri sendiri</em> tiap bulan belum?"),
]
CAP="Nail studio Surabaya: 4 klien sehari kelihatan omzetnya Rp 12 juta sebulan. Tapi setelah potong bahan, sewa, alat, dan tabungan, gaji kamu sendiri ± Rp 5,1 juta. Ini contoh hitungan ya, ganti pakai angka studio kamu. Kamu udah gaji diri sendiri tiap bulan belum?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart"
TITLE="4 klien sehari, gaji kamu sebenarnya berapa?"
ALT=alt("Nail studio Surabaya",["4 klien sehari gaji nailist Rp 5,1 juta","Omzet Rp 12 juta bukan gaji kamu","Omzet 4 klien kali Rp 120rb kali 26 hari","Potong bahan, sewa, alat, tabungan sisa Rp 5,1 juta","Gaji diri sendiri tiap bulan"])
