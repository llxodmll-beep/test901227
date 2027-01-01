"""12쪽 차량 로고(2027-01-02 사용자 요청): 지휘대장 12쪽 펌프차 · 지휘차(command-rest-e), 선착대장 12쪽 구급차의 소방새매 → 인천소방 로고(firstin-s-amb4-inc-a)."""
import sys,os,cv2,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from logo_door import door
from PIL import Image
S='/tmp/claude-0/s/181949613437/scratchpad/'; M='/home/user/wt-fix/taestep/media/'
I=np.array(Image.open(S+'med/command-rest-d.webp').convert('RGB'))[...,::-1].copy()
I=door(I,(1256,541,561,1329,525,550),((1262,490,1293,534),(1264,534,1282,545),(1312,531,1331,545)),(1274,560),(31,-5),(.4,34)); I=door(I,None,None,(1097,984),(26,-4.5),(.5,26))
Image.fromarray(I[...,::-1]).save(S+'med/command-rest-e.webp',quality=92,method=6)
a=np.array(Image.open(M+'firstin-s-amb4-dl-k.webp').convert('RGBA')); B=a[...,2::-1].copy(); m=np.zeros(B.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([(377,291),(450,278),(450,322),(417,337),(390,331),(377,308)])],255)
P=cv2.inpaint(B,m,9,cv2.INPAINT_TELEA); P=np.where(m[...,None]>0,cv2.GaussianBlur(P,(0,0),7),P); w=cv2.GaussianBlur(np.float32(m)/255,(0,0),1.5)[...,None]; B=np.uint8(B*(1-w)+P*w)
B=door(B,None,None,(414,309),(47,-6),(1,51),lit=.88,blur=.4); a[...,2::-1]=B; Image.fromarray(a).save(S+'med/firstin-s-amb4-inc-a.webp',quality=92,method=6)
