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
