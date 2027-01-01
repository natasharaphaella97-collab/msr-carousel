# helpers untuk engine3.py — komponen kreatif. Tiap fungsi balikin fungsi(h) -> HTML slide penuh.
# Aturan tetap: teks >= 28px, konten penting di 70% atas & 85% kiri (kanan 162px & bawah 30% cuma dekorasi).
import base64, mimetypes
def uri(p):
    return f"data:{mimetypes.guess_type(p)[0] or 'image/jpeg'};base64," + base64.b64encode(open(p, 'rb').read()).decode()
PAD = "position:absolute;left:80px;right:162px"
GRAIN = ("background-image:radial-gradient(rgba(0,0,0,.05) 1px,transparent 1px);background-size:6px 6px")

def polaroid_cover(photo, bg, ink, kicker, headline, big, bigc, note=None, pos='50% 50%', tape='#F6E27A', tilt=-6, size='cover'):
    """Cover: judul besar kiri atas + angka raksasa, foto polaroid miring ditempel selotip di kanan bawah."""
    def f(h):
        n = (f"<div style='position:absolute;left:96px;top:{int(h*.70)}px;font-family:Caveat;font-weight:700;font-size:62px;color:{ink};transform:rotate(-4deg);width:460px;line-height:1'>{note}</div>") if note else ''
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='position:absolute;right:-40px;top:{int(h*.44)}px;width:600px;background:#fff;padding:26px 26px 110px;box-shadow:0 26px 60px rgba(0,0,0,.28);transform:rotate({tilt}deg)'>"
                f"<div style=\"height:560px;background:url('{uri(photo)}') {pos}/{size} no-repeat\"></div></div>"
                f"<div style='position:absolute;right:250px;top:{int(h*.44)-30}px;width:190px;height:58px;background:{tape};opacity:.85;transform:rotate({tilt+10}deg)'></div>"
                f"<div style='{PAD};top:{int(h*.06)}px'>"
                f"<div style='font-family:Mono;font-size:34px;letter-spacing:2px;color:{ink};opacity:.85'>{kicker}</div>"
                f"<div style='font-weight:900;font-size:88px;line-height:1.02;letter-spacing:-3px;color:{ink};margin-top:24px'>{headline}</div>"
                f"<div style='font-family:Anton;font-size:190px;line-height:1;color:{bigc};margin-top:20px;letter-spacing:-1px;white-space:nowrap'>{big}</div></div>{n}")
    return f

def sticky(text, sub, bg, paper='#FFF3A8', ink='#2A2118', pin='#C2416B'):
    """Slide hook: sticky note besar tulisan tangan + kalimat pendukung."""
    def f(h):
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='{PAD};top:{int(h*.09)}px;background:{paper};padding:70px 56px 64px;box-shadow:0 22px 50px rgba(0,0,0,.22);transform:rotate(-2deg)'>"
                f"<div style='position:absolute;left:50%;top:-26px;width:52px;height:52px;border-radius:50%;background:{pin};box-shadow:0 6px 10px rgba(0,0,0,.3)'></div>"
                f"<div style='font-family:Caveat;font-weight:700;font-size:96px;line-height:1.02;color:{ink}'>{text}</div>"
                f"<div style='font-weight:700;font-size:44px;line-height:1.3;color:{ink};margin-top:36px'>{sub}</div></div>")
    return f

def receipt(title, lines, total, stamp, bg, stampc='#D7263D', foot='CONTOH HITUNGAN · BUKAN HARGA NAIL LAB'):
    """Struk kasir: Space Mono, garis putus-putus, pinggir bawah zigzag, cap miring."""
    def f(h):
        ls = "".join(f"<div style='display:flex;justify-content:space-between;gap:20px;font-size:38px;padding:12px 0'><span>{a}</span><span style='white-space:nowrap'>{b}</span></div>" for a, b in lines)
        zig = "background:linear-gradient(-45deg,transparent 16px,#FBFAF5 0),linear-gradient(45deg,transparent 16px,#FBFAF5 0);background-size:32px 32px;background-repeat:repeat-x;background-position:left bottom"
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='{PAD};top:{int(h*.05)}px'>"
                f"<div style='background:#FBFAF5;color:#1D1B18;font-family:MonoR;padding:46px 48px 30px;box-shadow:0 22px 50px rgba(0,0,0,.25);transform:rotate(1.2deg)'>"
                f"<div style='font-family:Mono;font-size:44px;text-align:center;letter-spacing:3px'>{title}</div>"
                f"<div style='font-size:30px;text-align:center;margin-top:6px;opacity:.75'>{foot}</div>"
                f"<div style='border-top:4px dashed #1D1B18;margin:24px 0 10px'></div>{ls}"
                f"<div style='border-top:4px dashed #1D1B18;margin:14px 0'></div>"
                f"<div style='display:flex;justify-content:space-between;font-family:Mono;font-size:52px'><span>{total[0]}</span><span>{total[1]}</span></div>"
                f"<div style='font-size:30px;text-align:center;margin-top:22px;letter-spacing:6px'>||| | ||| || |||| | ||</div></div>"
                f"<div style='height:32px;{zig};transform:rotate(1.2deg);margin-top:-2px'></div>"
                f"<div style='position:absolute;right:-30px;bottom:-96px;border:8px solid {stampc};color:{stampc};font-family:Anton;font-size:76px;padding:4px 26px;transform:rotate(-14deg);opacity:.9;letter-spacing:2px;background:rgba(255,255,255,.15)'>{stamp}</div></div>")
    return f

def compare_nails(title, a, b, bg, ink, ca, cb, note=None):
    """Dua kuku raksasa (bentuk almond) diisi setinggi angkanya, label di bawah. a/b: (label, angka, persen 0-1)."""
    def nail(x, c):
        return (f"<div style='flex:1;display:flex;flex-direction:column;align-items:center'>"
                f"<div style='font-family:Anton;font-size:84px;color:{ink};white-space:nowrap'>{x[1]}</div>"
                f"<div style='position:relative;width:240px;height:520px;border-radius:120px 120px 46px 46px;background:rgba(255,255,255,.55);border:6px solid {ink};overflow:hidden;margin-top:14px'>"
                f"<div style='position:absolute;left:0;right:0;bottom:0;height:{int(x[2]*100)}%;background:{c}'></div>"
                f"<div style='position:absolute;left:40px;top:40px;width:44px;height:150px;border-radius:22px;background:rgba(255,255,255,.55)'></div></div>"
                f"<div style='font-weight:800;font-size:40px;color:{ink};margin-top:18px;text-align:center;line-height:1.15'>{x[0]}</div></div>")
    def f(h):
        n = f"<div style='font-family:Caveat;font-weight:700;font-size:58px;color:{ink};margin-top:26px;line-height:1.05'>{note}</div>" if note else ''
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='{PAD};top:{int(h*.06)}px'><div style='font-weight:900;font-size:76px;line-height:1.05;letter-spacing:-2px;color:{ink}'>{title}</div>"
                f"<div style='display:flex;gap:40px;margin-top:40px'>{nail(a, ca)}{nail(b, cb)}</div>{n}</div>")
    return f

def price_tag_cover(photo, bg, ink, kicker, headline, tag_text, tag_sub, pos='50% 50%', tagc='#FFF7E8'):
    """Cover: foto penuh di bawah, label harga gantung (swing tag) dengan tali di atasnya."""
    def f(h):
        top = int(h*.42)
        return (f"<div style='position:absolute;inset:0;background:{bg}'></div>"
                f"<div style=\"position:absolute;left:0;right:0;top:{top}px;bottom:0;background:url('{uri(photo)}') {pos}/cover no-repeat\"></div>"
                f"<div style='{PAD};top:{int(h*.05)}px'><div style='font-family:Mono;font-size:34px;letter-spacing:2px;color:{ink}'>{kicker}</div>"
                f"<div style='font-weight:900;font-size:86px;line-height:1.02;letter-spacing:-3px;color:{ink};margin-top:20px'>{headline}</div></div>"
                f"<svg style='position:absolute;left:200px;top:{top-60}px' width='200' height='200'><path d='M10 0 C 60 80, 120 40, 150 150' stroke='{ink}' stroke-width='5' fill='none'/></svg>"
                f"<div style='position:absolute;left:250px;top:{top+90}px;width:520px;background:{tagc};border-radius:26px 26px 26px 26px;padding:60px 46px 46px;box-shadow:0 24px 50px rgba(0,0,0,.3);transform:rotate(8deg);clip-path:polygon(18% 0,82% 0,100% 14%,100% 100%,0 100%,0 14%)'>"
                f"<div style='position:absolute;left:50%;top:26px;width:36px;height:36px;margin-left:-18px;border-radius:50%;background:{bg};border:5px solid {ink}'></div>"
                f"<div style='font-family:Anton;font-size:150px;line-height:1;color:#1D1B18;text-align:center;margin-top:30px;white-space:nowrap'>{tag_text}</div>"
                f"<div style='font-family:Mono;font-size:34px;color:#1D1B18;text-align:center;margin-top:10px'>{tag_sub}</div></div>")
    return f

def stamp_checklist(title, items, stamp, bg, ink, paper='#F3E9D7', stampc='#D7263D'):
    """Kertas krem bergaris, centang tulisan tangan, cap besar miring."""
    def f(h):
        rows = "".join(f"<div style='display:flex;gap:22px;align-items:flex-start;padding:18px 0;border-bottom:3px solid rgba(0,0,0,.10)'>"
                       f"<span style='font-family:Caveat;font-weight:700;font-size:64px;line-height:.8;color:{stampc}'>✓</span>"
                       f"<span style='font-weight:700;font-size:42px;line-height:1.22;color:#2A2118'>{t}</span></div>" for t in items)
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='{PAD};top:{int(h*.05)}px;background:{paper};padding:46px 46px 40px;box-shadow:0 22px 50px rgba(0,0,0,.25);transform:rotate(-1deg)'>"
                f"<div style='font-family:SerifI;font-size:74px;line-height:1;color:#2A2118'>{title}</div><div style='margin-top:18px'>{rows}</div>"
                f"<div style='position:absolute;right:-70px;bottom:-120px;border:9px double {stampc};color:{stampc};font-family:Anton;font-size:80px;padding:4px 28px;transform:rotate(-12deg);letter-spacing:3px'>{stamp}</div></div>")
    return f

def payslip(title, period, rows, net, bg, ink, acc):
    """Slip gaji: header perusahaan, baris pendapatan/potongan, THP besar."""
    def f(h):
        rs = "".join(f"<div style='display:flex;justify-content:space-between;gap:18px;font-size:38px;padding:13px 0;border-bottom:2px solid #E7E2D8'><span>{a}</span><span style='font-weight:800;white-space:nowrap;color:{'#C0392B' if str(b).startswith('−') else '#1D1B18'}'>{b}</span></div>" for a, b in rows)
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='{PAD};top:{int(h*.05)}px;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 22px 50px rgba(0,0,0,.25)'>"
                f"<div style='background:{acc};color:#fff;padding:30px 40px'><div style='font-family:Mono;font-size:30px;letter-spacing:3px;opacity:.9'>SLIP GAJI · CONTOH</div>"
                f"<div style='font-weight:900;font-size:56px;letter-spacing:-1px;margin-top:4px'>{title}</div><div style='font-size:32px;opacity:.9'>{period}</div></div>"
                f"<div style='padding:20px 40px 30px;color:#1D1B18'>{rs}"
                f"<div style='display:flex;justify-content:space-between;align-items:baseline;margin-top:22px'><span style='font-family:Mono;font-size:36px'>GAJI BERSIH</span>"
                f"<span style='font-family:Anton;font-size:96px;color:{acc};white-space:nowrap'>{net}</span></div></div></div>")
    return f

def phone_chat(contact, msgs, verdict, bg, bubble='#DCF8C6'):
    """HP dengan layar chat (bukan logo/UI asli aplikasi), kartu rugi nempel di bawah."""
    def f(h):
        bs = "".join(
            (f"<div style='align-self:flex-start;max-width:86%;background:#fff;border-radius:26px 26px 26px 6px;padding:20px 26px;font-size:36px;line-height:1.28;margin-top:16px;box-shadow:0 2px 4px rgba(0,0,0,.08)'>{t}</div>" if s == 'l'
             else f"<div style='align-self:flex-end;max-width:86%;background:{bubble};border-radius:26px 26px 6px 26px;padding:20px 26px;font-size:36px;line-height:1.28;margin-top:16px;box-shadow:0 2px 4px rgba(0,0,0,.08)'>{t}</div>")
            for s, t in msgs)
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='{PAD};top:{int(h*.04)}px;background:#111;border-radius:64px;padding:18px;box-shadow:0 30px 60px rgba(0,0,0,.35)'>"
                f"<div style='background:#EFE7DE;border-radius:48px;overflow:hidden'>"
                f"<div style='background:#2B2B2B;color:#fff;padding:26px 34px;display:flex;align-items:center;gap:20px'>"
                f"<div style='width:66px;height:66px;border-radius:50%;background:#C2416B;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:34px'>{contact[0]}</div>"
                f"<div><div style='font-weight:800;font-size:38px'>{contact}</div><div style='font-size:28px;opacity:.75'>sedang mengetik...</div></div></div>"
                f"<div style='display:flex;flex-direction:column;padding:16px 26px 34px;color:#1D1B18'>{bs}</div></div></div>"
                f"<div style='{PAD};top:{int(h*.53)}px;background:#1D1B18;color:#fff;border-radius:28px;padding:24px 34px;transform:rotate(-2deg);box-shadow:0 16px 30px rgba(0,0,0,.3)'>"
                f"<div style='font-family:Mono;font-size:30px;opacity:.85'>{verdict[0]}</div><div style='font-family:Anton;font-size:96px;line-height:1.05;color:#FF6B6B'>{verdict[1]}</div></div>")
    return f

def bottles(title, items, total, bg, ink, cols=('#F4A3B8','#9AD0C2','#F6D365','#B8A1F0','#FF9F80','#8EC5FC','#C7E77F')):
    """Deretan botol cairan (CSS) dengan harga di label tiap botol + total."""
    def f(h):
        bt = ""
        for i, (n, p) in enumerate(items):
            c = cols[i % len(cols)]
            bt += (f"<div style='display:flex;flex-direction:column;align-items:center;width:180px'>"
                   f"<div style='width:52px;height:56px;background:#2A2118;border-radius:10px 10px 4px 4px'></div>"
                   f"<div style='width:140px;height:160px;background:{c};border-radius:30px;border:5px solid {ink};display:flex;align-items:center;justify-content:center;margin-top:-4px'>"
                   f"<div style='background:#fff;border-radius:12px;padding:6px 10px;font-family:Mono;font-size:30px;color:#1D1B18;white-space:nowrap'>{p}</div></div>"
                   f"<div style='font-weight:800;font-size:32px;color:{ink};margin-top:10px;text-align:center;line-height:1.1'>{n}</div></div>")
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='{PAD};top:{int(h*.05)}px'><div style='font-weight:900;font-size:72px;line-height:1.05;letter-spacing:-2px;color:{ink}'>{title}</div>"
                f"<div style='display:flex;flex-wrap:wrap;gap:22px 14px;margin-top:34px'>{bt}</div>"
                f"<div style='display:inline-block;margin-top:30px;background:{ink};color:{bg};font-family:Anton;font-size:72px;padding:6px 30px;transform:rotate(-2deg)'>{total}</div></div>")
    return f

def magazine_cover(photo, mast, issue, headline, lines, ink='#fff', acc='#F7C6D3', pos='50% 50%', size='cover'):
    """Cover IG gaya majalah: foto full, masthead serif besar, cover lines kiri."""
    def f(h):
        ls = "".join(f"<div style='font-weight:800;font-size:38px;line-height:1.15;margin-top:18px;max-width:560px;text-shadow:0 2px 12px rgba(0,0,0,.45)'><span style='color:{acc}'>{a}</span> {b}</div>" for a, b in lines)
        return (f"<div style=\"position:absolute;inset:0;background:url('{uri(photo)}') {pos}/{size} no-repeat\"></div>"
                f"<div style='position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,0) 40%,rgba(0,0,0,.35))'></div>"
                f"<div style='position:absolute;left:60px;right:60px;top:40px;color:{ink};font-family:Serif;font-size:170px;line-height:.9;letter-spacing:-4px'>{mast}</div>"
                f"<div style='position:absolute;left:66px;top:214px;color:{ink};font-family:Mono;font-size:30px;letter-spacing:3px'>{issue}</div>"
                f"<div style='{PAD};top:{int(h*.27)}px;color:{ink}'><div style='font-family:SerifI;font-size:96px;line-height:.98;text-shadow:0 2px 16px rgba(0,0,0,.45)'>{headline}</div>{ls}</div>")
    return f

def editorial_list(kicker, title, items, bg, ink, acc):
    """Daftar gaya majalah: nomor serif raksasa + judul + 1 baris."""
    def f(h):
        rs = "".join(f"<div style='display:flex;gap:26px;align-items:flex-start;margin-top:26px'>"
                     f"<div style='font-family:Serif;font-size:110px;line-height:.82;color:{acc};width:90px'>{i+1}</div>"
                     f"<div><div style='font-weight:900;font-size:50px;letter-spacing:-1px;color:{ink}'>{a}</div><div style='font-size:36px;font-weight:600;color:{ink};opacity:.85;margin-top:4px'>{b}</div></div></div>"
                     for i, (a, b) in enumerate(items))
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='{PAD};top:{int(h*.05)}px'><div style='font-family:Mono;font-size:32px;letter-spacing:3px;color:{acc}'>{kicker}</div>"
                f"<div style='font-family:SerifI;font-size:96px;line-height:.98;color:{ink};margin-top:10px'>{title}</div>{rs}</div>")
    return f

def ask(q, sub, bg, ink, acc, doodle='?'):
    """CTA: pertanyaan besar + doodle tulisan tangan + panah ke kolom komen."""
    def f(h):
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='position:absolute;right:110px;top:{int(h*.56)}px;font-family:Caveat;font-weight:700;font-size:300px;line-height:1;color:{acc};opacity:.5;transform:rotate(12deg)'>{doodle}</div>"
                f"<div style='{PAD};top:{int(h*.16)}px'><div style='font-weight:900;font-size:108px;line-height:1.04;letter-spacing:-3px;color:{ink}'>{q}</div>"
                f"<div style='font-family:Caveat;font-weight:700;font-size:70px;color:{acc};margin-top:50px;transform:rotate(-3deg)'>{sub}</div></div>")
    return f

PALETTE = {
 'gift':   dict(bg='#C8102E', ink='#FFFFFF', acc='#FFD23F'),
 'tag':    dict(bg='#1B2A4A', ink='#FFFFFF', acc='#FF8FB1'),
 'butter': dict(bg='#FFE7A3', ink='#1E1A17', acc='#C2416B'),
 'mint':   dict(bg='#CDEBDD', ink='#12312A', acc='#1F7A5A'),
 'lilac':  dict(bg='#DCD0F7', ink='#231A3D', acc='#6B3FD1'),
 'night':  dict(bg='#141414', ink='#FFFFFF', acc='#D9F26A'),
 'blush':  dict(bg='#F7D6DF', ink='#3A1C26', acc='#B8325E'),
 'sage':   dict(bg='#E2E8D5', ink='#26301C', acc='#5B6F3A'),
 'peach':  dict(bg='#FFDCC8', ink='#3B1F12', acc='#D9502A'),
}

# ===== komponen baru posts22 (25 Des): papan skor, kalender, kalkulator, kartu tarot, papan menu =====
def scoreboard(title, rows, bg, ink, acc, foot=None):
    """Papan skor stadion: tiap baris = nama + 2 kolom angka LED (menit tambahan | tambah Rp)."""
    def f(h):
        rs = "".join(f"<div style='display:flex;align-items:center;gap:18px;padding:16px 0;border-top:3px solid #2E2E2E'>"
                     f"<div style='flex:1;font-family:Mono;font-size:36px;color:#F4F4F4;line-height:1.15'>{a}</div>"
                     f"<div style='width:150px;text-align:right;font-family:Anton;font-size:60px;color:#FFB020'>{b}</div>"
                     f"<div style='width:200px;text-align:right;font-family:Anton;font-size:60px;color:{acc}'>{c}</div></div>" for a, b, c in rows)
        ft = f"<div style='font-family:Caveat;font-weight:700;font-size:56px;color:{ink};margin-top:30px;line-height:1.05'>{foot}</div>" if foot else ''
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='{PAD};top:{int(h*.05)}px'><div style='font-weight:900;font-size:70px;line-height:1.05;letter-spacing:-2px;color:{ink}'>{title}</div>"
                f"<div style='margin-top:30px;background:#111;border:10px solid #3A3A3A;border-radius:24px;padding:24px 30px;box-shadow:0 24px 50px rgba(0,0,0,.35)'>"
                f"<div style='display:flex;gap:18px;font-family:Mono;font-size:28px;color:#9A9A9A;padding-bottom:10px'><div style='flex:1'>TREN</div><div style='width:150px;text-align:right'>+MENIT</div><div style='width:200px;text-align:right'>+RUPIAH</div></div>{rs}</div>{ft}</div>")
    return f

def calendar_page(month, day, weekday, lines, bg, ink, acc, title=None, ring='#9A9A9A'):
    """Kalender meja sobek: ring di atas, bulan merah, tanggal raksasa, catatan tulisan tangan di bawah."""
    def f(h):
        ls = "".join(f"<div style='font-family:Caveat;font-weight:700;font-size:54px;line-height:1.1;color:#2A2118'>{l}</div>" for l in lines)
        rings = "".join(f"<div style='width:26px;height:64px;border-radius:13px;background:{ring};box-shadow:inset 0 -6px 0 rgba(0,0,0,.25)'></div>" for _ in range(6))
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                + (f"<div style='{PAD};top:{int(h*.04)}px'><div style='font-weight:900;font-size:72px;line-height:1.04;letter-spacing:-2px;color:{ink}'>{title}</div></div>" if title else '')
                + f"<div style='{PAD};top:{int(h*.04)+(190 if title else 40)}px;transform:rotate(-2deg)'>"
                f"<div style='display:flex;justify-content:space-around;margin-bottom:-34px;position:relative;z-index:2'>{rings}</div>"
                f"<div style='background:#FFFDF7;border-radius:22px;overflow:hidden;box-shadow:0 24px 50px rgba(0,0,0,.28)'>"
                f"<div style='background:{acc};color:#fff;text-align:center;font-family:Anton;font-size:64px;letter-spacing:6px;padding:40px 0 10px'>{month}</div>"
                f"<div style='text-align:center;font-family:Anton;font-size:260px;line-height:1;color:#1D1B18;margin-top:10px'>{day}</div>"
                f"<div style='text-align:center;font-family:Mono;font-size:34px;color:#1D1B18;letter-spacing:4px'>{weekday}</div>"
                f"<div style='border-top:3px dashed #D8CFBF;margin:24px 40px 0;padding:18px 0 30px'>{ls}</div></div></div>")
    return f

def calculator(title, expr, result, note, bg, ink, acc):
    """Kalkulator HP/meja: layar LCD berisi rumus + hasil raksasa, tombol di bawah (dekorasi)."""
    def f(h):
        keys = "".join(f"<div style='height:96px;border-radius:24px;background:{'#FF9F0A' if k in '÷×−+=' else '#3A3A3C' if k.isdigit() or k in ',.' else '#A5A5A5'};color:{'#111' if k in 'AC±%' else '#fff'};display:flex;align-items:center;justify-content:center;font-weight:700;font-size:44px'>{k}</div>"
                       for k in ['AC','±','%','÷','7','8','9','×','4','5','6','−','1','2','3','+'])
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='{PAD};top:{int(h*.04)}px'><div style='font-weight:900;font-size:70px;line-height:1.05;letter-spacing:-2px;color:{ink}'>{title}</div>"
                f"<div style='margin-top:30px;background:#1C1C1E;border-radius:56px;padding:40px 36px 36px;box-shadow:0 26px 60px rgba(0,0,0,.35);transform:rotate(1.5deg)'>"
                f"<div style='text-align:right;font-family:MonoR;font-size:38px;color:#A5A5A5;line-height:1.3'>{expr}</div>"
                f"<div style='text-align:right;font-weight:300;font-size:150px;line-height:1.05;color:#fff;letter-spacing:-4px;white-space:nowrap'>{result}</div>"
                f"<div style='display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:26px'>{keys}</div></div>"
                f"<div style='font-family:Caveat;font-weight:700;font-size:58px;color:{ink};margin-top:30px;line-height:1.05'>{note}</div></div>")
    return f

def tarot_cards(title, cards, total, bg, ink, acc):
    """3 kartu tarot 'ramalan studio': tiap kartu angka romawi, simbol, nama, efek Rp."""
    def card(i, c, rot):
        num, sym, name, rp = c
        return (f"<div style='width:250px;background:#1D1630;border:6px solid #E8C877;border-radius:22px;padding:18px 16px 22px;color:#F6E7B8;text-align:center;transform:rotate({rot}deg);box-shadow:0 20px 40px rgba(0,0,0,.35)'>"
                f"<div style='font-family:Serif;font-size:40px'>{num}</div>"
                f"<div style='font-size:110px;line-height:1.2;margin:4px 0'>{sym}</div>"
                f"<div style='font-family:Serif;font-size:36px;line-height:1.05;min-height:76px'>{name}</div>"
                f"<div style='margin-top:12px;background:#E8C877;color:#1D1630;border-radius:12px;font-family:Anton;font-size:44px;padding:6px 4px'>{rp}</div></div>")
    def f(h):
        cs = "".join(card(i, c, r) for i, (c, r) in enumerate(zip(cards, (-6, 0, 6))))
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='{PAD};top:{int(h*.05)}px'><div style='font-family:SerifI;font-size:84px;line-height:1;color:{ink}'>{title}</div>"
                f"<div style='display:flex;gap:22px;margin-top:50px'>{cs}</div>"
                f"<div style='display:inline-block;margin-top:46px;background:{acc};color:#fff;font-family:Anton;font-size:66px;padding:8px 30px;transform:rotate(-2deg)'>{total}</div></div>")
    return f

def menu_board(title, items, note, bg, ink, chalk='#2B3A32'):
    """Papan menu kapur (gaya kafe): nama menu kiri, harga kanan dengan titik-titik, 1 item dilingkari 'paling laku'."""
    def f(h):
        rs = ""
        for name, desc, price, star in items:
            circ = "border:5px solid #FFE27A;border-radius:60px;padding:6px 20px;margin:-6px -20px" if star else ""
            badge = "<div style='font-family:Caveat;font-weight:700;font-size:44px;color:#FFE27A;margin-top:4px'>← paling sering dipilih</div>" if star else ""
            rs += (f"<div style='margin-top:30px'><div style='display:flex;align-items:baseline;gap:14px;{circ}'>"
                   f"<span style='font-family:Caveat;font-weight:700;font-size:64px;color:#F4F1E8'>{name}</span>"
                   f"<span style='flex:1;border-bottom:5px dotted rgba(244,241,232,.5);transform:translateY(-12px)'></span>"
                   f"<span style='font-family:Caveat;font-weight:700;font-size:64px;color:#F4F1E8;white-space:nowrap'>{price}</span></div>"
                   f"<div style='font-family:MonoR;font-size:30px;color:#CFCAB9'>{desc}</div>{badge}</div>")
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='{PAD};top:{int(h*.04)}px;background:{chalk};border:18px solid #8A5A35;border-radius:20px;padding:40px 44px 46px;box-shadow:0 24px 50px rgba(0,0,0,.35)'>"
                f"<div style='font-family:Caveat;font-weight:700;font-size:84px;color:#F4F1E8;text-align:center;line-height:1'>{title}</div>{rs}</div>"
                f"<div style='{PAD};top:{int(h*.04)+800}px;font-family:Caveat;font-weight:700;font-size:56px;color:{ink};line-height:1.05'>{note}</div>")
    return f

PALETTE.update({
 'plaid':  dict(bg='#2D5A3D', ink='#FFFFFF', acc='#FFC6D9'),
 'jan':    dict(bg='#F3EBDD', ink='#2A2118', acc='#D7263D'),
 'slate':  dict(bg='#DDE3EA', ink='#1B2533', acc='#2F6FDB'),
 'mystic': dict(bg='#2A1F45', ink='#F6E7B8', acc='#B8325E'),
 'cafe':   dict(bg='#EADFCB', ink='#3A2A1A', acc='#8A5A35'),
 'coral':  dict(bg='#FF7F6B', ink='#2A1414', acc='#FFE27A'),
 'moss':   dict(bg='#4F6B3A', ink='#F4F1E8', acc='#DCE8B5'),
 'cream':  dict(bg='#F6EEDF', ink='#2E2A22', acc='#C2416B'),
 'sky':    dict(bg='#CFE3F5', ink='#162A40', acc='#2F6FDB'),
})

# ===== komponen baru posts23 (28 Des): amplop angpao, rapor sekolah =====
def angpao(title, lines, total, bg, ink, note=None, red='#C8102E', gold='#E8C25A'):
    """Amplop angpao merah-emas, kartu rincian Rp nyembul dari atas amplop."""
    def f(h):
        ls = "".join(f"<div style='display:flex;justify-content:space-between;gap:18px;font-size:36px;padding:10px 0;border-bottom:2px dashed #E3D3B0'><span>{a}</span><span style='font-weight:800;white-space:nowrap'>{b}</span></div>" for a, b in lines)
        n = f"<div style='font-family:Caveat;font-weight:700;font-size:56px;color:{ink};margin-top:24px;line-height:1.05'>{note}</div>" if note else ''
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='{PAD};top:{int(h*.04)}px'><div style='font-weight:900;font-size:68px;line-height:1.05;letter-spacing:-2px;color:{ink}'>{title}</div>"
                f"<div style='position:relative;margin-top:30px'>"
                f"<div style='position:relative;z-index:1;margin:0 40px;background:#FFFBF0;color:#2A1A10;padding:30px 36px 150px;box-shadow:0 10px 24px rgba(0,0,0,.2);transform:rotate(-2deg)'>"
                f"<div style='font-family:Mono;font-size:30px;letter-spacing:3px;color:{red}'>ISI ANGPAO · CONTOH HITUNGAN</div>{ls}</div>"
                f"<div style='position:relative;z-index:2;margin-top:-130px;background:{red};border:6px solid {gold};border-radius:18px;padding:40px 36px 36px;box-shadow:0 24px 50px rgba(0,0,0,.35);text-align:center'>"
                f"<div style='position:absolute;left:0;right:0;top:0;height:70px;background:linear-gradient(135deg,transparent 49%,{gold} 49% 51%,transparent 51%),linear-gradient(225deg,transparent 49%,{gold} 49% 51%,transparent 51%);background-size:50% 100%;background-repeat:no-repeat;background-position:left,right;opacity:.8'></div>"
                f"<div style='display:inline-flex;width:120px;height:120px;border-radius:50%;border:6px solid {gold};color:{gold};font-family:Anton;font-size:52px;align-items:center;justify-content:center;margin-top:24px'>Rp</div>"
                f"<div style='font-family:Mono;font-size:32px;color:{gold};margin-top:16px;letter-spacing:2px'>{total[0]}</div>"
                f"<div style='font-family:Anton;font-size:120px;line-height:1.05;color:#FFF3D6;white-space:nowrap'>{total[1]}</div></div></div>{n}</div>")
    return f

def report_card(title, student, rows, note, bg, ink, red='#D7263D'):
    """Rapor sekolah: tabel mata pelajaran + nilai tulisan tangan (merah kalau < 6), catatan wali kelas."""
    def f(h):
        rs = "".join(f"<div style='display:flex;align-items:center;gap:16px;border-top:3px solid #2A2118;padding:12px 18px'>"
                     f"<div style='flex:1;font-weight:700;font-size:36px;line-height:1.15'>{a}</div>"
                     f"<div style='width:120px;text-align:center;font-family:Caveat;font-weight:700;font-size:78px;line-height:.9;color:{red if float(b) < 6 else '#1F5FBF'};{'border:5px solid '+red+';border-radius:50%' if float(b) < 6 else ''}'>{b}</div></div>" for a, b in rows)
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='{PAD};top:{int(h*.04)}px;background:#FBF8EE;color:#2A2118;padding:34px 38px 34px;box-shadow:0 22px 50px rgba(0,0,0,.25);transform:rotate(-1deg);background-image:linear-gradient(90deg,transparent 30px,rgba(215,38,61,.35) 30px 33px,transparent 33px)'>"
                f"<div style='font-family:Mono;font-size:30px;letter-spacing:3px;text-align:center'>LAPORAN HASIL BELAJAR</div>"
                f"<div style='font-family:Serif;font-size:66px;text-align:center;line-height:1.05;margin-top:6px'>{title}</div>"
                f"<div style='font-family:MonoR;font-size:30px;margin:14px 0 16px'>Nama: {student}</div>"
                f"<div style='border:3px solid #2A2118;border-top:none'>{rs}</div>"
                f"<div style='font-family:MonoR;font-size:28px;margin-top:20px'>Catatan wali kelas:</div>"
                f"<div style='font-family:Caveat;font-weight:700;font-size:60px;line-height:1.02;color:{red};transform:rotate(-2deg)'>{note}</div></div>")
    return f

# ===== 31 Des: cover foto besar full-bleed (engine3 polaroid hari-1 jeblok 94–127) =====
def photo_cover(photo, bg, ink, kicker, headline, big, bigc, note=None, pos='50% 50%', tape=None, tilt=None, size='cover'):
    """Cover: foto kuku full layar + gradasi gelap atas, kicker, headline sans 900 putih, angka Rp raksasa."""
    bigc = '#FFE14D'  # selalu kuning terang: aksen palet gelap nggak kebaca di atas foto
    def f(h):
        n = (f"<div style='font-family:Caveat;font-weight:700;font-size:64px;color:#fff;margin-top:14px;text-shadow:0 3px 12px rgba(0,0,0,.6)'>{note}</div>") if note else ''
        return (f"<div style=\"position:absolute;inset:0;background:{bg} url('{uri(photo)}') {pos}/{size} no-repeat\"></div>"
                f"<div style='position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.72) 0%,rgba(0,0,0,.45) 42%,rgba(0,0,0,0) 68%)'></div>"
                f"<div style='{PAD};top:{int(h*.06)}px'>"
                f"<div style='display:inline-block;background:{bigc};color:#111;font-family:Mono;font-size:32px;letter-spacing:2px;padding:6px 16px'>{kicker}</div>"
                f"<div style='font-weight:900;font-size:96px;line-height:1.02;letter-spacing:-3px;color:#fff;margin-top:24px;text-shadow:0 4px 18px rgba(0,0,0,.5)'>{headline}</div>"
                f"<div style='font-family:Anton;font-size:210px;line-height:1;color:{bigc};margin-top:18px;white-space:nowrap;text-shadow:0 6px 24px rgba(0,0,0,.45)'>{big}</div>{n}</div>")
    return f
def photo_cover_tag(photo, bg, ink, kicker, headline, tag_text, tag_sub, pos='50% 50%', tagc=None):
    return photo_cover(photo, bg, ink, kicker, headline, tag_text, '#FFD23F', tag_sub, pos=pos, size='170% auto')

# ===== komponen baru posts24 (1 Jan): tiket boarding pass, kartu stempel =====
def ticket(title, fields, big, bg, ink, acc='#E84A7F', head='TIKET · CONTOH HITUNGAN'):
    """Tiket/boarding pass: header warna, kolom info, sobekan bergerigi, angka besar di potongan tiket."""
    def f(h):
        fs = "".join(f"<div style='padding:14px 0;border-bottom:2px dashed #d9cbbd'><div style='font-family:MonoR;font-size:28px;color:#8a7a6a;letter-spacing:2px'>{a}</div><div style='font-weight:800;font-size:44px;line-height:1.1'>{b}</div></div>" for a, b in fields)
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='{PAD};top:{int(h*.04)}px'><div style='font-weight:900;font-size:68px;line-height:1.05;letter-spacing:-2px;color:{ink}'>{title}</div>"
                f"<div style='margin-top:28px;background:#FFFBF4;color:#2A2118;border-radius:26px;overflow:hidden;box-shadow:0 22px 50px rgba(0,0,0,.25);transform:rotate(-1.5deg)'>"
                f"<div style='background:{acc};color:#fff;font-family:Mono;font-size:30px;letter-spacing:3px;padding:18px 32px'>{head}</div>"
                f"<div style='padding:8px 32px 20px'>{fs}</div>"
                f"<div style='height:0;border-top:6px dotted {acc};margin:0 18px'></div>"
                f"<div style='padding:20px 32px 28px;display:flex;align-items:baseline;gap:18px'><div style='font-family:MonoR;font-size:30px'>{big[0]}</div><div style='font-family:Anton;font-size:120px;line-height:1;color:{acc};white-space:nowrap'>{big[1]}</div></div>"
                f"</div></div>")
    return f

def stamp_card(title, filled, total, caption, lines, bg, ink, acc='#C2416B', card='#FFF6EC'):
    """Kartu stempel/member: grid lingkaran, sebagian dicap, + keterangan."""
    def f(h):
        cols = 6 if total <= 12 else 10
        sz = 112 if cols == 6 else 70
        dots = "".join(f"<div style='width:{sz}px;height:{sz}px;border-radius:50%;border:4px {'solid' if i < filled else 'dashed'} {acc};background:{acc if i < filled else 'transparent'};color:#fff;display:flex;align-items:center;justify-content:center;font-family:Anton;font-size:{int(sz*.42)}px'>{'✓' if i < filled else ''}</div>" for i in range(total))
        ls = "".join(f"<div style='font-size:38px;line-height:1.3;margin-top:10px'>{l}</div>" for l in lines)
        return (f"<div style='position:absolute;inset:0;background:{bg};{GRAIN}'></div>"
                f"<div style='{PAD};top:{int(h*.04)}px'><div style='font-weight:900;font-size:68px;line-height:1.05;letter-spacing:-2px;color:{ink}'>{title}</div>"
                f"<div style='margin-top:28px;background:{card};color:#2A2118;border-radius:28px;padding:32px;box-shadow:0 22px 50px rgba(0,0,0,.22);transform:rotate(1deg)'>"
                f"<div style='font-family:Mono;font-size:30px;letter-spacing:3px;color:{acc}'>KARTU KLIEN LAMA</div>"
                f"<div style='display:grid;grid-template-columns:repeat({cols},{sz}px);gap:14px;margin:22px 0'>{dots}</div>"
                f"<div style='font-family:Caveat;font-weight:700;font-size:62px;color:{acc};line-height:1'>{caption}</div></div>"
                f"<div style='color:{ink};margin-top:26px'>{ls}</div></div>")
    return f
