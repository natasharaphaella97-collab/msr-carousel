# gen29 (27 Des 2026): KERJA INDONESIA vs JEPANG (versus, sudut tempat kerja; vs01 revisi skor 54) + TABEL SITUASI minta tolong senpai.
# Base gen28 (text/cta/check/awas + tabel) + gen9 versus().
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
SCR = sys.argv[1]
g27 = {}; exec(open("/home/claude/nanihongo/gen27.py").read().split("\nPOSTS = {")[0], g27)
CSS, text, cta, check, awas, jawab = g27['CSS'], g27['text'], g27['cta'], g27['check'], g27['awas'], g27['jawab']
C, PH, PINK = g27['C'], g27['PH'], g27['PINK']
sys.argv = [sys.argv[0], SCR]
g14 = {}; exec(open("/home/claude/nanihongo/gen14.py").read().split("\nPOSTS = {")[0], g14)
tabel = g14['tabel']
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"; GRAY = "#7A8199"
JF = 'font-family:"Noto Sans CJK JP",Poppins'

def dulunanti(tag, rows):
    """FORMAT BARU: per aspek, kiri MAGANG (abu) vs kanan IKUSEI 2027 (merah). rows: (aspek, magang, ikusei)"""
    out = ""
    for asp, a, b in rows:
        out += f"""<div style='margin-top:40px'><div style='font-size:40px;font-weight:900;color:{NAVY};margin-bottom:10px'>{asp}</div>
<div style='display:flex;gap:16px'>
<div style='flex:1;background:#E4E1DA;border-radius:20px;padding:24px 24px;font-size:37px;font-weight:700;color:#4A5068;line-height:1.25'>{a}</div>
<div style='flex:1;background:{RED};border-radius:20px;padding:24px 24px;font-size:37px;font-weight:800;color:#fff;line-height:1.25;box-shadow:6px 6px 0 {NAVY}'>{b}</div></div></div>"""
    hdr = f"""<div style='display:flex;gap:16px;margin-top:22px'>
<div style='flex:1;text-align:center;background:#fff;border:4px solid {GRAY};border-radius:18px;padding:8px'><div style='font-size:30px;font-weight:900;color:{GRAY}'>MAGANG (DULU)</div><div style='{JF};font-size:36px;font-weight:900;color:{GRAY}'>技能実習</div></div>
<div style='flex:1;text-align:center;background:#fff;border:4px solid {RED};border-radius:18px;padding:8px'><div style='font-size:30px;font-weight:900;color:{RED}'>IKUSEI (1 APR 2027)</div><div style='{JF};font-size:36px;font-weight:900;color:{RED}'>育成就労</div></div></div>"""
    return f"<body><div class='pad' style='top:90px'><span class='tag'>{tag}</span>{hdr}{out}</div></body>"

g9 = {}; exec(open("/home/claude/nanihongo/gen9.py").read().split("\nPOSTS = {")[0], g9)
versus = g9['versus']

POSTS = {
# 6 Jan 10:00 — Kerja di Jepang: 6 beda kebiasaan kerja Indonesia vs Jepang (versus; Indo vs Jepang 11 Des revisi skor 54 / reach 359).
"vs02-kerja-indo-jepang": (
 C.kanji("職場", "shokuba", "Tempat kerja", "Kerja di Indo vs Jepang: 6 beda", PH + "unsplash_1589793463357-5fb813435467.jpg"),
 [
 text("Rajin aja nggak cukup. " + PINK.format("Yang bikin ditegur justru kebiasaan kecil."), "Ini 6 hal yang biasa di kerjaan Indonesia, tapi di Jepang bisa bikin senpai kesel. Lengkap sama kalimat Jepangnya.", dark=True, top=300),
 versus("BEDA 1–2", [("Jam masuk", "Datang pas jam masuk", "Datang 5–10 menit lebih awal, udah siap", "Bakal telat? Kabari sebelum jam masuk: 遅れます (okuremasu)"), ("Izin sakit", "Chat ke atasan, beres", "Banyak tempat kerja minta telepon langsung", "体調が悪いので休みます = badan nggak enak, saya izin")]),
 versus("BEDA 3–4", [("Ada masalah kecil", "Beresin sendiri dulu", "Lapor saat itu juga, sekecil apa pun", "報連相 (hourensou) = lapor, kabari, konsultasi"), ("Nggak paham", "Angguk dulu, nanti tanya temen", "Tanya ulang saat itu juga", "もう一度お願いします = tolong sekali lagi")]),
 versus("BEDA 5–6", [("Salah kerja", "Minta maaf sambil senyum biar cair", "Minta maaf serius + bilang langkah benerinnya", "すぐ直します (sugu naoshimasu) = langsung saya benerin"), ("Pulang duluan", "Langsung cabut", "Pamit ke yang masih kerja", "お先に失礼します = saya pulang duluan ya")]),
 check("SCREENSHOT INI", "Di tempat kerja Jepang:", ["Datang 5–10 menit awal", "Sakit? Telepon sebelum masuk", "Lapor masalah saat itu juga", "Nggak paham? Tanya ulang", "Pulang: お先に失礼します"], dark=False),
 cta("Dari 6 ini, mana yang paling susah buat kamu?", "Jawab angka 1–6. Kirim ke temen yang lagi di LPK."),
 ]),
# 6 Jan 20:00 — TABEL SITUASI minta tolong senpai (urusan rutin harian; instruksi senpai 53, minta tolong levels 48).
"ts10-minta-tolong-senpai": (
 C.sticker(PH + "unsplash_1652211955967-99c892925469.jpg", ["Baru kerja di Jepang?", "<r>8 kalimat</r> buat", "minta tolong senpai"], "Simpan, kepake tiap hari", logo=True),
 [
 tabel("Minta tolong ke senpai di kerja", [
  ("お忙しいところすみません", "oisogashii tokoro sumimasen", "Maaf ganggu pas lagi sibuk"),
  ("ちょっといいですか", "chotto ii desu ka", "Boleh minta waktu sebentar?"),
  ("やり方を見せてください", "yarikata o misete kudasai", "Tolong contohin caranya"),
  ("手伝っていただけますか", "tetsudatte itadakemasu ka", "Bisa tolong bantu saya?"),
  ("これはどこに置けばいいですか", "kore wa doko ni okeba ii desu ka", "Ini ditaruh di mana?"),
  ("次は何をすればいいですか", "tsugi wa nani o sureba ii desu ka", "Habis ini saya ngapain?"),
  ("メモしてもいいですか", "memo shite mo ii desu ka", "Boleh saya catat?"),
  ("助かりました", "tasukarimashita", "Makasih, sangat terbantu"),
 ]),
 awas("AWAS KEDENGERAN NYURUH", [
  ("✕ KAYAK NYURUH", "手伝って！", "tetsudatte!", "= Bantuin! (cuma ke temen akrab)", RED),
  ("✓ AMAN KE SENPAI", "手伝っていただけますか", "tetsudatte itadakemasu ka", "= Bisa tolong bantu saya?", GREEN)],
  "Abis dibantu, tutup pakai ありがとうございました、助かりました. Senpai jadi seneng bantu lagi."),
 cta("Senpai lagi sibuk. Kamu buka pakai A atau B?", "A. <span class='jp'>ちょっと！</span><br>B. <span class='jp'>お忙しいところすみません</span><br><br>Jawab A/B. Kirim ke temen yang baru mulai kerja di Jepang."),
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
                await pg.wait_for_timeout(250)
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
