# Versi TikTok 3:4 (1080x1440) post "nomor resmi" AJ — Nana 2 Jan 2027.
# UI TikTok nutup ±120px atas (kolom search), kanan bawah (tombol) dan ±25% bawah (nama akun/caption),
# jadi band peringatan + nomor ditaruh di ATAS (y 130-350), foto kotak (sudah ada header logo) di bawahnya.
# Pakai: python3 penipuan_aj_tt.py <foto_1080_kotak> <out.jpg> [nomor]
import sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,__file__.rsplit('/',1)[0]); from penipuan_aj_45 import tri, FB, FBo, DJ, Y, DARK
W,H=1080,1440
def make(src,out,phone='0897-6849-715'):
    im=Image.new('RGB',(W,H),DARK); im.paste(Image.open(src).convert('RGB').resize((W,W)),(0,H-W)); d=ImageDraw.Draw(im)
    y1=130; y2=y1+70
    d.rectangle((0,y1,W,y2),fill=Y)
    f=ImageFont.truetype(FBo,30); t='HATI-HATI PENIPUAN! NOMOR RESMI HANYA INI'
    tb=d.textbbox((0,0),t,font=f); tw=tb[2]-tb[0]; s=30; gx=12
    x=(W-(tw+2*(s+gx)))//2; cy=(y1+y2)//2
    tri(d,x,cy-s//2-2,s); d.text((x+s+gx,cy-(tb[3]+tb[1])//2),t,font=f,fill=DARK); tri(d,x+s+gx+tw+gx,cy-s//2-2,s)
    r=54; g=26; size=112
    while True:
        fp=ImageFont.truetype(FB,size); pb=d.textbbox((0,0),phone,font=fp); pw=pb[2]-pb[0]
        if 2*r+g+pw<=W-160 or size<60: break
        size-=4
    x=(W-(2*r+g+pw))//2; cy=y2+(H-W-y2)//2
    d.ellipse((x,cy-r,x+2*r,cy+r),fill=Y)
    fi=ImageFont.truetype(DJ,66); ib=d.textbbox((0,0),'☎',font=fi)
    d.text((x+r-(ib[0]+ib[2])//2,cy-(ib[1]+ib[3])//2),'☎',font=fi,fill=DARK)
    d.text((x+2*r+g,cy-(pb[1]+pb[3])//2),phone,font=fp,fill=(255,255,255))
    im.save(out,quality=92)
if __name__=='__main__':
    a=sys.argv; make(a[1],a[2],a[3] if len(a)>3 else '0897-6849-715')
