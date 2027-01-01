import sys; sys.path.insert(0,"posts24"); from altgen import alt
from helpers3 import *
C=PALETTE['mint']
OUT="/home/claude/nl-out/v24-01-08-am-chat-klien-lama"
SLIDES=[
 photo_cover("/home/claude/msr-carousel/_tools/nl/photos/h-skintone.jpg",C['bg'],C['ink'],"JANUARI SEPI?","Chat 30 klien lama, jangan cuma nunggu klien baru","+1JT",None,"kalau 10 balik ↗",pos='100% 100%',size='150% auto'),
 phone_chat("Kamu",[('r',"Halo kak, gel terakhir dari November ya 😊"),('r',"Januari ini slot masih longgar, mau aku simpenin hari apa?"),('l',"Wah iya kak, Sabtu bisa?")],("1 CHAT = 1 BOOKING","± Rp 100rb"),C['bg']),
 stamp_card("Dari 30 chat, 10 balik",10,30,"10 klien × Rp 100rb = Rp 1 juta",["→ pilih klien yang terakhir datang Okt–Nov","→ chat personal, sebut tanggal terakhirnya","→ kasih 2 pilihan hari, bukan diskon"],C['bg'],C['ink'],acc='#1F7A5A'),
 ask("Klien lama kamu terakhir di-chat kapan?","tulis di comment ↓",C['bg'],C['ink'],C['acc'],'?'),
]
CAP="Nail studio Surabaya: Januari biasanya sepi. Daripada nunggu klien baru, chat 30 klien lama yang terakhir datang Oktober–November. Kalau 10 yang balik dengan rata-rata Rp 100rb, itu ± Rp 1 juta tanpa diskon. Ini contoh hitungan ya, ganti pakai angka studio kamu. Klien lama kamu terakhir di-chat kapan?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #bisnisnailart"
TITLE="Januari sepi? Chat 30 klien lama"
ALT=alt("Nail studio Surabaya",["Januari sepi chat 30 klien lama tambah Rp 1 juta","Contoh chat ke klien lama, 1 chat 1 booking","10 dari 30 klien balik kali Rp 100rb","Klien lama terakhir di-chat kapan"])
