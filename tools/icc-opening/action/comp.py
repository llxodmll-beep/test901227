# 화염을 뚫고 달려 나와 뛰어올라 착지 -> 일어나 가리키면 로고가 찍히는 판
import numpy as np,cv2,sys,os,json
cv2.setNumThreads(1); W,H=1920,1080; FPS=30; N=285; HZ=812     # HZ=바닥이 시작되는 줄
B=np.load('back.npy',mmap_mode='r'); F=np.load('front.npy',mmap_mode='r')
def ss(a,b,t): x=np.clip((t-a)/(b-a),0,1); return x*x*(3-2*x)
def eo(a,b,t): x=np.clip((t-a)/(b-a),0,1); return 1-(1-x)**4
def lin(a,b,t): return float(np.clip((t-a)/(b-a),0,1))
def rd(p): 
    i=cv2.imread(p,-1).astype(np.float32); a=i[...,3:]/255; return np.dstack([(i[...,:3]/255)**2.2*a,a])
logo=rd('logo.png'); nm=rd('nm.png'); sub=rd('sub.png')
import rig
from rig import POSE,mix,render,joints
# 시간표
RUN,LEAP,LAND,RISE,POINT,HIT=1.20,2.55,3.50,4.12,4.86,5.10
def tau(t):   # 뛰어오르는 동안 불길을 느리게
    return t if t<LEAP else LEAP+(t-LEAP)*.45 if t<LAND else LEAP+(LAND-LEAP)*.45+(t-LAND)
LX,LY,LS=1370,318,.46
def smp(A,t):
    x=min(tau(t)*FPS,N-1.001); i=int(x); q=x-i; return (A[i]*(1-q)+A[i+1]*q)[:352].astype(np.float32)/180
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
def streak(c,x,y,dx,dy,r,k):
    if k>0: cv2.line(c,(int(x*8),int(y*8)),(int((x-dx)*8),int((y-dy)*8)),(.10*k,.75*k,3.6*k),max(1,int(round(r))),cv2.LINE_AA,3)
ZD=rng.uniform(20,330,nz); GD=rng.uniform(15,260,ng)
STEP=.165
def back(a,b,t,k=1.4): x=float(np.clip((t-a)/(b-a),0,1))-1; return 1+x*x*((k+1)*x+k)
def runp(t): u=(t-RUN)/STEP; m=.5-.5*np.cos(np.pi*u); m=m*m*(3-2*m); return mix(POSE['runA'],POSE['runB'],m),u
DEEP=mix(POSE['land'],{**POSE['land'],'ty':.76,'lean':20,'rk':(-110,40),'ra':(-2,100),'lk':(108,92),'la':(30,36)},1.)
WIND={**POSE['stand'],'lean':6,'ty':.975,'rk':(-34,166),'ra':(-30,205),'lk':(36,158),'la':(4,190),'lF':(-8,1.),'lU':(6,.94),'rU':(-6,1.)}
END={**POSE['stand'],'rk':(-20,174),'ra':(-32,211),'lk':(30,166),'la':(0,195)}
def hero(t):   # 자세값, x, 바닥 y, 선 키, 기울기, 땅에 붙었나
    if t<LEAP:
        q=float(np.clip((t-RUN)/(LEAP-RUN),0,1)); per=(1/(1-.60*q)-1)/(1/(1-.60)-1); p,u=runp(t); st=360+360*per; bob=abs(np.sin(np.pi*u)); return p,960+st*.03*np.sin(np.pi*u),850+92*per-bob*st*.05,st,0,True
    if t<LAND:
        q=lin(LEAP,LAND,t); p=mix(runp(LEAP)[0],POSE['leap'],back(LEAP,LEAP+.24,t,1.1)); p=mix(p,DEEP,ss(LAND-.17,LAND+.02,t)); st=720+150*q+40*np.sin(np.pi*q); return p,960-150*q,942+40*q-118*(4*q*(1-q))**.85,st,-.04+.07*q,False
    x=810-215*ss(RISE,HIT-.1,t); st=870-45*ss(RISE,HIT,t)
    if t<RISE: p=mix(DEEP,POSE['land'],back(LAND+.04,LAND+.42,t,1.2))
    elif t<POINT: p=mix(mix(POSE['land'],POSE['rise'],ss(RISE,RISE+.30,t)),WIND,ss(RISE+.24,POINT-.02,t))
    else: p=mix(WIND,POSE['thrust'],back(POINT,POINT+.22,t,2.0)); p=mix(p,END,ss(6.5,7.15,t))
    b=np.sin((t-POINT)*2.3)*ss(HIT+.3,HIT+1,t); p={**p,'ty':p['ty']*(1+.006*b),'lean':p['lean']+.5*b}
    return p,x,984,st,0,True
def foot(p): 
    p={**rig.BASE,**p}; return max(p[x+'k'][1]+p[x+'a'][1]+(112 if x=='r' else 116)*p[x+'b'][1]+J0[x] for x in 'rl')
J0={x:float((rig.J[x+'Hip']-rig.J['pel'])[1]) for x in 'rl'}
def setup(t):
    p,x,y,st,ro,gr=hero(t); s=st/1200; o=foot(p)
    if not gr: w=max(1-ss(LEAP,LEAP+.22,t),ss(LAND-.17,LAND,t)); o=o*w+425*(1-w)
    return p,(x,y-o*s),s,np.rad2deg(ro),x,y,st
def drawhero(t):
    a,b=max(t-.19/FPS,RUN),t+.19/FPS
    if (a<LAND)!=(b<LAND): a=b=t      # 착지 순간은 흐리지 않게
    ja,jb=[joints({**rig.BASE,**u[0]},np.float32(u[1]),u[2],u[3])[0] for u in(setup(a),setup(b))]
    n=int(np.clip(max(np.hypot(*(ja[k]-jb[k])) for k in ja)/2.2,1,22)); L=np.zeros((H,W,4),np.float32)
    for q in ([t] if n==1 else np.linspace(a,b,n)): u=setup(q); L+=render(u[0],u[1],u[2],(H,W),u[3])[0]/n
    x,y,st=setup(t)[4:]; A=L[...,3]; inn=cv2.GaussianBlur(cv2.erode(A,np.ones((3,3))),(0,0),max(1.6,st/300)); return L,np.clip(A-inn,0,1)*A,x,y,st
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
    dark=(1-kd*.93*np.clip(1.25-((XX-1370)/700)**4-((YY-400)/480)**4,0,1))[...,None]; c*=dark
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
        air=np.clip((982-y)/260,0,1) if LEAP<t<LAND+.05 else 0
        shy=HZ+118 if t<LEAP else 982; shy=y+2 if t<LEAP else shy
        sh=np.exp(-((XX-x)/(st*.26*(1+air*.5)))**2-((YY-shy)/(st*.030*(1+air)))**2); c*=(1-op*.75*(1-.65*air)*sh)[...,None]
        if t>LAND-.2 or t<LEAP: rf=floor(L2,min(y+2,H-2),.30,.8)*mk; rf*=(YY>y)[...,None]; c=c*(1-np.clip(rf[...,3:],0,1)*op)+rf[...,:3]*op
        c=over(c,L2,op)
        c+=np.minimum(R,1)[...,None]*np.array([.05,.55,2.6],np.float32)*(.22+.30*ss(LEAP-.2,LEAP+.3,t))*op*flick*gl**1.2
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
        c+=bu*(1-.9*A[...,None])
    # 앞 불길
    Tf=big(smp(F,t),1.2,1.10+.32*ss(2.1,2.9,t),H+30+120*ss(2.7,3.4,t))*(1-ss(LAND-.45,LAND-.02,t)); ff=fire(np.minimum(Tf,1.2))*.80*(1+fl); kf=(1-.96*A*ss(1.42,1.86,t))[...,None]; ff=ff*kf; al=np.clip(Tf*1.5-.12,0,.88)[...,None]*kf; c=c*(1-al)+ff
    # 착지 충격: 바닥 물결 · 불티 · 물안개
    if t>LAND:
        q=t-LAND; x0,y0=790,985; rr=90+1500*(1-np.exp(-q*2.1)); D=np.sqrt((XX-x0)**2+((YY-y0)/.17)**2); wv=np.exp(-((D-rr)/(26+60*q))**2)*np.exp(-q*3.4)*ss(HZ+4,HZ+70,YY)*(1-.95*A); c+=wv[...,None]*np.array([.10,.55,1.7],np.float32)*.85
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
    if t>HIT-.24:
        q=lin(HIT-.24,HIT,t); s=LS*(1+2.4*(1-q)**2.0) if t<HIT else LS*(1-.07*np.exp(-(t-HIT)*7)*np.cos((t-HIT)*20)); op=ss(0,.6,q); L=place(logo,LX,LY,s,blur=11*(1-q)**1.3)
        if t>=HIT:
            g=np.exp(-(t-HIT)*2.6); X=XX-LX; Y=YY-LY; RR=np.sqrt(X*X+Y*Y)
            c+=(np.exp(-np.maximum(RR-205,0)/80)*(RR>150))[...,None]*np.array([.02,.20,.95],np.float32)*g*1.1
            rr=215+950*(1-np.exp(-(t-HIT)*3.0)); wv=np.exp(-((RR-rr)/(5+16*(t-HIT)))**2)*np.exp(-(t-HIT)*3.6); c+=wv[...,None]*np.array([.12,.65,2.0],np.float32)*.42
            bu=np.zeros((H,W,3),np.float32); q2=t-HIT
            for i in range(nb):
                if q2<BL[i]: d=205+BV[i]*(1-np.exp(-q2*2.6))/2.6; vv=BV[i]*np.exp(-q2*2.6)*.035; ca,sa=np.cos(BA[i]),np.sin(BA[i]); streak(bu,LX+ca*d,LY+sa*d+130*q2*q2,ca*vv,sa*vv,BR[i],(1-q2/BL[i])**1.2)
            c+=bu
        c=over(c,L,op)
    q=eo(HIT+.22,HIT+.95,t)
    if q>0: L=place(nm,LX,632+26*(1-q),.86,blur=7*(1-q)); wipe=np.clip((ss(HIT+.22,HIT+.85,t)*1100-(XX-(LX-450)))/160,0,1)[...,None]; c=over(c,L*wipe)
    q=eo(HIT+.75,HIT+1.3,t)
    if q>0: l=int(75*q); m=np.zeros((H,W),np.float32); cv2.line(m,((LX-l)*8,740*8),((LX+l)*8,740*8),1.,6,cv2.LINE_AA,3); c=c*(1-m[...,None])+m[...,None]*np.array([(58/255)**2.2,(134/255)**2.2,(240/255)**2.2],np.float32)
    q=eo(HIT+1.0,HIT+1.7,t)
    if q>0: c=over(c,place(sub,LX,812+16*(1-q),1.0),q)
    lo=cv2.resize(np.maximum(c-.75,0),(480,270),interpolation=cv2.INTER_AREA); bl=cv2.GaussianBlur(np.minimum(lo,3),(0,0),7)+.6*cv2.GaussianBlur(np.minimum(lo,3),(0,0),22)
    c+=cv2.resize(bl,(W,H))*.16
    # 화면 자체의 움직임: 뛸 때 살짝 들고 흔들리고, 착지에서 톡 당김
    z=1+.05*ss(RUN,LEAP,t)-.05*ss(LEAP,LAND,t)+(.045*np.exp(-(t-LAND)*6) if t>LAND else 0); hx=5*np.sin(t*9.1)*ss(RUN,RUN+.4,t)*(1-ss(LAND+.3,LAND+1,t)); hy=4*np.sin(t*12.7)*ss(RUN,RUN+.4,t)*(1-ss(LAND+.3,LAND+1,t))
    if abs(z-1)>1e-3 or jx or jy or hx: c=cv2.warpAffine(c,np.float32([[z,0,jx+hx+(1-z)*960],[0,z,jy+hy+(1-z)*640]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    c=c*(1-.28*(((XX-960)/1100)**2+((YY-540)/760)**2).clip(0,1))[...,None]
    c=np.maximum(c,0); hi=c>.72; c[hi]=.72+.28*(1-np.exp(-(c[hi]-.72)/.55))
    c=c**(1/2.2)*255+np.random.default_rng(f).normal(0,.9,(H,W,1)); return np.clip(c,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='t':
        L=[int(x) for x in sys.argv[2].split(',')]; k=int(sys.argv[3])
        for f in L[k::4]: cv2.imwrite((sys.argv[4] if len(sys.argv)>4 else 'p')+f'{f:04d}.png',frame(f))
    else:
        k=int(sys.argv[2]); os.makedirs('fr',exist_ok=True)
        for f in range(k,N,4): cv2.imwrite(f'fr/f{f:04d}.png',frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
