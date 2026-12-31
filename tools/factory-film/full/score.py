# 오프닝 음악 2판: 실제 악기 녹음 음원(MuseScore General SoundFont, MIT)을 fluidsynth 로 연주시키고, 효과음(fxlib = sound.py)과 섞는다
import os; os.environ['NOGEAR']='1'
import numpy as np,mido,subprocess,random
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.ndimage import minimum_filter1d,gaussian_filter1d
from scipy.io import wavfile
SR=48000; DUR=60.8; N=int(SR*DUR); B=.555; HIT=5.72; LAND=3.50; LEAP=2.55; END=HIT+6*B; H=lambda k:HIT+k*B
SF='/usr/share/sounds/sf3/MuseScore_General_Full.sf3'; rnd=random.Random(119)
P={}      # 악기 → [(시각, 음, 길이, 세기)], 부풀림 곡선
SW={}
def n(p,t,ms,d,v,hum=.006):
    for m in (ms if isinstance(ms,(list,tuple)) else [ms]): P.setdefault(p,[]).append((max(t+rnd.uniform(-hum,hum),0),m,d,int(np.clip(v+rnd.uniform(-4,4),1,127))))
def sw(p,*pts): SW.setdefault(p,[]).extend(pts)       # (시각, 크기 0~127)

MAJ=set()
def ost(t0,b,cnt,root,v0,v1,maj=False,hi=False,lo=True):   # 16분음표 질주
    pt=[0,12,7,12,4 if maj else 3,12,7,12]
    for i in range(cnt):
        q=i/max(cnt-1,1); v=v0+(v1-v0)*q+(13 if i%4==0 else 0); m=root+pt[i%8]; t=t0+i*b/4-.014
        if lo: n('vc',t,m,.105,v,.003)
        n('vla',t,m+12,.10,v-6,.003)
        if hi: n('vln',t,m+24,.095,v-4,.003)
def roll(p,t,d,m,a,b,k=.05):
    c=int(d/k)
    for i in range(c): n(p,t+i*d/c,m,k*1.2,a+(b-a)*i/c,.002)
DN={'Dm':(38,0,[50,57,62,65]),'Bb':(34,1,[50,53,58,62]),'C':(36,1,[52,55,60,64]),'F':(41,1,[53,57,60,65]),'Gm':(43,0,[50,55,58,62]),'A':(33,1,[52,57,61,64]),'D':(38,1,[50,57,62,66])}
# ── 출동(0~17.9): 질주
b=17.9/32; C=['Dm','Dm','Bb','C','Dm','F','Gm','A']
for i,c in enumerate(C):
    r_,mj,ch=DN[c]; t=i*4*b; v=60+i*5.5; ost(t,b,16,r_,v,v+6,mj,i>=3); n('bass',t,r_-12 if r_>=38 else r_,4*b*.95,82+i*4)
    if i>=1: n('horn',t,ch[:2],4*b*.92,64+i*6); n('choirL',t,[r_,r_+7],4*b*.95,60+i*5)
    if i>=4: n('tbn',t,[r_,r_+7,r_+12],b*1.4,84+i*4); n('tbn',t+2.5*b,[r_,r_+12],b*.4,80+i*4); n('strH',t,[x+12 for x in ch],4*b*.95,70+i*4)
    for k in range(4):
        if i>=1 or k==0: n('timp',t+k*b,38 if c!='A' else 45,.4,(66 if k%2 else 84)+i*4,.002); n('perc',t+k*b,36,.5,(62 if k%2 else 86)+i*4,.002)
        if i>=2: n('timp',t+(k+.5)*b,45,.25,58+i*4,.002); n('snare',t+(k+.5)*b,38,.1,34+i*5,.002)
for k,m_,d_ in((8,62,3),(11,60,1),(12,64,4),(16,65,3),(19,64,1),(20,69,4),(24,70,2),(26,67,2),(28,69,4)): n('horn',k*b,[m_,m_-12],d_*b*.95,78+k); (n('tpt',k*b,m_+12,d_*b*.95,70+k) if k>=16 else 0)
sw('choirL',(0,60),(4,90),(17.5,122),(17.9,40),(20.4,45),(26,70),(28.4,30),(36,80),(39.3,115),(40.8,120),(43,60),(53.6,122),(60.8,120))
n('perc',10.6,[49,36],1.5,98,0); n('perc',4.2,[57],1.2,74,0); n('perc',13.9,[36,35],1.,100,0)
roll('snare',28*b,4*b*.96,38,40,104); n('cymr',16.7,[59],1.2,86)
# ── 창고로 빨려 들어감(17.9~20.4)
n('perc',17.9,[36,35,49],1.6,116,0); n('timp',17.9,[38,33],1.2,116,0); n('tbn',17.9,[26,38,45],.9,112,0); n('tuba',17.9,26,1.,112,0); n('trem',18.1,[50,51,57],2.4,96); n('bass',18.0,26,2.5,92)
# ── 고립(20.4~28.6): 심장 박동 + 홀로 우는 현
n('trem',20.4,[62,69],6.4,74); n('bass',20.4,26,6.,78); n('choirL',21.0,[38,45],5.4,66)
for k in range(9): t=20.6+k*.74; n('timp',t,38,.3,78,.002); n('timp',t+.2,38,.3,58,.002)
for t,m_,d_ in((22.9,69,1.0),(23.9,70,.5),(24.4,69,1.),(25.4,65,.5),(25.9,64,.9)): n('vlnS',t,m_,d_*1.03,92); n('strL',t,m_-12,d_*1.03,72)
n('choirH',22.9,[62,65],3.6,64); n('perc',22.86,[36,35],1.,96,0); n('gong',22.86,52,2.,46,0)
n('cymr',26.9,[59],1.6,74); [n('harp',27.3+i*.07,m_,1.,60+i*4) for i,m_ in enumerate([50,53,57,62,65,69,74,77,81,86])]
sw('trem',(0,60),(17.9,60),(18.1,40),(20.2,122),(20.5,60),(22.9,86),(26.3,70),(28.5,120),(28.7,60),(35,80),(39.3,110),(39.5,40),(40.8,124),(41,80),(43,90),(53.7,125),(60.8,110))
sw('choirH',(0,90),(20.4,60),(24.4,100),(26.4,70),(28.6,60),(36,100),(39.4,60),(40.8,122),(42.9,60),(50.4,100),(53.7,122),(60.8,118))
# ── 지휘대장 도착 · 상황 설명(28.6~39.4): 호른 주제
b=.54; T=28.6
n('perc',T,[36,49],1.4,92,0); n('timp',T,38,.8,96,0)
for i,c in enumerate(['Dm','Bb','F','C','Gm']):
    r_,mj,ch=DN[c]; t=T+i*4*b; n('strH',t,[x+12 for x in ch],4*b,66+i*5); n('strL',t,ch[:3],4*b,68+i*5); n('bass',t,r_-12 if r_>=38 else r_,4*b*.96,78+i*4); ost(t,b,16,r_,44+i*7,50+i*7,mj,False)
    for k in(0,2,3): n('timp',t+k*b,38 if c in('Dm','Gm','F') else r_+12,.4,60+i*7-(k==3)*8,.002); n('perc',t+k*b,36,.4,54+i*7,.002)
for k,m_,d_ in((0,62,2),(2,65,1),(3,67,1),(4,69,3),(7,67,1),(8,65,2),(10,69,2),(12,72,3),(15,70,1),(16,69,2),(18,70,2)): n('horn',T+k*b,[m_-12,m_] if k<12 else [m_-12,m_],d_*b*.98,84+k*1.6); (n('vlnS',T+k*b,m_+12,d_*b*.98,70+k*2) if k>=8 else 0)
n('choirH',T+12*b,[67,72],4*b,70); n('choirL',T+16*b,[43,50],4*b,84); roll('timp',T+18*b,2*b*.96,45,50,104)
# ── 지휘권 선언(39.4~43.0)
n('trem',39.4,[57,62,64],1.42,100); n('bass',39.4,33,1.4,88); roll('snare',39.9,.92,38,30,96); n('cymr',40.1,[59],.8,80); n('choirH',39.6,[69,74],1.2,92)
h=40.9; n('perc',h,[36,35,49,57],2.,120,0); n('timp',h,[38,45],1.4,120,0); n('tuba',h,26,1.7,116,0); n('tbn',h,[38,45,50],1.7,116,0); n('horn',h,[50,57,62,65],1.7,112,0); n('tpt',h,[69,74],1.4,96,0); n('strH',h,[62,69,74,77],2.,104); n('strL',h,[38,45,50],2.,104); n('choirL',h,[38,45],2.,104); n('bell',h,[62],2.4,90,0); n('gong',h,52,2.,70,0)
for k in range(3): n('timp',42.0+k*.33,38,.3,74+k*12,.002); n('perc',42.0+k*.33,36,.3,70+k*12,.002)
# ── 지휘 · 집결 · 임무 지시(43.0~53.8): 다시 달린다
T=43.0
for i,(c,k0,kn) in enumerate([('Dm',0,4),('Bb',4,2),('C',6,2),('Dm',8,2),('F',10,2),('C',12,2),('Bb',14,2),('Gm',16,2),('A',18,2)]):
    r_,mj,ch=DN[c]; t=T+k0*b; v=78+i*4; ost(t,b,kn*4,r_,v,v+4,mj,k0>=6); d_=kn*b*.95; n('bass',t,r_-12 if r_>=38 else r_,d_,96+i*2); n('horn',t,ch,d_,84+i*4); n('choirL',t,[r_,r_+7],d_,84+i*3); n('strH',t,[x+12 for x in ch],d_,78+i*4)
    if k0>=6: n('tbn',t,[r_,r_+7,r_+12],b*1.3,100+i*2); n('tuba',t,r_-12 if r_>=38 else r_,b*1.3,100+i*2); n('choirH',t,[x+12 for x in ch[1:]],d_,78+i*4)
    for k in range(kn): n('perc',t+k*b,36,.4,92+i*3-(k%2)*10,.002); n('timp',t+k*b,38 if c in('Dm','F','Gm','Bb') else r_+12 if r_<40 else 45,.35,92+i*3-(k%2)*8,.002); n('timp',t+(k+.5)*b,45,.2,74+i*3,.002); n('snare',t+(k+.5)*b,38,.1,60+i*5,.002); n('snare',t+(k+.75)*b,38,.08,44+i*5,.002)
for k,m_,d_ in((6.3,69,1.7),(8,74,1.5),(9.5,72,.5),(10,77,2),(12,76,1.5),(13.5,74,.5),(14,74,2),(16,79,2),(18,76,1),(19,73,1)): n('tpt',T+k*b,[m_,m_-12],d_*b*.96,88+k*1.6); n('vlnS',T+k*b,[m_,m_+12],d_*b*.96,82+k*1.6)
n('perc',46.4,[49],1.3,96,0); n('perc',50.4,[57],1.2,90,0); roll('snare',T+16*b,4*b*.95,38,44,112); roll('timp',T+19*b,b*.95,45,70,116); n('cymr',52.4,[59],1.4,96)
# ── 마무리(53.8~): 전 악기, 밝은 라장조로
T=53.8; b=.58
def tutti(t,d,lo,mid,hi,v):
    n('tuba',t,lo,d,v,0); n('bass',t,lo,d,v,0); n('tbn',t,mid[0],d,v,0); n('horn',t,mid[1],d,v-4,.003); n('choirL',t,mid[0][1:],d,v-8); n('choirH',t,hi,d,v-4); n('strH',t,hi+[hi[0]+12],d,v-10); n('strL',t,mid[0],d,v-6)
tutti(T,2*b*.98,26,([38,45,50],[50,54,57,62]),[62,66,69,74],122); tutti(T+2*b,2*b*.98,34,([34,46,53],[50,53,58,62]),[62,65,70,77],114); tutti(T+4*b,2*b*.98,24,([36,43,48],[52,55,60,64]),[64,67,72,79],118); tutti(T+6*b,2*b*.96,33,([33,45,52],[52,57,61,64]),[64,69,73,76],122)
for k,m_,d_ in((0,74,1.5),(1.5,76,.5),(2,77,1.5),(3.5,74,.5),(4,79,1.5),(5.5,76,.5),(6,81,1.),(7,76,1.)): n('tpt',T+k*b,[m_,m_-12],d_*b*.96,118,0); n('horn',T+k*b,m_-12,d_*b*.96,116,0); n('vlnS',T+k*b,[m_,m_+12],d_*b*.96,114,0)
for a,r_,mj in((0,38,1),(2,34,1),(4,36,1),(6,33,1)): ost(T+a*b,b,8,r_,100,106,mj,True)
n('perc',T,[36,35,49,57],2.5,124,0); n('timp',T,[38,45],1.2,124,0); n('bell',T,[62,74],2.4,104,0)
for k in range(1,8): n('perc',T+k*b,36,.5,100-(k%2)*14,.002); n('timp',T+k*b,[38,38,46,46,48,48,45,45][k],.4,102-(k%2)*10,.002); n('snare',T+(k+.5)*b,38,.1,70,.002)
n('perc',T+4*b,49,1.4,88,0); roll('timp',T+7*b,b*.96,45,70,122); roll('snare',T+6.5*b,1.5*b*.95,38,50,108); n('cymr',T+5.8*b,[59],1.2,92)
E_=T+8*b; tutti(E_,1.75,26,([38,45,50],[50,54,57,62]),[62,66,69,78],124); n('tpt',E_,[69,74,78],1.6,120,0); n('vlnS',E_,[78,81,86],1.8,116,0); n('trem',E_,[62,66,69],1.7,86); n('perc',E_,[36,35,49,57],2.2,126,0); n('timp',E_,[38,50],1.4,126,0); n('bell',E_,[62,74,78],2.2,104,0); n('gong',E_,52,2.,88,0)
for i,m_ in enumerate([50,57,62,66,69,74,78,81,86,90]): n('harp',E_-.26+i*.026,m_,1.8,76+i*3)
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
    AUTO=[(0,-7),(4,-5),(10,-3.5),(17.5,-1.5),(17.9,0),(18.6,-3),(20.2,-1.5),(20.5,-1),(22.9,0),(26.,0),(28.5,-1),(28.7,-3),(34,-2),(39.2,-1),(39.5,-2),(40.8,-.5),(40.9,1),(42.5,-3),(43,-3),(46.4,-1.5),(53.6,0),(53.8,1.5),(58.2,1),(58.44,2.5),(60.8,1)]
    orc=dry+np.array([fftconvolve(wet[c],ir[c])[:N] for c in(0,1)]); tt=np.arange(N)/SR; orc*=10**(np.interp(tt,*zip(*AUTO))/20); pass; print('울릴 때 크기',lv)
    orc=orc/np.sqrt((orc**2).mean())*.13; orc=orc+.5*np.vstack([flt(q,3000) for q in orc]); np.save('orc.npy',orc.astype(np.float32)); R=SR
    dbf=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-9)),1); TT=[0,4.2,7.4,10.6,13.9,17.9,20.4,22.9,26.3,28.6,32.8,35.7,39.4,43.,46.4,50.4,53.8,58.4,60.8]; print('음악',[(a,dbf(orc[:,int(a*R):int(b*R)])) for a,b in zip(TT,TT[1:])])
