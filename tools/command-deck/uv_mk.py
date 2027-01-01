import cv2,numpy as np
M='/home/user/wt-fix/taestep/media/ref-logo/'
def cutwhite(f,up):
    a=cv2.imread(f); a=cv2.resize(a,None,fx=up,fy=up,interpolation=cv2.INTER_LANCZOS4); m=np.zeros((a.shape[0]+2,a.shape[1]+2),np.uint8); g=a.copy()
    for p in ((0,0),(a.shape[1]-1,0),(0,a.shape[0]-1),(a.shape[1]-1,a.shape[0]-1)): cv2.floodFill(g,m,p,(0,0,0),(14,)*3,(14,)*3,8|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
    return a,255-m[1:-1,1:-1]
a,m=cutwhite(M+'incheon-119.png',4); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); p=24
a=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_CONSTANT,value=(255,)*3); m=cv2.copyMakeBorder(m,p,p,p,p,cv2.BORDER_CONSTANT,value=0)
y,x=np.where(m>0); r=cv2.dilate(m,cv2.getStructuringElement(2,(29,29))); w=m[...,None]/255.; o=a*w+255*(1-w); o=np.dstack([o,cv2.GaussianBlur(r,(0,0),1.2)]); cv2.imwrite('inc.png',o[y.min()-16:y.max()+16,x.min()-16:x.max()+16])
# 새매: 원본 선을 그대로 두고 금빛 양각으로
a,m=cutwhite(M+'fire-symbol.png',2); p=16; a=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_CONSTANT,value=(255,)*3); m=cv2.copyMakeBorder(m,p,p,p,p,cv2.BORDER_CONSTANT,value=0)
yl=np.clip((a[...,2].astype(float)-90)/130,0,1)*(m>0)      # 1=금색 면, 0=선
h=cv2.GaussianBlur(yl,(0,0),3.5)+.6*cv2.GaussianBlur((m>0).astype(float),(0,0),9); gx=cv2.Sobel(h,6,1,0,ksize=5)/24; gy=cv2.Sobel(h,6,0,1,ksize=5)/24
lit=np.clip(.80-(gx*-.5+gy*-.9)*-2.4,.45,1.35); H=a.shape[0]; lit*=np.linspace(1.08,.9,H)[:,None]
g=np.array([62,205,262.]); dk=np.array([20,70,118.]); c=g*lit[...,None]; c+=np.clip(lit-1.05,0,1)[...,None]*np.array([150,70,20]); c=c*yl[...,None]+dk*(1-yl[...,None])
cv2.imwrite('hawk.png',np.dstack([np.clip(c,0,255),cv2.GaussianBlur(m,(0,0),1)]))
b=np.full((420,1500,3),(170,90,30),np.uint8)
for f,x in (('inc.png',20),('hawk.png',460)):
    q=cv2.imread(f,-1).astype(float); s=380/q.shape[0] if 'inc' in f else 1000/q.shape[1]; q=cv2.resize(q,None,fx=s,fy=s,interpolation=3)[:400]; w=q[...,3:]/255; b[10:10+q.shape[0],x:x+q.shape[1]]=b[10:10+q.shape[0],x:x+q.shape[1]]*(1-w)+q[...,:3]*w
cv2.imwrite('../out/k.jpg',b)
