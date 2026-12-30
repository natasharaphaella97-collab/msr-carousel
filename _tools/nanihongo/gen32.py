# gen32 (30 Des 2026): 有給 cuti dibayar (FORMAT: MOCK KALENDER 7 BULAN + batang hari cuti per tahun + tabel kalimat minta cuti)
# + SOSIAL "dipuji 日本語上手ですね" pakai tanya2() (JAWABAN MATI vs BIKIN NGOBROL) + rumus. Base gen31.
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
SCR = sys.argv[1]
g27 = {}; exec(open("/home/claude/nanihongo/gen27.py").read().split("\nPOSTS = {")[0], g27)
CSS, text, cta, check, awas = g27['CSS'], g27['text'], g27['cta'], g27['check'], g27['awas']
C, PH, PINK = g27['C'], g27['PH'], g27['PINK']
sys.argv = [sys.argv[0], SCR]
g14 = {}; exec(open("/home/claude/nanihongo/gen14.py").read().split("\nPOSTS = {")[0], g14)
tabel = g14['tabel']
g20 = {}; exec(open("/home/claude/nanihongo/gen20.py").read().split("\nNW = ")[0], g20)
rumus = g20['rumus']
g26 = {}; sys.argv = [sys.argv[0], SCR]; exec(open("/home/claude/nanihongo/gen26.py").read().split("\nKASIR = ")[0], g26)
tanya2 = g26['tanya2']
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"; YEL = "#FFE58A"
J = 'font-family:"Noto Sans CJK JP",Poppins'

def bulan(tag, head, months, note):
    """mock kalender per bulan: months = (jp, id, kind) kind: start / mid / end"""
    t = ""
    for jp, idn, kind in months:
        if kind == "start": bg, fg, lab = NAVY, "#fff", "MULAI KERJA"
        elif kind == "end": bg, fg, lab = RED, "#fff", "+10 HARI CUTI"
        else: bg, fg, lab = YEL, NAVY, "masuk ≥80%"
        sh = "box-shadow:0 0 0 10px #FFC7CD;" if kind == "end" else ""
        t += f"<div style='background:{bg};color:{fg};border:4px solid {NAVY};border-radius:22px;padding:18px 10px;text-align:center;{sh}'><div style='{J};font-size:52px;font-weight:900;line-height:1.1'>{jp}</div><div style='font-size:30px;font-weight:800'>{idn}</div><div style='font-size:28px;font-weight:800;margin-top:6px'>{lab}</div></div>"
    return f"""<body><div class='pad' style='top:110px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:20px;font-size:58px'>{head}</div>
<div style='margin-top:40px;display:grid;grid-template-columns:repeat(4,1fr);gap:22px'>{t}</div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:24px 28px;font-size:34px;line-height:1.4;margin-top:50px'>{note}</div></div></body>"""

def hari(tag, head, rows, note):
    """batang: (lama kerja, jumlah hari)"""
    mx = max(d for _, d in rows); out = ""
    for lama, d in rows:
        col = RED if d == mx else NAVY
        out += f"<div style='display:flex;align-items:center;gap:20px;margin-top:20px'><div style='flex:0 0 250px;font-size:34px;font-weight:800;color:{NAVY}'>{lama}</div><div style='flex:1'><div style='width:{int(d/mx*100)}%;background:{col};color:#fff;border-radius:14px;padding:10px 20px;font-size:38px;font-weight:900;text-align:right'>{d} hari</div></div></div>"
    return f"""<body><div class='pad' style='top:110px'><span class='tag'>{tag}</span><div class='h2' style='margin:20px 0 20px;font-size:58px'>{head}</div>{out}
<div style='background:#fff;border:4px solid {RED};border-radius:18px;padding:22px 28px;font-size:34px;line-height:1.4;margin-top:40px;color:{NAVY};font-weight:600'>{note}</div></div></body>"""

POSTS = {
# 9 Jan 10:00 — URUSAN KERJA + ANGKA + TENGGAT. Sumber: 労働基準法39条 (6 bulan, 80% masuk → 10 hari; 1,5 thn 11 ... 6,5 thn 20), 労基法115条 (hangus 2 tahun),
# MHLW 年5日の年次有給休暇の確実な取得 (sejak Apr 2019, pekerja dengan ≥10 hari wajib ambil 5 hari/tahun). Berlaku juga buat pemagang & SSW (労基法 berlaku sama).
"yk01-cuti-dibayar": (
 C.kanji("有給", "yuukyuu", "Cuti dibayar", "Kerja 6 bulan = 10 hari libur, gaji tetap", PH + "p_arashiyama_bamboo.jpg").replace("opacity:.22;", "opacity:.36;"),
 [
 text("Libur, tapi gaji tetap masuk. " + PINK.format("Banyak yang baru tahu pas jatahnya udah hangus."), "Namanya 有給 (yuukyuu). Pemagang & Tokutei Ginou juga dapat, sama kayak orang Jepang.", dark=True, top=330),
 bulan("CONTOH", "Mulai kerja 1 April → jatah keluar 1 Oktober", [
  ("4月", "April", "start"), ("5月", "Mei", "mid"), ("6月", "Juni", "mid"), ("7月", "Juli", "mid"),
  ("8月", "Agustus", "mid"), ("9月", "September", "mid"), ("10月", "Oktober", "end")],
  "Syaratnya cuma 2: kerja terus 6 bulan + masuk minimal 80% hari kerja. Nggak perlu minta, otomatis jadi hakmu."),
 hari("NAIK TIAP TAHUN", "Lama kerja → jatah cuti setahun", [
  ("6 bulan", 10), ("1,5 tahun", 11), ("2,5 tahun", 12), ("3,5 tahun", 14), ("4,5 tahun", 16), ("5,5 tahun", 18), ("6,5 tahun+", 20)],
  "Untuk pekerja full-time. Sisa cuti bisa dibawa ke tahun depan, tapi <b>hangus setelah 2 tahun</b>. Dan perusahaan wajib bikin kamu ambil <b>minimal 5 hari setahun</b>."),
 tabel("Kalimat minta cuti ke atasan", [
  ("有給を取りたいです", "yuukyuu o toritai desu", "Saya mau ambil cuti"),
  ("〇日に休みをいただけますか", "〇-ka ni yasumi o itadakemasu ka", "Boleh saya libur tanggal 〇?"),
  ("有給は何日残っていますか", "yuukyuu wa nan-nichi nokotte imasu ka", "Sisa cuti saya berapa hari?"),
  ("家族に会いに帰国したいです", "kazoku ni ai ni kikoku shitai desu", "Saya mau pulang ketemu keluarga"),
  ("用事があるので休みたいです", "youji ga aru node yasumitai desu", "Ada urusan, saya mau libur"),
  ("申請書はどこにありますか", "shinseisho wa doko ni arimasu ka", "Formulir pengajuannya di mana?"),
  ("忙しくない日はいつですか", "isogashikunai hi wa itsu desu ka", "Kapan hari yang nggak sibuk?"),
  ("ありがとうございます、助かります", "arigatou gozaimasu, tasukarimasu", "Makasih, sangat membantu"),
 ]),
 awas("AWAS SALAH CARA", [
  ("✕ MENDADAK", "明日休みます", "ashita yasumimasu", "= Besok saya libur. (langsung mutusin sendiri, kesannya nggak sopan)", RED),
  ("✓ MINTA JAUH HARI", "来月の10日に<br>有給をいただけますか", "raigetsu no tooka ni yuukyuu o itadakemasu ka", "= Bulan depan tanggal 10 boleh saya ambil cuti?", GREEN)],
  "Alasan cuti sebenarnya nggak wajib disebut. Tapi kalau musim sibuk, perusahaan boleh minta kamu geser tanggalnya."),
 check("SCREENSHOT INI", "Biar cutimu nggak hangus:", ["Catat tanggal mulai kerja", "+6 bulan = 10 hari cuti", "Tanya sisa: 何日残っていますか", "Ambil minimal 5 hari/tahun", "Hangus setelah 2 tahun"], dark=False),
 cta("Kamu udah pernah pakai cuti 有給?", "Jawab UDAH / BELUM. Kirim ke temen yang baru mulai kerja di Jepang."),
 ]),
# 9 Jan 20:00 — SOSIAL ngobrol sama orang Jepang (pemenang reach + save): dipuji / ditanya basa-basi ke orang asing.
"pj01-dipuji-jouzu": (
 C.sticker(PH + "unsplash_1608060146923-7b8ab13e22bb.jpg", ["Dipuji orang Jepang:", "<r>\"日本語上手ですね！\"</r>", "Jawab apa?"], "Jangan cuma bilang はい", logo=True).replace("top:380px", "top:215px"),
 [
 text("Dipuji, kamu jawab はい. " + PINK.format("Kedengerannya kayak \"iya dong, aku emang jago\"."), "Di Jepang pujian biasanya ditolak halus dulu, lalu obrolannya diterusin. Ini caranya.", dark=True, top=330),
 rumus("RUMUS 3 LANGKAH", "Tolak halus, cerita, tanya balik", [
  ("Tolak halus", "いえいえ、まだまだです", "ie ie, mada mada desu = ah belum, masih belajar"),
  ("Tambah 1 cerita", "毎日練習しています", "mainichi renshuu shite imasu = tiap hari latihan"),
  ("Tanya balik", "〇〇さんは？", "〇〇-san wa? = kalau 〇〇-san?")],
  "Bilang makasih juga boleh: ありがとうございます、うれしいです。").replace("top:120px", "top:60px"),
 tanya2("DIPUJI 1–2", [
  (1, "日本語、上手ですね！", "nihongo, jouzu desu ne!", "Bahasa Jepangmu jago ya!", ("はい。", "hai.", "Iya."), ("いえいえ、まだまだです。<br>毎日練習しています！", "ie ie, mada mada desu. mainichi renshuu shite imasu!", "Ah belum. Tiap hari latihan!")),
  (2, "お箸、上手ですね！", "ohashi, jouzu desu ne!", "Pinter pakai sumpit ya!", ("どうも。", "doumo.", "Makasih."), ("麺を食べるとき、<br>よく使います！", "men o taberu toki, yoku tsukaimasu!", "Kalau makan mie, sering pakai!"))]),
 tanya2("DITANYA 3–4", [
  (3, "日本の生活、慣れた？", "nihon no seikatsu, nareta?", "Udah biasa hidup di Jepang?", ("はい。", "hai.", "Iya."), ("だいぶ慣れました。<br>でも冬の寒さはまだです！", "daibu naremashita. demo fuyu no samusa wa mada desu!", "Udah lumayan. Tapi dinginnya belum!")),
  (4, "日本の食べ物、何が好き？", "nihon no tabemono, nani ga suki?", "Suka makanan Jepang apa?", ("全部です。", "zenbu desu.", "Semua."), ("おにぎりです！<br>おすすめはありますか？", "onigiri desu! osusume wa arimasu ka?", "Onigiri! Ada rekomendasi?"))]),
 tanya2("DITANYA 5–6", [
  (5, "日本はどう？", "nihon wa dou?", "Gimana Jepang?", ("いいです。", "ii desu.", "Bagus."), ("電車が時間通りで<br>びっくりしました！", "densha ga jikan doori de bikkuri shimashita!", "Kaget keretanya tepat waktu!")),
  (6, "家族に会えなくて寂しくない？", "kazoku ni aenakute sabishikunai?", "Nggak kangen keluarga?", ("大丈夫です。", "daijoubu desu.", "Nggak apa-apa."), ("寂しいです。でも毎週<br>ビデオ通話しています", "sabishii desu. demo maishuu bideo tsuuwa shite imasu", "Kangen. Tapi tiap minggu video call"))]),
 check("SCREENSHOT INI", "Biar obrolan nggak mati:", ["Dipuji: いえいえ、まだまだです", "Tambah 1 cerita singkat", "Tanya balik: 〇〇さんは？", "Hindari jawab 1 kata", "Makasih juga boleh: うれしいです"], dark=False),
 cta("Kamu pernah dipuji 日本語上手ですね?", "Jawab PERNAH / BELUM. Kirim ke temen yang lagi di LPK."),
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
