# gen27 (25 Des 2026): 労災 kecelakaan kerja (angka + alur + checklist) · FORMAT BARU "BUKU vs OSAKA" logat Kansai ·
# KOTOBA BIDANG #2 kaigo 介護 · FORMAT BARU "MOCK TELEPON 119" (operator nanya -> kamu jawab). Base gen23 (+gen20 rumus, gen21 jawab).
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
SCR = sys.argv[1]
g23 = {}; sys.argv = [sys.argv[0], SCR]; exec(open("/home/claude/nanihongo/gen23.py").read().split("\nPOSTS = {")[0], g23)
CSS, text, cta, vocab, check = g23['CSS'], g23['text'], g23['cta'], g23['vocab'], g23['check']
C, PH, PINK = g23['C'], g23['PH'], g23['PINK']
duakotak, awas, kotoba = g23['duakotak'], g23['awas'], g23['kotoba']
g20 = {}; exec(open("/home/claude/nanihongo/gen20.py").read().split("\nPOSTS = {")[0], g20)
rumus = g20['rumus']
g21 = {}; sys.argv = [sys.argv[0], SCR]; exec(open("/home/claude/nanihongo/gen21.py").read().split("\nPOSTS = {")[0], g21)
jawab = g21['jawab']
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"; GRAY = "#7A8199"; YEL = "#FFE58A"
JF = 'font-family:"Noto Sans CJK JP",Poppins'

def logat(tag, head, rows, note):
    """FORMAT BARU: BUKU (baku, abu) -> OSAKA (Kansai, merah besar) + arti. rows: (baku, baku_ro, kansai, kansai_ro, arti)"""
    out = ""
    for bk, bro, ks, kro, ar in rows:
        out += f"""<div style='display:flex;align-items:center;gap:18px;background:#fff;border:4px solid {NAVY};border-radius:24px;padding:12px 24px;margin-top:18px;box-shadow:6px 6px 0 {NAVY}'>
<div style='flex:0 0 250px'><div style='font-size:28px;font-weight:800;color:{GRAY}'>BUKU</div><div style='{JF};font-weight:800;font-size:40px;color:{GRAY};line-height:1.15;white-space:nowrap'>{bk}</div><div style='font-size:28px;font-weight:700;color:{GRAY}'>{bro}</div></div>
<div style='flex:0 0 50px;font-size:54px;font-weight:900;color:{RED};text-align:center'>→</div>
<div style='flex:1'><div style='font-size:28px;font-weight:800;color:{RED}'>OSAKA</div><div style='{JF};font-weight:900;font-size:58px;color:{RED};line-height:1.1;white-space:nowrap'>{ks}</div><div style='font-size:28px;font-weight:700;color:{RED}'>{kro}</div><div style='font-size:34px;font-weight:800;color:{NAVY};line-height:1.2;margin-top:4px'>{ar}</div></div></div>"""
    return f"""<body><div class='pad' style='top:80px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:18px;font-size:56px'>{head}</div>{out}
<div style='background:{YEL};color:{NAVY};border-radius:18px;padding:18px 26px;font-size:32px;font-weight:700;line-height:1.35;margin-top:30px'>{note}</div></div></body>"""

def telepon(tag, items, note=None):
    """FORMAT BARU: mock panggilan 119. items: (no, op_jp, op_ro, op_ar, kamu_jp, kamu_ro, kamu_ar)"""
    out = ""
    for no, qj, qr, qa, aj, ar_, aa in items:
        out += f"""<div style='margin-top:26px'><div style='display:flex;gap:16px;align-items:flex-start'>
<div style='flex:0 0 64px;height:64px;border-radius:50%;background:{RED};color:#fff;font-weight:900;font-size:36px;display:flex;align-items:center;justify-content:center;margin-top:8px'>{no}</div>
<div style='flex:1;background:#fff;border:4px solid {NAVY};border-radius:8px 28px 28px 28px;padding:14px 24px'><div style='font-size:28px;font-weight:800;color:{RED}'>📞 OPERATOR</div>
<div style='{JF};font-weight:900;font-size:42px;color:{NAVY};line-height:1.25'>{qj}</div><div style='font-size:28px;font-weight:700;color:{RED}'>{qr}</div><div style='font-size:32px;font-weight:700;color:{NAVY}'>= {qa}</div></div></div>
<div style='margin:12px 0 0 150px;background:{GREEN};color:#fff;border-radius:28px 8px 28px 28px;padding:14px 24px'><div style='font-size:28px;font-weight:800'>KAMU JAWAB</div>
<div style='{JF};font-weight:900;font-size:40px;line-height:1.25'>{aj}</div><div style='font-size:28px;font-weight:600'>{ar_}</div><div style='font-size:32px;font-weight:800'>= {aa}</div></div></div>"""
    n = f"<div style='background:{NAVY};color:#fff;border-radius:18px;padding:18px 26px;font-size:32px;line-height:1.35;margin-top:28px'>{note}</div>" if note else ""
    hdr = f"""<div style='display:flex;align-items:center;justify-content:space-between;background:{NAVY};color:#fff;border-radius:22px;padding:16px 26px'>
<div style='font-weight:900;font-size:44px'>📞 119</div><div style='font-size:30px;font-weight:800;color:#7CE3A8'>● tersambung 00:{12+len(items)*9:02d}</div></div>"""
    return f"<body><div class='pad' style='top:70px'><span class='tag'>{tag}</span><div style='margin-top:20px'>{hdr}</div>{out}{n}</div></body>"

POSTS = {
# 3 Jan 10:00 — 労災 kecelakaan kerja. Sumber: MHLW Nagano Roudoukyoku (療養=gratis di 労災指定病院, 休業 60%+20% mulai hari ke-4, hari 1-3 perusahaan).
"rs01-rousai": (
 C.kanji("労災", "rousai", "Kecelakaan kerja", "Luka di pabrik? Jangan bilang 大丈夫", PH + "unsplash_1527456272-623855a33ca8.jpg").replace("opacity:.22;", "opacity:.36;"),
 [
 text("Jari keiris di pabrik, kamu bilang " + PINK.format("<span style='white-space:nowrap'>「大丈夫です」</span>") + " biar nggak ngerepotin.", "Padahal di Jepang SEMUA pekerja (pemagang, SSW, part-time) ditanggung 労災保険 (asuransi kecelakaan kerja). Preminya dibayar perusahaan, bukan dipotong dari gajimu.", dark=True, top=300),
 jawab("YANG KAMU DAPAT", "¥0", "biaya berobat di RS yang ditunjuk 労災", [("HARI 1–3 LIBUR", "dibayar kantor", RED), ("HARI KE-4 DST", "±80% upah", GREEN)]),
 rumus("3 LANGKAH", "Luka pas kerja? Lakukan ini", [
  ("Lapor atasan hari itu juga", "仕事中にけがをしました", "shigoto-chuu ni kega o shimashita · Saya luka waktu kerja"),
  ("Di rumah sakit, bilang 労災", "労災でお願いします", "rousai de onegai shimasu · Pakai 労災 ya"),
  ("Jangan pakai kartu asuransi", "保険証は使いません", "hokenshou wa tsukaimasen · 保険証 nggak dipakai")],
  "Berangkat/pulang kerja kecelakaan? Itu juga ditanggung (通勤災害 tsuukin saigai)."),
 awas("AWAS SALAH", [
  ("✕ JANGAN", "大丈夫です", "daijoubu desu", "= Nggak apa-apa (padahal sakit). Nanti susah klaim.", RED),
  ("✓ BILANG JUJUR", "痛いです。病院に行きたいです", "itai desu. byouin ni ikitai desu", "= Sakit. Saya mau ke rumah sakit.", GREEN)],
  "Disuruh diam atau pakai 保険証? Tanya ke 労働基準監督署 (kantor pengawas tenaga kerja). Nutupin kecelakaan kerja itu melanggar hukum."),
 check("SCREENSHOT INI", "Kalau luka pas kerja:", ["Lapor atasan hari itu", "Di RS bilang 労災です", "Jangan pakai 保険証", "Simpan semua struk", "Hari ke-4 dst: ±80% upah"], dark=False),
 cta("Kecelakaan pas berangkat kerja juga ditanggung 労災? YA / NGGAK", "Jawab di komen. Kirim ke temen yang kerja di pabrik."),
 ]),
# 3 Jan 20:00 — FORMAT BARU "BUKU vs OSAKA" logat Kansai 関西弁
"ks01-kansai-ben": (
 C.stack(PH + "unsplash_1764069138714-bcc6783b8e48.jpg", "Lulus N4,", "OSAKA", "nggak ngerti?", tag="8 kata logat Kansai 関西弁", tint=True),
 [
 text("Di buku: ほんとう, だめ, ありがとう.<br>Di Osaka: " + PINK.format("ほんま, あかん, おおきに."), "Banyak pemagang & SSW ditempatin di Osaka, Hyogo, Kyoto. Senpai ngomong logat Kansai (関西弁), kamu cuma bisa senyum. Ini 8 yang paling sering.", dark=True, top=300),
 logat("1–4", "Buku vs Osaka", [
  ("本当", "hontou", "ほんま", "honma", "beneran? / serius!"),
  ("だめ", "dame", "あかん", "akan", "nggak boleh / gawat"),
  ("とても", "totemo", "めっちゃ", "meccha", "banget"),
  ("ありがとう", "arigatou", "おおきに", "ookini", "makasih (gaya pedagang)")],
  "めっちゃ sekarang dipakai anak muda se-Jepang juga."),
 logat("5–8", "Lanjut, yang sering di kerjaan", [
  ("違う", "chigau", "ちゃう", "chau", "bukan / salah"),
  ("早く", "hayaku", "はよ", "hayo", "cepetan"),
  ("そうだね", "sou da ne", "せやな", "seya na", "iya ya / bener juga"),
  ("いくら", "ikura", "なんぼ", "nanbo", "berapa (harga/jumlah)?")],
  "Nggak usah ikut ngomong Kansai. Cukup NGERTI."),
 vocab("DI TEMPAT KERJA", [("これ、ほかしといて", "kore, hokashitoite", "Ini buangin ya"), ("はよしてや", "hayo shite ya", "Cepetan dong"), ("それ、あかんで", "sore, akan de", "Itu nggak boleh lho"), ("めっちゃ助かったわ", "meccha tasukatta wa", "Ketolong banget, makasih")]),
 awas("AWAS SALAH PAHAM", [
  ("BUKAN 'simpan'", "ほかしといて", "hokashitoite", "= buangin. ほかす = 捨てる (buang).", RED),
  ("JANGAN IKUTAN", "アホ", "aho", "= bego. Di Osaka buat bercanda, tapi kamu jangan bilang ke senpai.", NAVY)],
  "Balas pakai です・ます biasa: はい、わかりました。すぐ捨てます。"),
 cta("Kamu ditempatin (atau mau) di prefektur mana?", "Jawab 1 kata. Kirim ke temen yang ditempatin di Osaka."),
 ]),
# 4 Jan 10:00 — SERI KOTOBA BIDANG #2: kaigo 介護 (50 kata, 5 kategori). Disusun sendiri dari istilah standar kaigo.
"kb02-kaigo": (
 C.sticker(PH + "unsplash_1569508926450-cd832544c4ae.jpg", ["<r>50 kata</r> wajib", "kerja kaigo", "di Jepang"], "Tokutei Ginou 介護", logo=True).replace("top:380px", "top:300px"),
 [
 text("Hari pertama di panti lansia, " + PINK.format("kata-kata ini bakal kamu dengar tiap shift."), "Dibagi 5: orang & tempat · bantuan harian · alat · badan & kondisi · kalimat waktu bantu. Save dulu, hafalin pelan-pelan.", dark=True, top=300),
 kotoba(1, 5, "Orang & tempat", [
  ("利用者", "riyousha", "lansia pengguna layanan"), ("介護職員", "kaigo shokuin", "staf kaigo"), ("介護福祉士", "kaigo fukushishi", "caregiver bersertifikat negara"),
  ("看護師", "kangoshi", "perawat"), ("ご家族", "go-kazoku", "keluarga lansia"), ("施設", "shisetsu", "fasilitas / panti"),
  ("居室", "kyoshitsu", "kamar lansia"), ("食堂", "shokudou", "ruang makan"), ("浴室", "yokushitsu", "kamar mandi"), ("ナースコール", "naasu kooru", "bel panggil di kamar")]),
 kotoba(2, 5, "Bantuan harian", [
  ("食事介助", "shokuji kaijo", "bantu makan"), ("入浴介助", "nyuuyoku kaijo", "bantu mandi"), ("排泄介助", "haisetsu kaijo", "bantu buang air"),
  ("移乗", "ijou", "pindahin (kasur ↔ kursi roda)"), ("移動", "idou", "bantu jalan / pindah tempat"), ("着替え", "kigae", "ganti baju"),
  ("口腔ケア", "koukuu kea", "perawatan mulut & gigi"), ("体位変換", "taii henkan", "ubah posisi tidur"), ("見守り", "mimamori", "awasi dari dekat"), ("声かけ", "koekake", "ngajak ngomong / menyapa")]),
 kotoba(3, 5, "Alat", [
  ("車いす", "kurumaisu", "kursi roda"), ("ブレーキ", "bureeki", "rem kursi roda"), ("介護ベッド", "kaigo beddo", "kasur kaigo (bisa naik-turun)"),
  ("歩行器", "hokouki", "alat bantu jalan (walker)"), ("杖", "tsue", "tongkat"), ("手すり", "tesuri", "pegangan di dinding"),
  ("おむつ", "omutsu", "popok"), ("ポータブルトイレ", "pootaburu toire", "toilet portabel"), ("エプロン", "epuron", "celemek makan"), ("体温計", "taionkei", "termometer badan")]),
 kotoba(4, 5, "Badan & kondisi", [
  ("体温", "taion", "suhu badan"), ("血圧", "ketsuatsu", "tekanan darah"), ("脈", "myaku", "denyut nadi"),
  ("熱がある", "netsu ga aru", "demam"), ("痛い", "itai", "sakit"), ("むせる", "museru", "tersedak (pas makan/minum)"),
  ("転倒", "tentou", "jatuh"), ("床ずれ", "tokozure", "luka karena kelamaan berbaring"), ("認知症", "ninchishou", "demensia / pikun"), ("便秘", "benpi", "sembelit")]),
 kotoba(5, 5, "Kalimat waktu bantu", [
  ("失礼します", "shitsurei shimasu", "permisi (sebelum masuk/menyentuh)"), ("大丈夫ですか", "daijoubu desu ka", "Bapak/Ibu nggak apa-apa?"), ("立ちますよ", "tachimasu yo", "Kita berdiri ya"),
  ("座りましょう", "suwarimashou", "Yuk duduk"), ("ゆっくりでいいですよ", "yukkuri de ii desu yo", "Pelan-pelan aja"), ("痛くないですか", "itakunai desu ka", "Nggak sakit?"),
  ("記録", "kiroku", "catatan harian"), ("申し送り", "moushiokuri", "serah terima shift"), ("報告", "houkoku", "lapor"), ("ヒヤリハット", "hiyari hatto", "nyaris celaka (wajib lapor)")]),
 cta("Kamu incar bidang apa: kaigo atau pabrik?", "Jawab 1 kata. Kirim ke temen yang lagi belajar kaigo."),
 ]),
# 4 Jan 20:00 — FORMAT BARU MOCK TELEPON 119 (urutan pertanyaan operator: 火事か救急か→住所→状況→年齢→名前と電話番号, pola panduan 消防)
"dr01-telepon-119": (
 C.kanji("救急", "kyuukyuu", "Gawat darurat", "Telepon 119, operator nanya 5 hal ini", PH + "unsplash_1709455645966-dc5f85b19a29.jpg").replace("opacity:.22;", "opacity:.36;"),
 [
 text("Temen sekamar tiba-tiba pingsan. Kamu telepon 119, " + PINK.format("operatornya ngomong cepet banget."), "119 = ambulans & pemadam kebakaran, gratis, 24 jam. Pertanyaannya hampir selalu urut sama. Hafalin jawabannya SEKARANG, bukan pas panik.", dark=True, top=300),
 telepon("PERTANYAAN 1–2", [
  (1, "火事ですか、救急ですか", "kaji desu ka, kyuukyuu desu ka", "Kebakaran atau ambulans?", "救急です", "kyuukyuu desu", "Ambulans."),
  (2, "住所を教えてください", "juusho o oshiete kudasai", "Alamatnya di mana?", "〇〇市〇〇町1-2-3です", "(alamat asrama)… desu", "Sebut alamat lengkap.")],
  "Alamat = yang paling penting. Ambulans berangkat dari sini."),
 telepon("PERTANYAAN 3–4", [
  (3, "どうしましたか", "dou shimashita ka", "Ada apa?", "友達が倒れました", "tomodachi ga taoremashita", "Teman saya pingsan/jatuh."),
  (4, "何歳ですか", "nansai desu ka", "Umurnya berapa?", "25歳です", "nijuugo-sai desu", "25 tahun.")],
  "Luka? けがをしました (kega o shimashita). Napas susah? 息が苦しいです (iki ga kurushii desu)."),
 telepon("PERTANYAAN 5", [
  (5, "お名前と電話番号は？", "onamae to denwa bangou wa?", "Nama & nomor HP kamu?", "〇〇です。090-…です", "(nama)… desu", "Sebut nama + nomor HP.")],
  "Habis nelpon jangan matiin HP: petugas bisa nelpon balik buat nanya jalan."),
 duakotak("KALAU MACET", [
  ("NGGAK NGERTI", RED, "日本語がわかりません。英語でお願いします", "nihongo ga wakarimasen. eigo de onegai shimasu · Banyak pemadam kebakaran udah punya penerjemah lewat telepon."),
  ("SIAPIN DARI SEKARANG", NAVY, "Tulis alamat asrama dalam huruf Jepang", "Simpan di catatan HP + tempel di pintu kamar. Polisi = 110, bukan 119.")]),
 check("SCREENSHOT INI", "Telepon 119:", ["Jawab dulu: 救急です", "Sebut alamat asrama", "どうした → 倒れました", "Umur + nama + no. HP", "Nggak ngerti → 英語で…"], dark=False),
 cta("Alamat asramamu udah kamu hafal dalam bahasa Jepang? YA / BELUM", "Jawab di komen. Kirim ke temen sekamar."),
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
