# helpers untuk engine2.py (tampilan baru mulai posts21)
def hook(big, small):
    return (f"<div style='position:absolute;left:80px;right:162px;top:0;bottom:14%;display:flex;flex-direction:column;justify-content:center'>"
            f"<div style='font-weight:900;font-size:104px;line-height:1.06;letter-spacing:-3px'>{big}</div>"
            f"<div style='font-weight:700;font-size:52px;line-height:1.3;margin-top:56px'>{small}</div></div>")
def notes(title, lines, total=None, date="Notes"):
    # lines: [(teks, angka)] atau [teks]
    ls = "".join(f"<div class='ln'><span>{l[0]}</span><b>{l[1]}</b></div>" if isinstance(l, tuple) else f"<div class='ln'><span>{l}</span></div>" for l in lines)
    tot = f"<div class='tot'><span>{total[0]}</span><span>{total[1]}</span></div>" if total else ''
    return (f"<div class='pad' style='top:90px'><div class='note'><div class='top'><span>‹ {date}</span><span>Selesai</span></div>"
            f"<h3>{title}</h3>{ls}{tot}</div></div>")
def chat(label, msgs, verdict=None):
    # msgs: [('l'|'r', teks)]
    bs = "".join(f"<div class='bub {s}'>{t}</div>" for s,t in msgs)
    v = (f"<div class='card' style='background:#1E1A17;color:#fff;margin-top:44px'><div style='font-weight:700;font-size:34px;opacity:.8'>{verdict[0]}</div>"
         f"<div style='font-weight:900;font-size:72px;letter-spacing:-2px;margin-top:6px'>{verdict[1]}</div></div>") if verdict else ''
    return f"<div class='pad' style='top:90px'><div class='pill'>{label}</div>{bs}{v}</div>"
def versus(title, a, b, note=None):
    # a/b: (label, angka, ket)
    def box(x, hi):
        bg = "var(--acc)" if hi else "#fff"
        return (f"<div class='card' style='background:{'#1E1A17' if hi else '#fff'};color:{'#fff' if hi else '#1E1A17'}'>"
                f"<div style='font-weight:700;font-size:38px;opacity:.8'>{x[0]}</div>"
                f"<div style='font-weight:900;font-size:110px;letter-spacing:-4px;line-height:1.05;margin-top:6px'>{x[1]}</div>"
                f"<div style='font-weight:800;font-size:42px;margin-top:8px'>{x[2]}</div></div>")
    n = f"<div style='font-weight:700;font-size:44px;line-height:1.3;margin-top:40px'>{note}</div>" if note else ''
    return f"<div class='pad' style='top:90px'><div style='font-weight:900;font-size:80px;line-height:1.06;letter-spacing:-2px'>{title}</div>{box(a,False)}{box(b,True)}{n}</div>"
def ask(q, sub="Tulis jawabanmu di comment ↓"):
    return (f"<div style='position:absolute;left:80px;right:162px;top:0;bottom:16%;display:flex;flex-direction:column;justify-content:center'>"
            f"<div style='font-weight:900;font-size:112px;line-height:1.06;letter-spacing:-3px'>{q}</div>"
            f"<div class='pill' style='align-self:flex-start;margin-top:60px;font-size:40px'>{sub}</div></div>")
THEMES = {
 'cherry': dict(bg='#C2416B', ink='#FFFFFF', acc='#FFE14D', accink='#1E1A17'),
 'navy':   dict(bg='#1F2A44', ink='#FFFFFF', acc='#FF8FB1', accink='#1E1A17'),
 'butter': dict(bg='#FFE7A3', ink='#1E1A17', acc='#C2416B', accink='#FFFFFF'),
 'mint':   dict(bg='#BFE8D4', ink='#12312A', acc='#C2416B', accink='#FFFFFF'),
 'lilac':  dict(bg='#D9CCF5', ink='#231A3D', acc='#7A3FD1', accink='#FFFFFF'),
 'ink':    dict(bg='#151515', ink='#FFFFFF', acc='#D9F26A', accink='#151515'),
 'blush':  dict(bg='#F7D6DF', ink='#3A1C26', acc='#C2416B', accink='#FFFFFF'),
 'sage':   dict(bg='#DDE5CF', ink='#26301C', acc='#5B6F3A', accink='#FFFFFF'),
 'peach':  dict(bg='#FFD9C2', ink='#3B1F12', acc='#E0562B', accink='#FFFFFF'),
}
