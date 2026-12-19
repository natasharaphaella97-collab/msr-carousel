from helpers import *
import sys; sys.path.insert(0,'posts20'); from altgen import alt
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-liner.jpg"; POS="100% 100%"; ZOOM=118; TOP=0.14
OUT="/home/claude/nl-out/v20-12-26-ig-kutikula-klien"
HEADLINE="<span>Kutikula kering<br>& pecah-pecah?<br></span><span class='pk'>Rawat gini aja</span>"
SLIDES=[
 hook2("Kutikula yang terawat bikin nail art <em>kelihatan lebih rapi</em>.","Cukup 2 menit sebelum tidur."),
 steps("Rawat kutikula di rumah",["Oles cuticle oil tiap malam","Pakai hand cream habis cuci tangan","Dorong pelan habis mandi","Jangan digigit atau dicabut","Potong? Serahin ke nailist"]),
 levels("Seberapa sering?",[("Cuticle oil","sebelum tidur","Tiap hari"),("Dorong kutikula","habis mandi","1x seminggu"),("Potong kutikula","di nailist","Jangan sendiri")]),
 cta("Kutikula kamu tim <em>rajin dioles</em> atau tim lupa?","Tulis di comment atau DM buat booking ↓"),
]
CAP="Nail art Surabaya Barat: Kutikula kering dan pecah-pecah bikin nail art kelihatan kurang rapi. Cukup oles cuticle oil 2 menit sebelum tidur, dan jangan dicabut sendiri. Kutikula kamu tim rajin dioles atau tim lupa?\n#nailartsurabaya #nailartsurabayabarat #naillabsurabaya #cuticleoil"
ALT=alt("Nail art Surabaya Barat",["Cara rawat kutikula kering di rumah","Kutikula terawat bikin nail art lebih rapi","Cuticle oil tiap malam, hand cream, jangan dicabut","Jadwal rawat kutikula","Tim rajin oles atau tim lupa"])
