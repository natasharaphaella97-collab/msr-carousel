import sys; sys.path.insert(0,'posts21b'); from _base import old
from helpers3 import *
o=old('k3'); C=PALETTE['peach']
OUT="/home/claude/nl-out/v21b-12-31-ig-checklist-datang"
SLIDES=[
 magazine_cover("/home/claude/msr-carousel/_tools/nl/photos/h-almond.jpg","NAIL LAB","SEBELUM KE STUDIO","Cek 5 hal ini dulu",[("5","hal kecil yang sering lupa"),("→","biar gel lebih awet")],pos='50% 50%',acc='#FFD3BD'),
 sticky("Biar hasilnya awet & nggak buang waktu.","5 hal kecil ini sering kelupaan, padahal ngaruh ke hasil.",C['bg'],paper='#FFFFFF'),
 stamp_checklist("Checklist",["Simpan foto desain yang kamu mau","Jangan pakai hand cream dulu","Kutikula jangan digunting sendiri","Datang 5 menit lebih awal","Bilang kalau kuku tipis / alergi"],"SIAP!",C['bg'],C['ink'],stampc='#D9502A'),
 editorial_list("ALASANNYA","Kenapa penting?",[("Foto desain","konsultasi lebih cepat"),("Tanpa hand cream","gel nempel lebih kuat"),("Kutikula utuh","nggak perih & lebih rapi"),("Bilang kondisi kuku","perawatan lebih pas")],'#FFF4EC',C['ink'],C['acc']),
 ask("Mana yang paling sering kamu lupa?","tulis di comment, atau DM buat booking ↓",C['bg'],C['ink'],C['acc'],'✓'),
]
CAP=o['CAP']; TITLE=o['TITLE']; ALT=o['ALT']
