"""Diagram SVG (penampang + skema hitung) untuk slide non-foto. Garis putih, ukuran kuning."""
Y = "#FFC72C"
W = 860

def _svg(h, body):
    return (f'<svg width="{W}" height="{h}" viewBox="0 0 {W} {h}" xmlns="http://www.w3.org/2000/svg" '
            f'style="font-family:Inter;font-weight:800">{body}</svg>')

def _t(x, y, s, size=38, c=Y, anchor="middle"):
    return f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" text-anchor="{anchor}">{s}</text>'

def _dimh(x1, x2, y, s):  # garis ukur horizontal
    return (f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{Y}" stroke-width="4"/>'
            f'<line x1="{x1}" y1="{y-14}" x2="{x1}" y2="{y+14}" stroke="{Y}" stroke-width="4"/>'
            f'<line x1="{x2}" y1="{y-14}" x2="{x2}" y2="{y+14}" stroke="{Y}" stroke-width="4"/>' + _t((x1 + x2) / 2, y - 18, s))

def _dimv(x, y1, y2, s, left=True):
    tx = x - 20 if left else x + 20
    return (f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{Y}" stroke-width="4"/>'
            f'<line x1="{x-14}" y1="{y1}" x2="{x+14}" y2="{y1}" stroke="{Y}" stroke-width="4"/>'
            f'<line x1="{x-14}" y1="{y2}" x2="{x+14}" y2="{y2}" stroke="{Y}" stroke-width="4"/>'
            + _t(tx, (y1 + y2) / 2 + 12, s, anchor="end" if left else "start"))

S = 'stroke="#fff" stroke-width="6" fill="rgba(255,255,255,.14)"'

def hollow(wlab, hlab, tlab, w=220, h=360):
    x, y = 330, 50
    b = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" {S}/>'
         f'<rect x="{x+22}" y="{y+22}" width="{w-44}" height="{h-44}" rx="6" fill="#0000" stroke="#fff" stroke-width="4" stroke-dasharray="10 8"/>')
    b += _dimh(x, x + w, y + h + 50, wlab) + _dimv(x - 40, y, y + h, hlab)
    b += f'<line x1="{x+w}" y1="{y+60}" x2="{x+w+90}" y2="{y+20}" stroke="{Y}" stroke-width="4"/>' + _t(x + w + 100, y + 30, tlab, anchor="start")
    return _svg(h + 120, b)

def wf_orient():
    def I(cx, cy, s, rot):
        g = (f'<g transform="translate({cx},{cy}) rotate({rot})">'
             f'<rect x="{-75*s}" y="{-75*s*2}" width="{150*s}" height="{18*s}" {S}/>'
             f'<rect x="{-75*s}" y="{75*s*2-18*s}" width="{150*s}" height="{18*s}" {S}/>'
             f'<rect x="{-9*s}" y="{-75*s*2+18*s}" width="{18*s}" height="{300*s-36*s}" {S}/></g>')
        return g
    b = I(220, 230, 0.85, 0) + I(640, 230, 0.85, 90)
    for cx in (220, 640):
        b += (f'<line x1="{cx}" y1="0" x2="{cx}" y2="60" stroke="{Y}" stroke-width="6"/>'
              f'<polygon points="{cx-16},50 {cx+16},50 {cx},76" fill="{Y}"/>')
    b += _t(220, 420, "BERDIRI", 44, "#fff") + _t(220, 470, "kaku ✓", 40) + _t(640, 420, "TIDUR", 44, "#fff") + _t(640, 470, "lentur ✗", 40)
    return _svg(490, b)

def cnp():
    x, y, H, B, L, t = 300, 40, 380, 160, 64, 18
    p = (f'M{x+B},{y+L} L{x+B},{y} L{x},{y} L{x},{y+H} L{x+B},{y+H} L{x+B},{y+H-L} '
         f'L{x+B-t},{y+H-L} L{x+B-t},{y+H-t} L{x+t},{y+H-t} L{x+t},{y+t} L{x+B-t},{y+t} L{x+B-t},{y+L} Z')
    b = f'<path d="{p}" {S}/>'
    b += _dimv(x - 40, y, y + H, "125") + _dimh(x, x + B, y + H + 50, "50") + _dimv(x + B + 40, y, y + L, "20", left=False)
    b += f'<line x1="{x+t/2}" y1="{y+H/2}" x2="{x+B+60}" y2="{y+H/2+40}" stroke="{Y}" stroke-width="4"/>' + _t(x + B + 70, y + H / 2 + 52, "tebal 2,3", anchor="start")
    return _svg(H + 110, b)

def siku(a="50", t="5"):
    x, y, A, T = 320, 40, 320, 40
    p = f'M{x},{y} L{x+T},{y} L{x+T},{y+A-T} L{x+A},{y+A-T} L{x+A},{y+A} L{x},{y+A} Z'
    b = f'<path d="{p}" {S}/>' + _dimv(x - 40, y, y + A, a) + _dimh(x, x + A, y + A + 50, a)
    b += f'<line x1="{x+T}" y1="{y+80}" x2="{x+T+120}" y2="{y+60}" stroke="{Y}" stroke-width="4"/>' + _t(x + T + 130, y + 72, f"tebal {t}", anchor="start")
    return _svg(A + 110, b)

def kolom():
    x, y, s = 290, 40, 300
    b = f'<rect x="{x}" y="{y}" width="{s}" height="{s}" {S}/>'
    b += f'<rect x="{x+40}" y="{y+40}" width="{s-80}" height="{s-80}" rx="16" fill="none" stroke="{Y}" stroke-width="6"/>'
    for cx in (x + 64, x + s - 64):
        for cy in (y + 64, y + s - 64):
            b += f'<circle cx="{cx}" cy="{cy}" r="20" fill="#fff"/>'
    b += _dimh(x, x + s, y + s + 50, "15 cm") + _dimv(x - 40, y, y + s, "15 cm")
    b += _t(x + s + 40, y + 74, "4 besi 10", 36, "#fff", "start") + _t(x + s + 40, y + 160, "begel besi 8", 36, Y, "start") + _t(x + s + 40, y + 204, "jarak 15 cm", 36, Y, "start")
    return _svg(s + 110, b)

def tiga():  # pipa, hollow, as
    b = (f'<circle cx="150" cy="170" r="110" {S}/><circle cx="150" cy="170" r="84" style="fill:var(--solid)" stroke="#fff" stroke-width="4"/>'
         f'<rect x="330" y="60" width="220" height="220" rx="10" {S}/><rect x="356" y="86" width="168" height="168" style="fill:var(--solid)" stroke="#fff" stroke-width="4"/>'
         f'<circle cx="720" cy="170" r="110" fill="#fff" stroke="#fff" stroke-width="6"/>')
    b += _t(150, 350, "PIPA", 44, "#fff") + _t(150, 400, "bulat, berongga", 32) + _t(440, 350, "HOLLOW", 44, "#fff") + _t(440, 400, "kotak, berongga", 32) + _t(720, 350, "AS", 44, "#fff") + _t(720, 400, "bulat, pejal", 32)
    return _svg(420, b)

def as_bulat():
    b = f'<circle cx="430" cy="200" r="160" fill="#fff"/>' + _dimh(270, 590, 420, "25 mm")
    return _svg(440, b)

def lewatan():
    b = (f'<rect x="40" y="120" width="560" height="34" rx="17" fill="#fff"/>'
         f'<rect x="300" y="170" width="520" height="34" rx="17" fill="#fff" opacity=".75"/>')
    for x in (330, 450, 570):
        b += f'<line x1="{x}" y1="104" x2="{x}" y2="220" stroke="{Y}" stroke-width="6"/>'
    b += _dimh(300, 600, 290, "lewatan ±40 × D")
    b += _t(430, 380, "D10 ≈ 40 cm · D13 ≈ 52 cm · D16 ≈ 64 cm", 34, "#fff")
    return _svg(410, b)

def plat_tebal():
    b = (f'<rect x="60" y="80" width="740" height="48" fill="rgba(255,255,255,.85)"/>' + _t(430, 60, "1,2 mm → ±28 kg / lembar", 38)
         + f'<rect x="60" y="250" width="740" height="60" fill="#fff"/>' + _t(430, 230, "1,5 mm → ±35 kg / lembar", 38)
         + _t(430, 380, "plat 4x8 kaki (±1,22 × 2,44 m)", 32, "#fff"))
    return _svg(400, b)

def teralis():
    x, y, w, h = 230, 30, 400, 480
    b = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#fff" stroke-width="10"/>'
    for i in range(1, 9):
        xx = x + i * w / 9
        b += f'<line x1="{xx}" y1="{y}" x2="{xx}" y2="{y+h}" stroke="#fff" stroke-width="7"/>'
    b += _dimh(x, x + w, y + h + 50, "100 cm") + _dimv(x - 40, y, y + h, "120 cm")
    b += _t(x + w + 30, y + 60, "8 jeruji", 34, Y, "start") + _t(x + w + 30, y + 104, "jarak ±11 cm", 34, Y, "start")
    return _svg(h + 110, b)

def bordes_lembar(L=90):
    x, y, W2, H2 = 110, 40, 640, 330  # 244 × 122 cm -> skala
    b = f'<rect x="{x}" y="{y}" width="{W2}" height="{H2}" {S}/>'
    pw = W2 * 25 / 244
    for i in range(1, 9):
        b += f'<line x1="{x+i*pw}" y1="{y}" x2="{x+i*pw}" y2="{y+H2*L/122}" stroke="{Y}" stroke-width="4"/>'
    b += f'<line x1="{x}" y1="{y+H2*90/122}" x2="{x+W2}" y2="{y+H2*L/122}" stroke="{Y}" stroke-width="4"/>'
    b += _dimh(x, x + W2, y + H2 + 50, "244 cm") + _dimv(x - 30, y, y + H2, "122")
    b += _t(x + W2 / 2, y + H2 * L / 122 / 2 + 14, f"9 potong 25 × {L} cm", 38, "#fff")
    return _svg(H2 + 110, b)

def rak():
    x, y, w, h = 250, 30, 360, 460
    b = ""
    for xx in (x, x + w):
        b += f'<line x1="{xx}" y1="{y}" x2="{xx}" y2="{y+h}" stroke="#fff" stroke-width="12"/>'
    for i in range(5):
        yy = y + 20 + i * (h - 40) / 4
        b += f'<line x1="{x}" y1="{yy}" x2="{x+w}" y2="{yy}" stroke="#fff" stroke-width="10"/>'
    b += f'<line x1="{x}" y1="{y+20}" x2="{x+w}" y2="{y+h-20}" stroke="{Y}" stroke-width="8"/><line x1="{x+w}" y1="{y+20}" x2="{x}" y2="{y+h-20}" stroke="{Y}" stroke-width="8"/>'
    b += _t(x + w + 30, y + h / 2, "bracing", 38, Y, "start") + _t(x + w + 30, y + h / 2 + 44, "silang", 38, Y, "start")
    return _svg(h + 40, b)
