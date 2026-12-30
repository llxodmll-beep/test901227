# 장면 그림을 1920x1080 으로 키우고 차량을 떼어 낸다
import cv2,numpy as np,sys
from concurrent.futures import ProcessPoolExecutor
C='../ct/'
SRC=dict(A='s1e/fix.png',B='s1f/out.png',C='s3b/out.png',D='s3a/out.png',E='s2e/out.png',F='s2c/out.png')
def load(k):
    i=cv2.imread(C+SRC[k]); i=cv2.resize(i,(1920,1080),interpolation=cv2.INTER_LANCZOS4)
    b=cv2.GaussianBlur(i,(0,0),1.3); return np.clip(i*1.35-b*.35,0,255).astype(np.uint8)
s=1920/1664
# 차량 상자(원본 1664 좌표): 이름:(x0,y0,x1,y1)
BOX=dict(A=dict(bus=(462,584,908,888),res=(898,482,1168,682),pump=(1178,390,1370,546),van=(1394,318,1522,434)),
 B=dict(van=(222,380,762,878),pump=(774,314,1118,610),res=(1126,226,1396,458),bus=(1384,160,1632,352)),
 C=dict(van=(700,200,1218,730),pump=(1186,284,1398,498),res=(1388,302,1514,446),bus=(1504,300,1634,416)),
 D=dict(van=(384,632,748,896),pump=(812,534,1094,746),res=(1138,432,1376,626),bus=(1398,338,1638,512)))
def seg(a):
    k,n=a; i=load(k); x0,y0,x1,y1=[int(v*s) for v in BOX[k][n]]; p=30
    X0,Y0,X1,Y1=max(0,x0-p),max(0,y0-p),min(1920,x1+p),min(1080,y1+p); c=i[Y0:Y1,X0:X1].copy()
    m=np.zeros(c.shape[:2],np.uint8); cv2.setRNGSeed(1)
    cv2.grabCut(c,m,(x0-X0,y0-Y0,x1-x0,y1-y0),np.zeros((1,65)),np.zeros((1,65)),9,cv2.GC_INIT_WITH_RECT)
    f=((m==1)|(m==3)).astype(np.uint8); f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    q,l,st,_=cv2.connectedComponentsWithStats(f); f=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
    f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); ct,_=cv2.findContours(f,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); f[:]=0; cv2.drawContours(f,ct,-1,1,-1)
    g=np.zeros((1080,1920),np.uint8); g[Y0:Y1,X0:X1]=f*255; cv2.imwrite(f'm_{k}_{n}.png',g); return k,n,int(f.sum())
if __name__=='__main__':
    for k in SRC: cv2.imwrite(f'{k}.png',load(k))
    with ProcessPoolExecutor(4) as e:
        for r in e.map(seg,[(k,n) for k in BOX for n in BOX[k]]): print(r)
    R=[]
    for k in 'ABCD':
        i=cv2.imread(f'{k}.png'); v=(i*.25+np.array([90,0,90])).astype(np.uint8)
        for n in BOX[k]: m=cv2.imread(f'm_{k}_{n}.png',0)>0; v[m]=i[m]
        R.append(cv2.resize(v,(960,540),interpolation=3))
    cv2.imwrite('seg.jpg',np.vstack([np.hstack(R[:2]),np.hstack(R[2:])]),[1,90])
