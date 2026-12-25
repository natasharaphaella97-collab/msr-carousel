import sys; sys.path.insert(0,"posts22"); from altgen import alt
from helpers3 import *
C=PALETTE['plaid']
OUT="/home/claude/nl-out/v22-01-01-am-tren-2027-price-list"
SLIDES=[
 polaroid_cover("/home/claude/msr-carousel/_tools/nl/photos/h-jelly-black.jpg",C['bg'],C['ink'],"TREN 2027 · PINTEREST PREDICTS","Tren kuku 2027 udah masuk price list kamu?","+40RB",C['acc'],"per set, kalau dihitung ↗",pos='100% 100%',size='150% auto',tape='#FFC6D9'),
 sticky("Tren baru = waktu baru.","Jelly plaid, glitter pixie, kuku square, hijau moss. Ada yang nambah menit kerja, ada yang nggak. Yang nambah, harus nambah harga.",C['bg'],paper='#FFC6D9'),
 scoreboard("Papan skor tren 2027",[("Jelly plaid","+40","+40RB"),("Glitter pixie","+10","+13RB"),("Kuku square","+0","+0"),("Hijau moss/sage","+0","+0")],C['bg'],C['ink'],C['acc'],"menit × Rp 50rb/jam + bahan tambahan"),
 receipt("JELLY PLAID / SET",[("+40 mnt × 50rb/jam","33.000"),("Liner 3 warna","4.000"),("Jelly gel","3.000")],("TAMBAH","+40.000"),"JANGAN GRATIS",'#E9F1EA'),
 ask("Tren 2027 mana yang paling sering diminta klien kamu?","tulis di comment ↓",C['bg'],C['ink'],C['acc'],'✦'),
]
CAP="Nail art Surabaya Barat: Pinterest Predicts 2027 nyebut jelly plaid nails sebagai salah satu tren yang bakal naik. Jelly plaid nambah ± 40 menit kerja, jadi harusnya ada tambahan ± Rp 40rb per set. Glitter pixie ± Rp 13rb, kuku square dan warna hijau moss nggak nambah waktu. Ini contoh hitungan ya, ganti pakai angka studio kamu. Tren mana yang paling sering diminta klien kamu?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #trenkuku2027 #bisnisnailart"
TITLE="Tren kuku 2027 udah masuk price list kamu?"
ALT=alt("Nail art Surabaya Barat",["Tren kuku 2027 jelly plaid tambah Rp 40rb per set","Tren baru tambah waktu kerja harus tambah harga","Papan skor tren 2027: jelly plaid, glitter pixie, kuku square, hijau moss","Hitungan tambahan jelly plaid Rp 40rb per set","Tren kuku 2027 yang paling sering diminta klien"])
