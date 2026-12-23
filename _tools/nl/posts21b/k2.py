import sys; sys.path.insert(0,'posts21b'); from _base import old
from helpers3 import *
o=old('k2'); C=PALETTE['sage']
OUT="/home/claude/nl-out/v21b-12-30-ig-kuku-pendek"
SLIDES=[
 magazine_cover("/home/claude/msr-carousel/_tools/nl/photos/h-liner.jpg","NAIL LAB","EDISI KUKU PENDEK","Pendek itu justru paling chic",[("4","ide desain yang awet"),("+","tips biar makin cantik")],pos='100% 100%',size='150% auto',acc='#E2F0C8'),
 sticky("Nggak harus panjang biar kelihatan rapi.","Kuku pendek justru awet, nggak gampang patah, dan aman buat kerja tiap hari.",C['bg'],paper='#FFFFFF'),
 editorial_list("4 IDE","Kuku pendek",[("Micro french","garis ujung tipis"),("Jelly bening","glossy, ringan"),("Chrome tipis","kilau halus"),("Dot minimalis","1–2 aksen kecil")],C['bg'],C['ink'],C['acc']),
 stamp_checklist("Biar makin cantik",["Bentuk squoval atau round","Warna nude atau sheer","Aksen cuma di 1–2 jari","Rawat kutikula tiap hari"],"CHIC",C['bg'],C['ink'],stampc='#5B6F3A'),
 ask("Kamu lebih suka pendek atau panjang?","tulis di comment, atau DM buat booking ↓",C['bg'],C['ink'],C['acc'],'✦'),
]
CAP=o['CAP']; TITLE=o['TITLE']; ALT=o['ALT']
