# gen19 (16 Des 2026): 住民税 pajak penduduk (MOCK SLIP GAJI sebelum vs sesudah) + BILANG vs MAKSUD (format baru, sosial). Base gen18.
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


def kartu(tag, head, note):
    """FORMAT BARU: mock kartu izin tinggal (skema, bukan tiruan asli), tanggal habis disorot."""
    J = 'font-family:"Noto Sans CJK JP"'
    row = lambda a, b: f"<div style='display:flex;gap:20px;align-items:center;margin-top:20px'><div style='flex:0 0 190px;font-size:30px;font-weight:700;color:#5B6480;{J}'>{a}</div><div style='flex:1;font-size:34px;font-weight:700;color:{NAVY}'>{b}</div></div>"
    return f"""<body><div class='pad' style='top:100px'><span class='tag'>{tag}</span>
<div class='h2' style='margin-top:22px;font-size:60px'>{head}</div>
<div style='margin-top:36px;background:#fff;border:4px solid {NAVY};border-radius:30px;padding:30px 34px 36px;box-shadow:10px 10px 0 {NAVY}'>
<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid {NAVY};padding-bottom:16px'><div style='{J};font-weight:900;font-size:46px;color:{NAVY}'>在留カード</div><div style='font-size:28px;font-weight:800;color:#fff;background:{NAVY};padding:6px 14px;border-radius:8px'>CONTOH</div></div>
{row("氏名", "ANDI (nama)")}{row("在留資格", "特定技能1号 (jenis izin)")}
<div style='margin-top:26px;background:#FFF3C4;border:5px solid {RED};border-radius:18px;padding:20px 26px'>
<div style='{J};font-weight:800;font-size:32px;color:{NAVY}'>在留期間（満了日）</div>
<div style='{J};font-weight:900;font-size:56px;color:{RED};line-height:1.3'>2027年04月20日</div>
<div style='font-size:32px;font-weight:700;color:{NAVY}'>= izin tinggal habis 20 April 2027</div></div></div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:24px 28px;font-size:36px;line-height:1.4;margin-top:44px'>{note}</div></div></body>"""

def biaya(tag, head, rows, note):
    """FORMAT BARU: tabel biaya loket vs online."""
    r = "".join(f"<div style='display:flex;background:{'#fff' if i%2==0 else '#ECE5D6'};border-top:2px solid {NAVY};align-items:center'><div style='flex:1;padding:26px 24px;font-size:40px;font-weight:800;color:{NAVY}'>{a}</div><div style='flex:0 0 290px;font-size:46px;font-weight:900;color:{RED}'>{b}</div><div style='flex:0 0 270px;font-size:46px;font-weight:900;color:{GREEN}'>{c}</div></div>" for i,(a,b,c) in enumerate(rows))
    return f"""<body><div class='pad' style='top:120px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:22px;font-size:60px'>{head}</div>
<div style='margin-top:34px;border:3px solid {NAVY};border-radius:20px;overflow:hidden'><div style='display:flex;background:{NAVY};color:#fff;font-size:34px;font-weight:800'><div style='flex:1;padding:18px 24px'>Izin baru</div><div style='flex:0 0 290px;padding:18px 0'>Loket</div><div style='flex:0 0 270px;padding:18px 0'>Online</div></div>{r}</div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:24px 28px;font-size:36px;line-height:1.4;margin-top:40px'>{note}</div></div></body>"""

def sms(tag, head, note):
    """MOCK SMS penipuan paket + arti."""
    J = 'font-family:"Noto Sans CJK JP"'
    return f"""<body><div class='pad' style='top:100px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:22px;font-size:60px'>{head}</div>
<div style='margin:34px auto 0;width:840px;background:#111827;border-radius:56px;padding:34px 34px 44px;border:8px solid #2A3350'>
<div style='color:#fff;font-size:32px;font-weight:700;text-align:center'>090-XXXX-XXXX</div>
<div style='margin-top:24px;background:#E9E9EE;border-radius:10px 34px 34px 34px;padding:28px 32px;{J};font-size:42px;font-weight:700;color:{NAVY};line-height:1.45'>お荷物のお届けにあがりましたが<br>不在の為持ち帰りました。<br>下記よりご確認ください。<br><span style='color:#1667D9;text-decoration:underline'>http://〇〇〇〇</span></div>
<div style='margin-top:22px;color:#fff;font-size:34px;font-weight:600;line-height:1.4'>= Paket udah diantar tapi kamu nggak ada, jadi dibawa balik. Cek di link ini.</div></div>
<div style='background:{RED};color:#fff;border-radius:18px;padding:24px 28px;font-size:36px;font-weight:700;line-height:1.4;margin-top:36px'>{note}</div></div></body>"""


def slip(tag, head, cards, note):
    """FORMAT BARU: 2 mock slip gaji bertumpuk (sebelum vs sesudah). cards: (judul, [(label, angka, sorot)], bersih, warna)"""
    J = 'font-family:"Noto Sans CJK JP",Poppins'
    out = ""
    for ju, rows, net, col in cards:
        r = "".join(f"<div style='display:flex;justify-content:space-between;padding:12px 18px;font-size:36px;font-weight:700;color:{NAVY};{J};" + (f"background:#FFF3C4;border:4px solid {RED};border-radius:14px;" if h else "") + f"'><span>{a}</span><span style='color:{RED if h else NAVY};font-weight:900'>{b}</span></div>" for a, b, h in rows)
        out += f"""<div style='background:#fff;border:4px solid {NAVY};border-radius:24px;margin-top:30px;overflow:hidden'>
<div style='background:{col};color:#fff;font-size:34px;font-weight:800;padding:12px 26px;display:flex;justify-content:space-between;{J}'><span>{ju}</span><span>給与明細</span></div>
<div style='padding:14px 14px 6px'>{r}</div>
<div style='border-top:3px dashed {NAVY};margin:6px 26px 0;padding:14px 6px 18px;display:flex;justify-content:space-between;align-items:center'><span style='font-size:36px;font-weight:800;color:{NAVY}'>Masuk rekening</span><span style='font-size:54px;font-weight:900;color:{col}'>{net}</span></div></div>"""
    return f"""<body><div class='pad' style='top:90px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:20px;font-size:58px'>{head}</div>{out}
<div style='font-size:32px;font-weight:600;color:{NAVY};margin-top:26px;line-height:1.35'>{note}</div></div></body>"""

def maksud(tag, items):
    """FORMAT BARU: yang dibilang vs maksudnya. items: (jp, romaji, kedengeran, maksud, warna, label sinyal)"""
    out = ""
    for jp, ro, ked, mak, col, sig in items:
        out += f"""<div style='margin-top:40px'>
<div style='background:#fff;border:4px solid {NAVY};border-radius:34px 34px 34px 8px;padding:24px 32px'>
<div class='jp' style='font-family:"Noto Sans CJK JP";font-weight:900;font-size:56px;color:{NAVY};line-height:1.25'>{jp}</div>
<div style='font-size:32px;font-weight:700;color:{RED}'>{ro}</div>
<div style='font-size:36px;font-weight:600;color:#5B6480;margin-top:8px'>Kedengerannya: "{ked}"</div></div>
<div style='background:{col};color:#fff;border-radius:8px 34px 34px 34px;padding:22px 32px;margin:14px 0 0 60px'>
<div style='font-size:30px;font-weight:800;opacity:.92'>{sig}</div>
<div style='font-size:44px;font-weight:900;line-height:1.2;margin-top:4px'>{mak}</div></div></div>"""
    return f"<body><div class='pad' style='top:110px'><span class='tag'>{tag}</span>{out}</div></body>"

ORANGE = "#B65C00"

POSTS = {
# 26 Des 10:00 — KERJA + ANGKA + TENGGAT. Sumber: soumu.go.jp (外国人の個人住民税), Edogawa-ku & Nerima-ku (rumus R8/R9)
"ck09-pajak-penduduk": (
 C.sticker(PH + "unsplash_1602007503586-5df8cdb2c692.jpg", ["Gaji tahun ke-2", "di Jepang kok <r>turun?</r>"], "Ada pajak ±¥84.000 setahun", logo=True),
 [
 text("Tahun pertama ¥0. Tahun ke-2 " + PINK.format("mulai dipotong tiap bulan."), "Kantormu nggak salah hitung. Itu <span style='white-space:nowrap'>住民税</span> (juuminzei), pajak penduduk. Tagihannya memang datang telat.", dark=True, top=330),
 slip("CEK SLIP GAJIMU", "Gaji sama, yang masuk beda", [
  ("TAHUN PERTAMA", [("Gaji kotor", "¥200.000", 0), ("Asuransi & pajak lain", "−¥33.000", 0), ("住民税", "¥0", 1)], "¥167.000", NAVY),
  ("SUDAH KENA PENUH", [("Gaji kotor", "¥200.000", 0), ("Asuransi & pajak lain", "−¥33.000", 0), ("住民税", "−¥7.000", 1)], "¥160.000", RED)],
  "Angka estimasi: lajang, tanpa bonus & lembur."),
 timeline("CONTOH: KERJA APRIL 2026", "Kapan mulai dipotong?", [
  ("APRIL 2026", "Mulai kerja", "住民税 masih ¥0", NAVY),
  ("1 JANUARI 2027", "Kamu tinggal di Jepang?", "Kalau iya, kena. Dihitung dari gaji tahun 2026", RED),
  ("JUNI 2027", "Potongan pertama: ±¥3.200/bulan", "Masih kecil, gaji 2026 baru 9 bulan", NAVY),
  ("JUNI 2028", "Naik jadi ±¥7.000/bulan", "Dihitung dari gaji 2027, 12 bulan penuh", RED),
 ]),
 hitung("HITUNG SENDIRI", "Potongan 住民税 per bulan", [
  ("Gaji ¥180.000", "±¥70.000 setahun", "±¥5.800"), ("Gaji ¥200.000", "±¥84.000 setahun", "±¥7.000"), ("Gaji ¥250.000", "±¥117.000 setahun", "±¥9.800")],
  "Rumus kasar: 10% dari penghasilan kena pajak + sekitar ¥5.000 setahun. Estimasi setelah kerja 1 tahun penuh, lajang, tanpa bonus."),
 text("Pulang bulan Februari? " + R.format("Tagihannya tetap ada."), "Yang dilihat: 1 Januari kamu tinggal di Jepang atau nggak. Lunasi lewat gaji terakhir, atau tunjuk wakil pajak (納税管理人). Kalau nunggak, perpanjang izin tinggal bisa ditolak."),
 vocab("KATA & KALIMAT PENTING", [("住民税", "juuminzei", "Pajak penduduk"), ("特別徴収", "tokubetsu choushuu", "Dipotong langsung dari gaji"), ("一括徴収", "ikkatsu choushuu", "Sisa pajak dilunasi sekaligus"), ("住民税はいくらですか", "juuminzei wa ikura desu ka", "Pajak pendudukku berapa?")]),
 check("SCREENSHOT INI", "Biar nggak kaget:", ["Tahun pertama: umumnya ¥0", "Mulai dipotong: bulan Juni", "Sisihin ±¥7.000/bulan", "Cek baris 住民税 di slip gaji", "Mau pulang? Lunasi dulu"], dark=False),
 cta("Baru mulai kerja di Jepang. 住民税 tahun pertama berapa?", "Jawab angkanya. Kirim ke temen yang baru berangkat."),
 ]),
# 26 Des 20:00 — FORMAT BARU: BILANG vs MAKSUD (sosial-ngobrol)
"mk01-maksud-asli": (
 C.stack(PH + "unsplash_1608060146923-7b8ab13e22bb.jpg", "Dibilang", "また今度", "itu nolak?", "6 KALIMAT JEPANG & MAKSUDNYA", tint=True).replace("rgba(27,35,64,.66)", "rgba(27,35,64,.42)"),
 [
 text("Kamu nunggu kabar. " + PINK.format("Dia ngerasa udah nolak."), "Orang Jepang jarang bilang NGGAK langsung. Nggak tahu kodenya? Kamu bisa nunggu jawaban yang nggak bakal datang.", dark=True, top=330),
 maksud("AJAKAN 1–2", [
  ("また今度", "mata kondo", "Lain kali ya", "Kali ini nggak. Tanpa tanggal? Jangan ditunggu.", RED, "SERING MAKSUDNYA"),
  ("行けたら行きます", "iketara ikimasu", "Kalau bisa, aku datang", "Kemungkinan besar nggak datang.", RED, "SERING MAKSUDNYA")]),
 maksud("MINTA SESUATU 3–4", [
  ("考えておきます", "kangaete okimasu", "Nanti aku pikirin", "Nolak halus.", RED, "SERING MAKSUDNYA"),
  ("ちょっと難しいですね", "chotto muzukashii desu ne", "Agak susah ya", "Nggak bisa. Jangan didesak lagi.", RED, "HAMPIR PASTI")]),
 maksud("YANG BIKIN BINGUNG 5–6", [
  ("検討します", "kentou shimasu", "Kami pertimbangkan", "Bisa nolak, bisa beneran dibahas. Tanya kapan dikabarin.", ORANGE, "BISA DUA-DUANYA"),
  ("今度ご飯行きましょう", "kondo gohan ikimashou", "Kapan-kapan makan yuk", "Bisa basa-basi, bisa serius. Cek di slide berikutnya.", ORANGE, "BISA DUA-DUANYA")]),
 chat2("CARA NGECEK: KASIH TANGGAL", "友達", [
  ('a', "今度ご飯行きましょう！", "Kapan-kapan makan yuk!"),
  ('k', "いいですね！土曜日はどうですか？", "Boleh! Sabtu gimana?"),
  ('a', "土曜日、空いてます！", "Jawab gini: Sabtu kosong! → SERIUS"),
  ('a', "土曜日はちょっと…", "Atau gini: Sabtu agak… → NOLAK")],
  "Dia nggak nawarin hari lain? Berhenti di situ, jangan dikejar."),
 check("SCREENSHOT INI", "Kode NGGAK halus:", ["また今度 tanpa tanggal", "行けたら行きます", "考えておきます", "ちょっと難しいですね", "Ragu? Tanya tanggalnya"], dark=False),
 cta("Temenmu bilang <span style='white-space:nowrap'>行けたら行きます</span>. Dia bakal datang?", "Jawab YA atau NGGAK. Kirim ke temen yang lagi nunggu kabar."),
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
