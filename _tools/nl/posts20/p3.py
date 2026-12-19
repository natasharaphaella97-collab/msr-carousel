from helpers import *
import sys; sys.path.insert(0,'posts20'); from altgen import alt
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-emboss-floral.jpg"; POS="100% 100%"; ZOOM=118; TOP=0.16
OUT="/home/claude/nl-out/v20-12-27-am-revisi-desain"
HEADLINE="<span>Klien minta ganti desain<br>setelah selesai?<br></span><span class='pk'>Itu kerja 1 jam lagi</span>"
SLIDES=[
 hook2("Ulang 10 jari karena klien <em>berubah pikiran</em> = ± Rp 62rb biaya kamu.","Kalau salahnya dari kamu, perbaiki gratis. Kalau klien berubah pikiran, itu layanan baru."),
 ctx("Contoh hitungan","Harga revisi:","± 10 menit per jari (Rp 50rb/jam) + bahan Rp 1.200 per jari, lalu +20%."),
 item("1","Ganti 1 jari","Rp 8.300 + bahan Rp 2.000 = Rp 10.300 → jual ± Rp 12rb."),
 item("2","Ganti 3 jari","Rp 25.000 + bahan Rp 6.000 = Rp 31.000 → jual ± Rp 37rb."),
 item("3","Ulang 10 jari","Rp 50.000 + bahan Rp 12.000 = Rp 62.000 → jual ± Rp 74rb."),
 levels("Harga revisi desain",[("1 jari","10 menit","±&nbsp;Rp&nbsp;12rb"),("3 jari","30 menit","±&nbsp;Rp&nbsp;37rb"),("10 jari","1 jam","±&nbsp;Rp&nbsp;74rb")]),
 cta("Klien ganti desain setelah selesai, kamu <em>tagih atau gratis</em>?","Tulis jawabanmu di comment ↓"),
]
CAP="Harga nail art Surabaya: Klien minta ganti desain setelah selesai itu bukan revisi, itu kerja baru. Kalau salahnya dari kamu, perbaiki gratis. Kalau klien berubah pikiran, ada harganya. Ini contoh hitungan ya. Kamu tagih atau gratis?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart"
TITLE="Ganti desain setelah selesai = kerja 1 jam lagi"
ALT=alt("Harga nail art Surabaya",["Klien minta ganti desain setelah selesai","Ulang 10 jari biaya Rp 62rb","Rumus harga revisi 10 menit per jari","Ganti 1 jari sekitar Rp 12rb","Ganti 3 jari sekitar Rp 37rb","Ulang 10 jari sekitar Rp 74rb","Tabel harga revisi desain","Revisi desain ditagih atau gratis"])
