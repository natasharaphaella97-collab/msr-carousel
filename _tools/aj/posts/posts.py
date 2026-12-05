import json
P = {}
P['2026-12-06-mcb-turun'] = [
 dict(n=1,cover=1,icon='x',h='MCB SERING TURUN? <y>JANGAN CUMA DINAIKIN LAGI</y>',body='4 penyebab<br>yang harus dicek'),
 dict(n=2,label='PENYEBAB 1',icon='x',h='KELEBIHAN BEBAN',body='Terlalu banyak alat nyala bareng, melebihi daya PLN rumah.',box='Matikan 1–2 alat besar dulu, misalnya AC atau setrika.'),
 dict(n=3,label='PENYEBAB 2',icon='x',h='KORSLETING',body='Kabel fasa dan netral bersentuhan karena isolasi rusak atau digigit tikus.',box='Turun begitu alat dicolok? Curigai alat atau kabelnya.'),
 dict(n=4,label='PENYEBAB 3',icon='x',h='ARUS BOCOR',body='Kalau rumah pakai ELCB/RCBO, kabel atau alat yang lembap bisa bikin turun.',box='Paling sering pas musim hujan.'),
 dict(n=5,label='PENYEBAB 4',icon='x',h='MCB SUDAH LEMAH',body='MCB tua atau kualitas rendah bisa turun walau beban normal.',box='Ganti dengan MCB yang ampere-nya sama.'),
 dict(n=6,ic2=1,label='PENTING',icon='off',h='TURUN TERUS? <y>JANGAN DIGANJAL.</y>',q='MCB di rumahmu pernah turun gara-gara apa?',qs='Cerita di komen ↓'),
]
P['2026-12-07-nya-nym-nyy'] = [
 dict(n=1,cover=1,icon='x',h='NYA, NYM, NYY: <y>JANGAN SALAH PILIH KABEL</y>',body='Beda fungsi,<br>beda tempat pasang'),
 dict(n=2,label='KABEL 1',icon='x',h='NYA',body='Kabel inti tunggal dengan 1 lapis isolasi.',box='Wajib masuk pipa conduit, jangan ditanam langsung di tembok.'),
 dict(n=3,label='KABEL 2',icon='x',h='NYM',body='Isi 2–4 inti, dibungkus selubung luar warna putih.',box='Untuk instalasi dalam rumah: tembok dan plafon.'),
 dict(n=4,label='KABEL 3',icon='x',h='NYY',body='Selubung hitam yang lebih tebal dan kuat.',box='Untuk luar ruangan, bisa ditanam di tanah.'),
 dict(n=5,label='UKURAN',icon='x',h='UKURAN JUGA PENTING',listtitle='Umumnya di rumah:',list=['1,5 mm² untuk lampu','2,5 mm² untuk stopkontak','Beban besar? Tanya teknisi']),
 dict(n=6,ic2=1,icon='off',h='SALAH KABEL = <y>CEPAT PANAS.</y>',q='Rumahmu pakai kabel apa?',qs='Jawab di komen ↓'),
]
P['2026-12-08-daya-pln-mcb'] = [
 dict(n=1,cover=1,icon='x',h='DAYA PLN RUMAHMU BERAPA? <y>MCB-NYA HARUS SEGINI</y>',body='Tabel cepat,<br>simpan dulu'),
 dict(n=2,label='KENAPA PENTING',icon='x',h='MCB = PEMBATAS DAYA',body='MCB utama dari PLN menyesuaikan daya langganan rumahmu.',box='Itu sebabnya listrik turun kalau pemakaian melebihi daya.'),
 dict(n=3,label='TABEL 1 FASA',icon='x',h='DAYA → MCB',list=['900 VA → 4 A','1.300 VA → 6 A','2.200 VA → 10 A','3.500 VA → 16 A','4.400 VA → 20 A','5.500 VA → 25 A']),
 dict(n=4,label='MAU TAMBAH DAYA?',icon='x',h='JANGAN GANTI MCB PLN SENDIRI',body='MCB PLN bersegel. Membongkarnya termasuk pelanggaran.',box='Ajukan tambah daya lewat aplikasi PLN Mobile.'),
 dict(n=5,ic2=1,icon='off',h='DAYA RUMAHMU <y>BERAPA VA?</y>',q='Sering njeglek atau aman-aman aja?',qs='Jawab di komen ↓'),
]
P['2026-12-09-setelah-banjir'] = [
 dict(n=1,cover=1,icon='x',h='HABIS BANJIR? <y>JANGAN LANGSUNG NYALAKAN LISTRIK</y>',body='4 langkah aman<br>setelah banjir'),
 dict(n=2,label='LANGKAH 1',icon='x',h='MATIKAN MCB UTAMA',body='Lakukan dari tempat kering, tangan dan kaki kering.',box='Panel ikut terendam? Jangan disentuh, hubungi PLN atau teknisi.'),
 dict(n=3,label='LANGKAH 2',icon='x',h='CABUT SEMUA STEKER',body='Alat yang kena air jangan dipakai dulu sampai dicek.'),
 dict(n=4,label='LANGKAH 3',icon='x',h='KERINGKAN DULU',body='Stopkontak, kabel, dan panel harus benar-benar kering.',box='Ragu? Minta teknisi cek sebelum dinyalakan.'),
 dict(n=5,label='LANGKAH 4',icon='x',h='NYALAKAN BERTAHAP',body='Naikkan MCB, lalu nyalakan alat satu per satu.',box='MCB langsung turun? Matikan lagi, berarti masih ada yang bocor.'),
 dict(n=6,ic2=1,icon='off',h='SIAP SEBELUM <y>HUJAN DERAS.</y>',q='Rumahmu pernah kebanjiran?',qs='Cerita di komen ↓'),
]
P['2026-12-10-arti-tulisan-mcb'] = [
 dict(n=1,cover=1,icon='x',h='C16, 6000, 1P: <y>ARTI TULISAN DI MCB</y>',body='Biar nggak<br>salah beli'),
 dict(n=2,label='HURUF',icon='x',h='C = KURVA TRIP',body='C paling umum untuk rumah. B lebih sensitif, D untuk motor yang lonjakan arusnya besar.'),
 dict(n=3,label='ANGKA',icon='x',h='16 = AMPERE',body='Batas arus sebelum MCB memutus. Sesuaikan dengan kabel dan beban.',box='Jangan asal naikkan ampere biar nggak njeglek.'),
 dict(n=4,label='DI KOTAK KECIL',icon='x',h='6000 = KAPASITAS PUTUS',body='MCB sanggup memutus arus korsleting sampai 6.000 A (6 kA).'),
 dict(n=5,label='JUMLAH KUTUB',icon='x',h='1P, 2P, 3P',body='Rumah 1 fasa umumnya pakai 1P atau 2P. 3P untuk listrik 3 fasa.'),
 dict(n=6,ic2=1,icon='off',h='SEKARANG <y>LANGSUNG PAHAM.</y>',q='MCB di rumahmu tulisannya apa?',qs='Jawab di komen ↓'),
]
P['2026-12-11-stopkontak-panas'] = [
 dict(n=1,cover=1,icon='x',h='STOPKONTAK PANAS? <y>INI TANDA BAHAYA</y>',body='Cek 3 hal ini<br>sekarang'),
 dict(n=2,label='CEK 1',icon='x',h='STEKER LONGGAR',body='Steker yang goyang bikin titik kontak kecil, lalu panas.',box='Ganti stopkontak yang jepitnya sudah kendor.'),
 dict(n=3,label='CEK 2',icon='x',h='BEBAN KEBESARAN',body='Rice cooker, setrika, dan dispenser di satu colokan.',box='Pisahkan alat pemanas ke stopkontak berbeda.'),
 dict(n=4,label='CEK 3',icon='x',h='KABEL KEKECILAN',body='Terminal sambungan murah dengan kabel tipis cepat panas.'),
 dict(n=5,ic2=1,label='TANDA BAHAYA',icon='off',h='BAU HANGUS? <y>CABUT & MATIKAN MCB.</y>',q='Colokan mana yang paling sering panas di rumahmu?',qs='Jawab di komen ↓'),
]
P['2026-12-12-elcb-rcbo'] = [
 dict(n=1,cover=1,icon='x',h='PERNAH KESETRUM? <y>PASANG PENGAMAN INI</y>',body='Kenalan sama<br>ELCB / RCBO'),
 dict(n=2,label='BEDANYA',icon='x',h='MCB VS ELCB',body='MCB melindungi kabel dari beban lebih dan korsleting.',box='ELCB melindungi orang dari setrum.'),
 dict(n=3,label='CARA KERJA',icon='x',h='DETEKSI ARUS BOCOR',body='Ada arus bocor ke badan atau tanah? ELCB langsung memutus listrik.'),
 dict(n=4,label='PILIH',icon='x',h='30 <span style="text-transform:none">mA</span> UNTUK RUMAH',body='Sensitivitas 30 mA umum dipakai untuk melindungi orang.',box='Cocok untuk kamar mandi, dapur, dan teras.'),
 dict(n=5,label='RCBO',icon='x',h='MCB + ELCB JADI SATU',body='RCBO menggabungkan dua fungsi dalam satu modul, hemat tempat di panel.'),
 dict(n=6,ic2=1,icon='off',h='TOMBOL TEST <y>TEKAN RUTIN.</y>',q='Rumahmu sudah pasang ELCB belum?',qs='Jawab di komen ↓'),
]
for k,v in P.items(): json.dump(v,open(f'{k}.json','w'),ensure_ascii=False)
print(list(P))
