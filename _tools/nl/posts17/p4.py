from helpers import *
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-liner.jpg"; POS="100% 50%"; TOP=0.16
OUT="/home/claude/nl-out/v17-12-18-pm-refill-3-level"
HEADLINE="<span>Refill telat 4 minggu<br></span><span class='pk'>bayar harga 2 minggu?</span>"
SLIDES=[
 hook2("Makin lama klien nunda refill, makin lama <em>kerjanya</em>.","Selisih biaya refill 2 minggu vs 4 minggu ± Rp 43.000 per klien."),
 ctx("Contoh hitungan","Rumusnya:","Bahan + waktu (Rp 50rb/jam) + sewa & alat Rp 19rb, lalu +20%."),
 item("1","Refill 2 minggu","Bahan Rp 10.000 + 60 menit Rp 50.000 + Rp 19.000 = Rp 79.000."),
 item("2","Refill 3 minggu","Bahan Rp 15.000 + 80 menit Rp 66.700 + Rp 19.000 = Rp 100.700."),
 item("3","Refill 4 minggu lebih","Bahan Rp 20.000 + 100 menit Rp 83.300 + Rp 19.000 = Rp 122.300."),
 levels("Harga refill (+20%)",[("2 minggu","60 menit","±&nbsp;Rp&nbsp;95rb"),("3 minggu","80 menit","±&nbsp;Rp&nbsp;120rb"),("4 minggu+","100 menit","±&nbsp;Rp&nbsp;147rb")]),
 cta("Harga refill kamu <em>dibedain</em> per minggu nggak?","Tulis jawabanmu di comment ↓"),
]
CAP="Harga extension kuku: Klien yang refill telat butuh waktu kerja lebih lama, tapi sering tetap bayar harga refill biasa. Bedain harga per minggu biar waktumu kebayar dan klien lebih rajin datang tepat waktu. Ini contoh hitungan ya. Harga refill kamu dibedain per minggu nggak?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart #nailextension"
TITLE="Refill telat 4 minggu bayar harga 2 minggu?"
ALT=["Harga extension kuku - Harga refill extension 2, 3, 4 minggu - Nail Lab Surabaya","Harga nail art Surabaya - Selisih biaya refill Rp 43.000 per klien - Nail Lab Surabaya","Nail studio Surabaya - Rumus harga refill bahan + waktu + sewa + 20% - Nail Lab Surabaya","Harga gel polish - Biaya refill 2 minggu Rp 79.000 - Nail Lab Surabaya","Harga extension kuku - Biaya refill 3 minggu Rp 100.700 - Nail Lab Surabaya","Kursus nail art Surabaya - Biaya refill 4 minggu Rp 122.300 - Nail Lab Surabaya","Nail supply Surabaya - Harga refill Rp 95rb, Rp 120rb, Rp 147rb - Nail Lab Surabaya","Nail art Surabaya Barat - Harga refill dibedain per minggu - Nail Lab Surabaya"]
