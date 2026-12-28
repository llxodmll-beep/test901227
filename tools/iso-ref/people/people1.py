"""입체 사람(2026-12-28 사용자 요청 「다리가 안 보여」 · 「상체도 입체로」 · 「레퍼런스 교안에도 새 입체 인물 넣어줘」). 실기평가표 해설 4쪽과 레퍼런스 교안 83 · 84쪽의 사람.
차례(PP = 작업 폴더): PP=폴더 python3 people1.py(빚기 · scikit-image 필요) → python(bpy) people2.py(줄이고 펼치기) → python3 paint.py(칠하기) → python(bpy) isoman.py 결과폴더(그리기)
자세는 CASTS, 옷 색 · 등판 글자 · 얼굴은 people_col.py. 어느 방에 앉히는지(자리 · 치수)는 시설 자료라 여기에 두지 않는다."""
import numpy as np
from scipy.interpolate import PchipInterpolator as PC
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def ell(P,c,r):
    p=P-np.float32(c); r=np.float32(r); k0=np.linalg.norm(p/r,axis=-1); k1=np.linalg.norm(p/(r*r),axis=-1)+1e-9; return k0*(k0-1)/k1
def cap(P,a,b,ra,rb):
    a,b=np.float32(a),np.float32(b); d=b-a; t=np.clip(((P-a)@d)/(d@d),0,1); return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
def rbox(P,c,h,r): q=np.abs(P-np.float32(c))-np.float32(h)+r; return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def rotz(P,c,a): c=np.float32(c); p=P-c; C,S=np.cos(a),np.sin(a); return np.stack([p[...,0]*C+p[...,1]*S,-p[...,0]*S+p[...,1]*C,p[...,2]],-1)
def rotx(p,a): C,S=np.cos(a),np.sin(a); return np.stack([p[...,0],p[...,1]*C+p[...,2]*S,-p[...,1]*S+p[...,2]*C],-1)
ZK=[.47,.53,.62,.74,.86,.95,1.0,1.035,1.07,1.10]
TA=PC(ZK,[.176,.186,.182,.183,.192,.198,.185,.140,.088,.066]); TB=PC(ZK,[.120,.128,.124,.122,.126,.122,.108,.090,.070,.058]); TC=PC(ZK,[-.075,-.075,-.07,-.062,-.052,-.045,-.040,-.035,-.028,-.024])
class Man:
    def __init__(s,**k):
        s.stand=False; s.lean=.05; s.yaw=0; s.pit=.12; s.reach=0; s.hs=0; s.pen=False; s.radio=False; s.leg=((.0,.03),(.0,0)); s.L=s.R=None; s.kit='nav'; s.__dict__.update(k)
        s.dz=.335 if s.stand else 0
        sh=lambda x:np.float32([x[0],x[1]+s.lean*(x[2]-.57),x[2]+s.dz])
        s.S=[sh((-.164,-.048,.985)),sh((.164,-.048,.985))]; s.hc=np.float32([0,-.012+s.lean*.66,1.228+s.dz])
        d=[((-.262,.10,.79),(-.165,.355,.815),(-.12,.45,.80)),((.262,.10,.79),(.165,.355,.815),(.12,.45,.80))]
        s.A=[]
        for i,o in enumerate((s.L,s.R)): e,w,h=[np.float32(q) for q in (o or d[i])]; s.A.append((s.S[i],e+(0 if o else np.float32([0,s.reach*.5,0])),w+(0 if o else np.float32([0,s.reach,0])),h+(0 if o else np.float32([0,s.reach,0]))))
    def T(s,P): Q=P.copy(); Q[...,2]-=s.dz; Q[...,1]-=s.lean*(Q[...,2]-.57); return Q      # 몸통 자리(곧게 편)
    def H(s,P): return rotx(rotz(P,s.hc,s.yaw),-s.pit)
    def torso(s,P):
        q=s.T(P); z=np.clip(q[...,2],.47,1.10); a,b,c=TA(z),TB(z),TC(z); e=2.35; r=(np.abs(q[...,0]/a)**e+np.abs((q[...,1]-c)/b)**e)**(1/e); d=(r-1)*np.minimum(a,b)*.92
        w=np.exp(-((z-.60)/.075)**2)*(.6+.4*np.sin(q[...,0]*27+q[...,1]*19+1)); d=d-.0036*w*np.sin(z*78+q[...,0]*22+np.sin(q[...,0]*17+q[...,1]*9)*2.2)-.0025*np.exp(-((z-.80)/.07)**2)*np.sin(z*60-np.abs(q[...,0])*38)
        d=d-.004*np.clip((.56-z)/.05,0,1)
        return np.maximum(d,np.maximum(.505-q[...,2],q[...,2]-1.085))
    def sleeve(s,P,i):
        S,E,W,_=s.A[i]; d=smin(cap(P,S,E,.066,.053),cap(P,E,W,.053,.041),.025); t=np.linalg.norm(P-E,axis=-1); u=P@np.float32([.3,.6,.9]); return d-.0035*np.exp(-(t/.075)**2)*np.sin(u*105)-.0018*np.sin(P@np.float32([40,55,70]))*np.exp(-(t/.13)**2)
    def cuff(s,P,i): _,E,W,_=s.A[i]; d=(W-E)/np.linalg.norm(W-E); return cap(P,W-d*.018,W+d*.016,.0445,.0445)
    def hand(s,P,i):
        _,E,W,Hn=s.A[i]; f=(Hn-W)/np.linalg.norm(Hn-W); sg=-1 if i==0 else 1; up=np.float32([0,0,1]); up=up-f*(f@up)
        if np.linalg.norm(up)<.3: up=np.float32([0,-1,0])-f*(f@np.float32([0,-1,0]))
        up/=np.linalg.norm(up); sd=np.cross(f,up); m=W+f*.055; q=P-m; q=np.stack([q@sd,q@f,q@up],-1); d=smin(cap(P,W,W+f*.03,.029,.028),ell(q,(0,0,0),(.040,.047,.021)),.015); grip=(s.radio or s.pen) and i==1
        for k in range(4):
            x=(k-1.5)*.0185; a=np.float32([x,.035,.002]); b=np.float32([x*1.02,.066,-.004 if not grip else -.016]); c=np.float32([x*.98,.093-.006*abs(k-1.4),-.016]) if not grip else np.float32([x*.95,.052,-.040]); d=smin(d,smin(cap(q,a,b,.0100,.0094),cap(q,b,c,.0094,.0078),.004),.007)
        th=-sg; d=smin(d,smin(cap(q,(th*.028,-.018,-.004),(th*.050,.012,-.012),.0125,.0105),cap(q,(th*.050,.012,-.012),(th*(.052 if not grip else .03),.040,-.016 if not grip else -.03),.0105,.0085),.005),.012); return d
    def neck(s,P): q=s.T(P); return np.maximum(cap(q,(0,-.028,1.0),(0,-.012,1.17),.056,.052),1.02-q[...,2])
    def collar(s,P):
        q=s.T(P); z=q[...,2]; t=(z-1.045)/.06; r=np.hypot(q[...,0]/1.06,q[...,1]+.024-.01*t); R0=.079-.010*t+.005*np.clip(-q[...,1]*12,0,1); d=np.abs(r-R0)-.0075; d=np.maximum(d,np.maximum(1.03-z,z-1.108-.012*np.clip(-(q[...,1]+.024)/.07,-1,1))); return np.maximum(d,.012-np.hypot(np.maximum(q[...,1]-.02,0)*0+np.abs(q[...,0])+(q[...,1]<0)*9,0*z)-.02*np.clip(t,0,1)+0)
    def head(s,P):
        q=s.H(P); d=ell(q,(0,-.004,.012),(.082,.100,.108)); d=smin(d,ell(q,(0,.030,-.058),(.060,.062,.052)),.045); d=smin(d,ell(q,(0,.096,-.020),(.0098,.0135,.019)),.012); d=smin(d,ell(q,(0,.082,-.062),(.022,.014,.012)),.012)
        for g in(-1,1): d=smin(d,ell(q,(g*.0865,-.002,-.014),(.011,.019,.030)),.006)
        return d
    def hair(s,P):
        q=s.H(P); th=np.arctan2(q[...,0],-(q[...,1]+.035)); el=q[...,2]; st=.0016*np.sin(th*17+el*26+np.sin(el*40))+.0013*np.sin(th*34-el*31+1.3)+.0007*np.sin(th*71+el*50)
        d=ell(q,(0,-.006,.020),(.0935,.112,.115))-st*np.clip((np.hypot(q[...,0],q[...,1]+.035)-.015)/.03,0,1); k1=.060+.008*np.sin(q[...,0]*75+.6)+.10*q[...,0]-1.6*np.maximum(np.abs(q[...,0])-.05,0)*0-q[...,2]; k2=np.maximum(q[...,1]-(.014-.55*np.maximum(-q[...,2]-.012,0)+.9*np.maximum(q[...,2]-.015,0)),-.088+.5*np.maximum(q[...,1]+.055,0)-q[...,2]); d=np.maximum(d,smin(k1,k2,.018)*.8)
        for g in(-1,1): d=np.maximum(d,-ell(q,(g*.098,.004,-.016),(.030,.026,.037)))
        return d
    def band(s,P): q=s.H(P); r=np.hypot(q[...,0]*1.05,q[...,2]-.018); return np.maximum(np.maximum(np.abs(r-.127)-.0065,np.abs(q[...,1]+.004)-.0165),-.012-q[...,2])
    def cups(s,P):
        q=s.H(P); d=9.
        for g in(-1,1): p=q-np.float32([g*.112,.0,-.014]); d=np.minimum(d,np.hypot(np.maximum(np.hypot(p[...,1]/.95,p[...,2]/1.12)-.026,0),np.maximum(np.abs(p[...,0])-.009,0))-.010)
        return d
    def boom(s,P): q=s.H(P); return np.minimum(smin(cap(q,(-.120,.018,-.035),(-.102,.085,-.062),.0045,.0042),cap(q,(-.102,.085,-.062),(-.045,.122,-.070),.0042,.004),.004),ell(q,(-.040,.124,-.070),(.014,.011,.011)))
    def legs(s,P):
        d=ell(P,(0,-.055,.572) if not s.stand else (0,-.05,.90),(.188,.150,.105) if not s.stand else (.175,.125,.13)); hz=.57 if not s.stand else .88
        for g,(sp,fw) in zip((-1,1),s.leg):
            if s.stand: H,K,A=(g*.088,-.05,hz),(g*(.105+sp),-.03+fw*.6,.49),(g*(.112+sp),-.06+fw,.075)
            else: H,K,A=(g*.088,-.06,hz),(g*(.118+sp),.375+s.reach*.4,.578),(g*(.118+sp*.9),.405+s.reach*.4+fw,.085)
            H,K,A=map(np.float32,(H,K,A)); l=smin(cap(P,H,K,.092 if s.stand else .088,.066),cap(P,K,A,.066,.063),.03); t=np.linalg.norm(P-K,axis=-1); a=np.linalg.norm(P-A,axis=-1); l=l-.004*np.exp(-(t/.07)**2)*np.sin(P@np.float32([20,60,85]))-.0035*np.exp(-(a/.09)**2)*np.sin(P[...,2]*120+P[...,0]*30); d=smin(d,l,.035)
        return np.maximum(d,.062-P[...,2])
    def foot(s,P,i):
        g=(-1,1)[i]; sp,fw=s.leg[i]; A=(g*(.112+sp),-.06+fw) if s.stand else (g*(.118+sp*.9),.405+s.reach*.4+fw); return rotz(P,(A[0],A[1],0),-g*.13)
    def shoe(s,P,i): q=s.foot(P,i); d=smin(ell(q,(0,-.03,.045),(.044,.075,.060)),ell(q,(0,.095,.028),(.051,.095,.040)),.04); d=smin(d,cap(q,(0,0,.05),(0,-.01,.10),.043,.043),.02); return np.maximum(d,.016-q[...,2])
    def sole(s,P,i): q=s.foot(P,i); d=smin(np.hypot(q[...,0]/1.0,(q[...,1]+.04)/1.25)-.050,np.hypot(q[...,0]/1.0,(q[...,1]-.09)/1.75)-.057,.06); return np.maximum(d,np.maximum(-q[...,2],q[...,2]-.020))
    def tool(s,P):
        _,E,W,Hn=s.A[1]; f=(Hn-W)/np.linalg.norm(Hn-W); m=W+f*.10
        if s.pen: return cap(P,m+np.float32([-.012,.0,-.035]),m+np.float32([.03,-.05,.07]),.0048,.0048)
        q=P-m-np.float32([-.012,.022,.02]); return np.minimum(rbox(q,(0,0,0),(.029,.019,.062),.007),np.minimum(cap(q,(-.016,0,.06),(-.016,0,.175),.0065,.0045),cap(q,(.014,0,.06),(.014,0,.075),.008,.008)))
    def parts(s):
        g={'jk':[(lambda P:smin(smin(s.torso(P),s.sleeve(P,0),.05),s.sleeve(P,1),.05),.006)],'leg':[(s.legs,.0065)],'cuff':[(lambda P:np.minimum(s.cuff(P,0),s.cuff(P,1)),.006)],'col':[(s.collar,.0045)],'neck':[(s.neck,.008)],'head':[(s.head,.0042)],'hair':[(s.hair,.0036)],'hl':[(lambda P:s.hand(P,0),.0034)],'hr':[(lambda P:s.hand(P,1),.0034)]}
        for i in(0,1): g['sh%d'%i]=[(lambda P,i=i:s.shoe(P,i),.005)]; g['so%d'%i]=[(lambda P,i=i:s.sole(P,i),.005)]
        if s.hs: g['band']=[(s.band,.0035)]; g['cups']=[(s.cups,.0035)]
        if s.hs==2: g['boom']=[(s.boom,.003)]
        if s.pen or s.radio: g['tool']=[(s.tool,.003)]
        return {k:v[0] for k,v in g.items()}
LAP=((-.265,.07,.80),(-.17,.28,.70),(-.12,.36,.665))
CASTS={ # 통제석 넷 · 평가관 셋 · 지휘관(서 있음)
 'c0':dict(kit='blk',hs=1,yaw=.10,pit=.16,leg=((.0,.03),(.03,-.05))),
 'c1':dict(kit='blk',hs=2,yaw=-.16,pit=.05,L=((-.275,.09,.84),(-.185,.10,1.045),(-.150,.075,1.13)),leg=((.03,.04),(.01,.05))),
 'c2':dict(kit='blk',hs=1,yaw=-.06,pit=.24,pen=True,lean=.12,leg=((.0,.06),(.0,.0))),
 'c3':dict(kit='blk',hs=2,yaw=.22,pit=.08,L=LAP,leg=((.04,.03),(.02,.07))),
 'e0':dict(kit='nav',yaw=.12,pit=.10,reach=.10,lean=.12,leg=((.02,.06),(.0,-.03))),
 'e1':dict(kit='nav',yaw=-.05,pit=.32,reach=.10,lean=.17,pen=True,leg=((.0,.02),(.04,.05))),
 'e2':dict(kit='nav',yaw=-.18,pit=.06,reach=.10,lean=.10,L=((-.255,.20,.80),(-.13,.27,.985),(-.075,.225,1.075)),leg=((.03,.03),(.01,-.04))),
 'k0':dict(kit='nav',stand=True,lean=.0,yaw=-.10,pit=-.02,radio=True,R=((.275,.05,1.12),(.170,.19,1.335),(.135,.175,1.43)),L=((-.262,-.06,1.08),(-.262,.02,.86),(-.255,.045,.76)),leg=((.02,.05),(.02,-.03)))}
if __name__=='__main__':
    import sys,time; from skimage.measure import marching_cubes; from concurrent.futures import ProcessPoolExecutor
    O=__import__('os').environ['PP'] + '/'
    def one(n):
        m=Man(**CASTS[n]); out={}; lo0,hi0=np.float32([-.42,-.30,-.01]),np.float32([.42,.66,1.42+m.dz])
        for k,(f,h) in m.parts().items():
            g=[np.arange(a,b,.03,np.float32) for a,b in zip(lo0,hi0)]; c=np.stack(np.meshgrid(*g,indexing='ij'),-1); d=f(c); w=np.argwhere(d<.045)
            if len(w)==0: print('빈 조각',n,k); continue
            lo=lo0+w.min(0)*.03-.02; hi=lo0+w.max(0)*.03+.02; g=[np.arange(a,b,h,np.float32) for a,b in zip(lo,hi)]; d=f(np.stack(np.meshgrid(*g,indexing='ij'),-1)).astype(np.float32)
            v,fc,_,_=marching_cubes(d,0,spacing=(h,)*3); out[k+'_v']=(v+lo).astype(np.float32); out[k+'_f']=fc.astype(np.int32)
        np.savez(O+n+'.npz',**out); return n,sum(len(v) for k,v in out.items() if k.endswith('_f'))
    T=time.time()
    with ProcessPoolExecutor(4) as e: print(list(e.map(one,sys.argv[1:] or CASTS)),round(time.time()-T))
