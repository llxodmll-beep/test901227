from swap import *
import swap
def ref2(n):
    f=next(frames(M+n));L=[]
    for h in HT[n][0]:
        if h[1]=='b':
            c=[z for z in look(f,'a') if np.hypot(z[6]-h[6],z[7]-h[7])<.5*h[5]];print(n,round(h[0],2),[(round(z[0],2),round(z[5]),round(h[5])) for z in c]);L.append(c[0] if c else h)
        else: L.append(h)
    return [L]
HT=pickle.load(open('hits.pkl','rb'))
def go(n):
    HT[n]=ref2(n) if any(h[1]=='b' for h in HT[n][0]) else HT[n];swap.HT=HT;return run(n)
if __name__=='__main__':
    L=[n for n,v in HT.items() if v and v[0] and any(h[1]=='b' for h in v[0])]
    with Pool(4) as p:
        for r in p.imap_unordered(go,L): print(*r)
