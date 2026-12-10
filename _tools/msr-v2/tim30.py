"""@nanapreneurs: 'Rekrut 30 karyawan digital buat tokomu' (ala aiagently 100 things), 8 slide."""
import asyncio, os
from playwright.async_api import async_playwright
import gen, base64
AVN='data:image/jpeg;base64,'+base64.b64encode(open('/home/claude/work/v2/av_nana.jpg','rb').read()).decode()
OUT='/home/claude/work/v2/out/t04-tim30'
OR='#F2552C'
COL=['#F2552C','#141414','#2F6BFF','#1F9D6B','#8B5CF6','#E8A317']
TEAMS=[
 ('Tim Desain','bikin toko kelihatan rapi','Foto produk & feed tanpa sewa studio.',[
  ('Canva','DESAINER','Feed, poster & katalog dari template'),
  ('Photoroom','FOTOGRAFER','Ganti latar foto produk jadi rapi'),
  ('Remove.bg','TUKANG POTONG','Hapus background foto sekali klik'),
  ('Pixelcut','STYLIST','Foto produk dengan latar ala studio'),
  ('Ideogram','ILUSTRATOR','Gambar AI yang tulisannya rapi'),
  ('Adobe Express','EDITOR','Edit cepat & template siap pakai')]),
 ('Tim Video','bikin orang berhenti scroll','Video jualan tanpa jago edit.',[
  ('CapCut','EDITOR','Potong video + subtitle otomatis'),
  ('Opus Clip','PEMOTONG','Video panjang jadi klip pendek'),
  ('ElevenLabs','PENGISI SUARA','Voice over AI yang natural'),
  ('HeyGen','PRESENTER','Avatar AI yang bisa ngomong'),
  ('Higgsfield','SINEMATOGRAFER','Foto produk jadi video AI'),
  ('VEED','PENULIS SUBTITLE','Subtitle & terjemahan otomatis')]),
 ('Tim Tulis','bikin kata-kata yang jualan','Caption, deskripsi, sampai SOP.',[
  ('ChatGPT','COPYWRITER','Caption & deskripsi produk'),
  ('Claude','PENULIS SENIOR','Naskah panjang, SOP & analisis file'),
  ('Gemini','ASISTEN GOOGLE','Bantu di Gmail, Docs & Sheets'),
  ('Perplexity','PERISET','Jawab pertanyaan lengkap dengan sumber'),
  ('QuillBot','PENYUNTING','Ubah kalimat biar nggak kaku'),
  ('Copy.ai','TIM IKLAN','Ide teks iklan & email promo')]),
 ('Tim Sosmed','bikin toko muncul tiap hari','Jadwal, DM & link dalam satu alur.',[
  ('Metricool','PENJADWAL','Jadwal posting banyak sosmed sekaligus'),
  ('Buffer','ASISTEN POSTING','Antre postingan + ide caption'),
  ('Later','PERENCANA FEED','Atur tampilan feed sebelum posting'),
  ('ManyChat','ADMIN DM','Balas DM Instagram otomatis'),
  ('Linktree','RESEPSIONIS','Semua link toko di satu bio'),
  ('TikTok Symphony','KREATIF TIKTOK','Alat AI resmi buat konten TikTok')]),
 ('Tim Admin','bikin kerjaan belakang beres','Catatan, data & kerja otomatis.',[
  ('Notion','SEKRETARIS','To-do, SOP & catatan toko'),
  ('Google Sheets','AKUNTAN','Rekap jualan & stok'),
  ('Google Forms','SURVEYOR','Survei & form pesanan'),
  ('Zapier','OPERATOR','Sambungin aplikasi biar jalan sendiri'),
  ('Make','INSINYUR','Alur otomatis yang lebih rumit'),
  ('Copilot','ANALIS EXCEL','Bantu rumus & ringkas data Excel')]),
]
CSS=gen.CSS+"""
.grid{position:absolute;inset:0;background-image:linear-gradient(#F1F1F1 2px,transparent 2px),linear-gradient(90deg,#F1F1F1 2px,transparent 2px);background-size:60px 60px}
.tagl{position:absolute;left:56px;top:205px;font-weight:800;font-size:30px;letter-spacing:.18em;color:#C2410C}
.h2{position:absolute;left:56px;top:250px;font-family:IS;font-weight:500;font-size:104px;letter-spacing:-.025em;line-height:1}
.h2 i{color:#D9481F}
.sub{position:absolute;left:56px;top:370px;font-size:34px;color:#555}
.hired{position:absolute;right:56px;top:226px;background:#141414;color:#fff;border-radius:999px;padding:12px 26px;font-weight:800;font-size:30px}
.hired b{color:#F2552C}
.cards{position:absolute;left:56px;right:56px;top:450px;display:grid;grid-template-columns:1fr 1fr;gap:24px}
.c{background:#fff;border:2px solid #E8E8E8;border-radius:26px;padding:24px;box-shadow:0 8px 24px rgba(0,0,0,.05);height:262px}
.c .t{display:flex;align-items:center;gap:18px}
.c .m{width:78px;height:78px;border-radius:20px;color:#fff;font-weight:900;font-size:34px;display:flex;align-items:center;justify-content:center;flex:none}
.c .n{font-weight:900;font-size:36px;letter-spacing:-.02em;line-height:1.1}
.c .role{display:inline-block;margin-top:6px;background:#FFF1EB;color:#C2410C;font-weight:800;font-size:28px;letter-spacing:.06em;padding:2px 12px;border-radius:8px}
.c p{margin-top:18px;font-size:30px;line-height:1.3;color:#333}
.prog{position:absolute;left:56px;right:56px;top:1336px;display:flex;align-items:center;gap:22px;font-weight:800;font-size:30px;letter-spacing:.12em}
.pb{display:flex;gap:6px;border:3px solid #141414;border-radius:10px;padding:5px}
.pb i{width:30px;height:24px;border-radius:4px;background:#E4E4E4}
.pb i.on{background:#F2552C}
.prog .nx{margin-left:auto;color:#777}
"""
def hd(): return f'<div class=hd><img src="{AVN}"><div><b>Nana</b><span>@nanapreneurs</span></div></div>'
def initials(n):
    w=n.replace('.',' ').split(); return (w[0][0]+(w[1][0] if len(w)>1 else w[0][1])).upper()
def prog(k,txt):
    bars=''.join(f'<i class="{"on" if j<k else ""}"></i>' for j in range(5))
    return f'<div class=prog><div class=pb>{bars}</div><span>{txt}</span><span class=nx>{"TIM BERIKUTNYA →" if k<5 else "SATU LAGI →"}</span></div>'
def team(k,t):
    name,sub1,sub2,items=t
    cs=''.join(f'<div class=c><div class=t><div class=m style="background:{COL[i]}">{initials(a)}</div><div><div class=n>{a}</div><span class=role>{r}</span></div></div><p>{d}</p></div>' for i,(a,r,d) in enumerate(items))
    return f'<div class=grid></div>{hd()}<div class=tagl>TIM {k} DARI 5 · 6 KARYAWAN</div><div class=hired>direkrut <b>6/6</b></div><div class=h2>{name}<br><i style="font-size:64px">{sub1}</i></div><div class=sub style="top:430px;display:none">{sub2}</div><div class=cards style="top:470px">{cs}</div>{prog(k,f"TIM {k}/5 · {k*20}%")}'
COVER=f'''<div class=grid style="background-color:{OR};background-image:linear-gradient(rgba(255,255,255,.12) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.12) 2px,transparent 2px)"></div>
<div style="position:absolute;left:0;right:0;top:120px;text-align:center"><span style="background:#fff;color:#C2410C;border-radius:999px;padding:12px 30px;font-weight:800;font-size:30px;letter-spacing:.14em">CUAN PAKAI AI</span></div>
<h1 style="top:220px;font-size:128px;color:#fff"><span class=l>Rekrut 30</span><span class=l style="color:#141414;font-style:italic">karyawan digital</span><span class=l style="font-size:84px">buat tokomu.</span></h1>
<div style="position:absolute;left:70px;right:70px;top:600px;display:grid;grid-template-columns:repeat(6,1fr);gap:14px">{''.join(f'<div style="height:120px;border-radius:24px;background:#fff;box-shadow:0 10px 24px rgba(0,0,0,.12);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px"><div style="width:64px;height:64px;border-radius:16px;background:{COL[i%6]};color:#fff;font-weight:900;font-size:28px;display:flex;align-items:center;justify-content:center">{initials(a)}</div></div>' for t in TEAMS for i,(a,r,d) in enumerate(t[3]))}</div>
<div style="position:absolute;left:0;right:0;top:1290px;text-align:center;color:#fff;font-weight:800;font-size:34px">Geser buat lihat siapa aja →</div>'''
INTRO=f'''<div class=grid></div>{hd()}<div class=kick>KENAPA PERLU</div>
<h1 style="top:290px;font-size:104px"><span class=l>Toko kecil,</span><span class="l r">kerjaan segudang.</span></h1>
<div class=stk style="top:560px">{''.join(f'<div class=card style="display:flex;align-items:center;gap:26px;padding:28px 32px"><div class=ico style="background:#FFF1EB">{e}</div><div style="font-size:36px;line-height:1.3"><b>{a}</b><br><span style="color:#666;font-size:30px">{b}</span></div></div>' for e,a,b in [('📸','Foto, desain, video','biasanya kamu sendiri'),('✍️','Caption, chat, SOP','juga kamu sendiri'),('📊','Rekap jualan & stok','lagi-lagi kamu')])}
<div class=note style="font-size:34px">Nggak perlu gaji karyawan baru. Banyak alat ini bisa dicoba gratis dulu. Ini 5 timnya 👉</div></div>'''
END=f'''<div class=grid style="background-color:{OR};background-image:none"></div>{hd().replace('<img ','<img style="border-color:#fff" ').replace('<span>','<span style="color:#fff">').replace('<b>','<b style="color:#fff">')}
<div class=kick style="color:#fff">SATU LAGI</div>
<h1 style="top:300px;font-size:108px;color:#fff"><span class=l>Nggak usah</span><span class=l style="color:#141414;font-style:italic">rekrut semuanya.</span></h1>
<div class=stk style="top:600px"><div class=card style="padding:40px 44px;font-size:38px;line-height:1.4"><b>Mulai dari 1 tim</b> yang paling bikin kamu capek minggu ini. Coba 1 alat, pakai seminggu, baru tambah.</div>
<div class=card style="padding:40px 44px;font-size:38px;line-height:1.4">Simpan post ini biar nggak lupa daftarnya 📌<br><br><b>Kamu paling butuh tim yang mana?</b></div></div>'''
async def main():
    os.makedirs(OUT,exist_ok=True)
    pages=[COVER,INTRO]+[team(i+1,t) for i,t in enumerate(TEAMS)]+[END]
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1440})
        for i,h in enumerate(pages,1):
            await pg.set_content(f'<html><head><style>{CSS}</style></head><body>{h}</body></html>'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{OUT}/slide-{i}.png')
        await b.close()
if __name__=='__main__': asyncio.run(main())
