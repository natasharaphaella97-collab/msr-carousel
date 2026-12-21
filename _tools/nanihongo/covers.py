# na_nihongo cover templates. Rotate: never same type twice in a row.
import base64, asyncio
NAVY="#1B2340"; RED="#C8102E"; CREAM="#F6F1E7"
CSS=f"""*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Poppins,'Noto Sans CJK JP',sans-serif;background:{CREAM};color:{NAVY}}}
.full{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(27,35,64,.15) 0%,rgba(27,35,64,.35) 40%,rgba(27,35,64,.88) 100%)}}
.hand{{position:absolute;left:70px;top:70px;font-weight:700;font-size:30px;letter-spacing:2px}}
"""
# navy brand tint (Nana 7 Des: sebagian cover foto dikasih biru biar on brand, di-mix dengan foto natural)
TINT="<div style='position:absolute;inset:0;background:rgba(27,35,64,.66)'></div>"
IMGT="filter:grayscale(.55) contrast(1.05)"
# logo na nihongo (Nana 7 Des: cover foto natural dikasih logo)
LOGO=("<div style='position:absolute;left:0;right:0;top:110px;text-align:center'>"
 "<div style='display:inline-flex;align-items:center;gap:16px;background:#fff;border-radius:22px;padding:10px 26px 10px 10px;box-shadow:0 6px 24px rgba(0,0,0,.25)'>"
 "<div style='width:66px;height:66px;border-radius:16px;background:#E8333C;color:#fff;font-family:\"Noto Sans CJK JP\";font-weight:900;font-size:46px;line-height:66px;text-align:center'>な</div>"
 "<div style='font-weight:800;font-size:34px;color:#1B2340;letter-spacing:.5px'>na nihongo</div></div></div>")
# logo tanpa kotak putih (Nana 8 Des: tergantung foto - foto gelap di area logo pakai ini, foto terang tetap LOGO berkotak putih)
LOGO_CLEAN=("<div style='position:absolute;left:0;right:0;top:110px;text-align:center'>"
 "<div style='display:inline-flex;align-items:center;gap:16px'>"
 "<div style='width:66px;height:66px;border-radius:16px;background:#E8333C;color:#fff;font-family:\"Noto Sans CJK JP\";font-weight:900;font-size:46px;line-height:66px;text-align:center;box-shadow:0 4px 16px rgba(0,0,0,.35)'>な</div>"
 "<div style='font-weight:800;font-size:36px;color:#fff;letter-spacing:.5px;text-shadow:0 2px 12px rgba(0,0,0,.6)'>na nihongo</div></div></div>")
def logo_for(photo, thr=110):
    """Pilih logo otomatis: area logo (atas tengah) gelap -> LOGO_CLEAN, terang -> LOGO (kotak putih)."""
    from PIL import Image, ImageOps
    im=ImageOps.fit(Image.open(photo).convert('L'),(1080,1350))
    m=sum(im.crop((280,80,800,230)).getdata())/(520*150)
    return LOGO_CLEAN if m<thr else LOGO
def _img(p):
    return "data:image/jpeg;base64,"+base64.b64encode(open(p,"rb").read()).decode()

def editorial(kicker, word, sub, foot):
    """A. Cream editorial: small kicker, giant red word, rules. Roundups / 'minggu ini'."""
    return f"""<body style='background:#fff'><div style='position:absolute;left:70px;right:70px;top:430px;text-align:center'>
<div style='font-weight:800;font-size:48px;letter-spacing:3px'>{kicker}</div>
<div style='font-weight:900;font-size:180px;line-height:1;color:{RED};letter-spacing:-4px;margin-top:20px'>{word}</div>
<div style='font-weight:700;font-size:52px;color:{RED};margin-top:16px'>{sub}</div>
<div style='border-top:5px solid {NAVY};margin-top:44px;padding-top:26px;font-weight:600;font-size:40px'>{foot}</div></div></body>"""

def sticker(photo, lines, sub=None, tint=False, logo=False):
    """B. Photo + white sticker boxes. lines = list of str; wrap red words in <r>..</r>."""
    ls="".join(f"<div style='display:inline-block;background:#fff;border-radius:18px;padding:10px 26px;margin:6px 0;font-weight:800;font-size:62px;line-height:1.15;color:{NAVY}'>{l.replace('<r>',f'<span style=color:{RED}>').replace('</r>','</span>')}</div><br>" for l in lines)
    s=f"<div style='display:inline-block;background:{RED};color:#fff;border-radius:14px;padding:8px 22px;margin-top:14px;font-weight:700;font-size:36px'>{sub}</div>" if sub else ""
    tn=(TINT if tint else '')+(logo_for(photo) if logo else '')
    ist=IMGT if tint else ''
    return f"<body><img class=full src='{_img(photo)}' style='{ist}'>{tn}<div style='position:absolute;left:60px;right:60px;top:380px;text-align:center'>{ls}{s}</div></body>"

def stack(photo, top, pill, bottom, tag=None, tint=False, logo=False):
    """C. Photo + giant white stacked text + red pill keyword. Tier list / must-know."""
    t=f"<div style='display:inline-block;background:#FFD23F;color:{NAVY};font-weight:800;font-size:34px;padding:6px 18px;border-radius:8px;margin-top:18px'>{tag}</div>" if tag else ""
    W="font-weight:900;font-size:112px;line-height:.98;color:#fff;letter-spacing:-3px;text-transform:uppercase"
    return f"""<body><img class=full src='{_img(photo)}' style='{IMGT if tint else ""}'>{TINT if tint else "<div class=sh></div>"}{logo_for(photo) if logo else ""}<div style='position:absolute;left:60px;right:60px;top:380px;text-align:center'>
<div style='{W}'>{top}</div>
<div style='display:inline-block;background:#fff;border-radius:24px;padding:4px 30px;margin:12px 0'><span style='{W};color:{RED}'>{pill}</span></div>
<div style='{W}'>{bottom}</div>{t}</div></body>"""

def hinomaru(tag, head, sub):
    """D. Navy + red circle (current house style). Cheat sheet."""
    return f"""<body style='background:{NAVY};color:{CREAM}'><div style='position:absolute;width:560px;height:560px;border-radius:50%;background:{RED};right:-160px;top:-140px'></div>
<div style='position:absolute;left:70px;right:70px;top:420px;text-align:center'><span style='background:{RED};color:#fff;font-weight:800;font-size:32px;padding:8px 18px;border-radius:8px'>{tag}</span>
<div style='font-weight:900;font-size:92px;line-height:1.05;margin-top:36px'>{head}</div><div style='font-size:40px;color:#cfd5e6;margin-top:28px'>{sub}</div></div></body>"""

def kanji(k, romaji, arti, hook, photo=None):
    """E. Giant kanji on red. Blok teks di tengah vertikal (Nana 10 Des: "kurang center")."""
    bg=f"<img class=full src='{_img(photo)}' style='opacity:.22;mix-blend-mode:luminosity;filter:grayscale(1) contrast(1.1)'>" if photo else ""
    return f"""<body style='background:{RED};color:#fff'>{bg}<div style='position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center'>
<div style='font-family:"Noto Sans CJK JP";font-weight:900;font-size:{300 if len(k)<=2 else 250}px;line-height:1;color:#fff'>{k}</div>
<div style='font-weight:700;font-size:48px;margin-top:30px;letter-spacing:2px'>{romaji}</div>
<div style='font-weight:900;font-size:76px;margin-top:10px'>{arti}</div>
<div style='display:inline-block;margin-top:40px;background:{NAVY};color:#fff;font-weight:700;font-size:38px;padding:14px 30px;border-radius:14px'>{hook}</div></div></body>"""

def panas(photo, label, top, big, bottom, tint=.38, pos="50% 50%"):
    """F. BERITA PANAS (gaya Nana 13 Des: judul raksasa + stiker merah miring). Foto biru navy tipis biar kejadiannya kelihatan."""
    W="font-weight:900;color:#fff;letter-spacing:-3px;text-transform:uppercase;text-shadow:0 6px 30px rgba(10,14,30,.55)"
    return f"""<body><img class=full src='{_img(photo)}' style='object-position:{pos};filter:saturate(.8) contrast(1.05)'>
<div style='position:absolute;inset:0;background:rgba(27,35,64,{tint})'></div><div style='position:absolute;left:50px;right:50px;top:50%;transform:translateY(-50%);text-align:center'>
<div style='display:inline-block;background:{RED};color:#fff;font-weight:900;font-size:50px;padding:12px 34px;border-radius:12px;transform:rotate(-5deg);box-shadow:0 10px 30px rgba(0,0,0,.35);margin-bottom:44px'>{label}</div>
<div style='{W};font-size:96px;line-height:1'>{top}</div>
<div style='{W};font-size:236px;line-height:.98;letter-spacing:-9px'>{big}</div>
<div style='display:inline-block;background:#fff;color:{NAVY};border-radius:18px;padding:14px 32px;margin-top:34px;font-weight:800;font-size:48px;line-height:1.2'>{bottom}</div></div></body>"""

async def render(slides, out):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for path, body in zip(out, slides):
            await pg.set_content(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head>{body}</html>")
            await pg.wait_for_timeout(200); await pg.screenshot(path=path)
        await b.close()
