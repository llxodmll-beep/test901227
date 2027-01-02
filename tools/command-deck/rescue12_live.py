# -*- coding: utf-8 -*-
"""12쪽(합격 조건) 바탕 「출입구로 나오는 구조」를 움직이게: 불 · 연기 · 물줄기 · 불티 · 젖은 바닥의 빛 · 경광등 반사. 사람 · 건물은 멈춰 있다. 8초 · 192장 되풀이(모든 주기 = 8초의 약수).
  python rescue12_live.py mask | still 번호… | <시작> <간격>   → r12/o/%04d.jpg"""
import sys,os,math,cv2,numpy as np
cv2.setNumThreads(1); S='/tmp/claude-0/s/181949613437/scratchpad/r12/'; F=np.float32; W,H,N,FPS=1920,1080,192,24; C2=6.2832
PL=os.environ.get('PLATE','plate.png'); NW=F(cv2.imread(S+PL)); JP=F(cv2.imread(S+'plate.png')); LAY=PL!='plate.png'      # LAY = 사람을 뺀 배경(rescue12_cam.py 가 쓴다)
Y,X=np.mgrid[0:H,0:W].astype(F); B,G,R=NW[...,0],NW[...,1],NW[...,2]
def pg(P,bl): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(P)],255,cv2.LINE_AA); return cv2.GaussianBlur(F(m)/255,(0,0),bl)
# 움직이는 곳: 문 안쪽과 지붕 위 불(사람 · 벽 · 지붕은 뺀다)
SMP=[(1700,-30),(1695,50),(1680,110),(1672,160),(1680,210),(1672,270),(1710,320),(1950,330),(1950,-30)]
FP=[(1650,395),(1665,330),(1720,300),(1790,255),(1830,190),(1850,140),(1880,90),(1950,70),(1950,400),(1860,455),(1835,455),(1815,452),(1790,447),(1760,449),(1735,462),(1712,458),(1680,452),(1660,430)]
SM=pg(SMP,16); hot=np.clip((R-B-95)/70,0,1)*np.clip((R-150)/60,0,1); HM=np.clip(cv2.GaussianBlur(cv2.dilate(hot,np.ones((7,7))),(0,0),5)*1.5,0,1)*pg(FP,5)
HM*=1-pg([(1630,402),(1700,388),(1780,376),(1800,346),(1850,332),(1858,296),(1878,290),(1882,205),(1900,195),(1905,110),(1960,110),(1960,480),(1630,480)],4)      # 선반이 빽빽한 아래쪽은 빛만 일렁인다
SM=SM*(1-HM)*(1-pg([(1845,262),(1960,262),(1960,480),(1700,480),(1700,392)],4))
# 불 속 철골 · 선반: 가늘고 어두운 것은 멈춰 둔다(불꽃과 함께 흔들리지 않게)
LU=NW.max(2)*.5+G*.5; RZ=pg([(1660,470),(1660,395),(1700,375),(1745,345),(1800,318),(1808,285),(1845,278),(1852,215),(1885,208),(1885,60),(1950,60),(1950,470)],2)
BH=np.maximum.reduce([cv2.morphologyEx(LU,cv2.MORPH_CLOSE,np.ones(k,np.uint8)) for k in ((1,25),(25,1))])-LU; RK=np.clip((BH-34)/40,0,1)*np.clip((175-LU)/40,0,1)*RZ; RK=cv2.GaussianBlur(cv2.morphologyEx(RK,cv2.MORPH_CLOSE,np.ones((5,5))),(0,0),.8); RW=cv2.dilate(RK,np.ones((5,5)))
# 물줄기
a,b,c=(np.array(p,float) for p in ((1838,520),(1882,474),(1945,424))); JM=np.zeros((H,W),F); JU=np.zeros((H,W),F); L=0; pr=a
for t in np.linspace(0,1,120):
    p=(1-t)**2*a+2*t*(1-t)*b+t*t*c; L+=np.hypot(*(p-pr)); pr=p; r=5+36*t; D=np.hypot(X-p[0],Y-p[1]) if 0 else None; x0,x1,y0,y1=int(p[0]-r-2),min(W,int(p[0]+r+3)),int(p[1]-r-2),int(p[1]+r+3)
    if x0>=W: break
    D=np.hypot(X[y0:y1,x0:x1]-p[0],Y[y0:y1,x0:x1]-p[1]); k=np.clip(1.25-D/r,0,1); q=k>JM[y0:y1,x0:x1]; JU[y0:y1,x0:x1][q]=L; JM[y0:y1,x0:x1]=np.maximum(JM[y0:y1,x0:x1],k)
w=cv2.GaussianBlur(F(JM>0),(0,0),3)+1e-4; JU=cv2.GaussianBlur(JU*(JM>0),(0,0),3)/w; JA=cv2.GaussianBlur(np.clip((JP.min(2)-85)/90,0,1)*np.clip(JM*1.6,0,1),(0,0),.6); jx=np.clip(cv2.GaussianBlur(cv2.dilate(JA,np.ones((5,5))),(0,0),1.5)*2,0,1); HM*=1-jx; SM*=1-jx
# 바닥: 불빛 줄기(주황)와 경광등(빨강)
FR=np.clip((Y-668)/30,0,1)*(X>1560); FL=np.clip((R-B-45)/80,0,1)*np.clip((Y-650)/40,0,1); RED=FL*np.clip((R-G*1.9-20)/40,0,1)*pg([(1240,640),(1345,640),(1345,1090),(1235,1090)],8); FL=FL*(1-np.clip(RED*3,0,1))*pg([(1590,680),(1780,690),(1800,800),(1930,870),(1950,1090),(1440,1090),(1480,950),(1560,900)],12)
rs=np.random.RandomState(3)
def tile(s,k=5):
    n=np.zeros((512,512),F); y,x=np.mgrid[0:512,0:512]/512.
    for o in range(k):
        f=s*2**o
        for _ in range(7): p,q=rs.randint(-f,f+1,2); n+=F(np.sin(C2*(p*x+q*y+rs.rand()))/1.7**o)
    return F(n/n.std())
T1,T2,T3=tile(3),tile(3),tile(9,3); smp=lambda T,u,v,sc:cv2.remap(T,F(np.mod(u/sc,1)*511),F(np.mod(v/sc,1)*511),cv2.INTER_LINEAR)
def warm(I,m): return I*np.dstack([np.where(m<1,m**2.2,m),np.where(m<1,m**1.5,m),m])
def red(I): q=I[...,2]/255; I[...,1]=np.minimum(I[...,1],I[...,2]*(.30+.60*q**2)); I[...,0]=np.minimum(I[...,0],np.maximum(I[...,1]*.8,20*q)); return I
Q=3; X0,h_=1560,480; A=np.s_[:h_,X0:]; yq,xq=np.mgrid[0:h_//Q,0:(W-X0)//Q].astype(F); yq*=Q; xq=xq*Q+X0
S0=NW.copy(); 
def eddy(t,L):
    u=v=0
    for T,sc,am,vs in L: p=smp(T,xq,yq+vs*t,sc); gx=cv2.Sobel(p,-1,1,0,ksize=3)/8; gy=cv2.Sobel(p,-1,0,1,ksize=3)/8; k=am*sc/Q*.055; u=u+gy*k; v=v-gx*k
    return u,v
# 벽 · 지붕 · 사람이 불 쪽으로 끌려 들어오지 않게: 읽는 그림은 움직이는 자리 밖을 둘레 불 · 연기 색으로 채워 둔다
def spread(m,ex=0):
    k=F((m>.4)&(ex<.25) if np.ndim(ex) else m>.4); o=NW*k[...,None]; d=k.copy(); out=NW.copy(); al=k.copy()
    for s in (3,6,12,24,60): n=cv2.GaussianBlur(o,(0,0),s); e=cv2.GaussianBlur(d,(0,0),s); f=n/np.maximum(e,1e-3)[...,None]; j=(al<.5)&(e>.02); out[j]=f[j]; al[j]=1
    return out
SF,SS=spread(HM,RW),spread(SM); md=F(cv2.medianBlur(np.uint8(SS),9)); k=np.clip((SS.max(2)-md.max(2)-10)/14,0,1); k=cv2.GaussianBlur(cv2.dilate(k,np.ones((5,5))),(0,0),1.2)[...,None]; SS=SS*(1-k)+md*k      # 그림에 박힌 불티는 지운다(움직이는 불티를 따로 그린다)
def flow(SR,t,T,vel,n):
    o=0; XS,YS=X[A],Y[A]
    for k in (0,.5):
        tk=T*(math.floor(t/T-k+.5)+k); w=max(0,1-2*abs(t-tk)/T); w=w*w*(3-2*w)
        if w<.004: continue
        mx,my=xq.copy(),yq.copy(); dt=(tk-t)/n
        for j in range(n): u,v=vel(t+dt*(j+.5)); g=lambda q:cv2.remap(F(q),(mx-X0)/Q,my/Q,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); mx=F(mx+g(u)*dt); my=F(my+g(v)*dt)
        up=lambda q:cv2.resize(q,(W-X0,h_),interpolation=cv2.INTER_LINEAR); o=o+cv2.remap(SR,np.minimum(XS+up(mx-xq),W-1),YS+up(my-yq),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)*w
    return np.clip(o,0,255)
hq=np.clip((400-yq)/220,0,1); LF=[(T1,120.,24,120),(T2,60.,7,120)]; LS=[(T2,240.,6,30.),(T1,120.,2.4,15.)]
def vf(t): u,v=eddy(t,LF); return 20+u,-95*(.5+.7*hq)+v
def vs_(t): u,v=eddy(t,LS); return 15+u,-15+v
re_=np.random.RandomState(12); EM=[(re_.uniform(1640,1915),re_.uniform(150,420),re_.uniform(1,2.6),re_.rand(),(2.,8/3.,4.)[re_.randint(3)],re_.uniform(110,300),re_.uniform(.8,1.5)) for _ in range(46)]
yy,xx=np.mgrid[-1:1:64j,-1:1:64j]; PF=F(np.clip(1.15-np.hypot(xx,yy)*1.15+cv2.resize(rs.standard_normal((7,7)).astype(F),(64,64),interpolation=cv2.INTER_CUBIC)*.35*np.clip(1-np.hypot(xx,yy),0,1),0,1)**1.2*np.clip((1-np.hypot(xx,yy))*4,0,1))
EMK=1-pg([(1530,345),(1620,345),(1640,470),(1740,440),(1860,440),(1875,720),(1500,720)],3)      # 불티는 사람 앞을 지나지 않는다
# 공장 안 밝기(등 뒤의 일렁임): 문 안쪽만
IN=pg([(1410,170),(1600,140),(1700,120),(1700,330),(1850,330),(1930,320),(1930,400),(1840,400),(1800,445),(1640,430),(1540,350),(1440,330),(1410,310)],10)
def jet(i):
    t=i/FPS; s1=smp(T3,JU-330*t,Y*1.6+X*.4,110.); s2=smp(T1,JU-270*t,Y*2.2,90.); return np.clip(JA*(.9+.12*s1+.08*s2),0,1)*.9,np.clip(JP+10+17*np.clip(s1,-2,2)[...,None],0,255)
def frame(i):
    t=i/FPS; Z=NW.copy(); fl=1+.06*smp(T2,X[A],Y[A]+240*t,480.)+.05*math.sin(C2*2.25*t)+.04*math.sin(C2*3.625*t+1)
    sm=flow(SS,t,4.,vs_,10); sm=sm*(1+np.clip((sm[...,2:]-sm[...,:1]-8)/40,0,1)*.8*(fl[...,None]-1)); a=SM[A][...,None]; Z[A]=Z[A]*(1-a)+sm*a
    RKA=RK[A][...,None]; f=np.minimum(red(warm(flow(SF,t,.8,vf,8),np.clip(fl,.9,1.15))),255); a=HM[A][...,None]*(1-RKA*.96); Z[A]=Z[A]*(1-a)+f*a
    Z=warm(Z,1+IN*(.05*math.sin(C2*2.25*t)+.035*math.sin(C2*3.625*t+1)))
    rip=F(1.6*smp(T1,X*.5,Y-37.5*t,150.)+.8*smp(T2,X,Y*2-56.25*t,90.)); m=np.clip(FL+RED,0,1); M_=cv2.remap(NW,F(X+rip),Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); k=m[...,None]; Zf=Z*(1-k)+M_*k; bc=.5+.5*math.sin(C2*1.25*t); Zf=warm(Zf,1+FL*(.12*smp(T1,X,Y*.6-75*t,150.)+.06*math.sin(C2*2.25*t))); Z=Zf*(1+RED*(.34*bc**2-.2))[...,None]
    for x_,y_,hz,ph,L_,hh,sz in EM:
        p=(t/L_+ph)%1; ex=x_+70*p+10*math.sin(C2*(round(hz)*p+ph)); ey=y_-hh*p**.85; a=min(1,p*8)*(1-p)**.7; u,v=int(ex),int(ey)
        if not(8<u<W-9 and 8<v<H-9): continue
        q=np.s_[v-7:v+8,u-7:u+8]; Z[q]+=(np.exp(-((X[q]-ex)**2+((Y[q]-ey)*.75)**2)/(2*sz*sz))*a*(1 if LAY else EMK[q]))[...,None]*F([50,140,255])
    if not LAY: a,c=jet(i); Z=Z*(1-a[...,None])+c*a[...,None]
    return np.uint8(np.clip(Z,0,255))
if __name__=='__main__':
    if sys.argv[1]=='mask': cv2.imwrite(S+'mask.jpg',np.uint8(np.clip(NW*.45+np.dstack([SM*200+RED*200,JA*255+FL*120,HM*200*(1-RK)+RED*200]),0,255))[:,960:])
    else:
        st=sys.argv[1]=='still'; os.makedirs(S+'o',exist_ok=True)
        for i in ([int(v) for v in sys.argv[2:]] if st else range(int(sys.argv[1]),N,int(sys.argv[2]))): cv2.imwrite(S+('st_%03d.jpg'%i if st else 'o/%04d.jpg'%i),frame(i),[1,95 if st else 97])
