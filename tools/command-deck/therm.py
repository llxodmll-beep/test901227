"""온도값으로 그린 장면(scene.py THERM=1) → 열화상 화면 색.  python3 therm.py <그림> <나올 그림>"""
import sys
import numpy as np
from PIL import Image, ImageFilter
im=Image.open(sys.argv[1]).convert('RGB'); g=np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(2.2))).astype(float)/255
print(np.percentile(g,[0,1,25,50,75,99,100]).round(3)); lo,hi=np.percentile(g,[.5,99.5]); g=np.clip((g-lo)/(hi-lo),0,1)*.42+.06
S=np.array([[8,6,30],[38,14,96],[96,24,130],[170,44,110],[226,96,48],[250,180,60],[255,250,220]],float); x=g*(len(S)-1); i=np.minimum(x.astype(int),len(S)-2); f=(x-i)[...,None]
Image.fromarray((S[i]*(1-f)+S[i+1]*f).astype('uint8')).save(sys.argv[2])
