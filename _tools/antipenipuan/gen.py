"""Post anti-penipuan BA & SRJ, 10 hari sekali.
Nana 2 Jan 2027: ukuran pas, jangan kepotong, jangan ditambal latar polos, logo rapi (tanpa putih di pinggir).
Desain = gaya story: foto penuh sampai bawah, header logo, pita peringatan + nomor, alamat.
python3 gen.py <ba|srj> <foto> <out_prefix>  -> <out>-ig.jpg (1080x1350 IG/FB) + <out>-tt.jpg (1080x1440 TikTok)"""
import sys, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright
H = pathlib.Path(__file__).parent
acc, foto, out = sys.argv[1:4]
F = "font-family:Poppins,Inter,sans-serif"

def body(h):
    if acc == "srj":
        dark, bottom, addr = "40,4,10", "srj-bottom2.png", "Raya Kali Rungkut No. 20, Surabaya"
        head = f'<img src="file://{H}/srj-top-clean.png" style="position:absolute;right:0;top:70px">'
    else:
        dark, bottom, addr = "8,18,48", "ba-bottom-clean.png", "Raya Taman No. 33, Sidoarjo"
        head = (f'<img src="file://{H}/ba-logo-clean.png" style="position:absolute;left:56px;top:96px;width:203px">'
                f'<div style="position:absolute;left:290px;top:62px;{F};font-weight:800;font-size:64px;color:#fff;text-shadow:0 3px 10px rgba(0,0,0,.6)">TOKO BESI</div>'
                f'<div style="position:absolute;left:286px;top:128px;{F};font-weight:900;font-size:132px;line-height:.98;color:#F5C518;letter-spacing:-2px;text-shadow:0 4px 14px rgba(0,0,0,.6)">BINTANG<br>ABADI</div>')
    bh = Image.open(H / bottom).height
    top = int(h * 0.56)  # pita + nomor di 56%..~75% -> masih di zona aman TikTok
    return (f'<div style="position:absolute;inset:0;background:url(file://{foto}) center/cover"></div>'
            '<div style="position:absolute;left:0;right:0;top:0;height:420px;background:linear-gradient(180deg,rgba(0,0,0,.5),rgba(0,0,0,0))"></div>'
            f'<div style="position:absolute;left:0;right:0;top:{top+bh}px;bottom:0;background:linear-gradient(180deg,rgba(0,0,0,.35),rgba(0,0,0,.6))"></div>'
            + head +
            f'<img src="file://{H}/{bottom}" style="position:absolute;left:0;top:{top}px;width:1080px">'
            f'<div style="position:absolute;left:0;right:0;top:{top+bh+26}px;text-align:center;{F};font-weight:700;font-size:40px;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.8)">{addr}</div>')

with sync_playwright() as p:
    b = p.chromium.launch()
    for h, suf in ((1350, "ig"), (1440, "tt")):
        pg = b.new_page(viewport={"width": 1080, "height": h})
        f = H / "_t.html"
        f.write_text(f'<html><body style="margin:0;width:1080px;height:{h}px;position:relative;overflow:hidden;background:#111">{body(h)}</body></html>')
        pg.goto(f"file://{f}"); pg.wait_for_timeout(500)
        pg.screenshot(path=f"{out}-{suf}.jpg", type="jpeg", quality=92)
    b.close()
