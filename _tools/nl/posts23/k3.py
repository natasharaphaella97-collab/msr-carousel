import sys; sys.path.insert(0,"posts23"); from altgen import alt
from helpers3 import *
C=PALETTE['butter']
OUT="/home/claude/nl-out/v23-01-06-ig-kuku-kantor"
SLIDES=[
 magazine_cover("/home/claude/msr-carousel/_tools/nl/photos/h-liner.jpg","NAIL LAB","EDISI BALIK KERJA","Kuku aman buat balik kerja",[("01","Nude polos"),("02","French tipis"),("03","Milky pink"),("04","Aksen 1 jari")],pos='100% 100%',size='150% auto',acc='#FFE7A3'),
 sticky("Libur selesai, kuku tetap cantik.","Pilih desain yang rapi dilihat di kantor, tapi tetap kamu banget.",C['bg'],paper='#FFFFFF'),
 editorial_list("BALIK KERJA","4 desain aman",[("Nude polos","bersih, cocok semua outfit"),("French tipis","klasik, kelihatan rapi"),("Milky pink","kalem, nggak mencolok"),("Aksen 1 jari","kecil tapi tetap seru")],C['bg'],C['ink'],C['acc']),
 calendar_page("JANUARI","6","RABU · BALIK KERJA",["→ simpan desain yang kamu suka","→ DM buat booking slot pulang kerja"],'#FFF6D8','#1E1A17','#C2416B'),
 ask("Kantor kamu bebas nail art atau harus kalem?","tulis di comment, atau DM buat booking ↓",C['bg'],C['ink'],C['acc'],'✦'),
]
CAP="Harga gel polish: Libur selesai, waktunya balik kerja. Ini 4 desain kuku yang rapi buat kantor tapi tetap cantik: nude polos, french tipis, milky pink, dan aksen 1 jari. Kantor kamu bebas nail art atau harus kalem? Tulis di comment, atau DM buat booking.\n#nailartsurabaya #naillabsurabaya #nailartkantor #gelpolish #kukucantik"
TITLE="Kuku aman buat balik kerja"
ALT=alt("Harga gel polish",["Kuku aman buat balik kerja","Libur selesai kuku tetap cantik","4 desain kantor: nude polos, french tipis, milky pink, aksen 1 jari","Booking slot pulang kerja Januari","Kantor bebas nail art atau harus kalem"])
