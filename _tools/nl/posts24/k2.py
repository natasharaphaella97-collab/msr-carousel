import sys; sys.path.insert(0,"posts24"); from altgen import alt
from helpers3 import *
C=PALETTE['lilac']
OUT="/home/claude/nl-out/v24-01-08-ig-gel-lifting"
SLIDES=[
 magazine_cover("/home/claude/msr-carousel/_tools/nl/photos/h-jelly-black.jpg","NAIL LAB","EDISI RAWAT GEL","Gel ngangkat di ujung? Ini sebabnya",[("01","Kuku berminyak"),("02","Kena air panas terus"),("03","Kuku dipakai buat ngungkit")],pos='100% 100%',size='150% auto',acc='#D9C8FF'),
 sticky("Lifting = gel mulai ngangkat.","Biasanya mulai dari ujung atau pinggir. Kalau dibiarin, air bisa masuk ke bawah gel.",C['bg'],paper='#FFFFFF'),
 editorial_list("PENYEBAB","yang sering nggak disadari",[("Kuku berminyak","gel susah nempel sempurna"),("Air panas & sabun","cuci piring tanpa sarung tangan"),("Dipakai ngungkit","buka kaleng, kupas stiker"),("Dikupas sendiri","lapisan kuku ikut kebawa")],C['bg'],C['ink'],C['acc']),
 stamp_checklist("Kalau mulai ngangkat…",["Jangan dikupas","Jangan ditempel lem","Pakai sarung tangan pas cuci","Balik ke nail studio buat dirapihin"],"RAWAT",C['bg'],C['ink'],stampc='#6B3FD1'),
 ask("Gel kamu paling sering ngangkat di hari ke berapa?","tulis di comment, atau DM buat booking ↓",C['bg'],C['ink'],C['acc'],'?'),
]
CAP="Harga gel polish: Gel ngangkat di ujung biasanya karena kuku berminyak, sering kena air panas dan sabun, atau kuku dipakai buat ngungkit. Kalau mulai ngangkat, jangan dikupas sendiri dan jangan ditempel lem, balik ke nail studio buat dirapihin. Gel kamu paling sering ngangkat di hari ke berapa? Tulis di comment, atau DM buat booking.\n#nailartsurabaya #naillabsurabaya #gelpolish #nailartsurabayabarat #rawatkuku"
TITLE="Gel ngangkat di ujung? Ini sebabnya"
ALT=alt("Harga gel polish",["Gel ngangkat di ujung, ini sebabnya","Lifting itu gel mulai ngangkat dari ujung","Penyebab: kuku berminyak, air panas, ngungkit, dikupas","Kalau ngangkat jangan dikupas, balik ke nail studio","Gel ngangkat hari ke berapa, DM buat booking"])
