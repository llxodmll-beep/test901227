# 큰 스피커(전체)와 노트북 스피커(200Hz 아래가 거의 안 나옴)를 흉내 내 장면마다 소리 크기를 잰다
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
sr,x=wavfile.read('sound.wav'); x=x.T/32767; y=sosfilt(butter(4,200,'high',fs=sr,output='sos'),x)
for n,a,b in(('fire',.3,1.1),('run',1.3,2.5),('leap',2.6,3.3),('land',3.5,3.8),('ready',4.2,4.8),('spin',5,5.6),('gap',5.66,5.715),('HIT',5.72,6.1),('name',6.2,6.8),('gears',6.9,8),('chord',8,9),('final',9.05,9.8),('tail',10.5,11.2)):
    f=lambda z:round(20*np.log10(np.sqrt((z[:,int(a*sr):int(b*sr)]**2).mean())+1e-9),1); print(n.ljust(6),f(x),f(y))
print('start/end',abs(x[:,0]).max(),abs(x[:,-1]).max(),'clip',(abs(x)>.99).sum())
