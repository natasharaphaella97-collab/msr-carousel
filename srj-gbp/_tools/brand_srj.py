import sys
from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageStat
YEL=(200,24,48,255); F="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"; TILE="/home/claude/msr-carousel/srj-gbp/_tools/logo_tile.png"
def busyness(im,box):
    g=im.convert("L").crop(box); return ImageStat.Stat(g.filter(ImageFilter.FIND_EDGES)).mean[0]+ImageStat.Stat(g).stddev[0]*0.5
def brand(src,out,force=None):
    im=Image.open(src).convert("RGB")
    if im.width<1080: im=im.resize((1080,int(im.height*1080/im.width)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5,60,3))
    elif im.width>1600: im=im.resize((1600,int(im.height*1600/im.width)),Image.LANCZOS)
    im=im.convert("RGBA"); W,H=im.size
    m=int(W*0.037); gap=int(W*0.025); lh=int(W*0.19); tile=Image.open(TILE).resize((lh,lh),Image.LANCZOS)
    maxw=W-m-(m+lh+gap); s=int(W*0.13)
    while max(ImageFont.truetype(F,s).getbbox("SUMBER")[2],ImageFont.truetype(F,s).getbbox("REJEKI JAYA")[2])>maxw: s-=2
    f=ImageFont.truetype(F,s); fs=ImageFont.truetype(F,int(s*0.42))
    cap=f.getbbox("A")[3]; lineh=int(cap*0.90); smallh=int(fs.getbbox("A")[3]*1.25); blockh=smallh+lineh*2; bh=max(lh,blockh)
    top=(m,m,W-m,m+bh); bot=(m,H-m-bh,W-m,H-m)
    pos=force or ("top" if busyness(im,top)<=busyness(im,bot) else "bottom")
    y0=m if pos=="top" else H-m-bh; ly=y0+(bh-lh)//2; tx=m+lh+gap; ty=y0+(bh-blockh)//2; off=max(3,int(s*0.05))
    rows=[("TOKO BESI",fs,"white",ty),("SUMBER",f,YEL,ty+smallh),("REJEKI JAYA",f,YEL,ty+smallh+lineh)]
    sh=Image.new("RGBA",im.size,(0,0,0,0)); ds=ImageDraw.Draw(sh)
    for t,fn,_,y in rows: ds.text((tx+off,y+off),t,font=fn,fill=(0,0,0,170),anchor="lt",stroke_width=2,stroke_fill=(0,0,0,170))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4))); d=ImageDraw.Draw(im)
    for t,fn,c,y in rows: d.text((tx,y),t,font=fn,fill=c,anchor="lt",stroke_width=(max(2,int(fn.size*0.06)) if c!="white" else 0),stroke_fill="white")
    im.alpha_composite(tile,(m,ly)); im.convert("RGB").save(out,quality=92); return pos
if __name__=="__main__": print(brand(sys.argv[1],sys.argv[2]))
