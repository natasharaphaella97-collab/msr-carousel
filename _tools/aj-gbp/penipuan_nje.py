import sys
sys.path.insert(0,'/home/claude/msr-carousel/_tools/aj-gbp')
import penipuan_aj as P
from PIL import Image, ImageDraw, ImageFont, ImageFilter
def make(src,out,phone,name='NEW JAWA ELEKTRINDO'):
    tmp=out+'.tmp.jpg'
    # build with AJ template but blank header: draw bands only
    im=P.square(src).convert('RGBA'); W=1080
    m=round(W*0.045); size=96
    d=ImageDraw.Draw(im)
    while True:
        f=ImageFont.truetype(P.FB,size); b=d.textbbox((0,0),name,font=f)
        if b[2]-b[0]<=W-2*m or size<40: break
        size-=2
    sh=Image.new('RGBA',im.size,(0,0,0,0)); sd=ImageDraw.Draw(sh)
    sd.text((m+4,m-b[1]+4),name,font=f,fill=(0,0,0,255)); sh=sh.filter(ImageFilter.GaussianBlur(6))
    im.alpha_composite(sh); im.alpha_composite(sh)
    d=ImageDraw.Draw(im); d.text((m,m-b[1]),name,font=f,fill=P.Y)
    im.convert('RGB').save(tmp,quality=95)
    # reuse AJ bottom bands by calling make on pre-headed image with a no-op logo path trick
    base=Image.open(tmp).convert('RGBA')
    d=ImageDraw.Draw(base); Y=P.Y; DARK=P.DARK
    y1=838; y2=905
    d.rectangle((0,y1,W,y2),fill=Y)
    ft=ImageFont.truetype(P.FBo,34); t='HATI-HATI PENIPUAN! NOMOR RESMI HANYA INI'
    tb=d.textbbox((0,0),t,font=ft); tw=tb[2]-tb[0]; s=34; gx=16
    x=(W-(tw+2*(s+gx)))//2; cy=(y1+y2)//2
    P.tri(d,x,cy-s//2-2,s); d.text((x+s+gx,cy-(tb[3]+tb[1])//2),t,font=ft,fill=DARK); P.tri(d,x+s+gx+tw+gx,cy-s//2-2,s)
    d.rectangle((0,y2,W,W),fill=DARK)
    r=58; g=30; sz=112
    while True:
        fp=ImageFont.truetype(P.FB,sz); pb=d.textbbox((0,0),phone,font=fp); pw=pb[2]-pb[0]
        if 2*r+g+pw<=W-80 or sz<60: break
        sz-=4
    x=(W-(2*r+g+pw))//2; cy=(y2+W)//2
    d.ellipse((x,cy-r,x+2*r,cy+r),fill=Y)
    fi=ImageFont.truetype(P.DJ,72); ib=d.textbbox((0,0),'☎',font=fi)
    d.text((x+r-(ib[0]+ib[2])//2,cy-(ib[1]+ib[3])//2),'☎',font=fi,fill=DARK)
    d.text((x+2*r+g,cy-(pb[1]+pb[3])//2),phone,font=fp,fill=(255,255,255))
    base.convert('RGB').save(out,quality=92)
    import os; os.remove(tmp)
if __name__=='__main__': make(sys.argv[1],sys.argv[2],sys.argv[3])
