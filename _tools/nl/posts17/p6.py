from helpers import *
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/g-tipsbox.jpg"; POS="50% 50%"; TOP=0.16
OUT="/home/claude/nl-out/v17-12-19-pm-modal-3-level"
HEADLINE="<span>Modal mulai nail art<br></span><span class='pk'>Rp 1,3 juta sampai 4 juta</span>"
SLIDES=[
 hook2("Modal awal nail art bisa <em>Rp 1,3 juta</em> atau Rp 4 juta.","Bedanya ada di layanan pertama yang mau kamu jual. Ini rinciannya."),
 ctx("Contoh hitungan","Pilih mulai dari mana:","Harga di sini kisaran contoh, cek lagi harga supplier kamu."),
 item("1","Pemula: gel polos","Lampu Rp 500.000 + 10 warna gel Rp 500.000 + base/top Rp 150.000 + alat kecil Rp 150.000 = Rp 1,3 juta."),
 item("2","Menengah: + nail art","Tambah bor Rp 900.000 + kuas, chrome, cat eye Rp 300.000 = Rp 2,5 juta."),
 item("3","Lengkap: + extension","Tambah tips & builder gel Rp 500.000 + meja & rak Rp 1.000.000 = Rp 4 juta."),
 levels("Modal per level",[("Pemula","gel polos","±&nbsp;Rp&nbsp;1,3jt"),("Menengah","+ nail art","±&nbsp;Rp&nbsp;2,5jt"),("Lengkap","+ extension","±&nbsp;Rp&nbsp;4jt")]),
 cta("Kamu mulai dari level <em>berapa</em>?","Tulis jawabanmu di comment ↓"),
]
CAP="Nail supply Surabaya: Modal awal nail art nggak harus langsung lengkap. Mulai dari layanan yang paling laku dulu, alat sisanya nyusul dari untung. Ini contoh rincian 3 level, harga bisa beda di supplier kamu. Kamu mulai dari level berapa?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #nailartpemula #nailartsupply"
TITLE="Modal mulai nail art Rp 1,3 juta sampai 4 juta"
ALT=["Nail supply Surabaya - Modal mulai nail art Rp 1,3 juta sampai 4 juta - Nail Lab Surabaya","Kursus nail art Surabaya - Modal awal tergantung layanan pertama - Nail Lab Surabaya","Nail art Surabaya Barat - Harga kisaran contoh, cek harga supplier - Nail Lab Surabaya","Harga gel polish - Modal pemula gel polos Rp 1,3 juta - Nail Lab Surabaya","Nail studio Surabaya - Modal menengah tambah nail art Rp 2,5 juta - Nail Lab Surabaya","Harga extension kuku - Modal lengkap tambah extension Rp 4 juta - Nail Lab Surabaya","Harga nail art Surabaya - Modal per level Rp 1,3jt, Rp 2,5jt, Rp 4jt - Nail Lab Surabaya","Nail supply Surabaya - Mulai nail art dari level berapa - Nail Lab Surabaya"]
