# Na Nihongo carousel templates

Copy this folder to /home/claude/nanihongo (keeps the same paths the scripts expect):
  mkdir -p /home/claude/nanihongo && cp -r _tools/nanihongo/* /home/claude/nanihongo/

- p01/render.py   : base CSS (navy #1B2340, cream #F6F1E7, red #C8102E, Inter + Noto Sans CJK JP)
- batch/gen.py    : helpers cover(), text(), rows(), big(), chips(), cta() + "Kerja di Jepang" posts (10:00 WIB slot)
- cs/gen2.py      : vocab() rows (JP / romaji / arti) + "Cheat Sheet" posts (21:00 WIB slot)

Output: 1080x1350 PNG -> JPG q92, pushed to nanihongo-<slug>/s1..sN.jpg

- story.py       : bikin story 1080x1920 untuk SEMUA slide. Jalankan: python3 story.py <slug1> <slug2> ... Output: nanihongo-<slug>/st1.jpg..stN.jpg. Jadwalkan 1 STORY post per slide: st1 di +15 menit setelah carousel, lalu st2, st3... tiap +1 menit.

- photos/: foto stok yang sudah dibayar (pakai ulang, JANGAN generate baru): p_cash.jpg (bayar cash di kasir), p_ic.jpg (tap kartu IC di gate stasiun), p_qr.jpg (HP scan QR di kasir), p_card.jpg (kartu debit di mesin). Contoh pakai: pay01_gen.py (photo(), pcover()).
- p_pagoda.jpg: pagoda 5 tingkat Miyajima (Hiroshima), dari Nana 4 Des 2026. Resolusi kecil (554x554): oke buat cover stack/sticker/kanji, jangan dipakai di slide dalam ukuran besar.
- Foto dari Nana 4 Des 2026 (cover): p_tokyo_izakaya (gang izakaya Tokyo siang, dekat Tokyo Midtown Hibiya), p_shinjuku_night (jalan neon malam), p_togakushi_cedar_snow (jalan pohon cedar bersalju, Togakushi Nagano — musim dingin), p_kyoto_kimono_sakura (kimono + sakura Kyoto — musim semi), p_kyoto_sakura_boat (perahu kanal Fushimi + sakura), p_arashiyama_bamboo (hutan bambu Arashiyama). Cek ukuran sebelum full-bleed; yang kecil pakai buat kanji bg.
- Foto dari Nana 4 Des 2026 (2): p_kyoto_ninenzaka_dusk (tangga Ninenzaka Kyoto senja, kecil), p_kyoto_sannenzaka_day (jalan Sannenzaka Kyoto siang, bagus full-bleed), p_shibuya_centergai (Center-gai Shibuya siang, kecil). Semua netral musim.

ARAHAN NANA 4 Des 2026 soal foto cover: "bebas aturin, pokok menarik n bisa viral".
- Pilih foto paling eye-catching yang nyambung sama topik; cover foto (sticker/stack) boleh lebih sering dari cover polos.
- Foto besar (izakaya, sannenzaka, kimono sakura, sakura boat, bambu) untuk full-bleed; foto kecil untuk background tipis cover kanji.
- Tetap: rotasi tipe cover, jangan foto sama 2 cover berturut-turut, sakura hanya kalau topiknya musim semi/sakura.
- Auto-learn: catat cover foto vs polos di Cover log, ikuti yang save/share-nya lebih tinggi.

ATURAN NANA 7 Des 2026: "Carousel e kok banyak yg ga ada background e?" → SEMUA cover WAJIB pakai foto background.
- Pakai sticker / stack (foto full) atau kanji (merah + foto tipis). editorial (putih polos) & hinomaru (navy polos) JANGAN dipakai lagi.
- Rotasi tetap: jangan tipe sama / foto sama 2 cover berturut-turut.

ARAHAN NANA 7 Des 2026 (2): "bbrapa boleh foto di kasih biru2, di mix" + "yg foto polos km kasih logo na nihongo".
- Cover foto ada 3 rasa, DI-MIX di grid: (1) foto natural + logo (sticker/stack logo=True), (2) foto biru navy (sticker/stack tint=True, tanpa logo), (3) kanji merah + foto tipis.
- Foto natural WAJIB logo=True. Jangan 2 rasa sama berturut-turut.

- LOGO auto (8 Des): covers.py logo_for() cek terang/gelap area logo. Foto gelap -> logo tanpa kotak putih (LOGO_CLEAN), foto terang -> logo kotak putih. Cukup pakai logo=True.

- unsplash_1787030186330 (paspor Indonesia di bandara) & unsplash_1592890288564 (tangan pegang HP): Unsplash gratis, 15 Des 2026. gen18.py: helper kartu(), biaya(), sms().

- unsplash_1602007503586 (koin yen di telapak tangan) & unsplash_1608060146923 (dua orang ngobrol di izakaya malam, portrait): Unsplash gratis, 16 Des 2026. gen19.py: helper slip() mock slip gaji sebelum/sesudah, maksud() bilang vs maksud.

- unsplash_1760365366785 (orang naik sepeda di Osaka, landscape) & unsplash_1748582903405 (dua orang dari belakang antre di kafe Jepang, portrait): Unsplash gratis, 17 Des 2026. gen20.py: helper tiket() mock 青切符, denda() daftar nominal + batang, duakotak(), rumus() alur 3 langkah, tanya() pertanyaan + 2 jawaban.

- unsplash_1766731574115 (rak snack toko kecil/konbini malam, landscape) & unsplash_1576091160550 (stetoskop di meja + laptop, landscape): Unsplash gratis, 18 Des 2026. gen21.py: helper tebak() tebak angka A/B/C, jawab() angka besar, ranking() ranking prefektur + batang.

- unsplash_1769251846390 (apartemen Sapporo senja, portrait, bagus buat sticker) & unsplash_1562774555 (kartu SIM + tray di samping HP, landscape): Unsplash gratis, 19 Des 2026. gen22.py: helper kalender() mock kalender 1 bulan, hari pindah & batas dilingkari.

- unsplash_1707480085924 (jalan Tokyo pas salju turun, malam, landscape, bagus) & unsplash_1698047681432 (tangan pegang CV di meja wawancara, landscape; ada nama contoh jadi di-blur): Unsplash gratis, 21 Des 2026. covers.py: panas() cover BERITA PANAS (judul raksasa + stiker merah miring). gen24.py: helper saljubar() batang cm, tempat() 4 kartu lokasi, isian() template kalimat dengan kotak kosong.

- unsplash_1761330440311 (ruang tamu modern + AC dinding, portrait, terang): Unsplash gratis, 22 Des 2026. gen25.py: helper remote() mock remote AC (tombol kanji + romaji + arti).

- unsplash_1527456272 (telapak tangan diplester, latar gelap, portrait), unsplash_1764069138714 (Dotonbori Osaka malam, portrait), unsplash_1569508926450 (tangan lansia hitam-putih, portrait), unsplash_1709455645966 (ambulans Tokyo 東京消防庁 di Shinjuku malam, landscape): Unsplash gratis, 25 Des 2026. gen27.py: helper logat() BUKU vs OSAKA, telepon() mock panggilan 119.

- unsplash_1731939096442 (barang besar + sepeda ditaruh di depan gedung Jepang, landscape, bagus buat stack tint) & unsplash_1758465695348 (siluet pesepeda lewat depan konbini malam, landscape, ada papan toko kecil → pakai sebagai bg kanji tipis): Unsplash gratis, 28 Des 2026. gen30.py: helper langkah() alur 4 langkah, stiker() mock 粗大ごみ処理券.

- unsplash_1793701497742-66259b9fe6cf (restoran oden/izakaya Osaka, langit pink senja, landscape, banyak ruang kosong di atas buat teks sticker): Unsplash gratis, 29 Des 2026. gen31.py: helper kartu() FLASHCARD depan (ditanya) / belakang (kamu jawab), tangga() TANGGA LEVEL 1–4.
