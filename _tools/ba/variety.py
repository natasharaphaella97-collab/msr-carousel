"""Variasi foto & layout (Nana 11 Des: "gambarnya ganti-ganti biar nggak bosen").
- Foto per kategori, tiap foto maks 2x/minggu per akun, cover unik per minggu, foto sama tidak 2x dalam 1 post.
- Layout: A foto penuh (cover), B blok warna atas + foto bawah 44% (slide teks pendek / CTA), C latar polos bergaris (slide tabel/kartu).
Dipakai week7.py (BA) dan srj_w1.py (SRJ) lewat transform()."""
import re, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
BAD = {"n-batoko-0.jpg", "besibeton-gudang.jpg", "hollow-ukuran.jpg", "kawatram-3.jpg", "plat-galvanis.jpg", "wf-1.jpg"}
def _all(): return sorted(f for f in os.listdir(f"{HERE}/img") if f.endswith(".jpg") and f not in BAD)
def cat_of(f):
    if f == "n-truk-2.jpg": return "pickup"  # pickup isi plat bordes
    for c in ("batoko", "srjtoko", "sikulubang", "kawatram", "expanded", "hollow", "plat", "wf", "unp", "truk", "rak"):
        if c in f: return c
    return "rak"
GEN = ["rak", "truk"]
SLUGCAT = [("pengiriman", ["truk", "rak"]), ("hollow", ["hollow"]), ("pagar", ["hollow"]), ("pengerjaan", ["plat", "rak", "sikulubang"]),
           ("unp", ["unp", "wf", "rak"]), ("cnp", ["rak", "unp", "wf"]), ("wf", ["wf", "rak"]), ("bordes", ["plat", "pickup"]),
           ("plat", ["plat", "truk", "rak"]), ("wiremesh", ["kawatram", "expanded", "rak"]), ("kawat", ["kawatram", "expanded"]),
           ("siku", ["sikulubang"]), ("diameter", ["toko", "rak", "truk"]), ("proyek", ["truk", "rak", "wf"]), ("sama-aja", ["rak", "sikulubang", "kawatram"]),
           ("beda-nama", ["rak", "sikulubang", "kawatram"])]
CSS = """
.bgB{top:auto;height:44%}
.shB{position:absolute;inset:0;background:linear-gradient(180deg,var(--solid) 0%,var(--solid) 54%,rgba(0,0,0,0) 70%,rgba(0,0,0,.35) 100%)}
.shC{position:absolute;inset:0;background:repeating-linear-gradient(135deg,rgba(255,255,255,.035) 0 28px,rgba(255,255,255,0) 28px 56px),var(--solid)}
"""
class Picker:
    def __init__(self, account):
        self.acc = account; self.use = collections.Counter(); self.covers = set()
        pool = _all()
        if account == "ba": pool = [f for f in pool if "srjtoko" not in f]
        else: pool = [f for f in pool if "batoko" not in f]
        self.by = collections.defaultdict(list)
        for f in pool: self.by[cat_of(f)].append(f)
    def cats(self, slug):
        for k, c in SLUGCAT:
            if k in slug:
                st = "batoko" if self.acc == "ba" else "srjtoko"
                c = [st if x == "toko" else x for x in c]
                return c + GEN + [st]
        return GEN
    def pick(self, slug, used, cover=False, avoid=(), strict=False):
        if cover:  # cover harus sesuai topik: unik dulu, kalau habis boleh ulang dari kategori utama
            cs = self.cats(slug)[:2]
            for allow_rep in (False, True):
                for c in cs:
                    cand = [f for f in self.by[c] if f not in avoid and (allow_rep or f not in self.covers)]
                    if cand:
                        f = min(cand, key=lambda x: (x in self.covers, self.use[x], x)); self.use[f] += 1; self.covers.add(f); return f
        for maxu in (1, 2, 3):
            for c in self.cats(slug):
                cand = [f for f in self.by[c] if f not in used and f not in avoid and self.use[f] < maxu and not (cover and f in self.covers)]
                if cand:
                    f = min(cand, key=lambda x: (self.use[x], x)); self.use[f] += 1
                    if cover: self.covers.add(f)
                    return f
        if strict: return None  # 13 Des: foto nggak nyambung (kawat ram di post besi beton) -> pakai latar polos
        rest = [f for c, fs in self.by.items() if c not in ("batoko", "srjtoko") for f in fs if f not in used and f not in avoid]
        f = min(rest, key=lambda x: (self.use[x], x)); self.use[f] += 1
        return f
RX = re.compile(r'<div class=bg style="background-image:url\(([^)]*/img/)[^)]*\);background-position:[^"]*"></div><div class=sh></div>')
def _plain(s): return re.sub(r"<[^>]+>", "", s)
def transform(slug, slides, picker, avoid_cover=()):
    out, used = [], set()
    n = len(slides)
    for i, s in enumerate(slides):
        m = RX.search(s)
        if not m: out.append(s); continue
        base = m.group(1)
        if i == 0:
            f = picker.pick(slug, used, cover=True, avoid=avoid_cover); used.add(f)
            new = f'<div class=bg style="background-image:url({base}{f});background-position:center"></div><div class=sh></div>'
        elif "class=card" in s:
            new = '<div class=shC></div>'
        elif "class=card" not in s and i != n - 1 and i % 3 == 2:
            new = '<div class=shC></div>'
        elif i == n - 1 or i % 3 == 1:
            f = picker.pick(slug, used, strict=True); used.add(f)
            new = f'<div class="bg bgB" style="background-image:url({base}{f});background-position:center"></div><div class=shB></div>' if f else '<div class=shC></div>'
        else:
            f = picker.pick(slug, used, strict=True); used.add(f)
            new = f'<div class=bg style="background-image:url({base}{f});background-position:center"></div><div class=sh></div>' if f else '<div class=shC></div>'
        out.append(s[:m.start()] + new + s[m.end():])
    return out
def cover_of(slides):
    m = re.search(r"/img/([^)]*)\)", slides[0]); return m.group(1) if m else None
