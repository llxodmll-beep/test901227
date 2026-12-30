import cv2,numpy as np,sys
L=sys.argv[1].split(','); c=int(sys.argv[2]); w=int(sys.argv[3]); R=[]
for i in L: v=cv2.resize(cv2.imread(f'fr/{int(i):04d}.jpg'),(w,w*9//16),interpolation=3); cv2.putText(v,i,(8,24),0,.7,(255,255,255),2); R.append(v)
while len(R)%c: R.append(R[0]*0)
cv2.imwrite('q.jpg',np.vstack([np.hstack(R[j:j+c]) for j in range(0,len(R),c)]),[1,88])
