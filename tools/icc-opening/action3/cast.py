# 코덱스가 그린 동작 그림 8장: 초록 배경 빼기 + 장면별 변형
import numpy as np,cv2
F=np.float32
#      허리(x,y)   발끝 y  크기 맞춤
INFO=dict(run1=((495,718),1364,.90),run2=((512,694),1424,.90),run3=((512,710),1384,.90),run4=((578,702),1432,.90),leap=((495,710),1371,.92),land=((487,859),1371,.84),rise=((470,768),1435,.94),point=((420,700),1462,1.))
def key(p):
    i=cv2.imread(p)[...,:3].astype(F); bg=np.median(np.concatenate([i[:30].reshape(-1,3),i[-30:].reshape(-1,3)]),0); b,g,r=[i[...,k] for k in range(3)]; m=np.maximum(b,r)
    a=1-(g-m)/(bg[1]-max(bg[0],bg[2])); a=np.clip((a-.10)/.84,0,1); c=(i-(1-a[...,None])*bg)/np.maximum(a[...,None],.05); c[...,1]=np.minimum(c[...,1],np.maximum(c[...,0],c[...,2])); c=np.clip(c,0,255)
    n,l,st,_=cv2.connectedComponentsWithStats((a>.1).astype(np.uint8)); big=1+np.argmax(st[1:,4]); a=a*(cv2.dilate((l==big).astype(np.uint8),np.ones((5,5)))>0)
    return np.dstack([(c/255)**2.2*a[...,None],a]).astype(F)
C={n:key(f'act/act-{n}.png') for n in INFO}
YY,XX=np.mgrid[0:1536,0:1024].astype(F)
def bulge(L,B):     # 카메라 쪽으로 나온 손 · 발만 살짝 키워 입체로
    if all(abs(b[3])<.003 for b in B): return L
    x,y=XX.copy(),YY.copy()
    for cx,cy,r,k in B: d=((XX-cx)**2+(YY-cy)**2)/r**2; w=np.exp(-d*1.6)*k; x-=(XX-cx)*w; y-=(YY-cy)*w
    return np.maximum(cv2.remap(L,x,y,cv2.INTER_CUBIC),0)
_r=lambda v,a,b:np.clip((v-a)/(b-a),0,1)
BAND=np.maximum(_r(YY,362,392)*(1-_r(YY,505,530)),_r(XX,660,700)); TIP=(912,388); SH=530
def swing(m):       # 가리키는 팔을 앞으로 내지름(m=아직 덜 뻗은 정도)
    if abs(m)<.002: return C['point']
    k=1-.9*m; x=np.where(XX>SH,SH+(XX-SH)/k,XX); return np.maximum(cv2.remap(C['point'],(XX+(x-XX)*BAND).astype(F),YY,cv2.INTER_CUBIC),0)
