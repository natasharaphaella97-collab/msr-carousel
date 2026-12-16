from helpers import *
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-jelly-black.jpg"; POS="100% 100%"; ZOOM=118; TOP=0.16
OUT="/home/claude/nl-out/v19-12-24-am-konsultasi-gratis"
HEADLINE="<span>Konsultasi 15 menit gratis<br></span><span class='pk'>= Rp&nbsp;1,25 juta sebulan</span>"
SLIDES=[
 hook2("Bingung pilih desain 15 menit kelihatan sepele.","Tapi kali 100 klien, itu <em>25 jam kerja</em> yang nggak dibayar sebulan."),
 ctx("Contoh hitungan","Waktu nggak kebayar:","Menit konsultasi × Rp 833 (Rp 50rb/jam) × 100 klien sebulan."),
 item("1","5 menit per klien","5 × Rp 833 = Rp 4.170 per klien → Rp 417rb sebulan."),
 item("2","15 menit per klien","15 × Rp 833 = Rp 12.500 per klien → Rp 1,25 juta sebulan."),
 item("3","30 menit per klien","30 × Rp 833 = Rp 25.000 per klien → Rp 2,5 juta sebulan."),
 levels("Hilang sebulan (100 klien)",[("5 menit","pilih warna","±&nbsp;Rp&nbsp;417rb"),("15 menit","cari desain","±&nbsp;Rp&nbsp;1,25&nbsp;jt"),("30 menit","desain dari nol","±&nbsp;Rp&nbsp;2,5&nbsp;jt")]),
 cta("Klien kamu biasanya pilih desain <em>berapa menit</em>?","Tulis jawabanmu di comment ↓"),
]
CAP="Harga nail art Surabaya: Konsultasi desain sering nggak dihitung karena cuma ngobrol. Padahal 15 menit per klien = 25 jam kerja sebulan. Kirim katalog sebelum klien datang, atau masukkan waktu desain ke harga. Ini contoh hitungan ya. Klien kamu biasanya pilih desain berapa menit?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart"
TITLE="Konsultasi 15 menit gratis = Rp 1,25 juta sebulan"
ALT=["Harga nail art Surabaya - Konsultasi 15 menit gratis hilang Rp 1,25 juta sebulan - Nail Lab Surabaya","Nail studio Surabaya - 25 jam kerja nggak dibayar sebulan - Nail Lab Surabaya","Kursus nail art Surabaya - Rumus waktu nggak kebayar per menit - Nail Lab Surabaya","Harga gel polish - Konsultasi 5 menit Rp 417 ribu sebulan - Nail Lab Surabaya","Nail art Surabaya Barat - Konsultasi 15 menit Rp 1,25 juta sebulan - Nail Lab Surabaya","Harga extension kuku - Konsultasi 30 menit Rp 2,5 juta sebulan - Nail Lab Surabaya","Nail supply Surabaya - Tabel waktu konsultasi yang hilang sebulan - Nail Lab Surabaya","Harga nail art Surabaya - Klien pilih desain berapa menit - Nail Lab Surabaya"]
