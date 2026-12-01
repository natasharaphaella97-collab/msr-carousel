import asyncio
from playwright.async_api import async_playwright
src = open('/home/claude/nanihongo/cs/gen2.py').read().split('async def main')[0]
ns = {}; exec(src, ns)
CSS, cover, text, cta, vocab = ns['CSS'], ns['cover'], ns['text'], ns['cta'], ns['vocab']
g = {}; exec(open('/home/claude/nanihongo/batch/gen.py').read().split('T = "KERJA')[0], g); rows = g['rows']
CSS += '.row{padding-top:22px!important;padding-bottom:22px!important}'
R = "<span class='red'>{}</span>"; PINK = "<span style='color:#FF4D5E'>{}</span>"
CSS += """.cr{display:flex;gap:34px;align-items:center;border-bottom:3px solid #1B2340;padding:26px 0}
.cd{flex:0 0 250px;background:#C8102E;color:#F6F1E7;font-weight:900;font-size:40px;text-align:center;padding:18px 0;border-radius:14px}
.cn{font-weight:900;font-size:50px;color:#1B2340;line-height:1.1}.cs{font-size:32px;color:#4A5A86;margin-top:6px}.cs b{color:#C8102E;font-weight:700}"""
def cal(items):
    r="".join(f"<div class='cr'><div class='cd'>{d}</div><div><div class='cn'>{n}</div><div class='cs'><b>{j}</b> · {w}</div></div></div>" for d,j,n,w in items)
    return f"<body><div class='pad' style='top:150px'><span class='tag'>KALENDER DESEMBER 2026</span><div style='margin-top:30px'>{r}</div></div></body>"
slides = [
 cover("DESEMBER 2026", "5 event Desember di Jepang yang " + PINK.format("wajib") + " kamu datangi.", "Simpan tanggalnya. Banyak yang gratis."),
 text("Desember = musim " + R.format("年末") + " (nenmatsu).", "Akhir tahun di Jepang penuh matsuri, iluminasi dan pasar tahunan.", "Pas buat hari libur kerja, dan banyak yang masuknya gratis.", tag="KENAPA DESEMBER"),
 cal([("2–3 DES","秩父夜祭","Chichibu Yomatsuri","Saitama"),("s/d 25 DES","クリスマス市","Christmas Market","Tokyo &amp; Sapporo"),("15–18 DES","おん祭","Kasuga On-matsuri","Nara"),("17–19 DES","羽子板市","Hagoita-ichi","Sensoji, Asakusa"),("31 DES","除夜の鐘","Joya no Kane","Kuil di seluruh Jepang")]),
 text("Chichibu " + R.format("Yomatsuri."), "Salah satu dari 3 festival kereta hias terbesar di Jepang, ditutup kembang api musim dingin.", "Gratis. ±80 menit kereta dari Ikebukuro. Malam puncaknya 3 Des.", tag="2–3 DES · SAITAMA"),
 text("Christmas " + R.format("Market."), "Tokyo: Shin-Toyosu (20 Nov–25 Des) dan Shiba Park dekat Tokyo Tower (4–25 Des).", "Tiket ¥1.000–2.000 tergantung hari. Sapporo (Odori Park): sampai 25 Des.", tag="TOKYO &amp; SAPPORO"),
 text("Hagoita-" + R.format("ichi."), "Pasar akhir tahun di Sensoji: ±10.000 hagoita (raket kayu hias) dipajang.", "Masuk gratis. Jam 9:00–19:30, hari terakhir sampai 19:00.", tag="17–19 DES · ASAKUSA"),
 text("Kasuga Wakamiya " + R.format("On-matsuri."), "Festival di Nara yang jalan sejak tahun 1136. Ada tari dan musik kuno.", "Acara utamanya tanggal 17 Des. Gratis ditonton.", tag="15–18 DES · NARA"),
 vocab("KOSAKATA AKHIR TAHUN", [("年末","nenmatsu","Akhir tahun"),("お祭り","omatsuri","Festival"),("屋台","yatai","Kios makanan"),("入場無料","nyuujou muryou","Masuk gratis"),("良いお年を","yoi otoshi wo","Selamat tahun baru")]),
 cta("Event mana yang mau kamu datangi?", "Tulis namanya di komen."),
]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1350})
        for i, body in enumerate(slides, 1):
            await pg.set_content(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head>{body}</html>")
            await pg.wait_for_timeout(150); await pg.screenshot(path=f"s{i}.png")
        await b.close()
asyncio.run(main())
