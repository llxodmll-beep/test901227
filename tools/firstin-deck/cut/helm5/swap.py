"""옛 진압대원 헬멧 → 실물 기준 헬멧. 찾은 자리마다 크기 · 자리 · 기울기를 맞추고 밝기 · 색을 그 그림에 맞춘다"""
from find import *
SUF='-h5'
def refine(f,h):
    v,k,s,x,y,w=h[:6];A,N,B,S=TT[k];H,W=f.shape[:2];a=f[...,3:]/255.;g=cv2.cvtColor((f[...,:3]*a+128*(1-a)).astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(np.float32)
    up=max(1.,60/w);x0,y0,x1,y1=[int(round(q)) for q in (x+B[0]*s-6,y+B[1]*s-6,x+B[2]*s+6,y+B[3]*s+6)]
    t=cv2.cvtColor(A.astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(np.float32);k0=1/(s*up);t=cv2.GaussianBlur(t,(0,0),max(.3,.4*k0))
    P=cv2.warpAffine(g,np.float32([[1/up,0,x0],[0,1/up,y0]]),(int((x1-x0)*up),int((y1-y0)*up)),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderValue=128)
    M0=np.float32([[k0,0,(x0-x)/s],[0,k0,(y0-y)/s]])      # 조각 픽셀 → 옛 그림 픽셀
    m=np.zeros(t.shape,np.uint8);m[S[1]:S[3],S[0]:S[2]]=255
    try: cc,M1=cv2.findTransformECC(P,t,M0.copy(),cv2.MOTION_AFFINE,(3,120,1e-6),m,3)
    except cv2.error: cc,M1=0,M0
    if np.abs(M1[:,:2]-M0[:,:2]).max()>.22*k0: cc,M1=-1,M0
    # 화면(원래 픽셀) → 1024 그림
    C=np.float32([[up,0,-x0*up],[0,up,-y0*up],[0,0,1]]);return cc,(np.vstack([M1,[0,0,1]])@C)[:2]
def warp(img,M,W,H,k):      # img → 화면
    img=cv2.GaussianBlur(img,(0,0),max(.3,.42*k));return cv2.warpAffine(img,M.astype(np.float32),(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
def apply(f,h):
    v,k,s,x,y,w=h[:6];A,N,B,S=TT[k];H,W=f.shape[:2];cc,M=refine(f,h);kk=1/s
    x0,y0,x1,y1=max(0,int(x+B[0]*s-8)),max(0,int(y+B[1]*s-8)),min(W,int(x+B[2]*s+8)),min(H,int(y+B[3]*s+8))
    Ml=M.copy();Ml[:,2]+=M[:,0]*x0+M[:,1]*y0;w_,h_=x1-x0,y1-y0
    al=lambda q:cut_np(q)
    Ao=AL[k];pre=lambda q:np.dstack([q[...,:3]*q[...,3:]/255,q[...,3]])
    R=RM[k]
    o=warp(pre(Ao),Ml,w_,h_,kk);n=warp(pre(N),Ml,w_,h_,kk);m=warp(R,Ml,w_,h_,kk)[...,None]
    P=f[y0:y1,x0:x1].astype(np.float32);p=P[...,:3];pa=P[...,3]
    # 색 맞추기: 옛 머리 자리에서 옛 그림 → 지금 화면
    sel=(o[...,3]>250)&(pa>250);sel&=cv2.warpAffine(SM[k],Ml.astype(np.float32),(w_,h_),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)>.9
    G=[]
    for c in range(3):
        X=o[...,c][sel];Y=p[...,c][sel]
        if len(X)<30: G.append((1,0));continue
        for _ in range(2):
            g_,b_=np.polyfit(X,Y,1);r=np.abs(Y-g_*X-b_);q=r<=np.percentile(r,85);X,Y=X[q],Y[q]
        G.append((float(np.clip(g_,.35,1.35)),float(np.clip(b_,-25,45))))
    na=n[...,3:]/255;c=np.dstack([n[...,i]*G[i][0]+G[i][1]*na[...,0] for i in range(3)])
    op=pa.min()>250      # 바탕이 있는 그림인가
    oa=o[...,3:]/255
    if op: out=p*(1-na*m)+c*m; P[...,:3]=out
    else:
        pp=p*pa[...,None]/255;q=pp*(1-m)+c*m+0;A2=pa[...,None]/255*(1-m)+na*m
        # 머리 자리 밖(어깨 · 용기)은 그대로, 머리 자리 안은 새 그림
        P[...,:3]=np.where(A2>0,q/np.maximum(A2,1e-3),0);P[...,3]=(A2*255)[...,0]
    f[y0:y1,x0:x1]=P.clip(0,255).astype(np.uint8);return cc,G
AL={};RM={};SM={}
for k,(A,N,B,S) in TT.items():
    AL[k]=cut('%s.jpg'%T[k][0]).astype(np.float32)
    Bg=lambda q:q[...,:3]*q[...,3:]/255+np.float32([255,0,255])*(1-q[...,3:]/255)
    d=cv2.GaussianBlur(np.abs(Bg(AL[k])-Bg(N)).max(2),(0,0),4);m=(d>22).astype(np.uint8);z=np.zeros_like(m);z[B[1]:B[3],B[0]:B[2]]=1;m&=z;m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((41,41)));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9)));n_,l,st,_=cv2.connectedComponentsWithStats(m);i=1+st[1:,4].argmax();m=(l==i).astype(np.uint8);m=cv2.dilate(m,np.ones((9,9)));RM[k]=cv2.GaussianBlur(m.astype(np.float32),(0,0),3)
    e=np.zeros(m.shape,np.float32);e[S[1]:S[3],S[0]:S[2]]=1;SM[k]=e
def save(fr,src,dst):
    i=Image.open(src);n=len(fr);im=[Image.fromarray(q) if i.mode=='RGBA' or getattr(i,'has_transparency_data',False) else Image.fromarray(q[...,:3]) for q in fr]
    if n>1:
        D=[]
        for k in range(n): i.seek(k);i.load();D.append(i.info.get('duration',80))
        im[0].save(dst,save_all=True,append_images=im[1:],duration=D,loop=i.info.get('loop',0),quality=88,method=4)
    else: im[0].save(dst,quality=91,method=6)
def run(n):
    F=[q.copy() for q in frames(M+n)];H0=HT[n][0];L=[]
    for j,f in enumerate(F):
        for h in H0: L.append((h[1],round(h[0],2))+tuple(np.round(apply(f,h)[0:1],2)))
    o='out/'+n.rsplit('.',1)[0]+SUF+'.webp';save(F,M+n,o);return n,len(F),L[:6]
if __name__=='__main__':
    HT=pickle.load(open('hits.pkl','rb'));os.makedirs('out',exist_ok=True);L=[n for n,v in HT.items() if v and v[0]];sel=sys.argv[1:]
    if sel: L=[n for n in L if any(s in n for s in sel)]
    c=np.hstack([cv2.cvtColor((RM[k]*255).astype(np.uint8),cv2.COLOR_GRAY2BGR)[::3,::3] for k in RM]);cv2.imwrite('masks.jpg',c)
    with Pool(4) as p:
        for r in p.imap_unordered(run,L): print(*r)
