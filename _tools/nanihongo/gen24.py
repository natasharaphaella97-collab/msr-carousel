# gen24 (21 Des 2026): BERITA PANAS #1 salju pertama Tokyo (cover panas() di covers.py, saljubar() batang cm, tempat() 4 titik licin)
# + TABEL SITUASI wawancara kerja (isian() template jikoshoukai kosong). Base gen23.
import asyncio, os, sys
from PIL import Image
sys.path.insert(0, "/home/claude/nanihongo")
SCR = sys.argv[1]
g23 = {}; sys.argv = [sys.argv[0], SCR]; exec(open("/home/claude/nanihongo/gen23.py").read().split("\nPOSTS = {")[0], g23)
CSS, text, cta, check, awas = g23['CSS'], g23['text'], g23['cta'], g23['check'], g23['awas']
C, PH, PINK = g23['C'], g23['PH'], g23['PINK']
g14 = {}; exec(open("/home/claude/nanihongo/gen14.py").read().split("\nPOSTS = {")[0], g14)
tabel = g14['tabel']
NAVY = "#1B2340"; RED = "#C8102E"; YEL = "#FFE58A"; JF = 'font-family:"Noto Sans CJK JP",Poppins'

def saljubar(tag, big, sub, rows, note):
    """rows: (nama, jp, cm) -> batang tinggi salju; angka besar di atas."""
    m = max(r[2] for r in rows); out = ""
    for n, jp, cm in rows:
        col = RED if cm == 0 else NAVY
        out += f"""<div style='display:flex;align-items:center;margin-top:20px'><div style='flex:0 0 330px'><div style='font-size:34px;font-weight:800;color:{col};line-height:1.15'>{n}</div><div style='{JF};font-size:28px;font-weight:700;color:#5A6484'>{jp}</div></div>
<div style='flex:0 0 auto;height:58px;width:{max(8,int(cm/m*300))}px;background:{col};border-radius:0 14px 14px 0'></div><div style='font-size:44px;font-weight:900;color:{col};margin-left:18px;white-space:nowrap'>{cm} cm</div></div>"""
    return f"""<body><div class='pad' style='top:90px'><span class='tag'>{tag}</span>
<div style='font-weight:900;font-size:150px;line-height:1;color:{RED};letter-spacing:-5px;margin-top:26px'>{big}</div>
<div style='font-weight:800;font-size:42px;color:{NAVY};line-height:1.25;margin-top:8px'>{sub}</div>
<div style='background:#fff;border:4px solid {NAVY};border-radius:22px;padding:16px 28px 34px;margin-top:34px;box-shadow:8px 8px 0 {NAVY}'><div style='font-size:32px;font-weight:800;color:{NAVY};margin-top:12px'>Tebal salju, 21 Des jam 5 pagi</div>{out}</div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:22px 28px;font-size:36px;font-weight:600;line-height:1.35;margin-top:38px'>{note}</div></div></body>"""

def tempat(tag, head, items):
    """4 kartu lokasi: (ikon, jp, romaji, arti, kenapa)"""
    out = ""
    for ic, jp, ro, ar, why in items:
        out += f"""<div style='display:flex;gap:26px;align-items:center;background:#fff;border:4px solid {NAVY};border-radius:22px;padding:18px 26px;margin-top:22px'>
<div style='flex:0 0 110px;height:110px;border-radius:24px;background:{RED};display:flex;align-items:center;justify-content:center;font-size:62px'>{ic}</div>
<div><div style='{JF};font-weight:900;font-size:42px;color:{NAVY};line-height:1.2'>{jp} <span style='font-size:30px;color:{RED};font-family:Poppins;font-weight:700'>{ro}</span></div>
<div style='font-size:36px;font-weight:800;color:{NAVY};line-height:1.25'>{ar}</div><div style='font-size:30px;font-weight:600;color:#4A5474;line-height:1.3'>{why}</div></div></div>"""
    return f"""<body><div class='pad' style='top:100px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:20px;font-size:60px'>{head}</div>{out}</div></body>"""

def isian(tag, head, lines, note):
    """Template jikoshoukai: baris Jepang dengan kotak kosong kuning buat diisi sendiri."""
    out = ""
    for jp, ro, ar in lines:
        out += f"""<div style='padding:11px 0;border-bottom:3px dashed #B9C1D6'><div style='{JF};font-weight:900;font-size:40px;color:{NAVY};line-height:1.3'>{jp.replace('[', "<span style='background:#FFE58A;padding:0 12px;border-radius:8px'>").replace(']', '</span>')}</div>
<div style='font-size:29px;font-weight:700;color:{RED};line-height:1.3'>{ro}</div><div style='font-size:32px;font-weight:700;color:#4A5474;line-height:1.3'>{ar}</div></div>"""
    return f"""<body><div class='pad' style='top:60px'><span class='tag'>{tag}</span><div class='h2' style='margin-top:18px;font-size:58px'>{head}</div>
<div style='background:#fff;border:4px solid {NAVY};border-radius:22px;padding:8px 32px 10px;margin-top:26px;box-shadow:8px 8px 0 {NAVY}'>{out}</div>
<div style='background:{NAVY};color:#fff;border-radius:18px;padding:20px 28px;font-size:34px;font-weight:600;line-height:1.35;margin-top:36px'>{note}</div></div></body>"""

POSTS = {
# 21 Des 20:00 - BERITA PANAS: salju pertama Tokyo 20 Des 2026 (tenki.jp/JMA, NHK, FNN)
"bn01-salju-tokyo": (
 C.panas(PH + "unsplash_1707480085924-3bdaf9558d07.jpg", "BARU · 20 DES 2026", "Tokyo udah", "SALJU", "Berangkat kerja? Awas kepeleset", pos="42% 50%"),
 [
 text("Di Tokyo saljunya tipis.<br>Yang bikin jatuh itu " + PINK.format("es di jalan."), "Artinya buat kamu yang jalan kaki atau gowes ke tempat kerja: aspal yang kelihatan cuma basah bisa jadi udah beku. Orang Jepang nyebutnya 路面凍結 (romen touketsu).", dark=True, top=300),
 saljubar("YANG TERJADI", "14 hari", "lebih cepat dari biasanya. Salju pertama Tokyo turun 20 Des, ±17:30.", [
  ("Nikko atas", "奥日光", 28), ("Kusatsu", "草津", 27), ("Utsunomiya", "宇都宮", 3), ("Kumagaya", "熊谷", 1), ("Tokyo pusat", "東京都心", 0)],
  "Tokyo 0 cm bukan berarti aman. Nggak numpuk pun, jalan tetap bisa beku."),
 tempat("AWAS LICIN", "4 tempat yang gampang bikin kepeleset", [
  ("🚶", "横断歩道", "oudan hodou", "Zebra cross", "Garis putihnya gampang dilapisi es tipis"),
  ("🌉", "歩道橋", "hodoukyou", "Jembatan penyeberangan", "Lebih cepat beku dari jalan biasa"),
  ("🚌", "バス乗り場", "basu noriba", "Tempat naik bus & taksi", "Saljunya keinjek terus sampai padat"),
  ("🚇", "地下鉄の出入口", "chikatetsu no deiriguchi", "Pintu masuk stasiun bawah tanah", "Salju dari sepatu bikin tangga basah")]),
 tabel("Lapor ke kantor pas salju", [
  ("雪で電車が遅れています", "yuki de densha ga okurete imasu", "Kereta telat karena salju"),
  ("電車が止まっています", "densha ga tomatte imasu", "Keretanya berhenti"),
  ("30分ほど遅れそうです", "sanjuppun hodo okuresou desu", "Kayaknya telat ±30 menit"),
  ("何時に行けばいいですか", "nanji ni ikeba ii desu ka", "Sebaiknya datang jam berapa?"),
  ("遅延証明書をもらいました", "chien shoumeisho o moraimashita", "Udah dapat bukti kereta telat"),
  ("道が凍っています", "michi ga kootte imasu", "Jalannya beku"),
  ("滑って転びました", "subette korobimashita", "Aku kepeleset, jatuh"),
  ("足が痛いです", "ashi ga itai desu", "Kakiku sakit")]),
 check("SCREENSHOT INI", "Habis salju, sebelum berangkat:", ["Cek kereta: 運行情報 (unkou jouhou)", "Berangkat lebih awal", "Langkah kecil, telapak kaki rata", "Tas di punggung, tangan kosong", "Sepeda tinggal dulu", "Jatuh di jalan? Lapor kantor hari itu"], dark=False),
 cta("Kamu udah pernah lihat salju langsung?", "Jawab UDAH atau BELUM. Kirim ke temen yang lagi di Jepang."),
 ]),
# 31 Des 20:00 - TABEL SITUASI wawancara kerja
"ts08-wawancara": (
 C.kanji("面接", "mensetsu", "Wawancara kerja", "8 kalimat siap ucap", PH + "unsplash_1698047681432-006d2449c631.jpg").replace("opacity:.22", "opacity:.34").replace("grayscale(1)", "blur(9px) grayscale(1)"),
 [
 tabel("Wawancara sama user Jepang", [
  ("失礼します", "shitsurei shimasu", "Permisi (pas masuk ruangan)"),
  ("〇〇と申します", "... to moushimasu", "Nama saya ..."),
  ("インドネシアから参りました", "indoneshia kara mairimashita", "Saya dari Indonesia"),
  ("日本で技術を学びたいです", "nihon de gijutsu o manabitai desu", "Saya mau belajar keahlian di Jepang"),
  ("体力には自信があります", "tairyoku ni wa jishin ga arimasu", "Saya yakin fisik saya kuat"),
  ("もう一度お願いできますか", "mou ichido onegai dekimasu ka", "Bisa diulang sekali lagi?"),
  ("一生懸命頑張ります", "isshoukenmei ganbarimasu", "Saya akan kerja keras"),
  ("本日はありがとうございました", "honjitsu wa arigatou gozaimashita", "Terima kasih untuk hari ini")]),
 isian("ISI PUNYAMU", "Perkenalan diri ±20 detik", [
  ("はじめまして。[nama]と申します。", "hajimemashite. ... to moushimasu.", "Salam kenal. Nama saya ..."),
  ("インドネシアの[kota]から参りました。", "indoneshia no ... kara mairimashita.", "Saya dari ..., Indonesia."),
  ("[umur]歳です。", "... sai desu.", "Umur saya ... tahun."),
  ("[kerjaan]の経験があります。", "... no keiken ga arimasu.", "Saya punya pengalaman ..."),
  ("どうぞよろしくお願いいたします。", "douzo yoroshiku onegai itashimasu.", "Mohon bantuannya.")],
  "Ganti kotak kuning pakai datamu, lalu ucapin keras-keras 10x."),
 awas("AWAS SALAH", [
  ("✕ KURANG PAS", "お金が欲しいです", "okane ga hoshii desu", "= Saya pengen duit (alasan kerja kedengeran mentah)", RED),
  ("✓ AMAN", "家族を支えたいです", "kazoku o sasaetai desu", "= Saya mau bantu menopang keluarga", "#1E8E5A")],
  "Nggak ngerti pertanyaannya? Jangan asal jawab はい. Pakai kalimat nomor 6."),
 cta("Kamu udah pernah wawancara kerja sama orang Jepang?", "Jawab UDAH atau BELUM. Kirim ke temen yang lagi di LPK."),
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
                ov = await pg.evaluate("()=>{const o=[];document.querySelectorAll('body *').forEach(e=>{if(e.tagName=='IMG'||e.tagName=='RT'||e.classList.contains('sh')||e.classList.contains('sun'))return;const r=e.getBoundingClientRect();if(r.width&&(r.right>1062||r.left<18||r.bottom>1340||(e.scrollWidth>e.clientWidth+2&&e.clientWidth>0)))o.push(e.tagName+'.'+e.className+':'+Math.round(r.left)+','+Math.round(r.right)+','+Math.round(r.bottom)+' sw'+e.scrollWidth+'/'+e.clientWidth)});return o.slice(0,6)}")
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
