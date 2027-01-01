import sys; sys.path.insert(0,"posts24"); from altgen import alt
from helpers3 import *
C=PALETTE['sage']
OUT="/home/claude/nl-out/v24-01-09-ig-tangan-musim-hujan"
SLIDES=[
 magazine_cover("/home/claude/msr-carousel/_tools/nl/photos/h-emboss-floral.jpg","NAIL LAB","EDISI MUSIM HUJAN","Tangan kering pas musim hujan?",[("01","Sering cuci tangan"),("02","AC seharian"),("03","Lupa pakai cuticle oil")],pos='100% 100%',size='160% auto',acc='#CFE6C8'),
 sticky("Musim hujan, tangan justru gampang kering.","Sering cuci tangan & seharian di ruang AC bikin kulit dan kutikula cepat kering.",C['bg'],paper='#FFFFFF'),
 editorial_list("RAWAT TANGAN","3 langkah kecil",[("Hand cream","habis cuci tangan, tiap kali"),("Cuticle oil","oles malam sebelum tidur"),("Sarung tangan","pas cuci piring & bersih-bersih")],C['bg'],C['ink'],C['acc']),
 stamp_checklist("Tanda kutikula perlu dirawat",["Kulit pinggir kuku ngelupas","Ada kulit kecil yang nyangkut","Kuku kelihatan kusam","Gel cepat ngangkat"],"RAWAT",C['bg'],C['ink'],stampc='#3E7D4F'),
 ask("Kamu lebih sering lupa hand cream atau cuticle oil?","tulis di comment, atau DM buat booking ↓",C['bg'],C['ink'],C['acc'],'?'),
]
CAP="Nail studio Surabaya: Musim hujan justru bikin tangan gampang kering, apalagi kalau sering cuci tangan dan seharian di ruang AC. Rawat pakai 3 langkah kecil: hand cream habis cuci tangan, cuticle oil sebelum tidur, dan sarung tangan pas cuci piring. Kamu lebih sering lupa yang mana? Tulis di comment, atau DM buat booking.\n#nailartsurabaya #naillabsurabaya #rawattangan #nailstudiosurabaya #cuticleoil"
TITLE="Tangan kering pas musim hujan?"
ALT=alt("Nail studio Surabaya",["Tangan kering pas musim hujan","Sering cuci tangan dan AC bikin kutikula kering","3 langkah: hand cream, cuticle oil, sarung tangan","Tanda kutikula perlu dirawat","Lupa hand cream atau cuticle oil, DM buat booking"])
