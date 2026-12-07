"""BA 14-20 Des. TikTok 10:00 = istilah + kaprah/tebak selang-seling (istilah mulai jenuh). 18:30 = tebak/kaprah angka.
IG/FB = konten sendiri, format bergiliran. Semua slide pakai watermark yang gonta-ganti (permintaan Nana, 4 Des)."""
import json, pathlib, sys
from playwright.sync_api import sync_playwright

T = pathlib.Path(__file__).parent.resolve()
REPO = T.parent.parent
IMG = f"file://{T}/img"
Y = "#FFC72C"
ADDR = "\n\n📍Toko Besi Bintang Abadi Sidoarjo\nRaya Taman no 33 Sidoarjo\n082231681762 / 081938889094\n\n"
WM = ["Toko Besi Bintang Abadi", "Toko Besi Bintang Abadi · Sidoarjo",
      "Toko Besi Bintang Abadi Sidoarjo · 0822-3168-1762", "Toko Besi Bintang Abadi · 0822-3168-1762",
      "Toko Besi Bintang Abadi · Raya Taman 33, Sidoarjo<br>0822-3168-1762 / 0819-3888-9094",
      "bintangabadisteel.com", "Toko Besi Bintang Abadi · bintangabadisteel.com"]

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:var(--h);font-family:'Inter';color:#fff;background:#0B1638;overflow:hidden;position:relative}}
.bg{{position:absolute;inset:0;background-size:cover;background-position:center}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,22,62,.78) 0%,rgba(10,22,62,.62) 55%,rgba(10,22,62,.3) 100%)}}
.pad{{position:absolute;left:72px;top:260px;width:860px}}
.tag{{display:inline-block;background:#fff;color:#0B1E5B;font-weight:800;font-size:32px;padding:12px 20px;border-radius:10px}}
h1{{font-weight:900;font-size:98px;line-height:1.02;letter-spacing:-3px;margin-top:30px}}
h2{{font-weight:900;font-size:78px;line-height:1.05;letter-spacing:-2px;margin-top:28px}}
p{{font-weight:600;font-size:44px;line-height:1.3;margin-top:26px;color:#EEF1FA}}
p b{{color:{Y}}}
.s{{font-size:34px;color:#C9D2EE;font-weight:500}}
.y{{color:{Y}}}
.card{{margin-top:38px;background:rgba(18,40,120,.78);border:2px solid rgba(140,165,255,.35);border-radius:26px;padding:20px 44px}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:30px;border-bottom:2px solid rgba(140,165,255,.3);font-size:50px;font-weight:800;line-height:1.7}}
.row span{{white-space:nowrap}} .row span:last-child{{color:{Y}}}
.row:last-child{{border-bottom:none}}
.li{{display:flex;gap:22px;margin-top:24px;font-size:42px;line-height:1.3;font-weight:600}}
.li b{{color:{Y};font-weight:900;min-width:48px}}
.cta{{margin-top:56px;display:inline-block;background:{Y};color:#0B1E5B;border-radius:20px;padding:28px 40px;font-size:72px;font-weight:900;letter-spacing:-2px}}
.wm{{position:absolute;left:72px;bottom:48px;font-size:30px;font-weight:700;line-height:1.35;color:rgba(255,255,255,.88);text-shadow:0 2px 6px rgba(0,0,0,.6)}}
"""

def pg(ph, inner, pos="center"):
    return f'<div class=bg style="background-image:url({IMG}/{ph});background-position:{pos}"></div><div class=sh></div><div class=pad>{inner}</div>'
def rows(r): return "<div class=card>" + "".join(f"<div class=row><span>{a}</span><span>{b}</span></div>" for a, b in r) + "</div>"
def lis(l): return "".join(f"<div class=li><b>{i}</b><span>{t}</span></div>" for i, t in enumerate(l, 1))
def cta(ph, q, sub): return pg(ph, f"<h2>{q}</h2><p>{sub}</p><div class=cta>Tulis di komen</div>")
def tag(t): return f"<span class=tag>{t}</span>"
COVER = "@COVER@"  # diganti label per platform

P = []
def post(date, time, net, slug, slides, text, tags, alt, title=None):
    assert tags.count("#") == 3, slug
    P.append(dict(date=date, time=time, net=net, slug=f"ba-{date}-{slug}", slides=slides, text=text, tags=tags, alt=alt, title=title))

def istilah(date, slug, topic, cover_t, sub, phs, pairs, tags, q="Dari 4 ini, mana yang <span class=y>baru kamu tahu?</span>"):
    s = [pg(phs[0], f"{tag(COVER)}<h1>{cover_t}</h1><p>{sub}</p>")]
    for i, (a, b, pa, pb) in enumerate(pairs, 1):
        s.append(pg(phs[i % len(phs)], f"{tag(f'ISTILAH {i}')}<h2><span class=y>{a}</span> vs <span class=y>{b}</span></h2><p><b>{a}</b> = {pa}</p><p><b>{b[0].upper()+b[1:]}</b> = {pb}</p>"))
    s.append(cta(phs[-1], q, " · ".join(f"{a} vs {b}" for a, b, *_ in pairs[:2]) + " · ..."))
    cap = f"{topic}:\n" + "\n".join(f"• {a} vs {b}: {pa} / {pb}" for a, b, pa, pb in pairs) + "\n\nDari 4 ini, mana yang baru kamu tahu? 👇"
    return s, cap

def tebak(phs, label, title, sub, qhead, opts, ans, ahead, table, note, use):
    return [pg(phs[0], f"{tag(COVER)}<h1>{title}</h1><p>{sub}</p>"),
            pg(phs[1], f"{tag(label)}<h2>{qhead}</h2>" + rows(opts) + "<p class=s>Jawabannya di slide berikut.</p>"),
            pg(phs[2], f"{tag('JAWABAN: ' + ans)}<h2>{ahead}</h2>" + rows(table) + f"<p class=s>{note}</p>"),
            pg(phs[0], f"{tag('GUNANYA')}<h2>{use[0]}</h2><p>{use[1]}</p>", "right center"),
            cta(phs[1], "Tadi kamu jawab <span class=y>A, B, atau C?</span>", "Jujur ya 😄")]

def kaprah(phs, title, sub, salah, fakta, cek, q, qsub):
    return [pg(phs[0], f"{tag(COVER)}<h1>{title}</h1><p>{sub}</p>"),
            pg(phs[1], f"{tag('SALAH KAPRAH')}<h2>{salah[0]}</h2><p>{salah[1]}</p>"),
            pg(phs[2], f"{tag('FAKTANYA')}<h2>{fakta[0]}</h2>{fakta[1]}"),
            pg(phs[0], f"{tag('CARA CEK')}<h2>{cek[0]}</h2><p>{cek[1]}</p>", "right center"),
            cta(phs[1], q, qsub)]

IGEND = " Cek stok & harga, hubungi nomor di bawah."

# ============ TIKTOK 10:00 ============
s, c = istilah("2026-12-14", "istilah-pengiriman", "Istilah pengiriman besi yang sering muncul",
    "Istilah kirim besi biar <span class=y>nggak salah paham</span>", "Biar barang sampai tanpa drama.", ["besibeton-gudang.jpg", "wf-2.jpg", "hollow-8.jpg"], [
    ("Engkel", "double", "truk ban belakang tunggal, muatan lebih kecil.", "truk ban belakang ganda, muat lebih banyak."),
    ("Muat lurus", "ditekuk", "besi 12 m dibawa lurus, perlu kendaraan panjang.", "besi dilipat biar muat kendaraan kecil."),
    ("Langsir", "bongkar di tempat", "barang dipindah lagi karena truk nggak bisa masuk gang.", "truk sampai depan lokasi, langsung diturunkan."),
    ("Kirim sekaligus", "bertahap", "semua datang sekali, lokasi harus muat.", "dikirim sesuai tahap kerja."),
], "")
post("2026-12-14", "10:00", "tt", "istilah-pengiriman", s, c, "#tokobesisidoarjo #besibetonsurabaya #bangunrumahsidoarjo", "Istilah pengiriman besi", "Istilah kirim besi biar nggak salah paham")

post("2026-12-15", "10:00", "tt", "kaprah-hollow-4x4", kaprah(["hollow-3.jpg", "hollow-6.jpg", "hollow-4.jpg"],
    "Hollow 4x4 itu <span class=y>bukan 4 inch</span>", "Satuannya beda, ukurannya beda jauh.",
    ("\"4x4 = <span class=y>4 inch</span>\"", "Banyak yang ngira satuannya sama kayak pipa."),
    ("Satuannya <span class=y>cm</span>", rows([("2x4", "20 × 40 mm"), ("4x4", "40 × 40 mm"), ("4x6", "40 × 60 mm")]) + "<p class=s>Tebal ditulis terpisah, misal 1,2 atau 1,6 mm.</p>"),
    ("Ukur <span class=y>sisi luarnya</span>", "Pakai meteran. Hollow 4x4 lebarnya sekitar 4 cm."),
    "Kamu dulu ngira <span class=y>4x4 itu apa?</span>", "Cm atau inch?"),
    "Hollow 4x4 itu bukan 4 inch.\nSatuannya cm: 4x4 = 40 × 40 mm. 2x4 = 20 × 40 mm, 4x6 = 40 × 60 mm.\nTebal ditulis terpisah, misal 1,2 atau 1,6 mm.\n\nKamu dulu ngira cm atau inch? 👇",
    "#hollowsidoarjo #tokobesisurabaya #pagarbesisidoarjo", "Ukuran hollow 4x4", "Hollow 4x4 itu bukan 4 inch")

s, c = istilah("2026-12-16", "istilah-pengerjaan", "Istilah pengerjaan besi yang sering muncul",
    "Istilah pengerjaan besi biar <span class=y>nggak bingung</span> pas pesan", "Tukang ngomong apa, kamu langsung ngerti.", ["wf-3.jpg", "unp.jpg", "plat-1.jpg"], [
    ("Bending", "roll", "besi ditekuk jadi sudut.", "besi dilengkungkan jadi busur atau lingkaran."),
    ("Bor", "pons", "dilubangi pakai mata bor berputar.", "dilubangi dengan ditekan mesin."),
    ("Potong lurus", "potong 45°", "ujung tegak lurus.", "ujung miring, buat sambungan sudut yang rapi."),
    ("Cat biasa", "powder coating", "cat cair dioles atau disemprot.", "cat bubuk dipanggang, hasilnya lebih rata."),
], "")
post("2026-12-16", "10:00", "tt", "istilah-pengerjaan", s, c, "#bengkellassidoarjo #platbesisurabaya #tokobesisidoarjo", "Istilah pengerjaan besi", "Istilah pengerjaan besi biar nggak bingung")

post("2026-12-17", "10:00", "tt", "tebak-berat-unp", tebak(["unp.jpg", "wf-2.jpg", "unp.jpg"], "TEBAK BERAT",
    "Tebak: UNP 100 <span class=y>1 batang</span> beratnya berapa?", "Panjang 12 m. Tebak dulu, baru geser.",
    "UNP <span class=y>100 × 50</span>, 12 m", [("A", "±50 kg"), ("B", "±112 kg"), ("C", "±200 kg")], "B",
    "Berat <span class=y>per batang 12 m</span>", [("UNP 75", "±83 kg"), ("UNP 100", "±112 kg"), ("UNP 125", "±161 kg"), ("UNP 150", "±223 kg")],
    "Berat teoritis, ukuran standar JIS.", ("Buat <span class=y>atur angkut</span>", "1 batang UNP 100 butuh minimal 2–3 orang buat angkat. Siapkan sebelum barang datang.")),
    "UNP 100 × 50, panjang 12 m, beratnya berapa?\nA. ±50 kg\nB. ±112 kg\nC. ±200 kg\n\nJawabannya di slide 3. Tadi kamu jawab apa? 👇",
    "#unpsurabaya #besiwfsidoarjo #kontraktorsidoarjo", "Tebak berat besi UNP 100", "Tebak: UNP 100 satu batang beratnya berapa?")

s, c = istilah("2026-12-18", "istilah-sama-aja", "Beda nama, barangnya sama",
    "Beda nama, <span class=y>barangnya sama</span>", "Biar nggak bingung kalau tukang pakai sebutan lain.", ["wf-2.jpg", "sikulubang-1.jpg", "besibeton-gudang.jpg"], [
    ("Lonjor", "batang", "sebutan 1 batang utuh.", "sama aja, beda sebutan."),
    ("Besi L", "siku", "penampangnya huruf L.", "nama yang sama di nota."),
    ("Sengkang", "begel", "besi yang melingkari tulangan utama.", "sebutan tukang untuk barang yang sama."),
    ("Bendrat", "kawat ikat", "kawat buat ngiket besi beton.", "nama lainnya."),
], "", q="Di daerahmu <span class=y>nyebutnya apa?</span>")
c = c.replace("Dari 4 ini, mana yang baru kamu tahu?", "Di daerahmu nyebutnya apa?")
post("2026-12-18", "10:00", "tt", "istilah-sama-aja", s, c, "#tokobesisurabaya #besibetonsidoarjo #bangunrumahsurabaya", "Beda nama barang sama", "Beda nama, barangnya sama")

post("2026-12-19", "10:00", "tt", "kaprah-diameter-berat", kaprah(["besibeton-gudang.jpg", "besibeton-gudang.jpg", "besibeton-gudang.jpg"],
    "Besi 16 itu <span class=y>bukan 2× lebih berat</span> dari besi 8", "Diameter 2×, beratnya 4×.",
    ("\"Diameter 2× = <span class=y>berat 2×</span>\"", "Kelihatannya masuk akal, tapi salah."),
    ("Beratnya <span class=y>4×</span>", rows([("Besi 8 / 12 m", "±4,7 kg"), ("Besi 16 / 12 m", "±19 kg")]) + "<p class=s>Berat ikut luas penampang, bukan diameter.</p>"),
    ("Hitung <span class=y>cepat</span>", "Berat per meter ≈ diameter² × 0,00617. Besi 16: 16 × 16 × 0,00617 ≈ 1,58 kg/m."),
    "Kamu dulu ngira <span class=y>2× atau 4×?</span>", "Jujur ya 😄"),
    "Besi 16 itu bukan 2× lebih berat dari besi 8. Beratnya 4×.\nBesi 8 full 12 m ±4,7 kg, besi 16 full 12 m ±19 kg.\nBerat ikut luas penampang: diameter² × 0,00617 kg/m.\n\nKamu dulu ngira 2× atau 4×? 👇",
    "#besibetonsnisidoarjo #hargabesisurabaya #tokobesisidoarjo", "Berat besi beton per diameter", "Besi 16 bukan 2x lebih berat dari besi 8")

s, c = istilah("2026-12-20", "istilah-proyek", "Istilah proyek yang sering muncul pas belanja",
    "Istilah proyek biar <span class=y>nggak bingung</span> pas belanja", "Dari RAB sampai mandor.", ["wf-1.jpg", "besibeton-gudang.jpg", "hollow-2.jpg"], [
    ("RAB", "nota", "rencana anggaran biaya sebelum kerja.", "bukti beli barang."),
    ("Borongan", "harian", "tukang dibayar per pekerjaan.", "tukang dibayar per hari."),
    ("Volume gambar", "kebutuhan beli", "hitungan dari gambar kerja.", "ditambah lebihan potong dan sambungan."),
    ("Mandor", "tukang", "yang ngatur pekerja.", "yang mengerjakan."),
], "")
post("2026-12-20", "10:00", "tt", "istilah-proyek", s, c, "#kontraktorsidoarjo #renovasirumahsurabaya #tokobesisidoarjo", "Istilah proyek bangun rumah", "Istilah proyek biar nggak bingung pas belanja")

# ============ TIKTOK 18:30 ============
def tt_tebak(date, slug, phs, title, sub, qhead, opts, ahead, table, note, use, cap, tags, alt):
    post(date, "18:30", "tt", slug, tebak(phs, "TEBAK DULU", title, sub, qhead, opts, "B", ahead, table, note, use),
         cap + "\n\nJawabannya di slide 3. Tadi kamu jawab apa? 👇", tags, alt, title.replace("<span class=y>", "").replace("</span>", ""))

tt_tebak("2026-12-14", "tebak-berat-cnp", ["wf-3.jpg", "wf-1.jpg", "wf-3.jpg"], "Tebak: CNP 125 <span class=y>1 batang</span> beratnya berapa?", "Tebal 2,3 mm, panjang 6 m.",
    "CNP <span class=y>125 × 50 × 20</span>", [("A", "±15 kg"), ("B", "±27 kg"), ("C", "±45 kg")], "Berat <span class=y>per batang 6 m</span>",
    [("CNP 100", "±24,4 kg"), ("CNP 125", "±27,1 kg"), ("CNP 150", "±29,8 kg")], "Tebal 2,3 mm, berat teoritis.",
    ("Buat <span class=y>cek tebal</span>", "Timbang 1 batang. Jauh lebih ringan dari tabel, kemungkinan lebih tipis."),
    "CNP 125 × 50 × 20 tebal 2,3 mm, panjang 6 m. Beratnya berapa?\nA. ±15 kg\nB. ±27 kg\nC. ±45 kg", "#cnpsidoarjo #rangkaatapsurabaya #tokobesisidoarjo", "Tebak berat CNP 125")
tt_tebak("2026-12-15", "tebak-berat-wf", ["wf-1.jpg", "wf-2.jpg", "wf-3.jpg"], "Tebak: WF 200 <span class=y>1 batang</span> beratnya berapa?", "Panjang 12 m. Tebak dulu, baru geser.",
    "WF <span class=y>200 × 100</span>, 12 m", [("A", "±80 kg"), ("B", "±256 kg"), ("C", "±500 kg")], "Berat <span class=y>per batang 12 m</span>",
    [("WF 150 × 75", "±168 kg"), ("WF 200 × 100", "±256 kg"), ("WF 250 × 125", "±355 kg")], "Berat teoritis, ukuran standar JIS.",
    ("Buat <span class=y>atur angkut</span>", "WF 200 nggak bisa diangkat orang. Siapkan crane atau alat angkat."),
    "WF 200 × 100, panjang 12 m, beratnya berapa?\nA. ±80 kg\nB. ±256 kg\nC. ±500 kg", "#besiwfsidoarjo #besiwfsurabaya #kontraktorsidoarjo", "Tebak berat besi WF 200")
post("2026-12-16", "18:30", "tt", "kaprah-tebal-bordes", kaprah(["plat-1.jpg", "plat-galvanis.jpg", "plat-1.jpg"],
    "Tebal plat bordes <span class=y>bukan diukur di motifnya</span>", "Salah ukur, salah pesan.",
    ("\"Ukur tebal <span class=y>sampai motif timbul</span>\"", "Hasilnya kelihatan lebih tebal dari aslinya."),
    ("Tebal = <span class=y>plat dasarnya</span>", "<p>Motif timbul nggak dihitung. Plat bordes 3 mm artinya plat dasarnya 3 mm.</p>"),
    ("Ukur di <span class=y>bagian rata</span>", "Pakai jangka sorong di sela motif, bukan di atas motifnya."),
    "Kamu biasanya <span class=y>ukur di mana?</span>", "Di motif atau di bagian rata?"),
    "Tebal plat bordes itu tebal plat dasarnya, motif timbul nggak dihitung.\nUkur pakai jangka sorong di bagian rata, bukan di atas motif.\n\nKamu biasanya ukur di mana? 👇",
    "#platbordessidoarjo #platbesisurabaya #tokobesisidoarjo", "Cara ukur tebal plat bordes", "Tebal plat bordes bukan diukur di motifnya")
tt_tebak("2026-12-17", "tebak-berat-wiremesh", ["besibeton-gudang.jpg", "besibeton-gudang.jpg", "besibeton-gudang.jpg"], "Tebak: wiremesh M8 <span class=y>1 lembar</span> beratnya berapa?", "Ukuran 2,1 × 5,4 m, jarak 15 cm.",
    "Wiremesh <span class=y>M8</span>", [("A", "±25 kg"), ("B", "±63 kg"), ("C", "±120 kg")], "Berat <span class=y>per lembar</span>",
    [("M6", "±35 kg"), ("M8", "±63 kg"), ("M10", "±98 kg")], "Lembar 2,1 × 5,4 m, jarak 15 × 15 cm, berat teoritis.",
    ("Buat <span class=y>atur angkut</span>", "1 lembar M8 berat dan lebar. Angkat minimal 2 orang."),
    "Wiremesh M8 ukuran 2,1 × 5,4 m, jarak 15 cm. Beratnya berapa?\nA. ±25 kg\nB. ±63 kg\nC. ±120 kg", "#wiremeshsidoarjo #besibetonsurabaya #tokobesisidoarjo", "Tebak berat wiremesh M8")
post("2026-12-18", "18:30", "tt", "kaprah-wiremesh-lembar", kaprah(["besibeton-gudang.jpg", "kawatram-3.jpg", "besibeton-gudang.jpg"],
    "Wiremesh itu <span class=y>bukan dijual per meter</span>", "Hitungannya per lembar.",
    ("\"Beli wiremesh <span class=y>per meter</span>\"", "Padahal satuannya lembar."),
    ("Umumnya <span class=y>per lembar</span>", rows([("Ukuran", "2,1 × 5,4 m"), ("Luas", "±11,3 m²")]) + "<p class=s>Ada juga yang gulungan, tanya dulu ukurannya.</p>"),
    ("Hitung <span class=y>luas lantai</span>", "Luas lantai ÷ 11,3, lalu tambah buat overlap sambungan."),
    "Kamu dulu ngira <span class=y>per meter?</span>", "Jujur ya 😄"),
    "Wiremesh umumnya dijual per lembar, bukan per meter.\nUkuran umum 2,1 × 5,4 m (±11,3 m²). Ada juga gulungan.\nHitung: luas lantai ÷ 11,3, tambah buat overlap.\n\nKamu dulu ngira per meter? 👇",
    "#wiremeshsidoarjo #bangunrumahsidoarjo #tokobesisurabaya", "Satuan beli wiremesh", "Wiremesh bukan dijual per meter")
tt_tebak("2026-12-19", "tebak-berat-hollow-4x8", ["hollow-7.jpg", "hollow-5.jpg", "hollow-9.jpg"], "Tebak: hollow 4x8 <span class=y>1 batang</span> beratnya berapa?", "Tebal 1,6 mm, panjang 6 m.",
    "Hollow <span class=y>4x8 tebal 1,6</span>", [("A", "±9 kg"), ("B", "±17,6 kg"), ("C", "±30 kg")], "Berat <span class=y>per batang 6 m</span>",
    [("Tebal 1,2", "±13,3 kg"), ("Tebal 1,6", "±17,6 kg"), ("Tebal 2,0", "±21,9 kg")], "Hollow 40 × 80 mm, berat teoritis.",
    ("Buat <span class=y>cek tebal</span>", "Timbang 1 batang. Jauh lebih ringan dari tabel, kemungkinan lebih tipis."),
    "Hollow 4x8 tebal 1,6 mm, panjang 6 m. Beratnya berapa?\nA. ±9 kg\nB. ±17,6 kg\nC. ±30 kg", "#hollowsurabaya #kanopisidoarjo #tokobesisidoarjo", "Tebak berat hollow 4x8")
tt_tebak("2026-12-20", "tebak-berat-plat-strip", ["plat-1.jpg", "plat-galvanis.jpg", "plat-1.jpg"], "Tebak: plat strip <span class=y>1 batang</span> beratnya berapa?", "Ukuran 50 × 5 mm, panjang 6 m.",
    "Plat strip <span class=y>50 × 5</span>", [("A", "±5 kg"), ("B", "±11,8 kg"), ("C", "±25 kg")], "Berat <span class=y>per batang 6 m</span>",
    [("25 × 3", "±3,5 kg"), ("40 × 4", "±7,5 kg"), ("50 × 5", "±11,8 kg")], "Berat teoritis.",
    ("Buat <span class=y>hitung belanja</span>", "Banyak toko jual plat strip per kg. Tahu beratnya, tahu kira-kira biayanya."),
    "Plat strip 50 × 5 mm, panjang 6 m. Beratnya berapa?\nA. ±5 kg\nB. ±11,8 kg\nC. ±25 kg", "#platbesisidoarjo #bengkellassurabaya #tokobesisidoarjo", "Tebak berat plat strip")

# ============ IG + FB 10:00 ============
def ig(date, slug, label, slides, text, tags, alt):
    post(date, "10:00", "ig", slug, [x.replace(COVER, label) for x in slides], text + IGEND, tags, alt)

ig("2026-12-14", "ig-hitung-pagar", "PANDUAN HITUNG", [
    pg("hollow-2.jpg", f"{tag('PANDUAN HITUNG')}<h1>Pagar 3 m butuh <span class=y>berapa batang hollow?</span></h1><p>Contoh hitungan biar nggak kurang atau sisa banyak.</p>"),
    pg("hollow-6.jpg", f"{tag('CONTOH')}<h2>Pagarnya <span class=y>seperti ini</span></h2>" + rows([("Panjang", "3 m"), ("Tinggi", "1,5 m"), ("Jarak jeruji", "12 cm")])),
    pg("hollow-8.jpg", f"{tag('HITUNG')}<h2>Jumlah <span class=y>per bagian</span></h2>" + rows([("25 jeruji × 1,5 m", "37,5 m"), ("Rangka atas-bawah", "6 m"), ("Rangka samping", "3 m"), ("Total", "46,5 m")])),
    pg("hollow-1.jpg", f"{tag('HASILNYA')}<h2>±8 batang, <span class=y>beli 9</span></h2><p>46,5 m ÷ 6 m = 7,75 batang. Tambah 1 buat sisa potong.</p><p class=s>Contoh hitungan. Desain akhir ikuti tukangmu.</p>"),
    cta("hollow-2.jpg", "Pagarmu <span class=y>berapa meter?</span>", "Tulis panjang dan tingginya"),
], "Pagar 3 m butuh berapa batang hollow?\n\nContoh: panjang 3 m, tinggi 1,5 m, jarak jeruji 12 cm.\n25 jeruji × 1,5 m = 37,5 m\nRangka atas-bawah = 6 m\nRangka samping = 3 m\nTotal 46,5 m ÷ 6 m = ±8 batang. Beli 9 untuk sisa potong.\n\nPagarmu berapa meter?",
   "#pagarbesisidoarjo #hollowsurabaya #tokobesisidoarjo", "Cara hitung kebutuhan hollow untuk pagar")

ig("2026-12-15", "ig-ketuker-plat", "SERING KETUKER", [
    pg("plat-1.jpg", f"{tag('SERING KETUKER')}<h1>Plat strip, bordes, galvanis: <span class=y>beda apa?</span></h1><p>Sama-sama plat, fungsinya beda.</p>"),
    pg("plat-galvanis.jpg", f"{tag('1. PLAT STRIP')}<h2>Plat <span class=y>panjang dan sempit</span></h2><p>Lebar kecil, misal 50 mm. Buat penguat, dudukan, dan pagar.</p>"),
    pg("plat-1.jpg", f"{tag('2. PLAT BORDES')}<h2>Lembaran <span class=y>bermotif timbul</span></h2><p>Anti licin. Buat lantai, anak tangga, dan penutup saluran.</p>", "left center"),
    pg("plat-galvanis.jpg", f"{tag('3. PLAT GALVANIS')}<h2>Lembaran tipis <span class=y>berlapis seng</span></h2><p>Lebih tahan karat. Buat talang, penutup, dan saluran.</p>", "right center"),
    pg("plat-1.jpg", f"{tag('RINGKASNYA')}<h2>Pilih dari <span class=y>fungsinya</span></h2>" + rows([("Penguat", "Plat strip"), ("Lantai, tangga", "Plat bordes"), ("Talang", "Plat galvanis")])),
    cta("plat-galvanis.jpg", "Kamu lagi butuh <span class=y>plat yang mana?</span>", "Strip, bordes, atau galvanis?"),
], "Plat strip, plat bordes, plat galvanis sering ketuker.\n\nPlat strip: panjang dan sempit, buat penguat, dudukan, pagar.\nPlat bordes: lembaran bermotif timbul, anti licin, buat lantai dan anak tangga.\nPlat galvanis: lembaran tipis berlapis seng, buat talang dan penutup.\n\nKamu lagi butuh plat yang mana?",
   "#platbesisidoarjo #platbordessurabaya #tokobesisidoarjo", "Perbedaan plat strip, plat bordes, plat galvanis")

ig("2026-12-16", "ig-tebak-wf", "TEBAK BERAT", [x.replace(COVER, "TEBAK BERAT") for x in tebak(["wf-2.jpg", "wf-1.jpg", "wf-3.jpg"], "TEBAK BERAT",
    "WF 150 <span class=y>1 batang</span> beratnya berapa?", "Panjang 12 m. Tebak dulu, baru geser.",
    "WF <span class=y>150 × 75</span>, 12 m", [("A", "±70 kg"), ("B", "±168 kg"), ("C", "±350 kg")], "B",
    "Berat <span class=y>per batang 12 m</span>", [("WF 150 × 75", "±168 kg"), ("WF 200 × 100", "±256 kg"), ("WF 250 × 125", "±355 kg")],
    "Berat teoritis, ukuran standar JIS.", ("Buat <span class=y>atur angkut</span>", "Satu batang WF 150 sudah butuh alat angkat. Siapkan sebelum barang datang."))],
   "WF 150 × 75, panjang 12 m. Beratnya berapa?\n\nA. ±70 kg\nB. ±168 kg\nC. ±350 kg\n\nJawabannya B. Berat teoritis per batang 12 m:\nWF 150 × 75: ±168 kg\nWF 200 × 100: ±256 kg\nWF 250 × 125: ±355 kg\n\nKamu tadi jawab apa?",
   "#besiwfsidoarjo #besiwfsurabaya #kontraktorsidoarjo", "Tebak berat besi WF 150")

ig("2026-12-17", "ig-kaprah-hollow", "SALAH KAPRAH", [x.replace(COVER, "SALAH KAPRAH") for x in kaprah(["hollow-4.jpg", "hollow-3.jpg", "hollow-6.jpg"],
    "Hollow 4x4 itu <span class=y>bukan 4 inch</span>", "Satuannya beda, ukurannya beda jauh.",
    ("\"4x4 = <span class=y>4 inch</span>\"", "Banyak yang ngira satuannya sama kayak pipa."),
    ("Satuannya <span class=y>cm</span>", rows([("2x4", "20 × 40 mm"), ("4x4", "40 × 40 mm"), ("4x6", "40 × 60 mm")]) + "<p class=s>Tebal ditulis terpisah, misal 1,2 atau 1,6 mm.</p>"),
    ("Ukur <span class=y>sisi luarnya</span>", "Pakai meteran. Hollow 4x4 lebarnya sekitar 4 cm."),
    "Kamu dulu ngira <span class=y>4x4 itu apa?</span>", "Cm atau inch?")],
   "Hollow 4x4 itu bukan 4 inch.\n\nSatuannya cm:\n2x4 = 20 × 40 mm\n4x4 = 40 × 40 mm\n4x6 = 40 × 60 mm\nTebal ditulis terpisah, misal 1,2 atau 1,6 mm.\n\nKamu dulu ngira cm atau inch?",
   "#hollowsidoarjo #pagarbesisurabaya #tokobesisidoarjo", "Ukuran hollow 4x4 dalam cm")

ig("2026-12-18", "ig-cek-hollow", "PANDUAN CEK", [
    pg("hollow-5.jpg", f"{tag('PANDUAN CEK')}<h1>Cek hollow <span class=y>sebelum dibawa pulang</span></h1><p>5 hal, nggak sampai 5 menit.</p>"),
    pg("hollow-9.jpg", f"{tag('1–2')}<h2>Tebal & <span class=y>lurusnya</span></h2>" + lis(["Ukur tebal pakai jangka sorong", "Bidik dari ujung, pastikan nggak bengkok"])),
    pg("hollow-8.jpg", f"{tag('3–4')}<h2>Jahitan & <span class=y>karatnya</span></h2>" + lis(["Jahitan las nggak retak atau terbuka", "Karat tipis masih aman, keropos jangan"])),
    pg("hollow-3.jpg", f"{tag('5')}<h2>Timbang <span class=y>kalau ragu</span></h2><p>Hollow 4x4 tebal 1,6 mm, 6 m beratnya ±11,6 kg. Jauh lebih ringan, kemungkinan lebih tipis.</p>"),
    cta("hollow-5.jpg", "Yang paling sering <span class=y>kamu cek?</span>", "Tebal, lurus, atau karat?"),
], "Cek hollow sebelum dibawa pulang:\n1. Ukur tebal pakai jangka sorong\n2. Bidik dari ujung, pastikan lurus\n3. Jahitan las nggak retak\n4. Karat tipis aman, keropos jangan\n5. Timbang kalau ragu (4x4 tebal 1,6 = ±11,6 kg per 6 m)\n\nYang paling sering kamu cek?",
   "#hollowsurabaya #renovasirumahsidoarjo #tokobesisidoarjo", "Cara cek kualitas hollow")

ig("2026-12-19", "ig-tebak-lembar-wiremesh", "TEBAK JUMLAH", [
    pg("besibeton-gudang.jpg", f"{tag('TEBAK JUMLAH')}<h1>Lantai 6 × 9 m butuh <span class=y>berapa lembar wiremesh?</span></h1><p>Tebak dulu, baru geser.</p>"),
    pg("besibeton-gudang.jpg", f"{tag('TEBAK JUMLAH')}<h2>Pilih satu</h2>" + rows([("A", "±3 lembar"), ("B", "±6 lembar"), ("C", "±10 lembar")]) + "<p class=s>Jawabannya di slide berikut.</p>", "right center"),
    pg("besibeton-gudang.jpg", f"{tag('JAWABAN: B')}<h2>Cara <span class=y>hitungnya</span></h2>" + rows([("Luas lantai", "54 m²"), ("1 lembar", "±11,3 m²"), ("54 ÷ 11,3", "±4,8"), ("+ overlap", "±6 lembar")]), "left center"),
    pg("besibeton-gudang.jpg", f"{tag('CATATAN')}<h2>Jangan lupa <span class=y>overlap</span></h2><p>Sambungan antar lembar harus tumpang tindih. Panjang overlap ikuti gambar kerja.</p>"),
    cta("besibeton-gudang.jpg", "Tadi kamu jawab <span class=y>A, B, atau C?</span>", "Jujur ya 😄"),
], "Lantai 6 × 9 m butuh berapa lembar wiremesh?\n\nA. ±3 lembar\nB. ±6 lembar\nC. ±10 lembar\n\nJawabannya B. Luas 54 m² ÷ 11,3 m² per lembar (2,1 × 5,4 m) = ±4,8, ditambah overlap sambungan jadi ±6 lembar. Panjang overlap ikuti gambar kerja.\n\nKamu tadi jawab apa?",
   "#wiremeshsidoarjo #bangunrumahsurabaya #tokobesisidoarjo", "Cara hitung kebutuhan wiremesh lantai")

s, _ = istilah("2026-12-20", "x", "", "Beda nama, <span class=y>barangnya sama</span>", "Biar nggak bingung kalau tukang pakai sebutan lain.", ["wf-2.jpg", "sikulubang-2.jpg", "hollow-1.jpg"], [
    ("Lonjor", "batang", "sebutan 1 batang utuh.", "sama aja, beda sebutan."),
    ("Besi L", "siku", "penampangnya huruf L.", "nama yang sama di nota."),
    ("Sengkang", "begel", "besi yang melingkari tulangan utama.", "sebutan tukang untuk barang yang sama."),
    ("Bendrat", "kawat ikat", "kawat buat ngiket besi beton.", "nama lainnya."),
], "", q="Di daerahmu <span class=y>nyebutnya apa?</span>")
ig("2026-12-20", "ig-beda-nama", "BEDA NAMA", [x.replace("ISTILAH ", "NAMA ") for x in s],
   "Beda nama, barangnya sama.\n\nLonjor = batang.\nBesi L = siku.\nSengkang = begel.\nBendrat = kawat ikat.\n\nDi daerahmu nyebutnya apa?",
   "#tokobesisurabaya #besibetonsidoarjo #bangunrumahsurabaya", "Nama lain barang besi")

if __name__ == "__main__":
    out = []
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pages = {h: b.new_page(viewport={"width": 1080, "height": h}) for h in (1440, 1350)}
        for k, p in enumerate(sorted(P, key=lambda x: (x["date"], x["time"], x["net"]))):
            h, pre = (1440, "tt") if p["net"] == "tt" else (1350, "ig")
            wm = WM[k % len(WM)]
            d = REPO / p["slug"]; d.mkdir(exist_ok=True)
            for i, body in enumerate(p["slides"], 1):
                body = body.replace(COVER, "TOKO BESI BINTANG ABADI")
                f = T / "_t.html"; f.write_text(f"<html><head><style>{CSS}</style></head><body style='--h:{h}px'>{body}<div class=wm>{wm}</div></body></html>")
                pages[h].goto(f"file://{f}"); pages[h].wait_for_timeout(120)
                pages[h].screenshot(path=str(d / f"{pre}-{i}.jpg"), type="jpeg", quality=92)
            out.append(dict(date=p["date"], time=p["time"], net=p["net"], slug=p["slug"], n=len(p["slides"]), pre=pre,
                            text=p["text"] + ADDR + p["tags"], alt=p["alt"], title=p["title"]))
        b.close()
    (T / "_t.html").unlink(missing_ok=True)
    json.dump(out, open(T / "week7.json", "w"), ensure_ascii=False, indent=1)
    print("ok", len(out))
