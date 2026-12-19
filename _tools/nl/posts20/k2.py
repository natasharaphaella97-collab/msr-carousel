from helpers import *
import sys; sys.path.insert(0,'posts20'); from altgen import alt
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-almond.jpg"; POS="50% 50%"; TOP=0.14
OUT="/home/claude/nl-out/v20-12-27-ig-gel-vs-kuteks-klien"
HEADLINE="<span>Gel polish atau<br>kuteks biasa?<br></span><span class='pk'>Ini bedanya</span>"
SLIDES=[
 hook2("Kuteks biasa awet <em>beberapa hari</em>, gel bisa 2–3 minggu.","Bedanya di cara keringnya: gel dikeringin pakai lampu."),
 levels("Awet berapa lama?",[("Kuteks biasa","kering sendiri","3–5 hari"),("Gel polish","dicuring lampu","2–3 mgg"),("Gel + builder","lebih kuat","3–4 mgg")]),
 steps("Pilih gel kalau kamu",["Mau awet 2–3 minggu","Nggak sempat touch-up","Mau kilap tahan lama","Kuku gampang patah (+ builder)"]),
 cta("Kamu tim <em>gel</em> atau tim <em>kuteks biasa</em>?","Tulis di comment atau DM buat booking ↓"),
]
CAP="Harga gel polish: Kuteks biasa awet beberapa hari, gel polish bisa 2–3 minggu karena dikeringin pakai lampu. Kuku gampang patah? Tambah builder biar lebih kuat. Kamu tim gel atau tim kuteks biasa?\n#nailartsurabaya #nailartsurabayabarat #naillabsurabaya #gelpolish"
ALT=alt("Harga gel polish",["Gel polish atau kuteks biasa, ini bedanya","Kuteks biasa awet beberapa hari, gel 2 sampai 3 minggu","Kuteks 3 sampai 5 hari, gel 2 sampai 3 minggu, gel builder 3 sampai 4 minggu","Kapan pilih gel polish","Tim gel atau tim kuteks biasa"])
