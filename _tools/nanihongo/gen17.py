# gen17 (14 Des 2026): GEMPA (survival + checklist, format baru MOCK NOTIF HP 緊急地震速報) + TABEL SITUASI potong rambut (foto Unsplash). Base gen16.
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
SCR = sys.argv[1]
g15 = {}; exec(open("/home/claude/nanihongo/gen15.py").read().split("\nPOSTS = {")[0], g15)
CSS, text, cta, vocab, check = g15['CSS'], g15['text'], g15['cta'], g15['vocab'], g15['check']
R, PINK, timeline = g15['R'], g15['PINK'], g15['timeline']
g12 = {}; exec(open("/home/claude/nanihongo/gen12.py").read().split("\nPOSTS = {")[0], g12)
hitung = g12['hitung']
import covers as C
PH = "/home/claude/nanihongo/photos/"
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"

def kartued(tag, head, note):
    """FORMAT BARU: mock kartu ED re-entry dengan kotak dicentang + panah penjelasan."""
    return f"""<body><div class='pad' style='top:110px'><span class='tag'>{tag}</span>
<div class='h2' style='margin-top:22px;font-size:58px'>{head}</div>
<div style='margin-top:34px;background:#fff;border:4px solid {NAVY};border-radius:22px;padding:30px 34px;box-shadow:10px 10px 0 {NAVY}'>
<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:3px dashed {NAVY};padding-bottom:16px'>
<div class='jp' style='font-family:"Noto Sans CJK JP";font-weight:900;font-size:40px;color:{NAVY}'>再入国出国用EDカード</div>
<div style='font-size:28px;font-weight:800;color:#fff;background:{NAVY};padding:6px 14px;border-radius:8px'>EMBARKATION</div></div>
<div style='font-size:30px;color:#6B7390;font-weight:700;margin-top:18px'>Nama · No. paspor · Tanggal lahir ...</div>
<div style='display:flex;gap:22px;align-items:center;margin-top:26px;background:#FFF3C4;border:4px solid {RED};border-radius:16px;padding:22px'>
<div style='flex:0 0 74px;height:74px;border:5px solid {NAVY};border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:62px;font-weight:900;color:{RED}'>✓</div>
<div><div class='jp' style='font-family:"Noto Sans CJK JP";font-weight:900;font-size:32px;color:{NAVY};line-height:1.3;white-space:normal'>一時的な出国であり、再入国する予定です</div>
<div style='font-size:30px;font-weight:700;color:{RED};margin-top:6px'>= Keluar sementara, nanti masuk lagi</div></div></div>
</div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:24px 28px;font-size:36px;line-height:1.4;margin-top:44px'>{note}</div></div></body>"""

def chat2(tag, label, msgs, note=None):
    """chat LINE, avatar lawan bicara pakai label bebas"""
    out = ""
    for w, jp, ar in msgs:
        if w == 'a':
            out += f"""<div style='display:flex;gap:16px;align-items:flex-start;margin:34px 0'><div style='width:84px;height:84px;border-radius:50%;background:{NAVY};color:#fff;font-weight:800;font-size:28px;display:flex;align-items:center;justify-content:center;flex:0 0 84px;font-family:"Noto Sans CJK JP"'>{label}</div>
<div style='max-width:820px'><div class='jp' style='background:#fff;border-radius:8px 30px 30px 30px;padding:22px 28px;font-size:46px;font-weight:700;color:{NAVY};line-height:1.4;white-space:normal'>{jp}</div><div style='font-size:34px;color:#4A5A86;margin:8px 0 0 10px;font-weight:600'>{ar}</div></div></div>"""
        else:
            out += f"""<div style='display:flex;justify-content:flex-end;margin:34px 0'><div style='max-width:860px'><div class='jp' style='background:#8DE055;border-radius:30px 8px 30px 30px;padding:22px 28px;font-size:46px;font-weight:700;color:#14260A;line-height:1.4;white-space:normal'>{jp}</div><div style='font-size:34px;color:{RED};margin:8px 10px 0 0;font-weight:700;text-align:right'>{ar}</div></div></div>"""
    n = f"<div style='background:{NAVY};color:#fff;border-radius:18px;padding:22px 28px;font-size:34px;line-height:1.4;margin-top:30px'>{note}</div>" if note else ""
    return f"<body style='background:#A7B9D6'><div class='pad' style='top:110px'><span class='tag'>{tag}</span><div style='margin-top:10px'>{out}</div>{n}</div></body>"

g14 = {}; exec(open("/home/claude/nanihongo/gen14.py").read().split("\nPOSTS = {")[0], g14)
tabel, awas = g14['tabel'], g14['awas']

def notif(tag, head, note):
    """FORMAT BARU: mock layar HP dengan notifikasi 緊急地震速報 + arti tiap baris."""
    return f"""<body><div class='pad' style='top:100px'><span class='tag'>{tag}</span>
<div class='h2' style='margin-top:22px;font-size:58px'>{head}</div>
<div style='margin:34px auto 0;width:820px;background:#111827;border-radius:56px;padding:40px 34px 46px;border:8px solid #2A3350'>
<div style='color:#fff;font-size:30px;font-weight:700;text-align:center;opacity:.8'>12:34</div>
<div style='margin-top:24px;background:#F4F4F6;border-radius:30px;padding:26px 28px'>
<div style='display:flex;align-items:center;gap:14px'><span style='background:{RED};color:#fff;font-weight:900;font-size:30px;padding:4px 14px;border-radius:8px'>⚠ 緊急速報</span><span style='font-size:28px;color:#555;font-weight:700'>sekarang</span></div>
<div class='jp' style='font-family:"Noto Sans CJK JP";font-weight:900;font-size:50px;color:{NAVY};margin-top:16px'>緊急地震速報</div>
<div style='font-size:30px;color:{RED};font-weight:700'>kinkyuu jishin sokuhou = peringatan dini gempa</div>
<div class='jp' style='font-family:"Noto Sans CJK JP";font-weight:800;font-size:40px;color:{NAVY};margin-top:14px;white-space:normal;line-height:1.3'>強い揺れに備えてください</div>
<div style='font-size:30px;color:{RED};font-weight:700'>= Siap-siap, guncangan kuat</div></div></div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:22px 28px;font-size:34px;line-height:1.4;margin-top:34px'>{note}</div></div></body>"""

POSTS = {
# 24 Des 10:00 — SURVIVAL (pemenang ke-3: apotek, darurat share 19) + CHECKLIST + format baru MOCK NOTIF HP
"sv01-gempa": (
 C.kanji("地震", "jishin", "Gempa di Jepang", "HP bunyi kenceng? Ini artinya", PH + "unsplash_1778417652863-db11d26d316b.jpg"),
 [
 text("HP tiba-tiba bunyi kenceng, " + PINK.format("semua HP di ruangan ikut bunyi."), "Itu bukan error. Itu peringatan gempa, dan kamu cuma punya beberapa detik.", dark=True, top=330),
 text("Di Jepang gempa itu " + R.format("hal biasa."), "Yang bikin bahaya bukan cuma guncangannya, tapi panik dan nggak ngerti tulisan di HP. Kenalin dulu bunyinya, biar badanmu langsung gerak."),
 notif("LAYAR HP-MU", "Kalau muncul ini:", "Jangan lari keluar pas lagi goyang. Lindungi kepala di tempat."),
 timeline("PAS LAGI GOYANG", "3 langkah, hafalin", [
  ("TURUN", "まず低く (mazu hikuku)", "Turun, rendahin badan", RED),
  ("LINDUNGI", "頭を守り (atama o mamori)", "Lindungi kepala, masuk ke bawah meja", RED),
  ("DIAM", "動かない (ugokanai)", "Jangan gerak sampai goyang berhenti", NAVY),
  ("SESUDAHNYA", "Cek api & pintu", "Matiin kompor, buka pintu buat jalan keluar", GREEN),
 ]),
 vocab("KATA & KALIMAT DARURAT", [("避難所はどこですか", "hinanjo wa doko desu ka", "Tempat ngungsi di mana?"), ("けがをしています", "kega o shite imasu", "Ada yang luka"), ("余震 / 津波", "yoshin / tsunami", "gempa susulan / tsunami"), ("やさしい日本語でお願いします", "yasashii nihongo de onegai shimasu", "Tolong pakai Jepang yang gampang")]),
 check("SCREENSHOT INI", "Siapin dari sekarang:", ["Install app Safety tips (gratis)", "Cek 避難所 dekat asrama", "171 = titip pesan suara", "Tas: air, senter, powerbank", "Fotokopi paspor & 在留カード"], dark=False),
 cta("HP bunyi <span class='jp'>緊急地震速報</span>. Kamu A. lari keluar atau B. lindungi kepala di tempat?", "Jawab A/B. Kirim ke temen yang lagi di Jepang."),
 ]),
# 24 Des 20:00 — TABEL SITUASI ke-3 minggu ini: potong rambut (foto Unsplash barbershop Jepang)
"ts05-potong-rambut": (
 C.sticker(PH + "unsplash_1779703056737-7f327f484fda.jpg", ["Potong rambut", "di Jepang?", "Ini <r>8 kalimat</r>-nya"], "biar nggak pulang kependekan", logo=True),
 [
 tabel("Di salon / barbershop", [
  ("カットをお願いします", "katto o onegai shimasu", "Mau potong rambut"),
  ("予約なしでも大丈夫ですか", "yoyaku nashi demo daijoubu desu ka", "Tanpa reservasi bisa?"),
  ("この写真みたいにしてください", "kono shashin mitai ni shite kudasai", "Bikin kayak foto ini"),
  ("3センチぐらい切ってください", "san senchi gurai kitte kudasai", "Potong sekitar 3 cm"),
  ("横は短くしてください", "yoko wa mijikaku shite kudasai", "Samping dipendekin"),
  ("前髪はそのままでお願いします", "maegami wa sono mama de onegai shimasu", "Poni biarin aja"),
  ("軽くしてください", "karuku shite kudasai", "Tolong ditipisin"),
  ("シャンプーはなしでいいです", "shanpuu wa nashi de ii desu", "Nggak usah keramas"),
 ]),
 awas("AWAS KEPENDEKAN", [
  ("✕ RISIKO", "短くしてください", "mijikaku shite kudasai", "= Pendekin (pendeknya versi tukang cukur!)", RED),
  ("✓ AMAN", "1センチだけ切ってください", "issenchi dake kitte kudasai", "= Potong 1 cm aja", GREEN)],
  "Sebut ukuran pakai センチ (senchi = cm) + tunjukin foto di HP. Lebih aman daripada cuma bilang 'pendek'."),
 cta("Potong rambut di Jepang: A. barbershop murah atau B. salon?", "Jawab A/B. Kirim ke temen yang lagi di Jepang."),
 ]),
}

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1350})
        for name, (cov, slides) in POSTS.items():
            d = f"/home/claude/msr-carousel/nanihongo-{name}"; os.makedirs(d, exist_ok=True)
            for i, (css, body) in enumerate([(C.CSS, cov)] + [(CSS, s) for s in slides], 1):
                await pg.set_content(f"<html><head><meta charset='utf-8'><style>{css}</style></head>{body}</html>")
                await pg.wait_for_timeout(200)
                ov = await pg.evaluate("()=>{const o=[];document.querySelectorAll('body *').forEach(e=>{if(e.tagName=='IMG'||e.classList.contains('sh')||e.classList.contains('sun'))return;const r=e.getBoundingClientRect();if(r.width&&(r.right>1062||r.left<18||r.bottom>1340||(e.scrollWidth>e.clientWidth+2&&e.clientWidth>0)))o.push(e.tagName+'.'+e.className+':'+Math.round(r.left)+','+Math.round(r.right)+','+Math.round(r.bottom)+' sw'+e.scrollWidth+'/'+e.clientWidth)});return o.slice(0,6)}")
                if ov: print(name, i, ov)
                await pg.screenshot(path=f"{d}/s{i}.png")
                Image.open(f"{d}/s{i}.png").convert("RGB").save(f"{d}/s{i}.jpg", quality=92); os.remove(f"{d}/s{i}.png")
        await b.close()
asyncio.run(main())
for name, (cov, slides) in POSTS.items():
    n = len(slides) + 1; ims = [Image.open(f"/home/claude/msr-carousel/nanihongo-{name}/s{i}.jpg").resize((360,450)) for i in range(1, n+1)]
    c = Image.new('RGB', (360*4, 450*((n+3)//4)), 'white')
    for k, im in enumerate(ims): c.paste(im, ((k%4)*360, (k//4)*450))
    c.save(f"{SCR}/{name}.jpg")
print("ok")
