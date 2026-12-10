import sys,asyncio
sys.path.insert(0,'/home/claude/msr-carousel/_tools/nanihongo')
import covers as C
PH='/home/claude/msr-carousel/_tools/nanihongo/photos/'
K={
'1012_2000_kinshi':C.kanji("禁止","kinshi","Dilarang","Kuis: tebak 4 tanda ini",PH+"p_shinjuku_night.jpg"),
'1220_kansha':C.kanji("感謝","kansha","Terima kasih","Makasih di Jepang ada levelnya",PH+"p_qr.jpg"),
'1420_senpai':C.kanji("先輩","senpai","Senior","Salah panggil = dicap nggak sopan",PH+"p_ic.jpg"),
'1520_onegai':C.kanji("お願い","onegai","Minta tolong","Minta tolong juga ada levelnya",PH+"p_togakushi_cedar_snow.jpg"),
'1620_muri':C.kanji("無理","muri","Nggak bisa","Nolak juga ada levelnya",PH+"p_kyoto_ninenzaka_dusk.jpg"),
'1810_kanpu':C.kanji("還付","kanpu","Pajak dibalikin","Gaji Desember bisa beda",PH+"p_card.jpg"),
'1910_kikoku':C.kanji("帰国","kikoku","Pulang ke Indonesia","6 urusan sebelum pulang for good",PH+"p_shinjuku_night.jpg"),
'2020_daijoubu':C.kanji("大丈夫","daijoubu","Iya? Nggak? Aman?","1 kata, 4 arti beda",PH+"p_shibuya_centergai.jpg"),
}
asyncio.run(C.render(list(K.values()),[k+'.png' for k in K]))
