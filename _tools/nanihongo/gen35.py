# gen35 (2 Jan 2027): ADEGAN #3 お先に失礼します + TABEL SITUASI ditegur atasan. Dibuat dari gen33. (asal: gen33 31 Des 2026): 1 ADEGAN 1 PELAJARAN #2 適当に (pemenang awal ad01 上がる skor 43 + 1 follow di jam ke-28)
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
# 12 Jan 10:00 — 1 ADEGAN 1 PELAJARAN #3: お先に失礼します
"ad03-osaki-ni": (
 C.kanji("お先に", "osaki ni", "Duluan", "Jam pulang, senpai masih kerja. Kamu bilang apa?", PH + "p_shinjuku_night.jpg").replace("opacity:.22;", "opacity:.34;"),
 [
 text("Jam pulang, senpai masih kerja.<br>Kamu langsung " + PINK.format("cabut diem-diem?"), "Di Jepang ada 1 kalimat wajib sebelum pulang duluan. Nggak bilang = dianggap nggak sopan.", dark=True, top=300),
 adegan("ADEGAN", "あなた kamu", "17:30", ruby("お先", "さき") + "に" + ruby("失礼", "しつれい") + "します",
  "osaki ni shitsurei shimasu", "Saya pamit pulang duluan ya.",
  "Senpai biasanya jawab: お疲れ様でした (otsukaresama deshita) = makasih udah kerja keras."),
 bedah("BEDAH KATA", "Satu kalimat, 2 potong", [
  ("お先に", "osaki ni", "duluan (sebelum kamu)", RED),
  ("失礼します", "shitsurei shimasu", "saya permisi (maaf mengganggu)", NAVY)],
  "Artinya: \"maaf ya saya pulang duluan padahal kamu masih kerja\"."),
 vocab("KALIMAT SAUDARANYA", [("お疲れ様です", "otsukaresama desu", "Sapaan kerja (pagi–sore)"), ("お疲れ様でした", "otsukaresama deshita", "Jawaban ke yang pamit"), ("失礼します", "shitsurei shimasu", "Masuk ruangan / tutup telepon"), ("お先にどうぞ", "osaki ni douzo", "Silakan duluan")]),
 awas("AWAS SALAH", [
  ("✓ KE SENPAI / ATASAN", "お疲れ様です", "otsukaresama desu", "= aman ke siapa aja", GREEN),
  ("✕ JANGAN KE ATASAN", "ご苦労様です", "gokurousama desu", "= dipakai atasan ke bawahan", RED)],
  "Sebelum pamit, boleh tanya: 何か手伝うことはありますか？ (ada yang bisa saya bantu?)"),
 check("SCREENSHOT INI", "Mau pulang duluan:", ["Bilang お先に失礼します", "Senpai jawab お疲れ様でした", "Ke atasan: お疲れ様です, bukan ご苦労様", "Nggak pulang diem-diem"], dark=False),
 cta("Pulang duluan, kamu bilang apa?<br>A. さようなら<br>B. お先に失礼します", "Jawab A/B. Kirim ke temen yang mau berangkat kerja."),
 ]),
# 12 Jan 20:00 — TABEL SITUASI: ditegur atasan di kerja
"ts13-ditegur-atasan": (
 C.sticker(PH + "unsplash_1652211955967-99c892925469.jpg", ["Ditegur atasan?", "<r>Jangan</r> bilang", "でも…"], "8 kalimat biar nggak makin runyam", logo=True),
 [
 tabel("Pas ditegur atasan di kerja", [
  ("申し訳ありません", "moushiwake arimasen", "Mohon maaf (paling sopan)"),
  ("確認不足でした", "kakunin busoku deshita", "Saya kurang ngecek"),
  ("すぐに直します", "sugu ni naoshimasu", "Saya perbaiki sekarang"),
  ("気をつけます", "ki o tsukemasu", "Saya akan lebih hati-hati"),
  ("次から〇〇します", "tsugi kara 〇〇 shimasu", "Mulai besok saya 〇〇"),
  ("もう一度教えていただけますか", "mou ichido oshiete itadakemasu ka", "Boleh diajari sekali lagi?"),
  ("メモしてもいいですか", "memo shite mo ii desu ka", "Boleh saya catat?"),
  ("ご指導ありがとうございます", "goshidou arigatou gozaimasu", "Makasih sudah diarahkan")]),
 awas("AWAS SALAH", [
  ("✕ LANGSUNG NGELES", "でも… / だって…", "demo… / datte…", "= tapi… / habisnya… (atasan makin kesel)", RED),
  ("✓ MAAF DULU", "次から気をつけます", "tsugi kara ki o tsukemasu", "= didahului すみません: maaf, lain kali saya hati-hati", GREEN)],
  "Mau jelasin alasan? Maaf dulu, baru: 実は〇〇で… (jitsu wa 〇〇 de… = sebenarnya 〇〇…)"),
 cta("Pernah ditegur atasan di kerja? Jawab YA / NGGAK.", "Kirim ke temen yang lagi magang di Jepang."),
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
