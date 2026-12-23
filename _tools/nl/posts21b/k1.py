import sys; sys.path.insert(0,'posts21b'); from _base import old
from helpers3 import *
o=old('k1'); C=PALETTE['blush']
OUT="/home/claude/nl-out/v21b-12-29-ig-tren-2027"
SLIDES=[
 magazine_cover("/home/claude/msr-carousel/_tools/nl/photos/h-jelly-black.jpg","NAIL LAB","EDISI TAHUN BARU · 2027","Kuku yang bakal rame tahun depan",[("01","Jelly nails"),("02","Mismatched kalem"),("03","Tortoise shell"),("04","Micro french")],pos='100% 100%',size='150% auto'),
 sticky("Mau ganti kuku buat tahun baru?","Ini 4 model yang diprediksi rame di 2027. Cocok buat yang bosen gel polos.",C['bg'],paper='#FFFFFF'),
 editorial_list("TREN 2027","4 model kuku",[("Jelly nails","bening, glossy, ringan"),("Mismatched kalem","beda warna tiap jari"),("Tortoise shell","motif cokelat hangat"),("Micro french","garis ujung super tipis")],C['bg'],C['ink'],C['acc']),
 editorial_list("COCOK BUAT SIAPA?","Pilih yang kamu banget",[("Jelly","suka simpel tapi beda"),("Mismatched","bosen 1 warna"),("Tortoise","kulit sawo matang"),("Micro french","kuku pendek, kerja kantor")],'#FFF6F0',C['ink'],C['acc']),
 ask("Kamu mau coba yang mana?","tulis di comment, atau DM buat booking ↓",C['bg'],C['ink'],C['acc'],'✦'),
]
CAP=o['CAP']; TITLE=o['TITLE']; ALT=o['ALT']
