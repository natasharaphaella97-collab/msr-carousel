import sys; sys.path.insert(0,'posts21b'); from _base import old
from helpers3 import *
o=old('p5'); C=PALETTE['lilac']
OUT="/home/claude/nl-out/v21b-12-31-am-chat-tahun-baru"
SLIDES=[
 polaroid_cover("/home/claude/msr-carousel/_tools/nl/photos/h-berry-hand.jpg",C['bg'],C['ink'],"MALAM TAHUN BARU","4 chat klien yang bikin kamu rugi","225RB",C['acc'],"kalau kamu iyain semua ↗",pos='100% 100%',size='150% auto',tape='#FFD23F'),
 sticky("Hari paling rame = hari paling gampang rugi.","4 chat ini kelihatan biasa. Kalau langsung kamu iyain, ini ruginya.",C['bg'],paper='#FFF3A8'),
 phone_chat("Klien",[('l',"Kak, bisa jam 9 malem? Abis itu aku langsung pergi 🙏"),('r',"Bisa kak, aman")],("LEMBUR TANPA BIAYA TAMBAHAN","−Rp 50rb"),C['bg']),
 phone_chat("Klien",[('l',"Glitternya full 10 jari ya kak, harganya sama kan?"),('r',"Iya kak")],("BAHAN + WAKTU GLITTER","−Rp 50rb"),C['bg']),
 phone_chat("Klien",[('l',"Kak aku telat 30 menit ya, macet parah"),('r',"Oke kak, ditunggu")],("SLOT BERIKUTNYA MUNDUR","−Rp 25rb"),C['bg']),
 phone_chat("Klien",[('l',"DP-nya nanti aja pas dateng ya kak"),('r',"Boleh kak")],("KALAU NGGAK DATENG, SLOT KOSONG","−Rp 100rb"),C['bg']),
 receipt("REKAP 31 DESEMBER",[("Lembur","50.000"),("Glitter full","50.000"),("Telat 30 menit","25.000"),("No-show tanpa DP","100.000")],("RUGI","225.000"),"RUGI",C['bg']),
 ask("Chat mana yang paling sering kamu dapet?","jawab 1, 2, 3, atau 4 ↓",C['bg'],C['ink'],C['acc'],'💬'),
]
CAP=o['CAP']; TITLE=o['TITLE']; ALT=o['ALT']
