"""21-29 Nov 10:00 slot rewritten to the viral formula: 4 confusing PAIRS + 'pas belanja' hook."""
import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from lib import cover, slide, IMG, CSS, ROOT, prep
from posts_week4 import cta, A, CTA_IG
from playwright.sync_api import sync_playwright

def pair(n, a, b, pa, pb):
    return slide(f"ISTILAH {n}", f"<span class=y>{a}</span> vs <span class=y>{b}</span>", f"<p>{a} = {pa}</p><p>{b} = {pb}</p>")

def make(topic, ph, pos, pairs):
    s = [cover(f"Istilah {topic} biar <span class=y>nggak bingung</span> pas belanja", "Tukang ngomong apa, kamu langsung ngerti.", ph, pos)]
    s += [pair(i, *p) for i, p in enumerate(pairs, 1)]
    opts = ", ".join(f"{p[0]}/{p[1]}" for p in pairs[:3]) + f", atau {pairs[3][0]}/{pairs[3][1]}?"
    s.append(cta("Dari 4 ini, mana yang <span class=y>baru kamu tahu?</span>", opts, "rack.jpg"))
    return s

def tt_cap(topic, pairs):
    lines = "\n".join(f"• {a} vs {b}: {pa.rstrip('.')} / {pb.rstrip('.')}" for a, b, pa, pb in pairs)
    return f"Istilah {topic} yang sering muncul pas belanja:\n{lines}\n\nDari 4 ini, mana yang baru kamu tahu? 👇"

def ig_cap(hook, pairs, ask):
    lines = "\n".join(f"{a} vs {b}: {pa.rstrip('.')}, sedangkan {pb[0].lower()+pb[1:].rstrip('.')}." for a, b, pa, pb in pairs)
    return f"{hook}\n\n{lines}\n\n{ask} {CTA_IG}"

P = []
def add(d, slug, topic, ph, pos, label, hook, ask, tags, pairs):
    assert tags.count("#") == 3 and len(pairs) == 4
    P.append(dict(date=d, slug=f"{d}-{slug}", slides=make(topic, ph, pos, pairs), label=label,
                  title=f"Istilah {topic} biar nggak bingung pas belanja",
                  tt=tt_cap(topic, pairs), ig=ig_cap(hook, pairs, ask), tags=tags))

add("2026-11-21", "istilah-hollow", "hollow", "rack.jpg", "center 85%", "BEDAH HOLLOW",
 "Hollow terlihat sama, isinya bisa beda jauh.", "Butuh hollow untuk proyekmu?", "#hollowsidoarjo #tokobesisurabaya #kanopisidoarjo", [
 ("2x4", "4x4", "penampang 2 × 4 cm, biasa buat rangka plafon.", "penampang 4 × 4 cm, buat pagar dan teralis."),
 ("Tebal 0,8", "tebal 1,6", "dinding tipis, ringan dan murah.", "dinding tebal, lebih kaku dan lebih mahal."),
 ("Hitam", "galvanis", "tanpa lapisan, perlu dicat biar nggak karat.", "berlapis seng, lebih tahan karat."),
 ("Hollow", "besi kotak", "berongga di dalam, ringan.", "padat (pejal), berat dan kokoh."),
])

add("2026-11-22", "istilah-pipa", "pipa", "coils.jpg", "center", "BEDAH PIPA",
 "Salah sebut sambungan pipa, barangnya nggak masuk.", "Butuh pipa dan sambungannya?", "#pipagalvanissidoarjo #tokobesisurabaya #pipabesisidoarjo", [
 ("Pipa hitam", "galvanis", "polos, buat rangka yang dilas dan dicat.", "berlapis seng, buat air dan luar ruangan."),
 ("Inch", "mm", "nama ukuran pipa, bukan diameter luarnya.", "ukuran asli. Pipa 1 inch luarnya sekitar 33 mm."),
 ("Sok", "knee", "sambungan lurus dua pipa.", "sambungan belok siku."),
 ("Tee", "verlop", "sambungan cabang tiga arah.", "sambungan pengecil ukuran pipa."),
])

add("2026-11-23", "istilah-profil-baja", "profil baja", "gudang.jpg", "center", "BEDAH PROFIL",
 "Profil baja mirip-mirip, fungsinya beda.", "Butuh WF, H-beam, CNP, UNP, atau siku?", "#besiwfsidoarjo #unpsurabaya #tokobesisidoarjo", [
 ("WF", "H-beam", "sayapnya lebih sempit dari tingginya.", "lebar sayap hampir sama dengan tingginya."),
 ("CNP", "UNP", "ada bibir di ujung, tipis dan ringan.", "tanpa bibir, tebal dan kaku."),
 ("Siku 40x40", "siku 40x60", "sama kaki, dua sisi sama panjang.", "tidak sama kaki, satu sisi lebih lebar."),
 ("Siku tebal 3", "tebal 4", "lebih ringan, buat rak dan teralis.", "lebih kuat, buat rangka yang nahan beban."),
])

add("2026-11-24", "istilah-transaksi", "transaksi toko besi", "truck.jpg", "center 45%", "BEDAH TRANSAKSI",
 "Pahami istilah transaksi sebelum membandingkan harga.", "Mau cek harga dan stok?", "#hargabesisidoarjo #tokobesisurabaya #besibetonsidoarjo", [
 ("Per batang", "per kg", "harga satu lonjor utuh.", "harga dihitung dari beratnya."),
 ("Loco", "franco", "harga di toko, belum termasuk antar.", "harga sudah termasuk antar ke lokasi."),
 ("Ready", "inden", "barang ada, bisa langsung diambil.", "pesan dulu, tunggu barang datang."),
 ("Lonjor", "potong", "beli batang utuh.", "batang dipotong sesuai ukuran yang diminta."),
])

add("2026-11-25", "istilah-tulangan", "tulangan", "coils_zoom.jpg", "center", "BEDAH TULANGAN",
 "Istilah tulangan menentukan apa yang kamu beli.", "Butuh besi beton SNI?", "#besibetonsnisidoarjo #tokobesisurabaya #bangunrumahsidoarjo", [
 ("Tulangan utama", "begel", "besi memanjang yang nahan beban.", "besi kecil yang melingkari tulangan utama."),
 ("Stek", "overlap", "besi yang disisakan nongol buat disambung.", "panjang tumpang tindih di sambungan."),
 ("Besi rakit", "wiremesh", "besi beton diikat satu per satu.", "lembaran besi yang sudah dilas pabrik."),
 ("BjTS 280", "BjTS 420", "kelas kuat leleh lebih rendah.", "kelas kuat leleh lebih tinggi."),
])

add("2026-11-26", "istilah-kawat", "kawat", "coils.jpg", "center", "BEDAH KAWAT",
 "Kawat banyak jenisnya. Sebut yang tepat.", "Butuh bendrat atau wiremesh?", "#bendratsurabaya #wiremeshsidoarjo #tokobesisidoarjo", [
 ("Bendrat", "kawat las", "kawat pengikat besi beton.", "batang buat ngelas, disebut juga elektroda."),
 ("Wiremesh", "BRC", "lembaran besi las untuk dak dan lantai.", "sebenarnya nama merek, sering dipakai untuk wiremesh."),
 ("Kawat harmonika", "kawat duri", "anyaman kotak buat pagar.", "kawat berduri buat pengaman di atas pagar."),
 ("Kawat hitam", "kawat galvanis", "tanpa lapisan.", "berlapis seng, lebih tahan karat."),
])

add("2026-11-27", "istilah-atap-kanopi", "atap kanopi", "rack.jpg", "center 85%", "BEDAH KANOPI",
 "Pilih atap dulu, baru tentukan rangkanya.", "Butuh rangka kanopi?", "#kanopisurabaya #hollowsidoarjo #tokobesisidoarjo", [
 ("Spandek", "galvalum", "bentuk lembaran gelombangnya.", "jenis lapisan bajanya. Spandek bisa berbahan galvalum."),
 ("Polikarbonat", "uPVC", "tembus cahaya dan ringan.", "lebih senyap dan adem."),
 ("Gording", "reng", "batang tempat atap ditumpu.", "batang kecil tempat genteng dikaitkan."),
 ("Talang", "listplang", "saluran air di ujung atap.", "papan penutup ujung atap."),
])

add("2026-11-28", "istilah-baja-berat", "baja berat", "gudang.jpg", "center", "BEDAH BAJA",
 "Baca penawaran gudang baja dengan istilah yang benar.", "Butuh WF, plat, atau angkur?", "#besiwfsurabaya #platbesisidoarjo #kontraktorsidoarjo", [
 ("Hot rolled", "cold formed", "dibentuk panas di pabrik, misal WF dan UNP.", "dibentuk dingin dari plat, misal CNP."),
 ("Base plate", "angkur", "plat di kaki kolom.", "baut tanam yang ngiket plat ke pondasi."),
 ("Bracing", "trekstang", "besi silang penahan angin di rangka.", "besi bulat pengikat antar gording."),
 ("Kolom", "rafter", "tiang tegak gudang.", "balok miring penopang atap."),
])

add("2026-11-29", "istilah-plafon", "plafon", "rack.jpg", "center", "BEDAH PLAFON",
 "Plafon rapi berawal dari rangka yang tepat.", "Butuh hollow untuk rangka plafon?", "#hollowsurabaya #plafonsidoarjo #tokobesisidoarjo", [
 ("Gypsum", "GRC", "papan plafon buat dalam ruangan.", "papan semen yang lebih tahan air, buat teras."),
 ("Hollow 2x4", "hollow 4x4", "rangka anak plafon.", "rangka induk plafon."),
 ("Rangka", "penggantung", "kerangka tempat papan dipasang.", "pengikat rangka ke atas biar nggak melendut."),
 ("Plafon datar", "drop ceiling", "satu bidang rata.", "plafon bertingkat, sering buat lampu tersembunyi."),
])

if __name__ == "__main__":
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for h, pre in ((1440, "tt"), (1350, "ig")):
            pg = b.new_page(viewport={"width": 1080, "height": h})
            for p in P:
                out = ROOT / "week" / p["slug"]; out.mkdir(parents=True, exist_ok=True)
                for i, body in enumerate(p["slides"], 1):
                    if pre == "ig": body = body.replace("TOKO BESI BINTANG ABADI", p["label"])
                    f = out / "_t.html"
                    f.write_text(f"<html><head><style>{CSS}</style></head><body style='--h:{h}px'>{prep(body, i)}</body></html>")
                    pg.goto(f"file://{f}"); pg.wait_for_timeout(100)
                    pg.screenshot(path=str(out / f"{pre}-{i}.jpg"), type="jpeg", quality=92)
                    if pre == "tt": pg.screenshot(path=str(out / f"{pre}-{i}.png"))
                f.unlink()
            pg.close()
        b.close()
    print("ok", len(P))
