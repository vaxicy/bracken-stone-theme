# -*- coding: utf-8 -*-
"""Bracken & Stone Theme - icon candidates. Code-drawn, transparent, flat."""
import io, math, os
from PIL import Image, ImageDraw, ImageFont

S=3; W=1024
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,"assets","logo-candidates")

STONE=(232,229,224,255)     # #E8E5E0  pale stone
MOSS=(106,132,100,255)      # #6A8464  mid moss
MOSS_D=(68,99,68,255)       # #446344  deep moss
SAGE=(170,160,144,255)      # #AAA090  sand sage
INK=(46,64,48,255)
OUTLINE=None

LIGHT_BG=(202,204,194,255)
DARK_BG=(34,46,36,255)
LIGHT_INK=(46,64,48,255)
DARK_INK=(232,229,224,255)
FONT_DIR=r"C:\Windows\Fonts"

def font(n,s):
    try: return ImageFont.truetype(os.path.join(FONT_DIR,n),s)
    except Exception: return ImageFont.load_default()
def scr(p): return (p[0]*S,p[1]*S)
def wd(v): return max(1,int(round(v*S)))
def canvas(): return Image.new("RGBA",(W*S,W*S),(0,0,0,0))
def finish(i): return i.resize((W,W),Image.LANCZOS)
def poly(d,pts,c): d.polygon([scr(p) for p in pts],fill=c)
def disc(d,ctr,r,c): d.ellipse([ctr[0]*S-r*S,ctr[1]*S-r*S,ctr[0]*S+r*S,ctr[1]*S+r*S],fill=c)
def rrect(d,b,r,c): d.rounded_rectangle([b[0]*S,b[1]*S,b[2]*S,b[3]*S],radius=r*S,fill=c)
def line(d,pts,c,w): d.line([scr(p) for p in pts],fill=c,width=wd(w),joint="curve")
def bez(p0,p1,p2,n=48):
    out=[]
    for i in range(n+1):
        t=i/n;u=1-t
        out.append((u*u*p0[0]+2*u*t*p1[0]+t*t*p2[0],u*u*p0[1]+2*u*t*p1[1]+t*t*p2[1]))
    return out
def leaf(d,cx,cy,ang,ln,col):
    right=bez((0,0),(ln*0.55,-ln*0.42),(0,-ln))
    left=bez((0,-ln),(-ln*0.55,-ln*0.42),(0,0))
    ca,sa=math.cos(ang),math.sin(ang)
    poly(d,[(cx+x*ca-y*sa,cy+x*sa+y*ca) for x,y in right+left],col)

def frond(d,x0,y0,x1,y1,col,shade,n=5):
    stem=bez((x0,y0),((x0+x1)/2+70,(y0+y1)/2),(x1,y1))
    line(d,stem,INK,14)
    for i in range(n):
        f=(i+1)/(n+1)
        px=stem[int(f*(len(stem)-1))][0]
        py=stem[int(f*(len(stem)-1))][1]
        ln=150*(1-f*0.45)
        leaf(d,px,py,-0.95,ln,col)
        leaf(d,px,py,0.95,ln,shade)

def cand_bracken():
    img=canvas();d=ImageDraw.Draw(img)
    frond(d,512,890,470,190,MOSS,MOSS_D,5)
    return finish(img)

def cand_stones():
    img=canvas();d=ImageDraw.Draw(img)
    disc(d,(512,700),190,STONE)
    disc(d,(380,540),150,MOSS)
    disc(d,(646,520),140,SAGE)
    disc(d,(512,350),120,MOSS_D)
    return finish(img)

def cand_frond_stone():
    img=canvas();d=ImageDraw.Draw(img)
    disc(d,(512,760),180,STONE)
    disc(d,(512,760),120,SAGE)
    frond(d,512,720,512,210,MOSS,MOSS_D,4)
    return finish(img)

def cand_rosette():
    img=canvas();d=ImageDraw.Draw(img)
    for i in range(8):
        a=i*math.pi/4
        bx=512+170*math.cos(a)
        by=512+170*math.sin(a)
        leaf(d,bx,by,a+math.pi/2,150,MOSS if i%2==0 else MOSS_D)
    disc(d,(512,512),96,STONE)
    disc(d,(512,512),44,SAGE)
    return finish(img)

def cand_arch():
    img=canvas();d=ImageDraw.Draw(img)
    r=(724-300)//2
    d.pieslice([300*S,190*S,724*S,(190+2*r)*S],180,360,fill=STONE)
    d.rectangle([300*S,(190+r)*S,724*S,850*S],fill=STONE)
    frond(d,512,830,512,270,MOSS,MOSS_D,4)
    return finish(img)

def cand_woven():
    img=canvas();d=ImageDraw.Draw(img)
    rrect(d,(220,560,804,840),28,STONE)
    for i in range(4):
        line(d,[(250,610+i*55),(774,610+i*55)],MOSS if i%2==0 else SAGE,18)
    frond(d,512,820,512,260,MOSS_D,MOSS,4)
    return finish(img)

CANDIDATES=[
 ("01","bracken-frond",cand_bracken),("02","stacked-stones",cand_stones),
 ("03","frond-on-stone",cand_frond_stone),("04","fern-rosette",cand_rosette),
 ("05","stone-arch",cand_arch),("06","woven-frond",cand_woven),
]

def centered(d,ctr,text,f,col):
    b=d.textbbox((0,0),text,font=f)
    d.text((ctr[0]-(b[2]-b[0])/2-b[0],ctr[1]-(b[3]-b[1])/2-b[1]),text,font=f,fill=col)

def sheet(icons,bg,ink,path):
    cw,ch=420,540;m,g,h=40,26,118
    sw=m*2+cw*3+g*2;sh=m+h+ch*2+g+m
    im=Image.new("RGBA",(sw,sh),bg);d=ImageDraw.Draw(im)
    ft=font("segoeuib.ttf",40);fn=font("segoeuib.ttf",30)
    fna=font("segoeui.ttf",26);fs=font("segoeui.ttf",20)
    centered(d,(sw/2,m+34),"BRACKEN & STONE THEME",ft,ink)
    centered(d,(sw/2,m+82),"icon candidates",fs,ink)
    for i,(num,name,icon) in enumerate(icons):
        r,c=divmod(i,3);gx=m+c*(cw+g);gy=m+h+r*(ch+g)
        im.alpha_composite(icon.resize((260,260),Image.LANCZOS),(gx+(cw-260)//2,gy+30))
        centered(d,(gx+cw/2,gy+330),num,fn,ink)
        centered(d,(gx+cw/2,gy+372),name,fna,ink)
        centered(d,(gx+cw/2,gy+404),"1024 x 1024  PNG",fs,ink)
    save(im.convert("RGB"),path)

def strip(icons,path):
    sz,g,m=150,18,30
    sw=m*2+sz*len(icons)+g*(len(icons)-1);sh=m*2+sz+34
    im=Image.new("RGBA",(sw,sh),LIGHT_BG);d=ImageDraw.Draw(im)
    f=font("segoeuib.ttf",20)
    for i,(num,_n,icon) in enumerate(icons):
        x=m+i*(sz+g)
        im.alpha_composite(icon.resize((sz,sz),Image.LANCZOS),(x,m))
        centered(d,(x+sz/2,m+sz+16),num,f,LIGHT_INK)
    save(im.convert("RGB"),path)

def save(img,path):
    buf=io.BytesIO();img.save(buf,format="PNG")
    os.makedirs(os.path.dirname(path),exist_ok=True)
    with open(path,"wb") as fh: fh.write(buf.getvalue())

def main():
    os.makedirs(OUT,exist_ok=True)
    icons=[]
    for num,name,fn in CANDIDATES:
        icon=fn();box=icon.getbbox()
        if box is None: raise AssertionError(name+" empty")
        if box[0]<70 or box[1]<70 or box[2]>954 or box[3]>954:
            raise AssertionError(name+" out of safe area: "+str(box))
        save(icon,os.path.join(OUT,"%s-%s.png"%(num,name)))
        print("wrote",num,name,box)
        icons.append((num,name,icon))
    sheet(icons,LIGHT_BG,LIGHT_INK,os.path.join(OUT,"contact-light.png"))
    sheet(icons,DARK_BG,DARK_INK,os.path.join(OUT,"contact-dark.png"))
    strip(icons,os.path.join(OUT,"inline-strip.png"))
    print("wrote contact sheets")

if __name__=="__main__": main()
