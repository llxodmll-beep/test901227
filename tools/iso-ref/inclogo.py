"""차량 그림 앞문에 인천소방 로고를 넣은 판을 만든다(2027-01-01 사용자 지시 「차량 전부 적용」).
기준은 「실기평가표 해설 (지휘대장)」과 같다: 로고 = media/ref-logo/incheon-119.png 원본 그대로, 보이는 앞문에 하나,
그 자리의 바둑 띠만 비우고 흰 띠는 둔다. 문에 띠가 없는 차는 빈 자리에 얹는다. 헬기 · 보트 · 오토바이 · 사륜차는 넣지 않는다. 구급차는 amb_inc.py 가 만든다(2027-01-02 사용자 요청).
만드는 것(원본은 그대로 둔다): obj-<key>-i.webp(전체) · objz-<key>-i.webp(칸용, crop.py 와 같은 자르기) · s-v-…-i.webp(펌프차 · 물탱크차 · 01 표지).
쓰기: python3 tools/iso-ref/inclogo.py [key …]  → gen.py 가 -i 판이 있으면 그것을 쓴다(apply).
자리 숫자(SPEC)는 그림을 확대해 눈으로 잡은 것이다. 실제 인천 차량의 로고 위치 · 크기와는 대조하지 못했다."""
import sys, os, re, cv2, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); ISO=os.path.join(HERE,"..","..","taestep","media","iso")+"/"; F=np.float32
def _inc():
    I=cv2.imread(os.path.join(ISO,"..","ref-logo","incheon-119.png"),-1); nw=(I[...,:3].astype(int).min(2)<225)&(I[...,3]>0); ys,xs=np.where(nw)      # 흰 바탕을 떼고 둥근 로고만
    cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2; r=max(xs.max()-xs.min(),ys.max()-ys.min())/2+1; Y,X=np.mgrid[:I.shape[0],:I.shape[1]]; a=np.clip(r-np.hypot(X-cx,Y-cy)+.5,0,1)*255
    return np.dstack([I[...,:3],a.astype(np.uint8)])[int(cy-r-2):int(cy+r+3),int(cx-r-2):int(cx+r+3)].astype(F)
INC=_inc()
def chk(I):
    h=cv2.cvtColor(I,cv2.COLOR_BGR2HSV).astype(int); H,S,V=h[...,0]*2,h[...,1],h[...,2]
    yel=(H>=42)&(H<=70)&(S>120)&(V>150); red=((H<=13)|(H>=345))&(S>150)&(V>110)
    return yel,red
def wipe(I,x0,x1,ya,yb,dark=70,grow=2,only=None,env=45,band=None):
    O=F(I); yel,red=chk(I); m=(yel|red) if only is None else (yel if only=='y' else red)
    tops,bots=[],[]
    for x in range(x0,x1+1):
        ys=np.where(m[ya:yb,x])[0]
        if len(ys)>3: tops.append(ya+ys.min()); bots.append(ya+ys.max())
        else: tops.append(np.nan); bots.append(np.nan)
    xs=np.arange(x0,x1+1); t=np.array(tops); b=np.array(bots); ok=~np.isnan(t)
    if band is not None: a0,b0,a1,b1=band; kq=(xs-x0)/max(1,x1-x0); t=a0+(a1-a0)*kq; b=b0+(b1-b0)*kq; ok=np.ones(len(xs),bool); env=1
    if ok.sum()<5: print('  띠를 못 찾음'); return I,None
    t[~ok]=np.interp(xs[~ok],xs[ok],t[ok]); b[~ok]=np.interp(xs[~ok],xs[ok],b[ok]); ok[:]=True
    kk=np.ones((1,env|1),np.uint8); lin=np.polyfit(xs,(t+b)/2,1); base=np.polyval(lin,xs)   # 기울기를 빼고 칸 폭만큼 넓혀 띠의 위 · 아래 끝을 잡는다
    t=base+cv2.erode((t-base).reshape(1,-1).astype(np.float32),kk)[0]; b=base+cv2.dilate((b-base).reshape(1,-1).astype(np.float32),kk)[0]
    pt=np.polyfit(xs,t,1); pb=np.polyfit(xs,b,1)
    r=np.abs(t-np.polyval(pt,xs)); ok2=ok&(r<8)&(np.abs(b-np.polyval(pb,xs))<8)
    if ok2.sum()>5: pt=np.polyfit(xs[ok2],t[ok2],1); pb=np.polyfit(xs[ok2],b[ok2],1)
    P=O.copy(); M=np.zeros(I.shape[:2],F); V=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY)
    ups,dns,sp=[],[],[]
    for x in xs:
        a=int(round(np.polyval(pt,x)))-grow; bb=int(round(np.polyval(pb,x)))+grow; n=max(2,(bb-a)//7)
        ups.append(np.median(O[a-n-1:a-1,x],0)); dns.append(np.median(O[bb+2:bb+n+2,x],0)); sp.append((a,bb))
    ups,dns=F(ups),F(dns); lum=lambda c:c@F([.1,.5,.4]); lu,ld=lum(ups),lum(dns); ref=np.percentile(np.r_[lu,ld],80)
    gu=(lu>.75*ref)&(lu<1.35*ref); gd=(ld>.75*ref)&(ld<1.35*ref); md=np.median(np.r_[ups[gu],dns[gd]],0)
    for j in range(len(xs)): ups[j],dns[j]=(ups[j] if gu[j] else dns[j] if gd[j] else md),(dns[j] if gd[j] else ups[j] if gu[j] else md)
    w=max(5,len(xs)//4)|1; sm=lambda m_:cv2.blur(cv2.medianBlur(m_.reshape(-1,1,3),5),(1,w),borderType=cv2.BORDER_REPLICATE).reshape(-1,3)
    ups,dns=sm(ups),sm(dns)
    for j,x in enumerate(xs):
        a,bb=sp[j]; tt=np.linspace(0,1,bb-a+1)[:,None]; P[a:bb+1,x]=ups[j]*(1-tt)+dns[j]*tt; M[a:bb+1,x]=1
    M[V<dark]=0; M=cv2.GaussianBlur(M,(0,0),.7)[...,None]
    g=np.random.default_rng(1).normal(0,1.2,I.shape[:2]).astype(F)[...,None]
    I=np.uint8(np.clip(O*(1-M)+(P+g)*M,0,255)); return I,(pt,pb)
def logo(I,c,u,v,lit=.93,blur=.45):
    S=4; h,w=INC.shape[:2]; c,u,v=map(np.float64,(c,u,v)); r=int(max(np.abs(u).sum(),np.abs(v).sum()))+4; X0,Y0=int(c[0])-r,int(c[1])-r; n=2*r
    o=(c-u/2-v/2-(X0,Y0))*S; A=np.float64([[u[0]/w*S,v[0]/h*S,o[0]],[u[1]/w*S,v[1]/h*S,o[1]]]); al=INC[...,3:]/255
    L=cv2.warpAffine(cv2.GaussianBlur(np.dstack([INC[...,:3]*al,al]),(0,0),max(.1,w/np.hypot(*u)/S/2.2)),A,(n*S,n*S),flags=cv2.INTER_LINEAR); L=cv2.GaussianBlur(cv2.resize(L,(n,n),interpolation=cv2.INTER_AREA),(0,0),blur)
    B=F(I[Y0:Y0+n,X0:X0+n]); sh=cv2.GaussianBlur(B.mean(2),(0,0),r/3); sh=np.clip(sh/sh[r,r],.8,1.15)[...,None]; I[Y0:Y0+n,X0:X0+n]=np.uint8(np.clip(B*(1-L[...,3:])+L[...,:3]*lit*sh,0,255)); return I
def do(I,x0,x1,ya,yb,cx,o=None):
    o=o or {}
    if o.get('inp'):
        a,b_,c_,d=o['inp']; h=cv2.cvtColor(I,cv2.COLOR_BGR2HSV); m=np.zeros(I.shape[:2],np.uint8); hh=h[b_:d,a:c_]; m[b_:d,a:c_]=((hh[...,0]>=8)&(hh[...,0]<=34)&(hh[...,1]>60))*255; m=cv2.dilate(m,np.ones((5,5),np.uint8)); I=cv2.inpaint(I,m,4,cv2.INPAINT_TELEA)
    I2,fit=wipe(I,x0,x1,ya,yb,dark=o.get('dark',70),only=o.get('only'),env=o.get('env',45),grow=o.get('grow',2),band=o.get('band')) if not o.get('nowipe') else (I.copy(),None)
    if fit: pt,pb=fit; cy=(np.polyval(pt,cx)+np.polyval(pb,cx))/2; bh=np.polyval(pb,cx)-np.polyval(pt,cx); sl=(pt[0]+pb[0])/2
    else: cy,bh,sl=o['cy'],o['bh'],o.get('sl',0)
    cy=o.get('cy',cy)+o.get('dy',0); sl=o.get('sl',sl); s=o.get('size',max(20,bh*o.get('k',1.22))); wx=s*o.get('wx',1/np.hypot(1,sl)*1.0)
    return logo(I2,(cx,cy),(wx,wx*sl),(o.get('vx',0),s),blur=o.get('blur',.45))
N=lambda cx,cy,size,sl,**k:(0,0,0,0,cx,dict(nowipe=1,cy=cy,bh=0,size=size,sl=sl,**k))
SPEC={
 'aerial':('obj-aerial.jpg',[(822,913,585,695,866,dict(size=48))]),
 'snorkel':('obj-snorkel.jpg',[(790,903,605,720,856,dict(size=48))]),
 'rescue':('obj-rescue.jpg',[(880,1046,570,665,968,dict(size=54))]),
 'chem':('obj-chem.jpg',[(723,837,480,590,798,dict(size=48))]),
 'cmdbus':('obj-cmdbus.jpg',[N(1023,572,60,.27,inp=(982,532,1068,612))]),
 'v2-wildfire':('obj-v2-wildfire.jpg',[(895,1078,465,600,975,dict(size=58))]),
 'v2-chem-hp':('obj-v2-chem-hp.jpg',[(486,592,520,640,556,dict(size=44))]),
 'v2-chem-bp':('obj-v2-chem-bp.jpg',[(642,836,600,700,735,dict(size=60))]),
 'v2-agent':('obj-v2-agent.jpg',[(802,906,470,605,852,dict(size=52))]),
 'v2-u-break':('obj-v2-u-break.jpg',[(1090,1257,585,695,1175,dict(size=52))]),
 'v2-u-water':('obj-v2-u-water.jpg',[N(452,678,44,-.33)]),
 'v2-mini-ladder':('obj-v2-mini-ladder.jpg',[N(1215,728,42,.25)]),
 'v2-mini-knuckle':('obj-v2-mini-knuckle.jpg',[(612,712,695,835,668,dict(size=36,dark=95))]),
 'v2-r-bus':('obj-v2-r-bus.jpg',[N(870,548,50,.25)]),
 'v2-r-mtn':('obj-v2-r-mtn.jpg',[N(1000,505,56,.3)]),
 'v2-r-dog':('obj-v2-r-dog.jpg',[N(840,615,58,-.29)]),
 'v2-r-life':('obj-v2-r-life.jpg',[N(880,565,50,.32)]),
 'v2-cbr':('obj-v2-cbr.jpg',[(425,547,535,615,490,dict(size=40))]),
 'v2-cbr-decon':('obj-v2-cbr-decon.jpg',[N(462,662,42,-.35)]),
 'v2-cbr-cargo':('obj-v2-cbr-cargo.jpg',[N(520,620,44,-.12)]),
 'v2-invest':('obj-v2-invest.jpg',[N(935,602,46,.3)]),
 'v2-invest-fsi':('obj-v2-invest-fsi.jpg',[N(1020,628,50,-.33)]),
 'v2-light':('obj-v2-light.jpg',[N(925,562,46,-.27)]),
 'v2-smoke':('obj-v2-smoke.jpg',[(1086,1273,510,700,1185,dict(size=50,band=(518,658,582,696)))]),
 'v2-sat':('obj-v2-sat.jpg',[N(1015,712,42,.2)]),
 'v2-gen':('obj-v2-gen.jpg',[N(955,563,40,-.33)]),
 'v2-repair':('obj-v2-repair.jpg',[N(600,603,36,-.2)]),
 'v2-tow':('obj-v2-tow.jpg',[N(1335,605,46,.3)]),
 'v2-cargo':('obj-v2-cargo.jpg',[N(1335,688,46,.3)]),
 'v2-food':('obj-v2-food.jpg',[N(600,705,40,-.3)]),
 'v2-recover':('obj-v2-recover.jpg',[N(430,700,42,-.45)]),
 'v2-laundry':('obj-v2-laundry.jpg',[N(635,662,44,-.33)]),
 'v2-fuel':('obj-v2-fuel.jpg',[N(1320,578,44,.27)]),
 'v2-patrol':('obj-v2-patrol.jpg',[N(790,522,48,.33)]),
 'v2-kids':('obj-v2-kids.jpg',[N(1450,690,38,.3)]),
 'v2-promo':('obj-v2-promo.jpg',[N(598,786,36,-.25)]),
 'x-pump':('s-v-pump-c-pump-h.jpg',[(184,250,405,470,216,dict(size=32,wx=.8,blur=.7))]),
 'x-tank':('s-v-tank-c-tank-run.jpg',[(282,392,465,585,338,dict(size=36,blur=1.0))]),
 'x-sec':('s-sec-v-c-pump-run.jpg',[(402,470,488,568,436,dict(size=34))]),
}

def apply(slides):
    """교안의 차량 그림을 -i 판으로 바꾼다(있는 것만). gen.py 가 부른다."""
    for s in slides:
        n=set()
        for e in s["els"]+[v for v in s.values() if isinstance(v,dict)]:
            q=e.get("src") or ""; b=re.match(r"(media/iso/(?:objz-|s-v-|s-sec-v-)[\w-]+?)(?:-k)?\.(?:jpg|webp)$",q)
            if b and not b[1].endswith("-i") and os.path.exists(os.path.join(ISO,"..","..",b[1]+"-i.webp")): n.add(q.split("/")[-1]); e["src"]=b[1]+"-i.webp"
        if n and "[인천소방 로고]" not in s.get("notes",""): s["notes"]=s.get("notes","")+"\n[인천소방 로고] 2027-01-01 차량의 보이는 앞문에 인천소방 로고를 넣은 판으로 바꿨다(tools/iso-ref/inclogo.py · 로고 원본 media/ref-logo/incheon-119.png). 그 자리의 바둑 띠만 비우고 흰 띠는 그대로다. 헬기 · 보트 · 오토바이 · 사륜차에는 넣지 않았다. 구급차는 2027-01-02 에 넣었다(tools/iso-ref/amb_inc.py — 소방새매가 있던 차는 그 자리에). 실제 인천 차량의 로고 위치 · 크기와는 대조하지 못했다(확인 필요). 전에 쓰던 그림: "+" · ".join(sorted(n)[:9])
if __name__=="__main__":
    ns={"__file__":os.path.join(HERE,"crop.py")}; exec(open(os.path.join(HERE,"crop.py"),encoding="utf-8").read().split("for f in sorted")[0],ns)      # crop.py 의 자르기 그대로
    from PIL import Image
    for k in (sys.argv[1:] or SPEC):
        src,L=SPEC[k]; I=cv2.imread(ISO+src)
        for q in L: I=do(I,*q)
        im=Image.fromarray(cv2.cvtColor(I,cv2.COLOR_BGR2RGB))
        if k.startswith("x-"): im.save(ISO+src[:-4]+"-i.webp",quality=88,method=6); print(src[:-4]+"-i.webp",im.size); continue
        im.save(ISO+"obj-%s-i.webp"%k,quality=90,method=6); b=ns["box"](Image.open(ISO+src).convert("RGB"))      # 자르는 자리는 원본으로 잡아 칸 구도가 그대로다
        c=ns["whole"](im,b,296/234) if k in ns["COL5"] else ns["cut"](im,b,1.5,1.2); c.save(ISO+"objz-%s-i.webp"%k,quality=86,method=6); print(k,c.size)
