import json, sys
from playwright.sync_api import sync_playwright
import week9 as A, hap as H, variety as V, srj_w1 as S, week7 as W, srj_skin as K
BY = {p["slug"]: p for p in A.P + H.P}
PLAN = [x for x in A.SRJPLAN if x[0] != "2026-12-31"] + H.SRJPLAN
PLAN.sort()
spk = V.Picker("srj"); out = []
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
    for k, (dt, src, label, kw, prod) in enumerate(PLAN):
        p = BY[src]; slug = "srj-" + dt + "-" + src.split("-", 4)[4]; skin = K.ROT[k % len(K.ROT)]
        slides = [s.replace(W.COVER, label or "") if label else s for s in p["slides"]]
        slides = V.transform(src, slides, spk)
        slides = [s.replace(W.COVER, label or "") for s in slides]
        wm = S.WM[(k + 2) % len(S.WM)]; d = W.REPO / slug; d.mkdir(exist_ok=True)
        for i, body in enumerate(slides, 1):
            f = W.T / "_rs.html"
            f.write_text(f"<html><head><style>{W.CSS}{S.SRJCSS}{V.CSS}body{{--solid:#3E060E}}{K.SKINS[skin]}</style></head><body style='--h:1350px'>{body}{S.BADGE}<div class=wm>{S.wmhtml(wm)}</div></body></html>")
            pg.goto(f"file://{f}"); pg.wait_for_timeout(150)
            pg.screenshot(path=str(d / f"v2-{i}.jpg"), type="jpeg", quality=92)
        out.append(dict(date=dt, slug=slug, n=len(slides), skin=skin))
        print(dt, skin, slug, len(slides))
    b.close()
json.dump(out, open(W.T / "reskin9.json", "w"), indent=1)
