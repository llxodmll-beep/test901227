# 차량과 반사광을 뺀 바탕(plate) + 차량별 조각(sprite) 만들기
import cv2,numpy as np,sys
cfg=dict(
A=dict(ts=.55,rd=[(0,840),(1000,530),(1330,430),(1500,300),(1920,520),(1470,1085),(0,1085)],vp=(2080,250),yl=[(40,1080),(540,870),(990,690),(1360,555),(1615,457)],wl=[(870,1085),(1390,735),(1810,470)],
  w=dict(bus=[(775,975,34,44),(978,888,22,34),(1033,775,9,20)],res=[(1207,752,20,34),(1310,712,17,30),(1337,624,8,23)],pump=[(1569,503,7,15),(1488,605,14,24),(1550,572,13,22)],van=[(1704,482,9,14),(1745,460,7,14)]),
  z=dict(bus=[(500,800),(620,690),(900,660),(1050,740),(1120,820),(1110,1000),(1000,1085),(470,1085),(480,900)],
         res=[(1020,640),(1040,560),(1320,560),(1370,620),(1400,700),(1340,780),(1240,900),(1030,900),(1020,790)],
         pump=[(1345,520),(1400,450),(1560,440),(1600,490),(1625,560),(1590,620),(1500,740),(1350,740)],
         van=[(1595,430),(1640,360),(1730,380),(1775,430),(1800,470),(1730,560),(1610,620)])),
B=dict(ts=.8,rd=[(0,828),(860,482),(1920,150),(1920,1085),(0,1085)],vp=(3662,-650),yl=[(720,1085),(1150,830),(1500,625),(1920,378)],wl=[(1200,1065),(1540,790),(1680,670),(1865,515)],
  w=dict(van=[(577,945,40,62),(810,840,30,56)],pump=[(1106,657,22,38),(1230,602,18,34)],res=[(1450,494,18,28),(1545,460,14,26)],bus=[(1740,378,12,22),(1834,345,12,22)]),
  z=dict(van=[(180,1085),(230,800),(330,640),(430,520),(620,490),(850,530),(900,700),(910,880),(760,1085)],
         pump=[(880,500),(960,420),(1200,350),(1300,400),(1310,600),(1300,700),(1130,830),(880,880),(870,650)],
         res=[(1290,360),(1420,300),(1560,250),(1600,300),(1595,460),(1520,560),(1470,650),(1300,690)],
         bus=[(1585,230),(1750,180),(1885,200),(1885,330),(1850,400),(1760,470),(1590,540)])),
C=dict(rd=[(0,560),(925,508),(1088,492),(1090,418),(1920,418),(1920,1085),(0,1085)],st=[([(0,742),(840,593),(1987,392)],40)],vp=(1987,377),yl=[(1335,1085),(1650,690),(1920,440)],wl=None,
  w=dict(van=[(1190,740,34,74),(1362,692,24,66),(868,790,46,26)],pump=[(1527,532,15,34),(1584,515,12,30),(1420,540,16,10)],res=[(1690,486,10,18),(1727,474,8,17)],bus=[(1822,460,8,14),(1863,448,7,14)]),
  z=dict(van=[(760,1085),(790,800),(800,620),(890,500),(1000,400),(1012,362),(1095,352),(1150,285),(1205,280),(1350,340),(1410,420),(1420,650),(1480,720),(1420,950),(1370,1085)],
         pump=[(1375,390),(1430,330),(1600,325),(1615,540),(1600,640),(1580,780),(1460,790),(1385,600)],
         res=[(1612,370),(1720,340),(1745,360),(1748,500),(1720,600),(1640,640),(1612,500)],
         bus=[(1742,360),(1810,345),(1890,360),(1890,470),(1860,540),(1770,600),(1745,480)])),
D=dict(ts=.6,rd=[(0,1012),(500,858),(960,722),(1920,398),(1920,1085),(0,1085)],vp=(3278,-42),yl=[(740,1085),(1130,908),(1920,560)],wl=[(1190,1030),(1540,865),(1700,785),(1915,660)],
  w=dict(van=[(635,992,24,36),(808,932,20,34)],pump=[(1089,830,15,28),(1210,785,14,26)],res=[(1441,692,13,24),(1535,655,12,22)],bus=[(1748,565,10,22),(1847,523,10,22)]),
  z=dict(van=[(330,1085),(420,950),(500,830),(590,710),(850,730),(880,800),(880,960),(820,1085)],
         pump=[(915,760),(970,660),(1190,605),(1270,640),(1275,800),(1240,900),(1100,960),(910,1000)],
         res=[(1300,620),(1370,540),(1560,490),(1600,520),(1590,680),(1540,740),(1430,800),(1310,810)],
         bus=[(1600,460),(1700,390),(1880,380),(1900,430),(1895,540),(1830,590),(1760,660),(1610,680)])))
def poly(p,b=0):
    m=np.zeros((1080,1920),np.uint8); cv2.fillPoly(m,[np.array(p,np.int32)],255)
    return cv2.GaussianBlur(m,(0,0),b) if b else m
def near(p,d):
    m=np.zeros((1080,1920),np.uint8); cv2.polylines(m,[np.array(p,np.int32)],False,255,d); return m>0
def body(k,n,c):
    m=cv2.imread(f'm_{k}_{n}.png',0)
    if (k,n)==('B','res'): m=np.maximum(m,poly([(1494,302),(1494,284),(1504,273),(1540,263),(1572,260),(1588,266),(1588,284),(1589,318),(1583,324),(1575,322),(1573,300),(1566,288),(1552,296),(1556,318),(1505,322),(1505,306)]))
    for x,y,a,b in c['w'][n]: cv2.ellipse(m,(x,y),(a,b),0,0,360,255,-1)
    if k=='C' and n=='van': m[:353,:1090]=0; m[:335,:1135]=0
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(13,13)))
    return cv2.dilate(m,cv2.getStructuringElement(2,(3,3)))
def march(img,ok,vp,todo):
    ys,xs=np.nonzero(todo); d=np.stack([vp[0]-xs,vp[1]-ys],1).astype(np.float32); d/=np.linalg.norm(d,axis=1)[:,None]
    out=[];W=[]
    for s in(1,-1):
        col=np.zeros((len(xs),3),np.float32); dist=np.full(len(xs),1e9,np.float32); left=np.ones(len(xs),bool)
        for t in range(6,1500,6):
            X=np.round(xs+d[:,0]*t*s).astype(int); Y=np.round(ys+d[:,1]*t*s).astype(int)
            g=left&(X>=0)&(X<1920)&(Y>=0)&(Y<1080); q=np.nonzero(g)[0]; h=q[ok[Y[q],X[q]]]
            col[h]=img[Y[h],X[h]]; dist[h]=t; left[h]=False
            if not left.any(): break
        out.append(col); W.append(1/dist**1.3)
    w=(W[0]+W[1])[:,None]; r=img.copy(); r[ys,xs]=(out[0]*W[0][:,None]+out[1]*W[1][:,None])/w; return r
def main(k):
    c=cfg[k]; img=cv2.imread(f'{k}.png').astype(np.float32); hsv=cv2.cvtColor(img.astype(np.uint8),cv2.COLOR_BGR2HSV)
    B={n:body(k,n,c) for n in c['z']}; allb=np.max(list(B.values()),0)>0
    keep=near(c['yl'],80 if k=='C' else 22)&(hsv[...,0]>16)&(hsv[...,0]<32)&(hsv[...,1]>120)&(hsv[...,2]>130)&~allb
    if c['wl']: keep|=near(c['wl'],60)&(hsv[...,1]<70)&(hsv[...,2]>120)&~allb
    keep=cv2.dilate(keep.astype(np.uint8),np.ones((5,5)))>0; keep&=~allb
    Z={n:poly(p) for n,p in c['z'].items()}; todo=((np.max(list(Z.values()),0)>0)|allb)&~keep
    if k=='C': todo|=poly([(1070,226),(1090,226),(1125,335),(1105,340)])>0
    KP=poly([(880,300),(1000,300),(988,400),(958,424),(930,482),(916,512),(880,512)])>0
    if k=='C': todo&=~KP
    if k=='A':
        kill=(poly([(1312,700),(1354,700),(1354,775),(1312,775)])>0)|(poly([(925,680),(965,680),(965,700),(925,700)])>0); keep&=~kill; todo|=kill
    if k in 'AB':   # 노란 차선: 원본에서 자리 · 굵기를 재서 한 줄로 다시 긋는다
        Yw=near(c['yl'],90)&(hsv[...,0]>14)&(hsv[...,0]<32)&(hsv[...,1]>130)&(hsv[...,2]>140)&~cv2.dilate(allb.astype(np.uint8),np.ones((9,9))).astype(bool); px=np.array(c['yl'],float); ys=np.arange(1080)[:,None]
        L0=np.interp(np.arange(1920),px[:,0],px[:,1]); Yw&=(np.abs(ys-L0)<32)&(np.arange(1920)[None]>=px[0,0])&(np.arange(1920)[None]<=px[-1,0]); xs=[x for x in range(int(px[0,0]),int(px[-1,0])) if 4<=Yw[:,x].sum()<=34]
        cy=np.array([np.median(np.nonzero(Yw[:,x])[0]) for x in xs]); th=np.array([Yw[:,x].sum() for x in xs]); xs=np.array(xs,float); g=np.ones(len(xs),bool)
        for _ in range(6): P3=np.polyfit(xs[g]/1000,cy[g],3); e=np.abs(np.polyval(P3,xs/1000)-cy); g=e<max(2.5,2.2*np.median(e))
        T1=np.polyfit(cy[g],th[g],1); print(k,'차선',len(xs),g.sum(),round(e[g].max(),1)); YL=(P3,T1,float(px[0,0]),float(px[-1,0]))
        lane=np.abs(ys-np.polyval(P3,np.arange(1920)/1000))<26; lane&=(np.arange(1920)[None]>=px[0,0]-4)&(np.arange(1920)[None]<=px[-1,0]+2); keep&=~(lane&(hsv[...,1]>110)); todo|=lane&(hsv[...,0]>10)&(hsv[...,0]<34)&(hsv[...,1]>90)&(hsv[...,2]>95)
        todo=cv2.dilate(todo.astype(np.uint8),np.ones((5,5))).astype(bool)&~keep
    ok=~cv2.dilate((todo|keep).astype(np.uint8),np.ones((9,9))).astype(bool)
    soft=cv2.bilateralFilter(img,0,30,4); f=march(soft,ok,c['vp'],todo)
    if k=='C':   # 도로 위쪽(하늘 · 산 · 창고 벽)은 가로로 잇는다
        up=todo.copy(); up[415:]=False; h=march(soft,ok,(99999,300),up); f[up]=h[up]
        L=np.arange(1920)[None].repeat(1080,0); r2=up&(L>1088); o2=ok.copy(); o2[:,:1092]=False; h=march(soft,o2,(99999,300),r2); f[r2]=h[r2]
        wl=todo&(L<=1088)&(L>880); wl[:290]=False; wl[510:]=False; o3=ok.copy(); o3[:,985:]=False; h=march(soft,o3,(99999,400),wl); f[wl]=h[wl]; vv=np.sin(np.arange(1920)*.9)[None,:,None]*3; f[wl]+=np.broadcast_to(vv,f.shape)[wl]; f[290:510,1080:1089]*=.6
    rng=np.random.default_rng(3); n2=cv2.GaussianBlur(rng.normal(0,1,(1080,1920)).astype(np.float32),(0,0),40,sigmaY=14)*600
    # 도로 면: C 장면의 깨끗한 젖은 도로 결을 옮겨 심는다
    C=cv2.imread('C.png').astype(np.float32); X,Y=np.meshgrid(np.arange(1920,dtype=np.float32),np.arange(1080,dtype=np.float32))
    okr=ok&(poly(c['rd'])>0)&(hsv[...,2]<105); med=np.median(img[okr],0)
    if k=='C':
        tx=np.abs((X-770)%1040-520)+235; ty=778+(Y-430)*298/650; T=cv2.remap(C,tx.astype(np.float32),ty.astype(np.float32),3)
        g=np.clip((Y-430)/300,0,1)[...,None]; road=T*(.75+.25*g)
    else:
        q=c['ts']; tx=np.abs((X/q+Y/q*.37)%170-85)+505; ty=np.abs((Y/q)%230-115)+905
        T=cv2.remap(C,tx.astype(np.float32),ty.astype(np.float32),3); T=cv2.GaussianBlur(T,(0,0),.7)
        det=T-cv2.GaussianBlur(T,(0,0),14); det=det*.55+det.mean(2,keepdims=True)*.45
        v=okr.astype(np.float32); num=cv2.GaussianBlur(img*v[...,None],(0,0),110); den=cv2.GaussianBlur(v,(0,0),110)[...,None]
        base=(num+med*.02)/(den+.02); road=base*.97+det*1.15+(n2*.12)[...,None]
    on=cv2.GaussianBlur((poly(c['rd'])).astype(np.float32)/255,(0,0),2)[...,None]; road=f*(1-on)+road*on
    for q,d in c.get('st',[]):
        st=cv2.GaussianBlur(near(q,d).astype(np.float32),(0,0),2)[...,None]; road=road*(1-st)+f*st
    if k=='C':
        q=cv2.GaussianBlur(road,(0,0),14,sigmaY=1.2); w=np.zeros((1080,1920,1),np.float32); w[335:425,1089:]=1; w[425:512,935:1089]=1; road=road*(1-w)+q*w
    p=np.where(todo[...,None],road,img)
    if k in 'AB':
        core=cv2.morphologyEx(todo.astype(np.uint8),cv2.MORPH_OPEN,np.ones((41,41),np.uint8)); wd=cv2.GaussianBlur(cv2.dilate(core,cv2.getStructuringElement(2,(61,61))).astype(np.float32),(0,0),17)
        wd=wd*(~cv2.dilate((keep|allb&~todo).astype(np.uint8),np.ones((7,7))).astype(bool))*(poly(c['rd'],3).astype(np.float32)/255); wd=cv2.GaussianBlur(wd.astype(np.float32),(0,0),1.5)[...,None]; p=np.where(todo[...,None],road,img*(1-wd)+road*wd)
    if k=='B':   # 차에 가려졌던 보도 · 담장: 길 방향으로 번지게 해 톱니 자국을 없앤다
        ang=np.deg2rad(-18.5); K=np.zeros((91,91),np.float32); cv2.line(K,(int(45-44*np.cos(ang)),int(45-44*np.sin(ang))),(int(45+44*np.cos(ang)),int(45+44*np.sin(ang))),1.,1,cv2.LINE_AA); K/=K.sum()
        up=(todo&~(poly(c['rd'])>0)).astype(np.float32); q=cv2.filter2D(p,-1,K); up=cv2.GaussianBlur(cv2.erode(up,np.ones((3,3))),(0,0),1.5)[...,None]; p=p*(1-up)+q*up
        # 길가 은색 승용차: 원본 그대로 되살리고, 경광등에 가린 뒷바퀴 오른쪽만 왼쪽을 뒤집어 채운다
        f=lambda q:[(200+x/2.5,470+(y-685)/2.5) for x,y in q]; car=img.copy(); xm=451
        for d in range(0,17): car[575:624,xm+d]=img[575:624,xm-d]
        car[572:606,464:476]=img[566:567,462:463].mean((0,1))*np.linspace(1.,.55,34)[:,None,None]
        a=np.maximum(poly(f([(100,1030),(120,985),(215,928),(300,853),(400,829),(540,829),(620,862),(665,888),(684,945),(686,990),(668,1010),(655,1050),(628,1062),(600,1058),(578,1046),(415,1086),(400,1117),(370,1131),(338,1112),(185,1113),(130,1102),(100,1075)])),0).astype(np.float32)/255; a=cv2.GaussianBlur(a,(0,0),.9)[...,None]
        sh=cv2.GaussianBlur(poly([(250,628),(350,640),(470,612),(470,626),(360,654),(255,645)]).astype(np.float32)/255,(0,0),5)[...,None]; p=p*(1-.6*sh); p=p*(1-a)+car*a
        pl=poly(f([(0,840),(330,770),(420,780),(440,830),(300,860),(200,935),(110,990),(100,1035),(0,1030)])).astype(np.float32)/255; pl=cv2.GaussianBlur(pl,(0,0),1.5)[...,None]*(1-a); p=p*(1-pl)+img*pl
        bx=poly(f([(485,740),(662,735),(664,870),(610,860),(540,828),(485,828)])).astype(np.float32)/255; bx=cv2.GaussianBlur(bx,(0,0),1.)[...,None]*(1-a); p=p*(1-bx)+img*bx
    if k=='C':   # 도로 이음매를 넓게 푼다
        wd=cv2.GaussianBlur(cv2.dilate(todo.astype(np.uint8),np.ones((1,121),np.uint8)).astype(np.float32),(0,0),38,sigmaY=6); wd*=np.clip((np.arange(1080)-545)/70,0,1)[:,None]*~keep*(poly(c['rd'])>0); wd=wd[...,None]; p=np.where(todo[...,None],road,img*(1-wd)+road*wd)
    yy=np.zeros((1080,1920),np.uint8); cv2.polylines(yy,[np.array(c['yl'],np.int32)],False,255,dict(A=10,B=14,C=26,D=11)[k],cv2.LINE_AA)
    if k in 'AB':
        P3,T1,xa,xb=YL; xx=np.arange(1920); c0=np.polyval(P3,xx/1000); h2=np.clip(np.polyval(T1,c0),4,30)/2; ym=np.clip(h2-np.abs(np.arange(1080)[:,None]-c0)+.5,0,1)*((xx>=xa)&(xx<=xb)); ym=cv2.GaussianBlur(ym.astype(np.float32),(0,0),.7)[...,None]
        col=np.median(img[Yw],0); nn=1+(cv2.GaussianBlur(rng.normal(0,1,(1080,1920)).astype(np.float32),(0,0),1.2)*.16)[...,None]; LINE=(ym,col*.94*nn)
    sm=cv2.GaussianBlur(p,(0,0),1); e=cv2.GaussianBlur(cv2.morphologyEx(todo.astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((5,5))).astype(np.float32),(0,0),2)[...,None]; p=p*(1-e)+sm*e
    if k in 'AB': p=p*(1-LINE[0])+LINE[1]*LINE[0]
    if k=='C':   # 가려졌던 창고 오른쪽 끝: 문 옆 벽 · 화단을 옮겨 심는다
        src=img[300:520,742:880].copy(); st=cv2.resize(img[356:436,766:802],(36,142)); src[:142]=np.concatenate([st,st[:,::-1]]*2,1)[:,:138]; st=img[442:520,846:864]; src[142:220,112:]=np.concatenate([st[:,::-1],st],1)[:,:26]
        dst=p[293:513,948:1086]; t=todo[293:513,948:1086].astype(np.float32); w=cv2.GaussianBlur(t,(0,0),1.5)[...,None]; g=np.linspace(.92,.78,138)[None,:,None]; dst[:]=dst*(1-w)+src*g*w
        p[384:482,994:1005]=cv2.GaussianBlur(np.repeat(img[376:377,994:1005],98,0),(3,3),0)*.95   # 가로등 기둥
        yy2=np.arange(1080)[:,None]; m=(todo&(yy2>326)&(yy2<436)&(np.arange(1920)[None]>1086)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),2)[...,None]   # 먼 산 아래 = 어둑한 공단
        G=np.array([70,40,30],np.float32)*(1-np.clip((yy2-326)/110,0,1)[...,None]*.45)*np.ones((1080,1920,1),np.float32); lt=np.zeros((1080,1920),np.float32); rg=np.random.default_rng(5)
        for q in range(46): cv2.circle(lt,(int(rg.uniform(1100,1910)),int(rg.uniform(352,408))),int(rg.integers(1,4)),float(rg.uniform(.4,1)),-1)
        G+=cv2.GaussianBlur(lt,(0,0),1.8)[...,None]*np.array([70,130,200],np.float32); p=p*(1-m)+G*m
    cv2.imwrite(f'p_{k}.png',np.clip(p,0,255)); prio=np.zeros((1080,1920),bool)
    for n in c['z']:
        if k=='B': Z[n]&=poly([(0,835),(860,485),(1500,300),(1920,170),(1920,1085),(0,1085)])
        if k=='C': Z[n][:545 if n=='van' else 420]=0
        if k=='A' and n in('res','pump'): Z[n]&=~poly([(1310,715),(1370,715),(1370,785),(1310,785)])
        a=cv2.GaussianBlur(B[n].astype(np.float32)/255,(0,0),.9); z=cv2.GaussianBlur(cv2.erode(Z[n],np.ones((15,15)),borderValue=255).astype(np.float32)/255,(0,0),9)
        oth=np.zeros_like(allb)
        for q in B:
            if q!=n: oth|=cv2.dilate(B[q],np.ones((5,5)))>0
        z*=(~oth)*(~keep)*(1 if k=='C' else ~near(c['yl'],20)); z*=np.clip((1079-np.arange(1080))/150,0,1)[:,None]**.8 if k!='A' else 1; diff=(img-p)*z[...,None]
        np.savez_compressed(f's_{k}_{n}.npz',a=a.astype(np.float16),c=img.astype(np.uint8),d=diff.astype(np.float16))
main(sys.argv[1])
