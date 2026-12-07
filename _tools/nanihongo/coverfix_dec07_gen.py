import sys, asyncio
sys.path.insert(0,'/home/claude/msr-carousel/_tools/nanihongo')
from covers import *
P='/home/claude/msr-carousel/_tools/nanihongo/photos/'
C={
'0712_2000_apotek': sticker(P+'p_shinjuku_night.jpg',["Sakit pas di Jepang?","Bilang ini <r>di apotek</r>","biar nggak nunjuk-nunjuk"],"8 kalimat & kata",logo=True),
'0812_1000_cuti': stack(P+'p_arashiyama_bamboo.jpg',"Kerja 6 bulan =","10 HARI","cuti dibayar","BERLAKU BUAT PEKERJA ASING",tint=True),
'0912_1000_slipgaji': kanji("給料","kyuuryou","Gaji","Baca slip gaji pertamamu",P+'p_cash.jpg'),
'0912_2000_nyasar': stack(P+'p_shibuya_centergai.jpg',"Nyasar di Jepang?","TANYA ARAH","pakai ini","PLUS CARA NGERTI JAWABANNYA",tint=True),
'1012_1000_dokumen': sticker(P+'p_ic.jpg',["Mau kerja ke Jepang?","Cek <r>6 dokumen</r> ini","sebelum berangkat"],"Satu ketinggalan = molor",logo=True),
'1112_1000_senpai': sticker(P+'p_pagoda.jpg',["<r>8 instruksi</r> yang bakal","diteriakin senpai","tiap hari"],"Biar nggak bengong",tint=True),
'1212_1000_ramen': sticker(P+'p_shinjuku_night.jpg',["Makan <r>ramen</r> di Jepang","tapi nggak makan babi?","Tier list versi aman"],"Dari paling aman",tint=True),
'1312_2000_toilet': stack(P+'p_shibuya_centergai.jpg',"Tombol","TOILET","Jepang artinya apa?","8 KATA BIAR NGGAK SALAH PENCET",tint=True),
'1412_1000_bounenkai': sticker(P+'p_tokyo_izakaya.jpg',["Diajak <r>忘年会</r>","tapi nggak minum","alkohol? Bilang ini"],"Pesta akhir tahun kantor",logo=True),
'1512_2000_mintatolong': kanji("お願い","onegai","Minta tolong","Minta tolong juga ada levelnya",P+'p_togakushi_cedar_snow.jpg'),
}
PH=P
C2={
'0812_2000_kasar': sticker(PH+"p_tokyo_izakaya.jpg", ["6 kalimat ini", "<r>kedengeran kasar</r>", "ke atasan Jepang"], "Kamu sering pakai nggak?",logo=True),
'1112_2000_indojp': stack(PH+"p_kyoto_sannenzaka_day.jpg", "Indonesia vs Jepang", "BEDA", "6 kebiasaan", "BIAR NGGAK KAGET",logo=True),
'1312_1000_lembur': sticker(PH+"p_cash.jpg", ["Lembur di Jepang", "dibayar <r>+25%</r>", "atau lebih?"], "Aturan resmi, wajib tahu",logo=True),
'1512_1000_belanja': stack(PH+"p_cash.jpg", "Belanja hemat", "TIER LIST", "di Jepang", "DARI PALING MURAH",logo=True),
'1612_1000_mitos': sticker(PH+"p_tokyo_izakaya.jpg", ["6 mitos", "<r>kerja di Jepang</r>", "yang bikin rugi"], "Nomor 1 paling sering",logo=True),
}
C.update(C2)
asyncio.run(render(list(C.values()),[k+'.png' for k in C]))
from PIL import Image
W=270;H=338;g=Image.new('RGB',(W*5,H*3),'#111')
for i,k in enumerate(C): g.paste(Image.open(k+'.png').resize((W,H)),((i%5)*W,(i//5)*H))
g.save('sheet.jpg',quality=88)
