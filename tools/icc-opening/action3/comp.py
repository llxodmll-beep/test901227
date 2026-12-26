# 화염을 뚫고 달려 나와 뛰어올라 착지 -> 일어나 가리키면 로고가 찍히는 판
import numpy as np,cv2,sys,os,json
cv2.setNumThreads(1); W,H=1920,1080; FPS=30; N=345; NF=285; HZ=812     # HZ=바닥이 시작되는 줄
B=np.load('back.npy',mmap_mode='r'); F=np.load('front.npy',mmap_mode='r')
def ss(a,b,t): x=np.clip((t-a)/(b-a),0,1); return x*x*(3-2*x)
def eo(a,b,t): x=np.clip((t-a)/(b-a),0,1); return 1-(1-x)**4
def lin(a,b,t): return float(np.clip((t-a)/(b-a),0,1))
def rd(p): 
    i=cv2.imread(p,-1).astype(np.float32); a=i[...,3:]/255; return np.dstack([(i[...,:3]/255)**2.2*a,a])
logo=rd('logo.png'); nm=rd('nm.png'); en=rd('en.png')
def inkx(L): x=np.where(L[...,3].max(0)>.3)[0]; return (x[0]+x[-1])/2
NX,EX=inkx(nm),inkx(en)      # 여백이 아니라 글자가 실제로 찍힌 폭의 가운데
import cast,hud,gear
from cast import C,INFO,bulge,swing
# 시간표
ZD=GD=0
RUN,LEAP,LAND,RISE,POINT,HIT=1.20,2.55,3.50,4.12,4.86,5.72
def tau(t):   # 뛰어오르는 동안 불길을 느리게
    if t>7: return tau(7)+(t-7)*.5
    return t if t<LEAP else LEAP+(t-LEAP)*.45 if t<LAND else LEAP+(LAND-LEAP)*.45+(t-LAND)
NOGEAR=__import__('os').environ.get('NOGEAR')=='1'      # 장비 홀로그램 6개 빼기
SX=-60; DY=62          # 마지막 구도를 왼쪽으로 옮긴 만큼(2026-12-25)
LX,LY,LS=1370+SX,348+DY,.425
def smp(A,t):
    x=min(tau(t)*FPS,NF-1.001); i=int(x); q=x-i; return (A[i]*(1-q)+A[i+1]*q)[:352].astype(np.float32)/180
def fire(T): i=cv2.GaussianBlur(T,(0,0),.9); return np.dstack([.42*i**4.4,1.75*i**2.7,5.2*i**1.7])
def big(T,sig,zoom,bottom):
    h=T.shape[0]; M=np.float32([[3*zoom,0,W/2-320*3*zoom],[0,3.07*zoom,bottom-h*3.07*zoom]]); up=cv2.warpAffine(T,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); up=np.maximum(up,0); return cv2.GaussianBlur(up,(0,0),sig) if sig else up
def place(L,cx,cy,s,blur=0,ax=None,ay=None,rot=0):
    h,w=L.shape[:2]; ax=w/2 if ax is None else ax; ay=h/2 if ay is None else ay; c,n=np.cos(rot)*s,np.sin(rot)*s
    M=np.float32([[c,-n,cx-c*ax+n*ay],[n,c,cy-n*ax-c*ay]]); src=cv2.GaussianBlur(L,(0,0),.35/s) if s<.75 else L
    o=np.maximum(cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_LINEAR if s<1 else cv2.INTER_CUBIC),0)
    if o.ndim==3: o[...,3]=np.minimum(o[...,3],1)
    return cv2.GaussianBlur(o,(0,0),blur) if blur>.3 else o
def over(c,L,op=1.0): return c*(1-L[...,3:]*op)+L[...,:3]*op
def mblur(L,dx,dy):    # 움직인 쪽으로 번지게
    n=int(min(max(abs(dx),abs(dy)),70)); 
    if n<4: return L
    k=np.zeros((n*2+1,n*2+1),np.float32); d=np.hypot(dx,dy); cv2.line(k,(int(n-dx/d*n/2),int(n-dy/d*n/2)),(int(n+dx/d*n/2),int(n+dy/d*n/2)),1,1); return cv2.filter2D(L,-1,k/k.sum())
XX=np.arange(W,dtype=np.float32)[None,:]; YY=np.arange(H,dtype=np.float32)[:,None]
rng=np.random.default_rng(5); ne=340
E=dict(x=rng.uniform(-100,W+100,ne),t0=rng.uniform(-1.5,9.5,ne),v=rng.uniform(190,560,ne),r=rng.choice([1.3,1.8,2.4,3.4],ne,p=[.4,.32,.2,.08]),ph=rng.uniform(0,6.28,ne),am=rng.uniform(12,60,ne),life=rng.uniform(1.6,3.4,ne))
nb=170; BA=rng.uniform(0,6.28,nb); BV=rng.uniform(300,1400,nb); BR=rng.choice([1.4,2,3],nb); BL=rng.uniform(.5,1.35,nb)
ng=260; GA=rng.uniform(np.pi*1.02,np.pi*1.98,ng); GV=rng.uniform(250,1500,ng)*rng.uniform(.4,1,ng); GR=rng.choice([1.5,2.2,3.2],ng); GL=rng.uniform(.4,1.2,ng)      # 착지 불티
nz=200; ZA=rng.uniform(0,6.28,nz); ZV=rng.uniform(400,1900,nz); ZL=rng.uniform(.35,1.1,nz); ZR=rng.choice([1.6,2.4,3.4],nz)                                     # 뚫고 나올 때 불티
RIP=cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(0,0),sigmaX=26,sigmaY=2.2); RIP/=RIP.std()
PUD=cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(0,0),sigmaX=120,sigmaY=16); PUD=np.clip(PUD/PUD.std()*.35+.62,.25,1)
ZD=rng.uniform(20,330,nz); GD=rng.uniform(15,260,ng)
def streak(c,x,y,dx,dy,r,k):
    if k>0: cv2.line(c,(int(x*8),int(y*8)),(int((x-dx)*8),int((y-dy)*8)),(.10*k,.75*k,3.6*k),max(1,int(round(r))),cv2.LINE_AA,3)
ZD=rng.uniform(20,330,nz); GD=rng.uniform(15,260,ng)
def back(a,b,t,k=1.4): x=float(np.clip((t-a)/(b-a),0,1))-1; return 1+x*x*((k+1)*x+k)
STEP=.10; TOP=1395       # 한 발 동작의 길이, point 그림의 선 키(그림 화소)
def off(n): (ax,ay),ft,k=INFO[n]; return (ft-ay)*k
RUNS=['run1','run2','run3','run4']
def hero(t):   # 그림 이름, 배율, 허리 자리(x,y), 기울기(rad), 가로·세로 늘임, 바닥 y, 특수
    if t<LEAP:
        q=float(np.clip((t-RUN)/(LEAP-RUN),0,1)); per=(1/(1-.68*q)-1)/(1/(1-.68)-1); s=(330+520*per)/TOP; u=(t-RUN)/STEP+1; k=int(u); n=RUNS[k%4]; f=u-k; g=846+116*per
        a,b=RUNS[k%4],RUNS[(k+1)%4]; pv=RUNS[(k-1)%4]; c=off(a); c=c+(off(pv)-c)*.5*max(0,1-f*2)**1.5+(off(b)-c)*.5*max(0,f*2-1)**1.5; side=1 if k%4<2 else -1
        return n,s,960+s*18*side,g-c*s,np.deg2rad(-1.2+2.4*f)*side*.6,1,1+.012*np.sin(np.pi*f),g,None
    if t<LAND:
        q=lin(LEAP,LAND,t); e=1-(1-q)**1.6; s=(850+300*e-70*ss(.72,1,q))/TOP; cy=(962-off('run3')*850/TOP)*(1-q)+(1010-off('leap')*1080/TOP)*q-104*(4*q*(1-q))**.8; return 'leap',s,960-95*q,cy,np.deg2rad(-7+11*e),1,1+.05*ss(.85,1,q),1000,('b',-.10+.26*e)
    if t<RISE:
        q=t-LAND; sq=-.10*np.exp(-q*9)*np.cos(q*24); s=(1080-34*(1-np.exp(-q*5)))/TOP; return 'land',s,865,1000-off('land')*s*(1+sq),0,1-sq*.5,1+sq,1000,None
    m=ss(RISE,POINT,t); s=(1046-126*m)/TOP; x=865+(SX-265)*m; g=1000-8*m
    if t<POINT:
        q=lin(RISE,RISE+.20,t); st=1+(-.10*(1-q)**2 if t<RISE+.2 else 0)-.05*ss(POINT-.16,POINT,t); return 'rise',s,x,g-off('rise')*s*st,np.deg2rad(-3.0*ss(POINT-.2,POINT,t)),1-(st-1)*.4,st,g,None
    q=back(POINT,POINT+.20,t,2.2); b=np.sin((t-POINT)*2.1)*ss(HIT+.3,HIT+1,t); st=1+.05*(q-1)+.0035*b; arm=.42*(1-q)-.05*np.exp(-(t-HIT)*7)*np.cos((t-HIT)*26)*(t>HIT)
    return 'point',s,x,g-off('point')*s*st,np.deg2rad(-4*(1-q)),1,st,g,('a',arm)
def mat(h):
    n,s,x,y,ro,wx,wy,g,sp=h; (ax,ay),ft,k=INFO[n]; c,q=np.cos(ro)*s*k,np.sin(ro)*s*k; M=np.float32([[c*wx,-q*wy],[q*wx,c*wy]]); return np.float32(np.c_[M,np.float32([x,y])-M@np.float32([ax,ay])])
_m={}
def tex(n,sp,s):
    T=C[n] if sp is None else bulge(C[n],[(430,1250,230,sp[1]),(440,480,150,sp[1]*.9)]) if sp[0]=='b' else swing(sp[1]); k=s*INFO[n][2]
    if k<.8:
        if sp is None:
            z=(n,round(k,2)); 
            if z not in _m:
                if len(_m)>4: _m.clear()
                _m[z]=cv2.GaussianBlur(T,(0,0),.36/k)
            return _m[z]
        return cv2.GaussianBlur(T,(0,0),.36/k)
    return T
SW=[RUN+STEP*k for k in range(1,14)]+[LEAP,LAND,RISE,POINT]
def drawhero(t):
    # 자세가 바뀌는 순간을 넘지 않게 셔터를 자른다: 그림 둘이 겹쳐 보이지 않는다
    lo=max([RUN]+[q for q in SW if q<=t+1e-6]); hi=min([99]+[q for q in SW if q>t+1e-6]); a,b=max(t-.22/FPS,lo+1e-5),min(t+.22/FPS,hi-1e-5); a=min(a,b)
    if abs(t-LAND)<.02: a=b=t
    P=np.float32([[200,100,1],[800,100,1],[200,1400,1],[850,1350,1]]).T; Ma,Mb=mat(hero(a)),mat(hero(b)); n=int(np.clip(np.abs(Ma@P-Mb@P).max()/2.0,1,20)); h0=hero(t); T=tex(h0[0],h0[8],h0[1]); L=np.zeros((H,W,4),np.float32)
    if h0[8] and h0[8][0]=='a': n=min(max(n,14),20) if n>1 else n
    for q in ([t] if n==1 else np.linspace(a,b,n)):
        h=hero(q); 
        if n>1 and h[8] and h[8][0]=='a' and abs(h[8][1]-h0[8][1])>.0005: T=tex(h[0],h[8],h[1])
        o=np.maximum(cv2.warpAffine(T,mat(h),(W,H),flags=cv2.INTER_CUBIC),0); L+=o/n
    L[...,3]=np.minimum(L[...,3],1); A=L[...,3]; st=h0[1]*TOP; inn=cv2.GaussianBlur(cv2.erode(A,np.ones((3,3))),(0,0),max(1.6,st/300)); (ax,ay),ft,k=INFO[h0[0]]; y=min(h0[7],h0[3]+(ft-ay)*k*h0[1]*h0[6]); return L,np.clip(A-inn,0,1)*A,h0[2],y,st
def hud_r(t): return 236
def frame(f):
    A=np.zeros((H,W),np.float32)
    t=f/FPS; flick=.86+.14*np.sin(t*21)+.09*np.sin(t*33.7+1)
    jx=jy=0.
    for h0,amp,dc in((LAND,17,7),(HIT,9,9)):
        if t>h0: q=np.exp(-(t-h0)*dc)*amp; jx+=q*np.sin((t-h0)*62); jy+=q*np.cos((t-h0)*71)
    c=np.full((H,W,3),(.0070,.0062,.0056),np.float32)
    Tb=big(smp(B,t),2.4-1.0*ss(4.5,6,t),1.04+.05*t/9.5,HZ+26); Tb*=1-ss(HZ-14,HZ+34,YY)
    fb=fire(np.minimum(Tb,1.25))*.66
    fl=0
    if LEAP-.05<t<LEAP+.6: fl=np.exp(-((t-LEAP-.10)/.11)**2)*.55
    fb=fb*(1+fl)
    glow=cv2.resize(cv2.GaussianBlur(cv2.resize(fb,(240,135),interpolation=cv2.INTER_AREA),(0,0),13),(W,H))
    c+=fb+glow*.55
    kd=ss(4.35,5.05,t)
    dark=(1-kd*.93*np.clip(1.25-((XX-LX)/700)**4-((YY-400-DY)/480)**4,0,1))[...,None]; c*=dark
    em=np.zeros((H,W,3),np.float32); far=np.zeros((H//2,W//2,3),np.float32); amp=ss(.3,1.2,t)*(1-.45*ss(5.2,7,t)); te=tau(t)
    for i in range(ne):
        q=te-E['t0'][i]
        if 0<q<E['life'][i]:
            y=HZ+130-E['v'][i]*q; x=E['x'][i]+E['am'][i]*np.sin(q*2.3+E['ph'][i])+20*q; dx=E['am'][i]*2.3*np.cos(q*2.3+E['ph'][i])*.03; al=amp*np.sin(np.pi*q/E['life'][i])**.6*(.55+.45*np.sin(q*17+E['ph'][i]))
            if E['r'][i]>3: cv2.circle(far,(int(x/2),int(y/2)),7,(.03*al,.22*al,1.0*al),-1,cv2.LINE_AA)
            else: streak(em,x,y,dx,-E['v'][i]*.03,E['r'][i],al)
    c+=em*.5
    # 젖은 바닥: 위를 뒤집어 흔들어 비춘다
    def floor(src,line,k,sq):
        sy=line-(YY-line)/sq+RIP*(2+.05*(YY-HZ)); sx=XX+RIP*(3+.08*(YY-HZ)); r=cv2.remap(src,np.broadcast_to(sx,(H,W)).astype(np.float32),np.broadcast_to(sy,(H,W)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return cv2.GaussianBlur(r,(0,0),sigmaX=2,sigmaY=7)*k
    mk=ss(HZ-16,HZ+34,YY)[...,None]; fall=(1-.62*np.clip((YY-HZ)/(H-HZ),0,1))[...,None]
    fr=floor(c,HZ+8,.50,.62)*PUD[...,None]*fall; c=c*(1-mk)+(fr+np.array([.004,.006,.010],np.float32)+glow[HZ-60:HZ-59]*.05)*mk
    c+=(np.exp(-((YY-HZ-4)/16)**2))[...,None]*glow*.35
    if t>RUN:
        op=ss(RUN,RUN+.35,t); L,R,x,y,st=drawhero(t); lit=.12+.40*ss(RUN+.3,LEAP-.3,t)+.48*ss(LEAP-.15,LEAP+.25,t); gl=np.clip(glow[...,2:3]/.55,.10,1.1)
        Yf=np.clip((YY-(y-st))/st,0,1)[...,None]
        light=np.array([.66,.82,1.10],np.float32)*(.03+.99*lit)*(.94+.06*flick); warm=np.array([.02,.17,.66],np.float32)*(.25+.75*Yf)*(.38*lit+.05)*flick
        A=L[...,3]; L2=L.copy(); L2[...,:3]=L[...,:3]*(light+warm)*1.12
        # 바닥 그림자와 비침
        air=np.clip((996-y)/260,0,1) if LEAP<t<LAND+.05 else 0
        shy=0 if t<LEAP else 996; shy=y+2 if t<LEAP else shy
        sh=np.exp(-((XX-x)/(st*.26*(1+air*.5)))**2-((YY-shy)/(st*.030*(1+air)))**2); c*=(1-op*.75*(1-.65*air)*sh)[...,None]
        if t>LAND-.2 or t<LEAP: rf=floor(L2,min(y+2,H-2),.30,.8)*mk; rf*=(YY>y)[...,None]; c=c*(1-np.clip(rf[...,3:],0,1)*op)+rf[...,:3]*op
        c=over(c,L2,op)
        c+=np.minimum(R,1)[...,None]*np.array([.05,.55,2.6],np.float32)*(.10+.16*ss(LEAP-.2,LEAP+.3,t))*op*flick*gl**1.2
        # 뛰어나올 때 몸에서 불꼬리
        w=ss(LEAP-.02,LEAP+.10,t)*(1-ss(LAND-.30,LAND+.03,t))
        if w>0:
            sm=cv2.resize(A,(480,270),interpolation=cv2.INTER_AREA); acc=np.zeros_like(sm)
            for j in range(1,15):
                z=1-.028*j; M=np.float32([[z,0,(1-z)*250/1],[0,z,(1-z)*190]]); wob=np.sin(j*.9+t*13)*j*.5; M[0,2]+=wob; acc=np.maximum(acc,cv2.warpAffine(sm,M,(480,270))*(1-j/15)**1.1)
            nz_=cv2.resize(np.clip(smp(B,max(t-.9,0))*1.7,0,1.4),(480,270)); acc=cv2.GaussianBlur(acc*nz_,(0,0),1.5); tr=fire(cv2.resize(np.minimum(acc,1.1),(W,H),interpolation=cv2.INTER_CUBIC).clip(0))
            c+=tr*(w*.55)*(1-A[...,None]*.98)
    # 뚫고 나오는 순간: 불티 폭발
    if LEAP-.02<t<LEAP+1.2:
        q=tau(t)-LEAP+max(0,t-LEAP)*.35; bu=np.zeros((H,W,3),np.float32)
        for i in range(nz):
            if q<ZL[i]: d=ZD[i]+ZV[i]*(1-np.exp(-q*2.2))/2.2; vv=ZV[i]*np.exp(-q*2.2)*.05; ca,sa=np.cos(ZA[i]),np.sin(ZA[i]); streak(bu,950+ca*d*1.25,600+sa*d*.85+160*q*q,ca*vv,sa*vv,ZR[i],(1-q/ZL[i])**1.1)
        c+=bu*(1-np.clip(cv2.dilate(A,np.ones((5,5))),0,1)[...,None])
    # 앞 불길
    Tf=big(smp(F,t),1.2,1.10+.32*ss(2.1,2.9,t),H+30+120*ss(2.7,3.4,t))*(1-ss(LAND-.45,LAND-.02,t)); ff=fire(np.minimum(Tf,1.2))*.80*(1+fl); kf=(1-.96*A*ss(1.42,1.86,t))[...,None]; ff=ff*kf; al=np.clip(Tf*1.5-.12,0,.88)[...,None]*kf; c=c*(1-al)+ff
    # 착지 충격: 바닥 물결 · 불티 · 물안개
    if t>LAND:
        q=t-LAND; x0,y0=722,992; rr=90+1500*(1-np.exp(-q*2.1)); D=np.sqrt((XX-x0)**2+((YY-y0)/.17)**2); wv=np.exp(-((D-rr)/(26+60*q))**2)*np.exp(-q*3.4)*ss(HZ+4,HZ+70,YY)*(1-.95*A); c+=wv[...,None]*np.array([.10,.55,1.7],np.float32)*.85
        g=np.exp(-q*4.5); c+=(np.exp(-((XX-x0)/430)**2-((YY-y0+20)/95)**2)*(1-.8*A))[...,None]*np.array([.03,.26,.95],np.float32)*g*.38
        if q<1.3:
            bu=np.zeros((H,W,3),np.float32)
            for i in range(ng):
                if q<GL[i]: ca,sa=np.cos(GA[i]),np.sin(GA[i])*.62; e=np.exp(-q*2.4); d=GD[i]+GV[i]*(1-e)/2.4; streak(bu,x0+ca*d*1.2,y0+sa*d+620*q*q,ca*GV[i]*e*.04,sa*GV[i]*e*.04+1240*q*.03,GR[i],(1-q/GL[i])**1.1)
            c+=bu
        if q<1.6:
            m=np.zeros((135,240),np.float32); r2=np.random.default_rng(9)
            for i in range(46): s=-1 if i%2 else 1; d=(330+r2.uniform(60,760)*(1-np.exp(-q*2.6)))*s; cv2.circle(m,(int((x0+d)/8),int((y0-r2.uniform(0,95)*(1-np.exp(-q*3)))/8)),int(3+r2.uniform(3,8)*(q+.35)),float(r2.uniform(.25,.8)),-1)
            m=cv2.resize(cv2.GaussianBlur(m,(0,0),4),(W,H))[...,None]*(np.exp(-q*2.4)*ss(0,.08,q))*(1-.85*A[...,None]); c=c*(1-m*.18)+m*.7*np.array([.045,.10,.22],np.float32)*(.8+glow[...,2:3])
    c+=em*.5+cv2.resize(cv2.GaussianBlur(far,(0,0),2.2),(W,H))*.7
    T0=POINT+.10
    if t>T0:
        q=lin(T0+.10,HIT,t); on=lin(T0,HIT+.05,t); spin=4.2*(1-np.exp(-(t-T0)*1.5))+.30*(min(t,10.4)-T0)+.30*.55*(1-np.exp(-max(t-10.4,0)/.55))+SP0; d=max(t-HIT,0); burst=np.exp(-d*3.2) if t>=HIT else 0
        rest=1-ss(9.4,10.9,t); sw=.17*np.sin(d*1.05)*ss(0,1.2,d)*rest; th=.42*(1-q)**2+.05*np.sin(d*.8)*ss(0,1,d)*rest; wob=.10*np.exp(-d*7)*np.sin(d*30) if t>=HIT else 0
        ph=-2*np.pi*(1-q)**2.1+sw+wob; sc=LS*(.35+.65*(1-(1-q)**3)*(1+.10*np.sin(np.pi*q)))*(1+.07*np.exp(-d*8)*np.cos(d*26)*(t>=HIT))
        X0,X1,Y0,Y1=LX-420,min(LX+420,W),0,LY+400; sh=(Y1-Y0,X1-X0); lx,ly=LX-X0,LY-Y0
        for j,(i,gx,gy,dx,dy) in () if NOGEAR else enumerate(((1,932,428,1052,412),(0,1808,428,1688,412),(2,932,660,1038,522),(3,1808,660,1702,522),(4,932,892,1038,754),(5,1808,892,1702,754))): gear.put(c,i,gx+SX,gy,t,t-(HIT+1.05+.22*j),(dx+SX,dy))
        # 손끝에서 고리까지 뻗는 빛줄기
        be=ss(T0-.02,T0+.14,t)*(1-.82*ss(HIT+.1,HIT+.7,t))*(1-ss(HIT+.9,HIT+1.5,t))
        if be>.01:
            h=hero(t); tip=mat(h)@np.float32([974,355+h[8][1]*399,1]); end=np.array([LX-hud_r(t),LY-34]); e=tip+(end-tip)*ss(T0-.02,T0+.16,t); b=np.zeros((H,W,3),np.float32); P=lambda v:(int(v[0]*16),int(v[1]*16)); tip=tip+np.array([12,-2]); cv2.line(b,P(tip),P(e),tuple(float(v) for v in hud.AMB*be),2,cv2.LINE_AA,4)
            for k in range(3): u=(t*1.9+k/3)%1; cv2.circle(b,P(tip+(e-tip)*u),4*16,tuple(float(v) for v in hud.WHT*be*1.3),-1,cv2.LINE_AA,4)
            cv2.circle(b,P(tip),7*16,tuple(float(v) for v in hud.WHT*be),-1,cv2.LINE_AA,4); c+=b+cv2.GaussianBlur(b,(0,0),6)*1.6
        c[Y0:Y1,X0:X1]*=(1-.55*on*np.exp(-(np.hypot(XX[:,X0:X1]-LX,YY[Y0:Y1]-LY)/300)**4))[...,None]
        c[Y0:Y1,X0:X1]+=hud.hud(sh,lx,ly,1.,.75*(1-q)**2+sw*1.25,th*1.2,t,on,spin,burst)*(.9+.1*np.sin(t*19)*(t<HIT))
        if t>=HIT:
            g=np.exp(-d*2.6); RR=np.sqrt((XX-LX)**2+(YY-LY)**2)
            rr=215+950*(1-np.exp(-d*3.0)); wv=np.exp(-((RR-rr)/(5+16*d))**2)*np.exp(-d*3.6); c+=wv[...,None]*np.array([.12,.65,2.0],np.float32)*.42
            c+=(np.exp(-np.maximum(RR-200,0)/90)*(RR>150))[...,None]*np.array([.02,.20,.95],np.float32)*g*.7
            bu=np.zeros((H,W,3),np.float32)
            for i in range(nb):
                if d<BL[i]: dd=205+BV[i]*(1-np.exp(-d*2.6))/2.6; vv=BV[i]*np.exp(-d*2.6)*.035; ca,sa=np.cos(BA[i]),np.sin(BA[i]); streak(bu,LX+ca*dd,LY+sa*dd+130*d*d,ca*vv,sa*vv,BR[i],(1-d/BL[i])**1.2)
            c+=bu
        if q>0:
            nn=1 if q<.02 or q>.97 else int(np.clip(75*(1-q)**1.1+2,3,56)); L=0
            for k in range(nn):      # 도는 동안의 번짐
                q2=lin(T0+.10,HIT,t+(k-(nn-1)/2)*(.55/FPS)/nn); L=L+hud.coin(sh,lx,ly,sc,-2*np.pi*(1-q2)**2.1+sw+wob,th,-900+1900*lin(HIT+.05,HIT+.75,t) if t<8.6 else -900+1900*lin(8.6,9.6,t))/nn
            c[Y0:Y1,X0:X1]=over(c[Y0:Y1,X0:X1],L,ss(0,.12,q))
    # 이름: 빛줄이 훑으며 새겨지고, 영어는 한 글자씩 찍힌다
    q=lin(HIT+.18,HIT+.85,t)
    if q>0:
        y0=752+DY; L=place(nm,LX,y0,.86,ax=NX); D3=np.zeros_like(L[...,3])
        for k in range(1,7): D3=np.maximum(D3,np.roll(L[...,3],k,0))
        wx=LX-350+720*(q*q*(3-2*q)); wipe=np.clip((wx-XX)/26,0,1); gr=np.clip((YY-(y0-46))/92,0,1); met=(1.05-.42*gr+.30*np.exp(-((gr-.52)/.05)**2))[...,None]; sh_=np.exp(-((XX+.4*(YY-y0)-(LX-420+1000*lin(HIT+1.5,HIT+2.3,t)))/34)**2)[...,None]
        a=(D3*wipe)[...,None]; c=c*(1-a)+a*np.array([.020,.075,.20],np.float32); a=(L[...,3]*wipe)[...,None]; c=c*(1-a)+a*(np.array([.86,.94,1.],np.float32)*met+sh_*np.array([.2,.5,1.0],np.float32))
        if q<1: c+=(np.exp(-((XX-wx)/3)**2)+.35*np.exp(-((XX-wx)/22)**2))[...,None]*np.exp(-((YY-y0)/62)**4)[...,None]*hud.AMB*1.2*np.sin(np.pi*q)**.4
    q=eo(HIT+.70,HIT+1.2,t)
    if q>0:
        l=int(321*q); m=np.zeros((H,W),np.float32); yl=824+DY; cv2.line(m,((LX-l)*8,yl*8),((LX+l)*8,yl*8),.55,1,cv2.LINE_AA,3); cv2.line(m,(int(LX-46*q)*8,yl*8),(int(LX+46*q)*8,yl*8),1.,4,cv2.LINE_AA,3)
        for e in(-l,l): cv2.line(m,((LX+e)*8,(yl-6)*8),((LX+e)*8,(yl+6)*8),.8,2,cv2.LINE_AA,3)
        c=c*(1-m[...,None])+m[...,None]*np.array([.05,.24,.87],np.float32)
    q=lin(HIT+.95,HIT+1.95,t)
    if q>0:
        k=np.floor(q*32)/32; wx=LX-322+644*k; L=place(en,LX,868+DY,.72,ax=EX); c=over(c,L*np.array([.80,.88,.92,1],np.float32)*(XX<wx)[...,None])
        if q<1 or (t<HIT+3 and int(t*3)%2==0): x_=int(wx+5); c[853+DY:883+DY,x_:x_+9]=np.array([.05,.30,1.0],np.float32)
    lo=cv2.resize(np.maximum(c-.75,0),(480,270),interpolation=cv2.INTER_AREA); bl=cv2.GaussianBlur(np.minimum(lo,3),(0,0),7)+.6*cv2.GaussianBlur(np.minimum(lo,3),(0,0),22)
    c+=cv2.resize(bl,(W,H))*.16
    # 화면 자체의 움직임: 뛸 때 살짝 들고 흔들리고, 착지에서 톡 당김
    z=1+.05*ss(RUN,LEAP,t)-.05*ss(LEAP,LAND,t)+(.045*np.exp(-(t-LAND)*6) if t>LAND else 0); hx=5*np.sin(t*9.1)*ss(RUN,RUN+.4,t)*(1-ss(LAND+.3,LAND+1,t)); hy=4*np.sin(t*12.7)*ss(RUN,RUN+.4,t)*(1-ss(LAND+.3,LAND+1,t))
    if abs(z-1)>1e-3 or jx or jy or hx: c=cv2.warpAffine(c,np.float32([[z,0,jx+hx+(1-z)*960],[0,z,jy+hy+(1-z)*640]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    c=c*(1-.28*(((XX-960)/1100)**2+((YY-540)/760)**2).clip(0,1))[...,None]
    c=np.maximum(c,0); hi=c>.72; c[hi]=.72+.28*(1-np.exp(-(c[hi]-.72)/.55))
    c=c**(1/2.2)*255+np.random.default_rng(f).normal(0,.9,(H,W,1)); return np.clip(c,0,255).astype(np.uint8)
_e=4.2*(1-np.exp(-(11.4667-POINT-.10)*1.5))+.30*(10.4-POINT-.10)+.30*.55*(1-np.exp(-1.0667/.55)); _q=(np.pi/2-1.6)/.55; SP0=(_q-_e+np.pi/.55/2)%(np.pi/.55)-np.pi/.55/2      # 멈출 때 흰 호 두 개가 위아래로 똑바로 서게
if __name__=='__main__':
    if sys.argv[1]=='t':
        L=[int(x) for x in sys.argv[2].split(',')]; k=int(sys.argv[3])
        for f in L[k::4]: cv2.imwrite((sys.argv[4] if len(sys.argv)>4 else 'p')+f'{f:04d}.png',frame(f))
    else:
        k=int(sys.argv[2]); os.makedirs('fr',exist_ok=True)
        for f in range(k,N,4): cv2.imwrite(f'fr/f{f:04d}.png',frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
