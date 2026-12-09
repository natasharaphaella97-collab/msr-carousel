# gen12 (9 Des 2026): checklist pulang for good + HITUNG SENDIRI (format baru) + CHAT LINE bubble ke atasan (format baru). Base gen11 (8 Des 2026): libur akhir tahun, KAKU vs NATURAL, 年末調整, tahun baru levels. Base gen10 (6 Des 2026): MITOS vs FAKTA kerja + nolak ada levelnya. Base gen9 (5 Des 2026, arahan Nana: ganti cepat + coba tipe baru): SALAH vs BENAR, KUIS kanji, INDONESIA vs JEPANG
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


def kakunatural(tag, pairs):
    """pairs: (kaku_jp, kaku_ro, natural_jp, natural_ro, note)"""
    out = ""
    for sj, sr, bj, br, note in pairs:
        out += f"""<div style='border-bottom:3px solid {NAVY};padding:24px 0 28px'>
<div style='display:flex;gap:20px;align-items:center'><span style='background:#8A90A6;color:#fff;font-weight:900;font-size:30px;padding:8px 14px;border-radius:10px;flex:0 0 auto'>KAKU</span>
<div><div class='jp' style='font-size:48px;font-weight:800;color:#8A90A6'>{sj}</div><div style='font-size:30px;color:#8A90A6;font-weight:600'>{sr}</div></div></div>
<div style='display:flex;gap:20px;align-items:center;margin-top:16px'><span style='background:{GREEN};color:#fff;font-weight:900;font-size:30px;padding:8px 14px;border-radius:10px;flex:0 0 auto'>NATURAL</span>
<div><div class='jp' style='font-size:52px;font-weight:900;color:{NAVY}'>{bj}</div><div style='font-size:30px;color:{RED};font-weight:700'>{br}</div></div></div>
<div style='font-size:32px;color:{NAVY};margin-top:14px;line-height:1.35'>{note}</div></div>"""
    return f"<body><div class='pad' style='top:110px'><span class='tag'>{tag}</span><div style='margin-top:10px'>{out}</div></div></body>"


def hitung(tag, head, rows, foot):
    """rows: (situasi, rumus, hasil)"""
    out = "".join(f"""<div style='display:flex;align-items:center;justify-content:space-between;gap:20px;padding:24px 0;border-bottom:3px solid {NAVY}'>
<div><div style='font-size:42px;font-weight:800;color:{NAVY};line-height:1.2'>{s}</div><div style='font-size:32px;color:{RED};font-weight:700;margin-top:6px'>{r}</div></div>
<div style='background:{NAVY};color:#fff;font-weight:900;font-size:56px;padding:12px 24px;border-radius:16px;flex:0 0 auto'>{h}</div></div>""" for s, r, h in rows)
    return f"<body><div class='pad' style='top:120px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:26px;font-size:62px'>{head}</div><div style='margin-top:16px'>{out}</div><div style='font-size:34px;color:{NAVY};margin-top:26px;line-height:1.35'>{foot}</div></div></body>"

def chat(tag, msgs, note=None):
    """msgs: (who, jp, arti) who='a' atasan (kiri, putih) / 'k' kamu (kanan, hijau LINE)"""
    out = ""
    for w, jp, ar in msgs:
        if w == 'a':
            out += f"""<div style='display:flex;gap:16px;align-items:flex-start;margin:40px 0'><div style='width:72px;height:72px;border-radius:50%;background:{NAVY};color:#fff;font-weight:800;font-size:28px;display:flex;align-items:center;justify-content:center;flex:0 0 72px'>上司</div>
<div style='max-width:820px'><div class='jp' style='background:#fff;border-radius:8px 30px 30px 30px;padding:22px 28px;font-size:48px;font-weight:700;color:{NAVY};line-height:1.4;white-space:normal;box-shadow:0 2px 0 rgba(0,0,0,.08)'>{jp}</div><div style='font-size:34px;color:#4A5A86;margin:8px 0 0 10px;font-weight:600'>{ar}</div></div></div>"""
        else:
            out += f"""<div style='display:flex;justify-content:flex-end;margin:40px 0'><div style='max-width:860px'><div class='jp' style='background:#8DE055;border-radius:30px 8px 30px 30px;padding:22px 28px;font-size:48px;font-weight:700;color:#14260A;line-height:1.4;white-space:normal'>{jp}</div><div style='font-size:34px;color:{RED};margin:8px 10px 0 0;font-weight:700;text-align:right'>{ar}</div></div></div>"""
    n = f"<div style='background:{NAVY};color:#fff;border-radius:18px;padding:22px 28px;font-size:36px;line-height:1.4;margin-top:40px'>{note}</div>" if note else ""
    return f"<body style='background:#A7B9D6'><div class='pad' style='top:140px'><span class='tag'>{tag}</span><div style='margin-top:16px'>{out}</div>{n}</div></body>"

POSTS = {
# 19 Des 10:00 — checklist urusan + tenggat (pemenang) + slide HITUNG SENDIRI (format baru)
"ck05-pulang-for-good": (
 C.kanji("帰国", "kikoku", "Pulang ke Indonesia", "6 urusan sebelum pulang for good", PH + "p_shinjuku_night.jpg"),
 [
 text("Kontrak selesai, mau " + R.format("pulang for good?"), "Ada urusan yang harus beres SEBELUM naik pesawat. Telat = ribet diurus dari Indonesia, atau uangmu nggak balik."),
 vocab("KATA PENTING", [("帰国", "kikoku", "pulang ke negara asal"), ("転出届", "tenshutsu todoke", "lapor pindah keluar"), ("住民税", "juuminzei", "pajak penduduk"), ("脱退一時金", "dattai ichijikin", "uang pensiun dibalikin")]),
 check("CHECKLIST 1–3", "Sebelum terbang:", ["1. 転出届 di kantor kota", "2. Beresin 住民税", "3. Stop HP, listrik, gas, air"], dark=False),
 check("CHECKLIST 4–6", "Jangan kelewat:", ["4. Tutup rekening (jangan dijual!)", "5. 在留カード diserahin di bandara", "6. Klaim 脱退一時金 maks 2 tahun"], dark=False),
 hitung("HITUNG SENDIRI", "Uang pensiun yang bisa balik:", [("Gaji kotor ¥200rb, potongan 厚生年金", "±9,15% per bulan", "±¥18rb"), ("Kerja 3 tahun", "±¥18.300 × 36 bulan", "±¥659rb"), ("Dipotong pajak", "20,42%", "±¥524rb")], "Pajak 20,42% itu bisa diklaim balik lewat 納税管理人 (wakil pajak). Angka estimasi, tergantung gaji & lama kerja."),
 check("SCREENSHOT INI", "Pulang for good:", ["転出届 sebelum pindah", "住民税 lunas / ada wakil", "Rekening ditutup, bukan dijual", "在留カード diserahin di bandara", "脱退一時金 maks 2 tahun"], dark=False),
 cta("Kerja di Jepang, kamu rencana berapa tahun?", "Jawab angkanya. Kirim ke temen yang lagi di LPK."),
 ]),
# 19 Des 20:00 — CHAT LINE ke atasan (format baru, lanjutan pemenang LINE chat 6 Des)
"ch01-line-atasan": (
 C.sticker(PH + "p_tokyo_izakaya.jpg", ["Chat LINE sama", "<r>atasan</r> Jepang?", "Contek balasan ini"], "Telat, sakit, ditawarin shift", logo=True),
 [
 text("Izin & shift sering " + R.format("lewat LINE."), "Ke atasan tetap pakai です/ます, singkat, langsung ke inti. Urutannya: salam → alasan → minta maaf."),
 chat("CHAT 1: TELAT", [("k", "おはようございます。電車が遅れていて、10分ほど遅れます。申し訳ありません。", "Pagi. Keretanya telat, aku telat ±10 menit. Mohon maaf."), ("a", "了解です。気をつけて来てください。", "Oke. Hati-hati di jalan.")], "Kabari SEBELUM jam masuk, bukan pas udah sampai."),
 chat("CHAT 2: SAKIT", [("k", "熱があるので、今日は休ませていただけますか。", "Aku demam, hari ini boleh izin libur?"), ("a", "わかりました。お大事に。", "Oke. Cepat sembuh ya."), ("k", "ありがとうございます。ご迷惑をおかけします。", "Makasih. Maaf ngerepotin.")]),
 chat("CHAT 3: DITAWARIN SHIFT", [("a", "土曜日、シフト入れますか？", "Sabtu bisa masuk shift?"), ("k", "はい、入れます！", "Bisa!"), ("k", "すみません、土曜日はちょっと…", "Maaf, Sabtu agak… (nggak bisa)")]),
 chat("CHAT 4: DIKASIH INFO", [("a", "明日は8時集合です。", "Besok kumpul jam 8."), ("k", "承知しました。", "Baik, siap.")], "Ke atasan pakai 承知しました. 了解 sering dianggap kurang sopan ke atasan."),
 check("SCREENSHOT INI", "Chat ke atasan:", ["Salam → alasan → minta maaf", "Telat: 〇分ほど遅れます", "Sakit: 休ませていただけますか", "Info: 承知しました", "Jangan cuma di-read (既読スルー)"], dark=False),
 cta("Telat 10 menit, chat ke atasan dibuka pakai?", "A. ごめん！  B. おはようございます. Jawab A/B. Kirim ke temen yang mau kerja di Jepang."),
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
