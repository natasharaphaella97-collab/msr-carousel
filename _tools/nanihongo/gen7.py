import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
ns = {}; exec(open("/home/claude/nanihongo/gen6.py").read().split("POSTS = {")[0], ns)
CSS, text, cta, vocab, tiers, check = ns['CSS'], ns['text'], ns['cta'], ns['vocab'], ns['tiers'], ns['check']
R, PINK, J = ns['R'], ns['PINK'], ns['J']
import covers as C
PH = "/home/claude/nanihongo/photos/"
CS = "CHEAT SHEET"

POSTS = {
# 12 Des 10:00 — tier list, halal angle (editorial)
"tl03-ramen-halal": (
 C.editorial("TIER LIST RAMEN", "RAMEN", "versi nggak makan babi", "Dari paling aman sampai wajib hindari"),
 [
 text("Ramen di Jepang " + R.format("hampir selalu ada babinya."), "Kaldunya sering dari tulang babi, minyaknya lemak babi, toppingnya チャーシュー (babi panggang)."),
 tiers("TIER LIST RAMEN (NGGAK MAKAN BABI)", [('S', ["ハラール ramen"]), ('A', ["Vegan ramen"]), ('B', ["鶏白湯 (ayam)", "魚介 (ikan)"]), ('C', ["豚骨", "醤油 / 味噌 biasa"])]),
 vocab("BACA DI MENU", [("豚骨", "tonkotsu", "Kaldu tulang babi"), ("チャーシュー", "chaashuu", "Babi panggang"), ("背脂", "seabura", "Lemak babi"), ("鶏白湯", "tori paitan", "Kaldu ayam kental")]),
 vocab("TANYA KE STAF", [("豚肉は入っていますか？", "butaniku wa haitte imasu ka", "Ada babinya?"), ("チャーシュー抜きで", "chaashuu nuki de", "Tanpa chashu ya"), ("ハラールはありますか？", "haraaru wa arimasu ka", "Ada yang halal?"), ("お酒は入っていますか？", "osake wa haitte imasu ka", "Ada alkoholnya?")]),
 text("Tanpa chashu " + PINK.format("belum tentu aman."), "Kaldunya tetap bisa dari babi. Ramen ayam pun bisa pakai minyak babi. Paling aman cari tulisan ハラール atau ヴィーガン.", dark=True),
 check("SCREENSHOT INI", "Sebelum pesan ramen:", ["Cari tulisan ハラール", "Hindari 豚骨 & 背脂", "Tanya kaldunya dari apa", "Minta チャーシュー抜き", "Ragu? Pilih vegan ramen"], dark=False),
 cta("Tebak: " + J.format("豚骨") + " itu kaldu apa?", "Jawab 1 kata di komen. Kirim ke temen yang mau ke Jepang."),
 ]),
# 12 Des 20:00 — cheat sheet makasih levels (kanji)
"cs26-makasih": (
 C.kanji("感謝", "kansha", "Terima kasih", "Makasih di Jepang ada levelnya", PH + "p_qr.jpg"),
 [
 text("Makasih juga " + R.format("ada levelnya."), "Ke temen boleh santai. Ke atasan atau orang yang lebih tua, salah level bisa kedengeran nggak sopan."),
 vocab("KE TEMEN", [("ありがとう", "arigatou", "Makasih"), ("どうも", "doumo", "Makasih (santai)"), ("サンキュー", "sankyuu", "Thanks!"), ("助かる！", "tasukaru", "Ngebantu banget!")]),
 vocab("SOPAN & FORMAL", [("ありがとうございます", "arigatou gozaimasu", "Terima kasih"), ("本当にありがとうございました", "hontou ni arigatou gozaimashita", "Makasih banyak (udah lewat)"), ("お世話になりました", "osewa ni narimashita", "Makasih bantuannya selama ini"), ("感謝しています", "kansha shite imasu", "Aku sangat berterima kasih")]),
 vocab("JAWABANNYA", [("どういたしまして", "dou itashimashite", "Sama-sama"), ("いえいえ", "ie ie", "Ah, nggak apa-apa"), ("とんでもないです", "tondemonai desu", "Bukan apa-apa (sopan)"), ("こちらこそ", "kochira koso", "Aku juga makasih")]),
 text("Ke atasan jangan cuma " + PINK.format(J.format("どうも")), "Pakai ありがとうございます. Dibantunya udah lewat (kemarin, minggu lalu)? Ganti jadi <span style='white-space:nowrap'>ございました.</span>", dark=True),
 cta("Dibantu senpai di kerjaan, kamu bilang?", "A. " + J.format("どうも") + "  B. " + J.format("ありがとうございます") + ". Jawab A/B."),
 ]),
# 13 Des 10:00 — kerja + angka: lembur (sticker)
"kj06-lembur": (
 C.sticker(PH + "p_cash.jpg", ["Lembur di Jepang", "dibayar <r>+25%</r>", "atau lebih?"], "Aturan resmi, wajib tahu"),
 [
 text("Lembur = " + R.format(J.format("残業")) + " (zangyou).", "Jam kerja normal di Jepang maksimal 8 jam sehari & 40 jam seminggu. Lewat dari itu = lembur, dan wajib dibayar lebih mahal."),
 vocab("TAMBAHAN BAYARAN", [("時間外労働", "jikangai roudou", "Lembur: +25%"), ("月60時間超", "tsuki 60 jikan chou", "Lewat 60 jam/bulan: +50%"), ("深夜労働", "shinya roudou", "Jam 22:00–05:00: +25%"), ("休日労働", "kyuujitsu roudou", "Hari libur wajib: +35%")]),
 text("Contoh: gaji " + R.format("¥1.200/jam."), "Lembur biasa = ¥1.500/jam. Lembur lewat jam 22:00 = lembur + malam = +50%, jadi ¥1.800/jam."),
 vocab("KATA DI KANTOR", [("定時", "teiji", "Jam pulang normal"), ("残業代", "zangyoudai", "Uang lembur"), ("タイムカード", "taimu kaado", "Kartu absen"), ("36協定", "saburoku kyoutei", "Perjanjian lembur")]),
 text("Lembur juga " + PINK.format("ada batasnya."), "Pada prinsipnya maksimal 45 jam sebulan & 360 jam setahun, dan perusahaan wajib punya 36協定 dulu.", dark=True),
 check("SCREENSHOT INI", "Biar lembur nggak hilang:", ["Catat jam lemburmu sendiri", "Cocokin sama タイムカード", "Cek 残業代 di slip gaji", "Malam & libur dihitung lebih", "Ragu? Tanya 労働基準監督署"], dark=False),
 cta("Gaji ¥1.000/jam, lembur biasa jadi berapa?", "Jawab angkanya di komen. Kirim ke temen yang lagi di LPK."),
 ]),
# 13 Des 20:00 — cheat sheet toilet (hinomaru)
"cs27-toilet": (
 C.hinomaru(CS, "Tombol toilet Jepang? <span style='color:#FF4D5E'>Ini artinya.</span>", "8 kata biar nggak salah pencet."),
 [
 text("Toilet Jepang punya " + R.format("semprotan air."), "Enak banget buat cebok. Masalahnya, tombolnya tulisan Jepang semua."),
 vocab("NYARI TOILET", [("トイレはどこですか？", "toire wa doko desu ka", "Toilet di mana?"), ("お手洗い", "otearai", "Toilet (sopan)"), ("男", "otoko", "Cowok"), ("女", "onna", "Cewek")]),
 vocab("TOMBOL TOILET", [("おしり", "oshiri", "Semprot (cebok)"), ("ビデ", "bide", "Semprot khusus cewek"), ("止", "tomeru", "Stop"), ("流す", "nagasu", "Siram")]),
 text("Air nyembur nggak berhenti? " + PINK.format("Pencet " + J.format("止") + "."), "Tuas siram: 大 (dai) = siram banyak, 小 (shou) = siram sedikit. Tombol 乾燥 (kansou) = pengering.", dark=True),
 cta("Tebak: " + J.format("流す") + " artinya?", "A. Siram  B. Stop. Jawab A/B di komen."),
 ]),
# 14 Des 10:00 — kerja + sosial: bounenkai (editorial)
"kj07-bounenkai": (
 C.editorial("PESTA AKHIR TAHUN KANTOR", "忘年会", "bounenkai", "Nggak minum alkohol? Bilang ini"),
 [
 text(R.format(J.format("忘年会")) + " = pesta akhir tahun kantor.", "Biasanya Desember, makan bareng tim di izakaya. Artinya kira-kira \"lupain capek setahun\"."),
 vocab("PAS MULAI", [("乾杯！", "kanpai", "Bersulang!"), ("お疲れ様です", "otsukaresama desu", "Makasih kerja kerasnya"), ("いただきます", "itadakimasu", "Selamat makan"), ("今年もお世話になりました", "kotoshi mo osewa ni narimashita", "Makasih bimbingannya tahun ini")]),
 vocab("NGGAK MINUM ALKOHOL", [("お酒は飲めません", "osake wa nomemasen", "Aku nggak minum alkohol"), ("ウーロン茶でお願いします", "uuroncha de onegai shimasu", "Teh oolong aja"), ("ソフトドリンク", "sofuto dorinku", "Minuman non-alkohol"), ("豚肉は食べられません", "butaniku wa taberaremasen", "Aku nggak makan babi")]),
 text("Kanpai pakai teh? " + PINK.format("Boleh banget."), "Yang penting ikut angkat gelas bareng. Bilang dari awal kalau nggak minum, orang Jepang biasanya ngerti.", dark=True),
 check("SCREENSHOT INI", "Checklist bounenkai:", ["Tanya 会費 (kaihi) = iurannya", "Bilang dari awal nggak minum", "Kanpai pakai teh / jus", "Bilang 今年もお世話になりました", "Pulang: お先に失礼します"], dark=False),
 cta("Diajak bounenkai, kamu?", "A. Ikut  B. Skip. Jawab A/B. Kirim ke temen yang lagi di LPK."),
 ]),
# 14 Des 20:00 — cheat sheet panggilan (kanji)
"cs28-panggilan": (
 C.kanji("先輩", "senpai", "Senior", "Salah panggil = dicap nggak sopan", PH + "p_ic.jpg"),
 [
 text("Di Jepang, nama " + R.format("hampir selalu ada akhirannya."), "Manggil nama doang tanpa さん ke orang yang baru kenal kedengeran kasar."),
 vocab("AKHIRAN NAMA", [("〜さん", "san", "Aman ke siapa aja"), ("〜くん", "kun", "Cowok seumuran / lebih muda"), ("〜ちゃん", "chan", "Anak kecil / temen akrab"), ("〜様", "sama", "Sangat sopan (pelanggan)")]),
 vocab("DI TEMPAT KERJA", [("先輩", "senpai", "Senior"), ("後輩", "kouhai", "Junior"), ("社長", "shachou", "Direktur"), ("部長", "buchou", "Kepala bagian")]),
 text("Jangan pakai さん " + PINK.format("buat namamu sendiri."), "❌ ナナさんです  ✅ ナナです. Ke senior di kantor, biasanya tetap panggil nama + さん: 田中さん.", dark=True),
 cta("Atasanmu namanya Tanaka. Kamu panggil?", "A. " + J.format("田中さん") + "  B. " + J.format("田中くん") + ". Jawab A/B."),
 ]),
}

SCR = "/tmp/claude-0/-home-claude-msr-carousel/85cdd4f5-b3a3-5692-8770-8d2814d55549/scratchpad"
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
