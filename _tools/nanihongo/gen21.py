# gen21 (18 Des 2026): upah minimum 2026 (FORMAT BARU: TEBAK ANGKA + RANKING batang prefektur) + TABEL SITUASI klinik/dokter. Base gen20 + gen14.
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
SCR = sys.argv[1]
g20 = {}; exec(open("/home/claude/nanihongo/gen20.py").read().split("\nPOSTS = {")[0], g20)
g14 = {}; exec(open("/home/claude/nanihongo/gen14.py").read().split("\nPOSTS = {")[0], g14)
CSS, text, cta, vocab, check, hitung = [g20['g19'][k] for k in ('CSS','text','cta','vocab','check','hitung')]
C, PH, PINK, ORANGE = g20['C'], g20['PH'], g20['PINK'], g20['ORANGE']
duakotak = g20['duakotak']
tabel, awas = g14['tabel'], g14['awas']
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"; BLUE = "#1F5FBF"
J = 'font-family:"Noto Sans CJK JP",Poppins'
Y = lambda n: f"¥{n:,}".replace(",", ".")

def tebak(tag, q, opts, note):
    """FORMAT BARU: tebak angka, 3 pilihan besar A/B/C"""
    o = "".join(f"<div style='display:flex;align-items:center;gap:30px;background:#fff;border:5px solid {NAVY};border-radius:28px;padding:26px 34px;margin-top:30px;box-shadow:8px 8px 0 {NAVY}'><div style='flex:0 0 96px;height:96px;border-radius:50%;background:{RED};color:#fff;font-weight:900;font-size:56px;display:flex;align-items:center;justify-content:center'>{l}</div><div style='font-size:84px;font-weight:900;color:{NAVY}'>{v}</div></div>" for l, v in opts)
    return f"<body><div class='pad' style='top:120px'><span class='tag'>{tag}</span><div class='h2' style='margin:26px 0 14px;font-size:62px'>{q}</div>{o}<div style='font-size:36px;font-weight:700;color:{RED};margin-top:44px'>{note}</div></div></body>"

def jawab(tag, angka, sub, boxes):
    """angka besar + 2 kotak info"""
    bx = "".join(f"<div style='flex:1;background:#fff;border:4px solid {c};border-radius:24px;padding:24px 26px'><div style='font-size:30px;font-weight:800;color:{c}'>{l}</div><div style='font-size:50px;font-weight:900;color:{NAVY};margin-top:6px'>{v}</div></div>" for l, v, c in boxes)
    return f"""<body class='cover'><div class='pad' style='top:170px;text-align:center'><span class='tag'>{tag}</span>
<div style='font-size:210px;font-weight:900;line-height:1;margin-top:60px;color:#fff;letter-spacing:-6px'>{angka}</div>
<div style='font-size:44px;font-weight:800;color:#FF4D5E;margin-top:20px'>{sub}</div>
<div style='display:flex;gap:24px;margin-top:70px;text-align:left'>{bx}</div></div></body>"""

def ranking(tag, head, rows, note, col):
    """ranking prefektur dengan batang. rows: (nama, jp, angka)"""
    lo = 1000; hi = max(r[2] for r in rows); out = ""
    for i, (nm, jp, n) in enumerate(rows, 1):
        out += f"""<div style='display:flex;align-items:center;gap:22px;margin-top:26px'><div style='flex:0 0 70px;height:70px;border-radius:50%;background:{col};color:#fff;font-weight:900;font-size:38px;display:flex;align-items:center;justify-content:center'>{i}</div>
<div style='flex:1'><div style='font-size:42px;font-weight:900;color:{NAVY};line-height:1.15'>{nm} <span style='{J};font-size:32px;color:#5B6480;font-weight:700'>{jp}</span></div>
<div style='height:20px;border-radius:10px;background:#E4DCCB;margin-top:10px'><div style='height:20px;border-radius:10px;width:{(n-lo)/(1300-lo)*100:.0f}%;background:{col}'></div></div></div>
<div style='flex:0 0 200px;text-align:right;font-size:54px;font-weight:900;color:{col}'>{Y(n)}</div></div>"""
    return f"""<body><div class='pad' style='top:110px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:22px;font-size:60px'>{head}</div><div style='margin-top:14px'>{out}</div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:22px 28px;font-size:34px;line-height:1.4;margin-top:44px'>{note}</div></div></body>"""

POSTS = {
# 28 Des 10:00 — KERJA + ANGKA, FORMAT BARU tebak angka + ranking. Sumber: MHLW 令和8年度地域別最低賃金 (001753404.pdf), JILPT (加重平均 ¥1.177, +¥56)
"um01-upah-minimum": (
 C.stack(PH + "unsplash_1766731574115-78e623815124.jpg", "KERJAAN SAMA,", "BEDA ¥31.000", "SEBULAN?", tag="Upah minimum Jepang 2026 per prefektur", tint=True).replace("font-size:112px", "font-size:100px"),
 [
 text("Kerjaan sama, jam sama. " + PINK.format("Gajinya bisa beda ±¥31.000 sebulan."), "Penyebabnya 最低賃金 (saitei chingin) = upah minimum per jam. Tiap prefektur beda, dan naik tiap tahun mulai Oktober.", dark=True, top=330),
 tebak("TEBAK DULU", "Rata-rata upah minimum Jepang 2026 per jam?", [("A", Y(1055)), ("B", Y(1177)), ("C", Y(1300))], "Pilih dulu, jawabannya di slide sebelah →"),
 jawab("JAWABAN: B", Y(1177), "rata-rata nasional per jam, tahun 2026", [("TAHUN LALU", Y(1121), NAVY), ("NAIK", "+" + Y(56) + " (5%)", GREEN)]),
 ranking("5 TERTINGGI", "Upah minimum per jam paling tinggi", [
  ("Tokyo", "東京", 1280), ("Kanagawa", "神奈川", 1279), ("Osaka", "大阪", 1231), ("Saitama", "埼玉", 1196), ("Chiba", "千葉", 1195)],
  "Aichi (愛知) juga " + Y(1195) + ". Semua prefektur sekarang di atas ¥1.000."  , RED),
 ranking("5 TERENDAH", "Upah minimum per jam paling rendah", [
  ("Miyazaki", "宮崎", 1085), ("Kochi", "高知", 1086), ("Okinawa", "沖縄", 1086), ("Nagasaki", "長崎", 1087), ("Aomori, dll", "青森", 1090)],
  "¥1.090 juga di Iwate, Akita, Tottori & Kagoshima. Tapi biaya hidup & sewa di daerah biasanya lebih murah.", BLUE),
 hitung("HITUNG SENDIRI", "160 jam sebulan (8 jam × 20 hari)", [
  ("Tokyo", "¥1.280 × 160 jam", "¥204.800"),
  ("Miyazaki", "¥1.085 × 160 jam", "¥173.600"),
  ("Selisih", "sebelum pajak & asuransi", "¥31.200")],
  "Ini batas paling bawah. Gaji di kontrakmu boleh lebih tinggi, nggak boleh lebih rendah."),
 check("SCREENSHOT INI", "Cek gajimu nggak kurang:", ["Gaji pokok ÷ jam kerja sebulan", "Hasil ≥ upah minimum prefektur kerja", "Lembur & bonus nggak dihitung", "Uang transport nggak dihitung", "Kurang? Tanya 労働基準監督署"], dark=False),
 cta("Kamu kerja (atau mau kerja) di prefektur mana?", "Jawab nama prefekturnya. Kirim ke temen yang lagi nunggu penempatan."),
 ]),
# 28 Des 20:00 — TABEL SITUASI: ke klinik/dokter (survival/kesehatan = pemenang ke-3)
"ts06-klinik": (
 C.kanji("病院", "byouin", "Ke dokter", "8 kalimat pas sakit di Jepang", PH + "unsplash_1576091160550-2173dba999ef.jpg").replace("opacity:.22;", "opacity:.34;"),
 [
 tabel("Ke klinik / dokter di Jepang", [
  ("初めて来ました", "hajimete kimashita", "Aku baru pertama kali ke sini"),
  ("熱があります", "netsu ga arimasu", "Aku demam"),
  ("昨日からお腹が痛いです", "kinou kara onaka ga itai desu", "Perut sakit dari kemarin"),
  ("喉が痛くて、咳が出ます", "nodo ga itakute, seki ga demasu", "Tenggorokan sakit & batuk"),
  ("問診票の書き方を教えてください", "monshinhyou no kakikata o oshiete kudasai", "Tolong ajarin isi formulir"),
  ("アレルギーはありません", "arerugii wa arimasen", "Aku nggak punya alergi"),
  ("仕事を休んだほうがいいですか", "shigoto o yasunda hou ga ii desu ka", "Sebaiknya aku libur kerja?"),
  ("診断書をお願いできますか", "shindansho o onegai dekimasu ka", "Bisa minta surat keterangan dokter?"),
 ]),
 awas("AWAS SALAH PAHAM", [
  ("✕ BIKIN DOKTER SALAH NANGKEP", "大丈夫です", "daijoubu desu", "= Aku baik-baik aja (padahal masih sakit)", RED),
  ("✓ JUJUR AJA", "まだ少し痛いです", "mada sukoshi itai desu", "= Masih agak sakit", GREEN)],
  "Bawa kartu asuransi (マイナ保険証 atau 資格確認書) + 在留カード. Darurat parah: telepon 119."),
 cta("Sakit di Jepang, kamu: A. langsung ke klinik atau B. minum obat sendiri dulu?", "Jawab A/B. Kirim ke temen yang lagi di Jepang."),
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
