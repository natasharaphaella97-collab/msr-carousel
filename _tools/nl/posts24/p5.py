import sys; sys.path.insert(0,"posts24"); from altgen import alt
from helpers3 import *
C=PALETTE['peach']
OUT="/home/claude/nl-out/v24-01-09-am-garansi"
SLIDES=[
 photo_cover("/home/claude/msr-carousel/_tools/nl/photos/g-bottles.jpg",C['bg'],C['ink'],"GARANSI TANPA BATAS","Garansi lifting yang nggak ada aturannya","308RB",None,"bocor sebulan ↗"),
 sticky("Garansi itu bagus, asal ada batasnya.","Tanpa aturan, klien balik minggu ke-3 minta rapihin gratis, padahal kukunya dipakai ngungkit.",C['bg'],paper='#FFFFFF'),
 calculator("Kalau garansi nggak dibatasi","20 klien × 2 jari × Rp 7.700","308.000","8 menit + bahan per jari, tiap bulan",C['bg'],C['ink'],C['acc']),
 report_card("Rapor Garansi","Studio Kamu",[("Ada batas hari (3–5 hari)","4"),("Beda lifting vs patah","5"),("Ditulis di nota / price list","3"),("Cek foto hari pertama","7")],"Belum lulus. Tulis aturannya minggu ini!",C['bg'],C['ink']),
 ask("Garansi di studio kamu berapa hari?","tulis angkanya di comment ↓",C['bg'],C['ink'],C['acc'],'?'),
]
CAP="Harga extension kuku: Garansi lifting itu bagus, asal ada aturannya. Kalau 20 klien sebulan balik rapihin rata-rata 2 jari tanpa batas hari, itu ± Rp 308rb kerja gratis. Batasi 3–5 hari, bedain lifting vs patah, dan tulis di nota. Ini contoh hitungan ya, ganti pakai angka studio kamu. Garansi di studio kamu berapa hari?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #nailextension #bisnisnailart"
TITLE="Garansi tanpa aturan = Rp 308rb bocor"
ALT=alt("Harga extension kuku",["Garansi lifting tanpa aturan bocor Rp 308rb sebulan","Garansi bagus asal ada batasnya","20 klien kali 2 jari kali Rp 7.700","Rapor garansi: batas hari, lifting vs patah, nota","Garansi di studio kamu berapa hari"])
