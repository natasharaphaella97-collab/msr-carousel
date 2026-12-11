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

POSTS = {
# 13 Des 20:00 — TABEL SITUASI (ganti toilet; cheat sheet traveler umum lemah: kereta 0, nanya arah 24)
"ts01-paket": (
 C.sticker(PH + "p_qr.jpg", ["Paket nggak sampai", "pas kamu kerja?", "Ini <r>8 kalimat</r>-nya"], "不在票 → minta kirim ulang", tint=True),
 [
 tabel("Ambil paket & minta kirim ulang", [
  ("不在票が入っていました", "fuzaihyou ga haitte imashita", "Ada surat 'paket nggak diterima'"),
  ("再配達をお願いしたいです", "saihaitatsu o onegai shitai desu", "Mau minta kirim ulang"),
  ("伝票番号は〇〇です", "denpyou bangou wa ... desu", "Nomor resinya ..."),
  ("今日の夜に届けてもらえますか", "kyou no yoru ni todokete moraemasu ka", "Bisa diantar malam ini?"),
  ("何時ごろになりますか", "nanji goro ni narimasu ka", "Kira-kira jam berapa?"),
  ("置き配でお願いします", "okihai de onegai shimasu", "Taruh di depan pintu aja"),
  ("宅配ボックスに入れてください", "takuhai bokkusu ni irete kudasai", "Masukin ke loker paket"),
  ("営業所に取りに行きます", "eigyousho ni tori ni ikimasu", "Aku ambil sendiri ke kantor kurir"),
 ]),
 awas("AWAS SALAH", [
  ("✕ KASAR", "持ってきて！", "motte kite!", "= Bawain! (nyuruh, kayak ke temen)", RED),
  ("✓ AMAN", "届けてもらえますか", "todokete moraemasu ka", "= Bisa tolong diantar?", GREEN)],
  "Males nelpon? Scan QR di 不在票, isi jadwal kirim ulang. Simpan kertasnya, nomor resi ada di situ."),
 cta("Paket datang pas kamu kerja: A. <span class='jp'>置き配</span> atau B. ambil sendiri?", "Jawab A/B. Kirim ke temen yang lagi di Jepang."),
 ]),
# 16 Des 20:00 — TABEL SITUASI (ganti nolak levels: 15 & 16 Des 20:00 dua-duanya 'ada levelnya')
"ts02-sampah": (
 C.kanji("分別", "bunbetsu", "Pilah sampah", "8 kalimat biar nggak ditegur", PH + "p_kyoto_ninenzaka_dusk.jpg"),
 [
 tabel("Buang sampah di Jepang", [
  ("ゴミの出し方を教えてください", "gomi no dashikata o oshiete kudasai", "Tolong ajarin cara buang sampah"),
  ("燃えるゴミは何曜日ですか", "moeru gomi wa nan'youbi desu ka", "Sampah bakar hari apa?"),
  ("これは何ゴミですか", "kore wa nani gomi desu ka", "Ini masuk sampah apa?"),
  ("ゴミ袋はどこで買えますか", "gomi bukuro wa doko de kaemasu ka", "Kantong sampah beli di mana?"),
  ("ペットボトルはどこに出しますか", "petto botoru wa doko ni dashimasu ka", "Botol plastik dibuang di mana?"),
  ("何時までに出せばいいですか", "nanji made ni daseba ii desu ka", "Paling lambat jam berapa?"),
  ("粗大ゴミはどうすればいいですか", "sodai gomi wa dou sureba ii desu ka", "Sampah besar (kasur, kursi) gimana?"),
  ("分別を間違えてしまいました", "bunbetsu o machigaete shimaimashita", "Maaf, aku salah pilah"),
 ]),
 awas("AWAS SALAH KANTONG", [
  ("SAMPAH BAKAR", "燃えるゴミ", "moeru gomi", "sisa makanan, kertas, tisu", RED),
  ("BUKAN DIBAKAR", "燃えないゴミ", "moenai gomi", "kaca, logam kecil, keramik", NAVY)],
  "Salah pilah → kantong bisa ditempel stiker & nggak diangkut. Aturan tiap kota beda, minta ゴミカレンダー (kalender sampah) di 市役所."),
 cta("Botol PET masuk <span class='jp'>燃えるゴミ</span>?", "Jawab YA atau NGGAK. Kirim ke temen yang lagi di Jepang."),
 ]),
# 21 Des 10:00 — TABEL SITUASI kerja: buka rekening bank
"ts03-rekening": (
 C.stack(PH + "p_card.jpg", "BUKA", "REKENING", "DI JEPANG?", tag="8 kalimat siap pakai di bank", logo=True),
 [
 tabel("Buka rekening di bank Jepang", [
  ("口座を作りたいです", "kouza o tsukuritai desu", "Aku mau buka rekening"),
  ("在留カードでいいですか", "zairyuu kaado de ii desu ka", "Pakai kartu izin tinggal bisa?"),
  ("印鑑がなくてもいいですか", "inkan ga nakute mo ii desu ka", "Nggak punya stempel, boleh?"),
  ("会社の書類を持ってきました", "kaisha no shorui o motte kimashita", "Aku bawa dokumen dari kantor"),
  ("給料の振込に使います", "kyuuryou no furikomi ni tsukaimasu", "Buat terima transfer gaji"),
  ("キャッシュカードはいつ届きますか", "kyasshu kaado wa itsu todokimasu ka", "Kartu ATM sampai kapan?"),
  ("海外に送金できますか", "kaigai ni soukin dekimasu ka", "Bisa kirim uang ke luar negeri?"),
  ("もう一度ゆっくりお願いします", "mou ichido yukkuri onegai shimasu", "Tolong ulangi pelan-pelan"),
 ]),
 awas("AWAS, INI MELANGGAR HUKUM", [
  ("✕ JANGAN", "口座の売買", "kouza no baibai", "jual / sewain rekening & kartu ATM ke orang lain", RED),
  ("✓ AMAN", "口座解約", "kouza kaiyaku", "tutup rekening sebelum pulang ke Indonesia", GREEN)],
  "Polisi Jepang (Tokyo MPD): jual-beli rekening itu tindak pidana, walau rekeningnya punyamu sendiri."),
 cta("Rekening pertamamu di Jepang: A. bank atau B. kantor pos (<span class='jp'>ゆうちょ</span>)?", "Jawab A/B. Kirim ke temen yang lagi di LPK."),
 ]),
# 21 Des 20:00 — CHAT sosial + HALAL (2 pemenang digabung). Struktur aldypratama: hook → hook ke-2 → konteks → chat → kalimat → ringkasan → 1 CTA
"ch02-tawar-makan": (
 C.sticker(PH + "p_tokyo_izakaya.jpg", ["Ditawarin makan", "orang Jepang,", "ada <r>babinya</r>?"], "Tolak sopan, tetap akrab", tint=True),
 [
 text("Cuma bilang " + PINK.format("NO PORK") + " bisa kedengeran ketus.", "Diem dan makan dikit? Lebih bahaya. Ada cara nolak yang sopan, jelas, dan bikin mereka respek.", dark=True, top=330),
 text("Orang Jepang nawarin makanan " + R.format("karena baik."), "Banyak yang belum tahu soal halal. Jadi kuncinya 3: bilang makasih, tanya isinya, jelasin alasanmu."),
 chat("CONTOH DI KANTOR", [
  ('a', "これ、食べてみて！おいしいよ", "Coba ini deh, enak lho!"),
  ('k', "ありがとうございます！豚肉が入っていますか？", "Makasih! Ini ada babinya?"),
  ('a', "うん、角煮だよ", "Iya, babi rebus (kakuni)."),
  ('k', "すみません、宗教上の理由で食べられないんです", "Maaf, karena agama aku nggak bisa makan."),
 ], "Tutup pakai お気持ちだけいただきます = niatnya aku terima ya, makasih."),
 vocab("4 KALIMAT KUNCI", [("豚肉が入っていますか？", "butaniku ga haitte imasu ka", "Ada babinya?"), ("お酒は入っていますか？", "osake wa haitte imasu ka", "Ada alkoholnya?"), ("宗教上の理由で", "shuukyoujou no riyuu de", "karena alasan agama"), ("お気持ちだけいただきます", "okimochi dake itadakimasu", "Niatnya aku terima")]),
 check("SCREENSHOT INI", "Ditawarin makanan:", ["1. Bilang makasih dulu", "2. Tanya isinya (babi / alkohol)", "3. Jelasin: 宗教上の理由で", "4. Tutup: お気持ちだけいただきます"], dark=False),
 cta("Pernah ditawarin makanan yang ada babinya?", "Jawab PERNAH atau BELUM."),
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
