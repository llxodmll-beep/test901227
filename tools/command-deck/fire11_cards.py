import sys,os,cv2,numpy as np; S='/tmp/claude-0/s/181949613437/scratchpad/'; sys.path.insert(0,'/home/user/wt-cmd/tools/command-deck'); from logo_door import door
from PIL import Image
def sv(I,n): Image.fromarray(I[...,::-1]).save(S+'med/command-ag-%s.webp'%n,quality=90,method=6)
r=cv2.imread(S+'med/command-ag-rest-b.webp'); r=door(r,(194,323,343,285,298,322),((203,311,225,320),(200,290,238,311),(262,301,282,317)),(210,345),(33,-6),(.5,36)); sv(r,'rest-c')
m=cv2.imread(S+'med/command-ag-meeting-b.webp'); m=door(m,None,None,(167,409),(29,-6.5),(1,30)); sv(m,'meeting-c')
w=cv2.imread(S+'ak/o_who/0097.jpg') if os.path.exists(S+'ak/o_who/0097.jpg') else cv2.imread(S+'ak/st_who_097.jpg'); a=cv2.resize(w[246:757,1180:1740],(822,750),interpolation=cv2.INTER_CUBIC); sv(a,'attack-b')
L=[r,m,a]
if os.path.exists(S+'ak/d1/out.png'):
    d=cv2.resize(cv2.imread(S+'ak/d1/out.png'),(1370,1250),interpolation=3); d=door(d,(459,774,795,513,765,788),((461,774,473,786),),(490,781),(28,-2.5),(0,31)); q=cv2.resize(d,(822,750),interpolation=3); sv(q,'defense-c'); L.append(q)
sys.path.insert(0,S+'ak'); from z import z
cv2.imwrite(S+'out/k.jpg',np.vstack([np.hstack(L[:2]),np.hstack((L[2:]+[L[0]*0])[:2]),np.hstack([z(d,420,720,5,750,822) if len(L)>3 else L[0]*0,z(r,150,280,7,750,822)])]),[1,90])
