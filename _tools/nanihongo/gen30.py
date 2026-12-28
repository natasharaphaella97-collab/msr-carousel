# gen30 (28 Des 2026): SAMPAH BESAR 粗大ごみ (lanjutan pemenang TABEL sampah skor 82: alur 4 langkah + MOCK STIKER 処理券 + biaya batang + tabel kalimat telepon)
# + TABEL SITUASI kasir konbini (urusan harian; 8 pertanyaan kasir + jawaban). Base gen29.
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
SCR = sys.argv[1]
g27 = {}; exec(open("/home/claude/nanihongo/gen27.py").read().split("\nPOSTS = {")[0], g27)
CSS, text, cta, check, awas = g27['CSS'], g27['text'], g27['cta'], g27['check'], g27['awas']
C, PH, PINK = g27['C'], g27['PH'], g27['PINK']
sys.argv = [sys.argv[0], SCR]
g14 = {}; exec(open("/home/claude/nanihongo/gen14.py").read().split("\nPOSTS = {")[0], g14)
tabel = g14['tabel']
g20 = {}; exec(open("/home/claude/nanihongo/gen20.py").read().split("\nNW = ")[0], g20)
denda = g20['denda']
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"; YEL = "#FFD23F"
J = 'font-family:"Noto Sans CJK JP",Poppins'

def langkah(tag, head, steps, note):
    """alur 4 langkah ringkas: (judul, jp, isi)"""
    out = ""
    for i, (a, jp, ar) in enumerate(steps):
        out += f"""<div style='display:flex;gap:24px;align-items:center;background:#fff;border:4px solid {NAVY};border-radius:24px;padding:18px 26px;margin-top:{0 if i==0 else 22}px'>
<div style='flex:0 0 78px;height:78px;border-radius:50%;background:{RED};color:#fff;font-weight:900;font-size:46px;display:flex;align-items:center;justify-content:center'>{i+1}</div>
<div><div style='font-size:40px;font-weight:900;color:{NAVY};line-height:1.15'>{a}</div><div style='{J};font-size:36px;font-weight:800;color:{RED};line-height:1.25'>{jp}</div><div style='font-size:31px;font-weight:600;color:#4A5370;line-height:1.25'>{ar}</div></div></div>"""
    return f"<body><div class='pad' style='top:90px'><span class='tag'>{tag}</span><div class='h2' style='margin:20px 0 30px;font-size:58px'>{head}</div>{out}<div style='background:{NAVY};color:#fff;border-radius:18px;padding:22px 28px;font-size:33px;line-height:1.4;margin-top:30px'>{note}</div></div></body>"

def stiker(tag, head, rows, note):
    """FORMAT BARU: mock stiker 粗大ごみ処理券 (skema, cap CONTOH). rows: (label jp, isi, sorot)"""
    r = "".join(f"<div style='display:flex;gap:20px;align-items:center;margin-top:18px;" + ("background:#fff;border:5px solid " + RED + ";border-radius:16px;padding:14px 20px;" if h else "padding:0 20px;") + f"'><div style='flex:0 0 250px;font-size:32px;font-weight:800;color:{NAVY};{J}'>{a}</div><div style='flex:1;font-size:{46 if h else 36}px;font-weight:{900 if h else 700};color:{RED if h else NAVY};line-height:1.25;{J}'>{b}</div></div>" for a, b, h in rows)
    return f"""<body><div class='pad' style='top:100px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:22px;font-size:58px'>{head}</div>
<div style='margin-top:34px;background:{YEL};border:5px solid {NAVY};border-radius:24px;padding:26px 26px 34px;box-shadow:10px 10px 0 {NAVY}'>
<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:4px dashed {NAVY};padding:0 10px 18px'><div style='{J};font-weight:900;font-size:48px;color:{NAVY}'>粗大ごみ処理券 <span style='font-size:32px'>A券 ¥200</span></div><div style='font-size:28px;font-weight:800;color:#fff;background:{RED};padding:6px 14px;border-radius:8px'>CONTOH</div></div>{r}</div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:24px 28px;font-size:35px;line-height:1.4;margin-top:44px'>{note}</div></div></body>"""

POSTS = {
# 7 Jan 10:00 — Tokutei Ginou: sampah besar 粗大ごみ. Sumber: Bunkyo-ku (粗大ごみの出し方: ±30cm, 受付センター telp/online, 処理券 A ¥200 B ¥300, tulis tanggal + nama/nomor, taruh jam 8 pagi; TV/AC/kulkas/mesin cuci bukan), Shinjuku-ku (daftar biaya).
"sg01-sampah-besar": (
 C.stack(PH + "unsplash_1731939096442-a011c0e704cd.jpg", "Kasur &amp; sepeda", "JANGAN", "asal taruh", tag="Cara buang sampah besar 粗大ごみ", tint=True),
 [
 text("Futon, sepeda, kursi lebih dari ±30 cm " + PINK.format("nggak diangkut di hari sampah biasa."), "Namanya 粗大ごみ (sodai gomi). Harus daftar dulu, bayar pakai stiker, baru diangkut. Asal taruh = ditolak, ditempel kertas peringatan, dan pengelola apartemen yang nyariin kamu.", dark=True, top=300),
 langkah("4 LANGKAH", "Cara buang sampah besar", [
  ("Daftar dulu", "粗大ごみ受付センター", "Telepon atau online<br>→ dapat biaya, tanggal angkut, nomor"),
  ("Beli stiker", "粗大ごみ処理券", "Di konbini / supermarket yang ada tandanya"),
  ("Tulis &amp; tempel", "受付番号・お名前", "Tanggal angkut + nama/nomor, tempel di barangnya"),
  ("Taruh pagi itu", "収集日の朝8時まで", "Paling lambat jam 8 pagi, di tempat yang ditunjuk"),
 ], "Akhir tahun &amp; musim pindahan antrenya bisa 2–3 minggu. Daftar jauh hari."),
 stiker("STIKERNYA KAYAK GINI", "Isi 2 kolom ini, jangan sampai salah", [
  ("収集日<br>tgl angkut", "1月20日", True),
  ("受付番号<br>no. daftar", "1234567890", True),
  ("お名前<br>nama + kamar", "SARI · 201号室", False),
 ], "Biaya ¥400? Tempel 2 stiker A (¥200). Tarif &amp; warna stiker beda tiap kota, cek di web kotamu."),
 denda("CONTOH BIAYA (新宿区)", "Buang 1 barang bayar segini", [
  ("Futon / kasur lipat", "布団", "futon", 400),
  ("Kursi", "いす", "isu", 400),
  ("Rice cooker", "炊飯器", "suihanki", 400),
  ("Koper", "スーツケース", "suutsukeesu", 400),
  ("Microwave", "電子レンジ", "denshi renji", 900),
  ("Sepeda biasa (≥16 inci)", "自転車", "jitensha", 900),
  ("Sepeda listrik", "電動アシスト自転車", "dendou ashisuto", 1300),
 ], "TV, AC, kulkas, mesin cuci BUKAN sodai gomi. Itu aturan daur ulang 家電リサイクル, caranya lain."),
 tabel("Kalimat pas daftar lewat telepon", [
  ("粗大ごみの申し込みをしたいです", "sodai gomi no moushikomi o shitai desu", "Mau daftar buang sampah besar"),
  ("布団を1枚出したいです", "futon o ichimai dashitai desu", "Mau buang 1 futon"),
  ("自転車が1台です", "jitensha ga ichidai desu", "Sepedanya 1"),
  ("いくらですか", "ikura desu ka", "Biayanya berapa?"),
  ("収集日はいつですか", "shuushuubi wa itsu desu ka", "Diangkut tanggal berapa?"),
  ("処理券はどこで買えますか", "shoriken wa doko de kaemasu ka", "Stikernya beli di mana?"),
  ("何時までに出せばいいですか", "nanji made ni daseba ii desu ka", "Paling lambat jam berapa?"),
  ("もう一度お願いします", "mou ichido onegaishimasu", "Tolong ulang sekali lagi"),
 ]),
 check("SCREENSHOT INI", "Sebelum buang barang besar:", ["Lebih dari ±30 cm? = 粗大ごみ", "Daftar ke 受付センター", "Beli 処理券 sesuai biaya", "Tulis tanggal + nomor", "Taruh sebelum jam 8 pagi"], dark=False),
 cta("Kasur ditaruh di hari sampah biasa. Bakal diangkut?", "Jawab YA atau NGGAK. Kirim ke temen yang mau pindah asrama."),
 ]),
# 7 Jan 20:00 — TABEL SITUASI kasir konbini (urusan HARIAN semua orang; traveler juga kena).
"ts11-kasir-konbini": (
 C.kanji("会計", "kaikei", "Bayar di kasir", "Kasir konbini nanya 8 hal ini", PH + "unsplash_1758465695348-8c210559e3d4.jpg").replace("opacity:.22;", "opacity:.34;"),
 [
 tabel("Kasir konbini nanya → kamu jawab", [
  ("お弁当温めますか", "obentou atatamemasu ka", "Bento dipanasin?<br>→ お願いします"),
  ("袋はご利用ですか", "fukuro wa goriyou desu ka", "Pakai kantong? (bayar ±¥3–5)"),
  ("お箸おつけしますか", "ohashi otsuke shimasu ka", "Mau sumpit?<br>→ はい、一膳"),
  ("ポイントカードはお持ちですか", "pointo kaado wa omochi desu ka", "Punya kartu poin?<br>→ ないです"),
  ("お支払いは", "oshiharai wa", "Bayar pakai apa?<br>→ 現金で"),
  ("画面のタッチをお願いします", "gamen no tacchi o onegaishimasu", "Tolong sentuh layar"),
  ("レシートはご利用ですか", "reshiito wa goriyou desu ka", "Mau struk?<br>→ 大丈夫です"),
  ("以上でよろしいですか", "ijou de yoroshii desu ka", "Itu aja?<br>→ はい"),
 ]),
 awas("AWAS JAWABAN AMBIGU", [
  ("✕ BIKIN KASIR BINGUNG", "いいです", "ii desu", "= bisa \"iya boleh\", bisa \"nggak usah\"", RED),
  ("✓ JELAS", "大丈夫です / お願いします", "daijoubu desu / onegaishimasu", "= nggak usah / iya, mau", GREEN)],
  "Nggak usah kantong? Bilang 袋いりません (fukuro irimasen) sambil goyang tangan pelan."),
 cta("Bento konbini kamu biasanya dipanasin?", "Jawab YA atau NGGAK. Kirim ke temen yang mau ke Jepang."),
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
