# 입체 메달 로고 + 자비스식 고리(주황). 모두 직접 계산해 그린다
import numpy as np,cv2
F=np.float32
def ss(a,b,t): x=np.clip((t-a)/(b-a),0,1); return x*x*(3-2*x)
def rd(p): i=cv2.imread(p,-1).astype(F); a=i[...,3:]/255; return np.dstack([(i[...,:3]/255)**2.2*a,a])
LG=rd('logo.png'); hh,ww=LG.shape[:2]; CX,CY,R0=ww/2,hh/2,472.
yy,xx=np.mgrid[0:hh,0:ww].astype(F); RR=np.hypot(xx-CX,yy-CY); al=np.clip(R0-3-RR,0,1); LG=np.dstack([LG[...,:3]*al[...,None],al]).astype(F)
lum=cv2.cvtColor(np.clip(LG[...,:3],0,1)**F(1/2.2),cv2.COLOR_BGR2GRAY)
# 높낮이: 색 조각마다 가장자리를 둥글게 깎아 도드라지게(결 · 홈 없이 매끈하게)
G=lambda a,k:cv2.GaussianBlur(a,(0,0),k)
def dome(m,w,h): d=np.clip(cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)/w,0,1); return G(np.sqrt(1-(1-d)**2).astype(F),1.3)*h
def ring(c,w,h): return h*np.sqrt(np.clip(1-((RR-c)/w)**2,0,1))
_g=np.clip(LG[...,:3],0,1)**F(1/2.2); _c=cv2.bilateralFilter(_g.astype(F),9,.08,5); LG=np.dstack([_c**2.2,al]).astype(F); lum=cv2.cvtColor(_c.astype(F),cv2.COLOR_BGR2GRAY); hsv=cv2.cvtColor(_c.astype(F),cv2.COLOR_BGR2HSV)
CHR=np.clip(1-np.abs(RR-461)/13,0,1); CHR=np.clip(CHR*4,0,1); CH2=np.clip((1-np.abs(RR-331)/9)*4,0,1)          # 바깥 · 안쪽 금속 고리
band=(RR>342)&(RR<447); art=RR<321
LET=((lum>.45)&band).astype(F); MET=((lum>.60)&(hsv[...,1]<.2)&art).astype(F); RED=((hsv[...,1]>.6)&(hsv[...,2]>.6)&art).astype(F); SUIT=((hsv[...,1]>.2)&(hsv[...,1]<=.6)&(lum>.3)&art).astype(F); BLK=((lum<.12)&art).astype(F)
hgt=dome(LET,9,11)+dome(MET,10,9)+dome(RED,9,6)+dome(SUIT,14,5)+dome(BLK,26,11)+ring(461,13,20)+ring(331,10,13)
hgt=G(hgt.astype(F),.9); gx=cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=3)/8; nz=1/np.sqrt(1+(gx*1.25)**2+(gy*1.25)**2); NX,NY=-gx*1.25*nz,-gy*1.25*nz
SHD=np.exp(-np.clip(G(hgt,9)-hgt,0,9)*.10)          # 도드라진 것 둘레의 옅은 그늘
MM=np.clip(CHR+CH2+G(LET,.8)+G(MET,.8)*.55,0,1)*al; ENA=np.clip(1-MM,0,1)*al
def env(rx,ry):                   # 비치는 둘레: 위는 밝은 조명 두 줄, 가운데는 어둡고, 아래는 불빛
    y=-ry; sky=.03+1.15*np.exp(-((y-.62)/.20)**2)+.55*np.exp(-((y-.12)/.07)**2)+.25*np.clip(y,0,1); side=.55*np.exp(-((rx+.62)/.16)**2)+.30*np.exp(-((rx-.70)/.12)**2); o=(sky+side)[...,None]*np.array([1.05,1.0,.95],F); return o+(np.exp(-((y+.62)/.28)**2)*.75)[...,None]*np.array([.06,.36,1.0],F)
def face(phi,th,sweep):
    """기울기에 따라 반사가 미끄러지는 앞면"""
    nx=NX*np.cos(phi)+nz*np.sin(phi); n3=nz*np.cos(phi)-NX*np.sin(phi); ny=NY*np.cos(th)-n3*np.sin(th); n3=n3*np.cos(th)+NY*np.sin(th); k=2*np.clip(n3,0,1); rx,ry=nx*k*.98,ny*k*.98
    lx,ly,lz=-.50,-.62,.60; d=np.clip(nx*lx+ny*ly+n3*lz,0,1); hx,hy,hz=lx,ly,lz+1; n=np.sqrt(hx*hx+hy*hy+hz*hz); q=np.clip((nx*hx+ny*hy+n3*hz)/n,0,1); fx,fy,fz=np.sin(phi),-np.sin(th)*np.cos(phi),np.cos(phi)*np.cos(th); q0=max((fx*hx+fy*hy+fz*hz)/n,0); sp=np.clip(q**60-.94*q0**60,0,1); d=np.clip(d+.60-(fx*lx+fy*ly+fz*lz),0,1.1); base=LG[...,:3]
    met=np.clip(env(rx,ry),0,2.2)*(.30+.85*np.maximum(base.mean(2),.35*(CHR+CH2)))[...,None]+base*(.42*(1-np.clip(CHR+CH2,0,1))+.10)[...,None]; ena=base*(.52+.85*d)[...,None]+(sp*.55)[...,None]*np.array([.85,.95,1.],F)
    gl=np.clip(1-((xx-CX+R0*.18+phi*520)**2/(R0*1.02)**2+(yy-CY+R0*.98)**2/(R0*.92)**2),0,1)**.5*np.clip((RR<446)*1.,0,1); ena+=(G(gl.astype(F),5)*.030)[...,None]*np.array([1.,.95,.9],F)      # 매끈한 유리질 윗면 반사
    o=(met*MM[...,None]+ena*ENA[...,None])*(.45+.55*SHD)[...,None]
    u=(xx-CX)*.86+(yy-CY)*.5; g=np.exp(-((u-sweep)/60)**2)+.45*np.exp(-((u-sweep+130)/18)**2); o+=(g*al*(.05+.55*MM))[...,None]*np.array([.80,.92,1.],F)
    return np.dstack([np.maximum(o,0),al]).astype(F)
def rmat(phi,th): c,s=np.cos(phi),np.sin(phi); C,S=np.cos(th),np.sin(th); return np.array([[1,0,0],[0,C,-S],[0,S,C]])@np.array([[c,0,s],[0,1,0],[-s,0,c]])
D=1500.
def proj(P,M,cx,cy,s): Q=np.asarray(P)@M.T; k=D/(D-Q[...,2]); return np.stack([cx+Q[...,0]*k*s,cy+Q[...,1]*k*s],-1)
def warp(L,M,z,cx,cy,s,mir,shape):
    e=R0; src=F([[CX-e,CY-e],[CX+e,CY-e],[CX+e,CY+e],[CX-e,CY+e]]); u=-1 if mir else 1; dst=proj([[-e*u,-e,z],[e*u,-e,z],[e*u,e,z],[-e*u,e,z]],M,cx,cy,s).astype(F)
    return np.maximum(cv2.warpPerspective(L,cv2.getPerspectiveTransform(src,dst),(shape[1],shape[0]),flags=cv2.INTER_AREA if s>.6 else cv2.INTER_LINEAR),0)
_b={}
def coin(shape,cx,cy,s,phi,th,sweep):
    """두께 있는 메달. 돌려준 값 = 곱해진 색+투명도"""
    M=rmat(phi,th); T=62.; front=(M@np.array([0,0,1.]))[2]>0; f=face((phi+np.pi/2)%np.pi-np.pi/2,th,sweep); f=cv2.GaussianBlur(f,(0,0),.36/s) if s<.8 else f
    zs=np.linspace(-T/2,T/2,int(max(6,T*s*1.6))); zs=zs if front else zs[::-1]; out=np.zeros((*shape,4),F); e=np.dstack([al,al,al,al]); e=cv2.GaussianBlur(e,(0,0),.36/s) if s<.8 else e
    ang=np.arctan2(yy-CY,xx-CX); a0=np.arctan2(-.62,-.52); w=(.06+.75*np.clip(np.cos(ang-a0),0,1)**2+.05+.22*np.clip(np.cos(ang-a0-2.6),0,1)**6); edge=(e*np.dstack([w*.80,w*.90,w,np.ones_like(w)])).astype(F)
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
