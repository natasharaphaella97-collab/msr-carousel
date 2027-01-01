import sys; sys.path.insert(0,"posts24"); from altgen import alt
from helpers3 import *
C=PALETTE['butter']
OUT="/home/claude/nl-out/v24-01-08-pm-glitter-full"
SLIDES=[
 photo_cover("/home/claude/msr-carousel/_tools/nl/photos/h-embo-chrome.jpg",C['bg'],C['ink'],"SERING DIANGGAP MURAH","Glitter full 10 jari = harga gel polos?","+21RB",None,"per set ↗",pos='100% 100%',size='150% auto'),
 sticky("'Cuma tabur glitter' itu 20 menit.","Tabur rata, ratain pinggir, top coat 2 lapis biar nggak kasar. Glitter juga gampang kebuang.",C['bg'],paper='#FFFFFF'),
 compare_nails("Waktu kerja",("Gel polos","45 MNT",0.69),("Glitter full","65 MNT",1.0),C['bg'],C['ink'],'#F2D27A','#B8860B',note="tambah 20 menit!"),
 receipt("GLITTER FULL / 10 JARI",[("20 mnt × 50rb/jam","16.700"),("Glitter yang kepake & kebuang","3.000"),("Top coat lapis ke-2","1.000")],("TAMBAH","+20.700"),"BUKAN GRATIS",C['bg'],stampc='#B8860B'),
 ask("Glitter full di studio kamu tambah berapa?","tulis di comment ↓",C['bg'],C['ink'],C['acc'],'✦'),
]
CAP="Kursus nail art Surabaya: Glitter full 10 jari sering dihargai sama kayak gel polos. Padahal tabur rata, ratain pinggir, dan top coat 2 lapis nambah ± 20 menit, jadi tambahan ± Rp 21rb per set. Ini contoh hitungan ya, ganti pakai angka studio kamu. Glitter full di studio kamu tambah berapa?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #gelpolish #bisnisnailart"
TITLE="Glitter full 10 jari = harga gel polos?"
ALT=alt("Kursus nail art Surabaya",["Glitter full 10 jari tambah Rp 21rb per set","Tabur glitter itu 20 menit kerja","Waktu kerja gel polos 45 menit vs glitter full 65 menit","Rincian glitter full tambah Rp 20.700","Glitter full tambah berapa"])
