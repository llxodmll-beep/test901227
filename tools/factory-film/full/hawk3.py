# 공장 영상: 헬멧 앞 로고를 모두 레퍼런스 소방새매로. box = 예전 로고 자리(x,y,w,h)
import sys; sys.argv=['x']
exec(open('art.py').read())
from key import up
CT='../ct3/'; V=[]
def put(b,box,dy=0.,sw=1.2,sh=.92,tag='',hull=False,sr=None,ex=3,cs=0.):
    x,y,w,h=box; p=max(2,int(round(w*.10))); q=int(w*.5)+8; x0,y0,x1,y1=max(0,x-q),max(0,y-q),min(b.shape[1],x+w+q),min(b.shape[0],y+h+q); c=b[y0:y1,x0:x1].copy(); hs=cv2.cvtColor(np.clip(c,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); Hh,Sa,Va=hs[...,0],hs[...,1],hs[...,2]
    g=((Hh>=10)&(Hh<=26)&(Sa>80)&(Va>110)).astype(np.uint8); bx=np.zeros_like(g); bx[y-2-y0:y+h+3-y0,x-2-x0:x+w+ex-x0]=1; g=g*bx
    ys,xs=np.nonzero(g); lx,rx=xs.min()+x0,xs.max()+x0+1; e=max(2,w//9); ly=ys[xs<=xs.min()+e].mean()+y0; ry=ys[xs>=xs.max()-e].mean()+y0; low=ys>(ys.min()+.66*(ys.max()-ys.min())); cx=np.median(xs[low])+x0+.5; ty,by=ys.min()+y0,ys.max()+y0+1
    m=cv2.dilate(g,np.ones((2*p+1,)*2)); cv2.rectangle(m,(int(cx-h*.34-x0),int(ty-p-1-y0)),(int(cx+h*.34-x0),int(by+p-y0)),1,-1); gr=((c[...,1]>c[...,0]+60)&(c[...,1]>c[...,2]+60)).astype(np.uint8); m=m*(1-cv2.dilate(gr,np.ones((3,3))))
    st=((Hh>=26)&(Hh<=36)&(Sa>120)&(Va>110)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(st); keep=np.isin(l,[k for k in range(1,n) if s[k,4]>.12*w*h]); m[keep]=0       # 형광 띠는 지우지 않는다
    HU=np.ones(g.shape,np.uint8)
    if hull:      # 헬멧 윤곽(파란 면의 볼록한 둘레) 안에서만 지우고 그린다
        bl=((Hh>96)&(Hh<118)&(Sa>150)&(Va>95)).astype(np.uint8)|g; bl=cv2.morphologyEx(bl,cv2.MORPH_OPEN,np.ones((3,3))); bl[int(by+h*.45-y0):]=0; n,l,s,_=cv2.connectedComponentsWithStats(bl); k_=1+np.argmax(s[1:,4]); yy,xx=np.nonzero(l==k_); P_=cv2.convexHull(np.stack([xx,yy],1).astype(np.int32)); HU[:]=0; cv2.fillConvexPoly(HU,P_,1); m=m*HU
    ino=(m|(1-HU)).astype(np.uint8)
    f=cv2.inpaint(np.clip(c,0,255).astype(np.uint8),ino,4,cv2.INPAINT_TELEA).astype(F)
    hf=HU.astype(F)[...,None]; wb=np.maximum(cv2.blur(HU.astype(F),(3,3)),.1)[...,None]
    f=np.where(m[...,None]>0,f,c)
    for _ in range(250): f=np.where(m[...,None]>0,cv2.blur(f*hf,(3,3))/wb,c)
    b[y0:y1,x0:x1]=f
    cx0=cx; cx=cx+cs*w; lx+=cs*w*.3; aL,aR=(cx-lx)*sw,(rx-cx)*(sr or sw); tilt=float(np.clip((ry-ly)/(rx-lx),-.35,.35)); hg=h*sh; C0=np.array([cx,(ty+by)/2-hg/2+dy*h],F)
    Z=8; X0,X1,Y0,Y1=int(cx-aL-5),int(cx+aR+6),int(ty-h*.5-5),int(by+h*.5+5); X,Y=np.meshgrid(np.arange(X0*Z,X1*Z)/Z,np.arange(Y0*Z,Y1*Z)/Z); X=(X+.5/Z).astype(F); Y=(Y+.5/Z).astype(F); uu=X-C0[0]; v=(Y-C0[1]-tilt*uu)/hg; wn=np.where(uu<0,uu/aL,uu/aR); wn=np.where(abs(wn)<1,wn,wn)
    k=(aR-aL)/(aR+aL); a0=(aL+aR)/2; wq=uu/a0; wn=wq if abs(k)<.02 else (-1+np.sqrt(np.maximum(1+4*k*wq,1e-4)))/(2*k)
    sx=((wn*368+376)*3).astype(F); sy=((v*330+12)*3).astype(F); rc=cv2.remap(col.astype(F)*A[...,None],sx,sy,1); ra=cv2.remap(A,sx,sy,1); sz=(X1-X0,Y1-Y0); rc=cv2.resize(rc,sz,interpolation=3); ra=cv2.resize(ra,sz,interpolation=3); rc=np.maximum(rc,0); ra=np.clip(ra,0,1)[...,None]
    u=w/100; shd=cv2.GaussianBlur(cv2.warpAffine(ra[...,0],np.float32([[1,0,.8*u],[0,1,2*u]]),sz),(0,0),max(.6,1.7*u))[...,None]; R=b[Y0:Y1,X0:X1]; ng=1-((c[...,1]>c[...,0]+60)&(c[...,1]>c[...,2]+60)).astype(F); gg=np.ones(sz[::-1],F); 
    G=b[Y0:Y1,X0:X1]; gg=1-((G[...,1]>G[...,0]+60)&(G[...,1]>G[...,2]+60)).astype(F); ra=ra*gg[...,None]; rc=rc*gg[...,None]; shd=shd*gg[...,None]
    if hull: full=np.zeros(b.shape[:2],F); full[y0:y1,x0:x1]=cv2.GaussianBlur(HU.astype(F),(0,0),.6); z_=full[Y0:Y1,X0:X1][...,None]; ra=ra*z_; rc=rc*z_; shd=shd*z_
    b[Y0:Y1,X0:X1]=(R*(1-.5*shd))*(1-ra)+rc
    zc=b[max(0,int(ty-h*1.1)):int(by+h*.8),max(0,int(lx-w*.6)):int(rx+w*.6)]; z=cv2.resize(np.clip(zc,0,255).astype(np.uint8),(400,300),interpolation=3); cv2.putText(z,tag,(5,292),0,.5,(255,255,255),1); V.append(z)
K=1920/1664
OPT=dict(Q5=dict(hull=True,sr=.95,sw=1.1,cs=-.09),T6=dict(hull=True,sw=1.08),U7=dict(hull=True,sw=1.04,cs=.07),X8={})
for a,s,L in (('Q5','s5b',[(499,175,53,33)]),('T6','s6b',[(1268,108,76,42)]),('U7','s7c',[(915,120,46,25),(530,264,25,16)]),('X8','s8c',[(843,290,38,22)])):
    I=up(s+'/out.png').astype(F)
    for j,q in enumerate(L): put(I,tuple(int(round(v*K)) for v in q),tag=a,**(OPT[a] if j==0 else {}))
    cv2.imwrite(a+'.png',np.clip(I,0,255).round().astype(np.uint8))
def src(d,L):
    I=cv2.imread(CT+d+'/out.png')[...,:3].astype(F)
    for q in L: put(I,q,tag=d,**(dict(hull=True,sr=.9,sw=1.12,ex=7,cs=-.07) if d=='m5x' else {}))
    cv2.imwrite(CT+d+'/out.png',np.clip(I,0,255).round().astype(np.uint8))
src('v7a',[(556,263,25,15)])
src('m5x',[(237,27,21,12),(654,26,21,14),(1073,27,21,12),(1491,27,21,12),(237,495,21,14),(655,496,21,13),(1073,495,21,14),(1491,495,21,14)])
src('m7a',[(695,314,35,22),(1062,316,26,17),(1220,319,21,14),(498,328,33,20),(887,333,27,17),(310,346,34,20),(124,348,32,19)])
src('m7b',[(694,315,38,21),(1224,316,26,16),(1068,319,28,18),(499,334,32,18),(891,339,28,14),(312,349,34,19),(123,352,31,17)])
src('m7c',[(696,314,37,23),(1224,317,25,17),(1069,319,26,16),(501,332,31,17),(890,337,28,14),(312,348,33,18),(125,349,32,19)])
src('m7d',[(696,314,36,23),(1224,317,26,17),(1068,319,27,16),(499,331,33,18),(890,335,27,17),(311,348,33,17),(125,349,32,19)])
while len(V)%7: V.append(V[0]*0)
cv2.imwrite('hv.jpg',np.vstack([np.hstack(V[i:i+7]) for i in range(0,len(V),7)]),[1,90])
