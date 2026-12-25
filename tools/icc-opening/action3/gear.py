# 자비스식 장비 홀로그램 네 가지(드론 · 소방차 · 소방호스 · 복식사다리): 선과 옅은 면으로 된 입체를 돌려 그린다
import numpy as np,cv2
F=np.float32; TW=2*np.pi
def box(x0,x1,y0,y1,z0,z1,f=.10,e=1.):
    P=lambda *i:[((x0,x1)[a],(y0,y1)[b],(z0,z1)[c]) for a,b,c in i]
    return [(P((0,0,0),(1,0,0),(1,1,0),(0,1,0)),f,e),(P((0,0,1),(1,0,1),(1,1,1),(0,1,1)),f,e),(P((0,0,0),(0,0,1),(0,1,1),(0,1,0)),f,e),(P((1,0,0),(1,0,1),(1,1,1),(1,1,0)),f,e),(P((0,1,0),(1,1,0),(1,1,1),(0,1,1)),f,e),(P((0,0,0),(1,0,0),(1,0,1),(0,0,1)),f*.5,e*.5)]
def disc(c,r,ax,n=22,f=.10,e=1.):
    q=np.linspace(0,TW,n,endpoint=False); a,b=np.cos(q)*r,np.sin(q)*r; o=np.zeros(n); V=dict(x=(o,a,b),y=(a,o,b),z=(a,b,o))[ax]; return (np.stack(V,1)+np.array(c),f,e)
def cyl(c,r,h,ax,n=14,f=.10,e=1.):
    d=dict(x=0,y=1,z=2)[ax]; c0,c1=list(c),list(c); c0[d]-=h/2; c1[d]+=h/2; A,B=disc(c0,r,ax,n,f,e),disc(c1,r,ax,n,f,e); return [A,B]+[(np.array([A[0][i],A[0][(i+1)%n],B[0][(i+1)%n],B[0][i]]),f,0) for i in range(n)]
def quad(a,b,w,h,f=.12,e=1.):          # a→b 막대
    a,b=np.array(a,float),np.array(b,float); d=(b-a)/np.linalg.norm(b-a); u=np.cross(d,[0,1,0]); u=u/np.linalg.norm(u) if np.linalg.norm(u)>.01 else np.array([1.,0,0]); v=np.cross(u,d); A=[a+u*w*s+v*h*r for s,r in((-1,-1),(1,-1),(1,1),(-1,1))]; B=[p+b-a for p in A]
    return [([A[i],A[(i+1)%4],B[(i+1)%4],B[i]],f,e) for i in range(4)]+[(A,f,e),(B,f,e)]
def ln(*P,e=1.): return [(np.array(P,float),0,e,1)]
def drone(t,q):
    o=box(-.62,.66,-.10,.20,-.30,.30,.16)+box(-.34,.36,.20,.32,-.20,.20,.14,.8)
    for sx in(-1,1):
        for sz in(-1,1):
            m=(sx*1.02,.10,sz*.92); o+=quad((sx*.45,.06,sz*.22),m,.055,.045,.16); o+=cyl((m[0],.16,m[2]),.12,.26,'y',12,.2); o+=[disc((m[0],.34,m[2]),.60,'y',30,.05,.55)]
            a=t*23*sx*sz+sx; c,s=np.cos(a)*.58,np.sin(a)*.58; o+=ln((m[0]-c,.34,m[2]-s),(m[0]+c,.34,m[2]+s),e=1.3)
        o+=ln((sx*.34,-.1,-.30),(sx*.46,-.62,-.56),e=.9)+ln((sx*.34,-.1,.30),(sx*.46,-.62,.56),e=.9)
    for sz in(-1,1): o+=ln((-.72,-.62,sz*.56),(.72,-.62,sz*.56),e=1.1)
    return o+box(.18,.54,-.44,-.14,-.17,.17,.2)+[disc((.55,-.29,0),.10,'x',14,.4,1.4)]
def truck(t,q):
    W=.52; o=box(-1.62,.42,-.42,.62,-W,W,.12)
    pr=[(.46,-.42),(1.62,-.42),(1.66,-.02),(1.46,.52),(.46,.56)]; o+=[([(x,y,z) for x,y in pr],.13,1.) for z in(-W,W)]+[([(*pr[i],-W),(*pr[(i+1)%5],-W),(*pr[(i+1)%5],W),(*pr[i],W)],.13,1.) for i in range(5)]
    o+=[([(1.645,.05,-W*.86),(1.645,.05,W*.86),(1.49,.46,W*.86),(1.49,.46,-W*.86)],.30,.9)]
    for z in(-W-.01,W+.01):
        o+=[([(x0,.06,z),(x1,.06,z),(x1-(.09 if x1>1.2 else 0),.44,z),(x0,.44,z)],.26,.9) for x0,x1 in((.54,.92),(1.0,1.50))]
        for x0,x1 in((-1.52,-.96),(-.90,-.30),(-.24,.34)): o+=[([(x0,-.16,z),(x1,-.16,z),(x1,.50,z),(x0,.50,z)],.05,.9)]+[(np.array([(x0,y,z),(x1,y,z)]),0,.32,1) for y in np.linspace(-.05,.40,6)]
        for x in(-.98,1.08): o+=[disc((x,-.44,z*1.01),.27,'z',22,.5,1.2),disc((x,-.44,z*1.03),.13,'z',14,.2,1.)]
        o+=ln((-1.55,.90,z*.62),(.30,.90,z*.62),e=1.1)
    for x in np.linspace(-1.5,.25,9): o+=ln((x,.90,-W*.62),(x,.90,W*.62),e=.7)
    for x in(-1.5,.25): o+=ln((x,.62,-W*.62),(x,.90,-W*.62),e=.7)+ln((x,.62,W*.62),(x,.90,W*.62),e=.7)
    b=.5+.5*np.sin(t*11); return o+box(.98,1.20,.54,.68,-.40,0,.25+.6*b,1.2)+box(.98,1.20,.54,.68,0,.40,.85-.6*b,1.2)
def hose(t,q):
    o=[]; H=.13
    k=np.linspace(0,TW*4.6,150); r=.16+.72*k/k[-1]; C=np.stack([np.cos(k)*r,np.sin(k)*r],1)
    for z in(-H,H): o+=[(np.c_[C,np.full(150,z)],0,1.15,1)]
    for i in range(0,149,4): o+=[(np.array([(*C[i],-H),(*C[i],H)]),0,.38,1)]
    e=C[-1]; T=[(e[0]+s*1.0,e[1]-.62*np.sin(s*1.7),0) for s in np.linspace(0,.55,14)]
    for z in(-H*.8,H*.8): o+=[(np.array([(a,b,z) for a,b,_ in T]),0,1.1,1)]
    x,y=T[-1][0],T[-1][1]; o+=cyl((x+.10,y,0),.15,.16,'x',14,.25)+cyl((x+.30,y,0),.10,.26,'x',14,.2)+cyl((x+.50,y,0),.15,.14,'x',14,.3)
    n=np.random.default_rng(4)
    for i in range(16): a,b=n.uniform(-.30,.30),n.uniform(-.25,.25); u=(t*1.7+n.uniform(0,1))%1; L=.62; p=lambda s:(x+.6+s*L,y+a*s*.8-.10*s*s,b*s); o+=ln(p(u*.85),p(min(u*.85+.15,1)),e=.8*(1-u))
    return o
def ladder(t,q):
    o=[]; ex=q*q*(3-2*q)
    def sec(y0,y1,w,z,n):
        r=[]
        for s in(-1,1): r+=quad((s*w,y0,z),(s*w,y1,z),.035,.05,.22)
        for y in np.linspace(y0+.12,y1-.12,n): r+=ln((-w,y,z-.02),(w,y,z-.02),e=.95)+ln((-w,y,z+.02),(w,y,z+.02),e=.5)
        return r
    o+=sec(-1.35,.35,.36,0,7); u=-1.18+1.12*ex; o+=sec(u,u+1.62,.28,.12,7)
    for s in(-1,1): o+=box(s*.36-.07,s*.36+.07,-1.45,-1.35,-.07,.07,.4)+box(s*.28-.05,s*.28+.05,u+1.62,u+1.70,.07,.17,.4)
    return o+ln((.0,.30,.06),(.0,-1.0,.2),e=.8)+[disc((0,.24,.06),.07,'z',12,.3,1.)]
AMB=np.array([.06,.42,1.45],F); WHT=np.array([.50,.78,1.05],F)
#      모양, 크기, 기본 각도, 흔들림, 위아래 기울기, 중심 올림, 자세 기울임
G=[(drone,50,-.62,.55,.42,0,0),(truck,52,-.62,.42,.24,0,0),(hose,60,-.42,.40,.12,14,0),(ladder,50,.50,.55,.10,0,.16)]
LAB=[None]*4
for i in range(4): j=cv2.imread(f'l{i}.png',-1).astype(F)/255; LAB[i]=j[...,3]
SS=2; N=250; _u=np.clip((N/2-np.abs(np.arange(N)-N/2+.5))/14,0,1).astype(F); EDGE=(_u[:,None]*_u[None])[...,None]
def draw(i,t,age):       # 250x250 빛(더하기) + 어둡게 할 가림
    fn,sc,a0,am,el,up,tilt=G[i]; q=float(np.clip(age/1.1,0,1)); a=a0+am*np.sin(t*.95+i*1.3)+(1-q)**2*2.2; Fs=fn(t,float(np.clip((age-.45)/1.0,0,1)))
    c,s=np.cos(a),np.sin(a); C,S=np.cos(el),np.sin(el); ct,st=np.cos(tilt),np.sin(tilt); M=np.array([[1,0,0],[0,C,-S],[0,S,C]])@np.array([[c,0,s],[0,1,0],[-s,0,c]])@np.array([[ct,st,0],[-st,ct,0],[0,0,1]])
    im=np.zeros((N*SS,N*SS,3),F); al=np.zeros((N*SS,N*SS),F); L=[]
    for f in Fs:
        P=np.asarray(f[0],float)@M.T; k=5.2/(5.2-P[:,2]); X=np.stack([N/2+P[:,0]*k*sc,N/2-8-up-P[:,1]*k*sc],1)*SS; L.append((P[:,2].mean()+(.03 if len(f)>3 else 0),P[:,2],X,f[1],f[2],len(f)>3))
    for d,z,X,fi,e,op in sorted(L,key=lambda v:v[0]):
        I=np.int32(np.round(X*16)); g=float(np.clip(.62+.30*d,.25,1.15))
        if not op and fi>0: m=np.zeros(al.shape,np.uint8); cv2.fillPoly(m,[I],255,cv2.LINE_AA,4); m=m.astype(F)/255; im=im*(1-m*.62)[...,None]+(m*fi*g*.55)[...,None]*AMB; al=np.maximum(al,m*.55)
        if e>0: cv2.polylines(im,[I],not op,tuple(float(v) for v in (AMB*.62+WHT*.30)*e*g),2,cv2.LINE_AA,4)
    im=cv2.resize(im,(N,N),interpolation=cv2.INTER_AREA); al=cv2.resize(al,(N,N),interpolation=cv2.INTER_AREA)
    im*=EDGE; y=np.arange(N,dtype=F)[:,None]; sw=205-190*np.clip(age/.65,0,1); rev=np.clip((y-sw)/10,0,1); band=np.exp(-((y-sw)/5)**2)*(age<.75)     # 아래에서 위로 훑어 켜짐
    scan=.86+.14*np.sin(y*1.9-t*16); hum=1-.10*(np.sin(t*37+i*2)>.93); im=im*(rev*scan*hum)[...,None]; im+=(band*(cv2.GaussianBlur(al,(0,0),6)+.12)*np.exp(-((np.arange(N,dtype=F)[None]-N/2)/70)**4))[...,None]*WHT*.9
    im=im*1.75+cv2.GaussianBlur(im,(0,0),5)*.8; return im,al*rev
def put(c,i,cx,cy,t,age,dst):   # c 에 바로 얹는다. dst = 고리에서 오는 선의 시작점
    if age<=0: return
    o=float(np.clip(age/.25,0,1)); im,al=draw(i,t,age); b=np.zeros((*c.shape[:2],3),F); P=lambda x,y:(int(x*16),int(y*16)); col=lambda k:tuple(float(v) for v in AMB*k)
    by=cy+88; s=1 if cx>dst[0] else -1; e=np.array([cx-s*84.,by]); m=np.array([dst[0]+s*26.,by]); l=np.clip(age/.30,0,1); d=np.array(dst,float); q=min(l*2,1); cv2.line(b,P(*d),P(*(d+(m-d)*q)),col(.55),1,cv2.LINE_AA,4)
    if l>.5: cv2.line(b,P(*m),P(*(m+(e-m)*(l*2-1))),col(.55),1,cv2.LINE_AA,4)
    cv2.circle(b,P(*d),3*16,tuple(float(v) for v in WHT*.9*o),-1,cv2.LINE_AA,4)
    for r,k,w in((84,.85,2),(66,.45,1)): cv2.ellipse(b,P(cx,by),(int(r*o*16),int(r*.20*o*16)),0,0,360,col(k),w,cv2.LINE_AA,4)
    for j in range(3): a=np.degrees(t*1.1)+j*120; cv2.ellipse(b,P(cx,by),(int(96*o*16),int(19*o*16)),0,a,a+46,col(.95),2,cv2.LINE_AA,4)
    x0,y0=int(cx-N/2),int(cy-N/2); x1=min(x0+N,c.shape[1]); w=x1-x0; R=c[y0:y0+N,x0:x1]; R*=(1-al[:,:w]*.55*o)[...,None]
    yy=np.arange(N,dtype=F)[:,None]; xx=np.arange(N,dtype=F)[None]; v=np.clip((N/2+88-yy)/170,0,1); cone=np.exp(-((xx-N/2)/(62+34*v))**6)*(1-v)**1.6*np.clip((N/2+92-yy)/22,0,1)*.075*o; R+=cone[:,:w,None]*AMB
    Y0,Y1=int(min(by-46,dst[1]-24)),int(max(by+46,dst[1]+24)); X0,X1=int(max(min(cx-130,dst[0]-24),0)),int(min(max(cx+130,dst[0]+24),c.shape[1])); z=b[Y0:Y1,X0:X1]; c[Y0:Y1,X0:X1]+=z+cv2.GaussianBlur(z,(0,0),4)*.7
    R+=im[:,:w]
    la=np.clip((age-.35)/.35,0,1)
    if la>0: L=LAB[i]*la; h,wl=L.shape; X=int(cx-wl/2); Y=int(by+38-h/2); wl=min(wl,c.shape[1]-X); L=L[:,:wl,None]; c[Y:Y+h,X:X+wl]=c[Y:Y+h,X:X+wl]*(1-L)+L*np.array([.72,.86,1.0],F)
if __name__=='__main__':
    o=[]
    for t,age in((1.,.30),(2.,1.2),(3.6,3.)):
        c=np.full((300,1000,3),.008,F)
        for i in range(4): put(c,i,130+i*245,135,t,age,(130+i*245-122,60))
        o.append((np.clip(c,0,1)**(1/2.2)*255).astype(np.uint8))
    cv2.imwrite('gear.jpg',cv2.resize(np.vstack(o),None,fx=1.8,fy=1.8,interpolation=cv2.INTER_CUBIC),[1,92])
