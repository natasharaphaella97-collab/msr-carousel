import sys; sys.path.insert(0,"posts23"); from altgen import alt
from helpers3 import *
C=PALETTE['lilac']
OUT="/home/claude/nl-out/v23-01-05-pm-pedicure-nombok"
SLIDES=[
 polaroid_cover("/home/claude/msr-carousel/_tools/nl/photos/h-berry-hand.jpg",C['bg'],C['ink'],"LAYANAN 'GAMPANG'","Pedicure Rp 40rb? Kamu nombok tiap klien","−18RB",C['acc'],"per klien ↗",pos='100% 100%',size='150% auto',tape='#B8A1F0'),
 sticky("Kaki juga 45 menit.","Rendam, kutikula, potong, scrub, pijat, poles. Waktunya hampir sama kayak gel polos tangan.",C['bg'],paper='#FFFFFF'),
 receipt("PEDICURE / 1 KLIEN",[("45 mnt × 50rb/jam","37.500"),("Garam, scrub, lotion","8.000"),("Sewa & listrik 1 slot","12.000")],("BIAYA","57.500"),"BUKAN 40RB",C['bg'],stampc='#6B3FD1'),
 report_card("Rapor Pedicure","Studio Kamu",[("Waktu kerja dihitung","5"),("Bahan dihitung","7"),("Sewa tempat dihitung","4"),("Harga 40rb vs biaya 57,5rb","3")],"Belum naik kelas. Minimal Rp 60rb ya!",C['bg'],C['ink']),
 ask("Pedicure di studio kamu berapa?","tulis harganya di comment ↓",C['bg'],C['ink'],C['acc'],'?'),
]
CAP="Harga nail art Surabaya: Pedicure sering dijual murah karena dianggap layanan gampang. Padahal 45 menit kerja + bahan + sewa tempat = ± Rp 57.500 per klien. Dijual Rp 40rb artinya nombok ± Rp 18rb tiap klien. Ini contoh hitungan ya, ganti pakai angka studio kamu. Pedicure di studio kamu berapa?\n#nailartsurabaya #nailartistindonesia #naillabsurabaya #pedicure #bisnisnailart"
TITLE="Pedicure Rp 40rb? Kamu nombok"
ALT=alt("Harga nail art Surabaya",["Pedicure Rp 40rb nombok Rp 18rb per klien","Pedicure 45 menit hampir sama kayak gel polos","Biaya pedicure Rp 57.500 per klien","Rapor harga pedicure, minimal Rp 60rb","Pedicure di studio kamu berapa"])
