import numpy as np,cv2,sys,os
cv2.setNumThreads(1); W,H=1920,1080; FPS=30; N=285
B=np.load('back.npy',mmap_mode='r'); F=np.load('front.npy',mmap_mode='r')
def ss(a,b,t): x=np.clip((t-a)/(b-a),0,1); return x*x*(3-2*x)
def eo(a,b,t): x=np.clip((t-a)/(b-a),0,1); return 1-(1-x)**4
def rd(p): 
    i=cv2.imread(p,-1).astype(np.float32); a=i[...,3:]/255; return np.dstack([(i[...,:3]/255)**2.2*a,a])   # 선형 밝기 · 알파 곱
_f=cv2.imread('fig.png',-1); _b=_f[...,0].astype(int)-_f[...,2]; _y,_x=np.mgrid[:_f.shape[0],:_f.shape[1]]; _q=((_b>8)&(_f[...,:3].min(2)>120)&((_x>222)&(_y<130)|(_y>380)&(_y<440))).astype(np.float32); _q=cv2.GaussianBlur(cv2.dilate(_q,np.ones((3,3))),(0,0),.8); _f[...,3]=(_f[...,3]*(1-.85*np.clip(_q,0,1))).astype(np.uint8); cv2.imwrite('fig2_%d.png'%os.getpid(),_f)
fig=rd('fig2_%d.png'%os.getpid()); logo=rd('logo.png'); nm=rd('nm.png'); sub=rd('sub.png')
# 불빛이 닿는 가장자리(뒤에서 비추는 테두리 빛)
a=fig[...,3]; inner=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),3.2); rim=np.clip(a-inner,0,1)*a
yy=np.linspace(0,1,fig.shape[0],dtype=np.float32)[:,None]
def fire(T):
    i=cv2.GaussianBlur(T,(0,0),.9); r=5.2*i**1.7; g=1.75*i**2.7; b=.42*i**4.4; return np.dstack([b,g,r])
def big(f,A,sig,zoom=1.0,dy=0):
    T=A[f][:352].astype(np.float32)/180; T[:, :10]=T[:,:10]; h=T.shape[0]
    M=np.float32([[3*zoom,0,W/2-320*3*zoom],[0,3.07*zoom,H-h*3.07*zoom+dy]]); up=cv2.warpAffine(T,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); up=np.maximum(up,0)
    return cv2.GaussianBlur(up,(0,0),sig) if sig else up
def place(L,cx,cy,s,blur=0):
    h,w=L.shape[:2]; M=np.float32([[s,0,cx-w*s/2],[0,s,cy-h*s/2]]); src=L
    if s<.6: src=cv2.GaussianBlur(L,(0,0),.5/s*.7)
    o=cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_CUBIC if s>1 else cv2.INTER_LINEAR); o=np.maximum(o,0); o[...,3]=np.minimum(o[...,3],1)
    return cv2.GaussianBlur(o,(0,0),blur) if blur>.3 else o
def over(c,L,op=1.0): return c*(1-L[...,3:]*op)+L[...,:3]*op
rng=np.random.default_rng(5); ne=300
E=dict(x=rng.uniform(-100,W+100,ne),t0=rng.uniform(-1.5,9.5,ne),v=rng.uniform(190,560,ne),r=rng.choice([1.3,1.8,2.4,3.4],ne,p=[.4,.32,.2,.08]),ph=rng.uniform(0,6.28,ne),am=rng.uniform(12,60,ne),life=rng.uniform(1.6,3.4,ne))
nb=150; BA=rng.uniform(0,6.28,nb); BV=rng.uniform(300,1300,nb); BR=rng.choice([1.4,2,3],nb); BL=rng.uniform(.5,1.35,nb)
HIT=5.55; LX,LY,LS=1300,318,.46
def streak(c,x,y,dx,dy,r,k):
    cv2.line(c,(int(x*8),int(y*8)),(int((x-dx)*8),int((y-dy)*8)),(.10*k,.75*k,3.6*k),max(1,int(round(r))),cv2.LINE_AA,3)
def frame(f):
    t=f/FPS
    fl=float(B[f][120:].mean())/60; flick=.85+.15*np.sin(t*21)+.10*np.sin(t*33.7+1)
    jx=jy=0.
    if t>HIT: q=np.exp(-(t-HIT)*9)*7; jx=q*np.sin((t-HIT)*62); jy=q*np.cos((t-HIT)*71)
    base=np.full((H,W,3),(.0070,.0062,.0056),np.float32)
    zb=1.03+.05*t/9.5
    Tb=big(f,B,2.6-1.0*ss(4.5,6,t),zb); fb=fire(np.minimum(Tb,1.25))*.62
    glow=cv2.resize(cv2.GaussianBlur(cv2.resize(fb,(240,135),interpolation=cv2.INTER_AREA),(0,0),13),(W,H),interpolation=cv2.INTER_LINEAR)
    c=base+fb+glow*.55
    # 오른쪽 글자 자리는 불길을 눌러 어둡게
    k=ss(4.6,5.5,t); 
    if k>0:
        X=np.arange(W,dtype=np.float32)[None,:]; Y=np.arange(H,dtype=np.float32)[:,None]
        c*= (1-k*.90*np.clip(1.25-((X-1300)/760)**4-((Y-420)/500)**4,0,1))[...,None]
    # 불티(뒤)
    em=np.zeros((H,W,3),np.float32); far=np.zeros((H//2,W//2,3),np.float32); amp=ss(.3,1.2,t)*(1-.45*ss(5.2,7,t))
    for i in range(ne):
        q=t-E['t0'][i]
        if 0<q<E['life'][i]:
            y=H+20-E['v'][i]*q; x=E['x'][i]+E['am'][i]*np.sin(q*2.3+E['ph'][i])+20*q; dx=E['am'][i]*2.3*np.cos(q*2.3+E['ph'][i])*.03; al=amp*np.sin(np.pi*q/E['life'][i])**.6*(.55+.45*np.sin(q*17+E['ph'][i]))
            if E['r'][i]>3 : cv2.circle(far,(int(x/2),int(y/2)),7,(.03*al,.22*al,1.0*al),-1,cv2.LINE_AA)
            else: streak(em,x,y,dx,-E['v'][i]*.03,E['r'][i],al)
    half=em.copy(); half[:, :]=em; c+=em*.55
    # 지휘관: 뒤에서 앞으로 -> 왼쪽 자리로
    if t>1.55:
        p=.35*ss(1.6,2.6,t)+.65*ss(2.0,3.9,t); s=.55+.86*p-.20*ss(4.35,5.5,t)+.035*ss(5.5,9.5,t); mv=ss(4.45,5.5,t); cx=960-440*mv; foot=880+165*p-48*ss(4.35,5.5,t); h=fig.shape[0]
        cy=foot-h*s/2; op=ss(1.55,2.1,t)
        lit=ss(2.35,3.7,t); L=place(fig,cx,cy,s,blur=2.2*(1-ss(1.7,2.9,t))+abs(np.sin(np.pi*np.clip((t-4.45)/1.05,0,1)))*1.2)
        Rm=place(np.dstack([np.zeros_like(rim)]*3+[rim]),cx,cy,s)[...,3]
        light=np.array([.62,.80,1.10],np.float32)*(.05+.95*lit)*(.93+.07*flick)
        Yf=np.clip((np.arange(H,dtype=np.float32)[:,None]-(cy-h*s/2))/(h*s),0,1)[...,None]
        warm=np.array([.02,.16,.62],np.float32)*(.25+.75*Yf)*(.35*lit+.12)*flick
        c=c*(1-op*.55*cv2.GaussianBlur(cv2.resize(L[...,3],(480,270)),(0,0),9).repeat(4,0).repeat(4,1)[...,None]*0+0) if False else c
        L2=L.copy(); L2[...,:3]=L[...,:3]*(light+warm)*1.12
        c=over(c,L2,op); c+=Rm[...,None]*np.array([.05,.55,2.6],np.float32)*ss(1.9,2.6,t)*flick*.95*np.clip(glow[...,2:3]/.55,.06,1.0)**1.3
    # 앞 불길
    Tf=big(f,F,1.2,1.10+.10*ss(1.5,4,t),20); ff=fire(np.minimum(Tf,1.2))*.80; al=np.clip(Tf*1.5-.12,0,.88)[...,None]; c=c*(1-al)+ff
    c+=em*.55+cv2.resize(cv2.GaussianBlur(far,(0,0),2.2),(W,H))*.7
    # 로고: 쿵
    if t>HIT-.30:
        q=np.clip((t-(HIT-.30))/.30,0,1); s=LS*(1+1.9*(1-q)**2.2) if t<HIT else LS*(1-.055*np.exp(-(t-HIT)*7)*np.cos((t-HIT)*20)); op=ss(0,.65,q)
        L=place(logo,LX,LY,s,blur=9*(1-q)**1.3); 
        if t>=HIT:
            g=np.exp(-(t-HIT)*2.6); X=np.arange(W,dtype=np.float32)[None,:]-LX; Y=np.arange(H,dtype=np.float32)[:,None]-LY; R=np.sqrt(X*X+Y*Y)
            c+=(np.exp(-np.maximum(R-205,0)/70)*(R>150))[...,None]*np.array([.02,.20,.95],np.float32)*g*.9
            rr=215+950*(1-np.exp(-(t-HIT)*3.0)); wv=np.exp(-((R-rr)/(5+16*(t-HIT)))**2)*np.exp(-(t-HIT)*3.6); c+=wv[...,None]*np.array([.12,.65,2.0],np.float32)*.42
            bu=np.zeros((H,W,3),np.float32)
            for i in range(nb):
                q2=t-HIT
                if q2<BL[i]:
                    d=205+BV[i]*(1-np.exp(-q2*2.6))/2.6; vv=BV[i]*np.exp(-q2*2.6)*.035; ca,sa=np.cos(BA[i]),np.sin(BA[i]); streak(bu,LX+ca*d,LY+sa*d+130*q2*q2,ca*vv,sa*vv,BR[i],(1-q2/BL[i])**1.2)
            c+=bu
        c=over(c,L,op)
    # 이름 · 줄 · 학교
    q=eo(HIT+.22,HIT+.95,t)
    if q>0:
        L=place(nm,LX,632+26*(1-q),.86,blur=7*(1-q)); X=np.arange(W,dtype=np.float32)[None,:]; wipe=np.clip((ss(HIT+.22,HIT+.85,t)*1100-(X-(LX-450)))/160,0,1)[...,None]; c=over(c,L*wipe)
    q=eo(HIT+.75,HIT+1.3,t)
    if q>0:
        l=int(75*q); m=np.zeros((H,W),np.float32); cv2.line(m,((LX-l)*8,740*8),((LX+l)*8,740*8),1.,6,cv2.LINE_AA,3); c=c*(1-m[...,None])+m[...,None]*np.array([(58/255)**2.2,(134/255)**2.2,(240/255)**2.2],np.float32)
    q=eo(HIT+1.0,HIT+1.7,t)
    if q>0: c=over(c,place(sub,LX,812+16*(1-q),1.0),q)
    # 번짐 + 톤 맞춤
    lo=cv2.resize(np.maximum(c-.75,0),(480,270),interpolation=cv2.INTER_AREA); bl=cv2.GaussianBlur(np.minimum(lo,3),(0,0),7)+.6*cv2.GaussianBlur(np.minimum(lo,3),(0,0),22)
    c+=cv2.resize(bl,(W,H))*.16
    if jx or jy: c=cv2.warpAffine(c,np.float32([[1,0,jx],[0,1,jy]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    c=np.maximum(c,0); hi=c>.72; c[hi]=.72+.28*(1-np.exp(-(c[hi]-.72)/.55)); 
    c=c**(1/2.2)*255+np.random.default_rng(f).normal(0,.9,(H,W,1)); return np.clip(c,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='t':
        L=[int(x) for x in sys.argv[2].split(',')]; k=int(sys.argv[3]); 
        for f in L[k::4]: cv2.imwrite(f'p{f:04d}.png',frame(f))
    else:
        k=int(sys.argv[2]); os.makedirs('fr',exist_ok=True)
        for f in range(k,N,4): cv2.imwrite(f'fr/f{f:04d}.png',frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
