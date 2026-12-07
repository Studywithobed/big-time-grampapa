import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, math
U='/mnt/user-data/uploads/'
F='/usr/share/fonts/opentype/inter/'
fl=lambda n,s: ImageFont.truetype(F+n,s)
W,H,FPS=1080,1920,30
ORG=(253,136,66); YEL=(245,196,0); WHITE=(245,240,230); RED=(232,86,90); GREY=(170,160,150)
os.makedirs('df',exist_ok=True)
 
def cartoonize(path):
    im=Image.open(U+path).convert('RGB'); a=np.asarray(im).astype(np.float32)
    refs=[((255,255,255),(244,234,210)),   # background -> paper
          ((34,38,41),(186,58,54)),        # bearish dark candles -> red ink
          ((0,0,0),(120,30,30)),           # black labels
          ((117,137,155),(46,150,108))]    # bullish grey-blue -> green
    out=a.copy()
    for ref,tgt in refs:
        d=np.sqrt(((a-np.array(ref))**2).sum(-1))
        w=np.clip(1-d/70,0,1)[...,None]
        out+=w*(np.array(tgt)-np.array(ref))
    out=np.clip(out,0,255)
    # ink outlines from luminance edges
    lum=Image.fromarray(a.mean(-1).astype(np.uint8))
    e=np.asarray(lum.filter(ImageFilter.FIND_EDGES)).astype(np.float32)
    e=Image.fromarray(np.clip(e*3,0,255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    e=np.asarray(e).astype(np.float32)[...,None]/255*0.85
    out=out*(1-e)+np.array((38,28,24))*e
    # paper grain
    rng=np.random.default_rng(1); g=rng.normal(0,5,out.shape[:2])[...,None]
    out=np.clip(out+g,0,255).astype(np.uint8)
    return Image.fromarray(out)
 
def sc(path,box):
    im=Image.open(U+path); s=im.width/(2408 if im.width>3000 else im.width)
    return tuple(v*s for v in box)
 
SRC={}
def src(p):
    if p not in SRC: SRC[p]=cartoonize(p)
    return SRC[p]
 
ease=lambda x: x*x*(3-2*x)
def crop_at(p,b0,b1,u):
    im=src(p); b0=sc(p,b0); b1=sc(p,b1); k=ease(u)
    b=[b0[i]+(b1[i]-b0[i])*k for i in range(4)]
    side=min(b[2]-b[0],b[3]-b[1]); cx=(b[0]+b[2])/2; cy=(b[1]+b[3])/2
    box=(cx-side/2,cy-side/2,cx+side/2,cy+side/2)
    return im.resize((1000,1000),Image.LANCZOS,box=box)
 
def wrap(d,t,f,mw):
    out=[];cur=''
    for w in t.split():
        x=(cur+' '+w).strip()
        if d.textlength(x,font=f)<=mw: cur=x
        else: out.append(cur);cur=w
    out.append(cur);return out
 
rng=np.random.default_rng(7)
GRAIN=[Image.fromarray(np.clip(rng.normal(128,10,(H,W)),0,255).astype(np.uint8)) for _ in range(6)]
VIG=Image.new('L',(W,H),0); dv=ImageDraw.Draw(VIG)
for r in range(0,60): dv.ellipse((-300+r*10,-200+r*14,W+300-r*10,H+200-r*14),fill=int(r*4.2))
VIG=VIG.filter(ImageFilter.GaussianBlur(60))
 
def base():
    img=Image.new('RGB',(W,H),(22,20,24))
    return img
 
def finish(img,i):
    img=Image.composite(img,Image.new('RGB',(W,H),(0,0,0)),VIG.point(lambda v: 205+int(v*50/255)))
    g=GRAIN[0]
    img=Image.blend(img,Image.merge('RGB',(g,g,g)),0.06)
    return img
 
def footer(d):
    f=fl('Inter-Medium.otf',26)
    d.text((62,1846),'@Bigtimegrampapa',font=f,fill=GREY)
    t='My analysis, not financial advice'; d.text((W-62-d.textlength(t,font=f),1846),t,font=f,fill=GREY)
 
def chart_scene(img,lt,dur,chap,title,narr,p,b0,b1,narr_col=WHITE):
    d=ImageDraw.Draw(img)
    a=min(1,lt/0.6)
    c=crop_at(p,b0,b1,min(1,lt/dur))
    m=Image.new('L',(1000,1000),0); ImageDraw.Draw(m).rounded_rectangle((0,0,999,999),28,fill=255)
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((52,492,1052,1492),30,fill=160)
    img.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(18)))
    d=ImageDraw.Draw(img)
    d.rounded_rectangle((34,454,1046,1466),34,fill=(244,234,210))
    img.paste(c,(40,460),m)
    col=lambda c_: tuple(int(v*a+22*(1-a)) for v in c_)
    d.text((62,250),chap.upper(),font=fl('Inter-SemiBold.otf',34),fill=col(ORG))
    for k,l in enumerate(wrap(d,title,fl('Inter-Bold.otf',72),956)): d.text((62,300+k*84),l,font=fl('Inter-Bold.otf',72),fill=col(WHITE))
    b=min(1,max(0,(lt-0.5)/0.6))
    y=1530
    for txt,cc in narr:
        for l in wrap(d,txt,fl('Inter-Medium.otf',46),956):
            d.text((62,y),l,font=fl('Inter-Medium.otf',46),fill=tuple(int(v*b+22*(1-b)) for v in cc)); y+=62
    footer(d)
 
def card(img,lt,lines):
    d=ImageDraw.Draw(img); a=min(1,lt/0.7)
    tot=sum(s+24 for _,s,_,_ in lines); y=(H-tot)//2
    for t,s,fn,c in lines:
        f=fl(fn,s)
        for l in wrap(d,t,f,960):
            d.text((W//2,y),l,font=f,fill=tuple(int(v*a+22*(1-a)) for v in c),anchor='ma'); y+=int(s*1.2)
        y+=24
    footer(d)
 
S=[
 ('card',3.5,[('A BIG TIME GRAMPAPA DOCUMENTARY',34,'Inter-SemiBold.otf',ORG),('One setup. Two accounts.',96,'Inter-ExtraBold.otf',WHITE),('XAUUSD · November 24, 2026',40,'Inter-Medium.otf',GREY)]),
 ('chart',4,'Chapter 1 · Monthly','The direction',[('Price was already below 4046.12.',WHITE),('The Monthly said down.',WHITE)],'162911d4-image.png',(250,40,1490,1280),(780,300,1430,950)),
 ('chart',3.6,'Chapter 2 · Weekly','The Weekly agreed',[('Sell-side broke.',WHITE),('A strong bearish candle followed.',WHITE)],'870b1bae-image.png',(300,40,1540,1280),(880,300,1440,860)),
 ('chart',3.6,'Chapter 3 · Daily','Lower highs',[('Every Daily high sat under the last one.',WHITE)],'f127e135-image.png',(450,40,1690,1280),(1000,250,1660,910)),
 ('chart',3.6,'Chapter 4 · Daily zone','The RBS',[('Old support at 3653.',WHITE),('Now resistance.',WHITE)],'7fa4c26b-image.png',(1000,80,2380,1460),(1600,450,2250,1100)),
 ('chart',3.6,'Chapter 5 · Rejection','Price came back',[('It tapped the RBS.',WHITE),('The Daily rejected it.',WHITE)],'83e060a5-image.png',(600,100,1800,1300),(900,330,1560,990)),
 ('chart',4.2,'Chapter 6 · 15M','The sequence',[('X, MSS, LQ.',WHITE),('My rules read this on 1H. I used 15M.',RED)],'7d6bb49d-image.png',(500,100,1600,1200),(650,180,1450,980)),
 ('chart',4,'Chapter 7 · 30M','The plan',[('Short 3640.62.',WHITE),('Stop 3656.19. Target 3503.44.',WHITE)],'b4419b0f-image.png',(650,150,1650,1150),(950,380,1550,980)),
 ('chart',4.6,'Chapter 8 · The miss','I wasn\'t there',[('Demo caught it at 3643.04.',WHITE),('My prop account got nothing.',WHITE),('I moved the demo stop mid-trade.',RED)],'9a971f3c-image.png',(900,350,1600,1050),(1050,480,1450,880)),
 ('chart',4.4,'Chapter 9 · The chase','Come back, please',[('I set a prop re-entry at 3655.04.',RED),('Price never came back.',WHITE)],'4fbbe742-image.png',(450,100,1500,1150),(780,250,1300,770)),
 ('card',4.2,[('THE LESSON',34,'Inter-SemiBold.otf',ORG),('The setup was right.',76,'Inter-ExtraBold.otf',WHITE),('I wasn\'t there.',76,'Inter-ExtraBold.otf',WHITE),('I\'m not chasing it.',76,'Inter-ExtraBold.otf',YEL)]),
 ('card',3.4,[('WHAT\'S NEXT',34,'Inter-SemiBold.otf',ORG),('The demo trade is still open.',56,'Inter-Bold.otf',WHITE),('TP or SL decides. No new entry on this move.',42,'Inter-Medium.otf',WHITE),('Logged in my Process Journal.',42,'Inter-Medium.otf',ORG),('Real charts, cartoon-styled.',30,'Inter-Medium.otf',GREY)]),
]
XF=0.4
frames=[]; t0=0
spans=[]
for s in S:
    spans.append((t0,t0+s[1])); t0+=s[1]
total=t0
def render(s,lt,i):
    img=base()
    if s[0]=='card': card(img,lt,s[2])
    else: chart_scene(img,lt,s[1],*s[2:])
    return img
N=int(total*FPS)
for i in range(N):
    t=i/FPS
    k=next(j for j,(a,b) in enumerate(spans) if a<=t<b) if t<total else len(S)-1
    lt=t-spans[k][0]
    img=render(S[k],lt,i)
    if k+1<len(S) and spans[k][1]-t<XF:
        nxt=render(S[k+1],0,i); img=Image.blend(img,nxt,1-(spans[k][1]-t)/XF)
    finish(img,i).save(f'df/{i:04d}.png')
print(total,N)
 