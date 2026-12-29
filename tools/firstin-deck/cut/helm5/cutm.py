"""자홍 바탕 → 투명(가장자리 자홍 물 빼기). 결과 = 미리 곱하지 않은 RGBA"""
import cv2,numpy as np
from PIL import Image
def cut(p):
    a=np.asarray(Image.open(p).convert('RGB')).astype(np.float32);r,g,b=a[...,0],a[...,1],a[...,2]
    m=np.minimum(r,b)-g                      # 자홍 정도: 바탕 255, 대원 0 안팎
    al=1-np.clip((m-24)/190,0,1);al[al>.94]=1;al[al<.06]=0
    c=np.where(al[...,None]>0,(a-np.float32([255,0,255])*(1-al[...,None]))/np.maximum(al[...,None],.08),0).clip(0,255)
    k=np.minimum(c[...,0],c[...,2])-c[...,1]; near=cv2.dilate((al<.98).astype(np.uint8),np.ones((5,5)))>0; s=np.where(near,np.clip(k,0,None),0); c[...,0]-=s*.9;c[...,2]-=s*.9
    n,l,st,_=cv2.connectedComponentsWithStats((al>.3).astype(np.uint8)); 
    for i in range(1,n):
        if st[i,4]<400: al[l==i]=0
    return np.dstack([c,al*255]).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]: Image.fromarray(cut(n+'/out.png')).save('S_%s.png'%n)
