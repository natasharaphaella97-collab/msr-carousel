# gen15 (12 Des 2026): TIMELINE alur (format baru) pindah kerja SSW + TABEL SITUASI kantor pos. Base gen14.
# gen14 (11 Des 2026): FORMAT BARU "TABEL SITUASI" (3–4 slide: cover foto, 1 tabel 8 kalimat No/JP/Romaji/Arti, awas salah, pertanyaan + kirim ke temen)
# + chat sosial halal (ditawarin makanan ada babi). Base gen13.
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
ns = {}; exec(open("/home/claude/nanihongo/gen6.py").read().split("POSTS = {")[0], ns)
CSS, text, cta, vocab, check = ns['CSS'], ns['text'], ns['cta'], ns['vocab'], ns['check']
R, PINK = ns['R'], ns['PINK']
g13 = {}; sys_argv = sys.argv; exec(open("/home/claude/nanihongo/gen13.py").read().split("\nPOSTS = {")[0], g13)
chat, salahbenar = g13['chat'], g13['salahbenar']
import covers as C
PH = "/home/claude/nanihongo/photos/"
SCR = sys.argv[1]
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"

def tabel(judul, rows):
    """rows: (jp, romaji, arti) -> kolom No | Bahasa Jepang + Romaji | Arti. Semua teks >=28px."""
    out = ""
    for i, (jp, ro, ar) in enumerate(rows, 1):
        bg = "#fff" if i % 2 else "#ECE5D6"
        fs = 38 if len(jp) <= 14 else (34 if len(jp) <= 17 else 30)
        out += f"""<div style='display:flex;align-items:center;background:{bg};border-bottom:2px solid {NAVY};min-height:124px'>
<div style='flex:0 0 72px;align-self:stretch;display:flex;align-items:center;justify-content:center;background:{RED};color:#fff;font-weight:900;font-size:40px'>{i}</div>
<div style='flex:1 1 auto;padding:12px 18px;min-width:0'><div class='jp' style='font-family:"Noto Sans CJK JP";font-weight:900;font-size:{fs}px;color:{NAVY};line-height:1.2;white-space:nowrap'>{jp}</div>
<div style='font-size:28px;font-weight:700;color:{RED};margin-top:4px;line-height:1.15'>{ro}</div></div>
<div style='flex:0 0 300px;padding:12px 18px 12px 14px;font-size:30px;font-weight:700;color:{NAVY};line-height:1.2;border-left:2px solid {NAVY};align-self:stretch;display:flex;align-items:center'>{ar}</div></div>"""
    head = f"""<div style='display:flex;background:{NAVY};color:#fff;font-weight:800;font-size:30px'>
<div style='flex:0 0 72px;padding:14px 0;text-align:center'>No</div><div style='flex:1 1 auto;padding:14px 18px'>Bahasa Jepang · Romaji</div><div style='flex:0 0 300px;padding:14px 18px'>Arti</div></div>"""
    return f"""<body style='background:#F6F1E7'><div style='position:absolute;left:40px;right:40px;top:56px'>
<div style='font-weight:900;font-size:46px;color:{NAVY};margin-bottom:18px'>{judul}</div>
<div style='border:3px solid {NAVY};border-radius:18px;overflow:hidden'>{head}{out}</div></div></body>"""

def awas(tag, items, note):
    """items: (label, jp, ro, arti, warna)"""
    out = ""
    for lab, jp, ro, ar, col in items:
        out += f"""<div style='background:#fff;border:4px solid {col};border-radius:24px;padding:24px 30px;margin-top:30px'>
<span style='background:{col};color:#fff;font-weight:900;font-size:30px;padding:6px 16px;border-radius:10px'>{lab}</span>
<div class='jp' style='font-family:"Noto Sans CJK JP";font-weight:900;font-size:54px;color:{NAVY};margin-top:16px'>{jp}</div>
<div style='font-size:30px;font-weight:700;color:{RED}'>{ro}</div><div style='font-size:36px;font-weight:700;color:{NAVY};margin-top:8px;line-height:1.3'>{ar}</div></div>"""
    return f"""<body><div class='pad' style='top:200px'><span class='tag'>{tag}</span>{out}
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:22px 28px;font-size:34px;line-height:1.4;margin-top:34px'>{note}</div></div></body>"""


def timeline(tag, head, steps):
    """FORMAT BARU: alur bernomor vertikal dengan garis + badge waktu. steps: (badge, judul, detail, warna)"""
    out = ""
    for i, (bd, ju, de, col) in enumerate(steps):
        last = i == len(steps) - 1
        line = "" if last else f"<div style='position:absolute;left:35px;top:76px;bottom:-8px;width:6px;background:{NAVY}'></div>"
        out += f"""<div style='position:relative;display:flex;gap:26px;padding-bottom:20px'>{line}
<div style='flex:0 0 76px;height:76px;border-radius:50%;background:{col};color:#fff;font-weight:900;font-size:40px;display:flex;align-items:center;justify-content:center;z-index:1'>{i+1}</div>
<div style='flex:1;min-width:0'><span style='display:inline-block;background:{NAVY};color:#fff;font-weight:800;font-size:28px;padding:4px 14px;border-radius:8px'>{bd}</span>
<div style='font-size:40px;font-weight:900;color:{NAVY};line-height:1.15;margin-top:6px'>{ju}</div>
<div style='font-size:30px;font-weight:600;color:#3A4466;line-height:1.25;margin-top:4px'>{de}</div></div></div>"""
    return f"<body><div class='pad' style='top:90px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:20px;font-size:56px'>{head}</div><div style='margin-top:26px'>{out}</div></div></body>"

POSTS = {
# 22 Des 10:00 — KERJA + TENGGAT (pemenang) dengan FORMAT BARU timeline
"tm01-pindah-kerja-ssw": (
 C.kanji("転職", "tenshoku", "Pindah kerja", "SSW: izin dulu, baru kerja", PH + "p_ic.jpg"),
 [
 text("Udah dapat kerja baru? " + PINK.format("Jangan langsung masuk."), "Kerja di tempat baru sebelum izinnya keluar bisa dianggap kerja ilegal (不法就労, fuhou shuurou).", dark=True, top=330),
 text("Izin SSW kamu " + R.format("nempel ke 1 perusahaan."), "Nama perusahaanmu tertulis di 指定書 (shiteisho), kertas yang ditempel di paspor. Ganti perusahaan = ganti izin dulu."),
 timeline("ALUR PINDAH KERJA SSW", "6 langkah, urut ya", [
  ("HARI 0", "Berhenti kerja (退職)", "Kontrak selesai atau resign", RED),
  ("MAKS 14 HARI", "Lapor ke imigrasi (届出)", "Kontrak lama selesai: online, pos, atau loket", RED),
  ("SETELAH DAPAT KERJA", "Ajukan 在留資格変更", "Pakai dokumen dari perusahaan baru", NAVY),
  ("±1–2 BULAN", "Tunggu izin keluar", "Belum boleh kerja di tempat baru", NAVY),
  ("IZIN KELUAR", "Baru mulai kerja", "指定書 baru dengan nama perusahaan baru", GREEN),
  ("MAKS 14 HARI", "Lapor kontrak baru (届出)", "Sama kayak langkah 2", GREEN),
 ]),
 vocab("KATA PENTING", [("転職", "tenshoku", "Pindah kerja"), ("退職", "taishoku", "Berhenti kerja"), ("指定書", "shiteisho", "Surat izin kerja"), ("届出", "todokede", "Laporan ke imigrasi")]),
 check("SCREENSHOT INI", "Pindah kerja SSW:", ["Lapor imigrasi maks 14 hari", "Izin baru keluar dulu", "Baru mulai kerja", "Pindah bidang = lulus tes bidang baru", "Nganggur lama? Simpan bukti cari kerja"], dark=False),
 cta("Kerja baru udah dapat, izin belum keluar. Boleh mulai kerja?", "Jawab YA atau NGGAK. Kirim ke temen yang lagi SSW."),
 ]),
# 22 Des 20:00 — TABEL SITUASI kantor pos kirim ke Indonesia (akhir tahun)
"ts04-kantor-pos": (
 C.sticker(PH + "p_pagoda.jpg", ["Kirim paket", "ke <r>Indonesia</r>", "dari Jepang?"], "8 kalimat di kantor pos", logo=True),
 [
 tabel("Di kantor pos (郵便局)", [
  ("インドネシアに荷物を送りたいです", "indoneshia ni nimotsu o okuritai desu", "Mau kirim paket ke Indonesia"),
  ("一番安い方法はどれですか", "ichiban yasui houhou wa dore desu ka", "Cara paling murah yang mana?"),
  ("何日ぐらいで届きますか", "nannichi gurai de todokimasu ka", "Kira-kira berapa hari sampai?"),
  ("箱はここで買えますか", "hako wa koko de kaemasu ka", "Kotaknya bisa beli di sini?"),
  ("重さを量ってもらえますか", "omosa o hakatte moraemasu ka", "Bisa tolong ditimbang?"),
  ("伝票の書き方を教えてください", "denpyou no kakikata o oshiete kudasai", "Tolong ajarin cara isi formulir"),
  ("中身は服とお菓子です", "nakami wa fuku to okashi desu", "Isinya baju sama snack"),
  ("追跡できますか", "tsuiseki dekimasu ka", "Bisa dilacak?"),
 ]),
 awas("AWAS DITOLAK", [
  ("✕ JANGAN MASUKIN", "モバイルバッテリー・香水", "mobairu batterii · kousui", "power bank & parfum (gampang terbakar)", RED),
  ("✓ WAJIB", "中身を正しく書く", "nakami o tadashiku kaku", "tulis isi paket jujur & detail", GREEN)],
  "Tulis detail, misal \"baju 3 pcs\", bukan cuma \"gift\". Daftar barang terlarang bisa beda, cek dulu di web Japan Post."),
 cta("Kirim paket ke Indonesia, kamu pilih A. EMS (cepat) atau B. kapal laut (murah)?", "Jawab A/B. Kirim ke temen yang lagi di Jepang."),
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
