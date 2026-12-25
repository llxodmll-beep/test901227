# 지휘관 그림 한 장을 움직이는 뼈대 2판. 팔다리는 조각이 아니라 휘는 띠로 그려 이음새가 없다. (그림 좌표 500x1200)
import numpy as np,cv2
F32=np.float32
def _load():
    i=cv2.imread('src.png',-1); a=i[...,3]; cl=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); hole=((cl>200)&(a<235)).astype(np.uint8); i[...,:3]=cv2.inpaint(i[...,:3],cv2.dilate(hole,np.ones((3,3),np.uint8)),3,cv2.INPAINT_TELEA); a=cl
    s=cv2.resize(i[...,:3],(500,1200),interpolation=cv2.INTER_LANCZOS4).astype(F32); s=np.clip(s*1.4-cv2.GaussianBlur(s,(0,0),2.2)*.4,0,255)
    a=cv2.resize(a,(500,1200),interpolation=cv2.INTER_CUBIC).astype(F32)/255; a=np.clip((cv2.GaussianBlur(a,(0,0),2.6)-.74)/.24,0,1)
    inner=cv2.erode((a>.98).astype(np.uint8),np.ones((7,7),np.uint8)); _,lab=cv2.distanceTransformWithLabels(1-inner,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.nonzero(inner); lut=np.zeros((lab.max()+1,2),int); lut[lab[ys,xs]]=np.c_[ys,xs]; q=lut[lab]; s=np.where((inner>0)[...,None],s,s[q[...,0],q[...,1]]).astype(F32)
    for (x,y,r) in((165,1142,26),(408,1108,26)):      # 장화 코의 검은 점 지우기
        w=s[y-r:y+r,x-r:x+r]; m=cv2.medianBlur(np.clip(w,0,255).astype(np.uint8),31).astype(F32); yy,xx=np.mgrid[-r:r,-r:r]; k=np.clip(1.3-np.hypot(xx,yy)/r,0,1)[...,None]; s[y-r:y+r,x-r:x+r]=w*(1-k)+m*k
    return s,a
S,A=_load()
def pm(*p,soft=1.2):
    m=np.zeros((1200,500),np.uint8); cv2.fillPoly(m,[np.int32(p)],255,cv2.LINE_AA); return cv2.GaussianBlur(m.astype(F32)/255,(0,0),soft)
RARM=[(8,380),(30,340),(72,280),(118,262),(143,300),(158,375),(140,455),(119,505),(117,625),(137,672),(138,700),(116,732),(92,740),(58,722),(0,640)]
FARM=[(337,232),(343,186),(356,176),(378,172),(388,100),(425,100),(425,200),(445,300),(500,370),(500,425),(465,456),(425,452),(400,428),(388,404),(384,350),(372,322),(338,294)]
mR,mF=pm(*RARM),pm(*FARM); HEM=[(0,0),(500,0),(500,560),(402,590),(400,655),(340,675),(287,690),(200,675),(112,652),(108,560),(0,560)]; mT=pm(*HEM)*(1-mR)*(1-mF)
for q in([(110,512),(128,512),(129,536),(110,540)],[(384,398),(440,398),(440,464),(410,464),(401,449),(388,437)],[(334,170),(356,170),(356,262),(334,262)],[(384,480),(391,486),(420,490),(420,520),(384,520)]): mT=mT*(1-pm(*q,soft=.9))      # 원본에 남은 흰 조각
w_=S[750:792,234:256]; k_=cv2.GaussianBlur(((w_.min(2)>75)&(w_.max(2)-w_.min(2)<70)).astype(F32),(0,0),1.6)[...,None]; w_[:]=w_*(1-np.minimum(k_*2.2,1))+F32([38,66,98])*np.minimum(k_*2.2,1)
for q in([(380,890),(420,890),(420,1062),(384,1062)],): A=A*(1-pm(*q,soft=1))
def tex(m,rgb,al): a=np.clip(al*m,0,1); return np.dstack([(rgb/255)**2.2*a[...,None],a]).astype(F32)
# 바지: 손과 웃옷에 가렸던 자리를 바지 천으로 메움(아래쪽 천을 위로 이어 붙임)
s2=S.copy(); a2=A.copy(); tan=S[715:790,175:235]; h_,w_=tan.shape[:2]
fill=np.zeros((160,500,3),F32); base=tan.mean((0,1)); lowf=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(160,500)).astype(F32),(0,0),9); lowf/=lowf.std(); fill[:]=base; fill*=(1+.055*lowf)[...,None]
hz=pm((70,600),(152,600),(152,745),(70,752),soft=4)[600:760]; top=pm((70,600),(420,600),(420,695),(290,712),(70,700),soft=5)[600:760]; k=np.maximum(hz,top)[...,None]; shade=(1-.30*np.clip(np.abs(np.arange(500)-165)/85,0,1)**2)[None,:,None]; shade2=(1-.30*np.clip(np.abs(np.arange(500)-325)/80,0,1)**2)[None,:,None]; shd=np.where((np.arange(500)<245)[None,:,None],shade,shade2)
s2[600:760]=s2[600:760]*(1-k)+fill*shd*k; a2[600:712,92:404]=1
LEGR=pm((135,612),(222,612),(236,680),(234,750),(228,800),(222,860),(224,925),(226,1000),(200,1075),(200,1102),(64,1102),(72,1000),(66,900),(86,800),(94,720),(108,665))
LEGL=pm((236,612),(368,612),(392,660),(403,715),(402,800),(398,900),(400,1000),(398,1058),(268,1074),(244,1000),(252,890),(258,830),(240,760))
T=dict(torso=tex(mT,S,A),rarm=tex(mR,S,A),lF=tex(mF,S,A),rleg=tex(LEGR,s2,a2),lleg=tex(LEGL,s2,a2),rB=tex(pm((60,1062),(215,1062),(215,1200),(60,1200)),S,A),lB=tex(pm((255,1030),(450,1030),(450,1165),(255,1165)),S,A))
T['lU']=tex(mR*pm((0,240),(200,240),(200,500),(0,500),soft=6),S,A)[:, ::-1].copy()
J=dict(rSh=(100,305),rEl=(68,505),rWr=(88,625),lSh=(376,300),lEl=(440,425),lWr=(395,300),rHip=(165,690),rKn=(165,865),rAn=(135,1078),lHip=(325,685),lKn=(340,852),lAn=(330,1048),pel=(250,690)); J={k:F32(v) for k,v in J.items()}
MIP={}
def mip(n,s):
    k=1 if s>.8 else .7 if s>.55 else .45
    if (n,k) not in MIP: MIP[n,k]=T[n] if k==1 else cv2.GaussianBlur(T[n],(0,0),.45/k)
    return MIP[n,k]
def rot(d): r=np.deg2rad(d); return F32([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]])
def blend(out,q,x0,y0):
    h,w=q.shape[:2]; X0,Y0,X1,Y1=max(x0,0),max(y0,0),min(x0+w,out.shape[1]),min(y0+h,out.shape[0])
    if X1<=X0 or Y1<=Y0: return
    q=q[Y0-y0:Y1-y0,X0-x0:X1-x0]; o=out[Y0:Y1,X0:X1]; o*=1-q[...,3:]; o+=q
def aff(out,n,M,t,s):      # 단단한 조각
    P=T[n]; ys,xs=np.nonzero(P[...,3]>.01) if n not in BB else (None,None)
    if ys is not None: BB[n]=(xs.min()-2,ys.min()-2,xs.max()+3,ys.max()+3)
    x0,y0,x1,y1=BB[n]; c=(M@F32([[x0,x1,x0,x1],[y0,y0,y1,y1]])).T+t; X0,Y0=np.floor(c.min(0)).astype(int)-1; X1,Y1=np.ceil(c.max(0)).astype(int)+2
    if X1-X0>2500 or Y1-Y0>2500: return
    q=cv2.warpAffine(mip(n,s),F32(np.c_[M,t-F32([X0,Y0])]),(int(X1-X0),int(Y1-Y0)),flags=cv2.INTER_CUBIC); q=np.maximum(q,0); q[...,3]=np.minimum(q[...,3],1); blend(out,q,int(X0),int(Y0))
BB={}
def curve(P,L,n0,n1,soft):      # 꺾인 선을 부드럽게 휜 선으로. P=점들, L=각 마디의 원래 길이
    pass
def ribbon(out,n,src,dst,w,s,pre,post,half,soft=34,keep=0):
    """src/dst = 관절 3점(위·가운데·끝). 원래 그림의 띠를 새 관절선에 맞춰 휘어 그린다. keep=무릎 둘레에서 줄이지 않을 길이"""
    a,b,c=src; L1,L2=np.hypot(*(b-a)),np.hypot(*(c-b)); N=int(L1+L2+pre+post); st=np.arange(N,dtype=F32)-pre
    def along(A_,B_,C_,l1,l2,x):
        u=(B_-A_)/max(np.hypot(*(B_-A_)),1e-3); v=(C_-B_)/max(np.hypot(*(C_-B_)),1e-3); return np.where((x<=l1)[:,None],A_+u*x[:,None],B_+v*(x-l1)[:,None])
    def sm(P,sg):
        k=int(sg*3); g=np.exp(-.5*(np.arange(-k,k+1)/sg)**2); g/=g.sum(); H=np.vstack([P[0]+(P[1]-P[0])*np.arange(-k,0)[:,None],P,P[-1]+(P[-1]-P[-2])*np.arange(1,k+1)[:,None]]); return np.stack([np.convolve(H[:,i],g,'valid') for i in(0,1)],1)
    def nor(P): d=np.gradient(P,axis=0); d/=np.maximum(np.hypot(d[:,0],d[:,1]),1e-4)[:,None]; return np.stack([-d[:,1],d[:,0]],1)
    C0=along(a,b,c,L1,L2,st); C0=sm(C0,18); N0=nor(C0)
    A_,B_,C_=dst; M1,M2=np.hypot(*(B_-A_))/s,np.hypot(*(C_-B_))/s; k1=min(keep,M1*.75) if keep else 0; k2=min(keep,M2*.6) if keep else 0
    xs=[-pre,0,L1-keep,L1,L1+keep,L1+L2,L1+L2+post] if keep else [-pre,0,L1,L1+L2,L1+L2+post]; ys=[-pre,0,M1-k1,M1,M1+k2,M1+M2,M1+M2+post] if keep else [-pre,0,M1,M1+M2,M1+M2+post]
    f=np.interp(st,xs,ys); 
    if keep: k=np.exp(-.5*(np.arange(-30,31)/10)**2); k/=k.sum(); f=np.convolve(np.pad(f,30,mode='reflect',reflect_type='odd'),k,'valid')
    D=along(A_/s,B_/s,C_/s,M1,M2,f.astype(F32)); D=sm(D,soft); ND=nor(sm(D,14))
    ww=np.interp(st,[-pre,L1,L1+L2+post],w) if isinstance(w,(tuple,list)) else np.full(N,w)
    # 촘촘한 띠를 화면 화소에 찍는다(기울기로 화소 가운데 보정)
    den=max(1.0,1.35*s*1.25); st_i=np.linspace(0,N-1,int(N*den)); u=np.linspace(-half,half,int(2*half*den))
    g=lambda P:np.stack([np.interp(st_i,np.arange(N),P[:,i]) for i in(0,1)],1)
    c0,n0,d,nd=g(C0),g(N0),g(D),g(ND); w_=np.interp(st_i,np.arange(N),ww)
    U=(c0[:,None]+n0[:,None]*u[None,:,None]).astype(F32); V=((d[:,None]+nd[:,None]*(u[None,:]*w_[:,None])[...,None])*s).astype(F32)
    X0,Y0=np.floor(V.min((0,1))).astype(int)-2; X1,Y1=np.ceil(V.max((0,1))).astype(int)+3; X0,Y0=max(X0,-50),max(Y0,-50); X1,Y1=min(X1,out.shape[1]+50),min(Y1,out.shape[0]+50); w2,h2=X1-X0,Y1-Y0
    if w2<3 or h2<3: return
    ix=np.rint(V[...,0]).astype(int)-X0; iy=np.rint(V[...,1]).astype(int)-Y0
    dVs,dVu=np.gradient(V,axis=0),np.gradient(V,axis=1); dUs,dUu=np.gradient(U,axis=0),np.gradient(U,axis=1); ex=ix+X0-V[...,0]; ey=iy+Y0-V[...,1]; det=dVs[...,0]*dVu[...,1]-dVs[...,1]*dVu[...,0]; ok=np.abs(det)>.02; dt=np.where(ok,det,1)
    p=np.where(ok,np.clip((ex*dVu[...,1]-ey*dVu[...,0])/dt,-2,2),0); q=np.where(ok,np.clip((dVs[...,0]*ey-dVs[...,1]*ex)/dt,-2,2),0); UU=U+dUs*p[...,None]+dUu*q[...,None]
    al=cv2.remap(T[n][...,3],UU[...,0].astype(F32),UU[...,1].astype(F32),cv2.INTER_LINEAR); m=(ix>=0)&(iy>=0)&(ix<w2)&(iy<h2)
    mx=np.full((h2,w2),-99,F32); my=mx.copy()
    for t_ in(al<=.5,al>.5): k=m&t_; mx[iy[k],ix[k]]=UU[...,0][k]; my[iy[k],ix[k]]=UU[...,1][k]      # 천이 있는 곳이 위로
    miss=mx<-50; 
    if miss.any():
        k3=np.ones((3,3),F32); g_=(~miss).astype(F32); cn=cv2.filter2D(g_,-1,k3); f_=miss&(cn>=3); mx[f_]=(cv2.filter2D(np.where(miss,0,mx),-1,k3)/np.maximum(cn,1))[f_]; my[f_]=(cv2.filter2D(np.where(miss,0,my),-1,k3)/np.maximum(cn,1))[f_]
    q=np.maximum(cv2.remap(mip(n,s),mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT),0); blend(out,q,X0,Y0)
BASE=dict(lean=0,ty=1.,tx=1.,rU=(0,1.),rF=(0,1.),lU=(0,1.),lF=(0,1.),rk=(0,175),ra=(-30,213),rw=(1.,1.),rb=(0,1.),lk=(15,167),la=(-10,196),lw=(1.,1.),lb=(0,1.),arm=1.,back=0)
def joints(p,O,s,ro=0):
    G=rot(ro); R=rot(p['lean'])@np.diag([p['tx'],p['ty']]).astype(F32); K={}; g=lambda k:R@(J[k]-J['pel'])
    for x in'rl': K[x+'H']=J[x+'Hip']-J['pel']; K[x+'K']=K[x+'H']+F32(p[x+'k']); K[x+'A']=K[x+'K']+F32(p[x+'a'])
    du,su=p['rU']; df,sf=p['rF']; K['rS']=g('rSh'); K['rE']=K['rS']+rot(du+p['lean'])@(J['rEl']-J['rSh'])*su; K['rW']=K['rE']+rot(du+df+p['lean'])@(J['rWr']-J['rEl'])*sf
    du,su=p['lU']; df,sf=p['lF']; K['lS']=g('lSh'); u0=F32([64,125]); K['lE']=K['lS']+rot(du+p['lean'])@u0*su; K['lW']=K['lE']+rot(df+p['lean'])@(J['lWr']-J['lEl'])*sf; K['tip']=K['lE']+rot(df+p['lean'])@F32([-45,-310])*sf; K['hd']=R@F32([10,-640])
    return {k:O+G@v*s for k,v in K.items()},R,G
def render(p,O,s,shape,ro=0):
    """p=자세, O=골반의 화면 자리, s=배율"""
    p={**BASE,**p}; O=F32(O); out=np.zeros((*shape,4),F32); K,R,G=joints(p,O,s,ro)
    def leg(x):
        bd,bs=p[x+'b']; Mb=G@rot(bd)*(bs*s); aff(out,x+'B',Mb,K[x+'A']-Mb@J[x+'An'],s); w=p[x+'w']
        ribbon(out,x+'leg',(J[x+'Hip'],J[x+'Kn'],J[x+'An']),(K[x+'H'],K[x+'K'],K[x+'A']),(w[0],(w[0]+w[1])/2*1.02,w[1]),s,70,24,92,soft=26,keep=62)
    du,su=p['lU']; ext=np.clip((abs(du)-12)/20,0,1)
    def lup():
        a,b=F32([400,300]),F32([432,505]); v=K['lE']-K['lS']; l=max(np.hypot(*v),1); v/=l; u=(b-a)/np.hypot(*(b-a)); n1,n2=F32([-u[1],u[0]]),F32([-v[1],v[0]]); L=np.hypot(*(b-a)); M=np.outer(v*max(l/L,.62*s),u)+np.outer(n2*.93*s,n1); aff(out,'lU',F32(M),K['lS']-F32(M)@a,s)
    def rarm(): h=(K['rW']-K['rE']); h=h/max(np.hypot(*h),1); ribbon(out,'rarm',(J['rSh'],J['rEl'],J['rWr']),(K['rS'],K['rE'],K['rW']),p['arm'],s,46,135,100,soft=20)
    if p['back']: rarm()
    for x in(('l','r') if p['rk'][1]<p['lk'][1] else ('r','l')): leg(x)
    if ext>0: lup()
    Mt=G@R*s; aff(out,'torso',F32(Mt),O-F32(Mt)@J['pel'],s)
    Mf=G@rot(p['lF'][0]+p['lean'])*(s*(1+.5*(p['lF'][1]-1))); aff(out,'lF',F32(Mf),K['lE']-F32(Mf)@J['lEl'],s)
    if not p['back']: rarm()
    out[...,3]=np.minimum(out[...,3],1); return out,K
def mix(a,b,t):
    a={**BASE,**a}; b={**BASE,**b}; r={}
    for k in a: r[k]=(b if t>.5 else a)[k] if k=='back' else tuple(F32(a[k])*(1-t)+F32(b[k])*t) if isinstance(a[k],tuple) else a[k]*(1-t)+b[k]*t
    return r
POSE=dict(
 stand={},
 runA=dict(lean=5,ty=.96,rk=(-20,96),ra=(2,190),rw=(1.12,1.12),rb=(4,1.14),lk=(20,160),la=(10,92),lw=(.95,.84),lb=(-6,.82),rU=(34,.92),rF=(-30,1.),lU=(4,.86),lF=(-4,1.04),arm=.98),
 runB=dict(lean=-5,ty=.96,lk=(26,92),la=(-8,184),lw=(1.12,1.12),lb=(-4,1.14),rk=(-8,166),ra=(-14,92),rw=(.95,.84),rb=(6,.82),rU=(-6,.80),rF=(-62,.72),lU=(-30,1.05),lF=(14,.98),arm=1.04),
 leap=dict(lean=9,ty=.95,rk=(-66,84),ra=(-4,150),rw=(1.2,1.16),rb=(18,1.2),lk=(74,128),la=(74,70),lw=(1.,.84),lb=(-46,.84),rU=(44,.95),rF=(-60,.9),lU=(-52,1.25),lF=(26,1.12)),
 land=dict(lean=16,ty=.82,tx=1.03,rk=(-104,34),ra=(0,122),rw=(1.12,1.1),rb=(6,1.08),lk=(104,82),la=(30,58),lw=(1.05,1.0),lb=(-14,.95),rU=(-26,1.16),rF=(2,1.22),lU=(-34,1.1),lF=(26,1.03)),
 rise=dict(lean=5,ty=.95,rk=(-54,122),ra=(-4,206),lk=(52,122),la=(0,192),rU=(12,1.),rF=(-10,1.)),
 thrust=dict(lean=-3,rk=(-34,171),ra=(-32,209),lk=(44,163),la=(6,194),rU=(14,1.),rF=(-24,.96),lU=(-62,1.38),lF=(36,1.06)))
if __name__=='__main__':
    import time; L=[]
    for k,p in POSE.items():
        t=time.time(); r,_=render(p,(560,600),.8,(1050,1200)); dt=time.time()-t; c=np.full((*r.shape[:2],3),.045,F32)*F32([.6,.9,1.6]); c=c*(1-r[...,3:])+r[...,:3]; c=(np.clip(c,0,1)**(1/2.2)*255).astype(np.uint8)[:,150:1050]; cv2.putText(c,f'{k} {dt*1000:.0f}ms',(8,34),0,1,(255,255,255),2); L.append(c)
    L.append(L[0]*0); cv2.imwrite('rig1.jpg',np.hstack(L[:4]),[1,90]); cv2.imwrite('rig2.jpg',np.hstack(L[4:8]),[1,90])
