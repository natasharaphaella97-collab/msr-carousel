import sys; sys.path.insert(0,"posts22"); from altgen import alt
from helpers3 import *
C=PALETTE['slate']
OUT="/home/claude/nl-out/v22-01-02-am-hapus-gel-salon-lain"
SLIDES=[
 polaroid_cover("/home/claude/msr-carousel/_tools/nl/photos/h-almond.jpg",C['bg'],C['ink'],"SERING DIGRATISIN","Hapus gel bikinan salon lain itu nggak gratis","580RB",C['acc'],"hilang sebulan ↗",pos='100% 100%',size='150% auto',tape='#9EC5F7'),
 sticky("Gel orang lain = kerja dua kali.","Kamu nggak tahu bahannya, lapisannya tebal, kuku bisa rusak. Waktunya ± 2x hapus gel sendiri.",C['bg'],paper='#FFFFFF'),
 calculator("Ongkos 1 kali hapus","30 mnt × 50.000/jam + bahan 4.000","29.000","harusnya ± Rp 30rb, bukan Rp 0",C['bg'],C['ink'],C['acc']),
 calculator("Kalau digratisin sebulan","29.000 × 20 klien","580.000","= hampir 7 klien gel polos 🙃",C['bg'],C['ink'],C['acc']),
 ask("Hapus gel salon lain di studio kamu bayar atau gratis?","jawab bayar / gratis ↓",C['bg'],C['ink'],C['acc'],'?'),
]
CAP="Harga gel polish: Hapus gel bikinan salon lain biasanya lebih lama, kira-kira 2x hapus gel sendiri. Kalau dihitung waktu 30 menit + bahan, ongkosnya ± Rp 29rb per klien. Digratisin ke 20 klien sebulan = ± Rp 580rb hilang. Ini contoh hitungan ya, ganti pakai angka studio kamu. Di studio kamu bayar atau gratis?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #gelpolish #bisnisnailart"
TITLE="Hapus gel salon lain itu nggak gratis"
ALT=alt("Harga gel polish",["Hapus gel salon lain hilang Rp 580rb sebulan","Gel orang lain kerja dua kali, waktunya 2x","Ongkos 1 kali hapus gel Rp 29rb","Hapus gel gratis 20 klien Rp 580rb sebulan","Hapus gel salon lain bayar atau gratis"])
