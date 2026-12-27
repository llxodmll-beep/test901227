# 7쪽 달리는 지휘관 합성. WORK 폴더에 cx/(climb_bg.py 로 뽑은 계단 st_·pt_ · climb.json), fig/(iso/fig-cmdr-*.webp 8장을 run1.webp 처럼 이름 줄여 복사 — point 는 표지와 같은 팔인 fig-cmdr-point-l.webp), bg7_1.png(7쪽 배경만 캡처)를 두고
# python3 run_comp.py <시작> <간격> → cx/f/*.jpg, 이어서 ffmpeg 로 media/firstin-v-run.mp4
# 7쪽 시험: 지휘관 미니어처 8컷이 계단을 달려 올라 도약 · 착지 · 일어서기 · 가리키기 → 패치
import cv2, numpy as np, json, glob, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
S=os.environ['WORK']+'/'; C=S+'cx/'; R=30; VX,VY,VW,VH=96,55,1728,583; G=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
J=json.load(open(C+'climb.json')); ease=lambda u:(lambda v:v*v*(3-2*v))(max(0.,min(1.,u))); back=lambda u:1+2.7*(u-1)**3+1.7*(u-1)**2 if u<1 else 1
rd=lambda p:cv2.resize(cv2.imread(p),(VW,VH),interpolation=cv2.INTER_CUBIC).astype(np.float32)
ST=[rd(p) for p in sorted(glob.glob(C+'st_*.jpg'))]; assert len(ST)==22
fea=np.ones((VH,VW),np.float32); r=np.clip(np.arange(VH)/70.,0,1); fea*=r[:,None]; c=np.clip(np.arange(VW)/26.,0,1); fea*=c*c[::-1]
clean=cv2.imread(S+'bg7_1.png').astype(np.float32)
# 인물 조각
SP={}
for k in 'run1 run2 run3 run4 leap land rise point'.split():
    a=np.asarray(Image.open(S+'fig/%s.webp'%k).convert('RGBA')).astype(np.float32); h=cv2.cvtColor(a[...,:3].astype(np.uint8),cv2.COLOR_RGB2HSV); t=(h[...,0]>85)&(h[...,0]<102)&(h[...,1]>130)&(a[...,3]>200); t[int(a.shape[0]*.3):]=0; xs=np.where(t.sum(0)>8)[0]; hw=xs[-1]-xs[0]; ys=np.where(a[...,3].max(1)>120)[0]
    f=.186*262/hw; b=np.dstack([a[...,[2,1,0]]*a[...,3:]/255,a[...,3]/255]); b=cv2.resize(G(b,.5/f*.45),None,fx=f,fy=f,interpolation=cv2.INTER_AREA); al=b[...,3]; bot=np.where(al.max(1)>.5)[0][-1]
    hx=(xs[0]+xs[-1])/2*f; belt=al[int(al.shape[0]*.40):int(al.shape[0]*.48)]; w=np.where(belt.max(0)>.5)[0]; bx=np.average(np.arange(al.shape[1]),weights=al[int(al.shape[0]*.25):int(al.shape[0]*.5)].sum(0)); bx=np.where(al[bot-14:bot+1].max(0)>.5)[0][[0,-1]].mean() if k=='point' else bx; SP[k]=(b,bx,bot); print(k,hw,b.shape,round(bx),bot)
def put(im,k,x,y,al=1.,sx=1.,sy=1.,blur=0,tint=None):
    b,bx,bot=SP[k]
    if blur: b=cv2.blur(b,(blur,1))
    A=np.float32([[sx,0,x-bx*sx],[0,sy,y-bot*sy]]); w=cv2.warpAffine(b,A,(1920,1080),flags=cv2.INTER_LINEAR); a=w[...,3:]*al; im[:]=im*(1-a)+w[...,:3]*al
def ell(im,x,y,rx,ry,col,a,s): m=np.zeros((1080,1920),np.float32); cv2.ellipse(m,(int(x),int(y)),(max(1,int(rx)),max(1,int(ry))),0,0,360,1,-1); m=G(m,s)[...,None]*a; im[:]=im*(1-m)+np.float32(col)*m
F=lambda s,w='Black':ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..')+'/.claude/skills/bookforge/assets/fonts/Pretendard-%s.ttf'%w,s)
# 단 위 자리
PXU=57/36*VW/29.7; P=[(VX+x*VW,VY+y*VH+1.8*PXU) for x,y in J['top']]; dx=P[1][0]-P[0][0]
def line(u):
    if u<0: return P[0][0]+u*dx, P[0][1]+ (P[0][1]-P[1][1])*min(1,-u*1.0)
    i=min(19,int(u)); f=min(1.,u-i) if u<20 else u-19; return P[i][0]+(P[i+1][0]-P[i][0])*f, P[i][1]+(P[i+1][1]-P[i][1])*f
PLX=VX+J['man'][0]*VW; PLY=VY+J['man'][1]*VH+2*PXU
# 시간표: (시작초, 끝초, 시작단, 끝단, 종류)
sd=.235; seg=[]; t=.35; u=-5.5
def add(k,u1,d): global t,u; seg.append((t,t+d,u,u1,k)); t+=d; u=u1
add('run',6.,11.5*sd); add('leap',8.,.52); add('run',13.,5*sd); add('leap',15.,.52); add('run',20.,5*sd); TJ=t; TLN=t+.72; TR_=TLN+.42; TPO=TR_+.34; TPS=TPO+.25; PRE=1.55; THIT=TPS+.85; END=THIT+2.6; N=int(END*R); print('초',round(END,1))
hits=[]                                             # 단을 밟는 때
for a,b,u0,u1,k in seg:
    for j in range(int(np.ceil(u0)),int(u1)+1):
        tt=a+(b-a)*(j-u0)/(u1-u0); 
        if j>=0 and (not hits or j>hits[-1][0]): hits.append((j,tt))
def state(t):
    for a,b,u0,u1,k in seg:
        if t<b: return max(0,(t-a)/(b-a)),u0,u1,k
    return None
def pasteS(im,box,p,sc=1.,al=1.,dy=0,base=None):
    x0,y0,x1,y1=box; s=clean[y0:y1,x0:x1]; h,w=s.shape[:2]; m=np.ones((h,w),np.float32); rr=8; mm=np.zeros((h,w),np.uint8); cv2.rectangle(mm,(rr,0),(w-rr,h),255,-1); cv2.rectangle(mm,(0,rr),(w,h-rr),255,-1); [cv2.circle(mm,q,rr,255,-1) for q in ((rr,rr),(w-rr-1,rr),(rr,h-rr-1),(w-rr-1,h-rr-1))]
    m=mm.astype(np.float32)/255; cx,cy=p; A=np.float32([[sc,0,cx-w/2*sc],[0,sc,cy-h/2*sc+dy]]); W=cv2.warpAffine(np.dstack([s*m[...,None],m]),A,(1920,1080)); im[:]=im*(1-W[...,3:]*al)+W[...,:3]*al
def pill(im,x,y,txt,bar,sc,al=1.):
    if sc<=0: return
    f=F(int(30)); w=int(f.getlength(txt))+56; h=58; L=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(L); d.rounded_rectangle((0,0,w-1,h-1),8,fill=(255,255,255,255)); d.rounded_rectangle((0,0,16,h-1),8,fill=bar+(255,)); d.rectangle((9,0,16,h),fill=(255,255,255,255)); d.text((w/2+5,h/2),txt,font=f,fill=(18,28,52),anchor='mm'); stamp(im,L,x,y,sc,al)
def stamp(im,L,x,y,sc,al):
    a=np.asarray(L).astype(np.float32); b=np.dstack([a[...,[2,1,0]]*a[...,3:]/255,a[...,3]/255]); h,w=a.shape[:2]; W=cv2.warpAffine(b,np.float32([[sc,0,x-w/2*sc],[0,sc,y-h/2*sc]]),(1920,1080)); im[:]=im*(1-W[...,3:]*al)+W[...,:3]*al
SL=[((63,127,224),6.9,'60점 이상',372,468),((18,163,160),13.9,'60점 이상',751,382),((255,106,26),20.6,'70점 이상',1090,292)]
CARD=[(96,648,642,900),(664,648,1284,900),(1260,648,1826,900)]; CARD=[(96,648,642,900),(700,648,1232,900),(1286,648,1826,900)]
rng=np.random.default_rng(5); SPK=[(rng.uniform(0,6.28),rng.uniform(120,620),rng.uniform(2,6),rng.uniform(.5,1.4)) for _ in range(90)]
# 패치(2026-12-27 새 판 patch_lux.py): 멀리서 한 바퀴 반 돌며 날아와 받침 앞면에 붙고, 붙은 뒤 빛이 한 번 스친다
_p=np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../taestep/media/firstin-patch-lux.png'))).astype(np.float32); PW,PH=_p.shape[1],_p.shape[0]; PCH=np.dstack([_p[...,[2,1,0]],_p[...,3]/255]); PCH[...,:3]*=PCH[...,3:]; PSM=[PCH]
for _k in (2,4): PSM.append(cv2.resize(PCH,(PW//_k,PH//_k),interpolation=cv2.INTER_AREA))
PBK=PCH.copy(); PBK[...,:3]=np.float32([34,26,22])*PBK[...,3:]
QD=np.float32([[1358,451],[1772,460],[1769,578],[1355,569]]); QC=QD.mean(0)
def patchfx(im,u,z):
    e=min(1,u); k=1-(1-e)**3; th=(1-k)*3*np.pi; sc=.10+.90*k if z<0 else 1+.045*np.exp(-z*9)*np.cos(z*34); off=np.float32([(1-k)*150,-(1-k)*330-60*np.sin(np.pi*e)*(1-e)]); fc=np.cos(th)>=0; pts=[]
    for (X,Y),q in zip(((-1,-1),(1,-1),(1,1),(-1,1)),QD): d=q-QC; per=1/(1+.42*X*np.sin(th)*(sc if z<0 else 0)); ux=(QD[1]+QD[2]-QD[0]-QD[3])/4; uy=(QD[2]+QD[3]-QD[0]-QD[1])/4; pts.append(QC+off+(ux*X*np.cos(th)+uy*Y)*per*sc)
    pts=np.float32(pts); al=min(1,e*5); w=np.linalg.norm(pts[1]-pts[0]); src=PCH if fc else PBK; lv=0 if w>900 else 1 if w>520 else 2
    if fc: src=PSM[lv] if lv<2 or w<460 else PSM[1]
    h_,w_=src.shape[:2]; big=2; A=cv2.getPerspectiveTransform(np.float32([[0,0],[w_,0],[w_,h_],[0,h_]]),(pts-np.float32([1100,60]))*big)
    if abs(np.cos(th))<.03: return
    if fc and z>.12:      # 스치는 빛
        v=(z-.12)/.75
        if v<1: gx_=np.arange(w_,dtype=np.float32)[None]+np.arange(h_,dtype=np.float32)[:,None]*.6; b_=np.exp(-((gx_-(v*1.5-.2)*w_)/(.055*w_))**2)[...,None]*src[...,3:]; src=src.copy(); src[...,:3]=src[...,:3]+b_*np.float32([190,215,235])*.55
    W=cv2.warpPerspective(src,A,(820*big,580*big),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR); W=cv2.resize(W,(820,580),interpolation=cv2.INTER_AREA); H=min(580,im.shape[0]-60); R_=im[60:60+H,1100:1920]; W=W[:H]
    s_=G(np.roll(np.roll(W[...,3],int(7*k),0),4,1),6)[...,None]*.6*k*al; R_[:]=R_*(1-s_)+np.float32([10,6,6])*s_; R_[:]=R_*(1-W[...,3:]*al)+W[...,:3].clip(0,255)*al
def tw_(j): return dict(hits).get(j,99)
EDGE=np.clip((640-np.arange(1080))/12.,0,1)*np.clip(np.arange(1080)/24.,0,1); EDGE=(EDGE*EDGE*(3-2*EDGE)).astype(np.float32)[:,None,None]
def frame(q):
    t=q/R; n=sum(1 for j,h in hits if t>=h); 
    # 배경 계단
    if t<TLN: b=ST[min(21,n)].copy(); 
    if t<TLN and n and n<=21: h=hits[n-1][1]; e=min(1,(t-h)/.09); b=ST[n-1]*(1-e)+ST[n]*e; k=np.exp(-(t-h)*7)*e; d=np.clip(ST[n]-ST[n-1],0,None); b=b+d*.85*k+G(d,18)*1.8*k
    if t>=TLN:
        b=ST[21]
    im=clean.copy(); f=fea[...,None]; reg=im[VY:VY+VH,VX:VX+VW]; reg[:]=reg*(1-f)+b*f
    hi=np.clip(reg-195,0,60)*(reg.max(2,keepdims=True)>225); reg+=G(hi,10)*1.0
    if t>TPS: patchfx(im,(t-TPS)/(THIT-TPS),t-THIT)
    # 인물
    sk=0
    if t<TJ:
        w,u0,u1,k=state(t); u=u0+(u1-u0)*w; x,y=line(u)
        if k=='run':
            ph=int(np.floor((u+20)*2+1e-6))%4; pose=('run1','run2','run3','run4')[ph]; hop=9*np.sin(np.pi*((u*2)%1)); ell(im,x+4,y+2,46,7,(8,6,14),.5,5)
            for g,al in ((.55,.10),(.28,.18)): X,Y=line(u-g); put(im,pose,X,Y-hop,al,blur=31)
            put(im,pose,x,y-hop)
            for j,h in hits[-1:]+[z for z in hits if 0<t-z[1]<.3]:
                e=(t-h)/.3
                if 0<e<1: X,Y=line(j); [ell(im,X-14-r_*46*e,Y-3-6*e*r_,9+13*e,5+6*e,(215,205,215),.34*(1-e),4) for r_ in (.4,1.)]
        else:
            H=74*4*w*(1-w); e=w; ell(im,x,y+4,46*(1-.3*np.sin(np.pi*w)),7,(8,6,14),.35,7)
            for g,al in ((.5,.12),(.25,.2)): W=max(0,w-g*.35); X,Y=line(u0+(u1-u0)*W); put(im,'leap',X,Y-74*4*W*(1-W),al,blur=45)
            put(im,'leap',x,y-H)
    elif t<TLN:
        w=(t-TJ)/(TLN-TJ); x0,y0=line(20.); f=lambda w:(x0+(PLX-x0)*w,y0+(PLY-y0)*w-118*4*w*(1-w)*.72)
        for g,al in ((.22,.10),(.11,.2)): X,Y=f(max(0,w-g)); put(im,'leap',X,Y,al,blur=51)
        x,y=f(w); ell(im,x,PLY+3,40+20*w,6,(8,6,14),.4*w,7); put(im,'leap',x,y)
    else:
        e=t-TLN; ell(im,PLX,PLY+1,86,11,(8,6,14),.55,6)
        if e<.55: z=e/.55; o=im.copy(); cv2.ellipse(o,(int(PLX),int(PLY)),(int(60+230*z),int(9+30*z)),0,0,360,(150,205,255),max(1,int(7*(1-z))),cv2.LINE_AA); im=im*(.0+z)+o*(1-z); [ell(im,PLX+s_*(50+150*z*r_),PLY-4-16*z*r_,16+24*z,8+11*z,(214,206,218),.45*(1-z),6) for s_ in (-1,1) for r_ in (.5,1.)]
        if t<TR_: sq=1-.12*np.exp(-e*13); put(im,'land',PLX,PLY+4,1,2-sq,sq)
        elif t<TPO: z=(t-TR_)/.09; 
        if TR_<=t<TPO: put(im,'land',PLX,PLY+4,1) if z<.35 else put(im,'rise',PLX,PLY+4,1,1,.97+.03*ease(z/3))
        if t>=TPO: z=(t-TPO); put(im,'point',PLX-2,PLY+4,1,1+.05*np.exp(-z*10)*np.cos(z*26),1+.006*np.sin(z*2.1))
        if t>THIT:
            z=t-THIT; fl=np.exp(-z*5); cx,cy=1565,515; ell(im,cx,cy,300,90,(120,190,255),.30*fl,50)
            for a_,v,s_,l in SPK:
                if z<l: X=cx+np.cos(a_)*v*(1-np.exp(-z*3)); Y=cy+np.sin(a_)*v*.55*(1-np.exp(-z*3))+120*z*z; cv2.circle(im,(int(X),int(Y)),max(1,int(s_*(1-z/l))),(90,190,255),-1,cv2.LINE_AA)
            sk=7*np.exp(-z*9)*np.sin(z*70)
        sk+=6*np.exp(-e*10)*np.sin(e*75)
    if abs(sk)>.4: im=cv2.warpAffine(im,np.float32([[1,0,0],[0,1,sk]]),(1920,1080),borderMode=cv2.BORDER_REPLICATE)
    im=clean*(1-EDGE)+im*EDGE; im=im[:640]
    return im.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    json.dump(dict(card=[round(tw_(j),2) for j in (0,8,15)],pill=[round(v,2) for v in (tw_(8),tw_(15),TJ+.25)],badge=round(TPO+.12,2),hit=round(THIT,2),end=round(END,2),ply=round(PLY)),open(C+'run.json','w'))
    if len(sys.argv)>1 and sys.argv[1]=='k':
        ks=[float(v) for v in sys.argv[2].split(',')]; ims=[cv2.resize(frame(int(k*R)),(920,307)) for k in ks]
        while len(ims)%2: ims.append(ims[0]*0)
        cv2.imwrite(S+'z.jpg',np.vstack([np.hstack(ims[i:i+2]) for i in range(0,len(ims),2)]),[1,88])
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]); os.makedirs(C+'f',exist_ok=True)
        for q in range(a,N,b): cv2.imwrite(C+'f/%04d.jpg'%q,frame(q),[1,96])
