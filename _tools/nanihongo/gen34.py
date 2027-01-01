# gen34 (1 Jan 2027): KOTOBA BIDANG #3 konstruksi 建設 (50 kata, 5 kategori) + TABEL SITUASI istirahat makan siang (sosial rutin harian).
# Base gen23 (kotoba, text, cta) + gen14 (tabel, awas).
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
SCR = sys.argv[1]
g23 = {}; sys.argv = [sys.argv[0], SCR]; exec(open("/home/claude/nanihongo/gen23.py").read().split("\nPOSTS = {")[0], g23)
CSS, text, cta, kotoba = g23['CSS'], g23['text'], g23['cta'], g23['kotoba']
C, PH, PINK = g23['C'], g23['PH'], g23['PINK']
g14 = {}; sys.argv = [sys.argv[0], SCR]; exec(open("/home/claude/nanihongo/gen14.py").read().split("\nPOSTS = {")[0], g14)
tabel, awas = g14['tabel'], g14['awas']
CSS14 = g14.get('CSS', CSS)
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"

POSTS = {
# 11 Jan 10:00 — SERI KOTOBA BIDANG #3: konstruksi 建設
"kb03-konstruksi": (CSS,
 C.sticker(PH + "unsplash_1653280662710-1cac52cde6d7.jpg", ["<r>50 kata</r> wajib", "kerja konstruksi", "di Jepang"], "Tokutei Ginou 建設", logo=True).replace("top:380px", "top:300px"),
 [
 text("Hari pertama di proyek, " + PINK.format("kata-kata ini bakal diteriakin tiap pagi."), "Dibagi 5: orang & tempat · alat · bahan & mesin · instruksi · keselamatan. Save dulu, hafalin pelan-pelan.", dark=True, top=300),
 kotoba(1, 5, "Orang & tempat", [
  ("現場", "genba", "lokasi proyek"), ("職人", "shokunin", "tukang ahli"), ("親方", "oyakata", "bos tukang / mandor"),
  ("現場監督", "genba kantoku", "pengawas proyek"), ("作業員", "sagyouin", "pekerja"), ("足場", "ashiba", "perancah (scaffolding)"),
  ("詰所", "tsumesho", "ruang istirahat pekerja"), ("資材置き場", "shizai okiba", "tempat taruh bahan"), ("朝礼", "chourei", "apel pagi"), ("KY活動", "KY katsudou", "diskusi prediksi bahaya")]),
 kotoba(2, 5, "Alat", [
  ("ヘルメット", "herumetto", "helm"), ("安全帯", "anzentai", "sabuk pengaman / harness"), ("軍手", "gunte", "sarung tangan kerja"),
  ("安全靴", "anzengutsu", "sepatu safety"), ("ハンマー", "hanmaa", "palu"), ("スコップ", "sukoppu", "sekop"),
  ("一輪車", "ichirinsha", "gerobak dorong"), ("脚立", "kyatatsu", "tangga lipat"), ("メジャー", "mejaa", "meteran"), ("インパクト", "inpakuto", "bor obeng (impact)")]),
 kotoba(3, 5, "Bahan & mesin", [
  ("材料", "zairyou", "bahan"), ("コンクリート", "konkuriito", "beton"), ("生コン", "namakon", "beton cair (ready mix)"),
  ("型枠", "katawaku", "bekisting / cetakan beton"), ("木材", "mokuzai", "kayu"), ("ボルト", "boruto", "baut"),
  ("クレーン", "kureen", "crane"), ("ユンボ", "yunbo", "ekskavator"), ("ダンプ", "danpu", "truk jungkit"), ("養生", "youjou", "tutup / pelindung permukaan")]),
 kotoba(4, 5, "Instruksi", [
  ("運んで", "hakonde", "angkut ini"), ("持って", "motte", "pegang / bawa"), ("押さえて", "osaete", "tahan"),
  ("上げて", "agete", "angkat / naikin"), ("下ろして", "oroshite", "turunin"), ("測って", "hakatte", "ukur"),
  ("締めて", "shimete", "kencangin"), ("片付けて", "katazukete", "beresin"), ("オーライ", "oorai", "terus, aman (aba-aba)"), ("ストップ！", "sutoppu!", "berhenti!")]),
 kotoba(5, 5, "Keselamatan", [
  ("危ない！", "abunai!", "awas, bahaya!"), ("足元注意", "ashimoto chuui", "awas langkah kaki"), ("頭上注意", "zujou chuui", "awas benda dari atas"),
  ("立入禁止", "tachiiri kinshi", "dilarang masuk"), ("安全第一", "anzen daiichi", "keselamatan nomor satu"), ("ご安全に！", "go-anzen ni!", "salam: hati-hati kerja ya"),
  ("指差し呼称", "yubisashi koshou", "tunjuk & sebut (cek)"), ("転落", "tenraku", "jatuh dari ketinggian"), ("熱中症", "necchuushou", "sengatan panas"), ("ヒヤリハット", "hiyari hatto", "nyaris celaka (wajib lapor)")]),
 cta("Kamu incar bidang apa: konstruksi, kaigo, atau pabrik?", "Jawab 1 kata. Kirim ke temen yang mau kerja proyek di Jepang."),
 ]),
# 11 Jan 20:00 — TABEL SITUASI: istirahat makan siang bareng orang Jepang (sosial, tiap hari)
"ts12-makan-siang": (CSS14,
 C.stack(PH + "unsplash_1563998957248-b59e18407396.jpg", "Istirahat siang,", "お昼", "jangan cuma diem", tag="8 kalimat makan bareng", tint=True),
 [
 tabel("Makan siang bareng orang Jepang", [
  ("お昼、一緒にいいですか？", "ohiru, issho ni ii desu ka?", "Makan siang bareng boleh?"),
  ("ここ、空いてますか？", "koko, aitemasu ka?", "Kursi ini kosong?"),
  ("いただきます", "itadakimasu", "Selamat makan"),
  ("それ、おいしそうですね", "sore, oishisou desu ne", "Kelihatannya enak ya"),
  ("お弁当、手作りですか？", "obentou, tezukuri desu ka?", "Bekalnya bikin sendiri?"),
  ("週末は何をしましたか？", "shuumatsu wa nani o shimashita ka?", "Akhir pekan ngapain?"),
  ("おすすめの店、ありますか？", "osusume no mise, arimasu ka?", "Ada rekomendasi tempat makan?"),
  ("お先に戻ります", "osaki ni modorimasu", "Saya balik kerja duluan ya")]),
 awas("AWAS SALAH", [
  ("✕ JAWABAN MATI", "はい", "hai", "= cuma 'iya' ditanya apa aja. Obrolan langsung berhenti.", RED),
  ("✓ BIKIN NGOBROL", "はい、〇〇です。〇〇さんは？", "hai, 〇〇 desu. 〇〇-san wa?", "= jawab + tanya balik", GREEN)],
  "Ditawarin makanan? ありがとうございます、いただきます. Nggak bisa makan (babi/alkohol)? すみません、食べられないんです."),
 cta("Kamu biasanya makan siang: A. sendiri atau B. bareng orang Jepang?", "Jawab A/B. Kirim ke temen yang lagi di Jepang."),
 ]),
}

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1350})
        for name, (icss, cov, slides) in POSTS.items():
            d = f"/home/claude/msr-carousel/nanihongo-{name}"; os.makedirs(d, exist_ok=True)
            for i, (css, body) in enumerate([(C.CSS, cov)] + [(icss, s) for s in slides], 1):
                await pg.set_content(f"<html><head><meta charset='utf-8'><style>{css}</style></head>{body}</html>")
                await pg.wait_for_timeout(250)
                ov = await pg.evaluate("()=>{const o=[];document.querySelectorAll('body *').forEach(e=>{if(e.tagName=='IMG'||e.tagName=='RT'||e.classList.contains('sh')||e.classList.contains('sun'))return;const r=e.getBoundingClientRect();if(r.width&&(r.right>1062||r.left<18||r.bottom>1340||(e.scrollWidth>e.clientWidth+2&&e.clientWidth>0)))o.push(e.tagName+'.'+e.className+':'+Math.round(r.left)+','+Math.round(r.right)+','+Math.round(r.bottom)+' sw'+e.scrollWidth+'/'+e.clientWidth)});return o.slice(0,6)}")
                if ov: print(name, i, ov)
                await pg.screenshot(path=f"{d}/s{i}.png")
                Image.open(f"{d}/s{i}.png").convert("RGB").save(f"{d}/s{i}.jpg", quality=92); os.remove(f"{d}/s{i}.png")
        await b.close()
asyncio.run(main())
for name, (icss, cov, slides) in POSTS.items():
    n = len(slides) + 1; ims = [Image.open(f"/home/claude/msr-carousel/nanihongo-{name}/s{i}.jpg").resize((360,450)) for i in range(1, n+1)]
    c = Image.new('RGB', (360*4, 450*((n+3)//4)), 'white')
    for k, im in enumerate(ims): c.paste(im, ((k%4)*360, (k//4)*450))
    c.save(f"{SCR}/{name}.jpg")
print("ok")
