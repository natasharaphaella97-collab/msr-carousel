import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
import asyncio, base64, sys
from playwright.async_api import async_playwright

H = int(sys.argv[1]) if len(sys.argv) > 1 else 1440
logo = base64.b64encode(open('logo_circle.png','rb').read()).decode()
cover = ''

Y = '#FFD200'
N = '#0a1f4d'
B = '#0b46c9'
ICONS = {
'cover': '''<svg viewBox="0 0 500 560">
<defs><radialGradient id="g" cx="50%" cy="55%" r="55%"><stop offset="0" stop-color="#ff7a1a" stop-opacity=".55"/><stop offset="1" stop-color="#ff7a1a" stop-opacity="0"/></radialGradient></defs>
<circle cx="250" cy="300" r="260" fill="url(#g)"/>
<rect x="70" y="120" width="360" height="360" rx="44" fill="#e9e6df" stroke="#2a2a2a" stroke-width="6"/>
<circle cx="250" cy="300" r="128" fill="#d6d2c8" stroke="#2a2a2a" stroke-width="6"/>
<circle cx="200" cy="300" r="22" fill="#1b1b1b"/><circle cx="300" cy="300" r="22" fill="#1b1b1b"/>
<path d="M120 470 c-10 -60 30 -80 20 -140 c40 30 60 70 50 110 c20 -10 25 -35 22 -55 c35 35 40 70 25 95z" fill="#ff7a1a"/>
<path d="M330 470 c-15 -50 20 -90 5 -150 c45 30 75 80 60 130 c15 -8 20 -25 20 -40 c25 30 25 50 15 70z" fill="#ff7a1a"/>
<path d="M150 470 c-5 -35 15 -50 12 -80 c25 20 35 45 28 80z M355 470 c-6 -30 12 -55 6 -85 c25 22 32 55 24 85z" fill="#fff2b3"/>
<path d="M180 120 c-20 -40 20 -60 0 -100 M260 120 c20 -30 -10 -60 15 -95 M330 120 c-10 -30 25 -45 10 -80" stroke="#8a93a6" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/>
<g fill="#0a1f4d"><circle cx="440" cy="200" r="6"/><circle cx="60" cy="250" r="5"/><circle cx="460" cy="380" r="5"/><circle cx="420" cy="140" r="4"/></g>
</svg>''',
'fire': '''<svg viewBox="0 0 400 400"><path d="M60 200 L200 80 L340 200 V350 H60Z" fill="none" stroke="#0b46c9" stroke-width="14" stroke-linejoin="round"/>
<path d="M200 330 c-55 0 -80 -40 -70 -85 c8 -35 40 -50 40 -95 c35 25 55 55 50 85 c15 -10 20 -25 20 -40 c30 30 45 60 35 95 c-8 25 -35 40 -75 40z" fill="#ff7a1a"/>
<path d="M200 330 c-25 0 -38 -18 -33 -40 c4 -18 22 -26 25 -48 c25 18 40 40 35 62 c-4 16 -12 26 -27 26z" fill="#fff2b3"/></svg>''',
'overload': '''<svg viewBox="0 0 400 400"><rect x="40" y="150" width="320" height="110" rx="22" fill="none" stroke="#0a1f4d" stroke-width="14"/>
<g fill="#0a1f4d"><circle cx="105" cy="205" r="26"/><circle cx="200" cy="205" r="26"/><circle cx="295" cy="205" r="26"/></g>
<path d="M105 150 C105 90 60 70 40 20 M200 150 C200 80 220 60 210 10 M295 150 C295 90 340 70 370 20" stroke="#0b46c9" stroke-width="12" fill="none"/>
<path d="M60 300 q15 -30 30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0" stroke="#ff7a1a" stroke-width="10" fill="none"/></svg>''',
'bocor': '''<svg viewBox="0 0 400 400"><path d="M20 260 H150 M250 260 H380" stroke="#0b46c9" stroke-width="26" stroke-linecap="round"/>
<path d="M150 260 H250" stroke="#0a1f4d" stroke-width="10" stroke-dasharray="14 12"/>
<path d="M200 40 C160 100 140 130 140 160 a60 60 0 0 0 120 0 C260 130 240 100 200 40Z" fill="none" stroke="#5cc8ff" stroke-width="14"/>
<path d="M185 290 l-20 50 h30 l-15 45 45 -65 h-30 l15 -30z" fill="#0a1f4d"/></svg>''',
'longgar': '''<svg viewBox="0 0 400 400"><circle cx="130" cy="200" r="110" fill="none" stroke="#0b46c9" stroke-width="14"/>
<circle cx="95" cy="200" r="16" fill="#0b46c9"/><circle cx="165" cy="200" r="16" fill="#0b46c9"/>
<rect x="230" y="150" width="130" height="100" rx="18" fill="#0a1f4d" transform="rotate(12 295 200)"/>
<path d="M205 175 l-30 -40 M215 200 l-55 0 M205 225 l-30 40" stroke="#ff7a1a" stroke-width="12" stroke-linecap="round"/></svg>''',
'mcb': '''<svg viewBox="0 0 400 400"><rect x="40" y="60" width="320" height="280" rx="18" fill="none" stroke="#0b46c9" stroke-width="12"/>
<g fill="none" stroke="#0a1f4d" stroke-width="10"><rect x="75" y="110" width="60" height="180" rx="8"/><rect x="170" y="110" width="60" height="180" rx="8"/><rect x="265" y="110" width="60" height="180" rx="8"/></g>
<g fill="#0a1f4d"><rect x="90" y="140" width="30" height="50" rx="5"/><rect x="185" y="140" width="30" height="50" rx="5"/><rect x="280" y="140" width="30" height="50" rx="5"/></g></svg>''',
'off': '''<svg viewBox="0 0 400 400"><rect x="120" y="40" width="160" height="320" rx="20" fill="none" stroke="#0b46c9" stroke-width="14"/>
<rect x="160" y="210" width="80" height="110" rx="10" fill="#0a1f4d"/>
<path d="M330 110 v150 m-30 -40 l30 45 30 -45" stroke="#0a1f4d" stroke-width="14" fill="none" stroke-linecap="round"/>
<text x="200" y="130" text-anchor="middle" font-family="Anton" font-size="64" fill="#0b46c9">OFF</text></svg>''',
}

slides = [
 dict(n=1, cover=1, icon='cover', h='KEBAKARAN DI SURABAYA, <y>BANYAK DARI KORSLETING</y>', body='3 penyebabnya<br>ada di rumahmu'),
 dict(n=2, label='', icon='fire', h='TAHUN INI, BANYAK RUMAH DI SURABAYA <y>TERBAKAR</y>',
      body='Dugaan penyebabnya sama: <b>korsleting.</b>',
      list=['Charger motor listrik', 'AC', 'Kipas angin'], listtitle='Pemicunya barang sehari-hari:'),
 dict(n=3, label='PENYEBAB 1', icon='overload', h='OVERLOAD',
      body='Kabel kekecilan dipaksa beban besar. Kabel panas, isolasinya meleleh.',
      box='Colokan bertumpuk? Kabel terasa hangat? Itu tanda bahaya.'),
 dict(n=4, label='PENYEBAB 2', icon='bocor', h='ARUS BOCOR',
      body='Kabel kena air, atau isolasinya terkelupas.',
      box='Musim hujan = waspada dobel.'),
 dict(n=5, label='PENYEBAB 3', icon='longgar', h='SAMBUNGAN LONGGAR',
      body='Colokan goyang dan sambungan kabel kendor bisa memercikkan api.',
      box='Sering bau hangus dari stopkontak? Cek sekarang.'),
 dict(n=6, label='SOLUSINYA', icon='mcb', h='CARA <y>AMANKAN</y> RUMAH',
      checks=['MCB sesuai daya PLN rumah', 'Pasang pengaman arus bocor (ELCB/RCBO)',
              'Kabel sesuai ukuran, NYM di tembok', 'Jangan cas motor listrik semalaman']),
 dict(n=7, ic2=1, label='KALAU SUDAH TERJADI', icon='off', h='ADA ASAP DARI STOPKONTAK? <y>MATIKAN MCB UTAMA DULU.</y>',
      q='Kapan terakhir kamu cek MCB rumahmu?', qs='Jawab di komen ↓'),
]

INFO = '''<div class="info"><div class="ph">08976849715 | 081938889094</div><div>Raya Kali Rungkut No. 19, Surabaya</div><div class="sp">Shopee: abadijaya89</div></div>'''

TT = H > 1400                       # TikTok layout: safe zone (search bar atas, avatar/caption bawah, tombol kanan)
TOP = 434 if TT else 165
BOT = 365 if TT else 300

# background pattern: faint white outline icons (bolt, gear, plug, bulb)
import os
CART = base64.b64encode(open('cartoon_full.png','rb').read()).decode()
FACE = base64.b64encode(open('face_white.png','rb').read()).decode() if os.path.exists('face_white.png') else None
def pat():
    W = 'stroke="#fff" stroke-width="6" fill="none" stroke-linejoin="round" stroke-linecap="round"'
    bolt = f'<path d="M-6 -46 L-30 6 H-4 L-16 46 L28 -14 H2 L14 -46Z" {W}/>'
    # line-art face (helmet + bolt + bangs + long hair), same stroke as bolts
    alt = (f'<g {W}>'
           '<path d="M-40 -6 C-40 -48 40 -48 40 -6"/>'            # helmet dome
           '<path d="M-48 -4 H48"/>'                               # helmet brim
           '<path d="M2 -38 L-8 -20 H2 L-4 -8 L10 -26 H0Z"/>'      # bolt on helmet
           '<path d="M-34 0 C-38 34 -20 48 0 48 C20 48 38 34 34 0"/>'  # face
           '<path d="M-34 0 C-44 30 -46 52 -40 62 M34 0 C44 30 46 52 40 62"/>'  # long hair
           '<path d="M-28 4 C-20 16 -8 14 -4 4 M-2 4 C6 16 20 16 28 4"/>'       # bangs
           '<path d="M-8 34 Q0 40 8 34"/>'                          # smile
           '</g>'
           '<circle cx="-13" cy="22" r="4.5" fill="#fff"/><circle cx="13" cy="22" r="4.5" fill="#fff"/>')
    g = ''; step = 190
    for r, y in enumerate(range(-40, 1500, step)):
        off = 0 if r % 2 == 0 else step // 2
        for c, x in enumerate(range(-60 + off, 1160, step)):
            it = bolt if (r + c) % 2 == 0 else alt
            g += f'<g transform="translate({x},{y})">{it}</g>'
    return f'<svg class="pat" viewBox="0 0 1080 1440" preserveAspectRatio="xMidYMid slice">{g}</svg>'

INFO2 = '''<div class="info2"><div>Raya Kali Rungkut No. 19, Surabaya</div><div class="row"><span><svg width="40" height="40" viewBox="0 0 24 24"><path fill="#222" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg> 08976849715</span></div><div class="sp2">Shopee: abadijaya89</div></div>'''
INFO2T = '<div class="info2t"><div>Raya Kali Rungkut No. 19, Surabaya</div><div>☎ 08976849715 &nbsp;·&nbsp; <b>Shopee: abadijaya89</b></div></div>'
CSS = f'''
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:{H}px;overflow:hidden;background:{Y};font-family:Montserrat;color:{N};position:relative}}
.bg{{position:absolute;inset:0;background:radial-gradient(circle at 25% 40%,#FFE66B 0,#FFD200 45%,#FFC400 100%)}}
.dark{{position:absolute;left:0;right:0;bottom:0;height:{300 if H>1400 else 270}px;background:#141414;clip-path:polygon(0 30%,100% 0,100% 100%,0 100%)}}
.haz{{position:absolute;left:0;right:0;bottom:{300 if H>1400 else 270}px;height:26px;transform-origin:left bottom;transform:translateY({300*0.30 if H>1400 else 270*0.30}px) rotate(-{__import__('math').degrees(__import__('math').atan((300 if H>1400 else 270)*0.30/1080)):.3f}deg);background:repeating-linear-gradient(-45deg,#141414 0 22px,#FFD200 22px 44px);width:1120px}}
.bigbolt{{position:absolute;right:-10px;bottom:{20 if H>1400 else 10}px;width:{380 if H>1400 else 350}px;height:{583 if H>1400 else 537}px}}
.pat{{position:absolute;inset:0;width:100%;height:100%;opacity:.35}}
.logo{{position:absolute;left:56px;top:{150 if TT else 30}px;display:flex;align-items:center;gap:20px;font-weight:800;font-size:48px}}
.logo img{{width:124px;height:124px}} .logo span{{color:{N}}}
.wrap{{position:absolute;left:64px;right:64px;top:{TOP}px;bottom:{BOT}px;display:flex;flex-direction:column;justify-content:center}}
.label{{align-self:flex-start;background:{N};color:{Y};font-weight:900;font-size:{32 if TT else 38}px;padding:6px 18px;border-radius:6px;margin-bottom:{14 if TT else 22}px}}
h1{{font-family:Anton;font-weight:400;line-height:1.02;text-transform:uppercase;width:{820 if TT else 900}px}}
h1 y{{color:{B}}}
.line{{width:520px;height:6px;background:{N};margin:{'20px 0 18px' if TT else '32px 0 30px'};border-radius:3px;flex:none}}
.foto{{flex:1 1 0;min-height:150px;max-height:{330 if TT else 430}px;width:{820 if TT else 952}px;border-radius:22px;border:8px solid #fff;background-size:cover;box-shadow:0 8px 24px rgba(0,0,0,.18);margin-bottom:{18 if TT else 28}px}}
.lf{{margin:{'12px 0 12px' if TT else '22px 0 20px'}}}
.foto + .label{{position:relative;margin-top:-{58 if TT else 72}px;margin-left:22px;margin-bottom:{16 if TT else 22}px}}
.foto ~ .body{{margin-top:{10 if TT else 18}px}}
.foto ~ .box{{margin-top:{14 if TT else 24}px}}
.foto ~ .label,.foto ~ h1,.foto ~ .body,.foto ~ .box{{flex:none}}
.body{{font-size:{40 if TT else 44}px;font-weight:700;line-height:1.3;width:640px}}
.body b{{color:{B};font-weight:900}}
.box{{margin-top:{22 if TT else 36}px;background:{N};padding:{'18px 24px' if TT else '26px 30px'};font-size:{38 if TT else 46}px;font-weight:800;line-height:1.3;color:{Y};width:640px;border-radius:8px}}
.lt{{font-size:42px;font-weight:600;margin-top:30px}}
.list div{{font-size:{40 if TT else 48}px;font-weight:900;margin-top:{6 if TT else 14}px}}
.list div:before{{content:"■  ";color:{B}}}
.checks div{{display:flex;gap:22px;align-items:flex-start;font-size:{36 if TT else 42}px;font-weight:800;line-height:1.22;margin-top:{12 if TT else 20}px;width:640px}}
.checks i{{flex:0 0 62px;height:62px;border-radius:10px;background:{N};color:{Y};font-style:normal;font-weight:900;font-size:46px;text-align:center;line-height:62px}}
.q{{font-size:{50 if TT else 60}px;font-weight:900;line-height:1.2;width:640px}}
.qs{{font-size:{44 if TT else 52}px;font-weight:900;color:{B};margin-top:18px}}
.ic{{align-self:flex-end;margin-top:-60px;width:300px;height:300px;flex:none}}
.ic svg{{width:100%;height:100%}}
.info{{position:absolute;left:64px;width:952px;left:64px;bottom:{50 if H>1400 else 36}px;background:#fff;border-radius:36px;padding:28px 20px;text-align:center;font-family:Poppins;font-weight:500;font-size:38px;color:#222;line-height:1.45;box-shadow:0 8px 24px rgba(0,0,0,.08)}}
.info .ph{{font-family:Poppins;font-weight:900;font-size:50px;color:#111;line-height:1.3}}
.info .sp{{font-family:Poppins;font-weight:700;font-size:40px;color:#C9881A}}
.info2t{{position:absolute;left:56px;width:840px;top:300px;background:#fff;border-radius:26px;padding:12px 24px;font-family:Montserrat;font-weight:600;font-size:32px;color:#222;line-height:1.35;text-align:left}}
.info2t b{{font-family:Poppins;font-weight:700;color:#C9881A}}
.info2{{position:absolute;left:100px;right:100px;bottom:{70 if H>1400 else 50}px;background:#fff;border-radius:32px;padding:20px 20px;text-align:center;font-family:Montserrat;font-weight:500;font-size:36px;color:#222;line-height:1.45}}
.info2 .sp2{{font-family:Poppins;font-weight:700;font-size:36px;color:#C9881A;margin-top:2px}}
.info2 .row{{display:flex;justify-content:center;gap:56px;margin-top:4px}} .info2 .row span{{display:flex;align-items:center;gap:10px}}
.info .row{{display:flex;justify-content:center;gap:60px;margin-top:6px}}
.info .row span{{display:flex;align-items:center;gap:12px}}
'''

def foto(s):
    # foto asli barang (JSON: "foto": "foto/x.jpg", opsional "pos": "50% 40%"); tinggi menyesuaikan sisa ruang
    b = base64.b64encode(open(s['foto'],'rb').read()).decode()
    return f'<div class="foto" style="background-image:url(data:image/jpeg;base64,{b});background-position:{s.get("pos","50% 50%")}"></div>'

def html(s):
    c = f'<div class="bg"></div>{pat()}<svg class="bigbolt" viewBox="0 0 300 460"><path d="M150 0 L20 260 H130 L70 460 L290 170 H170 L250 0Z" fill="#3a3a3a"/></svg><div class="logo"><img src="data:image/png;base64,{logo}">ABADI <span>JAYA 89</span></div>'
    wrap_style = ''
    if s.get('ic2'):   # last slide: leave room for info box
        wrap_style = ''
    c += f'<div class="wrap"{wrap_style}>'
    if s.get('foto'): c += foto(s)
    if s.get('label'): c += f'<div class="label">{s["label"]}</div>'
    hs = (132 if len(s['h'])<=48 else 116) if s.get('cover') else (96 if s.get('ic2') else (104 if len(s['h']) > 40 else 128))
    if s.get('hook2'): hs = 104   # slide 2 = hook kedua, senada cover
    if TT: hs = int(hs*(0.82 if (s.get('cover') or s.get('hook2')) else 0.78))
    if s.get('foto') and not (s.get('cover') or s.get('hook2')): hs = int(hs*0.84)
    wd = 'width:780px;' if (s.get('cover') or s.get('hook2')) else ''
    c += f'<h1 style="font-size:{hs}px;{wd}">{s["h"]}</h1>'+('' if s.get('foto') and not s.get('cover') else f'<div class="line{" lf" if s.get("foto") else ""}"></div>')
    if s.get('body'): c += f'<div class="body">{s["body"]}</div>'
    if s.get('listtitle'): c += f'<div class="lt">{s["listtitle"]}</div>'
    if s.get('list'): c += '<div class="list">' + ''.join(f'<div>{x}</div>' for x in s['list']) + '</div>'
    if s.get('box'): c += f'<div class="box">{s["box"]}</div>'
    if s.get('checks'): c += '<div class="checks">' + ''.join(f'<div><i>✓</i><span>{x}</span></div>' for x in s['checks']) + '</div>'
    if s.get('q'): c += f'<div class="q">{s["q"]}</div><div class="qs">{s["qs"]}</div>'
    if False:
        if s.get('cover'):
            sz = 300 - (0 if H > 1400 else 40)
            c += f'<div class="ic" style="width:{sz}px;height:{sz}px">{ICONS[s["icon"]]}</div>'
        else:
            sz = 220 - (0 if H > 1400 else 40)
            c += f'<div class="ic" style="width:{sz}px;height:{sz}px">{ICONS[s["icon"]]}</div>'
    c += '</div>'
    c += INFO2T if TT else INFO2
    return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{c}</body></html>'

import json, os as _os
if len(sys.argv) > 2:
    slides = json.load(open(sys.argv[2]))
    OUT = sys.argv[3]
else:
    OUT = f'out{H}'
_os.makedirs(OUT, exist_ok=True)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1080, 'height': H})
        for s in slides:
            await pg.set_content(html(s)); await pg.wait_for_timeout(300)
            m = await pg.evaluate('''()=>{const w=document.querySelector('.wrap'),r=w.getBoundingClientRect(),k=[...w.children].map(e=>e.getBoundingClientRect());const f=w.querySelector('.foto');return [Math.round(Math.min(...k.map(x=>x.top))-r.top),Math.round(r.bottom-Math.max(...k.map(x=>x.bottom))),f?Math.round(f.getBoundingClientRect().height):0]}''')
            if m[0] < -1 or m[1] < -1: print('OVERFLOW', sys.argv[2:3], H, s['n'], m)
            if m[2] and m[2] < 200: print('foto kecil', sys.argv[2:3], H, s['n'], m)
            await pg.screenshot(path=f'{OUT}/s{s["n"]}.png')
        await b.close()
asyncio.run(main())
