"""16쪽(국면 1 표지) 영상 2판(2026-12-31): 지표 세 개를 따라 출동 → 지휘권 인수 → 상황평가. uv_comp.py 의 표시를 그대로 쓰고, 마지막 하늘 장면에는 불 · 연기 · 진압 조를 짚는 이름표를 붙인다.
  python uv_ph1.py plan | still | <몇째> <갈래 수>   (낱장 o_ph1/)"""
import sys,os,json,cv2,numpy as np
cv2.setNumThreads(1); os.chdir('/tmp/claude-0/s/181949613437/scratchpad/usr'); F=np.float32
import importlib.util as U; _s=U.spec_from_file_location('uvc',os.path.join(os.path.dirname(os.path.abspath(__file__)),'uv_comp.py')); C=U.module_from_spec(_s); _s.loader.exec_module(C)
SEG=[(18,112),(132,205),(326,392),(862,985),(1104,1183),(1187,1290),(1622,1742)]      # 원본 낱장 구간. 앞 셋 = 출동, 다음 셋 = 지휘권 인수, 끝 = 상황평가
R=1680; PIN=[((1363,292),(1640,120),'불: 창 두 곳',(178,62,12),.4),((1366,62),(1040,62),'연기: 지붕',(40,58,92),.8),((961,518),(640,330),'진압대 2개 조 방수 중',(40,58,92),1.2)]
S=[('s',i) for a,b in SEG[:-1] for i in range(a,b)]+[('e',i) for i in range(*SEG[-1])]; N0=len(S); HOLD=50; S+=[('e',i) for i in range(SEG[-1][1]-2,SEG[-1][1]-1-HOLD,-1)]
def cam():      # 하늘 장면의 카메라 움직임: 기준 장 → 각 장
    if os.path.exists('ph1cam.json'): return {int(k):F(v) for k,v in json.load(open('ph1cam.json')).items()}
    P={R:np.eye(3)}
    for st,e in ((1,SEG[-1][1]+1),(-1,SEG[-1][0]-1)):
        p=cv2.imread(f'fr/{R+1:04d}.jpg',0); M=np.eye(3)
        for i in range(R+st,e,st):
            g=cv2.imread(f'fr/{i+1:04d}.jpg',0); a=cv2.goodFeaturesToTrack(p[:700],700,.01,9); n,s,_=cv2.calcOpticalFlowPyrLK(p,g,a,None,winSize=(25,25),maxLevel=4); o=s.ravel()==1; T,_=cv2.findHomography(a[o],n[o],cv2.RANSAC,2); M=T@M; P[i]=M; p=g
    json.dump({i:M.tolist() for i,M in P.items()},open('ph1cam.json','w')); return {i:F(M) for i,M in P.items()}
CM=None
def pt(p,M): q=M@np.array([*p,1.]); return q[:2]/q[2]
def make(j):
    global CM; k,i=S[j]
    if k=='s':      # 왼쪽 지표 칸에 가리지 않게 두 구간은 오른쪽으로 민다
        I=C.make(('s',i)); d=240 if 862<=i<985 else 110 if 132<=i<205 else 0; return cv2.warpAffine(I,np.float64([[1,0,d],[0,1,0]]),(1920,1080),borderMode=cv2.BORDER_REFLECT_101) if d else I
    import op_fx as X,inspect
    if not getattr(X,'wide',0): exec(inspect.getsource(X.callout).replace('1222','1900'),X.__dict__); X.wide=1      # 오른쪽 설명 판이 없으므로 끝까지 쓴다
    CM=CM or cam(); I=C.make(('s',i)); t=(i-SEG[-1][0])/30 if j<N0 else 9.; L=[]
    for a,b,tx,c,t0 in PIN: a2=pt(a,CM[i]); b2=pt(b,CM[i]); b2=np.clip(b2,(150,50),(1760,900)); L.append((tuple(map(int,a2)),tuple(map(int,b2)),tx,c,t0,99))
    return np.clip(X.callout(F(I),L,t),0,255).astype(np.uint8)
if __name__=='__main__':
    c=sys.argv[1]; T=np.cumsum([0]+[b-a for a,b in SEG])/30; print('구간 시작(초)',T.round(2).tolist(),'전체',len(S)/30,'되풀이',(N0-HOLD)/30)
    if c=='still': cam(); J=[int((a+.6*(b-a))*30) for a,b in zip(T[:-1],T[1:])]+[int(T[-2]*30)+20,N0-1]; q=[cv2.resize(make(j),(960,540)) for j in J]; q+=[q[0]*0]*(-len(q)%3); cv2.imwrite('st.jpg',np.vstack([np.hstack(q[k:k+3]) for k in range(0,len(q),3)]))
    elif c!='plan': a,b=int(c),int(sys.argv[2]); os.makedirs('o_ph1',exist_ok=True); [cv2.imwrite(f'o_ph1/{j:04d}.png',make(j),[16,1]) if not os.path.exists(f'o_ph1/{j:04d}.png') else 0 for j in range(a*len(S)//b,(a+1)*len(S)//b)]
