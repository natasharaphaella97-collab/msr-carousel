import sys; sys.path.insert(0,'posts21b'); from _base import old
from helpers3 import *
o=old('p3'); C=PALETTE['butter']
OUT="/home/claude/nl-out/v21b-12-30-am-extension-120"
SLIDES=[
 polaroid_cover("/home/claude/msr-carousel/_tools/nl/photos/h-emboss-floral.jpg",C['bg'],C['ink'],"CONTOH HITUNGAN","Extension dijual Rp&nbsp;120rb?","−1,1JT",C['acc'],"kurang tiap bulan ↗",pos='100% 100%',size='150% auto',tape='#C2416B'),
 sticky("Kurang Rp 55rb per klien.","Kelihatan kecil. Tapi 20 klien extension sebulan = ± Rp 1,1 juta yang nggak pernah masuk.",C['bg'],paper='#FFFFFF'),
 receipt("1 SET EXTENSION",[("Waktu 2 jam × 50rb","100.000"),("Tips + gel + top","35.000"),("Untung 30%","40.000")],("HARGA SEHAT","175.000"),"Rp 175RB",'#F7D488',stampc='#C2416B'),
 compare_nails("Pendapatan 20 klien sebulan",("Dijual Rp 120rb","2,4JT",0.55),("Harga sehat Rp 175rb","3,5JT",0.85),C['bg'],C['ink'],'#F4A261',C['acc'],"kerjaannya sama persis."),
 ask("Extension di studio kamu sekarang berapa?","tulis di comment ↓",C['bg'],C['ink'],C['acc'],'Rp?'),
]
CAP=o['CAP']; TITLE=o['TITLE']; ALT=o['ALT']
