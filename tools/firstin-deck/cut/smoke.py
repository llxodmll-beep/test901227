# 움직이는 검은 연기(투명 배경 · 이어 도는 3초) — 창에서 나와 오른쪽 위로 피어오르며 퍼진다. 결과: 움직이는 WebP
import numpy as np, cv2
from PIL import Image
W,H,N=300,340,36
rng=np.random.default_rng(11)
def tile_noise(h,w,scale):
    f=np.fft.fft2(rng.standard_normal((h,w))); ky=np.fft.fftfreq(h)[:,None]; kx=np.fft.fftfreq(w)[None,:]
    f*=np.exp(-((np.sqrt(ky**2+kx**2))*scale)**2); n=np.real(np.fft.ifft2(f)); return (n-n.min())/(n.max()-n.min())
TH=H*2
n1=tile_noise(TH,W,34); n2=tile_noise(TH,W,15); n3=tile_noise(TH,W,6)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); v=1-yy/H                         # v: 0 아래(창) → 1 위
frames=[]
for i in range(N):
    t=i/float(N)
    a1=np.roll(n1,int(round(t*TH*1)),axis=0)[:H]; a2=np.roll(n2,int(round(t*TH*1)),axis=0)[:H]; a3=np.roll(n3,int(round(t*TH*2)),axis=0)[:H]
    nz=.55*a1+.3*a2+.15*a3; nz=(nz-nz.mean())/nz.std()*.2+.5
    cx=W*(.30+.38*v**1.15)+10*np.sin(6.28*(t+v*1.4))*v                         # 기둥 가운데: 위로 갈수록 오른쪽으로
    wd=W*(.10+.20*v**.8)                                                       # 위로 갈수록 넓어진다
    core=np.exp(-((xx-cx)/wd)**2)
    dens=core*(1.0-.5*v)+(nz-.5)*1.15*np.clip(core*1.6,0,1)
    dens=np.clip(dens,0,1)*np.clip(v*9,0,1)**.5*np.clip((1-v)*5,0,1)
    dens=cv2.GaussianBlur(dens.astype(np.float32),(0,0),4.5)
    shade=cv2.GaussianBlur(np.clip(.4+1.6*(a2*.6+a3*.4-.5)+.3*v,0,1).astype(np.float32),(0,0),2)                                    # 덩어리의 밝고 어두운 결
    g=22+shade*70
    rgb=np.dstack([g,g,g+4])
    al=np.clip((dens-.10)/.55,0,1)**1.1*.92
    frames.append(Image.fromarray(np.dstack([rgb,al*255]).astype(np.uint8),'RGBA'))
out='/home/user/test901227/taestep/media/firstin-s-smokea.webp'
frames[0].save(out,save_all=True,append_images=frames[1:],duration=85,loop=0,lossless=False,quality=78,method=6,minimize_size=True)
bg=Image.new('RGB',(W*6,H),(214,196,178))
for j in range(6): bg.paste(frames[j*6],(j*W,0),frames[j*6])
bg.save('sm.jpg',quality=90)
import os; print(os.path.getsize(out))
