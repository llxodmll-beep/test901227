"""중간 기준장(12장마다)을 잇고, 사이 낱장은 가까운 기준장에 맞춘다 — 네 갈래"""
import cv2,numpy as np
from multiprocessing import Pool
S='/tmp/claude-0/s/181949613437/scratchpad/'; A0,B0=1619,1787; cv2.setNumThreads(1)
def feat(i):
    g=cv2.cvtColor(cv2.imread(S+f'usr/fr/{i+1:04d}.jpg'),cv2.COLOR_BGR2GRAY); p,d=cv2.SIFT_create(3500,contrastThreshold=.02).detectAndCompute(g,None); return i,np.float32([q.pt for q in p]),d
def fit(a):
    (i,p,d),(j,q,e)=a; m=[u for u,v in cv2.BFMatcher().knnMatch(d,e,k=2) if u.distance<.75*v.distance]
    H,w=cv2.findHomography(p[[u.queryIdx for u in m]],q[[u.trainIdx for u in m]],cv2.USAC_MAGSAC,2.5,maxIters=4000); return i,j,H,int(w.sum())
if __name__=='__main__':
    K=list(range(B0,A0,-12))+[A0]; near=lambda i:min((k for k in K if k!=i),key=lambda k:abs(k-i))
    with Pool(4) as P:
        D={x[0]:x for x in P.map(feat,range(A0,B0+1),4)}; R={B0:np.eye(3)}; n=[]
        for i,j,H,c in P.map(fit,[(D[a],D[b]) for a,b in zip(K,K[1:])]): R[j]=H@R[i]; n.append(c)
        L=[i for i in D if i not in R]
        for i,j,H,c in P.map(fit,[(D[near(i)],D[i]) for i in L],4): R[j]=H@R[i]; n.append(c)
    k=sorted(R); np.savez(S+'w15/hG.npz',i=np.array(k),H=np.array([R[i]/R[i][2,2] for i in k])); print('맞은 점 최소',min(n),len(k))
