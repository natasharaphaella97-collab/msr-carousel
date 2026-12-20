"""BA 28 Des-3 Jan + SRJ (report 20 Des). Aturan Nana 18 Des: tebak maks 1x/minggu/akun, format digilir.
Dulu: BA 21-27 Des + SRJ 21-27 Des (report 13 Des).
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

V.SLUGCAT[:0] = [("tambah-lantai", ["rak", "truk"]), ("checklist-kanopi", ["wf", "hollow"]), ("wf-vs-hbeam", ["wf"]), ("plat-strip", ["plat"]),
                 ("ukuran-pipa", ["rak", "truk"]), ("cat-ujung", ["hollow"]), ("kenalan-angkur", ["rak", "truk"]), ("kaprah-sni", ["rak", "truk"]),
                 ("tebak-unp", ["unp", "wf"]), ("kesalahan-pesan", ["truk", "rak"]), ("cek-pipa", ["rak", "truk"]), ("checklist-rak", ["sikulubang"]),
                 ("hollow-hitam", ["hollow"]), ("kolom-retak", ["rak", "truk"]), ("satu-hari", ["rak", "truk", "hollow"]), ("carport-melendut", ["unp", "wf"]),
                 ("per-batang", ["rak", "truk"]), ("pilih-pagar", ["hollow"]), ("alat-ukur", ["rak", "truk"]), ("kegunaan-wiremesh", ["kawatram", "expanded"]),
                 ("cek-bordes", ["plat"])]

def unp_svg():
    x, y, H, B, t = 330, 40, 360, 180, 26
    p = f'M{x+B},{y} L{x},{y} L{x},{y+H} L{x+B},{y+H} L{x+B},{y+H-t} L{x+t},{y+H-t} L{x+t},{y+t} L{x+B},{y+t} Z'
    return dg._svg(H + 110, f'<path d="{p}" {dg.S}/>' + dg._dimv(x - 40, y, y + H, "150") + dg._dimh(x, x + B, y + H + 50, "75"))

def wf_vs_h():
    def I(cx, w, h, lab, sub):
        y0 = 40
        return (f'<rect x="{cx-w/2}" y="{y0}" width="{w}" height="22" {dg.S}/><rect x="{cx-w/2}" y="{y0+h-22}" width="{w}" height="22" {dg.S}/>'
                f'<rect x="{cx-9}" y="{y0+22}" width="18" height="{h-44}" {dg.S}/>' + dg._t(cx, y0 + h + 60, lab, 40, "#fff") + dg._t(cx, y0 + h + 108, sub, 34))
    return dg._svg(470, I(230, 150, 300, "WF 200×100", "±21,3 kg/m") + I(620, 300, 300, "H 200×200", "±49,9 kg/m"))

# ================= TIKTOK =================
post("2026-12-28", "10:00", "tt", "istilah-tambah-lantai", istilah(
    "Mau tambah lantai? <span class=y>Istilah ini pasti keluar</span>", "Biar ngerti pas tukang & perencana ngomong.",
    "Salah paham 1 istilah, <span class=y>bahan bisa salah beli</span>", "4 istilah yang paling sering muncul.", [
    ("Stek kolom", "sambung las", "besi kolom disisakan nonjol buat disambung ke lantai atas.", "besi disambung pakai las, ikuti perencana."),
    ("Ring balok", "balok latei", "balok pengikat keliling di atas dinding.", "balok kecil di atas kusen pintu & jendela."),
    ("Angkur kimia", "dynabolt", "baut ditanam ke beton lama pakai lem kimia.", "baut yang mengembang di dalam lubang."),
    ("Struktur", "non-struktur", "kolom, balok, plat yang nahan beban.", "dinding partisi, plafon, hiasan."),
], "Dari 4 ini, mana yang <span class=y>baru kamu tahu?</span>"),
    "Istilah tambah lantai yang sering muncul:\n• Stek kolom vs sambung las: besi kolom disisakan nonjol / disambung pakai las\n• Ring balok vs balok latei: pengikat keliling di atas dinding / balok kecil di atas kusen\n• Angkur kimia vs dynabolt: baut + lem kimia ke beton lama / baut yang mengembang di lubang\n• Struktur vs non-struktur: yang nahan beban / partisi, plafon\n\nTambah lantai wajib dicek perencana dulu.\n\nDari 4 ini, mana yang baru kamu tahu? 👇",
    "#besibetonsidoarjo #renovasirumahsidoarjo #kontraktorsurabaya", "Jual besi beton Sidoarjo", "Mau tambah lantai? Istilah ini pasti keluar")

post("2026-12-28", "18:30", "tt", "checklist-kanopi-carport", [
    pg(PH, f"{tag('CHECKLIST')}<h1>Bikin kanopi carport? <span class=y>Ini daftar belanjanya</span></h1><p>Simpan, kasih ke tukang.</p>"),
    hook2(PH, "SERING KELUPAAN", "Rangka udah jadi, <span class=y>plat kaki tiang lupa</span>", "Tiang cuma ditanam, kena angin bisa goyang."),
    pg(PH, f"{tag('RANGKA')}<h2>Bagian 1</h2>" + lis(["Tiang & balok: hollow besar / CNP / WF sesuai bentang", "Gording: CNP atau hollow", "Plat dasar + angkur buat kaki tiang"])),
    pg(PH, f"{tag('ATAP')}<h2>Bagian 2</h2>" + lis(["Atap: spandek / alderon / polycarbonate", "Sekrup atap + ring karet", "Talang air"])),
    pg(PH, f"{tag('FINISHING')}<h2>Bagian 3</h2>" + lis(["Cat dasar anti karat", "Cat warna"]) + "<p class=s>Ukuran rangka ikuti tukang/perencana.</p>"),
    cta(PH, "Carportmu atapnya <span class=y>apa?</span>", "Spandek, alderon, atau polycarbonate?"),
], "Daftar belanja kanopi carport:\n1. Tiang & balok: hollow besar / CNP / WF sesuai bentang\n2. Gording: CNP atau hollow\n3. Plat dasar + angkur kaki tiang\n4. Atap: spandek / alderon / polycarbonate\n5. Sekrup atap + ring karet\n6. Talang air\n7. Cat dasar anti karat + cat warna\n\nUkuran rangka ikuti tukang/perencana.\n\nCarportmu atapnya apa? 👇",
    "#kanopisidoarjo #cnpsidoarjo #tokobesisurabaya", "Distributor besi Sidoarjo", "Daftar belanja kanopi carport")

post("2026-12-29", "10:00", "tt", "ketuker-wf-vs-hbeam", [
    pg(PH, f"{tag('SERING KETUKER')}<h1>WF vs H-beam: <span class=y>sama-sama huruf H?</span></h1><p>Bentuknya mirip, beratnya beda jauh.</p>"),
    hook2(PH, "SALAH PESAN", "Mau buat kolom, <span class=y>yang dipesan malah WF</span>", "Ini cara bedain dari ukurannya."),
    dgs("BEDANYA", "Lihat <span class=y>lebar sayapnya</span>", wf_vs_h(), "Berat teoritis per meter."),
    pg(PH, f"{tag('CARA BACA')}<h2>Angka kedua = <span class=y>lebar sayap</span></h2>" + rows([("WF 200×100", "sayap < tinggi"), ("H 200×200", "sayap = tinggi")])),
    pg(PH, f"{tag('UMUMNYA')}<h2>Dipakai buat apa?</h2>" + lis(["WF: balok (nahan beban dari atas)", "H-beam: kolom (nahan beban tekan)"]) + "<p class=s>Ukuran final ikuti perencana.</p>"),
    cta(PH, "Kamu dulu nyebut semuanya <span class=y>WF juga?</span>", "Jujur ya 😄"),
], "WF vs H-beam, sama-sama huruf H?\n\nBedanya di lebar sayap. WF 200×100: sayap lebih sempit dari tinggi, ±21,3 kg/m. H 200×200: sayap = tinggi, ±49,9 kg/m (berat teoritis).\nUmumnya WF buat balok, H-beam buat kolom. Ukuran final ikuti perencana.\n\nKamu dulu nyebut semuanya WF juga? 👇",
    "#besiwfsidoarjo #hbeamsurabaya #kontraktorsidoarjo", "Jual besi WF Sidoarjo", "WF vs H-beam: sama-sama huruf H?")

post("2026-12-29", "18:30", "tt", "kegunaan-plat-strip", [
    pg(PH, f"{tag('LIST')}<h1>5 kegunaan plat strip yang <span class=y>sering dicari</span></h1><p>Plat panjang & sempit, kecil tapi kepakai terus.</p>"),
    hook2(PH, "KELIHATAN SEPELE", "Tanpa plat strip, <span class=y>banyak rangka nggak jadi</span>", "Ini 5 tempat dia paling sering dipakai."),
    pg(PH, f"{tag('BAGIAN 1')}<h2>Di pagar & teralis</h2>" + lis(["Penguat rangka pagar", "Jeruji & ornamen teralis", "Dudukan engsel & grendel"])),
    pg(PH, f"{tag('BAGIAN 2')}<h2>Di rangka & bengkel</h2>" + lis(["Plat penghubung antar batang", "Klem / penjepit pipa (ditekuk)"])),
    pg(PH, f"{tag('PAS BELI')}<h2>Sebut <span class=y>lebar × tebal</span></h2><p>Misal \"plat strip 50 × 5\" = lebar 50 mm, tebal 5 mm.</p>"),
    cta(PH, "Kamu pakai plat strip <span class=y>buat apa?</span>", "Tulis di komen"),
], "5 kegunaan plat strip:\n1. Penguat rangka pagar\n2. Jeruji & ornamen teralis\n3. Dudukan engsel & grendel\n4. Plat penghubung antar batang\n5. Klem / penjepit pipa\n\nPas beli sebut lebar × tebal, misal 50 × 5.\n\nKamu pakai plat strip buat apa? 👇",
    "#platbesisidoarjo #bengkellassurabaya #tokobesisidoarjo", "Toko besi Sidoarjo", "5 kegunaan plat strip")

post("2026-12-30", "10:00", "tt", "panduan-ukuran-pipa", [
    pg(PH, f"{tag('PANDUAN')}<h1>Pipa ½, ¾, 1, 2 inch: <span class=y>umumnya buat apa?</span></h1><p>Gambaran cepat sebelum belanja.</p>"),
    hook2(PH, "BINGUNG PILIH", "Railing pakai pipa ½? <span class=y>Kekecilan</span>", "Tiap ukuran ada pakainya sendiri."),
    pg(PH, f"{tag('UMUMNYA')}<h2>Ukuran & <span class=y>pemakaian</span></h2>" + rows([("½ – ¾ inch", "instalasi air rumah"), ("1 inch", "pegangan / railing"), ("1½ inch", "railing, tiang jemuran"), ("2 inch", "tiang pagar & tiang kecil")]) + "<p class=s>Gambaran umum, ikuti tukangmu.</p>"),
    pg(PH, f"{tag('JANGAN LUPA')}<h2>Sebut <span class=y>medium atau light</span></h2><p>Ukuran sama, tebal dindingnya beda. Buat yang nahan beban, tanya yang medium.</p>"),
    cta(PH, "Kamu lagi butuh <span class=y>ukuran berapa?</span>", "Tulis di komen"),
], "Pipa ½, ¾, 1, 2 inch umumnya buat apa?\n½ – ¾ inch: instalasi air rumah\n1 inch: pegangan / railing\n1½ inch: railing, tiang jemuran\n2 inch: tiang pagar & tiang kecil\n\nGambaran umum, ikuti tukangmu. Jangan lupa sebut medium atau light.\n\nKamu lagi butuh ukuran berapa? 👇",
    "#pipagalvanissidoarjo #pipabesisurabaya #tokobesisidoarjo", "Distributor besi Sidoarjo", "Pipa ½, ¾, 1, 2 inch buat apa?")

post("2026-12-30", "18:30", "tt", "bts-cat-ujung-hollow", [
    pg(PH, f"{tag('DI BALIK TOKO')}<h1>Kenapa ujung hollow <span class=y>dicat warna-warni?</span></h1><p>Yang sering lihat tumpukan di toko pasti penasaran.</p>"),
    hook2(PH, "BUKAN BUAT HIASAN", "Warna itu <span class=y>kode</span>", "Biar ukuran & tebal nggak ketuker di tumpukan."),
    pg(PH, f"{tag('FUNGSINYA')}<h2>Bedain cepat <span class=y>tanpa ngukur</span></h2>" + lis(["Ukuran sama, tebal beda → warna beda", "Ambil barang jadi lebih cepat", "Mengurangi salah ambil"])),
    pg(PH, f"{tag('TAPI')}<h2>Kodenya <span class=y>beda-beda</span></h2><p>Tiap pabrik & toko bisa beda warna. Jadi tetap ukur tebal pakai jangka sorong pas terima barang.</p>"),
    cta(PH, "Pernah perhatiin <span class=y>warna-warna ini?</span>", "Tulis di komen"),
], "Kenapa ujung hollow dicat warna-warni?\n\nItu kode, biar ukuran & tebal yang mirip nggak ketuker di tumpukan, ambil barang lebih cepat.\nTapi kode warnanya bisa beda tiap pabrik & toko, jadi tetap ukur tebal pakai jangka sorong pas terima barang.\n\nPernah perhatiin warna-warna ini? 👇",
    "#hollowsidoarjo #tokobesisurabaya #pagarbesisidoarjo", "Jual hollow galvanis Sidoarjo", "Kenapa ujung hollow dicat warna-warni?")

post("2026-12-31", "10:00", "tt", "kenalan-angkur", [
    pg(PH, f"{tag('KENALAN')}<h1>4 jenis angkur: <span class=y>pakai yang mana?</span></h1><p>Salah pilih, baut bisa copot.</p>"),
    hook2(PH, "SERING SALAH", "Dinding bata pakai dynabolt? <span class=y>Bisa nggak nempel</span>", "Tiap angkur cocoknya beda."),
    pg(PH, f"{tag('BAGIAN 1')}<h2>Buat beton</h2>" + rows([("Angkur cor", "sebelum dicor"), ("Dynabolt", "beton jadi"), ("Angkur kimia", "beton lama")])),
    pg(PH, f"{tag('BAGIAN 2')}<h2>Buat beban ringan</h2>" + rows([("Fischer", "dinding, ringan")]) + "<p class=s>Beban berat & struktur: ikuti perencana.</p>"),
    cta(PH, "Kamu paling sering <span class=y>pakai yang mana?</span>", "Tulis di komen"),
], "4 jenis angkur:\n• Angkur cor (L/J): ditanam sebelum dicor\n• Dynabolt: dipasang di beton jadi\n• Angkur kimia: beton lama, pakai lem kimia\n• Fischer / plug plastik: dinding, beban ringan\n\nBeban berat & struktur: ikuti perencana.\n\nKamu paling sering pakai yang mana? 👇",
    "#angkursidoarjo #kontraktorsidoarjo #tokobesisurabaya", "Toko besi Sidoarjo", "4 jenis angkur, pakai yang mana?")

post("2026-12-31", "18:30", "tt", "kaprah-sni-karat", [
    pg(PH, f"{tag('SALAH KAPRAH')}<h1>\"Besi SNI pasti <span class=y>nggak bisa karat\"</span></h1><p>Banyak yang ngira gitu.</p>"),
    pg(PH, f"{tag('FAKTANYA')}<h2>SNI itu soal <span class=y>ukuran & kekuatan</span></h2><p>Bukan anti karat. Besi SNI tetap bisa karat kalau kena lembab terus.</p>"),
    pg(PH, f"{tag('BIAR AWET')}<h2>3 hal yang bikin besi <span class=y>aman</span></h2>" + lis(["Simpan di atas ganjal, jangan di tanah", "Tutup terpal kalau hujan, kasih celah angin", "Pas dicor, besi ketutup beton (selimut beton)"])),
    pg(PH, f"{tag('CARA CEK')}<h2>Karat tipis vs <span class=y>keropos</span></h2><p>Debu coklat tipis umumnya aman. Berkerak & ngelupas, sikat dulu sebelum dicor.</p>"),
    cta(PH, "Kamu dulu ngira <span class=y>SNI = anti karat?</span>", "Jujur ya 😄"),
], "\"Besi SNI pasti nggak bisa karat\"? Salah kaprah.\n\nSNI itu soal ukuran, berat & kekuatan, bukan anti karat. Besi SNI tetap bisa karat kalau lembab terus.\nBiar awet: simpan di atas ganjal, tutup terpal (kasih celah angin), dan pas dicor besi ketutup beton.\n\nKamu dulu ngira SNI = anti karat? 👇",
    "#besibetonsidoarjo #besisnisurabaya #tokobesisidoarjo", "Jual besi beton Sidoarjo", "Besi SNI pasti nggak bisa karat?")

post("2027-01-01", "10:00", "tt", "tebak-unp-150", tebak(
    "Tebak: UNP 150 <span class=y>1 batang</span> beratnya berapa?", "Panjang 12 m. Tebak dulu, baru geser.",
    "UNP <span class=y>150 × 75</span>, 12 m", [("A", "±90 kg"), ("B", "±223 kg"), ("C", "±400 kg")],
    "Berat <span class=y>per batang 12 m</span>", [("UNP 100", "±112 kg"), ("UNP 125", "±161 kg"), ("UNP 150", "±223 kg"), ("UNP 200", "±295 kg")],
    "Berat teoritis, ukuran standar JIS.", ("Buat <span class=y>atur angkut</span>", "5 batang UNP 150 sudah lebih dari 1 ton. Cek kapasitas kendaraan."),
    dgs("BACA UKURANNYA", "Tinggi × <span class=y>lebar</span>", unp_svg())),
    "UNP 150 × 75, panjang 12 m. Beratnya berapa?\nA. ±90 kg\nB. ±223 kg\nC. ±400 kg\n\nJawabannya di slide 3. Tadi kamu jawab apa? 👇",
    "#unpsidoarjo #besiwfsurabaya #tokobesisidoarjo", "Toko besi Taman Sidoarjo", "Tebak: UNP 150 1 batang beratnya berapa?")

post("2027-01-01", "18:30", "tt", "kesalahan-pesan-besi", [
    pg(PH, f"{tag('LIST')}<h1>4 kesalahan pas <span class=y>pesan besi lewat chat</span></h1><p>Yang datang beda, bolak-balik deh.</p>"),
    hook2(PH, "SERING KEJADIAN", "\"Hollow 4x4 10 batang\" <span class=y>belum cukup</span>", "Masih kurang 3 info penting."),
    pg(PH, f"{tag('BAGIAN 1')}<h2>Ukuran yang <span class=y>kelewat</span></h2>" + lis(["Nggak sebut tebal (hollow, plat, pipa)", "Nggak sebut panjang (6 m atau 12 m)"])),
    pg(PH, f"{tag('BAGIAN 2')}<h2>Jenis & <span class=y>biaya</span></h2>" + lis(["Nggak sebut jenis: polos/ulir, galvanis/hitam", "Nggak tanya ongkos antar & bongkar dari awal"])),
    pg(PH, f"{tag('CONTOH YANG LENGKAP')}<h2>\"Hollow 4x4 <span class=y>tebal 1,6, 6 m, galvanis</span>, 10 batang\"</h2>"),
    cta(PH, "Pernah salah pesan <span class=y>yang mana?</span>", "Tulis nomornya di komen"),
], "4 kesalahan pas pesan besi lewat chat:\n1. Nggak sebut tebal\n2. Nggak sebut panjang (6 m / 12 m)\n3. Nggak sebut jenis (polos/ulir, galvanis/hitam)\n4. Nggak tanya ongkos antar & bongkar dari awal\n\nContoh lengkap: \"Hollow 4x4 tebal 1,6, 6 m, galvanis, 10 batang\".\n\nPernah salah pesan yang mana? 👇",
    "#tokobesisidoarjo #bangunrumahsidoarjo #tokobesisurabaya", "Toko besi Sidoarjo", "4 kesalahan pas pesan besi lewat chat")

post("2027-01-02", "10:00", "tt", "cek-pipa-galvanis", [
    pg(PH, f"{tag('CEK KUALITAS')}<h1>Cek pipa galvanis <span class=y>sebelum dibawa pulang</span></h1><p>4 hal, 3 menit.</p>"),
    hook2(PH, "BAYAR MEDIUM, DAPAT LIGHT?", "Dari luar <span class=y>kelihatan sama</span>", "Bedanya di tebal dinding."),
    pg(PH, f"{tag('BAGIAN 1')}<h2>Tebal & <span class=y>berat</span></h2>" + lis(["Ukur tebal dinding pakai jangka sorong", "Timbang: 1 inch medium 6 m ±14,5 kg (teoritis)"])),
    pg(PH, f"{tag('BAGIAN 2')}<h2>Lapisan & <span class=y>ujung</span></h2>" + lis(["Lapisan seng rata, nggak ngelupas", "Kalau beli yang drat: ulir ujung rapi"])),
    cta(PH, "Kamu biasanya <span class=y>cek yang mana?</span>", "Tulis di komen"),
], "Cek pipa galvanis sebelum dibawa pulang:\n1. Ukur tebal dinding pakai jangka sorong\n2. Timbang (1 inch medium 6 m ±14,5 kg teoritis)\n3. Lapisan seng rata, nggak ngelupas\n4. Kalau drat: ulir ujung rapi\n\nKamu biasanya cek yang mana? 👇",
    "#pipagalvanissidoarjo #pipabesisurabaya #tokobesisidoarjo", "Distributor besi Sidoarjo", "Cek pipa galvanis sebelum dibawa pulang")

post("2027-01-02", "18:30", "tt", "checklist-rak-gudang", [
    pg(PH, f"{tag('CHECKLIST')}<h1>Bikin rak gudang besi? <span class=y>Ini daftar belanjanya</span></h1><p>Simpan dulu.</p>"),
    hook2(PH, "YANG SERING LUPA", "Rak udah berdiri, <span class=y>bracing belum dibeli</span>", "Diisi barang, rak goyang ke samping."),
    pg(PH, f"{tag('RANGKA')}<h2>Bagian 1</h2>" + lis(["Tiang & ambalan: siku lubang / siku biasa", "Baut + mur + ring", "Bracing silang"])),
    dgs("PENTING", "Bracing bikin rak <span class=y>nggak goyang</span>", dg.rak()),
    pg(PH, f"{tag('ALAS & PENGAMAN')}<h2>Bagian 2</h2>" + lis(["Papan / plat ambalan", "Plat kaki", "Angkur ke lantai atau dinding"]) + "<p class=s>Ukuran sesuaikan beban, ikuti tukangmu.</p>"),
    cta(PH, "Rak di gudangmu <span class=y>berapa susun?</span>", "Tulis di komen"),
], "Daftar belanja rak gudang besi:\n1. Tiang & ambalan: siku lubang / siku biasa\n2. Baut + mur + ring\n3. Bracing silang\n4. Papan / plat ambalan\n5. Plat kaki\n6. Angkur ke lantai / dinding\n\nUkuran sesuaikan beban, ikuti tukangmu.\n\nRak di gudangmu berapa susun? 👇",
    "#rakbesisidoarjo #sikulubangsurabaya #tokobesisidoarjo", "Toko besi Taman Sidoarjo", "Daftar belanja rak gudang besi")

post("2027-01-03", "10:00", "tt", "ketuker-hollow-hitam-galvanis", [
    pg(PH, f"{tag('SERING KETUKER')}<h1>Hollow hitam vs <span class=y>hollow galvanis</span></h1><p>Ukurannya sama, nasibnya beda.</p>"),
    hook2(PH, "BUAT LUAR RUANGAN", "Pakai hollow hitam <span class=y>tanpa cat dasar?</span>", "Cepat karatan."),
    pg(PH, f"{tag('BEDANYA')}<h2>Lapisannya</h2>" + rows([("Hitam", "tanpa lapisan"), ("Galvanis", "lapisan seng")])),
    pg(PH, f"{tag('CARA BEDAIN')}<h2>Lihat <span class=y>warna permukaannya</span></h2><p>Hitam: abu gelap kebiruan. Galvanis: abu terang, mengkilap. Kalau ragu, tanya pas beli.</p>"),
    pg(PH, f"{tag('PILIH MANA')}<h2>Sesuai <span class=y>tempatnya</span></h2>" + lis(["Luar ruangan / kena hujan: galvanis", "Dalam ruangan & mau dicat: hitam bisa"])),
    cta(PH, "Pagarmu pakai <span class=y>yang mana?</span>", "Hitam atau galvanis?"),
], "Hollow hitam vs hollow galvanis:\nHitam: tanpa lapisan, wajib cat dasar anti karat.\nGalvanis: berlapis seng, lebih tahan karat.\nCara bedain: hitam abu gelap kebiruan, galvanis abu terang mengkilap.\nLuar ruangan pilih galvanis; dalam ruangan & mau dicat, hitam bisa.\n\nPagarmu pakai yang mana? 👇",
    "#hollowsidoarjo #pagarbesisurabaya #tokobesisidoarjo", "Jual hollow galvanis Sidoarjo", "Hollow hitam vs hollow galvanis")

post("2027-01-03", "18:30", "tt", "cerita-kolom-retak", [
    pg(PH, f"{tag('CERITA PROYEK')}<h1>Kolom teras <span class=y>retak</span> padahal baru setahun</h1><p>Ilustrasi kasus, sering kejadian.</p>"),
    hook2(PH, "BUKAN SALAH SEMENNYA", "Begelnya <span class=y>dipasang jarang-jarang</span>", "Biar hemat besi, jaraknya dilebarin."),
    pg(PH, f"{tag('PENYEBABNYA')}<h2>Begel = <span class=y>pengikat</span></h2><p>Begel yang jarang bikin besi utama gampang tertekuk & beton gampang retak waktu nahan beban.</p>"),
    dgs("YANG BENAR", "Jarak begel <span class=y>ikuti gambar kerja</span>", dg.kolom(), "Contoh kolom praktis: begel jarak 15 cm."),
    pg(PH, f"{tag('CARA CEK')}<h2>Sebelum ngecor, <span class=y>ukur jaraknya</span></h2><p>Bawa meteran, cocokkan dengan gambar kerja.</p>"),
    cta(PH, "Pernah lihat kolom <span class=y>retak kayak gini?</span>", "Ceritain di komen"),
], "Kolom teras retak padahal baru setahun? (ilustrasi kasus)\n\nSering karena begel dipasang jarang biar hemat besi. Begel itu pengikat; kalau jarang, besi utama gampang tertekuk dan beton gampang retak.\nSebelum ngecor, ukur jarak begel pakai meteran, cocokkan dengan gambar kerja.\n\nPernah lihat kolom retak kayak gini? 👇",
    "#besibetonsidoarjo #bangunrumahsidoarjo #kontraktorsurabaya", "Jual besi beton Sidoarjo", "Kolom retak padahal baru setahun")

# ================= IG + FB 10:00 =================
def ig(date, slug, label, slides, text, tags, kw):
    post(date, "10:00", "ig", slug, [x.replace(COVER, label) for x in slides], text + W.IGEND, tags, kw)

ig("2026-12-28", "bts-satu-hari-di-toko", "DI BALIK TOKO", [
    pg(PH, f"{tag(COVER)}<h1>Sehari di <span class=y>toko besi</span>: yang jarang orang lihat</h1><p>Dari rak sampai barang siap diambil.</p>"),
    hook2(PH, "BUKAN CUMA JUALAN", "Tiap batang <span class=y>dicek dulu</span>", "Ini yang terjadi sebelum barang sampai ke kamu."),
    pg(PH, f"{tag('PAGI')}<h2>Barang <span class=y>ditata per ukuran</span></h2><p>Biar cepat diambil & nggak ketuker.</p>"),
    pg(PH, f"{tag('SIANG')}<h2>Pesanan <span class=y>dihitung & diikat</span></h2><p>Jumlah batang dicocokkan dengan nota.</p>"),
    pg(PH, f"{tag('SORE')}<h2>Barang <span class=y>dimuat</span></h2><p>Yang berat di bawah, yang ringan di atas.</p>"),
    cta(PH, "Mau lihat bagian <span class=y>mana lagi?</span>", "Tulis di komen"),
], "Sehari di toko besi, yang jarang orang lihat:\nPagi: barang ditata per ukuran biar nggak ketuker.\nSiang: pesanan dihitung & diikat, dicocokkan dengan nota.\nSore: barang dimuat, yang berat di bawah.\n\nMau lihat bagian mana lagi?",
   "#tokobesisidoarjo #tokobesitaman #besibetonsidoarjo", "Toko besi Sidoarjo")

ig("2026-12-29", "cerita-carport-melendut", "CERITA PROYEK", [
    pg(PH, f"{tag(COVER)}<h1>Carport baru 6 bulan, <span class=y>atapnya melendut</span></h1><p>Ilustrasi kasus.</p>"),
    hook2(PH, "BUKAN ATAPNYA", "Rangkanya <span class=y>kekecilan buat bentangnya</span>", "Biar hemat, rangka dikecilin & tiang tengah dihapus."),
    pg(PH, f"{tag('PENYEBABNYA')}<h2>3 hal yang <span class=y>sering kejadian</span></h2>" + lis(["Balok terlalu kecil buat bentang lebar", "Tanpa tiang tengah", "Gording dipasang jarang"])),
    pg(PH, f"{tag('SOLUSINYA')}<h2>Hitung dulu, <span class=y>baru beli</span></h2><p>Ukuran balok, gording & jarak tiang ikuti perencana atau tukang berpengalaman.</p>"),
    cta(PH, "Carportmu bentangnya <span class=y>berapa meter?</span>", "Tulis di komen"),
], "Carport baru 6 bulan, atapnya melendut? (ilustrasi kasus)\n\nSering karena balok terlalu kecil buat bentang lebar, tanpa tiang tengah, dan gording dipasang jarang.\nUkuran balok, gording & jarak tiang ikuti perencana atau tukang berpengalaman.\n\nCarportmu bentangnya berapa meter?",
   "#kanopisidoarjo #cnpsurabaya #tokobesisidoarjo", "Toko besi Taman Sidoarjo")

ig("2026-12-30", "per-batang-per-kg", "PANDUAN HITUNG", [
    pg(PH, f"{tag(COVER)}<h1>Harga besi <span class=y>per batang vs per kg</span>: cara hitungnya</h1><p>Biar bisa bandingin penawaran.</p>"),
    hook2(PH, "PENAWARAN BEDA SATUAN", "Satu per kg, satu per batang. <span class=y>Mana yang lebih murah?</span>", "Samakan dulu satuannya."),
    pg(PH, f"{tag('RUMUSNYA')}<h2>Harga per kg × <span class=y>berat 1 batang</span></h2><p>= harga per batang.</p>"),
    pg(PH, f"{tag('BERAT ACUAN')}<h2>Besi beton <span class=y>12 m</span></h2>" + rows([("Besi 8", "±4,7 kg"), ("Besi 10", "±7,4 kg"), ("Besi 12", "±10,7 kg")]) + "<p class=s>Berat nominal, ada toleransi sedikit.</p>"),
    pg(PH, f"{tag('HATI-HATI')}<h2>Murah per batang, <span class=y>tapi ringan?</span></h2><p>Bisa jadi ukurannya kurang. Timbang 1 batang buat cek.</p>"),
    cta(PH, "Kamu biasanya beli <span class=y>per batang atau per kg?</span>", "Tulis di komen"),
], "Harga besi per batang vs per kg, cara bandinginnya:\nHarga per kg × berat 1 batang = harga per batang.\nBerat acuan besi beton 12 m: besi 8 ±4,7 kg, besi 10 ±7,4 kg, besi 12 ±10,7 kg.\nMurah per batang tapi ringan? Bisa jadi ukurannya kurang, timbang 1 batang.\n\nKamu biasanya beli per batang atau per kg?",
   "#besibetonsidoarjo #hargabesisurabaya #tokobesisidoarjo", "Jual besi beton Sidoarjo")

ig("2026-12-31", "pilih-pagar", "PANDUAN PILIH", [
    pg(PH, f"{tag(COVER)}<h1>Pagar rumah: hollow, <span class=y>besi nako, atau pipa?</span></h1><p>Bedanya di tampilan, berat, dan budget.</p>"),
    hook2(PH, "SEBELUM PESAN KE TUKANG", "Semua bisa jadi pagar, <span class=y>hasilnya beda</span>", "Ini gambaran cepatnya."),
    pg(PH, f"{tag('1. HOLLOW')}<h2>Rapi & <span class=y>modern</span></h2><p>Ringan, banyak pilihan ukuran, paling umum buat pagar rumah.</p>"),
    pg(PH, f"{tag('2. BESI NAKO')}<h2>Kokoh & <span class=y>berat</span></h2><p>Kotak pejal, lebih kokoh, cocok buat teralis & pagar yang mau kuat.</p>"),
    pg(PH, f"{tag('3. PIPA')}<h2>Bulat & <span class=y>simpel</span></h2><p>Sering buat railing atau pagar model minimalis.</p><p class=s>Pilih sesuai fungsi & budget, diskusikan dengan tukang.</p>"),
    cta(PH, "Kamu tim <span class=y>yang mana?</span>", "Hollow, nako, atau pipa?"),
], "Pagar rumah: hollow, besi nako, atau pipa?\nHollow: rapi, modern, ringan, paling umum.\nBesi nako: kotak pejal, lebih kokoh & berat.\nPipa: bulat, simpel, sering buat railing.\nPilih sesuai fungsi & budget, diskusikan dengan tukang.\n\nKamu tim yang mana?",
   "#pagarbesisidoarjo #hollowsurabaya #tokobesisidoarjo", "Toko besi Taman Sidoarjo")

ig("2027-01-01", "kenalan-alat-ukur", "KENALAN", [
    pg(PH, f"{tag(COVER)}<h1>4 alat buat <span class=y>cek besi</span> sendiri</h1><p>Murah, tapi nyelametin dari salah beli.</p>"),
    hook2(PH, "NGGAK PERLU AHLI", "Cukup 4 alat <span class=y>yang gampang dicari</span>", "Ini fungsinya masing-masing."),
    pg(PH, f"{tag('BAGIAN 1')}<h2>Ukur <span class=y>ukuran</span></h2>" + rows([("Jangka sorong", "tebal, diameter"), ("Meteran", "panjang")])),
    pg(PH, f"{tag('BAGIAN 2')}<h2>Cek <span class=y>berat & sudut</span></h2>" + rows([("Timbangan", "cek berat"), ("Mistar siku", "cek sudut 90°")])),
    cta(PH, "Kamu udah punya <span class=y>yang mana?</span>", "Tulis di komen"),
], "4 alat buat cek besi sendiri:\nJangka sorong: tebal & diameter\nMeteran: panjang batang\nTimbangan: cek berat, deteksi besi banci\nMistar siku: cek sudut 90° rangka\n\nKamu udah punya yang mana?",
   "#tokobesisidoarjo #kontraktorsurabaya #bengkellassidoarjo", "Distributor besi Sidoarjo")

ig("2027-01-02", "kegunaan-wiremesh", "LIST", [
    pg(PH, f"{tag(COVER)}<h1>Wiremesh bukan cuma <span class=y>buat dak</span></h1><p>4 pemakaian yang sering dicari.</p>"),
    hook2(PH, "LEMBARAN KAWAT LAS", "Kuat, rapi, <span class=y>gampang dipotong</span>", "Makanya banyak dipakai di luar dak."),
    pg(PH, f"{tag('BAGIAN 1')}<h2>Buat dicor</h2>" + lis(["Lantai carport & teras", "Lantai gudang ringan (ikuti perencana)"])),
    pg(PH, f"{tag('BAGIAN 2')}<h2>Nggak dicor</h2>" + lis(["Pagar kebun & kandang", "Partisi & rak gudang"])),
    cta(PH, "Kamu pakai wiremesh <span class=y>buat apa?</span>", "Tulis di komen"),
], "Wiremesh bukan cuma buat dak:\n1. Lantai carport & teras\n2. Lantai gudang ringan (ikuti perencana)\n3. Pagar kebun & kandang\n4. Partisi & rak gudang\n\nKamu pakai wiremesh buat apa?",
   "#wiremeshsidoarjo #besibetonsurabaya #tokobesisidoarjo", "Jual besi beton Sidoarjo")

ig("2027-01-03", "cek-bordes", "PANDUAN CEK", [
    pg(PH, f"{tag(COVER)}<h1>Cek plat bordes <span class=y>sebelum dipotong</span></h1><p>4 hal biar tangga & lantai awet.</p>"),
    hook2(PH, "YANG SERING SALAH", "Ngukur tebal <span class=y>di motifnya</span>", "Hasilnya kelihatan lebih tebal dari aslinya."),
    pg(PH, f"{tag('BAGIAN 1')}<h2>Tebal & <span class=y>motif</span></h2>" + lis(["Ukur tebal di bagian polos, bukan di motif", "Motif rata, lembaran nggak penyok"])),
    pg(PH, f"{tag('BAGIAN 2')}<h2>Karat & <span class=y>ukuran</span></h2>" + lis(["Karat tipis aman, keropos jangan", "Ukuran lembar 4x8 kaki (±1,22 × 2,44 m)"])),
    cta(PH, "Kamu pakai bordes <span class=y>buat apa?</span>", "Tangga, lantai, atau bak?"),
], "Cek plat bordes sebelum dipotong:\n1. Ukur tebal di bagian polos, bukan di motif\n2. Motif rata, lembaran nggak penyok\n3. Karat tipis aman, keropos jangan\n4. Ukuran lembar 4x8 kaki (±1,22 × 2,44 m)\n\nKamu pakai bordes buat apa?",
   "#platbordessidoarjo #tanggabesisurabaya #tokobesisidoarjo", "Toko besi Sidoarjo")

SRJPLAN = [("2026-12-28", "ba-2026-12-29-ketuker-wf-vs-hbeam", None, "Jual besi WF Surabaya", "wf"),
           ("2026-12-29", "ba-2026-12-30-panduan-ukuran-pipa", None, "Toko besi Surabaya", "pipa"),
           ("2026-12-30", "ba-2026-12-29-kegunaan-plat-strip", None, "Toko besi Rungkut Surabaya", "plat"),
           ("2026-12-31", "ba-2027-01-01-tebak-unp-150", "TEBAK BERAT", "Distributor besi Surabaya", "unp"),
           ("2027-01-01", "ba-2026-12-30-bts-cat-ujung-hollow", None, "Jual hollow galvanis Surabaya", "hollow"),
           ("2027-01-02", "ba-2026-12-31-kaprah-sni-karat", None, "Jual besi beton Surabaya", "beton"),
           ("2027-01-03", "ba-2027-01-02-checklist-rak-gudang", None, "Toko besi Surabaya", "siku")]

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
    prev = "Toko besi Taman Sidoarjo"  # post terakhir 27 Des 18:30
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
                f = T / "_w9.html"; f.write_text(f"<html><head><style>{W.CSS}{V.CSS}body{{--solid:#0B1638}}</style></head><body style='--h:{h}px'>{body}<div class=wm>{wm}</div></body></html>")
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
                f = T / "_w9.html"
                f.write_text(f"<html><head><style>{W.CSS}{S.SRJCSS}{V.CSS}body{{--solid:#3E060E}}</style></head><body style='--h:1350px'>{body}{S.BADGE}<div class=wm>{S.wmhtml(wm)}</div></body></html>")
                pages[1350].goto(f"file://{f}"); pages[1350].wait_for_timeout(150)
                pages[1350].screenshot(path=str(d / f"ig-{i}.jpg"), type="jpeg", quality=92)
            text = p["text"].replace(" 👇", "").replace("👇", "").rstrip()
            if not text.endswith(W.IGEND): text = text + W.IGEND
            cover = S.heads(slides[0])
            pp = {"wf": "jual besi WF Surabaya", "pipa": "jual pipa besi Surabaya", "cnp": "jual besi CNP Surabaya", "beton": "jual besi beton Surabaya",
                  "plat": "jual plat besi Surabaya", "siku": "jual besi siku Surabaya", "baja": "toko baja ringan Surabaya", "unp": "jual besi UNP Surabaya", "hollow": "jual hollow galvanis Surabaya"}[prod]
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
    (T / "_w9.html").unlink(missing_ok=True)
    json.dump(out, open(T / "week9.json", "w"), ensure_ascii=False, indent=1)
    for o in out["ba"]: print(o["date"], o["time"], o["net"], o["n"], o["cover"], o["text"].split("\n")[0][:60], "|", o["text"].split("\n")[-1])
    for o in out["srj"]: print(o["date"], o["n"], o["cover"], o["text"].split("\n")[0][:60], "|", o["text"].split("\n")[-1])
