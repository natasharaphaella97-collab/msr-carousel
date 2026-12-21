"""BA skins (Nana 21 Des: nggak cuma SRJ, BA juga jangan biru semua + overlay transparan).
FOTO: foto natural, gelap netral di atas, line kuning kiri judul + garis kuning bawah, highlight kuning.
PUTIH: latar terang, teks navy, aksen navy+kuning.
BIRU: gaya lama, maks 2x/minggu per akun."""
Y, N = "#FFC72C", "#0B1E5B"
FOTO = f"""
.sh{{background:linear-gradient(180deg,rgba(0,0,0,.78) 0%,rgba(0,0,0,.55) 42%,rgba(0,0,0,.08) 72%,rgba(0,0,0,0) 100%)}}
.shB{{background:linear-gradient(180deg,#121417 0%,#121417 54%,rgba(0,0,0,0) 70%)}}
.shC{{background:#131518}}
.pad{{left:56px;border-left:12px solid {Y};padding-left:40px}}
.y{{color:#fff;background:linear-gradient(transparent 64%,rgba(255,199,44,.85) 64%,rgba(255,199,44,.85) 92%,transparent 92%)}}
.tag{{background:{Y};color:{N}}}
.card{{background:rgba(0,0,0,.6);border:2px solid rgba(255,255,255,.18)}}
.row{{border-bottom:2px solid rgba(255,255,255,.18)}}
body::after{{content:'';position:absolute;left:0;right:0;bottom:0;height:16px;background:{Y}}}
"""
PUTIH = f"""
body{{color:{N};background:#F3F5FA;--solid:#DDE3F0}}
.sh{{background:linear-gradient(180deg,rgba(243,245,250,.96) 0%,rgba(243,245,250,.9) 46%,rgba(243,245,250,0) 74%)}}
.shB{{background:linear-gradient(180deg,#F3F5FA 0%,#F3F5FA 54%,rgba(243,245,250,0) 70%)}}
.shC{{background:#F3F5FA}}
.pad{{left:56px;border-left:12px solid {N};padding-left:40px}}
p{{color:#25304F}} .s{{color:#56607A}}
.y{{color:{N};background:linear-gradient(transparent 60%,{Y} 60%,{Y} 92%,transparent 92%)}}
p b,.li b,.row span:last-child{{color:#1D4ED8}}
.tag{{background:{N};color:#fff}}
.card{{background:#fff;border:2px solid #DCE2EE}}
.row{{border-bottom:2px solid #DCE2EE}}
.cta{{background:{N};color:#fff}}
.wm{{color:#25304F!important;text-shadow:none!important;background:rgba(255,255,255,.9);padding:8px 18px;border-radius:12px}}
svg text{{fill:{N}!important}}
svg rect,svg path,svg line,svg polyline,svg circle,svg polygon{{stroke:#25304F!important}}
svg [stroke='#FFC72C']{{stroke:#1D4ED8!important}}
body::after{{content:'';position:absolute;left:0;right:0;bottom:0;height:16px;background:{Y}}}
"""
SKINS = {"foto": FOTO, "putih": PUTIH, "biru": ""}
ROT = ["foto", "putih", "biru", "foto", "putih", "foto", "putih"]
