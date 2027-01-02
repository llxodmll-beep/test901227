# -*- coding: utf-8 -*-
"""12쪽 걷는 두 조: 상체는 같고 다리만 다른 열두 자세(코덱스 그림 wk/Fp* · wk/Bp*, 주문서 wk/pose.py) + 멈춘 자세를 이어 한 주기 48단계로 만든다 → wk/F.npz · B.npz"""
import cv2,numpy as np,sys
S='/tmp/claude-0/s/181949613437/scratchpad/wk/'; F=np.float32; KEY=[(0,0),(1,1),(1.5,10),(2,2),(2.5,11),(3,3),(4,4),(5,5),(5.5,12),(6,6),(6.5,13),(7,7)]
HARD={(2,11),(11,3),(11,16),(16,3),(6,13),(13,7),(13,17),(17,7)}      # 그림 사이가 벌어진 곳은 늘이지 않고 가까운 자세를 쓴다
TG={0:32,1:14,10:2,2:0,11:0,3:17,4:32,5:14,12:2,6:0,13:0,7:17,14:0,15:0,16:6,17:6,18:16}; HIP=800
def cut(f):
    a=F(cv2.imread(f)); b,g,r=a[...,0].copy(),a[...,1],a[...,2].copy(); mn=np.minimum(r,b)-g; al=1-np.clip((mn-45)/120,0,1); al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3))),(0,0),.7); sp=np.maximum(mn,0)*(mn>10); k=cv2.erode(F(al>.98),np.ones((7,7)))<.5; a[...,0]-=sp*k; a[...,2]-=sp*.65*k; return np.dstack([np.clip(a,0,255)*al[...,None],255*al])
def legs(q,g,d):      # 디딘 발이 바닥 줄에 오게 다리 길이만 조금 맞춘다
    ys=np.where((q[...,3]>128).sum(1)>6)[0]; s=(g+d-HIP)/(ys[-1]-HIP); Y,X=np.mgrid[0:q.shape[0],0:q.shape[1]].astype(F); V=np.where(Y>HIP,HIP+(Y-HIP)/s,Y); print('  다리 배율',round(s,3)); return np.clip(cv2.remap(q,X,F(V),cv2.INTER_CUBIC),0,255)
def tone(P):      # 자세마다 조금씩 다른 바지색(작업자 남색 · 대원 갈색)을 한 가지로 맞춘다 — 걸을 때 번쩍이지 않게
    def mk(q):
        al=q[...,3]>250; b,g,r=q[...,0],q[...,1],q[...,2]; z=np.zeros(al.shape,bool); z[HIP-60:1370]=1; v=q[...,:3].max(2); return (al&z&(b>r+2)&(v>18)&(v<150)),(al&z&(r>b*1.45)&(v>45)&(v<190)&(g<r*.82))
    R=[np.float32([np.median(np.vstack([P[k][m(P[k])] for k in P])[:,c]) for c in range(3)]) for m in (lambda q:mk(q)[0],lambda q:mk(q)[1])]
    for k,q in P.items():
        for j,m in enumerate(mk(q)):
            g=np.clip(R[j]/np.maximum(np.median(q[m][:,:3],0),1),.55,1.7); w=cv2.GaussianBlur(F(cv2.morphologyEx(np.uint8(m),cv2.MORPH_CLOSE,np.ones((9,9)))),(0,0),4)[...,None]; w=w*np.clip((np.arange(q.shape[0])[:,None,None]-(HIP-60))/120,0,1); q[...,:3]=np.minimum(q[...,:3]*(1+(g-1)*w),q[...,3:]); print('  색',k,'남색' if j==0 else '갈색',g.round(2))
    return P
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); dis.setFinestScale(1)
def mid(a,b,t):
    g=lambda q:np.uint8(np.clip(cv2.cvtColor(q[...,:3]+(255-q[...,3:])*.5,cv2.COLOR_BGR2GRAY),0,255)); f,r=dis.calc(g(a),g(b),None),dis.calc(g(b),g(a),None); Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(F); p=cv2.remap(a,X-t*f[...,0],Y-t*f[...,1],1); q=cv2.remap(b,X-(1-t)*r[...,0],Y-(1-t)*r[...,1],1); e=np.clip((t-.5)*3+.5,0,1); return p*(1-e)+q*e
for n,g in (('F',1478),('B',1464)):
    KY=sorted(KEY+[(2.75,16),(6.75,17)]) if n=='F' else KEY; ex=[18] if n=='F' else []; P={k:legs(cut(S+f'{n}p{k}/out.png'),g,TG[k]) for k in [v for _,v in KY]+[14]+ex}; P=tone(P); P={k:cv2.resize(v,(512,768),interpolation=cv2.INTER_AREA) for k,v in P.items()}; Q=[]
    for i in range(48):
        ph=i/6; j=max(k for k in range(len(KY)) if KY[k][0]<=ph); p0,k0=KY[j]; p1,k1=KY[(j+1)%len(KY)]; p1=p1 or 8; t=(ph-p0)/(p1-p0); Q.append(P[k0] if t<1e-6 else (P[k0] if t<.5 else P[k1]) if (k0,k1) in HARD else mid(P[k0],P[k1],t))
    sq=[1,18] if ex else [2,14]; E=[P[sq[0]]]+[mid(P[a],P[b],u) if ex else P[a if u<.5 else b] for a,b in zip(sq,sq[1:]) for u in (.25,.5,.75,1.)]; np.savez(S+n+'.npz',Q=np.uint8(np.clip(Q,0,255)),E=np.uint8(np.clip(E,0,255)),G=g/2)
    v=lambda q:cv2.resize(q[360:,:,:3]+(255-q[360:,:,3:])*F([.3,.28,.26]),(226,180)); R=[v(Q[i]) for i in range(0,48,2)]+[v(e) for e in E]; R+=[R[0]*0]*(-len(R)%8); cv2.imwrite(S+f'v{n}.jpg',np.vstack([np.hstack(R[i:i+8]) for i in range(0,len(R),8)]))
