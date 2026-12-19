from helpers import *
import sys; sys.path.insert(0,'posts20'); from altgen import alt
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/g-stiletto.jpg"; POS="0% 100%"; ZOOM=140; TOP=0.16
OUT="/home/claude/nl-out/v20-12-28-pm-barang-jarang-kepake"
HEADLINE="<span>5 barang nailist baru<br>yang jarang kepake<br></span><span class='pk'>± Rp&nbsp;2,2 juta</span>"
SLIDES=[
 hook2("Rp 2,2 juta itu cukup buat <em>bahan harian ± 2 bulan</em>.","Base, top, cleanser, kapas, kikir: yang beneran habis tiap hari."),
 steps("Sering dibeli, jarang kepake",["Set gel 60 warna · ±&nbsp;Rp&nbsp;900rb","Lampu kedua · ±&nbsp;Rp&nbsp;400rb","Bor kedua · ±&nbsp;Rp&nbsp;450rb","Charm & stiker 3D · ±&nbsp;Rp&nbsp;300rb","Stamping kit · ±&nbsp;Rp&nbsp;150rb"]),
 item("=","Total ± Rp 2,2 juta","Contoh harga ya. Dari 60 warna, yang sering dipilih klien biasanya cuma belasan."),
 ctx("Belinya kapan?","Tunggu kepake dulu:","Beli warna yang diminta klien, alat kedua pas yang pertama mulai rusak, charm pas ada pesanan."),
 cta("Barang apa yang kamu beli tapi <em>jarang kepake</em>?","Tulis jawabanmu di comment ↓"),
]
CAP="Nail supply Surabaya: Banyak nailist baru habis Rp 2 juta lebih buat barang yang jarang kepake. Padahal uang segitu cukup buat bahan harian ± 2 bulan. Ini contoh harga ya. Barang apa yang kamu beli tapi jarang kepake?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #nailartsupply"
TITLE="5 barang nailist baru yang jarang kepake"
ALT=alt("Nail supply Surabaya",["5 barang nailist baru yang jarang kepake Rp 2,2 juta","Rp 2,2 juta cukup buat bahan harian 2 bulan","Set gel 60 warna, lampu kedua, bor kedua, charm 3D, stamping kit","Total sekitar Rp 2,2 juta","Beli barang pas sudah kepake","Barang yang jarang kepake"])
