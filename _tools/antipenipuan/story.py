"""Story IG anti-penipuan (1080x1920) untuk BA, SRJ, Abadi Jaya 89. Nana 12 Des: story tiap hari.
Zona aman story: konten penting di y 260..1580 (atas ketutup nama akun, bawah ketutup kolom balas).
python3 story.py <ba|srj|aj> <foto|-> <out.jpg>"""
import sys, pathlib
from playwright.sync_api import sync_playwright
H = pathlib.Path(__file__).parent
acc, foto, out = sys.argv[1:4]
F = "font-family:Poppins,Inter,sans-serif"
def photo(dark):
    # Nana 2 Jan 2027: tanpa lapisan merah/biru semi transparan di tengah. Cuma bayangan hitam tipis di atas & bawah.
    return (f'<div style="position:absolute;inset:0;background:url(file://{foto}) center/cover"></div>'
            '<div style="position:absolute;left:0;right:0;top:0;height:560px;background:linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,0))"></div>'
            '<div style="position:absolute;left:0;right:0;top:1490px;bottom:0;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.6) 40%,rgba(0,0,0,.7))"></div>')
if acc == "srj":
    body = (photo("40,4,10") + f'<img src="file://{H}/srj-top-clean.png" style="position:absolute;right:0;top:296px">'
            f'<img src="file://{H}/srj-bottom-clean.png" style="position:absolute;left:0;top:1250px">'
            f'<div style="position:absolute;left:0;right:0;top:1512px;text-align:center;{F};font-weight:700;font-size:38px;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.8)">Raya Kali Rungkut No. 20, Surabaya</div>')
elif acc == "ba":
    body = (photo("8,18,48") + f'<img src="file://{H}/ba-logo-clean.png" style="position:absolute;left:62px;top:302px;width:203px">'
            f'<div style="position:absolute;left:294px;top:270px;{F};font-weight:800;font-size:64px;color:#fff;text-shadow:0 3px 10px rgba(0,0,0,.5)">TOKO BESI</div>'
            f'<div style="position:absolute;left:290px;top:336px;{F};font-weight:900;font-size:132px;line-height:.98;color:#F5C518;letter-spacing:-2px;text-shadow:0 4px 14px rgba(0,0,0,.55)">BINTANG<br>ABADI</div>'
            f'<img src="file://{H}/ba-bottom-clean.png" style="position:absolute;left:0;top:1250px">'
            f'<div style="position:absolute;left:0;right:0;top:1512px;text-align:center;{F};font-weight:700;font-size:38px;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.8)">Raya Taman No. 33, Sidoarjo</div>')
else:  # Abadi Jaya 89: gaya kuning + petir (sesuai carousel AJ)
    N = "#0a1f4d"
    body = ('<div style="position:absolute;inset:0;background:radial-gradient(circle at 30% 35%,#FFE66B 0,#FFD200 45%,#FFC400 100%)"></div>'
            '<svg style="position:absolute;right:-40px;top:560px;width:520px;opacity:.16" viewBox="0 0 300 460"><path d="M150 0 L20 260 H130 L70 460 L290 170 H170 L250 0Z" fill="#0a1f4d"/></svg>'
            '<div style="position:absolute;left:0;right:0;top:1180px;height:34px;background:repeating-linear-gradient(-45deg,#141414 0 26px,#FFD200 26px 52px)"></div>'
            f'<div style="position:absolute;left:70px;top:290px;display:flex;align-items:center;gap:26px;{F};font-weight:900;font-size:76px;color:{N}">'
            f'<img src="file://{H}/aj-logo.png" style="width:150px;height:150px">ABADI JAYA 89</div>'
            f'<div style="position:absolute;left:70px;top:470px;{F};font-weight:700;font-size:44px;color:{N}">Toko Listrik · Surabaya</div>'
            f'<div style="position:absolute;left:70px;top:640px;width:900px;{F};font-weight:900;font-size:140px;line-height:1;letter-spacing:-3px;color:{N}">HATI-HATI<br>PENIPUAN!</div>'
            f'<div style="position:absolute;left:70px;top:960px;width:880px;{F};font-weight:700;font-size:48px;line-height:1.3;color:{N}">Nomor resmi kami <u>hanya</u> satu. Selain ini, bukan dari kami.</div>'
            f'<div style="position:absolute;left:0;right:0;top:1250px;height:242px;background:{N};display:flex;align-items:center;justify-content:center;gap:28px">'
            f'<div style="width:110px;height:110px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;font-size:64px">☎️</div>'
            f'<div style="{F};font-weight:900;font-size:118px;color:#fff;letter-spacing:-2px">0897-6849-715</div></div>'
            f'<div style="position:absolute;left:0;right:0;top:1512px;text-align:center;{F};font-weight:700;font-size:38px;color:{N}">Raya Kali Rungkut No. 19, Surabaya<br>Shopee: abadijaya89</div>')
html = f'<html><body style="margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;background:#111">{body}</body></html>'
f = H / "_s.html"; f.write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto(f"file://{f}"); pg.wait_for_timeout(500); pg.screenshot(path=out, type="jpeg", quality=92); b.close()
f.unlink()
# Versi video diam (tanpa gerak) biar IG/FB nggak bikin efek zoom yang getar: <out>.mp4
if "--mp4" in sys.argv:
    import subprocess
    subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-framerate","30","-i",out,"-f","lavfi","-i","anullsrc=r=44100:cl=stereo",
                    "-t","6","-c:v","libx264","-preset","veryfast","-crf","16","-tune","stillimage","-pix_fmt","yuv420p",
                    "-c:a","aac","-b:a","64k","-shortest","-movflags","+faststart",out.rsplit(".",1)[0]+".mp4"],check=True)
