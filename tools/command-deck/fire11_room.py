import cv2,numpy as np
from PIL import Image
S='/tmp/claude-0/s/181949613437/scratchpad/'; R=np.array(Image.open(S+'med/command-s-how-room-a.webp').convert('RGBA')); B=R[...,2::-1].copy()
ow=cv2.imread(S+'ak/who-b.png'); nw=cv2.imread(S+'ak/o_who/0000.jpg'); oa=cv2.imread(S+'ak/med_ask.png'); na=cv2.imread(S+'ak/o_ask/0000.jpg')
def fit(old,part,reg,scales):   # old 의 part(분수) 조각을 reg 안에서 찾는다
    best=(-1,)
    H,W=old.shape[:2]; x0,y0,x1,y1=[int(v*q) for v,q in zip(part,(W,H,W,H))]
    for s in scales:
        t=cv2.resize(old[y0:y1,x0:x1],None,fx=s,fy=s,interpolation=cv2.INTER_AREA); a=B[reg[1]:reg[3],reg[0]:reg[2]]
        if t.shape[0]>=a.shape[0] or t.shape[1]>=a.shape[1]: continue
        m=cv2.matchTemplate(a,t,cv2.TM_CCOEFF_NORMED); _,v,_,p=cv2.minMaxLoc(m)
        if v>best[0]: best=(v,s,reg[0]+p[0]-x0*s,reg[1]+p[1]-y0*s)
    return best
def rep(old,new,f,rect,th=46):
    v,s,ox,oy=f; x0,y0,x1,y1=rect; A=np.float32([[s,0,ox],[0,s,oy]]); g=lambda I:cv2.warpAffine(cv2.GaussianBlur(I,(0,0),.42/s),A,(B.shape[1],B.shape[0]),flags=cv2.INTER_LINEAR).astype(np.float32)
    o,n=g(old),g(new); d=np.abs(cv2.GaussianBlur(B.astype(np.float32),(0,0),1)-cv2.GaussianBlur(o,(0,0),1)).max(2); return o,n,d
f=fit(ow,(.45,.1,.9,.85),(200,40,700,365),np.arange(.235,.262,.001)); print('큰 화면',f)
f1=fit(ow,(.3,.2,.95,.8),(795,205,970,325),np.arange(.06,.12,.001)); print('1',f1)
f2=fit(oa,(.3,.3,.8,.9),(985,205,1175,325),np.arange(.07,.2,.002)); print('2',f2)
cv2.imwrite(S+'out/k.jpg',cv2.resize(B[30:340,190:1400],None,fx=1.5,fy=1.5))
sf=cv2.SIFT_create(4000)
def hom(old,rect):
    k1,d1=sf.detectAndCompute(cv2.cvtColor(cv2.resize(old,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),6),None); x0,y0,x1,y1=rect; c=cv2.resize(B[y0:y1,x0:x1],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC); k2,d2=sf.detectAndCompute(cv2.cvtColor(c,6),None)
    m=[a for a,b in cv2.BFMatcher().knnMatch(d1,d2,k=2) if a.distance<.75*b.distance]; p=np.float32([k1[a.queryIdx].pt for a in m])*2; q=np.float32([k2[a.trainIdx].pt for a in m])/3+[x0,y0]; A,i=cv2.estimateAffine2D(p,q,ransacReprojThreshold=1.2); print('맞은 점',len(m),int(i.sum()),A.round(3).tolist()); return A
for rect in ((215,53,685,345),(802,214,963,320)):
    A=hom(ow,rect); s=A[0,0]; n=cv2.warpAffine(cv2.GaussianBlur(nw,(0,0),.42/s),A,(B.shape[1],B.shape[0]),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); m=np.zeros(ow.shape[:2],np.float32); m[:600,870:]=1; m=cv2.GaussianBlur(cv2.copyMakeBorder(m,60,60,60,60,cv2.BORDER_REPLICATE),(0,0),12)[60:-60,60:-60]; m=cv2.warpAffine(m,A,(B.shape[1],B.shape[0]),borderMode=cv2.BORDER_REPLICATE); z_=np.zeros_like(m); z_[rect[1]:rect[3],rect[0]:rect[2]]=1; q=A@np.float32([[0,1920],[0,1080],[1,1]]); print(q.round(1).tolist()); z_[:60,:588]=0 if rect[0]<300 else z_[:60,:588]; z_=cv2.GaussianBlur(z_,(0,0),.6); m=(m*z_)[...,None]; B=np.uint8(np.clip(B*(1-m)+n*m,0,255))
R[...,2::-1]=B; Image.fromarray(R).save(S+'med/command-s-how-room-b.webp',quality=90,method=6); cv2.imwrite(S+'out/k.jpg',cv2.resize(B[30:340,190:1400],None,fx=1.5,fy=1.5))
