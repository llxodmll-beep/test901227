# 펼친 그림에 색 칠하기(4096×2048, 한 사람 1024 칸) → PP/albedo.npy
import cv2, os
from people_col import *
PP = os.environ['PP'] + '/'; KS = ['c0', 'c1', 'c2', 'c3', 'e0', 'e1', 'e2', 'k0']; T = 1024; z = np.load(PP + 'men.npz'); at = np.zeros((T * 2, T * 4, 3), np.float32); cov = np.zeros((T * 2, T * 4), bool)
for t, k in enumerate(KS):
    m=Man(**CASTS[k]); V,F,U,PT=z[k+'_v'],z[k+'_f'],z[k+'_u'],z[k+'_p']; nm=[str(x) for x in z[k+'_n']]; U=U*.996+.002; N=np.zeros_like(V); g=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); [np.add.at(N,F[:,i],g) for i in range(3)]; N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    pos=np.zeros((T,T,3),np.float32); nrm=np.zeros((T,T,3),np.float32); pid=np.full((T,T),-1,np.int16); px=np.stack([U[...,0]*T-.5,(1-U[...,1])*T-.5],-1)
    for i in range(len(F)):
        p=px[i]; x0,y0=np.maximum(np.floor(p.min(0)-1).astype(int),0); x1,y1=np.minimum(np.ceil(p.max(0)+1).astype(int),T-1); xx,yy=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1)); d=(p[1,0]-p[0,0])*(p[2,1]-p[0,1])-(p[2,0]-p[0,0])*(p[1,1]-p[0,1])
        if abs(d)<1e-9: continue
        a=((xx-p[0,0])*(p[2,1]-p[0,1])-(p[2,0]-p[0,0])*(yy-p[0,1]))/d; b=((p[1,0]-p[0,0])*(yy-p[0,1])-(xx-p[0,0])*(p[1,1]-p[0,1]))/d; c=1-a-b; e=min(.5,1.2/max(1,abs(d)**.5)); ok=(a>=-e)&(b>=-e)&(c>=-e); inn=(a>=0)&(b>=0)&(c>=0); ok&=inn|(pid[yy,xx]<0)
        y,x=yy[ok],xx[ok]; w=np.stack([c[ok],a[ok],b[ok]],1); pos[y,x]=w@V[F[i]]; nrm[y,x]=w@N[F[i]]; pid[y,x]=PT[i]
    C=np.zeros((T,T,3),np.float32)
    for pi,p in enumerate(nm):
        q=pid==pi
        if q.any(): n_=nrm[q]; n_=n_/(np.linalg.norm(n_,axis=1,keepdims=True)+1e-9); C[q]=np.clip(color(m,p,pos[q],n_),0,1)
    y0,x0=(t//4)*T,(t%4)*T; at[y0:y0+T,x0:x0+T]=C
    cov[y0:y0+T,x0:x0+T]=pid>=0
for _ in range(8): w = cv2.blur(cov.astype(np.float32), (3, 3)); b = cv2.blur(at * cov[..., None], (3, 3)) / np.maximum(w, 1e-6)[..., None]; n = (~cov) & (w > 0); at[n] = b[n]; cov |= n
np.save(PP + 'albedo.npy', (at * 255).astype(np.uint8))
