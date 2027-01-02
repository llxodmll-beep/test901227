"""15 · 16쪽 영상(2026-12-31): 사용자가 준 60초 영상 위에 이름표 · 「지휘권」 표찰 · 구조대상자 지시선을 얹고, 구조버스를 주황으로, 면체를 안 쓴 대원에게 면체를 씌운다.
  uv_trk 로 만든 trk.json(버스 · 헬멧 자리)을 쓴다.  python uv_comp.py still <초…>   |   python uv_comp.py d1|d2|p16 <몇째> <갈래 수>"""
import sys,os,json,math,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1); F=np.float32; SP='/tmp/claude-0/s/181949613437/scratchpad/usr/'; os.chdir(SP); W,H=1920,1080
T=json.load(open('trk.json')); FT_={}
def FT(s,w='Bold'):
    if (s,w) not in FT_: FT_[s,w]=ImageFont.truetype(FP[w],s)
    return FT_[s,w]
FP={'Bold':os.environ.get('FB') or open('font.txt').read().strip()}
E=lambda t,a,b:(lambda x:x*x*(3-2*x))(min(1,max(0,(t-a)/(b-a))))
raw=lambda i: cv2.imread(f'fr/{min(1823,max(0,i))+1:04d}.jpg'); NEW=os.environ.get('NEW'); HEAD={}
def src(i):      # NEW=1: 이웃 공장을 다르게 칠하고(uv_town) 지휘대장 걸음을 바꾼(uv_walk) 낱장
    i=min(1823,max(0,i))
    if NEW and (i<=566 or 1619<=i<=1787): import uv_town; return uv_town.town(i)
    if NEW and 832<=i<=985: import uv_walk; I,HEAD[i]=uv_walk.comp(i); return I
    return raw(i)
def box(k,i):
    q=T[k]; r=q.get(str(i))
    if r is None and not k.startswith('bus'): j=min(q,key=lambda n:abs(int(n)-i)); r=q[j] if abs(int(j)-i)<=6 else None      # 추적 끝에서 몇 장 모자랄 때
    return r
MT=None; BDG=os.environ.get('BADGE')      # 1: 차량 로고 · 헬멧 새매(uv_badge.py)까지
def bus(I,i):
    I=bus_(I,i)
    if BDG:
        import uv_badge; I=uv_badge.badge(I,i)
        if i in HEAD: import uv_walk; h=uv_walk.where(i)[2]; x,y=HEAD[i]; uv_badge.deep(I,*[int(v) for v in (x-.11*h,y-.06*h,x+.13*h,y+.13*h)])      # 걸어오는 지휘대장 헬멧도 같은 파랑
    return I
def bus_(I,i):      # 구조버스: 빨강 → 우리 기준 주황
    for k in T:
        if not k.startswith('bus') or not box(k,i): continue
        x0,y0,x1,y1=[int(round(v)) for v in box(k,i)]; y0+=int(.17*(y1-y0)) if k=='busL' else 0; x0,y0,x1,y1=max(0,x0-3),max(0,y0-3),min(W,x1+3),min(H,y1+3)
        if x1-x0<8 or y1-y0<8: continue
        b=I[y0:y1,x0:x1]; h=cv2.cvtColor(F(b)/255,cv2.COLOR_BGR2HSV); hh,s,v=h[...,0],h[...,1],h[...,2]; d=np.where(hh>180,hh-360,hh); m=np.clip((d+38)/14,0,1)*np.clip((13-d)/5,0,1)*np.clip((s-.42)/.16,0,1)*np.clip((v-.10)/.12,0,1)
        n=h.copy(); n[...,0]=np.clip(20+d*.25,8,28); n[...,1]=np.clip(s*1.0,0,1); n[...,2]=np.clip(v*1.10+.02,0,1); n=cv2.cvtColor(n,cv2.COLOR_HSV2BGR)*255; e=np.ones(m.shape,F); q=6
        for a in range(q): w=(a+1)/(q+1); e[a]*=w; e[-1-a]*=w; e[:,a]*=w; e[:,-1-a]*=w
        m=cv2.GaussianBlur(F(m)*e,(0,0),.7)[...,None]; I[y0:y1,x0:x1]=np.clip(b*(1-m)+n*m,0,255).astype(np.uint8)
    return I
MK=[]
def face(I,i):      # 방수 대원의 면체
    q=box('kF',i)
    if not q: return I
    if not MK:
        o=cv2.resize(cv2.imread('mk/out.png'),(1024,1024)); m=np.zeros((1024,1024),np.uint8); cv2.fillPoly(m,[np.int32([(478,235),(500,190),(560,175),(660,170),(715,185),(745,240),(752,300),(735,345),(690,368),(655,400),(640,420),(612,470),(604,540),(612,610),(652,690),(668,745),(640,745),(590,680),(566,600),(568,520),(585,440),(570,400),(520,360),(490,300)])],255); m=cv2.GaussianBlur(F(m)/255,(0,0),5); MK.append((np.dstack([F(o)*m[...,None],m]),))
    r=box('kF',1350); s=(q[2]-q[0])/(r[2]-r[0]); k=s*380/1024; ox=q[0]+s*(420-r[0]); oy=q[1]+s*(225-r[1]); p=cv2.warpAffine(MK[0][0],np.float64([[k,0,ox],[0,k,oy]]),(W,H),flags=cv2.INTER_AREA)
    a=min(1,(1.))*(E(i,1290,1294) if i<1300 else 1-E(i,1388,1392)); return np.clip(I*(1-p[...,3:]*a)+p[...,:3]*a,0,255).astype(np.uint8)
def lab(d,x,y,t,c,a,sub=None,w=None,h=None):
    f=FT(42); w=w or f.getlength(t)+52; h=h or (78 if not sub else 126); A=int(255*a); d.rounded_rectangle((x-w/2,y-h/2,x+w/2,y+h/2),9,fill=(*c,int(250*a))); d.text((x,y-(1 if not sub else 23)),t,font=f,fill=(255,255,255,A),anchor='mm'); sub and d.text((x,y+31),sub,font=FT(29),fill=(226,232,242,A),anchor='mm')
def chip(d,x,y,a,k=1.):      # 「지휘권」 표찰
    f=FT(int(40*k)); w=f.getlength('지휘권')/2+24*k; h=33*k; A=int(255*a); d.rounded_rectangle((x-w,y-h,x+w,y+h),9,fill=(255,247,240,A),outline=(214,88,22,A),width=5); d.text((x,y-1),'지휘권',font=f,fill=(190,68,12,A),anchor='mm')
CX,CY,CW,CH=960,966,619,110
NV,OR=(30,52,92),(190,68,14); LB={}
def their(i,k):      # 원본 이름표의 가운데(덮을 자리): 이름표가 또렷한 장에서 본뜬 글자를 찾는다
    if not LB:
        for n,(fi,b) in {'gO':(900,(280,352,470,410)),'gB':(900,(1080,336,1256,396)),'jB':(1209,(1690,38,1876,106)),'kO':(1350,(1326,38,1552,142))}.items(): g=src(fi)[b[1]:b[3],b[0]:b[2]]; LB[n]=(cv2.cvtColor(g,cv2.COLOR_BGR2GRAY),((b[0]+b[2])/2,(b[1]+b[3])/2),fi)
        for n,(a,z) in {'gO':(850,986),'gB':(866,986),'jB':(1192,1222),'kO':(1294,1389)}.items():
            tp,c,fi=LB[n]; P={}
            for st in (1,-1):
                p=c
                for j in range(fi,z+1) if st>0 else range(fi,a-1,-1):
                    g=cv2.cvtColor(src(j),cv2.COLOR_BGR2GRAY); hh,ww=tp.shape; x0,y0=int(max(0,p[0]-ww/2-34)),int(max(0,p[1]-hh/2-22)); r=cv2.matchTemplate(g[y0:y0+hh+48,x0:x0+ww+70],tp,cv2.TM_CCOEFF_NORMED); _,m,_,l=cv2.minMaxLoc(r)
                    if m>.6: p=(x0+l[0]+ww/2,y0+l[1]+hh/2)
                    P[j]=(p,m)
            LB[n]=P
        json.dump({n:{str(j):[list(v[0]),float(v[1])] for j,v in P.items()} for n,P in LB.items()},open('lab.json','w'))
    P=LB[k]; j=min(P,key=lambda q:abs(q-i)); return P[j][0]
if os.path.exists('lab.json'): LB={n:{int(j):v for j,v in P.items()} for n,P in json.load(open('lab.json')).items()}
top=lambda k,i:(lambda q:((q[0]+q[2])/2,q[1]))(box(k,i))
def shot(I,i,cap=True):
    """원본 i 번째 낱장(0부터)에 표시를 얹는다"""
    I=face(bus(I,i),i); t=i/30
    if BDG and 1187<=i<=1290: import uv_mouth; I=uv_mouth.put(I,i,i-uv_mouth.SAY if MT is None else MT)      # 말하는 입(uv_mouth.py)
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    if 693<=i<=786:      # 자막: 창고 · 노동자 → 공장 · 작업자
        a=E(i,690,694)*(1-E(i,782,786)); lab(d,CX,CY,'공장 안에 고립된 작업자 2명',(20,22,28),a,w=CW,h=CH)
    if 850<=i<=985:
        a=E(i,850,858); x,y=their(i,'gO'); x=max(x,122); lab(d,x,y,'선착대장',NV,a,w=216); chip(d,x,y-82,a)
        a=E(i,864,872); x,y=their(i,'gB'); x,y=(HEAD[i][0],HEAD[i][1]-62) if i in HEAD else (x,y); lab(d,x,y,'지휘대장',OR,a,w=216)
    if 988<=i<=1052: a=E(i,988,996)*(1-E(i,1044,1052)); x,y=top('hO1',i); lab(d,x,y-52,'선착대장',NV,a); chip(d,x+196,y-52,a); x,y=top('hB1',i); lab(d,x,y-52,'지휘대장',OR,a)
    if 1082<=i<=1183:
        a=E(i,1082,1090); x,y=top('hO2',i); lab(d,max(x,200),max(y-52,48),'선착대장',NV,a); chip(d,max(x,200)+196,max(y-52,48),a)
        q=box('hB2',i) if i<=1122 else None
        if q is None and i>=1158: z=box('hO2',i); r=box('hO2',1120); b=box('hB2',1120); s=(z[2]-z[0])/(r[2]-r[0]); q=[z[0]+s*(b[0]-r[0]),z[1]+s*(b[1]-r[1]),z[0]+s*(b[2]-r[0]),0]
        if q: x=(q[0]+q[2])/2; x<1900 and lab(d,x,max(q[1]-52,48),'지휘대장',OR,a)
    if 1184<=i<=1293:      # 이양: 표찰이 넘어간다
        z=box('hB3',i); g=their(min(max(i,1200),1216),'jB'); r=box('hB3',min(max(i,1200),1216)); s=(z[2]-z[0])/(r[2]-r[0]); lx,ly=z[2]+s*(g[0]-r[2]),g[1]; lx=min(lx,W-116); ly=max(ly,48); ly=ly if i<=1222 else ly+(74-ly)*E(i,1222,1236); lab(d,lx,ly,'지휘대장',OR,1,w=236,h=84)
        o=box('hO3',i) or box('hO3',1218); ox=(o[2]+128 if o else 460); ao=1-E(i,1208,1216); ao>0 and lab(d,max(ox,130),150,'선착대장',NV,ao)
        k=E(i,1192,1216); a0=np.array((max(ox,130),66.)); b0=np.array((lx,ly+84)); c=a0+(b0-a0)*np.array((k,k**6))-np.array((0,14*math.sin(math.pi*k))); u=(i-1216)/30; chip(d,*c,1,1+.55*math.sin(math.pi*k)+(.22*math.exp(-u*5)*math.cos(u*16) if u>0 else 0))
    if 1294<=i<=1391: a=E(i,1294,1302); x,y=their(i,'kO'); lab(d,x,y,'단위지휘관',NV,a,'선착대장이 맡음',w=272)
    if 1392<=i<=1511: a=E(i,1392,1400); x,y=top('hL',i); lab(d,x-80,max(y-54,132),'지휘대장',OR,a); chip(d,x-80,max(y-54,132)-80,a)
    if 1518<=i<=1613: a=E(i,1518,1526); x,y=top('hM',i); lab(d,x,y-54,'지휘대장',OR,a); chip(d,x,y-136,a)
    m=np.asarray(im,F); a=m[...,3:]/255; return np.clip(I*(1-a)+m[...,2::-1]*a,0,255).astype(np.uint8)
SL0,SL1,NS=629,639,84      # 고립 작업자 장면을 느리게(이름표를 읽을 틈)
def flow(a,b,k):
    if k<=0: return a
    g=[cv2.cvtColor(q,cv2.COLOR_BGR2GRAY) for q in (a,b)]; D=cv2.DISOpticalFlow_create(1); f=D.calc(*g,None); r=D.calc(g[1],g[0],None); y,x=np.mgrid[0:H,0:W].astype(F); A=cv2.remap(a,x-k*f[...,0],y-k*f[...,1],1,borderMode=cv2.BORDER_REPLICATE); B=cv2.remap(b,x-(1-k)*r[...,0],y-(1-k)*r[...,1],1,borderMode=cv2.BORDER_REPLICATE); return cv2.addWeighted(A,1-k,B,k,0)
import types
os.path.exists('../snap6c/op_fx.py') and sys.path.insert(0,os.path.abspath('../snap6c'))
def call(I,t):
    import op_fx as X; sv=os.getcwd(); L=[((1092,560),(1500,440),'고립된 작업자 2명',(178,62,12),.05,2.9),((960,985),(1500,800),'불로 막힌 통로',(40,58,92),.45,2.9)]; return np.clip(X.callout(F(I),L,t),0,255).astype(np.uint8)
DROP=set(range(1183,1187))|set(range(1512,1518))|set(range(1614,1619))
def seq(n):
    if n=='d1': return [('s',i) for i in range(0,SL0)]+[('z',j) for j in range(NS)]+[('s',i) for i in range(SL1,780)]+[('s',i) for i in range(778,727,-1)]
    if n=='d2':      # 2027-01-03: 207~402장(지휘권을 넘기기 전 두 장면)은 얼룩 연기로 덮던 전환과 옛 헬멧이 남은 낱장을 빼고, 깨끗한 구간만 조금 느리게 늘려 바로 잇는다(길이는 그대로라 소리와 맞는다)
        L=[('s',i) for i in range(780,1788) if i not in DROP]; L[207:290]=[('r',989+62*j/82) for j in range(83)]; L[290:403]=[('r',1089+93*j/112) for j in range(113)]; return L
    return [('p',i/2) for i in range(330*2,392*2)]+[('q',i) for i in range(1221,1290)]+[('q',i) for i in range(1288,1222,-1)]
CP=[]
HD={319:318,320:318,321:323,322:323,418:417,419:417,420:422,421:422,127:126,128:126,129:131,130:131,223:222,224:222,225:227,226:227,568:567,569:567,570:572,571:572,985:984,986:984,987:988,1291:1290,1292:1290,1293:1295,1294:1295}      # 겹쳐 바뀌던 장 → 깨끗한 이웃 장(바로 넘어가게)
SHK={391:-1.5,392:.8,393:2.4,394:-3.8,395:.7,396:6.1,397:-4.4,398:-.4,399:6.9,400:-1.5,401:-.2,402:4.3,403:1.1,404:1.,405:.6,406:.3}      # 지휘차가 설 때 화면이 위아래로 튀던 만큼(잰 값)
def rush(I,i):      # 공장 문으로 다가가는 장면의 이음: 문을 향한 빠른 움직임 흐림으로 잇는다
    s=max(0,1-abs(i-569.5)/4.5)*.075
    if s<=0: return I
    o=np.zeros_like(I,F)
    for q in np.linspace(-s,s,13): z=1+q; o+=cv2.warpAffine(I,np.float32([[z,0,960*(1-z)],[0,z,560*(1-z)]]),(W,H),flags=1,borderMode=cv2.BORDER_REFLECT_101)
    return np.uint8(o/13)
def make(x):
    k,i=x
    if k=='r': a=int(i); q=i-a; A=make(('s',a)); return A if q<.02 else flow(A,make(('s',a+1)),q)
    if k=='s':
        i=HD.get(i,i)
        j=i; I=shot(src(i),i)
        if x[1] in SHK: I=cv2.warpAffine(I,np.float32([[1,0,0],[0,1,-SHK[x[1]]]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
        return rush(I,x[1])
    if k=='z': q=SL0+(SL1-SL0)*i/NS; a=int(q); return call(flow(src(a),src(a+1),q-a),i/30+.0)
    if k=='p': a=int(i); I=flow(bus(src(a),a),bus(src(a+1),a+1),i-a) if i>a else bus(src(a),a); u=E(i,386,392); return I if u<=0 else cv2.addWeighted(I,1-u,make(('q',1221)),u,0)
    I=src(i)      # 16쪽: 자막 자리를 자막이 사라진 뒤의 장으로 메운다
    if i>=1226:
        if not CP: CP.append(src(1290))
        x0,y0,x1,y1=600,880,1300,1050; r=box('hB3',1290); z=box('hB3',i); s=(z[2]-z[0])/(r[2]-r[0]); p=cv2.warpAffine(CP[0],np.float64([[s,0,z[0]-s*r[0]],[0,s,z[1]-s*r[1]]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); m=np.zeros((H,W),F); m[y0:y1,x0:x1]=1; m=cv2.GaussianBlur(m,(0,0),14)[...,None]*E(i,1225,1229); I=(I*(1-m)+p*m).astype(np.uint8)
    return shot(I,i)
if __name__=='__main__':
    if sys.argv[1]=='still':
        R=[]
        for a in sys.argv[2:]:
            R.append(make(('z',int(a[1:]))) if a[0]=='z' else make((a[0],int(a[1:]))) if a[0] in 'pq' else make(('s',int(round(float(a)*30)))))
        q=[cv2.resize(r,(960,540),interpolation=cv2.INTER_AREA) for r in R]
        while len(q)%2: q.append(q[0]*0)
        cv2.imwrite(os.environ.get('OUT','st.jpg'),np.vstack([np.hstack(q[i:i+2]) for i in range(0,len(q),2)]),[1,90])
    else:
        n,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); S=seq(n); os.makedirs('o_'+n,exist_ok=True)
        for j in range(a*len(S)//b,(a+1)*len(S)//b): cv2.imwrite(f'o_{n}/{j:04d}.jpg',make(S[j]),[1,97]) if not os.path.exists(f'o_{n}/{j:04d}.jpg') else 0
        print(n,len(S),'끝',a)
