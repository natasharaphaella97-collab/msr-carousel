# gen13 (10 Des 2026): SAKIT PAS KERJA (30% / 労災 ¥0 / 傷病手当金), 1 KATA BANYAK ARTI 大丈夫 (format baru). Base gen12 (9 Des 2026): checklist pulang for good + HITUNG SENDIRI (format baru) + CHAT LINE bubble ke atasan (format baru). Base gen11 (8 Des 2026): libur akhir tahun, KAKU vs NATURAL, 年末調整, tahun baru levels. Base gen10 (6 Des 2026): MITOS vs FAKTA kerja + nolak ada levelnya. Base gen9 (5 Des 2026, arahan Nana: ganti cepat + coba tipe baru): SALAH vs BENAR, KUIS kanji, INDONESIA vs JEPANG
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

def arti(tag, items):
    """1 kata banyak arti: items (no, situasi, dia_jp, dia_ro, jawab_jp, arti)"""
    out = ""
    for no, sit, dj, dr, jw, ar in items:
        out += f"""<div style='background:#fff;border:4px solid {NAVY};border-radius:26px;padding:28px 32px;margin-top:34px'>
<div style='display:flex;gap:18px;align-items:center'><span style='background:{RED};color:#fff;font-weight:900;font-size:40px;width:66px;height:66px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:0 0 66px'>{no}</span><div style='font-size:38px;font-weight:800;color:{NAVY}'>{sit}</div></div>
<div class='jp' style='font-size:44px;font-weight:700;color:#4A5A86;margin-top:20px'>「{dj}」</div><div style='font-size:30px;color:#4A5A86;font-weight:600'>{dr}</div>
<div style='display:flex;align-items:center;gap:20px;margin-top:20px'><div class='jp' style='background:{NAVY};color:#fff;font-weight:900;font-size:50px;padding:10px 24px;border-radius:14px'>{jw}</div><div style='font-size:40px;font-weight:900;color:{RED}'>= {ar}</div></div></div>"""
    return f"<body><div class='pad' style='top:110px'><span class='tag'>{tag}</span>{out}</div></body>"

POSTS = {
# 20 Des 10:00 — checklist urusan kerja + angka (pemenang) + survival sakit (apotek skor 57)
"ck06-sakit-kerja": (
 C.sticker(PH + "p_kyoto_sannenzaka_day.jpg", ["Sakit pas kerja", "di Jepang?", "Bayar cuma <r>30%</r>"], "Cedera kerja: ¥0", tint=True),
 [
 text("Kerja di Jepang = " + R.format("wajib punya asuransi."), "Jadi kalau sakit atau cedera, biaya berobat nggak ditanggung sendiri. Asal tahu jalurnya."),
 hitung("HITUNG SENDIRI", "Biaya berobat ¥10.000:", [("Sakit biasa", "健康保険, kamu bayar 30%", "¥3.000"), ("Cedera saat kerja", "労災 di RS 労災指定", "¥0"), ("Libur sakit > 3 hari", "傷病手当金 mulai hari ke-4", "±2/3 gaji")], "傷病手当金 = gaji harian ±2/3 dari asuransi, kalau perusahaan nggak bayar gajimu selama libur."),
 vocab("KATA DI KLINIK", [("受付", "uketsuke", "resepsionis"), ("問診票", "monshinhyou", "formulir keluhan"), ("マイナ保険証", "maina hokenshou", "My Number = kartu asuransi"), ("労災", "rousai", "kecelakaan kerja")]),
 check("5 LANGKAH", "Pas sakit / cedera:", ["1. Kabari atasan sebelum masuk", "2. Bawa マイナ保険証 / 資格確認書", "3. Isi 問診票 di 受付", "4. Cedera di kerja? Bilang 労災です", "5. Libur lama? Minta 診断書 (surat dokter)"], dark=False),
 check("SCREENSHOT INI", "Sakit pas kerja:", ["Sakit biasa: bayar 30%", "Cedera kerja (労災): ¥0", "Libur > 3 hari: 傷病手当金", "Darurat: telepon 119"], dark=False),
 cta("Biaya berobat ¥10.000, kamu bayar berapa?", "Jawab angkanya. Kirim ke temen yang lagi di LPK."),
 ]),
# 20 Des 20:00 — FORMAT BARU: 1 kata banyak arti (lanjutan sumimasen 3 arti, save 15)
"ka01-daijoubu": (
 C.kanji("大丈夫", "daijoubu", "Iya? Nggak? Aman?", "1 kata, 4 arti beda", PH + "p_shibuya_centergai.jpg"),
 [
 text("Orang Jepang pakai 大丈夫 buat " + R.format("iya, nggak, dan aman."), "Artinya tergantung pertanyaannya. Salah tangkap = salah paham, apalagi di kasir."),
 arti("ARTI 1–2", [(1, "Ditanya kasir", "袋はいりますか？", "fukuro wa irimasu ka = Perlu kantong?", "大丈夫です", "Nggak usah"), (2, "Nyenggol orang", "あ、すみません！", "a, sumimasen = Eh, maaf!", "大丈夫です", "Nggak apa-apa")]),
 arti("ARTI 3–4", [(3, "Diajak janjian", "明日、大丈夫？", "ashita, daijoubu = Besok bisa?", "大丈夫！", "Bisa / oke"), (4, "Liat orang jatuh", "大丈夫ですか？", "daijoubu desu ka", "大丈夫です", "Aku baik-baik aja")]),
 text("JEBAKAN di kasir:", "Ditawarin kantong lalu bilang " + PINK.format("大丈夫") + " = kamu NOLAK. Mau kantongnya? Bilang <span class='jp' style='color:#fff'>お願いします</span> (onegai shimasu).", dark=True),
 vocab("TEMAN-TEMANNYA", [("結構です", "kekkou desu", "nggak usah (lebih tegas)"), ("いいです", "ii desu", "bisa 'boleh' atau 'nggak usah'"), ("平気です", "heiki desu", "santai, aku oke"), ("問題ないです", "mondai nai desu", "nggak masalah")]),
 check("SCREENSHOT INI", "大丈夫 artinya:", ["Ditawarin sesuatu = nggak usah", "Dimintai maaf = nggak apa-apa", "Diajak = bisa / oke", "Ditanya kabar = aku oke"], dark=False),
 cta("Kasir tanya 袋いりますか？ kamu jawab 大丈夫です. Dapat kantong?", "Jawab YA atau NGGAK."),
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
