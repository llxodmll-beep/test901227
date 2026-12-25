# 불길 계산: 열이 위로 오르고 소용돌이치는 2차원 유체. back=뒤쪽 벽 화염, front=앞을 가리는 화염
import numpy as np, cv2, sys
cv2.setNumThreads(1)
from scipy import fft
name=sys.argv[1]; back=name=='back'; FPS=30; N=int(float(sys.argv[2])*FPS) if len(sys.argv)>2 else 285; PRE=0
W,H,PAD=640,360,60; HT=H+PAD; rng=np.random.default_rng(3 if back else 11)
X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(HT,dtype=np.float32))
kx=fft.fftfreq(W)[:,None].T*2*np.pi; ky=fft.fftfreq(HT)[:,None]*2*np.pi; k2=(kx**2+ky**2); k2[0,0]=1
u=np.zeros((HT,W),np.float32); v=u.copy(); T=u.copy()
def ss(a,b,t): x=np.clip((t-a)/(b-a),0,1); return x*x*(3-2*x)
def noise(sx,n): 
    a=rng.random((n,)).astype(np.float32); return cv2.resize(a[None,:],(W,1),interpolation=cv2.INTER_CUBIC)[0]
n1=[noise(0,14) for _ in range(400)]; n2=[noise(0,44) for _ in range(400)]
def src(t):
    a=t*3.2; b=t*9.0; i=int(a); j=int(b); fa=a-i; fb=b-j
    return .62*(n1[i]*(1-fa)+n1[i+1]*fa)+.6*(n2[j]*(1-fb)+n2[j+1]*fb)
B=rng.random((60,9)).astype(np.float32)
def blob(t):
    a=t*1.9; i=int(a); q=a-i; q=q*q*(3-2*q); l=B[i%60]*(1-q)+B[(i+1)%60]*q; return cv2.resize(l[None,:],(W,1),interpolation=cv2.INTER_CUBIC)[0]
out=np.zeros((N,H,W),np.uint8); SUB=2
top=np.clip((Y-6)/50,0,1)
for f in range(N):
    for s in range(SUB):
        t=(f+s/SUB)/FPS
        # 세기: 점화 -> 솟구침 -> 지휘관이 가름 -> 로고 뒤 낮게
        if back: amp=ss(-.05,1.0,t)*(1+.25*np.exp(-((t-2.75)/.3)**2))*(1-.58*ss(4.3,5.7,t))
        else:    amp=ss(.1,.95,t)*(1-.93*ss(2.75,3.5,t))
        big=blob(t if back else t+7)
        fuel=np.clip(src(t if back else t+20)-.12,0,1.2)*(.35+1.0*big)*amp*1.7
        gx=np.arange(W)/W
        if not back:
            hole=(.72*ss(1.45,2.0,t)+.28*ss(2.3,2.6,t))*np.exp(-((gx-.5)/.20)**4); fuel=fuel*(1-hole)
        else:
            fuel=fuel*(1-.12*ss(1.0,1.8,t)*np.exp(-((gx-.47)/.12)**2)*(1-ss(3.4,4.2,t)))
        band=np.exp(-((Y-(HT-6))/22.0)**2)
        T=np.maximum(T,band*fuel[None,:]); 
        dt=1.0
        # 부력 + 난류
        v-=(0.17 if back else 0.20)*T*dt; lift=3.6*amp+1.0; cut=np.random.default_rng(f*2+s).random((30,48)).astype(np.float32)-.5; u+=.55*cv2.resize(cut,(W,HT),interpolation=cv2.INTER_CUBIC)*np.minimum(T*2,1)
        w=(np.roll(v,-1,1)-np.roll(v,1,1)-np.roll(u,-1,0)+np.roll(u,1,0))*.5
        aw=np.abs(w); gx_=(np.roll(aw,-1,1)-np.roll(aw,1,1))*.5; gy_=(np.roll(aw,-1,0)-np.roll(aw,1,0))*.5
        m=np.sqrt(gx_**2+gy_**2)+1e-4; e=.20
        u+=e*gy_/m*w; v-=e*gx_/m*w
        # 지휘관이 뚫고 나올 때 좌우로 밀어냄
        p=ss(2.40,2.58,t)*(1-ss(2.85,3.3,t))*(2.6 if not back else .5)
        if p>0:
            dx=(X-W*.5); dy=(Y-PAD-H*.62); g=np.exp(-(dx/95)**2-(dy/170)**2); u+=p*np.tanh(dx/22)*g*1.0; v-=p*.25*g
        # 압력
        F=(fft.fft2(u,workers=1)*1j*kx+fft.fft2(v,workers=1)*1j*ky); P=-F/k2; P[0,0]=0
        u-=np.real(fft.ifft2(1j*kx*P)).astype(np.float32); v-=np.real(fft.ifft2(1j*ky*P)).astype(np.float32)
        u*=.988*top; v*=.988*top
        mx=(X-u*dt).astype(np.float32); my=(Y-(v-lift)*dt).astype(np.float32); mx=np.mod(mx,W-1)
        u2=cv2.remap(u,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); v2=cv2.remap(v,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
        T=cv2.remap(T,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT); T=np.clip(T,0,1.6); u,v=u2,v2
        T=np.maximum(0,T*(.990 if back else .988)-(.0062 if back else .0080)); T*=top
    out[f]=np.clip(T[PAD:]*180,0,255).astype(np.uint8)
np.save(name+'.npy',out); print(name,out.shape,out.mean(axis=(1,2))[::30].round(1))
