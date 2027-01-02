import cv2,numpy as np
F=np.float32; L=cv2.imread('/home/user/wt-fix/taestep/media/ref-logo/incheon-119.png',-1)
def go(f,o,sc,q,c,r,hx):      # q = 앞문의 노란 칸, c = 로고 가운데, hx = 손잡이 자리
    I=cv2.imread(f); k=4; B=cv2.resize(I,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); J=F(B); q=np.int32([[x*k,y*k] for x,y in q]); m=np.zeros(B.shape[:2],np.uint8); cv2.fillPoly(m,[q],255); m[:,int(hx[0]*k):int(hx[1]*k)]=0; x0,y0,w,h=cv2.boundingRect(q)
    for x in (range(x0,x0+w) if w>8 else []):
        ys=np.where(m[:,x])[0]
        if len(ys)<3: continue
        a,b=J[ys[0]-10:ys[0]-4,x].mean(0),J[ys[-1]+4:ys[-1]+10,x].mean(0); t=np.linspace(0,1,len(ys))[:,None]; B[ys,x]=np.uint8(np.clip(a*(1-t)+b*t,0,255))
    R=int(r*k); g=cv2.resize(L,(int(2*R*.94),int(2*R*L.shape[0]/L.shape[1])),interpolation=cv2.INTER_AREA); gh,gw=g.shape[:2]; yy,xx=np.mgrid[0:gh,0:gw]; a=np.clip(.9*min(gw,gh)/2-np.hypot(xx-gw/2+.5,yy-gh/2+.5)*1.0+.5,0,1)[...,None].astype(F); x,y=int(c[0]*k-g.shape[1]/2),int(c[1]*k-g.shape[0]/2); s=B[y:y+g.shape[0],x:x+g.shape[1]]; s[:]=np.uint8(F(s)*(1-a)+F(g[...,:3])*.95*a)
    O=cv2.resize(B,(I.shape[1],I.shape[0]),interpolation=cv2.INTER_AREA); M=np.zeros(I.shape[:2],F); cv2.circle(M,tuple(map(int,c)),int(r*3.2),1,-1); M=cv2.GaussianBlur(M,(0,0),2)[...,None]; O=np.uint8(F(O)*M+F(I)*(1-M)); cv2.imwrite(o,O); return O

import sys
a=go('h26/p2y/out.png','h26/p2f.png',0,[(604.7,978.6),(633.3,975),(633.3,990.6),(604.7,991.4)],(616,983),10,(629,633)); a=go('h26/p2f.png','h26/p2f.png',0,[(0,0),(1,0),(1,1)],(564,1195),16.5,(0,1))
if __name__=='__main__': z=lambda x,y,r:cv2.resize(a[y-r:y+r,x-r:x+r],(700,700),interpolation=cv2.INTER_CUBIC); cv2.imwrite('out/k.jpg',np.hstack([z(630,970,60),z(550,1185,90)]),[1,93])
b=go('h26/p2l/out.png','h26/p2lf.png',0,[(895.5,644),(924.5,641.8),(924.5,652.2),(895.5,655.2)],(906.3,648),8.8,(918.6,924)); b=go('h26/p2lf.png','h26/p2lf.png',0,[(0,0),(1,0),(1,1)],(938,800),11.5,(0,1))
