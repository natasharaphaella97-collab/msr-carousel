import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
ns = {}; exec(open("/home/claude/nanihongo/gen6.py").read().split("POSTS = {")[0], ns)
CSS, text, cta, vocab, tiers, check = ns['CSS'], ns['text'], ns['cta'], ns['vocab'], ns['tiers'], ns['check']
R, PINK, J = ns['R'], ns['PINK'], ns['J']
import covers as C
PH = "/home/claude/nanihongo/photos/"
CS = "CHEAT SHEET"
SCR = sys.argv[1]

POSTS = {
# 15 Des 10:00 — tier list belanja hemat (stack, p_cash)
"tl04-belanja-hemat": (
 C.stack(PH + "p_cash.jpg", "Belanja hemat", "TIER LIST", "di Jepang", "DARI PALING MURAH"),
 [
 text("Tinggal di Jepang, " + R.format("tempat belanja nentuin sisa gaji."), "Barang yang sama bisa beda harga jauh antara konbini, supermarket, dan toko diskon. Ini ranking versi hemat."),
 tiers("TIER LIST TEMPAT BELANJA", [('S', ["業務スーパー", "Supermarket jam diskon"]), ('A', ["100均 (Daiso dll)", "ドラッグストア"]), ('B', ["ドン・キホーテ"]), ('C', ["コンビニ"])]),
 text("Kenapa konbini " + R.format("tier C?"), "Praktis & buka 24 jam, tapi harganya paling mahal. Minuman & snack yang sama sering lebih murah di ドラッグストア atau supermarket."),
 vocab("BACA DI LABEL & RAK", [("値引き", "nebiki", "Potongan harga"), ("見切り品", "mikirihin", "Barang obral (mau habis)"), ("特売", "tokubai", "Harga promo"), ("お買い得", "okaidoku", "Lagi murah / hemat")]),
 text("Mau dapat " + PINK.format("diskon 半額?"), "Supermarket biasanya tempel stiker diskon di bento & lauk menjelang sore-malam sebelum tutup. Jamnya beda tiap toko, jadi perhatiin toko dekat rumahmu.", dark=True),
 check("SCREENSHOT INI", "Biar belanja hemat:", ["Stok bahan di 業務スーパー", "Bento malam cari stiker 値引き", "Snack & minuman di ドラッグストア", "Barang rumah di 100均", "Konbini buat darurat aja"], dark=False),
 cta("Belanja harian, kamu lebih sering ke mana?", "A. " + J.format("100均") + "  B. " + J.format("業務スーパー") + ". Jawab A/B. Kirim ke temen yang mau kerja di Jepang."),
 ]),
# 15 Des 20:00 — cheat sheet minta tolong ada levelnya (hinomaru)
"cs29-minta-tolong": (
 C.hinomaru(CS, "Minta tolong di Jepang <span style='color:#FF4D5E'>ada levelnya.</span>", "Salah level ke atasan = kedengeran nggak sopan."),
 [
 text("Minta tolong juga " + R.format("ada levelnya."), "Ke temen boleh pendek. Ke atasan atau pelanggan, kalimatnya makin panjang makin sopan."),
 vocab("KE TEMEN", [("手伝って", "tetsudatte", "Bantuin dong"), ("手伝ってくれる？", "tetsudatte kureru?", "Bantuin ya?"), ("ちょっといい？", "chotto ii?", "Bentar, boleh?"), ("お願い！", "onegai!", "Tolong ya!")]),
 vocab("SOPAN & FORMAL", [("手伝ってください", "tetsudatte kudasai", "Tolong bantu"), ("手伝ってもらえますか？", "tetsudatte moraemasu ka", "Bisa bantu?"), ("手伝っていただけますか？", "tetsudatte itadakemasu ka", "Boleh minta bantuannya? (formal)"), ("お願いできますか？", "onegai dekimasu ka", "Bisa saya minta tolong?")]),
 vocab("JAWABANNYA", [("いいよ", "ii yo", "Boleh (santai)"), ("もちろん", "mochiron", "Tentu"), ("かしこまりました", "kashikomarimashita", "Baik, siap (formal)"), ("今ちょっと…", "ima chotto…", "Sekarang agak… (nggak bisa)")]),
 text("Ke atasan, " + PINK.format("buka dulu pakai ini."), "お忙しいところすみません (oisogashii tokoro sumimasen) = maaf ganggu, lagi sibuk ya. Baru lanjut 〜ていただけますか.", dark=True),
 cta("Minta tolong ke atasan, kamu bilang?", "A. " + J.format("手伝って") + "  B. " + J.format("手伝っていただけますか") + ". Jawab A/B."),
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
                ov = await pg.evaluate("()=>{const o=[];document.querySelectorAll('body *').forEach(e=>{if(e.tagName=='IMG'||e.classList.contains('sh'))return;const r=e.getBoundingClientRect();if(r.width&&(r.right>1062||r.left<18||r.bottom>1340))o.push(e.tagName+'.'+e.className+':'+Math.round(r.left)+','+Math.round(r.right)+','+Math.round(r.bottom))});return o.slice(0,4)}")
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
