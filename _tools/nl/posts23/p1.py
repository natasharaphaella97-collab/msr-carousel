import sys; sys.path.insert(0,"posts23"); from altgen import alt
from helpers3 import *
C=PALETTE['gift']
OUT="/home/claude/nl-out/v23-01-04-am-imlek-merah-emas"
SLIDES=[
 polaroid_cover("/home/claude/msr-carousel/_tools/nl/photos/h-embo-chrome.jpg",C['bg'],C['ink'],"IMLEK 2027 · SABTU 6 FEB","Set Imlek merah-emas jangan dihargai kayak gel polos","+38RB",C['acc'],"per set ↗",pos='100% 100%',size='150% auto',tape='#FFD23F'),
 sticky("Merah-emas = kerja tambahan.","Red chrome, aksen emas, lukis angpao. Tiap detail nambah menit kerja & bahan. Kalau harganya sama kayak gel polos, kamu nombok.",C['bg'],paper='#FFF3D6'),
 angpao("Isi angpao 1 set Imlek",[("Red chrome 10 jari +15 mnt","15.500"),("Aksen emas 2 jari +10 mnt","9.800"),("Lukis angpao 1 jari +15 mnt","12.500")],("TAMBAH PER SET","+37.800"),'#FFE9C7','#3A1010',note="menit × Rp 50rb/jam + bahan"),
 calendar_page("FEBRUARI","6","SABTU · IMLEK 2027",["→ klien biasanya booking 1–2 minggu sebelumnya","→ pasang harga set Imlek dari sekarang"],'#FFE9C7','#3A1010','#C8102E',title="Imlek 2027 jatuh hari Sabtu"),
 ask("Set Imlek di studio kamu tambah berapa?","tulis di comment ↓",C['bg'],C['ink'],C['acc'],'✦'),
]
CAP="Harga nail art Surabaya: Imlek 2027 jatuh hari Sabtu, 6 Februari. Set merah-emas (red chrome, aksen emas, lukis angpao) nambah ± 40 menit kerja dan bahan, jadi harusnya ada tambahan ± Rp 38rb per set, bukan harga gel polos biasa. Ini contoh hitungan ya, ganti pakai angka studio kamu. Set Imlek di studio kamu tambah berapa?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #nailartimlek #bisnisnailart"
TITLE="Set Imlek merah-emas tambah berapa?"
ALT=alt("Harga nail art Surabaya",["Set Imlek merah emas tambah Rp 38rb per set","Merah emas kerja tambahan, jangan harga gel polos","Rincian red chrome, aksen emas, lukis angpao Rp 37.800","Imlek 2027 Sabtu 6 Februari, klien booking 1 sampai 2 minggu sebelumnya","Set Imlek tambah berapa"])
