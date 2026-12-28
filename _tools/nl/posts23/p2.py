import sys; sys.path.insert(0,"posts23"); from altgen import alt
from helpers3 import *
C=PALETTE['peach']
OUT="/home/claude/nl-out/v23-01-04-pm-potong-kikir"
SLIDES=[
 polaroid_cover("/home/claude/msr-carousel/_tools/nl/photos/h-almond.jpg",C['bg'],C['ink'],"SERING DIGRATISIN","Potong & kikir kuku itu kerja, bukan bonus","1JT",C['acc'],"hilang sebulan ↗",pos='100% 100%',size='170% auto',tape='#FFB38A'),
 phone_chat("Klien",[('l',"Kak, sekalian dipotongin & dikikir ya, gratis kan? 🙏"),('r',"Boleh kak, tambah Rp 10rb ya"),('l',"Lho biasanya gratis 😅")],("10 MENIT × 104 KLIEN SEBULAN","≈ 17 JAM"),C['bg']),
 calculator("Ongkos 1 kali potong & kikir","10 mnt × 50.000/jam + amplas 1.500","9.800","± Rp 10rb per klien, bukan Rp 0",C['bg'],C['ink'],C['acc']),
 calculator("Kalau digratisin sebulan","9.800 × 104 klien","1.019.200","4 klien sehari × 26 hari",C['bg'],C['ink'],C['acc']),
 ask("Potong & kikir di studio kamu bayar atau gratis?","jawab bayar / gratis ↓",C['bg'],C['ink'],C['acc'],'?'),
]
CAP="Harga gel polish: Potong dan kikir kuku sering dianggap bonus. Padahal 10 menit per klien, kali 104 klien sebulan = ± 17 jam kerja. Dihitung waktu + amplas, ongkosnya ± Rp 9.800 per klien atau ± Rp 1 juta sebulan. Ini contoh hitungan ya, ganti pakai angka studio kamu. Di studio kamu bayar atau gratis?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #gelpolish #bisnisnailart"
TITLE="Potong & kikir kuku itu kerja, bukan bonus"
ALT=alt("Harga gel polish",["Potong dan kikir kuku gratis hilang Rp 1 juta sebulan","Klien minta potong kikir gratis, 17 jam sebulan","Ongkos potong dan kikir Rp 9.800 per klien","Potong kikir gratis 104 klien Rp 1.019.200 sebulan","Potong dan kikir bayar atau gratis"])
