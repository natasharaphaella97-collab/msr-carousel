import sys; sys.path.insert(0,"posts24"); from altgen import alt
from helpers3 import *
C=PALETTE['sky']
OUT="/home/claude/nl-out/v24-01-07-pm-ganti-warna"
SLIDES=[
 photo_cover("/home/claude/msr-carousel/_tools/nl/photos/h-liner.jpg",C['bg'],C['ink'],"KLIEN BERUBAH PIKIRAN","Udah 3 jari, klien minta ganti warna","16RB",None,"hilang tiap kali ↗",pos='100% 100%',size='150% auto'),
 phone_chat("Klien",[('l',"Kak, kok di kuku warnanya beda ya dari botolnya 😅"),('l',"Ganti yang lain aja deh kak"),('r',"Boleh kak, aku hapus dulu ya")],("HAPUS 3 JARI + PASANG ULANG","≈ 18 MENIT"),C['bg']),
 calculator("Ongkos ganti warna di tengah jalan","18 mnt × 50.000/jam + gel 1.500","16.500","bukan salah kamu, tapi kamu yang nombok",C['bg'],C['ink'],C['acc']),
 stamp_checklist("Biar nggak kejadian lagi",["Swatch dulu di 1 kuku","Tunjukin di bawah lampu terang","Bilang: ganti setelah dipasang ada biaya","Tulis di price list"],"AMAN",C['bg'],C['ink'],stampc='#2F6FDB'),
 ask("Ganti warna di tengah jalan kamu tagih atau gratis?","jawab tagih / gratis ↓",C['bg'],C['ink'],C['acc'],'?'),
]
CAP="Harga gel polish: Udah 3 jari dipasang, klien minta ganti warna. Hapus + pasang ulang makan ± 18 menit, jadi ongkosnya ± Rp 16.500 tiap kali. Biar nggak kejadian: swatch di 1 kuku dulu dan bilang dari awal kalau ganti setelah dipasang ada biaya. Ini contoh hitungan ya, ganti pakai angka studio kamu. Kamu tagih atau gratis?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #gelpolish #bisnisnailart"
TITLE="Udah 3 jari, klien minta ganti warna"
ALT=alt("Harga gel polish",["Klien ganti warna setelah 3 jari hilang Rp 16rb","Chat klien minta ganti warna, 18 menit kerja ulang","Ongkos ganti warna Rp 16.500","Swatch 1 kuku dulu, tulis di price list","Ganti warna tagih atau gratis"])
