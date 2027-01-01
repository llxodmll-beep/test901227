import sys,cv2,numpy as np; sys.path.insert(0,'cb'); import blue
B={'land':[459,146,269,194],'leap':[485,93,249,179],'point':[297,87,226,171],'rise':[444,173,246,181],'run1':[493,103,255,179],'run2':[500,101,248,173],'run3':[488,93,249,173],'run4':[525,101,250,181]}
for n,b in B.items():
    i=cv2.imread(f'act00/act-{n}.png',-1); print(n,blue.paint(i,b),end=' '); cv2.imwrite(f'act0/act-{n}.png',i)
