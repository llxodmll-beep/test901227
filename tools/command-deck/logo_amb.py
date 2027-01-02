"""선착대장 교안의 모든 구급차 앞문에 인천소방 로고(2027-01-02 사용자 요청 「다른 쪽 구급차도 넣기」).
amb3 그림을 본으로 배경마다 구급차 자리 · 크기를 찾아 같은 문 자리에 넣는다. 결과는 새 이름(-am)."""
import sys,os,json,cv2,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from logo_door import door
from PIL import Image
S='/tmp/claude-0/s/181949613437/scratchpad/'; M='/home/user/wt-fix/taestep/media/'; O=S+'amb/'; os.makedirs(O,exist_ok=True)
A=np.array(Image.open(M+'firstin-s-amb3-dl-k.webp').convert('RGBA')); al=A[...,3]; ys,xs=np.where(al>200); X0,X1,Y0,Y1=xs.min(),xs.max(),ys.min(),ys.max()
C=(388,357); U=(43,-16); V=(1.5,50)
def put(I,k,ox,oy,lit,blur=.4): return door(I,None,None,(ox+C[0]*k,oy+C[1]*k),(U[0]*k,U[1]*k),(V[0]*k,V[1]*k),lit=lit,blur=blur)
def find(B,lo=.12,hi=1.1):
    best=(-1,)
    f=min(1,1000/B.shape[1]); G=cv2.resize(B,None,fx=f,fy=f,interpolation=3); T0=A[Y0:Y1,X0:X1]
    def run(G,f,ks,win=None):
        b=(-1,)
        for k in ks:
            t=cv2.resize(T0,None,fx=k*f,fy=k*f,interpolation=3)
            if min(t.shape[:2])<14 or t.shape[0]>=G.shape[0] or t.shape[1]>=G.shape[1]: continue
            r=cv2.matchTemplate(G,t[...,2::-1],cv2.TM_CCOEFF_NORMED,mask=np.uint8(t[...,3]>200)*255); r[~np.isfinite(r)]=-1; _,v,_,p=cv2.minMaxLoc(r)
            if v>b[0]: b=(v,k,p[0]/f,p[1]/f)
        return b
    b=run(G,f,np.geomspace(lo,hi,26)); v,k,x,y=b
    w=int((X1-X0)*k); x0=max(0,int(x-20)); y0=max(0,int(y-20)); R=B[y0:int(y+(Y1-Y0)*k+30),x0:int(x+w+30)]
    c=run(R,1,np.linspace(k*.93,k*1.07,29)); 
    if c[0]>0: v,k,x,y=c[0],c[1],c[2]+x0,c[3]+y0
    return v,k,x-X0*k,y-Y0*k
if __name__=='__main__':
    I=A.copy(); I[...,2::-1]=put(A[...,2::-1].copy(),1,0,0,.88); Image.fromarray(I).save(O+'firstin-s-amb3-am.webp',quality=92,method=6)
    for n in sys.argv[1:]:
        im=Image.open(M+n); B=np.array(im.convert('RGB'))[...,::-1].copy(); v,k,x,y=find(B); print(n,B.shape[:2],im.mode,'%.3f k%.3f %.0f %.0f'%(v,k,x,y)); json.dump([v,k,x,y],open(O+n+'.json','w'))
