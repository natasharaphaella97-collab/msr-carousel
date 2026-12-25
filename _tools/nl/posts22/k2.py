import sys; sys.path.insert(0,"posts22"); from altgen import alt
from helpers3 import *
C=PALETTE['cream']
OUT="/home/claude/nl-out/v22-01-02-ig-bentuk-square"
SLIDES=[
 magazine_cover("/home/claude/msr-carousel/_tools/nl/photos/h-emboss-floral.jpg","NAIL LAB","EDISI BENTUK KUKU","Kuku square balik lagi",[("→","pendek, natural, rapi"),("→","cocok buat yang aktif")],pos='100% 100%',size='160% auto',acc='#FFD6E0'),
 sticky("Bentuk kotak itu comeback.","Para nail artist bilang kuku square & pendek natural bakal sering dilihat di 2027.",C['bg'],paper='#FFFFFF'),
 editorial_list("PILIH BENTUK","Mana yang kamu banget?",[("Square","tegas, rapi, gampang dirawat"),("Squoval","square tapi sudutnya lembut"),("Round pendek","paling aman buat aktif"),("Almond","bikin jari kelihatan lentik")],C['bg'],C['ink'],C['acc']),
 stamp_checklist("Square cocok kalau kamu…",["Suka kuku pendek & rapi","Sering ngetik atau kerja pakai tangan","Mau tampilan bersih tanpa banyak hiasan","Kuku kamu nggak gampang patah di sudut"],"SQUARE",C['bg'],C['ink'],stampc='#C2416B'),
 ask("Kamu tim square atau almond?","tulis di comment, atau DM buat booking ↓",C['bg'],C['ink'],C['acc'],'□'),
]
CAP="Nail studio Surabaya: Kuku square balik lagi! Bentuk kotak pendek yang rapi diprediksi sering muncul di 2027. Cocok buat yang aktif dan suka tampilan bersih. Kamu tim square atau almond? Tulis di comment, atau DM buat booking.\n#nailartsurabaya #naillabsurabaya #kukusquare #nailstudiosurabaya #trenkuku2027"
TITLE="Kuku square balik lagi"
ALT=alt("Nail studio Surabaya",["Kuku square balik lagi di 2027","Bentuk kotak pendek natural comeback","Pilih bentuk kuku: square, squoval, round, almond","Kuku square cocok buat yang aktif dan suka rapi","Tim square atau almond, DM buat booking"])
