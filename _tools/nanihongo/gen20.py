# gen20 (17 Des 2026): denda sepeda 青切符 (MOCK TIKET + DAFTAR DENDA batang) + DITANYA -> 2 JAWABAN (format baru, sosial). Base gen19.
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
SCR = sys.argv[1]
g19 = {}; exec(open("/home/claude/nanihongo/gen19.py").read().split("\nPOSTS = {")[0], g19)
CSS, text, cta, vocab, check, timeline, chat2 = [g19[k] for k in ('CSS','text','cta','vocab','check','timeline','chat2')]
PINK, C, PH, ORANGE = g19['PINK'], g19['C'], g19['PH'], g19['ORANGE']
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"; BLUE = "#1F5FBF"
J = 'font-family:"Noto Sans CJK JP",Poppins'

def tiket(tag, head, rows, note):
    """FORMAT BARU: mock tiket denda 青切符 (skema, ada cap CONTOH). rows: (label jp, isi, sorot)"""
    r = "".join(f"<div style='display:flex;gap:20px;align-items:center;margin-top:20px;" + ("background:#FFF3C4;border:5px solid " + RED + ";border-radius:16px;padding:16px 20px;" if h else "padding:0 20px;") + f"'><div style='flex:0 0 200px;font-size:32px;font-weight:800;color:{BLUE};{J}'>{a}</div><div style='flex:1;font-size:{46 if h else 36}px;font-weight:{900 if h else 700};color:{RED if h else NAVY};line-height:1.25;{J}'>{b}</div></div>" for a, b, h in rows)
    return f"""<body><div class='pad' style='top:100px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:22px;font-size:60px'>{head}</div>
<div style='margin-top:36px;background:#E3EEFB;border:5px solid {BLUE};border-radius:24px;padding:28px 26px 36px;box-shadow:10px 10px 0 {NAVY}'>
<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:4px dashed {BLUE};padding:0 10px 18px'><div style='{J};font-weight:900;font-size:52px;color:{BLUE}'>青切符 <span style='font-size:34px'>(ao-kippu)</span></div><div style='font-size:28px;font-weight:800;color:#fff;background:{NAVY};padding:6px 14px;border-radius:8px'>CONTOH</div></div>{r}</div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:24px 28px;font-size:36px;line-height:1.4;margin-top:44px'>{note}</div></div></body>"""

def denda(tag, head, rows, note):
    """FORMAT BARU: daftar denda dengan batang sesuai nominal. rows: (arti, jp, romaji, angka)"""
    mx = max(x[3] for x in rows); out = ""
    for ar, jp, ro, n in rows:
        col = RED if n >= 10000 else (ORANGE if n >= 6000 else NAVY)
        out += f"""<div style='display:flex;align-items:center;gap:20px;margin-top:20px'><div style='flex:1'><div style='font-size:37px;font-weight:800;color:{NAVY};line-height:1.2'>{ar}</div>
<div style='font-size:29px;font-weight:700;color:#5B6480;{J}'>{jp} · {ro}</div><div style='height:16px;border-radius:8px;background:#E4DCCB;margin-top:8px'><div style='height:16px;border-radius:8px;width:{n/mx*100:.0f}%;background:{col}'></div></div></div>
<div style='flex:0 0 220px;text-align:right;font-size:50px;font-weight:900;color:{col}'>¥{n:,}</div></div>""".replace(f"¥{n:,}", f"¥{n:,}".replace(",", "."))
    return f"""<body><div class='pad' style='top:90px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:20px;font-size:58px'>{head}</div><div style='margin-top:10px'>{out}</div>
<div style='font-size:32px;font-weight:600;color:{NAVY};margin-top:30px;line-height:1.35'>{note}</div></div></body>"""

def duakotak(tag, boxes):
    """2-3 kotak: (label, warna, isi besar, isi kecil)"""
    out = "".join(f"<div style='background:#fff;border:4px solid {c};border-radius:24px;padding:26px 30px;margin-top:32px'><span style='background:{c};color:#fff;font-weight:900;font-size:32px;padding:6px 16px;border-radius:10px'>{l}</span><div style='font-size:44px;font-weight:900;color:{NAVY};line-height:1.3;margin-top:18px'>{b}</div><div style='font-size:34px;font-weight:600;color:#4A5370;line-height:1.35;margin-top:8px'>{k}</div></div>" for l, c, b, k in boxes)
    return f"<body><div class='pad' style='top:130px'><span class='tag'>{tag}</span>{out}</div></body>"

def rumus(tag, head, steps, note):
    """diagram alur 3 langkah"""
    out = ""
    for i, (a, jp, ar) in enumerate(steps):
        if i: out += f"<div style='text-align:center;font-size:44px;line-height:1;color:{RED};font-weight:900;margin:12px 0'>↓</div>"
        out += f"<div style='display:flex;gap:26px;align-items:center;background:#fff;border:4px solid {NAVY};border-radius:24px;padding:22px 28px'><div style='flex:0 0 84px;height:84px;border-radius:50%;background:{RED};color:#fff;font-weight:900;font-size:48px;display:flex;align-items:center;justify-content:center'>{i+1}</div><div><div style='font-size:42px;font-weight:900;color:{NAVY}'>{a}</div><div style='{J};font-size:38px;font-weight:800;color:{RED}'>{jp}</div><div style='font-size:32px;font-weight:600;color:#4A5370'>{ar}</div></div></div>"
    return f"<body><div class='pad' style='top:120px'><span class='tag'>{tag}</span><div class='h2' style='margin:22px 0 34px;font-size:60px'>{head}</div>{out}<div style='background:{NAVY};color:#fff;border-radius:18px;padding:22px 28px;font-size:35px;line-height:1.4;margin-top:36px'>{note}</div></div></body>"

def tanya(tag, items, tail=""):
    """FORMAT BARU: pertanyaan -> 2 pilihan jawaban. items: (no, q_jp, q_ro, q_ar, (jp,ro,ar) santai, (jp,ro,ar) menghindar)"""
    out = ""
    for no, q, ro, ar, a, b in items:
        k = "".join(f"<div style='flex:1;background:{c};color:#fff;border-radius:22px;padding:20px 22px'><div style='font-size:28px;font-weight:800;opacity:.95'>{l}</div><div style='{J};font-weight:900;font-size:{36 if len(x[0].replace('<br>',''))<=14 else 33}px;line-height:1.3;margin-top:6px'>{x[0]}</div><div style='font-size:28px;font-weight:600;line-height:1.25;margin-top:4px'>{x[1]}</div><div style='font-size:32px;font-weight:800;line-height:1.25;margin-top:8px'>{x[2]}</div></div>" for l, c, x in (("JAWAB SANTAI", GREEN, a), ("NGGAK MAU CERITA", NAVY, b)))
        out += f"""<div style='margin-top:34px'><div style='background:#fff;border:4px solid {NAVY};border-radius:30px 30px 30px 8px;padding:20px 28px;display:flex;gap:22px;align-items:center'><div style='flex:0 0 74px;height:74px;border-radius:50%;background:{RED};color:#fff;font-weight:900;font-size:42px;display:flex;align-items:center;justify-content:center'>{no}</div>
<div><div style='{J};font-weight:900;font-size:50px;color:{NAVY};line-height:1.2'>{q}</div><div style='font-size:30px;font-weight:700;color:{RED}'>{ro}</div><div style='font-size:36px;font-weight:700;color:{NAVY}'>{ar}</div></div></div>
<div style='display:flex;gap:18px;margin-top:16px'>{k}</div></div>"""
    return f"<body><div class='pad' style='top:100px'><span class='tag'>{tag}</span>{out}{tail}</div></body>"

NW = "<span style='white-space:nowrap'>{}</span>"
POSTS = {
# 27 Des 10:00 — SURVIVAL + ANGKA + TENGGAT. Sumber: NPA (npa.go.jp bicycle portal), Nagasaki Police rulebook, Ota-ku, Edogawa-ku
"sv03-denda-sepeda": (
 C.kanji("反則金", "hansokukin", "Denda sepeda", "Main HP di sepeda = ¥12.000", PH + "unsplash_1760365366785-8c5805de3085.jpg").replace("opacity:.22;", "opacity:.42;transform-origin:84% 0;transform:scale(1.42);"),
 [
 text("Sekali pegang HP di sepeda = " + PINK.format("±10 jam kerja hilang."), "Dendanya ¥12.000. Sejak 1 April 2026 polisi Jepang bisa kasih tiket denda ke pesepeda umur 16 tahun ke atas. Hitungannya pakai upah minimum rata-rata ¥1.177/jam.", dark=True, top=330),
 tiket("KENALAN DULU", "Ini yang kamu terima kalau kena", [
  ("違反", "携帯電話使用等（保持）<br><span style='font-size:32px'>= pegang HP sambil jalan</span>", 0),
  ("反則金", "¥12.000", 1),
  ("納付期限", "7 hari", 1)],
  "Bayar dalam 7 hari di bank atau kantor pos = selesai. Dihitung mulai besoknya."),
 denda("DAFTAR DENDA", "Yang paling sering kejadian", [
  ("Pegang HP sambil jalan", "ながらスマホ", "nagara sumaho", 12000),
  ("Nerobos palang kereta", "踏切", "fumikiri", 7000),
  ("Nerobos lampu merah", "信号無視", "shingou mushi", 6000),
  ("Lawan arah (jalur kanan)", "右側通行", "migigawa tsuukou", 6000),
  ("Nggak berhenti di tanda 止まれ", "一時不停止", "ichiji futeishi", 5000),
  ("Malam tanpa lampu", "無灯火", "mutouka", 5000),
  ("Sambil pegang payung", "傘さし運転", "kasasashi unten", 5000),
  ("Boncengan", "二人乗り", "futarinori", 3000)],
  ""),
 duakotak("LANGSUNG TIKET ATAU DITEGUR?", [
  ("LANGSUNG TIKET", RED, "Pegang HP, nerobos palang kereta, rem rusak", "Dianggap bahaya, jadi umumnya nggak cuma ditegur."),
  ("BIASANYA DITEGUR DULU", ORANGE, "Pelanggaran ringan, misal lewat trotoar", "Tapi kalau bikin orang lain bahaya, atau udah ditegur masih diulang, bisa kena tiket."),
  ("BUKAN TIKET, TAPI PIDANA", NAVY, "Naik sepeda habis minum alkohol", "Maks 3 tahun penjara atau denda ¥500.000.")]),
 timeline("KALAU DISTOP POLISI", "Jangan kabur. Urutannya gini:", [
  ("SAAT ITU", "Berhenti & tunjukin kartu", "在留カード (zairyuu kaado), wajib selalu dibawa", NAVY),
  ("SAAT ITU", "Terima 2 kertas", "青切符 (tiket) & 納付書 (nouhusho, slip bayar)".replace("nouhusho", "noufusho"), NAVY),
  ("MAKS 7 HARI", "Bayar di bank / kantor pos", "Simpan buktinya", RED),
  ("NGGAK DIBAYAR", "Masuk proses pidana", "Jauh lebih ribet dari ¥12.000", RED)]),
 vocab("KALIMAT PAS DISTOP", [("身分証を見せてください", "mibunshou o misete kudasai", "Polisi: tolong tunjukin identitas"), ("友達にもらいました", "tomodachi ni moraimashita", "Sepedanya dikasih temen"), ("どこで払えますか", "doko de haraemasu ka", "Bayarnya di mana?"), ("やさしい日本語でお願いします", "yasashii nihongo de onegai shimasu", "Tolong pakai bahasa Jepang gampang")]),
 check("SCREENSHOT INI", "Sebelum gowes:", ["HP masuk tas", "Jalur kiri, bukan kanan", "Lampu nyala kalau gelap", "Berhenti total di 止まれ", "Sepeda bekas? Ganti nama 防犯登録"], dark=False),
 cta("Naik sepeda sambil pegang HP, dendanya berapa?", "Jawab angkanya. Kirim ke temen yang tiap hari gowes ke pabrik."),
 ]),
# 27 Des 20:00 — FORMAT BARU: DITANYA -> 2 JAWABAN (sosial-ngobrol)
"dj01-ditanya-personal": (
 C.sticker(PH + "unsplash_1748582903405-f4297a560b38.jpg", ["Orang Jepang nanya:", "<r>\"Udah punya pacar?\"</r>", "Kamu jawab apa?"], "5 pertanyaan + jawaban aman", logo=True).replace("top:380px", "top:215px").replace("top:110px", "top:90px"),
 [
 text("Kamu jawab はい, terus diem. " + PINK.format("Obrolannya mati di situ."), "Padahal pertanyaan kayak gini sering jadi pembuka obrolan. Siapin jawabannya, biar nggak kaget.", dark=True, top=330),
 rumus("RUMUS 3 LANGKAH", "Jawab, tambahin, tanya balik", [
  ("Jawab singkat", "25歳です", "nijuugo-sai desu = umurku 25"),
  ("Tambah 1 info", "スラバヤから来ました", "surabaya kara kimashita = aku dari Surabaya"),
  ("Tanya balik", "田中さんは？", "tanaka-san wa? = kalau Tanaka-san?")],
  "Nggak mau cerita juga boleh. Di tiap pertanyaan ada versi menghindar yang sopan."),
 tanya("PERTANYAAN 1–2", [
  (1, "彼女いるの？", "kanojo iru no? (ke cewek: 彼氏 kareshi)", "Punya pacar?", ("いません。<br>募集中です！", "imasen. boshuuchuu desu", "Nggak ada. Lagi cari nih!"), ("それは秘密です", "sore wa himitsu desu", "Rahasia dong")),
  (2, "おいくつですか", "oikutsu desu ka", "Umurnya berapa?", ("25歳です", "nijuugo-sai desu", "25 tahun"), ("いくつに見えますか", "ikutsu ni miemasu ka", "Kelihatannya berapa?"))]),
 tanya("PERTANYAAN 3–4", [
  (3, "お酒、飲まないの？", "osake, nomanai no?", "Nggak minum alkohol?", ("宗教上、<br>飲めないんです", "shuukyoujou, nomenain desu", "Karena agama, nggak bisa"), ("お茶で大丈夫です", "ocha de daijoubu desu", "Aku teh aja")),
  (4, "いつまで日本にいるの？", "itsu made nihon ni iru no?", "Sampai kapan di Jepang?", ("3年の予定です", "san-nen no yotei desu", "Rencananya 3 tahun"), ("まだ決めていません", "mada kimete imasen", "Belum mutusin"))]),
 tanya("PERTANYAAN 5", [
  (5, "給料、いくら？", "kyuuryou, ikura?", "Gajimu berapa?", ("生活できるくらいです", "seikatsu dekiru kurai desu", "Cukup buat hidup"), ("それはちょっと…", "sore wa chotto…", "Itu agak… (nggak mau jawab)"))],
  f"<div style='background:#fff;border:4px solid {RED};border-radius:24px;padding:26px 30px;margin-top:44px'><span style='background:{RED};color:#fff;font-weight:900;font-size:30px;padding:6px 16px;border-radius:10px'>DITANYA TERUS & NGGAK NYAMAN?</span><div style='{J};font-weight:900;font-size:42px;color:{NAVY};margin-top:18px;line-height:1.3'>その話はちょっと苦手です</div><div style='font-size:30px;font-weight:700;color:{RED}'>sono hanashi wa chotto nigate desu</div><div style='font-size:36px;font-weight:700;color:{NAVY};margin-top:6px'>= Aku kurang nyaman bahas itu</div></div>"),
 chat2("CONTOH PAS ISTIRAHAT", "田中", [
  ('a', "彼女いるの？", "Punya pacar?"),
  ('k', "いません。募集中です！", "Nggak ada. Lagi cari nih!"),
  ('a', "はは、どんな人が好き？", "Haha, suka yang gimana?"),
  ('k', "優しい人です。田中さんは？", "Yang baik. Kalau Tanaka-san?")],
  "Kuncinya di 〜さんは？ Giliran dia yang cerita."),
 check("SCREENSHOT INI", "Biar nggak nge-blank:", ["Jawab singkat dulu", "Tambah 1 info", "Tanya balik: 〜さんは？", "Nggak mau cerita: 秘密です", "Nggak nyaman: ちょっと苦手です"], dark=False),
 cta("Dari 5 pertanyaan ini, mana yang paling males kamu jawab?", "Jawab angkanya 1–5. Kirim ke temen yang lagi di LPK."),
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
