"""17쪽 출동 영상(2026-12-31): 사용자 영상의 앞모습(짧게) → 뒤따라가는 장면. 뒤 장면은 차 네 대가 늘 같은 자리에 오게 화면을 고정해 이름표가 붙고, 배경만 흐르며 되풀이된다.
  python uv_go.py track | still | <몇째> <갈래 수>   (낱장 o_go/, 1456×1080)"""
import sys,os,json,cv2,numpy as np
cv2.setNumThreads(1); os.chdir('/tmp/claude-0/s/181949613437/scratchpad/usr'); F=np.float32; W,H=1456,1080
import importlib.util as U; _s=U.spec_from_file_location('uvc',os.path.join(os.path.dirname(os.path.abspath(__file__)),'uv_comp.py')); C=U.module_from_spec(_s); _s.loader.exec_module(C)
A0,A1,R=16,124,60; B0,B1=131,188; SL=.6; XF=12      # 뒤 장면 낱장, 기준 장, 앞 장면 낱장, 빠르기, 이음매 겹침 장 수
BX={'bus':(530,672,1030,1010),'res':(1050,540,1370,775),'pump':(1375,425,1610,610),'cmd':(1640,345,1795,465)}
def track():
    out={}
    for k,b in BX.items():
        P={R:np.eye(3)}
        for st,e in ((1,A1+2),(-1,A0-2)):
            p=cv2.imread(f'fr/{R+1:04d}.jpg',0); M=np.eye(3)
            for i in range(R+st,e,st):
                g=cv2.imread(f'fr/{i+1:04d}.jpg',0); q=np.float32([[b[0],b[1]],[b[2],b[1]],[b[2],b[3]],[b[0],b[3]]]).reshape(-1,1,2); q=cv2.perspectiveTransform(q,M); m=np.zeros_like(p); cv2.fillPoly(m,[np.int32(q)],255); m=cv2.erode(m,np.ones((9,9)))
                a=cv2.goodFeaturesToTrack(p,200,.01,4,mask=m); n,s,_=cv2.calcOpticalFlowPyrLK(p,g,a,None,winSize=(25,25),maxLevel=4); o=s.ravel()==1; T,_=cv2.estimateAffinePartial2D(a[o],n[o],ransacReprojThreshold=2); M=np.vstack([T,[0,0,1]])@M; P[i]=M; p=g
        c=np.array([(b[0]+b[2])/2,(b[1]+b[3])/2,1]); out[k]={i:(M@c)[:2].tolist() for i,M in sorted(P.items())}
    json.dump(out,open('go.json','w')); [print(k,[np.round(v[i]).tolist() for i in (A0,40,60,80,100,A1)]) for k,v in out.items()]
def trans():      # 장마다: 차 네 대의 가운데를 기준 장의 자리로 옮기는 닮음 변환(시간으로 고르게)
    G=json.load(open('go.json')); K=list(G); I=sorted(map(int,G['bus'])); V=[]
    D=F([G[k][str(R)] for k in K])
    for i in I: M,_=cv2.estimateAffinePartial2D(F([G[k][str(i)] for k in K]),D,method=cv2.LMEDS); M=cv2.estimateAffinePartial2D(F([G[k][str(i)] for k in K]),D,ransacReprojThreshold=60)[0]; V.append(M.ravel())
    V=np.array(V); t=np.array(I); return {i:np.array([np.polyval(np.polyfit(t,V[:,j],4),i) for j in range(6)]).reshape(2,3) for i in I}
Z,OX,OY=1.07,508,35      # 더 크게 · 자르는 자리
def raw(f):      # 사이 장까지
    a=int(f); k=f-a; g=lambda n:C.bus(C.src(n),n); return g(a) if k<.01 else C.flow(g(a),g(a+1),k)
TR=None
def rear(f):
    global TR
    TR=TR or trans(); a=int(f); k=f-a; M=TR[a]*(1-k)+TR[min(a+1,A1+1)]*k; S=np.float64([[Z,0,-OX],[0,Z,-OY]]); N=S@np.vstack([M,[0,0,1]]); return cv2.warpAffine(raw(f),N,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
def front(f): u=(f-B0)/(B1-B0); x=int(round(300-190*u)); return raw(f)[:,x:x+W]
NB=int((B1-B0)/.75); NA=int((A1-A0)/SL)
def make(j):
    if j<NB: return front(B0+j*.75)
    q=j-NB; I=rear(A0+q*SL); r=q-(NA-XF)
    if r>=0: a=(r+1)/(XF+1); I=cv2.addWeighted(I,1-a,rear(A0+r*SL),a,0)      # 끝 → 처음
    return I
if __name__=='__main__':
    c=sys.argv[1]; print('앞',NB,'뒤',NA,'되풀이 시작(초)',(NB+XF)/30)
    if c=='track': track()
    elif c=='still': cv2.imwrite('st.jpg',np.vstack([np.hstack([cv2.resize(make(j),(728,540)) for j in L]) for L in ((0,NB//2,NB-1),(NB,NB+NA//3,NB+2*NA//3),(NB+NA-XF-1,NB+NA-6,NB+NA-1))]))
    else:
        a,b=int(c),int(sys.argv[2]); N=NB+NA; os.makedirs('o_go',exist_ok=True); [cv2.imwrite(f'o_go/{j:04d}.png',make(j),[16,1]) for j in range(a*N//b,(a+1)*N//b)]
