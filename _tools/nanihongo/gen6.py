import asyncio, os, base64
src = open("/home/claude/nanihongo/cs/gen2.py").read().split('CS = "CHEAT SHEET"')[0]
ns = {}; exec(src, ns)
CSS, cover, text, cta, vocab = ns['CSS'], ns['cover'], ns['text'], ns['cta'], ns['vocab']
g = {}; exec(open("/home/claude/nanihongo/batch/gen.py").read().split('T = "KERJA')[0], g)
rows, big, chips = g['rows'], g['big'], g['chips']
R = "<span class='red'>{}</span>"; PINK = "<span style='color:#FF4D5E'>{}</span>"; J = "<span class='jp'>{}</span>"
CS = "CHEAT SHEET"
CSS += """
.tier{display:flex;align-items:stretch;border-bottom:3px solid #1B2340;min-height:150px}
.tl{width:150px;flex:0 0 150px;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:96px;color:#F6F1E7}
.tr{display:flex;flex-wrap:wrap;gap:14px;align-items:center;padding:20px 0 20px 26px}
.tr span{background:#1B2340;color:#F6F1E7;font-weight:800;font-size:36px;padding:12px 20px;border-radius:12px}
.full{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover}
.ov{position:absolute;inset:0;background:linear-gradient(180deg,rgba(27,35,64,.55) 0%,rgba(27,35,64,.92) 55%,#1B2340 100%)}
"""
def tiers(tag, rs):
    cols = {'S':'#C8102E','A':'#E0573B','B':'#4A5A86','C':'#8A90A6'}
    r = "".join(f"<div class='tier'><div class='tl' style='background:{cols[k]}'>{k}</div><div class='tr'>{''.join(f'<span>{x}</span>' for x in xs)}</div></div>" for k, xs in rs)
    return f"<body><div class='pad' style='top:150px'><span class='tag'>{tag}</span><div style='margin-top:36px;border-top:3px solid #1B2340'>{r}</div></div></body>"
def img(n): return "data:image/jpeg;base64,"+base64.b64encode(open(f"/home/claude/nanihongo/photos/p_{n}.jpg","rb").read()).decode()
def pcover(n, tag, head, sub):
    return f"<body class='cover'><img class='full' src='{img(n)}'><div class='ov'></div><div class='pad' style='top:250px'><span class='tag'>{tag}</span><div class='h1'>{head}</div><div class='p' style='color:#e3e7f2'>{sub}</div></div></body>"
def check(tag, head, items, dark=True):
    r = "".join(f"<div style='display:flex;gap:22px;align-items:center;font-size:44px;font-weight:800;padding:18px 0;border-bottom:3px solid {'#F6F1E7' if dark else '#1B2340'}'><span style='color:#FF4D5E;font-size:50px'>✓</span>{i}</div>" for i in items)
    return f"<body{' class=cover' if dark else ''}><div class='pad' style='top:150px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:30px;font-size:70px'>{head}</div><div style='margin-top:20px'>{r}</div></div></body>"

POSTS = {
"kj04-slip-gaji": [
 cover("KERJA DI JEPANG", "Slip gaji pertama di Jepang? " + PINK.format("Baca 3 kotak ini."), "Biar tahu uangmu ke mana aja."),
 text("Slip gaji Jepang namanya " + R.format(J.format("給与明細")) + " (kyuuyo meisai).", "Isinya 3 bagian: 勤怠 (absen), 支給 (yang dibayar), 控除 (potongan)."),
 vocab("ABSEN & GAJI", [("勤怠", "kintai", "Absen & jam kerja"), ("基本給", "kihonkyuu", "Gaji pokok"), ("残業手当", "zangyou teate", "Uang lembur"), ("総支給額", "soushikyuugaku", "Total gaji kotor")]),
 vocab("POTONGAN (控除)", [("健康保険", "kenkou hoken", "Asuransi kesehatan"), ("厚生年金", "kousei nenkin", "Pensiun"), ("雇用保険", "koyou hoken", "Asuransi kerja"), ("所得税", "shotokuzei", "Pajak penghasilan")]),
 text("Yang masuk rekening = " + PINK.format(J.format("差引支給額")), "sashihiki shikyuugaku = gaji kotor dikurangi semua potongan. Mulai tahun ke-2 biasanya muncul 住民税 (juuminzei, pajak penduduk).", dark=True),
 check("SCREENSHOT INI", "Cek tiap bulan:", ["Jam lembur sesuai catatanmu", "残業手当 udah masuk", "Potongan asrama ada di kontrak", "差引支給額 = uang di rekening", "Simpan semua slip gaji"], dark=False),
 cta("Yang masuk ke rekeningmu itu?", "A. 総支給額  B. 差引支給額. Jawab A/B. Kirim ke temen yang lagi di LPK."),
],
"cs23-nanya-jalan": [
 cover(CS, "Nyasar di Jepang? " + PINK.format("Tanya pakai ini."), "8 kalimat & kata buat nanya arah, plus cara ngerti jawabannya."),
 text("Orang Jepang biasanya " + R.format("mau bantu") + " kalau ditanya sopan.", "Buka pakai すみません (sumimasen), terus sebut tempat tujuanmu."),
 vocab("NANYA ARAH", [("駅はどこですか？", "eki wa doko desu ka", "Stasiun di mana?"), ("ここから遠いですか？", "koko kara tooi desu ka", "Jauh dari sini?"), ("歩いて何分ですか？", "aruite nanpun desu ka", "Jalan kaki berapa menit?"), ("地図で教えてください", "chizu de oshiete kudasai", "Tolong tunjukin di peta")]),
 vocab("JAWABANNYA", [("まっすぐ", "massugu", "Lurus"), ("右", "migi", "Kanan"), ("左", "hidari", "Kiri"), ("信号", "shingou", "Lampu lalu lintas")]),
 text("Nggak ngerti jawabannya? " + PINK.format("Sodorin HP."), "Buka Google Maps, bilang <span style='white-space:nowrap'>地図で教えてください.</span> Orang Jepang biasanya tinggal nunjuk.", dark=True),
 cta(J.format("まっすぐ行って、左。") + " Belok ke mana?", "Jawab KANAN atau KIRI di komen."),
],
"ck03-dokumen": [
 cover("CHECKLIST", "Mau berangkat kerja ke Jepang? " + PINK.format("Cek 6 dokumen ini."), "Satu ketinggalan, urusan bisa molor."),
 text("Urutannya: " + R.format("COE dulu, baru visa."), "COE diurus perusahaan di Jepang. Berlaku 3 bulan, jadi kamu harus masuk Jepang sebelum lewat."),
 vocab("DOKUMEN UTAMA", [("パスポート", "pasupooto", "Paspor"), ("在留資格認定証明書", "zairyuu shikaku nintei shoumeisho", "COE"), ("査証", "sashou", "Visa"), ("雇用契約書", "koyou keiyakusho", "Kontrak kerja")]),
 vocab("JANGAN LUPA", [("卒業証明書", "sotsugyou shoumeisho", "Surat lulus / ijazah"), ("合格証明書", "goukaku shoumeisho", "Sertifikat lulus tes"), ("写真", "shashin", "Pas foto"), ("コピー", "kopii", "Fotokopi semua")]),
 text("Mendarat di Jepang, kamu dapat " + PINK.format(J.format("在留カード")), "zairyuu kaado = kartu izin tinggal, biasanya langsung dikasih di bandara besar. Bawa terus, ini kayak KTP-mu di Jepang.", dark=True),
 check("SCREENSHOT INI", "Checklist dokumen:", ["Paspor masih berlaku", "COE asli", "Visa di paspor", "Kontrak kerja yang kamu ngerti", "Ijazah & sertifikat tes", "Fotokopi + scan di HP"], dark=False),
 cta("Dokumen yang paling lama kamu urus?", "Jawab 1 kata di komen. Kirim ke temen yang lagi di LPK."),
],
"cs24-hotel": [
 cover(CS, "Check-in hotel di Jepang? " + PINK.format("8 kalimat ini cukup."), "Dari resepsionis sampai kamar."),
 text("Datang sebelum jam check-in? " + R.format("Koper bisa dititip."), "Banyak hotel Jepang mau nyimpen koper sebelum check-in atau setelah check-out. Tinggal tanya."),
 vocab("DI RESEPSIONIS", [("予約しています", "yoyaku shite imasu", "Aku udah reservasi"), ("チェックインお願いします", "chekkuin onegai shimasu", "Mau check-in"), ("荷物を預けてもいいですか？", "nimotsu o azukete mo ii desu ka", "Boleh titip koper?"), ("朝食は何時からですか？", "choushoku wa nanji kara desu ka", "Sarapan mulai jam berapa?")]),
 vocab("DI KAMAR & HOTEL", [("鍵", "kagi", "Kunci"), ("タオル", "taoru", "Handuk"), ("Wi-Fiのパスワード", "waifai no pasuwaado", "Password Wi-Fi"), ("大浴場", "daiyokujou", "Pemandian umum hotel")]),
 text("Lihat " + PINK.format(J.format("大浴場")) + "? Itu mandi bareng.", "Pisah cowok (男) & cewek (女). Bilas badan dulu di shower, baru masuk bak.", dark=True),
 cta("Tebak: " + J.format("男湯") + " buat cowok atau cewek?", "Jawab 1 kata di komen."),
],
"kj05-instruksi": [
 cover("KERJA DI JEPANG", "8 instruksi yang " + PINK.format("bakal diteriakin senpai") + " tiap hari.", "Ngerti ini = nggak bengong di minggu pertama."),
 text("Di tempat kerja, instruksi itu " + R.format("pendek & cepat."), "Bukan kalimat panjang ala buku pelajaran. Kebanyakan pakai bentuk 〜て (te)."),
 vocab("INSTRUKSI KERJA", [("急いで", "isoide", "Cepetan"), ("ゆっくりでいい", "yukkuri de ii", "Pelan-pelan aja"), ("ここに置いて", "koko ni oite", "Taruh di sini"), ("片付けて", "katazukete", "Beresin")]),
 vocab("CEK & ULANG", [("確認して", "kakunin shite", "Cek dulu"), ("やり直して", "yarinaoshite", "Ulangi dari awal"), ("手伝って", "tetsudatte", "Bantuin"), ("終わった？", "owatta?", "Udah selesai?")]),
 text("Udah selesai? Lapor: " + PINK.format(J.format("終わりました")), "owarimashita. Belum ngerti instruksinya? Bilang <span style='white-space:nowrap'>もう一度お願いします</span> (mou ichido onegai shimasu).", dark=True),
 check("SCREENSHOT INI", "Balasan aman ke senpai:", ["はい = Iya, siap", "わかりました = Ngerti", "終わりました = Udah selesai", "もう一度お願いします = Ulangi", "確認します = Saya cek dulu"], dark=False),
 cta("Senpai bilang " + J.format("急いで！") + " Kamu harus?", "A. Pelan-pelan  B. Cepetan. Jawab A/B di komen."),
],
"cs25-perasaan": [
 cover(CS, "Ngobrol sama orang Jepang? " + PINK.format("Tunjukin perasaanmu."), "8 kata biar obrolan nggak datar."),
 text("Orang Jepang sering cerita perasaan pakai " + R.format("1 kata."), "Pendek, tapi bikin lawan bicara langsung nyambung."),
 vocab("SENENG & KAGET", [("嬉しい", "ureshii", "Seneng"), ("楽しかった", "tanoshikatta", "Seru banget tadi"), ("懐かしい", "natsukashii", "Jadi nostalgia"), ("びっくりした", "bikkuri shita", "Kaget!")]),
 vocab("CAPEK & SEDIH", [("疲れた", "tsukareta", "Capek"), ("眠い", "nemui", "Ngantuk"), ("寂しい", "sabishii", "Kesepian"), ("緊張する", "kinchou suru", "Deg-degan")]),
 text("Kangen rumah? Bilang " + PINK.format(J.format("家族に会いたい")), "kazoku ni aitai = Pengen ketemu keluarga. Orang Jepang bakal ngerti banget.", dark=True),
 cta("Perasaanmu hari ini?", J.format("嬉しい") + " atau " + J.format("疲れた") + "? Jawab 1 kata di komen."),
],
}
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1350})
        for name, slides in POSTS.items():
            d = f"/home/claude/msr-carousel/nanihongo-{name}"; os.makedirs(d, exist_ok=True)
            for i, body in enumerate(slides, 1):
                await pg.set_content(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head>{body}</html>")
                await pg.wait_for_timeout(150)
                ov = await pg.evaluate("()=>{const o=[];document.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>1062||r.bottom>1340))o.push(e.className+':'+Math.round(r.right)+','+Math.round(r.bottom))});return o.slice(0,3)}")
                if ov: print(name, i, ov)
                await pg.screenshot(path=f"{d}/s{i}.jpg", type='jpeg', quality=92)
        await b.close()
asyncio.run(main())
from PIL import Image
S="/tmp/claude-0/-home-claude-msr-carousel/855e624a-24d1-5bc9-9d06-e8dd2491421c/scratchpad"
for name, slides in POSTS.items():
    n=len(slides); ims=[Image.open(f"/home/claude/msr-carousel/nanihongo-{name}/s{i}.jpg").resize((360,450)) for i in range(1,n+1)]
    c=Image.new('RGB',(360*4,900),'white')
    for k,im in enumerate(ims): c.paste(im,((k%4)*360,(k//4)*450))
    c.save(f"{S}/{name}.jpg")
print("ok")
