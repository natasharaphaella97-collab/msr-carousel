import asyncio
from covers import *
P="/home/claude/nanihongo/pay01/"; K="/home/claude/nasa_2027/p04.jpg"
S=[
 editorial("EVENT DI JEPANG","DESEMBER","2026, tanggal + lokasi","5 event, banyak yang gratis"),
 sticker(K,["Kerja di Jepang:","berapa <r>gaji bersih</r>","setelah potongan?"],"Hitungan 2026"),
 stack(P+"p_ic.jpg","Bayar di Jepang","TIER LIST","versi 2026","SWIPE BUAT RANKING"),
 kanji("残業","zangyou","Lembur","Kata yang wajib kamu tahu",P+"p_card.jpg"),
 hinomaru("CHEAT SHEET","Kalimat darurat di Jepang.","Simpan. Semoga nggak kepakai."),
 stack(K,"Sakura 2027","KAPAN","mekarnya?","TANGGAL PER KOTA"),
 sticker(P+"p_qr.jpg",["<r>PayPay</r> buat","pekerja asing:","cara daftarnya"]),
 editorial("MINGGU INI DI","TOKYO","30 Nov – 6 Des","Event &amp; festival minggu ini"),
 kanji("頑張る","ganbaru","Berusaha keras","Dipakai tiap hari di kantor",K),
]
asyncio.run(render(S,[f"m{i}.png" for i in range(9)]))
from PIL import Image
W=360;H=450;g=Image.new('RGB',(W*3+8,H*3+8),'#111')
for i in range(9): g.paste(Image.open(f"m{i}.png").resize((W,H)),((i%3)*(W+4),(i//3)*(H+4)))
g.save('feed_mock.jpg',quality=90)
