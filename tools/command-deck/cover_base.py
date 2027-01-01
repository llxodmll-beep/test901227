import sys; sys.argv=['x','lg/hawk.png']
import cv2,numpy as np
t=open('/tmp/claude-0/s/181949613437/scratchpad/cv/logo.py').read(); i=t.index("for k in 'ab':"); exec(t[:i])
f=1671/1700
D=[(550,355,130,130,(355/560*620),(1062-740)/560*620,92*.95,-3)]+[D['a'][2],D['a'][3]]
I=cv2.imread(SP+'cv/c1/out.png'); print(I.shape); I=cv2.resize(I,None,fx=U,fy=U,interpolation=cv2.INTER_LANCZOS4)
for X,Y,W,Hh,cx,cy,d,t in D: c=((X+cx*W/620)*U,(Y+cy*Hh/620)*U); r=d*W/620*U; q=np.tan(np.radians(t)); I=door(I,None,None,c,(r*.97,r*.97*q),(0,r*1.04),blur=.3)
for X,Y,W,Hh,cx,cy,w in H['a']:
    g=W/620*U; c=(X*U+cx*g,Y*U+cy*g); b=(int(c[0]-w*.62*g),int(c[1]-w*.42*g),int(w*1.24*g),int(w*.84*g)); gold(I,b); put(I,HK,c,w*g)
# 왼쪽 제목 자리를 넓히려고 오른쪽 위를 붙잡고 96%로 줄이고, 아래 바닥과 왼쪽 하늘만 늘여 채운다
W_,H_=1920,1080; S=.96; hs,ws=I.shape[:2]; y=np.arange(H_,dtype=np.float32); x=np.arange(W_,dtype=np.float32)
kx=ws/W_; ky=hs/H_; y0=930*S; sy=np.where(y<=y0,y/S,930+(y-y0)*(H_-930)/(H_-y0)); sx=W_-(W_-x)/S; L=400.; x0=W_-(W_-L)*S; sx=np.where(x<x0,x*L/x0,sx)
mx,my=np.meshgrid(sx*kx+.5*kx-.5,sy*ky+.5*ky-.5); J=cv2.remap(cv2.GaussianBlur(I,(0,0),.35),mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE); cv2.imwrite(SP+'cv/base.png',J)
G=np.uint8((J[...,1]>170)&(J[...,0]<110)&(J[...,2]<110)); ys,xs=np.where(G); print('모니터',xs.min(),xs.max(),ys.min(),ys.max())
cv2.imwrite(SP+'out/k.jpg',J,[1,92])
