# 코덱스가 그린 동작 그림 8장: 초록 배경 빼기 + 장면별 변형
import numpy as np,cv2
from tank import silver
F=np.float32
#      허리(x,y)   발끝 y  크기 맞춤
INFO=dict(run1=((495,718),1364,.90),run2=((512,694),1424,.90),run3=((512,710),1384,.90),run4=((578,702),1432,.90),leap=((495,710),1371,.92),land=((487,859),1371,.84),rise=((470,768),1435,.94),point=((454,694),1445,1.))
def key(p):
    i=cv2.imread(p)[...,:3].astype(F); bg=np.median(np.concatenate([i[:30].reshape(-1,3),i[-30:].reshape(-1,3)]),0); b,g,r=[i[...,k] for k in range(3)]; m=np.maximum(b,r)
    a=1-(g-m)/(bg[1]-max(bg[0],bg[2])); a=np.clip((a-.10)/.84,0,1); c=(i-(1-a[...,None])*bg)/np.maximum(a[...,None],.05); c[...,1]=np.minimum(c[...,1],np.maximum(c[...,0],c[...,2])); c=np.clip(c,0,255)
    if 'point' in p: c=silver('point',c)      # 반대 팔 그림은 검정 용기라 여기서만 은색으로
    n,l,st,_=cv2.connectedComponentsWithStats((a>.1).astype(np.uint8)); big=1+np.argmax(st[1:,4]); a=a*(cv2.dilate((l==big).astype(np.uint8),np.ones((5,5)))>0)
    return np.dstack([(c/255)**2.2*a[...,None],a]).astype(F)
C={n:key(f'act/act-{n}.png') for n in INFO}
YY,XX=np.mgrid[0:1536,0:1024].astype(F)
def bulge(L,B):     # 카메라 쪽으로 나온 손 · 발만 살짝 키워 입체로
    if all(abs(b[3])<.003 for b in B): return L
    x,y=XX.copy(),YY.copy()
    for cx,cy,r,k in B: d=((XX-cx)**2+(YY-cy)**2)/r**2; w=np.exp(-d*1.6)*k; x-=(XX-cx)*w; y-=(YY-cy)*w
    return np.maximum(cv2.remap(L,x,y,cv2.INTER_CUBIC),0)
sx=np.clip((XX-548)/26,0,1); sy=1-np.clip((YY-520)/24,0,1); ARM=(C['point']*(sx*sy)[...,None]).astype(F); BODY=(C['point']*(1-sx*sy)[...,None]).astype(F)
def swing(m):       # 가리키는 팔을 어깨에서 위아래로 휘두름(m=기울기)
    if abs(m)<.002: return C['point']
    L=np.maximum(cv2.remap(ARM,XX,(YY-m*np.maximum(XX-575,0)).astype(F),cv2.INTER_CUBIC),0); o=BODY*(1-L[...,3:])+L; e=np.minimum(BODY+L,np.maximum(BODY,L)+np.minimum(BODY,L)); w=(4*sx*(1-sx))[...,None]; o=o*(1-w)+e*w; o[...,3]=np.minimum(o[...,3],1); return o.astype(F)
