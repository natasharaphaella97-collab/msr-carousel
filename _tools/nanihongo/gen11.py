# gen11 (8 Des 2026): libur akhir tahun, KAKU vs NATURAL, 年末調整, tahun baru levels. Base gen10 (6 Des 2026): MITOS vs FAKTA kerja + nolak ada levelnya. Base gen9 (5 Des 2026, arahan Nana: ganti cepat + coba tipe baru): SALAH vs BENAR, KUIS kanji, INDONESIA vs JEPANG
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
ns = {}; exec(open("/home/claude/nanihongo/gen6.py").read().split("POSTS = {")[0], ns)
CSS, text, cta, vocab, check = ns['CSS'], ns['text'], ns['cta'], ns['vocab'], ns['check']
R, PINK, J = ns['R'], ns['PINK'], ns['J']
import covers as C
PH = "/home/claude/nanihongo/photos/"
SCR = sys.argv[1]
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"

def salahbenar(tag, pairs):
    """pairs: (salah_jp, salah_ro, benar_jp, benar_ro, note)"""
    out = ""
    for sj, sr, bj, br, note in pairs:
        out += f"""<div style='border-bottom:3px solid {NAVY};padding:26px 0 30px'>
<div style='display:flex;gap:22px;align-items:center'><span style='background:{RED};color:#fff;font-weight:900;font-size:40px;width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:0 0 64px'>✕</span>
<div><div class='jp' style='font-size:54px;font-weight:900;color:#8A90A6;text-decoration:line-through;text-decoration-color:{RED};text-decoration-thickness:5px'>{sj}</div><div style='font-size:30px;color:#8A90A6;font-weight:600'>{sr}</div></div></div>
<div style='display:flex;gap:22px;align-items:center;margin-top:18px'><span style='background:{GREEN};color:#fff;font-weight:900;font-size:40px;width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:0 0 64px'>✓</span>
<div><div class='jp' style='font-size:54px;font-weight:900;color:{NAVY}'>{bj}</div><div style='font-size:30px;color:{RED};font-weight:700'>{br}</div></div></div>
<div style='font-size:32px;color:{NAVY};margin-top:16px;line-height:1.35'>{note}</div></div>"""
    return f"<body><div class='pad' style='top:120px'><span class='tag'>{tag}</span><div style='margin-top:14px'>{out}</div></div></body>"

def quiz(no, k, a, b):
    return f"""<body class='cover'><div class='pad' style='top:260px;text-align:center;left:70px;right:70px'>
<span class='tag'>KUIS {no}/4</span>
<div class='jp' style='font-size:{230 if len(k)<=2 else (180 if len(k)==3 else 150)}px;font-weight:900;color:#fff;margin-top:70px;line-height:1.1'>{k}</div>
<div style='font-size:44px;color:#cfd5e6;margin-top:30px;font-weight:700'>Artinya apa?</div>
<div style='display:flex;gap:24px;margin-top:40px;justify-content:center'>
<div style='background:#fff;color:{NAVY};font-weight:800;font-size:44px;padding:22px 34px;border-radius:18px'>A. {a}</div>
<div style='background:#fff;color:{NAVY};font-weight:800;font-size:44px;padding:22px 34px;border-radius:18px'>B. {b}</div></div>
<div style='font-size:34px;color:#FF4D5E;margin-top:44px;font-weight:700'>Jawab dulu dalam hati, jawaban di akhir →</div></div></body>"""

def versus(tag, items):
    """items: (judul, indo, jepang, kata)"""
    out = ""
    for t, i, j, w in items:
        out += f"""<div style='padding:22px 0 28px;border-bottom:3px solid {NAVY}'>
<div style='font-weight:900;font-size:50px;color:{NAVY}'>{t}</div>
<div style='display:flex;gap:18px;margin-top:16px'>
<div style='flex:1;background:#fff;border:3px solid {NAVY};border-radius:18px;padding:16px 20px'><div style='font-weight:800;font-size:30px;color:{RED}'>INDONESIA</div><div style='font-size:34px;font-weight:600;margin-top:6px;line-height:1.3'>{i}</div></div>
<div style='flex:1;background:{NAVY};border-radius:18px;padding:16px 20px;color:#F6F1E7'><div style='font-weight:800;font-size:30px;color:#FF4D5E'>JEPANG</div><div style='font-size:34px;font-weight:600;margin-top:6px;line-height:1.3'>{j}</div></div></div>
<div style='font-size:32px;margin-top:14px;color:{NAVY}'>{w}</div></div>"""
    return f"<body><div class='pad' style='top:110px'><span class='tag'>{tag}</span><div style='margin-top:10px'>{out}</div></div></body>"


def mitosfakta(tag, items):
    """items: (mitos, fakta)"""
    out = ""
    for m, f in items:
        out += f"""<div style='padding:24px 0 30px;border-bottom:3px solid {NAVY}'>
<div style='display:flex;gap:20px;align-items:flex-start'><span style='background:{RED};color:#fff;font-weight:900;font-size:30px;padding:8px 16px;border-radius:10px;flex:0 0 auto'>MITOS</span>
<div style='font-size:46px;font-weight:800;color:#8A90A6;text-decoration:line-through;text-decoration-color:{RED};text-decoration-thickness:4px;line-height:1.2'>{m}</div></div>
<div style='display:flex;gap:20px;align-items:flex-start;margin-top:20px'><span style='background:{GREEN};color:#fff;font-weight:900;font-size:30px;padding:8px 16px;border-radius:10px;flex:0 0 auto'>FAKTA</span>
<div style='font-size:40px;font-weight:700;color:{NAVY};line-height:1.3'>{f}</div></div></div>"""
    return f"<body><div class='pad' style='top:120px'><span class='tag'>{tag}</span><div style='margin-top:14px'>{out}</div></div></body>"


def kakunatural(tag, pairs):
    """pairs: (kaku_jp, kaku_ro, natural_jp, natural_ro, note)"""
    out = ""
    for sj, sr, bj, br, note in pairs:
        out += f"""<div style='border-bottom:3px solid {NAVY};padding:24px 0 28px'>
<div style='display:flex;gap:20px;align-items:center'><span style='background:#8A90A6;color:#fff;font-weight:900;font-size:30px;padding:8px 14px;border-radius:10px;flex:0 0 auto'>KAKU</span>
<div><div class='jp' style='font-size:48px;font-weight:800;color:#8A90A6'>{sj}</div><div style='font-size:30px;color:#8A90A6;font-weight:600'>{sr}</div></div></div>
<div style='display:flex;gap:20px;align-items:center;margin-top:16px'><span style='background:{GREEN};color:#fff;font-weight:900;font-size:30px;padding:8px 14px;border-radius:10px;flex:0 0 auto'>NATURAL</span>
<div><div class='jp' style='font-size:52px;font-weight:900;color:{NAVY}'>{bj}</div><div style='font-size:30px;color:{RED};font-weight:700'>{br}</div></div></div>
<div style='font-size:32px;color:{NAVY};margin-top:14px;line-height:1.35'>{note}</div></div>"""
    return f"<body><div class='pad' style='top:110px'><span class='tag'>{tag}</span><div style='margin-top:10px'>{out}</div></div></body>"

POSTS = {
# 17 Des 10:00 — checklist + tanggal (lanjutan pemenang 14 hari)
"ck04-libur-akhir-tahun": (
 C.sticker(PH + "p_togakushi_cedar_snow.jpg", ["Libur <r>年末年始</r>", "di Jepang? Beresin", "6 hal sebelum 28 Des"], "Kantor kota & bank tutup", tint=True),
 [
 text("29 Des–3 Jan, " + R.format("banyak yang tutup."), "年末年始 (nenmatsu nenshi) = libur akhir & awal tahun. Urusan yang telat, baru bisa diberesin lagi ±4 Januari."),
 vocab("YANG TUTUP / LIBUR", [("市役所", "shiyakusho", "kantor kota: umumnya tutup 29 Des–3 Jan"), ("銀行", "ginkou", "bank: tutup 31 Des–3 Jan"), ("ゴミ収集", "gomi shuushuu", "angkut sampah: libur, cek jadwal kotamu"), ("仕事納め", "shigoto osame", "hari kerja terakhir, biasanya 28 Des")]),
 check("CHECKLIST 1–3", "Sebelum 28 Des:", ["1. Urusan kantor kota beres", "2. Ambil uang tunai cukup", "3. Kirim uang ke rumah"], dark=False),
 text("Kenapa cash & kirim uang " + R.format("duluan?"), "ATM masih bisa jalan, tapi jam & biayanya bisa beda waktu libur. Transfer ke Indonesia bisa nyangkut sampai bank buka lagi."),
 check("CHECKLIST 4–6", "Biar libur tenang:", ["4. Booking 粗大ゴミ (sampah besar)", "5. Stok makanan 1–3 Jan", "6. Tiket kereta dari sekarang"], dark=False),
 check("SCREENSHOT INI", "Libur akhir tahun:", ["Kantor kota: 29 Des–3 Jan", "Bank: 31 Des–3 Jan", "Cash & kirim uang duluan", "Cek jadwal sampah kotamu", "Stok makanan 1–3 Jan"], dark=False),
 cta("Libur akhir tahun kamu?", "A. di asrama aja  B. jalan-jalan. Jawab A/B. Kirim ke temen yang kerja di Jepang."),
 ]),
# 17 Des 20:00 — KAKU vs NATURAL (format baru, sosial-ngobrol)
"kn01-kaku-natural": (
 C.stack(PH + "p_kyoto_sannenzaka_day.jpg", "Bahasa Jepangmu", "KAKU", "kayak buku?", "6 KALIMAT VERSI NATURAL", logo=True),
 [
 text("Bener tapi " + R.format("kaku."), "Kalimat dari buku pelajaran nggak salah. Tapi kalau dipakai ngobrol, kedengeran kayak robot. Ini versi yang dipakai orang Jepang."),
 kakunatural("KAKU vs NATURAL 1–2", [("あなたの名前は何ですか？", "anata no namae wa nan desu ka", "お名前は？", "onamae wa?", "あなた jarang dipakai, kesannya dingin."), ("私の名前は〇〇です", "watashi no namae wa ... desu", "〇〇です", "... desu", "Kenalan cukup nama + です.")]),
 kakunatural("KAKU vs NATURAL 3–4", [("私はラーメンが好きです", "watashi wa raamen ga suki desu", "ラーメン、好きです！", "raamen, suki desu!", "私は sering dibuang kalau udah jelas."), ("分かりません", "wakarimasen", "ちょっと分からないです", "chotto wakaranai desu", "ちょっと bikin lebih halus.")]),
 kakunatural("KAKU vs NATURAL 5–6", [("いいえ、行きません", "iie, ikimasen", "今日はちょっと…", "kyou wa chotto…", "Orang Jepang jarang nolak langsung."), ("はい、そうです", "hai, sou desu", "そうそう！", "sou sou!", "Ke temen. Ke atasan tetap そうですね.")]),
 check("SCREENSHOT INI", "Biar natural:", ["Buang あなた, pakai nama + さん", "Buang 私は kalau udah jelas", "Tambah ちょっと biar halus", "Nolak pakai ちょっと…", "Ke temen: そうそう！"], dark=False),
 cta("Kamu masih sering pakai yang mana?", "A. versi KAKU  B. versi NATURAL. Jawab A/B. Save dulu."),
 ]),
# 18 Des 10:00 — 年末調整 (kerja + angka)
"kj08-nenmatsu-chousei": (
 C.kanji("還付", "kanpu", "Pajak dibalikin", "Gaji Desember bisa beda", PH + "p_card.jpg"),
 [
 text("Gaji Desember " + R.format("kok beda?"), "Tiap bulan pajak penghasilan dipotong pakai perkiraan. Desember, kantor hitung ulang pajak setahun. Namanya 年末調整."),
 vocab("KATA DI SLIP GAJI", [("年末調整", "nenmatsu chousei", "hitung ulang pajak akhir tahun"), ("源泉徴収", "gensen choushuu", "pajak yang dipotong dari gaji"), ("還付", "kanpu", "kelebihan pajak dibalikin"), ("不足額", "fusokugaku", "kurang bayar, ditagih")]),
 text("Hasilnya " + R.format("2 kemungkinan."), "Kelebihan potong → dibalikin, biasanya lewat gaji Desember. Kurang potong → dipotong dari gaji Desember. Kalau bikin gaji bersih jatuh di bawah 70%, bisa minta sebagian dicicil Januari–Februari."),
 vocab("FORM & DOKUMEN", [("扶養控除等申告書", "fuyou koujo tou shinkokusho", "form tanggungan, wajib diserahin"), ("保険料控除申告書", "hokenryou koujo shinkokusho", "form potongan asuransi"), ("源泉徴収票", "gensen choushuuhyou", "bukti pajak setahun, maks 31 Jan"), ("給与明細", "kyuuyo meisai", "slip gaji")]),
 check("SCREENSHOT INI", "Akhir tahun, cek:", ["Form dari kantor diisi tepat waktu", "Baris 年末調整 di slip Desember", "Simpan 源泉徴収票", "Tanggungan di Indonesia? tanya kantor", "Bingung? tanya bagian 総務"], dark=False),
 cta("Tebak gaji Desembermu nanti?", "A. nambah  B. berkurang. Jawab A/B. Kirim ke temen yang lagi kerja di Jepang."),
 ]),
# 18 Des 20:00 — ucapan tahun baru ada levelnya (sosial, sudut pemenang)
"cs30-tahun-baru-levels": (
 C.stack(PH + "p_arashiyama_bamboo.jpg", "Ucapan", "TAHUN BARU", "ada levelnya", "SALAH WAKTU = KEDENGERAN ANEH", tint=True),
 [
 text("Tahun baru Jepang ada " + R.format("2 waktu ngucapin."), "Sebelum 1 Jan pakai よいお年を. Mulai 1 Jan baru あけおめ dkk. Kebalik = aneh. Yang lagi berduka (喪中) jangan diucapin selamat tahun baru."),
 vocab("SAMPAI 31 DES", [("よいお年を", "yoi otoshi o", "selamat tahun baru (santai)"), ("よいお年をお迎えください", "yoi otoshi o omukae kudasai", "selamat tahun baru (sopan)"), ("今年もお世話になりました", "kotoshi mo osewa ni narimashita", "makasih buat tahun ini"), ("来年もよろしくお願いします", "rainen mo yoroshiku onegai shimasu", "tahun depan mohon kerja samanya")]),
 vocab("MULAI 1 JAN", [("あけおめ", "akeome", "met tahun baru (temen)"), ("あけましておめでとう", "akemashite omedetou", "selamat tahun baru"), ("あけましておめでとうございます", "akemashite omedetou gozaimasu", "selamat tahun baru (sopan)"), ("今年もよろしく", "kotoshi mo yoroshiku", "tahun ini juga ya (temen)")]),
 vocab("FORMAL / KERJA", [("本年もよろしくお願い申し上げます", "honnen mo yoroshiku onegai moushiagemasu", "mohon kerja samanya (formal)"), ("仕事納め", "shigoto osame", "hari kerja terakhir tahun ini"), ("仕事始め", "shigoto hajime", "hari kerja pertama tahun baru"), ("年賀状", "nengajou", "kartu ucapan tahun baru")]),
 check("SCREENSHOT INI", "Ucapan tahun baru:", ["s/d 31 Des: よいお年を", "Ke atasan: 今年もお世話になりました", "Mulai 1 Jan: おめでとうございます", "+ 今年もよろしくお願いします", "Ke temen: あけおめ！"], dark=False),
 cta("31 Des ketemu temen Jepang, bilang apa?", "A. あけましておめでとう  B. よいお年を. Jawab A/B. Save dulu."),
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
                ov = await pg.evaluate("()=>{const o=[];document.querySelectorAll('body *').forEach(e=>{if(e.tagName=='IMG'||e.classList.contains('sh')||e.classList.contains('sun'))return;const r=e.getBoundingClientRect();if(r.width&&(r.right>1062||r.left<18||r.bottom>1340))o.push(e.tagName+'.'+e.className+':'+Math.round(r.left)+','+Math.round(r.right)+','+Math.round(r.bottom))});return o.slice(0,4)}")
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
