# 초록 바탕 동작 그림 → 조각(투명 바탕). 크기는 1920x1080 기준
import cv2,numpy as np
from scipy import ndimage as nd
C='../ct/'
def up(p):
    i=cv2.imread(C+p); i=cv2.resize(i,(1920,1080),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(i,(0,0),1.3); return np.clip(i*1.35-b*.35,0,255).astype(np.uint8)
def key(p):
    i=cv2.resize(cv2.imread(C+p),(1920,1080),interpolation=cv2.INTER_LANCZOS4).astype(np.float32); b,g,r=i[...,0],i[...,1],i[...,2]; d=g-np.maximum(r,b)
    a=1-np.clip((d-55)/95,0,1); a=cv2.GaussianBlur(a,(0,0),.7); a=np.clip((a-.18)/.74,0,1)
    n=nd.label(a>.4)[0]; s=np.bincount(n.ravel()); keep=np.isin(n,[k for k in range(1,len(s)) if s[k]>150]); a*=cv2.dilate(keep.astype(np.uint8),np.ones((5,5)))
    rim=cv2.dilate((a<.98).astype(np.uint8),np.ones((9,9)))>0; lim=np.maximum(r,b)+np.where(rim,4,50); g2=np.minimum(g,lim); i[...,1]=g2
    bl=cv2.GaussianBlur(i,(0,0),1.2); i=np.clip(i*1.3-bl*.3,0,255); return i,a.astype(np.float32)
def split(i,a,seeds):   # 겹친 사람을 어두운 테두리를 따라 나눈다. seeds=사람마다 몸 가운데 꺾은선
    m=np.zeros(a.shape,np.int32); m[a<.05]=99
    for k,q in enumerate(seeds): cv2.polylines(m,[np.array(q,np.int32)],False,k+1,14)
    e=cv2.bilateralFilter(i.astype(np.uint8),7,40,5); cv2.watershed(e,m); out=[]
    m2=m.copy(); m2[m2<=0]=0; idx=nd.distance_transform_edt(m2==0,return_distances=False,return_indices=True); m=m2[idx[0],idx[1]]
    lab=np.where(m==99,0,m); idx=nd.distance_transform_edt(lab==0,return_distances=False,return_indices=True); lab=lab[idx[0],idx[1]]
    for k in range(len(seeds)): out.append(a*cv2.GaussianBlur((lab==k+1).astype(np.float32),(0,0),.8))
    return out
def cut(i,a):
    ys,xs=np.nonzero(a>.02); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; return dict(o=(x0,y0),a=a[y0:y1,x0:x1],c=i[y0:y1,x0:x1])
