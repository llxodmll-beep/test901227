# 오프닝 음악 2판: 실제 악기 녹음 음원(MuseScore General SoundFont, MIT)을 fluidsynth 로 연주시키고, 효과음(fxlib = sound.py)과 섞는다
import os; os.environ['NOGEAR']='1'
import numpy as np,mido,subprocess,random
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.ndimage import minimum_filter1d,gaussian_filter1d
from scipy.io import wavfile
SR=48000; DUR=11.5; N=int(SR*DUR); B=.555; HIT=5.72; LAND=3.50; LEAP=2.55; END=HIT+6*B; H=lambda k:HIT+k*B
SF='/usr/share/sounds/sf3/MuseScore_General_Full.sf3'; rnd=random.Random(119)
P={}      # 악기 → [(시각, 음, 길이, 세기)], 부풀림 곡선
SW={}
def n(p,t,ms,d,v,hum=.006):
    for m in (ms if isinstance(ms,(list,tuple)) else [ms]): P.setdefault(p,[]).append((max(t+rnd.uniform(-hum,hum),0),m,d,int(np.clip(v+rnd.uniform(-4,4),1,127))))
def sw(p,*pts): SW.setdefault(p,[]).extend(pts)       # (시각, 크기 0~127)
# ── 1막: 불길 속(0~2.55) 낮은 떨림에서 시작해 질주
n('trem',.0,[38,45,50],2.75,84); sw('trem',(0,28),(.8,62),(1.2,70),(2.5,112),(3.42,122),(3.5,60),(4.2,70),(5.62,125),(5.7,110),(11.5,100))
n('bass',.17,26,1.1,92); n('bass',H(-8),26,1.1,104); n('bass',H(-6),22,1.05,112)
n('choirL',.3,[38,45],2.3,78); sw('choirL',(0,20),(1.2,70),(2.5,100),(3.4,120),(3.5,120),(4.1,70),(5.6,122),(5.72,127),(11.5,120))
pat=[0,12,7,12,3,12,7,12]
def ost(t0,cnt,root,v0,v1,oct2=False):
    for i in range(cnt):
        q=i/max(cnt-1,1); v=v0+(v1-v0)*q+(13 if i%4==0 else 0); m=root+pat[i%8]; t=t0+i*B/4-.014
        n('vc',t,m,.105,v,.003); n('vla',t,m+12,.10,v-6,.003)
        if oct2: n('vln',t,m+24,.095,v-4,.003)
ost(H(-9),8,38,62,82); ost(H(-7),4,38,84,92,True); ost(H(-6),1,34,104,104,True)      # 0.72부터
for i in range(1,3): ost(H(-6)+i*B/4,1,34,100,104,True)
n('horn',H(-8),[50,57],B*.95,82); n('horn',H(-7),[53,60],B*.95,92); n('horn',H(-6),[58,65],B*1.1,104); n('tbn',H(-6),[34,41,46],B*1.0,96)
for k,v in ((-10,74),(-9,80),(-8,92),(-7,98),(-6,112)): n('perc',H(k),[36],.5,v,.002); n('timp',H(k),38 if k!=-6 else 46,.5,v-6,.002)
for q in(.5,.75): n('timp',H(-8)+q*B,45,.2,76); n('timp',H(-7)+q*B,45,.2,86)
# ── 도약(2.55~3.5): 북이 멎고 현 · 합창만 부풀어 오름
n('trem',LEAP+.02,[62,65,70],.98,108); n('choirH',LEAP,[62,65,70],.96,96); sw('choirH',(0,60),(LEAP,40),(3.4,122),(3.5,90),(4.2,50),(5.6,120),(5.72,127),(7.9,112),(8.0,120),(9.05,127),(10.3,112),(11.5,80))
for i,m in enumerate([50,53,58,62,65,70,74,77,82,86,89,94]): n('harp',2.80+i*.052,m,.7,66+i*4)
n('cymr',2.72,[59],.78,60)
# ── 착지(3.5): 저음 금관 · 북 총주
n('perc',LAND,[36,35,49],1.6,124,0); n('timp',LAND,[38,43],1.2,122,0); n('tbn',LAND,[26,38,45],.62,122,0); n('tuba',LAND,[26],.70,122,0); n('horn',LAND,[50,57,62],.55,112,0); n('bass',LAND,26,.9,120,0); n('vc',LAND,[38,45],.35,118,0); n('gong',LAND,[52],1.5,70,0)
# ── 2막: 일어서서 가리킴(3.9~5.66) 사단조 → 가장조로 조여 올림
ost(H(-3),4,43,74,86); ost(H(-2),4,43,88,98,True); ost(H(-1),3,45,102,112,True)
n('trem',4.0,[55,58,62],1.02,92); n('trem',H(-1)-.02,[57,61,64,69],.50,116); n('choirH',H(-2),[62,67,70],B*.98,84); n('choirH',H(-1),[64,69,73],.48,112); n('choirL',H(-3),[43,50],B*2,86); n('choirL',H(-1),[45,52],.48,112)
n('horn',H(-3),[50,55],B*.95,84); n('horn',H(-2),[55,58,62],B*.95,98); n('horn',H(-1),[57,61,64],.47,118); n('tbn',H(-2),[31,43,50],B*.9,94); n('tbn',H(-1),[33,45,52],.47,118); n('tuba',H(-1),33,.47,112); n('tpt',H(-1),[69,73,76],.46,104); n('bass',H(-3),31,B*1.9,100); n('bass',H(-1),33,.47,112)
for k,v in((-3,86),(-2,98),(-1,112)): n('perc',H(k),36,.5,v,.002); n('timp',H(k),43 if k<-1 else 45,.4,v,.002)
for i in range(15): n('snare',H(-1.5)+i*(1.36*B/15),38,.09,38+i*5.2,.002); 
for i in range(10): n('timp',H(-1)+i*.047,45,.07,62+i*6,.002)
n('cymr',H(-1.9),[59],1.0,78)
# ── 로고(5.72): 전 악기. 라단조 → 내림나 → 다 → 마지막 밝은 라장조
def tutti(t,d,lo,mid,hi,v):
    n('tuba',t,lo,d,v,0); n('bass',t,[lo,lo+12] if lo<34 else lo,d,v,0); n('tbn',t,mid[0],d,v,0); n('horn',t,mid[1],d,v-4,.003); n('choirL',t,mid[0][1:],d,v-8); n('choirH',t,hi,d,v-4); n('strH',t,hi+[hi[0]+12],d,v-10); n('strL',t,mid[0],d,v-6)
tutti(H(0),2*B*.98,26,([38,45,50],[50,53,57,62]),[62,65,69,74],124); tutti(H(2),2*B*.98,34,([34,46,53],[50,53,58,62]),[62,65,70,77],114); tutti(H(4),B*.98,24,([36,43,48],[52,55,60,64]),[64,67,72,79],118); tutti(H(5),B*.96,24,([36,43,52],[52,55,60,67]),[64,67,72,76],122); tutti(END,1.40,26,([38,45,50],[50,54,57,62]),[62,66,69,74,78],126)
for t,m,d,v in((0,74,1.45,122),(1.5,76,.46,112),(2,77,1.45,118),(3.5,74,.46,110),(4,79,.97,120),(5,76,.95,120)): n('tpt',H(t),[m,m-12],d*B,v,0); n('horn',H(t),m-12,d*B,v,0); n('vlnS',H(t),[m,m+12],d*B,v-6,0)
n('tpt',END,[69,74,78],1.35,122,0); n('vlnS',END,[78,81,86],1.45,118,0)
for a,c,r in((0,8,38),(2,8,34),(4,8,36)):
    for i in range(c): v=100+(12 if i%4==0 else 0); m=r+[0,12,7,12][i%4]; n('vc',H(a)+i*B/4-.014,m,.10,v,.003); n('vla',H(a)+i*B/4-.014,m+12,.10,v-8,.003)
n('perc',HIT,[36,35,49,57],2.5,127,0); n('timp',HIT,[38,45],1.5,127,0); n('bell',HIT,[62,74],2.6,112,0); n('gong',HIT,[52],3,96,0)
for k,v in((1,84),(1.5,78),(2,114),(3,86),(3.5,84),(4,114),(4.5,86),(5,108)): n('perc',H(k),36,.6,v,.002); n('timp',H(k),{0:38,1:38,2:46,3:46,4:48,5:48}[int(k)] ,.4,v,.002)
for i in range(11): n('timp',H(5)+i*B/11.2,48,.07,58+i*6,.002); n('snare',H(5)+i*B/11.2,38,.08,40+i*6,.002)
n('perc',H(2),49,1.5,84,0); n('perc',H(4),57,1.2,92,0); n('cymr',H(4.2),[59],.95,80)
n('perc',END,[36,35,49,57],2.4,127,0); n('timp',END,[38,50],1.4,127,0); n('bell',END,[62,74,78],2.4,104,0); n('trem',END,[62,66,69],1.5,84)
for i,m in enumerate([50,57,62,66,69,74,78,81,86,90,93,98]): n('harp',END-.28+i*.026,m,1.8,72+i*3)
#      (은행, 프로그램, 크기, 좌우 -1~1, 울림)
I=dict(trem=(0,44,.80,-.1,.40),strH=(0,48,.75,-.25,.42),strL=(0,48,.70,.25,.35),vlnS=(0,48,.85,-.4,.42),vln=(0,48,.75,-.5,.30),vla=(0,48,.75,.15,.28),vc=(0,48,.95,.40,.25),bass=(0,43,.95,.30,.18),choirL=(0,52,.85,.15,.55),choirH=(0,52,.95,-.05,.60),
 horn=(0,60,1.05,-.35,.50),tpt=(0,56,.72,.20,.42),tbn=(0,57,.95,.35,.36),tuba=(0,58,.90,.25,.28),timp=(0,47,1.15,.05,.36),bell=(0,14,.50,-.2,.55),harp=(0,46,.70,-.5,.45),perc=(128,48,1.10,0,.34),snare=(128,48,.55,-.1,.40),cymr=(128,48,.80,.1,.4),gong=(128,48,.7,.1,.4))
def render(p):
    b,pr,*_=I[p]; ch=9 if b==128 else 0; mf=mido.MidiFile(ticks_per_beat=1000); tr=mido.MidiTrack(); mf.tracks.append(tr); tk=lambda s:int(round(s*2000)); ev=[(0,0,mido.Message('program_change',channel=ch,program=pr)),(0,0,mido.Message('control_change',channel=ch,control=7,value=100))]
    if p in SW:
        pt=sorted(SW[p]); 
        for t in np.arange(0,DUR,.03): ev.append((tk(t),1,mido.Message('control_change',channel=ch,control=11,value=int(np.interp(t,*zip(*pt))))))
    for t,m,d,v in P[p]: ev+=[(tk(t),3,mido.Message('note_on',channel=ch,note=m,velocity=v)),(tk(t+d),2,mido.Message('note_off',channel=ch,note=m,velocity=0))]
    last=0; tr.append(mido.MetaMessage('set_tempo',tempo=500000,time=0))
    for t,_,m in sorted(ev,key=lambda e:e[:2]): tr.append(m.copy(time=t-last)); last=t
    mf.save(f'st_{p}.mid'); return subprocess.Popen(['fluidsynth','-ni','-q','-g','.5','-r',str(SR),'-R','0','-C','0','-o','synth.polyphony=512','-T','wav','-O','float','-F',f'st_{p}.wav',SF,f'st_{p}.mid'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def flt(x,lo=None,hi=None,o=2):
    if lo: x=sosfilt(butter(o,lo,'high',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(o,hi,'low',fs=SR,output='sos'),x)
    return x
DB=dict(vc=11,vla=11,vln=12,trem=9,snare=8,cymr=11,gong=7,perc=4.5,timp=3.5,horn=-2,tbn=-2,tpt=3,harp=5,bell=5,choirL=2,choirH=1.5,strH=2,strL=2,vlnS=2.5)      # 재 보고 맞춘 악기별 크기(dB)
def room():
    R=np.random.default_rng(7); t=np.arange(int(3.2*SR))/SR; ir=[]      # 큰 연주회장 울림
    for c in(0,1): x=R.standard_normal(len(t)); ir.append((flt(x,180,1400)*np.exp(-t*2.1)+flt(x,1400,7000)*np.exp(-t*3.6))*np.clip((t-.012)/.02,0,1))
    ir=np.array(ir); return ir/np.sqrt((ir**2).sum(1,keepdims=True))
def limit(x,c=.93,la=.004,rel=.09):      # 미리 내다보고 부드럽게 눌러 찌그러짐 없이 키운다
    p=np.abs(x).max(0); g=np.minimum(1,c/np.maximum(p,1e-9)); w=int(la*SR); g=minimum_filter1d(g,2*w+1); o=np.empty(N); k=np.exp(-1/(rel*SR)); v=1.
    for i in range(N): v=g[i] if g[i]<v else 1-(1-v)*k if 1-(1-v)*k<g[i] else g[i]; o[i]=v
    o=np.minimum(gaussian_filter1d(o,w/3),g+.02); return x*o,o
if __name__=='__main__':
    import sys,warnings; warnings.simplefilter('ignore'); ks=list(P)
    if 'mix' not in sys.argv:
        for i in range(0,len(ks),4):
            for q in [render(p) for p in ks[i:i+4]]: q.wait()
    ir=room(); dry=np.zeros((2,N)); wet=np.zeros((2,N)); lv={}
    for p in ks:
        _,x=wavfile.read(f'st_{p}.wav'); x=x.T.astype(float); x=np.pad(x,((0,0),(0,max(0,N-x.shape[1]))))[:,:N]; _,_,g,pan,w=I[p]; g*=10**(DB.get(p,0)/20); x=flt(x,34 if p in('bass','tuba','timp','perc','tbn','gong') else 90)
        y=x*g*np.array([[np.cos((pan+1)*np.pi/4)],[np.sin((pan+1)*np.pi/4)]])*1.414; dry+=y; wet+=y*w; e=np.sqrt((y**2).mean(0)); e=np.sqrt(np.convolve(e**2,np.ones(4800)/4800,'same')[::480]); lv[p]=round(float(20*np.log10(np.percentile(e[e>e.max()*.1],70)+1e-9)))
    AUTO=[(0,-8.5),(.7,-6.5),(1.8,-4),(2.5,-2.5),(2.6,-6),(3.42,-3.5),(3.48,-1),(3.8,-2),(4.05,-6),(4.9,-4),(5.6,-2.5),(5.70,0),(HIT-.005,2.5),(6.4,0),(7.6,-4),(8.4,-3.5),(9.0,-2),(END-.005,3),(10.2,1),(11.5,0)]      # 강약(dB): 작게 시작해 로고에서 터진다
    orc=dry+np.array([fftconvolve(wet[c],ir[c])[:N] for c in(0,1)]); tt=np.arange(N)/SR; orc*=10**(np.interp(tt,*zip(*AUTO))/20); orc*=1-.88*np.clip((tt-(HIT-.07))/.018,0,1)*(tt<HIT); print('울릴 때 크기',lv)
    import fxlib as X
    fx=X.stem['fire']*.42+X.stem['fx']*.80+X.stem['drum']*.40*10**(np.interp(tt,*zip(*AUTO))/40); fx=np.vstack([flt(m,36)-.35*flt(flt(m,36),None,95) for m in fx])
    m=orc*1.25+fx; m=m+.55*np.vstack([flt(q,3000) for q in m]); m*=np.interp(tt,[0,.03,10.6,DUR-.03,DUR],[0,1,1,0,0]); o,gr=limit(m*.80); print('peak',abs(m).max(),'줄인 정도 dB',round(20*np.log10(gr.min()),1),[round(float(20*np.log10(gr[int(a*SR):int(b*SR)].mean())),1) for a,b in((.3,2.5),(3.5,3.9),(5.72,6.5),(9.05,9.8))])
    wavfile.write('sound.wav',SR,(np.clip(o,-1,1).T*32767*.945).astype(np.int16)); np.save('orc.npy',orc.astype(np.float32)); np.save('fx.npy',fx.astype(np.float32))
