import sys; sys.path.insert(0,"posts22"); from altgen import alt
from helpers3 import *
C=PALETTE['moss']
OUT="/home/claude/nl-out/v22-01-01-ig-warna-2027"
SLIDES=[
 magazine_cover("/home/claude/msr-carousel/_tools/nl/photos/h-liner.jpg","NAIL LAB","EDISI JANUARI · 2027","Warna & motif kuku 2027",[("01","Hijau moss & sage"),("02","Jelly plaid"),("03","Glitter pixie"),("04","Pink & white klasik")],pos='100% 100%',size='150% auto',acc='#DCE8B5'),
 sticky("Tahun baru, kuku baru?","Ini 4 warna & motif yang diprediksi rame di 2027 — dari yang kalem sampai yang paling playful.",C['bg'],paper='#FFFFFF'),
 editorial_list("TREN 2027","4 pilihan",[("Hijau moss & sage","kalem, adem, cocok kerja"),("Jelly plaid","motif kotak-kotak bening"),("Glitter pixie","kilau halus, nggak norak"),("Pink & white klasik","rapi, bersih, elegan")],C['bg'],C['ink'],C['acc']),
 calendar_page("JANUARI","1","2027 · KUKU BARU",["→ simpan foto yang kamu suka","→ DM buat booking slot awal tahun"],'#E9EEDD','#26301C','#4F6B3A'),
 ask("Kamu tim yang mana?","tulis di comment, atau DM buat booking ↓",C['bg'],C['ink'],C['acc'],'✦'),
]
CAP="Nail art Surabaya Barat: Tahun baru, kuku baru? Ini 4 warna & motif yang diprediksi rame di 2027: hijau moss & sage, jelly plaid, glitter pixie, dan pink & white klasik. Kamu tim yang mana? Tulis di comment, atau DM buat booking.\n#nailartsurabaya #naillabsurabaya #trenkuku2027 #nailartsurabayabarat #kukucantik"
TITLE="Warna & motif kuku 2027"
ALT=alt("Nail art Surabaya Barat",["Warna dan motif kuku 2027","Tahun baru kuku baru, 4 tren 2027","Hijau moss, jelly plaid, glitter pixie, pink and white klasik","Booking kuku baru awal Januari 2027","Pilih tren kuku 2027, DM buat booking"])
