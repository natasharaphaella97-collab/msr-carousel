import base64, os
P='/home/claude/msr-carousel/_tools/nl/photos/'
def uri(f): return "data:image/jpeg;base64,"+base64.b64encode(open(P+f,'rb').read()).decode()
LOGO="data:image/png;base64,"+base64.b64encode(open(P+'usagi-logo-nosub.png','rb').read()).decode()
PHOTO=P+"g-stiletto.jpg"; POS="50% 50%"; TOP=0.42
OUT="/home/claude/nl-out/katalog-usagi"
COVER_LOGO=LOGO
HEADLINE="<span>Katalog</span><br><span>Usagi Utopia</span><br><span class='pk'>isi laci nailist</span>"
def prod(n, tag, name, line, f, pos="50% 50%"):
    return (f"<img src='{LOGO}' style='position:absolute;left:50%;transform:translateX(-50%);top:50px;width:270px'>"
            f"<div style='position:absolute;right:110px;top:90px;font-weight:900;font-size:64px;color:#C2416B'>{n}/6</div>"
            f"<div class='pad' style='top:265px'><div class='tag' style='margin-bottom:22px'>{tag}</div>"
            f"<h1 style='font-size:76px;letter-spacing:-2px'>{name}</h1>"
            f"<p style='margin-top:20px;font-size:42px'>{line}</p></div>"
            f"<div style=\"position:absolute;left:70px;right:70px;top:730px;bottom:60px;border-radius:36px;"
            f"background:url('{uri(f)}') {pos}/cover no-repeat\"></div>")
SLIDES=[
 "<img src='"+LOGO+"' style='position:absolute;left:50%;transform:translateX(-50%);top:50px;width:270px'><div class='pad' style='top:300px'><div class='tag'>Usagi Utopia × Nail Lab</div><h1>Restock bulan ini?</h1>"
 "<h2 style='margin-top:60px;color:#C2416B'>Ini supply yang ready di Nail Lab Surabaya Barat.</h2>"
 "<p>6 kategori, dari gel warna sampai nail art 3D. Swipe dulu, tandain yang kamu butuh.</p></div>",
 prod(1,"Gel warna","PARTY! Gel Polish Color","Soak off UV-LED, 15 ml, halal. Pigmen padat, hasil glossy.","g-bottles.jpg"),
 prod(2,"Hitam","#34 Super Black &amp; #303 Jelly Black","Super Black cukup 1 lapis. Jelly Black buat ombre &amp; efek kaca.","g-marble.jpg","50% 40%"),
 prod(3,"Base","PARTY! Skin Tone Rubber Base","3-in-1, 13 shade nude. Pasangan: PH Bond &amp; Primer.","katalog/rubber-drip.jpg","50% 35%"),
 prod(4,"Extension","PARTY! Express Nail Tip","Soft gel tip: almond, coffin, oval, square, stiletto. Short, medium, long.","katalog/tips.jpg","50% 20%"),
 prod(5,"Tips","Berry No File Tips","Tanpa kikir, tanpa lem. Box 500 pcs bersekat per ukuran.","katalog/berry.jpg","50% 50%"),
 prod(6,"Nail art","3D Embo, Volume 3D &amp; Chrome A-02","Gel timbul non-wipe, chrome emas metalik, plus kuas Long Liner.","katalog/chrome.jpg","50% 45%"),
 "<img src='"+LOGO+"' style='position:absolute;left:50%;transform:translateX(-50%);top:50px;width:270px'><div class='pad' style='top:320px'><h1 style='font-size:112px'>Mau <em>price list</em>-nya?</h1>"
 "<p style='font-weight:800;font-size:56px;margin-top:70px'>Comment <em>KATALOG</em> ↓</p>"
 "<p>Atau tulis produk yang lagi kamu cari.</p></div>",
]
