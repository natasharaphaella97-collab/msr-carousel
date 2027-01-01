import sys; sys.path.insert(0,"posts24"); from altgen import alt
from helpers3 import *
C=PALETTE['blush']
OUT="/home/claude/nl-out/v24-01-07-ig-ide-valentine"
SLIDES=[
 magazine_cover("/home/claude/msr-carousel/_tools/nl/photos/h-embo-chrome.jpg","NAIL LAB","EDISI VALENTINE · 2027","Kuku Valentine yang manis, nggak lebay",[("01","Pink milky + hati kecil"),("02","Merah klasik"),("03","French tip merah"),("04","Chrome pink")],pos="100% 100%",size="150% auto",acc='#FFC2D4'),
 sticky("Valentine hari Minggu, 14 Februari.","Mau date, dinner, atau sekadar self-love, kuku cantik bikin makin pede.",C['bg'],paper='#FFFFFF'),
 editorial_list("IDE VALENTINE","4 pilihan",[("Pink milky + hati","manis, cocok dipakai kerja"),("Merah klasik","nggak pernah salah"),("French tip merah","rapi tapi tetap berani"),("Chrome pink","berkilau pas kena lampu")],'#FFF1F5','#3A1020','#E84A7F'),
 calendar_page("FEBRUARI","14","MINGGU · VALENTINE",["→ simpan ide yang kamu suka","→ DM buat booking dari sekarang"],'#FFE3EC','#3A1020','#E84A7F'),
 ask("Kamu tim pink atau tim merah?","tulis di comment, atau DM buat booking ↓",C['bg'],C['ink'],C['acc'],'✦'),
]
CAP="Nail art Surabaya Barat: Valentine tahun ini jatuh hari Minggu, 14 Februari 2027. Ini 4 ide kuku Valentine yang manis tapi nggak lebay: pink milky + hati kecil, merah klasik, french tip merah, dan chrome pink. Kamu tim pink atau tim merah? Tulis di comment, atau DM buat booking.\n#nailartsurabaya #naillabsurabaya #nailartvalentine #nailartsurabayabarat #kukucantik"
TITLE="Kuku Valentine yang manis, nggak lebay"
ALT=alt("Nail art Surabaya Barat",["Ide kuku Valentine 2027 manis nggak lebay","Valentine Minggu 14 Februari","Pink milky hati, merah klasik, french merah, chrome pink","Booking nail art Valentine 14 Februari","Tim pink atau tim merah, DM buat booking"])
