"""SRJ IG+FB 10-20 Des: konten carousel BA diadaptasi ke SRJ (permintaan Nana 9 Des: "copy ke SRJ, beda topik digilir gpp").
Topik SRJ di hari yang sama selalu beda dari topik BA hari itu. Watermark, caption, alt text, hashtag versi Surabaya."""
import json, re, pathlib, html
from playwright.sync_api import sync_playwright
import week7 as W

T = W.T; REPO = W.REPO
ADDR = "\n\n📍Toko Besi Sumber Rejeki Jaya Surabaya\nRaya Kali Rungkut no 20 Surabaya\n082231681793 / 081938889094\n\n"
WM = ["Toko Besi Sumber Rejeki Jaya", "Toko Besi Sumber Rejeki Jaya · Surabaya",
      "Toko Besi Sumber Rejeki Jaya · Rungkut, Surabaya", "Toko Besi Sumber Rejeki Jaya · WA 0822-3168-1793",
      "Toko Besi Sumber Rejeki Jaya Surabaya · 0822-3168-1793",
      "Toko Besi Sumber Rejeki Jaya · Raya Kali Rungkut 20, Surabaya<br>0822-3168-1793 / 0819-3888-9094",
      "sumberrejekijaya.com", "Toko Besi Sumber Rejeki Jaya · sumberrejekijaya.com"]
# 9 Des: Nana setuju web masuk watermark. Post yang sudah terjadwal di-render ulang hanya yang ada di WMO.
import sys
WMO = {"2026-12-13": "sumberrejekijaya.com", "2026-12-16": "Toko Besi Sumber Rejeki Jaya · sumberrejekijaya.com", "2026-12-19": "sumberrejekijaya.com"}
ONLY = "--wmo" in sys.argv
RED = "--red" in sys.argv or "--t34" in sys.argv
T34 = "--t34" in sys.argv  # 10 Des: tes IG 3:4 (1080x1440) di post 12 Des saja
H = 1440 if T34 else 1350  # render ulang 10 Des, watermark sama dengan yang sudah terjadwal
ALTGEN = ["toko besi Surabaya", "toko besi Rungkut Surabaya", "distributor besi Surabaya",
          "toko besi terdekat Surabaya", "jual besi Surabaya", "toko besi Surabaya Timur"]
PROD = {"hollow": "jual hollow galvanis Surabaya", "wf": "jual besi WF Surabaya", "beton": "jual besi beton Surabaya",
        "plat": "jual plat besi Surabaya", "unp": "jual besi UNP Surabaya", "cnp": "jual besi CNP Surabaya"}
IGEND = W.IGEND
# 10 Des: Nana komplain SRJ "biru2 kyk BA". Gaya SRJ ikut reel SRJ: merah marun + putih, lencana putih "S Sumber Rejeki Jaya", pill merah web.
R = "#C8102E"
SRJCSS = f"""
.sh{{background:linear-gradient(180deg,rgba(62,6,14,.82) 0%,rgba(62,6,14,.64) 55%,rgba(62,6,14,.32) 100%)}}
.tag{{background:{R};color:#fff}}
.card{{background:rgba(110,10,24,.80);border:2px solid rgba(255,170,170,.35)}}
.row{{border-bottom:2px solid rgba(255,170,170,.3)}}
.cta{{background:{R};color:#fff}}
.badge{{position:absolute;top:96px;left:72px;display:flex;align-items:center;gap:14px;background:#fff;border-radius:999px;padding:10px 26px 10px 10px;color:#2a0a10;font-weight:800;font-size:30px}}
.badge i{{display:inline-flex;width:50px;height:50px;border-radius:50%;background:{R};color:#fff;font-style:normal;font-weight:900;font-size:30px;align-items:center;justify-content:center}}
.pill{{display:inline-block;background:{R};color:#fff;border-radius:999px;padding:8px 24px}}
"""
BADGE = "<div class=badge><i>S</i>Sumber Rejeki Jaya</div>"
def wmhtml(w): return w.replace("sumberrejekijaya.com", "<span class=pill>sumberrejekijaya.com</span>")

bys = {p["slug"]: p for p in W.P}
# (tanggal SRJ, slug BA sumber, label cover, keyword caption, produk alt)
PLAN = [
    ("2026-12-10", "ba-2026-12-14-ig-hitung-pagar", None, "Jual hollow galvanis Surabaya", "hollow"),
    ("2026-12-11", "ba-2026-12-14-tebak-berat-cnp", "TEBAK BERAT", "Toko besi Surabaya", "cnp"),
    ("2026-12-12", "ba-2026-12-15-ig-ketuker-plat", None, "Toko besi Rungkut Surabaya", "plat"),
    ("2026-12-13", "ba-2026-12-16-kaprah-tebal-bordes", "SALAH KAPRAH", "Distributor besi Surabaya", "plat"),
    ("2026-12-14", "ba-2026-12-17-tebak-berat-unp", "TEBAK BERAT", "Toko besi Surabaya", "unp"),
    ("2026-12-15", "ba-2026-12-18-ig-cek-hollow", None, "Jual hollow galvanis Surabaya", "hollow"),
    ("2026-12-16", "ba-2026-12-19-kaprah-diameter-berat", "SALAH KAPRAH", "Jual besi beton Surabaya", "beton"),
    ("2026-12-17", "ba-2026-12-19-tebak-berat-hollow-4x8", "TEBAK BERAT", "Jual hollow galvanis Surabaya", "hollow"),
    ("2026-12-18", "ba-2026-12-16-ig-tebak-wf", None, "Jual besi WF Surabaya", "wf"),
    ("2026-12-19", "ba-2026-12-17-ig-kaprah-hollow", None, "Toko besi Rungkut Surabaya", "hollow"),
    ("2026-12-20", "ba-2026-12-19-ig-tebak-lembar-wiremesh", None, "Jual besi beton Surabaya", "beton"),
]

def heads(slide):
    m = re.search(r"<h[12]>(.*?)</h[12]>", slide)
    return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else ""

def tags(t):
    out = []
    for x in t.replace("sidoarjo", "surabaya").split():
        if x in out: x = "#tokobesirungkut"
        out.append(x)
    return " ".join(out)

if __name__ == "__main__":
    out = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": H})
        prev_kw = None
        for k, (dt, src, label, kw, prod) in enumerate(PLAN):
            p = bys[src]
            if ONLY and dt not in WMO: continue
            if T34 and dt != "2026-12-12": continue
            wm = WMO.get(dt, WM[k % 6]) if (ONLY or RED) else WM[k % len(WM)]
            pre = "ig34" if T34 else "igr" if RED else ("igw" if ONLY else "ig")
            assert kw != prev_kw, dt; prev_kw = kw
            slug = "srj-" + dt + "-" + src.split("-", 4)[4].removeprefix("ig-")
            d = REPO / slug; d.mkdir(exist_ok=True)
            slides = [s.replace(W.COVER, label or "") for s in p["slides"]]
            for i, body in enumerate(slides, 1):
                f = T / "_s.html"
                f.write_text(f"<html><head><style>{W.CSS}{SRJCSS}</style></head><body style='--h:{H}px'>{body}{BADGE}<div class=wm style='bottom:{110 if T34 else 48}px'>{wmhtml(wm)}</div></body></html>")
                pg.goto(f"file://{f}"); pg.wait_for_timeout(120)
                pg.screenshot(path=str(d / f"{pre}-{i}.jpg"), type="jpeg", quality=92)
            text = p["text"]
            if not text.endswith(IGEND): text = text.rstrip(" 👇") + IGEND
            cover = heads(slides[0])
            pool = [PROD[prod]] + ALTGEN[k % 6:] + ALTGEN[:k % 6]
            alt = []
            for i, s in enumerate(slides):
                h = heads(s) or cover
                if i == len(slides) - 1: h = f"{cover} (Raya Kali Rungkut 20 Surabaya)"
                elif i and len(h) < 28 and cover not in h: h = f"{cover.rstrip('?')} – {h}"
                alt.append(f"{pool[i]} - {h} | Sumber Rejeki Jaya")
            assert len({a.split(' - ')[0] for a in alt}) == len(alt), dt
            out.append(dict(date=dt, slug=slug, n=len(slides), pre=pre, text=f"{kw}: {text}{ADDR}{tags(p['tags'])}", alt=alt))
        b.close()
    (T / "_s.html").unlink(missing_ok=True)
    json.dump(out, open(T / ("srj_w1_t34.json" if T34 else "srj_w1_red.json" if RED else "srj_w1_wmo.json" if ONLY else "srj_w1.json"), "w"), ensure_ascii=False, indent=1)
    for o in out: print(o["date"], o["slug"], o["n"], o["text"].split("\n")[0][:70], "|", o["text"].split("\n")[-1])
