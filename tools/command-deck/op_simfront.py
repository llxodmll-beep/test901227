"""창불 앞모습 150장(되풀이) → op4/fire.npz (미리 곱한 색 0~1.x · 덮는 정도, x -2.7~3, z -.45~5)"""
import sys, numpy as np; sys.argv=['x']; sys.path.insert(0,'/home/user/wt-cmd/tools/command-deck')
from concurrent.futures import ProcessPoolExecutor
import op_simfire as S
def raw(i):
    I=O=0
    for ins in (True,False):
        c=0
        for y,g in S.layers(i,ins): c = c*(1-g[...,3:])+g
        if ins: I=c
        else: O=c
    nz,nx=I.shape[:2]; h=(S.X1-S.X0)/nx; xs=S.X0+h*(np.arange(nx)+.5); zs=S.Z0+h*(np.arange(nz)+.5)
    m=(np.clip((1.2-np.abs(xs))/.05,0,1)[None]*np.clip((1.66-zs)/.05,0,1)[:,None]*np.clip((zs-.02)/.05,0,1)[:,None]).astype(np.float32); lo=np.clip((zs-.0)/.12,0,1)[:,None,None].astype(np.float32); I=I*m[...,None]; O=O*lo; c=I*(1-O[...,3:])+O
    return c.astype(np.float16)
def one(k):
    if k<S.LOOP-S.XF: return raw(k+S.XF)
    u=(k-S.LOOP+S.XF+1)/(S.XF+1); u=u*u*(3-2*u); return raw(k+S.XF)*(1-u)+raw(k+S.XF-S.LOOP)*u
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e: L=list(e.map(one,range(S.LOOP),chunksize=4))
    A=np.stack(L).astype(np.float16); print(A.shape, float(A[...,3].max())); np.save('op4/fire.npy',A)
