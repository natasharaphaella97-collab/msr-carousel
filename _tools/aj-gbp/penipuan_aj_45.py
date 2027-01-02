# Versi 4:5 (1080x1350) post "nomor resmi" IG — Nana 2 Jan 2027: feed IG sekarang grid 3:4, versi kotak kepotong kiri-kanan.
# Foto asli (1080x1080, sudah ada header logo AJ) di atas, band peringatan + nomor di bawah.
# Semua teks dalam lebar aman 1012px (grid 3:4 motong ±34px kiri-kanan dari 4:5).
# Pakai: python3 penipuan_aj_45.py <foto_1080_kotak> <out.jpg> [nomor] [H=1350]
import sys
from PIL import Image, ImageDraw, ImageFont
FB='/tmp/fonts/Poppins-Black.ttf'; FBo='/tmp/fonts/Poppins-Bold.ttf'
DJ='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
Y=(254,200,20); DARK=(20,20,20); W=1080
def tri(d,x,y,s):
    d.polygon([(x,y+s),(x+s/2,y),(x+s,y+s)],fill=DARK)
    d.rectangle((x+s/2-s*0.06,y+s*0.32,x+s/2+s*0.06,y+s*0.68),fill=Y); d.ellipse((x+s/2-s*0.07,y+s*0.76,x+s/2+s*0.07,y+s*0.9),fill=Y)
def make(src,out,phone='0897-6849-715',H=1350):
    ph=Image.open(src).convert('RGB')
    band=H-W                      # 270 (4:5) atau 360 (3:4)
    top=W-max(0,300-band)         # kalau band kurang dari 300, foto ditumpuk sedikit
    im=Image.new('RGB',(W,H),DARK); im.paste(ph.resize((W,W)),(0,0)); d=ImageDraw.Draw(im)
    y1=top if band>=300 else H-300; y2=y1+72
    d.rectangle((0,y1,W,y2),fill=Y)
    f=ImageFont.truetype(FBo,32); t='HATI-HATI PENIPUAN! NOMOR RESMI HANYA INI'
    tb=d.textbbox((0,0),t,font=f); tw=tb[2]-tb[0]; s=32; gx=14
    x=(W-(tw+2*(s+gx)))//2; cy=(y1+y2)//2
    tri(d,x,cy-s//2-2,s); d.text((x+s+gx,cy-(tb[3]+tb[1])//2),t,font=f,fill=DARK); tri(d,x+s+gx+tw+gx,cy-s//2-2,s)
    d.rectangle((0,y2,W,H),fill=DARK)
    r=56; g=28; size=116
    while True:
        fp=ImageFont.truetype(FB,size); pb=d.textbbox((0,0),phone,font=fp); pw=pb[2]-pb[0]
        if 2*r+g+pw<=W-140 or size<60: break
        size-=4
    x=(W-(2*r+g+pw))//2; cy=(y2+H)//2
    d.ellipse((x,cy-r,x+2*r,cy+r),fill=Y)
    fi=ImageFont.truetype(DJ,70); ib=d.textbbox((0,0),'☎',font=fi)
    d.text((x+r-(ib[0]+ib[2])//2,cy-(ib[1]+ib[3])//2),'☎',font=fi,fill=DARK)
    d.text((x+2*r+g,cy-(pb[1]+pb[3])//2),phone,font=fp,fill=(255,255,255))
    im.save(out,quality=92)
if __name__=='__main__':
    a=sys.argv; make(a[1],a[2],a[3] if len(a)>3 else '0897-6849-715',int(a[4]) if len(a)>4 else 1350)
