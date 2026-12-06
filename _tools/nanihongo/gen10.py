# gen10 (6 Des 2026): MITOS vs FAKTA kerja + nolak ada levelnya. Base gen9 (5 Des 2026, arahan Nana: ganti cepat + coba tipe baru): SALAH vs BENAR, KUIS kanji, INDONESIA vs JEPANG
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


def mitosfakta(tag, items):
    """items: (mitos, fakta)"""
    out = ""
    for m, f in items:
        out += f"""<div style='padding:24px 0 30px;border-bottom:3px solid {NAVY}'>
<div style='display:flex;gap:20px;align-items:flex-start'><span style='background:{RED};color:#fff;font-weight:900;font-size:30px;padding:8px 16px;border-radius:10px;flex:0 0 auto'>MITOS</span>
<div style='font-size:46px;font-weight:800;color:#8A90A6;text-decoration:line-through;text-decoration-color:{RED};text-decoration-thickness:4px;line-height:1.2'>{m}</div></div>
<div style='display:flex;gap:20px;align-items:flex-start;margin-top:20px'><span style='background:{GREEN};color:#fff;font-weight:900;font-size:30px;padding:8px 16px;border-radius:10px;flex:0 0 auto'>FAKTA</span>
<div style='font-size:40px;font-weight:700;color:{NAVY};line-height:1.3'>{f}</div></div></div>"""
    return f"<body><div class='pad' style='top:120px'><span class='tag'>{tag}</span><div style='margin-top:14px'>{out}</div></div></body>"

POSTS = {
# 16 Des 10:00 — MITOS vs FAKTA kerja (format baru)
"mf01-mitos-kerja": (
 C.sticker(PH + "p_tokyo_izakaya.jpg", ["6 mitos", "<r>kerja di Jepang</r>", "yang bikin rugi"], "Nomor 1 paling sering"),
 [
 text("Kata temen " + R.format("belum tentu aturan."), "Banyak info kerja di Jepang cuma katanya-katanya. Ini 6 mitos yang paling sering kedengeran, plus faktanya."),
 mitosfakta("MITOS vs FAKTA 1–2", [("Gaji ¥200rb masuk rekening utuh", "Dipotong pajak &amp; asuransi ±¥33rb/bulan. Lihat " + J.format("手取り") + " (tedori) = gaji bersih."), ("Tahun ke-2 gaji bersihnya sama", "Mulai Juni tahun ke-2 ada " + J.format("住民税") + " (juuminzei) = pajak penduduk.")]),
 mitosfakta("MITOS vs FAKTA 3–4", [("Asrama boleh dipotong berapa aja", "Selain pajak &amp; asuransi, potongan wajib ada perjanjian tertulis " + J.format("労使協定") + "."), ("Lembur dibayar sama kayak jam biasa", "Lembur dibayar minimal +25%. " + J.format("残業") + " (zangyou) = lembur.")]),
 mitosfakta("MITOS vs FAKTA 5–6", [("Gagal JFT-Basic, besoknya tes lagi", "Harus jeda 45 hari sebelum tes ulang."), ("Wajib punya ijazah SMA", "Aturan imigrasi SSW nggak netapin ijazah. Yang dinilai tes skill &amp; bahasa. Perusahaan bisa punya syarat sendiri.")]),
 check("SCREENSHOT INI", "Sebelum berangkat:", ["Hitung dari 手取り", "Siapin 住民税 tahun ke-2", "Potongan asrama tertulis", "Lembur minimal +25%", "Gagal JFT? Jeda 45 hari"], dark=False),
 cta("Mitos mana yang dulu kamu percaya?", "Jawab angkanya 1–6. Kirim ke temen yang lagi di LPK."),
 ]),
# 16 Des 20:00 — NOLAK ADA LEVELNYA (cheat sheet sosial, sub-tipe pemenang)
"nl01-nolak-levels": (
 C.kanji("無理", "muri", "Nggak bisa", "Nolak juga ada levelnya", PH + "p_kyoto_ninenzaka_dusk.jpg"),
 [
 text("Nolak di Jepang " + R.format("ada levelnya."), "Bilang 無理 ke atasan bisa kedengeran ketus. Orang Jepang jarang nolak langsung. Pilih level yang pas."),
 vocab("KE TEMEN", [("無理", "muri", "nggak bisa"), ("いらない", "iranai", "nggak perlu / nggak mau"), ("また今度ね", "mata kondo ne", "lain kali ya"), ("ごめん、ちょっと…", "gomen, chotto", "sori, agak… (nggak bisa)")]),
 vocab("SOPAN", [("大丈夫です", "daijoubu desu", "nggak usah, makasih"), ("結構です", "kekkou desu", "nggak usah (agak tegas)"), ("今日はちょっと…", "kyou wa chotto", "hari ini agak…"), ("遠慮しておきます", "enryo shite okimasu", "saya lewatin dulu")]),
 vocab("FORMAL / KERJA", [("せっかくですが", "sekkaku desu ga", "sayang banget, padahal udah diajak…"), ("申し訳ありませんが", "moushiwake arimasen ga", "mohon maaf, tapi…"), ("今回は見送ります", "konkai wa miokurimasu", "kali ini saya lewatin"), ("考えておきます", "kangaete okimasu", "saya pikirin dulu (sering = nggak)")]),
 vocab("RUMUS KE ATASAN", [("せっかくですが", "sekkaku desu ga", "1. buka: sayang banget…"), ("今日は用事があります", "kyou wa youji ga arimasu", "2. alasan: hari ini ada urusan"), ("また誘ってください", "mata sasotte kudasai", "3. tutup: ajak lagi ya")]),
 check("SCREENSHOT INI", "Ke atasan, nolak pakai:", ["せっかくですが…", "申し訳ありませんが…", "+ alasan singkat", "また誘ってください", "Jangan 無理です doang"], dark=False),
 cta("Nolak ajakan atasan, kamu pilih A atau B?", "A. 無理です / B. せっかくですが… Jawab A/B di komen. Save dulu."),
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
