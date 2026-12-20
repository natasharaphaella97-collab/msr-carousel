# ================= HAPPENING (Nana 20 Des: "bahas yg happening kadang2") =================
V.SLUGCAT[:0] = [("musim-hujan", ["hollow", "wf"]), ("harga-baja", ["rak", "truk"])]

post("2026-12-29", "18:30", "tt", "happening-musim-hujan", [
    pg(PH, f"{tag('LAGI RAMAI')}<h1>Puncak musim hujan: <span class=y>cek kanopi & pagarmu</span></h1><p>Jatim lagi siaga cuaca ekstrem sampai awal tahun.</p>"),
    hook2(PH, "SEBELUM HUJAN DERAS", "Karat & bocor <span class=y>mulainya dari yang kecil</span>", "5 titik yang paling sering kena duluan."),
    pg(PH, f"{tag('ATAP & KANOPI')}<h2>Bagian 1</h2>" + lis(["Talang: bersihkan, jangan sampai mampet", "Sekrup atap: ring karet getas? ganti", "Sambungan rangka: karat di las-lasan"])),
    pg(PH, f"{tag('PAGAR')}<h2>Bagian 2</h2>" + lis(["Kaki pagar: air menggenang bikin karat dari bawah", "Ujung hollow terbuka: tutup pakai dop biar air nggak masuk"])),
    pg(PH, f"{tag('KALAU UDAH KARAT')}<h2>Amplas, <span class=y>cat dasar, baru cat</span></h2><p>Kalau udah keropos atau bolong, potong & ganti bagian itu.</p>"),
    cta(PH, "Bagian rumahmu yang <span class=y>paling sering bocor?</span>", "Tulis di komen"),
], "Puncak musim hujan, cek kanopi & pagarmu sebelum tahun baru. BMKG memprediksi puncak musim hujan Desember sampai Maret, Jatim juga lagi siaga darurat cuaca ekstrem selama Nataru.\n\nCek 5 titik ini:\n1. Talang jangan mampet\n2. Ring karet sekrup atap getas? ganti\n3. Karat di sambungan las rangka\n4. Kaki pagar yang kena genangan\n5. Ujung hollow terbuka, tutup pakai dop\n\nUdah karat: amplas, cat dasar, baru cat. Udah keropos: potong & ganti.\n\nBagian rumahmu yang paling sering bocor? 👇",
    "#kanopisidoarjo #pagarbesisidoarjo #tokobesisidoarjo", "Toko besi Sidoarjo", "Puncak musim hujan: cek kanopi & pagarmu")

ig("2026-12-30", "happening-harga-baja-dunia", "LAGI RAMAI", [
    pg(PH, f"{tag(COVER)}<h1>Harga baja dunia lagi turun. <span class=y>Besi di toko ikut turun?</span></h1><p>Kabar yang lagi ramai di berita ekonomi.</p>"),
    hook2(PH, "BERITANYA", "Bijih besi turun <span class=y>±21% dari puncak Mei</span>", "Produksi baja China juga terendah dalam 8 tahun."),
    pg(PH, f"{tag('TAPI')}<h2>Nggak langsung <span class=y>sama dengan harga toko</span></h2>" + lis(["Harga lokal ikut pabrik dalam negeri", "Kurs rupiah ikut berpengaruh", "Ongkos angkut & stok lama juga dihitung"])),
    pg(PH, f"{tag('YANG BISA KAMU LAKUKAN')}<h2>Bandingkan <span class=y>yang setara</span></h2>" + lis(["Minta harga per kg + ukuran & tebal lengkap", "Tanya harga berlaku sampai kapan", "Belanja besar? cek ulang sebelum bayar"])),
    cta(PH, "Kamu lagi nunggu harga turun <span class=y>atau beli sekarang?</span>", "Tulis di komen"),
], "Harga baja dunia lagi turun, besi di toko ikut turun?\n\nBerita minggu ini: harga bijih besi turun ±21% dari puncaknya di bulan Mei, dan produksi baja China terendah dalam 8 tahun.\nTapi harga di toko nggak langsung ikut: ada harga pabrik dalam negeri, kurs, ongkos angkut, dan stok.\n\nTips: minta harga per kg + ukuran & tebal lengkap, tanya harga berlaku sampai kapan.\n\nKamu lagi nunggu harga turun atau beli sekarang?",
   "#hargabesisurabaya #besibetonsidoarjo #tokobesisidoarjo", "Jual besi beton Sidoarjo")

SRJPLAN = [("2026-12-31", "ba-2026-12-29-happening-musim-hujan", None, "Toko besi Rungkut Surabaya", "hollow")]
