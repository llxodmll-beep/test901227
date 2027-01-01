import numpy as np
from PIL import Image
import os;S=int(os.environ.get("TS",1024));r=np.random.default_rng(7)
def tile(n,H=512,W=1024,ay=1):
    fy=np.fft.fftfreq(H)[:,None]*H*ay;fx=np.fft.fftfreq(W)[None]*W;k=np.hypot(fx,fy);k[0,0]=1;k=np.hypot(k,2.5);z=np.fft.ifft2(np.fft.fft2(r.standard_normal((H,W)))/k**n).real;z-=z.mean();return z/z.std()
def samp(z,u,v):
    H,W=z.shape;u=(u%1)*W;v=(v%1)*H;x=u.astype(int);y=v.astype(int);a=u-x;b=v-y;g=lambda i,j:z[j%H,i%W];return (g(x,y)*(1-a)+g(x+1,y)*a)*(1-b)+(g(x,y+1)*(1-a)+g(x+1,y+1)*a)*b
y,x=np.mgrid[0:S,0:S]/(S-1)*2-1;R=np.hypot(x,y);A=np.arctan2(y,x)/(2*np.pi)
def ramp(t,cs):
    t=np.clip(t,0,1);p=np.linspace(0,1,len(cs));return np.dstack([np.interp(t,p,[c[i] for c in cs]) for i in range(3)])
def save(rgb,a,f): Image.fromarray((np.dstack([np.clip(rgb,0,1),np.clip(a,0,1)])*255).astype('uint8'),'RGBA').save(f)
# 문 안쪽 소용돌이
def swirl(f,cs,tw,core,arms=3):
    L=np.log(R+.06);n1,n2=tile(1.8),tile(1.8);a=A+tw*L
    w=samp(n2,a*1+.3,L*.35)*.035;s=samp(n1,a*1+w,L*.42+w);arm=.5+.5*np.cos(2*np.pi*(arms*(a+w*2)))
    t=(.20+.42*arm**1.6*(1-.35*R)+.20*s)*np.clip(1.15-R*.62,0,1);t+=core*np.exp(-(R/.20)**2)+core*.35*np.exp(-(R/.42)**2);t*=1-.55*np.clip((R-.72)/.28,0,1)
    save(ramp(t,cs),np.ones_like(R),f)
FI=[(.012,.008,.03),(.16,.02,.03),(.62,.09,.02),(1,.36,.04),(1,.72,.24),(1,.97,.82)]
BL=[(.004,.012,.05),(.01,.06,.24),(.01,.24,.62),(.04,.62,.95),(.5,.93,1),(1,1,1)]
swirl('sw-f.png',FI,.42,.75);swirl('sw-b.png',BL,.42,.5)
# 고리 둘레로 번지는 결(고리 반지름 = .62)
def corona(f,cs,ln,q=.62):
    n=tile(1.5,ay=.35);d=R-q;a=A+.22*np.log(R+.05);s=samp(n,a*2,R*.35);s2=samp(n,a*5+.4,R*.5)
    o=np.exp(-np.abs(d)/(.05+.085*ln*np.clip(.8+.75*s+.3*s2,.05,3)));o*=np.clip((1-R)*5,0,1);o=np.where(d<0,o*np.exp(d*7),o)
    save(ramp(o*1.05,cs),o**1.25,f)
corona('co-f.png',[(.5,.05,.01),(1,.25,.02),(1,.6,.15),(1,.95,.8)],1.25);corona('co-b.png',[(.0,.12,.5),(.02,.45,.95),(.3,.9,1),(1,1,1)],1.1)
# 업그레이드: 더 깊은 소용돌이(팔 4 · 밝은 심), 밝기가 도는 고리
swirl('sw-f2.png',[(.01,.005,.03),(.13,.012,.03),(.55,.06,.015),(1,.30,.03),(1,.68,.2),(1,.98,.86)],.5,.95,4)
n=tile(1.5,ay=.35);a=A+.24*np.log(R+.05);d=R-.62;s=samp(n,a*2,R*.35);s2=samp(n,a*6+.4,R*.6)
hot=.5+.5*np.cos(2*np.pi*(A-.33));o=np.exp(-np.abs(d)/(.035+.11*np.clip(.75+.85*s+.35*s2,.03,3)*(.75+.6*hot)))
o=np.where(d<0,o*np.exp(d*9),o)*np.clip((1-R)*5,0,1);c=ramp(o*1.02,[(.0,.08,.42),(.01,.36,.92),(.2,.85,1),(1,1,1)])
e=np.clip(np.exp(-((d-.06)/.10)**2)*np.clip(s2*.9-.35,0,1)*.9,0,1)[...,None]*.28   # 고리 사이로 새는 불티 빛
c=c*(1-e)+np.array([1,.45,.08])*e;save(c,np.clip(o**1.2+e[...,0]*.5,0,1),'co-m.png')

swirl('sw-t.png',[(.01,.005,.03),(.12,.012,.03),(.50,.055,.015),(.95,.27,.03),(1,.60,.16),(1,.92,.7)],.5,.35,4)
