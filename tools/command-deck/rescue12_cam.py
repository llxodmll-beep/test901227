# -*- coding: utf-8 -*-
"""12쪽 바탕 2판(2027-01-02 사용자 요청 「좀 더 영상효과를 낼 수 있을까」): 사람 · 배경을 층으로 나눠 카메라가 움직인다.
  처음 5초 = 가까이에서 연기가 걷히며 뒤로 빠진다 → 그 뒤 8초 되풀이(천천히 흐르는 카메라 · 앞을 스치는 연기 · 사람에게 닿는 불빛과 경광등).
  재료: r12/plate.png(사람 있는 그림) · r12/p2/out.png(사람 뺀 그림) · r12/m1/out.png(윤곽)      python rescue12_cam.py prep | still 번호… | <시작> <간격>  → r12/c/%04d.jpg (0~119 도입 · 120~311 되풀이)"""
import os,sys,math,cv2,numpy as np
os.environ['PLATE']='bg.png'; S='/tmp/claude-0/s/181949613437/scratchpad/r12/'; F=np.float32; W,H=1920,1080; C2=6.2832; HZ=428.; I0=120; CX=1400.
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
def rd(f): return cv2.resize(cv2.imread(S+f),(W,H),interpolation=cv2.INTER_LANCZOS4)
Y,X=np.mgrid[0:H,0:W].astype(F); M=cv2.resize(cv2.imread(S+'m1/out.png'),(W,H),interpolation=cv2.INTER_CUBIC).astype(int); b,g,r=M[...,0],M[...,1],M[...,2]
def al(m,k):
    m=cv2.morphologyEx(np.uint8(m)*255,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(k,k))); m=cv2.GaussianBlur(F(m),(0,0),1.5); return cv2.GaussianBlur(np.clip((m-138)/70,0,1),(0,0),.6)
AR=al((r>128)&(g<128),5); AG=al((g>128)&(r<128),7); AB=al((b>128)&(g<128)&(r<128),5); AW=al((b>128)&(g>128)&(r>128),5)
AB=np.clip(AB+cv2.dilate(AB,np.ones((9,9)))*np.clip(AG+AW,0,1),0,1)      # 앞사람 뒤로 조금 더 이어 둬서 어긋날 때 틈이 없게
wf=lambda y:(y-HZ)/452.
if sys.argv[1]=='prep':
    P=F(cv2.imread(S+'plate.png')); Q=F(rd('p2/out.png')); m=cv2.GaussianBlur(cv2.dilate(np.maximum.reduce([AR,AG,AB,AW]),np.ones((11,11))),(0,0),5); m=np.maximum(m,np.clip((700-Y)/45,0,1)); m=np.maximum(m,F(X>1560)*np.clip((760-Y)/40,0,1)); cv2.imwrite(S+'bg.png',np.uint8(P*(1-m[...,None])+Q*m[...,None])); sys.exit()
import rescue12_live as L
P=L.JP
# 깊이(가까울수록 1): 바닥은 눈높이 428 에서 멀어질수록 가깝고, 벽은 벽 밑 · 공장 안은 더 멀다
dm=np.zeros((H,W),np.uint8); cv2.fillPoly(dm,[np.int32([(1404,178),(1660,140),(1700,60),(1990,-60),(1990,700),(1404,700)])],255); sx=cv2.GaussianBlur(F(dm)/255,(0,0),16); base=626-62*sx; DB=cv2.GaussianBlur(np.maximum(wf(base),wf(Y)),(0,0),6)
LY=[(AB,np.full((H,W),wf(700),F),2.1,.0035,1.1),(AW,np.maximum(wf(694),wf(Y)),0,0,0),(AR,np.full((H,W),wf(846),F),0,.0032,0),(AG,np.full((H,W),wf(868),F),1.3,.0030,.5)]      # (윤곽, 깊이, 숨쉬기 박자, 크기, 빛 박자)
FOOT=[706,0,848,872]
def rim(a,dx): return np.clip(a-cv2.GaussianBlur(np.roll(a,-dx,1),(0,0),7),0,1)*a
RF=[rim(a,13) for a,*_ in LY]; RR=[rim(a,-11) for a,*_ in LY]
WARM=np.clip((P[...,2]-P[...,0]-25)/90,0,1)
# 앞을 스치는 연기: 이어 붙는 결
rs=np.random.RandomState(9); n=rs.standard_normal((1024,1024)); fy,fx=np.meshgrid(np.fft.fftfreq(1024),np.fft.fftfreq(1024),indexing='ij'); k=np.hypot(fx,fy*1.5); k[0,0]=1; SMK=np.real(np.fft.ifft2(np.fft.fft2(n)*np.where(k<.0015,0,k**-1.62))); SMK=F((SMK-SMK.mean())/SMK.std())
hx,hy=X[::3,::3],Y[::3,::3]
def sm(u,v,sc): return cv2.remap(SMK,F(np.mod((hx*.8+u)/sc*1024,1024)),F(np.mod((hy+v)/sc*1024,1024)),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def smoke(t,den):      # 되풀이: 8초에 결 하나(sc)만큼 흐른다
    a=sm(-2048*t/8,1024*t/8*0+40*math.sin(C2*t/8),2048.); c=sm(1400-1536*t/8,300,1536.); e=sm(300-1024*t/8,90,1024.)*.45; q=np.clip(.55*a+.45*c+e+.12*a*c,-2.2,2.6); lo=np.clip((hy-300)/600,0,1); sg=lambda z:1/(1+np.exp(-z)); base_=sg(2.2*q-2.4)*(.15+.22*lo); d=base_+den*sg(2.1*q+.1)*.93; return np.clip(cv2.resize(F(d),(W,H),interpolation=cv2.INTER_CUBIC),0,.95)*np.clip((X-640)/560,0,1)**1.4
glow=np.exp(-(((X-1850)/620)**2+((Y-330)/420)**2)); SC=F([26,27,31])+(glow**1.3)[...,None]*F([26,66,128])
def ease(p): return 1-(1-p)**3*(1+0*p)
def warp(IM,D,cam,br=0,foot=0):      # 카메라: 앞으로 d, 옆 tx, 위 ty
    d,tx,ty=cam; U,V=X.copy(),Y.copy()
    for _ in range(1 if np.ptp(D)<1e-4 else 4):
        w=cv2.remap(D,U,V,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) if np.ptp(D)>1e-4 else D; s=1/(1-d*w); U=F(CX+(X-tx*w*s-CX)/s); V=F(HZ+(Y-ty*w*s-HZ)/s)
    if br: V=F(foot-(foot-V)/(1+br)) 
    return lambda I,bd=cv2.BORDER_REPLICATE:cv2.remap(I,U,V,cv2.INTER_CUBIC if I.ndim==3 else cv2.INTER_LINEAR,borderMode=bd)
def frame(k):
    i=k-I0; t=i/24.
    if i<0: p=ease(k/I0); cam=(.33*(1-p),-58*(1-p),-18*(1-p)); den=.95*max(0,1-k/78.)**1.5
    else: p=1; u=(1-math.cos(C2*t/8))/2; cam=(.018*u,15*u,2*u); den=0
    fl=.55*math.sin(C2*2.25*t)+.35*math.sin(C2*3.625*t+1)+.3*math.sin(C2*.875*t+2); bc=(.5+.5*math.sin(C2*1.25*t))**2
    Z=warp(None,DB,cam)(F(L.frame(i)))
    for (a,D,ph,br,pf),ft,rf,rr in zip(LY,FOOT,RF,RR):
        f_=.5*math.sin(C2*2.25*t-pf)+.4*math.sin(C2*3.625*t+1-pf); C=P*(1+(.05*f_*WARM+rf*(.30+.55*f_))[...,None]*F([.45,.8,1.1]))+rf[...,None]*F([14,52,120])*(.55+.45*f_)+rr[...,None]*F([26,14,130])*.34*bc
        w=warp(None,D,cam,br*math.sin(C2*t/4+ph) if br else 0,ft); q=w(a,cv2.BORDER_CONSTANT if a is not AW else cv2.BORDER_REPLICATE)[...,None]; Z=Z*(1-q)+np.clip(w(C),0,255)*q
        if a is AW: ja,jc=L.jet(i); ja=w(ja)[...,None]; Z=Z*(1-ja)+w(jc)*ja
    d=smoke(t,den)[...,None]; Z=Z*(1-d)+SC*(1+.10*fl)*d
    Z=Z+glow[...,None]*F([5,17,34])*(.25*fl+(1.1*(1-p)))
    return np.uint8(np.clip(Z,0,255))
if __name__=='__main__':
    os.makedirs(S+'c',exist_ok=True); st=sys.argv[1]=='still'
    for k in ([int(v) for v in sys.argv[2:]] if st else range(int(sys.argv[1]),I0+192,int(sys.argv[2]))): cv2.imwrite(S+('cs_%03d.jpg'%k if st else 'c/%04d.jpg'%k),frame(k),[1,95])
