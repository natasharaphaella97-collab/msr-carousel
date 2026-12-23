import sys; sys.path.insert(0,'posts21b'); from _base import old
from helpers3 import *
o=old('p4'); C=PALETTE['mint']
OUT="/home/claude/nl-out/v21b-12-30-pm-gaji-4-klien"
SLIDES=[
 polaroid_cover("/home/claude/msr-carousel/_tools/nl/photos/katalog/gel-color.jpg",C['bg'],C['ink'],"CONTOH HITUNGAN","4 klien sehari, gaji kamu sebenarnya","5,1JT",C['acc'],"bukan 12 juta ya ↗",tape='#FFB4C6',size='contain'),
 sticky("Omzet Rp 12 juta itu bukan gaji kamu.","Potong bahan, sewa, alat, dan tabungan dulu. Baru ketahuan sisanya.",C['bg']),
 receipt("OMZET SEBULAN",[("4 klien × 120rb","480.000/hr"),("× 26 hari kerja","12.480.000")],("OMZET","12,48 JT"),"BELUM GAJI",C['bg'],stampc='#1F7A5A'),
 payslip("Owner Nail Studio","Desember · contoh 4 klien/hari",[("Omzet","12,48 jt"),("Bahan 25%","−3,12 jt"),("Sewa + listrik","−2,5 jt"),("Alat & lain-lain","−0,5 jt"),("Tabungan 20% sisa","−1,27 jt")],"5,1JT",C['bg'],C['ink'],C['acc']),
 ask("Kamu udah gaji diri sendiri tiap bulan?","jawab udah / belum ↓",C['bg'],C['ink'],C['acc'],'Rp'),
]
CAP=o['CAP']; TITLE=o['TITLE']; ALT=o['ALT']
