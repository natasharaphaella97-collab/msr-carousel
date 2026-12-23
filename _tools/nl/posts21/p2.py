from helpers2 import *
import sys; sys.path.insert(0,'posts21'); from altgen import alt
THEME=THEMES['navy']
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-almond.jpg"; POS="50% 50%"
OUT="/home/claude/nl-out/v21-12-29-pm-harga-kemurahan"
TAG="CEK DIRI"
HEADLINE="5 tanda harga kamu kemurahan"
BIG="Rp&nbsp;0"; BIGSUB="sisa buat gaji kamu sendiri"
SLIDES=[
 hook("Full booking tiap hari, tapi saldo <em>nggak nambah</em>?","Bukan kamu kurang kerja keras. Bisa jadi harganya yang kemurahan."),
 notes("5 tanda kemurahan",["1. Full booking, saldo nggak nambah","2. Klien nggak pernah nawar","3. Gel polos di bawah Rp 85rb","4. Belum bisa gaji diri Rp 3 jt","5. Harga masih sama dari 2025"],None,"Cek diri"),
 notes("Patokan cepat",[("Bahan gel polos","Rp 15rb"),("Waktu 60 menit × Rp 50rb","Rp 50rb"),("Untung 30%","Rp 20rb")],("Harga minimal","± Rp 85rb"),"Contoh hitungan"),
 ask("Dari 5 tanda ini, kamu <em>kena berapa</em>?"),
]
CAP="Harga nail art Surabaya: Full booking tiap hari tapi saldo nggak nambah? Bisa jadi bukan kurang kerja keras, tapi harganya kemurahan. Patokan cepat: bahan + waktu kerja + untung 30%. Ini contoh hitungan gel polos ya, ganti pakai angka studio kamu. Dari 5 tanda ini, kamu kena berapa?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart"
TITLE="5 tanda harga kamu kemurahan"
ALT=alt("Harga nail art Surabaya",["5 tanda harga nail art kamu kemurahan","Full booking tapi saldo nggak nambah","5 tanda: klien nggak nawar, gel polos di bawah Rp 85rb, harga sama dari 2025","Patokan harga gel polos minimal Rp 85rb","Kamu kena berapa tanda"])
