"""MSR: Seni Claude maxxing (collage ala madiyarbegenov). out/t03-claudemaxxing"""
import asyncio, os
import gen
from team import CSS
from playwright.async_api import async_playwright
X = """
body{background:#fff}
.ci{position:absolute;display:flex;flex-direction:column;align-items:center;gap:14px}
.lab{font-family:'Inter Display';font-weight:900;font-size:42px;letter-spacing:-.03em;line-height:1.02;text-align:center;color:#141414}
.win{background:#fff;border:3px solid #9A9A9A;box-shadow:6px 8px 0 rgba(0,0,0,.12);width:100%}
.wt{background:linear-gradient(90deg,#0A246A,#3A6EA5);color:#fff;font-weight:800;font-size:28px;padding:6px 12px;display:flex;justify-content:space-between}
.wt i{font-style:normal;background:#D4D0C8;color:#000;padding:0 8px;font-size:24px}
.wb{font-family:SM;font-size:28px;line-height:1.35;padding:14px 16px;color:#222}
.emo{font-family:'Noto Color Emoji';font-size:190px;line-height:1}
.crd{background:#fff;color:#141414;border:2px solid #EAEAEA;border-radius:22px;box-shadow:0 12px 28px rgba(0,0,0,.08);padding:20px 22px;width:100%}
.tg{display:flex;justify-content:space-between;align-items:center;font-size:30px;font-weight:700;padding:8px 0}
.tg b{width:76px;height:42px;border-radius:999px;background:#2F7BF6;position:relative}
.tg b:after{content:'';position:absolute;right:5px;top:5px;width:32px;height:32px;border-radius:50%;background:#fff}
.term{background:#16171B;color:#EDEDED;border-radius:18px;font-family:SM;font-size:28px;line-height:1.5;padding:16px 20px;width:100%;box-shadow:0 14px 30px rgba(0,0,0,.2)}
.term .o{color:#F2793A}
.ttl{position:absolute;left:0;right:0;text-align:center;font-family:IS;font-weight:500;letter-spacing:-.03em;line-height:.98}
.ttl .r{color:#D9481F;font-style:italic}
.pill{display:inline-block;background:#141414;color:#fff;border-radius:12px;padding:6px 16px;font-family:SM;font-size:28px}
"""
def win(t, b): return f'<div class=win><div class=wt><span>{t}</span><i>✕</i></div><div class=wb>{b}</div></div>'
def it(x, y, w, vis, lab, rot=0): return f'<div class=ci style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)">{vis}<div class=lab>{lab}</div></div>'
def emo(e, s=190): return f'<div class=emo style="font-size:{s}px">{e}</div>'
def title(a, b, top=560, size=124): return f'<div class=ttl style="top:{top}px;font-size:{size}px">{a}<br><span class=r>{b}</span></div>'
def grid(a, b, items):
    # items: 7 entries [tl,tc,tr,ml,mr,bl,br]
    P = [(30, 60, 320), (380, 60, 320), (730, 60, 320), (20, 560, 290), (770, 560, 290), (60, 960, 440), (560, 960, 440)]
    return title(a, b, 600, 118) + ''.join(it(x, y, w, v, l) for (x, y, w), (v, l) in zip(P, items))

S = []
# 1 cover collage
S.append(f"""
{it(30,50,400, win('TENTANG-AKU.txt','# Siapa aku<br>Jualan gelato.<br># Gaya<br>Singkat, santai.'),'',-3)}
{it(470,70,220, emo('💾',190),'',6)}
{it(740,50,300, emo('🖥️',220),'')}
<div class=ttl style="top:420px;font-size:156px">Seni<br><span class=r>Claude maxxing.</span></div>
{it(40,800,230, emo('⏰',180),'',-6)}
{it(310,790,460, '<div class=crd><div style="font-family:IS;font-size:44px;color:#141414">✳ Selamat pagi, Nana</div><div style="background:#F6F6F6;border-radius:16px;padding:16px 18px;margin-top:14px;font-size:30px;color:#777">Mau dibantu apa hari ini?</div></div>','')}
{it(810,800,230, emo('🎙️',180),'',6)}
{it(120,1080,420, '<div class=term><span class=o>&gt;</span> rekap jualan<br>minggu ini_</div>','',-2)}
{it(600,1090,360, '<div class=crd><div class=tg>Memori<b></b></div><div class=tg>Konektor<b></b></div></div>','',3)}
""")
# 2 konteks
S.append(grid('Konteks', 'maxxing.', [
 (win('TENTANG-AKU.txt', 'Jualan apa<br>Gaya bahasa<br>Aturan'), 'File tentang<br>tokomu'),
 (emo('🎙️'), 'Brief pakai<br>voice note'),
 ('<div class=crd><div class=tg>Ingat chat lama<b></b></div><div class=tg>Memori<b></b></div></div>', 'Nyalain<br>memori'),
 (emo('🖼️', 150), 'Kasih contoh,<br>bukan teori'),
 (emo('📸', 150), 'Screenshot ><br>penjelasan'),
 ('<div class=crd><div style="font-size:32px;font-weight:800;margin-bottom:10px">Project: Toko Gelato</div><div style="display:flex;gap:10px;flex-wrap:wrap"><span class=pill>menu.pdf</span><span class=pill>harga.xlsx</span><span class=pill>SOP.doc</span></div></div>', 'Simpan file di<br>satu Project'),
 (win('GAYA-TULIS.txt', '- Kalimat pendek<br>- Kayak ngobrol<br>- Tanpa istilah ribet'), 'Contoh gaya<br>tulisanmu'),
]))
# 3 skills
S.append(grid('Skill', 'maxxing.', [
 (win('caption.skill', 'Tugas: caption IG<br>1. Baca gaya<br>2. Maks 3 kalimat'), 'Simpan cara<br>kerjanya'),
 ('<div style="display:flex;gap:10px">' + emo('💾', 120) + emo('💾', 120) + '</div><div style="display:flex;gap:10px;font-family:SM;font-size:28px"><span class=pill>CAPTION</span><span class=pill>REKAP</span></div>', '1 skill per<br>tugas rutin'),
 (emo('📚', 150), 'Pakai skill<br>yang udah ada'),
 (emo('📎', 150), 'Lampirin<br>template'),
 (emo('✏️', 150), 'Edit sesuai<br>caramu'),
 ('<div class=term><span class=o>caption</span> · caption IG<br><span class=o>balas-chat</span> · DM pembeli<br><span class=o>rekap</span> · laporan minggu</div>', 'Panggil kapan aja'),
 (emo('⏱️', 150), 'Hemat waktu<br>tiap minggu'),
]))
# 4 tools
S.append(grid('Tools', 'maxxing.', [
 ('<div class=crd><div class=tg>📧 Gmail<b></b></div><div class=tg>📁 Drive<b></b></div><div class=tg>📅 Kalender<b></b></div></div>', 'Sambungin<br>Gmail & Drive'),
 (emo('🔌'), 'Konektor<br>aplikasi'),
 (emo('🌐'), 'Claude<br>di Chrome'),
 (emo('🎨', 150), 'Desain<br>di Canva'),
 (emo('📅', 150), 'Jadwal posting<br>Metricool'),
 ('<div style="display:flex;gap:14px">' + ''.join(f'<div style="width:90px;height:90px;border-radius:22px;background:#fff;box-shadow:0 8px 18px rgba(0,0,0,.12);display:flex;align-items:center;justify-content:center;font-family:\'Noto Color Emoji\';font-size:56px">{e}</div>' for e in '📧📁📝📅🎨') + '</div>', 'Semua tools<br>satu tempat'),
 (emo('💻', 150), 'Aplikasi<br>desktop'),
]))
# 5 kerja otomatis (orange)
S.append(grid('Kerja', 'otomatis.', [
 (emo('⏰'), 'Tugas<br>terjadwal'),
 ('<div class=term><span class=o>Senin 08.00</span><br>rekap angka<br>minggu lalu ✓</div>', 'Laporan datang<br>sendiri'),
 (emo('☀️'), 'Brief<br>tiap pagi'),
 (emo('📋', 150), 'Kasih langkah<br>yang jelas'),
 (emo('✅', 150), 'Minta cek<br>ulang hasil'),
 ('<div class=crd><div style="font-size:30px;font-weight:800">✳ Brief pagi</div><div style="font-size:30px;line-height:1.5;margin-top:8px">• 2 chat belum dibalas<br>• stok nude tinggal 5</div></div>', 'Ringkasan<br>di HP'),
 (emo('📱', 150), 'Lanjut kerja<br>dari HP'),
]))
# 6 taste
S.append(grid('Rasa', 'maxxing.', [
 ('<div class=crd><div style="background:#F6F6F6;border-radius:14px;padding:12px 16px;font-size:30px">Kasih 3 hook beda</div><div style="display:flex;gap:10px;margin-top:12px;font-weight:900;font-size:32px"><span class=pill>A</span><span class=pill>B</span><span class=pill>C</span></div></div>', 'Minta<br>3 opsi'),
 (emo('🖍️'), 'Suruh AI<br>kritik drafnya'),
 ('<div class=crd><div style="font-size:30px;color:#999;text-decoration:line-through">bikin lebih bagus</div><div style="font-size:30px;margin-top:8px">✓ Buka pakai angka. Maks 3 baris.</div></div>', 'Kritik yang<br>spesifik'),
 ('<div class=crd><div style="font-size:30px;line-height:1.6">Normal<br>Singkat<br><b style="color:#D9481F">Gaya Nana ✓</b></div></div>', 'Bikin gaya<br>sendiri'),
 ('<div style="font-family:IS;font-size:56px;line-height:1.05;text-align:center"><s style="color:#D9481F">tentunya</s><br><s style="color:#D9481F">mari kita</s></div>', 'Buang kata<br>khas AI'),
 (emo('⌨️'), 'Edit terakhir<br>tetap kamu'),
 (win('inspirasi', '📁 post-01.png<br>📁 post-02.png<br>📁 post-03.png'), 'Simpan folder<br>inspirasi'),
]))
# 7 CTA question
S.append(f"""<div class=ttl style="top:150px;font-size:120px">Kamu udah<br><span class=r>maxxing yang mana?</span></div>
<div style="position:absolute;left:90px;right:90px;top:500px;display:grid;grid-template-columns:1fr 1fr;gap:22px">""" +
 ''.join(f'<div class=crd style="display:flex;align-items:center;gap:20px;padding:30px"><span style="font-family:\'Noto Color Emoji\';font-size:64px">{e}</span><b style="font-family:\'Inter Display\';font-weight:900;font-size:46px">{t}</b></div>' for e, t in [('🧠', 'Konteks'), ('💾', 'Skill'), ('🔌', 'Tools'), ('⏰', 'Otomatis'), ('🎨', 'Rasa'), ('🤷‍♀️', 'Belum semua')]) +
 """</div><div class=note style="top:1060px;color:#333;font-weight:700;font-size:40px">Simpan, terus kirim ke temen yang<br>pakai AI cuma buat nanya doang 📲</div>""")

async def main(slug='t03-claudemaxxing'):
    os.makedirs(f'{gen.HERE}/out/{slug}', exist_ok=True)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1440})
        for i, h in enumerate(S, 1):
            cls = 'or' if i == 5 else ''
            extra = 'body.or{background:#F2552C} body.or .ci .lab{color:#fff} body.or .ttl{color:#fff} body.or .ttl .r{color:#141414}' if cls else ''
            await pg.set_content(f'<html><head><meta charset=utf-8><style>{CSS}{X}{extra}</style></head><body class="{cls}">{h}</body></html>')
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{gen.HERE}/out/{slug}/slide-{i}.png')
        await b.close()
asyncio.run(main())
