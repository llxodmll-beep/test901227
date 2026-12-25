# 오프닝 음악 · 효과음: 녹음 · 남의 음원 없이 모두 계산으로 만든다(48kHz 스테레오). python3 sound.py → sound.wav
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000; DUR=11.5; N=int(SR*DUR); R=np.random.default_rng(119); B=.555
RUN,LEAP,LAND,RISE,POINT,HIT=1.20,2.55,3.50,4.12,4.86,5.72; END=HIT+6*B
def T(d): return np.arange(int(d*SR))/SR
def flt(x,lo=None,hi=None,o=2):
    if lo: x=sosfilt(butter(o,lo,'high',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(o,min(hi,SR*.45),'low',fs=SR,output='sos'),x)
    return x
def nz(d): return R.standard_normal(int(d*SR))
bus={k:np.zeros((2,N)) for k in('fire','drum','mus','fx')}; wet={k:np.zeros((2,N)) for k in bus}
def add(b,x,t,g=1.,pan=0.,w=.2):
    i=max(int(t*SR),0); x=np.atleast_2d(x); x=np.vstack([x,x]) if len(x)==1 else x; n=min(x.shape[1],N-i)
    if n<=0: return
    y=x[:,:n]*g*np.array([[np.cos((pan+1)*np.pi/4)],[np.sin((pan+1)*np.pi/4)]])*1.414; bus[b][:,i:i+n]+=y; wet[b][:,i:i+n]+=y*w
def env(n,a,r):
    e=np.ones(n); a=max(int(a*SR),1); r=max(int(r*SR),1); e[:a]=np.sin(np.linspace(0,np.pi/2,a))**2; e[-r:]*=np.cos(np.linspace(0,np.pi/2,r))**2; return e
def curve(p): t=np.arange(N)/SR; return np.interp(t,*zip(*p))
hz=lambda m:440*2**((m-69)/12)
# 악기
def taiko(f=62,d=1.1,hard=1.):
    t=T(d); ph=2*np.pi*np.cumsum(f*(1+1.1*np.exp(-t*34)))/SR
    x=np.sin(ph)*np.exp(-t*4.6)+.45*np.sin(ph*1.59+.4)*np.exp(-t*9)+.22*np.sin(ph*2.3)*np.exp(-t*15); x[:]+=flt(nz(d),180,2600)*np.exp(-t*70)*.55*hard; return np.tanh(x*1.4)*np.minimum(t/.0015,1)
def boom(d=3.2,f=34):
    t=T(d); ph=2*np.pi*np.cumsum(f+52*np.exp(-t*7))/SR; x=np.sin(ph)*np.exp(-t*1.5)+.35*np.sin(2*ph)*np.exp(-t*2.6)
    return np.tanh((x+flt(nz(d),30,420)*np.exp(-t*4.5)*1.3)*1.3)*np.minimum(t/.002,1)
def saw(f,d,cut,det=(-7,-3,0,4,8)):          # 배음이 시간에 따라 열리는 톱니파 뭉치
    t=T(d); L=np.zeros(len(t)); Rr=np.zeros(len(t))
    for j,c in enumerate(det):
        ff=f*2**(c/1200); ph=2*np.pi*(ff*t+.0009*ff*np.sin(2*np.pi*(4.7+.3*j)*t)/4.7)+R.uniform(0,6.28); s=np.zeros(len(t))
        for k in range(1,int(min(9000/ff,46))+1): s+=np.sin(k*ph)/k/np.sqrt(1+(k*ff/cut)**4)
        p=(j/(len(det)-1)-.5)*.8; L+=s*(.5-p*.6); Rr+=s*(.5+p*.6)
    return np.vstack([L,Rr])/len(det)
def brass(ms,d,a=.05,r=.5,op=1.):
    n=int(d*SR); t=T(d); o=np.zeros((2,n)); br=.30+.70*np.exp(-t*2.2)
    for m in ms:
        lo=saw(hz(m),d,520*op); hi=saw(hz(m),d,2300*op); o+=lo+(hi-lo)*np.clip(t/max(a*1.4,.03),0,1)*br
    return np.tanh(o/len(ms)*2.4)*env(n,a,r)
def pad(ms,d,a,r,cut=1100): return sum(saw(hz(m),d,cut) for m in ms)/len(ms)*env(int(d*SR),a,r)
def pluck(m,v):      # 짧게 끊는 저음 현
    d=.17; t=T(d); return saw(hz(m),d,700+1500*v,(-6,0,6))*np.exp(-t*13)*np.minimum(t/.004,1)*v
# 1) 불
t=np.arange(N)/SR; ev=curve([(0,.10),(.5,.55),(1.1,1.),(2.6,.95),(LAND,.80),(POINT,.50),(HIT,.34),(7.5,.14),(10,.07),(DUR,.0)]); sl=flt(R.standard_normal(N),None,5)/.012
for c in(0,1):
    n=R.standard_normal(N); roar=flt(n,45,260)*3.2+flt(n,260,1100)*.55; bus['fire'][c]+=roar*ev*(1+.35*np.clip(sl*.6,-1.4,1.4))*.17
tt=0
while tt<11:
    tt+=R.exponential(.030); a=np.interp(tt,t,ev)
    if R.random()<a: d=R.uniform(.004,.022); x=flt(nz(d+.01),R.uniform(900,2600),9000); x*=np.exp(-np.arange(len(x))/(d*SR*.3)); add('fire',x,tt,R.pareto(2.6)*.05*a+.012,R.uniform(-.9,.9),.15)
d=1.3; w=flt(nz(d),70,1400)*np.sin(np.pi*T(d)/d)**2; add('fire',w,.0,.30,0,.3)
# 2) 북: 로고가 찍히는 순간을 기준으로 거꾸로 센 박자
for k in range(-10,0):
    b=HIT+k*B
    if b<.1 or LAND<b<LAND+.4: continue
    if abs(b-LAND)>.05: add('drum',taiko(58),b,.40+.03*(k+10),-.15,.28)
    if RUN<b<LEAP:
        for q,v in((.5,.26),(.75,.34)): add('drum',taiko(88,.6,1.2),b+q*B,v,.3,.25)
for q in np.arange(0,1,1/6): add('drum',taiko(84+20*q,.5,1.3),HIT-B*1.5+q*B*1.5,.16+.34*q,.35*(-1)**int(q*6),.3)      # 로고 직전 몰아치기
for k,v in((0,1.),(2,.5),(3,.34),(3.5,.40),(4,.66),(5,.34),(5.5,.44),(6,.95)): add('drum',taiko(54,1.4),HIT+k*B,.62*v,-.1,.3)
# 3) 음악: 라단조로 달리다가 로고에서 터지고, 마지막은 밝은 라장조로 맺는다
seq=[38,38,50,38,45,38,50,41]
i=0; b=HIT-9*B
while b<HIT-.02:
    if not(LEAP+.05<b<LAND+.5): add('mus',pluck(seq[i%8],.45+.55*(i%4==0)),b,np.interp(b,[.7,2.5,4,5.7],[.10,.30,.24,.42]),.25*(-1)**i,.22)
    i+=1; b+=B/4
add('mus',pad([38,45,50],HIT-.5,1.2,.25,700),.45,.16,0,.4); add('mus',pad([62,65,69],LAND-LEAP+.1,.7,.15,1500),LEAP-.1,.20,0,.6)
add('mus',brass([26,38,45],1.5,.03,.9,.8),LAND,.40,0,.35)
add('mus',brass([26,38,45,50,57,62],3.2,.03,1.1),HIT,.62,0,.45)
add('mus',pad([50,57,62,65,69],2*B+.18,.10,.35,1700),HIT,.34,0,.5); add('mus',pad([43,50,58,62,67],2*B+.15,.10,.25,2100),HIT+2*B,.46,0,.5)
add('mus',brass([34,46,53,58,62],B+.12,.05,.2,.8),HIT+4*B,.34,0,.4); add('mus',brass([36,48,55,60,64],B+.10,.05,.2,.9),HIT+5*B,.38,0,.4)
add('mus',brass([26,38,45,50,57,62,66],DUR-END,.04,1.6,.95),END,.56,0,.5); add('mus',pad([50,57,62,66,69,74],DUR-END,.15,1.7,2300),END,.36,0,.6)
for k,m in enumerate([62,65,69,74]): add('mus',brass([m],B*1.02 if k<3 else B*1.1,.03,.18,1.1),HIT+k*B,.17,.1,.5)
# 4) 효과음
for k in range(7):
    s=RUN+.1+.2*k; p=k/6
    x=flt(nz(.12),60,900)*np.exp(-T(.12)*45)+.8*np.sin(2*np.pi*70*T(.12))*np.exp(-T(.12)*38); add('fx',x,s,.10+.26*p,.2*(-1)**k,.15)
d=.85; q=T(d)/d; add('fx',(flt(nz(d),300,1500)*(1-q)+flt(nz(d),900,5200)*q)*np.sin(np.pi*q**.7)**2,LEAP-.22,.32,0,.35)
add('fx',boom(2.2,40),LAND,.78,0,.25); x=flt(nz(1.1),700,6500)*np.exp(-T(1.1)*6); add('fx',x,LAND+.01,.26,0,.4)
d=.26; add('fx',flt(nz(d),500,3800)*np.sin(np.pi*T(d)/d)**2,POINT-.12,.26,.2,.3)
d=HIT-POINT-.10; q=T(d)/d; rs=np.sin(2*np.pi*np.cumsum(180*2**(q*2.6))/SR)*q**2*.22+flt(nz(d),1200,9000)*q**2.6*.42; rs*=np.minimum((d-T(d))/.012,1); add('fx',rs,POINT+.10,.55,0,.35)
for k in range(2): d=.30; add('fx',flt(nz(d),500+400*k,2600)*np.sin(np.pi*T(d)/d)**2,POINT+.18+.24*k,.17,.5-.3*k,.3)       # 메달이 도는 바람 소리
add('fx',boom(3.6,38),HIT,1.05,0,.28)
d=2.8; q=T(d); m=sum(a*np.sin(2*np.pi*f*q+j)*np.exp(-q*r) for j,(f,a,r) in enumerate(((587,.5,2.6),(881,.4,3.1),(1396,.32,4),(2217,.24,5.2),(3310,.16,7),(4660,.1,9)))); add('fx',m*np.minimum(q/.001,1),HIT,.17,.1,.6)      # 금속 울림
x=flt(nz(1.8),2500,11000)*np.exp(-T(1.8)*3.2); add('fx',x,HIT,.12,0,.5)
d=.67; add('fx',flt(nz(d),2200,9000)*np.sin(np.pi*T(d)/d)**2,HIT+.18,.10,.3,.4)
for k in range(32):   # 영어 이름 찍히는 소리
    x=np.sin(2*np.pi*(2300+140*(k%3))*T(.022))*np.exp(-T(.022)*230); add('fx',x,HIT+.95+k/32,.040,.1+.3*k/32,.3)
for j,(m,p) in () if __import__('os').environ.get('NOGEAR')=='1' else enumerate(((74,-.35),(77,.8),(81,-.35),(82,.8),(86,-.35),(90,.8))):      # 장비 6개가 켜지는 소리
    s=HIT+1.05+.22*j; d=.5; q=T(d); f=hz(m); x=np.sin(2*np.pi*f*q+1.6*np.sin(2*np.pi*f*2.01*q)*np.exp(-q*16))*np.exp(-q*8)+.35*np.sin(2*np.pi*f*2*q)*np.exp(-q*13); add('fx',x*np.minimum(q/.003,1),s,.115,p,.6)
    d=.24; q=T(d)/d; add('fx',np.sin(2*np.pi*np.cumsum(260+1500*q**2)/SR)*np.sin(np.pi*q)**2,s,.050,p,.4)
# 5) 울림 · 균형 · 마무리
d=2.6; q=T(d); ir=np.vstack([flt(nz(d),160,6500)*np.exp(-q*2.7)*np.minimum(q/.018,1) for _ in(0,1)]); ir/=np.sqrt((ir**2).sum(1,keepdims=True))
G=dict(fire=1.5,drum=.50,mus=2.1,fx=.80); duck=1-.55*np.exp(-np.clip(t-HIT,0,9)*5)*(t>=HIT)-.4*np.exp(-np.clip(t-LAND,0,9)*6)*(t>=LAND); gap=1-.80*np.clip((t-(HIT-.075))/.02,0,1)*(t<HIT)       # 찍히기 직전 한순간 비운다
mix=np.zeros((2,N)); stem={}
for k in bus:
    y=bus[k]+np.vstack([fftconvolve(wet[k][c],ir[c])[:N] for c in(0,1)])*.55; y=y*G[k]
    if k=='mus': y=y*(duck*.45+.55)
    if k=='fire': y=y*duck
    stem[k]=y*gap; mix+=stem[k]
mix=np.vstack([flt(m,36)-.45*flt(flt(m,36),None,95) for m in mix]);      # 노트북 스피커에서도 들리게 맨 아래 저음을 덜어 낸다
mix=mix+.35*np.vstack([flt(m,1800) for m in mix]); mix*=curve([(0,0),(.04,1),(10.7,1),(DUR-.03,0),(DUR,0)])
if __name__=='__main__':
    np.save('mix.npy',mix.astype(np.float32)); pk=np.abs(mix).max(); g=1.9/pk; o=np.tanh(mix*g)*.89
    wavfile.write('sound.wav',SR,(o.T*32767).astype(np.int16))
    win=int(.25*SR); rm=lambda y:[int(round(20*np.log10(np.sqrt((y[:,i:i+win]**2).mean())+1e-6))) for i in range(0,N-win+1,win)]
    print('peak',pk,round(np.abs(o).max(),3)); print('mix ',rm(o)); 
    for k in stem: print(k.ljust(4),rm(stem[k]*g))
