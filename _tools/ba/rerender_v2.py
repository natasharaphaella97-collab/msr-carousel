"""11 Des: render ulang BA 14-20 Des + SRJ 12-20 Des dengan variasi foto & layout (variety.py)."""
import json, sys
from playwright.sync_api import sync_playwright
import week7 as W, variety as V
import importlib
T, REPO = W.T, W.REPO
out = {"ba": [], "srj": []}
pk = V.Picker("ba"); ba_cov = {}
P = sorted(W.P, key=lambda x: (x["date"], x["time"], x["net"]))
for p in P:
    p["v2"] = V.transform(p["slug"], p["slides"], pk); ba_cov.setdefault(p["date"], set()).add(V.cover_of(p["v2"]))
bys = {p["slug"]: p for p in P}
sys.argv += ["--red"]
import srj_w1 as S  # hanya konstanta; render di bawah
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pages = {h: b.new_page(viewport={"width": 1080, "height": h}) for h in (1440, 1350)}
    if "srj" not in sys.argv[1:2]:
        for k, p in enumerate(P):
            h, pre = (1440, "tt") if p["net"] == "tt" else (1350, "ig")
            wm = W.WM[k % len(W.WM)]; d = REPO / p["slug"]
            for i, body in enumerate(p["v2"], 1):
                body = body.replace(W.COVER, "TOKO BESI BINTANG ABADI")
                f = T / "_v.html"; f.write_text(f"<html><head><style>{W.CSS}{V.CSS}body{{--solid:#0B1638}}</style></head><body style='--h:{h}px'>{body}<div class=wm>{wm}</div></body></html>")
                pages[h].goto(f"file://{f}"); pages[h].wait_for_timeout(120)
                pages[h].screenshot(path=str(d / f"{pre}v2-{i}.jpg"), type="jpeg", quality=92)
            out["ba"].append(dict(date=p["date"], time=p["time"], net=p["net"], slug=p["slug"], n=len(p["v2"]), pre=pre + "v2", cover=V.cover_of(p["v2"])))
    spk = V.Picker("srj")
    for k, (dt, src, label, kw, prod) in enumerate(S.PLAN):
        if dt < "2026-12-12": continue
        p = bys[src]; slug = "srj-" + dt + "-" + src.split("-", 4)[4].removeprefix("ig-")
        avoid = ba_cov.get(dt, set()) | {V.cover_of(x["v2"]) for x in P}
        slides = V.transform(src, p["slides"], spk, avoid_cover=avoid)
        slides = [s.replace(W.COVER, label or "") for s in slides]
        h = 1440 if dt == "2026-12-12" else 1350  # 12 Des = tes IG 3:4
        wm = S.WMO.get(dt, S.WM[k % 6]); d = REPO / slug
        for i, body in enumerate(slides, 1):
            f = T / "_v.html"
            f.write_text(f"<html><head><style>{W.CSS}{S.SRJCSS}{V.CSS}body{{--solid:#3E060E}}</style></head><body style='--h:{h}px'>{body}{S.BADGE}<div class=wm style='bottom:{110 if h == 1440 else 48}px'>{S.wmhtml(wm)}</div></body></html>")
            pages[h].goto(f"file://{f}"); pages[h].wait_for_timeout(120)
            pages[h].screenshot(path=str(d / f"igv2-{i}.jpg"), type="jpeg", quality=92)
        out["srj"].append(dict(date=dt, slug=slug, n=len(slides), cover=V.cover_of(slides)))
    b.close()
json.dump(out, open(T / "rerender_v2.json", "w"), ensure_ascii=False, indent=1)
print(len(out["ba"]), len(out["srj"]))
