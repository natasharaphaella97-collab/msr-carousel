import json
P=json.load(open('/home/claude/work/v2/posts.json'))
def post(slug,orange,cover,bukti,masalah,trik,cek,hasil,prompt,cap,title,when):
    P[slug]=dict(orange=orange,cover=dict(zip(['a','b','ico','t','q','ans'],cover)),bukti=dict(me=bukti[0],ai=bukti[1]),
      masalah=dict(a=masalah[0],b=masalah[1],items=masalah[2]),trik=dict(zip(['a','b','body','note'],trik)),cek=cek,
      hasil=dict(a=hasil[0],b=hasil[1],rows=hasil[2],note=hasil[3]),prompt=dict(text=prompt[0],share=prompt[1]),cap=cap,title=title,when=when)
R='<b style="color:#E63B2E">%s</b>'

post('p01-hpp',False,
 ('Jual laris,','kok nggak untung?','🧮','Gelato cup 100g','Modal aslinya berapa sih?','HPP per cup kehitung rinci ✓'),
 ('Gelato cup 100g. Bahan Rp6.500, cup + sendok Rp1.200, listrik & gas Rp800. Jual Rp20.000. Hitung HPP & untungnya.','<b>HPP:</b> Rp6.500 + Rp1.200 + Rp800 = <b>Rp8.500</b><br><b>Untung per cup:</b> Rp20.000 − Rp8.500 = Rp11.500<br><b>Margin:</b> 57,5%<br>Belum termasuk gaji & sewa, mau aku hitungin juga?'),
 ('Omzet naik,','uangnya ke mana?',[['🧾','Cuma hitung bahan utama'],['📦','Lupa kemasan & ongkos'],['🤷','Harga jual pakai feeling']]),
 ('Tulis semua biaya,','AI yang hitung.','Sebut semua yang keluar buat 1 produk: bahan, kemasan, listrik, ongkos. Minta AI '+R%'hitung HPP & margin'+', lengkap dengan rumusnya.','Cek ulang angkanya pakai kalkulator.'),
 ['Tahu HPP tiap produkmu?','Kemasan udah ikut dihitung?'],
 ('Satu cup,','kelihatan untungnya.',[['Bahan','Rp6.500'],['Kemasan','Rp1.200'],['Listrik & gas','Rp800'],['Margin','57,5%']],'Ulangi tiap harga bahan naik.'),
 ('Produkku: [nama, ukuran]. Biaya per unit: bahan [Rp], kemasan [Rp], listrik/gas [Rp], lain-lain [Rp]. Harga jual [Rp]. Hitung HPP, untung per unit, dan margin dalam persen. Tampilkan rumusnya, lalu tanya biaya apa yang mungkin belum aku masukkan.','Kirim ke temen yang jualan laris tapi uangnya nggak kelihatan 🧮'),
 'Jualan laris belum tentu untung. Hitung HPP dulu, semua biaya masuk. Prompt-nya di slide terakhir.\n#hpp #umkm #tipsai #promptai #bisnis','Hitung HPP biar nggak boncos','2026-12-06T10:00:00')

post('p02-kalenderdes',True,
 ('Konten Desember','udah ada rencana?','📅','Toko nail art online','Desember mau posting apa?','Kalender 31 hari + momen penting ✓'),
 ('Tokoku jual gel polish & nail art. Bikin kalender konten Desember, ikutin momen 12.12, Natal, dan tahun baru.','<b>1–10 Des:</b> warna merah & gold buat Natal<br><b>11–12 Des:</b> hitung mundur 12.12<br><b>20–24 Des:</b> tutorial nail art Natal 5 menit<br><b>26–31 Des:</b> look glitter tahun baru<br>Lengkap tema tiap hari.'),
 ('Akhir tahun ramai,','kontenmu kosong.',[['🎄','Momen lewat, baru ingat'],['😵','Ide dadakan tiap pagi'],['📉','Kalah sama toko lain']]),
 ('Petakan momen,','baru isi kontennya.','Kasih AI produkmu dan momen bulan ini. Minta '+R%'kalender 31 hari'+' dengan tema per tanggal, kapan teaser, kapan promo.','Simpan di catatan, centang tiap selesai.'),
 ['Udah tahu mau posting apa minggu depan?','Momen Natal & tahun baru udah masuk rencana?'],
 ('Satu bulan,','tinggal eksekusi.',[['Awal bulan','tema warna'],['12.12','teaser & promo'],['Natal','tutorial'],['Tahun baru','look glitter']],'Konten momen disiapin 1 minggu sebelumnya.'),
 ('Aku jual [produk] untuk [target pembeli]. Buatkan kalender konten [bulan] 31 hari. Masukkan momen penting bulan itu, tandai kapan teaser dan kapan promo. Tiap tanggal: tema, format (foto/video/carousel), dan 1 kalimat ide. Tampilkan dalam tabel.','Kirim ke temen yang kontennya suka bolong akhir tahun 📅'),
 'Akhir tahun banyak momen. Petakan sebulan sekaligus, nggak panik tiap pagi. Prompt-nya di slide terakhir.\n#kalenderkonten #sosmed #tipsai #promptai #jualanonline','Kalender konten Desember','2026-12-06T19:00:00')

post('p03-nawar',False,
 ('Pembeli nawar?','Jawab yang luwes.','🤝','"Kak, kurangin dong"','Harga udah mepet.','Balasan tegas tapi ramah ✓'),
 ('Pembeli minta diskon 20% buat gelato box 500ml. Harga udah mepet. Bikin balasan yang sopan, nggak kasih diskon, tapi tetap closing.','Hai kak 😊 Harganya udah harga terbaik ya, soalnya pakai susu segar & tanpa pengawet. Tapi kalau ambil <b>2 box</b>, aku kasih <b>gratis 1 cone</b>. Mau aku siapin kak?'),
 ('Ditawar terus,','margin habis.',[['😓','Nggak enak nolak'],['📉','Kasih diskon, untung tipis'],['👻','Nolak kaku, pembeli kabur']]),
 ('Ganti diskon','jadi nilai tambah.','Kasih AI harga, batas diskonmu, dan bonus yang murah buatmu. Minta '+R%'balasan yang ramah, jelasin nilai, kasih alternatif'+'.','Bonus harus yang modalnya kecil.'),
 ['Punya jawaban standar buat yang nawar?','Ada bonus murah yang bisa kamu tawarkan?'],
 ('Satu balasan,','margin aman.',[['Pembuka','ramah'],['Alasan','kualitas produk'],['Alternatif','bonus kecil'],['Diskon','nggak perlu']],'Simpan jadi template di chat.'),
 ('Pembeli minta diskon [persen] untuk [produk] seharga [Rp]. Batas diskonku [persen/0]. Bonus yang bisa aku kasih: [bonus]. Buatkan balasan WhatsApp maks 3 kalimat: ramah, jelaskan nilai produk, tawarkan bonus sebagai ganti diskon, dan ajak closing.','Kirim ke temen yang suka nggak enak kalau ditawar 🤝'),
 'Ditawar terus? Nggak harus kasih diskon. Tawarkan nilai tambah. Prompt-nya di slide terakhir.\n#closing #olshop #tipsai #promptai #jualanonline','Pembeli nawar, jawab gini','2026-12-07T10:00:00')

post('p04-scriptlive',True,
 ('Live jualan','nggak bingung ngomong.','🎙️','Live 30 menit','Takut diem di depan kamera.','Rundown per 5 menit + kalimat ✓'),
 ('Mau live TikTok 30 menit jual gel polish. Bikin rundown biar nggak kehabisan bahan ngomong.','<b>0–5:</b> sapa, kasih tahu promo live<br><b>5–15:</b> swatch 5 warna terlaris<br><b>15–20:</b> jawab komentar<br><b>20–25:</b> demo pakai 1 warna<br><b>25–30:</b> ulang promo, sebut stok'),
 ('Udah live,','malah blank.',[['😶','Diem lama, penonton pergi'],['🔁','Ngulang kalimat yang sama'],['❓','Lupa sebut promo']]),
 ('Bikin rundown,','live jadi terarah.','Kasih AI durasi, produk, dan promo. Minta '+R%'rundown per 5 menit'+' plus kalimat pembuka tiap bagian dan jawaban pertanyaan umum.','Print atau taruh di HP kedua.'),
 ['Punya rundown sebelum live?','Siap jawab 5 pertanyaan paling sering?'],
 ('30 menit,','ada arahnya.',[['Pembuka','promo live'],['Inti','swatch & demo'],['Interaksi','jawab komentar'],['Penutup','ulang promo']],'Ulangi promo tiap ada penonton baru masuk.'),
 ('Aku mau live [platform] [durasi] menit jual [produk]. Promo live: [promo]. Buatkan rundown per 5 menit, kalimat pembuka tiap bagian, dan jawaban untuk 5 pertanyaan yang paling mungkin ditanya penonton. Gaya bahasa santai.','Kirim ke temen yang pengen mulai live jualan 🎙️'),
 'Live jualan bisa lancar kalau ada rundown. Minta AI susun per 5 menit. Prompt-nya di slide terakhir.\n#livejualan #tiktokshop #tipsai #promptai #umkm','Rundown live jualan 30 menit','2026-12-07T19:00:00')

post('p05-hargaadmin',False,
 ('Harga udah','potong admin?','🏷️','Gel polish di marketplace','Untungnya kok kurang?','Harga jual yang pas setelah potongan ✓'),
 ('Modal gel polish Rp25.000, mau untung Rp15.000. Potongan marketplace misal 10%. Harga jualnya berapa?','Kalau cuma <b>Rp40.000 + 10% = Rp44.000</b>, setelah dipotong 10% kamu terima Rp39.600, untung Rp14.600.<br>Yang benar: <b>Rp40.000 ÷ 0,9 = Rp44.445</b>, dibulatkan <b>Rp44.500</b>, untung ±Rp15.050 ✓'),
 ('Jual banyak,','untung kepotong.',[['🧾','Lupa hitung potongan'],['➕','Asal tambah persen'],['📉','Untung lebih kecil dari rencana']]),
 ('Hitung mundur','dari untung.','Cek potongan terbaru di aplikasi marketplace-mu. Kasih AI modal, untung, dan persennya. Minta '+R%'harga jual setelah potongan'+' plus rumusnya.','Persen potongan bisa berubah, cek tiap bulan.'),
 ['Tahu persen potongan tokomu sekarang?','Harga jualmu udah dihitung dari situ?'],
 ('Selisih kecil,','kali ratusan order.',[['Modal','Rp25.000'],['Untung','Rp15.000'],['Potongan','10% (contoh)'],['Harga jual','Rp44.500']],'Rumus: (modal + untung) ÷ (1 − potongan).'),
 ('Modal produkku [Rp], untung yang aku mau [Rp], potongan marketplace [persen] (+ biaya lain [Rp] kalau ada). Hitung harga jual supaya setelah semua potongan aku tetap dapat untung itu. Tampilkan rumus dan bulatkan ke Rp500 terdekat ke atas.','Kirim ke temen yang jualan di marketplace 🏷️'),
 'Tambah 10% belum tentu nutup potongan 10%. Hitung mundur dari untung. Prompt-nya di slide terakhir.\n#marketplace #hargajual #tipsai #promptai #jualanonline','Harga jual setelah potongan admin','2026-12-08T10:00:00')

post('p06-kartuthanks',True,
 ('Kartu kecil,','pembeli balik lagi.','💌','Paket nail art','Isi kartu terima kasih apa?','5 versi kartu, siap print ✓'),
 ('Bikin 5 versi kartu terima kasih buat paket toko nail art online. Pendek, hangat, ada ajakan kasih review.','1. "Makasih udah pilih kami! Kukumu cantik, hari kamu juga ✨"<br>2. "Ditunggu foto hasilnya ya 💅"<br>3. "Suka? Bantu kami dengan review jujurmu 🙏"<br>… sampai 5.'),
 ('Paket sampai,','lalu dilupain.',[['📦','Isinya cuma barang'],['⭐','Jarang dapat review'],['🔁','Pembeli nggak balik']]),
 ('Satu kartu,','kesan lebih hangat.','Kasih AI nama toko & gaya bahasamu. Minta '+R%'5 versi kartu maks 2 kalimat'+', ada ucapan terima kasih dan ajakan review.','Ganti-ganti versinya biar nggak bosen.'),
 ['Paketmu ada sentuhan personal?','Udah minta review dengan sopan?'],
 ('Kertas kecil,','efeknya panjang.',[['Ukuran','kartu nama'],['Isi','maks 2 kalimat'],['Ajakan','kasih review'],['Variasi','5 versi']],'Tulis tangan nama pembeli kalau sempat.'),
 ('Tokoku [nama toko] jual [produk]. Buatkan 5 versi kartu terima kasih untuk dimasukkan ke paket. Maks 2 kalimat per kartu, nada [hangat/lucu], tiap kartu ada ucapan terima kasih dan ajakan memberi review jujur. Jangan janjikan hadiah.','Kirim ke temen yang lagi packing orderan 💌'),
 'Kartu kecil di paket bikin pembeli ingat tokomu. AI bantu tulis 5 versi. Prompt-nya di slide terakhir.\n#packing #olshop #tipsai #promptai #umkm','Kartu terima kasih di paket','2026-12-08T19:00:00')

post('p07-supplier',False,
 ('Minta harga grosir','ke supplier.','📨','Supplier susu','Gimana mintanya biar dikasih?','Pesan nego yang profesional ✓'),
 ('Aku beli susu 40 liter per minggu dari supplier. Mau minta harga lebih murah. Bikin pesan nego yang sopan.','Selamat pagi Pak 🙏 Selama 6 bulan ini kami rutin ambil <b>±40 liter/minggu</b>. Rencananya kami mau <b>kontrak 3 bulan</b> ke depan. Apakah ada harga khusus untuk pembelian rutin seperti ini? Terima kasih Pak.'),
 ('Beli rutin,','harga tetap.',[['😬','Sungkan minta harga'],['💸','Bayar harga eceran terus'],['🤝','Nggak tahu cara nego']]),
 ('Tunjukin nilai,','baru minta harga.','Kasih AI volume belanjamu & lama langganan. Minta '+R%'pesan nego yang sopan'+': sebut volume rutin, tawarkan komitmen, baru tanya harga khusus.','Jangan sebut harga supplier lain kalau nggak benar.'),
 ['Pernah minta harga khusus ke supplier?','Tahu volume belanja bulananmu?'],
 ('Satu pesan,','bisa hemat tiap bulan.',[['Pembuka','sopan'],['Fakta','volume rutin'],['Tawaran','komitmen beli'],['Minta','harga khusus']],'Kirim di jam kerja, jangan malam.'),
 ('Aku beli [bahan] dari supplier [jumlah] per [minggu/bulan], sudah [lama] langganan. Aku bisa tawarkan [komitmen, misal kontrak 3 bulan / bayar tepat waktu]. Buatkan pesan WhatsApp sopan dan profesional maks 4 kalimat untuk minta harga khusus. Jangan mengancam pindah supplier.','Kirim ke temen yang belanja bahan rutin 📨'),
 'Belanja rutin? Kamu punya posisi buat nego. AI bantu tulis pesannya. Prompt-nya di slide terakhir.\n#supplier #umkm #tipsai #promptai #bisnis','Nego harga grosir ke supplier','2026-12-09T10:00:00')

post('p08-survei',True,
 ('Tanya pembeli,','jangan nebak.','📝','Toko gelato','Pembeli maunya rasa apa?','5 pertanyaan survei, siap kirim ✓'),
 ('Mau tanya pelanggan gelato soal rasa baru & ukuran. Bikin 5 pertanyaan survei singkat buat Google Form.','1. Rasa apa yang paling sering kamu beli?<br>2. Rasa baru mana yang mau kamu coba? (pilih 1)<br>3. Ukuran favorit: cup / 500ml / 1L?<br>4. Berapa kali beli dalam sebulan?<br>5. Satu hal yang mau kamu ubah dari kami?'),
 ('Mau bikin produk baru,','modal nebak.',[['🎲','Rasa baru pakai feeling'],['📦','Stok nggak laku'],['🤐','Pembeli nggak pernah ditanya']]),
 ('5 pertanyaan,','jawabannya jelas.','Kasih AI apa yang mau kamu putuskan. Minta '+R%'5 pertanyaan pilihan ganda'+' yang bisa dijawab di bawah 1 menit.','Kirim lewat WA ke pelanggan setia dulu.'),
 ['Pernah tanya langsung maunya pelanggan?','Survei kamu bisa diisi 1 menit?'],
 ('1 menit isi,','keputusan lebih yakin.',[['Jumlah','5 pertanyaan'],['Format','pilihan ganda'],['Durasi','<1 menit'],['Kirim ke','pelanggan setia']],'Setelah terkumpul, minta AI rangkum hasilnya.'),
 ('Aku mau memutuskan [keputusan, misal rasa baru / ukuran]. Pelangganku: [siapa]. Buatkan 5 pertanyaan survei untuk Google Form, kebanyakan pilihan ganda, bisa diisi di bawah 1 menit, dan 1 pertanyaan terbuka di akhir. Tambahkan kalimat pengantar 2 kalimat untuk dikirim lewat WhatsApp.','Kirim ke temen yang mau launching produk baru 📝'),
 'Mau produk baru? Tanya pembeli dulu, jangan nebak. AI bantu bikin surveinya. Prompt-nya di slide terakhir.\n#risetpasar #umkm #tipsai #promptai #bisnis','Survei pelanggan 5 pertanyaan','2026-12-09T19:00:00')

post('p09-fotonota',False,
 ('Nota tulisan tangan','jadi tabel.','🧾','Nota belanja bahan','Males ngetik ulang.','Foto nota, langsung jadi tabel ✓'),
 ('[upload foto nota belanja] Ubah jadi tabel: tanggal, barang, jumlah, harga satuan, total. Tandai tulisan yang kurang jelas.','<b>Tabel siap:</b> 8 baris, total Rp1.245.000<br>Baris 5 (<b>gula</b>): angkanya kurang jelas, <b>3 atau 8 kg?</b> Tolong cek ya.<br>Mau aku jadikan format buat copas ke Excel?'),
 ('Nota numpuk,','catatan belum masuk.',[['📚','Kertas nota hilang'],['⌨️','Ngetik ulang lama'],['❓','Akhir bulan bingung keluar berapa']]),
 ('Foto dulu,','AI yang ketik.','Pakai AI yang bisa baca gambar. Foto nota yang terang dan lurus. Minta '+R%'jadikan tabel & tandai yang nggak jelas'+'.','Wajib cek ulang angka, AI bisa salah baca.'),
 ['Nota belanja minggu ini udah dicatat?','Fotonya terang dan lurus?'],
 ('Satu foto,','langsung jadi data.',[['Input','foto nota'],['Output','tabel rapi'],['Yang dicek','angka buram'],['Simpan di','spreadsheet']],'Foto nota di hari yang sama biar nggak hilang.'),
 ('Ini foto nota belanja [toko/supplier]. Ubah jadi tabel dengan kolom: tanggal, nama barang, jumlah, satuan, harga satuan, total. Jumlahkan totalnya. Tandai baris yang tulisannya tidak jelas dan jangan menebak angkanya. Format siap copy ke spreadsheet.','Kirim ke temen yang notanya numpuk di laci 🧾'),
 'Nota tulisan tangan? Foto, minta AI jadikan tabel. Tetap cek angkanya. Prompt-nya di slide terakhir.\n#pembukuan #umkm #tipsai #promptai #bisnis','Foto nota jadi tabel','2026-12-10T10:00:00')

post('p10-targetharian',True,
 ('Target sebulan','dipecah harian.','🎯','Target Rp30 juta','Kok kerasa jauh banget?','Target harian & jumlah order jelas ✓'),
 ('Target omzet Desember Rp30 juta, harga rata-rata order Rp25.000. Pecah jadi target harian.','<b>Per hari:</b> Rp30 juta ÷ 30 = <b>Rp1 juta</b><br><b>Order per hari:</b> Rp1 juta ÷ Rp25.000 = <b>40 order</b><br>Kalau sekarang rata-rata 30 order, kurang 10. Mau aku kasih 3 ide nambah 10 order/hari?'),
 ('Target gede,','nggak tahu mulai dari mana.',[['🏔️','Angkanya kerasa jauh'],['📆','Baru sadar di akhir bulan'],['🤷','Nggak tahu kurang berapa']]),
 ('Pecah jadi kecil,','pantau tiap hari.','Kasih AI target, hari kerja, dan rata-rata nilai order. Minta '+R%'target harian + jumlah order'+', lalu ide buat nutup selisihnya.','Catat order tiap malam, bandingkan.'),
 ['Tahu butuh berapa order per hari?','Kamu cek pencapaian tiap hari?'],
 ('Rp30 juta,','jadi 40 order sehari.',[['Target bulan','Rp30 juta'],['Per hari','Rp1 juta'],['Rata-rata order','Rp25.000'],['Order/hari','40']],'Hari ramai bisa nutup hari sepi.'),
 ('Target omzetku bulan [bulan] [Rp], jumlah hari jualan [hari], rata-rata nilai per order [Rp], rata-rata order sekarang [jumlah]/hari. Hitung target omzet dan jumlah order per hari, selisihnya dengan kondisi sekarang, lalu kasih 3 ide realistis untuk menutup selisih itu.','Kirim ke temen yang lagi kejar target akhir tahun 🎯'),
 'Target bulanan kerasa jauh? Pecah jadi order per hari. Prompt-nya di slide terakhir.\n#targetpenjualan #umkm #tipsai #promptai #bisnis','Target sebulan jadi harian','2026-12-10T19:00:00')

post('p11-shift',False,
 ('Jadwal shift','nggak bikin ribut.','🗓️','Toko gelato, 5 karyawan','Ada yang minta libur.','Jadwal seminggu adil & rapi ✓'),
 ('Toko buka 10.00–22.00 tiap hari. 5 karyawan, tiap shift 2 orang, tiap orang libur 1 hari/minggu. Rina nggak bisa Sabtu. Bikin jadwal.','<b>Shift pagi</b> 10.00–16.00 & <b>shift sore</b> 16.00–22.00<br>Libur: Rina Sabtu, Dika Senin, Sari Rabu, Bayu Jumat, Tono Kamis.<br>Tiap shift selalu 2 orang ✓ Minggu & Selasa ada 1 cadangan.<br>Mau aku hitung total jam kerja tiap orang?'),
 ('Tiap minggu,','jadwal bikin pusing.',[['🧩','Susun manual, ada yang bolong'],['😠','Ada yang merasa nggak adil'],['📱','Izin dadakan bikin kacau']]),
 ('Tulis aturannya,','AI yang susun.','Kasih AI jam buka, jumlah orang per shift, jatah libur, dan permintaan khusus. Minta '+R%'jadwal seminggu dalam tabel'+' dan cek tiap shift terisi.','Cek ulang, lalu kirim ke grup karyawan.'),
 ['Jadwalmu dibagikan sebelum minggu mulai?','Jatah libur tiap orang adil?'],
 ('Aturan jelas,','jadwal adil.',[['Jam buka','10.00–22.00'],['Per shift','2 orang'],['Libur','1 hari/orang'],['Permintaan','ikut dimasukkan']],'Bikin jadwal tiap Jumat untuk minggu depan.'),
 ('Tokoku buka [jam] setiap [hari]. Karyawan: [nama]. Tiap shift butuh [jumlah] orang, tiap orang libur [jumlah] hari per minggu. Permintaan khusus: [daftar]. Buatkan jadwal shift 1 minggu dalam tabel, pastikan semua shift terisi, lalu tampilkan total jam kerja tiap orang.','Kirim ke temen yang tiap minggu pusing bikin jadwal 🗓️'),
 'Jadwal shift bikin ribut? Tulis aturannya, AI yang susun. Prompt-nya di slide terakhir.\n#karyawan #umkm #tipsai #promptai #bisnis','Jadwal shift karyawan pakai AI','2026-12-11T10:00:00')

post('p12-testimoni',True,
 ('Chat pembeli','jadi konten.','🗨️','Pembeli puas di chat','Sayang kalau cuma di HP.','Testimoni rapi, privasi aman ✓'),
 ('[paste chat pembeli yang puas] Ubah jadi teks testimoni buat konten. Jangan sebut nama & nomor.','<b>"Warnanya persis kayak di foto, dan awet 3 minggu!"</b><br>– Pembeli dari Surabaya<br>Mau aku bikinin juga caption 2 kalimat buat postingnya?'),
 ('Pujian ada,','nggak pernah dipakai.',[['📱','Numpuk di chat'],['🙈','Malu pamer'],['🔒','Takut privasi pembeli bocor']]),
 ('Ambil intinya,','lindungi privasinya.','Copy chat pembeli. Minta AI '+R%'jadikan 1 kalimat testimoni'+' tanpa nama, nomor, atau alamat. Jangan ubah maknanya.','Lebih aman, minta izin pembeli dulu.'),
 ['Punya chat pujian yang belum dipakai?','Nama & nomor pembeli udah disembunyikan?'],
 ('Satu chat,','jadi bukti sosial.',[['Ambil','kalimat inti'],['Hapus','nama & nomor'],['Tambah','kota saja'],['Pakai di','feed & listing']],'Jangan bikin testimoni palsu.'),
 ('Ini chat dari pembeliku: [paste chat]. Ambil intinya jadi 1–2 kalimat testimoni dengan kata-kata pembeli sendiri, jangan menambah klaim. Hapus nama, nomor, dan alamat; cukup tulis kotanya. Lalu buatkan caption 2 kalimat untuk posting testimoni ini.','Kirim ke temen yang chat pujiannya numpuk 🗨️'),
 'Chat pujian pembeli itu bukti sosial. Rapihin pakai AI, privasi tetap aman. Prompt-nya di slide terakhir.\n#testimoni #olshop #tipsai #promptai #jualanonline','Chat pembeli jadi testimoni','2026-12-11T19:00:00')

post('p13-produkbaru',False,
 ('Ide produk baru','dari chat pembeli.','💡','Toko nail art online','Pembeli sering nanya apa?','3 ide produk dari pertanyaan nyata ✓'),
 ('[paste 40 pertanyaan pembeli sebulan] Kelompokkan pertanyaan yang sering muncul. Ada ide produk baru dari situ?','<b>Paling sering:</b> "Ada yang buat kuku pendek?" (12×)<br><b>Kedua:</b> "Bisa dipakai tanpa lampu UV?" (9×)<br><b>Ide:</b> paket nail art kuku pendek, kutek biasa warna serupa, kartu panduan ukuran.'),
 ('Pembeli udah ngasih tahu,','kita nggak sadar.',[['💬','Pertanyaan sama terus'],['🤔','Ide produk dari feeling'],['📉','Produk baru nggak laku']]),
 ('Pertanyaan pembeli,','jadi daftar ide.','Kumpulkan pertanyaan pembeli sebulan. Minta AI '+R%'kelompokkan & hitung yang sering muncul'+', lalu kasih ide produk dari situ.','Tes kecil dulu sebelum produksi banyak.'),
 ['Kamu catat pertanyaan yang sering muncul?','Produk barumu jawab kebutuhan nyata?'],
 ('Dari 40 chat,','ketemu 3 ide.',[['Kuku pendek','12×'],['Tanpa lampu UV','9×'],['Panduan ukuran','6×'],['Langkah','tes kecil dulu']],'Ide yang paling sering ditanya, coba duluan.'),
 ('Ini pertanyaan dari pembeliku selama sebulan: [paste]. Kelompokkan berdasarkan tema dan hitung berapa kali muncul, urutkan dari yang terbanyak. Lalu beri 3 ide produk atau layanan baru yang menjawab pertanyaan itu, plus cara tes kecil untuk masing-masing.','Kirim ke temen yang lagi cari ide produk baru 💡'),
 'Ide produk baru sering ada di chat pembeli. Kasih ke AI, kelompokkan. Prompt-nya di slide terakhir.\n#ideproduk #umkm #tipsai #promptai #bisnis','Ide produk dari chat pembeli','2026-12-12T10:00:00')

post('p14-listinginggris',True,
 ('Listing Inggris','buat pembeli luar.','🌏','Gel polish lokal','Mau jual ke luar negeri.','Judul & deskripsi English natural ✓'),
 ('Ubah deskripsi gel polish ini ke bahasa Inggris yang natural buat marketplace luar: "Gel polish nude 10ml, tahan 3 minggu, perlu lampu UV/LED."','<b>Title:</b> Nude Gel Polish 10ml – Lasts up to 3 Weeks (UV/LED)<br><b>About:</b> A soft nude shade for everyday wear. Long-lasting finish, cures under a UV or LED lamp.<br>Mau aku tambahin FAQ in English?'),
 ('Mau go global,','bahasanya kaku.',[['🔤','Pakai terjemahan kata per kata'],['😕','Kalimatnya aneh dibaca'],['❓','Pembeli luar ragu']]),
 ('Bukan cuma terjemahin,','tulis ulang.','Kasih AI deskripsi aslimu dan negara tujuan. Minta '+R%'tulis ulang dalam bahasa Inggris yang natural'+', bukan terjemahan kata per kata.','Klaim tetap harus sama dengan aslinya.'),
 ['Listing kamu ada versi bahasa Inggris?','Kalimatnya kedengaran natural?'],
 ('Satu produk,','pasar lebih luas.',[['Judul','kata kunci English'],['Deskripsi','natural'],['FAQ','3 pertanyaan'],['Klaim','sama dengan asli']],'Cek aturan kirim ke negara tujuan dulu.'),
 ('Ini deskripsi produkku dalam bahasa Indonesia: [paste]. Tulis ulang dalam bahasa Inggris yang natural untuk pembeli di [negara/marketplace]: judul maks 80 karakter dengan kata kunci, deskripsi 3 kalimat, dan 3 FAQ. Jangan menambah klaim yang tidak ada di teks asli.','Kirim ke temen yang pengen jualan ke luar negeri 🌏'),
 'Mau jual ke luar? Jangan terjemahin kata per kata. Minta AI tulis ulang yang natural. Prompt-nya di slide terakhir.\n#ekspor #marketplace #tipsai #promptai #umkm','Listing bahasa Inggris buat pembeli luar','2026-12-12T19:00:00')

json.dump(P,open('/home/claude/work/v2/posts.json','w'),ensure_ascii=False,indent=1)
print(len([k for k in P if k.startswith('p')]))
