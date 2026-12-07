import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from lib import cover, slide, photo, render, IMG

def shape(svg):
    return f"<div class=card style='display:flex;justify-content:center;padding:36px'><svg width='420' height='300' viewBox='0 0 140 100' fill='#8FB4FF'>{svg}</svg></div>"

WF  = "<rect x='20' y='5' width='100' height='12'/><rect x='64' y='17' width='12' height='66'/><rect x='20' y='83' width='100' height='12'/>"
UNP = "<rect x='35' y='5' width='14' height='90'/><rect x='35' y='5' width='70' height='12'/><rect x='35' y='83' width='70' height='12'/>"
CNP = "<rect x='40' y='5' width='7' height='90'/><rect x='40' y='5' width='60' height='7'/><rect x='40' y='88' width='60' height='7'/><rect x='93' y='5' width='7' height='22'/><rect x='93' y='73' width='7' height='22'/>"
SIKU= "<rect x='35' y='5' width='14' height='90'/><rect x='35' y='81' width='75' height='14'/>"

SLIDES = [
 cover("Istilah besi <span class=y>part 2</span>: kenali bentuknya", "Biar nggak salah sebut pas belanja.", "rack.jpg"),
 slide("ISTILAH 1", "<span class=y>WF</span>", shape(WF) + "<p>Bentuknya seperti huruf H. Sayapnya lebar.</p><p class=b>Buat balok & kolom bangunan baja, rangka gudang.</p>"),
 slide("ISTILAH 2", "<span class=y>UNP</span>", shape(UNP) + "<p>Bentuknya huruf U, tebal dan kaku.</p><p class=b>Buat rangka, dudukan mesin, balok kecil.</p>"),
 slide("ISTILAH 3", "<span class=y>CNP</span>", shape(CNP) + "<p>Mirip U, tapi ujungnya ada bibir yang ditekuk ke dalam. Lebih tipis dan ringan.</p><p class=b>Buat rangka atap & kanopi.</p>"),
 slide("ISTILAH 4", "Besi <span class=y>siku</span>", shape(SIKU) + "<p>Bentuknya huruf L. Ukuran 40x40x4 = lebar 40 × 40 mm, tebal 4 mm.</p><p class=b>Buat rak, rangka, penguat sudut.</p>"),
 slide("ISTILAH 5", "Plat <span class=y>bordes</span>", photo("bordes.jpg", 360, "center 70%") + "<p>Plat besi dengan motif timbul biar nggak licin.</p><p class=b>Buat lantai mezanin, anak tangga, bak truk.</p>"),
 f"""<div class=bg style="background-image:url({IMG}/gudang.jpg);background-position:center"></div><div class=shade></div>
<div class=pad><h2 style="font-size:92px">Kamu baru tahu yang <span class=y>mana?</span></h2>
<p class=b>WF, UNP, CNP, siku, atau plat bordes?</p><div class=cta>Tulis di komen</div></div>""",
]

if __name__ == "__main__":
    render("istilah-besi-2", SLIDES)
    print("ok")
