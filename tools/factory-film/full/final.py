# 두 판으로 묶기: 음악 있음 / 없음
import numpy as np,sys
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
from scipy.ndimage import minimum_filter1d,gaussian_filter1d
R=48000; N=int(60.8*R); t=np.arange(N)/R; D=lambda c:10**(np.interp(t,*zip(*c))/20)[:,None]
sir=np.load('sir.npy')[:N]; out=np.load('out.npy')[:N]; orc=np.load('orc.npy').T[:N]
fx=(out*.72*D([(0,0),(20.2,0),(20.6,2),(27,2),(29,7),(43,7),(43.3,3),(46.2,3),(50.2,3),(50.6,8),(60.8,8)])+sir*1.55); fx=sosfilt(butter(2,35,'high',fs=R,output='sos'),fx,axis=0)*1.3
mus=orc*D([(0,7),(4.2,6),(10.6,4),(17.9,3),(20.4,6),(26.3,6),(28.6,6),(33,5),(39,3),(43,4),(46.4,2),(50.4,.5),(53.8,-.5),(60.8,-.5)])
def lim(x,c=.89):
    p=abs(x).max(1); g=np.minimum(1,c/np.maximum(p,1e-9)); w=int(.005*R); g=minimum_filter1d(g,2*w+1); r=int(.12*R); q=minimum_filter1d(g,r); g=np.minimum(gaussian_filter1d(q,r/5),g); g=gaussian_filter1d(g,w/3); return np.clip(x*g[:,None],-.92,.92),g
db=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-9)),1); T=[0,4.2,7.4,10.6,13.9,17.9,20.4,22.9,26.3,28.6,32.8,35.7,39.4,43.,46.4,50.4,53.8,58.4,60.8]
f=np.clip((60.75-t)/.9,0,1)[:,None]*np.clip(t/.02,0,1)[:,None]
for n,x in(('nomusic',fx*.95),('music',fx*.5*D([(0,0),(7.4,0),(7.6,3),(10.4,3),(10.7,0),(60.8,0)])+mus*1.22)):
    y,g=lim(x*f); wavfile.write(n+'.wav',R,(y*32767).astype(np.int16)); print(n,'눌림',round(float(20*np.log10(g.min())),1),[(a,db(y[int(a*R):int(b*R)])) for a,b in zip(T,T[1:])])
