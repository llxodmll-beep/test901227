import cv2,numpy as np
im=cv2.imread('../mini/obj-p-cmdr.jpg'); h,w=im.shape[:2]
# 배경(옅은 파랑 그라데이션)과의 차이로 대강 잡고 grabCut 으로 다듬음
bg=cv2.GaussianBlur(np.tile(im[:,40:200].mean(axis=1,keepdims=True),(1,w,1)).astype(np.float32),(0,0),9)
d=np.abs(im.astype(np.float32)-bg).max(2); sat=im.max(2).astype(int)-im.min(2)
b=im[:,:,0].astype(int); r_=im[:,:,2].astype(int)
sure=((d>90)|((r_-b)>12)).astype(np.uint8); sure=cv2.morphologyEx(sure,cv2.MORPH_OPEN,np.ones((3,3)))
n,l,st,_=cv2.connectedComponentsWithStats(sure); k=1+st[1:,4].argmax(); x,y,ww,hh=st[k,:4]; print('box',x,y,ww,hh)
m=np.full((h,w),cv2.GC_BGD,np.uint8); m[y-8:y+hh+8,x-8:x+ww+8]=cv2.GC_PR_BGD; m[d>45]=np.where(m[d>45]==cv2.GC_PR_BGD,cv2.GC_PR_FGD,m[d>45]); m[l==k]=cv2.GC_FGD
cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
a=((m==1)|(m==3)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(a); a=(l==1+st[1:,4].argmax()).astype(np.uint8)
inv=1-a; n,l,st,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if st[i,4]<60: a[l==i]=1
a=cv2.erode(a,np.ones((3,3)),iterations=1); A=cv2.GaussianBlur(a.astype(np.float32),(0,0),1.0)
# 가장자리 색은 안쪽 색으로 채워 하늘색 테가 남지 않게
core=cv2.erode(a,np.ones((3,3)),iterations=2); c=im.astype(np.float32)*core[...,None]; ww_=core.astype(np.float32)
for s in (1.2,2.5,5): 
    cb=cv2.GaussianBlur(im.astype(np.float32)*core[...,None],(0,0),s); wb=cv2.GaussianBlur(core.astype(np.float32),(0,0),s); miss=ww_<.5; ok=wb>.02; q=miss&ok; c[q]=cb[q]/wb[q][:,None]; ww_[q]=1
ys,xs=np.where(A>.02); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
o=np.dstack([np.clip(c,0,255),A*255])[y0:y1,x0:x1].astype(np.uint8); print(o.shape); cv2.imwrite('fig.png',o)
t=o.astype(np.float32); al=t[...,3:]/255; cv2.imwrite('figt.jpg',np.hstack([cv2.resize(t[...,:3]*al+np.array(bgc)*(1-al),None,fx=1.4,fy=1.4) for bgc in ((20,19,18),(20,90,240))]))
