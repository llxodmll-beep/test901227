# 입체 메달 로고 + 자비스식 고리(주황). 모두 직접 계산해 그린다
import numpy as np,cv2
F=np.float32
def ss(a,b,t): x=np.clip((t-a)/(b-a),0,1); return x*x*(3-2*x)
def rd(p): i=cv2.imread(p,-1).astype(F); a=i[...,3:]/255; return np.dstack([(i[...,:3]/255)**2.2*a,a])
LG=rd('logo.png'); hh,ww=LG.shape[:2]; CX,CY,R0=ww/2,hh/2,472.
yy,xx=np.mgrid[0:hh,0:ww].astype(F); RR=np.hypot(xx-CX,yy-CY); al=np.clip(R0-3-RR,0,1); LG=np.dstack([LG[...,:3]*al[...,None],al]).astype(F)
lum=cv2.cvtColor(np.clip(LG[...,:3],0,1)**F(1/2.2),cv2.COLOR_BGR2GRAY)
# 높낮이: 밝은 그림일수록 도드라지고, 테두리는 둥글게 솟는다
hgt=cv2.GaussianBlur(lum,(0,0),2.0)*9+cv2.GaussianBlur(lum,(0,0),6)*8+16*np.exp(-((RR-452)/13)**2)-10*np.exp(-((RR-428)/7)**2)
gx=cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=3)/8; nz=1/np.sqrt(1+(gx*1.5)**2+(gy*1.5)**2); NX,NY=-gx*1.5*nz,-gy*1.5*nz; RIMM=np.exp(-((RR-452)/16)**2)
BR=(np.random.default_rng(2).normal(0,1,(hh,ww)).astype(F)); BR=cv2.GaussianBlur(BR,(0,0),sigmaX=14,sigmaY=.8); BR/=BR.std()
def face(phi,th,sweep):
    """기울기에 따라 빛이 달라지는 앞면"""
    lx,ly,lz=-.52-phi*1.5,-.62+th*1.2,.62; n=np.sqrt(lx*lx+ly*ly+lz*lz); lx,ly,lz=lx/n,ly/n,lz/n; d=NX*lx+NY*ly+nz*lz; hx,hy,hz=lx,ly,lz+1; n=np.sqrt(hx*hx+hy*hy+hz*hz); sp=np.clip((NX*hx+NY*hy+nz*hz)/n,0,1)**46
    o=LG[...,:3]*(.42+1.02*np.clip(d,0,1.2))[...,None]*(1+.03*BR)[...,None]
    o+=(np.clip(sp,0,1)*(.10+.40*lum+.35*RIMM)*al)[...,None]*np.array([.80,.90,1.0],F)*.75
    u=(xx-CX)*.86+(yy-CY)*.5; g=np.exp(-((u-sweep)/70)**2)+.5*np.exp(-((u-sweep+150)/22)**2); o+=(g*al*(.05+.30*lum+.30*RIMM))[...,None]*np.array([.75,.9,1.],F)
    return np.dstack([o,al]).astype(F)
def rmat(phi,th): c,s=np.cos(phi),np.sin(phi); C,S=np.cos(th),np.sin(th); return np.array([[1,0,0],[0,C,-S],[0,S,C]])@np.array([[c,0,s],[0,1,0],[-s,0,c]])
D=1500.
def proj(P,M,cx,cy,s): Q=np.asarray(P)@M.T; k=D/(D-Q[...,2]); return np.stack([cx+Q[...,0]*k*s,cy+Q[...,1]*k*s],-1)
def warp(L,M,z,cx,cy,s,mir,shape):
    e=R0; src=F([[CX-e,CY-e],[CX+e,CY-e],[CX+e,CY+e],[CX-e,CY+e]]); u=-1 if mir else 1; dst=proj([[-e*u,-e,z],[e*u,-e,z],[e*u,e,z],[-e*u,e,z]],M,cx,cy,s).astype(F)
    return np.maximum(cv2.warpPerspective(L,cv2.getPerspectiveTransform(src,dst),(shape[1],shape[0]),flags=cv2.INTER_AREA if s>.6 else cv2.INTER_LINEAR),0)
_b={}
def coin(shape,cx,cy,s,phi,th,sweep):
    """두께 있는 메달. 돌려준 값 = 곱해진 색+투명도"""
    M=rmat(phi,th); T=40.; front=(M@np.array([0,0,1.]))[2]>0; f=face((phi+np.pi/2)%np.pi-np.pi/2,th,sweep); f=cv2.GaussianBlur(f,(0,0),.36/s) if s<.8 else f
    zs=np.linspace(-T/2,T/2,int(max(6,T*s*1.6))); zs=zs if front else zs[::-1]; out=np.zeros((*shape,4),F); e=np.dstack([al,al,al,al]); e=cv2.GaussianBlur(e,(0,0),.36/s) if s<.8 else e
    ang=np.arctan2(yy-CY,xx-CX); a0=np.arctan2(-.62,-.52); w=(.05+.60*np.clip(np.cos(ang-a0),0,1)**2+.10*(np.sin(ang*90)>0)+.22*np.clip(np.cos(ang-a0-2.6),0,1)**6); edge=(e*np.dstack([w*.80,w*.90,w,np.ones_like(w)])).astype(F)
    for i,z in enumerate(zs[:-1]): k=1.15 if i%len(zs) in(0,len(zs)-2) else 1.; L=warp(edge,M,z,cx,cy,s,not front,shape); out=out*(1-L[...,3:])+L*F([k,k,k,1])
    L=warp(f,M,zs[-1],cx,cy,s,not front,shape); return out*(1-L[...,3:])+L
AMB=np.array([.06,.42,1.45],F); WHT=np.array([.55,.80,1.05],F)
def hud(shape,cx,cy,s,phi,th,t,on,spin,burst):
    """on=켜짐 0~1, spin=누적 회전, burst=찍힌 뒤 밝아짐"""
    im=np.zeros((*shape,3),F); SH=4; tw=2*np.pi
    def line(P,col,w,a): 
        if a>0: cv2.polylines(im_l,[np.int32(np.round(P*2**SH))],False,tuple(float(v) for v in col*a),w,cv2.LINE_AA,SH)
    def arc(r,a0,a1,z,col,w,a,dphi=1.): 
        if a1-a0<.004: return
        M=rmat(phi*dphi,th*dphi); q=np.linspace(a0,a1,max(3,int((a1-a0)*46))); line(proj(np.stack([np.cos(q)*r,np.sin(q)*r,np.full_like(q,z)],1),M,cx,cy,1.),col,w,a)
    def seg(r0,r1,q,z,col,w,a): M=rmat(phi,th); line(proj([[np.cos(q)*r0,np.sin(q)*r0,z],[np.cos(q)*r1,np.sin(q)*r1,z]],M,cx,cy,1.),col,w,a)
    im_l=np.zeros((*shape,3),F); k=s; g=lambda a,b:ss(a,b,on); fl=1+.8*burst
    arc(228*k,-np.pi/2,-np.pi/2+tw*g(0,.45),-10,AMB,2,.75*fl)
    n=120; m=int(n*g(.1,.6))
    for i in range(m): q=spin*.35+i*tw/n; big=i%10==0; seg((236 if big else 239)*k,(252 if big else 246)*k,q,15,WHT if big else AMB,2 if big else 1,(.85 if big else .5)*fl)
    for j in range(3): q=-spin*.9+j*tw/3; arc(264*k,q,q+1.15*g(.25,.7),40,AMB,6,.62*fl); arc(264*k,q+1.27,q+1.27+.42*g(.3,.75),40,AMB,2,.5*fl)
    nb=96                                                        # 목소리처럼 일렁이는 막대
    for i in range(int(nb*g(.35,.85))):
        q=i*tw/nb-np.pi/2; v=abs(np.sin(i*.55+t*3.1)*np.sin(i*.21-t*2.3)*np.sin(i*1.3+t*1.7)); L=3+(17+16*burst)*v; seg(277*k,(277+L)*k,q,65,AMB,2,(.30+.6*v)*fl)
    for j in range(2): q=spin*.55+j*np.pi+.5; e=q+2.2*g(.45,.95); arc(306*k,q,e,95,WHT,2,.55*fl); [cv2.circle(im_l,tuple(int(v*16) for v in proj([[np.cos(u)*306*k,np.sin(u)*306*k,95.]],rmat(phi,th),cx,cy,1.)[0]),int(4.2*16),tuple(float(v) for v in WHT*.9*g(.5,.8)),-1,cv2.LINE_AA,4) for u in(q,e)]
    for j in range(4): q=np.pi/4+j*np.pi/2; w=.17*g(.6,1); arc(321*k,q-w,q+w,120,AMB,3,.8*fl)
    gl=cv2.GaussianBlur(im_l,(0,0),4)*.9+cv2.resize(cv2.GaussianBlur(cv2.resize(im_l,(shape[1]//4,shape[0]//4),interpolation=cv2.INTER_AREA),(0,0),5),(shape[1],shape[0]))*1.1
    return im_l+gl
if __name__=='__main__':
    import time; o=[]
    for phi,th,on,sp,b in((-1.25,.1,.35,1,0),(-.55,-.1,.7,2,0),(.16,-.08,1,3,1),(-.14,.05,1,4,0)):
        t0=time.time(); c=np.full((700,720,3),.008,F); c+=hud((700,720),360,350,1.,phi*.35,th,1.,on,sp,b); L=coin((700,720),360,350,.425,phi,th,-300+on*300); c=c*(1-L[...,3:])+L[...,:3]; print(round(time.time()-t0,2)); o.append((np.clip(c,0,1)**(1/2.2)*255).astype(np.uint8))
    cv2.imwrite('h.jpg',np.vstack([np.hstack(o[:2]),np.hstack(o[2:])]),[1,92])
