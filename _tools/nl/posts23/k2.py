import sys; sys.path.insert(0,"posts23"); from altgen import alt
from helpers3 import *
C=PALETTE['sky']
OUT="/home/claude/nl-out/v23-01-05-ig-pedicure"
SLIDES=[
 magazine_cover("/home/claude/msr-carousel/_tools/nl/photos/h-skintone.jpg","NAIL LAB","EDISI KAKI","Kaki juga perlu dimanja",[("01","Habis liburan, kulit kering"),("02","Kutikula kaki kasar"),("03","Mau pakai sandal")],pos='100% 100%',size='150% auto',acc='#BFE0FF'),
 sticky("Yang sering kelupaan: kaki.","Habis libur panjang, kaki biasanya paling capek. Pedicure bikin kuku kaki rapi dan kulit lebih halus.",C['bg'],paper='#FFFFFF'),
 editorial_list("PEDICURE","Kapan perlu?",[("Habis liburan","kulit kering & kulit mati numpuk"),("Mau pakai sandal","biar kuku kaki rapi"),("Kutikula kasar","dirapihin & dilembapin"),("Kuku kaki tebal","dipotong & dibentuk aman")],C['bg'],C['ink'],C['acc']),
 stamp_checklist("Di rumah, sambil nunggu…",["Pakai lotion kaki tiap malam","Potong kuku kaki lurus, jangan melengkung","Keringkan sela jari habis mandi","Pakai alas kaki yang nggak sempit"],"RAWAT",C['bg'],C['ink'],stampc='#2F6FDB'),
 ask("Terakhir pedicure kapan?","tulis di comment, atau DM buat booking ↓",C['bg'],C['ink'],C['acc'],'?'),
]
CAP="Nail studio Surabaya: Habis libur panjang, kaki sering paling kelupaan. Pedicure bikin kuku kaki rapi, kutikula lembap, dan kulit lebih halus. Sambil nunggu, rawat di rumah: lotion tiap malam, potong kuku kaki lurus, keringkan sela jari. Terakhir pedicure kapan? Tulis di comment, atau DM buat booking.\n#nailartsurabaya #naillabsurabaya #pedicuresurabaya #nailstudiosurabaya #rawatkaki"
TITLE="Kaki juga perlu dimanja"
ALT=alt("Nail studio Surabaya",["Pedicure, kaki juga perlu dimanja","Habis liburan kaki paling capek","Kapan perlu pedicure: habis liburan, mau pakai sandal, kutikula kasar","Rawat kaki di rumah: lotion, potong lurus, keringkan sela jari","Terakhir pedicure kapan, DM buat booking"])
