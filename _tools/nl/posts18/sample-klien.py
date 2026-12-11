from helpers import *
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-liner.jpg"; POS="100% 100%"; ZOOM=118; TOP=0.14
OUT="/home/claude/nl-out/sample-ig-klien"
HEADLINE="<span>Gel polos atau extension?<br></span><span class='pk'>Cek kukumu dulu</span>"
SLIDES=[
 hook2("Salah pilih bisa bikin kuku <em>cepat patah</em> atau gel cepat lepas.","Cek 3 hal ini sebelum booking."),
 item("1","Kuku asli pendek & gampang patah?","Pilih extension. Kuku langsung panjang dan lebih kuat."),
 item("2","Kuku asli sudah panjang & sehat?","Gel polos cukup. Lebih cepat dan lebih hemat."),
 item("3","Sering ngetik atau kerja pakai tangan?","Pilih panjang short–medium, bentuk almond atau square biar nggak gampang patah."),
 levels("Bedanya sekilas",[("Gel polos","± 1 jam · di kuku asli","2–3 mgg"),("Extension","± 2 jam · kuku sambung","3–4 mgg"),("Refill","± 1 jam · lanjutan extension","tiap 3 mgg")]),
 cta("Kamu tim <em>gel polos</em> atau tim <em>extension</em>?","Tulis jawabanmu di comment ↓"),
]
