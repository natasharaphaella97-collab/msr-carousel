import sys; sys.path.insert(0,"posts22"); from altgen import alt
from helpers3 import *
C=PALETTE['mystic']
OUT="/home/claude/nl-out/v22-01-02-pm-ramalan-studio-2027"
SLIDES=[
 polaroid_cover("/home/claude/msr-carousel/_tools/nl/photos/h-skintone.jpg",C['bg'],C['ink'],"RAMALAN STUDIO 2027","Tarik 3 kartu ini, studio kamu nambah","3,2JT",C['acc'],"per bulan ✨",pos='100% 100%',size='170% auto',tape='#E8C877',tilt=5),
 sticky("Bukan ramalan beneran 🔮","Ini 3 keputusan kecil di awal tahun. Angkanya contoh hitungan, ganti pakai angka studio kamu.",C['bg'],paper='#F6E7B8'),
 tarot_cards("Kartu kamu tahun ini",[("I","💰","Harga Naik Rp 10rb","+1 JT"),("II","🔁","10 Klien Langganan","+1,7 JT"),("III","📦","Stok Tanpa Barang Mati","+0,5 JT")],"= ± Rp 3,2 JT / BULAN",C['bg'],C['ink'],C['acc']),
 receipt("CARA HITUNGNYA",[("Rp 10rb × 100 klien","1.000.000"),("10 × 120rb, tiap 3 mgg","1.733.000"),("Stok nggak numpuk","500.000")],("TOTAL","± 3.233.000"),"2027",'#3A2E5C',stampc='#E8C877'),
 ask("Kamu tarik kartu yang mana duluan?","jawab I, II, atau III ↓",C['bg'],C['ink'],C['acc'],'✦'),
]
CAP="Nail studio Surabaya: Ramalan studio 2027 versi hitungan. Naik harga Rp 10rb ke 100 klien = + Rp 1 juta. 10 klien langganan tiap 3 minggu = ± Rp 1,7 juta. Stok tanpa barang mati = hemat ± Rp 500rb. Totalnya ± Rp 3,2 juta sebulan. Ini contoh hitungan ya, ganti pakai angka studio kamu. Kamu mulai dari kartu yang mana?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart"
TITLE="Ramalan studio 2027: 3 kartu + Rp 3,2 juta"
ALT=alt("Nail studio Surabaya",["Ramalan studio nail art 2027 tambah Rp 3,2 juta sebulan","3 keputusan kecil di awal tahun, contoh hitungan","3 kartu: harga naik Rp 10rb, 10 klien langganan, stok tanpa barang mati","Cara hitung total Rp 3,2 juta sebulan","Kartu yang kamu pilih duluan"])
