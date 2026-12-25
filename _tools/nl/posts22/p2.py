import sys; sys.path.insert(0,"posts22"); from altgen import alt
from helpers3 import *
C=PALETTE['jan']
OUT="/home/claude/nl-out/v22-01-01-pm-kalender-2027"
SLIDES=[
 price_tag_cover("/home/claude/msr-carousel/_tools/nl/photos/h-almond.jpg",C['bg'],C['ink'],"KALENDER NAILIST 2027","3 tanggal 2027 yang bikin studio rame","+1,2JT","per momen, kalau siap",pos='50% 55%'),
 sticky("Rame itu bisa ditebak.","Imlek, Valentine, Lebaran. Kalau slot & stok udah siap dari sekarang, tiap momen bisa nambah klien.",C['bg']),
 calendar_page("FEBRUARI","6","SABTU · IMLEK",["→ buka booking 2 minggu sebelum","→ siapin merah, gold, motif kipas"],C['bg'],C['ink'],C['acc']),
 calendar_page("FEBRUARI","14","MINGGU · VALENTINE",["→ slot sore & malam paling dicari","→ pink, merah, hati kecil"],C['bg'],C['ink'],'#C2416B'),
 calendar_page("MARET","±9","PERKIRAAN · LEBARAN",["→ rame 1–2 minggu sebelumnya","→ nude, kalem, tahan lama"],C['bg'],C['ink'],'#1F7A5A'),
 receipt("1 MOMEN RAME",[("Tambahan klien","10"),("× rata-rata/klien","120.000")],("TAMBAH","1.200.000"),"SIAPIN!",C['bg'],stampc='#D7263D'),
 ask("Momen mana yang paling rame di studio kamu?","jawab Imlek / Valentine / Lebaran ↓",C['bg'],C['ink'],C['acc'],'?'),
]
CAP="Kursus nail art Surabaya: Imlek (6 Feb), Valentine (14 Feb), dan Lebaran (perkiraan ± 9 Mar 2027) biasanya bikin booking nail art naik. Kalau slot dan stok udah disiapin dari sekarang, tiap momen bisa nambah ± 10 klien atau ± Rp 1,2 juta. Ini contoh hitungan ya, ganti pakai angka studio kamu. Momen mana yang paling rame di studio kamu?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart #kalendernailist"
TITLE="3 tanggal 2027 yang bikin studio rame"
ALT=alt("Kursus nail art Surabaya",["3 tanggal 2027 yang bikin studio nail art rame","Momen rame bisa ditebak: Imlek, Valentine, Lebaran","Imlek 6 Februari 2027, buka booking 2 minggu sebelum","Valentine 14 Februari, slot sore dan malam","Lebaran perkiraan 9 Maret 2027, warna nude kalem","1 momen rame tambah 10 klien Rp 1,2 juta","Momen paling rame di studio kamu"])
