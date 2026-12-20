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

def ig(date, slug, label, slides, text, tags, kw):
    post(date, "10:00", "ig", slug, [x.replace(COVER, label) for x in slides], text + W.IGEND, tags, kw)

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
    prev = "x"  # post terakhir 27 Des 18:30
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
                f = T / "_hap.html"; f.write_text(f"<html><head><style>{W.CSS}{V.CSS}body{{--solid:#0B1638}}</style></head><body style='--h:{h}px'>{body}<div class=wm>{wm}</div></body></html>")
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
                f = T / "_hap.html"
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
    (T / "_hap.html").unlink(missing_ok=True)
    json.dump(out, open(T / "hap.json", "w"), ensure_ascii=False, indent=1)
    for o in out["ba"]: print(o["date"], o["time"], o["net"], o["n"], o["cover"], o["text"].split("\n")[0][:60], "|", o["text"].split("\n")[-1])
    for o in out["srj"]: print(o["date"], o["n"], o["cover"], o["text"].split("\n")[0][:60], "|", o["text"].split("\n")[-1])
