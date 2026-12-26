# gen28 (26 Des 2026): FORMAT BARU "DULU vs MULAI 2027" (kartu magang abu vs Ikusei merah per aspek) + TABEL SITUASI kantor kota 市役所.
# Base gen27 (text/cta/check/awas/jawab) + gen14 tabel().
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
SCR = sys.argv[1]
g27 = {}; exec(open("/home/claude/nanihongo/gen27.py").read().split("\nPOSTS = {")[0], g27)
CSS, text, cta, check, awas, jawab = g27['CSS'], g27['text'], g27['cta'], g27['check'], g27['awas'], g27['jawab']
C, PH, PINK = g27['C'], g27['PH'], g27['PINK']
sys.argv = [sys.argv[0], SCR]
g14 = {}; exec(open("/home/claude/nanihongo/gen14.py").read().split("\nPOSTS = {")[0], g14)
tabel = g14['tabel']
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"; GRAY = "#7A8199"
JF = 'font-family:"Noto Sans CJK JP",Poppins'

def dulunanti(tag, rows):
    """FORMAT BARU: per aspek, kiri MAGANG (abu) vs kanan IKUSEI 2027 (merah). rows: (aspek, magang, ikusei)"""
    out = ""
    for asp, a, b in rows:
        out += f"""<div style='margin-top:40px'><div style='font-size:40px;font-weight:900;color:{NAVY};margin-bottom:10px'>{asp}</div>
<div style='display:flex;gap:16px'>
<div style='flex:1;background:#E4E1DA;border-radius:20px;padding:24px 24px;font-size:37px;font-weight:700;color:#4A5068;line-height:1.25'>{a}</div>
<div style='flex:1;background:{RED};border-radius:20px;padding:24px 24px;font-size:37px;font-weight:800;color:#fff;line-height:1.25;box-shadow:6px 6px 0 {NAVY}'>{b}</div></div></div>"""
    hdr = f"""<div style='display:flex;gap:16px;margin-top:22px'>
<div style='flex:1;text-align:center;background:#fff;border:4px solid {GRAY};border-radius:18px;padding:8px'><div style='font-size:30px;font-weight:900;color:{GRAY}'>MAGANG (DULU)</div><div style='{JF};font-size:36px;font-weight:900;color:{GRAY}'>技能実習</div></div>
<div style='flex:1;text-align:center;background:#fff;border:4px solid {RED};border-radius:18px;padding:8px'><div style='font-size:30px;font-weight:900;color:{RED}'>IKUSEI (1 APR 2027)</div><div style='{JF};font-size:36px;font-weight:900;color:{RED}'>育成就労</div></div></div>"""
    return f"<body><div class='pad' style='top:90px'><span class='tag'>{tag}</span>{hdr}{out}</div></body>"

POSTS = {
# 5 Jan 10:00 — Ikusei Shuro: magang vs Ikusei. Sumber: ISA/MHLW (001758852.pdf), mynavi global-saponet 18276, kabinet 15 Des 2026 (18 bidang).
"ik01-magang-vs-ikusei": (
 C.sticker(PH + "unsplash_1787030186330-c52b3dd16392.jpg", ["Magang Jepang", "<r>diganti</r> mulai", "1 April 2027"], "Ini 6 yang berubah buat kamu", logo=True).replace("top:380px", "top:300px"),
 [
 text("Masih di LPK sekarang? Berangkatmu bisa " + PINK.format("kena aturan baru."), "Mulai 1 April 2027, 技能実習 (magang) diganti 育成就労 (Ikusei Shuro). Yang rencana magangnya sudah jalan masih boleh lanjut di masa peralihan. Sisanya pakai aturan baru.", dark=True, top=300),
 dulunanti("1–3 · YANG BERUBAH", [
  ("🎯 Tujuan", "Belajar skill, lalu pulang", "Kerja + dilatih sampai siap SSW 1"),
  ("⏳ Lama", "Maks 5 tahun (1+2+2)", "±3 tahun, lalu lanjut Tokutei Ginou"),
  ("🗣️ Bahasa", "Umumnya nggak ada syarat tes", "Lulus A1 (setara N5) atau kursus sebelum kerja"),
 ]),
 dulunanti("4–6 · YANG BERUBAH", [
  ("🔁 Pindah kerja", "Pada dasarnya nggak bisa", "Bisa setelah 1–2 tahun, bidang sama + lulus tes"),
  ("💴 Biaya ke agen", "Nggak ada batas jelas", "Maks 2 bulan gaji pokok, lebihnya bukan kamu"),
  ("🏭 Bidang", "94 jenis pekerjaan", "18 bidang, nyambung ke SSW"),
 ]),
 jawab("BIAYA KE AGEN PENGIRIM", "2 bln", "gaji pokok = batas maksimal yang kamu bayar", [("DULU (MAGANG)", "±¥231rb*", GRAY), ("IKUSEI 2027", "maks 2 bln", GREEN)]).replace("</div></body>", "<div style='font-size:30px;color:#cfd5e6;margin-top:26px'>*rata-rata peserta Indonesia, survei ISA 2022</div></div></body>"),
 check("SCREENSHOT INI", "Siapin dari sekarang:", ["Kejar A1 (N5 / JFT-Basic)", "Tanya LPK: magang atau Ikusei?", "Minta rincian biaya tertulis", "Pilih bidang yang ada di SSW", "Kaigo: target N4 (A2)"], dark=False),
 cta("Kamu berangkat lewat: A. magang, B. Ikusei, C. belum tau?", "Jawab A/B/C. Kirim ke temen yang lagi di LPK."),
 ]),
# 5 Jan 20:00 — TABEL SITUASI kantor kota (urusan awal datang, kayak rekening = kuat). Sumber 14 hari: ISA 住居地届出.
"ts09-kantor-kota": (
 C.stack(PH + "unsplash_1698047681432-006d2449c631_blur.jpg", "KE KANTOR", "KOTA", "PERTAMA KALI?", tag="8 kalimat siap pakai di loket", tint=True),
 [
 tabel("Di loket 市役所 / 区役所", [
  ("番号札はどこですか", "bangou fuda wa doko desu ka", "Ambil nomor antre di mana?"),
  ("転入届を出したいです", "tennyuu todoke o dashitai desu", "Mau lapor alamat baru"),
  ("何番の窓口ですか", "nanban no madoguchi desu ka", "Loket nomor berapa?"),
  ("書き方を教えてください", "kakikata o oshiete kudasai", "Tolong ajarin cara isinya"),
  ("マイナンバーカードを作りたいです", "mainanbaa kaado o tsukuritai desu", "Mau bikin kartu My Number"),
  ("住民票を一枚ください", "juuminhyou o ichimai kudasai", "Minta 1 lembar surat domisili"),
  ("ゴミカレンダーはありますか", "gomi karendaa wa arimasu ka", "Ada kalender buang sampah?"),
  ("やさしい日本語でお願いします", "yasashii nihongo de onegai shimasu", "Tolong pakai bahasa Jepang gampang"),
 ]),
 awas("AWAS KETUKER", [
  ("SURAT", "住民票", "juuminhyou", "= surat keterangan domisili (alamatmu)", NAVY),
  ("PAJAK", "住民税", "juuminzei", "= pajak penduduk (mulai tahun ke-2)", RED)],
  "Baru pindah? Lapor alamat (転入届) paling lambat 14 hari. Bawa 在留カード + paspor."),
 cta("<span class='jp'>住民票</span> itu: A. pajak atau B. surat domisili?", "Jawab A/B. Kirim ke temen yang baru sampai di Jepang."),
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
