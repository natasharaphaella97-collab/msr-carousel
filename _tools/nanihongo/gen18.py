# gen18 (15 Des 2026): perpanjang izin tinggal (biaya naik 1 Okt 2026, format baru MOCK KARTU + TABEL BIAYA) + SMS penipuan paket (MOCK SMS). Base gen17.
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

g14 = {}; exec(open("/home/claude/nanihongo/gen14.py").read().split("\nPOSTS = {")[0], g14)
tabel, awas = g14['tabel'], g14['awas']

def notif(tag, head, note):
    """FORMAT BARU: mock layar HP dengan notifikasi 緊急地震速報 + arti tiap baris."""
    return f"""<body><div class='pad' style='top:100px'><span class='tag'>{tag}</span>
<div class='h2' style='margin-top:22px;font-size:58px'>{head}</div>
<div style='margin:34px auto 0;width:820px;background:#111827;border-radius:56px;padding:40px 34px 46px;border:8px solid #2A3350'>
<div style='color:#fff;font-size:30px;font-weight:700;text-align:center;opacity:.8'>12:34</div>
<div style='margin-top:24px;background:#F4F4F6;border-radius:30px;padding:26px 28px'>
<div style='display:flex;align-items:center;gap:14px'><span style='background:{RED};color:#fff;font-weight:900;font-size:30px;padding:4px 14px;border-radius:8px'>⚠ 緊急速報</span><span style='font-size:28px;color:#555;font-weight:700'>sekarang</span></div>
<div class='jp' style='font-family:"Noto Sans CJK JP";font-weight:900;font-size:50px;color:{NAVY};margin-top:16px'>緊急地震速報</div>
<div style='font-size:30px;color:{RED};font-weight:700'>kinkyuu jishin sokuhou = peringatan dini gempa</div>
<div class='jp' style='font-family:"Noto Sans CJK JP";font-weight:800;font-size:40px;color:{NAVY};margin-top:14px;white-space:normal;line-height:1.3'>強い揺れに備えてください</div>
<div style='font-size:30px;color:{RED};font-weight:700'>= Siap-siap, guncangan kuat</div></div></div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:22px 28px;font-size:34px;line-height:1.4;margin-top:34px'>{note}</div></div></body>"""


def kartu(tag, head, note):
    """FORMAT BARU: mock kartu izin tinggal (skema, bukan tiruan asli), tanggal habis disorot."""
    J = 'font-family:"Noto Sans CJK JP"'
    row = lambda a, b: f"<div style='display:flex;gap:20px;align-items:center;margin-top:20px'><div style='flex:0 0 190px;font-size:30px;font-weight:700;color:#5B6480;{J}'>{a}</div><div style='flex:1;font-size:34px;font-weight:700;color:{NAVY}'>{b}</div></div>"
    return f"""<body><div class='pad' style='top:100px'><span class='tag'>{tag}</span>
<div class='h2' style='margin-top:22px;font-size:60px'>{head}</div>
<div style='margin-top:36px;background:#fff;border:4px solid {NAVY};border-radius:30px;padding:30px 34px 36px;box-shadow:10px 10px 0 {NAVY}'>
<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid {NAVY};padding-bottom:16px'><div style='{J};font-weight:900;font-size:46px;color:{NAVY}'>在留カード</div><div style='font-size:28px;font-weight:800;color:#fff;background:{NAVY};padding:6px 14px;border-radius:8px'>CONTOH</div></div>
{row("氏名", "ANDI (nama)")}{row("在留資格", "特定技能1号 (jenis izin)")}
<div style='margin-top:26px;background:#FFF3C4;border:5px solid {RED};border-radius:18px;padding:20px 26px'>
<div style='{J};font-weight:800;font-size:32px;color:{NAVY}'>在留期間（満了日）</div>
<div style='{J};font-weight:900;font-size:56px;color:{RED};line-height:1.3'>2027年04月20日</div>
<div style='font-size:32px;font-weight:700;color:{NAVY}'>= izin tinggal habis 20 April 2027</div></div></div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:24px 28px;font-size:36px;line-height:1.4;margin-top:44px'>{note}</div></div></body>"""

def biaya(tag, head, rows, note):
    """FORMAT BARU: tabel biaya loket vs online."""
    r = "".join(f"<div style='display:flex;background:{'#fff' if i%2==0 else '#ECE5D6'};border-top:2px solid {NAVY};align-items:center'><div style='flex:1;padding:26px 24px;font-size:40px;font-weight:800;color:{NAVY}'>{a}</div><div style='flex:0 0 290px;font-size:46px;font-weight:900;color:{RED}'>{b}</div><div style='flex:0 0 270px;font-size:46px;font-weight:900;color:{GREEN}'>{c}</div></div>" for i,(a,b,c) in enumerate(rows))
    return f"""<body><div class='pad' style='top:120px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:22px;font-size:60px'>{head}</div>
<div style='margin-top:34px;border:3px solid {NAVY};border-radius:20px;overflow:hidden'><div style='display:flex;background:{NAVY};color:#fff;font-size:34px;font-weight:800'><div style='flex:1;padding:18px 24px'>Izin baru</div><div style='flex:0 0 290px;padding:18px 0'>Loket</div><div style='flex:0 0 270px;padding:18px 0'>Online</div></div>{r}</div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:24px 28px;font-size:36px;line-height:1.4;margin-top:40px'>{note}</div></div></body>"""

def sms(tag, head, note):
    """MOCK SMS penipuan paket + arti."""
    J = 'font-family:"Noto Sans CJK JP"'
    return f"""<body><div class='pad' style='top:100px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:22px;font-size:60px'>{head}</div>
<div style='margin:34px auto 0;width:840px;background:#111827;border-radius:56px;padding:34px 34px 44px;border:8px solid #2A3350'>
<div style='color:#fff;font-size:32px;font-weight:700;text-align:center'>090-XXXX-XXXX</div>
<div style='margin-top:24px;background:#E9E9EE;border-radius:10px 34px 34px 34px;padding:28px 32px;{J};font-size:42px;font-weight:700;color:{NAVY};line-height:1.45'>お荷物のお届けにあがりましたが<br>不在の為持ち帰りました。<br>下記よりご確認ください。<br><span style='color:#1667D9;text-decoration:underline'>http://〇〇〇〇</span></div>
<div style='margin-top:22px;color:#fff;font-size:34px;font-weight:600;line-height:1.4'>= Paket udah diantar tapi kamu nggak ada, jadi dibawa balik. Cek di link ini.</div></div>
<div style='background:{RED};color:#fff;border-radius:18px;padding:24px 28px;font-size:36px;font-weight:700;line-height:1.4;margin-top:36px'>{note}</div></div></body>"""

POSTS = {
# 25 Des 10:00 — KERJA + TENGGAT + ANGKA (pemenang). Sumber: ISA moj.go.jp 001469200.pdf (biaya mulai 1 Okt 2026)
"ck08-izin-tinggal": (
 C.sticker(PH + "unsplash_1787030186330-c52b3dd16392.jpg", ["Perpanjang izin tinggal", "Jepang: ¥6.000 → <r>¥33.000</r>"], "Urus mulai 3 bulan sebelum habis", tint=True).replace("top:380px", "top:130px").replace("rgba(27,35,64,.66)", "rgba(27,35,64,.5)"),
 [
 text("Biaya perpanjang izin tinggal Jepang naik " + PINK.format("5 kali lipat lebih."), "Dulu ¥6.000. Sejak 1 Oktober 2026 jadi ¥33.000 buat izin 1 tahun. Kaget di loket itu nggak enak, jadi siapin dari sekarang.", dark=True, top=330),
 kartu("CEK KARTUMU", "Lihat tanggal yang ini:", "Bisa diurus mulai 3 bulan sebelumnya. Contoh ini: mulai 20 Januari 2027."),
 biaya("BIAYA BARU", "Loket vs online, beda jauh", [("6 bulan", "¥18.000", "¥15.000"), ("1 tahun", "¥33.000", "¥27.000"), ("3 tahun", "¥64.000", "¥56.000"), ("5 tahun", "¥75.000", "¥65.000")], "Dibayar setelah disetujui. Online lebih murah, cuma ada tambahan biaya transaksi kecil."),
 timeline("CONTOH: HABIS 20 APRIL", "Urutannya gini", [
  ("DESEMBER–JANUARI", "Minta dokumen ke perusahaan", "Sekalian tanya: biayanya siapa yang bayar?", NAVY),
  ("MULAI 20 JANUARI", "Ajukan perpanjangan", "Di loket imigrasi atau online", RED),
  ("±2 MINGGU–1 BULAN", "Tunggu hasil", "Bisa lebih lama kalau lagi rame", NAVY),
  ("SETELAH DISETUJUI", "Bayar & ambil kartu baru", "Loket: pakai 収入印紙 (shuunyuu inshi), meterai", NAVY),
  ("20 APRIL = BATAS", "Pengajuan harus udah masuk", "Hasil belum keluar? Boleh tinggal maks 2 bulan lagi", RED),
 ]),
 vocab("BILANG INI KE KANTOR", [("在留期間の更新をしたいです", "zairyuu kikan no koushin o shitai desu", "Mau perpanjang izin tinggal"), ("必要な書類は何ですか", "hitsuyou na shorui wa nan desu ka", "Dokumen apa yang perlu?"), ("手数料は会社負担ですか", "tesuuryou wa kaisha futan desu ka", "Biayanya ditanggung kantor?"), ("満了日", "manryoubi", "Tanggal izin habis")]),
 check("SCREENSHOT INI", "Sebelum izin habis:", ["Cek 満了日 di 在留カード", "H-3 bulan: mulai ajukan", "Siapin ¥33.000 (izin 1 tahun)", "Online lebih murah: ¥27.000", "Jangan lewat tanggal habis"], dark=False),
 cta("Perpanjang izin tinggal, kamu pilih A. loket atau B. online?", "Jawab A/B. Kirim ke temen yang izinnya mau habis."),
 ]),
# 25 Des 20:00 — SURVIVAL: SMS penipuan paket. Sumber: kokusen.go.jp n-20201126_2, docomo, IPA
"sv02-sms-penipuan": (
 C.kanji("詐欺", "sagi", "Penipuan SMS", "Paket nggak sampai? Jangan klik", PH + "unsplash_1592890288564-76628a30a657.jpg"),
 [
 text("Satu link di SMS paket, " + PINK.format("tagihan HP ±¥110.000."), "Kasus nyata yang dicatat pusat konsumen Jepang. Korban isi ID & password di link-nya, lalu dipakai orang lain buat belanja.", dark=True, top=330),
 text("Kenapa banyak yang kena? " + R.format("Karena kamu emang lagi nunggu paket."), "SMS-nya mirip surat <span style='white-space:nowrap'>不在票</span> (fuzaihyou) yang asli. Padahal Yamato & Sagawa nggak ngabarin paket lewat SMS."),
 sms("CONTOH SMS PALSU", "Kalau masuk yang begini:", "Jangan klik link-nya. Langsung hapus."),
 awas("ASLI ATAU PALSU?", [
  ("✕ PALSU", "SMS + link", "nomor HP acak", "Nyuruh buru-buru klik, install app, atau isi password", RED),
  ("✓ ASLI", "不在票", "fuzaihyou", "Kertas di kotak surat, ada nama kurir & nomor resi", GREEN)],
  "Ragu? Cek nomor resi di app / web resmi kurirnya, jangan dari link SMS."),
 vocab("KATA & KALIMAT PENTING", [("至急", "shikyuu", "Segera! (bikin panik)"), ("ご確認ください", "gokakunin kudasai", "Silakan dicek"), ("これは詐欺ですか", "kore wa sagi desu ka", "Ini penipuan?"), ("リンクを押してしまいました", "rinku o oshite shimaimashita", "Aku terlanjur klik link")]),
 check("SCREENSHOT INI", "Terlanjur klik?", ["Nyalain mode pesawat", "Hapus app yang ke-install", "Ganti semua password", "Cek tagihan HP & bank", "Telepon 188 (konsumen)", "Atau #9110 (polisi)"], dark=False),
 cta("Masuk SMS paket + link. Kamu A. klik atau B. cek app resmi?", "Jawab A/B. Kirim ke temen yang lagi di Jepang."),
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
