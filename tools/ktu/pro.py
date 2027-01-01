from try2 import *
import numpy as np
from scipy.ndimage import gaussian_filter1d as G
from scipy.interpolate import CubicSpline
O='#F0863A';PG=patch(900)
def pen(P,mx,mn,ta,tb,ea=.0,eb=.0,sm=7,press=1.4,sw=16):
    P=np.array(P,float);u=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T)**.5)]
    C=CubicSpline(u,P,bc_type='natural')(np.linspace(0,u[-1],4000));s=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))]
    n=int(s[-1])*2;q=np.linspace(0,s[-1],n);C=np.c_[np.interp(q,s,C[:,0]),np.interp(q,s,C[:,1])]
    e0,e1=C[0].copy(),C[-1].copy();pad=60;A=np.r_[2*C[0]-C[pad:0:-1],C,2*C[-1]-C[-2:-pad-2:-1]];C=G(A,sm,axis=0)[pad:-pad]
    T=np.gradient(C,axis=0);T/=np.hypot(*T.T)[:,None]+1e-9
    w=mn+(mx-mn)*np.clip(T[:,1],0,1)**press;w=G(w,sw*2,mode='nearest')
    t=np.linspace(0,1,n);f=lambda x:np.sin(np.clip(x,0,1)*np.pi/2)**.85
    w*=(ea+(1-ea)*f(t/ta) if ta else 1)*(eb+(1-eb)*f((1-t)/tb) if tb else 1)
    N=np.c_[-T[:,1],T[:,0]]*(w/2+.25)[:,None];L=np.r_[C+N,(C-N)[::-1]][::2]
    return 'M'+'L'.join('%.2f %.2f'%tuple(p) for p in L)+'Z'
def sign(k=1.0,orange=True,gap=True):
    S=[pen([(352,176),(384,128),(424,92),(458,84),(474,104),(466,142),(436,206),(404,268),(374,326)],21*k,4,.3,.34),     # K 기둥
       pen([(622,58),(574,100),(518,148),(464,192),(434,214)],8.4*k,6.4,.4,.0),     # K 팔
       pen([(434,214),(452,208),(466,222),(478,258),(500,300),(544,332),(612,342),(700,332),(800,306),(900,270)],20*k,4.4,.10,.62,ea=.35,sm=9,sw=22),     # K 다리 → 밑줄
       pen([(668,52),(640,104),(608,164),(580,220),(570,256),(580,276),(606,268),(636,232),(664,186)],19*k,4,.16,.10,eb=.5),     # t
       pen([(676,162),(650,206),(630,248),(632,274),(656,272),(690,236),(722,186)],19*k,4,.18,.10,eb=.5),     # u 앞
       pen([(736,160),(710,206),(690,248),(692,274),(716,274),(754,246),(792,204)],19*k,4,.18,.42)]     # u 뒤
    bar=pen([(588,134),(618,122),(652,117),(690,116),(764,113),(836,98),(914,70)],9*k,8.2*k,.26,.6,sm=10)
    w='<path d="%s" fill="#fff"/>'
    m='<mask id="g%d" maskUnits="userSpaceOnUse" x="0" y="0" width="930" height="450"><rect width="930" height="450" fill="#fff"/><path d="%s" fill="#000" stroke="#000" stroke-width="7"/></mask>'
    gid=int(k*100)
    return (m%(gid,bar) if gap else '')+f'<g{" mask=%surl(#g%d)%s"%(chr(34),gid,chr(34)) if gap else ""}>'+''.join(w%d for d in S)+'</g>'+'<path d="%s" fill="%s"/>'%(bar,O if orange else '#fff')
def lock(no,g,bg='#0e1428',flip=False):
    d=brush(arc(204,82,R+13),lambda t:.8+6.8*math.sin(math.pi*t)**1.0);fb=font(PT('Bold'));fm=font(PT('Medium'));x0=392;y=418
    a,_,x1=outline(fm,'제작',26,x0,y,1.5);c,_,x2=outline(fb,'김태의',31,x1+9,y,3.5);q,_,x3=outline(fm,'인천소방학교 지휘역량강화센터',25,x2+34,y-.5,.2)
    s=f'<svg width="960" height="460" viewBox="0 0 960 460" style="background:{bg}"><path d="{d}" fill="{O}"/><image x="{CX-R}" y="{CY-R}" width="{2*R}" height="{2*R}" href="data:image/png;base64,{PG}"/><g transform="translate(6 12)">{g}</g><path d="{a}{q}" fill="#C3CBDC"/><path d="{c}" fill="#ffffff"/><rect x="{x2+15}" y="{y-21}" width="1.6" height="22" fill="{O}"/></svg>'
    return s
if __name__=='__main__':
    L=[lock(1,sign(1.0)),lock(2,sign(1.28))]
    open('t.html','w').write('<body style="margin:0;display:grid;grid-template-columns:960px;gap:10px;background:#3a3f4c">'+''.join(L))
