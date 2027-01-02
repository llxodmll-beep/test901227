# -*- coding: utf-8 -*-
"""12쪽 4판(2027-01-02 사용자 요청 「걸음걸이 더 자연스럽게」): 자세 그림을 잇는 대신 다리를 관절(골반 · 무릎 · 발목)로 나눠 걷게 한다.
  디딘 발은 바닥에 고정(미끄러지지 않음) · 무릎은 역산 · 뒤꿈치 닿기 → 평평 → 뒤꿈치 들기 · 체중이 실린 쪽으로 몸이 흔들림 · 두 사람의 발은 서로 엇갈림.
  부품 그림 = 코덱스(rg/uF · uB 상체, rg/legs 다리 넷, rg/boots 장화 다섯 각도). 배경 · 불 · 물 · 카메라 · 빛 = rescue12_walk.py
  python rescue12_rig.py still 번호… | <시작> <간격> [폴더]"""
import sys,os
A4=sys.argv[:]; H4=os.path.dirname(os.path.abspath(__file__)); s4=open(H4+'/rescue12_walk.py',encoding='utf8').read(); sys.argv=['x','still','0']
exec(s4.split("P1=Pair(")[0].replace("os.path.dirname(os.path.abspath(__file__))","H4")); G4={}; exec(open(H4+'/rescue12_gait.py',encoding='utf8').read().split("for n,g in ((")[0],G4); cut=G4['cut']; mid=G4['mid']; RG=R+'rg/'; FL=1615.
def med(q,navy):
    b,g,r=q[...,0],q[...,1],q[...,2]; v=q[...,:3].max(2); m=(q[...,3]>250)&(v>18)&(v<190)&((b>r+2)&(v<150) if navy else (r>b*1.45)&(v>45)&(g<r*.82)); return np.median(q[m][:,:3],0)
SH=cut(RG+'legs/out.png'); LG=[]; cols=np.where((SH[...,3]>128).sum(0)>20)[0]; grp=np.split(cols,np.where(np.diff(cols)>40)[0]+1); assert len(grp)==4,len(grp)
REF={n:cut(R+'wk/'+n+'p14/out.png')[760:1370] for n in 'FB'}
for j,c in enumerate(grp): a=SH[:,c[0]-6:c[-1]+7]; LG.append(a)
SOLE=max(int(np.where((a[...,3]>128).sum(1)>20)[0][-1]) for a in LG); TOP=min(int(np.where((a[...,3]>128).sum(1)>60)[0][0]) for a in LG); PM=973.; KN=SOLE-.55*PM; CUF=SOLE-.178*PM
BT=cut(RG+'boots/out.png'); cols=np.where((BT[...,3]>128).sum(0)>20)[0]; grp=np.split(cols,np.where(np.diff(cols)>40)[0]+1); assert len(grp)==5,len(grp); B5=[]
for c in grp: a=BT[:,c[0]-4:c[-1]+5]; ys=np.where((a[...,3]>128).sum(1)>8)[0]; B5.append(a[ys[0]+10:ys[-1]+2])
hh=[b.shape[0] for b in B5]; ww=[b.shape[1] for b in B5]; BH,BW=320,220; B5=[cv2.resize(b,(BW-20,BH),interpolation=cv2.INTER_AREA) for b in B5]; B5=[np.dstack([(b[...,:3]*.35+b[...,:3].mean(2,keepdims=True)*.65)*.74,b[...,3]]) for b in B5]; B5=[cv2.copyMakeBorder(b,0,0,10,10,cv2.BORDER_CONSTANT,value=(0,0,0,0)) for b in B5]; PIT=[24,9,0,-25,-55]; BC={}
def boot(p):
    p=round(min(24,max(-55,p))*.5)*2
    if p not in BC: i=max(k for k in range(4) if PIT[k]>=p); t=(PIT[i]-p)/(PIT[i+1]-PIT[i])*-1; BC[p]=(np.clip(mid(F(B5[i]),F(B5[i+1]),float(t)) if 0<t<1 else B5[i+int(t>=1)],0,255),(1-t)*ww[i]+t*ww[i+1])
    return BC[p]
ez_=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u))); rad=math.radians
class Man:      # o 걸음 시작 어긋남, sf 디딘 시간 비율, lift 발 드는 높이, pa 발목 움직임, hp 골반 높이, sw 좌우 흔들림, bob 위아래
    def __init__(s,cx,top,o,sf,lift,pa,hp,sw,bob,legs,tint): s.__dict__.update(locals())
    def foot(s,d,o,still,Lc):
        q=d/Lc+o; n=math.floor(q); f=q-n; sf=s.sf; P=lambda n:Lc*(n+sf/2-o)
        def ank(f):      # 디딘 동안의 발목(걷는 방향 위치, 높이)과 발 기울기
            th=18*s.pa*(1-ez_(f/.09)) if f<.09 else -36*s.pa*ez_((f-.37)/(sf-.37+.10))*(1/ez_((sf-.37)/(sf-.27)) if 1 else 1) if f>.37 else 0.
            th*=1-still; r=rad(th)
            if th>=0: x,y=-.06+.06*math.cos(r)-.09*math.sin(r),.06*math.sin(r)+.09*math.cos(r)
            else: x,y=.13-.13*math.cos(r)-.09*math.sin(r),-.13*math.sin(r)+.09*math.cos(r)
            return x,y,th
        if f<=sf: x,y,th=ank(f); return P(n)+x,y,th
        u=(f-sf)/(1-sf); x0,y0,t0=ank(sf); x1,y1,t1=ank(0); h=.02; xa,ya,_=ank(sf-h*(1-sf)); D0=Lc; a=P(n)+x0; b=P(n+1)+x1; va,vy=(x0-xa)/h,(y0-ya)/h
        H=lambda p,q_,m0,m1,u:(2*u**3-3*u*u+1)*p+(u**3-2*u*u+u)*m0+(-2*u**3+3*u*u)*q_+(u**3-u*u)*m1
        y=H(y0,y1,vy*.8,-.02,u)+s.lift*math.sin(math.pi*min(1,u*1.02))**2; x=H(a,b,va+.35*Lc,.12*Lc,u); th=H(t0,t1,-25*s.pa,0,u); return x,y,th
L1,L2=.44,.45
class Duo:
    def __init__(s,n,img,g,pm,hx,g0,g1,x0,x1,t0,t1,Lc,pf,men):
        s.n,s.g,s.pm,s.hx,s.pf,s.men=n,g,pm,hx,pf,men; s.U=cut(RG+img+'/out.png'); s.z0,s.z1=Dp(g0),Dp(g1); s.X0,s.X1=(x0-CX)*s.z0/FL,(x1-CX)*s.z1/FL; s.t0,s.t1=t0,t1; s.ln=s.z0-s.z1; s.Lc=s.ln/(round(s.ln/Lc-.06)+.06)      # 멈출 때 = 앞발을 막 디딘 때
        for m in men:
            m.tx=[]
            for j in m.legs: a=LG[j].copy(); navy=j>1; k=np.clip(med(REF[n],navy)/np.maximum(med(a,navy),1),.6,1.5); a[...,:3]=np.minimum(a[...,:3]*k*m.tint,a[...,3:]); m.tx.append(a)
    def prog(s,t):
        T=s.t1-s.t0; x=min(max(t-s.t0,0),T); a=1.25; v=s.ln/(T-a/2); return v*x if x<T-a else s.ln-v*(T-x)**2/(2*a)
    def draw(s,t,cam,roi=None):
        d=s.prog(t); e=max(0,t-s.t1); still=ez_((t-s.t1+.75)/1.15); cd,tx,ty=cam; zb=s.z1+s.ln-d
        def pr(X,sd,h):      # 걷는 방향 sd(m) · 높이 h → 화면
            Z=s.z1+s.ln-sd; w=FL*1.55/Z/452; c=1/(1-cd*w); return CX+(FL*X/Z-tx*w*c)*c,HZ+(FL*(1.55-h)/Z-ty*w*c)*c,FL/Z*c
        bx=lambda sd:s.X0+(s.X1-s.X0)*min(1.02,sd/s.ln)
        cx,cy,cs=pr(bx(d),d,0); SS=2; x0,y0=int(max(0,cx-.62*cs)),int(max(0,cy-2.0*cs)); x1,y1=int(min(W,cx+.62*cs)),int(min(H,cy+.30*cs)); x0,y0,x1,y1=roi or (x0,y0,x1,y1); w_,h_=(x1-x0)*SS,(y1-y0)*SS; C=np.zeros((h_,w_,4),F); parts=[]; body=[]; feet=[]
        for m in s.men:
            FT=[]; 
            for k,sd in enumerate((-1,1)): o=m.o+(.5 if k else 0); FT.append(s_:=m.foot(d,o,still,s.Lc))
            f=(d/s.Lc+m.o)%1; mv=1-.9*still; br=.004*math.sin(C2*t/4+s.pf)*min(1,e/1.5); ph=2*math.pi*(f-m.sf/2)
            hp=m.hp+m.bob*math.cos(2*ph)*mv+br*.3; sx=-m.sw*math.cos(ph)*mv
            for X_,y_,_ in FT:      # 다리가 닿는 높이까지만
                if y_<.2: hp=min(hp,y_+math.sqrt(max(.01,((L1+L2)*.997)**2-(X_-d)**2)))
            body.append((sx,hp-m.hp,m.sw*.55*math.sin(ph+.5)*mv,br)); 
            for k,(X_,y_,th) in enumerate(FT):
                sd=-1 if k==0 else 1; hX=bx(d)+m.cx+sx+sd*.083; aX=bx(X_)+m.cx+sd*.088+sx*.12; D_=min((L1+L2)*.999,math.hypot(X_-d,hp-y_)); g1=math.atan2(X_-d,hp-y_); ca=(L1*L1+D_*D_-L2*L2)/(2*L1*D_); A=g1+math.acos(max(-1,min(1,ca))); kx,ky=d+L1*math.sin(A),hp-L1*math.cos(A); parts.append((X_,m,k,hX,hp,(hX*.52+aX*.48+sd*.030*max(0,min(1,(A+math.atan2(kx-X_,ky-y_)-.25)/.8))),kx,ky,aX,X_,y_,th)); feet.append((aX,X_,y_,th))
        for X_,m,k,hX,hp,kX,kx,ky,aX,ax,ay,th in sorted(parts,key=lambda q:q[0]):
            tex=m.tx[k]; r=rad(th)
            # 장화
            heel=pr(aX,ax-.06*math.cos(r)+.09*math.sin(r),ay-.06*math.sin(r)-.09*math.cos(r)); toe=pr(aX,ax+.125*math.cos(r)+.09*math.sin(r),max(0,ay+.125*math.sin(r)-.09*math.cos(r))); yb=max(heel[1],toe[1]); cf=.058/L2; cu=pr(aX*(1-cf)+kX*cf,ax*(1-cf)+kx*cf,ay*(1-cf)+ky*cf); b,bw=boot(th); sc=toe[2]/1350.; ytop=cu[1]-.035*cu[2]; wd=bw*sc*.97; ax_=pr(aX,ax,ay)[0]
            M=np.float64([[wd/(BW-20)*SS,0,(ax_-x0-wd/2-10*wd/(BW-20))*SS],[0,(yb-ytop)/BH*SS,(ytop-y0)*SS]]); red=max(1,int(1/max(M[0,0],.05))//2*2); q=b
            if M[0,0]<.5: q=cv2.pyrDown(q); M[:,:2]*=2
            J=np.clip(cv2.warpAffine(q,M,(w_,h_),flags=cv2.INTER_LINEAR),0,255); dk=1-.25*min(1,max(0,(zb+.0-(s.z1+s.ln-ax))*-1/.4)); J[...,:3]*=dk; C=C*(1-J[...,3:]/255)+J
            # 바지: 위 끝 → 무릎 → 밑단을 한 장의 천으로
            V=[];      # (화면 y, 그림 줄, 화면 x, 배율, 밝기)
            A=math.atan2(kx-d,hp-ky); B_=math.atan2(ax-kx,ky-ay); top=m.top-hp+.0
            for u in np.linspace(0,1,40): h=(m.top+hp-m.hp)*(1-u)+ky*u; v=max(0,(hp-h)/max(.01,hp-ky)); px=pr(hX+(kX-hX)*v,d+(kx-d)*v,h); V.append((px[1],TOP+(KN-TOP)*u,px[0],px[2]*(1.10-.10*u),1+.16*math.sin(A)*v))
            for u in np.linspace(0,1,40)[1:]: v=u*(1-cf); px=pr(kX+(aX-kX)*v,kx+(ax-kx)*v,ky+(ay-ky)*v); V.append((px[1],KN+(CUF-KN)*u,px[0],px[2],1+.62*math.sin(B_)*ez_(u*2.2) if B_<0 else 1+.1*math.sin(B_)))
            V=np.float64(V); V[:,0]=np.maximum.accumulate(V[:,0]+np.arange(len(V))*1e-4); ker=np.ones(7)/7
            for c in (2,3,4): V[:,c]=np.convolve(np.pad(V[:,c],3,'edge'),ker,'valid')
            ys=y0+(np.arange(h_)+.5)/SS; ok=(ys>=V[0,0])&(ys<=V[-1,0]+.04*V[-1,3]*.5); it=lambda c:np.interp(ys,V[:,0],V[:,c]); sy,xc,kk,li=it(1),it(2),it(3)/PM*.93,it(4); sy=sy+np.maximum(0,ys-V[-1,0])/np.maximum(kk,1e-3)
            xs=x0+(np.arange(w_)+.5)/SS; mx=F((xs[None]-xc[:,None])/kk[:,None]+tex.shape[1]/2); my=F(np.repeat(np.where(ok,sy,-99)[:,None],w_,1)); lv=max(0,int(math.floor(math.log2(max(1,.5/kk.mean()/1.)))));  q=tex
            for _ in range(lv): q=cv2.pyrDown(q); mx=mx/2; my=my/2
            J=np.clip(cv2.remap(q,mx,my,cv2.INTER_LINEAR),0,255); cr=F(sy>CUF+5); J*=(1-np.clip((F(sy)-CUF-2)/4,0,1))[:,None,None]; J[...,:3]*=F(li)[:,None,None]
            J[...,:3]=np.minimum(J[...,:3],J[...,3:]); C=C*(1-J[...,3:]/255)+J
        # 상체: 두 사람 사이를 부드럽게 이어 각자의 골반을 따라 움직인다
        K=cs/s.pm*SS; U=s.U; lv=1.
        while K*lv<.5: U=cv2.pyrDown(U); lv*=2
        gx,gy=np.meshgrid(np.arange(w_,dtype=F),np.arange(h_,dtype=F)); X=(gx/SS+x0-cx)/cs; h=(cy-(gy/SS+y0))/cs; a,b=s.men[0].cx,s.men[1].cx; w=np.clip((X-a-.06)/(b-a-.12),0,1); w=w*w*(3-2*w); up=np.clip((h-.9)/.8,0,1.1)
        dx=(1-w)*(body[0][0]*(1-.45*up)+body[0][2]*up)+w*(body[1][0]*(1-.35*up)+body[1][2]*up); dy=(1-w)*(body[0][1]+body[0][3]*up)+w*(body[1][1]+body[1][3]*up); sy=cs/FL*0+1
        J=np.clip(cv2.remap(U,F(((X-dx)*s.pm+s.hx)/lv),F((s.g-(h-dy)*s.pm)/lv),cv2.INTER_LINEAR),0,255)
        # 상체가 다리에 드리우는 그늘
        sdw=cv2.GaussianBlur(np.roll(J[...,3],int(.035*cs*SS),0),(0,0),.03*cs*SS)/255; C[...,:3]*=(1-.45*sdw)[...,None]; C=C*(1-J[...,3:]/255)+J
        return cv2.resize(C,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA),x0,y0,x1,y1,cx,cy,cs,zb,[(pr(q[0],q[1]+.05,0),q[2],q[3]) for q in feet],e
NV=1.
P1=Duo('F','uF',1478,763.,498,664,926,1496,1214+249/1.1825,-.45,6.75,1.0,.5,[Man(-.145,1.03,.0,.60,.045,1.,.915,.026,.014,(0,1),1.),Man(.248,1.09,.47,.63,.030,.8,.895,.032,.018,(2,3),.86)])
P2=Duo('B','uB',1464,753.,500,596,694,1534,1572,-.3,7.1,.95,1.1,[Man(-.120,1.02,.31,.60,.045,1.,.915,.026,.014,(1,0),.92),Man(.227,1.15,.80,.63,.030,.8,.895,.032,.018,(3,2),.78)])
def put(Z,p,t,cam,fl,f_,bc):
    J,x0,y0,x1,y1,X0,Y0,cs,z,feet,e=p.draw(t,cam)
    if e<=.5: J=(J*2+sum(p.draw(t+o/24,cam,(x0,y0,x1,y1))[0] for o in (-.24,-.12,.12,.24)))/6      # 움직임 번짐(반 장 셔터)
    k=cs*1.88/717.; sz=(x1-x0,y1-y0); K=k*1.35; a=J[...,3:]/255; c=J[...,:3]; b=Z[y0:y1,x0:x1]; yy=np.arange(y0,y1)[:,None]; xx=np.arange(x0,x1)[None]
    R_=np.float64([[1,0,0],[0,-.62,(Y0-y0)*1.62]]); q=cv2.warpAffine(J,R_,sz,flags=1); rip=F(2.2*K*np.sin(yy*.55/K+t*C2*.875)+1.6*K*np.sin(yy*.23/K-t*C2*.625)); gx,gy=np.meshgrid(np.arange(sz[0],dtype=F),np.arange(sz[1],dtype=F)); q=cv2.GaussianBlur(cv2.remap(q,gx+np.broadcast_to(rip,(sz[1],sz[0])).astype(F),gy,1),(0,0),max(.8,1.6*K),sigmaY=max(1,4.5*K)); fd=np.clip(1-(yy-Y0)/(330*k),0,1)*(yy>=Y0-14*k); qa=q[...,3:]/255*fd[...,None]; b[:]=b*(1-.62*qa)+q[...,:3]*fd[...,None]*.30
    b*=(1-.34*np.exp(-(((xx-X0-.05*cs)/(.40*cs))**2+((yy-Y0)/(.055*cs))**2)))[...,None]
    for (fx,fy,fs),h_,th in feet: q=max(0,1-(h_-.09)/.16); b*=(1-.66*q*np.exp(-(((xx-fx)/(.115*fs))**2+((yy-fy-.012*fs)/(.030*fs))**2)))[...,None]
    al=a[...,0]; rf=rim(al,max(3,int(13*K))); rr=rim(al,-max(3,int(11*K))); wm=np.clip((c[...,2]-c[...,0]-25)/90,0,1); far=min(1,max(0,(z-p.z1)/(p.z0-p.z1)))
    C=c*(1+(.05*f_*wm)[...,None]*F([.45,.8,1.1]))+rf[...,None]*F([14,52,120])*(.5+.35*f_)*al[...,None]+rr[...,None]*F([26,14,130])*.3*bc*al[...,None]; C=C*(1-.38*far)+a*F([20,46,92])*.30*far; b[:]=b*(1-a)+np.clip(C,0,255)
exec("def frame(k):"+s4.split("\ndef frame(k):")[1].split("\nif __name__")[0])
if __name__=='__main__':
    st=A4[1]=='still'; od=S+(A4[3] if len(A4)>3 and not st else 'w')+'/'; os.makedirs(od,exist_ok=True)
    for k in ([int(v) for v in A4[2:]] if st else range(int(A4[1]),N0+192,int(A4[2]))): cv2.imwrite(S+'rs_%03d.jpg'%k if st else od+'%04d.jpg'%k,frame(k),[1,95])
