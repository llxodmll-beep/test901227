# 공장 화재 출동 소리: 실제 녹음(허가받은 음원)을 장면마다 넣고 뺀다. 장면 A0 B4.2 E7.4 C10.6 D13.9 Z17.9 I20.4 O22.3 끝25.8
import numpy as np,subprocess,scipy.signal as S
from scipy.io import wavfile
R=48000; N=int(25.8*R); rng=np.random.default_rng(1)
def L(n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',n+'.mp3','-ac','2','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
Q={n:L(n) for n in 'wail motor wet air fire hose'.split()}
def filt(x,k,f): return S.sosfilt(S.butter(2,f,k,fs=R,output='sos'),x,axis=0)
ir=rng.normal(0,1,(int(1.5*R),2))*np.exp(-np.arange(int(1.5*R))/R/.33)[:,None]; ir=filt(filt(ir,'low',3800),'high',250); ir/=np.sqrt((ir**2).sum(0))
def clip(n,a,d,env,sp=1.,lp=None,hp=None,pan=(0,0),wet=0,mono=True):
    """n 의 a초부터 d초(재생 길이), env=[(초,dB)…], sp=재생 빠르기(숫자 또는 시작·끝), pan=좌우 이동"""
    m=int(d*R); v=np.linspace(*(sp if isinstance(sp,tuple) else(sp,sp)),m); pos=a*R+np.cumsum(v); q=Q[n]; pos=np.clip(pos,0,len(q)-2)
    x=np.stack([np.interp(pos,np.arange(len(q)),q[:,c]) for c in(0,1)],1)
    r=np.sqrt((x**2).mean())+1e-9; x*=.1/r
    if mono: x=np.repeat(x.mean(1,keepdims=True),2,1)
    if lp: x=filt(x,'low',lp)
    if hp: x=filt(x,'high',hp)
    t=np.arange(m)/R; x*=10**(np.interp(t,*zip(*env))/20)[:,None]; f=np.clip(np.minimum(t/.02,(d-t)/.04),0,1)[:,None]; x*=f
    th=(np.linspace(*pan,m)+1)*np.pi/4; x=x*np.stack([np.cos(th),np.sin(th)],1)*1.414
    if wet: y=np.stack([S.fftconvolve(x[:,c],ir[:,c]) for c in(0,1)],1); x=np.vstack([x,np.zeros((len(ir)-1,2))])*(1-wet*.5)+y*wet
    return x
out=np.zeros((N,2)); sir=np.zeros((N,2))
def put(b,t,x): i=int(t*R); e=min(N,i+len(x)); b[i:e]+=x[:e-i]
Z=-60
# 1장면 가(뒤따름): 전자 사이렌이 앞쪽 멀리서, 뒤이어 모터사이렌이 낮게
put(sir,0,clip('wail',.15,4.35,[(0,-14),(.5,-6),(3.7,-6),(4.35,-26)],lp=3600,pan=(.15,.45),wet=.32))
put(sir,1.5,clip('motor',10.9,2.95,[(0,-30),(.7,-12),(2.4,-8),(2.95,-26)],sp=1.32,lp=3200,pan=(.35,.55),wet=.32))
put(out,0,clip('wet',1.,4.3,[(0,-20),(.5,-9),(3.8,-7),(4.3,-24)],sp=1.05,mono=False)); put(out,0,clip('air',5.,4.3,[(0,-20),(.4,-11),(3.8,-10),(4.3,-26)],sp=1.3,lp=900,mono=False))
# 1장면 나(마주 봄): 모터사이렌이 크게 감아 오르고 전자 사이렌(빠른 음)이 겹친다
put(sir,4.12,clip('motor',11.2,3.4,[(0,-16),(.25,-3),(2.7,0),(3.15,-7),(3.4,-30)],sp=(1.42,1.36),pan=(.35,-.45),wet=.16))
put(sir,4.2,clip('wail',16.6,3.2,[(0,-20),(.3,-11),(2.6,-9),(3.2,-30)],lp=5500,pan=(.55,.1),wet=.18))
put(out,4.1,clip('wet',2.7,3.5,[(0,-16),(.4,-5),(2.6,0),(3.2,-6),(3.5,-26)],pan=(.3,-.5))); put(out,4.1,clip('air',8.,3.5,[(0,-18),(.3,-6),(2.9,-4),(3.5,-26)],sp=1.45,lp=1100))
# 2장면(현장 상공): 불 · 방수가 앞, 사이렌은 멀리서 다가옴
put(out,7.3,clip('fire',2.,10.8,[(0,-30),(.4,-9),(3.2,-9),(3.6,-14),(6.6,-12),(10.3,-7),(10.8,-7)],mono=False)); put(out,7.3,clip('hose',4.,10.8,[(0,-34),(.4,-12),(3.2,-12),(3.6,-18),(6.8,-15),(10.8,-12)],mono=False))
put(sir,7.7,clip('wail',5.2,3.1,[(0,-28),(1.,-15),(3.1,-10)],lp=1900,pan=(.7,.6),wet=.55))
# 3장면 나(들이닥침): 가장 크게
put(sir,10.55,clip('wail',10.45,3.5,[(0,-14),(.2,-3),(2.4,-2),(3.0,-6),(3.5,-22)],sp=(1.03,.99),pan=(.6,.05),wet=.16))
put(sir,10.9,clip('motor',16.7,3.2,[(0,-20),(.5,-5),(2.4,-2),(3.2,-14)],sp=1.42,pan=(.6,.1),wet=.16))
put(out,10.5,clip('wet',3.6,3.5,[(0,-18),(.3,-5),(1.6,1),(3,-7),(3.5,-22)],pan=(.6,0))); put(out,10.5,clip('air',11.,3.5,[(0,-18),(.4,-6),(2.8,-7),(3.5,-14)],sp=(1.4,1.05),lp=1200))
# 3장면 가(도착): 모터사이렌이 힘을 잃으며 감겨 내려가고, 엔진이 잦아들고, 에어브레이크
put(sir,13.75,clip('motor',42.4,3.2,[(0,-14),(.25,-6),(1.6,-10),(2.8,-20),(3.2,-40)],sp=(1.32,1.),lp=4000,pan=(.3,-.1),wet=.36))
put(sir,13.75,clip('wail',28.0,2.4,[(0,-20),(.3,-12),(1.6,-16),(2.4,-40)],lp=3000,pan=(.5,.3),wet=.4))
put(out,13.8,clip('air',14.,5.,[(0,-14),(.6,-9),(3,-14),(5,-30)],sp=(1.15,.8),lp=1400,mono=False)); 
h=rng.normal(0,1,(int(.8*R),2)); t=np.arange(len(h))/R; h=filt(filt(h,'high',1800),'low',9000)*(np.clip(t/.015,0,1)*np.exp(-t/.16))[:,None]*.09   # 에어브레이크 「칙」
for a,g,p in((15.55,.55,.2),(16.35,.8,-.1),(16.95,.5,.5)): put(out,a,h*g*np.array([1-p*.5,1+p*.5]))
# 창고 문으로 → 안 → 밖
put(out,17.9,clip('fire',6.,2.6,[(0,-7),(1.6,-1),(2.3,-1),(2.6,-5)],mono=False)); put(out,17.9,clip('hose',14.,2.5,[(0,-12),(1.,-6),(2.1,-22),(2.5,-40)],mono=False))
put(out,20.3,clip('fire',10.,2.3,[(0,-6),(.4,-3),(1.9,-3),(2.3,-8)],lp=650,mono=False)); put(out,22.3,clip('fire',13.,3.5,[(0,-3),(1.4,-9),(2.7,-11),(3.5,-40)],mono=False)); put(out,22.4,clip('hose',18.5,3.4,[(0,-30),(.7,-9),(2.5,-14),(3.4,-40)],mono=False))
def sw(t,d,g):   # 확대 · 축소의 바람
    m=int(d*R); x=rng.normal(0,1,(m,2)); u=np.linspace(0,1,m); y=np.zeros_like(x)
    for f in(300,700,1500): y+=filt(filt(x,'high',f*.7),'low',f*1.4)*np.exp(-((u-.35-.1*np.log2(f/300))/.16)**2)[:,None]
    put(out,t,y*g)
sw(18.3,1.7,.10); sw(22.2,1.6,.10)
np.save('sir.npy',sir); mix=out*.72+sir*1.55; mix=filt(mix,'high',35)
g=10**(2.5/20); mix=np.tanh(mix*g*1.05)/1.05; mix*=.86/abs(mix).max(); mix[-int(.5*R):]*=np.linspace(1,0,int(.5*R))[:,None]
wavfile.write('mix.wav',R,(mix*32767).astype(np.int16))
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for n,a,b in(('1가',0,4.2),('1나',4.2,7.4),('2',7.4,10.6),('3나',10.6,13.9),('3가',13.9,17.9),('확대',17.9,20.4),('안',20.4,22.3),('밖',22.3,25.3)): i,j=int(a*R),int(b*R); print(n,'전체 %.1f 사이렌 %.1f 그밖 %.1f'%(db(mix[i:j]),db(sir[i:j]),db(out[i:j]*.9)))
