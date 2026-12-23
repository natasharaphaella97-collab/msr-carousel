import sys; sys.path.insert(0,'posts21b'); from _base import old
from helpers3 import *
o=old('p6'); C=PALETTE['night']
OUT="/home/claude/nl-out/v21b-12-31-pm-7-cairan"
SLIDES=[
 polaroid_cover("/home/claude/msr-carousel/_tools/nl/photos/g-bottles.jpg",C['bg'],C['ink'],"CONTOH HITUNGAN","7 cairan wajib, tiap klien kepake","8,6RB",C['acc'],"per klien ↗",tape='#D9F26A',tilt=5),
 sticky("Cairan kecil itu nggak gratis.","100 klien sebulan = ± Rp 860rb. Udah masuk harga belum?",C['bg'],paper='#D9F26A'),
 bottles("Biaya per klien",[("Cleanser","500"),("Dehydrator","700"),("Primer","800"),("Base gel","2.000"),("Top gel","2.500"),("Cuticle oil","600"),("Aseton","1.500")],"= Rp 8.600",C['bg'],C['ink']),
 compare_nails("Cairan saja, sebulan",("50 klien","430RB",0.45),("100 klien","860RB",0.9),'#222',C['ink'],'#9AD0C2',C['acc'],"belum gel warna, kapas, alat sekali pakai."),
 ask("Cairan apa yang paling cepat habis di studio kamu?","tulis di comment ↓",C['bg'],C['ink'],C['acc'],'?'),
]
CAP=o['CAP']; TITLE=o['TITLE']; ALT=o['ALT']
