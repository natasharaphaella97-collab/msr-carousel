# Nail Lab carousel engine v3 — "kreatif & inovatif" (Nana 23 Des: "agak kreatif dikit lah... bagus terus inovatif, gak usah tanya-tanya")
# Tiap slide = HTML penuh dari helpers3 (struk kasir, price tag, slip gaji, bar kuku, botol, HP chat, polaroid, majalah, sticky note).
# Pakai: python3 engine3.py posts21b/p1.py -> OUT/tt-N.jpg (1080x1440) + ig-N.jpg (1080x1350)
import sys, os, runpy, base64
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from playwright.sync_api import sync_playwright
if os.environ.get('COVER')=='photo':
    import helpers3
    helpers3.polaroid_cover = helpers3.photo_cover
    helpers3.price_tag_cover = helpers3.photo_cover_tag
spec = runpy.run_path(sys.argv[1])
OUT = spec['OUT'] + os.environ.get('OUTSUF',''); os.makedirs(OUT, exist_ok=True)
def font(name, file):
    b = base64.b64encode(open(os.path.join(HERE, 'fonts', file), 'rb').read()).decode()
    return f"@font-face{{font-family:'{name}';src:url(data:font/ttf;base64,{b})}}"
FONTS = (font('Caveat', 'Caveat[wght].ttf') + font('Serif', 'DMSerifDisplay-Regular.ttf') +
         "@font-face{font-family:'SerifI';src:url(data:font/ttf;base64," + base64.b64encode(open(os.path.join(HERE,'fonts','DMSerifDisplay-Italic.ttf'),'rb').read()).decode() + ")}" +
         font('Anton', 'Anton-Regular.ttf') + font('Mono', 'SpaceMono-Bold.ttf') + font('MonoR', 'SpaceMono-Regular.ttf'))
BASE = "*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:%dpx;overflow:hidden;font-family:'Inter';position:relative}"
slides = spec['SLIDES']
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for pre, h in (('tt', 1440), ('ig', 1350)):
        pg = b.new_page(viewport={'width': 1080, 'height': h})
        for i, s in enumerate(slides, 1):
            body = s(h) if callable(s) else s
            pg.set_content(f"<html><head><style>{FONTS}{BASE % h}</style></head><body>{body}</body></html>")
            pg.wait_for_timeout(250)
            pg.screenshot(path=f"{OUT}/{pre}-{i}.jpg", type='jpeg', quality=92)
    b.close()
print(f"{len(slides)} slides -> {OUT}")
