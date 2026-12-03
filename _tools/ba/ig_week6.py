"""IG/FB 7-13 Des: ganti format (tebak, salah kaprah, panduan, sering ketuker) + foto baru dari Nana."""
import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).parent.resolve()
REPO = pathlib.Path("/home/claude/msr-carousel")
IMG = f"file://{ROOT}/img"
Y = "#FFC72C"
A = "\n\n📍Toko Besi Bintang Abadi Sidoarjo\nRaya Taman no 33 Sidoarjo\n082231681762 / 081938889094\n\n"

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;font-family:'Inter';color:#fff;background:#0B1638;overflow:hidden;position:relative}}
.bg{{position:absolute;inset:0;background-size:cover;background-position:center}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,22,62,.78) 0%,rgba(10,22,62,.62) 55%,rgba(10,22,62,.3) 100%)}}
.pad{{position:absolute;left:72px;top:260px;width:860px}}
.tag{{display:inline-block;background:#fff;color:#0B1E5B;font-weight:800;font-size:32px;padding:12px 20px;border-radius:10px;letter-spacing:.3px}}
h1{{font-weight:900;font-size:100px;line-height:1.02;letter-spacing:-3px;margin-top:30px}}
h2{{font-weight:900;font-size:80px;line-height:1.05;letter-spacing:-2px;margin-top:28px}}
p{{font-weight:600;font-size:44px;line-height:1.3;margin-top:28px;color:#EEF1FA}}
.s{{font-size:36px;color:#C9D2EE;font-weight:500}}
.y{{color:{Y}}}
.card{{margin-top:40px;background:rgba(18,40,120,.78);border:2px solid rgba(140,165,255,.35);border-radius:26px;padding:22px 46px}}
.row{{display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid rgba(140,165,255,.3);font-size:54px;font-weight:800;line-height:1.7}}
.row:last-child{{border-bottom:none}}
.row span{{white-space:nowrap}} .row span:last-child{{color:{Y}}}
.li{{display:flex;gap:22px;margin-top:26px;font-size:44px;line-height:1.3;font-weight:600}}
.li b{{color:{Y};font-weight:900;min-width:48px}}
.ph{{margin-top:36px;height:330px;border-radius:24px;background-size:cover;background-position:center;border:3px solid rgba(255,255,255,.25)}}
.cta{{margin-top:56px;display:inline-block;background:{Y};color:#0B1E5B;border-radius:20px;padding:28px 40px;font-size:72px;font-weight:900;letter-spacing:-2px}}
"""

def page(ph, inner, pos="center"):
    return f'<div class=bg style="background-image:url({IMG}/{ph});background-position:{pos}"></div><div class=sh></div><div class=pad>{inner}</div>'

def rows(r): return "<div class=card>" + "".join(f"<div class=row><span>{a}</span><span>{b}</span></div>" for a, b in r) + "</div>"
def lis(l): return "".join(f"<div class=li><b>{i}</b><span>{t}</span></div>" for i, t in enumerate(l, 1))
def thumb(ph, pos="center"): return f"<div class=ph style='background-image:url({IMG}/{ph});background-position:{pos}'></div>"
def cta(ph, q, sub): return page(ph, f"<h2>{q}</h2><p>{sub}</p><div class=cta>Tulis di komen</div>")

P = []
def add(date, slug, label, slides, cap, tags):
    assert tags.count("#") == 3
    P.append(dict(date=date, slug=f"ba-{date}-{slug}", label=label, slides=slides,
                  text=cap + " Cek stok & harga, hubungi nomor di bawah." + A + tags))

# 7 Des — TEBAK BERAT hollow
L = "TEBAK BERAT"
add("2026-12-07", "ig-tebak-hollow", L, [
    page("699441a3-image.jpg", f"<span class=tag>{L}</span><h1>Hollow 4x4 <span class=y>1 batang</span> beratnya berapa?</h1><p>Tebal 1,6 mm, panjang 6 m. Tebak dulu, baru geser.</p>"),
    page("0b3319c7-image.jpg", f"<span class=tag>{L}</span><h2>Pilih satu</h2>" + rows([("A", "±6 kg"), ("B", "±11,6 kg"), ("C", "±20 kg")]) + "<p class=s>Jawabannya di slide berikut.</p>"),
    page("a220dddd-image.jpg", f"<span class=tag>JAWABAN: B</span><h2>Berat <span class=y>per batang 6 m</span></h2>" + rows([("Tebal 1,2", "±8,8 kg"), ("Tebal 1,6", "±11,6 kg"), ("Tebal 2,0", "±14,3 kg")]) + "<p class=s>Hollow 4x4, berat teoritis.</p>"),
    page("40dabece-image.jpg", f"<span class=tag>GUNANYA</span><h2>Buat <span class=y>cek tebal</span> hollow</h2><p>Timbang 1 batang. Kalau jauh di bawah angka tadi, kemungkinan lebih tipis dari yang disebut.</p>"),
    cta("7b22582c-image.jpg", "Tadi kamu jawab <span class=y>A, B, atau C?</span>", "Jujur ya 😄"),
], "Hollow 4x4 tebal 1,6 mm, panjang 6 m. Beratnya berapa?\n\nA. ±6 kg\nB. ±11,6 kg\nC. ±20 kg\n\nJawabannya B. Berat teoritis per batang 6 m:\nTebal 1,2: ±8,8 kg\nTebal 1,6: ±11,6 kg\nTebal 2,0: ±14,3 kg\n\nTimbang 1 batang untuk cek tebalnya. Kamu tadi jawab apa?",
    "#hollowsidoarjo #tokobesisurabaya #pagarbesisidoarjo")

# 9 Des — SALAH KAPRAH plat 4x8
L = "SALAH KAPRAH"
add("2026-12-09", "ig-kaprah-plat", L, [
    page("d4cee65e-image.jpg", f"<span class=tag>{L}</span><h1>Plat 4x8 itu <span class=y>bukan 4 × 8 meter</span></h1><p>Satuannya beda, ukurannya jauh beda.</p>"),
    page("484eeaaa-image.jpg", f"<span class=tag>{L}</span><h2>\"Plat 4x8 = <span class=y>4 × 8 m</span>\"</h2><p>Banyak yang ngira lembarannya segede itu.</p>"),
    page("d4cee65e-image.jpg", f"<span class=tag>FAKTANYA</span><h2>Satuannya <span class=y>kaki</span></h2>" + rows([("4 kaki", "±1,22 m"), ("8 kaki", "±2,44 m")]) + "<p>Yang beda-beda itu tebalnya. Selalu sebut tebal pas pesan.</p>", "left center"),
    page("484eeaaa-image.jpg", f"<span class=tag>CARA CEK</span><h2>Ukur <span class=y>lebarnya</span></h2><p>Lebar lembaran sekitar 122 cm. Itu 4 kaki.</p>"),
    cta("d4cee65e-image.jpg", "Kamu dulu ngira <span class=y>4x8 itu apa?</span>", "Meter atau kaki?"),
], "Plat 4x8 itu bukan 4 × 8 meter.\n\nSatuannya kaki: 4 × 8 kaki = ±1,22 × 2,44 m.\nYang membedakan harga adalah tebalnya, jadi selalu sebut tebal saat pesan.\n\nKamu dulu ngira meter atau kaki?",
    "#platbesisidoarjo #tokobesisurabaya #platbordessurabaya")

# 11 Des — TEBAK JUMLAH besi 10 per ton
L = "TEBAK JUMLAH"
add("2026-12-11", "ig-tebak-per-ton", L, [
    page("89f07936-image.jpg", f"<span class=tag>{L}</span><h1><span class=y>1 ton</span> besi 10 isinya berapa batang?</h1><p>Besi full, panjang 12 m. Tebak dulu, baru geser.</p>"),
    page("89f07936-image.jpg", f"<span class=tag>{L}</span><h2>Pilih satu</h2>" + rows([("A", "±50 batang"), ("B", "±135 batang"), ("C", "±300 batang")]) + "<p class=s>Jawabannya di slide berikut.</p>", "right center"),
    page("89f07936-image.jpg", f"<span class=tag>JAWABAN: B</span><h2>Jumlah <span class=y>per ton</span></h2>" + rows([("8 mm", "±211 btg"), ("10 mm", "±135 btg"), ("12 mm", "±94 btg"), ("16 mm", "±53 btg")]) + "<p class=s>Besi full 12 m, berat teoritis.</p>", "left center"),
    page("89f07936-image.jpg", f"<span class=tag>GUNANYA</span><h2>Buat <span class=y>cocokkan kiriman</span></h2><p>Beli per ton? Hitung jumlah batangnya saat barang datang.</p>"),
    cta("89f07936-image.jpg", "Tadi kamu jawab <span class=y>A, B, atau C?</span>", "Jujur ya 😄"),
], "1 ton besi beton 10 mm full isinya berapa batang?\n\nA. ±50 batang\nB. ±135 batang\nC. ±300 batang\n\nJawabannya B. Jumlah teoritis per ton (besi full 12 m):\n8 mm: ±211 batang\n10 mm: ±135 batang\n12 mm: ±94 batang\n16 mm: ±53 batang\n\nBeli per ton? Cocokkan jumlah batangnya saat barang datang. Kamu tadi jawab apa?",
    "#besibetonsnisidoarjo #hargabesisurabaya #tokobesisidoarjo")

# 12 Des — PANDUAN siku lubang
L = "PANDUAN SIKU LUBANG"
add("2026-12-12", "ig-panduan-siku-lubang", L, [
    page("6a23dc55-image.jpg", f"<span class=tag>{L}</span><h1>Siku lubang: <span class=y>rak tanpa las</span></h1><p>Yang perlu kamu tahu sebelum beli.</p>"),
    page("15b0d9b7-image.jpg", f"<span class=tag>APA ITU</span><h2>Siku yang <span class=y>sudah berlubang</span></h2><p>Lubangnya buat baut. Tinggal potong, pasang baut-mur, jadi rangka.</p>" + thumb("504904c2-image.jpg")),
    page("504904c2-image.jpg", f"<span class=tag>BIASA DIPAKAI</span><h2>Buat <span class=y>apa aja?</span></h2>" + lis(["Rak gudang dan stok barang", "Rak arsip dan rak buku", "Rak display toko"])),
    page("15b0d9b7-image.jpg", f"<span class=tag>SEBELUM BELI</span><h2>Cek <span class=y>3 hal ini</span></h2>" + lis(["Ukuran sisi, misal 40x40", "Tebal plat, makin tebal makin kuat", "Berat barang yang mau ditaruh"])),
    page("6a23dc55-image.jpg", f"<span class=tag>CATATAN</span><h2>Beban berat? <span class=y>Pakai siku biasa</span></h2><p>Siku lubang cocok buat beban ringan sampai sedang. Buat beban berat, rangka siku biasa yang dilas lebih aman.</p>"),
    cta("504904c2-image.jpg", "Rakmu buat <span class=y>apa?</span>", "Gudang, toko, atau rumah?"),
], "Siku lubang = siku yang sudah berlubang untuk baut. Dirakit tanpa las, bisa dibongkar pasang.\n\nBiasa dipakai: rak gudang, rak arsip, rak display toko.\n\nSebelum beli, cek:\n1. Ukuran sisi (misal 40x40)\n2. Tebal plat\n3. Berat barang yang mau ditaruh\n\nUntuk beban berat, rangka siku biasa yang dilas lebih aman.\n\nRakmu untuk gudang, toko, atau rumah?",
    "#sikulubangsidoarjo #rakbesisurabaya #tokobesisidoarjo")

# 13 Des — SERING KETUKER: kawat ram, wiremesh, expanded metal
L = "SERING KETUKER"
add("2026-12-13", "ig-ketuker-kawat", L, [
    page("34abd591-image.jpg", f"<span class=tag>{L}</span><h1>Kawat ram, wiremesh, expanded: <span class=y>beda apa?</span></h1><p>Sama-sama jaring, fungsinya beda jauh.</p>"),
    page("555d005a-image.jpg", f"<span class=tag>1. KAWAT RAM</span><h2>Kawat tipis, <span class=y>dijual per gulung</span></h2><p>Buat pagar kandang, saringan, penutup lubang angin.</p>" + thumb("07265891-image.webp")),
    page("89f07936-image.jpg", f"<span class=tag>2. WIREMESH</span><h2>Jaring <span class=y>besi tulangan</span></h2><p>Kawatnya tebal (kode M, misal M8 = 8 mm). Dipasang di lantai sebelum dicor.</p>"),
    page("7f6bd5fe-image.jpg", f"<span class=tag>3. EXPANDED METAL</span><h2>Plat yang <span class=y>diregang</span></h2><p>Bukan anyaman kawat. Lubangnya wajik. Buat pagar, lantai grating, pelindung.</p>"),
    page("98d259de-image.jpg", f"<span class=tag>RINGKASNYA</span><h2>Pilih dari <span class=y>fungsinya</span></h2>" + rows([("Saringan", "Kawat ram"), ("Tulangan cor", "Wiremesh"), ("Kuat & tembus", "Expanded")])),
    cta("34abd591-image.jpg", "Kamu pernah <span class=y>ketuker yang mana?</span>", "Kawat ram, wiremesh, atau expanded?"),
], "Kawat ram, wiremesh, expanded metal sering ketuker.\n\nKawat ram: kawat tipis per gulung, untuk pagar kandang, saringan, penutup lubang angin.\nWiremesh: jaring besi tulangan (M8 = kawat 8 mm), dipasang di lantai sebelum dicor.\nExpanded metal: plat yang diregang, lubang wajik, untuk pagar, grating, pelindung.\n\nKamu pernah ketuker yang mana?",
    "#wiremeshsidoarjo #kawatramsurabaya #tokobesisidoarjo")

if __name__ == "__main__":
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for p in P:
            out = REPO / p["slug"]; out.mkdir(exist_ok=True)
            for i, body in enumerate(p["slides"], 1):
                f = ROOT / "_t.html"; f.write_text(f"<html><head><style>{CSS}</style></head><body>{body}</body></html>")
                pg.goto(f"file://{f}"); pg.wait_for_timeout(150)
                pg.screenshot(path=str(out / f"ig-{i}.jpg"), type="jpeg", quality=92)
        b.close()
    import json; json.dump([{k: p[k] for k in ("date", "slug", "text")} | {"n": len(p["slides"])} for p in P], open(ROOT / "ig.json", "w"), ensure_ascii=False, indent=1)
    print("ok")
