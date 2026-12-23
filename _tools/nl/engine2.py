# Nail Lab carousel engine v2 — TAMPILAN BARU (Nana 21 Des: "carousel nya km coba agak lain ya")
# Cover: blok warna solid + angka Rp raksasa di atas, strip foto di bawah (cover tetap pakai foto).
# Slide: notes HP, chat klien, before-after, hook tengah. Warna beda per post (THEME).
# Pakai: python3 engine2.py posts21/p1.py -> OUT/tt-N.jpg (1080x1440) + ig-N.jpg (1080x1350)
import sys, os, runpy, base64, mimetypes
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
spec = runpy.run_path(sys.argv[1])
OUT = spec['OUT']; os.makedirs(OUT, exist_ok=True)
T = spec['THEME']  # dict bg, ink, acc, card
def data_uri(p):
    return f"data:{mimetypes.guess_type(p)[0] or 'image/jpeg'};base64," + base64.b64encode(open(p,'rb').read()).decode()
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:%(h)dpx;overflow:hidden;font-family:'Inter';color:%(ink)s;background:%(bg)s;position:relative}
em{font-style:normal;color:%(acc)s}
.pad{position:absolute;left:80px;right:162px;top:100px}
.pill{display:inline-block;border:4px solid %(ink)s;font-weight:800;font-size:34px;padding:8px 26px;border-radius:40px;letter-spacing:1px}
.note{background:#FFFDF6;color:#1E1A17;border-radius:36px;padding:40px 48px 46px;box-shadow:0 18px 40px rgba(0,0,0,.18)}
.note .top{color:#D9A300;font-weight:700;font-size:34px;display:flex;justify-content:space-between}
.note h3{font-weight:900;font-size:62px;letter-spacing:-1.5px;margin:22px 0 10px;line-height:1.08}
.note .ln{font-weight:600;font-size:44px;line-height:1.25;padding:20px 0;border-bottom:3px solid #EFE6D3;display:flex;justify-content:space-between;gap:24px}
.note .ln b{font-weight:900;white-space:nowrap}
.note .tot{margin-top:26px;background:%(acc)s;color:%(accink)s;border-radius:22px;padding:22px 30px;font-weight:900;font-size:52px;display:flex;justify-content:space-between}
.bub{max-width:80%%;font-size:44px;font-weight:600;line-height:1.3;padding:26px 34px;border-radius:38px;margin-top:26px}
.bub.l{background:#fff;color:#1E1A17;border-bottom-left-radius:10px}
.bub.r{background:%(acc)s;color:%(accink)s;margin-left:auto;border-bottom-right-radius:10px}
.who{font-weight:700;font-size:30px;opacity:.75;margin-top:26px}
.card{border-radius:34px;padding:34px 40px;margin-top:30px}
"""
def cover(h):
    split = int(h*spec.get("SPLIT",0.6))
    big = f"<div style='font-weight:900;font-size:{spec.get('BIGSIZE',200)}px;line-height:.92;letter-spacing:-7px;color:{T['acc']};margin-top:26px'>{spec['BIG']}</div>" if spec.get('BIG') else ''
    sub = f"<div style='font-weight:800;font-size:46px;margin-top:18px'>{spec['BIGSUB']}</div>" if spec.get('BIGSUB') else ''
    photo = (f"<div style=\"position:absolute;left:0;right:0;top:{split}px;bottom:0;background-image:url('{data_uri(spec['PHOTO'])}');"
             f"background-repeat:no-repeat;background-size:{spec.get('STRIPSIZE','cover')};background-position:{spec.get('POS','50% 50%')}\"></div>"
             f"<div style='position:absolute;left:0;right:0;top:{split-2}px;height:14px;background:{T['acc']}'></div>")
    return (photo + f"<div class='pad' style='top:{int(h*0.06)}px'>"
            f"<div class='pill'>{spec.get('TAG','CONTOH HITUNGAN')}</div>"
            f"<div style='font-weight:900;font-size:{spec.get('HLSIZE',84)}px;line-height:1.04;letter-spacing:-2.5px;margin-top:34px'>{spec['HEADLINE']}</div>"
            f"{big}{sub}</div>")
pages = [None] + spec['SLIDES']
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for pre,h in (('tt',1440),('ig',1350)):
        pg = b.new_page(viewport={'width':1080,'height':h})
        css = CSS % dict(h=h, ink=T['ink'], bg=T['bg'], acc=T['acc'], accink=T.get('accink','#fff'))
        for i,s in enumerate(pages,1):
            body = cover(h) if s is None else s
            pg.set_content(f"<html><head><style>{css}</style></head><body>{body}</body></html>")
            pg.wait_for_timeout(150)
            pg.screenshot(path=f"{OUT}/{pre}-{i}.jpg", type='jpeg', quality=92)
    b.close()
print(f"{len(pages)} slides -> {OUT}")
