# 대원 걷기 8컷: 옆모습 대원 그림(c2)을 몸통 · 팔 · 허벅지 · 종아리로 나눠 관절을 돌려 걷는 자세를 만든다
import numpy as np, cv2, math
from PIL import Image
S=4
A0=np.array(Image.open('/home/user/test901227/taestep/media/firstin-s-c2.png').convert('RGBA'))
h0,w0=A0.shape[:2]
A=cv2.resize(A0,(w0*S,h0*S),interpolation=cv2.INTER_CUBIC).astype(np.float32)
A[:,:,3]=255*np.clip((A[:,:,3]/255.-.62)/.3,0,1)   # 구워 넣은 그림자(옅은 부분)를 걷어 낸다
H,W=A.shape[:2]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X=xx/S; Y=yy/S
def polymask(pts):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array([(int(x*S),int(y*S)) for x,y in pts],np.int32)],255); return m.astype(np.float32)/255
alpha=A[:,:,3]/255.
# 앞다리(그림에서 오른쪽 다리)
legp=polymask([(58,90),(84,90),(86,110),(96,134),(98,156),(58,156),(58,128),(57,112)])
leg=A.copy(); leg[:,:,3]*=legp
# 다리 위쪽(상의 밑에 숨는 부분)을 바지 색으로 채운다
col=A[int(108*S):int(112*S),int(66*S):int(76*S),:3].reshape(-1,3).mean(0)*.97
disc=np.clip((8.0-np.hypot(X-68,Y-100))/1.2,0,1)*(Y<102)
leg[:,:,:3]=leg[:,:,:3]*(1-disc[...,None])+col*disc[...,None]; leg[:,:,3]=np.maximum(leg[:,:,3]*(Y>=99),255*disc)

REST=6.
HIP=np.array([70.,98.]); a0=math.radians(REST); ax=np.array([math.sin(a0),math.cos(a0)]); L1=21.; L2=22.
K0=HIP+ax*L1; AN0=HIP+ax*(L1+L2)
proj=(X-HIP[0])*ax[0]+(Y-HIP[1])*ax[1]
thigh=leg.copy(); thigh[:,:,3]*=np.clip((L1+2.5-proj)/1.5,0,1)
LF=L1+L2-7.
shin=leg.copy(); shin[:,:,3]*=np.clip((proj-(L1-2.5))/1.5,0,1)*np.clip((LF+2.5-proj)/1.5,0,1)
foot=leg.copy(); foot[:,:,3]*=np.clip((proj-(LF-2.5))/1.5,0,1)
AK0=HIP+ax*LF
# 관절 틈을 메우는 둥근 조각(무릎 · 발목)
def joint(layer,c,r):
    dsc=np.clip((r-np.hypot(X-c[0],Y-c[1]))/1.0,0,1)
    layer[:,:,:3]=np.where((layer[:,:,3:4]>128),layer[:,:,:3],col); layer[:,:,3]=np.maximum(layer[:,:,3],255*dsc)
joint(thigh,K0,7.2); joint(shin,K0,7.2); joint(shin,AK0,5.6)
# 팔(앞쪽 팔)
armp=polymask([(70,40),(84,45),(93,68),(101,88),(98,99),(88,97),(81,80),(75,64)])
arm=A.copy(); arm[:,:,3]*=armp
SH=np.array([77.,47.])
# 몸통: 다리 · 팔을 뺀 윗몸. 팔이 가리던 자리는 주변 색으로 메운다
tmask=alpha*(Y<99.5)*(1-armp*(X>83.5))
torso=A.copy()
hole=(armp*alpha>0.5).astype(np.uint8)*255
jc=A[int(52*S):int(60*S),int(78*S):int(84*S),:3].reshape(-1,3).mean(0)*.93
hm=cv2.GaussianBlur(cv2.dilate(hole,np.ones((5,5),np.uint8)).astype(np.float32)/255.,(0,0),2.0)[...,None]
rgb=A[:,:,:3]*(1-hm)+jc*hm   # 팔이 가리던 자리는 윗옷 색으로 메운다
torso[:,:,:3]=rgb; torso[:,:,3]=255*np.clip(tmask,0,1)
# 어깨 이음매: 팔 위쪽을 둥글게 늘려 돌려도 틈이 안 보이게
acol=A[int(52*S):int(60*S),int(78*S):int(84*S),:3].reshape(-1,3).mean(0)
sd_=np.clip((7.5-np.hypot(X-SH[0],Y-SH[1]))/1.0,0,1)
arm[:,:,:3]=np.where(arm[:,:,3:4]>128,arm[:,:,:3],acol); arm[:,:,3]=np.maximum(arm[:,:,3],255*sd_*alpha)
# ── 공기호흡기 용기: 용기가 보이는 대원 그림(c1)에서 은색 용기만 떼어 등(왼쪽)에 멘다 ──
C1=np.array(Image.open('/home/user/test901227/taestep/media/firstin-s-c1.png').convert('RGBA'))
c1=cv2.resize(C1,(C1.shape[1]*S,C1.shape[0]*S),interpolation=cv2.INTER_CUBIC).astype(np.float32)
hh,ww=c1.shape[:2]; y1,x1=np.mgrid[0:hh,0:ww].astype(np.float32)
tm=np.zeros((hh,ww),np.uint8); cv2.fillPoly(tm,[np.array([(int(x*S),int(y*S)) for x,y in [(60,31),(70,29),(80,36),(86,56),(86,78),(80,82),(69,81),(63,70),(59,48)]],np.int32)],255)
hsv1=cv2.cvtColor(c1[:,:,:3].astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32)
grey=np.clip((95-hsv1[:,:,1])/35.,0,1)*np.clip((hsv1[:,:,2]-70)/40.,0,1)       # 은색(채도 낮고 밝음)만
ta=cv2.GaussianBlur((tm/255.)*grey,(0,0),1.2); ta=cv2.morphologyEx((ta>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)).astype(np.float32); ta=cv2.GaussianBlur(ta,(0,0),1.0)
tank1=c1.copy(); tank1[:,:,3]=255*ta*(c1[:,:,3]>128)
# c1 의 용기(가운데 73,58) → c2 의 등(가운데 TC)으로: 좌우를 뒤집고 등 기울기에 맞춰 돌린다
TC=np.array([41.,62.]); TANG=-9.
def tank_layer():
    fl=tank1[:,::-1].copy(); cx,cy=(C1.shape[1]-73)*S,58*S
    d=math.radians(TANG); Rm=np.array([[math.cos(d),math.sin(d)],[-math.sin(d),math.cos(d)]])*0.92
    M=np.zeros((2,3),np.float32); M[:,:2]=Rm; M[:,2]=np.array(TC)*S-Rm@np.array([cx,cy])
    return cv2.warpAffine(fl,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
tank=tank_layer()
# 팔꿈치: 팔을 위팔 · 아래팔(+손)로 나눈다
HAND=np.array([96.,92.]); aax=(HAND-SH)/np.linalg.norm(HAND-SH); LA=np.linalg.norm(HAND-SH)*.47
EL=SH+aax*LA; aproj=(X-SH[0])*aax[0]+(Y-SH[1])*aax[1]
uarm=arm.copy(); uarm[:,:,3]*=np.clip((LA+2.5-aproj)/1.5,0,1)
farm=arm.copy(); farm[:,:,3]*=np.clip((aproj-(LA-2.5))/1.5,0,1)
for lay in (uarm,farm):
    dsc=np.clip((4.3-np.hypot(X-EL[0]+.8,Y-EL[1]))/1.0,0,1)
    lay[:,:,:3]=np.where(lay[:,:,3:4]>128,lay[:,:,:3],acol*.97); lay[:,:,3]=np.maximum(lay[:,:,3],255*dsc)
FW,FH=124,166; OX,OY=10,0          # 한 컷의 크기 · 원래 그림을 놓는 자리
def R(deg):
    d=math.radians(deg); return np.array([[math.cos(d),math.sin(d)],[-math.sin(d),math.cos(d)]])
def warp(layer,Rm,t):
    M=np.zeros((2,3),np.float32); M[:,:2]=Rm; M[:,2]=(np.array(t)+np.array([OX,OY])-Rm@np.array([0,0]))*S
    # 층 좌표(px*S) → 컷 좌표
    M2=np.zeros((2,3),np.float32); M2[:,:2]=Rm; M2[:,2]=(np.array(t)+np.array([OX,OY]))*S
    return cv2.warpAffine(layer,M2,(FW*S,FH*S),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
def over(dst,src,dark=1.0):
    a=src[:,:,3:4]/255.; dst[:,:,:3]=src[:,:,:3]*dark*a+dst[:,:,:3]*(1-a); dst[:,:,3:4]=255*(a+dst[:,:,3:4]/255.*(1-a)); return dst
AMP=27.
def pose(p):
    p=p%1.0; th=AMP*math.cos(2*math.pi*p)
    k=10+50*math.sin(math.pi*(p-.5)/.5) if p>=.5 else 5+9*math.sin(math.pi*p/.5)
    # 발: 디딜 때는 땅과 나란히(0), 뗄 때 발끝이 아래로, 내디딜 때 발끝이 위로
    if p<.38: ft=0
    elif p<.6: ft=-34*math.sin(math.pi*(p-.38)/.44)
    elif p<.82: ft=-34*math.sin(math.pi*(p-.38)/.44)
    else: ft=14*math.sin(math.pi*(p-.82)/.18)
    return th, th-k, ft
def legparts(th,sh,ft,hip):
    Rt=R(th-REST); tt=hip-Rt@HIP
    K=hip+Rt@(K0-HIP); Rs=R(sh-REST); ts=K-Rs@K0
    AK=K+Rs@(AK0-K0); Rf=R(ft); tf=AK-Rf@AK0
    AN=AK+Rf@(AN0-AK0)+np.array([0.,max(0.,-ft)*.12])
    return (Rt,tt),(Rs,ts),(Rf,tf),AN
def frame(pf,pr,armdeg,lean=0.,dy=None):
    c=np.zeros((FH*S,FW*S,4),np.float32)
    hipf=HIP.copy(); hipr=HIP+np.array([-9.,0.5])
    (Rt,tt),(Rs,ts),(Rf,tf),ANf=legparts(*pf,hipf); (Rt2,tt2),(Rs2,ts2),(Rf2,tf2),ANr=legparts(*pr,hipr)
    low=max(ANf[1],ANr[1]); off=np.array([0.,AN0[1]-low+ (0 if dy is None else dy)])   # 디딘 발이 늘 같은 땅 높이에 오게
    over(c,warp(foot,Rf2,tf2+off),.78); over(c,warp(shin,Rs2,ts2+off),.78); over(c,warp(thigh,Rt2,tt2+off),.78)
    over(c,warp(foot,Rf,tf+off)); over(c,warp(shin,Rs,ts+off)); over(c,warp(thigh,Rt,tt+off))
    Rl=R(lean); tl=HIP-Rl@HIP
    over(c,warp(tank,Rl,tl+off)); over(c,warp(torso,Rl,tl+off))
    ad,fx=armdeg if isinstance(armdeg,tuple) else (armdeg,0.)
    Ra=R(ad+lean); shp=HIP+Rl@(SH-HIP); ta=shp-Ra@SH
    elp=shp+Ra@(EL-SH); Rf=R(ad+lean+fx); tf=elp-Rf@EL
    over(c,warp(uarm,Ra,ta+off)); over(c,warp(farm,Rf,tf+off))
    return c
N=8
frames=[frame((4,1,0),(-5,-8,0),-6)]                                    # 0: 서 있는 자세
for i in range(N):
    p=i/float(N); frames.append(frame(pose(p),pose(p+.5),(-6-20*math.cos(2*math.pi*p), 6+26*(.5-.5*math.cos(2*math.pi*p))),lean=1.5))
# 발밑 그림자
out=[]
for c in frames:
    shd=np.zeros((FH*S,FW*S),np.float32); cv2.ellipse(shd,(int((OX+68)*S),int((AN0[1]+11)*S)),(int(30*S),int(6*S)),0,0,360,.34,-1); shd=cv2.GaussianBlur(shd,(0,0),3*S/2.)
    base=np.zeros_like(c); base[:,:,3]=255*shd; over(base,c); out.append(base)
sheet=np.concatenate(out,axis=1)
K=2   # 내보내는 배율(선명도)
def save(arr,path): Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).resize((arr.shape[1]*K//S,arr.shape[0]*K//S),Image.LANCZOS).save(path)
save(sheet,'/home/user/test901227/taestep/media/firstin-s-ff3.png'); save(out[0],'/home/user/test901227/taestep/media/firstin-s-ffs3.png')
prev=Image.fromarray(np.clip(sheet,0,255).astype(np.uint8)); bg=Image.new('RGB',prev.size,(120,170,200)); bg.paste(prev,(0,0),prev); bg.crop((0,0,bg.width*5//9,bg.height)).resize((1900,int(bg.height*1900/(bg.width*5/9.)))).save('sheet.jpg',quality=90); bg.crop((bg.width*5//9,0,bg.width,bg.height)).resize((1520,int(bg.height*1520/(bg.width*4/9.)))).save('sheet2.jpg',quality=90)
print(sheet.shape)
