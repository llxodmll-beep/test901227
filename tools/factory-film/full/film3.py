# 공장 화재 출동 — 전체 영상. python3 film3.py <k> <n> [프레임,…]   (film.py 의 0~20.4초 뒤에 4~8장면)
import film as F, pickle
from film import *
from key import key,cut
import os
K=1920/1664
def pick(sz): return ImageFont.truetype('Pretendard-Bold.ttf',sz)
def near(q): return [(x+0,y) for x,y in q]
SMK=dict(p=[(1080,150),(1000,120),(930,70),(850,-20),(1230,-20),(1190,60),(1160,110),(1140,150)],src=(1110,146),v=(-24,-66))
W5=[[(1020,258),(1120,264),(1120,318),(1020,312)],[(1146,268),(1247,274),(1247,328),(1146,322)]]
J5=[((825,415),(905,325),40,'in'),((1163,402),(1080,300),26,'win')]
F.FX.update(P5=dict(win=[[(792,228),(855,231),(855,268),(792,264)],[(878,233),(948,238),(948,271),(878,268)]],smoke=dict(p=[(825,146),(790,100),(725,50),(690,-20),(960,-20),(940,50),(900,110),(885,146)],src=(854,140),v=(-18,-60)),jet=[((636,352),(700,270),34,'in'),((899,338),(828,256),20,'win')],vp=None,bc=dict(fix=[(345,336),(385,340),(1300,331),(1428,333),(1555,316),(1640,318),(1745,312),(1865,298)])),
 Q5=dict(win=W5,smoke=SMK,jet=J5,vp=None,bc=dict(fix=[(125,364),(180,366)])),
 R6=dict(win=[[(1101,260),(1204,267),(1204,322),(1101,314)],[(1234,274),(1331,281),(1331,332),(1234,325)]],smoke=dict(p=[(1112,148),(1060,120),(970,70),(890,-20),(1310,-20),(1290,60),(1215,115),(1172,148)],src=(1140,142),v=(-24,-66)),jet=[((863,446),(970,325),46,'in'),((1254,412),(1172,328),28,'win')],vp=None,bc=dict(fix=[(115,364),(165,366)])),
 X8=dict(win=[[(1120,262),(1232,270),(1232,328),(1120,322)],[(1293,274),(1400,280),(1400,338),(1293,332)]],smoke=dict(p=[(1112,142),(1050,110),(960,60),(890,-20),(1310,-20),(1290,60),(1215,110),(1172,142)],src=(1140,136),v=(-24,-66)),jet=[((625,398),(760,295),44,'in'),((1246,392),(1180,312),26,'win')],vp=None,bc=dict(fix=[(112,366),(165,368)])),
 U7=dict(win=[[(1326,172),(1470,190),(1470,268),(1326,252)],[(1516,198),(1642,212),(1642,298),(1516,282)]],smoke=dict(p=[(1478,78),(1430,40),(1400,-20),(1660,-20),(1620,30),(1570,78)],src=(1518,74),v=(-10,-50)),jet=[((332,432),(150,285),120,'in'),((1546,378),(1425,246),34,'win')],vp=None,bc={}),
 Y8=dict(win=[[(1231,440),(1280,431),(1280,461),(1231,471)],[(1298,427),(1338,420),(1338,447),(1298,456)]],smoke=dict(p=[(1262,322),(1235,260),(1210,200),(1225,150),(1320,150),(1335,210),(1310,270),(1302,322)],src=(1282,318),v=(-6,-34)),jet=[((1012,566),(1078,492),26,'in'),((1322,536),(1262,462),14,'win')],vp=None,bc=dict(fix=[(545,640),(575,648),(570,866),(680,876),(910,810),(975,815),(1285,722),(1330,722)])))
def shot(k): return F.shot(k)
# ── 두 표정 · 두 손짓 사이 (흐름을 재서 이어 붙임)
def resid(a,p,box=None): return a
def soft(x0,y0,x1,y1,b=16):
    m=np.zeros((H,W),f32); m[int(y0+b):int(y1-b),int(x0+b):int(x1-b)]=1; return cv2.GaussianBlur(m,(0,0),b*.45)
class Pair:   # A(기준) ↔ B(반 초 뒤). R=[(상자1664, 곡선이름)]
    def __init__(s,A,Bp,R,mt=None):
        s.A=A; B=cv2.imread(f'../ct3/{Bp}/out.png'); B=cv2.resize(B,(W,H),interpolation=4).astype(f32); b=cv2.GaussianBlur(B,(0,0),1.3); B=np.clip(B*1.35-b*.35,0,255); s.R=[]; s.mt=mt
        for (x0,y0,x1,y1),c in R:
            x0,y0,x1,y1=[int(v*K) for v in(x0,y0,x1,y1)]; x1=min(x1,W); y1=min(y1,H); a=A[y0:y1,x0:x1]; bb=B[y0:y1,x0:x1]; g=lambda q:cv2.cvtColor(np.clip(q,0,255).astype(np.uint8),6)
            d=cv2.DISOpticalFlow_create(2); d.setFinestScale(0); ab=d.calc(g(a),g(bb),None); ba=d.calc(g(bb),g(a),None); ab=cv2.GaussianBlur(ab,(0,0),2.5); ba=cv2.GaussianBlur(ba,(0,0),2.5)
            w=np.ones(a.shape[:2],f32); e=14
            for i in range(e):
                v=(i+.5)/e; 
                if y0>0: w[i]*=v
                if y1<H: w[-1-i]*=v
                if x0>0: w[:,i]*=v
                if x1<W: w[:,-1-i]*=v
            s.R.append((x0,y0,x1,y1,a,bb,ab,ba,w,c))
    def at(s,C,M=None):   # C=dict(곡선값 0~1)
        I=s.A.copy(); m=None if M is None else M.copy()
        for x0,y0,x1,y1,a,b,ab,ba,w,c in s.R:
            q=float(C[c])
            if q<.004: continue
            X,Y=np.meshgrid(np.arange(x1-x0,dtype=f32),np.arange(y1-y0,dtype=f32)); mv=lambda im,f,k:cv2.remap(im,X-f[...,0]*k,Y-f[...,1]*k,1,borderMode=cv2.BORDER_REPLICATE)
            # 앞 → 뒤 흐름으로 A 를 밀고, 뒤 → 앞 흐름으로 B 를 당겨 겹친다
            mix=float(ease((q-.25)/.5)); r=mv(a,ab,q)*(1-mix)+mv(b,ba,1-q)*mix; I[y0:y1,x0:x1]+=(r-I[y0:y1,x0:x1])*w[...,None]
            if m is not None: k=M[y0:y1,x0:x1]; m[y0:y1,x0:x1]+=(np.clip(mv(k,ab,q),0,1)-k)*w
        return I if m is None else (I,m)
def talk(t,sd=0,r=1.):   # 말하는 입: 불규칙하게 열고 닫음
    return float(np.clip(.5+.42*np.sin(t*13.1*r+sd)+.33*np.sin(t*8.3*r+sd*2.1)+.2*np.sin(t*21*r+sd),0,1))
def zone(q,c,r0,r1,b=6):   # 돌릴 부분: 다각형 안 × 관절에서 멀어질수록 1
    q=np.array(q,f32)*K; m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[q.astype(np.int32)],255); m=cv2.GaussianBlur(m.astype(f32)/255,(0,0),b); c=np.array(c,f32)*K; d=np.hypot(XX-c[0],YY-c[1]); m=m*ease((d-r0*K)/((r1-r0)*K)); ys,xs=np.nonzero(m>.003); x0,x1,y0,y1=max(0,xs.min()-60),min(W,xs.max()+60),max(0,ys.min()-60),min(H,ys.max()+60); return m,c,(x0,y0,x1,y1)
def head(x0,x1,y0,y1,c):   # 고개: y1(목)에서 y0 까지 서서히
    m=ease((y1*K-YY)/((y1-y0)*K))*ease((XX-(x0-14)*K)/(14*K))*ease(((x1+14)*K-XX)/(14*K)); c=np.array(c,f32)*K; ys,xs=np.nonzero(m>.003); return m.astype(f32),c,(max(0,xs.min()-30),max(0,ys.min()-30),min(W,xs.max()+30),min(H,ys.max()+30))
def bend(I,a,Z):   # Z=[(zone, 각도(도), dx, dy)]
    I=I.copy(); a=a.copy()
    for (m,c,(x0,y0,x1,y1)),th,dx,dy in Z:
        if abs(th)+abs(dx)+abs(dy)<.02: continue
        w=m[y0:y1,x0:x1]; X,Y=XX[y0:y1,x0:x1],YY[y0:y1,x0:x1]
        for _ in range(3):   # 미는 양을 옮긴 자리에서 다시 읽어 경계가 벌어지지 않게
            t_=-np.deg2rad(th)*w; cs,sn=np.cos(t_),np.sin(t_); U,V=X-c[0]-dx*w,Y-c[1]-dy*w; SX=c[0]+U*cs-V*sn; SY=c[1]+U*sn+V*cs; w=cv2.remap(m,SX.astype(f32),SY.astype(f32),1)
        a2=cv2.remap(a,SX.astype(f32),SY.astype(f32),1); i2=cv2.remap(I*a[...,None],SX.astype(f32),SY.astype(f32),2)/np.maximum(cv2.remap(a,SX.astype(f32),SY.astype(f32),2),.05)[...,None]; q=(a2>.02)[...,None]; I[y0:y1,x0:x1]=np.where(q,np.clip(i2,0,255),I[y0:y1,x0:x1]); a[y0:y1,x0:x1]=a2
    return I,a
def nodc(t,a,d=.35,h=.15): return float(ease((t-a)/d)*(1-ease((t-a-d-h)/(d+.1))))
ADD=dict(s8a={2:[[(944,352),(938,372),(938,345),(944,326),(955,312),(970,305),(1000,306),(1020,318),(1032,338),(1037,360),(1039,372),(960,372)]]},s6a={0:[[(740,372),(772,350),(805,343),(842,342),(847,350),(840,357),(808,366),(780,392)]]},s5b={1:[[(1400,170),(1470,146),(1512,172),(1536,215),(1541,262),(1400,262)]]})
def matte(k,no=()):
    z=np.load(f'mt_{k}.npz'); L=[]
    for j,f in enumerate(z.files):
        a=z[f].copy()
        for q in ADD.get(k,{}).get(j,[]): cv2.fillPoly(a,[np.array(q,np.int32)],255)
        for q in no: cv2.fillPoly(a,[np.array(q,np.int32)],0)
        a=cv2.erode(a,np.ones((3,3),np.uint8)); L.append(cv2.GaussianBlur(a.astype(f32)/255,(0,0),1.1))
    return L
def plate(I,m,B=None,mB=None):   # 앞사람 자리를 둘레 색으로 채운 바탕
    h=(cv2.dilate((m>.02).astype(np.uint8),np.ones((9,9)))>0).astype(np.uint8); s=cv2.resize(I,(480,270),interpolation=3); hs=(cv2.resize(h,(480,270),interpolation=0)>0).astype(np.uint8); hs=cv2.dilate(hs,np.ones((3,3)))
    f=cv2.resize(cv2.inpaint(np.clip(s,0,255).astype(np.uint8),hs,5,cv2.INPAINT_TELEA),(W,H),interpolation=3).astype(f32); w=cv2.GaussianBlur(h.astype(f32),(0,0),1.5)[...,None]; return I*(1-w)+f*w
def Mv(z,cx,cy,rot=0,k=1.,px=960,py=1080,dx=0,dy=0):   # 카메라. k = 앞쪽 층이 더 커지는 몫(기준점 px,py)
    cx,cy=fit(z/(1+abs(rot)*.03),cx,cy); M=np.vstack([cv2.getRotationMatrix2D((cx,cy),rot,z),[0,0,1]]); M[0,2]+=W/2-cx; M[1,2]+=H/2-cy
    return (M@np.array([[k,0,px-k*px+dx],[0,k,py-k*py+dy],[0,0,1]]))[:2]
def wp(I,M,b=cv2.BORDER_REFLECT): return cv2.warpAffine(I,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=b)
def over(I,fg,a,M):
    A=np.clip(cv2.warpAffine(a,M,(W,H),flags=1),0,1)[...,None]; return I*(1-A)+np.clip(cv2.warpAffine(fg*a[...,None],M,(W,H),flags=1),0,255)
def anim_on(k,base,t):   # 불 · 연기 · 물줄기는 k 의 자리값으로, 바탕은 base
    s=shot(k); im=s.img; s.img=base; I=s.anim(t); s.img=im; return I
C={}
def get(k,f):
    if k not in C: C[k]=f()
    return C[k]
# ── 이름표
def tag(I,x,y,txt,a,sub=None,big=False,side=1):   # (x,y)=가리키는 곳. 어두운 판 + 주황 줄
    if a<=.01: return I
    s1=40 if not big else 50; key_=('tag',txt,sub,big)
    def mk():
        f1=pick(s1); f2=pick(27); d=ImageDraw.Draw(Image.new('L',(4,4))); w=max(d.textlength(txt,font=f1),d.textlength(sub,font=f2) if sub else 0); h=s1+34+(38 if sub else 0); w=int(w+58); im=Image.new('RGBA',(w,h),(18,19,20,214)); d=ImageDraw.Draw(im); d.rectangle((0,0,7,h),fill=(240,134,58,255)); d.text((30,14),txt,font=f1,fill=(248,248,246,255))
        if sub: d.text((30,s1+28),sub,font=f2,fill=(214,212,206,255))
        return np.asarray(im).astype(f32)
    q=get(key_,mk); h,w=q.shape[:2]; e=float(out(a)); X=int(x-w/2); Y=int(y-h-30); X=int(np.clip(X,40,W-w-40)); Y=max(36,Y); w2=max(2,int(w*e)); r=I[Y:Y+h,X:X+w2]; al=q[:,:w2,3:4]/255*min(1,a*1.6); I[Y:Y+h,X:X+w2]=r*(1-al)+q[:,:w2,2::-1]*al
    if Y+h<y-6: cv2.line(I,(int(x),Y+h),(int(x),int(Y+h+(y-Y-h-4)*e)),(58,134,240),3,cv2.LINE_AA)
    return I
def fade(t,a,b,d=.35): return float(np.clip((t-a)/d,0,1)*np.clip((b-t)/.25,0,1))
def sub(I,txt,a):   # 아래 자막
    if a<=.01: return I
    q=get(('sub',txt),lambda:_sub(txt)); h,w=q.shape[:2]; X=(W-w)//2; Y=922; al=q[...,3:4]/255*a; r=I[Y:Y+h,X:X+w]; I[Y:Y+h,X:X+w]=r*(1-al)+q[...,2::-1]*al; return I
def _sub(txt):
    f=pick(50); d=ImageDraw.Draw(Image.new('L',(4,4))); w=int(d.textlength(txt,font=f)+72); im=Image.new('RGBA',(w,88),(18,19,20,205)); d=ImageDraw.Draw(im); d.text((36,14),txt,font=f,fill=(248,248,246,255)); return np.asarray(im).astype(f32)
# ── 창고 안 불 · 불티 · 연기
def hotmask(I,no=(),only=()):
    b,g,r=I[...,0],I[...,1],I[...,2]; m=(np.clip((r-150)/60,0,1)*np.clip((r-b-90)/50,0,1)*np.clip((g-60)/40,0,1)); 
    for x0,y0,x1,y1 in no: m[int(y0*K):int(y1*K),int(x0*K):int(x1*K)]=0
    k=np.zeros((H,W),f32)
    for x0,y0,x1,y1 in only: k[int(y0*K):int(y1*K),int(x0*K):int(x1*K)]=1
    m=m*k; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5))); return cv2.GaussianBlur(cv2.dilate(m,np.ones((13,13))),(0,0),6)
def burn(I,m,t,S=70):   # 불꽃이 위로 흔들린다
    h=.5*nz(N1,XX*90/S,YY*90/S+t*230)+.5*nz(N2,XX*110/S,YY*110/S+t*180); z=cv2.remap(I,(XX+h*S*.05*m).astype(f32),(YY+h*S*.13*m).astype(f32),1,borderMode=cv2.BORDER_REPLICATE)
    fl=.10*np.sin(t*11)+.08*np.sin(t*17.3+1)+.05*np.sin(t*29+2); hot=np.clip((I[...,2:3]-100)/155,0,1); z=z*(1+(fl+.22*h[...,None])*hot*m[...,None]); g=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(480,270)),(0,0),26),(W,H)); return z+g[...,None]*np.array([5,20,48],f32)*(1.3*fl+.25)
def embers(I,t,n=46,sd=3,sc=1.):
    r=np.random.default_rng(sd); 
    for i in range(n):
        x,y,v,ph,am=r.random(5); l=(t*(.22+.25*v)+ph)%1; X=x*W+30*np.sin(t*2+am*9)*sc+60*(am-.5)*l; Y=H*(1.04-l*(.55+.5*y)); a=np.sin(np.pi*l)**.8*(.6+.4*np.sin(t*15+i)); s_=(1.4+2.2*am)*sc
        x0,x1,y0,y1=int(X-9*sc),int(X+10*sc),int(Y-9*sc),int(Y+10*sc)
        if x0<0 or y0<0 or x1>=W or y1>=H: continue
        g=np.exp(-((XX[y0:y1,x0:x1]-X)**2+(YY[y0:y1,x0:x1]-Y)**2)/(s_*s_*1.6))*a; I[y0:y1,x0:x1]+=g[...,None]*np.array([40,130,255],f32)
    return I
def haze(I,t,top,a):   # 천장 연기가 흐른다
    v=np.clip(.5+.26*(nz(N2,XX*.22-t*16,YY*.3+t*7)+.6*nz(N2,XX*.5+t*22,YY*.6)),0,1); g=(np.clip((top-YY)/top,0,1)**.7*a*v)[...,None]; return I*(1-g)+np.array([34,31,32],f32)*g
def W1():
    I=shot_img('W1'); return I,hotmask(I,[(0,0,1290,655),(0,655,60,700),(1290,390,1664,700)],[(60,655,1664,936),(1290,110,1530,400)])
def shot_img(k): return cv2.imread(k+'.png').astype(f32)
AF=np.array([[2.588,.189,-1387.495*K],[-.189,2.588,-768.709*K]]); 
def w1(t,z,al=0.):   # al=1 이면 4나 와 같은 자리
    I,m=get('W1',W1); I=burn(I,m,t); I=haze(I,t,470,.42); cx,cy=824*K,547*K; M=Mv(z,960+(cx-960)*ease((z-1)/1.1),540+(cy-540)*ease((z-1)/1.1)); return wp(I,M)
# 4가의 두 사람 자리(1664): 왼 (725,540) 오른 (850,500) ↔ 4나 (555,?) — 확대가 이어지게 비율만 맞춘다
def arm4(A,P):   # 흔드는 팔을 떼고, 팔 뒤는 팔이 비켜난 그림(v4b)에서 가져온다
    B=np.clip(cv2.resize(cv2.imread('../ct3/v4b/out.png'),(W,H),interpolation=4).astype(f32),0,255); x0,y0,x1,y1=1150,0,1540,440; c=A[y0:y1,x0:x1].astype(np.uint8); m=np.full(c.shape[:2],3,np.uint8); near_=np.zeros(m.shape,np.uint8)
    for q in [[(1428,30),(1428,140)],[(1396,40),(1410,100)],[(1458,40),(1445,100)],[(1486,60),(1460,100)],[(1360,104),(1410,135)],[(1440,130),(1440,200),(1400,240),(1330,320),(1270,380)],[(1430,230),(1370,320),(1300,400)],[(1390,190),(1300,290),(1220,330)]]:
        p=[np.array([(x-x0,y-y0) for x,y in q],np.int32)]; cv2.polylines(m,p,False,1,8); cv2.polylines(near_,p,False,1,96)
    m[(near_==0)&(m!=1)]=0; cv2.setRNGSeed(1); cv2.grabCut(c,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK); f=((m==1)|(m==3)).astype(np.uint8); f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(f); f=(l==1+np.argmax(st[1:,4])).astype(np.uint8); a=np.zeros((H,W),f32); a[y0:y1,x0:x1]=f
    P.am=cv2.GaussianBlur(a,(0,0),1.); h=cv2.GaussianBlur(cv2.dilate(a,np.ones((19,19))),(0,0),4)*np.clip((330-YY)/40,0,1)*np.clip((XX-1335)/24,0,1); h=np.where((YY<175)|(XX>1400),h,h*np.clip((XX-1395)/12,0,1)); P.pl=h[...,None]; P.B=B; P.zn=zone([(1290,0),(1340,0),(1340,150),(1260,250),(1240,330),(1240,380),(1330,400),(1520,250),(1540,0)] and [(1100,0),(1340,0),(1340,215),(1290,260),(1200,300),(1120,280),(1120,250)],(1118,286),18,120); return P
def w2(t,z):
    def mk():
        A=shot_img('W2'); return arm4(A,Pair(A,'v4b',[((880,130,1040,330),'mouth')])),hotmask(A,[],[(1380,0,1664,330),(0,790,1664,936)])
    P,m=get('W2',mk); I=P.at(dict(mouth=talk(t,1))); hd=I; I=I*(1-P.pl)+P.B*P.pl; fg,al=bend(hd,P.am,[(P.zn,float(-3.6+4.6*np.sin(t*2*np.pi*1.2)),0,0)]); I=I*(1-al[...,None])+fg*al[...,None]; cg=max(0,np.sin(t*5.2))**2*float(np.sin(t*1.7)>-.2); I,_=bend(I,np.ones((H,W),f32),[(get('cg',lambda:head(500,735,415,520,(620,540))),0,0,7*cg)]); I=burn(I,m,t,80); I=haze(I,t,430,.40); return wp(I,Mv(z,900,480,.5*np.sin(t*.8))),z
def rush(I,v,c=(960,540)):   # 앞뒤로 빠르게 움직일 때의 번짐
    if v<.006: return I
    for n,q in((6,1.),(6,1/6)): I=sum(cv2.warpAffine(I,cv2.getRotationMatrix2D(c,0,1+v*q*k/n),(W,H),flags=1,borderMode=cv2.BORDER_REFLECT) for k in range(n))/n
    return I
def scW(t,d):   # 창고 안으로 들어가 두 사람에게 확 다가간다
    q=float(np.clip((t-.5)/(d-.5),0,1))**2.3; z=float(np.exp(np.log(1.02)+np.log(2.42/1.02)*q)); v=.10*q; w=float(ease((t-(d-.10))/.14)); I=w1(t+3,z)
    if w>0: I=I*(1-w)+w2(t-d,1.)[0]*w
    I=rush(I,v)
    dk=1-ease(t/.55); I=I*(1-dk)+inside(t+6.5)*dk if dk>0 else I
    return embers(I,t+3,40,3,.8)
def scN(t,d):
    e=1-(1-min(1,t/.7))**3; I,_=w2(t,1.0+.13*e+.05*t/d); I=rush(I,.10*(1-min(1,t/.35))**2); I=embers(I,t+5,54,5,1.1); return sub(I,'창고 안에 고립된 노동자 2명',fade(t,.35,d-.05))
# ── 5장면
def walker():
    i,a=key('m5x/out.png' if os.path.exists('../ct3/m5x/out.png') else 'm5w/out.png'); n=nd_label(a>.5); L=[]
    for sl in n: y,x=sl; q=cut_(i,a,x.start-6,y.start-6,x.stop+6,y.stop+6); L.append(q)
    L.sort(key=lambda q:(q['y']>400,q['x'])); return align(L)
def nd_label(m):
    from scipy import ndimage as nd
    n,c=nd.label(m); return [s for s in nd.find_objects(n) if (s[0].stop-s[0].start)>200]
def cut_(i,a,x0,y0,x1,y1): return dict(x=x0,y=y0,c=i[y0:y1,x0:x1].astype(f32),a=a[y0:y1,x0:x1].astype(f32))
def align(L):   # 머리를 같은 자리에 놓은 같은 크기 조각(420x620, 머리 꼭대기 중심 210,30)
    R=[]
    for q in L:
        ys,xs=np.nonzero(q['a'][:90]>.5); hx=np.median(xs); hy=ys.min(); c=np.zeros((620,420,3),f32); a=np.zeros((620,420),f32); M=np.array([[1,0,210-hx],[0,1,30-hy]],f32); R.append((cv2.warpAffine(q['c']*q['a'][...,None],M,(420,620)),cv2.warpAffine(q['a'],M,(420,620))))
    return R
def tween(P,Q,q,k=1.):   # 두 동작 사이를 흐름으로 잇는다
    if q<.02: return P
    if q>.98: return Q
    key_=('fl',id(P[1]),id(Q[1]))
    def mk():
        g=lambda p:np.clip(cv2.cvtColor(np.clip(p[0]+(1-p[1][...,None])*110,0,255).astype(np.uint8),6),0,255); d=cv2.DISOpticalFlow_create(2); d.setFinestScale(1); return [cv2.GaussianBlur(d.calc(g(a),g(b),None),(0,0),3) for a,b in((P,Q),(Q,P))]
    ab,ba=get(key_,mk); h,w=P[1].shape; X,Y=np.meshgrid(np.arange(w,dtype=f32),np.arange(h,dtype=f32)); mv=lambda im,f,k:cv2.remap(im,X-f[...,0]*k,Y-f[...,1]*k,1); m=float(ease((q-.3)/.4)); return tuple(mv(P[i],ab,q)*(1-m)+mv(Q[i],ba,1-q)*m for i in(0,1))
def snap(L,ph):   # 달리기: 동작을 딱딱 바꾸고, 바뀌는 순간만 한 번 겹친다
    n=len(L); ph%=n; i=int(ph); f=ph-i; P,Q=L[i],L[(i+1)%n]
    if f<.8: return P
    return Q[0]+P[0]*(1-Q[1][...,None])*.4,Q[1]+P[1]*(1-Q[1])*.4
def cycle(L,ph): n=len(L); ph%=n; i=int(ph); return tween(L[i],L[(i+1)%n],float(ph-i))
def stamp(I,q,M,refl=0.,foot=None):   # 조각을 M(2x3) 으로 찍는다. refl: 젖은 바닥에 비친 그림자
    if refl>0:
        R=np.array([[1,0,0],[0,-.55,foot*1.55]],np.float64); R=(np.vstack([M,[0,0,1]])@np.vstack([R,[0,0,1]]))[:2]; a=cv2.GaussianBlur(cv2.warpAffine(q[1],R,(W,H),flags=1),(0,0),5)[...,None]; c=cv2.GaussianBlur(cv2.warpAffine(q[0],R,(W,H),flags=1),(0,0),5); I*=1-a*refl; I+=c*refl*.55
    a=np.clip(cv2.warpAffine(q[1],M,(W,H),flags=1),0,1)[...,None]; I*=1-a; I+=np.clip(cv2.warpAffine(q[0],M,(W,H),flags=1),0,255); return I
def capt5():
    p='m5r/out.png' if os.path.exists('../ct3/m5r/out.png') else 'm5o/out.png'; i,a=key(p); return i*a[...,None],a.astype(f32)
def p5(t,wt):   # wt: 걷기 시작 뒤 시간
    I=shot('P5').anim(t); c=get('c5',capt5); r=.35*np.sin(t*2.2)*np.pi/180; M=np.array([[1,r,-r*1040],[0,1+.003*np.sin(t*2.6),-1040*.003*np.sin(t*2.6)]],np.float64); stamp(I,c,M,.32,1046)
    L=get('walk',walker); T=3.5; u=float(np.clip(wt/T,0,1)); u=u-.12*np.sin(np.pi*2*u)/6; Z=9.6+(5.05-9.6)*u; yf=400+3020/Z; q=(yf-400)/580; s=490*q/508; x=1290-300*u-20*np.sin(np.pi*u); dist=(9.6-Z)*1.22; ph=dist/1.40*8
    if wt>=T: ph=2.
    fr=cycle(L,ph); foot=float(np.nonzero(fr[1].max(1)>.5)[0].max()); M=np.array([[s,0,x-s*210],[0,s,yf-s*foot]],np.float64); stamp(I,fr,M,.32,foot); return I,(x,yf-s*508),(382,480)
def scO(t,d):   # 4나 → 4가 → 문 → 5가 로 빠져나온다
    h=1.25
    if t<h:
        if t<.42: z=1.18-.18*(t/.42)**2; I=w2(t+3.4,z)[0]; v=.10*(t/.42)**2
        else: u=(t-.42)/(h-.42); z=float(np.exp(np.log(2.42)*(1-u)**1.7)); I=w1(t+8,max(1.0,z)); v=.10*(1-u)**2
        if .36<t<.48: w=(t-.36)/.12; I=w2(t+3.4,1.)[0]*(1-w)+w1(t+8,2.42)*w
        I=rush(I,v); dk=float(ease((t-.80)/.42)); return embers(I*(1-dk)+inside(t+9)*dk,t+9,36,6,.9)
    p=.5+.5*float(out((t-h)/(d-h),2.6))
    q=(p-.5)/.5; z=float(np.exp(np.log(7.)*(1-q))); I,_,_=p5(t+20,0.); I=wp(I,Mv(max(z,1.02),565*K+(960-565*K)*ease((q-.35)/.65),262*K+(540-262*K)*ease((q-.35)/.65))); dk=1-float(ease(q/.3)); return I*(1-dk)+inside(t+9)*dk
def scP(t,d):
    I,a,b=p5(t+20+T0['O'][1],t+.05); z=1.02+.07*float(ease(t/d)); M=Mv(z,960-50*ease(t/d),540+30*ease(t/d)); I=wp(I,M); m=lambda q:M@np.array([q[0],q[1],1.]); x,y=m(b); I=tag(I,x,y-6,'선착대장',fade(t,.35,d+1)); x,y=m(a); return tag(I,x,y-6,'지휘대장',fade(t,.9,d+1))
def clean(A,m,d):   # 사람을 뺀 그림(Codex)을 자리 · 밝기 맞춰 앞사람 뒤에만 넣는다
    B=cv2.resize(cv2.imread(f'../ct3/{d}/out.png'),(W,H),interpolation=4).astype(f32); g=lambda q:cv2.GaussianBlur(cv2.cvtColor(np.clip(q,0,255).astype(np.uint8),6),(0,0),1.5); hole=cv2.dilate((m>.02).astype(np.uint8),np.ones((31,31)))
    Mx=np.eye(2,3,dtype=f32)
    try: _,Mx=cv2.findTransformECC(g(A),g(B),Mx,cv2.MOTION_AFFINE,(3,80,1e-5),(1-hole)*255,5)
    except cv2.error: pass
    print('자리 맞춤',d,np.round(Mx,3).tolist(),flush=True); B=cv2.warpAffine(B,Mx,(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT); b=cv2.GaussianBlur(B,(0,0),1.3); B=np.clip(B*1.35-b*.35,0,255)
    o=(1-hole).astype(f32)[...,None]; lo=lambda q:cv2.GaussianBlur(q,(0,0),40); B=B+np.clip(lo((A-B)*o)/np.maximum(lo(np.repeat(o,3,2)),.02),-5,5)
    df=cv2.GaussianBlur(np.abs(A-B).max(2),(0,0),1.5)>16; df=cv2.dilate(df.astype(np.uint8),np.ones((13,13)))*cv2.dilate((m>.02).astype(np.uint8),np.ones((171,171)))
    if d=='b7': df[262:365,575:702]=0; df[:,:560]=0      # 뒤돌아보는 대원의 헬멧은 그대로
    w=cv2.GaussianBlur((cv2.dilate((m>.02).astype(np.uint8),np.ones((15,15)))|df).astype(f32),(0,0),3)[...,None]; return np.clip(A*(1-w)+B*w,0,255).astype(f32)
def two(k,mk,no,vb,R,cl=None):   # 앞사람 떼어 놓은 장면 한 벌
    A=shot_img(k); L=matte(mk,no); m=np.max(L,0); return dict(P=Pair(A,vb,R),L=L,m=m,bg=clean(A,m,cl) if cl else plate(A,m))
def lay(k,o,t,Cv,z,cx,cy,rot,par=1.03,dx=0,Z=()):   # 바탕(불 · 연기) + 앞사람(조금 더 크게)
    fg,m=bend(o['P'].at(Cv),o['m'],Z); B=anim_on(k,o['bg'],t); M0=Mv(z,cx,cy,rot); I=wp(B,M0); M1=Mv(z,cx,cy,rot,par,cx,1080,dx); return over(I,fg,m,M1),M1
def scQ(t,d):
    o=get('Q5',lambda:two('Q5','s5b',(),'v5b',[((520,262,590,345),'mouth')],'b5')); p=ease(t/d); nod=nodc(t,1.5); h1=get('h5a',lambda:head(330,588,265,335,(440,360))); h2=get('h5b',lambda:head(1090,1480,255,335,(1260,350))); sp=np.sin(t*4.1)*.6+np.sin(t*7.3)*.4
    I,M=lay('Q5',o,t+30,dict(mouth=talk(t,2)),1.05+.13*p,900-60*p,500-10*p,.4-.6*p,1.0+.035*p,-6*p,[(h1,.9*sp,0,1.5*sp),(h2,-3.2*nod-.3*np.sin(t*2),0,3*nod)]); return I
def scR(t,d):
    o=get('R6',lambda:two('R6','s6a',(),'v6a',[])); p=ease(t/d); arm=float(ease((t-.12)/.38)); arm=15*(1-arm)+2.6*arm*np.sin(max(0,t-.9)*6.4)*(1-float(ease((t-2.4)/.5))); az=get('a6',lambda:zone([(500,335),(560,300),(640,280),(760,270),(770,340),(655,385),(560,470),(490,470)],(505,390),10,120)); h1=get('h6a',lambda:head(330,560,235,300,(430,330))); h2=get('h6b',lambda:head(1090,1500,250,330,(1290,350))); nod=nodc(t,2.55); sp=np.sin(t*4.3)*.6+np.sin(t*7.1)*.4
    zz=float(io(np.clip((t-1.25)/.75,0,1),2.6)*(1-io(np.clip((t-2.75)/.6,0,1),2.6))); z=1.04*(1.75/1.04)**zz+.03*p; I,M=lay('R6',o,t+40,{},z,940+(815-940)*zz,520+(350-520)*zz,-.3+.6*p,1+.02*p+.012*zz,0,[(az,arm,0,0),(h1,.8*sp,0,1.2*sp),(h2,-3*nod-1.6*float(ease((t-.9)/.4)),0,3*nod)])
    return I
def scT(t,d):
    o=get('T6',lambda:two('T6','s6b',[[(480,120),(505,240),(478,330),(500,420),(505,560),(530,840),(540,1080),(1000,1080),(1000,100)]] if 0 else [],'v6b',[((1215,250,1315,345),'mouth')])); zz=float(io(np.clip((t-.5)/1.5,0,1),2.4)); nod=nodc(t,2.5); h1=get('h7',lambda:head(60,430,200,290,(230,310))); h2=get('h8',lambda:head(1200,1450,250,315,(1320,340))); sp=np.sin(t*3.7)*.6+np.sin(t*6.7)*.4
    z=1.04+.42*zz+.03*t/d; fg,m=bend(o['P'].at(dict(mouth=talk(t,4)*float(t>1.4)*float(t<3.2))),o['m'],[(h1,3*nod,0,3*nod),(h2,.7*sp,0,1.2*sp)]); B=o['bg'].copy()
    for i,(x,y) in enumerate([(610,362),(700,366),(850,316),(960,318),(1040,342),(1110,342),(1200,322),(1290,322)]): glow(B,x,y,34,t,i,.8)
    cx,cy=960+300*zz,540-190*zz; rot=.3-.5*zz; I=wp(B,Mv(z,cx,cy,rot)); M1=Mv(z,cx,cy,rot,1+.05*zz,1500,900); I=over(I,fg,m,M1); x,y=M1@np.array([1530,80,1.]); I=tag(I,x+250,max(y+40,130),'지휘대장',fade(t,.3,1.55)); return sub(I,'“지금부터 내가 지휘한다”',fade(t,1.5,d-.05))
def scU(t,d):
    o=get('U7',lambda:two('U7','s7a',(),'v7a',[((935,215,1010,262),'mouth')],'b7')); p=ease(t/d)
    if 'hp' not in o: o['hp']=Pair(o['bg'],'v7a',[((235,240,712,790),'lean')])
    az=get('a7',lambda:zone([(590,130),(730,140),(800,180),(900,215),(905,330),(840,350),(700,285),(590,260)],(900,275),18,130)); h1=get('h9',lambda:head(880,1065,185,238,(975,250))); sp=np.sin(t*4.1)*.6+np.sin(t*6.9)*.4; arm=-7*(.5-.5*np.cos(max(0,t-.3)*5.0))*(1-float(ease((t-2.7)/.4))); fg,m=bend(o['P'].at(dict(mouth=talk(t,5))),o['m'],[(az,arm,0,0),(h1,.9*sp,0,1.*sp)]); hb=o['hp'].at(dict(lean=.12+.10*np.sin(t*7.1)+.05*np.sin(t*12.7))); B=anim_on('U7',hb,t+50); z=1.05+.08*p; cx,cy=900+60*p,560-20*p; I=wp(B,Mv(z,cx,cy,-.4+.7*p)); M1=Mv(z,cx,cy,-.4+.7*p,1+.045*p,1090,1080,8*p); I=over(I,fg,m,M1); x,y=M1@np.array([1215,190,1.]); return tag(I,x+180,y+20,'단위지휘관',fade(t,.35,d+1),'선착대장이 맡음')
# ── 7나: 달려온다
def runners():
    P=pickle.load(open('runners.pkl','rb')); R=[]
    for n in range(7):
        a=P[n][0]; hx=a['o'][0]; x0=min(q['o'][0] for q in P[n])-6; y0=min(q['o'][1] for q in P[n])-6; x1=max(q['o'][0]+q['a'].shape[1] for q in P[n])+6; y1=max(q['foot'] for q in P[n])+6; L=[]
        for q in P[n]:
            A=np.zeros((y1-y0,x1-x0),f32); Cc=np.zeros((y1-y0,x1-x0,3),f32); X,Y=q['o'][0]-x0,q['o'][1]-y0; h,w=q['a'].shape; A[Y:Y+h,X:X+w]=q['a']; Cc[Y:Y+h,X:X+w]=q['c']*q['a'][...,None]; L.append((Cc,A))
        R.append(dict(L=L,o=(x0,y0),foot=max(P[n][0]['foot'],P[n][2]['foot']),fx=(P[n][0]['o'][0]+P[n][0]['a'].shape[1]/2)))
    return R
def cmd7():
    A=shot_img('V7'); m=np.full((H,W),3,np.uint8); m[:,:1395]=0; m[:85]=0; m[:, :1500][:560]=0
    for q in [[(1650,300),(1600,420),(1700,640),(1760,1060)],[(1880,130),(1860,200),(1900,330),(1890,470)],[(1560,620),(1500,700),(1480,800),(1550,900)],[(1700,480),(1620,560)]]: cv2.polylines(m,[np.array(q,np.int32)],False,1,30)
    c=A[60:,1360:].astype(np.uint8); k=m[60:,1360:].copy(); cv2.setRNGSeed(1); cv2.grabCut(c,k,None,np.zeros((1,65)),np.zeros((1,65)),7,cv2.GC_INIT_WITH_MASK); f=((k==1)|(k==3)).astype(np.uint8); f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)); f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(f); f=(l==1+np.argmax(st[1:,4])).astype(np.uint8); ct,_=cv2.findContours(f,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); f[:]=0; cv2.drawContours(f,ct,-1,1,-1)
    a=np.zeros((H,W),f32); a[60:,1360:]=f; return A,cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),1.1),plate(A,a)
HZ7,VX7=300.,1000.
def scV(t,d):
    A,m,bg=get('V7',cmd7); R=get('run',runners); I=bg.copy(); p=t/d
    for i,(x,y) in enumerate([(210,166),(320,166),(440,166),(655,138),(740,138),(1010,142),(1090,142),(1330,142),(1420,142)]): glow(I,x,y,30,t,i,.8)
    order=[6,5,4,0,2,1,3]
    for j in order:
        r=R[j]; off=[.5,.15,.35,-.1,.45,.2,.6][j]; Z=1+(2.5+off*1.0)*(1-min(1.,t/(d*.97)))**1.12; s=1/Z; px=lambda x:VX7+(x-VX7)*(.30+.70*s if 0 else s); L=r['L']; ph=(3.55*1.05*min(1,t/(d*.97)))*4.2/1.35*1.12+[0,1.7,.8,2.6,3.3,1.2,2.2][j]; ph=t*4/.66+[0,1.7,.8,2.6,3.3,1.2,2.2][j]; q=snap(L,ph); x0,y0=r['o']; bob=9*s*abs(np.sin(np.pi*ph/2)); M=np.array([[s,0,VX7+(x0-VX7)*s],[0,s,HZ7+(y0-HZ7)*s-bob]],np.float64); stamp(I,q,M,.18,r['foot']-y0+2)
        fy=HZ7+(r['foot']-HZ7)*s; fx=VX7+(r['fx']-VX7)*s; u=(ph/2)%1
        if u<.55:
            for sg in(-1,1): spray(I,(u/.55+.02)/3.1,fx,fy,s*.55,.8*(1-u/.55),sg)
    e=ease(p); z=1.03+.06*e; sh=1.6*np.sin(t*19)*min(1,p*1.4); cx,cy=930+20*e,560+10*e; J=wp(I,Mv(z,cx,cy,.3-.5*e,1,960,1080,0,sh)); r=.25*np.sin(t*2.3)*np.pi/180; M1=Mv(z,cx,cy,.3-.5*e,1.03+.02*e,1920,1080); M1=(np.vstack([M1,[0,0,1]])@np.array([[1,r,-r*1080],[0,1,0],[0,0,1]]))[:2]; return over(J,A,m,M1)
def scX(t,d):
    o=get('X8',lambda:two('X8','s8a',[[(215,470),(400,560),(440,600),(330,600),(255,560)]] if 0 else [],'v8a',[((805,340,875,388),'mouth')],'b8')); p=ease(t/d); n=lambda a:nodc(t,a,.25,.1); az=get('a8',lambda:zone([(570,320),(700,325),(800,365),(815,470),(760,460),(660,405),(570,385)],(812,412),12,105)); H8=get('h8s',lambda:[head(0,226,480,545,(110,570)),head(232,425,505,568,(340,600)),head(428,672,505,568,(565,600)),head(985,1130,495,550,(1050,580)),head(1165,1310,488,540,(1240,570)),head(1330,1450,470,525,(1390,560)),head(805,905,335,385,(850,400))]); sp=np.sin(t*4.1)*.6+np.sin(t*6.9)*.4
    arm=-7*float(1-ease((t-.25)/.35))-2.6*np.sin(max(0,t-.7)*6.); I,M=lay('X8',o,t+60,dict(mouth=talk(t,6)),1.04+.20*float(io(t/d,2.)),960+30*p,560-70*p,-.3+.5*p,1+.03*p,0,[(az,arm,0,0),(H8[6],.8*sp,0,sp)]+[(H8[k],[2.2,2,1.8,-2,-2.2,-2.2][k]*n(a),0,3*n(a)) for k,a in enumerate([2.12,2.05,2.2,2.1,2.28,2.16])]); return I
# ── 8나: 솟아오르며 마무리
def tiny():
    L=[key(f'm8{k}/out.png') for k in 'ab']; n=[sorted(nd_small(a),key=lambda s:s[1].start) for i,a in L]; R=[]
    for k in range(len(n[0])):
        s=n[0][k]; cy,cx=(s[0].start+s[0].stop)/2,(s[1].start+s[1].stop)/2; q=min(n[1],key=lambda v:abs((v[0].start+v[0].stop)/2-cy)+abs((v[1].start+v[1].stop)/2-cx)); f=[]
        for (i,a),v in zip(L,(s,q)):
            x0,x1,y0,y1=v[1].start-4,v[1].stop+4,v[0].start-4,v[0].stop+4; c=np.zeros((140,120,3),f32); al=np.zeros((140,120),f32); hx=int((np.nonzero(a[y0+4:y0+22,x0:x1]>.5)[1]).mean()); X=60-hx; h,w=y1-y0,x1-x0; al[10:10+h,X:X+w]=a[y0:y1,x0:x1]; c[10:10+h,X:X+w]=i[y0:y1,x0:x1]*a[y0:y1,x0:x1,None]; f.append((c,al))
        i,a=L[0]; red=i[s[0].start:s[0].start+14,s[1]].reshape(-1,3).mean(0); R.append(dict(f=f,x=cx,y=s[0].stop,red=cx>1000))
    return R
def nd_small(m):
    from scipy import ndimage as nd
    n,c=nd.label(m>.5); return [s for s in nd.find_objects(n) if s[0].stop-s[0].start>50]
def scY(t,d):
    I=shot('Y8').anim(t+70); R=get('tiny',tiny); D=[]; bi=0
    for r in R:
        if r['red']: tg=np.array([1072+(r['x']-1160)*.35,590.]); T=4.3; back=.30
        else: tg=np.array([1262+(r['x']-790)*.5-20,716+(r['y']-860)*.55]); T=6.4; back=.12
        a=np.array([r['x'],r['y']],float); st=a+(a-tg)*back; u=t/T; pos=st+(tg-st)*min(u,1.); D.append((pos[1],pos,r,u))
    for _,pos,r,u in sorted(D,key=lambda v:v[0]):
        al=1-float(ease((u-.86)/.13)) if r['red'] else 1.
        if al<=0: continue
        run=u<1; ph=t*2/.36+r['x']*.01; f=r['f'][int(ph)%2 if run else 0]; s=.97+(pos[1]-700)*.0008; M=np.array([[s,0,pos[0]-60*s],[0,s,pos[1]-s*122-(3*abs(np.sin(np.pi*ph)) if run else 0)]]); x0,y0=int(pos[0]-80),int(pos[1]-140); M2=M.copy(); M2[0,2]-=x0; M2[1,2]-=y0; A=cv2.warpAffine(f[1],M2,(160,160))[...,None]*al; c=cv2.warpAffine(f[0],M2,(160,160))*al; g=np.exp(-(((XX[y0:y0+160,x0:x0+160]-pos[0])/24)**2+((YY[y0:y0+160,x0:x0+160]-pos[1]+3)/7)**2))[...,None]*.45*al; q=I[y0:y0+160,x0:x0+160]; I[y0:y0+160,x0:x0+160]=q*(1-g)*(1-A)+c
    e=float(io(t/(d-.6),2.)); z=1.62*(1.0/1.62)**e+.012; I=wp(I,Mv(z,1010-50*e,640-100*e,1.6*(1-e))); return I
CUT=[c for c in F.CUT if c[0] not in 'IOH']+[('W',2.5),('N',3.4),('O',2.3),('P',4.2),('Q',2.9),('R',3.7),('T',3.6),('U',3.4),('V',4.0),('X',3.4),('Y',7.0)]
T0.clear(); _t=0
for n,dd in CUT: T0[n]=(_t,dd); _t+=dd
TOT=int(round(_t*FPS)); SC=dict(W=scW,N=scN,O=scO,P=scP,Q=scQ,R=scR,T=scT,U=scU,V=scV,X=scX,Y=scY); base=F.scene
def scene(n,t): return SC[n](t,T0[n][1]) if n in SC else base(n,t)
SMOKE=dict(R=.62)   # 검은 연기가 덮었다 걷히며 바뀌는 곳
def puff(I,t,c):   # c: 0 없음 → 1 가득
    if c<=0: return I
    v=.5+.24*(nz(N2,XX*.30-t*60,YY*.34+t*150)+.7*nz(N2,XX*.62+t*70,YY*.66+t*230)+.35*nz(N1,XX*.6,YY*.6+t*260)); h=(H-YY)/H; a=np.clip((c*2.75-.55*h+(v-.5)*.9-.35)/.5,0,1); a=a*a*(3-2*a); a=a[...,None]; return I*(1-a)+(np.array([40,37,38],f32)*(.45+.95*np.clip(v,0,1.2))[...,None]+np.array([4,14,30],f32)*(np.clip((YY-600)/480,0,1)*np.clip(v,0,1))[...,None])*a
def frame(i):
    t=i/FPS; n=[k for k in T0 if T0[k][0]<=t+1e-6][-1]; t0,d=T0[n]; u=t-t0; x=.2; names=list(T0); j=names.index(n)
    R=scene(n,u) if n not in 'AB' else sum(scene(n,min(d-1e-3,u+o/FPS)) for o in(0,.18,.36))/3
    if n in('B','E','C','D','Q','T','U','X','Y') and u<x: w=ease((u+.5/FPS)/x); p=names[j-1]; R=R*w+scene(p,T0[p][1]-1/FPS)*(1-w)
    nx=names[j+1] if j+1<len(names) else ''
    for k,sm in SMOKE.items():
        if nx==k and d-u<sm: R=puff(R,t,1-(d-u)/sm)
        if n==k and u<sm: R=puff(R,t,1-u/sm)
    R=np.clip(R,0,None); b=cv2.GaussianBlur(cv2.resize(np.clip(R-165,0,None),(480,270),interpolation=cv2.INTER_AREA),(0,0),9); R=R+cv2.resize(b,(W,H))*.55; R*=VIG
    if i<14: R*=ease(i/14)
    if TOT-i<30: R*=ease((TOT-1-i)/29)
    R+=np.random.default_rng(i).normal(0,1.3,(H//2,W//2,1)).astype(f32).repeat(2,0).repeat(2,1); return np.clip(R,0,255).astype(np.uint8)
if __name__=='__main__':
    k,n=int(sys.argv[1]),int(sys.argv[2]); L=[int(v) for v in sys.argv[3].split(',')] if len(sys.argv)>3 else range(TOT); os.makedirs('fr',exist_ok=True)
    for i in list(L)[k::n]: cv2.imwrite(f'fr/{i:04d}.jpg',frame(i),[1,97])
