"""BA 4-10 Jan + SRJ (report 27 Des). Aturan: tebak/kaprah maks 1x, happening 2 BA + 1 SRJ, skin foto/putih/lama (Nana 21 Des)."""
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

V.SLUGCAT[:0] = [("sloof", ["rak", "truk"]), ("pagar-geser", ["hollow"]), ("banjir", ["rak", "truk", "hollow"]), ("kesalahan-wiremesh", ["kawatram", "expanded"]),
                 ("istilah-pagar", ["hollow"]), ("mezanin", ["wf"]), ("tebak-nako", ["rak", "truk"]), ("tangga-goyang", ["plat"]),
                 ("hitung-bordes", ["plat"]), ("ketuker-nako", ["rak", "truk"]), ("kaprah-wf", ["wf"]), ("bts-ikat", ["truk", "rak"]),
                 ("kegunaan-nako", ["hollow", "rak"]), ("panduan-pagar", ["hollow"]), ("cek-siku", ["sikulubang"]), ("engsel", ["hollow"]),
                 ("sni-baja", ["rak", "truk"]), ("pagar-nako", ["hollow"]), ("tanda-karat", ["rak", "truk"]), ("pagar-melengkung", ["hollow"]),
                 ("tebal-plat", ["plat"])]

def nako_svg():
    return dg._svg(380, f'<rect x="340" y="60" width="200" height="200" {dg.S}/>' + dg._dimh(340, 540, 310, "12 mm") + dg._dimv(300, 60, 260, "12"))
def tiga_pejal():
    s = f'<rect x="70" y="80" width="170" height="170" {dg.S}/><circle cx="430" cy="165" r="85" {dg.S}/><circle cx="740" cy="165" r="85" {dg.S}/>'
    for a in range(0, 360, 45):
        import math
        x, y = 740 + 85 * math.cos(math.radians(a)), 165 + 85 * math.sin(math.radians(a))
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" style="fill:var(--solid)" stroke="#fff" stroke-width="4"/>'
    return dg._svg(380, s + dg._t(155, 330, "Nako", 40, "#fff") + dg._t(430, 330, "As", 40, "#fff") + dg._t(740, 330, "Beton ulir", 40, "#fff"))
def wf_vs_h150():
    def I(cx, w, h, lab, sub):
        y0 = 40
        return (f'<rect x="{cx-w/2}" y="{y0}" width="{w}" height="22" {dg.S}/><rect x="{cx-w/2}" y="{y0+h-22}" width="{w}" height="22" {dg.S}/>'
                f'<rect x="{cx-9}" y="{y0+22}" width="18" height="{h-44}" {dg.S}/>' + dg._t(cx, y0 + h + 60, lab, 40, "#fff") + dg._t(cx, y0 + h + 108, sub, 34))
    return dg._svg(470, I(230, 150, 300, "WF 200×100", "±21,3 kg/m") + I(640, 225, 225, "H 150×150", "±31,5 kg/m"))

# ================= TIKTOK =================
post("2027-01-04", "10:00", "tt", "hitung-sloof-10m", [
    pg(PH, f"{tag('PANDUAN HITUNG')}<h1>Sloof 10 m butuh <span class=y>berapa batang besi?</span></h1><p>Hitung dulu, biar nggak bolak-balik ke toko.</p>"),
    hook2(PH, "SERING KURANG", "Besi utama cukup, <span class=y>begelnya kurang</span>", "Begel sering lupa dihitung."),
    pg(PH, f"{tag('CONTOH')}<h2>Sloof <span class=y>15 × 20 cm</span></h2>" + lis(["Besi utama: 4 besi 10", "Begel: besi 8, jarak 15 cm", "Panjang sloof: 10 m"])),
    pg(PH, f"{tag('BESI UTAMA')}<h2>4 × 10 m = <span class=y>40 m</span></h2><p>1 batang 12 m cukup buat 1 jalur 10 m tanpa sambungan.</p><p><b>→ 4 batang besi 10</b></p>"),
    dgs("BEGEL", "68 begel × ±60 cm = <span class=y>±41 m</span>", dg.kolom(), "→ ±4 batang besi 8 (12 m). Contoh hitungan, ikuti gambar kerja."),
    cta(PH, "Sloofmu panjangnya <span class=y>berapa meter?</span>", "Tulis di komen"),
], "Sloof 10 m butuh berapa batang besi?\n\nContoh: sloof 15 × 20 cm, 4 besi 10, begel besi 8 jarak 15 cm.\nBesi utama: 4 × 10 m → 4 batang besi 10 (1 batang 12 m cukup 1 jalur).\nBegel: 68 × ±60 cm = ±41 m → ±4 batang besi 8.\n\nContoh hitungan, ukuran & jarak ikuti gambar kerja.\n\nSloofmu panjangnya berapa meter? 👇",
    "#besibetonsidoarjo #bangunrumahsidoarjo #kontraktorsurabaya", "Jual besi beton Sidoarjo", "Sloof 10 m butuh berapa batang besi?")

post("2027-01-04", "18:30", "tt", "kenalan-aksesoris-pagar-geser", [
    pg(PH, f"{tag('KENALAN')}<h1>Pagar geser: <span class=y>kenalan sama aksesorisnya</span></h1><p>Biar pagarnya lancar, nggak seret.</p>"),
    hook2(PH, "SERING DILUPAIN", "Rangka udah jadi, <span class=y>stopper-nya lupa</span>", "Pagar bisa kelewat dari jalurnya."),
    pg(PH, f"{tag('BAGIAN 1')}<h2>Jalur & <span class=y>roda</span></h2>" + lis(["Rel: jalur di lantai buat roda", "Roda pagar: jalan di atas rel", "Stopper: penahan di ujung rel"])),
    pg(PH, f"{tag('BAGIAN 2')}<h2>Atas & <span class=y>kunci</span></h2>" + lis(["Roller atas / penahan: biar pagar nggak goyang", "Grendel / tempat gembok"])),
    pg(PH, f"{tag('PAS BELI')}<h2>Bawa <span class=y>ukuran & berat pagar</span></h2><p>Ukuran roda & rel ikut berat pagar. Diskusikan dengan tukang.</p>"),
    cta(PH, "Pagarmu geser atau <span class=y>buka?</span>", "Tulis di komen"),
], "Kenalan sama aksesoris pagar geser:\n• Rel: jalur di lantai\n• Roda pagar: jalan di atas rel\n• Stopper: penahan di ujung rel\n• Roller atas / penahan: biar nggak goyang\n• Grendel / tempat gembok\n\nUkuran roda & rel ikut berat pagar, diskusikan dengan tukang.\n\nPagarmu geser atau buka? 👇",
    "#pagarbesisidoarjo #pagargesersurabaya #tokobesisidoarjo", "Toko besi Sidoarjo", "Kenalan aksesoris pagar geser")

post("2027-01-05", "10:00", "tt", "happening-banjir-besi", [
    pg(PH, f"{tag('LAGI RAMAI')}<h1>Besi kerendam banjir: <span class=y>masih bisa dipakai?</span></h1><p>Lagi puncak musim hujan di Jatim.</p>"),
    hook2(PH, "INFO BMKG", "Puncak musim hujan <span class=y>Des–Mar</span>", "Besi di proyek paling sering kena genangan."),
    pg(PH, f"{tag('LANGKAH 1')}<h2>Angkat & <span class=y>keringkan</span></h2>" + lis(["Angkat dari genangan, taruh di atas ganjal", "Bilas lumpurnya, biarkan kering"])),
    pg(PH, f"{tag('LANGKAH 2')}<h2>Cek <span class=y>karatnya</span></h2>" + lis(["Karat tipis, coklat rata: sikat, aman", "Berkerak, ngelupas, bolong: jangan buat struktur"])),
    pg(PH, f"{tag('BIAR NGGAK KEJADIAN LAGI')}<h2>Simpan <span class=y>di atas ganjal</span></h2><p>Tutup terpal, kasih celah angin.</p>"),
    cta(PH, "Proyekmu pernah <span class=y>kebanjiran?</span>", "Ceritain di komen"),
], "Besi kerendam banjir, masih bisa dipakai? Info BMKG: puncak musim hujan Jatim Desember sampai Maret, jadi besi di proyek gampang kena genangan.\n\n1. Angkat dari genangan, taruh di atas ganjal\n2. Bilas lumpurnya, keringkan\n3. Karat tipis coklat rata: sikat, aman\n4. Berkerak, ngelupas, atau bolong: jangan dipakai buat struktur\n\nSimpan di atas ganjal, tutup terpal, kasih celah angin.\n\nProyekmu pernah kebanjiran? 👇",
    "#besibetonsidoarjo #musimhujan #tokobesisidoarjo", "Toko besi Taman Sidoarjo", "Besi kerendam banjir: masih bisa dipakai?")

post("2027-01-05", "18:30", "tt", "kesalahan-wiremesh", [
    pg(PH, f"{tag('LIST')}<h1>4 kesalahan pasang <span class=y>wiremesh</span></h1><p>Udah beli bagus, pasangnya salah.</p>"),
    hook2(PH, "SERING KEJADIAN", "Wiremesh nempel tanah, <span class=y>lantai cepat retak</span>", "Ini 4 yang paling sering."),
    pg(PH, f"{tag('BAGIAN 1')}<h2>Posisi</h2>" + lis(["Ditaruh langsung di tanah, nggak diganjal", "Keinjek pas ngecor, turun ke bawah"])),
    pg(PH, f"{tag('BAGIAN 2')}<h2>Sambungan</h2>" + lis(["Overlap kurang", "Sambungan nggak diikat kawat"])),
    pg(PH, f"{tag('YANG BENAR')}<h2>Ganjal, overlap, <span class=y>ikat</span></h2><p>Jarak ganjal & panjang overlap ikuti gambar kerja.</p>"),
    cta(PH, "Dari 4 ini, mana yang <span class=y>paling sering kamu lihat?</span>", "Tulis di komen"),
], "4 kesalahan pasang wiremesh:\n1. Ditaruh langsung di tanah, nggak diganjal\n2. Keinjek pas ngecor, turun ke bawah\n3. Overlap sambungan kurang\n4. Sambungan nggak diikat kawat\n\nJarak ganjal & panjang overlap ikuti gambar kerja.\n\nMana yang paling sering kamu lihat? 👇",
    "#wiremeshsidoarjo #besibetonsurabaya #tokobesisidoarjo", "Jual besi beton Sidoarjo", "4 kesalahan pasang wiremesh")

post("2027-01-06", "10:00", "tt", "istilah-pagar", istilah(
    "Mau bikin pagar? <span class=y>Istilah ini pasti keluar</span>", "Biar ngerti pas tukang las ngomong.",
    "Beda istilah, <span class=y>beda barang yang dibeli</span>", "4 istilah yang paling sering muncul.", [
    ("Rangka", "jeruji", "batang luar yang jadi kerangka pagar.", "batang isi yang berjajar di dalam rangka."),
    ("Pagar geser", "pagar buka", "jalan di atas rel pakai roda.", "dibuka putar pakai engsel."),
    ("Las titik", "las penuh", "dilas di beberapa titik saja.", "dilas sepanjang sambungan."),
    ("Cat dasar", "cat finishing", "lapisan pertama anti karat.", "lapisan warna di luar."),
], "Dari 4 ini, mana yang <span class=y>baru kamu tahu?</span>"),
    "Istilah bikin pagar yang sering muncul:\n• Rangka vs jeruji: kerangka luar / batang isi\n• Pagar geser vs pagar buka: pakai rel & roda / pakai engsel\n• Las titik vs las penuh: di beberapa titik / sepanjang sambungan\n• Cat dasar vs cat finishing: lapisan anti karat / lapisan warna\n\nDari 4 ini, mana yang baru kamu tahu? 👇",
    "#pagarbesisidoarjo #bengkellassurabaya #tokobesisidoarjo", "Jual hollow galvanis Sidoarjo", "Mau bikin pagar? Istilah ini pasti keluar")

post("2027-01-06", "18:30", "tt", "checklist-mezanin", [
    pg(PH, f"{tag('CHECKLIST')}<h1>Bikin mezanin baja? <span class=y>Ini daftar belanjanya</span></h1><p>Simpan, cocokkan sama gambar kerja.</p>"),
    hook2(PH, "SERING KELUPAAN", "Balok udah naik, <span class=y>angkur kolomnya lupa</span>", "Kolom nggak bisa dikunci ke lantai."),
    pg(PH, f"{tag('STRUKTUR')}<h2>Bagian 1</h2>" + lis(["Kolom & balok: WF / H-beam sesuai perencana", "Plat kaki + angkur", "Plat sambung + baut"])),
    dgs("POSISI BALOK", "WF dipasang <span class=y>berdiri</span>", dg.wf_orient(), "Badan tegak, sayap atas & bawah."),
    pg(PH, f"{tag('LANTAI & FINISHING')}<h2>Bagian 2</h2>" + lis(["Lantai: plat bordes / floor deck + cor", "Railing: pipa atau hollow", "Cat dasar anti karat"]) + "<p class=s>Ukuran wajib dari perencana.</p>"),
    cta(PH, "Mezaninmu buat <span class=y>gudang atau toko?</span>", "Tulis di komen"),
], "Daftar belanja mezanin baja:\n1. Kolom & balok: WF / H-beam sesuai perencana\n2. Plat kaki + angkur\n3. Plat sambung + baut\n4. Lantai: plat bordes atau floor deck + cor\n5. Railing: pipa atau hollow\n6. Cat dasar anti karat\n\nUkuran wajib dari perencana.\n\nMezaninmu buat gudang atau toko? 👇",
    "#besiwfsidoarjo #mezaninbaja #kontraktorsurabaya", "Jual besi WF Sidoarjo", "Daftar belanja mezanin baja")

post("2027-01-07", "10:00", "tt", "tebak-nako-12", tebak(
    "Tebak: besi nako 12 mm <span class=y>1 batang</span> beratnya berapa?", "Panjang 6 m. Tebak dulu, baru geser.",
    "Nako <span class=y>12 × 12 mm</span>, 6 m", [("A", "±3 kg"), ("B", "±6,8 kg"), ("C", "±12 kg")],
    "Berat <span class=y>per batang 6 m</span>", [("Nako 10", "±4,7 kg"), ("Nako 12", "±6,8 kg"), ("Nako 14", "±9,2 kg"), ("Nako 16", "±12,1 kg")],
    "Berat teoritis besi kotak pejal.", ("Buat <span class=y>hitung ongkos angkut</span>", "Nako pejal, jadi lebih berat dari hollow seukuran."),
    dgs("BACA UKURANNYA", "Nako = <span class=y>kotak pejal</span>", nako_svg())),
    "Besi nako 12 × 12 mm, panjang 6 m. Beratnya berapa?\nA. ±3 kg\nB. ±6,8 kg\nC. ±12 kg\n\nJawabannya di slide 3. Tadi kamu jawab apa? 👇",
    "#besinakosidoarjo #pagarbesisurabaya #tokobesisidoarjo", "Distributor besi Sidoarjo", "Tebak: besi nako 12 mm beratnya berapa?")

post("2027-01-07", "18:30", "tt", "cerita-tangga-goyang", [
    pg(PH, f"{tag('CERITA PROYEK')}<h1>Tangga besi baru, <span class=y>tapi goyang</span></h1><p>Ilustrasi kasus, sering kejadian.</p>"),
    hook2(PH, "PENYEBABNYA", "Kaki tangga <span class=y>cuma ditempel</span>", "Nggak dikunci ke lantai & dinding."),
    pg(PH, f"{tag('YANG SERING KEJADIAN')}<h2>3 penyebab</h2>" + lis(["Kaki tangga nggak pakai plat + angkur", "Ibu tangga terlalu tipis buat panjangnya", "Ujung atas nggak dikunci ke balok/dinding"])),
    dgs("ANAK TANGGA", "Plat bordes <span class=y>anti licin</span>", dg.bordes_lembar(100), "Ukuran ibu tangga & tebal plat ikuti tukang/perencana."),
    pg(PH, f"{tag('SEBELUM BELI')}<h2>Kasih tukang <span class=y>ukurannya dulu</span></h2><p>Tinggi lantai, lebar tangga, jumlah anak tangga.</p>"),
    cta(PH, "Tangga di rumahmu <span class=y>besi atau beton?</span>", "Tulis di komen"),
], "Tangga besi baru tapi goyang? (ilustrasi kasus)\n\nSering karena:\n1. Kaki tangga nggak pakai plat + angkur\n2. Ibu tangga terlalu tipis buat panjangnya\n3. Ujung atas nggak dikunci ke balok/dinding\n\nSebelum beli, kasih tukang ukurannya dulu: tinggi lantai, lebar, jumlah anak tangga.\n\nTangga di rumahmu besi atau beton? 👇",
    "#tanggabesisidoarjo #platbordessurabaya #tokobesisidoarjo", "Toko besi Sidoarjo", "Tangga besi baru tapi goyang")

post("2027-01-08", "10:00", "tt", "hitung-bordes-tangga", [
    pg(PH, f"{tag('PANDUAN HITUNG')}<h1>15 anak tangga butuh <span class=y>berapa lembar bordes?</span></h1><p>Hitung dari ukuran lembarnya.</p>"),
    hook2(PH, "SERING SALAH", "Beli per meter, <span class=y>padahal dijual per lembar</span>", "Kenali dulu ukuran lembarnya."),
    dgs("UKURAN LEMBAR", "4x8 kaki = <span class=y>±1,22 × 2,44 m</span>", dg.bordes_lembar(100)),
    pg(PH, f"{tag('CONTOH')}<h2>Anak tangga <span class=y>100 × 25 cm</span></h2>" + lis(["Sisi 244 cm ÷ 25 cm = 9 potong", "Lebar 122 cm cukup buat 100 cm", "1 lembar = 9 anak tangga"])),
    pg(PH, f"{tag('HASILNYA')}<h2>15 ÷ 9 = 1,7 → <span class=y>2 lembar</span></h2><p>Sisa potongan bisa buat bordes kecil. Contoh hitungan, ikuti tukang.</p>"),
    cta(PH, "Tanggamu berapa <span class=y>anak tangga?</span>", "Tulis di komen"),
], "15 anak tangga butuh berapa lembar plat bordes?\n\nLembar 4x8 kaki ±1,22 × 2,44 m. Anak tangga 100 × 25 cm.\n244 ÷ 25 = 9 potong per lembar → 15 ÷ 9 = 1,7 → 2 lembar.\n\nContoh hitungan, ukuran ikuti tukang.\n\nTanggamu berapa anak tangga? 👇",
    "#platbordessidoarjo #tanggabesisurabaya #tokobesisidoarjo", "Toko besi Taman Sidoarjo", "15 anak tangga butuh berapa lembar bordes?")

post("2027-01-08", "18:30", "tt", "ketuker-nako-as-beton", [
    pg(PH, f"{tag('SERING KETUKER')}<h1>Nako, as, besi beton: <span class=y>sama-sama pejal</span></h1><p>Kelihatan mirip, pemakaiannya beda.</p>"),
    hook2(PH, "SALAH PESAN", "Mau buat teralis, <span class=y>yang dibeli besi beton</span>", "Ini cara bedainnya."),
    dgs("BENTUKNYA", "Kotak, bulat, <span class=y>bulat bersirip</span>", tiga_pejal()),
    pg(PH, f"{tag('PEMAKAIAN')}<h2>Umumnya buat apa?</h2>" + lis(["Nako: jeruji pagar & teralis", "As: poros, pen, kerjaan bubut", "Besi beton: tulangan cor"])),
    pg(PH, f"{tag('PAS PESAN')}<h2>Sebut <span class=y>bentuk + ukuran</span></h2><p>Misal \"nako 12\", \"as 25\", \"beton ulir 10\".</p>"),
    cta(PH, "Kamu paling sering <span class=y>beli yang mana?</span>", "Tulis di komen"),
], "Nako, as, besi beton: sama-sama pejal, pemakaiannya beda.\nNako: kotak pejal, buat jeruji pagar & teralis.\nAs: bulat pejal, buat poros & kerjaan bubut.\nBesi beton: bulat (polos/ulir), buat tulangan cor.\n\nPas pesan sebut bentuk + ukuran, misal \"nako 12\".\n\nKamu paling sering beli yang mana? 👇",
    "#besinakosidoarjo #besiassurabaya #tokobesisidoarjo", "Toko besi Sidoarjo", "Nako, as, besi beton: bedanya apa?")

post("2027-01-09", "10:00", "tt", "kaprah-wf-angka", [
    pg(PH, f"{tag('SALAH KAPRAH')}<h1>\"Angka WF lebih besar, <span class=y>pasti lebih berat\"</span></h1><p>Belum tentu.</p>"),
    hook2(PH, "FAKTANYA", "H 150 lebih berat <span class=y>dari WF 200</span>", "Yang nentuin: lebar sayap & tebalnya."),
    dgs("BANDINGIN", "Tinggi beda, <span class=y>sayap beda</span>", wf_vs_h150(), "Berat teoritis per meter."),
    pg(PH, f"{tag('PER BATANG 12 M')}<h2>Bedanya <span class=y>±123 kg</span></h2>" + rows([("WF 200×100", "±256 kg"), ("H 150×150", "±378 kg")])),
    pg(PH, f"{tag('PAS PESAN')}<h2>Sebut <span class=y>2 angkanya</span></h2><p>Tinggi × lebar sayap. Hitung angkut dari berat, bukan dari angka pertama.</p>"),
    cta(PH, "Kamu dulu ngira <span class=y>yang mana lebih berat?</span>", "Jujur ya 😄"),
], "\"Angka WF lebih besar pasti lebih berat\"? Belum tentu.\n\nWF 200×100 ±21,3 kg/m (±256 kg per 12 m). H 150×150 ±31,5 kg/m (±378 kg per 12 m). Berat teoritis.\nYang nentuin berat: lebar sayap & tebalnya.\n\nKamu dulu ngira yang mana lebih berat? 👇",
    "#besiwfsidoarjo #hbeamsurabaya #kontraktorsidoarjo", "Jual besi WF Sidoarjo", "Angka WF lebih besar pasti lebih berat?")

post("2027-01-09", "18:30", "tt", "bts-ikat-muat", [
    pg(PH, f"{tag('DI BALIK TOKO')}<h1>Kenapa besi <span class=y>diikat dulu sebelum dimuat?</span></h1><p>Yang jarang kelihatan dari luar.</p>"),
    hook2(PH, "BUKAN CUMA RAPI", "Ikatan longgar, <span class=y>besi bisa bergeser</span>", "Di jalan bisa bahaya."),
    pg(PH, f"{tag('URUTANNYA')}<h2>Sebelum jalan</h2>" + lis(["Dihitung per ikat, cocokkan nota", "Diikat di beberapa titik", "Yang berat di bawah, ringan di atas"])),
    pg(PH, f"{tag('PAS TERIMA')}<h2>Cek <span class=y>sebelum tanda tangan</span></h2><p>Hitung batang, cocokkan ukuran dengan nota.</p>"),
    cta(PH, "Mau lihat bagian toko <span class=y>yang mana lagi?</span>", "Tulis di komen"),
], "Kenapa besi diikat dulu sebelum dimuat?\nIkatan longgar bikin besi bisa bergeser di jalan.\n\nUrutannya: dihitung per ikat & dicocokkan nota, diikat di beberapa titik, yang berat di bawah.\nPas terima: hitung batang & cocokkan ukuran sebelum tanda tangan.\n\nMau lihat bagian toko yang mana lagi? 👇",
    "#tokobesisidoarjo #tokobesitaman #distributorbesi", "Distributor besi Sidoarjo", "Kenapa besi diikat dulu sebelum dimuat?")

post("2027-01-10", "10:00", "tt", "kegunaan-nako", [
    pg(PH, f"{tag('LIST')}<h1>5 kegunaan <span class=y>besi nako</span></h1><p>Kotak pejal, kokoh, sering dicari buat rumah.</p>"),
    hook2(PH, "LEBIH KOKOH", "Pejal, <span class=y>bukan berongga</span>", "Makanya sering dipakai buat pengaman."),
    pg(PH, f"{tag('DI RUMAH')}<h2>Bagian 1</h2>" + lis(["Jeruji pagar", "Teralis jendela", "Railing tangga & balkon"])),
    pg(PH, f"{tag('LAINNYA')}<h2>Bagian 2</h2>" + lis(["Pintu besi & pintu harmonika", "Ornamen & kerajinan las"])),
    dgs("PAS BELI", "Sebut <span class=y>ukuran sisinya</span>", nako_svg(), "Misal nako 10, 12, 14 (mm)."),
    cta(PH, "Kamu pakai nako <span class=y>buat apa?</span>", "Tulis di komen"),
], "5 kegunaan besi nako (kotak pejal):\n1. Jeruji pagar\n2. Teralis jendela\n3. Railing tangga & balkon\n4. Pintu besi & pintu harmonika\n5. Ornamen & kerajinan las\n\nPas beli sebut ukuran sisinya, misal nako 12.\n\nKamu pakai nako buat apa? 👇",
    "#besinakosidoarjo #teralisbesisurabaya #tokobesisidoarjo", "Toko besi Taman Sidoarjo", "5 kegunaan besi nako")

post("2027-01-10", "18:30", "tt", "panduan-pagar-geser-buka", [
    pg(PH, f"{tag('PANDUAN PILIH')}<h1>Pagar geser atau buka: <span class=y>bahannya beda apa?</span></h1><p>Biar belanjanya nggak kurang.</p>"),
    hook2(PH, "PENTING", "Tergantung <span class=y>lahan depan rumah</span>", "Halaman sempit? Biasanya geser."),
    pg(PH, f"{tag('PAGAR GESER')}<h2>Tambahannya</h2>" + lis(["Rel lantai + roda", "Stopper & roller atas", "Butuh ruang ke samping"])),
    pg(PH, f"{tag('PAGAR BUKA')}<h2>Tambahannya</h2>" + lis(["Engsel kuat + tiang kokoh", "Grendel tanam / slot", "Butuh ruang ke dalam"])),
    pg(PH, f"{tag('SAMA-SAMA')}<h2>Rangka & <span class=y>jeruji</span></h2><p>Hollow / nako + cat dasar anti karat. Ukuran ikuti tukang.</p>"),
    cta(PH, "Pagarmu <span class=y>geser atau buka?</span>", "Tulis di komen"),
], "Pagar geser atau buka, bahannya beda apa?\nGeser: rel lantai + roda, stopper & roller atas, butuh ruang ke samping.\nBuka: engsel kuat + tiang kokoh, grendel tanam, butuh ruang ke dalam.\nSama-sama: rangka & jeruji hollow / nako + cat dasar.\n\nUkuran ikuti tukang.\n\nPagarmu geser atau buka? 👇",
    "#pagarbesisidoarjo #hollowsurabaya #tokobesisidoarjo", "Jual hollow galvanis Sidoarjo", "Pagar geser atau buka: bahannya beda apa?")

# ================= IG + FB 10:00 =================
def ig(date, slug, label, slides, text, tags, kw):
    post(date, "10:00", "ig", slug, [x.replace(COVER, label) for x in slides], text + W.IGEND, tags, kw)

ig("2027-01-04", "cek-siku", "PANDUAN CEK", [
    pg(PH, f"{tag(COVER)}<h1>Cek besi siku <span class=y>sebelum dibawa pulang</span></h1><p>4 hal, cukup 1 menit.</p>"),
    hook2(PH, "YANG SERING KELEWAT", "Kaki siku <span class=y>nggak sama tebal</span>", "Kelihatan sama dari jauh."),
    dgs("BACA UKURANNYA", "Lebar kaki × <span class=y>tebal</span>", dg.siku("40", "4"), "Siku 40 × 40 × 4 mm."),
    pg(PH, f"{tag('CEK 4 INI')}<h2>Di toko</h2>" + lis(["Ukur tebal kaki pakai jangka sorong", "Bidik dari ujung, pastikan lurus", "Sudut 90°, nggak mekar", "Karat tipis aman, keropos jangan"])),
    cta(PH, "Kamu pakai siku <span class=y>buat apa?</span>", "Rak, rangka, atau dudukan?"),
], "Cek besi siku sebelum dibawa pulang:\n1. Ukur tebal kaki pakai jangka sorong\n2. Bidik dari ujung, pastikan lurus\n3. Sudut 90°, nggak mekar\n4. Karat tipis aman, keropos jangan\n\nKamu pakai siku buat apa?",
   "#besisikusidoarjo #rakbesisurabaya #tokobesisidoarjo", "Toko besi Taman Sidoarjo")

ig("2027-01-05", "kenalan-engsel-grendel", "KENALAN", [
    pg(PH, f"{tag(COVER)}<h1>Engsel & grendel pagar: <span class=y>kenalan dulu</span></h1><p>Kecil, tapi nentuin pagar awet atau nggak.</p>"),
    hook2(PH, "SERING SALAH PILIH", "Pagar berat, <span class=y>engselnya kecil</span>", "Lama-lama turun & seret."),
    pg(PH, f"{tag('ENGSEL')}<h2>Yang umum</h2>" + lis(["Engsel bubut: dilas, buat pagar & pintu besi", "Engsel kupu-kupu: buat pintu ringan"])),
    pg(PH, f"{tag('GRENDEL')}<h2>Yang umum</h2>" + lis(["Grendel tanam: masuk ke lantai", "Grendel slot: tempat gembok"])),
    cta(PH, "Pagarmu pakai <span class=y>engsel apa?</span>", "Tulis di komen"),
], "Kenalan engsel & grendel pagar:\nEngsel bubut: dilas, buat pagar & pintu besi.\nEngsel kupu-kupu: buat pintu ringan.\nGrendel tanam: masuk ke lantai.\nGrendel slot: tempat gembok.\n\nPagar berat? Pilih engsel yang sesuai beratnya, diskusikan dengan tukang.\n\nPagarmu pakai engsel apa?",
   "#pagarbesisidoarjo #bengkellassurabaya #tokobesisidoarjo", "Distributor besi Sidoarjo")

ig("2027-01-06", "happening-sni-baja", "LAGI RAMAI", [
    pg(PH, f"{tag(COVER)}<h1>Baja impor sekarang <span class=y>wajib SNI</span></h1><p>Aturannya berlaku sejak Mei 2026.</p>"),
    hook2(PH, "ARTINYA", "Lokal & impor, <span class=y>standarnya sama</span>", "Baja non-SNI nggak boleh beredar."),
    pg(PH, f"{tag('TAPI TETAP CEK')}<h2>3 hal <span class=y>tetap dicek sendiri</span></h2>" + lis(["Ukuran & tebal sesuai pesanan", "Berat wajar (timbang kalau ragu)", "Nota jelas: jenis, ukuran, jumlah"])),
    pg(PH, f"{tag('KENAPA')}<h2>SNI = <span class=y>standar mutu</span></h2><p>Bukan jaminan ukuran yang dikirim pasti sama dengan pesananmu.</p>"),
    cta(PH, "Kamu biasanya <span class=y>cek apa duluan?</span>", "Tulis di komen"),
], "Baja impor sekarang wajib SNI. Sejak Mei 2026, baja lokal maupun impor harus memenuhi standar yang sama dan baja non-SNI nggak boleh beredar (info: Kontan).\n\nTapi tetap cek sendiri:\n1. Ukuran & tebal sesuai pesanan\n2. Berat wajar, timbang kalau ragu\n3. Nota jelas: jenis, ukuran, jumlah\n\nKamu biasanya cek apa duluan?",
   "#besisnisurabaya #besibetonsidoarjo #tokobesisidoarjo", "Toko besi Sidoarjo")

ig("2027-01-07", "hitung-pagar-nako-5m", "PANDUAN HITUNG", [
    pg(PH, f"{tag(COVER)}<h1>Pagar 5 m pakai nako: <span class=y>butuh berapa batang?</span></h1><p>Contoh hitungan cepat.</p>"),
    hook2(PH, "CONTOH", "Tinggi 1,5 m, <span class=y>jarak jeruji 12 cm</span>", "Rangka atas-bawah pakai hollow."),
    dgs("JERUJI", "5 m ÷ 12 cm = <span class=y>±42 jeruji</span>", dg.teralis()),
    pg(PH, f"{tag('HITUNG')}<h2>Total <span class=y>nako & hollow</span></h2>" + rows([("Nako 42 × 1,5 m", "63 m → 11 btg"), ("Hollow 2 × 5 m", "10 m → 2 btg")]) + "<p class=s>1 batang 6 m. Tambah 1 buat cadangan.</p>"),
    cta(PH, "Pagarmu berapa <span class=y>meter?</span>", "Tulis di komen"),
], "Pagar 5 m pakai nako, butuh berapa batang?\nContoh: tinggi 1,5 m, jarak jeruji 12 cm.\nJeruji: 5 m ÷ 12 cm = ±42 × 1,5 m = 63 m → 11 batang nako (6 m), tambah 1 cadangan.\nRangka atas-bawah: 2 × 5 m = 10 m → 2 batang hollow.\n\nContoh hitungan, ukuran ikuti tukang.\n\nPagarmu berapa meter?",
   "#besinakosidoarjo #pagarbesisurabaya #tokobesisidoarjo", "Toko besi Taman Sidoarjo")

ig("2027-01-08", "tanda-karat-parah", "CEK KONDISI", [
    pg(PH, f"{tag(COVER)}<h1>3 tanda besi <span class=y>kena karat parah</span></h1><p>Karat tipis masih aman. Yang ini jangan.</p>"),
    hook2(PH, "BEDAKAN DULU", "Coklat rata ≠ <span class=y>berkerak</span>", "Karat tipis bisa disikat."),
    pg(PH, f"{tag('TANDA PARAH')}<h2>Jangan dipakai buat struktur</h2>" + lis(["Berkerak tebal & ngelupas", "Ada bolong atau cekungan", "Diameter / tebal berkurang"])),
    pg(PH, f"{tag('YANG MASIH AMAN')}<h2>Karat tipis</h2><p>Warna coklat rata, nggak ngelupas. Sikat, lalu cat dasar (buat yang nggak dicor).</p>"),
    cta(PH, "Pernah nemu besi <span class=y>kayak gini?</span>", "Ceritain di komen"),
], "3 tanda besi kena karat parah:\n1. Berkerak tebal & ngelupas\n2. Ada bolong atau cekungan\n3. Diameter / tebal berkurang\nYang begini jangan dipakai buat struktur.\n\nKarat tipis coklat rata masih aman: sikat, lalu cat dasar buat yang nggak dicor.\n\nPernah nemu besi kayak gini?",
   "#besibetonsidoarjo #besikarat #tokobesisidoarjo", "Distributor besi Sidoarjo")

ig("2027-01-09", "cerita-pagar-melengkung", "CERITA PROYEK", [
    pg(PH, f"{tag(COVER)}<h1>Pagar hollow baru, <span class=y>rangkanya melengkung</span></h1><p>Ilustrasi kasus.</p>"),
    hook2(PH, "PENYEBABNYA", "Hollow tipis <span class=y>buat bentang lebar</span>", "Hemat di awal, repot belakangan."),
    pg(PH, f"{tag('SERING KEJADIAN')}<h2>3 penyebab</h2>" + lis(["Rangka pakai hollow terlalu kecil/tipis", "Bentang lebar tanpa tiang tengah", "Pagar geser tanpa penguat diagonal"])),
    pg(PH, f"{tag('SEBELUM BELI')}<h2>Tanya tukang <span class=y>ukuran rangkanya</span></h2><p>Sebut lebar pagar & tipe (geser/buka).</p>"),
    cta(PH, "Pagarmu lebarnya <span class=y>berapa meter?</span>", "Tulis di komen"),
], "Pagar hollow baru, rangkanya melengkung? (ilustrasi kasus)\n\nSering karena:\n1. Rangka pakai hollow terlalu kecil/tipis\n2. Bentang lebar tanpa tiang tengah\n3. Pagar geser tanpa penguat diagonal\n\nSebelum beli, tanya tukang ukuran rangka yang pas.\n\nPagarmu lebarnya berapa meter?",
   "#hollowsidoarjo #pagarbesisurabaya #tokobesisidoarjo", "Jual hollow galvanis Sidoarjo")

ig("2027-01-10", "panduan-tebal-plat", "PANDUAN PILIH", [
    pg(PH, f"{tag(COVER)}<h1>Plat 1,2 / 2 / 3 / 5 mm: <span class=y>umumnya buat apa?</span></h1><p>Gambaran umum biar nggak salah beli.</p>"),
    hook2(PH, "SALAH PILIH", "Plat tipis buat lantai, <span class=y>melendut</span>", "Tebal ikut beban & fungsinya."),
    dgs("BACA UKURANNYA", "Yang diukur: <span class=y>tebalnya</span>", dg.plat_tebal()),
    pg(PH, f"{tag('UMUMNYA')}<h2>Tebal & pemakaian</h2>" + rows([("1,2 mm", "talang, penutup"), ("2 mm", "pintu, box panel"), ("3 mm", "bordes tangga"), ("5 mm", "plat kaki, dudukan")]) + "<p class=s>Gambaran umum, ikuti tukang/perencana.</p>"),
    cta(PH, "Kamu lagi butuh <span class=y>plat berapa mm?</span>", "Tulis di komen"),
], "Plat 1,2 / 2 / 3 / 5 mm umumnya buat apa?\n1,2 mm: talang, penutup\n2 mm: pintu, box panel\n3 mm: bordes tangga\n5 mm: plat kaki, dudukan\n\nGambaran umum, ikuti tukang/perencana.\n\nKamu lagi butuh plat berapa mm?",
   "#platbesisidoarjo #platbordessurabaya #tokobesisidoarjo", "Toko besi Sidoarjo")

SRJPLAN = [("2027-01-04", "ba-2027-01-09-kaprah-wf-angka", None, "Jual besi WF Surabaya", "wf"),
           ("2027-01-05", "ba-2027-01-07-tebak-nako-12", "TEBAK BERAT", "Distributor besi Surabaya", "hollow"),
           ("2027-01-06", "ba-2027-01-05-happening-banjir-besi", None, "Toko besi Rungkut Surabaya", "beton"),
           ("2027-01-07", "ba-2027-01-06-checklist-mezanin", None, "Jual besi WF Surabaya", "wf"),
           ("2027-01-08", "ba-2027-01-04-kenalan-aksesoris-pagar-geser", None, "Jual hollow galvanis Surabaya", "hollow"),
           ("2027-01-09", "ba-2027-01-08-hitung-bordes-tangga", None, "Toko besi Surabaya", "plat"),
           ("2027-01-10", "ba-2027-01-05-kesalahan-wiremesh", None, "Jual besi beton Surabaya", "beton")]

BAALT = ["toko besi Sidoarjo", "toko besi Taman Sidoarjo", "distributor besi Sidoarjo", "toko besi terdekat Sidoarjo", "toko besi dekat Surabaya", "jual besi Sidoarjo"]
BAPROD = {"hollow": "jual hollow galvanis Sidoarjo", "beton": "jual besi beton Sidoarjo", "wf": "jual besi WF Sidoarjo", "baja": "toko baja ringan Sidoarjo", "plat": "jual plat besi Sidoarjo"}
def prod_of(slug, cover):
    t = (slug + " " + cover).lower()
    for k, ks in (("hollow", ["hollow", "teralis"]), ("beton", ["besi-beton", "kolom", "lewatan", "d13", "wiremesh", "besi beton", "ulir"]),
                  ("wf", ["wf", "gudang"]), ("baja", ["reng", "rangka-atap", "baja ringan"]), ("plat", ["plat", "bordes"])):
        if any(x in t for x in ks): return k
    return None

if __name__ == "__main__":
    import srj_w1 as S, html, re, ba_skin as BK, srj_skin as SK
    TTROT = ["foto","putih","foto","putih","biru","foto","putih","foto","putih","foto","biru","putih","foto","putih"]
    IGROT = ["foto","putih","biru","foto","putih","foto","putih"]
    cnt = {"tt": 0, "ig": 0}
    P.sort(key=lambda x: (x["date"], x["time"], x["net"]))
    prev = "Jual besi beton Sidoarjo"  # post terakhir 3 Jan 18:30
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
            skin = (TTROT if p["net"] == "tt" else IGROT)[cnt[p["net"]]]; cnt[p["net"]] += 1
            for i, body in enumerate(p["v2"], 1):
                body = body.replace(COVER, "TOKO BESI BINTANG ABADI")
                f = T / "_w10.html"; f.write_text(f"<html><head><style>{W.CSS}{V.CSS}body{{--solid:#0B1638}}{BK.SKINS[skin]}</style></head><body style='--h:{h}px'>{body}<div class=wm>{wm}</div></body></html>")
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
                                  text=f"{p['kw']}: {p['text']}{W.ADDR}{p['tags']}", title=p["title"], skin=skin, cover=V.cover_of(p["v2"])))
        spk = V.Picker("srj")
        for k, (dt, src, label, kw, prod) in enumerate(SRJPLAN):
            p = bys[src]; slug = "srj-" + dt + "-" + src.split("-", 4)[4]
            avoid = ba_cov.get(dt, set())  # beda akun: cukup beda dari cover BA hari yang sama
            slides = [s.replace(COVER, label or "") if label else s for s in p["slides"]]
            slides = V.transform(src, slides, spk, avoid_cover=avoid)
            slides = [s.replace(COVER, label or "") for s in slides]
            wm = S.WM[(k + 2) % len(S.WM)]; d = REPO / slug; d.mkdir(exist_ok=True); sskin = SK.ROT[k]
            for i, body in enumerate(slides, 1):
                f = T / "_w10.html"
                f.write_text(f"<html><head><style>{W.CSS}{S.SRJCSS}{V.CSS}body{{--solid:#3E060E}}{SK.SKINS[sskin]}</style></head><body style='--h:1350px'>{body}{S.BADGE}<div class=wm>{S.wmhtml(wm)}</div></body></html>")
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
            out["srj"].append(dict(date=dt, slug=slug, n=len(slides), text=f"{kw}: {text}{S.ADDR}{S.tags(p['tags'])}", alt=alt, skin=sskin, cover=V.cover_of(slides)))
        b.close()
    (T / "_w10.html").unlink(missing_ok=True)
    json.dump(out, open(T / "week10.json", "w"), ensure_ascii=False, indent=1)
    for o in out["ba"]: print(o["date"], o["time"], o["net"], o["n"], o["cover"], o["text"].split("\n")[0][:60], "|", o["text"].split("\n")[-1])
    for o in out["srj"]: print(o["date"], o["n"], o["cover"], o["text"].split("\n")[0][:60], "|", o["text"].split("\n")[-1])
