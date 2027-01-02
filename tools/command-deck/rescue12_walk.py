# -*- coding: utf-8 -*-
"""12쪽 바탕 3판(2027-01-02 사용자 요청 「걸어 나오는 영상으로 … 모션 브리프 도움 … 코덱스 CLI 도 활용」): 두 조가 연기 낀 출입구에서 마당까지 걸어 나와 멈춘다.
  브리프 = 16:9 · 소리 없음 · 걸어 나오기 8초 + 되풀이 8초 · 카메라는 뒤로 빠지기 하나 · 피할 것: 미끄러지는 발, 뒷걸음, 겹쳐 비치는 몸, 흔들림 · 번쩍임.
  그림 = 코덱스(사람 없는 배경 · 윤곽 · 걸음 자세), 잇기 = rescue12_gait.py, 불 · 물 · 카메라 = rescue12_live.py · rescue12_cam.py
  python rescue12_walk.py prep | still 번호… | <시작> <간격>  → r12/w/%04d.jpg (0~191 걷기 · 192~383 되풀이)"""
import os,sys,math,cv2,numpy as np
A_=sys.argv[:]; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); R='/tmp/claude-0/s/181949613437/scratchpad/'; S=R+'r12/'; F=np.float32; N0=192
if A_[1]=='prep':      # 앞 조가 지나는 바닥은 발자국 물 튐 · 그림자가 없는 바닥으로
    b=F(cv2.imread(S+'bg.png')); q=F(cv2.resize(cv2.imread(S+'p2/out.png'),(1920,1080),interpolation=cv2.INTER_LANCZOS4)); X=np.arange(1920)[None,:,None]; k=F(np.clip((X-1215)/40,0,1)); cv2.imwrite(S+'bg3.png',np.uint8(b*(1-k)+q*k)); sys.exit()
src=open(HERE+'/rescue12_cam.py',encoding='utf8').read().split("def frame(k):")[0].replace("'bg.png'; S=","'bg3.png'; S="); sys.argv=['x','still']; exec(src)
Dp=lambda y:1615*1.55/(y-HZ); YG=lambda z:HZ+1615*1.55/z
class Pair:
    """sc: 그림 1픽셀(512폭)이 마지막 자리에서 차지하는 크기, hx: 그림 속 가운데, g0→g1 바닥 줄, x0→x1 가운데, t0~t1 걷는 때(초), sh: 보폭 두 걸음 길이(m)"""
    def __init__(s,f,sc,hx,g0,g1,x0,x1,t0,t1,cyc,pf,ep): D=np.load(R+'wk/'+f); s.Q,s.E,s.G=D['Q'],D['E'],float(D['G']); s.sc,s.hx,s.g1,s.pf=sc,hx,g1,pf; s.z0,s.z1=Dp(g0),Dp(g1); s.u0,s.u1=(x0-CX)*s.z0,(x1-CX)*s.z1; s.t0,s.t1,s.c=t0,t1,cyc; s.ln=math.hypot(s.z0-s.z1,(s.u0-s.u1)/1615); n=round(s.ln/cyc-ep); s.c=s.ln/(n+ep)      # 끝날 때의 자세(ep)를 정해 둔다: 앞 조 = 발을 막 디딘 1/8, 뒤 조 = 한 발로 선 2/8
    def at(s,t):
        T=s.t1-s.t0; x=min(max(t-s.t0,0),T); a=.9; v=1/(T-a/2); d=v*x if x<T-a else 1-v*(T-x)**2/(2*a); z=s.z0+(s.z1-s.z0)*d; u=s.u0+(s.u1-s.u0)*d; ph=d*s.ln/s.c; e=max(0,t-s.t1); j=min(len(s.E)-1,int(e*24/2)); im=s.E[j] if t>=s.t1 else s.Q[int(round(ph*48))%48]
        amp=1-min(1,max(0,t-s.t1+.5)/.7); p=ph%1; dip=amp*(.5+.5*math.cos(4*math.pi*p))*11.5; sw=-amp*4.5*math.cos(2*math.pi*(p-.25)); return z,CX+u/z,im,ph,dip,sw,e
P1=Pair('F.npz',1/1.1825,249,664,926,1496,1214+249/1.1825,-.35,6.9,1.12,.5,.125)      # 앞 조
P2=Pair('B.npz',.4714,250,596,694,1534,1572,-.2,7.5,1.08,1.1,.25)      # 뒤 조
drop=np.random.RandomState(4); DR=[(drop.uniform(-1,1),drop.uniform(.5,1.5),drop.uniform(.6,1.5)) for _ in range(20)]
def put(Z,p,t,cam,fl,f_,bc):
    z,x,im,ph,dip,sw,e=p.at(t); d,tx,ty=cam; y=YG(z); w=wf(y); cs=1/(1-d*w); k=p.sc*p.z1/z*cs; X0=CX+(x-tx*w*cs-CX)*cs; Y0=HZ+(y-ty*w*cs-HZ)*cs; br=.0028*math.sin(C2*t/4+p.pf)*min(1,e/1.5)
    I=F(im); lv=1.
    while k*lv<.5: I=cv2.pyrDown(I); lv*=2
    while k*lv>1.35: break
    K=k*lv; M=np.float64([[K,0,X0-(p.hx-sw)/lv*K],[0,K*(1+br),Y0-(p.G-dip)/lv*K*(1+br)]])
    h_,w_=I.shape[:2]; x0,y0=int(max(0,M[0,2]-4)),int(max(0,M[1,2]-4)); x1,y1=int(min(W,M[0,2]+w_*K+6)),int(min(H,Y0+h_*K*.62)); M0=M.copy(); M0[0,2]-=x0; M0[1,2]-=y0; sz=(x1-x0,y1-y0); J=np.clip(cv2.warpAffine(I,M0,sz,flags=cv2.INTER_CUBIC),0,255); a=J[...,3:]/255; c=J[...,:3]; b=Z[y0:y1,x0:x1]; yy=np.arange(y0,y1)[:,None]; xx=np.arange(x0,x1)[None]
    # 젖은 바닥: 그림자와 거꾸로 비친 모습
    R_=M0.copy(); R_[1,1]*=-.62; R_[1,2]=(Y0-y0)+(Y0-y0-M0[1,2])*.62; q=cv2.warpAffine(I,R_,sz,flags=1); rip=F(2.2*K*np.sin(yy*.55/K+t*C2*.875)+1.6*K*np.sin(yy*.23/K-t*C2*.625)); gx,gy=np.meshgrid(np.arange(sz[0],dtype=F),np.arange(sz[1],dtype=F)); q=cv2.GaussianBlur(cv2.remap(q,gx+np.broadcast_to(rip,(sz[1],sz[0])).astype(F),gy,1),(0,0),max(.8,1.6*K),sigmaY=max(1,4.5*K)); fd=np.clip(1-(yy-Y0)/(330*k),0,1)*(yy>=Y0-14*k); qa=q[...,3:]/255*fd[...,None]; b[:]=b*(1-.62*qa)+q[...,:3]*fd[...,None]*.30
    sh=np.exp(-(((xx-X0)/(112*k))**2+((yy-Y0+4*k)/(17*k))**2)*1.1); b*=(1-.62*sh)[...,None]
    al=a[...,0]; rf=rim(al,max(3,int(13*K))); rr=rim(al,-max(3,int(11*K))); wm=np.clip((c[...,2]-c[...,0]-25)/90,0,1); far=min(1,max(0,(z-p.z1)/(p.z0-p.z1)))
    C=c*(1+(.05*f_*wm)[...,None]*F([.45,.8,1.1]))+rf[...,None]*F([14,52,120])*(.5+.35*f_)*al[...,None]+rr[...,None]*F([26,14,130])*.3*bc*al[...,None]; C=C*(1-.38*far)+a*F([20,46,92])*.30*far; b[:]=b*(1-a)+np.clip(C,0,255*1.0)*1.0
    if e<=0:      # 발 디딜 때 튀는 물
        for st in (0,.5):
            dt=((ph-st)%1)*p.c*(p.t1-p.t0)/p.ln; 
            if dt<.34 and ph>.3:
                for ix,iy,sz_ in DR:
                    px=X0+(-50 if st==0 else 20)*k+(70*k if ix>0 else 0)+ix*(10+120*dt)*k; py=Y0+22*k-(200*iy*dt-620*dt*dt)*k
                    if 3<px<W-4 and 3<py<H-4: u,v=int(px),int(py); g=np.exp(-((X[v-3:v+4,u-3:u+4]-px)**2+(Y[v-3:v+4,u-3:u+4]-py)**2)/(2*(.55+.8*sz_*k)**2))[...,None]; Z[v-3:v+4,u-3:u+4]+=g*F([120,140,165])*(.5*(1-dt/.34))
def frame(k):
    i=k-N0; t=i/24.; tw=k/24.
    if i<0: p=1-(1-k/N0)**2.4; cam=(.30*(1-p),-50*(1-p),-16*(1-p)); den=.98*max(0,1-k/118.)**1.25
    else: p=1; u=(1-math.cos(C2*t/8))/2; cam=(.018*u,15*u,2*u); den=0
    fl=.55*math.sin(C2*2.25*t)+.35*math.sin(C2*3.625*t+1)+.3*math.sin(C2*.875*t+2); bc=(.5+.5*math.sin(C2*1.25*t))**2; fz=lambda pf:.5*math.sin(C2*2.25*t-pf)+.4*math.sin(C2*3.625*t+1-pf)
    Z=F(warp(None,DB,cam)(F(L.frame(i)))); put(Z,P2,tw,cam,fl,fz(1.1),bc)
    for (a,D,ph,br,pf),ft,rf,rr in list(zip(LY,FOOT,RF,RR))[1:3]:
        f_=fz(pf); C=P*(1+(.05*f_*WARM+rf*(.30+.55*f_))[...,None]*F([.45,.8,1.1]))+rf[...,None]*F([14,52,120])*(.55+.45*f_)+rr[...,None]*F([26,14,130])*.34*bc
        w=warp(None,D,cam,br*math.sin(C2*t/4+ph) if br else 0,ft); q=w(a,cv2.BORDER_CONSTANT if a is not AW else cv2.BORDER_REPLICATE)[...,None]; Z=Z*(1-q)+np.clip(w(C),0,255)*q
        if a is AW: ja,jc=L.jet(i); ja=w(ja)[...,None]; Z=Z*(1-ja)+w(jc)*ja
    Z=F(Z); put(Z,P1,tw,cam,fl,fz(.5),bc)
    d=smoke(t,den)[...,None]; Z=Z*(1-d)+SC*(1+.10*fl)*d; Z=Z+glow[...,None]*F([5,17,34])*(.25*fl+(1.1*(1-p)))
    return np.uint8(np.clip(Z,0,255))
if __name__=='__main__':
    os.makedirs(S+'w',exist_ok=True); st=A_[1]=='still'
    for k in ([int(v) for v in A_[2:]] if st else range(int(A_[1]),N0+192,int(A_[2]))): cv2.imwrite(S+('ws_%03d.jpg'%k if st else 'w/%04d.jpg'%k),frame(k),[1,95])
