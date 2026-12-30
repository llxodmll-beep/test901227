# 공장 화재 출동 — 움직이는 시안. python3 film.py <k> <n> [프레임,…]
import cv2,numpy as np,sys,os
cv2.setNumThreads(1); W,H,FPS=1920,1080,30
YY,XX=np.mgrid[0:H,0:W].astype(np.float32); f32=np.float32
rng=np.random.default_rng(5)
def noise(s,seed):
    r=np.random.default_rng(seed); n=r.normal(0,1,(512,512)).astype(f32); n=np.tile(n,(2,2)); n=cv2.GaussianBlur(n,(0,0),s)[128:640,128:640]; return n/n.std()
N1,N2,N3=noise(7,1),noise(16,2),noise(3,3)
def nz(n,x,y): return cv2.remap(n,np.mod(x,512).astype(f32),np.mod(y,512).astype(f32),1,borderMode=cv2.BORDER_WRAP)
def poly(p,b): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array(p,np.int32)],255); return cv2.GaussianBlur(m.astype(f32)/255,(0,0),b)
def ease(t): t=np.clip(t,0,1); return t*t*(3-2*t)
def out(t,p=3): return 1-(1-np.clip(t,0,1))**p
def io(t,p=3): t=np.clip(t,0,1); return np.where(t<.5,.5*(2*t)**p,1-.5*(2-2*t)**p)
FX=dict(
A=dict(win=[[(1676,204),(1736,206),(1736,236),(1676,234)],[(1748,206),(1811,208),(1811,238),(1748,236)]],smoke=dict(p=[(1725,128),(1700,60),(1705,-20),(1935,-20),(1880,40),(1775,125)],src=(1750,122),v=(34,-46)),jet=[],vp=(2080,250),
 bc=dict(bus=[(905,692),(960,705)],res=[(1240,570),(1292,578)],pump=[(1530,470),(1545,470)],van=[(1637,400),(1712,398)])),
B=dict(win=[[(204,364),(332,352),(332,416),(204,428)],[(354,350),(474,340),(474,400),(354,412)]],smoke=dict(p=[(300,150),(230,60),(200,-20),(460,-20),(440,60),(365,150)],src=(332,146),v=(-14,-70)),jet=[],vp=(3662,-650),
 bc=dict(van=[(483,594),(672,616),(775,594)],pump=[(990,452),(1068,463)],res=[(1370,342),(1420,346)],bus=[(1698,246),(1828,212)])),
C=dict(win=[[(763,298),(842,303),(842,352),(763,347)],[(865,306),(950,310),(950,355),(865,350)]],smoke=dict(p=[(805,200),(700,150),(560,40),(500,-20),(960,-20),(930,110),(860,205)],src=(835,196),v=(-46,-86)),
 jet=[((580,448),(660,340),26,'in'),((888,420),(806,338),20,'win')],vp=(1987,377),
 bc=dict(van=[(1053,374),(1245,398),(1315,396)],pump=[(1428,374),(1488,374)],res=[(1638,391),(1668,389)],bus=[(1788,368),(1856,366)],fix=[(182,422),(222,422)])),
D=dict(win=[[(1247,303),(1333,281),(1333,319),(1247,342)],[(1351,275),(1437,255),(1437,296),(1351,318)]],smoke=dict(p=[(1318,160),(1240,90),(1190,-20),(1420,-20),(1395,70),(1375,160)],src=(1345,154),v=(-16,-66)),
 jet=[((1002,494),(1085,396),26,'in'),((1382,430),(1300,308),20,'win')],vp=(3278,-42),
 bc=dict(van=[(607,790),(722,803),(790,788)],pump=[(1012,686),(1058,694)],res=[(1370,574),(1412,582)],bus=[(1705,462),(1838,411)],fix=[(522,576),(560,588)])),
E=dict(win=[[(1398,366),(1498,337),(1498,403),(1398,434)],[(1516,332),(1609,310),(1609,369),(1516,398)]],smoke=dict(p=[(1470,210),(1385,110),(1310,-20),(1600,-20),(1560,90),(1530,210)],src=(1500,204),v=(-20,-84)),
 jet=[((1120,655),(1225,520),32,'in'),((1556,560),(1462,404),24,'win')],vp=None,bc=dict(fix=[(578,776),(612,790)])),
F=dict(win=[[(1383,297),(1534,297),(1534,365),(1383,365)],[(1565,295),(1721,295),(1721,364),(1565,364)]],smoke=dict(p=[(1470,120),(1350,60),(1270,-20),(1640,-20),(1580,50),(1550,120)],src=(1510,114),v=(-20,-70)),
 jet=[((1014,524),(1130,415),42,'in'),((1570,490),(1475,352),30,'win')],vp=None,bc=dict(fix=[(222,452),(275,456)])))
VEH=dict(A=['van','pump','res','bus'],B=['bus','res','pump','van'],C=['bus','res','pump','van'],D=['bus','res','pump','van'])
import re as _re
_t=open('plate.py').read(); _g={}; exec(_t[_t.index('cfg=dict('):_t.index('def poly(')],_g); CFG=_g['cfg']; NP=8
def wheels(img,a,ws,x0,y0):   # 바퀴 살을 돌린 조각을 미리 만든다(빠를 때 · 느릴 때)
    out=[]; I=img.astype(f32)
    for x,y,ra,rb in ws:
        if rb<ra*1.25: continue
        ra2,rb2=ra*.74,rb*.74; X0,X1,Y0,Y1=int(x-ra),int(x+ra)+1,int(y-rb),int(y+rb)+1; X,Y=XX[Y0:Y1,X0:X1],YY[Y0:Y1,X0:X1]; u,v=(X-x)/ra,(Y-y)/rb; rr=np.hypot(u,v)
        m=np.clip((.76-rr)/.10,0,1)[...,None]; al=a[Y0:Y1,X0:X1].astype(f32)[...,None]; o=I[Y0:Y1,X0:X1]; F=[]
        for fast in(0,1):
            for i in range(NP):
                acc=0; n=9 if fast else 2
                for j in range(n):
                    th=2*np.pi*(i/NP/5)+(j/n)*(.95 if fast else .10); c,s_=np.cos(th),np.sin(th); uu,vv=u*c-v*s_,u*s_+v*c; acc=acc+cv2.remap(I,(x+uu*ra).astype(f32),(y+vv*rb).astype(f32),1)
                F.append((o*(1-m)+acc/n*m)*al)
        out.append((X0-x0,Y0-y0,F))
    return out
class Shot:
    def __init__(s,k):
        s.k=k; s.fx=FX[k]; s.img=cv2.imread(f'{"p_" if k in VEH else ""}{k}.png').astype(f32); s.sp={}
        for n in VEH.get(k,[]):
            z=np.load(f's_{k}_{n}.npz'); a=z['a'].astype(f32); d=z['d'].astype(f32); m=(a>.01)|(np.abs(d).max(2)>1)
            ys,xs=np.nonzero(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
            s.sp[n]=dict(w=wheels(z['c'],z['a'],CFG[k]['w'][n],x0,y0),o=(x0,y0),a=a[y0:y1,x0:x1],c=z['c'][y0:y1,x0:x1].astype(f32)*a[y0:y1,x0:x1,None],d=d[y0:y1,x0:x1])
        s.wm=[poly(np.array(q)*.95+np.mean(q,0)*.05,2.2) for q in s.fx['win']]; s.wg=sum(poly(q,38) for q in s.fx['win'])
        s.sm=poly(s.fx['smoke']['p'],14); x,y=s.fx['smoke']['src']; s.sm*=np.clip((y+4-YY)/10,0,1)
        # 연기 밝기만 고른다(하늘은 덜 흔들리게)
        s.jm=[]
        for a,b,w,kind in s.fx['jet']:
            a=np.array(a,f32); b=np.array(b,f32); L=np.linalg.norm(b-a); u=(b-a)/L; n=np.array([-u[1],u[0]])
            p=(XX-a[0])*u[0]+(YY-a[1])*u[1]; q=(XX-a[0])*n[0]+(YY-a[1])*n[1]; r=np.clip(p/L,0,1); half=2.2+w*.42*r
            m=np.exp(-(q/half)**2)*np.clip(p/6,0,1)*np.clip((L*1.06-p)/(L*.35),0,1); s.jm.append((m,p,q,L,b,w))
    def anim(s,t):
        I=s.img.copy()
        # 연기: 두 겹 흐름
        q=s.fx['smoke']; ys,xs=np.nonzero(s.sm>.01); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; m=s.sm[y0:y1,x0:x1,None]
        X,Y=XX[y0:y1,x0:x1],YY[y0:y1,x0:x1]; acc=0; T=2.4
        for i in(0,.5):
            p=(t/T+i)%1; w=1-abs(2*p-1); wob=nz(N2,X*.9,Y*.9+t*38)*5
            sx=X-q['v'][0]*(p-.5)*T*.8+wob; sy=Y-q['v'][1]*(p-.5)*T*.8+wob*.6; sy=np.minimum(sy,q['src'][1]-2+(Y-q['src'][1]+2)*.2)
            acc=acc+w*cv2.remap(s.img,sx.astype(f32),sy.astype(f32),1,borderMode=cv2.BORDER_REFLECT)
        I[y0:y1,x0:x1]=I[y0:y1,x0:x1]*(1-m)+acc*m
        # 창문 불
        fl=1+.13*np.sin(t*11)+.09*np.sin(t*17.3+1)+.06*np.sin(t*29+2)
        for j,w in enumerate(s.wm):
            ys,xs=np.nonzero(w>.01); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; X,Y=XX[y0:y1,x0:x1],YY[y0:y1,x0:x1]; hh=(y1-y0)
            h=.45*nz(N1,X*110/hh+j*90,Y*110/hh+t*260)+.55*nz(N2,X*110/hh,Y*110/hh+t*170); hz=cv2.GaussianBlur(np.clip((s.img[y0:y1,x0:x1,2]-120)/80,0,1),(0,0),3); z=cv2.remap(s.img,(X+h*hh*.02*hz).astype(f32),(Y+h*hh*.10*hz).astype(f32),1)
            hot=z[...,2:3]/255; z=z*(fl+.28*h[...,None]*hot); m=w[y0:y1,x0:x1,None]; I[y0:y1,x0:x1]=I[y0:y1,x0:x1]*(1-m)+z*m
        I+=s.wg[...,None]*np.array([6,22,52],f32)*(fl-.75)
        # 물줄기
        for m,p,q,L,b,w in s.jm:
            ys,xs=np.nonzero(m>.01); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; M,P,Q=[v[y0:y1,x0:x1] for v in(m,p,q)]
            n=nz(N3,P*.5-t*620,Q*2.4)*.5+nz(N1,P*.8-t*760,Q*1.5+90)*.5; g=np.clip(M*(.5+.42*n),0,1)[...,None]; I[y0:y1,x0:x1]=I[y0:y1,x0:x1]*(1-g*.75)+np.array([250,240,232],f32)*g*.75
            for r in range(3):   # 부딪쳐 퍼지는 물안개
                a=(t*1.7+r/3)%1; R=w*(.5+1.5*a); cx,cy=b; X0,X1,Y0,Y1=[int(np.clip(v,0,lim)) for v,lim in((cx-3*R,W),(cx+3*R,W),(cy-3*R,H),(cy+3*R,H))]
                if X1>X0 and Y1>Y0:
                    d=((XX[Y0:Y1,X0:X1]-cx)**2+((YY[Y0:Y1,X0:X1]-cy+a*w*.6)*1.2)**2)/(R*R); g=(np.exp(-d*1.4)*.17*np.sin(np.pi*a)*(1+.4*nz(N1,XX[Y0:Y1,X0:X1]*2,YY[Y0:Y1,X0:X1]*2+t*90)))[...,None]; I[Y0:Y1,X0:X1]=I[Y0:Y1,X0:X1]*(1-g)+np.array([225,215,212],f32)*g
        for i,(x,y) in enumerate(s.fx['bc'].get('fix',[])): glow(I,x,y,30,t,i)
        return I
def glow(I,x,y,R,t,i,k=1.):
    on=max(0,np.sin(t*2*np.pi*2.1+i*np.pi))**.6; on=.12+.95*on; r=int(R*3.4); X0,X1,Y0,Y1=max(0,int(x-r)),min(W,int(x+r)),max(0,int(y-r)),min(H,int(y+r))
    if X1<=X0 or Y1<=Y0: return
    d=((XX[Y0:Y1,X0:X1]-x)**2+(YY[Y0:Y1,X0:X1]-y)**2)/(R*R); g=(np.exp(-d*3.2)*.95+.26*np.exp(-d*.55))*on*k; I[Y0:Y1,X0:X1]+=g[...,None]*np.array([48,52,235],f32)
def place(I,sp,M,ph=0,sp_=1.):
    x0,y0=sp['o']; h,w=sp['a'].shape; m=M@np.array([[1,0,x0],[0,1,y0],[0,0,1]],np.float64); c=m@np.array([[0,w,0,w],[0,0,h,h],[1,1,1,1]],np.float64)
    X0,X1=int(max(0,np.floor(c[0].min()))),int(min(W,np.ceil(c[0].max())+1)); Y0,Y1=int(max(0,np.floor(c[1].min()))),int(min(H,np.ceil(c[1].max())+1))
    if X1-X0<2 or Y1-Y0<2: return
    m=m.copy(); m[0,2]-=X0; m[1,2]-=Y0; z=(X1-X0,Y1-Y0); g=lambda v:cv2.warpAffine(v,m[:2],z,flags=cv2.INTER_LINEAR)
    R=I[Y0:Y1,X0:X1]; R+=g(sp['d']); np.clip(R,0,255,out=R); R*=1-g(sp['a'])[...,None]; C=sp['c']
    if sp['w'] and sp_>.02:
        C=C.copy(); f=(NP if sp_>.45 else 0)+int(ph)%NP
        for wx,wy,F in sp['w']: q=F[f]; C[wy:wy+q.shape[0],wx:wx+q.shape[1]]=q
    R+=g(C)
HX,HY=[a.astype(f32) for a in np.meshgrid(np.arange(0,W,4)+1.5,np.arange(0,H,4)+1.5)]
def cam(I,Q,F,t):   # 길 · 건물 앞면 · 먼 곳을 저마다 평평한 면으로 옮긴다(곧은 선은 곧게 남는다). Q(x,y)=1/거리, 이어진 1차식
    u,v=HX-F[0],HY-F[1]; k=np.ones_like(u)
    for _ in range(24): k=.35*k+.65*(1-t*Q(F[0]+u*k,F[1]+v*k))
    X=F[0]+u*k; Y=F[1]+v*k
    if F[0]>W: o=X>W-2; X2=2*(W-2)-X; q=(F[0]-X2)/(F[0]-X); Y=np.where(o,F[1]+(Y-F[1])*q,Y); X=np.where(o,X2,X)
    M=np.array([[4,0,1.5],[0,4,1.5]],f32); up=lambda a:cv2.warpAffine(a.astype(f32),M,(W,H),flags=1,borderMode=cv2.BORDER_REPLICATE)
    return cv2.remap(I,up(X),up(Y),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def planes(yh,a,b,lo): return lambda x,y: np.maximum(np.where(y>a+b*x,(y-yh),(a+b*x-yh))/(1080-yh),lo)   # 닿는 선 y=a+bx 아래는 길, 위는 세운 면
def zoom(I,z,cx,cy,rot=0,to=None):   # (cx,cy) 를 화면 to 로
    to=to or(cx,cy); M=cv2.getRotationMatrix2D((cx,cy),rot,z); M[0,2]+=to[0]-cx; M[1,2]+=to[1]-cy; return cv2.warpAffine(I,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def fit(z,cx,cy):   # 화면 밖이 드러나지 않게
    hw,hh=W/2/z,H/2/z; return np.clip(cx,hw,W-hw),np.clip(cy,hh,H-hh)
def view(I,z,cx,cy,rot=0): cx,cy=fit(z/(1+abs(rot)*.03),cx,cy); return zoom(I,z,cx,cy,rot,(W/2,H/2))
CT=dict(A=dict(bus=(775,1000),res=(1207,772),pump=(1487,620),van=(1704,490)),B=dict(van=(577,1000),pump=(1106,692),res=(1450,520),bus=(1740,398)),
 C=dict(van=(1190,812),pump=(1527,566),res=(1690,504),bus=(1822,473)),D=dict(van=(635,1026),pump=(1088,855),res=(1441,714),bus=(1748,586)))
S={}
def shot(k):
    if k not in S: S[k]=Shot(k)
    return S[k]
def bump(t,i): return np.sin(t*21+i*2)*.7+np.sin(t*33+i)*.4
# 깊이(가까울수록 1)
QA=planes(20,824,-.303,.29); QB=planes(40,730,-.345,.04)
import os
def GRID(k,I):   # GRID=1 이면 곧은 줄을 그려 넣어 휘는지 본다
    if not os.environ.get('GRID'): return I
    I=I.copy()
    for x in range(0,W,160): cv2.line(I,(x,0),(x,H),(255,255,0),2)
    for y in range(0,H,120): cv2.line(I,(0,y),(W,y),(0,255,255),2)
    return I
DQ={}
def sway(t,i,a=1.): return a*(np.sin(t*2.1+i*1.7)*.6+np.sin(t*3.7+i*2.9)*.4)
def ride(t,i): return np.sin(t*9.6+i*2.1)*.55+np.sin(t*15.1+i*1.3)*.30+np.sin(t*4.3+i)*.5   # 차체 출렁임
def flash(I,P,t,a):   # 경광등 빛이 둘레를 물들인다
    for i,(n,k,pos,c) in enumerate(P):
        f=max(0,np.sin(t*2*np.pi*2.1+i*.8))**2; R=330*k; x,y=pos[0]-20*k,pos[1]-150*k; X0,X1,Y0,Y1=[int(np.clip(v,0,l)) for v,l in((x-R*1.6,W),(x+R*1.6,W),(y-R,H),(y+R,H))]
        if X1-X0>2 and Y1-Y0>2: d=((XX[Y0:Y1,X0:X1]-x)/R)**2+((YY[Y0:Y1,X0:X1]-y)/(R*.62))**2; I[Y0:Y1,X0:X1]+=(np.exp(-d*2.2)*f*a)[...,None]*np.array([10,12,52],f32)
PA=np.array([(560,1098),(775,1000),(1207,772),(1487,620),(1704,490),(1785,430)],f32); LA=np.r_[0,np.cumsum(np.linalg.norm(np.diff(PA,axis=0),axis=1))]
def shotA(t,d):
    s=shot('A'); I=GRID('A',s.anim(t)); p=t/d; ct=.48*(.80*p+.20*p*p); I=cam(I,QA,(1921,335),ct); P=[]
    for i,n in enumerate(VEH['A']):
        c=np.array(CT['A'][n],f32); u=np.interp(c[0],PA[:,0],LA); sc=np.exp(-.00060*(u-LA[1])); du=(-46+120*ease(p)+[0,34,52,60][i]*(p-.35)+sway(t*.8,i,9))*sc
        k=np.exp(-.0006*du); pos=np.array([np.interp(u+du,LA,PA[:,0]),np.interp(u+du,LA,PA[:,1])]); pos=pos+np.array([.55,.84])*(sway(t,i,5)*k*sc)+np.array([0,ride(t,i)*1.5*sc]); P.append((n,k,pos,c))
    flash(I,P,t,1.); draw(I,s,P,t,1.); 
    for i,(n,k,pos,c) in enumerate(P): spray(I,t+i*.37,pos[0]-[10,40,70,120][i]*k,pos[1]+[2,6,8,10][i]*k,k*[.42,.6,.8,1.1][i],.8,-1)
    return view(I,1.05+.03*p,965+14*np.sin(t*.7),548+6*np.sin(t*1.1),.8*np.sin(t*.95-.6))
def draw(I,s,P,t,v=1.,dist=None):
    for i,(n,k,pos,c) in enumerate(P):
        M=np.array([[k,0,pos[0]-k*c[0]],[0,k,pos[1]-k*c[1]],[0,0,1]],np.float64); place(I,s.sp[n],M,(t*30*3+i*3 if dist is None else dist*40),v)
        for j,(x,y) in enumerate(s.fx['bc'][n]): R=26*k*np.exp(0)*np.clip((c[1]+100)/900,.45,1.2); glow(I,M[0,0]*x+M[0,2],M[1,1]*y+M[1,2],R,t+i*.13,j,.8)
def lane(k,n,du,vp,b,p=1.2):   # 차로를 따라 du 만큼 앞으로(카메라 쪽 +)
    c=np.array(CT[k][n],f32); v=np.array(vp,f32)-c; v/=np.linalg.norm(v); f=np.array(CT[k]['van'],f32); u=np.linalg.norm(c-f); sc=np.exp(-b*u); x=du*sc**p; return np.exp(b*x),c-v*x,c
def shotB(t,d):
    s=shot('B'); I=GRID('B',s.anim(t)); p=t/d; ct=.29*(1-p); I=cam(I,QB,(2450,30),ct); P=[]; vp={'van':(1450,520),'pump':(1450,520),'res':(1740,398),'bus':(2100,250)}
    for i,n in enumerate(VEH['B']):
        k,pos,c=lane('B',n,-120+330*(.75*p+.25*p*p)+sway(t*.8,i,12)+[-26,-14,10,0][i]*(p-.5),vp[n],.0008); pos=pos+np.array([.8,.5])*(sway(t,i+1,6)*k)+np.array([0,ride(t,i)*1.8*k*[.5,.6,.8,1.3][i]]); P.append((n,k,pos,c))
    flash(I,P,t,1.); draw(I,s,P,t,1.)
    for i,(n,k,pos,c) in enumerate(P): spray(I,t+i*.31,pos[0]+[80,80,110,215][i]*k,pos[1]-[34,38,50,105][i]*k,k*[.5,.55,.75,1.2][i],.8)
    return view(I,1.15-.08*p,935+35*p+10*np.sin(t*.9),552+6*np.sin(t*1.3),-.9+1.3*p)
def shotE(t,d):
    s=shot('E'); I=s.anim(t); p=ease(t/d); return view(I,1.03+.17*p,960+60*p,540+10*p,-.6+1.1*p)
def spray(I,t,x,y,k,a,dr=1):
    if a<=.02: return
    for r in range(4):
        q=(t*3.1+r/4)%1; R=k*(18+70*q); cx,cy=x+dr*k*(30+150*q),y-k*(6+26*q); X0,X1,Y0,Y1=[int(np.clip(v,0,l)) for v,l in((cx-3*R,W),(cx+3*R,W),(cy-2*R,H),(cy+1.2*R,H))]
        if X1-X0>2 and Y1-Y0>2:
            X,Y=XX[Y0:Y1,X0:X1],YY[Y0:Y1,X0:X1]; g=np.exp(-(((X-cx)/R)**2+((Y-cy)/(R*.45))**2))*a*.34*(1-q)*np.clip(1+.7*nz(N3,X*1.6-dr*t*300,Y*1.6),0,2); g=np.clip(g,0,.7)[...,None]; I[Y0:Y1,X0:X1]=I[Y0:Y1,X0:X1]*(1-g)+np.array([225,212,205],f32)*g
def shotC(t,d):
    s=shot('C'); I=s.anim(t); p=t/d; e=out(p/.86,2.3); dd=.52*(1-e); sp=(1-np.clip(p/.86,0,1))**1.3; V=np.array((1987,377),f32); P=[]
    for i,n in enumerate(VEH['C']):
        c=np.array(CT['C'][n],f32); Z=1000/np.linalg.norm(c-V); r=Z/(Z+dd); P.append((n,r,V+(c-V)*r+np.array([0,bump(t,i)*r*min(1,sp*2+.12)]),c))
    flash(I,P,t,.8); draw(I,s,P,t,float(min(1,sp*1.5)),dd*-1); k=P[-1][1]; x,y=P[-1][2]; spray(I,t,x+14*k,y,k,min(1,sp*1.6)); spray(I,t+.4,x+175*k,y-60*k,k*.7,min(1,sp*1.4))
    sh=6*np.exp(-((p-.80)/.05)**2)*np.sin(t*60); return view(I,1.05+.06*ease(p),1010-40*p,560+sh,.3-.3*p)
def baseD(t,te): # te: 도착 뒤 정지
    s=shot('D'); I=s.anim(t+20); p=out(te,2.2); P=[]
    for i,n in enumerate(VEH['D']):
        k,pos,c=lane('D',n,-560*(1-p),(1748+300,586-122),.0005,.8); P.append((n,k,pos+np.array([0,bump(t,i)*k*.8*(1-p)]),c))
    flash(I,P,t,.7); draw(I,s,P,t,float((1-np.clip(te,0,1))**1.2),p*3); return I
DOOR_D,DOOR_F=(1072,425),(1062,445)
def shotD(t,d):
    p=ease(t/d); return view(baseD(t,t/(d*.8)),1.16-.13*p,1010-40*p,570-25*p,.8*(1-p))
def door(t,z0): # z: 0 멀리 → 1 문 안
    z=np.clip(z0,0,1); lz=np.exp(np.log(1.03)+(np.log(7.6)-np.log(1.03))*z); w=ease(np.clip((lz-1.7)/(2.5-1.7),0,1)); R=0
    c=lambda a,b,q:a+(b-a)*q
    q=ease(np.clip(z*1.5,0,1)); 
    if w<1: R=view(baseD(t,1),lz,c(970,DOOR_D[0],q),c(545,DOOR_D[1],q))*(1-w)
    if w>0: s=shot('F'); R=R+view(s.anim(t+30),max(1.0,lz/1.76),DOOR_F[0],DOOR_F[1]-10)*w
    dk=ease(np.clip((z-.72)/.28,0,1)); R=R*(1-dk)+inside(t)*dk if dk>0 else R
    return R
def inside(t): # 4장면 자리: 창고 안 연기
    a=nz(N2,XX*.16+t*9,YY*.22+t*16)*.5+nz(N2,XX*.33-t*14,YY*.4+t*30)*.32+nz(N1,XX*.45+t*8,YY*.5+t*44)*.14; v=np.clip(.42+.2*a,0,1)
    g=np.exp(-(((XX-1330)/520)**2+((YY-760)/330)**2))*(1+.12*np.sin(t*12)+.08*np.sin(t*19)); return v[...,None]*np.array([62,56,56],f32)*1.25+(g*(.45+.55*v))[...,None]*np.array([18,78,190],f32)
from PIL import Image,ImageDraw,ImageFont
def label(I,a):
    if a<=0: return I
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); FN=[p for p in os.popen('fc-list :lang=ko file').read().replace(': ','').replace(':','').split('\n') if p]; f1=pick(64); f2=pick(34)
    for y,s,f in((492,'4장면 · 창고 안',f1),(580,'고립된 노동자 2명 그림이 들어갈 자리입니다',f2)): w=d.textlength(s,font=f); d.text(((W-w)/2,y),s,font=f,fill=255)
    m=np.asarray(im).astype(f32)[...,None]/255*a; return I*(1-m)+np.array([240,244,246],f32)*m
def pick(sz): return ImageFont.truetype(FONT,sz)
FONT=next((p for p in os.popen("fc-list :lang=ko:style=Bold file").read().replace(':','').split() if p.endswith(('ttf','otf','ttc'))),None) or os.popen("fc-match -f '%{file}' ':lang=ko:bold'").read()
CUT=[('A',4.2),('B',3.2),('E',3.2),('C',3.3),('D',4.0),('Z',2.5),('I',1.9),('O',2.3),('H',1.2)]
T0={};_t=0
for n,d in CUT: T0[n]=(_t,d); _t+=d
TOT=int(round(_t*FPS))
def scene(n,t):
    d=T0[n][1]
    if n=='A': return shotA(t+.0,d)
    if n=='B': return shotB(t,d)
    if n=='E': return shotE(t,d)
    if n=='C': return shotC(t,d)
    if n=='D': return shotD(t,d)
    if n=='Z': return door(t+4,float(io(t/d,2.6)))
    if n=='I': return label(inside(t+6.5),float(np.clip(t/.3,0,1)*np.clip((d-t)/.3,0,1)))
    if n=='O': return door(t+8.4,1-float(out(t/d,3.2)))
    if n=='H': return door(t+10.7,0.)
VIG=(1-.30*np.clip((((XX-960)/1150)**2+((YY-540)/690)**2)-.35,0,1))[...,None].astype(f32)
def frame(i):
    t=i/FPS; n=[k for k in T0 if T0[k][0]<=t+1e-6][-1]; t0,d=T0[n]; u=t-t0; x=.2; R=scene(n,u) if n not in 'AB' else sum(scene(n,min(d-1e-3,u+o/FPS)) for o in(0,.18,.36))/3
    names=list(T0); j=names.index(n)
    if n in('B','E','C','D') and u<x:   # 짧은 겹침
        w=ease((u+.5/FPS)/x); p=names[j-1]; R=R*w+scene(p,T0[p][1]-1/FPS)*(1-w)
    R=np.clip(R,0,None); b=cv2.GaussianBlur(cv2.resize(np.clip(R-165,0,None),(480,270),interpolation=cv2.INTER_AREA),(0,0),9); R=R+cv2.resize(b,(W,H))*.55
    R*=VIG
    if i<14: R*=ease(i/14)
    R+=np.random.default_rng(i).normal(0,1.3,(H//2,W//2,1)).astype(f32).repeat(2,0).repeat(2,1); return np.clip(R,0,255).astype(np.uint8)
if __name__=='__main__':
    k,n=int(sys.argv[1]),int(sys.argv[2]); L=[int(v) for v in sys.argv[3].split(',')] if len(sys.argv)>3 else range(TOT); os.makedirs('fr',exist_ok=True)
    for i in list(L)[k::n]: cv2.imwrite(f'fr/{i:04d}.jpg',frame(i),[1,97])
