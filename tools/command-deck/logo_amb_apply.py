"""logo_amb.py 가 찾은 자리(scratch amb/*.json)에 로고를 넣어 -am 판을 만든다."""
import sys,json,glob,os,numpy as np
sys.path.insert(0,'/home/user/wt-cmd/tools/command-deck'); import logo_amb as L
from PIL import Image
for f in sorted(glob.glob('amb/*.webp.json')):
    v,k,x,y=json.load(open(f)); n=os.path.basename(f)[:-5]
    if v<.9: continue
    B=np.array(Image.open(L.M+n).convert('RGB'))[...,::-1].copy(); O=B.copy(); B=L.put(B,k,x,y,.88,.35); o=n[:-5]+'-am.webp'; Image.fromarray(B[...,::-1]).save('amb/'+o,quality=90,method=5); D=np.abs(B.astype(int)-O).max(2)>6; ys,xs=np.where(D); print(o,os.path.getsize(L.M+n)//1024,os.path.getsize('amb/'+o)//1024,(xs.min(),ys.min(),xs.max(),ys.max()))
