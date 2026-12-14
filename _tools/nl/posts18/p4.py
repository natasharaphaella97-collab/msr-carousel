from helpers import *
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-jelly-black.jpg"; POS="100% 100%"; ZOOM=118; TOP=0.16
OUT="/home/claude/nl-out/v18-12-21-pm-klien-telat"
HEADLINE="<span>Klien telat 30 menit,<br></span><span class='pk'>kamu rugi berapa?</span>"
SLIDES=[
 hook2("4 klien telat 30 menit seminggu = <em>Rp 100rb</em> waktu kerja hilang.","Sebulan bisa Rp 400rb, belum termasuk klien berikutnya yang ikut mundur."),
 ctx("Contoh hitungan","Rumusnya:","Menit telat x biaya waktu Rp 50rb per jam (± Rp 830 per menit)."),
 item("1","Telat 15 menit","15 x Rp 830 = ± Rp 12.500. Masih bisa dikejar kalau desainnya simple."),
 item("2","Telat 30 menit","30 x Rp 830 = ± Rp 25.000. Desain perlu disederhanakan biar jadwal nggak berantakan."),
 item("3","Telat 45 menit","45 x Rp 830 = ± Rp 37.500. Klien berikutnya pasti ikut mundur."),
 levels("Waktu yang hilang",[("15 menit","masih bisa dikejar","±&nbsp;Rp&nbsp;12.500"),("30 menit","desain disederhanakan","±&nbsp;Rp&nbsp;25.000"),("45 menit","jadwal berikutnya mundur","±&nbsp;Rp&nbsp;37.500")]),
 cta("Di studio kamu, telat berapa menit <em>baru reschedule</em>?","Tulis jawabanmu di comment ↓"),
]
CAP="Nail studio Surabaya: Klien telat itu bukan cuma bikin jadwal mundur, tapi juga makan jam kerja yang nggak dibayar. Hitung dulu ruginya, baru tentuin aturan telat di studio kamu. Ini contoh hitungan ya. Di studio kamu, telat berapa menit baru reschedule?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart"
TITLE="Klien telat 30 menit, kamu rugi berapa?"
ALT=["Nail studio Surabaya - Kerugian waktu kalau klien nail art telat - Nail Lab Surabaya","Harga gel polish - 4 klien telat 30 menit seminggu Rp 100rb hilang - Nail Lab Surabaya","Harga nail art Surabaya - Rumus menit telat dikali biaya waktu Rp 830 per menit - Nail Lab Surabaya","Kursus nail art Surabaya - Telat 15 menit rugi Rp 12.500 - Nail Lab Surabaya","Harga extension kuku - Telat 30 menit rugi Rp 25.000 - Nail Lab Surabaya","Nail art Surabaya Barat - Telat 45 menit rugi Rp 37.500 - Nail Lab Surabaya","Nail supply Surabaya - Tabel waktu yang hilang karena klien telat - Nail Lab Surabaya","Nail studio Surabaya - Batas telat sebelum reschedule - Nail Lab Surabaya"]
