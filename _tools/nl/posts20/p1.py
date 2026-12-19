from helpers import *
import sys; sys.path.insert(0,'posts20'); from altgen import alt
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-embo-chrome.jpg"; POS="100% 100%"; ZOOM=118; TOP=0.16
OUT="/home/claude/nl-out/v20-12-26-am-price-list"
HEADLINE="<span>Price list 2027<br>wajib ada<br></span><span class='pk'>5 baris ini</span>"
SLIDES=[
 hook2("Harga yang nggak ditulis = harga yang <em>gampang digratisin</em>.","Remove, repair, refill sering lolos karena nggak ada di price list."),
 ctx("Contoh hitungan","Patokan harganya:","(Bahan + waktu Rp 50rb/jam + sewa & alat Rp 19rb) lalu +20%. Ganti pakai angka studio kamu."),
 steps("5 baris wajib",["Gel polos · ±&nbsp;Rp&nbsp;100rb","Remove gel · ±&nbsp;Rp&nbsp;25rb","Repair 1 jari · ±&nbsp;Rp&nbsp;15rb","Extension polos · ±&nbsp;Rp&nbsp;180rb","Refill 3 minggu · ±&nbsp;Rp&nbsp;120rb"]),
 item("+","Tambahan yang sering lupa","Nail art per jari mulai ± Rp 6rb, dan DP booking biar slot nggak kosong."),
 cta("Dari 5 baris ini, mana yang <em>belum ada</em> di price list kamu?","Tulis jawabanmu di comment ↓"),
]
CAP="Harga nail art Surabaya: Harga yang nggak ditulis paling gampang digratisin. Ini 5 baris yang wajib ada di price list kamu sebelum 2027, lengkap dengan contoh hitungan. Ganti pakai angka studio kamu ya. Dari 5 ini, mana yang belum ada di price list kamu?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart"
TITLE="Price list 2027 wajib ada 5 baris ini"
ALT=alt("Harga nail art Surabaya",["Price list nail art 2027 wajib ada 5 baris","Harga yang nggak ditulis gampang digratisin","Rumus harga bahan, waktu, sewa tambah 20 persen","Gel polos Rp 100rb, remove Rp 25rb, repair Rp 15rb, extension Rp 180rb, refill Rp 120rb","Nail art per jari mulai Rp 6rb dan DP booking","Baris price list yang belum ada"])
