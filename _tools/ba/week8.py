"""BA 21-27 Des + SRJ 21-27 Des (report 13 Des).
Pelajaran minggu 5-6 (data matang 30 Nov-8 Des): TikTok tebak/angka rata-rata ±165 vs istilah murni ±145; istilah yang nempel ke proyek
(carport 457, sambungan 303, baut 271) jauh di atas istilah abstrak (baja ringan 73, transaksi 89, besi beton 3 102).
Perubahan: istilah 10:00 cuma 2x/minggu dan harus nempel ke proyek (teralis, gudang baja); slot 10:00 lain = panduan hitung / cek / kesalahan tukang.
Tiap post bertopik ukuran/berat punya 1 slide DIAGRAM (dg.py). Slide 2 = hook kedua. 1 CTA (komen). Foto lewat variety.py."""
import json, sys
from playwright.sync_api import sync_playwright
import week7 as W, variety as V, dg
pg, rows, lis, tag, cta, COVER = W.pg, W.rows, W.lis, W.tag, W.cta, W.COVER
T, REPO = W.T, W.REPO

V.SLUGCAT[:0] = [("kolom", ["rak", "truk"]), ("lewatan", ["rak", "truk"]), ("d13", ["rak", "truk"]), ("cek-besi-beton", ["rak", "truk"]),
                 ("teralis", ["hollow"]), ("tebal-hollow", ["hollow"]), ("gudang", ["wf"]), ("rak-siku", ["sikulubang"]),
                 ("reng", ["rak", "truk"]), ("rangka-atap", ["wf", "rak"]), ("pipa", ["rak", "truk"]), ("tebak-as", ["rak", "truk"]),
                 ("cek-cnp", ["rak", "wf", "unp"]), ("cek-wiremesh", ["kawatram", "expanded"]), ("bordes-tangga", ["plat", "pickup"]),
                 ("plat-12-15", ["plat", "pickup", "truk"]), ("tebak-siku", ["sikulubang"]), ("wf-tidur", ["wf"])]

def dgs(label, head, svg, note=""):
    return f'<div class=shC></div><div class=pad>{tag(label)}<h2>{head}</h2><div style="margin-top:34px">{svg}</div>' + (f'<p class=s>{note}</p>' if note else "") + "</div>"
def hook2(ph, label, head, sub):
    return pg(ph, f"{tag(label)}<h1>{head}</h1><p>{sub}</p>")
PH = "rak-1.jpg"  # placeholder, diganti variety.py

P = []
def post(date, time, net, slug, slides, text, tags, kw, title=None):
    assert tags.count("#") == 3, slug
    P.append(dict(date=date, time=time, net=net, slug=f"ba-{date}-{slug}", slides=slides, text=text, tags=tags, kw=kw, title=title))

def tebak(title, sub, qhead, opts, ahead, table, note, use, diagram):
    s = W.tebak([PH] * 3, "TEBAK DULU", title, sub, qhead, opts, "B", ahead, table, note, use)
    return s[:3] + [diagram] + s[3:]

def istilah(cover_t, sub, h2, h2sub, pairs, q):
    s = [pg(PH, f"{tag(COVER)}<h1>{cover_t}</h1><p>{sub}</p>"), hook2(PH, "SEBELUM PESAN", h2, h2sub)]
    for i, (a, b, pa, pb) in enumerate(pairs, 1):
        s.append(pg(PH, f"{tag(f'ISTILAH {i}')}<h2><span class=y>{a}</span> vs <span class=y>{b}</span></h2><p><b>{a}</b> = {pa}</p><p><b>{b[0].upper()+b[1:]}</b> = {pb}</p>"))
    s.append(cta(PH, q, " · ".join(f"{a} vs {b}" for a, b, *_ in pairs[:2]) + " · ..."))
    return s

# ================= TIKTOK 10:00 =================
post("2026-12-21", "10:00", "tt", "panduan-kolom-praktis", [
    pg(PH, f"{tag(COVER)}<h1>Kolom praktis 3 m butuh <span class=y>berapa batang besi?</span></h1><p>Contoh hitungan biar nggak kurang pas ngecor.</p>"),
    hook2(PH, "SERING KEJADIAN", "Kurang <span class=y>1 batang</span>, ngecor bisa molor sehari", "Hitung dulu sebelum tukang mulai."),
    dgs("CONTOHNYA", "Kolom <span class=y>15 × 15 cm</span>, tinggi 3 m", dg.kolom()),
    pg(PH, f"{tag('BESI UTAMA')}<h2>4 batang × 3,4 m = <span class=y>13,6 m</span></h2><p>3 m tinggi + ±40 cm buat sambungan/ikat ke sloof dan ring balok.</p><p><b>Beli 2 batang besi 10</b> (1 batang = 12 m).</p>"),
    pg(PH, f"{tag('BEGEL')}<h2>21 begel × ±56 cm = <span class=y>±11,8 m</span></h2><p>3 m ÷ 15 cm + 1 = 21 begel.</p><p><b>Beli 1 batang besi 8.</b></p><p class=s>Contoh hitungan. Ukuran & jarak ikuti gambar kerja.</p>"),
    cta(PH, "Rumahmu <span class=y>berapa kolom?</span>", "Tulis jumlah & tingginya"),
], "Kolom praktis 3 m butuh berapa batang besi?\n\nContoh: kolom 15 × 15 cm, 4 besi 10, begel besi 8 jarak 15 cm.\nBesi utama: 4 × 3,4 m (3 m + ±40 cm sambungan) = 13,6 m → beli 2 batang besi 10.\nBegel: 21 × ±56 cm = ±11,8 m → 1 batang besi 8.\n\nContoh hitungan, ukuran & jarak ikuti gambar kerja.\n\nRumahmu berapa kolom? 👇",
    "#besibetonsidoarjo #bangunrumahsidoarjo #tokobesisurabaya", "Jual besi beton Sidoarjo", "Kolom praktis 3 m butuh berapa batang besi?")

post("2026-12-22", "10:00", "tt", "kesalahan-wf-tidur", [
    pg(PH, f"{tag(COVER)}<h1>WF dipasang <span class=y>tidur</span>, balok bisa melendut</h1><p>Besinya sama, posisinya yang salah.</p>"),
    hook2(PH, "KESALAHAN TUKANG", "Besinya <span class=y>nggak kurang</span>, cuma kebalik", "Satu putaran 90° bikin bedanya jauh."),
    dgs("BEDANYA", "Berdiri vs <span class=y>tidur</span>", dg.wf_orient(), "Beban dari atas, panah kuning."),
    pg(PH, f"{tag('ANGKANYA')}<h2>Bisa <span class=y>lebih dari 10×</span> lebih kaku</h2>" + rows([("WF 150 × 75 berdiri", "±666 cm⁴"), ("WF 150 × 75 tidur", "±50 cm⁴")]) + "<p class=s>Momen inersia, makin besar makin kaku.</p>"),
    pg(PH, f"{tag('CARA CEK')}<h2>Badan WF <span class=y>tegak</span></h2><p>Buat balok, bagian tengah (badan) berdiri vertikal, sayapnya di atas dan bawah. Detail ikuti perencana.</p>"),
    cta(PH, "Pernah lihat WF <span class=y>dipasang tidur?</span>", "Ceritain di komen"),
], "WF dipasang tidur, balok bisa melendut.\n\nBesinya sama, posisinya yang salah. WF 150 × 75 posisi berdiri kekakuannya (momen inersia) ±666 cm⁴, posisi tidur cuma ±50 cm⁴. Bedanya lebih dari 10×.\nBuat balok: badan WF tegak, sayap di atas dan bawah. Detail ikuti perencana.\n\nPernah lihat WF dipasang tidur? 👇",
    "#besiwfsidoarjo #kontraktorsidoarjo #besiwfsurabaya", "Jual besi WF Sidoarjo", "WF dipasang tidur, balok bisa melendut")

post("2026-12-23", "10:00", "tt", "istilah-teralis", istilah(
    "Istilah teralis biar <span class=y>nggak salah pesan</span>", "Jendela aman, ukuran pas.",
    "Salah sebut, teralisnya <span class=y>beda dari bayangan</span>", "4 istilah ini sering muncul pas pesan teralis.", [
    ("Teralis mati", "teralis buka", "dilas permanen ke kusen.", "bisa dibuka, pakai engsel dan kunci."),
    ("Besi nako", "besi strip", "batang kotak pejal kecil.", "plat pipih panjang."),
    ("Teralis dalam", "teralis luar", "dipasang di sisi dalam jendela.", "di sisi luar, lebih kena hujan, cat anti karat wajib."),
    ("Jeruji rapat", "jeruji renggang", "lebih aman, besinya lebih banyak.", "lebih hemat, celah lebih besar."),
], "Teralis di rumahmu <span class=y>mati atau buka?</span>"),
    "Istilah teralis yang sering muncul pas pesan:\n• Teralis mati vs teralis buka: dilas permanen / bisa dibuka pakai engsel\n• Besi nako vs besi strip: kotak pejal kecil / plat pipih panjang\n• Teralis dalam vs luar: sisi dalam jendela / sisi luar, cat anti karat wajib\n• Jeruji rapat vs renggang: lebih aman / lebih hemat\n\nTeralis di rumahmu mati atau buka? 👇",
    "#teralissidoarjo #hollowsurabaya #tokobesisidoarjo", "Toko besi Sidoarjo", "Istilah teralis biar nggak salah pesan")

post("2026-12-24", "10:00", "tt", "cek-cnp", [
    pg(PH, f"{tag(COVER)}<h1>Cek CNP <span class=y>sebelum diangkut</span></h1><p>4 hal, 3 menit.</p>"),
    hook2(PH, "SERING KETAHUAN BELAKANGAN", "Ketahuan tipis <span class=y>setelah dirangkai</span>?", "Telat. Cek di toko aja."),
    dgs("BACA UKURANNYA", "CNP <span class=y>125 × 50 × 20 × 2,3</span>", dg.cnp(), "Tinggi × lebar × bibir × tebal, dalam mm."),
    pg(PH, f"{tag('1–2')}<h2>Tebal & <span class=y>bibirnya</span></h2>" + lis(["Ukur tebal pakai jangka sorong", "Bibir 20 mm lurus, nggak penyok"])),
    pg(PH, f"{tag('3–4')}<h2>Lurus & <span class=y>beratnya</span></h2>" + lis(["Bidik dari ujung, pastikan nggak melintir", "Timbang 1 batang: CNP 125 tebal 2,3 mm, 6 m ±27 kg"])),
    cta(PH, "Kamu biasanya <span class=y>cek yang mana?</span>", "Tebal, bibir, lurus, atau berat?"),
], "Cek CNP sebelum diangkut:\n1. Ukur tebal pakai jangka sorong\n2. Bibir 20 mm lurus, nggak penyok\n3. Bidik dari ujung, nggak melintir\n4. Timbang 1 batang (CNP 125 × 50 × 20 tebal 2,3 mm, 6 m ±27 kg)\n\nKamu biasanya cek yang mana? 👇",
    "#cnpsidoarjo #rangkaatapsurabaya #tokobesisidoarjo", "Toko besi Taman Sidoarjo", "Cek CNP sebelum diangkut")

post("2026-12-25", "10:00", "tt", "kesalahan-reng", [
    pg(PH, f"{tag(COVER)}<h1>Genteng melorot? <span class=y>Cek jarak reng</span></h1><p>Bukan gentengnya yang salah.</p>"),
    hook2(PH, "KESALAHAN TUKANG", "Reng dipasang <span class=y>pakai kira-kira</span>", "Genteng nggak ngait sempurna, lama-lama geser."),
    pg(PH, f"{tag('FAKTANYA')}<h2>Jarak reng <span class=y>ikut gentengnya</span></h2><p>Tiap jenis dan merek genteng punya jarak reng sendiri. Lihat spesifikasi produsen.</p>"),
    pg(PH, f"{tag('CARA CEK')}<h2>Pasang <span class=y>1 baris contoh</span></h2>" + lis(["Ukur 1 genteng atau cek spesifikasinya", "Pasang 2–3 genteng dulu di reng", "Pas ngait & rata, baru lanjut semua"])),
    cta(PH, "Atapmu <span class=y>genteng atau spandek?</span>", "Tulis di komen"),
], "Genteng melorot? Cek jarak reng.\n\nJarak reng ikut jenis dan merek genteng, bukan kira-kira. Lihat spesifikasi produsen, pasang 1 baris contoh dulu (2–3 genteng), pastikan ngait dan rata, baru lanjut semua.\n\nAtapmu genteng atau spandek? 👇",
    "#bajaringansidoarjo #rangkaatapsurabaya #tokobesisidoarjo", "Toko baja ringan Sidoarjo", "Genteng melorot? Cek jarak reng")

post("2026-12-26", "10:00", "tt", "istilah-gudang-baja", istilah(
    "Istilah gudang baja biar <span class=y>nggak bingung</span> pas belanja", "Dari kolom sampai bracing.",
    "Bangun gudang? <span class=y>4 istilah ini</span> pasti keluar", "Biar ngerti pas tukang atau perencana ngomong.", [
    ("Kolom", "rafter", "tiang tegak, biasanya WF.", "balok miring penopang atap."),
    ("Base plate", "angkur", "plat di kaki kolom.", "baut yang ditanam di beton, tempat base plate dibaut."),
    ("Gording", "bracing", "batang melintang tempat atap dipasang.", "batang silang penahan goyang."),
    ("Bentang", "jarak portal", "jarak kolom kiri ke kanan.", "jarak antar rangka depan ke belakang."),
], "Dari 4 ini, mana yang <span class=y>baru kamu tahu?</span>"),
    "Istilah gudang baja yang sering muncul pas belanja:\n• Kolom vs rafter: tiang tegak / balok miring penopang atap\n• Base plate vs angkur: plat di kaki kolom / baut yang ditanam di beton\n• Gording vs bracing: batang tempat atap dipasang / batang silang penahan goyang\n• Bentang vs jarak portal: jarak kolom kiri-kanan / jarak antar rangka depan-belakang\n\nDari 4 ini, mana yang baru kamu tahu? 👇",
    "#besiwfsidoarjo #gudangbajasurabaya #kontraktorsidoarjo", "Jual besi WF Sidoarjo", "Istilah gudang baja biar nggak bingung")

post("2026-12-27", "10:00", "tt", "tebak-as", tebak(
    "Tebak: besi as <span class=y>25 mm, 1 meter</span> beratnya berapa?", "Batang bulat pejal. Tebak dulu, baru geser.",
    "As <span class=y>25 mm × 1 m</span>", [("A", "±1 kg"), ("B", "±3,9 kg"), ("C", "±8 kg")],
    "Berat <span class=y>per meter</span>", [("As 16 mm", "±1,6 kg"), ("As 20 mm", "±2,5 kg"), ("As 25 mm", "±3,9 kg"), ("As 32 mm", "±6,3 kg")],
    "Berat teoritis: diameter² × 0,00617 kg/m.", ("Buat <span class=y>pesan potongan</span>", "As sering dibeli potong per meter. Tahu beratnya, tahu kira-kira biayanya."),
    dgs("PENAMPANGNYA", "Pejal, <span class=y>nggak berongga</span>", dg.as_bulat(), "Makanya lebih berat dari pipa seukuran.")),
    "Besi as 25 mm panjang 1 meter, beratnya berapa?\nA. ±1 kg\nB. ±3,9 kg\nC. ±8 kg\n\nJawabannya di slide 3. Tadi kamu jawab apa? 👇",
    "#besiassidoarjo #bengkellassurabaya #tokobesisidoarjo", "Distributor besi Sidoarjo", "Tebak: besi as 25 mm 1 meter beratnya berapa?")

# ================= TIKTOK 18:30 =================
def tt(date, slug, s, cap, tags, kw, title):
    post(date, "18:30", "tt", slug, s, cap + "\n\nJawabannya di slide 3. Tadi kamu jawab apa? 👇", tags, kw, title)

tt("2026-12-21", "tebak-berat-hollow-2x4", tebak(
    "Tebak: hollow 2x4 <span class=y>1 batang</span> beratnya berapa?", "Tebal 1,2 mm, panjang 6 m.",
    "Hollow <span class=y>2x4 tebal 1,2</span>", [("A", "±3 kg"), ("B", "±6,5 kg"), ("C", "±12 kg")],
    "Berat <span class=y>per batang 6 m</span>", [("Tebal 1,0", "±5,5 kg"), ("Tebal 1,2", "±6,5 kg"), ("Tebal 1,6", "±8,6 kg")],
    "Hollow 20 × 40 mm, berat teoritis.", ("Buat <span class=y>cek tebal</span>", "Timbang 1 batang. Jauh lebih ringan dari tabel, kemungkinan lebih tipis."),
    dgs("UKURANNYA", "2x4 = <span class=y>20 × 40 mm</span>", dg.hollow("20", "40", "tebal 1,2", 180, 360))),
    "Hollow 2x4 tebal 1,2 mm, panjang 6 m. Beratnya berapa?\nA. ±3 kg\nB. ±6,5 kg\nC. ±12 kg",
    "#hollowsidoarjo #tokobesisurabaya #plafonsidoarjo", "Jual hollow galvanis Sidoarjo", "Tebak: hollow 2x4 1 batang beratnya berapa?")

post("2026-12-22", "18:30", "tt", "kaprah-plat-12-15", [
    pg(PH, f"{tag(COVER)}<h1>Plat 1,2 vs 1,5 <span class=y>cuma beda 0,3 mm?</span></h1><p>Kelihatan tipis bedanya, timbangannya nggak.</p>"),
    pg(PH, f"{tag('SALAH KAPRAH')}<h2>\"Beda 0,3 mm <span class=y>nggak ngaruh</span>\"</h2><p>Padahal beratnya beda seperempat.</p>"),
    dgs("FAKTANYA", "1 lembar beda <span class=y>±7 kg</span>", dg.plat_tebal(), "1,5 mm ±25% lebih berat dari 1,2 mm."),
    pg(PH, f"{tag('CARA CEK')}<h2>Ukur <span class=y>pakai jangka sorong</span></h2><p>Di pinggir lembaran. Pas pesan, selalu sebut tebalnya, jangan cuma \"plat 4x8\".</p>"),
    cta(PH, "Kamu dulu ngira <span class=y>beda jauh atau dikit?</span>", "Jujur ya 😄"),
], "Plat 1,2 vs 1,5 cuma beda 0,3 mm? Beratnya beda ±7 kg per lembar.\nPlat 4x8 kaki (±1,22 × 2,44 m): tebal 1,2 mm ±28 kg, tebal 1,5 mm ±35 kg (berat teoritis).\nUkur pakai jangka sorong, dan selalu sebut tebal pas pesan.\n\nKamu dulu ngira beda jauh atau dikit? 👇",
    "#platbesisidoarjo #bengkellassurabaya #tokobesisidoarjo", "Toko besi Taman Sidoarjo", "Plat 1,2 vs 1,5 cuma beda 0,3 mm?")

tt("2026-12-23", "tebak-berat-pipa", tebak(
    "Tebak: pipa 1 inch <span class=y>medium</span> beratnya berapa?", "Panjang 6 m. Tebak dulu, baru geser.",
    "Pipa <span class=y>1 inch medium</span>, 6 m", [("A", "±7 kg"), ("B", "±14,5 kg"), ("C", "±30 kg")],
    "Berat <span class=y>per batang 6 m</span>", [("3/4 inch", "±9,4 kg"), ("1 inch", "±14,5 kg"), ("1½ inch", "±21,4 kg")],
    "Pipa medium (BS 1387), berat teoritis tanpa lapisan galvanis.", ("Buat <span class=y>cek medium vs light</span>", "Light lebih tipis, jadi lebih ringan. Timbang kalau ragu."),
    dgs("PENAMPANGNYA", "Yang bikin berat: <span class=y>tebal dindingnya</span>", dg.tiga())),
    "Pipa 1 inch medium, panjang 6 m. Beratnya berapa?\nA. ±7 kg\nB. ±14,5 kg\nC. ±30 kg",
    "#pipagalvanissidoarjo #pipabesisurabaya #tokobesisidoarjo", "Distributor besi Sidoarjo", "Tebak: pipa 1 inch medium beratnya berapa?")

tt("2026-12-24", "tebak-siku-50", tebak(
    "Tebak: siku 50x50x5 <span class=y>1 batang</span> beratnya berapa?", "Panjang 6 m. Tebak dulu, baru geser.",
    "Siku <span class=y>50 × 50 × 5</span>, 6 m", [("A", "±10 kg"), ("B", "±22,6 kg"), ("C", "±40 kg")],
    "Berat <span class=y>per batang 6 m</span>", [("40 × 40 × 4", "±14,5 kg"), ("50 × 50 × 5", "±22,6 kg"), ("60 × 60 × 6", "±32,5 kg")],
    "Berat teoritis, ukuran standar JIS.", ("Buat <span class=y>atur angkut</span>", "10 batang siku 50 sudah ±226 kg. Cek kapasitas kendaraan."),
    dgs("BACA UKURANNYA", "Sisi × sisi × <span class=y>tebal</span>", dg.siku())),
    "Siku 50 × 50 × 5, panjang 6 m. Beratnya berapa?\nA. ±10 kg\nB. ±22,6 kg\nC. ±40 kg",
    "#besisikusidoarjo #rakbesisurabaya #tokobesisidoarjo", "Distributor besi Sidoarjo", "Tebak: siku 50x50x5 1 batang beratnya berapa?")

post("2026-12-25", "18:30", "tt", "kesalahan-lewatan", [
    pg(PH, f"{tag(COVER)}<h1>Sambungan besi cuma <span class=y>sejengkal</span>?</h1><p>Kelihatan nyambung, belum tentu kuat.</p>"),
    pg(PH, f"{tag('SALAH KAPRAH')}<h2>\"Yang penting <span class=y>ketumpuk & diikat</span>\"</h2><p>Panjang tumpukannya (lewatan) itu yang nentuin.</p>"),
    dgs("CONTOH UMUM", "Lewatan <span class=y>±40 × diameter</span>", dg.lewatan(), "Angka pastinya ditentukan perencana."),
    pg(PH, f"{tag('CARA CEK')}<h2>Ukur <span class=y>sebelum ngecor</span></h2><p>Bawa meteran, cek tumpukan tiap sambungan. Ikuti panjang di gambar kerja.</p>"),
    cta(PH, "Di proyekmu <span class=y>lewatannya berapa?</span>", "Tulis di komen"),
], "Sambungan besi beton cuma ditumpuk sejengkal? Belum tentu kuat.\nPanjang lewatan (tumpukan) ditentukan perencana. Contoh yang sering dipakai ±40 × diameter: besi 10 ±40 cm, besi 13 ±52 cm, besi 16 ±64 cm.\nCek pakai meteran sebelum ngecor, ikuti gambar kerja.\n\nDi proyekmu lewatannya berapa? 👇",
    "#besibetonsidoarjo #kontraktorsidoarjo #bangunrumahsurabaya", "Toko besi Taman Sidoarjo", "Sambungan besi cuma sejengkal?")

post("2026-12-26", "18:30", "tt", "kaprah-tebal-hollow", [
    pg(PH, f"{tag(COVER)}<h1>Hollow lebih tebal <span class=y>belum tentu lebih bagus</span></h1><p>Pilih sesuai fungsinya.</p>"),
    pg(PH, f"{tag('SALAH KAPRAH')}<h2>\"Pokoknya <span class=y>yang paling tebal</span>\"</h2><p>Hasilnya: rangka berat, tiang & sambungan ikut nanggung, biaya naik.</p>"),
    pg(PH, f"{tag('FAKTANYA')}<h2>4x4 per batang 6 m</h2>" + rows([("Tebal 1,2", "±8,8 kg"), ("Tebal 1,6", "±11,6 kg"), ("Tebal 2,0", "±14,3 kg")]) + "<p class=s>2,0 mm ±60% lebih berat dari 1,2 mm.</p>"),
    dgs("BEDANYA DI MANA", "Ukuran luar sama, <span class=y>dindingnya beda</span>", dg.hollow("40", "40", "1,2–2,0", 260, 260)),
    pg(PH, f"{tag('CARA PILIH')}<h2>Tanya <span class=y>fungsinya dulu</span></h2><p>Rangka utama & tiang beda kebutuhannya dengan jeruji atau hiasan. Ikuti saran tukang/perencana.</p>"),
    cta(PH, "Kamu tim <span class=y>tebal atau secukupnya?</span>", "Tulis di komen"),
], "Hollow lebih tebal belum tentu lebih bagus.\nHollow 4x4 per batang 6 m: tebal 1,2 ±8,8 kg, 1,6 ±11,6 kg, 2,0 ±14,3 kg (berat teoritis). 2,0 mm ±60% lebih berat dari 1,2 mm.\nRangka jadi berat, tiang dan sambungan ikut nanggung. Pilih sesuai fungsi, ikuti saran tukang/perencana.\n\nKamu tim tebal atau secukupnya? 👇",
    "#hollowsidoarjo #kanopisurabaya #tokobesisidoarjo", "Jual hollow galvanis Sidoarjo", "Hollow lebih tebal belum tentu lebih bagus")

tt("2026-12-27", "tebak-bordes-tangga", [
    pg(PH, f"{tag(COVER)}<h1>Tangga 14 anak tangga butuh <span class=y>berapa lembar plat bordes?</span></h1><p>Anak tangga 25 × 90 cm.</p>"),
    pg(PH, f"{tag('TEBAK DULU')}<h2>Plat bordes <span class=y>4x8 kaki</span></h2>" + rows([("A", "1 lembar"), ("B", "2 lembar"), ("C", "4 lembar")]) + "<p class=s>Jawabannya di slide berikut.</p>"),
    dgs("JAWABAN: B", "1 lembar = <span class=y>9 potong</span>", dg.bordes_lembar(), "244 ÷ 25 = 9 potong, 122 cm cukup buat 90 cm."),
    pg(PH, f"{tag('HITUNGNYA')}<h2>14 ÷ 9 = 1,6 → <span class=y>2 lembar</span></h2><p>Sisa 4 potong bisa buat bordes kecil atau cadangan.</p><p class=s>Contoh. Kalau pakai tekukan bibir, ukuran potong ikuti tukang.</p>"),
    cta(PH, "Tadi kamu jawab <span class=y>A, B, atau C?</span>", "Jujur ya 😄"),
], "Tangga 14 anak tangga (25 × 90 cm) butuh berapa lembar plat bordes 4x8 kaki?\nA. 1 lembar\nB. 2 lembar\nC. 4 lembar",
    "#platbordessidoarjo #tanggabesisurabaya #tokobesisidoarjo", "Toko besi Taman Sidoarjo", "Tangga 14 anak tangga butuh berapa lembar plat bordes?")

# ================= IG + FB 10:00 =================
def ig(date, slug, label, slides, text, tags, kw):
    post(date, "10:00", "ig", slug, [x.replace(COVER, label) for x in slides], text + W.IGEND, tags, kw)

ig("2026-12-21", "ketuker-pipa-hollow-as", "SERING KETUKER", [
    pg(PH, f"{tag(COVER)}<h1>Pipa, hollow, as: <span class=y>beda apa?</span></h1><p>Sama-sama batang panjang, fungsinya beda.</p>"),
    hook2(PH, "SALAH SEBUT", "Minta <span class=y>\"pipa kotak\"</span>, maksudnya hollow?", "Biar yang datang sesuai, kenali bedanya."),
    dgs("BEDANYA", "Lihat <span class=y>penampangnya</span>", dg.tiga()),
    pg(PH, f"{tag('UKURANNYA')}<h2>Cara sebut <span class=y>beda-beda</span></h2>" + rows([("Pipa", "inch (½, ¾, 1)"), ("Hollow", "cm (2x4, 4x4)"), ("As", "mm (16, 25)")])),
    pg(PH, f"{tag('BERATNYA')}<h2>As 25 mm vs pipa 1 inch</h2>" + rows([("As 25 mm / m", "±3,9 kg"), ("Pipa 1\" medium / m", "±2,4 kg")]) + "<p class=s>Pejal vs berongga, berat teoritis.</p>"),
    cta(PH, "Kamu lagi butuh <span class=y>yang mana?</span>", "Pipa, hollow, atau as?"),
], "Pipa, hollow, as sering ketuker.\n\nPipa: bulat berongga, ukuran inch (½, ¾, 1).\nHollow: kotak berongga, ukuran cm (2x4, 4x4).\nAs: bulat pejal, ukuran mm (16, 25).\n\nAs 25 mm ±3,9 kg/m, pipa 1 inch medium ±2,4 kg/m (berat teoritis).\n\nKamu lagi butuh yang mana?",
   "#pipabesisidoarjo #hollowsurabaya #tokobesisidoarjo", "Distributor besi Sidoarjo")

ig("2026-12-22", "panduan-rangka-atap", "PANDUAN PILIH", [
    pg(PH, f"{tag(COVER)}<h1>Rangka atap: baja ringan, CNP, atau <span class=y>WF?</span></h1><p>Pilih dari bentang dan bebannya.</p>"),
    hook2(PH, "BIAR NGGAK SALAH BELI", "Salah pilih, <span class=y>bisa kelebihan atau kurang</span>", "3 bahan ini fungsinya beda."),
    pg(PH, f"{tag('1. BAJA RINGAN')}<h2>Rangka atap <span class=y>rumah</span></h2><p>Ringan, cepat dipasang, nggak dimakan rayap. Umum buat genteng dan spandek rumah tinggal.</p>"),
    pg(PH, f"{tag('2. CNP')}<h2>Gording <span class=y>kanopi & gudang kecil</span></h2><p>Lebih tebal dari baja ringan. Sering jadi gording di atas rangka utama.</p>"),
    pg(PH, f"{tag('3. WF')}<h2>Bentang lebar & <span class=y>beban berat</span></h2><p>Buat kolom dan rafter gudang atau bangunan besar.</p><p class=s>Ukuran final ikuti perencana/tukang.</p>"),
    cta(PH, "Atapmu pakai <span class=y>rangka apa?</span>", "Baja ringan, CNP, atau WF?"),
], "Rangka atap: baja ringan, CNP, atau WF?\n\nBaja ringan: rangka atap rumah, ringan, cepat pasang, anti rayap.\nCNP: gording kanopi dan gudang kecil.\nWF: bentang lebar dan beban berat, kolom & rafter gudang.\nUkuran final ikuti perencana/tukang.\n\nAtapmu pakai rangka apa?",
   "#bajaringansidoarjo #rangkaatapsurabaya #tokobesisidoarjo", "Toko baja ringan Sidoarjo")

ig("2026-12-23", "cek-besi-beton-datang", "PANDUAN CEK", [
    pg(PH, f"{tag(COVER)}<h1>Besi beton datang? <span class=y>Cek 4 hal ini</span></h1><p>Sebelum truk pergi.</p>"),
    hook2(PH, "SEBELUM TANDA TANGAN", "Truk udah pergi, <span class=y>baru ketahuan kurang?</span>", "Cek di tempat, 5 menit."),
    pg(PH, f"{tag('1–2')}<h2>Jumlah & <span class=y>ukurannya</span></h2>" + lis(["Hitung batang, cocokkan dengan nota", "Ukur diameter pakai jangka sorong"])),
    pg(PH, f"{tag('3–4')}<h2>Berat & <span class=y>tulisannya</span></h2>" + lis(["Timbang 1 batang: besi 10 full 12 m ±7,4 kg", "Cari tulisan timbul di badan besi (SNI)"])),
    pg(PH, f"{tag('BERAT ACUAN')}<h2>Per batang <span class=y>12 m</span></h2>" + rows([("Besi 8", "±4,7 kg"), ("Besi 10", "±7,4 kg"), ("Besi 12", "±10,7 kg"), ("Besi 16", "±19 kg")]) + "<p class=s>Berat nominal, ada toleransi sedikit.</p>"),
    cta(PH, "Kamu biasanya <span class=y>cek yang mana?</span>", "Jumlah, ukuran, berat, atau tulisan?"),
], "Besi beton datang? Cek 4 hal ini sebelum truk pergi:\n1. Hitung batang, cocokkan dengan nota\n2. Ukur diameter pakai jangka sorong\n3. Timbang 1 batang (besi 10 full 12 m ±7,4 kg)\n4. Cari tulisan timbul SNI di badan besi\n\nKamu biasanya cek yang mana?",
   "#besibetonsidoarjo #bangunrumahsurabaya #tokobesisidoarjo", "Jual besi beton Sidoarjo")

ig("2026-12-24", "cek-wiremesh", "PANDUAN CEK", [
    pg(PH, f"{tag(COVER)}<h1>Cek wiremesh <span class=y>sebelum dipasang</span></h1><p>4 hal, pakai meteran & jangka sorong.</p>"),
    hook2(PH, "SUDAH DICOR = TELAT", "Kawatnya kecil <span class=y>ketahuan setelah ngecor?</span>", "Cek waktu barang datang."),
    pg(PH, f"{tag('1–2')}<h2>Kawat & <span class=y>jaraknya</span></h2>" + lis(["M6 = kawat 6 mm, M8 = 8 mm. Ukur pakai jangka sorong", "Jarak kotak umumnya 15 × 15 cm"])),
    pg(PH, f"{tag('3–4')}<h2>Las & <span class=y>ukuran lembar</span></h2>" + lis(["Titik las nggak banyak yang lepas", "Lembar umum 2,1 × 5,4 m"])),
    cta(PH, "Proyekmu pakai <span class=y>M6 atau M8?</span>", "Tulis di komen"),
], "Cek wiremesh sebelum dipasang:\n1. Ukur kawat (M6 = 6 mm, M8 = 8 mm)\n2. Jarak kotak umumnya 15 × 15 cm\n3. Titik las nggak banyak yang lepas\n4. Lembar umum 2,1 × 5,4 m\n\nProyekmu pakai M6 atau M8?",
   "#wiremeshsidoarjo #besibetonsurabaya #tokobesisidoarjo", "Jual besi beton Sidoarjo")

ig("2026-12-25", "cerita-rak-siku", "CERITA PROYEK", [
    pg(PH, f"{tag(COVER)}<h1>Rak gudang <span class=y>miring</span> padahal baru seminggu</h1><p>Bukan sikunya yang tipis.</p>"),
    hook2(PH, "ILUSTRASI KASUS", "Diisi barang, <span class=y>raknya goyang ke samping</span>", "Masalahnya ada di rangkaiannya."),
    pg(PH, f"{tag('PENYEBABNYA')}<h2>Nggak ada <span class=y>penguat silang</span></h2><p>Rak siku lubang tanpa bracing gampang goyang ke samping, apalagi baut kendor.</p>"),
    dgs("SOLUSINYA", "Pasang <span class=y>bracing silang</span>", dg.rak(), "Di belakang dan samping rak."),
    pg(PH, f"{tag('PLUS')}<h2>2 kebiasaan <span class=y>biar awet</span></h2>" + lis(["Kencangkan baut lagi setelah rak diisi", "Barang paling berat taruh di bawah"])),
    cta(PH, "Rak di gudangmu <span class=y>sudah ada bracing?</span>", "Tulis di komen"),
], "Rak gudang miring padahal baru seminggu? (ilustrasi kasus)\n\nPenyebabnya: rak siku lubang tanpa penguat silang (bracing) gampang goyang ke samping, apalagi baut kendor.\nSolusinya: pasang bracing silang di belakang dan samping, kencangkan baut lagi setelah rak diisi, barang berat di bawah.\n\nRak di gudangmu sudah ada bracing?",
   "#sikulubangsidoarjo #rakbesisurabaya #tokobesisidoarjo", "Toko besi Sidoarjo")

ig("2026-12-26", "tebak-d13", "TEBAK BERAT", [x.replace(COVER, "TEBAK BERAT") for x in W.tebak([PH] * 3, "TEBAK BERAT",
    "Besi ulir D13 <span class=y>1 batang</span> beratnya berapa?", "Panjang 12 m. Tebak dulu, baru geser.",
    "Besi ulir <span class=y>D13</span>, 12 m", [("A", "±8 kg"), ("B", "±12,5 kg"), ("C", "±20 kg")], "B",
    "Berat <span class=y>per batang 12 m</span>", [("D10", "±7,4 kg"), ("D13", "±12,5 kg"), ("D16", "±19 kg"), ("D19", "±26,7 kg")],
    "Berat nominal, ada toleransi sedikit.", ("Buat <span class=y>cek besi banci</span>", "Timbang 1 batang. Jauh lebih ringan dari tabel, kemungkinan ukurannya kurang."))],
   "Besi ulir D13, panjang 12 m. Beratnya berapa?\n\nA. ±8 kg\nB. ±12,5 kg\nC. ±20 kg\n\nJawabannya B. Berat nominal per batang 12 m:\nD10: ±7,4 kg\nD13: ±12,5 kg\nD16: ±19 kg\nD19: ±26,7 kg\n\nKamu tadi jawab apa?",
   "#besibetonsidoarjo #besiulirsurabaya #tokobesisidoarjo", "Jual besi beton Sidoarjo")

ig("2026-12-27", "hitung-teralis-jendela", "PANDUAN HITUNG", [
    pg(PH, f"{tag(COVER)}<h1>Teralis jendela 1 × 1,2 m butuh <span class=y>berapa batang?</span></h1><p>Contoh pakai hollow 2x2.</p>"),
    hook2(PH, "BIAR NGGAK BOLAK-BALIK", "Beli kurang, <span class=y>tukang nunggu</span>", "Hitung dulu, 2 menit."),
    dgs("CONTOHNYA", "Jendela <span class=y>100 × 120 cm</span>", dg.teralis()),
    pg(PH, f"{tag('HITUNG')}<h2>Total <span class=y>±14 m</span></h2>" + rows([("8 jeruji × 1,2 m", "9,6 m"), ("Rangka keliling", "4,4 m"), ("Total", "14 m")])),
    pg(PH, f"{tag('HASILNYA')}<h2>14 ÷ 6 = 2,3 → <span class=y>beli 3</span></h2><p>Hollow 2x2 panjang 6 m. Sisa buat salah potong.</p><p class=s>Contoh. Desain akhir ikuti tukangmu.</p>"),
    cta(PH, "Jendelamu <span class=y>ukuran berapa?</span>", "Tulis lebar × tingginya"),
], "Teralis jendela 1 × 1,2 m butuh berapa batang?\n\nContoh: hollow 2x2, 8 jeruji jarak ±11 cm.\n8 jeruji × 1,2 m = 9,6 m\nRangka keliling = 4,4 m\nTotal 14 m ÷ 6 m = 2,3 → beli 3 batang.\nDesain akhir ikuti tukangmu.\n\nJendelamu ukuran berapa?",
   "#teralissidoarjo #hollowsurabaya #tokobesisidoarjo", "Toko besi Sidoarjo")

# ================= SRJ (adaptasi, topik beda dari BA hari yang sama) =================
# ===== 18 Des: Nana "jangan cuma tebak2an, aku bosen" -> 7 post tebak diganti format lain =====
DROP = {"ba-2026-12-21-tebak-berat-hollow-2x4", "ba-2026-12-23-tebak-berat-pipa", "ba-2026-12-24-tebak-siku-50",
        "ba-2026-12-27-tebak-bordes-tangga", "ba-2026-12-27-tebak-as", "ba-2026-12-26-tebak-d13"}
P[:] = [p for p in P if p["slug"] not in DROP]
def icon(label, svg_body, h=150):
    return f'<svg width="150" height="{h}" viewBox="0 0 150 {h}">{svg_body}</svg>'

post("2026-12-21", "18:30", "tt", "checklist-pagar-hollow", [
    pg(PH, f"{tag('CHECKLIST')}<h1>Belanja bahan pagar hollow? <span class=y>Simpan checklist ini</span></h1><p>Biar nggak bolak-balik ke toko.</p>"),
    hook2(PH, "SERING KELUPAAN", "Hollow udah dibeli, <span class=y>rodanya lupa</span>", "Pagar nggak bisa dipasang, tukang nganggur."),
    pg(PH, f"{tag('RANGKA & ISI')}<h2>Bagian 1</h2>" + lis(["Hollow rangka (misal 4x4 / 4x6)", "Hollow jeruji (misal 2x4 / 4x4)", "Plat strip buat penguat & dudukan"])),
    pg(PH, f"{tag('GERAK & KUNCI')}<h2>Bagian 2</h2>" + lis(["Pagar geser: rel + roda. Pagar buka: engsel", "Grendel / tempat gembok"])),
    pg(PH, f"{tag('FINISHING')}<h2>Bagian 3</h2>" + lis(["Cat dasar anti karat + cat warna", "Dynabolt / angkur buat tiang ke beton"]) + "<p class=s>Ukuran & jumlah ikuti tukangmu.</p>"),
    cta(PH, "Yang paling sering <span class=y>kamu lupa?</span>", "Tulis nomornya di komen"),
], "Checklist belanja bahan pagar hollow:\n1. Hollow rangka\n2. Hollow jeruji\n3. Plat strip penguat & dudukan\n4. Rel + roda (geser) atau engsel (buka)\n5. Grendel / tempat gembok\n6. Cat dasar anti karat + cat warna\n7. Dynabolt / angkur\n\nUkuran & jumlah ikuti tukangmu. Simpan biar nggak lupa.\n\nYang paling sering kamu lupa? 👇",
    "#pagarbesisidoarjo #hollowsidoarjo #tokobesisurabaya", "Jual hollow galvanis Sidoarjo", "Checklist belanja bahan pagar hollow")

post("2026-12-23", "18:30", "tt", "kenalan-fitting-pipa", [
    pg(PH, f"{tag('KENALAN')}<h1>Elbow, tee, sock, dop: <span class=y>kenalan sama sambungan pipa</span></h1><p>Biar nggak salah sebut pas beli.</p>"),
    hook2(PH, "SALAH BELI", "Butuh belokan, <span class=y>yang dibeli malah cabang</span>", "Bentuknya mirip-mirip, fungsinya beda."),
    dgs("BENTUKNYA", "4 sambungan <span class=y>paling sering</span>", '<svg width="860" height="440" viewBox="0 0 860 440" style="font-family:Inter;font-weight:800">'
        '<path d="M60 60 H150 V190" stroke="#fff" stroke-width="34" fill="none"/><text x="110" y="260" fill="#FFC72C" font-size="40" text-anchor="middle">ELBOW</text>'
        '<path d="M250 80 H430 M340 80 V200" stroke="#fff" stroke-width="34" fill="none"/><text x="340" y="260" fill="#FFC72C" font-size="40" text-anchor="middle">TEE</text>'
        '<path d="M520 120 H700" stroke="#fff" stroke-width="44" fill="none"/><path d="M520 120 H600" stroke="var(--solid)" stroke-width="20"/><text x="610" y="260" fill="#FFC72C" font-size="40" text-anchor="middle">SOCK</text>'
        '<rect x="760" y="80" width="60" height="90" rx="12" fill="#fff"/><text x="790" y="260" fill="#FFC72C" font-size="40" text-anchor="middle">DOP</text>'
        '<text x="430" y="360" fill="#fff" font-size="34" text-anchor="middle">belok · cabang · sambung lurus · tutup ujung</text></svg>'),
    pg(PH, f"{tag('FUNGSINYA')}<h2>Pakai yang <span class=y>mana?</span></h2>" + rows([("Elbow / knee", "belok 90°"), ("Tee", "cabang jadi 3"), ("Sock", "sambung lurus"), ("Dop", "tutup ujung"), ("Reducer", "beda ukuran")])),
    pg(PH, f"{tag('PAS BELI')}<h2>Sebut <span class=y>ukuran & jenisnya</span></h2><p>Misal \"elbow 1 inch drat\". Ukurannya ikut pipanya.</p>"),
    cta(PH, "Kamu dulu nyebutnya <span class=y>apa?</span>", "Knee, elbow, atau L?"),
], "Kenalan sama sambungan pipa:\n• Elbow / knee: belok 90°\n• Tee: cabang jadi 3\n• Sock: sambung lurus\n• Dop: tutup ujung\n• Reducer: sambung beda ukuran\n\nPas beli, sebut ukuran & jenisnya, misal \"elbow 1 inch drat\".\n\nKamu dulu nyebutnya apa? 👇",
    "#pipagalvanissidoarjo #pipabesisurabaya #tokobesisidoarjo", "Distributor besi Sidoarjo", "Kenalan sama sambungan pipa")

post("2026-12-24", "18:30", "tt", "kegunaan-siku", [
    pg(PH, f"{tag('LIST')}<h1>5 kegunaan besi siku yang <span class=y>jarang kepikiran</span></h1><p>Bukan cuma buat rak.</p>"),
    hook2(PH, "ADA SISA SIKU?", "Jangan dibuang, <span class=y>banyak yang bisa dibikin</span>", "Ini 5 yang paling sering dipakai."),
    dgs("BENTUKNYA", "Profil huruf <span class=y>L</span>", dg.siku()),
    pg(PH, f"{tag('BAGIAN 1')}<h2>Di rumah</h2>" + lis(["Dudukan AC outdoor", "Rangka meja / kaki meja kerja", "Penguat sudut pintu & kusen"])),
    pg(PH, f"{tag('BAGIAN 2')}<h2>Di gudang & toko</h2>" + lis(["Rak barang (siku biasa dilas atau siku lubang dibaut)", "Rangka dudukan tandon kecil"]) + "<p class=s>Ukuran & tebal sesuaikan beban, ikuti tukangmu.</p>"),
    cta(PH, "Kamu pernah pakai siku <span class=y>buat apa?</span>", "Tulis di komen"),
], "5 kegunaan besi siku yang jarang kepikiran:\n1. Dudukan AC outdoor\n2. Rangka / kaki meja\n3. Penguat sudut pintu & kusen\n4. Rak barang (dilas atau siku lubang)\n5. Rangka dudukan tandon kecil\n\nUkuran & tebal sesuaikan beban, ikuti tukangmu.\n\nKamu pernah pakai siku buat apa? 👇",
    "#besisikusidoarjo #rakbesisurabaya #tokobesisidoarjo", "Distributor besi Sidoarjo", "5 kegunaan besi siku yang jarang kepikiran")

post("2026-12-27", "10:00", "tt", "kegunaan-as", [
    pg(PH, f"{tag('KENALAN')}<h1>Besi as itu <span class=y>buat apa sih?</span></h1><p>Batang bulat pejal, sering dicari bengkel.</p>"),
    hook2(PH, "BUKAN BESI BETON", "Sama-sama bulat, <span class=y>beda jauh fungsinya</span>", "Besi beton buat dicor, as buat dibubut & jadi poros."),
    dgs("PENAMPANGNYA", "Pejal, <span class=y>nggak berongga</span>", dg.as_bulat(), "Polos, tanpa ulir."),
    pg(PH, f"{tag('DIPAKAI BUAT')}<h2>4 yang paling umum</h2>" + lis(["Poros / as roda", "Pin engsel pintu berat", "Dibubut jadi baut atau part custom", "Tiang kecil & hiasan pagar"])),
    pg(PH, f"{tag('PAS BELI')}<h2>Sebut <span class=y>diameter & panjang</span></h2><p>Misal \"as 25 mm, 1 meter\". As 25 mm beratnya ±3,9 kg per meter.</p>"),
    cta(PH, "Kamu tim bengkel <span class=y>atau proyek?</span>", "Tulis di komen"),
], "Besi as itu buat apa?\n\nBatang bulat pejal, polos tanpa ulir. Beda sama besi beton yang buat dicor.\nUmum dipakai buat: poros / as roda, pin engsel pintu berat, dibubut jadi baut atau part custom, tiang kecil & hiasan pagar.\nPas beli sebut diameter & panjang (as 25 mm ±3,9 kg per meter).\n\nKamu tim bengkel atau proyek? 👇",
    "#besiassidoarjo #bengkellassurabaya #tokobesisidoarjo", "Distributor besi Sidoarjo", "Besi as itu buat apa sih?")

post("2026-12-27", "18:30", "tt", "checklist-tangga-besi", [
    pg(PH, f"{tag('CHECKLIST')}<h1>Mau bikin tangga besi? <span class=y>Ini daftar belanjanya</span></h1><p>Simpan dulu, kasih ke tukang.</p>"),
    hook2(PH, "SEBELUM TUKANG DATANG", "Bahan kurang 1, <span class=y>tangga nggak jadi-jadi</span>", "6 bahan yang hampir selalu dibutuhkan."),
    pg(PH, f"{tag('STRUKTUR')}<h2>Bagian 1</h2>" + lis(["Ibu tangga: CNP / UNP / hollow besar", "Dudukan anak tangga: siku", "Angkur / dynabolt ke lantai & dak"])),
    dgs("ANAK TANGGA", "Plat bordes: <span class=y>1 lembar = 9 anak tangga</span>", dg.bordes_lembar(), "Contoh ukuran anak tangga 25 × 90 cm."),
    pg(PH, f"{tag('PEGANGAN & FINISHING')}<h2>Bagian 2</h2>" + lis(["Railing: pipa atau hollow", "Plat bordes buat anak tangga", "Cat dasar anti karat + cat warna"]) + "<p class=s>Ukuran ikuti tukang / perencana.</p>"),
    cta(PH, "Tanggamu <span class=y>lurus atau putar?</span>", "Tulis di komen"),
], "Daftar belanja bikin tangga besi:\n1. Ibu tangga: CNP / UNP / hollow besar\n2. Dudukan anak tangga: siku\n3. Angkur / dynabolt\n4. Railing: pipa atau hollow\n5. Plat bordes anak tangga (contoh: 1 lembar 4x8 kaki = 9 anak tangga 25 × 90 cm)\n6. Cat dasar anti karat + cat warna\n\nUkuran ikuti tukang / perencana.\n\nTanggamu lurus atau putar? 👇",
    "#tanggabesisidoarjo #platbordessurabaya #tokobesisidoarjo", "Toko besi Taman Sidoarjo", "Daftar belanja bikin tangga besi")

ig("2026-12-26", "ukuran-besi-beton-buat-apa", "PANDUAN UKURAN", [
    pg(PH, f"{tag(COVER)}<h1>Besi 8, 10, 12, 16: <span class=y>umumnya buat apa?</span></h1><p>Gambaran umum biar nggak bingung pas lihat nota.</p>"),
    hook2(PH, "LIHAT DAFTAR BAHAN", "Isinya angka semua, <span class=y>bingung bacanya?</span>", "Ini gambaran umum tiap ukuran."),
    pg(PH, f"{tag('UMUMNYA')}<h2>Ukuran & <span class=y>pemakaiannya</span></h2>" + rows([("Besi 8", "begel / sengkang"), ("Besi 10", "kolom praktis, sloof rumah"), ("Besi 12–13", "kolom & balok"), ("Besi 16 ke atas", "struktur besar")]) + "<p class=s>Gambaran umum. Yang menentukan gambar kerja/perencana.</p>"),
    dgs("CONTOHNYA", "Kolom praktis: <span class=y>besi 10 + begel 8</span>", dg.kolom()),
    pg(PH, f"{tag('BERATNYA')}<h2>Per batang <span class=y>12 m</span></h2>" + rows([("Besi 8", "±4,7 kg"), ("Besi 10", "±7,4 kg"), ("Besi 12", "±10,7 kg"), ("Besi 16", "±19 kg")])),
    cta(PH, "Rumahmu pakai <span class=y>besi berapa?</span>", "Tulis di komen"),
], "Besi 8, 10, 12, 16 umumnya buat apa?\n\nBesi 8: begel / sengkang\nBesi 10: kolom praktis, sloof rumah\nBesi 12–13: kolom & balok\nBesi 16 ke atas: struktur besar\n\nGambaran umum, yang menentukan gambar kerja/perencana.\n\nRumahmu pakai besi berapa?",
   "#besibetonsidoarjo #bangunrumahsurabaya #tokobesisidoarjo", "Jual besi beton Sidoarjo")
V.SLUGCAT[:0] = [("checklist-pagar", ["hollow"]), ("fitting-pipa", ["rak", "truk"]), ("kegunaan-siku", ["sikulubang"]), ("kegunaan-as", ["rak", "truk"]),
                 ("checklist-tangga", ["plat", "unp"]), ("ukuran-besi-beton", ["rak", "truk"])]

SRJPLAN = [("2026-12-21", "ba-2026-12-22-kesalahan-wf-tidur", "KESALAHAN TUKANG", "Jual besi WF Surabaya", "wf"),
           ("2026-12-22", "ba-2026-12-21-ketuker-pipa-hollow-as", None, "Toko besi Surabaya", "pipa"),
           ("2026-12-23", "ba-2026-12-24-cek-cnp", "PANDUAN CEK", "Toko besi Rungkut Surabaya", "cnp"),
           ("2026-12-24", "ba-2026-12-21-panduan-kolom-praktis", "PANDUAN HITUNG", "Jual besi beton Surabaya", "beton"),
           ("2026-12-25", "ba-2026-12-22-kaprah-plat-12-15", "SALAH KAPRAH", "Distributor besi Surabaya", "plat"),
           ("2026-12-26", "ba-2026-12-24-kegunaan-siku", None, "Toko besi Surabaya", "siku"),
           ("2026-12-27", "ba-2026-12-22-panduan-rangka-atap", None, "Toko besi Rungkut Surabaya", "baja")]

BAALT = ["toko besi Sidoarjo", "toko besi Taman Sidoarjo", "distributor besi Sidoarjo", "toko besi terdekat Sidoarjo", "toko besi dekat Surabaya", "jual besi Sidoarjo"]
BAPROD = {"hollow": "jual hollow galvanis Sidoarjo", "beton": "jual besi beton Sidoarjo", "wf": "jual besi WF Sidoarjo", "baja": "toko baja ringan Sidoarjo", "plat": "jual plat besi Sidoarjo"}
def prod_of(slug, cover):
    t = (slug + " " + cover).lower()
    for k, ks in (("hollow", ["hollow", "teralis"]), ("beton", ["besi-beton", "kolom", "lewatan", "d13", "wiremesh", "besi beton", "ulir"]),
                  ("wf", ["wf", "gudang"]), ("baja", ["reng", "rangka-atap", "baja ringan"]), ("plat", ["plat", "bordes"])):
        if any(x in t for x in ks): return k
    return None

if __name__ == "__main__":
    import srj_w1 as S, html, re
    P.sort(key=lambda x: (x["date"], x["time"], x["net"]))
    prev = "Toko besi Sidoarjo"  # post terakhir 20 Des 18:30
    for p in P:
        assert p["kw"] != prev, p["slug"]; prev = p["kw"]
    out = {"ba": [], "srj": []}
    pk = V.Picker("ba"); ba_cov = {}
    for p in P:
        p["v2"] = V.transform(p["slug"], p["slides"], pk); ba_cov.setdefault(p["date"], set()).add(V.cover_of(p["v2"]))
    bys = {p["slug"]: p for p in P}
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pages = {h: b.new_page(viewport={"width": 1080, "height": h}) for h in (1440, 1350)}
        for k, p in enumerate(P):
            h, pre = (1440, "tt") if p["net"] == "tt" else (1350, "ig")
            wm = W.WM[(k + 3) % len(W.WM)]; d = REPO / p["slug"]; d.mkdir(exist_ok=True)
            for i, body in enumerate(p["v2"], 1):
                body = body.replace(COVER, "TOKO BESI BINTANG ABADI")
                f = T / "_w8.html"; f.write_text(f"<html><head><style>{W.CSS}{V.CSS}body{{--solid:#0B1638}}</style></head><body style='--h:{h}px'>{body}<div class=wm>{wm}</div></body></html>")
                pages[h].goto(f"file://{f}"); pages[h].wait_for_timeout(150)
                pages[h].screenshot(path=str(d / f"{pre}-{i}.jpg"), type="jpeg", quality=92)
            cover = S.heads(p["slides"][0]).replace("TOKO BESI BINTANG ABADI", "").strip()
            pr = prod_of(p["slug"], cover); n = len(p["v2"])
            pool = ([BAPROD[pr]] if pr else []) + BAALT[k % 6:] + BAALT[:k % 6]
            alt = []
            for i, s in enumerate(p["slides"]):
                hd = S.heads(s) or cover
                if i == 0: hd = cover
                elif i == n - 1: hd = f"{cover} (Raya Taman 33 Sidoarjo)"
                elif len(hd) < 28 and cover not in hd: hd = f"{cover.rstrip('?')} – {hd}"
                alt.append(f"{pool[i % len(pool)]} - {hd} | Bintang Abadi")
            out["ba"].append(dict(date=p["date"], time=p["time"], net=p["net"], slug=p["slug"], n=n, pre=pre, alt=alt,
                                  text=f"{p['kw']}: {p['text']}{W.ADDR}{p['tags']}", title=p["title"], cover=V.cover_of(p["v2"])))
        spk = V.Picker("srj")
        for k, (dt, src, label, kw, prod) in enumerate(SRJPLAN):
            p = bys[src]; slug = "srj-" + dt + "-" + src.split("-", 4)[4]
            avoid = ba_cov.get(dt, set())  # beda akun: cukup beda dari cover BA hari yang sama
            slides = [s.replace(COVER, label or "") if label else s for s in p["slides"]]
            slides = V.transform(src, slides, spk, avoid_cover=avoid)
            slides = [s.replace(COVER, label or "") for s in slides]
            wm = S.WM[(k + 2) % len(S.WM)]; d = REPO / slug; d.mkdir(exist_ok=True)
            for i, body in enumerate(slides, 1):
                f = T / "_w8.html"
                f.write_text(f"<html><head><style>{W.CSS}{S.SRJCSS}{V.CSS}body{{--solid:#3E060E}}</style></head><body style='--h:1350px'>{body}{S.BADGE}<div class=wm>{S.wmhtml(wm)}</div></body></html>")
                pages[1350].goto(f"file://{f}"); pages[1350].wait_for_timeout(150)
                pages[1350].screenshot(path=str(d / f"ig-{i}.jpg"), type="jpeg", quality=92)
            text = p["text"].replace(" 👇", "").replace("👇", "").rstrip()
            if not text.endswith(W.IGEND): text = text + W.IGEND
            cover = S.heads(slides[0])
            pp = {"wf": "jual besi WF Surabaya", "pipa": "jual pipa besi Surabaya", "cnp": "jual besi CNP Surabaya", "beton": "jual besi beton Surabaya",
                  "plat": "jual plat besi Surabaya", "siku": "jual besi siku Surabaya", "baja": "toko baja ringan Surabaya"}[prod]
            pool = [pp] + S.ALTGEN[k % 6:] + S.ALTGEN[:k % 6]
            alt = []
            for i, s in enumerate(slides):
                hd = S.heads(s) or cover
                if i == 0: hd = cover
                elif i == len(slides) - 1: hd = f"{cover} (Raya Kali Rungkut 20 Surabaya)"
                elif len(hd) < 28 and cover not in hd: hd = f"{cover.rstrip('?')} – {hd}"
                alt.append(f"{pool[i % len(pool)]} - {hd} | Sumber Rejeki Jaya")
            out["srj"].append(dict(date=dt, slug=slug, n=len(slides), text=f"{kw}: {text}{S.ADDR}{S.tags(p['tags'])}", alt=alt, cover=V.cover_of(slides)))
        b.close()
    (T / "_w8.html").unlink(missing_ok=True)
    json.dump(out, open(T / "week8.json", "w"), ensure_ascii=False, indent=1)
    for o in out["ba"]: print(o["date"], o["time"], o["net"], o["n"], o["cover"], o["text"].split("\n")[0][:60], "|", o["text"].split("\n")[-1])
    for o in out["srj"]: print(o["date"], o["n"], o["cover"], o["text"].split("\n")[0][:60], "|", o["text"].split("\n")[-1])
