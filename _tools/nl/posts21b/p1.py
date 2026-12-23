import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))) if '__file__' in dir() else None
sys.path.insert(0,'posts21b'); from _base import old
from helpers3 import *
o=old('p1'); C=PALETTE['gift']
OUT="/home/claude/nl-out/v21b-12-29-am-wrapping-paper"
SLIDES=[
 polaroid_cover("/home/claude/msr-carousel/_tools/nl/photos/h-embo-chrome.jpg",C['bg'],C['ink'],"LAGI VIRAL DI TIKTOK","Wrapping paper nails dijual Rp&nbsp;80rb?","−23RB",C['acc'],"tiap klien kamu nombok ↗",pos='100% 100%',size='170% auto'),
 sticky("Tiap kuku jadi kado kecil 🎁","Lagi rame musim liburan. Tapi waktunya hampir 2x gel polos, dan sering dihargai kayak nail art biasa.",C['bg']),
 receipt("1 SET WRAPPING PAPER",[("Waktu 90 mnt × 50rb/jam","75.000"),("Gel dasar + top","15.000"),("Liner + chrome","5.000"),("4 pita mini 3D","8.000")],("BIAYA","103.000"),"NOMBOK",'#F4EFE6'),
 compare_nails("Kalau dijual Rp 80rb vs harga sehat",("Rp 80rb<br>(−Rp 23rb)","80RB",0.45),("Rp 135rb<br>(+Rp 32rb)","135RB",0.85),'#FFF1E6','#1E1A17','#E5989B',C['bg'],"pita & garis kecil itu yang makan waktu!"),
 ask("Wrapping paper nails di studio kamu berapa?","tulis di comment ya ↓",C['bg'],C['ink'],C['acc'],'?'),
]
CAP=o['CAP']; TITLE=o['TITLE']; ALT=o['ALT']
