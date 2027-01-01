import sys,cv2,numpy as np
sys.path.insert(0,'/home/user/wt-cmd/tools/command-deck'); from logo_door import door
SP='/tmp/claude-0/s/181949613437/scratchpad/'; U=2
D={'a':[(479,363,117,117,430,368,96,-3),(699,355,108,108,412,325,92,-3),(1195,367,117,108,420,318,92,-4),(1415,369,117,117,374,352,90,-3)],'b':[(629,472,113,113,386,369,92,-7),(664,391,83,83,141,333,90,2),(1032,432,108,103,374,370,92,-10),(1369,418,108,108,384,373,92,-7)]}
import glob,os
def gold(I,box):      # 뭉개진 새매 지우기: 노란 자리를 둘레의 빨강으로 메운다
    x,y,w,h=box; R=I[y:y+h,x:x+w]; hs=cv2.cvtColor(R,cv2.COLOR_BGR2HSV); m=np.uint8((hs[...,0]>11)&(hs[...,0]<42)&(hs[...,1]>90)&(hs[...,2]>110))*255
    n,lb,st,ce=cv2.connectedComponentsWithStats(m,connectivity=8); ok=[i for i in range(1,n) if st[i,0]>1 and st[i,1]>1 and st[i,0]+st[i,2]<w-1 and st[i,1]+st[i,3]<h-1 and abs(ce[i][0]-w/2)<w*.3]; m=np.uint8(np.isin(lb,ok))*255
    m=cv2.dilate(m,np.ones((7,7),np.uint8)); J=cv2.inpaint(R,m,7,cv2.INPAINT_TELEA); k=cv2.GaussianBlur(np.float32(m>0),(0,0),2)[...,None]; G=cv2.GaussianBlur(J,(0,0),4); I[y:y+h,x:x+w]=np.uint8(R*(1-k)+(.4*J+.6*G)*k)
def put(I,S,c,w):      # 레퍼런스 새매
    h=w*S.shape[0]/S.shape[1]; s=cv2.resize(S,(int(round(w)),int(round(h))),interpolation=cv2.INTER_AREA); a=s[...,3:]/255; x,y=int(c[0]-s.shape[1]/2),int(c[1]-s.shape[0]/2); B=I[y:y+s.shape[0],x:x+s.shape[1]]; I[y:y+s.shape[0],x:x+s.shape[1]]=np.uint8(B*(1-a)+s[...,:3]*.97*a)
H={'a':[(1376,481,68,68,313,265,235),(1484,481,68,68,345,262,235)],'b':[(1376,560,59,59,312,232,215),(1471,562,59,59,304,270,215)]}
HK=np.float32(cv2.imread(SP+sys.argv[1],-1)); ys,xs=np.where(HK[...,3]>40); HK=HK[ys.min():ys.max()+1,xs.min():xs.max()+1]
for k in 'ab':
    I=cv2.imread(SP+f'cv/{k}4/out.png'); I=cv2.resize(I,None,fx=U,fy=U,interpolation=cv2.INTER_LANCZOS4)
    for X,Y,W,Hh,cx,cy,d,t in D[k]:
        c=((X+cx*W/620)*U,(Y+cy*Hh/620)*U); r=d*W/620*U; q=np.tan(np.radians(t)); I=door(I,None,None,c,(r*.97,r*.97*q),(0,r*1.04),blur=.3)
    for X,Y,W,Hh,cx,cy,w in H[k]:
        f=W/620*U; c=((X)*U+cx*f,Y*U+cy*f); b=(int(c[0]-w*.62*f),int(c[1]-w*.42*f),int(w*1.24*f),int(w*.84*f)); gold(I,b); put(I,HK,c,w*f)
    cv2.imwrite(SP+f'cv/{k}5.png',I)
