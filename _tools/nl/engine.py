# Nail Lab carousel engine (rebuilt 4 Des 2026, disimpan di repo biar nggak hilang)
# Pakai: python3 engine.py posts14/n1.py  -> OUT/tt-N.jpg (1080x1440) + ig-N.jpg (1080x1350)
import sys, os, runpy, base64, mimetypes
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
spec = runpy.run_path(sys.argv[1])
OUT = spec['OUT']; os.makedirs(OUT, exist_ok=True)
def data_uri(p):
    return f"data:{mimetypes.guess_type(p)[0] or 'image/jpeg'};base64," + base64.b64encode(open(p,'rb').read()).decode()
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:%dpx;overflow:hidden;font-family:'Inter';color:#1E1414;background:#F5ECE7;position:relative}
.pad{position:absolute;left:86px;right:110px;top:110px}
h1{font-weight:900;font-size:104px;line-height:1.06;letter-spacing:-3px}
h2{font-weight:800;font-size:76px;line-height:1.12;letter-spacing:-1.5px}
p{font-weight:500;font-size:46px;line-height:1.35;margin-top:44px}
em{font-style:normal;color:#C2416B}
.tag{display:inline-block;background:#C2416B;color:#fff;font-weight:800;font-size:38px;padding:10px 30px;border-radius:40px;margin-bottom:50px}
.bignum{font-weight:900;font-size:250px;line-height:0.9;color:#C2416B;letter-spacing:-6px;margin-bottom:40px}
.row{display:flex;align-items:flex-start;gap:34px;margin-top:40px}
.num{flex:0 0 110px;height:110px;border-radius:55px;background:#C2416B;color:#fff;font-weight:900;font-size:56px;display:flex;align-items:center;justify-content:center}
.chk{font-weight:800;font-size:60px;line-height:1.15;padding-top:12px;letter-spacing:-1px}
.cover{position:absolute;inset:0;background-size:cover}
.hl{position:absolute;left:62px;right:90px;font-weight:900;font-size:98px;line-height:1.36;letter-spacing:-2.5px}
.hl span{background:#fff;color:#1E1414;padding:2px 22px;-webkit-box-decoration-break:clone;box-decoration-break:clone;border-radius:8px}
.hl span.pk{background:#C2416B;color:#fff}
.cred{position:absolute;left:60px;bottom:48px;color:#fff;font-weight:600;font-size:28px;text-shadow:0 1px 6px rgba(0,0,0,.7)}
"""
def cover(h):
    top = int(spec.get('TOP',0.16)*h)
    cred = f"<div class='cred'>{spec['CREDIT']}</div>" if spec.get('CREDIT') else ''
    return (f"<div class='cover' style=\"background-image:url('{data_uri(spec['PHOTO'])}');background-position:{spec.get('POS','50% 50%')}" + (f";background-size:auto {spec['ZOOM']}%" if spec.get('ZOOM') else '') + "\"></div>"
            f"<div class='hl' style='top:{top}px'>{spec['HEADLINE']}</div>{cred}"
            + (f"<img src='{spec['COVER_LOGO']}' style='position:absolute;left:50%;transform:translateX(-50%);top:46px;width:300px;filter:drop-shadow(0 2px 10px rgba(0,0,0,.35))'>" if spec.get('COVER_LOGO') else ''))
pages = [None] + spec['SLIDES']
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for pre,h in (('tt',1440),('ig',1350)):
        pg = b.new_page(viewport={'width':1080,'height':h})
        for i,s in enumerate(pages,1):
            body = cover(h) if s is None else s
            pg.set_content(f"<html><head><style>{CSS % h}</style></head><body>{body}</body></html>")
            pg.wait_for_timeout(150)
            pg.screenshot(path=f"{OUT}/{pre}-{i}.jpg", type='jpeg', quality=92)
    b.close()
print(f"{len(pages)} slides -> {OUT}")
