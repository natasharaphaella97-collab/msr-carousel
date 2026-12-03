"""Shared renderer for Bintang Abadi carousels."""
import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).parent.resolve()
IMG = f"file://{ROOT}/01-besi-banci/img"
Y = "#FFC72C"
INK = "#14161A"

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:var(--h);font-family:'Inter',sans-serif;color:#fff;background:%(ink)s;overflow:hidden;position:relative}
.pad{position:absolute;left:72px;top:96px;width:830px}
.tag{display:inline-block;background:%(y)s;color:%(ink)s;font-weight:800;font-size:30px;padding:10px 20px;border-radius:8px;letter-spacing:.5px}
h1{font-weight:900;font-size:104px;line-height:1.0;letter-spacing:-3px;margin-top:28px}
h2{font-weight:900;font-size:86px;line-height:1.05;letter-spacing:-2px;margin-top:24px}
p{font-weight:500;font-size:44px;line-height:1.3;margin-top:28px;color:#E8E8E8}
p.b{color:#fff;font-weight:700}
p.s{font-size:38px;color:#bbb}
.y{color:%(y)s}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,11,14,.93) 0%%,rgba(10,11,14,.78) 50%%,rgba(10,11,14,.3) 100%%)}
.card{margin-top:40px;background:#22252B;border-radius:24px;padding:30px 44px}
.row{display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid #33373E;font-size:54px;font-weight:800;line-height:1.6}
.row:last-child{border-bottom:none}
.big{font-weight:900;font-size:120px;line-height:1;letter-spacing:-3px}
.cta{margin-top:56px;display:inline-block;background:%(y)s;color:%(ink)s;border-radius:20px;padding:30px 40px;font-size:84px;font-weight:900;line-height:1;letter-spacing:-2px}
.li{display:flex;gap:24px;margin-top:30px;font-size:44px;line-height:1.3;color:#E8E8E8;font-weight:500}
.li b{color:%(y)s;font-weight:900;min-width:52px}
.ph{margin-top:40px;border-radius:24px;background-size:cover;background-position:center}
""" % {"y": Y, "ink": INK}


def cover(title, sub, photo="rack.jpg", pos="center"):
    return f"""<div class=bg style="background-image:url({IMG}/{photo});background-position:{pos}"></div><div class=shade></div>
<div class=pad><span class=tag>TOKO BESI BINTANG ABADI</span><h1>{title}</h1>
<p style="font-size:46px;font-weight:700;color:#fff">{sub}</p></div>"""


def slide(tag, title, body):
    return f"""<div class=pad><span class=tag>{tag}</span><h2>{title}</h2>{body}</div>"""


def rows(pairs):
    return "<div class=card>" + "".join(
        f"<div class=row><span>{a}</span><span class=y>{b}</span></div>" for a, b in pairs) + "</div>"


def items(lst):
    return "".join(f"<div class=li><b>{i}</b><span>{t}</span></div>" for i, t in enumerate(lst, 1))


def photo(name, height=320, pos="center"):
    return f"<div class=ph style='height:{height}px;background-image:url({IMG}/{name});background-position:{pos}'></div>"


def cta(question, sub, photo="coils.jpg"):
    return f"""<div class=bg style="background-image:url({IMG}/{photo})"></div><div class=shade></div>
<div class=pad><h2 style="font-size:92px">{question}</h2><p class=b>{sub}</p>
<div class=cta>Tulis di komen</div></div>"""


def render(folder, slides):
    out = ROOT / "week" / folder
    with sync_playwright() as p:
        b = p.chromium.launch()
        for h, tag in ((1440, "tt"), (1350, "ig")):
            pg = b.new_page(viewport={"width": 1080, "height": h})
            for i, body in enumerate(slides, 1):
                out.mkdir(parents=True, exist_ok=True)
                f = out / "_tmp.html"
                f.write_text(f"<html><head><style>{CSS}</style></head><body style='--h:{h}px'>{body}</body></html>")
                pg.goto(f"file://{f}"); pg.wait_for_timeout(150)
                pg.screenshot(path=str(out / f"{tag}-{i}.jpg"), type="jpeg", quality=92)
                if tag == "tt":
                    pg.screenshot(path=str(out / f"{tag}-{i}.png"))
            pg.close()
        b.close()
    (out / "_tmp.html").unlink(missing_ok=True)
