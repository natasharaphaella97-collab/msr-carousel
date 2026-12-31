# gen33 (31 Des 2026): 1 ADEGAN 1 PELAJARAN #2 適当に (pemenang awal ad01 上がる skor 43 + 1 follow di jam ke-28)
# + SOSIAL+HALAL "diajak 新年会 tapi nggak minum" (chat LINE senpai + tabel 8 kalimat di meja + awas). Base gen23 (adegan, bedah) + gen16 chat2 + gen14 tabel.
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
SCR = sys.argv[1]
g23 = {}; sys.argv = [sys.argv[0], SCR]; exec(open("/home/claude/nanihongo/gen23.py").read().split("\nPOSTS = {")[0], g23)
CSS, text, cta, vocab, check, awas = g23['CSS'], g23['text'], g23['cta'], g23['vocab'], g23['check'], g23['awas']
C, PH, PINK = g23['C'], g23['PH'], g23['PINK']
adegan, bedah, ruby = g23['adegan'], g23['bedah'], g23['ruby']
g16 = {}; sys.argv = [sys.argv[0], SCR]; exec(open("/home/claude/nanihongo/gen16.py").read().split("\nPOSTS = {")[0], g16)
chat2 = g16['chat2']
g14 = {}; sys.argv = [sys.argv[0], SCR]; exec(open("/home/claude/nanihongo/gen14.py").read().split("\nPOSTS = {")[0], g14)
tabel = g14['tabel']
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"; YEL = "#FFE58A"

POSTS = {
# 10 Jan 10:00 — 1 ADEGAN 1 PELAJARAN #2: senpai bilang これ、適当に置いといて
"ad02-tekitou-ni": (
 C.stack(PH + "unsplash_1782948603191-065fb15e2e8e.jpg", "Senpai bilang", "適当に", "artinya bukan asal", tag="1 adegan 1 pelajaran", tint=True),
 [
 text("Senpai bilang<br>" + PINK.format("適当に置いといて") + "<br>terus kamu taruh asal lempar?", "適当 punya 2 arti yang kebalik. Salah tangkap = barang nyasar, kamu yang ditegur.", dark=True, top=300),
 adegan("ADEGAN", "先輩 senpai", "10:30", "これ、" + ruby("適当", "てきとう") + "に" + ruby("置", "お") + "いといて",
  "kore, tekitou ni oitoite", "Ini taruh aja di tempat yang pas ya.",
  "Diucapin sambil ngasih kardus. Senpai percaya kamu pilih tempat yang wajar."),
 bedah("BEDAH KATA", "Satu kalimat, 3 potong", [
  ("これ", "kore", "ini (barang yang dikasih)", NAVY),
  ("適当に", "tekitou ni", "sesuai yang pas / terserah kamu, asal wajar", RED),
  ("置いといて", "oitoite · dari 置いておいて", "taruh dulu ya (santai)", GREEN)],
  "Dari atasan ke kamu = \"kamu yang atur\". BUKAN \"asal-asalan\"."),
 vocab("2 ARTI 適当", [("適当な場所", "tekitou na basho", "Tempat yang cocok (+)"), ("適当に座って", "tekitou ni suwatte", "Duduk di mana aja, bebas (+)"), ("あの人は適当だ", "ano hito wa tekitou da", "Orang itu asal-asalan (−)"), ("適当に答えた", "tekitou ni kotaeta", "Jawab asal (−)")]),
 awas("CARA JAWAB", [
  ("✓ PALING AMAN", "ここでいいですか？", "koko de ii desu ka?", "= Di sini boleh? (tanya sambil nunjuk kalau ragu)", GREEN),
  ("✕ JANGAN BILANG", "適当にやりました", "tekitou ni yarimashita", "= Saya kerjain asal-asalan (kedengarannya malas)", RED)],
  "Mau bilang 'udah saya taruh'? Pakai: 〇〇に置きました (〇〇 ni okimashita)."),
 check("SCREENSHOT INI", "Pas denger 適当に:", ["Dari atasan = kamu yang atur, yang wajar", "Ragu? ここでいいですか？", "Soal orang/kerjaan = asal-asalan (−)", "Jangan bilang 適当にやりました"], dark=False),
 cta("適当に置いといて artinya: A. taruh asal lempar atau B. taruh di tempat yang pas?", "Jawab A/B. Kirim ke temen yang mau berangkat kerja."),
 ]),
# 10 Jan 20:00 — SOSIAL + HALAL: diajak 新年会 tapi nggak minum
"sk01-shinnenkai": (
 C.kanji("新年会", "shinnenkai", "Pesta awal tahun", "Diajak senpai, tapi kamu nggak minum?", PH + "p_tokyo_izakaya.jpg").replace("opacity:.22;", "opacity:.34;"),
 [
 text("Diajak " + PINK.format("新年会") + " tapi nggak minum alkohol?<br>Tetap datang.", "Di kantor Jepang, 新年会 = kesempatan ngobrol santai sama atasan. Nggak minum itu biasa, asal kamu tahu kalimatnya.", dark=True, top=300),
 chat2("LINE dari senpai", "先輩", [
  ("a", "来週の金曜、<br>新年会やるよ！来れる？", "Jumat depan ada 新年会! Bisa datang?"),
  ("k", "ありがとうございます！<br>ぜひ参加します。", "Makasih! Saya ikut ya."),
  ("k", "お酒は飲めないんですが、<br>大丈夫ですか？", "Saya nggak minum alkohol, nggak apa-apa?"),
  ("a", "もちろん！ソフトドリンクもあるよ", "Tentu! Ada minuman non-alkohol kok.")]).replace("font-size:46px", "font-size:42px"),
 tabel("8 kalimat di meja 新年会", [
  ("今年もよろしくお願いします", "kotoshi mo yoroshiku onegaishimasu", "Mohon bimbingannya tahun ini"),
  ("乾杯！", "kanpai!", "Bersulang!"),
  ("お酒は飲めないんです", "osake wa nomenain desu", "Saya nggak minum alkohol"),
  ("ウーロン茶でお願いします", "uuroncha de onegaishimasu", "Saya teh oolong aja"),
  ("これ、豚肉入ってますか？", "kore, butaniku haittemasu ka?", "Ini ada babinya nggak?"),
  ("お注ぎしましょうか？", "otsugi shimashou ka?", "Mau saya tuangin?"),
  ("年末年始はどうでしたか？", "nenmatsu nenshi wa dou deshita ka?", "Libur akhir tahun gimana?"),
  ("今日はありがとうございました", "kyou wa arigatou gozaimashita", "Makasih buat hari ini")]),
 awas("AWAS SALAH", [
  ("✕ TERLALU KETUS", "行きません", "ikimasen", "= Nggak pergi. (kedengarannya nolak orangnya)", RED),
  ("✓ KALAU NGGAK BISA", "その日はちょっと…すみません", "sono hi wa chotto… sumimasen", "= Hari itu agak susah… maaf ya", GREEN)],
  "乾杯 tunggu gelas semua terisi. Gelas teh juga ikut diangkat, nggak apa-apa."),
 cta("Kalau diajak 新年会, kamu: A. datang atau B. nolak halus?", "Jawab A/B. Kirim ke temen yang kerja di Jepang."),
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
