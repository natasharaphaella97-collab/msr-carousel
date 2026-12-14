from helpers import *
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-almond.jpg"; POS="50% 40%"; TOP=0.16
OUT="/home/claude/nl-out/v18-12-22-am-gel-kaki"
HEADLINE="<span>Gel kaki dijual<br>lebih murah?<br></span><span class='pk'>Cek hitungannya</span>"
SLIDES=[
 hook2("Gel kaki sering dijual Rp 50rb, padahal biayanya <em>± Rp 79rb</em>.","Prep kuku kaki makan waktu yang sama dengan tangan."),
 ctx("Contoh hitungan","Rumusnya:","Bahan + waktu (Rp 50rb/jam) + sewa & alat Rp 19rb, lalu +20%."),
 item("1","Gel tangan","Bahan Rp 12.000 + 60 menit Rp 50.000 + Rp 19.000 = Rp 81.000."),
 item("2","Gel kaki","Bahan Rp 10.000 + 60 menit Rp 50.000 + Rp 19.000 = Rp 79.000."),
 item("3","Tangan + kaki","Bahan Rp 22.000 + 120 menit Rp 100.000 + Rp 19.000 = Rp 141.000."),
 levels("Harga jual (+20%)",[("Gel tangan","60 menit","±&nbsp;Rp&nbsp;100rb"),("Gel kaki","60 menit","±&nbsp;Rp&nbsp;95rb"),("Tangan + kaki","2 jam","±&nbsp;Rp&nbsp;170rb")]),
 cta("Gel kaki di studio kamu <em>berapa</em>?","Tulis jawabanmu di comment ↓"),
]
CAP="Harga gel polish: Gel kaki sering dikasih harga lebih murah karena dianggap gampang. Padahal prep kuku kaki makan waktu yang sama dengan tangan. Ini contoh hitungan ya, ganti pakai angka studio kamu. Gel kaki di studio kamu berapa?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart #gelpolish"
TITLE="Gel kaki dijual lebih murah? Cek hitungannya"
ALT=["Harga gel polish - Harga gel kaki vs gel tangan - Nail Lab Surabaya","Nail studio Surabaya - Gel kaki sering dijual Rp 50rb, biayanya Rp 79rb - Nail Lab Surabaya","Harga nail art Surabaya - Rumus harga gel bahan + waktu + sewa + 20% - Nail Lab Surabaya","Harga extension kuku - Biaya gel tangan Rp 81.000 - Nail Lab Surabaya","Kursus nail art Surabaya - Biaya gel kaki Rp 79.000 - Nail Lab Surabaya","Nail supply Surabaya - Biaya gel tangan + kaki Rp 141.000 - Nail Lab Surabaya","Nail art Surabaya Barat - Harga jual Rp 100rb, Rp 95rb, Rp 170rb - Nail Lab Surabaya","Harga gel polish - Harga gel kaki di studio kamu - Nail Lab Surabaya"]
