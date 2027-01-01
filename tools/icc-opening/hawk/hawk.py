# 헬멧의 소방새매를 레퍼런스 도안(ref-logo/fire-symbol.png)으로 바꾼다: 예전 로고 지우기 → 금속 배지로 굽기 → 각도에 맞춰 붙이기
import cv2,numpy as np
F=np.float32
s=cv2.imread('../fsym.png',-1).astype(F); q=s[...,3:]/255; s[...,:3]=s[...,:3]*q+255*(1-q); s[...,3]=np.clip((250-s[...,:3].min(2))/120,0,1)*255; K=3
s=cv2.resize(s,None,fx=K,fy=K,interpolation=3); A=np.clip(s[...,3]/255,0,1); ink=np.clip((150-s[...,2])/110,0,1)*(A>.5); fill=(A>.5)&(ink<.5)
d=cv2.distanceTransform(fill.astype(np.uint8),2,5); h=np.minimum(d,17)**.75; h=cv2.GaussianBlur(h.astype(F),(0,0),2.6)
gx=cv2.Sobel(h,5,1,0,ksize=3)/8; gy=cv2.Sobel(h,5,0,1,ksize=3)/8; lit=np.clip(.72-1.7*(gx*.55+gy*.85)*1.0,0,1.25)
dk,md,hi=[np.array(c,F) for c in((10,92,172),(40,196,254),(170,242,255))]
t=lit[...,None]; col=np.where(t<.62,dk+(md-dk)*(t/.62),md+(hi-md)*np.clip((t-.62)/.5,0,1)); col=col*(1-ink[...,None]*.66)+np.array((6,36,78),F)*ink[...,None]*.66
H,W=A.shape
#        왼 날개 끝, 오른 날개 끝, 위, 아래 (예전 로고에서 잰 자리)
P=dict(land=((551.6,238),(671.7,242),(615,232),(615,305)),leap=((619.7,170),(717.3,176.5),(674.6,167),(677,228)),point=((422.8,154),(506,150),(471,146.7),(477,197)),rise=((609.3,245),(682,245),(654.4,239),(660,293.7)),
run1=((626.7,180.6),(728.8,186.8),(684.7,176),(687,240)),run2=((626.8,184),(726,184.7),(684,177),(684,241)),run3=((620.8,171),(719.4,177),(677.6,168.7),(676.6,229.6)),run4=((659.3,179.3),(758.3,182.6),(716.7,174.7),(716.7,236.3)))
SL,SR,SV=1.13,1.07,.86
def put(n):
    i=cv2.imread(f'act0/act-{n}.png',-1); al=i[...,3:] if i.shape[2]==4 else None; b=i[...,:3].astype(F); l,r,tp,bt=[np.array(p,F) for p in P[n]]
    x0,x1,y0,y1=int(l[0]-22),int(r[0]+22),int(tp[1]-22),int(bt[1]+22); c=b[y0:y1,x0:x1].copy()
    hsv=cv2.cvtColor(c.astype(np.uint8),cv2.COLOR_BGR2HSV); m=((hsv[...,0]<32)&(hsv[...,1]>80)).astype(np.uint8); g0=((c[...,1]>c[...,0]+50)&(c[...,1]>c[...,2]+50)&(c[...,0]<110)).astype(np.uint8); N,lg,sg,_=cv2.connectedComponentsWithStats(g0); g0=(np.isin(lg,[z for z in range(1,N) if sg[z,4]>60])).astype(np.uint8)
    edge=None
    if n=='rise':      # 날개 끝이 헬멧 밖으로 나와 있던 그림: 헬멧 둥근 선을 되살린다
        yy,xx=np.mgrid[y0:y1,x0:x1]; edge=np.interp(yy,[230,237.7,246,258,272,280],[665.5,669.3,673.3,677.5,680.5,681.5]); zz=(yy>234)&(yy<278)&(xx>edge+.5); c[zz]=(0,255,0); g0[zz]=1
    gr=cv2.dilate(g0,np.ones((3,3))) if n!='rise' else g0
    bx=np.zeros_like(m); bx[int(tp[1]-7-y0):int(bt[1]+7-y0),int(l[0]-6-x0):int(r[0]+7-x0)]=1; m=m*bx; m=cv2.dilate(m,cv2.getStructuringElement(2,(9,9)))*(1-gr)
    fillc=cv2.inpaint(c.astype(np.uint8),m,5,cv2.INPAINT_TELEA).astype(F)
    for _ in range(400): c=np.where(m[...,None]>0,c,c); g=cv2.blur(fillc*(1-gr[...,None]),(5,5))/np.maximum(cv2.blur((1-gr).astype(F),(5,5)),.04)[...,None]; fillc=np.where(m[...,None]>0,g,c)     # 헬멧 면을 매끈하게 잇는다
    fillc+=np.random.default_rng(1).normal(0,.8,fillc.shape[:2])[...,None]*m[...,None]; b[y0:y1,x0:x1]=fillc
    u=(bt-tp); hgt=np.linalg.norm(u)*SV; u=u/np.linalg.norm(u); mid=(tp+bt)/2; C0=mid-u*hgt/2
    eL=(tp-l)*[1,0]; tilt=(r[1]-l[1])/(r[0]-l[0]); aL=(tp[0]-l[0])*SL; aR=(r[0]-tp[0])*(SR if n!='rise' else .85)
    Z=6; xs=np.arange(int(l[0]-20)*Z,int(r[0]+20)*Z)/Z; ys=np.arange(int(tp[1]-16)*Z,int(bt[1]+16)*Z)/Z; X,Y=np.meshgrid(xs.astype(F),ys.astype(F))
    v=((Y-C0[1])-tilt*(X-C0[0]))/(hgt*(u[1]-tilt*u[0])); uu=X-C0[0]-v*hgt*u[0]
    k=(aR-aL)/(aL+aR)                                   # 둥근 헬멧: 먼 날개 쪽으로 갈수록 부드럽게 좁아진다
    a0=(aL+aR)/2; w=uu/a0; w=np.where(abs(k)<1e-3,w,(1-np.sqrt(np.maximum(1-4*(-k)*w*1.0,0.0001)))/(2*(-k)+1e-9)) if abs(k)>1e-3 else w
    sx=((w*368+376)*K).astype(F); sy=((v*330+12)*K).astype(F)
    rc=cv2.remap(col.astype(F)*A[...,None],sx,sy,1); ra=cv2.remap(A,sx,sy,1)
    sz=(len(xs)//Z,len(ys)//Z); rc=cv2.resize(rc,sz,interpolation=cv2.INTER_AREA); ra=cv2.resize(ra,sz,interpolation=cv2.INTER_AREA)[...,None]
    X0,Y0=int(xs[0]),int(ys[0])
    if edge is not None: yy,xx=np.mgrid[Y0:Y0+sz[1],X0:X0+sz[0]]; kk=np.clip(np.interp(yy,[230,237.7,246,258,272,280],[665.5,669.3,673.3,677.5,680.5,681.5])-.2-xx,0,1)[...,None].astype(F); ra=ra*kk; rc=rc*kk
    R=b[Y0:Y0+sz[1],X0:X0+sz[0]]; sh=cv2.warpAffine(ra[...,0],np.float32([[1,0,.8],[0,1,2]]),sz); sh=cv2.GaussianBlur(sh,(0,0),1.6)[...,None]
    R=R*(1-.5*sh); R=R*(1-ra)+rc; b[Y0:Y0+sz[1],X0:X0+sz[0]]=R
    o=np.clip(b,0,255).astype(np.uint8); cv2.imwrite(f'act/act-{n}.png',np.dstack([o,al]) if al is not None else o); return o
I=[]
for n in P:
    o=put(n); l,r,tp,bt=P[n]; cx,cy=int((l[0]+r[0])/2),int((tp[1]+bt[1])/2); I.append(cv2.resize(o[cy-65:cy+65,cx-90:cx+90],(900,650),interpolation=3))
cv2.imwrite('hw.jpg',np.vstack([np.hstack(I[j:j+3]+([I[0]*0]*(3-len(I[j:j+3])))) for j in(0,3,6)]),[1,90])
