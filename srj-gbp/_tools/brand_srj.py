import sys
from PIL import Image, ImageFilter, ImageStat
PILL="/home/claude/msr-carousel/srj-gbp/_tools/logo_pill.png"
def busyness(im,box):
    g=im.convert("L").crop(box); return ImageStat.Stat(g.filter(ImageFilter.FIND_EDGES)).mean[0]+ImageStat.Stat(g).stddev[0]*0.5
def brand(src,out,force=None):
    im=Image.open(src).convert("RGB")
    if im.width<1080: im=im.resize((1080,int(im.height*1080/im.width)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5,60,3))
    elif im.width>1600: im=im.resize((1600,int(im.height*1600/im.width)),Image.LANCZOS)
    im=im.convert("RGBA"); W,H=im.size
    pill=Image.open(PILL); pw=int(W*0.80); ph=int(pill.height*pw/pill.width); pill=pill.resize((pw,ph),Image.LANCZOS)
    m=int(W*0.04)
    top=(W-pw,m,W,m+ph); bot=(W-pw,H-m-ph,W,H-m)
    pos=force or ("top" if busyness(im,top)<=busyness(im,bot) else "bottom")
    y=m if pos=="top" else H-m-ph
    sh=Image.new("RGBA",im.size,(0,0,0,0)); a=pill.split()[3].point(lambda v:int(v*0.45))
    blk=Image.new("RGBA",pill.size,(0,0,0,255)); blk.putalpha(a); sh.alpha_composite(blk,(W-pw+6,y+8))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    im.alpha_composite(pill,(W-pw,y)); im.convert("RGB").save(out,quality=92); return pos
if __name__=="__main__": print(brand(sys.argv[1],sys.argv[2]))
