import sys; sys.path.insert(0,"posts23"); from altgen import alt
from helpers3 import *
C=PALETTE['coral']
OUT="/home/claude/nl-out/v23-01-06-pm-beda-warna"
SLIDES=[
 polaroid_cover("/home/claude/msr-carousel/_tools/nl/photos/h-jelly-black.jpg",C['bg'],C['ink'],"TREN MISMATCHED","10 jari beda warna = harga 1 warna?","+14RB",'#FFFFFF',"per set ↗",pos='100% 100%',size='150% auto',tape='#FFE27A'),
 sticky("Beda warna = buka-tutup botol.","Tiap warna ganti kuas, bersihin, cek rata. 10 warna bisa nambah ± 15 menit kerja.",C['bg'],paper='#FFFFFF'),
 scoreboard("Papan skor warna",[("1 warna","+0","+0"),("2 warna selang","+5","+4RB"),("5 warna","+10","+9RB"),("10 warna beda","+15","+14RB")],C['bg'],C['ink'],'#FFE27A',"menit × Rp 50rb/jam + sisa gel di kuas"),
 ask("Klien kamu paling sering minta berapa warna?","tulis angkanya di comment ↓",C['bg'],C['ink'],'#FFE27A','✦'),
]
CAP="Nail art Surabaya Barat: Kuku mismatched (tiap jari beda warna) kelihatan simpel, tapi tiap warna ganti kuas, bersihin, dan cek rata. 10 warna bisa nambah ± 15 menit, jadi tambahan ± Rp 14rb per set. Ini contoh hitungan ya, ganti pakai angka studio kamu. Klien kamu paling sering minta berapa warna?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #gelpolish #bisnisnailart"
TITLE="10 jari beda warna = harga 1 warna?"
ALT=alt("Nail art Surabaya Barat",["Kuku 10 jari beda warna tambah Rp 14rb per set","Beda warna tambah 15 menit kerja","Papan skor warna: 1, 2, 5, 10 warna","Klien minta berapa warna"])
