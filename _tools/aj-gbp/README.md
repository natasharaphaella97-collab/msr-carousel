# Abadi Jaya GBP watermark
Template disetujui Nana 12 Nov 2026: logo bulat kiri + "Toko Listrik" putih kecil + "ABADI JAYA" kuning besar (Poppins Black, RGB 254,200,20), soft shadow, posisi atas/bawah otomatis (area lebih tenang). Tanpa tagline, tanpa alamat.
Pakai: copy brand_aj.py + logo_icon.png ke /home/claude/aj, download Poppins-Black.ttf ke /tmp/fonts/, lalu
  python3 -c "import sys;sys.path.insert(0,'/home/claude/aj');from brand_aj import brand;brand('in.jpg','out.jpg')"
Nama file: <isi-foto>-toko-listrik-abadi-jaya-surabaya.jpg. Foto ke aj-gbp/YYYY-MM/.

Cadangan kalau foto asli habis & Canva kena quota cooldown: card.py (card(out,l1,l2,l2y,bullets,icon)) bikin kartu hitam-kuning 1080x1080, lalu brand(). Riwayat: 5-14 Des 2026 = kartu (kontaktor dari Canva, sisanya card.py).

## SEO GOOGLE (Nana 7 Des 2026) — WAJIB (MENGGANTI format alt text lama "deskripsi + Toko Listrik Abadi Jaya Surabaya")
- mediaAltText tiap foto: keyword DIROTASI, jangan sama terus. Pola "<keyword> - <isi foto>". Pool: toko listrik Surabaya, toko listrik Rungkut Surabaya, toko listrik terdekat Surabaya Timur, toko alat listrik Surabaya, toko elektrikal Surabaya, jual MCB Schneider Surabaya, jual kontaktor Schneider Surabaya, toko panel listrik Surabaya, grosir kabel listrik Surabaya. Sertakan "Abadi Jaya 89".
- Kalimat pertama teks publication pakai keyword pencarian (mis. "Jual kontaktor Schneider di Surabaya: ..."), dirotasi.
