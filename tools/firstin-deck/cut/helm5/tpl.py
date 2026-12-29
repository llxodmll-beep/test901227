"""옛 진압대원 헬멧(직사각 띠)을 실물 기준 헬멧으로 바꾸는 도구(2026-12-30 「다른 쪽 헬멧도 고치기」). 이 폴더에서: use.json(그림 이름→쪽) 준비 → find.py(옛 머리 찾기 → hits.pkl) → swap.py(바꿔 끼우기 → out/…-h5.webp) → redo.py(b 틀을 a 틀로 다시)"""
import cv2,numpy as np,sys
from PIL import Image
from cutm import cut
# 이름: (옛 그림, 새 그림, 머리 상자 x0,y0,x1,y1 (1024 그림에서), 찾기 상자)
T={'a':('t7a','n7a',(90,20,540,420),(120,160,470,385)),'b':('t7b','n7b',(180,60,640,430),(205,100,560,385)),'c':('t7c','n7c',(50,115,440,440),(75,150,385,395)),'d':('t7d','n7d',(250,150,620,560),(285,190,590,520))}
def load():
    o={}
    for k,(a,b,B,S) in T.items():
        A=np.asarray(Image.open('%s.jpg'%a).convert('RGB')).astype(np.float32);N=cut('%s.webp'%b).astype(np.float32);o[k]=(A,N,B,S)
    return o
