from helpers import *
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/g-bottles.jpg"; POS="50% 50%"; TOP=0.16
OUT="/home/claude/nl-out/v19-12-23-pm-gel-polos-sebulan"
HEADLINE="<span>Gel polos Rp&nbsp;60rb<br></span><span class='pk'>= kurang Rp&nbsp;2,1 juta sebulan</span>"
SLIDES=[
 hook2("Biaya 1 gel polos ± <em>Rp 81rb</em>. Dijual Rp 60rb, tiap klien kurang Rp 21rb.","Kali 100 klien sebulan, kerja kamu nggak kebayar Rp 2,1 juta."),
 ctx("Contoh hitungan","Biaya 1 gel polos:","Bahan Rp 12rb + 1 jam kerja Rp 50rb + sewa & alat Rp 19rb = Rp 81rb. Dihitung 100 klien sebulan."),
 item("1","Jual Rp 60rb","Rp 60.000 − Rp 81.000 = −Rp 21.000 per klien → −Rp 2,1 juta sebulan."),
 item("2","Jual Rp 80rb","Rp 80.000 − Rp 81.000 = −Rp 1.000 per klien → −Rp 100rb sebulan."),
 item("3","Jual Rp 100rb","Rp 100.000 − Rp 81.000 = +Rp 19.000 per klien → +Rp 1,9 juta sebulan."),
 levels("Hasil sebulan (100 klien)",[("Rp 60rb","per klien","−&nbsp;Rp&nbsp;2,1&nbsp;jt"),("Rp 80rb","per klien","−&nbsp;Rp&nbsp;100rb"),("Rp 100rb","per klien","+&nbsp;Rp&nbsp;1,9&nbsp;jt")]),
 cta("Gel polos di studio kamu <em>berapa</em>?","Tulis jawabanmu di comment ↓"),
]
CAP="Harga gel polish: Selisih Rp 20rb per klien kelihatan kecil. Tapi kali 100 klien sebulan, bedanya Rp 2 juta lebih. Ini contoh hitungan ya, ganti pakai angka studio kamu. Gel polos di studio kamu berapa?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #gelpolish"
TITLE="Gel polos Rp 60rb = kurang Rp 2,1 juta sebulan"
ALT=["Harga gel polish - Gel polos Rp 60 ribu kurang Rp 2,1 juta sebulan - Nail Lab Surabaya","Harga nail art Surabaya - Biaya 1 gel polos sekitar Rp 81 ribu - Nail Lab Surabaya","Nail supply Surabaya - Rincian biaya gel polos: bahan, 1 jam kerja, sewa - Nail Lab Surabaya","Nail studio Surabaya - Jual Rp 60 ribu minus Rp 2,1 juta sebulan - Nail Lab Surabaya","Kursus nail art Surabaya - Jual Rp 80 ribu minus Rp 100 ribu sebulan - Nail Lab Surabaya","Nail art Surabaya Barat - Jual Rp 100 ribu untung Rp 1,9 juta sebulan - Nail Lab Surabaya","Harga extension kuku - Tabel hasil sebulan 100 klien gel polos - Nail Lab Surabaya","Harga gel polish - Harga gel polos di studio kamu - Nail Lab Surabaya"]
