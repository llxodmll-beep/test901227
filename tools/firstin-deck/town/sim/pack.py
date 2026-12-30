import sys,os,glob
from PIL import Image
D,O,q,aq=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);f=[Image.open(p).convert('RGBA') for p in sorted(glob.glob(D+'/*.png'))]
# 투명한 가장자리는 잘라 내지 않는다(자리 계산이 쉬움)
f[0].save(O,save_all=True,append_images=f[1:],duration=67,loop=0,quality=q,alpha_quality=aq,method=4,minimize_size=False,allow_mixed=False);print(O,f[0].size,len(f),os.path.getsize(O)//1024,'KB')
