import sys; sys.path.insert(0,"posts22"); from altgen import alt
from helpers3 import *
C=PALETTE['cafe']
OUT="/home/claude/nl-out/v22-01-03-am-price-list-menu"
SLIDES=[
 polaroid_cover("/home/claude/msr-carousel/_tools/nl/photos/katalog/gel-color.jpg",C['bg'],C['ink'],"PRICE LIST = MENU","Bikin price list kayak menu kafe","+1JT",C['acc'],"tanpa nambah klien ↗",size='contain',tape='#E7B98B'),
 sticky("Klien jarang pilih yang paling murah kalau ada pilihan tengah.","Kasih 3 pilihan yang jelas bedanya. Yang tengah biasanya paling sering dipilih.",C['bg'],paper='#FFFFFF'),
 menu_board("~ Menu Kuku ~",[("Gel polos","1 warna, rapi","85rb",False),("Gel + aksen","2 jari nail art simpel","120rb",True),("Full art","10 jari desain","165rb",False)],"contoh harga ya, ganti pakai price list kamu",C['bg'],C['ink']),
 receipt("KALAU 30% NAIK KE TENGAH",[("100 klien × 30%","30 klien"),("× selisih 35rb","1.050.000")],("TAMBAH/BLN","1.050.000"),"MENU",C['bg'],stampc='#8A5A35'),
 ask("Price list kamu sekarang ada berapa pilihan?","jawab 1 / 2 / 3+ ↓",C['bg'],C['ink'],C['acc'],'☕'),
]
CAP="Harga nail art Surabaya: Bikin price list kayak menu kafe. Kasih 3 pilihan yang jelas bedanya (gel polos, gel + aksen, full art). Kalau 30% dari 100 klien naik ke pilihan tengah, tambahannya ± Rp 1 juta sebulan tanpa nambah klien. Ini contoh hitungan ya, ganti pakai harga studio kamu. Price list kamu sekarang ada berapa pilihan?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #pricelistnailart #bisnisnailart"
TITLE="Bikin price list kayak menu kafe"
ALT=alt("Harga nail art Surabaya",["Price list nail art kayak menu kafe tambah Rp 1 juta","3 pilihan, yang tengah paling sering dipilih","Menu kuku: gel polos 85rb, gel aksen 120rb, full art 165rb","30 klien naik ke tengah tambah Rp 1,05 juta sebulan","Price list kamu ada berapa pilihan"])
