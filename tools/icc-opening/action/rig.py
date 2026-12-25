# 지휘관 그림 한 장을 관절별로 나눠 움직이는 뼈대(그림 좌표 = 500x1200)
import numpy as np,cv2
def _load():
    i=cv2.imread('src.png',-1); a=i[...,3]; k=np.ones((7,7),np.uint8); cl=cv2.morphologyEx(a,cv2.MORPH_CLOSE,k); hole=((cl>200)&(a<200)).astype(np.uint8); i[...,:3]=cv2.inpaint(i[...,:3],cv2.dilate(hole,np.ones((3,3),np.uint8)),3,cv2.INPAINT_TELEA); a=cl
    s=cv2.resize(i[...,:3],(500,1200),interpolation=cv2.INTER_LANCZOS4); s=np.clip(s.astype(np.float32)*1.45-cv2.GaussianBlur(s,(0,0),2.2).astype(np.float32)*.45,0,255)
    a=cv2.resize(a,(500,1200),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255; a=np.clip((cv2.GaussianBlur(a,(0,0),2.2)-.62)/.30,0,1)   # 가장자리 흰 테 깎기
    inner=(a>.98).astype(np.uint8); inner=cv2.erode(inner,np.ones((5,5),np.uint8)); d,lab=cv2.distanceTransformWithLabels(1-inner,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.nonzero(inner); lut=np.zeros((lab.max()+1,2),int); lut[lab[ys,xs]]=np.c_[ys,xs]; q=lut[lab]; s=np.where((inner>0)[...,None],s,s[q[...,0],q[...,1]])  # 바깥 화소는 안쪽 색으로
    return s,a
S,A=_load()
def pm(*p,soft=1.2):
    m=np.zeros((1200,500),np.uint8); cv2.fillPoly(m,[np.int32(p)],255,cv2.LINE_AA); return cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),soft)
RARM=[(8,380),(30,340),(75,283),(112,268),(140,300),(160,375),(140,455),(119,505),(117,625),(137,672),(138,700),(116,732),(92,737),(58,718),(0,640)]
FARM=[(337,232),(343,186),(356,176),(378,172),(388,100),(425,100),(425,200),(445,300),(500,370),(500,425),(465,456),(420,455),(393,430),(386,408),(384,350),(372,322),(338,294)]
mR,mF=pm(*RARM),pm(*FARM)
HEM=[(0,0),(500,0),(500,560),(402,590),(400,655),(340,675),(287,690),(200,675),(112,652),(108,560),(0,560)]
mT=pm(*HEM)*(1-mR)*(1-mF)
def part(m,rgb=S): a=np.clip(A*m,0,1); return np.dstack([(rgb/255)**2.2*a[...,None],a]).astype(np.float32)
# 다리: 허벅지(무릎 보호대까지) · 정강이 · 장화
s2=S.copy(); s2[640:712,85:250]=S[712:713,85:250]; s2[640:705,250:405]=S[705:706,250:405]; _h=np.zeros((1200,500),np.uint8); cv2.fillPoly(_h,[np.int32([(80,640),(146,640),(152,700),(140,752),(80,752)])],1); _g=cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,(1200,500)).astype(np.float32),(0,0),5)*22; _t=S[712:760,160:235].mean((0,1)); s2=np.where(_h[...,None]>0,_t*(.80+.20*np.clip((np.arange(500)[None,:,None]-80)/60,0,1))+_g[...,None],s2); s2=s2.astype(np.float32); A2=A.copy(); A2[640:712,95:250]=1; A2[640:705,250:398]=1
def part2(m): a=np.clip(A2*m,0,1); return np.dstack([(s2/255)**2.2*a[...,None],a]).astype(np.float32)
P=dict(torso=part(mT),
 rU=part(mR*pm((0,250),(200,250),(200,520),(0,520))), rF=part(mR*pm((0,490),(200,490),(200,760),(0,760))),
 lF=part(mF),
 rT=part2(pm((112,655),(140,644),(228,644),(238,665),(243,745),(222,860),(212,925),(100,925),(80,800),(92,700))), rS=part(pm((80,850),(110,835),(205,835),(222,860),(225,1000),(196,1075),(196,1100),(70,1100))), rB=part(pm((60,1070),(215,1070),(215,1200),(60,1200))),
 rK=part(pm((112,806),(214,806),(214,924),(112,924),soft=2.5)*1.), lK=part(pm((292,796),(390,796),(390,908),(292,908),soft=2.5)*1.),
 lT=part2(pm((236,665),(250,644),(385,644),(400,665),(405,800),(392,912),(285,912),(262,850),(236,742))), lS=part(pm((246,860),(280,828),(385,828),(400,860),(400,1055),(270,1070),(240,1000))), lB=part(pm((255,1042),(450,1042),(450,1165),(255,1165))))
P['lU']=P['rU'][:, ::-1].copy()      # 가려져 있던 왼쪽 위팔은 오른쪽 위팔을 뒤집어 씀
J=dict(rSh=(100,305),rEl=(68,505),rWr=(85,620),lSh=(362,300),lEl=(440,425),lWr=(395,300),rHip=(165,690),rKn=(165,865),rAn=(135,1078),lHip=(325,685),lKn=(340,852),lAn=(330,1048),pel=(250,690))
CW,CH,OX,OY=1500,1700,750,900     # 그림판. 골반이 (OX,OY)
def bone(out,p,a,b,a2,b2,w=1.,flip=False):
    a,b,a2,b2=[np.float32(v) for v in(a,b,a2,b2)]; u=b-a; L=np.hypot(*u); u/=L; n=np.float32([-u[1],u[0]]); v=b2-a2; L2=max(np.hypot(*v),1); v=v/L2; m=np.float32([-v[1],v[0]])
    M=np.outer(v*L2/L,u)+np.outer(m*w,n); t=a2-M@a; q=cv2.warpAffine(P[p],np.float32(np.c_[M,t]),(CW,CH),flags=cv2.INTER_CUBIC); q=np.maximum(q,0); q[...,3]=np.minimum(q[...,3],1); out*=1-q[...,3:]; out+=q
def rot(d): r=np.deg2rad(d); return np.float32([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]])
BASE=dict(lean=0,ty=1.,tx=1.,rU=(0,1.),rF=(0,1.),lU=(0,1.),lF=(0,1.),rk=(0,175),ra=(-30,213),rw=1.,rb=(0,1.),lk=(15,167),la=(-10,196),lw=1.,lb=(0,1.),front='',fold=0)
def render(p):
    p={**BASE,**p}; O=np.float32([OX,OY]); out=np.zeros((CH,CW,4),np.float32); R=rot(p['lean'])@np.diag([p['tx'],p['ty']]).astype(np.float32); pel=np.float32(J['pel']); g=lambda k:O+R@(np.float32(J[k])-pel)
    def leg(s):
        h=O+(np.float32(J[s+'Hip'])-pel); k=h+np.float32(p[s+'k']); an=k+np.float32(p[s+'a']); w=p[s+'w']; bd,bs=p[s+'b']
        a=np.float32(J[s+'An']); d=rot(bd)@np.float32([0,100])*bs; bone(out,s+'B',a,a+[0,100],an,an+d,bs); bone(out,s+'S',J[s+'Kn'],J[s+'An'],k,an,w); bone(out,s+'T',J[s+'Hip'],J[s+'Kn'],h,k,w)
        v=k-h; v=v/max(np.hypot(*v),1); w2=an-k; w2=w2/max(np.hypot(*w2),1); m=v*.35+w2*.65; m/=np.hypot(*m); K=np.float32(J[s+'Kn']); ks=w*min(1,.55+.45*np.hypot(*(an-k))/200); bone(out,s+'K',K-[0,50],K+[0,50],k-m*50*ks,k+m*50*ks,w)
    def arm(s):
        sh=g(s+'Sh'); du,su=p[s+'U']; df,sf=p[s+'F']
        if s=='r': u0=np.float32(J['rEl'])-J['rSh']; f0=np.float32(J['rWr'])-J['rEl']
        else: u0=np.float32([32,200]); f0=np.float32(J['lWr'])-J['lEl']
        if s=='l' and su==1 and du==0: el=g('lEl')
        else: el=sh+rot(du+p['lean'])@u0*su
        if s=='r' and p['fold']: bone(out,'rU',J['rSh'],J['rEl'],sh,el,1.); bone(out,'rF',J['rEl'],J['rWr'],el,el+rot(du+df+p['lean'])@f0*sf,1+.25*(sf-1))
        elif s=='r': bone(out,'rF',J['rEl'],J['rWr'],el,el+rot(du+df+p['lean'])@f0*sf,1+.25*(sf-1)); bone(out,'rU',J['rSh'],J['rEl'],sh,el,1.)
        else:
            if not(su==1 and du==0): bone(out,'lU',(400,305),(432,505),sh,el,.92)
            bone(out,'lF',J['lEl'],J['lWr'],el,el+rot(df+p['lean'])@f0*sf,1+.6*(sf-1))
    for s in ('r','l'):
        if s not in p['front']: leg(s)
    t=np.float32(np.c_[R,O-R@pel]); q=np.maximum(cv2.warpAffine(P['torso'],t,(CW,CH),flags=cv2.INTER_CUBIC),0); q[...,3]=np.minimum(q[...,3],1); out*=1-q[...,3:]; out+=q
    for s in p['front']: leg(s)
    arm('l'); arm('r'); out[...,3]=np.minimum(out[...,3],1); return out
def mix(a,b,t):
    a={**BASE,**a}; b={**BASE,**b}; r={}
    for k in a: r[k]=(b if t>.5 else a)[k] if isinstance(a[k],str) or k=='fold' else tuple(np.float32(a[k])*(1-t)+np.float32(b[k])*t) if isinstance(a[k],tuple) else a[k]*(1-t)+b[k]*t
    return r
POSE=dict(
 stand={},
 runA=dict(lean=4,rk=(-12,72),ra=(-4,205),rw=1.12,rb=(4,1.12),lk=(8,165),la=(-12,110),lw=.93,lb=(0,.86),rU=(28,.95),rF=(-20,1.),lU=(-38,.75),lF=(8,1.08),ty=.97),
 runB=dict(lean=-4,lk=(16,72),la=(-2,195),lw=1.12,lb=(-4,1.12),rk=(-4,170),ra=(2,115),rw=.93,rb=(0,.86),fold=1,rU=(14,.62),rF=(-128,.92),lU=(-8,.7),lF=(-6,.94),ty=.97),
 leap=dict(lean=-9,rk=(-46,62),ra=(-22,150),rw=1.2,rb=(14,1.2),lk=(70,140),la=(52,75),lw=.95,lb=(-42,.85),rU=(78,1.),rF=(12,1.05),lU=(-88,.95),lF=(24,1.12),ty=1.0),
 land=dict(lean=17,ty=.80,tx=1.05,rk=(-104,8),ra=(-2,140),rw=1.14,rb=(8,1.08),lk=(100,70),la=(26,66),lw=1.1,lb=(-14,.95),rU=(-30,1.18),rF=(4,1.25),lU=(-62,.85),lF=(48,1.05),front='r'),
 rise=dict(lean=5,ty=.95,rk=(-52,118),ra=(-6,205),rw=1.06,lk=(50,120),la=(0,190),lw=1.05,rU=(14,1.),rF=(-10,1.),lU=(-20,.8),lF=(0,1.)),
 thrust=dict(lean=-3,rk=(-32,172),ra=(-34,208),lk=(40,165),la=(8,194),rU=(16,1.),rF=(-28,.95),lU=(-74,1.0),lF=(88,1.12)))
if __name__=='__main__':
    L=[]
    for k,p in POSE.items():
        r=render(p); c=np.full((CH,CW,3),.045,np.float32)*[.6,.9,1.6]; c=c*(1-r[...,3:])+r[...,:3]; c=(np.clip(c,0,1)**(1/2.2)*255).astype(np.uint8)[100:1500,250:1250]; c=cv2.resize(c,(450,630),interpolation=cv2.INTER_AREA); cv2.putText(c,k,(8,24),0,.7,(255,255,255),1); L.append(c)
    L.append(L[0]*0); cv2.imwrite('rig.jpg',np.vstack([np.hstack(L[:4]),np.hstack(L[4:8])]),[1,90])
