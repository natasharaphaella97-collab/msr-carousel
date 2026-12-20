# gen23 (20 Des 2026): FORMAT BARU "1 ADEGAN 1 PELAJARAN" (mock tampilan subtitle app + furigana, bedah kata, kapan dipakai, cara jawab)
# + SERI BARU "KOTOBA PER BIDANG KERJA" #1 pabrik makanan 飲食料品製造業 (tabel 10 kata per kategori, latar kertas grid). Base gen22.
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
SCR = sys.argv[1]
g22 = {}; sys.argv = [sys.argv[0], SCR]; exec(open("/home/claude/nanihongo/gen22.py").read().split("\nPOSTS = {")[0], g22)
CSS, text, cta, vocab, check = g22['CSS'], g22['text'], g22['cta'], g22['vocab'], g22['check']
C, PH, PINK = g22['C'], g22['PH'], g22['PINK']
duakotak, awas = g22['duakotak'], g22['awas']
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"; YEL = "#FFE58A"
JF = 'font-family:"Noto Sans CJK JP",Poppins'
CSS += "rt{font-size:.42em;font-weight:700;color:#FFE58A;letter-spacing:0}"

def adegan(tag, who, jam, jp_ruby, ro, arti, note):
    """FORMAT BARU: mock layar video + subtitle app (tanpa gambar/klip asli). jp_ruby boleh pakai <ruby>."""
    return f"""<body><div class='pad' style='top:110px'><span class='tag'>{tag}</span>
<div style='margin-top:30px;border-radius:28px;overflow:hidden;box-shadow:10px 10px 0 {RED}'>
<div style='height:470px;background:linear-gradient(160deg,#2B3557 0%,#0E1324 100%);position:relative'>
 <div style='position:absolute;left:30px;top:26px;background:rgba(255,255,255,.14);color:#fff;font-size:30px;font-weight:800;padding:8px 18px;border-radius:12px'>{who}</div>
 <div style='position:absolute;right:30px;top:26px;color:#fff;font-size:30px;font-weight:800'>🕔 {jam}</div>
 <div style='position:absolute;left:50%;top:44%;transform:translate(-50%,-50%);width:130px;height:130px;border-radius:50%;background:rgba(255,255,255,.16);display:flex;align-items:center;justify-content:center;color:#fff;font-size:64px'>▶</div>
 <div style='position:absolute;left:30px;right:30px;bottom:26px;text-align:center'>
  <div style='display:inline-block;background:rgba(0,0,0,.72);border-radius:14px;padding:6px 24px 12px'>
   <div style='{JF};color:#fff;font-weight:900;font-size:60px;line-height:1.75'>{jp_ruby}</div></div></div>
</div>
<div style='height:12px;background:#3A4363'><div style='width:63%;height:12px;background:{RED}'></div></div>
<div style='background:#fff;padding:26px 32px'>
 <div style='font-size:32px;font-weight:800;color:{RED}'>{ro}</div>
 <div style='font-size:42px;font-weight:900;color:{NAVY};margin-top:8px;line-height:1.25'>{arti}</div></div></div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:22px 28px;font-size:34px;line-height:1.4;margin-top:40px'>{note}</div></div></body>"""

def bedah(tag, head, parts, note):
    """parts: (kata, furigana/romaji, arti, warna)"""
    out = ""
    for k, ro, ar, col in parts:
        out += f"""<div style='display:flex;align-items:center;gap:26px;background:#fff;border:4px solid {col};border-radius:22px;padding:18px 26px;margin-top:20px'>
<div style='{JF};font-weight:900;font-size:56px;color:{col};flex:0 0 280px;text-align:center'>{k}</div>
<div><div style='font-size:30px;font-weight:800;color:{RED}'>{ro}</div><div style='font-size:36px;font-weight:800;color:{NAVY};line-height:1.25'>{ar}</div></div></div>"""
    return f"""<body><div class='pad' style='top:100px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:20px;font-size:58px'>{head}</div>{out}
<div style='background:{YEL};color:{NAVY};border-radius:18px;padding:20px 28px;font-size:34px;font-weight:700;line-height:1.4;margin-top:28px'>{note}</div></div></body>"""

GRID = ("background-color:#FBF8F1;background-image:linear-gradient(#DCE3F0 2px,transparent 2px),linear-gradient(90deg,#DCE3F0 2px,transparent 2px);"
        "background-size:54px 54px")

def kotoba(no, total, judul, rows):
    """Tabel 10 kata: No | Jepang + romaji | Arti. Latar kertas grid tipis. Semua teks >=28px."""
    out = ""
    for i, (jp, ro, ar) in enumerate(rows, 1):
        bg = "#fff" if i % 2 else "#EEF1F8"
        fs = 40 if len(jp) <= 5 else (36 if len(jp) <= 7 else 32)
        out += f"""<div style='display:flex;align-items:center;background:{bg};border-bottom:2px solid {NAVY};min-height:98px'>
<div style='flex:0 0 66px;align-self:stretch;display:flex;align-items:center;justify-content:center;background:{RED};color:#fff;font-weight:900;font-size:34px'>{i}</div>
<div style='flex:1 1 auto;padding:8px 18px;min-width:0'><div style='{JF};font-weight:900;font-size:{fs}px;color:{NAVY};line-height:1.15;white-space:nowrap'>{jp}</div>
<div style='font-size:28px;font-weight:700;color:{RED};line-height:1.1;margin-top:2px'>{ro}</div></div>
<div style='flex:0 0 360px;padding:8px 18px;font-size:30px;font-weight:700;color:{NAVY};line-height:1.2;border-left:2px solid {NAVY};align-self:stretch;display:flex;align-items:center'>{ar}</div></div>"""
    head = f"""<div style='display:flex;background:{NAVY};color:#fff;font-weight:800;font-size:28px'>
<div style='flex:0 0 66px;padding:12px 0;text-align:center'>No</div><div style='flex:1 1 auto;padding:12px 18px'>Jepang · Romaji</div><div style='flex:0 0 360px;padding:12px 18px'>Arti</div></div>"""
    return f"""<body style='{GRID}'><div style='position:absolute;left:40px;right:40px;top:46px'>
<div style='display:flex;align-items:center;gap:18px;margin-bottom:16px'><span style='background:{RED};color:#fff;font-weight:900;font-size:30px;padding:6px 16px;border-radius:10px'>{no}/{total}</span>
<span style='font-weight:900;font-size:44px;color:{NAVY}'>{judul}</span></div>
<div style='border:3px solid {NAVY};border-radius:18px;overflow:hidden;box-shadow:8px 8px 0 {NAVY}'>{head}{out}</div></div></body>"""

def ruby(k, r): return f"<ruby>{k}<rt>{r}</rt></ruby>"

POSTS = {
# 30 Des 10:00 — FORMAT BARU "1 ADEGAN 1 PELAJARAN": senpai bilang 今日はもう上がっていいよ (上がる = selesai shift)
"ad01-agatte-ii-yo": (
 C.kanji("上がる", "agaru", "Bukan cuma 'naik'", "Senpai bilang ini jam 5 sore", PH + "unsplash_1589793463357-5fb813435467.jpg"),
 [
 text("Senpai bilang<br>" + PINK.format("もう上がっていいよ") + "<br>kamu malah bingung disuruh naik ke mana?", "Di tempat kerja Jepang, 上がる punya arti lain. Salah tangkap = kamu masih kerja pas yang lain udah pulang.", dark=True, top=300),
 adegan("ADEGAN", "先輩 senpai", "17:00", ruby("今日", "きょう") + "はもう" + ruby("上", "あ") + "がっていいよ",
  "kyou wa mou agatte ii yo", "Hari ini kamu udah boleh pulang (selesai kerja) kok.",
  "Diucapin ke kamu pas jam kerja selesai atau kerjaan udah sepi."),
 bedah("BEDAH KATA", "Satu kalimat, 4 potong", [
  ("今日は", "kyou wa", "hari ini", NAVY),
  ("もう", "mou", "udah / sekarang udah", NAVY),
  ("上がって", "agatte · dari 上がる", "selesai shift, pulang kerja", RED),
  ("いいよ", "ii yo", "boleh kok (santai, dari atasan)", GREEN)],
  "上がる aslinya 'naik'. Di kerja: naik dari lantai pabrik = selesai shift."),
 vocab("KAPAN DIPAKAI", [("何時に上がる？", "nanji ni agaru?", "Kamu selesai shift jam berapa?"), ("お先に上がります", "osaki ni agarimasu", "Aku selesai duluan ya"), ("上がっていいよ", "agatte ii yo", "Udah boleh pulang"), ("まだ上がれない", "mada agarenai", "Belum bisa pulang")]),
 awas("CARA JAWAB", [
  ("✓ PALING AMAN", "お先に失礼します", "osaki ni shitsurei shimasu", "= Saya pamit duluan ya (bilang ありがとうございます dulu)", GREEN),
  ("✕ ANEH DI KERJA", "はい、さようなら", "hai, sayounara", "= Iya, selamat tinggal (kesannya kayak pisah lama)", RED)],
  "Kerjaan belum beres? Bilang: すみません、これだけ終わらせてもいいですか (boleh aku beresin ini dulu?)."),
 check("SCREENSHOT INI", "Pas disuruh pulang:", ["上がる = selesai shift", "Jawab: お先に失礼します", "Belum beres: これだけ終わらせても…", "Dibalas お疲れ様 → お疲れ様です"], dark=False),
 cta("上がる di tempat kerja artinya: A. naik tangga atau B. selesai shift?", "Jawab A/B. Kirim ke temen yang mau berangkat kerja."),
 ]),
# 30 Des 20:00 — SERI KOTOBA PER BIDANG #1: pabrik makanan 飲食料品製造業 (50 kata, 5 kategori)
"kb01-pabrik-makanan": (
 C.sticker(PH + "unsplash_1762330018258-2cf9b8f80618.jpg", ["<r>50 kata</r> wajib", "di pabrik makanan", "Jepang"], "Tokutei Ginou 飲食料品製造業", logo=True).replace("top:380px", "top:240px"),
 [
 text("Hari pertama di pabrik makanan, " + PINK.format("kata-kata ini bakal kamu dengar terus."), "Dibagi 5: seragam & masuk area · kebersihan · alat & mesin · kata kerja proses · cek & keselamatan. Save dulu, hafalin pelan-pelan.", dark=True, top=300),
 kotoba(1, 5, "Seragam & masuk area", [
  ("白衣", "hakui", "baju kerja putih"), ("帽子", "boushi", "topi / penutup rambut"), ("長靴", "nagagutsu", "sepatu bot karet"),
  ("手袋", "tebukuro", "sarung tangan"), ("マスク", "masuku", "masker"), ("更衣室", "kouishitsu", "ruang ganti"),
  ("エアシャワー", "ea shawaa", "ruang semprot udara sebelum masuk"), ("粘着ローラー", "nenchaku rooraa", "roller perekat (buang rambut/debu)"),
  ("髪の毛", "kami no ke", "rambut"), ("異物", "ibutsu", "benda asing (nyampur ke produk)")]),
 kotoba(2, 5, "Kebersihan & higienis", [
  ("衛生", "eisei", "higienis"), ("手洗い", "tearai", "cuci tangan"), ("消毒", "shoudoku", "disinfeksi"),
  ("アルコール", "arukooru", "alkohol semprot"), ("洗剤", "senzai", "sabun cuci"), ("殺菌", "sakkin", "sterilisasi (bunuh kuman)"),
  ("清掃", "seisou", "bersih-bersih area"), ("食中毒", "shokuchuudoku", "keracunan makanan"),
  ("賞味期限", "shoumi kigen", "batas paling enak dimakan"), ("消費期限", "shouhi kigen", "batas aman dimakan")]),
 kotoba(3, 5, "Alat & mesin", [
  ("包丁", "houchou", "pisau dapur"), ("まな板", "manaita", "talenan"), ("はかり", "hakari", "timbangan"),
  ("温度計", "ondokei", "termometer"), ("ベルトコンベア", "beruto konbea", "ban berjalan"), ("包装機", "housouki", "mesin pengemas"),
  ("冷蔵庫", "reizouko", "kulkas"), ("冷凍庫", "reitouko", "freezer"), ("台車", "daisha", "troli dorong"), ("スイッチ", "suicchi", "tombol / saklar")]),
 kotoba(4, 5, "Kata kerja proses", [
  ("切る", "kiru", "memotong"), ("混ぜる", "mazeru", "mencampur / mengaduk"), ("量る", "hakaru", "menimbang"),
  ("焼く", "yaku", "memanggang"), ("揚げる", "ageru", "menggoreng"), ("煮る", "niru", "merebus"),
  ("冷やす", "hiyasu", "mendinginkan"), ("詰める", "tsumeru", "mengisi ke wadah"), ("包む", "tsutsumu", "membungkus"), ("並べる", "naraberu", "menyusun berjajar")]),
 kotoba(5, 5, "Cek & keselamatan", [
  ("確認", "kakunin", "cek / pastikan"), ("検品", "kenpin", "cek produk"), ("不良品", "furyouhin", "produk cacat"),
  ("温度", "ondo", "suhu"), ("ラベル", "raberu", "label"), ("非常停止ボタン", "hijou teishi botan", "tombol stop darurat"),
  ("危ない", "abunai", "bahaya!"), ("火傷", "yakedo", "luka bakar"), ("報告", "houkoku", "lapor"), ("止めて", "tomete", "hentikan!")]),
 cta("Kamu incar bidang kerja apa di Jepang?", "Jawab 1 kata. Kirim ke temen yang lagi di LPK."),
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
                ov = await pg.evaluate("()=>{const o=[];document.querySelectorAll('body *').forEach(e=>{if(e.tagName=='IMG'||e.tagName=='RT'||e.classList.contains('sh')||e.classList.contains('sun'))return;const r=e.getBoundingClientRect();if(r.width&&(r.right>1062||r.left<18||r.bottom>1340||(e.scrollWidth>e.clientWidth+2&&e.clientWidth>0)))o.push(e.tagName+'.'+e.className+':'+Math.round(r.left)+','+Math.round(r.right)+','+Math.round(r.bottom)+' sw'+e.scrollWidth+'/'+e.clientWidth)});return o.slice(0,6)}")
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
