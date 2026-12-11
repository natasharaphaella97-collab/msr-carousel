from helpers import *
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-jelly-black.jpg"; POS="100% 100%"; ZOOM=118; TOP=0.16
OUT="/home/claude/nl-out/v17-12-19-am-naik-harga-januari"
HEADLINE="<span>Januari bahan naik,<br></span><span class='pk'>harga kamu naik berapa?</span>"
SLIDES=[
 hook2("Bahan naik 10% tapi harga jasa <em>diam</em>?","Untung per klien bisa kepotong pelan-pelan tanpa kerasa. Ini contoh hitungannya."),
 ctx("Contoh hitungan","Misal Januari:","Bahan naik 10%, waktu jadi Rp 55rb/jam, sewa & alat jadi Rp 20rb. Lalu +20%."),
 item("1","Gel polos","Rp 13.200 + 60 menit Rp 55.000 + Rp 20.000 = Rp 88.200. Dari Rp 100rb jadi ± Rp 106rb."),
 item("2","Ombre","Rp 19.800 + 80 menit Rp 73.300 + Rp 20.000 = Rp 113.100. Dari Rp 125rb jadi ± Rp 136rb."),
 item("3","French tip","Rp 16.500 + 90 menit Rp 82.500 + Rp 20.000 = Rp 119.000. Dari Rp 130rb jadi ± Rp 143rb."),
 levels("Naik berapa?",[("Polos","Rp 100rb → 106rb","+6%"),("Ombre","Rp 125rb → 136rb","+9%"),("French","Rp 130rb → 143rb","+10%")]),
 cta("Januari nanti kamu <em>naik harga</em> atau tahan dulu?","Tulis jawabanmu di comment ↓"),
]
CAP="Harga nail art Surabaya: Kalau bahan dan biaya naik tapi harga jasa tetap, untung per klien kepotong pelan-pelan. Ini contoh hitungan kenaikan harga Januari untuk 3 layanan, angkanya ganti pakai punya kamu. Januari nanti kamu naik harga atau tahan dulu?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart"
TITLE="Januari bahan naik, harga kamu naik berapa?"
ALT=["Harga nail art Surabaya - Kenaikan harga nail art Januari naik berapa - Nail Lab Surabaya","Nail studio Surabaya - Bahan naik 10% tapi harga jasa diam - Nail Lab Surabaya","Harga gel polish - Contoh kenaikan bahan, waktu, dan sewa - Nail Lab Surabaya","Harga extension kuku - Gel polos dari Rp 100rb jadi Rp 106rb - Nail Lab Surabaya","Kursus nail art Surabaya - Ombre dari Rp 125rb jadi Rp 136rb - Nail Lab Surabaya","Nail supply Surabaya - French tip dari Rp 130rb jadi Rp 143rb - Nail Lab Surabaya","Nail art Surabaya Barat - Kenaikan 6%, 9%, 10% per layanan - Nail Lab Surabaya","Harga nail art Surabaya - Naik harga atau tahan dulu - Nail Lab Surabaya"]
