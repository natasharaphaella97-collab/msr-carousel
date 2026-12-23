# gen26 (23 Des 2026): FORMAT BARU "MOCK STRUK + LABEL HARGA" (survival belanja harian: 税込/税抜, 軽減税率 8% vs 10%)
# + SOSIAL basa-basi musim dingin 寒いですね: JAWABAN MATI vs BIKIN NGOBROL (varian tanya()). Base gen25.
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
SCR = sys.argv[1]
g25 = {}; sys.argv = [sys.argv[0], SCR]; exec(open("/home/claude/nanihongo/gen25.py").read().split("\nPOSTS = {")[0], g25)
CSS, text, cta, check, tabel, rumus = [g25[k] for k in ('CSS','text','cta','check','tabel','rumus')]
C, PH, PINK = g25['C'], g25['PH'], g25['PINK']
g20 = {}; exec(open("/home/claude/nanihongo/gen20.py").read().split("\nPOSTS = {")[0], g20)
duakotak = g20['duakotak']
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"; GRAY = "#7A8199"; YEL = "#FFE58A"
JF = 'font-family:"Noto Sans CJK JP",Poppins'
MONO = 'font-family:"Noto Sans CJK JP",monospace'

def label(tag, head, nama, hon, zei, note):
    """FORMAT BARU: mock label harga rak (harga sebelum pajak besar, 税込 kecil)."""
    return f"""<body><div class='pad' style='top:110px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:22px;font-size:60px'>{head}</div>
<div style='margin-top:46px;background:{YEL};border:5px solid {NAVY};border-radius:20px;padding:30px 38px;box-shadow:10px 10px 0 {NAVY};position:relative'>
<div style='{JF};font-weight:800;font-size:44px;color:{NAVY}'>{nama}</div>
<div style='display:flex;align-items:flex-end;gap:16px;margin-top:6px'><div style='{JF};font-size:34px;font-weight:700;color:{NAVY};padding-bottom:22px'>本体価格</div>
<div style='font-weight:900;font-size:170px;line-height:1;color:{RED};letter-spacing:-4px'>{hon}</div><div style='{JF};font-weight:900;font-size:50px;color:{RED};padding-bottom:14px'>円</div></div>
<div style='{JF};font-size:36px;font-weight:700;color:{NAVY};margin-top:10px'>（税込 {zei}円）</div>
<div style='position:absolute;right:28px;bottom:30px;background:{RED};color:#fff;font-weight:900;font-size:30px;padding:8px 16px;border-radius:10px'>← ini yang dibayar</div></div>
<div style='display:flex;gap:20px;margin-top:44px'>
<div style='flex:1;background:#fff;border:4px solid {RED};border-radius:22px;padding:20px 24px'><div style='{JF};font-weight:900;font-size:44px;color:{RED}'>本体価格 / 税抜</div><div style='font-size:30px;font-weight:700;color:{RED}'>hontai kakaku / zeinuki</div><div style='font-size:36px;font-weight:800;color:{NAVY};margin-top:6px'>Belum termasuk pajak</div></div>
<div style='flex:1;background:#fff;border:4px solid {GREEN};border-radius:22px;padding:20px 24px'><div style='{JF};font-weight:900;font-size:44px;color:{GREEN}'>税込</div><div style='font-size:30px;font-weight:700;color:{GREEN}'>zeikomi</div><div style='font-size:36px;font-weight:800;color:{NAVY};margin-top:6px'>Sudah termasuk pajak</div></div></div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:22px 28px;font-size:35px;line-height:1.4;margin-top:36px'>{note}</div></div></body>"""

def struk(tag, head, lines, note):
    """FORMAT BARU: mock struk belanja dengan nomor penanda. lines: (kiri, kanan, no/None, gaya) gaya: ''|'b'(tebal)|'big'|'sep'"""
    out = ""
    for l, r, no, st in lines:
        if st == 'sep':
            out += "<div style='border-top:3px dashed #9AA0B4;margin:12px 0'></div>"; continue
        fs = 46 if st == 'big' else 34; fw = 900 if st in ('b', 'big') else 600
        badge = f"<span style='display:inline-flex;width:46px;height:46px;border-radius:50%;background:{RED};color:#fff;font-weight:900;font-size:30px;align-items:center;justify-content:center;margin-right:12px;flex:0 0 46px;font-family:Poppins'>{no}</span>" if no else "<span style='display:inline-block;width:58px'></span>"
        out += f"<div style='display:flex;align-items:center;{MONO};font-size:{fs}px;font-weight:{fw};color:#222;line-height:1.5'>{badge}<div style='flex:1'>{l}</div><div>{r}</div></div>"
    return f"""<body><div class='pad' style='top:60px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:14px;font-size:52px'>{head}</div>
<div style='margin:24px auto 0;width:820px;background:#fff;padding:30px 40px 34px;box-shadow:0 14px 30px rgba(0,0,0,.18);border-top:10px solid {NAVY}'>
<div style='{JF};text-align:center;font-weight:900;font-size:38px;color:#222'>領収書 <span style='font-size:30px;font-weight:700'>(contoh)</span></div>
<div style='border-top:3px dashed #9AA0B4;margin:12px 0'></div>{out}</div>
<div style='font-size:32px;font-weight:700;color:{NAVY};margin-top:24px;line-height:1.35'>{note}</div></div></body>"""

def tanya2(tag, items, tail=""):
    """varian tanya(): orang Jepang bilang -> JAWABAN MATI vs BIKIN NGOBROL. items: (no, jp, ro, ar, (jp,ro,ar) mati, (jp,ro,ar) nyambung)"""
    out = ""
    for no, q, ro, ar, a, b in items:
        k = ""
        for l, c, x, fl in (("JAWABAN MATI", GRAY, a, "0 0 300px"), ("BIKIN NGOBROL", GREEN, b, "1")):
            fs = 36 if len(x[0].replace('<br>', '')) <= 12 else 32
            k += f"<div style='flex:{fl};background:{c};color:#fff;border-radius:22px;padding:18px 22px'><div style='font-size:28px;font-weight:800'>{l}</div><div style='{JF};font-weight:900;font-size:{fs}px;line-height:1.3;margin-top:6px'>{x[0]}</div><div style='font-size:28px;font-weight:600;line-height:1.25;margin-top:4px'>{x[1]}</div><div style='font-size:30px;font-weight:800;line-height:1.25;margin-top:8px'>{x[2]}</div></div>"
        out += f"""<div style='margin-top:30px'><div style='background:#fff;border:4px solid {NAVY};border-radius:30px 30px 30px 8px;padding:18px 26px;display:flex;gap:22px;align-items:center'><div style='flex:0 0 70px;height:70px;border-radius:50%;background:{RED};color:#fff;font-weight:900;font-size:40px;display:flex;align-items:center;justify-content:center'>{no}</div>
<div><div style='{JF};font-weight:900;font-size:48px;color:{NAVY};line-height:1.2'>{q}</div><div style='font-size:30px;font-weight:700;color:{RED}'>{ro}</div><div style='font-size:34px;font-weight:700;color:{NAVY}'>{ar}</div></div></div>
<div style='display:flex;gap:16px;margin-top:14px'>{k}</div></div>"""
    return f"<body><div class='pad' style='top:80px'><span class='tag'>{tag}</span>{out}{tail}</div></body>"

KASIR = f"<div style='background:#fff;border:4px solid {NAVY};border-radius:30px 30px 30px 8px;padding:22px 28px;margin-top:26px'><div style='font-size:30px;font-weight:800;color:{RED}'>KASIR NANYA:</div><div style='{JF};font-weight:900;font-size:46px;color:{NAVY};line-height:1.25'>店内でお召し上がりですか？</div><div style='font-size:30px;font-weight:700;color:{RED}'>tennai de omeshiagari desu ka?</div><div style='font-size:34px;font-weight:700;color:{NAVY}'>= Mau makan di sini?</div></div>"

POSTS = {
# 2 Jan 10:00 — FORMAT BARU mock struk + label harga. Cover K 税込 (foto rak konbini Unsplash, tipis)
"sv04-baca-struk": (
 C.kanji("税込", "zeikomi", "Harga + pajak", "Rak ¥498, kasir ¥537. Kok beda?", PH + "unsplash_1766731574115-78e623815124.jpg").replace("opacity:.22;", "opacity:.34;"),
 [
 text("Bukan ditipu kasir. " + PINK.format("Kamu cuma belum bisa baca labelnya."), "Di Jepang, angka paling gede di label rak sering BELUM termasuk pajak. Yang kamu bayar ada di tulisan kecil di bawahnya.", dark=True, top=330),
 label("LABEL HARGA DI RAK", "Lihat yang kecil, bukan yang gede", "からあげ弁当", "498", "537", "Makanan bawa pulang kena pajak 8%. ¥498 + 8% = ¥537. Jadi siapin uang dari angka 税込."),
 struk("BACA STRUKNYA", "Struk konbini, dibedah 1–7", [
  ("おにぎり ※", "¥151", 1, ''),
  ("お茶 ※", "¥140", None, ''),
  ("パン ※", "¥162", None, ''),
  ("歯ブラシ", "¥220", None, ''),
  ("", "", None, 'sep'),
  ("小計 4点", "¥673", 2, 'b'),
  ("値引", "-¥20", 3, ''),
  ("合計", "¥653", 4, 'big'),
  ("(8%対象 ¥433)", "", 5, ''),
  ("(10%対象 ¥220)", "", None, ''),
  ("", "", None, 'sep'),
  ("お預かり", "¥1,000", 6, ''),
  ("お釣り", "¥347", 7, 'b')],
  "※ = barang kena pajak 8%. Sikat gigi bukan makanan, jadi 10%."),
 tabel("Arti nomor 1–7 di struk (+1 bonus)", [
  ("※ 軽減税率対象", "keigen zeiritsu taishou", "Pajak 8% (makanan & minuman)"),
  ("小計", "shoukei", "Subtotal"),
  ("値引 / 割引", "nebiki / waribiki", "Potongan harga / diskon"),
  ("合計", "goukei", "Total yang dibayar"),
  ("8%対象 / 10%対象", "hachi / juu paasento taishou", "Belanjaan per tarif pajak"),
  ("お預かり", "oazukari", "Uang yang kamu kasih"),
  ("お釣り", "otsuri", "Kembalian"),
  ("税込 ↔ 税抜", "zeikomi ↔ zeinuki", "Sudah ↔ belum termasuk pajak")]),
 duakotak("8% ATAU 10%?", [
  ("BAWA PULANG = 8%", GREEN, "持ち帰りで (mochikaeri de)", "Makanan & minuman non-alkohol yang dibawa pulang."),
  ("MAKAN DI SINI = 10%", RED, "店内で (tennai de)", "Makan di eat-in konbini atau di restoran."),
  ("SELALU 10%", NAVY, "Alkohol, obat, sabun, sikat gigi", "Semua barang yang bukan makanan/minuman.")]).replace("<span class='tag'>8% ATAU 10%?</span>", "<span class='tag'>8% ATAU 10%?</span>" + KASIR).replace("top:130px", "top:70px").replace("margin-top:32px", "margin-top:22px"),
 check("SCREENSHOT INI", "Sebelum ke kasir:", ["Lihat angka 税込, bukan yang gede", "※ di struk = pajak 8%", "Bawa pulang: 持ち帰りで", "Makan di sini: 店内で (10%)", "合計 = total, お釣り = kembalian"], dark=False),
 cta("Onigiri dimakan di eat-in konbini, pajaknya 8% atau 10%?", "Jawab angkanya. Kirim ke temen yang baru sampai Jepang."),
 ]),
# 2 Jan 20:00 — SOSIAL basa-basi musim dingin. Cover N sticker (foto salju Tokyo Unsplash)
"bb01-samui-desu-ne": (
 C.sticker(PH + "unsplash_1707480085924-3bdaf9558d07.jpg", ["Orang Jepang bilang", "<r>寒いですね</r>", "kamu jawab apa?"], "Jangan cuma そうですね", logo=True),
 [
 text("Jawab そうですね doang? " + PINK.format("Obrolannya mati di situ."), "Di Jepang, ngomongin cuaca = cara paling umum buat mulai ngobrol. Musim dingin gini, kalimat ini bakal kamu denger tiap hari di tempat kerja.", dark=True, top=330),
 rumus("RUMUS 3 LANGKAH", "Setuju, tambahin, tanya balik", [
  ("Setuju", "本当に寒いですね", "hontou ni samui desu ne = dingin banget ya"),
  ("Tambah 1 info", "インドネシアは一年中暑いです", "indoneshia wa ichinenjuu atsui desu = Indonesia panas terus"),
  ("Tanya balik", "田中さんは寒いの平気ですか？", "tanaka-san wa samui no heiki desu ka? = kamu tahan dingin?")],
  "3 kalimat pendek, obrolan jalan terus."),
 tanya2("KALIMAT 1–2", [
  (1, "寒いですね", "samui desu ne", "Dingin ya", ("そうですね", "sou desu ne", "Iya"), ("本当に！インドネシアは<br>一年中暑いので…", "hontou ni! indoneshia wa ichinenjuu atsui node…", "Banget! Di Indonesia panas terus sih…")),
  (2, "雪、見たことある？", "yuki, mita koto aru?", "Pernah lihat salju?", ("ないです", "nai desu", "Belum"), ("日本で初めて<br>見ました！", "nihon de hajimete mimashita!", "Pertama kali lihat di Jepang!"))]),
 tanya2("KALIMAT 3–4", [
  (3, "寒いの、大丈夫？", "samui no, daijoubu?", "Kuat dingin?", ("大丈夫です", "daijoubu desu", "Kuat"), ("まだ慣れないです。<br>寒さ対策ってありますか？", "mada narenai desu. samusa taisaku tte arimasu ka?", "Belum biasa. Ada tips biar hangat?")),
  (4, "風邪ひかないようにね", "kaze hikanai you ni ne", "Jangan sampai masuk angin ya", ("はい", "hai", "Iya"), ("ありがとうございます。<br>田中さんも気をつけて", "arigatou gozaimasu. tanaka-san mo ki o tsukete", "Makasih. Kamu juga hati-hati"))]),
 tanya2("KALIMAT 5", [
  (5, "今日、鍋にしない？", "kyou, nabe ni shinai?", "Hari ini makan nabe yuk?", ("いいです", "ii desu", "(bisa kedengeran: NGGAK)"), ("いいですね！<br>豚肉なしでもいいですか？", "ii desu ne! butaniku nashi demo ii desu ka?", "Asik! Boleh tanpa daging babi?"))],
  f"<div style='background:#fff;border:4px solid {RED};border-radius:24px;padding:24px 30px;margin-top:40px'><span style='background:{RED};color:#fff;font-weight:900;font-size:30px;padding:6px 16px;border-radius:10px'>AWAS</span><div style='font-size:38px;font-weight:900;color:{NAVY};margin-top:16px;line-height:1.3'><span style='{JF}'>いいです</span> sering artinya \"nggak usah\".</div><div style='font-size:34px;font-weight:700;color:{NAVY};margin-top:6px;line-height:1.35'>Mau ikut? Bilang <span style='{JF};color:{RED};font-weight:900'>いいですね！</span> (ii desu ne) biar jelas.</div></div>"),
 check("SCREENSHOT INI", "Biar obrolan nggak mati:", ["Setuju dulu: 本当に〜ですね", "Tambah 1 info soal Indonesia", "Tanya balik: 〜さんは？", "Diajak? いいですね！ bukan いいです", "Halal: 豚肉なしでもいいですか？"], dark=False),
 cta("Kamu udah pernah lihat salju langsung?", "Jawab YA atau BELUM. Kirim ke temen yang lagi kedinginan di Jepang."),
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
