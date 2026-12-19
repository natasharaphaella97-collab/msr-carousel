from helpers import *
import sys; sys.path.insert(0,'posts20'); from altgen import alt
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-jelly-black.jpg"; POS="100% 100%"; ZOOM=118; TOP=0.16
OUT="/home/claude/nl-out/v20-12-28-am-diskon"
HEADLINE="<span>Diskon 20% gel polos?<br></span><span class='pk'>Kamu kerja rugi</span>"
SLIDES=[
 hook2("Untung gel polos cuma ± <em>Rp 19rb</em>. Diskon 20% = Rp 20rb.","Diskonnya lebih besar dari untungnya."),
 ctx("Contoh hitungan","Gel polos Rp 100rb:","Biaya Rp 81rb (bahan Rp 12rb + 1 jam Rp 50rb + sewa & alat Rp 19rb). Untung Rp 19rb."),
 item("1","Diskon 10% · Rp 90rb","Rp 90.000 − Rp 81.000 = +Rp 9.000. Untung tinggal setengah."),
 item("2","Diskon 20% · Rp 80rb","Rp 80.000 − Rp 81.000 = −Rp 1.000. Kerja 1 jam, rugi."),
 item("3","Diskon 30% · Rp 70rb","Rp 70.000 − Rp 81.000 = −Rp 11.000. 100 klien = −Rp 1,1 juta."),
 levels("Sisa untung per klien",[("Diskon 10%","jual Rp 90rb","+&nbsp;Rp&nbsp;9rb"),("Diskon 20%","jual Rp 80rb","−&nbsp;Rp&nbsp;1rb"),("Diskon 30%","jual Rp 70rb","−&nbsp;Rp&nbsp;11rb")]),
 cta("Kamu pernah kasih diskon <em>berapa persen</em>?","Tulis jawabanmu di comment ↓"),
]
CAP="Harga gel polish: Untung gel polos cuma ± Rp 19rb per klien. Diskon 20% = Rp 20rb, jadi diskonnya lebih besar dari untungnya. Ini contoh hitungan ya, ganti pakai angka studio kamu. Kamu pernah kasih diskon berapa persen?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #gelpolish"
TITLE="Diskon 20% gel polos? Kamu kerja rugi"
ALT=alt("Harga gel polish",["Diskon 20 persen gel polos bikin rugi","Untung gel polos Rp 19rb, diskon 20 persen Rp 20rb","Biaya gel polos Rp 81rb","Diskon 10 persen untung Rp 9rb","Diskon 20 persen rugi Rp 1rb","Diskon 30 persen rugi Rp 11rb","Tabel sisa untung per klien setelah diskon","Diskon berapa persen"])
