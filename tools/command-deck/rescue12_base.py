"""12쪽 「출입구로 나오는 구조」 정지 그림(2027-01-02 사용자 결정 D안): 새로 그린 그림(r12/f1)의 헬멧 표식을 레퍼런스 원본 소방새매로 바꾼다 → r12/plate.png"""
import sys,os,cv2,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import uv_badge as U
S='/tmp/claude-0/s/181949613437/scratchpad/r12/'; F=np.float32; B=cv2.resize(cv2.imread(S+'f1/out.png'),(1920,1080),interpolation=cv2.INTER_LANCZOS4)
P1=[(1706,468),(1714,467),(1720,471),(1725,478),(1727,485),(1706,488)]; P2=[(1775,460),(1783,457),(1789,461),(1795,468),(1798,476),(1776,478)]
# (옛 표식 네모, 껍데기 가운데 x, 반지름, 새매 y, x, 펼친 각, 작은 헬멧이면 껍데기 윤곽)
for b,cx,r,y,x,a,pl in (((1209,331,1245,353),1211,40,344,1229,25,None),((1376,340,1413,364),1376,42,353,1394,25,None),((1554,373,1580,391),1557,27,381,1567,25,None),((1704,466,1730,488),1699,28,479,1715.5,21,P1),((1773,455,1800,479),1767,28,468,1784,21,P2)):
    x0,y0,x1,y1=b; s=np.s_[y0-4:y1+4,x0-6:x1+6]; Q=B[s]; h=cv2.cvtColor(Q,cv2.COLOR_BGR2HSV); m=np.uint8(((h[...,0]>9)&(h[...,0]<34)&(h[...,1]>60)&(h[...,2]>90))*255); k=np.zeros_like(m); k[4:-4,6:-6]=255; m=cv2.dilate(m&k,np.ones((5,5),np.uint8))
    if pl: g=np.zeros(B.shape[:2],np.uint8); cv2.fillPoly(g,[np.int32(pl)],255); m&=g[s]; P=np.full_like(Q,0)+np.uint8([44,40,41])
    else: P=cv2.inpaint(Q,m,5,cv2.INPAINT_TELEA)
    P=cv2.GaussianBlur(P,(0,0),1.6); w=cv2.GaussianBlur(F(m)/255,(0,0),.8)[...,None]; B[s]=np.uint8(Q*(1-w)+P*w); U.wrap(B,cx,r,y,x,0,.10,a=a,lit=.95)
cv2.imwrite(S+'plate.png',B)
