import cv2,numpy as np
F=np.float32
def al(img,ref,mask=None):      # img 를 ref 자리에 맞춘다
    g=lambda x:cv2.cvtColor(x,6); o=cv2.SIFT_create(6000); k1,d1=o.detectAndCompute(g(img),None); k2,d2=o.detectAndCompute(g(ref),mask)
    m=[a for a,b in cv2.BFMatcher().knnMatch(d1,d2,k=2) if a.distance<.72*b.distance]; A=F([k1[i.queryIdx].pt for i in m]); B=F([k2[i.trainIdx].pt for i in m]); M,ok=cv2.findHomography(A,B,cv2.RANSAC,3); ok=ok.ravel()>0
    e=np.linalg.norm(cv2.perspectiveTransform(A[ok][None],M)[0]-B[ok],axis=1); print('짝',len(m),ok.sum(),'어긋남',e.mean().round(2),e.max().round(2)); return M
a=cv2.imread('out/end16.png'); pad=cv2.imread('s16/pad.png'); o=cv2.imread('s16/out1/out.png'); mk=np.zeros((1080,1920),np.uint8); mk[110:940,10:1510]=255
M=al(o,pad,mk); O=cv2.warpPerspective(o,M,(1920,1080),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
E=np.zeros((1080,1920),F); E[96:960,0:1536]=1; Y,X=np.mgrid[0:1080,0:1920].astype(F); E*=np.clip((Y-98)/40,0,1)*np.clip((956-Y)/40,0,1)*np.clip((1532-X)/50,0,1)
d=[np.median((F(pad)-F(O))[E>.99].reshape(-1,3),0)]; print('색 차이',d)
P=F(O)*(1-E[...,None])+F(pad)*E[...,None]
# 공장 안 · 불 · 연기
cr=cv2.imread('s16/crop.png'); c=cv2.imread('s16/cut1/out.png'); M2=al(c,cr); S=920*.8/1672; T=F([[S,0,640*.8],[0,S,96+60*.8],[0,0,1]])@F(M2); big=4; C=cv2.warpPerspective(c,T,(1920,1080),flags=cv2.INTER_AREA if False else cv2.INTER_LINEAR)
C2=cv2.resize(cv2.warpPerspective(c,np.diag(F([2,2,1]))@T,(3840,2160),flags=cv2.INTER_LANCZOS4),(1920,1080),interpolation=cv2.INTER_AREA); cv2.imwrite('s16/C.png',C2); cv2.imwrite('s16/P0.png',np.uint8(np.clip(P,0,255)))
import cv2,numpy as np
F=np.float32; S='s16/'; P=F(cv2.imread(S+'P0.png')); C=F(cv2.imread(S+'C.png')); q=lambda x,y:(512+x*.8*920/1672,144+y*.8*920/1672)   # 그림 좌표 → 장 좌표
def pg(p,b):
    m=np.zeros((1080,1920),np.uint8); cv2.fillPoly(m,[np.int32([q(*a) for a in p])],255,cv2.LINE_AA); return cv2.GaussianBlur(F(m)/255,(0,0),b)
# 지붕 안쪽 · 불 · 연기 · 창만 새 그림. 문 안의 물줄기 · 사람 · 땅은 원래 장면
roof=pg([(262,452),(1060,370),(1400,350),(1630,520),(1060,700),(975,700),(960,655),(370,770)],1.6)
win=pg([(1060,560),(1350,540),(1350,690),(1180,745),(1060,760)],3)
E=np.maximum(roof,win)
lum=cv2.cvtColor(np.uint8(C),6).astype(F); d=np.abs(C-P).mean(2); sky=pg([(980,-20),(1680,-20),(1680,330),(1420,420),(1060,430)],14); sm=sky*np.clip((105-cv2.GaussianBlur(lum,(0,0),7))/38,0,1); E=np.maximum(E,cv2.GaussianBlur(np.float32(sky),(0,0),3))
Z=C*E[...,None]+P*(1-E[...,None])
# 옛 작은 연기 자리는 새 연기가 덮는다. 연기를 그림 밖까지 이어 준다
cv2.imwrite(S+'plate.png',np.uint8(np.clip(Z,0,255))); b=(slice(0,620),slice(480,1500)); cv2.imwrite('out/k.jpg',np.vstack([cv2.resize(np.uint8(np.clip(Z,0,255)),(1600,900)),cv2.resize(np.uint8(np.clip(Z[b],0,255)),(1600,973))]),[1,93])
