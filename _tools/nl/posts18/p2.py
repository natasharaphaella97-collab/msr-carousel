from helpers import *
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/g-chrome.jpg"; POS="50% 50%"; TOP=0.16
OUT="/home/claude/nl-out/v18-12-20-pm-untung-per-jam"
HEADLINE="<span>Layanan mana yang<br></span><span class='pk'>diam-diam bikin rugi?</span>"
SLIDES=[
 hook2("Nail art rumit yang paling capek, justru untungnya <em>paling kecil</em>.","Cuma ± Rp 19rb per jam kalau harganya ikut pasaran murah."),
 ctx("Contoh hitungan","Untung per jam:","(Harga − bahan − sewa & alat Rp 19rb) / jam kerja. Pakai harga pasaran yang sering dipakai."),
 item("1","Gel polos Rp 60rb · 1 jam","(Rp 60.000 − Rp 12.000 − Rp 19.000) / 1 jam = Rp 29.000 per jam."),
 item("2","Extension Rp 150rb · 2 jam","(Rp 150.000 − Rp 30.000 − Rp 19.000) / 2 jam = Rp 50.500 per jam."),
 item("3","Gel + nail art rumit Rp 90rb · 2,5 jam","(Rp 90.000 − Rp 24.000 − Rp 19.000) / 2,5 jam = Rp 18.800 per jam."),
 levels("Untung per jam",[("Extension","Rp 150rb · 2 jam","±&nbsp;Rp&nbsp;50rb"),("Gel polos","Rp 60rb · 1 jam","±&nbsp;Rp&nbsp;29rb"),("Nail art rumit","Rp 90rb · 2,5 jam","±&nbsp;Rp&nbsp;19rb")]),
 cta("Layanan mana yang paling sering kamu kasih <em>harga murah</em>?","Tulis jawabanmu di comment ↓"),
]
CAP="Harga nail art Surabaya: Kadang layanan yang paling capek justru untung per jamnya paling kecil. Hitung untung per jam, bukan cuma harga per klien. Ini contoh hitungan pakai harga pasaran ya, ganti pakai angka studio kamu. Layanan mana yang paling sering kamu kasih harga murah?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart"
TITLE="Layanan mana yang diam-diam bikin rugi?"
ALT=["Harga nail art Surabaya - Untung per jam tiap layanan nail art - Nail Lab Surabaya","Nail studio Surabaya - Nail art rumit untung cuma Rp 19rb per jam - Nail Lab Surabaya","Harga gel polish - Rumus untung per jam: harga dikurangi bahan dan sewa - Nail Lab Surabaya","Harga extension kuku - Gel polos Rp 60rb untung Rp 29.000 per jam - Nail Lab Surabaya","Kursus nail art Surabaya - Extension Rp 150rb untung Rp 50.500 per jam - Nail Lab Surabaya","Nail supply Surabaya - Nail art rumit untung Rp 18.800 per jam - Nail Lab Surabaya","Nail art Surabaya Barat - Ranking untung per jam extension, gel polos, nail art rumit - Nail Lab Surabaya","Harga nail art Surabaya - Layanan yang paling sering dikasih harga murah - Nail Lab Surabaya"]
