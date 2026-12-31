# 장면별 대표 화면: python3 sh2.py 장면:초,초 … → q.jpg
import subprocess,sys,cv2,numpy as np
import film3 as G
L=[]
for a in sys.argv[2:]:
    n,ts=a.split(':'); L+=[int(round((G.T0[n][0]+float(v))*30)) for v in ts.split(',')]
P=[subprocess.Popen([sys.executable,'film3.py',str(k),'4',','.join(map(str,L))]) for k in range(4)]; [p.wait() for p in P]
c=int(sys.argv[1]); s=1920//c; I=[cv2.resize(cv2.imread(f'fr/{i:04d}.jpg'),(s,s*9//16),interpolation=3) for i in L]
while len(I)%c: I.append(I[0]*0)
cv2.imwrite('q.jpg',np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]),[1,88]); print(L,G.TOT/30)
