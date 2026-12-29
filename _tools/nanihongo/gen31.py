# gen31 (29 Des 2026): FORMAT BARU "FLASHCARD DEPAN-BELAKANG" (orang Jepang nanya soal halal/ibadah -> jawaban santai, sosial + halal situasi)
# + FORMAT BARU "TANGGA LEVEL" nolak lembur dengan sopan (ada levelnya, situasi bikin takut salah) + rumus + tabel alasan. Base gen30.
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
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"; GRAY = "#7A8199"; ORANGE = "#D9822B"
J = 'font-family:"Noto Sans CJK JP",Poppins'

def kartu(tag, items):
    """FORMAT BARU flashcard: DEPAN (navy, orang Jepang nanya) | BELAKANG (putih, kamu jawab). items: (no, q_jp, q_ar, a_jp, a_ro, a_ar)"""
    out = ""
    for no, q, qa, a, ro, ar in items:
        out += f"""<div style='margin-top:44px;border-radius:26px;overflow:hidden;box-shadow:8px 8px 0 {NAVY};border:4px solid {NAVY}'>
<div style='background:{NAVY};color:#fff;padding:16px 26px;display:flex;gap:20px;align-items:center'><div style='flex:0 0 62px;height:62px;border-radius:50%;background:{RED};font-weight:900;font-size:36px;display:flex;align-items:center;justify-content:center'>{no}</div>
<div><div style='font-size:28px;font-weight:800;color:#FFD23F'>DITANYA</div><div style='{J};font-weight:900;font-size:50px;line-height:1.2'>{q}</div><div style='font-size:30px;font-weight:600;color:#cfd5e6'>{qa}</div></div></div>
<div style='background:#fff;padding:16px 26px 18px;border-top:4px dashed {GREEN}'><div style='font-size:28px;font-weight:800;color:{GREEN}'>KAMU JAWAB ↓</div><div style='{J};font-weight:900;font-size:40px;color:{NAVY};line-height:1.35'>{a}</div><div style='font-size:28px;font-weight:700;color:{RED};line-height:1.25'>{ro}</div><div style='font-size:32px;font-weight:700;color:{NAVY};line-height:1.25;margin-top:6px'>{ar}</div></div></div>"""
    return f"<body><div class='pad' style='top:100px'><span class='tag'>{tag}</span>{out}</div></body>"

def tangga(tag, head, rows, note):
    """FORMAT BARU tangga level (bawah = bahaya, atas = aman). rows urut aman->bahaya: (lv, label, warna, jp, ro, arti)"""
    out = ""
    for lv, lab, col, jp, ro, ar in rows:
        out += f"""<div style='display:flex;gap:16px;align-items:stretch;margin-top:20px'><div style='flex:0 0 120px;background:{col};color:#fff;border-radius:20px;display:flex;flex-direction:column;align-items:center;justify-content:center'><div style='font-size:28px;font-weight:800'>LEVEL</div><div style='font-size:58px;font-weight:900;line-height:1'>{lv}</div></div>
<div style='flex:1;background:#fff;border:4px solid {col};border-radius:20px;padding:14px 22px'><span style='background:{col};color:#fff;font-weight:900;font-size:28px;padding:4px 14px;border-radius:8px'>{lab}</span><div style='{J};font-weight:900;font-size:{40 if len(jp.replace('<br>',''))<=14 else 36}px;color:{NAVY};line-height:1.25;margin-top:8px'>{jp}</div><div style='font-size:28px;font-weight:700;color:{RED};line-height:1.2'>{ro}</div><div style='font-size:30px;font-weight:700;color:{NAVY};line-height:1.25'>{ar}</div></div></div>"""
    return f"""<body><div class='pad' style='top:56px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:16px;font-size:54px'>{head}</div>{out}
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:18px 26px;font-size:32px;line-height:1.35;margin-top:24px'>{note}</div></div></body>"""

POSTS = {
# 8 Jan 10:00 — SOSIAL + HALAL situasi (konbini halal 48, ditanya personal 38 reach 319). Ramadan 2027 mulai ±8 Feb.
"hl02-ditanya-halal": (
 C.sticker(PH + "unsplash_1793701497742-66259b9fe6cf.jpg", ["\"Kok nggak", "makan <r>babi</r>?\"", "Jawab gini aja"], "Ditanya orang Jepang soal halal", logo=True).replace("top:380px", "top:200px"),
 [
 text("Pertanyaan ini " + PINK.format("pasti datang."), "Orang Jepang nanya karena penasaran, bukan nyindir. Jawab kaku = suasana canggung. Jawab santai + sebut yang BISA = kamu makin sering diajak makan bareng.", dark=True, top=300),
 kartu("KARTU 1–2 · SOAL MAKAN", [
  (1, "豚肉、食べられないの？", "\"Kamu nggak bisa makan babi?\"", "はい、宗教で食べられないんです。<br>でも鶏肉は大好きです！", "hai, shuukyou de taberarenain desu. demo toriniku wa daisuki desu!", "Iya, karena agama. Tapi ayam aku suka banget!"),
  (2, "お酒、飲まないの？", "\"Kamu nggak minum alkohol?\"", "飲まないんです。<br>ウーロン茶で乾杯させてください！", "nomanain desu. uuroncha de kanpai sasete kudasai!", "Aku nggak minum. Bersulang pakai teh oolong ya!"),
 ]),
 kartu("KARTU 3–4 · MAKAN & PUASA", [
  (3, "これ、食べられる？", "\"Ini bisa kamu makan?\"", "ちょっと原材料を見てもいいですか？", "chotto genzairyou o mite mo ii desu ka?", "Boleh aku cek komposisinya dulu?"),
  (4, "ラマダンって何？", "\"Ramadan itu apa?\"", "1か月、日の出から日没まで<br>食べたり飲んだりしないんです。", "ikkagetsu, hinode kara nichibotsu made tabetari nondari shinain desu.", "Sebulan, dari subuh sampai magrib nggak makan & minum."),
 ]),
 kartu("KARTU 5–6 · SOAL IBADAH", [
  (5, "断食中、仕事は大丈夫？", "\"Puasa gitu, kerjanya kuat?\"", "慣れているので大丈夫です。<br>心配してくれてありがとうございます！", "narete iru node daijoubu desu. shinpai shite kurete arigatou gozaimasu!", "Udah biasa, aman. Makasih udah perhatian!"),
  (6, "お祈りって、どこでするの？", "\"Salatnya di mana?\"", "静かな場所があれば、<br>5分くらいで終わります。", "shizuka na basho ga areba, gofun kurai de owarimasu.", "Asal ada tempat sepi, ±5 menit selesai."),
 ]),
 awas("AWAS JAWABAN NUTUP OBROLAN", [
  ("✕ BENER, TAPI DINGIN", "宗教だから。", "shuukyou dakara.", "= \"Karena agama.\" Obrolan langsung berhenti.", RED),
  ("✓ HANGAT", "宗教で食べられないんです。<br>でも魚は大丈夫です！", "shuukyou de taberarenain desu. demo sakana wa daijoubu desu!", "= nggak bisa apa + tapi yang BISA apa", GREEN)],
  "Kalau kamu sebut yang BISA (ayam, ikan, sayur), orang Jepang jadi tahu harus ajak kamu makan di mana."),
 check("SCREENSHOT INI", "Ditanya soal halal, ingat:", ["Pakai 〜んです (lebih lembut)", "Sebut yang BISA: 鶏肉・魚・野菜", "Ragu? 原材料を見てもいい？", "Bersulang pakai ウーロン茶", "Tutup: ありがとう！"], dark=False),
 cta("Pernah ditanya \"kok nggak makan babi?\"", "Jawab YA atau NGGAK. Kirim ke temen yang lagi di LPK."),
 ]),
# 8 Jan 20:00 — KERJA + "ADA LEVELNYA" situasi takut salah (minta maaf 52, minta tolong 48). Fakta: lembur wajib dibayar ≥25% (労働基準法 37条, MHLW).
"lv04-nolak-lembur": (
 C.stack(PH + "unsplash_1762330018258-2cf9b8f80618.jpg", "Nggak bisa", "LEMBUR?", "Jangan bilang 無理", tag="Nolak lembur ada levelnya", tint=True),
 [
 text("Nolak lembur itu boleh. Yang bikin masalah: " + PINK.format("cara nolaknya."), "Senpai nanya 「今日、残業できる？」 (kyou, zangyou dekiru?) = \"Hari ini bisa lembur?\" Kalau memang nggak bisa, pakai jawaban dari level paling aman.", dark=True, top=280),
 tangga("NOLAK LEMBUR ADA LEVELNYA", "Pilih yang paling atas", [
  (4, "✓✓ PALING AMAN", GREEN, "申し訳ないんですが、<br>今日は用事があって…", "moushiwake nain desu ga, kyou wa youji ga atte…", "Maaf banget, hari ini ada urusan…"),
  (3, "✓ AMAN", "#3FA672", "すみません、今日はちょっと…", "sumimasen, kyou wa chotto…", "Maaf, hari ini agak… (udah cukup ngerti)"),
  (2, "△ KAKU", ORANGE, "できません。", "dekimasen.", "\"Saya tidak bisa.\" Bener, tapi dingin"),
  (1, "✕ KETUS", RED, "無理です。", "muri desu.", "\"Nggak mungkin.\" Kedengeran nolak mentah"),
 ], "Orang Jepang jarang nolak langsung. Kalimat yang \"digantung\" (ちょっと…) udah dianggap jawaban."),
 rumus("RUMUS 3 LANGKAH", "Nolak tanpa bikin nggak enak", [
  ("Minta maaf dulu", "申し訳ないんですが…", "moushiwake nain desu ga = maaf banget, tapi…"),
  ("Alasan 1 kalimat", "今日は病院の予約があって…", "kyou wa byouin no yoyaku ga atte = ada janji dokter"),
  ("Tawarkan ganti", "明日なら大丈夫です", "ashita nara daijoubu desu = kalau besok bisa"),
 ], "Alasan nggak perlu detail. Pakai bentuk 〜て (atte, nakute) lalu berhenti, itu terdengar sopan."),
 tabel("Alasan singkat + tawaran ganti", [
  ("病院の予約があって", "byouin no yoyaku ga atte", "Ada janji ke dokter"),
  ("役所に行かないといけなくて", "yakusho ni ikanai to ikenakute", "Harus ke kantor kota"),
  ("体調があまりよくなくて", "taichou ga amari yokunakute", "Badan lagi kurang fit"),
  ("日本語の授業があって", "nihongo no jugyou ga atte", "Ada kelas bahasa Jepang"),
  ("家族と電話の約束があって", "kazoku to denwa no yakusoku ga atte", "Udah janji telepon keluarga"),
  ("今日は用事があって", "kyou wa youji ga atte", "Ada urusan hari ini"),
  ("明日なら大丈夫です", "ashita nara daijoubu desu", "Kalau besok, bisa"),
  ("30分だけならできます", "sanjuppun dake nara dekimasu", "Kalau 30 menit aja, bisa"),
 ]),
 awas("AWAS", [
  ("✕ PALING BAHAYA", "嫌です。", "iya desu.", "= \"Nggak mau.\" Kedengeran nolak orangnya, bukan lemburnya.", RED),
  ("✓ JALAN TENGAH", "30分だけならできます", "sanjuppun dake nara dekimasu", "= kompromi, senpai biasanya lega", GREEN)],
  "Ingat: lembur di Jepang wajib dibayar minimal +25% dari upah per jam. Lagi butuh uang? Lembur itu kesempatan."),
 check("SCREENSHOT INI", "Nggak bisa lembur? Ingat:", ["Jangan 無理 / 嫌です", "Mulai: 申し訳ないんですが", "Alasan 1 kalimat, akhiri 〜て", "Kasih ganti: 明日なら…", "Bisa? Jawab: 大丈夫です！"], dark=False),
 cta("Lembur dibayar +25% atau pulang tepat waktu?", "Jawab LEMBUR atau PULANG. Kirim ke temen yang lagi magang."),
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
