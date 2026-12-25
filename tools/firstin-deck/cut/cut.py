import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
SRC='/home/user/test901227/taestep/media/firstin-g-entry.jpg'
K=3
base=Image.open(SRC).convert('RGB'); W,H=base.size
X0,X1=1120,1590
def yl(L,R,x): return L+(R-L)*(x-X0)/float(X1-X0)
CE4=(258,230); S43T=(378,336); S43B=(396,354); S32T=(513,458); S32B=(531,476); S21T=(623,568)
FLOORS={4:(CE4,S43T),3:(S43B,S32T),2:(S32B,S21T)}
XA,XP,XB=1130,1300,1440
D=(-50,-52)
lay=Image.new('RGBA',(W*K,H*K),(0,0,0,0))
def P(pts): return [(x*K,y*K) for x,y in pts]
def comp(xa,xb,top,bot,wall,floor,side):
    """한 칸: 뒷벽 · 바닥 · 오른쪽 안벽"""
    O=[(xa,yl(*top,xa)),(xb,yl(*top,xb)),(xb,yl(*bot,xb)),(xa,yl(*bot,xa))]
    m=Image.new('L',lay.size,0); ImageDraw.Draw(m).polygon(P(O),fill=255)
    c=Image.new('RGBA',lay.size,(0,0,0,0)); d=ImageDraw.Draw(c)
    d.polygon(P(O),fill=wall+(255,))
    # 뒷벽 그러데이션(위가 어둡게)
    g=Image.new('L',(1,256)); g.putdata([int(70*(1-i/255.)**1.6) for i in range(256)])
    ys=[p[1] for p in O]; bb=(int(xa*K),int(min(ys)*K),int(xb*K),int(max(ys)*K))
    sh=Image.new('RGBA',(bb[2]-bb[0],bb[3]-bb[1]),(20,18,16,0)); sh.putalpha(g.resize(sh.size)); c.alpha_composite(sh,(bb[0],bb[1]))
    fl=[(xa,yl(*bot,xa)),(xb,yl(*bot,xb)),(xb+D[0],yl(*bot,xb)+D[1]),(xa+D[0],yl(*bot,xa)+D[1])]
    d.polygon(P(fl),fill=floor+(255,))
    # 바닥 널 줄
    for t in np.linspace(.12,.88,5):
        d.line(P([(xa+D[0]*t,yl(*bot,xa)+D[1]*t),(xb+D[0]*t,yl(*bot,xb)+D[1]*t)]),fill=tuple(int(v*.9) for v in floor)+(255,),width=K)
    sd=[(xb,yl(*top,xb)),(xb,yl(*bot,xb)),(xb+D[0],yl(*bot,xb)+D[1]),(xb+D[0],yl(*top,xb)+D[1])]
    d.polygon(P(sd),fill=side+(255,))
    # 모서리 그늘
    ao=Image.new('RGBA',lay.size,(0,0,0,0)); a=ImageDraw.Draw(ao)
    a.line(P([fl[3],fl[2]]),fill=(30,24,20,150),width=3*K); a.line(P([sd[2],sd[3]]),fill=(30,24,20,130),width=3*K)
    a.line(P([O[0],O[1]]),fill=(20,16,14,170),width=6*K)
    ao=ao.filter(ImageFilter.GaussianBlur(2.2*K)); c.alpha_composite(ao)
    # 걸레받이
    d.line(P([(fl[3][0],fl[3][1]-1.5),(fl[2][0],fl[2][1]-1.5)]),fill=(235,232,226,255),width=2*K)
    c.putalpha(Image.composite(c.getchannel('A'),Image.new('L',lay.size,0),m)); lay.alpha_composite(c)
    return O
WALL=(226,217,203); WOOD=(196,160,118); SIDE=(198,188,174); STW=(206,204,200); STF=(168,166,162); STS=(180,178,174)
outl=[]
for f,(top,bot) in FLOORS.items():
    outl.append(comp(XA,XP-5,top,bot,WALL,WOOD,SIDE))
    outl.append(comp(XP+5,XB,top,bot,STW,STF,STS))
d=ImageDraw.Draw(lay)
# 계단: 오른쪽 아래 → 왼쪽 위(뒷벽 쪽), 슬래브를 뚫고 올라간다
def stair(bot_lo,bot_hi,n=9):
    t=.55; x_lo,x_hi=XB-12,XP+22
    p0=(x_lo+D[0]*t, yl(*bot_lo,x_lo)+D[1]*t); p1=(x_hi+D[0]*t, yl(*bot_hi,x_hi)+D[1]*t)
    pts=[p0]
    for i in range(n):
        xa=p0[0]+(p1[0]-p0[0])*i/n; xb_=p0[0]+(p1[0]-p0[0])*(i+1)/n
        yb_=p0[1]+(p1[1]-p0[1])*(i+1)/n
        pts+= [(xa,yb_),(xb_,yb_)]
    body=pts+[(p1[0],p0[1]+6),(p0[0],p0[1]+6)]
    # 슬래브 구멍(계단이 지나는 자리)
    return pts,body,p0,p1
ST={}
for lo,hi,key in ((S21T,S32T,'23'),(S32T,S43T,'34')):
    pts,body,p0,p1=stair(lo,hi); ST[key]=(p0,p1)
    hole=[(XP+12,yl(*hi,XP+12)-1),(XP+70,yl(*hi,XP+70)-1),(XP+70,yl(*hi,XP+70)+19),(XP+12,yl(*hi,XP+12)+19)]
    d.polygon(P(hole),fill=(150,148,144,255))
    d.polygon(P(body),fill=(186,184,180,255))
    for i in range(0,len(pts)-1,2):
        if i+2<len(pts): d.line(P([pts[i+1],pts[i+2]]),fill=(232,230,226,255),width=2*K)
        d.line(P([pts[i],pts[i+1]]),fill=(150,148,144,255),width=K)
    # 난간
    d.line(P([(p0[0],p0[1]-26),(p1[0],p1[1]-26)]),fill=(90,92,96,255),width=2*K)
    for t in (0,.33,.66,1): d.line(P([(p0[0]+(p1[0]-p0[0])*t,p0[1]+(p1[1]-p0[1])*t-26),(p0[0]+(p1[0]-p0[0])*t,p0[1]+(p1[1]-p0[1])*t)]),fill=(90,92,96,255),width=K)
# 방 문(뒷벽) · 가구
def door(f,x):
    top,bot=FLOORS[f]; by=yl(*bot,x)+D[1]; d.rectangle(P([(x+D[0],by-58),(x+D[0]+30,by)]),fill=(150,112,78,255),outline=(110,80,54,255),width=K); d.ellipse(P([(x+D[0]+23,by-30),(x+D[0]+27,by-26)]),fill=(230,210,140,255))
for f in (4,3,2): door(f,XP-48)
def box(x,yb,w,h,dep,col):
    c2=tuple(int(v*.8) for v in col); c3=tuple(int(v*1.08) if v*1.08<255 else 255 for v in col)
    d.polygon(P([(x,yb-h),(x+w,yb-h),(x+w,yb),(x,yb)]),fill=col+(255,))
    d.polygon(P([(x,yb-h),(x+w,yb-h),(x+w-dep,yb-h-dep),(x-dep,yb-h-dep)]),fill=c3+(255,))
    d.polygon(P([(x+w,yb-h),(x+w,yb),(x+w-dep*0,yb),(x+w,yb)]),fill=c2+(255,))
# 4층: 소파 / 2층: 침대 · 탁자 / 3층: 탄 가구
b4=yl(*S43T,1180); box(1150,b4-14,74,20,14,(120,140,160)); box(1150,b4-34,74,10,6,(104,124,146))
b2=yl(*S21T,1180); box(1150,b2-14,84,16,16,(214,206,196)); box(1250,b2-16,26,22,10,(150,112,78))
b3=yl(*S32T,1180); box(1146,b3-14,70,18,14,(58,50,46)); box(1236,b3-16,30,24,10,(50,44,40))
lay=lay.resize((W,H),Image.LANCZOS)
out=base.convert('RGBA'); out.alpha_composite(lay)
o=np.array(out).astype(np.float32); b=np.array(base).astype(np.float32)
# 3층: 그을음 + 불빛
m3=Image.new('L',(W,H),0); ImageDraw.Draw(m3).polygon([tuple(p) for p in outl[2]],fill=255)
m3a=np.array(m3.filter(ImageFilter.GaussianBlur(1)))/255.
yy,xx=np.mgrid[0:H,0:W]
soot=np.clip(1-(yy-yl(*S43B,1200))/110.,0,1)**1.3*.72*m3a
o[:,:,:3]=o[:,:,:3]*(1-soot[...,None])+np.array([34,28,26])*soot[...,None]
glow=np.exp(-(((xx-1195)/85.)**2+((yy-455)/48.)**2))*m3a*.85
o[:,:,:3]=np.clip(o[:,:,:3]+glow[...,None]*np.array([150,70,5]),0,255)
# 4층: 옅은 연기
m4=Image.new('L',(W,H),0); ImageDraw.Draw(m4).polygon([tuple(p) for p in outl[0]],fill=255); ImageDraw.Draw(m4).polygon([tuple(p) for p in outl[1]],fill=255)
m4a=np.array(m4.filter(ImageFilter.GaussianBlur(1)))/255.
haze=np.clip(1-(yy-250)/120.,0,1)*.42*m4a
o[:,:,:3]=o[:,:,:3]*(1-haze[...,None])+np.array([96,94,96])*haze[...,None]
# 원래 그림의 연기(어둡고 무채색)를 단면 위에 다시 얹는다
hsv=cv2.cvtColor(b.astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32)
smk=np.clip((125-hsv[:,:,2])/60.,0,1)*np.clip((70-hsv[:,:,1])/40.,0,1)
allm=Image.new('L',(W,H),0)
for q in outl: ImageDraw.Draw(allm).polygon([tuple(p) for p in q],fill=255)
am=np.array(allm)/255.; reg=((xx>1310)&(yy<470)).astype(np.float32)
smk=cv2.GaussianBlur(smk*am*reg,(0,0),3)*.8
o[:,:,:3]=o[:,:,:3]*(1-smk[...,None])+b*smk[...,None]
res=Image.fromarray(o[:,:,:3].astype(np.uint8)); d=ImageDraw.Draw(res)
# 잘린 벽 두께(테두리)
for q in outl:
    d.line([tuple(q[0]),tuple(q[3])],fill=(240,234,224),width=5); d.line([tuple(q[1]),tuple(q[2])],fill=(240,234,224),width=5)
    d.line([(q[0][0]+3,q[0][1]),(q[3][0]+3,q[3][1])],fill=(150,140,128),width=1); d.line([(q[1][0]-3,q[1][1]),(q[2][0]-3,q[2][1])],fill=(150,140,128),width=1)
res.save('/home/user/test901227/taestep/media/firstin-g-cut.jpg',quality=92)
res.crop((940,180,1660,840)).resize((1440,1320)).save('cut_zoom.jpg',quality=90); res.resize((960,540)).save('cut_full.jpg',quality=88)
import json; json.dump({k:[list(v[0]),list(v[1])] for k,v in ST.items()},open('stairs.json','w')); print(ST)
