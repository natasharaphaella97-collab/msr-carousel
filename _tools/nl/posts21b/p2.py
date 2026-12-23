import sys; sys.path.insert(0,'posts21b'); from _base import old
from helpers3 import *
o=old('p2'); C=PALETTE['tag']
OUT="/home/claude/nl-out/v21b-12-29-pm-harga-kemurahan"
SLIDES=[
 price_tag_cover("/home/claude/msr-carousel/_tools/nl/photos/h-almond.jpg",C['bg'],C['ink'],"CEK DIRI DULU","5 tanda harga kamu kemurahan","Rp 0","sisa buat gaji kamu",pos='50% 55%'),
 sticky("Full booking, tapi saldo nggak nambah?","Bukan kamu kurang kerja keras. Bisa jadi harganya yang kemurahan.",C['bg'],paper='#FFD6E0'),
 stamp_checklist("5 tandanya",["Full booking, saldo nggak nambah","Klien nggak pernah nawar","Gel polos di bawah Rp 85rb","Belum bisa gaji diri Rp 3 jt","Harga masih sama dari 2025"],"KEMURAHAN",C['bg'],C['ink']),
 receipt("PATOKAN GEL POLOS",[("Bahan","15.000"),("Waktu 60 mnt × 50rb/jam","50.000"),("Untung 30%","20.000")],("MINIMAL","85.000"),"MINIMAL",C['bg'],stampc='#FF8FB1'),
 ask("Dari 5 tanda ini, kamu kena berapa?","jawab angka aja di comment ↓",C['bg'],C['ink'],C['acc'],'5?'),
]
CAP=o['CAP']; TITLE=o['TITLE']; ALT=o['ALT']
