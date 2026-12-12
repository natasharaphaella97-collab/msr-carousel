import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
FB='/tmp/fonts/Poppins-Black.ttf'; FBo='/tmp/fonts/Poppins-Bold.ttf'
DJ='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
Y=(254,200,20); DARK=(20,20,20)
def make_logo(src='/home/claude/msr-carousel/_tools/aj-gbp/logo_full_src.png',out='/home/claude/aj/logo_icon.png'):
    im=Image.open(src).convert('RGBA'); a=np.array(im)
    rgb=im.convert('RGB'); ImageDraw.floodfill(rgb,(0,0),(255,0,255),thresh=40)
    m=np.array(rgb); bg=(m[:,:,0]==255)&(m[:,:,1]==0)&(m[:,:,2]==255); a[bg,3]=0
    o=Image.fromarray(a); o=o.crop(o.getbbox()); al=np.array(o)[:,:,3]; rows=al.sum(1)
    gap=[i for i in range(len(rows)) if rows[i]==0][0]; ic=o.crop((0,0,o.width,gap)); ic=ic.crop(ic.getbbox()); ic.save(out)
def square(src):
    im=Image.open(src).convert('RGB'); w,h=im.size; s=min(w,h)
    im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s))
    if s<1080: im=im.resize((1080,1080),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
    else: im=im.resize((1080,1080),Image.LANCZOS)
    return im
def tri(d,x,y,s):
    d.polygon([(x,y+s),(x+s/2,y),(x+s,y+s)],fill=DARK)
    d.rectangle((x+s/2-s*0.06,y+s*0.32,x+s/2+s*0.06,y+s*0.68),fill=Y); d.ellipse((x+s/2-s*0.07,y+s*0.76,x+s/2+s*0.07,y+s*0.9),fill=Y)
def make(src,out,phone,logo='/home/claude/aj/logo_icon.png'):
    im=square(src).convert('RGBA'); W=1080
    # header
    m=round(W*0.04); lh=round(W*0.17)
    lg=Image.open(logo).convert('RGBA'); lg=lg.resize((round(lg.width*lh/lg.height),lh),Image.LANCZOS)
    fb=ImageFont.truetype(FB,round(W*0.085)); fs=ImageFont.truetype(FB,round(W*0.036))
    d=ImageDraw.Draw(im); bb=d.textbbox((0,0),'ABADI JAYA',font=fb); sb=d.textbbox((0,0),'Toko Listrik',font=fs)
    gap=round(W*0.008); th=(sb[3]-sb[1])+gap+(bb[3]-bb[1]); y0=m
    tx=m+lg.width+round(W*0.025); ty=y0+(lh-th)//2
    sh=Image.new('RGBA',im.size,(0,0,0,0)); sd=ImageDraw.Draw(sh); o=4
    sd.text((tx+o,ty-sb[1]+o),'Toko Listrik',font=fs,fill=(0,0,0,255))
    sd.text((tx+o,ty+(sb[3]-sb[1])+gap-bb[1]+o),'ABADI JAYA',font=fb,fill=(0,0,0,255))
    sd.ellipse((m+o,y0+o,m+lg.width+o,y0+lh+o),fill=(0,0,0,200)); sh=sh.filter(ImageFilter.GaussianBlur(6))
    im.alpha_composite(sh); im.alpha_composite(sh); im.alpha_composite(lg,(m,y0))
    d=ImageDraw.Draw(im)
    d.text((tx,ty-sb[1]),'Toko Listrik',font=fs,fill=(255,255,255)); d.text((tx,ty+(sb[3]-sb[1])+gap-bb[1]),'ABADI JAYA',font=fb,fill=Y)
    # warning band
    y1=838; y2=905
    d.rectangle((0,y1,W,y2),fill=Y)
    f=ImageFont.truetype(FBo,34); t='HATI-HATI PENIPUAN! NOMOR RESMI HANYA INI'
    tb=d.textbbox((0,0),t,font=f); tw=tb[2]-tb[0]; s=34; gapx=16
    total=tw+2*(s+gapx); x=(W-total)//2; cy=(y1+y2)//2
    tri(d,x,cy-s//2-2,s); d.text((x+s+gapx,cy-(tb[3]+tb[1])//2),t,font=f,fill=DARK); tri(d,x+s+gapx+tw+gapx,cy-s//2-2,s)
    # phone band
    d.rectangle((0,y2,W,W),fill=DARK)
    r=58; gx=30; size=112
    while True:
        fp=ImageFont.truetype(FB,size); pb=d.textbbox((0,0),phone,font=fp); pw=pb[2]-pb[0]
        if 2*r+gx+pw<=W-80 or size<60: break
        size-=4
    total=2*r+gx+pw; x=(W-total)//2; cy=(y2+W)//2
    d.ellipse((x,cy-r,x+2*r,cy+r),fill=Y)
    fi=ImageFont.truetype(DJ,72); ib=d.textbbox((0,0),'☎',font=fi)
    d.text((x+r-(ib[0]+ib[2])//2,cy-(ib[1]+ib[3])//2),'☎',font=fi,fill=DARK)
    d.text((x+2*r+gx,cy-(pb[1]+pb[3])//2),phone,font=fp,fill=(255,255,255))
    im.convert('RGB').save(out,quality=92)
if __name__=='__main__':
    make_logo(); make(sys.argv[1],sys.argv[2],sys.argv[3])
