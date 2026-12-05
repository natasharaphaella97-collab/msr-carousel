# Format baru (5 Des 2026, arahan Nana: ganti cepat + coba tipe baru): SALAH vs BENAR, KUIS kanji, INDONESIA vs JEPANG
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
ns = {}; exec(open("/home/claude/nanihongo/gen6.py").read().split("POSTS = {")[0], ns)
CSS, text, cta, vocab, check = ns['CSS'], ns['text'], ns['cta'], ns['vocab'], ns['check']
R, PINK, J = ns['R'], ns['PINK'], ns['J']
import covers as C
PH = "/home/claude/nanihongo/photos/"
SCR = sys.argv[1]
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"

def salahbenar(tag, pairs):
    """pairs: (salah_jp, salah_ro, benar_jp, benar_ro, note)"""
    out = ""
    for sj, sr, bj, br, note in pairs:
        out += f"""<div style='border-bottom:3px solid {NAVY};padding:26px 0 30px'>
<div style='display:flex;gap:22px;align-items:center'><span style='background:{RED};color:#fff;font-weight:900;font-size:40px;width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:0 0 64px'>✕</span>
<div><div class='jp' style='font-size:54px;font-weight:900;color:#8A90A6;text-decoration:line-through;text-decoration-color:{RED};text-decoration-thickness:5px'>{sj}</div><div style='font-size:30px;color:#8A90A6;font-weight:600'>{sr}</div></div></div>
<div style='display:flex;gap:22px;align-items:center;margin-top:18px'><span style='background:{GREEN};color:#fff;font-weight:900;font-size:40px;width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:0 0 64px'>✓</span>
<div><div class='jp' style='font-size:54px;font-weight:900;color:{NAVY}'>{bj}</div><div style='font-size:30px;color:{RED};font-weight:700'>{br}</div></div></div>
<div style='font-size:32px;color:{NAVY};margin-top:16px;line-height:1.35'>{note}</div></div>"""
    return f"<body><div class='pad' style='top:120px'><span class='tag'>{tag}</span><div style='margin-top:14px'>{out}</div></div></body>"

def quiz(no, k, a, b):
    return f"""<body class='cover'><div class='pad' style='top:260px;text-align:center;left:70px;right:70px'>
<span class='tag'>KUIS {no}/4</span>
<div class='jp' style='font-size:{230 if len(k)<=2 else (180 if len(k)==3 else 150)}px;font-weight:900;color:#fff;margin-top:70px;line-height:1.1'>{k}</div>
<div style='font-size:44px;color:#cfd5e6;margin-top:30px;font-weight:700'>Artinya apa?</div>
<div style='display:flex;gap:24px;margin-top:40px;justify-content:center'>
<div style='background:#fff;color:{NAVY};font-weight:800;font-size:44px;padding:22px 34px;border-radius:18px'>A. {a}</div>
<div style='background:#fff;color:{NAVY};font-weight:800;font-size:44px;padding:22px 34px;border-radius:18px'>B. {b}</div></div>
<div style='font-size:34px;color:#FF4D5E;margin-top:44px;font-weight:700'>Jawab dulu dalam hati, jawaban di akhir →</div></div></body>"""

def versus(tag, items):
    """items: (judul, indo, jepang, kata)"""
    out = ""
    for t, i, j, w in items:
        out += f"""<div style='padding:22px 0 28px;border-bottom:3px solid {NAVY}'>
<div style='font-weight:900;font-size:50px;color:{NAVY}'>{t}</div>
<div style='display:flex;gap:18px;margin-top:16px'>
<div style='flex:1;background:#fff;border:3px solid {NAVY};border-radius:18px;padding:16px 20px'><div style='font-weight:800;font-size:30px;color:{RED}'>INDONESIA</div><div style='font-size:34px;font-weight:600;margin-top:6px;line-height:1.3'>{i}</div></div>
<div style='flex:1;background:{NAVY};border-radius:18px;padding:16px 20px;color:#F6F1E7'><div style='font-weight:800;font-size:30px;color:#FF4D5E'>JEPANG</div><div style='font-size:34px;font-weight:600;margin-top:6px;line-height:1.3'>{j}</div></div></div>
<div style='font-size:32px;margin-top:14px;color:{NAVY}'>{w}</div></div>"""
    return f"<body><div class='pad' style='top:110px'><span class='tag'>{tag}</span><div style='margin-top:10px'>{out}</div></div></body>"

POSTS = {
# 8 Des 20:00 — SALAH vs BENAR (ganti "belanja baju")
"sb01-kalimat-kasar": (
 C.sticker(PH + "p_tokyo_izakaya.jpg", ["6 kalimat ini", "<r>kedengeran kasar</r>", "ke atasan Jepang"], "Kamu sering pakai nggak?"),
 [
 text("Niatnya sopan, " + R.format("kedengerannya kasar."), "Bahasa Jepang ke temen sama ke atasan beda. Ini 6 kalimat yang sering kepakai salah, plus gantinya."),
 salahbenar("SALAH vs BENAR 1/3", [("ご苦労様です", "gokurousama desu", "お疲れ様です", "otsukaresama desu", "ご苦労様 biasanya dari atasan ke bawahan. Ke atasan pakai お疲れ様です."), ("わかった", "wakatta", "承知しました", "shouchi shimashita", "わかった buat temen. Ke atasan: わかりました atau 承知しました.")]),
 salahbenar("SALAH vs BENAR 2/3", [("ちょっと待って", "chotto matte", "少々お待ちください", "shoushou omachi kudasai", "Nyuruh tunggu pelanggan atau atasan? Pakai versi sopan."), ("何？", "nani?", "はい、何でしょうか", "hai, nan deshou ka", "Dipanggil atasan, jangan jawab 何？ doang.")]),
 salahbenar("SALAH vs BENAR 3/3", [("あなた", "anata", "田中さん", "tanaka-san", "Ke orang yang kamu tahu namanya, panggil <span style='white-space:nowrap'>nama + さん.</span>"), ("了解です", "ryoukai desu", "承知しました", "shouchi shimashita", "Banyak atasan anggap 了解 kurang sopan. Main aman pakai 承知しました.")]),
 check("SCREENSHOT INI", "Ke atasan, pakai:", ["お疲れ様です", "承知しました", "少々お待ちください", "はい、何でしょうか", "Nama + さん, bukan あなた"], dark=False),
 cta("Kamu pernah pakai yang ✕?", "Jawab PERNAH atau BELUM. Kirim ke temen yang mau kerja di Jepang."),
 ]),
# 10 Des 20:00 — KUIS kanji (ganti "check-in hotel")
"qz01-kuis-kanji": (
 C.kanji("禁止", "kinshi", "Dilarang", "Kuis: tebak 4 tanda ini", PH + "p_shinjuku_night.jpg"),
 [
 text("Kanji ini " + R.format("nempel di mana-mana."), "Di stasiun, toko, sampai lift. Coba tebak 4 tanda ini, jawabannya di slide akhir. Hitung berapa yang bener."),
 quiz(1, "無料", "Gratis", "Dilarang"),
 quiz(2, "故障中", "Lagi rusak", "Lagi diskon"),
 quiz(3, "立入禁止", "Pintu masuk", "Dilarang masuk"),
 quiz(4, "非常口", "Pintu darurat", "Pintu keluar biasa"),
 vocab("JAWABAN", [("無料", "muryou", "1. A, gratis"), ("故障中", "koshouchuu", "2. A, lagi rusak"), ("立入禁止", "tachiiri kinshi", "3. B, dilarang masuk"), ("非常口", "hijouguchi", "4. A, pintu darurat")]),
 text("Bonus: lihat " + PINK.format(J.format("禁止") + "?"), "禁止 (kinshi) = dilarang. 禁煙 (kin'en) = dilarang merokok, 撮影禁止 (satsuei kinshi) = dilarang foto. Lihat 禁止, berarti jangan.", dark=True),
 cta("Kamu bener berapa dari 4?", "Jawab angkanya di komen. Save buat liburan nanti."),
 ]),
# 11 Des 20:00 — INDONESIA vs JEPANG (ganti "perasaan")
"vs01-indo-jepang": (
 C.stack(PH + "p_kyoto_sannenzaka_day.jpg", "Indonesia vs Jepang", "BEDA", "6 kebiasaan", "BIAR NGGAK KAGET"),
 [
 text("Biasa di Indonesia, " + R.format("bisa bikin bingung di Jepang."), "Bukan soal mana yang lebih baik. Cuma beda kebiasaan, dan enak kalau tahu dari awal."),
 versus("BEDA 1–2", [("Janjian jam 7", "Telat dikit masih dimaklumi", "Datang 5–10 menit lebih awal", "Telat? Kabari dulu: 遅れます (okuremasu) = aku telat"), ("Bayar di kasir", "Uang dikasih ke tangan kasir", "Taruh di nampan kecil di meja kasir", "トレー (toree) = nampan uang")]),
 versus("BEDA 3–4", [("Di kereta", "Telponan biasa aja", "HP mode senyap, nggak telponan", "マナーモード (manaa moodo) = mode senyap"), ("Kasih tip", "Tip ke pelayan / tukang parkir", "Nggak ada budaya tip", "Kasih tip malah bisa bikin bingung")]),
 versus("BEDA 5–6", [("Buang sampah", "Tong sampah di mana-mana", "Jarang ada, sampah dibawa pulang", "ゴミ箱 (gomibako) = tong sampah"), ("Jajan", "Makan sambil jalan biasa", "Umumnya makan di tempat / dekat toko", "Apalagi di tempat rame")]),
 check("SCREENSHOT INI", "Di Jepang, biasain:", ["Datang 5–10 menit awal", "Uang taruh di nampan", "HP マナーモード di kereta", "Nggak usah kasih tip", "Bawa kantong buat sampah"], dark=False),
 cta("Dari 6 ini, mana yang paling susah buat kamu?", "Jawab angkanya 1–6 di komen. Kirim ke temen yang mau ke Jepang."),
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
                ov = await pg.evaluate("()=>{const o=[];document.querySelectorAll('body *').forEach(e=>{if(e.tagName=='IMG'||e.classList.contains('sh')||e.classList.contains('sun'))return;const r=e.getBoundingClientRect();if(r.width&&(r.right>1062||r.left<18||r.bottom>1340))o.push(e.tagName+'.'+e.className+':'+Math.round(r.left)+','+Math.round(r.right)+','+Math.round(r.bottom))});return o.slice(0,4)}")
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
