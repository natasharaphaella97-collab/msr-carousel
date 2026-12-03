"""30 Nov - 6 Dec. Both slots use the viral pair formula (data 16-22 Nov: istilah 2x the light formats); 2 quizzes."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from lib import cover, slide, rows, CSS, ROOT, prep
from posts_week4 import cta, A, CTA_IG
from posts_week4b import make, tt_cap, ig_cap
from playwright.sync_api import sync_playwright

P = []
def add(d, t, slug, topic, ph, pos, label, hook, ask, tags, pairs):
    assert tags.count("#") == 3 and len(pairs) == 4
    P.append(dict(date=d, time=t, slug=f"{d}-{slug}", slides=make(topic, ph, pos, pairs), label=label,
                  title=f"Istilah {topic} biar nggak bingung pas belanja",
                  tt=tt_cap(topic, pairs), ig=ig_cap(hook, pairs, ask) if label else None, tags=tags))

def quiz(d, t, slug, title, sub, qs, end, endsub, tt, tags, ph="coils.jpg"):
    s = [cover(title, sub, ph)]
    for tag, h, body in qs: s.append(slide(tag, h, body))
    s.append(cta(end, endsub))
    P.append(dict(date=d, time=t, slug=f"{d}-{slug}", slides=s, label=None, title=title.replace("<span class=y>", "").replace("</span>", ""), tt=tt, ig=None, tags=tags))

# 30 Nov
add("2026-11-30", "10:00", "istilah-atap", "atap", "rack.jpg", "center", "BEDAH ATAP",
 "Pahami susunan atap sebelum memilih bahan.", "Butuh WF, CNP, atau hollow untuk rangka atap?", "#rangkaatapsidoarjo #tokobesisurabaya #cnpsidoarjo", [
 ("Kuda-kuda", "gording", "rangka segitiga penopang atap.", "batang melintang di atas kuda-kuda."),
 ("Usuk", "reng", "batang miring dari puncak ke bawah.", "batang kecil tempat genteng dikaitkan."),
 ("Nok", "listplang", "bagian paling atas atap.", "papan penutup di ujung atap."),
 ("Genteng", "spandek", "penutup atap per keping.", "lembaran logam panjang."),
])
add("2026-11-30", "18:30", "istilah-tangga", "tangga besi", "gudang.jpg", "center", None, "", "", "#tanggabesisidoarjo #platbordessurabaya #tokobesisidoarjo", [
 ("Ibu tangga", "anak tangga", "batang miring utama di kiri-kanan.", "pijakan tempat kaki menginjak."),
 ("Bordes", "plat bordes", "bidang datar tempat tangga belok.", "plat motif timbul yang anti licin."),
 ("Railing", "baluster", "pegangan tangan di sisi tangga.", "tiang kecil pengisi railing."),
 ("Tangga lurus", "tangga putar", "naik searah tanpa belok.", "naik melingkar, hemat tempat."),
])
# 1 Dec
add("2026-12-01", "10:00", "istilah-profil-2", "profil baja part 2", "gudang.jpg", "center", "BEDAH PROFIL",
 "Nama mirip, barangnya beda.", "Butuh CNP, WF, siku, atau as?", "#besiwfsurabaya #cnpsidoarjo #tokobesisidoarjo", [
 ("CNP", "baja ringan C", "kanal C baja tebal untuk rangka.", "profil C tipis untuk rangka atap."),
 ("WF", "IWF", "profil huruf I/H bersayap lebar.", "sebutan lain untuk profil yang sama."),
 ("Siku", "besi T", "penampang huruf L.", "penampang huruf T."),
 ("Besi kotak", "as", "batang kotak pejal.", "batang bulat pejal, sering buat poros."),
])
quiz("2026-12-01", "18:30", "tebak-profil-ukuran", "<span class=y>Tebak</span> besinya dari ukurannya", "4 soal. Jawab sebelum geser.", [
 ("SOAL A", "<span class=y>40x40x4</span>", "<p class=b>Ini besi apa?</p>"),
 ("SOAL B", "<span class=y>150x75</span>", "<p class=b>Ini besi apa?</p>"),
 ("SOAL C", "<span class=y>75x35x10x2,3</span>", "<p class=b>Ini besi apa?</p>"),
 ("SOAL D", "<span class=y>4x4</span> tebal 1,6", "<p class=b>Ini besi apa?</p>"),
], "Tulis jawabanmu: <span class=y>A, B, C, D</span>", "Bisa betul semua?",
 "Tebak besinya dari ukurannya 👀\nA. 40x40x4\nB. 150x75\nC. 75x35x10x2,3\nD. 4x4 tebal 1,6\n\nTulis jawabanmu di komen!", "#tokobesisurabaya #besiwfsidoarjo #hollowsurabaya")
# 2 Dec
add("2026-12-02", "10:00", "istilah-pipa-2", "pipa part 2", "coils.jpg", "center", "BEDAH PIPA",
 "Ukuran sama belum tentu kekuatannya sama.", "Butuh pipa untuk proyekmu?", "#pipagalvanissidoarjo #tokobesisurabaya #pipabesisidoarjo", [
 ("Medium", "light", "dinding pipa lebih tebal.", "dinding pipa lebih tipis."),
 ("Seamless", "welded", "pipa tanpa jahitan las.", "pipa dari plat yang digulung lalu dilas."),
 ("Sambung drat", "sambung las", "pakai ulir, bisa dibongkar.", "dilas, permanen."),
 ("Elbow", "knee", "belokan yang melengkung landai.", "belokan siku yang tajam."),
])
add("2026-12-02", "18:30", "istilah-pintu-pagar", "pintu pagar", "rack.jpg", "center 85%", None, "", "", "#pagarbesisidoarjo #hollowsurabaya #tokobesisidoarjo", [
 ("Pagar geser", "pagar engsel", "didorong ke samping.", "dibuka ke depan atau ke dalam."),
 ("Rel", "roda", "jalur di lantai.", "yang berjalan di atas rel."),
 ("Grendel", "gembok", "kunci geser yang menempel di pintu.", "kunci terpisah yang dipasang belakangan."),
 ("Teralis", "pagar", "besi pengaman jendela.", "pembatas depan rumah atau lahan."),
])
# 3 Dec
add("2026-12-03", "10:00", "istilah-baja-ringan", "baja ringan", "rack.jpg", "center", "BEDAH ATAP",
 "Rangka atap baja ringan punya istilahnya sendiri.", "Butuh bahan rangka atap?", "#bajaringansidoarjo #tokobesisurabaya #rangkaatapsurabaya", [
 ("Kanal C", "reng", "batang rangka kuda-kuda.", "batang kecil tempat genteng dikaitkan."),
 ("Galvalum", "zincalume", "lapisan aluminium dan seng.", "nama merek untuk lapisan sejenis."),
 ("Screw roofing", "paku", "sekrup khusus atap dan baja ringan.", "pengikat untuk kayu."),
 ("Kuda-kuda baja ringan", "kayu", "ringan dan nggak dimakan rayap.", "lebih berat, perlu anti rayap."),
])
add("2026-12-03", "18:30", "istilah-bengkel-las", "bengkel las", "coils.jpg", "center", None, "", "", "#bengkellassidoarjo #platbesisurabaya #tokobesisidoarjo", [
 ("Batu potong", "batu gerinda", "piringan tipis buat memotong.", "piringan tebal buat merapikan."),
 ("Las titik", "las penuh", "dilas di beberapa titik dulu.", "dilas sepanjang sambungan."),
 ("Dynabolt", "fischer", "baut besi yang ditanam ke beton.", "plug plastik, sebenarnya nama merek."),
 ("Meni", "cat besi", "cat dasar anti karat.", "cat warna untuk lapisan akhir."),
])
# 4 Dec
add("2026-12-04", "10:00", "istilah-baut", "baut", "rack.jpg", "center 85%", "BEDAH BAUT",
 "Baut kecil, salah pilih bisa bikin sambungan lepas.", "Butuh baut dan angkur?", "#tokobesisidoarjo #bautsurabaya #kontraktorsidoarjo", [
 ("Baut", "mur", "batang berulir yang dimasukkan.", "pasangan pengunci baut."),
 ("Ring", "ring per", "cincin datar penahan.", "cincin pegas biar mur nggak kendor."),
 ("Baut hitam", "baut galvanis", "tanpa lapisan.", "berlapis seng, buat luar ruangan."),
 ("Drat penuh", "drat setengah", "ulir sampai ujung kepala.", "ulir hanya sebagian batang."),
])
add("2026-12-04", "18:30", "istilah-ngecor", "ngecor", "truck.jpg", "center 45%", None, "", "", "#besibetonsidoarjo #tokobesisurabaya #kontraktorsidoarjo", [
 ("Molen", "readymix", "beton diaduk mesin di lokasi.", "beton jadi dikirim pakai truk."),
 ("Cor", "plester", "beton struktur yang ada besinya.", "lapisan semen di dinding."),
 ("Keropos", "retak rambut", "beton berongga.", "retak halus di permukaan."),
 ("Bekisting", "perancah", "cetakan beton.", "penyangga di bawahnya."),
])
# 5 Dec
add("2026-12-05", "10:00", "istilah-transaksi-2", "transaksi part 2", "truck.jpg", "center 45%", "BEDAH TRANSAKSI",
 "Pahami biaya sebelum membandingkan penawaran.", "Belanja besi untuk proyekmu?", "#hargabesisidoarjo #tokobesisurabaya #besibetonsidoarjo", [
 ("DP", "lunas", "bayar sebagian di depan.", "bayar penuh."),
 ("Ongkir", "ongkos bongkar", "biaya antar sampai lokasi.", "biaya menurunkan barang di lokasi."),
 ("Nota", "faktur pajak", "bukti pembelian.", "dokumen pajak, biasanya buat perusahaan."),
 ("Harga eceran", "harga partai", "beli sedikit.", "beli jumlah banyak."),
])
add("2026-12-05", "18:30", "istilah-dak", "dak", "gudang.jpg", "center", None, "", "", "#wiremeshsidoarjo #besiwfsurabaya #tokobesisidoarjo", [
 ("Bondek", "bekisting kayu", "cetakan baja yang nggak dibongkar.", "cetakan kayu yang dibongkar."),
 ("Balok induk", "balok anak", "balok utama ke kolom.", "balok yang menumpu di balok induk."),
 ("Wiremesh M6", "M8", "kawat 6 mm.", "kawat 8 mm."),
 ("Kolom", "balok", "struktur tegak.", "struktur mendatar."),
])
# 6 Dec
add("2026-12-06", "10:00", "istilah-tukang-2", "tukang part 2", "truck.jpg", "center 45%", "BEDAH ISTILAH",
 "Pahami istilah kerja sebelum deal dengan tukang.", "Siapkan bahan sebelum tukang mulai.", "#bangunrumahsidoarjo #tokobesisurabaya #renovasirumahsidoarjo", [
 ("Borongan", "harian", "upah per pekerjaan.", "upah per hari."),
 ("Mandor", "tukang", "pengatur kerja di lapangan.", "yang mengerjakan."),
 ("Tukang", "kenek", "pekerja ahli.", "pembantu tukang."),
 ("RAB", "nota", "rencana anggaran biaya.", "bukti pembelian."),
])
quiz("2026-12-06", "18:30", "benar-salah", "<span class=y>Benar</span> atau <span class=y>salah?</span>", "4 soal soal besi. Jawab sebelum geser.", [
 ("SOAL 1", "Hollow 4x4 artinya <span class=y>tebalnya 4 mm</span>", "<p class=b>Benar atau salah?</p>"),
 ("SOAL 2", "BjTS itu <span class=y>besi ulir</span>", "<p class=b>Benar atau salah?</p>"),
 ("SOAL 3", "Pipa 1 inch luarnya <span class=y>25,4 mm</span>", "<p class=b>Benar atau salah?</p>"),
 ("SOAL 4", "Galvanis <span class=y>nggak bisa</span> karat", "<p class=b>Benar atau salah?</p>"),
], "Tulis jawabanmu: <span class=y>1B, 2S</span>, dst", "Bisa betul semua?",
 "Benar atau salah? 👀\n1. Hollow 4x4 artinya tebalnya 4 mm\n2. BjTS itu besi ulir\n3. Pipa 1 inch luarnya 25,4 mm\n4. Galvanis nggak bisa karat\n\nTulis jawabanmu di komen!", "#tokobesisidoarjo #besibetonsurabaya #hollowsidoarjo", "rack.jpg")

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
