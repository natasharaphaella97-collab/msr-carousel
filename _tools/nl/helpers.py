def item(n, title, line):
    return f"<div class='pad'><div class='bignum'>{n}</div><h1>{title}</h1><p>{line}</p></div>"
def ctx(tag, h1, h2):
    return f"<div class='pad'><div class='tag'>{tag}</div><h1>{h1}</h1><h2 style='margin-top:60px;color:#C2416B'>{h2}</h2></div>"
def cta(q, sub="Tulis di comment ↓"):
    return (f"<div class='pad' style='top:200px'><h1 style='font-size:120px'>{q}</h1>"
            f"<p style='font-weight:800;font-size:52px;margin-top:70px'>{sub}</p></div>")
def steps(title, lst):
    rows = "".join(f"<div class='row'{' style=\"margin-top:56px\"' if i==0 else ''}><div class='num'>{i+1}</div><div class='chk'>{t}</div></div>" for i,t in enumerate(lst))
    return f"<div class='pad'><h1 style='font-size:96px'>{title}</h1>{rows}</div>"
def hook2(big, small):
    # slide 2 = hook kedua (IG bisa nampilin ulang post mulai slide 2)
    # vertikal di tengah (agak naik 6% biar aman dari UI TikTok bawah)
    return (f"<div style='position:absolute;left:86px;right:110px;top:0;bottom:12%;display:flex;flex-direction:column;justify-content:center'>"
            f"<h1 style='font-size:112px'>{big}</h1>"
            f"<p style='font-weight:700;font-size:54px;margin-top:60px'>{small}</p></div>")
def levels(title, rows):
    # rows: [(label, detail, price)] -> tabel 3 level (slide visual non-foto)
    cards = "".join(
        f"<div style='display:flex;align-items:center;justify-content:space-between;gap:30px;background:#fff;border-radius:28px;padding:34px 40px;margin-top:30px;box-shadow:0 4px 18px rgba(0,0,0,.06)'>"
        f"<div><div style='font-weight:900;font-size:60px;letter-spacing:-1px'>{l}</div>"
        f"<div style='font-weight:600;font-size:36px;color:#6B5A55;margin-top:8px'>{d}</div></div>"
        f"<div style='font-weight:900;font-size:64px;color:#C2416B;white-space:nowrap'>{p}</div></div>"
        for l,d,p in rows)
    return f"<div class='pad'><h1 style='font-size:88px'>{title}</h1><div style='margin-top:40px'>{cards}</div></div>"
