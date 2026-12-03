import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from lib import cover, slide, rows, IMG, CSS, ROOT, prep
from post_istilah2 import shape, WF, UNP, CNP, SIKU
from playwright.sync_api import sync_playwright

def cta(q, sub, ph="gudang.jpg", pos="center"):
    return f"""<div class=bg style="background-image:url({IMG}/{ph});background-position:{pos}"></div><div class=shade></div>
<div class=pad><h2 style="font-size:92px">{q}</h2><p class=b>{sub}</p><div class=cta>Tulis di komen</div></div>"""

def ist(n, word, p1, p2):
    return slide(f"ISTILAH {n}", f"<span class=y>{word}</span>", f"<p>{p1}</p><p class=b>{p2}</p>")

def pt(tag, title, p1, p2=""):
    return slide(tag, title, f"<p>{p1}</p>" + (f"<p class=b>{p2}</p>" if p2 else ""))

A = "📍Toko Besi Bintang Abadi Sidoarjo\nRaya Taman no 33 Sidoarjo\n082231681762 / 081938889094"
CTA_IG = "Cek stok & harga, hubungi nomor di bawah."

# Each post: slug, date, time, slides, ig_label (None = TikTok only), tt_title, tt_caption, ig_caption, tags
P = []
def add(slug, d, t, slides, label, title, tt, ig, tags):
    assert tags.count("#") == 3
    P.append(dict(slug=f"{d}-{slug}", date=d, time=t, slides=slides, label=label, title=title, tt=tt, ig=ig, tags=tags))

# ---------- 21 Nov ----------
add("istilah-atap", "2026-11-21", "10:00", [
 cover("Istilah <span class=y>atap</span> yang sering disebut tukang", "Dari puncak sampai ujung atap.", "rack.jpg"),
 ist(1, "Kuda-kuda", "Rangka segitiga penopang atap.", "Bisa dari kayu, baja ringan, atau baja WF."),
 ist(2, "Gording", "Batang melintang di atas kuda-kuda.", "Tempat penutup atap atau usuk ditumpu."),
 ist(3, "Usuk / kaso", "Batang miring dari puncak ke bawah.", "Jadi dudukan reng."),
 ist(4, "Reng", "Batang kecil melintang paling atas.", "Tempat genteng dikaitkan."),
 ist(5, "Nok", "Bagian paling atas atap.", "Disebut juga bubungan."),
 cta("Istilah atap mana yang <span class=y>baru kamu tahu?</span>", "Kuda-kuda, gording, usuk, reng, atau nok?"),
], "BEDAH ATAP", "Istilah atap yang sering disebut tukang",
 "Istilah atap dari atas ke bawah:\n• Nok: puncak atap\n• Kuda-kuda: rangka segitiga penopang\n• Gording: batang melintang di atas kuda-kuda\n• Usuk/kaso: batang miring\n• Reng: tempat genteng dikaitkan\n\nYang mana yang baru kamu tahu? 👇",
 "Pahami susunan atap sebelum memilih bahan.\n\nNok: puncak atap.\nKuda-kuda: rangka segitiga penopang atap.\nGording: batang melintang di atas kuda-kuda.\nUsuk/kaso: batang miring tempat reng dipasang.\nReng: batang kecil tempat genteng dikaitkan.\n\nButuh WF, CNP, atau hollow untuk rangka atap? " + CTA_IG,
 "#rangkaatapsidoarjo #tokobesisurabaya #cnpsidoarjo")

add("mitos-fakta-besi", "2026-11-21", "18:30", [
 cover("<span class=y>Mitos</span> atau <span class=y>fakta</span> soal besi?", "4 anggapan yang sering kedengaran.", "coils.jpg"),
 pt("MITOS", "\"Semua besi panjangnya <span class=y>12 m</span>\"", "Besi beton memang 12 m.", "Hollow, siku, dan pipa umumnya 6 m."),
 pt("MITOS", "\"Galvanis <span class=y>nggak bisa</span> karat\"", "Bisa, kalau lapisan sengnya rusak.", "Bekas potong dan bekas las perlu dicat lagi."),
 pt("SETENGAH BENAR", "\"Besi karatan <span class=y>pasti</span> jelek\"", "Karat tipis di permukaan umumnya masih aman.", "Yang ngelupas tebal atau bikin besi menipis, jangan dipakai."),
 pt("MITOS", "\"Pakai besi <span class=y>paling besar</span> biar aman\"", "Boros, dan belum tentu sesuai rancangan.", "Ukuran ikut hitungan perencana."),
 cta("Kamu dulu percaya <span class=y>yang mana?</span>", "Tulis nomornya: 1, 2, 3, atau 4."),
], None, "Mitos atau fakta soal besi?",
 "Mitos atau fakta?\n1. Semua besi 12 m → mitos, hollow/siku/pipa umumnya 6 m\n2. Galvanis nggak bisa karat → mitos\n3. Besi karatan pasti jelek → setengah benar\n4. Pakai besi paling besar biar aman → mitos\n\nKamu dulu percaya yang mana? 👇", None,
 "#tokobesisidoarjo #besibetonsurabaya #bangunrumahsidoarjo")

# ---------- 22 Nov ----------
add("istilah-tangga", "2026-11-22", "10:00", [
 cover("Istilah <span class=y>tangga besi</span> biar nyambung sama tukang las", "5 istilah yang pasti disebut.", "gudang.jpg"),
 ist(1, "Ibu tangga", "Batang miring utama di kiri-kanan tangga.", "Biasanya UNP atau hollow tebal."),
 ist(2, "Anak tangga", "Pijakan tempat kaki menginjak.", "Bisa pakai plat bordes biar nggak licin."),
 ist(3, "Bordes", "Bidang datar di tengah tangga, tempat belok.", "Jadi bordes bukan cuma nama plat."),
 ist(4, "Railing", "Pegangan tangan di sisi tangga.", "Umumnya pipa atau hollow."),
 ist(5, "Baluster", "Tiang-tiang kecil pengisi railing.", "Biar nggak ada celah lebar."),
 cta("Tangga di rumahmu pakai <span class=y>besi</span> atau <span class=y>beton?</span>", "Besi atau beton?"),
], "BEDAH TANGGA", "Istilah tangga besi",
 "Istilah tangga besi:\n• Ibu tangga: batang miring utama\n• Anak tangga: pijakan\n• Bordes: bidang datar tempat belok\n• Railing: pegangan tangan\n• Baluster: tiang kecil pengisi railing\n\nTangga di rumahmu besi atau beton? 👇",
 "Tangga besi yang kokoh dimulai dari istilah yang benar.\n\nIbu tangga: batang miring utama, biasanya UNP atau hollow tebal.\nAnak tangga: pijakan, bisa memakai plat bordes.\nBordes: bidang datar di tengah tangga.\nRailing: pegangan tangan dari pipa atau hollow.\nBaluster: tiang kecil pengisi railing.\n\nButuh bahan tangga besi? " + CTA_IG,
 "#tanggabesisidoarjo #platbordessurabaya #tokobesisidoarjo")

add("tebak-berat-besi", "2026-11-22", "18:30", [
 cover("Tebak: besi beton <span class=y>1 batang</span> beratnya berapa?", "Besi full, panjang 12 m. Tebak dulu, baru geser.", "coils.jpg"),
 slide("TEBAK DULU", "Besi <span class=y>10 mm</span>", "<p class=b>A. ±5 kg &nbsp; B. ±7,4 kg &nbsp; C. ±12 kg</p><p class=s>Jawabannya di slide berikut.</p>"),
 slide("JAWABAN", "Berat teoritis <span class=y>per batang</span>", rows([("8 mm", "±4,7 kg"), ("10 mm", "±7,4 kg"), ("12 mm", "±10,7 kg"), ("16 mm", "±18,9 kg")]) + "<p class=s>Untuk besi full, panjang 12 m.</p>"),
 slide("GUNANYA", "Buat <span class=y>cek</span> besi full", "<p>Timbang 1 batang. Kalau jauh di bawah angka ini, kemungkinan bukan full.</p>"),
 cta("Tadi kamu jawab <span class=y>A, B, atau C?</span>", "Jujur ya 😄"),
], None, "Tebak berat besi beton 1 batang",
 "Besi beton 10 mm full, panjang 12 m, beratnya berapa?\nA. ±5 kg\nB. ±7,4 kg\nC. ±12 kg\n\nJawabannya ada di slide 3. Tadi kamu jawab apa? 👇", None,
 "#besibetonsnisidoarjo #tokobesisurabaya #hargabesisidoarjo")

# ---------- 23 Nov ----------
add("istilah-pintu-pagar", "2026-11-23", "10:00", [
 cover("Istilah <span class=y>pintu pagar</span> besi", "Sebelum pesan ke tukang las.", "rack.jpg", "center 85%"),
 ist(1, "Pagar geser", "Pintu pagar yang didorong ke samping.", "Butuh rel dan roda."),
 ist(2, "Pagar engsel", "Pintu pagar yang dibuka ke depan atau ke dalam.", "Butuh ruang buka yang cukup."),
 ist(3, "Rel", "Jalur di lantai tempat roda berjalan.", "Harus lurus dan rata."),
 ist(4, "Tiang pagar", "Tiang tempat pintu ditumpu atau dikunci.", "Biasanya hollow besar atau pipa."),
 ist(5, "Grendel", "Kunci geser di pintu pagar.", "Disebut juga selot."),
 cta("Pagar rumahmu <span class=y>geser</span> atau <span class=y>engsel?</span>", "Geser atau engsel?"),
], "BEDAH PAGAR", "Istilah pintu pagar besi",
 "Istilah pintu pagar besi:\n• Pagar geser: didorong ke samping, pakai rel & roda\n• Pagar engsel: dibuka ke depan/dalam\n• Rel: jalur roda di lantai\n• Tiang pagar: tumpuan pintu\n• Grendel: kunci geser\n\nPagar rumahmu geser atau engsel? 👇",
 "Pintu pagar dipakai setiap hari. Rencanakan dari awal.\n\nPagar geser: didorong ke samping, memakai rel dan roda.\nPagar engsel: dibuka ke depan atau ke dalam.\nRel: jalur roda di lantai, harus lurus dan rata.\nTiang pagar: tumpuan pintu, biasanya hollow besar atau pipa.\nGrendel: kunci geser.\n\nButuh hollow, pipa, atau plat untuk pagar? " + CTA_IG,
 "#pagarbesisidoarjo #hollowsurabaya #tokobesisidoarjo")

add("tebak-istilah-tukang", "2026-11-23", "18:30", [
 cover("<span class=y>Tebak</span> istilah tukang dari artinya", "4 soal. Bisa jawab semua?", "truck.jpg", "center 45%"),
 slide("SOAL A", "Cetakan papan buat <span class=y>ngecor</span>", "<p class=b>Namanya apa?</p>"),
 slide("SOAL B", "Balok beton di atas <span class=y>pondasi</span>", "<p class=b>Namanya apa?</p>"),
 slide("SOAL C", "Besi yang dibiarkan <span class=y>nongol</span> buat disambung", "<p class=b>Namanya apa?</p>"),
 slide("SOAL D", "Kawat buat <span class=y>ngiket</span> besi beton", "<p class=b>Namanya apa?</p>"),
 cta("Tulis jawabanmu: <span class=y>A, B, C, D</span>", "Bisa betul semua?"),
], None, "Tebak istilah tukang",
 "Tebak istilah tukang dari artinya 👀\nA. Cetakan papan buat ngecor\nB. Balok beton di atas pondasi\nC. Besi yang dibiarkan nongol buat disambung\nD. Kawat buat ngiket besi beton\n\nTulis jawabanmu di komen. Bisa betul semua?", None,
 "#tokobesisurabaya #besibetonsidoarjo #renovasirumahsidoarjo")

# ---------- 24 Nov ----------
add("istilah-tukang-las", "2026-11-24", "10:00", [
 cover("Istilah di <span class=y>bengkel las</span> yang sering bikin bingung", "Biar paham pas tukang las ngitung bahan.", "coils.jpg"),
 ist(1, "Elektroda", "Batang yang dipakai buat ngelas.", "Disebut juga kawat las."),
 ist(2, "Gerinda", "Alat buat motong dan ngehalusin besi.", "Bekas potongan dirapikan pakai ini."),
 ist(3, "Plat sambung", "Plat penghubung dua batang besi.", "Biar sambungan lebih kuat."),
 ist(4, "Dynabolt", "Baut yang ditanam ke beton atau tembok.", "Buat ngiket rangka besi ke dinding."),
 ist(5, "Meni", "Cat dasar anti karat.", "Dioles sebelum cat warna."),
 cta("Istilah mana yang paling sering <span class=y>kamu dengar?</span>", "Elektroda, gerinda, dynabolt, atau meni?"),
], "BEDAH LAS", "Istilah di bengkel las",
 "Istilah bengkel las yang sering muncul:\n• Elektroda: batang buat ngelas\n• Gerinda: buat motong & ngehalusin\n• Plat sambung: penghubung dua batang\n• Dynabolt: baut tanam ke beton\n• Meni: cat dasar anti karat\n\nYang paling sering kamu dengar yang mana? 👇",
 "Pahami istilah bengkel las sebelum menerima hitungan bahan.\n\nElektroda: batang untuk mengelas.\nGerinda: alat untuk memotong dan merapikan besi.\nPlat sambung: plat penghubung dua batang.\nDynabolt: baut tanam ke beton atau dinding.\nMeni: cat dasar anti karat.\n\nButuh bahan untuk pekerjaan las? " + CTA_IG,
 "#tokobesisidoarjo #platbesisurabaya #bengkellassidoarjo")

add("harga-besi-naik-turun", "2026-11-24", "18:30", [
 cover("Kenapa harga besi <span class=y>naik turun?</span>", "Bukan karena tokonya iseng.", "truck.jpg", "center 45%"),
 pt("ALASAN 1", "Harga <span class=y>baja dunia</span>", "Bahan baku baja diperdagangkan global.", "Naik di sana, naik di sini."),
 pt("ALASAN 2", "Kurs <span class=y>dolar</span>", "Sebagian bahan baku dibeli pakai dolar.", "Rupiah melemah, harga ikut naik."),
 pt("ALASAN 3", "Musim <span class=y>proyek</span>", "Banyak proyek jalan, permintaan naik.", "Stok di pabrik ikut ketat."),
 pt("ALASAN 4", "Ongkos <span class=y>kirim</span>", "Besi berat, ongkos angkut ikut harga BBM.", ""),
 cta("Kamu beli besi <span class=y>sekaligus</span> atau <span class=y>per tahap?</span>", "Sekaligus atau per tahap?"),
], None, "Kenapa harga besi naik turun?",
 "Harga besi naik turun karena:\n1. Harga baja dunia\n2. Kurs dolar\n3. Musim proyek\n4. Ongkos kirim\n\nKamu beli besi sekaligus atau per tahap? 👇", None,
 "#hargabesisidoarjo #hargabesisurabaya #tokobesisidoarjo")

# ---------- 25 Nov ----------
add("istilah-ngecor", "2026-11-25", "10:00", [
 cover("Istilah pas <span class=y>ngecor</span> yang wajib kamu tahu", "Biar nggak cuma ngangguk ke mandor.", "truck.jpg", "center 45%"),
 ist(1, "Molen", "Mesin pengaduk beton di lokasi.", "Buat ngecor skala kecil-sedang."),
 ist(2, "Readymix", "Beton jadi yang dikirim pakai truk.", "Buat ngecor banyak sekaligus, misal dak."),
 ist(3, "Vibrator", "Alat getar yang dimasukkan ke beton basah.", "Biar beton padat, nggak berongga."),
 ist(4, "Keropos", "Beton yang berongga setelah bekisting dibuka.", "Sering karena kurang digetar."),
 ist(5, "Curing", "Membasahi beton beberapa hari setelah dicor.", "Biar nggak retak karena cepat kering."),
 cta("Rumahmu ngecor pakai <span class=y>molen</span> atau <span class=y>readymix?</span>", "Molen atau readymix?"),
], "BEDAH COR", "Istilah pas ngecor",
 "Istilah pas ngecor:\n• Molen: mesin aduk beton\n• Readymix: beton jadi dari truk\n• Vibrator: alat getar biar beton padat\n• Keropos: beton berongga\n• Curing: siram beton beberapa hari\n\nRumahmu ngecor pakai molen atau readymix? 👇",
 "Kualitas cor menentukan umur struktur.\n\nMolen: mesin pengaduk beton di lokasi.\nReadymix: beton jadi yang dikirim dengan truk.\nVibrator: alat getar agar beton padat.\nKeropos: beton berongga, sering karena kurang digetar.\nCuring: membasahi beton beberapa hari setelah dicor.\n\nSiapkan besi beton sebelum hari cor. " + CTA_IG,
 "#besibetonsidoarjo #tokobesisurabaya #kontraktorsidoarjo")

add("tebak-alat-tukang", "2026-11-25", "18:30", [
 cover("<span class=y>Tebak</span> nama alat tukang ini", "Dari fungsinya. 4 soal.", "rack.jpg"),
 slide("SOAL A", "Buat ngukur diameter besi sampai <span class=y>0,1 mm</span>", "<p class=b>Namanya apa?</p>"),
 slide("SOAL B", "Buat ngecek bidang <span class=y>rata</span> atau miring", "<p class=b>Namanya apa?</p>"),
 slide("SOAL C", "Buat <span class=y>motong</span> besi pakai piringan berputar", "<p class=b>Namanya apa?</p>"),
 slide("SOAL D", "Buat <span class=y>nekuk</span> besi beton jadi begel", "<p class=b>Namanya apa?</p>"),
 cta("Tulis jawabanmu: <span class=y>A, B, C, D</span>", "Bisa betul semua?"),
], None, "Tebak nama alat tukang",
 "Tebak nama alatnya dari fungsi 👀\nA. Ngukur diameter besi sampai 0,1 mm\nB. Ngecek bidang rata atau miring\nC. Motong besi pakai piringan berputar\nD. Nekuk besi beton jadi begel\n\nTulis jawabanmu di komen!", None,
 "#tokobesisidoarjo #renovasirumahsurabaya #besibetonsidoarjo")

# ---------- 26 Nov ----------
add("istilah-dak-bondek", "2026-11-26", "10:00", [
 cover("Istilah <span class=y>dak</span> & lantai 2 rangka baja", "Kalau mau lantai 2 tanpa tiang banyak.", "gudang.jpg"),
 ist(1, "Bondek", "Pelat baja bergelombang di bawah dak.", "Jadi cetakan yang nggak dibongkar."),
 ist(2, "Balok induk", "Balok utama yang langsung nyambung ke kolom.", "Biasanya WF."),
 ist(3, "Balok anak", "Balok yang menumpu di balok induk.", "Membagi bentang jadi lebih pendek."),
 ist(4, "Shear connector", "Besi yang dilas di atas balok baja.", "Biar dak beton nyatu dengan baloknya."),
 ist(5, "Tebal dak", "Ditentukan perencana sesuai bentang dan beban.", "Jangan asal tipis biar hemat."),
 cta("Lantai 2 rumahmu <span class=y>dak beton</span> atau <span class=y>rangka baja?</span>", "Dak beton atau rangka baja?"),
], "BEDAH DAK", "Istilah dak dan lantai 2 rangka baja",
 "Istilah dak & lantai 2 rangka baja:\n• Bondek: pelat baja bergelombang, cetakan permanen\n• Balok induk: balok utama ke kolom\n• Balok anak: balok yang menumpu di balok induk\n• Shear connector: biar dak nyatu dengan balok\n\nLantai 2 rumahmu dak beton atau rangka baja? 👇",
 "Lantai 2 rangka baja: cepat dipasang, perlu perencanaan tepat.\n\nBondek: pelat baja bergelombang, menjadi cetakan permanen dak.\nBalok induk: balok utama yang terhubung ke kolom, umumnya WF.\nBalok anak: balok yang menumpu di balok induk.\nShear connector: penghubung agar dak menyatu dengan balok baja.\n\nButuh WF atau wiremesh untuk lantai 2? " + CTA_IG,
 "#besiwfsurabaya #wiremeshsidoarjo #tokobesisidoarjo")

add("cek-sebelum-cor", "2026-11-26", "18:30", [
 cover("Cek <span class=y>5 hal</span> ini sebelum ngecor", "Setelah dicor, nggak bisa dibenerin.", "coils.jpg"),
 pt("CEK 1", "Tahu beton <span class=y>terpasang</span>", "Besi nggak boleh nempel ke bekisting.", ""),
 pt("CEK 2", "Begel <span class=y>rapat</span> di ujung", "Ujung atas dan bawah kolom dirapatkan.", ""),
 pt("CEK 3", "Stek <span class=y>cukup panjang</span>", "Buat disambung ke tahap berikutnya.", ""),
 pt("CEK 4", "Bekisting <span class=y>kokoh</span>", "Nggak goyang dan nggak bocor.", ""),
 pt("CEK 5", "Bersih dari <span class=y>sampah</span>", "Tanah, kayu, plastik diangkat dulu.", ""),
 cta("Mana yang paling sering <span class=y>kelewat?</span>", "Tulis nomornya: 1 sampai 5."),
], None, "Cek 5 hal ini sebelum ngecor",
 "Sebelum ngecor, cek:\n1. Tahu beton terpasang\n2. Begel rapat di ujung kolom\n3. Stek cukup panjang\n4. Bekisting kokoh\n5. Bersih dari sampah\n\nMana yang paling sering kelewat? 👇", None,
 "#besibetonsurabaya #tokobesisidoarjo #bangunrumahsurabaya")

# ---------- 27 Nov ----------
add("jenis-atap-kanopi", "2026-11-27", "10:00", [
 cover("Atap kanopi pilih <span class=y>yang mana?</span>", "4 jenis yang paling sering dipakai.", "rack.jpg", "center 85%"),
 pt("JENIS 1", "<span class=y>Polikarbonat</span>", "Tembus cahaya dan ringan.", "Teras tetap terang."),
 pt("JENIS 2", "<span class=y>Spandek</span>", "Lembaran logam, kuat, nggak tembus cahaya.", "Lebih berisik saat hujan."),
 pt("JENIS 3", "<span class=y>uPVC</span>", "Lebih senyap dan lebih adem dari logam.", ""),
 pt("JENIS 4", "<span class=y>Kaca</span>", "Tampilan premium, paling berat.", "Rangkanya harus lebih kuat."),
 pt("PENTING", "Atap beda, <span class=y>rangka</span> beda", "Jenis atap menentukan jarak gording dan ukuran rangka.", ""),
 cta("Kanopimu pakai atap <span class=y>apa?</span>", "Polikarbonat, spandek, uPVC, atau kaca?"),
], "BEDAH KANOPI", "Atap kanopi pilih yang mana?",
 "4 jenis atap kanopi:\n• Polikarbonat: tembus cahaya, ringan\n• Spandek: logam, kuat, berisik pas hujan\n• uPVC: lebih senyap & adem\n• Kaca: premium, rangka harus kuat\n\nKanopimu pakai atap apa? 👇",
 "Pilih atap dulu, baru tentukan rangkanya.\n\nPolikarbonat: tembus cahaya dan ringan.\nSpandek: lembaran logam, kuat.\nuPVC: lebih senyap dan adem.\nKaca: tampilan premium, membutuhkan rangka lebih kuat.\nJenis atap menentukan jarak gording dan ukuran rangka.\n\nButuh hollow, CNP, atau pipa untuk rangka kanopi? " + CTA_IG,
 "#kanopisurabaya #hollowsidoarjo #tokobesisidoarjo")

add("fakta-besi", "2026-11-27", "18:30", [
 cover("<span class=y>4 fakta</span> besi yang jarang orang tahu", "Nomor 3 bikin kaget.", "coils_zoom.jpg"),
 pt("FAKTA 1", "Besi beton <span class=y>12 m</span>", "Itu panjang standar dari pabrik.", "Makanya ada sambungan di kolom tinggi."),
 pt("FAKTA 2", "Besi <span class=y>memuai</span> kalau panas", "Makanya rangka panjang perlu perhitungan.", ""),
 pt("FAKTA 3", "Karat bikin <span class=y>beton pecah</span>", "Karat makan tempat lebih besar dari besinya.", "Beton di sekitarnya terdorong sampai retak."),
 pt("FAKTA 4", "Beton & besi <span class=y>cocok</span>", "Muai keduanya hampir sama.", "Makanya bisa kerja bareng."),
 cta("Fakta nomor berapa yang <span class=y>baru kamu tahu?</span>", "1, 2, 3, atau 4?"),
], None, "4 fakta besi yang jarang orang tahu",
 "4 fakta besi:\n1. Besi beton 12 m itu standar pabrik\n2. Besi memuai kalau panas\n3. Karat bisa bikin beton pecah\n4. Muai beton & besi hampir sama, makanya cocok\n\nYang mana yang baru kamu tahu? 👇", None,
 "#besibetonsidoarjo #tokobesisurabaya #renovasirumahsidoarjo")

# ---------- 28 Nov ----------
add("istilah-gudang-baja", "2026-11-28", "10:00", [
 cover("Istilah rangka <span class=y>gudang baja</span>", "Biar paham pas baca penawaran kontraktor.", "gudang.jpg"),
 ist(1, "Kolom", "Tiang utama gudang.", "Umumnya WF."),
 ist(2, "Rafter", "Balok miring penopang atap.", "Juga sering pakai WF."),
 ist(3, "Gording", "Batang melintang di atas rafter.", "Biasanya CNP."),
 ist(4, "Bracing", "Besi silang di antara rangka.", "Biar gudang nggak goyang kena angin."),
 ist(5, "Base plate & angkur", "Plat di kaki kolom dan baut tanamnya.", "Ngiket kolom ke pondasi."),
 cta("Kamu lagi rencana bangun <span class=y>gudang</span> atau <span class=y>ruko?</span>", "Gudang atau ruko?"),
], "BEDAH GUDANG", "Istilah rangka gudang baja",
 "Istilah rangka gudang baja:\n• Kolom: tiang utama, umumnya WF\n• Rafter: balok miring penopang atap\n• Gording: biasanya CNP\n• Bracing: besi silang penahan angin\n• Base plate & angkur: pengikat ke pondasi\n\nLagi rencana bangun gudang atau ruko? 👇",
 "Pahami komponen gudang baja sebelum membandingkan penawaran.\n\nKolom: tiang utama, umumnya WF.\nRafter: balok miring penopang atap.\nGording: batang di atas rafter, biasanya CNP.\nBracing: ikatan silang penahan angin.\nBase plate & angkur: pengikat kolom ke pondasi.\n\nButuh WF, CNP, atau plat untuk gudang? " + CTA_IG,
 "#besiwfsidoarjo #cnpsurabaya #kontraktorsidoarjo")

add("pilih-yang-bener", "2026-11-28", "18:30", [
 cover("<span class=y>Pilih</span> yang bener: A atau B?", "4 soal. Jawab di komen.", "rack.jpg"),
 slide("SOAL 1", "Gording kanopi <span class=y>kecil</span>", "<p class=b>A. CNP &nbsp; B. WF 300</p>"),
 slide("SOAL 2", "Dudukan tandon <span class=y>1000 L</span>", "<p class=b>A. Siku tebal &nbsp; B. Hollow tipis</p>"),
 slide("SOAL 3", "Saluran <span class=y>air bersih</span>", "<p class=b>A. Pipa hitam &nbsp; B. Pipa galvanis</p>"),
 slide("SOAL 4", "Anak tangga <span class=y>anti licin</span>", "<p class=b>A. Plat polos &nbsp; B. Plat bordes</p>"),
 cta("Tulis jawabanmu: <span class=y>1A, 2B</span>, dst", "Bisa betul semua?"),
], None, "Pilih yang bener: A atau B?",
 "Pilih yang bener 👀\n1. Gording kanopi kecil: A. CNP / B. WF 300\n2. Dudukan tandon 1000 L: A. Siku tebal / B. Hollow tipis\n3. Saluran air bersih: A. Pipa hitam / B. Pipa galvanis\n4. Anak tangga anti licin: A. Plat polos / B. Plat bordes\n\nTulis jawabanmu di komen!", None,
 "#tokobesisidoarjo #besiwfsurabaya #pipagalvanissidoarjo")

# ---------- 29 Nov ----------
add("istilah-rangka-plafon", "2026-11-29", "10:00", [
 cover("Istilah <span class=y>rangka plafon</span>", "Sebelum tukang mulai pasang.", "rack.jpg", "center 85%"),
 ist(1, "Rangka hollow", "Rangka plafon dari hollow tipis.", "Umumnya 2x4 dan 4x4."),
 ist(2, "Penggantung", "Batang yang ngiket rangka ke atas.", "Biar plafon nggak melendut."),
 ist(3, "Gypsum", "Papan plafon buat dalam ruangan.", "Jangan kena air."),
 ist(4, "GRC", "Papan semen yang lebih tahan air.", "Cocok buat teras dan luar."),
 ist(5, "Drop ceiling", "Plafon yang dibuat bertingkat.", "Biasanya buat lampu tersembunyi."),
 cta("Plafon rumahmu pakai <span class=y>gypsum</span> atau <span class=y>GRC?</span>", "Gypsum atau GRC?"),
], "BEDAH PLAFON", "Istilah rangka plafon",
 "Istilah rangka plafon:\n• Rangka hollow: umumnya 2x4 & 4x4\n• Penggantung: ngiket rangka ke atas\n• Gypsum: buat dalam ruangan\n• GRC: lebih tahan air, buat teras\n• Drop ceiling: plafon bertingkat\n\nPlafon rumahmu gypsum atau GRC? 👇",
 "Plafon rapi berawal dari rangka yang tepat.\n\nRangka hollow: umumnya 2x4 dan 4x4.\nPenggantung: pengikat rangka ke atas agar tidak melendut.\nGypsum: papan plafon untuk dalam ruangan.\nGRC: papan semen yang lebih tahan air.\nDrop ceiling: plafon bertingkat.\n\nButuh hollow untuk rangka plafon? " + CTA_IG,
 "#hollowsidoarjo #plafonsurabaya #tokobesisidoarjo")

add("tanya-tukang", "2026-11-29", "18:30", [
 cover("<span class=y>4 pertanyaan</span> ke tukang sebelum beli besi", "Biar nggak kurang, nggak kelebihan.", "truck.jpg", "center 45%"),
 pt("TANYA 1", "Berapa batang <span class=y>per ukuran?</span>", "Bukan total, tapi per diameter.", ""),
 pt("TANYA 2", "<span class=y>Full</span> atau banci?", "Ukuran sama, isi beda.", ""),
 pt("TANYA 3", "Sudah termasuk <span class=y>lebihan?</span>", "Buat stek, sambungan, dan potongan.", ""),
 pt("TANYA 4", "Kirim <span class=y>sekaligus</span> atau bertahap?", "Biar besi nggak kelamaan nganggur di lokasi.", ""),
 cta("Kamu biasanya tanya <span class=y>yang mana?</span>", "Tulis nomornya: 1 sampai 4."),
], None, "4 pertanyaan ke tukang sebelum beli besi",
 "Sebelum beli besi, tanya ke tukang:\n1. Berapa batang per ukuran?\n2. Full atau banci?\n3. Sudah termasuk lebihan buat stek & potongan?\n4. Kirim sekaligus atau bertahap?\n\nKamu biasanya tanya yang mana? 👇", None,
 "#tokobesisurabaya #besibetonsidoarjo #bangunrumahsidoarjo")

if __name__ == "__main__":
    only = sys.argv[1:]
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for h, pre in ((1440, "tt"), (1350, "ig")):
            pg = b.new_page(viewport={"width": 1080, "height": h})
            for p in P:
                if only and p["slug"] not in only: continue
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
