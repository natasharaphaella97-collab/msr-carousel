# gen25 (22 Des 2026): FORMAT BARU "MOCK REMOTE AC" (survival musim dingin: tombol kanji 暖房/冷房/除湿, patokan 20°C Kemen. Lingkungan Jepang)
# + CHAT LINE sosial: bales LINE お正月は何してた？ biar obrolan nggak mati (salah vs nyambung). Base gen24.
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
SCR = sys.argv[1]
g24 = {}; sys.argv = [sys.argv[0], SCR]; exec(open("/home/claude/nanihongo/gen24.py").read().split("\nPOSTS = {")[0], g24)
CSS, text, cta, check, awas, tabel = g24['CSS'], g24['text'], g24['cta'], g24['check'], g24['awas'], g24['tabel']
C, PH, PINK = g24['C'], g24['PH'], g24['PINK']
g17 = {}; exec(open("/home/claude/nanihongo/gen17.py").read().split("\nPOSTS = {")[0], g17)
chat2, vocab = g17['chat2'], g17['vocab']
g20 = {}; exec(open("/home/claude/nanihongo/gen20.py").read().split("\nPOSTS = {")[0], g20)
rumus = g20['rumus']
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"; YEL = "#FFE58A"
JF = 'font-family:"Noto Sans CJK JP",Poppins'

def remote(tag, head, layar, btns, note):
    """FORMAT BARU: mock remote AC. btns: list baris, tiap baris list (jp, romaji, arti, warna/None)."""
    rows = ""
    for row in btns:
        cells = ""
        for jp, ro, ar, col in row:
            bg = col or "#E9ECF3"; fg = "#fff" if col else NAVY; sub = "#fff" if col else RED
            cells += f"""<div style='flex:1;background:{bg};border-radius:22px;padding:14px 10px 16px;text-align:center;box-shadow:0 6px 0 rgba(0,0,0,.18)'>
<div style='{JF};font-weight:900;font-size:46px;color:{fg};line-height:1.15'>{jp}</div>
<div style='font-size:28px;font-weight:700;color:{sub};line-height:1.2'>{ro}</div>
<div style='font-size:30px;font-weight:800;color:{fg};line-height:1.2'>{ar}</div></div>"""
        rows += f"<div style='display:flex;gap:18px;margin-top:18px'>{cells}</div>"
    return f"""<body><div class='pad' style='top:70px'><span class='tag'>{tag}</span>
<div class='h2' style='margin-top:16px;font-size:56px'>{head}</div>
<div style='margin:24px 0 0;background:#fff;border:5px solid {NAVY};border-radius:60px 60px 40px 40px;padding:26px 30px 30px;box-shadow:10px 10px 0 {NAVY}'>
<div style='background:#C9D7C2;border-radius:18px;padding:12px 24px;display:flex;justify-content:space-between;align-items:center;border:3px solid #8FA388'>
<div style='{JF};font-weight:900;font-size:44px;color:#1E2B1A'>{layar[0]}</div><div style='font-weight:900;font-size:64px;color:#1E2B1A'>{layar[1]}</div></div>
{rows}</div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:20px 28px;font-size:34px;line-height:1.35;margin-top:30px'>{note}</div></div></body>"""

POSTS = {
# 1 Jan 10:00 — SURVIVAL musim dingin (pemenang ke-3) + FORMAT BARU mock remote AC. Cover N sticker (foto AC di ruang tamu, Unsplash)
"sv02-remote-ac": (
 C.sticker(PH + "unsplash_1761330440311-16e160cad236.jpg", ["Remote AC Jepang", "tulisannya <r>kanji</r>", "semua?"], "Salah pencet, kamar makin dingin", logo=True),
 [
 text("Kedinginan, nyalain AC,<br>eh yang keluar " + PINK.format("angin dingin."), "Bukan AC-nya rusak. Kamu kepencet 冷房 (reibou), mode AC dingin. Yang kamu cari: 暖房 (danbou).", dark=True, top=300),
 text("Di apartemen & asrama Jepang, " + "<span style='color:#C8102E'>AC = pemanas.</span>", "Kebanyakan kamar nggak punya pemanas lain. Jadi tiap musim dingin kamu bakal pegang remote ini tiap hari.", "Patokan dari Kementerian Lingkungan Jepang: suhu ruangan ±20°C pas pakai pemanas."),
 remote("REMOTE AC-MU", "Kenali 8 tombol ini", ("暖房", "20℃"), [
  [("暖房", "danbou", "Panas", RED), ("冷房", "reibou", "Dingin", NAVY)],
  [("除湿", "joshitsu", "Kering", None), ("送風", "soufuu", "Kipas", None)],
  [("温度", "ondo", "Suhu ▲▼", None), ("風量", "fuuryou", "Kuat angin", None)],
  [("風向", "fuukou", "Arah angin", None), ("切タイマー", "kiri taimaa", "Timer mati", None)],
 ], "Tombol paling gede biasanya 運転/停止 (unten/teishi) = nyala/mati."),
 awas("AWAS KETUKER", [
  ("✕ BIKIN MAKIN DINGIN", "冷房 / 除湿 (ドライ)", "reibou / joshitsu (dorai)", "= AC dingin / pengering udara", RED),
  ("✓ YANG KAMU CARI", "暖房", "danbou", "= Pemanas. Layar biasanya ada ikon matahari ☀", "#1E8E5A")],
  "Ada tombol 自動 (jidou)? Itu mode otomatis, AC milih sendiri panas atau dingin."),
 check("SCREENSHOT INI", "Malam dingin, sebelum tidur:", ["Mode 暖房, bukan 冷房", "Suhu ±20°C dulu", "風向 (arah angin) ke bawah", "Pasang 切タイマー 1–2 jam", "Pakai baju hangat & selimut", "AC rusak? Bilang ke pengelola:<br>エアコンが壊れました"], dark=False),
 cta("Kamu pernah salah pencet <span class='jp'>冷房</span> pas lagi kedinginan?", "Jawab PERNAH atau BELUM. Kirim ke temen yang lagi di Jepang."),
 ]),
# 1 Jan 20:00 — CHAT LINE (pemenang ke-2) + sosial ngobrol: お正月は何してた？ Cover B stack tint (tangan + HP)
"ch04-line-obrolan": (
 C.stack(PH + "unsplash_1592890288564-76628a30a657.jpg", "Bales LINE", "jangan", "cuma 1 kata", tag="Biar obrolan sama orang Jepang nggak mati", tint=True),
 [
 text("Kamu jawab pendek,<br>dia " + PINK.format("bingung mau bales apa."), "Habis libur tahun baru, temen atau senpai Jepang pasti nanya: お正月は何してた？ (oshougatsu wa nani shiteta?) = Tahun baru ngapain aja?", dark=True, top=300),
 chat2("✕ OBROLAN MATI", "先輩", [
  ("a", "お正月は何してた？", "Tahun baru ngapain aja?"),
  ("me", "家にいました。", "Di rumah aja."),
  ("a", "そっか…", "Oh gitu…"),
 ], "Nggak salah grammar. Tapi dia nggak punya bahan buat nanya lagi."),
 rumus("RUMUSNYA", "Jawab + 1 cerita + tanya balik", [
  ("Jawab", "寮でゆっくりしました", "Santai di asrama"),
  ("Tambah 1 cerita", "友達とナシゴレンを作りました", "Masak nasi goreng bareng temen"),
  ("Tanya balik", "先輩は？", "Kalau senpai gimana?"),
 ], "Tanya balik = kasih dia giliran cerita. Orang suka ditanya."),
 chat2("✓ OBROLAN NYAMBUNG", "先輩", [
  ("a", "お正月は何してた？", "Tahun baru ngapain aja?"),
  ("me", "友達とナシゴレンを<br>作りました！先輩は？", "Masak nasi goreng bareng temen! Kalau senpai?"),
  ("a", "実家に帰って、おせち食べたよ", "Pulang ke rumah ortu, makan osechi"),
  ("me", "いいですね！おせちって何ですか？", "Asik! Osechi itu apa?"),
 ]),
 vocab("SIMPAN 4 KALIMAT INI", [("〇〇さんは？", "... san wa?", "Kalau kamu gimana?"), ("いいですね！", "ii desu ne!", "Asik ya! / Enak ya!"), ("〇〇って何ですか？", "... tte nan desu ka?", "... itu apa?"), ("今度教えてください", "kondo oshiete kudasai", "Lain kali ajarin ya")]),
 cta("Tahun baru kamu ngapain?", "Jawab 1 kata: TIDUR, KERJA, atau JALAN. Kirim ke temen yang lagi di Jepang."),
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
