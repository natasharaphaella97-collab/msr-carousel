import json
from playwright.sync_api import sync_playwright
import week9 as A, hap as H, variety as V, week7 as W, ba_skin as K
P = [p for p in A.P if p["net"] == "tt" and not (p["date"] == "2026-12-29" and p["time"] == "18:30")] + [p for p in H.P if p["net"] == "tt"]
P.sort(key=lambda p: (p["date"], p["time"]))
ROT = ["foto", "putih", "foto", "putih", "biru", "foto", "putih", "foto", "putih", "foto", "biru", "putih", "foto", "putih"]
pk = V.Picker("ba"); out = []
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1440})
    for k, p in enumerate(P):
        skin = ROT[k]
        slides = V.transform(p["slug"], p["slides"], pk)
        wm = W.WM[(k + 1) % len(W.WM)]; d = W.REPO / p["slug"]
        for i, body in enumerate(slides, 1):
            body = body.replace(W.COVER, "TOKO BESI BINTANG ABADI")
            f = W.T / "_rbt.html"
            f.write_text(f"<html><head><style>{W.CSS}{V.CSS}body{{--solid:#0B1638}}{K.SKINS[skin]}</style></head><body style='--h:1440px'>{body}<div class=wm>{wm}</div></body></html>")
            pg.goto(f"file://{f}"); pg.wait_for_timeout(150)
            pg.screenshot(path=str(d / f"v2t-{i}.jpg"), type="jpeg", quality=92)
        out.append(dict(date=p["date"], time=p["time"], slug=p["slug"], n=len(slides), skin=skin)); print(p["date"], p["time"], skin, p["slug"], len(slides))
    b.close()
json.dump(out, open(W.T / "ba_reskin9_tt.json", "w"), indent=1)
