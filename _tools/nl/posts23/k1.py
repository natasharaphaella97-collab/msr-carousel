import sys; sys.path.insert(0,"posts23"); from altgen import alt
from helpers3 import *
C=PALETTE['gift']
OUT="/home/claude/nl-out/v23-01-04-ig-ide-imlek"
SLIDES=[
 magazine_cover("/home/claude/msr-carousel/_tools/nl/photos/g-stiletto.jpg","NAIL LAB","EDISI IMLEK · 2027","Kuku Imlek yang nggak norak",[("01","Merah klasik + aksen emas"),("02","Red chrome"),("03","Motif angpao 1 jari"),("04","Hijau giok + emas")],pos="0% 100%",size="140% auto",acc="#FFD23F"),
 sticky("Imlek 6 Februari.","Merah & emas itu klasik buat Imlek. Mau beda? Hijau giok dengan sentuhan emas juga cantik.",C['bg'],paper='#FFF3D6'),
 editorial_list("IDE IMLEK","4 pilihan",[("Merah klasik + emas","aman, cocok semua acara"),("Red chrome","berkilau kayak cermin"),("Motif angpao","1 jari aja udah cukup"),("Hijau giok + emas","beda tapi tetap mewah")],'#FFF3E0','#3A1010','#C8102E'),
 calendar_page("FEBRUARI","6","SABTU · IMLEK 2027",["→ simpan ide yang kamu suka","→ DM buat booking dari sekarang"],'#FFE9C7','#3A1010','#C8102E'),
 ask("Kamu tim merah-emas atau hijau giok?","tulis di comment, atau DM buat booking ↓",C['bg'],C['ink'],C['acc'],'✦'),
]
CAP="Nail art Surabaya Barat: Imlek tahun ini jatuh Sabtu, 6 Februari 2027. Ini 4 ide kuku Imlek yang cantik tapi nggak norak: merah klasik + aksen emas, red chrome, motif angpao 1 jari, dan hijau giok + emas. Kamu tim merah-emas atau hijau giok? Tulis di comment, atau DM buat booking.\n#nailartsurabaya #naillabsurabaya #nailartimlek #nailartsurabayabarat #kukucantik"
TITLE="Kuku Imlek yang nggak norak"
ALT=alt("Nail art Surabaya Barat",["Ide kuku Imlek 2027 yang nggak norak","Imlek 6 Februari, merah emas atau hijau giok","Merah klasik emas, red chrome, motif angpao, hijau giok","Booking nail art Imlek Sabtu 6 Februari 2027","Tim merah emas atau hijau giok, DM buat booking"])
