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
