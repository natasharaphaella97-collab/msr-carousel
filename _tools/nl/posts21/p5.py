from helpers2 import *
import sys; sys.path.insert(0,'posts21'); from altgen import alt
THEME=THEMES['lilac']
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-berry-hand.jpg"; POS="100% 100%"; STRIPSIZE="150% auto"
OUT="/home/claude/nl-out/v21-12-31-am-chat-tahun-baru"
TAG="MALAM TAHUN BARU"
HEADLINE="4 chat klien yang bikin kamu rugi"
BIG="Rp&nbsp;225rb"
SLIDES=[
 hook("Hari terakhir tahun ini paling rame. <em>Paling gampang rugi</em> juga.","4 chat ini kelihatan biasa. Kalau langsung kamu iyain, ini ruginya."),
 chat("CHAT 1",[('l',"Kak, bisa jam 9 malem? Abis itu aku langsung pergi 🙏"),('r',"Bisa kak, aman")],("Lembur tanpa biaya tambahan","−Rp 50rb")),
 chat("CHAT 2",[('l',"Glitternya full 10 jari ya kak, harganya sama kan?"),('r',"Iya kak")],("Bahan + waktu glitter","−Rp 50rb")),
 chat("CHAT 3",[('l',"Kak aku telat 30 menit ya, macet parah"),('r',"Oke kak, ditunggu")],("Slot berikutnya mundur","−Rp 25rb")),
 chat("CHAT 4",[('l',"DP-nya nanti aja pas dateng ya kak"),('r',"Boleh kak")],("Kalau nggak dateng, slot kosong","−Rp 100rb")),
 notes("Total 1 hari",[("Lembur","Rp 50rb"),("Glitter full","Rp 50rb"),("Telat 30 menit","Rp 25rb"),("No-show tanpa DP","Rp 100rb")],("Rugi","± Rp 225rb"),"Contoh hitungan"),
 ask("Chat mana yang <em>paling sering</em> kamu dapet?"),
]
CAP="Nail art Surabaya Barat: Malam tahun baru paling rame, tapi juga paling gampang rugi. Lembur tanpa biaya, glitter full tanpa tambahan, klien telat, dan DP nanti aja. Kalau semuanya kamu iyain, bisa ± Rp 225rb hilang sehari. Ini contoh hitungan ya. Chat mana yang paling sering kamu dapet?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #nailarttahunbaru #bisnisnailart"
TITLE="4 chat klien tahun baru yang bikin rugi"
ALT=alt("Nail art Surabaya Barat",["4 chat klien malam tahun baru bikin rugi Rp 225rb","Hari terakhir tahun paling rame paling gampang rugi","Chat klien minta jam 9 malam, lembur rugi Rp 50rb","Chat glitter full 10 jari harga sama rugi Rp 50rb","Chat klien telat 30 menit rugi Rp 25rb","Chat DP nanti aja, no-show rugi Rp 100rb","Total rugi Rp 225rb sehari","Chat klien yang paling sering kamu dapet"])
