"""16쪽(국면 1 표지) 영상 2판(2026-12-31): 지표 세 개를 따라 출동 → 지휘권 인수 → 상황평가. uv_comp.py 의 표시를 그대로 쓰고, 마지막 하늘 장면에는 불 · 연기 · 진압 조를 짚는 이름표를 붙인다.
  python uv_ph1.py plan | still | <몇째> <갈래 수>   (낱장 o_ph1/)"""
import sys,os,json,cv2,numpy as np
cv2.setNumThreads(1); os.chdir('/tmp/claude-0/s/181949613437/scratchpad/usr'); F=np.float32
import importlib.util as U; _s=U.spec_from_file_location('uvc',os.path.join(os.path.dirname(os.path.abspath(__file__)),'uv_comp.py')); C=U.module_from_spec(_s); _s.loader.exec_module(C)
SEG=[(18,112),(132,205),(326,392),(862,985),(1104,1183),(1187,1290),(1622,1788)]      # 원본 낱장 구간. 앞 셋 = 출동, 다음 셋 = 지휘권 인수, 끝 = 상황평가
R=1680; PIN=[((1363,292),(1640,120),'불: 창 두 곳',(178,62,12),.4),((1366,62),(1040,62),'연기: 지붕',(40,58,92),.8),((961,518),(640,330),'진압대 2개 조 방수 중',(40,58,92),1.2)]
S=[('s',i) for a,b in SEG[:-1] for i in range(a,b)]+[('e',i) for i in range(*SEG[-1])]; N0=len(S); HOLD=80; S+=[('h',k) for k in range(HOLD)]      # 끝은 거꾸로 감지 않는다(대원이 뒷걸음쳤다): 대원이 달려 나간 빈 마당에 물 · 불 · 연기 · 경광등만 이어진다
def cam():      # 하늘 장면의 카메라 움직임: 기준 장 → 각 장
    return {int(k):np.float64(v) for k,v in json.load(open('../mo/sky.json')).items()}      # mo/stab.py 가 잰 것
    P={R:np.eye(3)}
    for st,e in ((1,SEG[-1][1]+1),(-1,SEG[-1][0]-1)):
        p=cv2.imread(f'fr/{R+1:04d}.jpg',0); M=np.eye(3)
        for i in range(R+st,e,st):
            g=cv2.imread(f'fr/{i+1:04d}.jpg',0); a=cv2.goodFeaturesToTrack(p[:700],700,.01,9); n,s,_=cv2.calcOpticalFlowPyrLK(p,g,a,None,winSize=(25,25),maxLevel=4); o=s.ravel()==1; T,_=cv2.findHomography(a[o],n[o],cv2.RANSAC,2); M=T@M; P[i]=M; p=g
    json.dump({i:M.tolist() for i,M in P.items()},open('ph1cam.json','w')); return {i:F(M) for i,M in P.items()}
CM=None
def pt(p,M): q=M@np.array([*p,1.]); return q[:2]/q[2]
LIVE=[[(1180,120),(1560,120),(1700,560),(1290,560),(1290,420),(1120,520),(960,560),(930,520),(900,330)],[(1180,-400),(1560,-400),(1560,130),(1180,130)],[(150,420),(560,420),(560,620),(150,620)],[(0,860),(420,860),(420,980),(0,980)],[(770,700),(1130,700),(1130,790),(770,790)],[(1400,620),(1560,620),(1560,760),(1400,760)]]      # 1680 번째 장 기준: 방수 줄기 둘 · 불난 창 · 지붕 연기 · 경광등
RUN=[(985,560),(1085,470),(1230,440),(1420,420),(1560,470),(1540,640),(1300,660),(1090,770),(960,760),(930,690)]      # 세 대원이 달려가는 길
EZ=30; E0=1757; ci=lambda i: i if i<=E0 else E0+(lambda u:u-u*u/(2*EZ))(min(EZ,i-E0))      # 카메라는 부드럽게 멈춘다
def camv(c): a=int(c); k=c-a; return CM[a]*(1-k)+CM[min(1799,a+1)]*k
_h={}
def sky(i): return C.bus(C.src(i),i).astype(F)
def warp(a,M,b=cv2.BORDER_REFLECT_101): return cv2.warpPerspective(a,M,(1920,1080),flags=cv2.INTER_CUBIC,borderMode=b)
def pol(Q,M,s): m=np.zeros((1080,1920),np.uint8); [cv2.fillPoly(m,[np.int32(cv2.perspectiveTransform(np.float64([q]),M)[0])],255) for q in Q]; return cv2.GaussianBlur(F(m)/255,(0,0),s)[...,None]
def empty():      # 세 대원이 없는 마당(끝 장 기준): 지나가지 않은 때의 장들을 겹쳐 가운데 값을 쓴다
    if 'E' not in _h:
        f='mo_empty.png'
        if not os.path.exists(f): T=CM[1787]; cv2.imwrite(f,np.median(np.stack([np.uint8(np.clip(warp(sky(i),T@np.linalg.inv(CM[i])),0,255)) for i in list(range(1624,1690,6))+list(range(1775,1788,6))]),0).astype(np.uint8))
        _h['E']=F(cv2.imread(f))
    return _h['E']
def skyat(i):      # 세 대원은 앞으로 달리며 옅어지고(끝 24장), 카메라는 천천히 선다
    I=sky(i); k=min(1,max(0,(i-1762)/24)); k=k*k*(3-2*k)
    if k>0: T=CM[1787]; m=pol([RUN],CM[i],7)*k; I=I*(1-m)+warp(empty(),CM[i]@np.linalg.inv(T))*m
    c=ci(i); return (warp(I,camv(c)@np.linalg.inv(CM[i])) if c!=i else I),c
def holdf(k):      # 되풀이: 마지막 장을 바탕으로, 움직이는 자리만 1738~1787 의 앞으로 흐르는 장들로(끝 10장은 첫머리와 섞어 이음매를 없앤다)
    n=40; u=k%n; B=_h.setdefault('B',skyat(1787)[0]); c=ci(1787); g=lambda i: warp(sky(i),camv(c)@np.linalg.inv(CM[i])); a=g(1748+u)
    if u>=n-10: w=(u-(n-10)+1)/11; a=a*(1-w)+g(1748+u-n)*w
    M=camv(c); vd=cv2.erode(warp(np.ones((1080,1920),F),M@np.linalg.inv(CM[1748+u-n if u>=n-10 else 1748+u]),cv2.BORDER_CONSTANT),np.ones((3,3)),iterations=14); m=pol(LIVE,M,9)*(1-pol([RUN],M,7))*cv2.GaussianBlur(np.clip(vd,0,1),(0,0),7)[...,None];      # 좁게 찍힌 장의 바깥(되비친 무늬)은 쓰지 않는다
    e=min(1,(k+1)/6) if k<HOLD else 1; return B*(1-m)+a*m,c
def make(j):
    global CM; k,i=S[j]
    if k=='s':      # 왼쪽 지표 칸에 가리지 않게 두 구간은 오른쪽으로 민다
        I=C.make(('s',i)); d=240 if 862<=i<985 else 110 if 132<=i<205 else 0; return cv2.warpAffine(I,np.float64([[1,0,d],[0,1,0]]),(1920,1080),borderMode=cv2.BORDER_REFLECT_101) if d else I
    import op_fx as X,inspect
    if not getattr(X,'wide',0): exec(inspect.getsource(X.callout).replace('1222','1900'),X.__dict__); X.wide=1      # 오른쪽 설명 판이 없으므로 끝까지 쓴다
    CM=CM or cam(); I,c=skyat(i) if k=='e' else holdf(i); V=camv(c); i=1787 if k=='h' else i; t=(i-SEG[-1][0])/30 if j<N0 else 9.; L=[]
    for a,b,tx,c,t0 in PIN: a2=pt(a,V); b2=pt(b,V); b2=np.clip(b2,(150,50),(1760,900)); L.append((tuple(map(int,a2)),tuple(map(int,b2)),tx,c,t0,99))
    return np.clip(X.callout(F(I),L,t),0,255).astype(np.uint8)
if __name__=='__main__':
    c=sys.argv[1]; T=np.cumsum([0]+[b-a for a,b in SEG])/30; print('구간 시작(초)',T.round(2).tolist(),'전체',len(S)/30,'되풀이',(N0-HOLD)/30)
    if c=='still': cam(); J=[int((a+.6*(b-a))*30) for a,b in zip(T[:-1],T[1:])]+[int(T[-2]*30)+20,N0-1]; q=[cv2.resize(make(j),(960,540)) for j in J]; q+=[q[0]*0]*(-len(q)%3); cv2.imwrite('st.jpg',np.vstack([np.hstack(q[k:k+3]) for k in range(0,len(q),3)]))
    elif c!='plan': a,b=int(c),int(sys.argv[2]); os.makedirs('o_ph1',exist_ok=True); [cv2.imwrite(f'o_ph1/{j:04d}.png',make(j),[16,1]) if not os.path.exists(f'o_ph1/{j:04d}.png') else 0 for j in range(a*len(S)//b,(a+1)*len(S)//b)]
