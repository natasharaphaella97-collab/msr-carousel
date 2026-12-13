# gen16 (13 Des 2026): MUDIK みなし再入国 (checklist + tenggat + HITUNG, format baru KARTU ED) + CHAT LINE ke pengelola apartemen (lanjutan pemenang chat). Base gen15.
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
SCR = sys.argv[1]
g15 = {}; exec(open("/home/claude/nanihongo/gen15.py").read().split("\nPOSTS = {")[0], g15)
CSS, text, cta, vocab, check = g15['CSS'], g15['text'], g15['cta'], g15['vocab'], g15['check']
R, PINK, timeline = g15['R'], g15['PINK'], g15['timeline']
g12 = {}; exec(open("/home/claude/nanihongo/gen12.py").read().split("\nPOSTS = {")[0], g12)
hitung = g12['hitung']
import covers as C
PH = "/home/claude/nanihongo/photos/"
NAVY = "#1B2340"; RED = "#C8102E"; GREEN = "#1E8E5A"

def kartued(tag, head, note):
    """FORMAT BARU: mock kartu ED re-entry dengan kotak dicentang + panah penjelasan."""
    return f"""<body><div class='pad' style='top:110px'><span class='tag'>{tag}</span>
<div class='h2' style='margin-top:22px;font-size:58px'>{head}</div>
<div style='margin-top:34px;background:#fff;border:4px solid {NAVY};border-radius:22px;padding:30px 34px;box-shadow:10px 10px 0 {NAVY}'>
<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:3px dashed {NAVY};padding-bottom:16px'>
<div class='jp' style='font-family:"Noto Sans CJK JP";font-weight:900;font-size:40px;color:{NAVY}'>再入国出国用EDカード</div>
<div style='font-size:28px;font-weight:800;color:#fff;background:{NAVY};padding:6px 14px;border-radius:8px'>EMBARKATION</div></div>
<div style='font-size:30px;color:#6B7390;font-weight:700;margin-top:18px'>Nama · No. paspor · Tanggal lahir ...</div>
<div style='display:flex;gap:22px;align-items:center;margin-top:26px;background:#FFF3C4;border:4px solid {RED};border-radius:16px;padding:22px'>
<div style='flex:0 0 74px;height:74px;border:5px solid {NAVY};border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:62px;font-weight:900;color:{RED}'>✓</div>
<div><div class='jp' style='font-family:"Noto Sans CJK JP";font-weight:900;font-size:32px;color:{NAVY};line-height:1.3;white-space:normal'>一時的な出国であり、再入国する予定です</div>
<div style='font-size:30px;font-weight:700;color:{RED};margin-top:6px'>= Keluar sementara, nanti masuk lagi</div></div></div>
</div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:24px 28px;font-size:36px;line-height:1.4;margin-top:44px'>{note}</div></div></body>"""

def chat2(tag, label, msgs, note=None):
    """chat LINE, avatar lawan bicara pakai label bebas"""
    out = ""
    for w, jp, ar in msgs:
        if w == 'a':
            out += f"""<div style='display:flex;gap:16px;align-items:flex-start;margin:34px 0'><div style='width:84px;height:84px;border-radius:50%;background:{NAVY};color:#fff;font-weight:800;font-size:28px;display:flex;align-items:center;justify-content:center;flex:0 0 84px;font-family:"Noto Sans CJK JP"'>{label}</div>
<div style='max-width:820px'><div class='jp' style='background:#fff;border-radius:8px 30px 30px 30px;padding:22px 28px;font-size:46px;font-weight:700;color:{NAVY};line-height:1.4;white-space:normal'>{jp}</div><div style='font-size:34px;color:#4A5A86;margin:8px 0 0 10px;font-weight:600'>{ar}</div></div></div>"""
        else:
            out += f"""<div style='display:flex;justify-content:flex-end;margin:34px 0'><div style='max-width:860px'><div class='jp' style='background:#8DE055;border-radius:30px 8px 30px 30px;padding:22px 28px;font-size:46px;font-weight:700;color:#14260A;line-height:1.4;white-space:normal'>{jp}</div><div style='font-size:34px;color:{RED};margin:8px 10px 0 0;font-weight:700;text-align:right'>{ar}</div></div></div>"""
    n = f"<div style='background:{NAVY};color:#fff;border-radius:18px;padding:22px 28px;font-size:34px;line-height:1.4;margin-top:30px'>{note}</div>" if note else ""
    return f"<body style='background:#A7B9D6'><div class='pad' style='top:110px'><span class='tag'>{tag}</span><div style='margin-top:10px'>{out}</div>{n}</div></body>"

POSTS = {
# 23 Des 10:00 — KERJA + TENGGAT (pemenang) + HITUNG + format baru KARTU ED
"ck07-mudik-sainyuukoku": (
 C.kanji("再入国", "sainyuukoku", "Mudik dari Jepang", "Balik telat = izin tinggal hangus", PH + "p_kyoto_ninenzaka_dusk.jpg"),
 [
 text("Mudik bentar ke Indonesia? " + PINK.format("Jangan sampai nggak bisa balik."), "Salah langkah di bandara atau telat balik, izin tinggal (在留資格) kamu bisa hangus. Kerjaan ikut hilang.", dark=True, top=300),
 text("Namanya " + R.format("みなし再入国."), "minashi sainyuukoku. Keluar Jepang sementara TANPA urus izin khusus, asal: paspor & 在留カード masih berlaku, dan kamu balik maks 1 tahun."),
 kartued("DI BANDARA", "Centang kotak ini di kartu ED", "Tunjukin paspor + 在留カード ke petugas, bilang: みなし再入国です (minashi sainyuukoku desu)."),
 hitung("HITUNG SENDIRI", "Batas balik = yang paling cepat:", [("Berangkat 25 Des 2026", "+ 1 tahun", "25 Des 2027"), ("Izin tinggal habis", "tertulis di 在留カード", "15 Mar 2027"), ("Batas balikmu", "pilih yang lebih cepat", "15 Mar 2027")], "Izin habis duluan? Batasnya ikut izin, bukan 1 tahun. Nggak bisa diperpanjang dari Indonesia."),
 timeline("ALUR MUDIK", "5 langkah, urut ya", [
  ("H-30", "Izin cuti ke perusahaan", "Bilang 一時帰国したいです (mau pulang sementara)", NAVY),
  ("H-7", "Cek masa berlaku", "Paspor & 在留カード, masih cukup sampai kamu balik?", NAVY),
  ("DI BANDARA", "Centang kartu ED", "Tunjukin paspor + 在留カード, bilang みなし再入国です", RED),
  ("DI INDONESIA", "Pantau tanggal balik", "Maks 1 tahun & sebelum izin habis", RED),
  ("BALIK JEPANG", "Masuk lewat jalur warga asing", "Tunjukin paspor + 在留カード", GREEN),
 ]),
 vocab("KATA PENTING", [("一時帰国", "ichiji kikoku", "pulang sementara"), ("みなし再入国", "minashi sainyuukoku", "izin balik otomatis, maks 1 tahun"), ("在留期限", "zairyuu kigen", "batas izin tinggal"), ("再入国許可", "sainyuukoku kyoka", "izin balik biasa, kalau > 1 tahun")]),
 check("SCREENSHOT INI", "Mudik dari Jepang:", ["Izin cuti ke perusahaan dulu", "Paspor & 在留カード masih berlaku", "Centang kotak di kartu ED", "Balik maks 1 tahun", "Izin habis duluan? Ikut izin"], dark=False),
 cta("Izin tinggalmu habis 3 bulan lagi. Mudik boleh sampai kapan?", "A. 1 tahun  B. sebelum izin habis. Jawab A/B. Kirim ke temen yang mau mudik."),
 ]),
# 23 Des 20:00 — CHAT LINE ke pengelola apartemen (lanjutan pemenang chat + survival)
"ch03-apartemen-rusak": (
 C.stack(PH + "p_shinjuku_night.jpg", "AC rusak di", "APARTEMEN", "Jepang?", "CHAT INI KE PENGELOLA", tint=True),
 [
 text("Musim dingin, AC mati. " + PINK.format("Jangan diem kedinginan."), "Lapor pakai chat ini. Pengelola biasanya kirim tukang, tapi kamu harus bilang dulu.", dark=True, top=330),
 text("Lapor ke " + R.format("siapa?"), "Asrama perusahaan: bilang ke perusahaan / 担当者 (tantousha) dulu. Apartemen sendiri: 管理会社 (kanri gaisha), nomornya ada di kontrak atau tempelan dekat pintu."),
 chat2("CHAT KE 管理会社", "管理", [
  ('k', "すみません、201号室のアンディです。", "Permisi, saya Andi kamar 201."),
  ('k', "エアコンが動きません。", "AC-nya nggak nyala."),
  ('a', "いつからですか？", "Sejak kapan?"),
  ('k', "昨日の夜からです。", "Sejak semalam."),
 ]),
 chat2("LANJUTANNYA", "管理", [
  ('a', "明日の午後、業者が行けます。", "Besok siang tukang bisa datang."),
  ('k', "はい、お願いします。何時ごろですか？", "Iya, tolong. Kira-kira jam berapa?"),
  ('a', "2時ごろです。", "Sekitar jam 2."),
  ('k', "わかりました。よろしくお願いします。", "Oke, mohon bantuannya."),
 ], "Kirim juga foto kerusakannya. Lebih cepat dimengerti."),
 vocab("4 KALIMAT KUNCI", [("〇〇が動きません", "... ga ugokimasen", "... nggak jalan / nggak nyala"), ("水が漏れています", "mizu ga morete imasu", "Ada air bocor"), ("鍵をなくしました", "kagi o nakushimashita", "Kunciku hilang"), ("いつ来ていただけますか", "itsu kite itadakemasu ka", "Kapan bisa datang?")]),
 check("SCREENSHOT INI", "Lapor kerusakan:", ["Sebut nomor kamar + nama", "Bilang apa yang rusak", "Jawab sejak kapan", "Kirim foto kerusakan", "Tanya jam tukang datang"], dark=False),
 cta("Kamu tinggal di mana?", "A. asrama perusahaan  B. apartemen sendiri. Jawab A/B. Kirim ke temen yang lagi di Jepang."),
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
