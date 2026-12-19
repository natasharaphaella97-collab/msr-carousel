# gen22 (19 Des 2026): pindah apartemen 14 hari (FORMAT BARU: MOCK KALENDER tenggat + timeline + checklist) + TABEL SITUASI beli SIM card/HP. Base gen21.
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
SCR = sys.argv[1]
g21 = {}; sys.argv = [sys.argv[0], SCR]; exec(open("/home/claude/nanihongo/gen21.py").read().split("\nPOSTS = {")[0], g21)
CSS, text, cta, vocab, check = g21['CSS'], g21['text'], g21['cta'], g21['vocab'], g21['check']
C, PH, PINK = g21['C'], g21['PH'], g21['PINK']
duakotak, tabel, awas = g21['duakotak'], g21['tabel'], g21['awas']
timeline = g21['g20']['timeline']
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"; YEL = "#FFE58A"
J = 'font-family:"Noto Sans CJK JP",Poppins'

def kalender(tag, head, start, end, note, first_wd=2, days=31):
    """FORMAT BARU: mock kalender 1 bulan, hari start (pindah) & end (batas) dilingkari, rentang diarsir."""
    wd = "".join(f"<div style='{J};font-size:32px;font-weight:800;color:{RED if i>=5 else NAVY};text-align:center'>{d}</div>" for i, d in enumerate("月火水木金土日"))
    cells = "<div></div>" * first_wd
    for d in range(1, days + 1):
        if d == start: st = f"background:{NAVY};color:#fff;border-radius:50%"
        elif d == end: st = f"background:{RED};color:#fff;border-radius:50%;box-shadow:0 0 0 8px #FFC7CD"
        elif start < d < end: st = f"background:{YEL};color:{NAVY};border-radius:14px"
        else: st = "color:#8A90A6"
        cells += f"<div style='height:96px;display:flex;align-items:center;justify-content:center;font-size:42px;font-weight:900;{st}'>{d}</div>"
    leg = (f"<div style='display:flex;gap:26px;margin-top:30px;font-size:32px;font-weight:800;color:{NAVY};flex-wrap:wrap'>"
           f"<span><span style='display:inline-block;width:34px;height:34px;border-radius:50%;background:{NAVY};vertical-align:middle'></span> Hari pindah</span>"
           f"<span><span style='display:inline-block;width:34px;height:34px;border-radius:8px;background:{YEL};vertical-align:middle'></span> 14 hari</span>"
           f"<span><span style='display:inline-block;width:34px;height:34px;border-radius:50%;background:{RED};vertical-align:middle'></span> Batas lapor</span></div>")
    return f"""<body><div class='pad' style='top:90px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:20px;font-size:58px'>{head}</div>
<div style='margin-top:30px;background:#fff;border:5px solid {NAVY};border-radius:26px;padding:24px 26px 20px;box-shadow:10px 10px 0 {NAVY}'>
<div style='display:grid;grid-template-columns:repeat(7,1fr);gap:8px;border-bottom:3px dashed {NAVY};padding-bottom:12px;margin-bottom:10px'>{wd}</div>
<div style='display:grid;grid-template-columns:repeat(7,1fr);gap:8px'>{cells}</div></div>{leg}
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:22px 28px;font-size:34px;line-height:1.4;margin-top:30px'>{note}</div></div></body>"""

POSTS = {
# 29 Des 10:00 — URUSAN BERTENGGAT (pemenang terbesar) + FORMAT BARU mock kalender. Sumber: ISA 住居地変更届出 (14 hari, di kantor kota, bawa 在留カード), Ota-ku 転入届 外国籍 (14 hari, s/d ¥200.000 denda), 日本郵便 転居届 (diteruskan 1 tahun).
"pd01-pindah-apartemen": (
 C.sticker(PH + "unsplash_1769251846390-772c3a74b0da.jpg", ["Pindah apartemen", "di Jepang?", "Ada batas <r>14 hari</r>"], "Telat bisa didenda", logo=True).replace("top:380px", "top:260px"),
 [
 text("Udah pindah, barang udah beres. " + PINK.format("Tapi alamat di kartumu masih yang lama?"), "Telat lapor alamat baru bisa kena denda sampai ¥200.000.", dark=True, top=330),
 kalender("CONTOH", "Hari pindah = hari 0. Hari ke-14 = batas.", 3, 17,
  "Lapor di kantor kota (市役所 / 区役所) tempat tinggal baru, bawa 在留カード. Gratis."),
 timeline("5 URUSAN PINDAH", "Urut dari yang paling wajib", [
  ("SEBELUM PINDAH", "転出届 di kantor kota lama", "Kalau pindah ke kota lain. Dapat 転出証明書", NAVY),
  ("SEBELUM PINDAH", "転居届 di kantor pos", "Surat ke alamat lama diterusin 1 tahun, gratis", NAVY),
  ("MAKS 14 HARI", "転入届 di kantor kota baru", "Bawa 在留カード. Alamat baru ditulis di belakang kartu", RED),
  ("HARI ITU JUGA", "Update マイナンバーカード", "Bawa kartunya + ingat PIN 4 angka", RED),
  ("MINGGU ITU", "Kabari kantor, bank, HP", "SSW: kabari juga 登録支援機関", GREEN)]),
 duakotak("KALAU TELAT", [
  ("LEWAT 14 HARI", RED, "Denda sampai ¥200.000", "Tetap bisa lapor, tapi bisa kena denda. Jangan ditunda."),
  ("LEWAT 90 HARI", NAVY, "Izin tinggal bisa dicabut", "Kalau nggak lapor alamat tanpa alasan jelas."),
  ]),
 vocab("KATA PENTING", [("転出届", "tenshutsu todoke", "lapor keluar dari kota lama"), ("転入届", "tennyuu todoke", "lapor masuk ke kota baru"), ("転居届", "tenkyo todoke", "lapor pindah (kota sama / kantor pos)"), ("住民票", "juuminhyou", "surat keterangan alamat")]),
 check("SCREENSHOT INI", "Checklist pindah:", ["転出届 (kalau beda kota)", "転居届 kantor pos", "転入届 maks 14 hari", "Alamat baru di 在留カード", "Kabari kantor, bank, HP"], dark=False),
 cta("Kamu pernah pindah apartemen di Jepang?", "Jawab YA / BELUM. Kirim ke temen yang mau pindah."),
 ]),
# 29 Des 20:00 — TABEL SITUASI: beli SIM card / kontrak HP
"ts07-sim-card": (
 C.stack(PH + "unsplash_1562774555-079298a31cbe.jpg", "BIKIN NOMOR", "HP", "DI JEPANG?", tag="8 kalimat biar nggak kena biaya aneh", tint=True),
 [
 tabel("Beli SIM card / kontrak HP", [
  ("SIMカードを契約したいです", "shimu kaado o keiyaku shitai desu", "Aku mau langganan kartu SIM"),
  ("在留カードで契約できますか", "zairyuu kaado de keiyaku dekimasu ka", "Bisa daftar pakai kartu izin tinggal?"),
  ("一番安いプランはどれですか", "ichiban yasui puran wa dore desu ka", "Paket paling murah yang mana?"),
  ("月にいくらかかりますか", "tsuki ni ikura kakarimasu ka", "Sebulan habis berapa?"),
  ("データは何ギガですか", "deeta wa nan giga desu ka", "Kuotanya berapa GB?"),
  ("解約金はかかりますか", "kaiyakukin wa kakarimasu ka", "Ada biaya kalau berhenti?"),
  ("口座振替で払えますか", "kouza furikae de haraemasu ka", "Bisa bayar autodebet rekening?"),
  ("今の番号のまま使えますか", "ima no bangou no mama tsukaemasu ka", "Nomor lama bisa tetap dipakai?"),
 ]),
 awas("AWAS KEPANCING", [
  ("✕ NGANGGUK TERUS", "はい、はい…", "hai, hai…", "= Iya iya… (opsi berbayar ikut kepasang)", RED),
  ("✓ TOLAK SOPAN", "オプションは要りません", "opushon wa irimasen", "= Aku nggak butuh opsi tambahan", GREEN)],
  "Bawa 在留カード + kartu bank / buku tabungan. Minta rincian total biaya bulan pertama sebelum tanda tangan."),
 cta("HP kamu di Jepang: A. SIM murah (格安SIM) atau B. provider besar?", "Jawab A/B. Kirim ke temen yang baru sampai Jepang."),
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
