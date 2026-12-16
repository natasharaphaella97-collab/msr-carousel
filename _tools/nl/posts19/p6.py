from helpers import *
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-almond.jpg"; POS="50% 50%"; TOP=0.16
OUT="/home/claude/nl-out/v19-12-25-pm-manicure-3-level"
HEADLINE="<span>Manicure doang Rp&nbsp;35rb?<br></span><span class='pk'>Biayanya aja Rp&nbsp;49rb</span>"
SLIDES=[
 hook2("Manicure tanpa gel tetap <em>30 menit kerja</em> plus sewa tempat.","Dijual Rp 35rb, tiap klien kamu kurang ± Rp 14rb."),
 ctx("Contoh hitungan","Harga manicure:","Waktu (Rp 50rb/jam) + bahan + sewa & alat Rp 19rb, lalu +20%."),
 item("1","Manicure basic · 30 menit","Rp 25.000 + bahan Rp 5.000 + Rp 19.000 = Rp 49.000 → jual ± Rp 59rb."),
 item("2","+ scrub & pijat · 45 menit","Rp 37.500 + bahan Rp 13.000 + Rp 19.000 = Rp 69.500 → jual ± Rp 83rb."),
 item("3","Hand spa + paraffin · 60 menit","Rp 50.000 + bahan Rp 20.000 + Rp 19.000 = Rp 89.000 → jual ± Rp 107rb."),
 levels("3 level harga",[("Basic","30 menit","±&nbsp;Rp&nbsp;59rb"),("+ Scrub","45 menit","±&nbsp;Rp&nbsp;83rb"),("Hand spa","60 menit","±&nbsp;Rp&nbsp;107rb")]),
 cta("Manicure di studio kamu <em>berapa</em>?","Tulis jawabanmu di comment ↓"),
]
CAP="Harga nail art Surabaya: Manicure tanpa gel sering dijual murah karena dianggap layanan ringan. Padahal tetap ada 30 menit kerja, bahan, dan sewa tempat. Ini contoh hitungan ya, ganti pakai angka studio kamu. Manicure di studio kamu berapa?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #manicure #bisnisnailart"
TITLE="Manicure Rp 35rb? Biayanya aja Rp 49rb"
ALT=["Harga nail art Surabaya - Manicure Rp 35 ribu padahal biaya Rp 49 ribu - Nail Lab Surabaya","Nail studio Surabaya - Manicure tanpa gel tetap 30 menit kerja - Nail Lab Surabaya","Nail supply Surabaya - Rumus harga manicure: waktu, bahan, sewa - Nail Lab Surabaya","Harga gel polish - Manicure basic jual sekitar Rp 59 ribu - Nail Lab Surabaya","Kursus nail art Surabaya - Manicure plus scrub dan pijat sekitar Rp 83 ribu - Nail Lab Surabaya","Nail art Surabaya Barat - Hand spa paraffin sekitar Rp 107 ribu - Nail Lab Surabaya","Harga extension kuku - Tabel 3 level harga manicure - Nail Lab Surabaya","Harga nail art Surabaya - Harga manicure di studio kamu - Nail Lab Surabaya"]
