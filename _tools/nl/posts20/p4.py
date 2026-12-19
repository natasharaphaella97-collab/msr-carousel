from helpers import *
import sys; sys.path.insert(0,'posts20'); from altgen import alt
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-primer-hands.jpg"; POS="100% 100%"; ZOOM=118; TOP=0.16
OUT="/home/claude/nl-out/v20-12-27-pm-jasa-tambahan"
HEADLINE="<span>Tanpa nambah klien,<br></span><span class='pk'>+ Rp&nbsp;1,25 juta sebulan</span>"
SLIDES=[
 hook2("Klien gel polos udah duduk di depan kamu. <em>Tawarin 1 tambahan</em>.","Setengah klien ambil 1 tambahan ± Rp 25rb = ± Rp 1,25 juta sebulan."),
 steps("5 tambahan buat klien gel polos",["Cuticle care · ±&nbsp;Rp&nbsp;15rb","Aksen 2 jari · ±&nbsp;Rp&nbsp;12rb","Pijat tangan · ±&nbsp;Rp&nbsp;15rb","Upgrade BIAB · ±&nbsp;Rp&nbsp;30rb","Chrome full · ±&nbsp;Rp&nbsp;55rb"]),
 item("=","Hitungannya","100 klien sebulan, 50 ambil 1 tambahan rata-rata ± Rp 25rb = ± Rp 1,25 juta."),
 ctx("Cara nawarinnya","Kasih pilihan, bukan maksa:","\"Mau tambah aksen 2 jari atau chrome?\" Tulis semua tambahan di price list."),
 cta("Tambahan apa yang <em>paling sering diambil</em> klien kamu?","Tulis jawabanmu di comment ↓"),
]
CAP="Nail studio Surabaya: Nggak harus nambah klien buat nambah pemasukan. Tawarin 1 tambahan ke klien gel polos yang udah duduk di depan kamu. Setengah klien ambil ± Rp 25rb = ± Rp 1,25 juta sebulan. Ini contoh hitungan ya. Tambahan apa yang paling sering diambil klien kamu?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart"
TITLE="Tanpa nambah klien, + Rp 1,25 juta sebulan"
ALT=alt("Nail studio Surabaya",["Tambah Rp 1,25 juta sebulan tanpa nambah klien","Tawarin 1 tambahan ke klien gel polos","Cuticle care, aksen 2 jari, pijat tangan, upgrade BIAB, chrome","50 klien kali Rp 25rb sebulan","Cara nawarin tambahan ke klien","Tambahan yang paling sering diambil"])
