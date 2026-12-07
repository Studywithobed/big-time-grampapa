from PIL import Image, ImageDraw, ImageFont
import os
U='/mnt/user-data/uploads/'
F='/usr/share/fonts/opentype/inter/'
W,H=1080,1920; BG=(0x18,0x17,0x1A); ORG=(0xFD,0x88,0x42); RED=(0xE8,0x56,0x5A); WH=(255,255,255); GR=(140,140,146)
fl=lambda n,s: ImageFont.truetype(F+n,s)
LAB=fl('Inter-SemiBold.otf',34); HEAD=fl('Inter-Bold.otf',80); BODY=fl('Inter-Medium.otf',44); FOOT=fl('Inter-Medium.otf',26)
def wrap(d,text,font,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
def chart(file,box):
    im=Image.open(U+file).convert('RGB')
    s=im.width/ (2408 if im.width>3000 else im.width)
    x0,y0,x1,y1=[int(v*s) for v in box]
    c=im.crop((x0,y0,x1,y1))
    h=round(1000*c.height/c.width)
    c=c.resize((1000,h),Image.LANCZOS)
    m=Image.new('L',c.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,1000-1,h-1),24,fill=255)
    return c,m
def scene(name,label,head,body,lc=ORG,ch=None):
    img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img); X=62; MW=W-2*X
    hl=wrap(d,head,HEAD,MW)
    bl=[]
    for txt,col in body:
        for l in wrap(d,txt,BODY,MW): bl.append((l,col))
    c=chart(*ch) if ch else None
    tot=46+len(hl)*96+30+(c[0].height+40 if c else 0)+len(bl)*62
    y=(H-tot)//2-40
    d.text((X,y),label.upper(),font=LAB,fill=lc); y+=46+10
    for l in hl: d.text((X,y),l,font=HEAD,fill=WH); y+=96
    y+=24
    if c: img.paste(c[0],(40,y),c[1]); y+=c[0].height+40
    for l,col in bl: d.text((X,y),l,font=BODY,fill=col); y+=62
    d.text((X,H-90),'@Bigtimegrampapa',font=FOOT,fill=GR)
    t='My analysis, not financial advice'; d.text((W-X-d.textlength(t,font=FOOT),H-90),t,font=FOOT,fill=GR)
    img.save(f'/home/claude/build/{name}.png')
S=[
('01','Process Journal · XAUUSD · Nov 24','Caught it on demo. Missed it on my prop.',[('Same setup. Two accounts.',WH),('Here is the full top-down.',WH)],ORG,None,3.5),
('02','XAUUSD · Monthly','Direction: down',[('Price below 4046.12.',WH),('Monthly bias: bearish.',WH)],ORG,('d3ab2b7c-image.png',(0,30,1420,1260)),4),
('03','XAUUSD · Weekly','Weekly agrees',[('Sell-side broke (Bs).',WH),('Strong bearish candle after it.',WH)],ORG,('5464010c-image.png',(80,30,1420,900)),4),
('04','XAUUSD · Daily','Daily trend: down',[('Lower highs under the trendline.',WH)],ORG,('7821dd72-image.png',(0,60,1650,1100)),4),
('05','XAUUSD · Daily zone','Daily RBS',[('Old support, now resistance.',WH),('Around 3653.',WH)],ORG,('8d8a90b9-image.png',(1600,500,2390,980)),4),
('06','XAUUSD · Daily','Rejection',[('Price wicked into the RBS.',WH),('Daily rejected it.',WH)],ORG,('b6f1e243-image.png',(700,40,1800,1000)),4),
('07','XAUUSD · 15M sequence','X → MSS → LQ',[('X: Transactional LQ taken.',WH),('MSS: structure shifts down.',WH),('LQ: Inducement.',WH),('My workflow reads this on 1H.',RED),('I used 15M. Deviation, logged.',RED)],ORG,('3614d668-image.png',(600,150,1500,1000)),4.5),
('08','XAUUSD · 30M POI','The setup',[('Plan: short 3640.62.',WH),('Stop 3656.19. Target 3503.44.',WH),('Demo fill: 3643.04.',WH)],ORG,('9a971f3c-image.png',(1000,330,2390,1000)),4),
('09','XAUUSD · Result','Demo: in. Prop: missed.',[('Demo: sold at 3643.04. Still open.',WH),('Stop moved to 3649.46 mid-trade.',RED),('Prop (Equity Edge): I wasn\'t at the screen.',WH),('Chased a prop re-entry at 3655.04.',RED),('Price never came back for it.',WH)],RED,('be95ca2c-image.png',(1050,330,2390,1000)),4.5),
('10','Lesson','I\'m not chasing it.',[('The setup was right.',WH),('I wasn\'t there.',WH)],ORG,None,4),
('11','What\'s next','Demo: TP or SL decides',[('No new entry on this move.',WH),('Logged in my Process Journal.',ORG)],ORG,None,3.5),
]
Image.new('RGB',(W,H),(0,0,0)).save('/home/claude/build/black.png')
with open('/home/claude/build/list.txt','w') as f:
    for i,(n,l,h,b,lc,ch,dur) in enumerate(S):
        scene(n,l,h,b,lc,ch)
        f.write(f"file '{n}.png'\nduration {dur}\n")
        if i<len(S)-1: f.write("file 'black.png'\nduration 0.1\n")
    f.write("file '11.png'\n")
print(sum(s[6] for s in S)+1.0)
 