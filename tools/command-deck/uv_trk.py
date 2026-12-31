"""상자를 앞뒤로 따라간다(LK 점 → 닮음 변환). trk.json = {이름: {낱장: [x0,y0,x1,y1]}}"""
import cv2,numpy as np,json
from concurrent.futures import ProcessPoolExecutor
G=lambda i: cv2.imread(f'fr/{i+1:04d}.jpg',0)
# 이름: (기준 초, 상자, 처음, 끝)
J={'busA':(2.2,(528,672,1045,1012),0,4.35),'busB':(7.0,(1590,160,1895,395),4.25,7.5),'busD':(13.0,(1788,313,1919,450),10.7,13.9),'busE':(17.8,(1630,378,1905,575),14.2,18.8),'busG':(30,(1812,258,1919,368),28.2,32.9),'busJ':(42.0,None,39.5,43.1),'busL':(48,(1292,92,1590,255),46.3,50.6),'busN':(60,(1545,538,1805,715),53.9,59.9),
'hO1':(33.5,None,32.9,35.1),'hB1':(33.5,None,32.9,35.1),'hO2':(36.6,None,35.9,39.4),'hB2':(36.6,None,35.9,37.5),'hB3':(42.8,(1200,60,1535,470),39.6,43.0),'hO3':(40.2,(20,5,350,230),39.6,40.6),'hL':(48,(1565,178,1855,420),46.3,50.6),'hM':(52,(890,262,1040,372),50.7,53.8),'gO':(30,(330,490,430,570),28.3,32.9),'gB':(30,(1140,445,1200,510),28.3,32.9),'kO':(45,(1050,10,1240,240),43.1,46.3),'kF':(45,(575,250,690,420),43.1,46.3)}
def blue(i,x0,x1):
    a=cv2.cvtColor(cv2.imread(f'fr/{i+1:04d}.jpg'),cv2.COLOR_BGR2HSV); m=cv2.inRange(a,(98,120,110),(116,255,255)); m[:, :x0]=0; m[:, x1:]=0; m[620:]=0; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9))); n,l,s,c=cv2.connectedComponentsWithStats(m); k=1+np.argmax([q[4] if q[1]>30 else 0 for q in s[1:]]); x,y,w,h,_=s[k]; return (int(x),int(y),int(x+w),int(y+h))
def run(k):
    tr,B,a,b=J[k]; r=round(tr*30)
    if B is None: B={'hO1':(300,900),'hB1':(1200,1919),'hO2':(250,800),'hB2':(1200,1919),'hM':(700,1250),'busJ':(0,0)}[k]; B=blue(r,*B) if k!='busJ' else (800,460,1045,660)
    if k=='busJ': r=round(42.8*30)
    out={r:list(map(float,B))}
    for st,end in ((1,round(b*30)),(-1,round(a*30))):
        q=np.array(B,float); p=G(r)
        for i in range(r+st,end+st,st):
            if i<0 or i>1822: break
            g=G(i); m=np.zeros_like(p); x0,y0,x1,y1=[int(v) for v in q]; m[max(0,y0):max(0,y1),max(0,x0):max(0,x1)]=255
            if k in('hO1','hB1','hO2','hB2','hB3','hO3','hL','hM','gO','gB','kO','kF'):
                w=(x1-x0)//8; m[:, :x0+w]=0; m[:, x1-w:]=0
            pt=cv2.goodFeaturesToTrack(p,150,.01,4,mask=m) if (m>0).any() else None
            if pt is None or len(pt)<5: out[i]=list(q); p=g; continue
            n,s,_=cv2.calcOpticalFlowPyrLK(p,g,pt,None,winSize=(25,25),maxLevel=4); o=s.ravel()==1; M=None
            if o.sum()>=5: M,_=cv2.estimateAffinePartial2D(pt[o],n[o],ransacReprojThreshold=2)
            if M is not None and .85<np.hypot(M[0,0],M[1,0])<1.18: z=np.hypot(M[0,0],M[1,0]); q=np.array([z*q[0]+M[0,2]-M[1,0]*q[1],z*q[1]+M[1,2]+M[1,0]*q[0],z*q[2]+M[0,2]-M[1,0]*q[1],z*q[3]+M[1,2]+M[1,0]*q[0]])
            out[i]=list(map(float,q)); p=g
    return k,{str(i):[round(v,1) for v in q] for i,q in sorted(out.items())}
with ProcessPoolExecutor(4) as e: R=dict(e.map(run,J))
json.dump(R,open('trk.json','w'))
S=[('busA',.4),('busA',4.1),('busB',4.6),('busB',7.3),('busD',12),('busE',15),('busE',18.4),('busG',29),('busJ',40.3),('busJ',41.5),('busL',50),('busN',54.5),('busN',56.5),('hO1',33),('hO1',34.8),('hO2',36.2),('hO2',38),('hO2',39.3),('hB2',37),('hB3',39.8),('hB3',41),('hL',47),('hL',50),('hM',51),('hM',53.6),('gO',29),('gB',29),('gB',32.5),('kO',43.5),('kF',46)]
W=[]
for k,t in S:
    i=round(t*30); a=cv2.imread(f'fr/{i+1:04d}.jpg'); q=[int(v) for v in R[k][str(i)]]; cv2.rectangle(a,tuple(q[:2]),tuple(q[2:]),(255,255,0),6); a=cv2.resize(a,(380,214)); cv2.putText(a,f'{k} {t}',(5,22),0,.7,(255,255,255),2); W.append(a)
cv2.imwrite('trk.jpg',np.vstack([np.hstack(W[i:i+5]) for i in range(0,30,5)]))
