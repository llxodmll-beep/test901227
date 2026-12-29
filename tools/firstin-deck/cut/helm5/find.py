import cv2,numpy as np,json,os,sys,pickle
from PIL import Image
from multiprocessing import Pool
from tpl import *
cv2.setNumThreads(1);TT=load();M='../../../../taestep/media/'
def frames(p):
    i=Image.open(p)
    for k in range(getattr(i,'n_frames',1)): i.seek(k);yield np.asarray(i.convert('RGBA'))
def look(f,ks='abcd',ex=()):
    a=f[...,3:]/255.;g=cv2.cvtColor((f[...,:3]*a+128*(1-a)).astype(np.uint8),cv2.COLOR_RGB2GRAY);H,W=g.shape;C=[]
    for k in ks:
        A,N,B,S=TT[k];t=cv2.cvtColor(A[S[1]:S[3],S[0]:S[2]].astype(np.uint8),cv2.COLOR_RGB2GRAY);tw=t.shape[1]
        for w in np.geomspace(17,300,30):
            s=w/tw;q=cv2.resize(t,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
            d=max(1,int(w/36));G=g
            if d>1: G=cv2.resize(g,(W//d,H//d),interpolation=cv2.INTER_AREA);q=cv2.resize(t,None,fx=s/d,fy=s/d,interpolation=cv2.INTER_AREA)
            if q.shape[0]>=G.shape[0] or q.shape[1]>=G.shape[1]: continue
            r=cv2.matchTemplate(G,q,cv2.TM_CCOEFF_NORMED);th=.74 if w>26 else .80
            for _ in range(30):
                _,v,_,(x,y)=cv2.minMaxLoc(r)
                if v<th: break
                C.append((v,k,s,x*d-S[0]*s,y*d-S[1]*s,w));r[max(0,y-q.shape[0]//2):y+q.shape[0]//2+1,max(0,x-q.shape[1]//2):x+q.shape[1]//2+1]=-1
    C.sort(reverse=True);K=[]
    for c in C:
        A,N,B,S=TT[c[1]];cx,cy=c[3]+(S[0]+S[2])/2*c[2],c[4]+(S[1]+S[3])/2*c[2]
        if all(np.hypot(cx-z[6],cy-z[7])>.6*max(c[5],z[5]) for z in K): K.append(c+(cx,cy))
    return K
def job(n):
    try: F=list(frames(M+n))
    except Exception as e: return n,None
    return n,[look(f) for f in ([F[0]] if len(F)>1 else F)]
if __name__=='__main__':
    U=json.load(open('use.json'));L=[n for n in U if n.startswith('firstin') and n.endswith(('.webp','.png','.jpg')) and 'door8' not in n and Image.open(M+n).size[0]<8000]
    with Pool(4) as p: R=dict(p.imap_unordered(job,L,chunksize=2))
    pickle.dump(R,open('hits.pkl','wb'))
    for n,v in sorted(R.items()):
        if v and any(v): print(n,U[n],[(c[1],round(c[0],2),round(c[5]),round(c[6]),round(c[7])) for c in v[0]][:8])
