"""SRJ skins (Nana 21 Des: jangan merah semua + overlay merah transparan; foto bersih + line merah, variatif).
FOTO: foto natural, gelap netral cuma di atas, line merah kiri judul + garis merah bawah, highlight merah di kata kunci.
PUTIH: latar terang, teks gelap, aksen merah.
MERAH: gaya lama, maks 1x/minggu."""
RED = "#E0182D"
FOTO = f"""
.sh{{background:linear-gradient(180deg,rgba(0,0,0,.78) 0%,rgba(0,0,0,.55) 42%,rgba(0,0,0,.08) 72%,rgba(0,0,0,0) 100%)}}
.shB{{background:linear-gradient(180deg,#141414 0%,#141414 54%,rgba(0,0,0,0) 70%)}}
.shC{{background:#151515}}
.pad{{left:56px;border-left:12px solid {RED};padding-left:40px}}
.y{{color:#fff;background:linear-gradient(transparent 64%,{RED} 64%,{RED} 92%,transparent 92%)}}
p b,.li b,.row span:last-child{{color:#FF5A68}}
.tag{{background:{RED};color:#fff}}
.card{{background:rgba(0,0,0,.6);border:2px solid rgba(255,255,255,.18)}}
.row{{border-bottom:2px solid rgba(255,255,255,.18)}}
.cta{{background:{RED};color:#fff}}
body::after{{content:'';position:absolute;left:0;right:0;bottom:0;height:16px;background:{RED}}}
"""
PUTIH = f"""
body{{color:#1A1A1A;background:#F4F1EC}}
.sh{{background:linear-gradient(180deg,rgba(244,241,236,.96) 0%,rgba(244,241,236,.9) 46%,rgba(244,241,236,0) 74%)}}
.shB{{background:linear-gradient(180deg,#F4F1EC 0%,#F4F1EC 54%,rgba(244,241,236,0) 70%)}}
.shC{{background:#F4F1EC}}
.pad{{left:56px;border-left:12px solid {RED};padding-left:40px}}
p{{color:#2B2B2B}} .s{{color:#5A5A5A}}
.y,p b,.li b,.row span:last-child{{color:{RED}}}
.tag{{background:{RED};color:#fff}}
.card{{background:#fff;border:2px solid #E4DDD4}}
.row{{border-bottom:2px solid #E4DDD4}}
.cta{{background:{RED};color:#fff}}
.wm{{color:#2B2B2B!important;text-shadow:none!important}}
.badge{{border:2px solid #E4DDD4}}
body{{--solid:#E9E3DA}}
.wm{{background:rgba(255,255,255,.9);padding:8px 18px;border-radius:12px;left:56px!important}}
svg text{{fill:#1A1A1A!important}}
svg rect,svg path,svg line,svg polyline,svg circle,svg polygon{{stroke:#2B2B2B!important}}
svg [stroke='#FFC72C'],svg [fill='#FFC72C']{{stroke:{RED}!important}}
body::after{{content:'';position:absolute;left:0;right:0;bottom:0;height:16px;background:{RED}}}
"""
SKINS = {"foto": FOTO, "putih": PUTIH, "merah": ""}
ROT = ["foto", "putih", "foto", "putih", "merah", "foto", "putih"]
