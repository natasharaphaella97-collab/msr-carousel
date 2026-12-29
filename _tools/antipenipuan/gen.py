"""Post anti-penipuan BA & SRJ (Nana 12 Des: 'kayak gini, 10 hari sekali'). Desain = template Nana.
python3 gen.py <ba|srj> <foto> <out_prefix>  -> <out>-sq.jpg (1080x1080 IG/FB) + <out>-tt.jpg (1080x1440 TikTok)"""
import sys, pathlib
from playwright.sync_api import sync_playwright
H = pathlib.Path(__file__).parent
acc, foto, out = sys.argv[1:4]
if acc == "srj":
    over = f'<img src="file://{H}/srj-top.png" style="position:absolute;left:215px;top:40px">'
    bottom = "srj-bottom2.png"; fill = "#5a0a16"  # 2 nomor (Nana 21 Des 2026: 1793 di atas, 9094 di bawah)
else:
    over = (f'<img src="file://{H}/ba-logo.png" style="position:absolute;left:38px;top:105px">'
            '<div style="position:absolute;left:272px;top:36px;font:800 64px Poppins,Inter,sans-serif;color:#fff;letter-spacing:-1px;text-shadow:0 3px 10px rgba(0,0,0,.5)">TOKO BESI</div>'
            '<div style="position:absolute;left:268px;top:100px;font:900 132px/0.98 Poppins,Inter,sans-serif;color:#F5C518;letter-spacing:-2px;text-shadow:0 4px 14px rgba(0,0,0,.55)">BINTANG<br>ABADI</div>')
    bottom = "ba-bottom.png"; fill = "#0f1f4d"
from PIL import Image as _I
_bh = _I.open(H / bottom).height
sq = (f'<div style="position:absolute;left:0;top:0;width:1080px;height:1080px;background:url(file://{foto}) center/cover"></div>'
      f'{over}<img src="file://{H}/{bottom}" style="position:absolute;left:0;top:{1080-_bh}px">')
with sync_playwright() as p:
    b = p.chromium.launch()
    for h, suf in ((1080, "sq"), (1440, "tt")):
        pg = b.new_page(viewport={"width": 1080, "height": h})
        f = H / "_t.html"; f.write_text(f'<html><body style="margin:0;width:1080px;height:{h}px;background:{fill};position:relative;overflow:hidden">'
                       f'<div style="position:absolute;left:0;top:{0 if h==1080 else 60}px;width:1080px;height:1080px">{sq}</div></body></html>'); pg.goto(f"file://{f}")
        pg.wait_for_timeout(400); pg.screenshot(path=f"{out}-{suf}.jpg", type="jpeg", quality=92)
    b.close()
