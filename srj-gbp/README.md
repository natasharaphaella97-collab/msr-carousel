# GBP Toko Besi Sumber Rejeki Jaya (SRJ) — autopilot
- Metricool blogId 8063648 (brand "Toko Besi Sumber Rejeki Jaya"), network gmb, timezone Asia/Bangkok.
- Tiap hari: publication 10:00 WIB (teks dari queue.json) + photo 10:05 WIB (gambar sama, teks kosong).
- Gambar: srj-gbp/2026-12/<file>. URL raw: https://raw.githubusercontent.com/natasharaphaella97-collab/msr-carousel/main/srj-gbp/2026-12/<file>
- queue.json: urutan post. Item dengan "scheduled" sudah dijadwalkan. Refill = ambil item berikutnya tanpa "scheduled".
- CTA berselang: "Tanya ukuran dan harga lewat tombol Telepon di profil ini, atau mampir langsung ke toko." / "Klik Rute di profil ini untuk mampir ke toko, atau telepon dulu untuk cek stok."
- Aturan teks: tanpa @handle, alamat, nomor HP, link, harga, hashtag. Selang-seling: 1 post sebut ukuran populer ("Ready ukuran 4x4, 2x4, dan 4x6."), 1 post umum (instruksi Nana 4 Des: hollow & besi lain bisa per ukuran). Ukuran populer dari Google autocomplete: hollow 4x4, galvanis 4x4, 4x6, 2x4, 2x2, 3x3, 40x40, 4x8, 5x10.
- Watermark: _tools/brand_srj.py = logo utuh SRJ (logo_pill.png, merah→hitam) nempel kanan atas/bawah (otomatis area paling kosong). Disetujui Nana 4 Des. Foto dengan watermark toko lain (mis. "BINTANG ABADI STEEL") jangan dipakai.
- Kalau queue habis: pakai ulang item lama (tidak dipakai 21 hari terakhir) dengan teks baru.

## SEO GOOGLE (Nana 7 Des 2026) — WAJIB
- mediaAltText tiap foto: keyword DIROTASI, jangan sama terus. Pola "<keyword> - <isi foto>". Pool: toko besi Surabaya, toko besi Rungkut Surabaya, toko besi terdekat Surabaya Timur, jual hollow Surabaya, jual besi beton Surabaya, jual plat besi Surabaya, jual besi WF Surabaya, toko baja ringan Surabaya, distributor besi Surabaya. Sertakan "Sumber Rejeki Jaya" di salah satu bagian.
- Kalimat pertama teks publication pakai keyword pencarian (mis. "Jual hollow galvanis 4x4 di Surabaya: ..."), dirotasi.
