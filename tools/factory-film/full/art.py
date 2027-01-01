# 헬멧의 소방새매를 레퍼런스 도안(ref-logo/fire-symbol.png)으로 바꾼다: 예전 로고 지우기 → 금속 배지로 굽기 → 각도에 맞춰 붙이기
import cv2,numpy as np
F=np.float32
s=cv2.imread('../fsym.png',-1).astype(F); q=s[...,3:]/255; s[...,:3]=s[...,:3]*q+255*(1-q); s[...,3]=np.clip((250-s[...,:3].min(2))/120,0,1)*255; K=3
s=cv2.resize(s,None,fx=K,fy=K,interpolation=3); A=np.clip(s[...,3]/255,0,1); ink=np.clip((150-s[...,2])/110,0,1)*(A>.5); fill=(A>.5)&(ink<.5)
d=cv2.distanceTransform(fill.astype(np.uint8),2,5); h=np.minimum(d,17)**.75; h=cv2.GaussianBlur(h.astype(F),(0,0),2.6)
gx=cv2.Sobel(h,5,1,0,ksize=3)/8; gy=cv2.Sobel(h,5,0,1,ksize=3)/8; lit=np.clip(.72-1.7*(gx*.55+gy*.85)*1.0,0,1.25)
dk,md,hi=[np.array(c,F) for c in((10,92,172),(40,196,254),(170,242,255))]
t=lit[...,None]; col=np.where(t<.62,dk+(md-dk)*(t/.62),md+(hi-md)*np.clip((t-.62)/.5,0,1)); col=col*(1-ink[...,None]*.66)+np.array((6,36,78),F)*ink[...,None]*.66
H,W=A.shape
#        왼 날개 끝, 오른 날개 끝, 위, 아래 (예전 로고에서 잰 자리)
