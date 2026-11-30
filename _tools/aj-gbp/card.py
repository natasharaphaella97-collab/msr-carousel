import sys, math
from PIL import Image, ImageDraw, ImageFont
Y=(254,200,20); W=(255,255,255)
FB='/tmp/fonts/Poppins-Black.ttf'; FM='/tmp/fonts/Poppins-Bold.ttf'
def fit(d,text,font_path,maxw,start):
    s=start
    while s>20:
        f=ImageFont.truetype(font_path,s)
        if d.textlength(text,font=f)<=maxw: return f
        s-=2
    return ImageFont.truetype(font_path,s)
def icon(d,cx,cy,r,kind):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=Y,width=12)
    if kind=='bolt':
        p=[(0.15,-0.62),(-0.38,0.08),(0.0,0.08),(-0.15,0.62),(0.38,-0.08),(0.0,-0.08)]
        d.polygon([(cx+x*r,cy+y*r) for x,y in p],outline=Y,width=10)
    elif kind=='dots':
        for i,c in enumerate([(220,40,40),(40,190,80),Y]):
            x=cx+(i-1)*r*0.55; rr=r*0.22
            d.ellipse((x-rr,cy-rr,x+rr,cy+rr),fill=c)
    elif kind=='cable':
        d.arc((cx-r*0.55,cy-r*0.55,cx+r*0.55,cy+r*0.55),200,520,fill=Y,width=12)
        d.rectangle((cx+r*0.25,cy-r*0.18,cx+r*0.6,cy+r*0.18),outline=Y,width=10)
        for dy in(-0.09,0.09): d.line((cx+r*0.6,cy+dy*r,cx+r*0.78,cy+dy*r),fill=Y,width=10)
    elif kind=='box':
        d.rectangle((cx-r*0.42,cy-r*0.55,cx+r*0.42,cy+r*0.55),outline=Y,width=10)
        d.line((cx+r*0.25,cy-r*0.1,cx+r*0.25,cy+r*0.1),fill=Y,width=10)
    elif kind=='knob':
        d.ellipse((cx-r*0.45,cy-r*0.45,cx+r*0.45,cy+r*0.45),outline=Y,width=10)
        d.line((cx,cy,cx+r*0.3,cy-r*0.3),fill=Y,width=14)
    elif kind=='bars':
        for i in range(4):
            y=cy-r*0.45+i*r*0.3; d.rounded_rectangle((cx-r*0.55,y-r*0.07,cx+r*0.55,y+r*0.07),radius=6,outline=Y,width=8)
    elif kind=='therm':
        d.rounded_rectangle((cx-r*0.12,cy-r*0.6,cx+r*0.12,cy+r*0.25),radius=int(r*0.12),outline=Y,width=10)
        d.ellipse((cx-r*0.25,cy+r*0.15,cx+r*0.25,cy+r*0.65),fill=Y)
    elif kind=='house':
        d.line([(cx-r*0.5,cy-r*0.05),(cx,cy-r*0.5),(cx+r*0.5,cy-r*0.05)],fill=Y,width=12,joint='curve')
        d.rectangle((cx-r*0.38,cy-r*0.05,cx+r*0.38,cy+r*0.5),outline=Y,width=10)
        p=[(0.05,-0.0),(-0.12,0.25),(0.0,0.25),(-0.05,0.45),(0.12,0.18),(0.0,0.18)]
        d.polygon([(cx+x*r,cy+y*r) for x,y in p],fill=Y)
def card(out,l1,l2,l2y,bullets,kind):
    im=Image.new('RGB',(1080,1080),(0,0,0)); d=ImageDraw.Draw(im)
    x=56
    f1=fit(d,l1,FB,968,150); d.text((x,430),l1,font=f1,fill=Y,anchor='ls')
    y2=430+ (f1.size*0.78)
    f2=fit(d,l2+' '+l2y,FB,968,84)
    d.text((x,y2),l2,font=f2,fill=W,anchor='ls')
    if l2y: d.text((x+d.textlength(l2+' ',font=f2),y2),l2y,font=f2,fill=Y,anchor='ls')
    fb=ImageFont.truetype(FM,34); by=y2+90
    for b in bullets:
        words=b.split(); lines=['']
        for w_ in words:
            t=(lines[-1]+' '+w_).strip()
            if d.textlength(t,font=fb)<=600: lines[-1]=t
            else: lines.append(w_)
        d.rectangle((x,by-30,x+26,by-4),fill=Y)
        for ln in lines:
            d.text((x+44,by),ln,font=fb,fill=W,anchor='ls'); by+=46
        by+=22
    icon(d,880,860,150,kind)
    d.line([(0,955),(300,955),(360,1010),(650,1010)],fill=Y,width=14)
    d.line([(0,985),(290,985),(345,1040),(540,1040)],fill=Y,width=6)
    for i in range(4):
        x0=500+i*40; d.polygon([(x0,1000),(x0+22,1000),(x0+2,1025),(x0-20,1025)],fill=Y)
    im.save(out)
