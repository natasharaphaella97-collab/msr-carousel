from helpers import *
import sys; sys.path.insert(0,'posts20'); from altgen import alt
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-skintone.jpg"; POS="100% 100%"; ZOOM=118; TOP=0.14
OUT="/home/claude/nl-out/v20-12-28-ig-gel-terus-klien"
HEADLINE="<span>Pakai gel terus-terusan,<br>aman nggak?<br></span><span class='pk'>Cek tanda ini</span>"
SLIDES=[
 hook2("Gel-nya jarang jadi masalah. Yang bikin kuku rusak biasanya <em>cara lepas & jarang jeda</em>.","Ganti rutin, lepas dengan benar, kasih jeda kalau kuku minta."),
 steps("Tanda kuku perlu jeda",["Kuku tipis & lentur","Gampang terkelupas","Ada bintik putih","Kutikula kering & pecah"]),
 levels("Biar tetap aman",[("Ganti gel","tiap 2–3 minggu","Rutin"),("Lepas gel","soak-off di nailist","Aman"),("Kuku tipis","oles cuticle oil","Jeda dulu")]),
 cta("Kamu biasanya <em>langsung pasang lagi</em> atau kasih jeda?","Tulis di comment atau DM buat booking ↓"),
]
CAP="Nail art Surabaya Barat: Pakai gel terus-terusan biasanya aman, asal diganti rutin dan dilepas dengan benar. Kalau kuku mulai tipis, lentur, atau gampang terkelupas, kasih jeda dulu. Kamu biasanya langsung pasang lagi atau kasih jeda?\n#nailartsurabaya #nailartsurabayabarat #naillabsurabaya #gelpolish"
ALT=alt("Nail art Surabaya Barat",["Pakai gel terus-terusan aman atau nggak","Kuku rusak karena cara lepas dan jarang jeda","Tanda kuku perlu jeda: tipis, terkelupas, bintik putih","Ganti gel tiap 2 sampai 3 minggu, soak-off di nailist","Langsung pasang lagi atau kasih jeda"])
