import sys; sys.path.insert(0,"posts22"); from altgen import alt
from helpers3 import *
C=PALETTE['coral']
OUT="/home/claude/nl-out/v22-01-03-pm-aksen-1-jari"
SLIDES=[
 polaroid_cover("/home/claude/msr-carousel/_tools/nl/photos/h-embo-chrome.jpg",C['bg'],C['ink'],"BONUS KECIL","Aksen 1 jari \"gratis\" buat semua klien","870RB",'#FFFFFF',"hilang tiap bulan ↗",pos='100% 100%',size='170% auto',tape='#FFE27A'),
 sticky("\"Kak, 1 jari aja kok, bonus ya?\"","Kelihatan sepele. Tapi kalau tiap klien dapet, sebulan jadinya gede.",C['bg'],paper='#FFE27A'),
 receipt("AKSEN 1 JARI",[("Waktu 8 mnt × 50rb/jam","6.700"),("Bahan (gel art, glitter)","2.000")],("PER KLIEN","8.700"),"BONUS?",'#FFE8E2'),
 compare_nails("Sebulan, 100 klien",("Gratis","−870RB",0.2),("Bayar Rp 10rb","+1JT",0.9),C['bg'],C['ink'],'#FFFFFF','#2A2114',"1 jari kecil, 100 kali sebulan."),
 ask("Aksen 1 jari di studio kamu bayar atau bonus?","jawab bayar / bonus ↓",C['bg'],C['ink'],C['acc'],'?'),
]
CAP="Nail art Surabaya Barat: Aksen 1 jari sering dikasih bonus. Padahal tiap aksen ± 8 menit + bahan = ± Rp 8.700. Kalau 100 klien sebulan dapet gratis, ± Rp 870rb hilang. Ini contoh hitungan ya, ganti pakai angka studio kamu. Aksen 1 jari di studio kamu bayar atau bonus?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart"
TITLE="Aksen 1 jari gratis = Rp 870rb hilang"
ALT=alt("Nail art Surabaya Barat",["Aksen 1 jari gratis hilang Rp 870rb sebulan","Klien minta 1 jari bonus, sebulan jadi gede","Hitungan aksen 1 jari Rp 8.700 per klien","Gratis minus Rp 870rb vs bayar Rp 10rb plus Rp 1 juta","Aksen 1 jari bayar atau bonus"])
