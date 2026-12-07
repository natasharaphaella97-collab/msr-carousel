import sys, asyncio
sys.path.insert(0,'/home/claude/msr-carousel/_tools/nanihongo')
from covers import *
P='/home/claude/msr-carousel/_tools/nanihongo/photos/'
C={
'0712_2000_apotek': sticker(P+'p_shinjuku_night.jpg',["Sakit pas di Jepang?","Bilang ini <r>di apotek</r>","biar nggak nunjuk-nunjuk"],"8 kalimat & kata"),
'0812_1000_cuti': stack(P+'p_arashiyama_bamboo.jpg',"Kerja 6 bulan =","10 HARI","cuti dibayar","BERLAKU BUAT PEKERJA ASING"),
'0912_1000_slipgaji': kanji("給料","kyuuryou","Gaji","Baca slip gaji pertamamu",P+'p_cash.jpg'),
'0912_2000_nyasar': stack(P+'p_shibuya_centergai.jpg',"Nyasar di Jepang?","TANYA ARAH","pakai ini","PLUS CARA NGERTI JAWABANNYA"),
'1012_1000_dokumen': sticker(P+'p_ic.jpg',["Mau kerja ke Jepang?","Cek <r>6 dokumen</r> ini","sebelum berangkat"],"Satu ketinggalan = molor"),
'1112_1000_senpai': sticker(P+'p_pagoda.jpg',["<r>8 instruksi</r> yang bakal","diteriakin senpai","tiap hari"],"Biar nggak bengong"),
'1212_1000_ramen': sticker(P+'p_shinjuku_night.jpg',["Makan <r>ramen</r> di Jepang","tapi nggak makan babi?","Tier list versi aman"],"Dari paling aman"),
'1312_2000_toilet': stack(P+'p_shibuya_centergai.jpg',"Tombol","TOILET","Jepang artinya apa?","8 KATA BIAR NGGAK SALAH PENCET"),
'1412_1000_bounenkai': sticker(P+'p_tokyo_izakaya.jpg',["Diajak <r>忘年会</r>","tapi nggak minum","alkohol? Bilang ini"],"Pesta akhir tahun kantor"),
'1512_2000_mintatolong': kanji("お願い","onegai","Minta tolong","Minta tolong juga ada levelnya",P+'p_togakushi_cedar_snow.jpg'),
}
asyncio.run(render(list(C.values()),[k+'.png' for k in C]))
from PIL import Image
W=270;H=338;g=Image.new('RGB',(W*5,H*2),'#111')
for i,k in enumerate(C): g.paste(Image.open(k+'.png').resize((W,H)),((i%5)*W,(i//5)*H))
g.save('sheet.jpg',quality=88)
