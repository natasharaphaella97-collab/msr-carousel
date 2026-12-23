from helpers2 import *
import sys; sys.path.insert(0,'posts21'); from altgen import alt
THEME=THEMES['peach']
PHOTO="/home/claude/msr-carousel/_tools/nl/photos/h-primer-hands.jpg"; POS="100% 100%"; STRIPSIZE="150% auto"
OUT="/home/claude/nl-out/v21-12-31-ig-checklist-datang"
TAG="SEBELUM DATANG"
HEADLINE="Cek 5 hal ini sebelum ke nail studio"
BIG="5 cek"
SLIDES=[
 hook("Biar hasilnya <em>awet</em> dan nggak buang waktu di studio.","5 hal kecil ini sering kelupaan, padahal ngaruh ke hasil."),
 notes("Checklist",["1. Simpan foto desain yang kamu mau","2. Jangan pakai hand cream dulu","3. Kutikula jangan digunting sendiri","4. Datang 5 menit lebih awal","5. Bilang kalau kuku tipis atau alergi"],None,"Sebelum datang"),
 notes("Kenapa penting?",[("Foto desain","konsultasi lebih cepat"),("Tanpa hand cream","gel nempel lebih kuat"),("Kutikula utuh","nggak perih & rapi"),("Bilang kondisi kuku","perawatan pas")],None,"Alasannya"),
 ask("Dari 5 ini, mana yang <em>sering kamu lupa</em>?","Tulis di comment, atau DM buat booking ↓"),
]
CAP="Harga gel polish: Sebelum ke nail studio, cek 5 hal ini biar gel lebih awet dan nggak buang waktu. Simpan foto desain, jangan pakai hand cream dulu, kutikula jangan digunting sendiri, datang 5 menit lebih awal, dan bilang kalau kuku tipis atau alergi. Mana yang sering kamu lupa? Tulis di comment, atau DM buat booking.\n#nailartsurabaya #naillabsurabaya #gelpolish #nailstudiosurabaya #tipskuku"
TITLE="Cek 5 hal ini sebelum ke nail studio"
ALT=alt("Harga gel polish",["Checklist 5 hal sebelum ke nail studio","Biar gel awet dan nggak buang waktu","Simpan foto desain, tanpa hand cream, kutikula utuh, datang awal, bilang kondisi kuku","Alasan checklist sebelum nail art","Hal yang sering lupa sebelum ke nail studio"])
