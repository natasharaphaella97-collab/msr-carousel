import sys; sys.path.insert(0,"posts22"); from altgen import alt
from helpers3 import *
C=PALETTE['sky']
OUT="/home/claude/nl-out/v22-01-03-ig-resolusi-kuku"
SLIDES=[
 magazine_cover("/home/claude/msr-carousel/_tools/nl/photos/h-berry-hand.jpg","NAIL LAB","RESOLUSI 2027","5 resolusi biar kuku awet",[("5","kebiasaan kecil"),("→","gel lebih tahan lama")],pos='100% 100%',size='160% auto',acc='#CFE3F5'),
 sticky("Resolusi paling gampang ditepati 😌","5 kebiasaan kecil ini bikin gel lebih awet dan kuku asli tetap sehat.",C['bg'],paper='#FFFFFF'),
 stamp_checklist("Resolusi kuku 2027",["Oles cuticle oil tiap malam","Jangan kupas gel sendiri","Pakai sarung tangan pas cuci piring","Refill / ganti gel tiap 3–4 minggu","Pakai kuku buat kuku, bukan alat buka kaleng"],"DEAL!",C['bg'],C['ink'],stampc='#2F6FDB'),
 calendar_page("TIAP 3–4 MINGGU","↻","JADWAL KE STUDIO",["→ catat tanggal pasang terakhir","→ DM kami buat ingetin jadwal"],'#E8F1FA','#162A40','#2F6FDB'),
 ask("Resolusi mana yang paling susah buat kamu?","tulis di comment, atau DM buat booking ↓",C['bg'],C['ink'],C['acc'],'✓'),
]
CAP="Harga gel polish: Resolusi 2027 yang paling gampang ditepati: oles cuticle oil tiap malam, jangan kupas gel sendiri, pakai sarung tangan pas cuci piring, ganti gel tiap 3–4 minggu, dan jangan pakai kuku buat buka kaleng. Mana yang paling susah buat kamu? Tulis di comment, atau DM buat booking.\n#nailartsurabaya #naillabsurabaya #gelpolish #tipskuku #nailstudiosurabaya"
TITLE="5 resolusi biar kuku awet"
ALT=alt("Harga gel polish",["5 resolusi 2027 biar kuku dan gel awet","Kebiasaan kecil bikin gel lebih awet","Cuticle oil, jangan kupas gel, sarung tangan, ganti gel 3–4 minggu","Jadwal ke nail studio tiap 3–4 minggu","Resolusi kuku yang paling susah buat kamu"])
