# 로고 안쪽 균형: 바깥 원 · 안쪽 원의 중심을 하나로, 글자는 한 자씩 떼어 띠 한가운데 · 같은 간격으로 다시 놓는다 (글자 모양과 그림은 원본 그대로)
import cv2,numpy as np
S=1000; C=S/2; R0=472.; RM=394.
i=cv2.imread('lo.png',-1).astype(np.float32); h,w=i.shape[:2]; a=(i[...,3]>128).astype(np.uint8)
def ell(m): c=max(cv2.findContours(m.astype(np.uint8),0,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea); return cv2.fitEllipse(cv2.convexHull(c))
def box(m): x,y=np.where(m.any(0))[0],np.where(m.any(1))[0]; return x[0],x[-1]+1,y[0],y[-1]+1
def norm(m,r):       # 그 원을 가운데 · 정원으로 옮기는 변환
    x0,x1,y0,y1=box(m); sx,sy=2*r/(x1-x0),2*r/(y1-y0); return np.float32([[sx,0,C-sx*(x0+x1-1)/2],[0,sy,C-sy*(y0+y1-1)/2]])
Mo=norm(a,R0); O=cv2.warpAffine(i[...,:3],Mo,(S,S),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255)
yy,xx=np.mgrid[0:S,0:S].astype(np.float32); R=np.hypot(xx-C,yy-C); g=O.max(2)
blk=((g<60)&(R<460)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(blk); band=(l==l[int(C),int(C+396)]).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(((band==0)&(R<455)).astype(np.uint8)); inn=l==l[int(C),int(C+325)]
b=box(inn); print('안쪽 원: 중심 어긋남',((b[0]+b[1]-1)/2-C,(b[2]+b[3]-1)/2-C),'지름',b[1]-b[0],b[3]-b[2])
rin=340.; Mi=norm(inn,rin); A=cv2.warpAffine(O,Mi,(S,S),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255)
# 글자: 낱자 조각을 각도로 묶어 음절로
T=np.where((R>343)&(R<447)&~cv2.dilate(inn.astype(np.uint8),np.ones((5,5))).astype(bool),g,0); T[T<14]=0; m=T>70
def syl(top,k):
    ang=np.degrees(np.arctan2(xx-C,(C-yy) if top else (yy-C))); s=m&((yy<C) if top else (yy>C)); H=np.zeros(1800,int); q=((ang[s]+90)*10).astype(int); np.add.at(H,q.clip(0,1799),1); on=np.where(H>0)[0]; cut=np.where(np.diff(on)>1)[0]; gaps=sorted(sorted(cut,key=lambda c:-(on[c+1]-on[c]))[:k-1]); e=[on[0]]+[v for c in gaps for v in(on[c],on[c+1])]+[on[-1]]; e=np.array(e).reshape(-1,2)/10-90
    out=[]
    for j in range(k):
        lo=-90 if j==0 else (e[j-1][1]+e[j][0])/2; hi=90 if j==k-1 else (e[j][1]+e[j+1][0])/2; r=R[s&(ang>=lo)&(ang<hi)]; out.append((e[j][0],e[j][1],lo,hi,r.min(),r.max(),ang))
    return out
new=np.zeros((S,S),np.float32); dv=[]
def tilt(P,deg):      # 획의 방향으로 글자가 띠에 바로 서 있는지 잰다(도)
    G=cv2.GaussianBlur(P,(0,0),1.2); gx,gy=cv2.Sobel(G,5,1,0),cv2.Sobel(G,5,0,1); m_=np.hypot(gx,gy); th=np.degrees(np.arctan2(gy,gx))-deg; th=(th+45)%90-45; k=(np.abs(th)<9)&(m_>m_.max()*.35)
    for _ in range(6): c=np.average(th[k],weights=m_[k]); k=(np.abs(th-c)<4)&(m_>m_.max()*.35)
    return float(c)
def put(top,k,span):
    L=syl(top,k); wd=[(q[1]-q[0])*78/(75 if top else 82.6) for q in L]; gap=(span-sum(wd))/(k-1); p=-span/2
    print('위' if top else '아래','음절 너비',np.round(wd,1),'원래 사이',np.round([L[j+1][0]-L[j][1] for j in range(k-1)],1),'→',round(gap,2),'| 원래 높이 가운데',[round((q[4]+q[5])/2,1) for q in L],'글자 키',[round(q[5]-q[4]) for q in L])
    for q,v in zip(L,wd):
        ac=(q[0]+q[1])/2; an=p+v/2; p+=v+gap; rc=(q[4]+q[5])/2; piece=np.where((q[6]>=q[2])&(q[6]<q[3])&((yy<C) if top else (yy>C)),T,0).astype(np.float32)
        sg=1 if top else -1; tl=tilt(piece,ac*sg); dv.append(round(tl,1)); ro=np.radians((an-ac)*sg-tl); z=78/(75 if top else 82.6); u=np.array([np.sin(np.radians(ac)),-sg*np.cos(np.radians(ac))])*rc; v2=np.array([np.sin(np.radians(an)),-sg*np.cos(np.radians(an))])*RM; c,s=np.cos(ro)*z,np.sin(ro)*z; Q=np.array([[c,-s],[s,c]]); t=v2-Q@u+C-Q@np.array([C,C]); new[:]=np.maximum(new,cv2.warpAffine(piece,np.float32(np.c_[Q,t]),(S,S),flags=cv2.INTER_CUBIC))
put(True,6,79.); put(False,8,104.); print('글자마다 틀어져 있던 각도',dv)
new=new.clip(0,255); aa=lambda r:np.clip(r-R+.5,0,1)[...,None]
out=np.full((S,S,3),165,np.float32); out=out*(1-aa(450))+0; out=np.maximum(out,(new*(R<450))[...,None]); out=out*(1-aa(rin))+165*aa(rin); out=out*(1-aa(rin-18))+A*aa(rin-18)
al=np.clip(R0-R+.5,0,1)*255; cv2.imwrite('logo.png',np.dstack([out,al]).clip(0,255).astype(np.uint8))
# 다시 재기
M=(new>110); an=np.degrees(np.arctan2(xx-C,C-yy)); t_=M&(yy<C); b_=M&(yy>C); ab=np.degrees(np.arctan2(xx-C,yy-C))
for nme,s,q in(('위',t_,an),('아래',b_,ab)): print(nme,'각도',q[s].min().round(1),q[s].max().round(1),'반지름',R[s].min().round(1),R[s].max().round(1))
k=np.full((S,S,3),90.); f=al[...,None]/255; v=(out*f+k*(1-f)).astype(np.uint8); cv2.line(v,(500,0),(500,999),(255,200,0),1); cv2.circle(v,(500,500),394,(255,200,0),1); cv2.imwrite('l.jpg',v)
