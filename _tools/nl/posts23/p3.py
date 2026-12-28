import sys; sys.path.insert(0,"posts23"); from altgen import alt
from helpers3 import *
C=PALETTE['mint']
OUT="/home/claude/nl-out/v23-01-05-am-sekali-pakai"
SLIDES=[
 polaroid_cover("/home/claude/msr-carousel/_tools/nl/photos/g-bottles.jpg",C['bg'],C['ink'],"BAHAN PER KLIEN","Barang sekali pakai yang nggak pernah kamu hitung","6,5RB",C['acc'],"per klien ↗",tape='#9AD0C2'),
 sticky("Kecil-kecil, tapi tiap klien.","Kapas, wipes, foil, buffer, masker, sarung tangan. Satu-satu murah, dikali 104 klien jadi ratusan ribu.",C['bg'],paper='#FFFFFF'),
 stamp_checklist("Habis per 1 klien",["Kapas & tisu — Rp 1.000","Wipes lint-free — Rp 800","Foil remover — Rp 1.500","Buffer sekali pakai — Rp 1.500","Masker — Rp 700","Sarung tangan — Rp 1.000"],"RP 6.500",C['bg'],C['ink'],stampc='#1F7A5A'),
 receipt("SEBULAN · 104 KLIEN",[("Per klien","6.500"),("4 klien × 26 hari","× 104"),("Belum masuk harga?","bocor")],("SEBULAN","676.000"),"HITUNG!",C['bg'],stampc='#1F7A5A'),
 ask("Barang sekali pakai udah masuk harga kamu?","jawab udah / belum ↓",C['bg'],C['ink'],C['acc'],'✓'),
]
CAP="Nail supply Surabaya: Kapas, wipes, foil, buffer, masker, sarung tangan. Satu-satu murah, tapi totalnya ± Rp 6.500 per klien. Kali 104 klien sebulan = ± Rp 676rb. Kalau belum masuk harga, ini bocor tiap bulan. Ini contoh harga ya, ganti pakai angka studio kamu. Barang sekali pakai udah masuk harga kamu?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #nailartsupply #bisnisnailart"
TITLE="Barang sekali pakai Rp 6,5rb per klien"
ALT=alt("Nail supply Surabaya",["Barang sekali pakai nailist Rp 6.500 per klien","Kapas, wipes, foil, buffer, masker, sarung tangan","Rincian bahan sekali pakai per klien","Sebulan 104 klien Rp 676rb","Barang sekali pakai udah masuk harga"])
