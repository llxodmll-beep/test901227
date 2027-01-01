"""18쪽 그림 셋(2026-12-31): 15쪽 영상 낱장(uv_comp.py 의 o_d1, 원본 fr)에서 자른다. python uv_still.py <나갈 폴더>"""
import sys,os; from PIL import Image,ImageFilter
os.chdir('/tmp/claude-0/s/181949613437/scratchpad/usr')
def cut(src,b,size,n): a=Image.open(src).convert('RGB').crop(b).resize(size,Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,50,2)); a.save(f'{sys.argv[1]}/{n}.webp',quality=90)
import cv2, numpy as np
a=cv2.imread('o_d1/0365.jpg')[:,800:1600]; k=np.vstack([cv2.resize(a[0:46],(800,150),interpolation=cv2.INTER_CUBIC),a,cv2.GaussianBlur(a[:-121:-1],(0,0),9)]); Image.fromarray(k[...,::-1]).resize((960,1620),Image.LANCZOS).save(f'{sys.argv[1]}/command-s-uvcar-b.webp',quality=90)      # 왼쪽: 지휘차(문의 로고가 밝은 쪽에 오게 넓게)
cut('fr/0635.jpg',(560,462,1300,714),(1320,450),'command-s-uvwork-a')      # 구조대상자
cut('fr/0630.jpg',(1090,150,1910,429),(1320,450),'command-s-uvrack-a')      # 위험요인
