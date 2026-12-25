# 단면 확대판: 건물만 화면 가득(1.8배) — 방 · 가구 · 계단 · 잘린 벽을 큰 해상도로 직접 그린다
import numpy as np, cv2, math, random
from PIL import Image, ImageDraw, ImageFilter
random.seed(7)
SRC='/home/user/test901227/taestep/media/firstin-g-entry.jpg'
CX0,CY0,Z=689,153,1.8; K=2; M=Z*K
W,H=1920,1080
src=Image.open(SRC).convert('RGB')
base=src.crop((CX0,CY0,CX0+int(W/Z)+1,CY0+int(H/Z))).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2,70,2))
X0,X1=1120,1590
def yl(LR,x): return LR[0]+(LR[1]-LR[0])*(x-X0)/float(X1-X0)
CE4=(258,230); S43T=(378,336); S43B=(396,354); S32T=(513,458); S32B=(531,476); S21T=(623,568)
FL={4:(CE4,S43T),3:(S43B,S32T),2:(S32B,S21T)}
XA,XP,XB=1130,1300,1440
D=(-50,-52)
lay=Image.new('RGBA',(W*K,H*K),(0,0,0,0)); d=ImageDraw.Draw(lay)
def P(pts): return [((x-CX0)*M,(y-CY0)*M) for x,y in pts]
def poly(pts,col,a=255): d.polygon(P(pts),fill=tuple(col)+(a,))
def line(pts,col,w=1.0,a=255): d.line(P(pts),fill=tuple(col)+(a,),width=max(1,int(round(w*M))),joint='curve')
def sh(c,f): return tuple(max(0,min(255,int(v*f))) for v in c)
def F(f,x,t): return (x+D[0]*t, yl(FL[f][1],x)+D[1]*t)          # 바닥 위의 점(앞에서 t 만큼 안쪽)
def Wp(f,x,h): b=F(f,x,1); return (b[0],b[1]-h)                 # 뒷벽 위의 점(바닥에서 h 높이)
def clip_begin(O):
    global lay,d,_keep,_mask
    _keep=lay; _mask=Image.new('L',lay.size,0); ImageDraw.Draw(_mask).polygon(P(O),fill=255)
    lay=Image.new('RGBA',lay.size,(0,0,0,0)); d=ImageDraw.Draw(lay)
def clip_end():
    global lay,d
    lay.putalpha(Image.composite(lay.getchannel('A'),Image.new('L',lay.size,0),_mask)); _keep.alpha_composite(lay); lay=_keep; d=ImageDraw.Draw(lay)
def soft(fn,blur):
    global lay,d
    keep=lay; lay=Image.new('RGBA',keep.size,(0,0,0,0)); d=ImageDraw.Draw(lay); fn()
    lay=lay.filter(ImageFilter.GaussianBlur(blur*M)); keep.alpha_composite(lay); lay=keep; d=ImageDraw.Draw(lay)
def box(f,x,t0,w,dep,h,col):
    """바닥에 놓인 상자: 앞면 · 윗면 · 왼쪽 면(카메라가 왼쪽 위에 있다)"""
    a=F(f,x,t0); b=F(f,x+w,t0); c=F(f,x+w,t0+dep); e=F(f,x,t0+dep)
    up=lambda p:(p[0],p[1]-h)
    poly([a,up(a),up(e),e],sh(col,.72)); poly([a,b,up(b),up(a)],col); poly([up(a),up(b),up(c),up(e)],sh(col,1.14))
    line([up(a),up(b)],sh(col,1.25),.5); line([a,up(a)],sh(col,.6),.4)
def room(f,xa,xb,wall,floor,side,planks=True):
    top,bot=FL[f]
    O=[(xa,yl(top,xa)),(xb,yl(top,xb)),(xb,yl(bot,xb)),(xa,yl(bot,xa))]
    clip_begin(O)
    poly(O,wall)
    # 뒷벽: 아래 띠(징두리) · 위쪽 그늘
    poly([Wp(f,xa-60,0),Wp(f,xb,0),Wp(f,xb,22),Wp(f,xa-60,22)],sh(wall,.9)); line([Wp(f,xa-60,22),Wp(f,xb,22)],sh(wall,.78),.5)
    fl=[F(f,xa,0),F(f,xb,0),F(f,xb,1),F(f,xa,1)]
    poly(fl,floor)
    if planks:
        for i,t in enumerate(np.linspace(0,1,9)[1:-1]):
            line([F(f,xa,t),F(f,xb,t)],sh(floor,.86),.35)
        for i,x in enumerate(np.arange(xa+14,xb,23)):
            t0=(i%4)/8.0; line([F(f,x,t0),F(f,x,min(1,t0+.25))],sh(floor,.8),.3)
    sd=[(xb,yl(top,xb)),(xb,yl(bot,xb)),F(f,xb,1),(xb+D[0],yl(top,xb)+D[1])]
    poly(sd,side)
    line([F(f,xa,1),F(f,xb,1)],(244,241,235),1.6); line([F(f,xb,0),F(f,xb,1)],(240,236,230),1.4)   # 걸레받이
    soft(lambda:(line([F(f,xa,1),F(f,xb,1)],(20,14,10),3.0,120),line([F(f,xb,1),(xb+D[0],yl(top,xb)+D[1])],(20,14,10),3.0,110),line([O[0],O[1]],(10,8,6),8,150),line([O[0],O[3]],(10,8,6),5,90)),2.0)
    return O
def door(f,x,col=(156,116,80),w=30,h=62):
    a=Wp(f,x,0); poly([(a[0]-3,a[1]),(a[0]-3,a[1]-h-3),(a[0]+w+3,a[1]-h-3-w*-.0),(a[0]+w+3,a[1])],sh(col,.7))
    poly([a,(a[0],a[1]-h),(a[0]+w,a[1]-h),(a[0]+w,a[1])],col)
    for yy in (.12,.55): poly([(a[0]+5,a[1]-h*(yy+.33)),(a[0]+w-5,a[1]-h*(yy+.33)),(a[0]+w-5,a[1]-h*yy),(a[0]+5,a[1]-h*yy)],sh(col,.88))
    d.ellipse(P([(a[0]+w-7,a[1]-h*.5-2),(a[0]+w-3,a[1]-h*.5+2)]),fill=(236,214,140,255))
def frame(f,x,hh,w,h,col):
    a=Wp(f,x,hh); poly([(a[0]-2,a[1]+2),(a[0]-2,a[1]-h-2),(a[0]+w+2,a[1]-h-2),(a[0]+w+2,a[1]+2)],(92,70,50)); poly([a,(a[0],a[1]-h),(a[0]+w,a[1]-h),(a[0]+w,a[1])],col)
    poly([(a[0]+2,a[1]-2),(a[0]+w*.45,a[1]-h*.7),(a[0]+w-2,a[1]-2)],sh(col,.75))
def rug(f,x,t0,w,dep,col):
    poly([F(f,x,t0),F(f,x+w,t0),F(f,x+w,t0+dep),F(f,x,t0+dep)],col); q=.08
    line([F(f,x+3,t0+q/2),F(f,x+w-3,t0+q/2),F(f,x+w-3,t0+dep-q/2),F(f,x+3,t0+dep-q/2),F(f,x+3,t0+q/2)],sh(col,1.25),.5)
outl=[]
# ── 4층: 거실(소파 · 탁자 · TV) ──
outl.append(room(4,XA,XP-5,(214,222,208),(198,164,122),(190,198,186)))
door(4,XP-52); frame(4,1150,52,34,24,(120,160,190)); frame(4,1196,58,18,18,(214,170,120))
box(4,1148,.62,58,.3,22,(64,62,66)); box(4,1152,.66,50,.16,44,(30,32,36))     # TV 장 · TV
rug(4,1168,.18,84,.36,(170,92,78))
box(4,1150,.12,76,.2,13,(98,124,152)); box(4,1150,.3,76,.07,27,(84,108,136)); box(4,1150,.1,8,.24,19,(84,108,136)); box(4,1218,.1,8,.24,19,(84,108,136))  # 소파
box(4,1238,.42,26,.2,10,(150,112,78))
clip_end()
# ── 3층: 불 난 방 ──
outl.append(room(3,XA,XP-5,(206,190,170),(150,118,88),(176,160,142)))
door(3,XP-52,(96,72,54)); 
box(3,1146,.5,70,.34,14,(52,44,40)); box(3,1146,.82,70,.06,30,(44,38,34)); box(3,1232,.56,26,.22,26,(46,40,36)); box(3,1238,.18,22,.16,8,(40,34,30))
clip_end()
# ── 2층: 침실 ──
outl.append(room(2,XA,XP-5,(206,214,226),(204,172,132),(184,192,204)))
door(2,XP-52); frame(2,1214,56,26,20,(226,196,150))
box(2,1140,.74,40,.22,58,(170,136,100)); line([Wp(2,1160,2),Wp(2,1160,56)],(120,92,66),.5)   # 옷장
rug(2,1190,.1,70,.3,(118,146,168))
box(2,1160,.3,78,.42,11,(226,220,210)); box(2,1160,.3,78,.26,14,(120,150,186)); box(2,1164,.6,26,.1,16,(250,248,244)); box(2,1160,.72,78,.04,26,(150,112,78))  # 침대
box(2,1246,.62,18,.14,16,(150,112,78)); box(2,1250,.65,10,.08,26,(246,226,150))
clip_end()
# ── 계단실 ──
STW=(210,208,204); STF=(170,168,164); STS=(186,184,180)
for f in (4,3,2): outl.append(room(f,XP+5,XB,STW,STF,STS,planks=False)); clip_end()
ST={}
def stairs(lo,hi,f):
    t=.55; x_lo,x_hi=XB-12,XP+22; n=10
    p0=(x_lo+D[0]*t, yl(lo,x_lo)+D[1]*t); p1=(x_hi+D[0]*t, yl(hi,x_hi)+D[1]*t)
    ST[f]=(p0,p1)
    # 슬래브 구멍
    hx0,hx1=XP+8,XP+78
    poly([(hx0,yl(hi,hx0)-1),(hx1,yl(hi,hx1)-1),(hx1,yl(hi,hx1)+19),(hx0,yl(hi,hx0)+19)],(120,118,114))
    wd=26*.9   # 계단 폭(앞쪽으로)
    for i in range(n):
        xa=p0[0]+(p1[0]-p0[0])*i/n; xb=p0[0]+(p1[0]-p0[0])*(i+1)/n; ya=p0[1]+(p1[1]-p0[1])*i/n; yb=p0[1]+(p1[1]-p0[1])*(i+1)/n
        fx,fy=-D[0]*.45,-D[1]*.45
        poly([(xa,ya),(xa,yb),(xa+fx,yb+fy),(xa+fx,ya+fy)],(150,148,144))                       # 챌판(옆에서)
        poly([(xa,yb),(xb,yb),(xb+fx,yb+fy),(xa+fx,yb+fy)],(226,224,220))                       # 디딤판
        line([(xa+fx,yb+fy),(xb+fx,yb+fy)],(246,206,70),.7)                                     # 미끄럼 방지 띠
        poly([(xa+fx,ya+fy),(xa+fx,yb+fy),(xb+fx,yb+fy),(xb+fx,ya+fy+ (yb-ya)*0)],(176,174,170))
    fx,fy=-D[0]*.45,-D[1]*.45
    poly([(p0[0]+fx,p0[1]+fy),(p1[0]+fx,p1[1]+fy),(p1[0]+fx,p1[1]+fy+14),(p0[0]+fx,p0[1]+fy+14)],(150,148,144))  # 계단 옆판
    for off in ((fx,fy),):
        a=(p0[0]+off[0],p0[1]+off[1]-30); b=(p1[0]+off[0],p1[1]+off[1]-30)
        for tt in np.linspace(0,1,7): line([(a[0]+(b[0]-a[0])*tt,a[1]+(b[1]-a[1])*tt),(a[0]+(b[0]-a[0])*tt,a[1]+(b[1]-a[1])*tt+30)],(70,74,80),.6)
        line([a,b],(52,56,62),1.4)
for lo,hi,f in ((S21T,S32T,2),(S32T,S43T,3)):
    O=[(XP+5,yl(FL[f+1][0],XP+5)),(XB,yl(FL[f+1][0],XB)),(XB,yl(FL[f][1],XB)),(XP+5,yl(FL[f][1],XP+5))]
    clip_begin(O); stairs(lo,hi,f); clip_end()
# 계단실 소화전함 · 유도등
for f in (4,3,2):
    a=Wp(f,XB-34,8); poly([a,(a[0],a[1]-26),(a[0]+18,a[1]-26),(a[0]+18,a[1])],(196,52,44)); poly([(a[0]+3,a[1]-14),(a[0]+3,a[1]-23),(a[0]+15,a[1]-23),(a[0]+15,a[1]-14)],(236,232,226))
    b=Wp(f,XP+16,52); poly([b,(b[0],b[1]-8),(b[0]+16,b[1]-8),(b[0]+16,b[1])],(60,170,96))
# 호스: 출입구 → 계단 → 3층 방
hs=[(1392,640),(1398,600),ST[2][0],(ST[2][1][0]+6,ST[2][1][1]+2),(1262,474),(1236,470)]
hs=[(x-D[0]*.3,y-D[1]*.3) if 0<i<4 else (x,y) for i,(x,y) in enumerate(hs)]
line(hs,(150,130,96),2.6); line(hs,(232,214,176),1.7)
lay=lay.resize((W,H),Image.LANCZOS)
out=base.convert('RGBA'); out.alpha_composite(lay)
o=np.array(out).astype(np.float32); b=np.array(base).astype(np.float32)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); PX=xx/Z+CX0; PY=yy/Z+CY0
def mask(q,blur=1.5):
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([((x-CX0)*Z,(y-CY0)*Z) for x,y in q],fill=255); return np.array(m.filter(ImageFilter.GaussianBlur(blur)))/255.
m4,m3,m2=mask(outl[0]),mask(outl[1]),mask(outl[2]); ms=[mask(q) for q in outl[3:]]
def blobs(n,x0,x1,y0,y1,r0,r1):
    a=np.zeros((H,W),np.float32)
    for _ in range(n):
        cx=(random.uniform(x0,x1)-CX0)*Z; cy=(random.uniform(y0,y1)-CY0)*Z; r=random.uniform(r0,r1)*Z
        cv2.circle(a,(int(cx),int(cy)),int(r),random.uniform(.5,1),-1)
    return np.clip(cv2.GaussianBlur(a,(0,0),9),0,1)
# 3층: 그을음(벽 위쪽 · 불 둘레) + 불빛 + 천장 아래 짙은 연기
soot=np.clip(1-(PY-yl(S43B,1200))/95.,0,1)**1.2*.78*m3 + np.exp(-(((PX-1180)/60.)**2+((PY-440)/55.)**2))*.5*m3
soot=np.clip(soot,0,.9); o[:,:,:3]=o[:,:,:3]*(1-soot[...,None])+np.array([30,24,22])*soot[...,None]
glow=np.exp(-(((PX-1190)/78.)**2+((PY-462)/40.)**2))*m3
o[:,:,:3]=np.clip(o[:,:,:3]+glow[...,None]*np.array([170,82,8]),0,255)
sm3=blobs(26,1135,1295,402,436,10,22)*m3*.8; o[:,:,:3]=o[:,:,:3]*(1-sm3[...,None])+np.array([40,38,38])*sm3[...,None]
# 불티
for _ in range(60):
    x=random.uniform(1140,1280); y=random.uniform(420,505); cx,cy=int((x-CX0)*Z),int((y-CY0)*Z)
    if m3[cy,cx]>.9: cv2.circle(o,(cx,cy),random.choice((1,1,2)),(255,random.randint(150,220),60,255),-1)
# 4층: 천장 아래 옅은 연기 / 계단실: 3층 위로 옅은 연기
sm4=blobs(22,1135,1295,262,300,10,22)*m4*.55 + np.clip(1-(PY-255)/70.,0,1)*.25*m4
o[:,:,:3]=o[:,:,:3]*(1-sm4[...,None])+np.array([92,90,92])*sm4[...,None]
sms=blobs(16,1305,1435,238,300,10,20)*(ms[0])*.5 + blobs(8,1305,1380,360,420,8,16)*ms[1]*.35
o[:,:,:3]=o[:,:,:3]*(1-sms[...,None])+np.array([80,78,80])*sms[...,None]
# 원래 그림의 연기(계단실 앞)를 다시 얹는다
hsv=cv2.cvtColor(b.astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32)
smk=np.clip((125-hsv[:,:,2])/60.,0,1)*np.clip((70-hsv[:,:,1])/40.,0,1)
am=np.clip(sum(ms),0,1); smk=cv2.GaussianBlur(smk*am*(PY<400),(0,0),5)*.55
o[:,:,:3]=o[:,:,:3]*(1-smk[...,None])+b*smk[...,None]
res=Image.fromarray(np.clip(o[:,:,:3],0,255).astype(np.uint8)); d=ImageDraw.Draw(res,'RGBA')
T=lambda p:((p[0]-CX0)*Z,(p[1]-CY0)*Z)
def hatch(q,col=(232,226,216),ln=(170,160,148)):
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([T(p) for p in q],fill=255)
    t=Image.new('RGB',(W,H),col); td=ImageDraw.Draw(t)
    xs=[T(p)[0] for p in q]; ys=[T(p)[1] for p in q]
    for k in range(int(min(xs))-400,int(max(xs))+10,9): td.line([(k,max(ys)+2),(k+ (max(ys)-min(ys))+4,min(ys)-2)],fill=ln,width=1)
    res.paste(t,(0,0),m); d.line([T(p) for p in q]+[T(q[0])],fill=(120,112,102,255),width=2)
# 잘린 슬래브 면(층 사이) · 잘린 벽 두께
for (tp,bt) in ((S43T,S43B),(S32T,S32B)):
    for xa,xb in ((XA-4,XP+8),(XP+78,XB+4)):
        hatch([(xa,yl(tp,xa)),(xb,yl(tp,xb)),(xb,yl(bt,xb)),(xa,yl(bt,xa))])
for f in (4,3,2):
    tp,bt=FL[f]
    for x in (XA,XP,XB):
        w=4 if x!=XP else 5
        hatch([(x-w,yl(tp,x)-1),(x+w,yl(tp,x)-1),(x+w,yl(bt,x)+1),(x-w,yl(bt,x)+1)])
hatch([(XA-4,yl(CE4,XA)-7),(XB+4,yl(CE4,XB)-7),(XB+4,yl(CE4,XB)+1),(XA-4,yl(CE4,XA)+1)])
hatch([(XA-4,yl(S21T,XA)),(XB+4,yl(S21T,XB)),(XB+4,yl(S21T,XB)+8),(XA-4,yl(S21T,XA)+8)])
res.save('/home/user/test901227/taestep/media/firstin-g-cutz.jpg',quality=92); res.resize((1280,720)).save('cutz_prev.jpg',quality=90)
import json; json.dump({str(k):[list(v[0]),list(v[1])] for k,v in ST.items()},open('stz.json','w')); print(ST)
