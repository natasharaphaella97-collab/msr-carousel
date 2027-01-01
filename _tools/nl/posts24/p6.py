import sys; sys.path.insert(0,"posts24"); from altgen import alt
from helpers3 import *
C=PALETTE['coral']
OUT="/home/claude/nl-out/v24-01-09-pm-pijat-tangan"
SLIDES=[
 photo_cover("/home/claude/msr-carousel/_tools/nl/photos/h-almond.jpg",C['bg'],C['ink'],"SERING DIGRATISIN","Pijat tangan 10 menit buat semua klien","920RB",None,"hilang sebulan ↗",pos='100% 100%',size='170% auto'),
 sticky("Bonus kecil, dikali 104 klien.","10 menit pijat + lotion kelihatan sepele. Sebulan itu 17 jam kerja yang nggak kebayar.",C['bg'],paper='#FFFFFF'),
 calculator("Pijat tangan gratis sebulan","(10 mnt × 50.000/jam + lotion 500) × 104","920.000","4 klien sehari × 26 hari",C['bg'],C['ink'],C['acc']),
 menu_board("Jadi add-on, bukan bonus",[("Pijat tangan","10 menit + lotion","10rb",True),("Hand spa","rendam, scrub, pijat 20 menit","25rb",False),("Paraffin","kalau kamu punya alatnya","35rb",False)],"contoh harga · ganti pakai angka studio kamu",C['bg'],C['ink']),
 ask("Pijat tangan di studio kamu gratis atau bayar?","jawab gratis / bayar ↓",C['bg'],C['ink'],'#FFE27A','?'),
]
CAP="Harga nail art Surabaya: Pijat tangan 10 menit kelihatan cuma bonus kecil. Tapi kalau dikasih ke 104 klien sebulan, itu ± 17 jam kerja + lotion = ± Rp 920rb. Jadikan add-on, bukan bonus. Ini contoh hitungan ya, ganti pakai angka studio kamu. Pijat tangan di studio kamu gratis atau bayar?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart #handspa"
TITLE="Pijat tangan gratis = Rp 920rb hilang"
ALT=alt("Harga nail art Surabaya",["Pijat tangan gratis hilang Rp 920rb sebulan","Bonus kecil dikali 104 klien jadi 17 jam","Hitungan pijat tangan gratis Rp 920.000","Jadi add-on: pijat 10rb, hand spa 25rb, paraffin 35rb","Pijat tangan gratis atau bayar"])
