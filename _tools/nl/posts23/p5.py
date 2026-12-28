import sys; sys.path.insert(0,"posts23"); from altgen import alt
from helpers3 import *
C=PALETTE['blush']
OUT="/home/claude/nl-out/v23-01-06-am-stiker-kuku"
SLIDES=[
 polaroid_cover("/home/claude/msr-carousel/_tools/nl/photos/h-emboss-floral.jpg",C['bg'],C['ink'],"SERING DIANGGAP MURAH","Cuma tempel stiker kuku? Tetap 25 menit kerja","−14RB",C['acc'],"kalau dijual 15rb ↗",pos='100% 100%',size='160% auto',tape='#F4A3B8'),
 sticky("Bahan murah ≠ kerja murah.","Stiker cuma ± Rp 6rb per lembar. Tapi rapihin kuku, tempel 10 jari, potong sisa, top coat tetap 25 menit.",C['bg'],paper='#FFFFFF'),
 compare_nails("Waktu kerja",("Stiker 10 jari","25 MNT",0.55),("Gel polos","45 MNT",1.0),C['bg'],C['ink'],'#F4A3B8','#B8325E',note="hampir setengah gel polos!"),
 menu_board("Price list stiker",[("Stiker 10 jari","25 mnt + stiker 6rb","29rb",True),("Stiker aksen 2 jari","8 mnt + stiker 6rb","13rb",False),("Di atas gel polos","+15 mnt + stiker","+19rb",False)],"contoh hitungan · ganti pakai angka studio kamu",C['bg'],C['ink']),
 ask("Kamu jual stiker kuku berapa?","tulis di comment ↓",C['bg'],C['ink'],C['acc'],'✦'),
]
CAP="Kursus nail art Surabaya: Stiker kuku cuma ± Rp 6rb per lembar, tapi kerjanya tetap ± 25 menit. Dihitung waktu + stiker + top coat, ongkosnya ± Rp 29rb untuk 10 jari. Dijual Rp 15rb artinya nombok ± Rp 14rb. Ini contoh hitungan ya, ganti pakai angka studio kamu. Kamu jual stiker kuku berapa?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #stikerkuku #bisnisnailart"
TITLE="Tempel stiker kuku tetap 25 menit"
ALT=alt("Kursus nail art Surabaya",["Stiker kuku dijual Rp 15rb nombok Rp 14rb","Bahan stiker murah tapi kerja 25 menit","Waktu kerja stiker 25 menit vs gel polos 45 menit","Price list stiker: 10 jari Rp 29rb, aksen Rp 13rb","Jual stiker kuku berapa"])
