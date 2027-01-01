import sys; sys.path.insert(0,"posts24"); from altgen import alt
from helpers3 import *
C=PALETTE['blush']
OUT="/home/claude/nl-out/v24-01-07-am-valentine"
SLIDES=[
 photo_cover("/home/claude/msr-carousel/_tools/nl/photos/h-berry-hand.jpg",C['bg'],C['ink'],"VALENTINE · MINGGU 14 FEB","Set Valentine pink + hati jangan dihargai kayak gel polos","+31RB",None,"per set ↗",pos='100% 100%',size='150% auto'),
 sticky("Hati kecil = menit tambahan.","Chrome pink, lukis hati, tempel charm. Kelihatannya manis & simpel, tapi tiap detail makan waktu & bahan.",C['bg'],paper='#FFFFFF'),
 receipt("SET VALENTINE / 1 KLIEN",[("Chrome pink 10 jari +15 mnt","15.500"),("Lukis hati 2 jari +10 mnt","9.300"),("Charm hati 2 pcs +2 mnt","5.700")],("TAMBAH","+30.500"),"JANGAN GRATIS",C['bg'],stampc='#C2416B'),
 ticket("Tiket Valentine 2027",[("TANGGAL","Minggu, 14 Februari"),("SLOT PALING DICARI","Sabtu 13 & Minggu 14 Feb"),("SET","Pink chrome + hati 2 jari")],("TAMBAH","+Rp 31rb"),'#FFE3EC','#3A1020','#E84A7F',head='VALENTINE · CONTOH HITUNGAN'),
 ask("Set Valentine di studio kamu tambah berapa?","tulis di comment ↓",C['bg'],C['ink'],C['acc'],'✦'),
]
CAP="Harga nail art Surabaya: Valentine 2027 jatuh hari Minggu, 14 Februari. Set pink + hati (chrome pink, lukis hati 2 jari, charm) nambah ± 27 menit kerja dan bahan, jadi harusnya ada tambahan ± Rp 31rb per set. Ini contoh hitungan ya, ganti pakai angka studio kamu. Set Valentine di studio kamu tambah berapa?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #nailartvalentine #bisnisnailart"
TITLE="Set Valentine tambah berapa?"
ALT=alt("Harga nail art Surabaya",["Set Valentine pink hati tambah Rp 31rb per set","Hati kecil tetap menit tambahan","Rincian chrome pink, lukis hati, charm Rp 30.500","Tiket Valentine Minggu 14 Februari 2027","Set Valentine tambah berapa"])
