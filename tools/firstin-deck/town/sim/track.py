"""움직이는 영상에서 불 난 창의 네 모서리를 따라간다. python3 track.py <영상> <나올 json> <시작 장> <끝 장> x,y x,y x,y x,y  (끝 < 시작이면 거꾸로)"""
import sys,cv2,json,numpy as np
v=cv2.VideoCapture(sys.argv[1]);s,e=int(sys.argv[3]),int(sys.argv[4]);Q=np.float32([[float(t) for t in p.split(',')] for p in sys.argv[5:9]]);a,b=min(s,e),max(s,e);v.set(1,a);G=[v.read()[1] for _ in range(b-a+1)];G=[cv2.cvtColor(g,6) for g in G];st=1 if e>s else -1;out={s:Q.tolist()}
f=s;H0=np.eye(3)
while f!=e:
    # 창 둘레 앞면: 창 너비의 두 배쯤까지. 연기 · 불 자리는 뺀다
    c=Q.mean(0);w=np.linalg.norm(Q[1]-Q[0]);h=np.linalg.norm(Q[3]-Q[0]);ex=(Q[1]-Q[0]);ey=(Q[3]-Q[0]);m=np.zeros_like(G[0]);P=lambda x,y:Q[0]+ex*x+ey*y
    cv2.fillPoly(m,[np.int32([P(-.35,-1.9),P(1.02,-1.9),P(1.02,-.6),P(-.35,-.6)])],255);cv2.fillPoly(m,[np.int32([P(-.4,-.6),P(-.02,-.6),P(-.02,1.1),P(1.9,1.1),P(1.9,3.6),P(-.4,3.6)])],255)
    g0,g1=G[f-a],G[f+st-a];p=cv2.goodFeaturesToTrack(g0,400,.004,3,mask=m)
    n=0
    if p is not None:
        q,ok,_=cv2.calcOpticalFlowPyrLK(g0,g1,p,None,winSize=(21,21),maxLevel=3);r,ok2,_=cv2.calcOpticalFlowPyrLK(g1,g0,q,None,winSize=(21,21),maxLevel=3);k=(ok.ravel()>0)&(np.linalg.norm((r-p).reshape(-1,2),axis=1)<.4);
        if k.sum()>=12:
            M,i=cv2.findHomography(p[k],q[k],cv2.RANSAC,.8);n=int(i.sum()) if M is not None else 0
            if n>=10:Q=cv2.perspectiveTransform(Q[None],M)[0].astype(np.float32)
    f+=st;out[f]=Q.tolist()
    if n<10: print('약함',f,n)
json.dump(out,open(sys.argv[2],'w'));print(len(out),out[e])
