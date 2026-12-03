"""7-13 Dec. 10:00 = pair formula (TT + IG/FB). 18:30 = tebak-dengan-jawaban (best: tebak berat 1046 views) + salah kaprah dengan angka (pola video terbaik)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from lib import cover, slide, rows, CSS, ROOT, prep
from posts_week4 import cta, pt, A
from posts_week4b import make, tt_cap, ig_cap
from playwright.sync_api import sync_playwright

P = []
def add(d, slug, topic, ph, pos, label, hook, ask, tags, pairs):
    assert tags.count("#") == 3 and len(pairs) == 4
    P.append(dict(date=d, time="10:00", slug=f"{d}-{slug}", slides=make(topic, ph, pos, pairs), label=label,
                  title=f"Istilah {topic} biar nggak bingung pas belanja",
                  tt=tt_cap(topic, pairs), ig=ig_cap(hook, pairs, ask), tags=tags))

def tebak(d, slug, title, sub, qhead, opts, ahead, table, note, use, tt, tags, ph="coils.jpg"):
    s = [cover(title, sub, ph),
         slide("TEBAK DULU", qhead, rows(opts) + "<p class=s>Jawabannya di slide berikut.</p>"),
         slide("JAWABAN", ahead, rows(table) + f"<p class=s>{note}</p>"),
         slide("GUNANYA", use[0], f"<p>{use[1]}</p>"),
         cta("Tadi kamu jawab <span class=y>A, B, atau C?</span>", "Jujur ya 😄")]
    P.append(dict(date=d, time="18:30", slug=f"{d}-{slug}", slides=s, label=None, title=title.replace("<span class=y>", "").replace("</span>", ""), tt=tt, ig=None, tags=tags))

def kaprah(d, slug, title, sub, salah, fakta, cek, q, qsub, tt, tags, ph="rack.jpg"):
    s = [cover(title, sub, ph),
         pt("SALAH KAPRAH", salah[0], salah[1]),
         pt("FAKTANYA", fakta[0], fakta[1], fakta[2]),
         pt("CARA CEK", cek[0], cek[1]),
         cta(q, qsub)]
    P.append(dict(date=d, time="18:30", slug=f"{d}-{slug}", slides=s, label=None, title=title.replace("<span class=y>", "").replace("</span>", ""), tt=tt, ig=None, tags=tags))

# ---- 10:00 pair posts ----
add("2026-12-07", "istilah-plat-2", "plat part 2", "bordes.jpg", "center 70%", "BEDAH PLAT",
 "Plat dipilih dari fungsi, lapisan, lalu tebal.", "Butuh plat untuk proyekmu?", "#platbesisidoarjo #platbordessurabaya #tokobesisidoarjo", [
 ("Plat lembaran", "plat potong", "satu lembar utuh 4x8 kaki.", "dipotong sesuai ukuran yang diminta."),
 ("Plat bordes", "plat expanded", "motif timbul, permukaan tertutup.", "berlubang wajik, air dan udara tembus."),
 ("Plat hitam", "plat stainless", "besi biasa, perlu dicat.", "tahan karat, harganya jauh lebih mahal."),
 ("Galvanis", "galvalum", "lapisan seng.", "lapisan aluminium dan seng."),
])
add("2026-12-08", "istilah-besi-beton-3", "besi beton part 3", "coils_zoom.jpg", "center", "BEDAH BESI",
 "Besi beton yang tepat dimulai dari istilah yang tepat.", "Butuh besi beton SNI?", "#besibetonsnisidoarjo #tokobesisurabaya #bangunrumahsidoarjo", [
 ("Besi lurus", "besi tekuk", "batang utuh 12 m.", "sudah dipotong dan ditekuk sesuai bentuk."),
 ("SNI", "non-SNI", "lolos standar, ada tulisan timbul.", "mutu tidak terjamin."),
 ("Begel kotak", "begel spiral", "melingkari kolom persegi.", "melilit kolom bulat atau bore pile."),
 ("Kait 90°", "kait 135°", "ujung begel ditekuk siku.", "ujung ditekuk masuk ke dalam, lebih kuat menahan."),
])
add("2026-12-09", "istilah-ukuran", "ukuran", "rack.jpg", "center 85%", "BEDAH UKURAN",
 "Satu satuan salah, barangnya salah.", "Mau cek ukuran yang kamu butuhkan?", "#tokobesisidoarjo #hollowsurabaya #besibetonsidoarjo", [
 ("Kaki", "meter", "plat 4x8 kaki = ±1,22 × 2,44 m.", "satuan panjang yang biasa kita pakai."),
 ("Diameter", "tebal", "lebar penampang bulat, buat besi beton dan pipa.", "tebal dinding, buat hollow, plat, dan siku."),
 ("6 m", "12 m", "panjang umum hollow, siku, pipa.", "panjang umum besi beton."),
 ("Kg/m", "kg/batang", "berat per meter.", "berat satu batang utuh."),
])
add("2026-12-10", "istilah-carport", "carport", "rack.jpg", "center", "BEDAH CARPORT",
 "Carport yang kokoh dimulai dari rangka yang tepat.", "Butuh rangka carport?", "#kanopisidoarjo #besiwfsurabaya #tokobesisidoarjo", [
 ("Carport", "kanopi", "atap tempat parkir mobil.", "atap peneduh teras atau jendela."),
 ("Kantilever", "bertiang", "tanpa tiang depan, ditopang dari belakang.", "pakai tiang di depan."),
 ("Tiang tunggal", "tiang ganda", "satu tiang di tengah.", "dua tiang di kiri dan kanan."),
 ("Atap datar", "atap miring", "kemiringan kecil, perlu talang yang rapi.", "air turun lebih cepat."),
])
add("2026-12-11", "istilah-sambungan", "sambungan besi", "coils.jpg", "center", "BEDAH SAMBUNGAN",
 "Rangka kuat bergantung pada sambungannya.", "Butuh plat, baut, atau angkur?", "#platbesisurabaya #kontraktorsidoarjo #tokobesisidoarjo", [
 ("Sambung las", "sambung baut", "permanen.", "bisa dibongkar pasang."),
 ("Lewatan", "las sambung", "besi beton ditumpuk lalu diikat.", "besi disambung dengan dilas."),
 ("Plat sambung", "plat buhul", "plat penghubung dua batang lurus.", "plat penghubung di titik pertemuan rangka."),
 ("Angkur", "dynabolt", "dipasang sebelum beton dicor.", "dipasang setelah beton jadi."),
])
add("2026-12-12", "istilah-mezanin", "mezanin", "gudang.jpg", "center", "BEDAH MEZANIN",
 "Tambah lantai di dalam ruangan perlu rangka yang tepat.", "Butuh WF, CNP, atau plat bordes?", "#besiwfsidoarjo #platbordessurabaya #tokobesisidoarjo", [
 ("Mezanin", "lantai 2", "lantai tambahan di dalam ruangan yang tinggi.", "lantai penuh di atas bangunan."),
 ("Lantai bordes", "lantai cor", "plat besi langsung diinjak.", "bondek atau bekisting lalu dicor."),
 ("CNP tunggal", "CNP double", "satu batang.", "dua batang dirangkap biar lebih kuat."),
 ("Kolom WF", "kolom hollow", "buat beban berat.", "buat beban ringan."),
])
add("2026-12-13", "istilah-pagar-2", "pagar part 2", "rack.jpg", "center 85%", "BEDAH PAGAR",
 "Pilih pagar dari fungsi, bukan cuma tampilan.", "Butuh bahan pagar?", "#pagarbesisidoarjo #hollowsurabaya #tokobesisidoarjo", [
 ("Pagar hollow", "pagar tempa", "garis lurus, rapi.", "besi pejal ditekuk jadi ornamen."),
 ("Pagar panel", "kawat harmonika", "jaring kawat las yang kaku.", "anyaman kawat yang lentur."),
 ("Rolling door", "folding gate", "pintu lembaran yang digulung ke atas.", "pintu besi yang dilipat ke samping."),
 ("Minimalis", "klasik", "garis lurus sederhana.", "banyak lengkung dan ornamen."),
])

# ---- 18:30 tebak (with answer) ----
tebak("2026-12-07", "tebak-berat-hollow", "Tebak: hollow 4x4 <span class=y>1 batang</span> beratnya berapa?", "Tebal 1,6 mm, panjang 6 m. Tebak dulu, baru geser.",
 "Hollow <span class=y>4x4 tebal 1,6</span>", [("A", "±6 kg"), ("B", "±11,6 kg"), ("C", "±20 kg")],
 "Berat teoritis <span class=y>per batang 6 m</span>", [("Tebal 1,2", "±8,8 kg"), ("Tebal 1,6", "±11,6 kg"), ("Tebal 2,0", "±14,3 kg")],
 "Hollow 4x4, berat teoritis.", ("Buat <span class=y>cek</span> tebalnya", "Timbang 1 batang. Kalau jauh di bawah angka ini, kemungkinan lebih tipis dari yang disebut."),
 "Hollow 4x4 tebal 1,6 mm, panjang 6 m, beratnya berapa?\nA. ±6 kg\nB. ±11,6 kg\nC. ±20 kg\n\nJawabannya di slide 3. Tadi kamu jawab apa? 👇", "#hollowsidoarjo #tokobesisurabaya #pagarbesisidoarjo")
tebak("2026-12-08", "tebak-berat-plat", "Tebak: <span class=y>1 lembar</span> plat besi beratnya berapa?", "Ukuran 4x8 kaki, tebal 2 mm. Tebak dulu, baru geser.",
 "Plat <span class=y>4x8 tebal 2 mm</span>", [("A", "±20 kg"), ("B", "±47 kg"), ("C", "±90 kg")],
 "Berat teoritis <span class=y>per lembar</span>", [("1,2 mm", "±28 kg"), ("2 mm", "±47 kg"), ("3 mm", "±70 kg"), ("5 mm", "±117 kg")],
 "Plat 4x8 kaki (±1,22 × 2,44 m), berat teoritis.", ("Buat <span class=y>atur angkut</span>", "Plat tebal berat, siapkan orang dan kendaraan yang cukup."),
 "1 lembar plat 4x8 kaki tebal 2 mm, beratnya berapa?\nA. ±20 kg\nB. ±47 kg\nC. ±90 kg\n\nJawabannya di slide 3. Tadi kamu jawab apa? 👇", "#platbesisidoarjo #tokobesisurabaya #platbordessidoarjo", "bordes.jpg")
tebak("2026-12-10", "tebak-batang-per-ton", "Tebak: <span class=y>1 ton</span> besi 10 isinya berapa batang?", "Besi full, panjang 12 m. Tebak dulu, baru geser.",
 "Besi <span class=y>10 mm per ton</span>", [("A", "±50 batang"), ("B", "±135 batang"), ("C", "±300 batang")],
 "Jumlah teoritis <span class=y>per ton</span>", [("8 mm", "±211 batang"), ("10 mm", "±135 batang"), ("12 mm", "±94 batang"), ("16 mm", "±53 batang")],
 "Besi full, panjang 12 m, berat teoritis.", ("Buat <span class=y>hitung</span> kiriman", "Beli per ton? Cocokkan jumlah batangnya saat barang datang."),
 "1 ton besi beton 10 mm full isinya berapa batang?\nA. ±50 batang\nB. ±135 batang\nC. ±300 batang\n\nJawabannya di slide 3. Tadi kamu jawab apa? 👇", "#besibetonsnisidoarjo #hargabesisurabaya #tokobesisidoarjo")
tebak("2026-12-12", "tebak-berat-siku", "Tebak: besi siku <span class=y>1 batang</span> beratnya berapa?", "Siku 40x40 tebal 4 mm, panjang 6 m. Tebak dulu, baru geser.",
 "Siku <span class=y>40x40x4</span>", [("A", "±7 kg"), ("B", "±14,5 kg"), ("C", "±25 kg")],
 "Berat teoritis <span class=y>per batang 6 m</span>", [("30x30x3", "±8 kg"), ("40x40x4", "±14,5 kg"), ("50x50x5", "±22,6 kg")],
 "Siku sama kaki, berat teoritis.", ("Buat <span class=y>cek</span> tebalnya", "Siku tipis lebih ringan. Timbang kalau ragu."),
 "Besi siku 40x40x4, panjang 6 m, beratnya berapa?\nA. ±7 kg\nB. ±14,5 kg\nC. ±25 kg\n\nJawabannya di slide 3. Tadi kamu jawab apa? 👇", "#besisikusidoarjo #tokobesisurabaya #rakbesisidoarjo")

# ---- 18:30 salah kaprah ----
kaprah("2026-12-09", "kaprah-plat-4x8", "Plat 4x8 itu <span class=y>bukan 4 × 8 meter</span>", "Satuannya beda, ukurannya jauh beda.",
 ("\"Plat 4x8 = <span class=y>4 × 8 m</span>\"", "Banyak yang ngira lembarannya segede itu."),
 ("Satuannya <span class=y>kaki</span>", "4 × 8 kaki = sekitar 1,22 × 2,44 m.", "Yang beda-beda tebalnya, jadi selalu sebut tebal."),
 ("Ukur <span class=y>lebarnya</span>", "Lebar lembaran sekitar 122 cm. Itu 4 kaki."),
 "Kamu dulu ngira <span class=y>4x8 itu apa?</span>", "Meter atau kaki?",
 "Plat 4x8 itu bukan 4 × 8 meter.\nSatuannya kaki: 4 × 8 kaki = ±1,22 × 2,44 m.\nYang bikin beda harga itu tebalnya, jadi selalu sebut tebal pas pesan.\n\nKamu dulu ngira 4x8 itu meter atau kaki? 👇", "#platbesisidoarjo #tokobesisurabaya #platbordessurabaya", "bordes.jpg")
kaprah("2026-12-11", "kaprah-siku", "Siku 40x40x4: angka 4 itu <span class=y>bukan panjang</span>", "Banyak yang salah baca pas pesan.",
 ("\"Angka terakhir = <span class=y>panjang</span>\"", "Dikira 4 meter atau 4 cm."),
 ("Angka terakhir = <span class=y>tebal</span>", "40x40x4 artinya sisi 40 mm, sisi 40 mm, tebal 4 mm.", "Panjang standarnya 6 m."),
 ("Ukur <span class=y>tebal kakinya</span>", "Pakai jangka sorong di ujung batang."),
 "Kamu dulu bacanya <span class=y>gimana?</span>", "Panjang atau tebal?",
 "Siku 40x40x4: angka 4 itu tebal, bukan panjang.\n40x40x4 = sisi 40 mm, sisi 40 mm, tebal 4 mm. Panjang standarnya 6 m.\n\nKamu dulu bacanya panjang atau tebal? 👇", "#besisikusidoarjo #tokobesisurabaya #kontraktorsidoarjo")
kaprah("2026-12-13", "kaprah-wiremesh", "Wiremesh M8 itu <span class=y>bukan jarak 8 cm</span>", "Kode M sering disalahpahami.",
 ("\"M8 = <span class=y>kotak 8 cm</span>\"", "Dikira jarak antar kawatnya."),
 ("M8 = <span class=y>kawat 8 mm</span>", "Angka setelah M itu diameter kawatnya.", "Jarak kotaknya umumnya 15 × 15 cm."),
 ("Ukur <span class=y>kawatnya</span>", "Pakai jangka sorong, bukan ukur kotaknya."),
 "Kamu dulu ngira M8 <span class=y>itu apa?</span>", "Jarak atau diameter?",
 "Wiremesh M8 itu bukan jarak 8 cm.\nAngka setelah M = diameter kawat. M8 = kawat 8 mm. Jarak kotaknya umumnya 15 × 15 cm.\n\nKamu dulu ngira M8 itu jarak atau diameter? 👇", "#wiremeshsidoarjo #tokobesisurabaya #besibetonsidoarjo", "coils.jpg")

if __name__ == "__main__":
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for h, pre in ((1440, "tt"), (1350, "ig")):
            pg = b.new_page(viewport={"width": 1080, "height": h})
            for p in P:
                if pre == "ig" and not p["label"]: continue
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
