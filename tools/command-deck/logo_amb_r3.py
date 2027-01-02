"""38쪽 배경(request3)의 둘째 구급차: 뒷문의 소방새매를 지우고 앞문에 인천소방 로고."""
import sys,cv2,numpy as np
sys.path[:0]=['ak','/home/user/wt-cmd/tools/command-deck']; import logo_amb as L; from logo_door import door; from z import z; from PIL import Image
r=lambda p:np.array(Image.open(p).convert('RGB'))[...,::-1].copy()
n='firstin-g-request3-nw-h-c9h-u-k-b8-in'; B=r(L.M+n+'.webp')
O=np.float32(B); w=np.zeros(B.shape[:2],np.float32)
for y in range(893,930):
    for x in range(672,711):
        top=900.5-(x-671)*.19
        if y<top+1.5 or y>926: continue
        s=-.155; L0=O[int(y+(x-672)*.155)-1:int(y+(x-672)*.155)+2,671:674].mean((0,1)) ; R0=O[int(y-(711-x)*.155)-1:int(y-(711-x)*.155)+2,710:713].mean((0,1)); u=(x-672)/39.; B[y,x]=np.clip(L0*(1-u)+R0*u,0,255)
B=door(B,None,None,(641,916),(23,-3.6),(.4,26),lit=.88,blur=.35); Image.fromarray(B[...,::-1]).save('amb/'+n+'-am.webp',quality=90,method=5)
