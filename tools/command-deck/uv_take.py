"""19쪽 영상과 20쪽 그림(2026-12-31): 사용자 영상의 지휘권 인수 장면. 평가표 순서(도착보고 → 상황평가 → 지휘권 이양 → 지휘권 선언)대로 이어진다.
  python uv_take.py plan | still | crop | <몇째> <갈래 수>   (낱장 o_take/)"""
import sys,os,cv2,numpy as np
cv2.setNumThreads(1); os.chdir('/tmp/claude-0/s/181949613437/scratchpad/usr')
import importlib.util as U; _s=U.spec_from_file_location('uvc',os.path.join(os.path.dirname(os.path.abspath(__file__)),'uv_comp.py')); C=U.module_from_spec(_s); _s.loader.exec_module(C)
SEG=[(326,392),(862,985),(988,1050),(1092,1183),(1187,1290)]
S=[i for a,b in SEG for i in range(a,b)]; N0=len(S); HOLD=66; S+=list(range(1288,1288-HOLD,-1))
if __name__=='__main__':
    c=sys.argv[1]; T=np.cumsum([0]+[b-a for a,b in SEG])/30; print('구간 시작(초)',T.round(2).tolist(),'이양 끝',(N0-(1290-1216))/30,'선언 자막',(N0-(1290-1234))/30,'되풀이',round((N0-HOLD-1)/30,2),len(S))
    if c=='crop':
        from PIL import Image,ImageFilter
        M='../med/'; P=lambda a: Image.fromarray(a[:,:,::-1])
        a=C.bus(C.src(1190),1190); x=1262; up=150; k=np.vstack([cv2.resize(a[0:46],(1920,up),interpolation=cv2.INTER_CUBIC),a])[:1080,x:x+640]; P(k).resize((960,1620),Image.LANCZOS).save(M+'command-s-uvtake-a.webp',quality=90)      # 20쪽 왼쪽: 무전으로 선언하는 지휘대장(제목 아래로 내림)
        def cut(i,b,n): P(C.bus(C.src(i),i)).crop(b).resize((1080,592),Image.LANCZOS).save(M+n+'.webp',quality=90)
        cut(1120,(230,60,1860,953),'command-s-uvmeet-a'); cut(1690,(560,30,1760,688),'command-s-uvsky-a'); cut(1560,(430,150,1500,736),'command-s-uvorder-a')
        # 20쪽: 클릭마다 나오는 큰 그림(가로 4 · 세로 6)
        W=lambda a,b,n,s: P(a).crop(b).resize(s,Image.LANCZOS).save(M+n+'.webp',quality=90)
        B=lambda i: C.bus(C.src(i),i); w4=(1140,616); t3=(744,1280)
        W(B(960),(280,440,1190,932),'command-s-uvq1-a',w4); W(B(1120),(230,60,1860,941),'command-s-uvq2-a',w4); W(C.make(('s',1204)),(100,0,1920,983),'command-s-uvq3-a',w4); W(B(1190),(1040,60,1900,525),'command-s-uvq4-a',w4)
        for n,i,x in (('m',1120,330),('s',1690,1000),('o',1560,700),('d',1190,1262),('c',1480,520),('r',1020,270)): W(B(i),(x,97,x+571,1080),f'command-s-uvt{n}-a',t3)
    elif c!='plan': a,b=int(c),int(sys.argv[2]); os.makedirs('o_take',exist_ok=True); [cv2.imwrite(f'o_take/{j:04d}.jpg',C.make(('s',S[j])),[1,97]) for j in range(a*len(S)//b,(a+1)*len(S)//b)]
