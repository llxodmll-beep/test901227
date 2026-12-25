# 움직이는 불꽃(투명 배경 · 이어 도는 2초) — 위로 흐르는 잡음으로 불꽃 혀가 일렁인다. 결과: 움직이는 WebP
import numpy as np, cv2
from PIL import Image
W,H,N=240,200,28
rng=np.random.default_rng(7)
def tile_noise(h,w,scale):
    f=np.fft.fft2(rng.standard_normal((h,w))); ky=np.fft.fftfreq(h)[:,None]; kx=np.fft.fftfreq(w)[None,:]
    k=np.sqrt(ky**2+kx**2); f*=np.exp(-(k*scale)**2); n=np.real(np.fft.ifft2(f)); n=(n-n.min())/(n.max()-n.min()); return n
TH=H*2
n1=tile_noise(TH,W,30); n2=tile_noise(TH,W,13); n3=tile_noise(TH,W,5)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); u=(xx-W/2)/(W/2); v=1-yy/H        # v: 0 아래 → 1 위
frames=[]
for i in range(N):
    t=i/float(N)
    def samp(n,turns,sway=0):
        off=int(round(t*TH*turns)); a=np.roll(n,-off,axis=0)       # 위로 흐른다(위쪽 내용이 아래에서 올라옴)
        a=np.roll(a,off,axis=0) if False else a
        return a[:H]
    # 잡음은 위로 올라가야 하므로 아래로 굴린 것을 뒤집어 쓴다
    a1=np.roll(n1,int(round(t*TH*1)),axis=0)[:H]; a2=np.roll(n2,int(round(t*TH*2)),axis=0)[:H]; a3=np.roll(n3,int(round(t*TH*3)),axis=0)[:H]
    nz=.6*a1+.3*a2+.1*a3
    nz=(nz-nz.mean())/nz.std()*.2+.5
    width=1.0-.55*v**.8                                  # 위로 갈수록 좁아진다
    side=np.clip(1-(np.abs(u+ .10*np.sin(6.28*(t+v*1.2))*v)/width)**2.2,0,1)
    base=np.clip(side*(1.0-v*.95),0,1)
    heat=base+(nz-.5)*2.6*(.15+v*1.2)*np.clip(base*2.6+.22*side*(1-v),0,1) - .04
    heat=np.clip(heat*1.2,0,1)*np.clip(v*14,0,1)**.3
    heat=cv2.GaussianBlur(heat.astype(np.float32),(0,0),1.6)
    # 색: 검붉음 → 주황 → 노랑 → 흰빛
    stops=np.array([0,.3,.58,.84,1.0]); cols=np.array([[150,20,0],[235,70,5],[255,140,20],[255,205,70],[255,246,200]],np.float32)
    rgb=np.stack([np.interp(heat,stops,cols[:,k]) for k in range(3)],-1)
    al=np.clip((heat-.10)/.22,0,1)*.96
    frames.append(Image.fromarray(np.dstack([rgb,al*255]).astype(np.uint8),'RGBA'))
frames[0].save('/home/user/test901227/taestep/media/firstin-s-flamea.webp',save_all=True,append_images=frames[1:],duration=70,loop=0,lossless=False,quality=82,method=6,minimize_size=True)
bg=Image.new('RGB',(W*7,H),(70,60,60))
for j in range(7): bg.paste(frames[j*4],(j*W,0),frames[j*4])
bg.save('fl.jpg',quality=90)
import os; print(os.path.getsize('/home/user/test901227/taestep/media/firstin-s-flamea.webp'))
