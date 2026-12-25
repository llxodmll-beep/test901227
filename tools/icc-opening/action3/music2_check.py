import numpy as np
from scipy.io import wavfile
sr,x=wavfile.read('sound.wav'); m=x.mean(1)/32767; NN='C C# D Eb E F F# G Ab A Bb B'.split(); H=lambda k:5.72+.555*k; o=np.load('orc.npy').mean(0)
for n,a,b in(('Dm 시작',.3,.7),('Bb',H(-6)+.05,2.5),('Bb 도약',2.7,3.4),('Dm 착지',3.55,3.95),('Gm',H(-2)+.05,H(-1)-.05),('A',H(-1)+.03,5.6),('Dm 로고',5.8,6.7),('Bb',H(2)+.1,H(4)-.05),('C',H(4)+.05,H(5)-.05),('C7',H(5)+.05,9.0),('D 장조',9.15,10.5)):
    s=o[int(a*sr):int(b*sr)]; S=np.abs(np.fft.rfft(s*np.hanning(len(s)),2**17))**2; f=np.fft.rfftfreq(2**17,1/sr); k=(f>70)&(f<2000); pc=np.round(12*np.log2(f[k]/440)+69).astype(int)%12; c=np.bincount(pc,S[k],12); c/=c.max(); print(n.ljust(8),' '.join(f'{NN[i]}{c[i]:.2f}' for i in np.argsort(-c)[:5]))
S=lambda a,b:(lambda s:np.abs(np.fft.rfft(s*np.hanning(len(s))))**2)(m[int(a*sr):int(b*sr)])
for n,a,b in(('질주',1.3,2.5),('로고',5.72,7.5),('끝',9.05,10.5)):
    s=S(a,b); f=np.fft.rfftfreq(int(b*sr)-int(a*sr),1/sr)[:len(s)]; e=[s[(f>=l)&(f<h)].sum() for l,h in((30,120),(120,400),(400,1500),(1500,5000),(5000,16000))]; print(n,'저음→고음 dB',[round(10*np.log10(q/sum(e)),1) for q in e])
for t in(3.5,5.72,9.05): print(t,[round(20*np.log10(np.sqrt((m[int((t+d)*sr):int((t+d)*sr)+480]**2).mean())+1e-6)) for d in(-.04,-.02,-.01,0,.01,.02,.04,.08)])
