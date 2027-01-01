import base64,glob,math,io,sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from PIL import Image
def font(p): return TTFont(p)
def outline(f,txt,size,x,y,track=0,kern=()):
    gs=f.getGlyphSet();cm=f.getBestCmap();k=size/f['head'].unitsPerEm;out=[];B=None
    for i,c in enumerate(txt):
        g=cm[ord(c)];pen=SVGPathPen(gs,ntos=lambda v:'%.2f'%v);gs[g].draw(TransformPen(pen,(k,0,0,-k,x,y)));out.append(pen.getCommands())
        b=BoundsPen(gs);gs[g].draw(b)
        if b.bounds:
            q=(x+b.bounds[0]*k,y-b.bounds[3]*k,x+b.bounds[2]*k,y-b.bounds[1]*k);B=q if B is None else (min(B[0],q[0]),min(B[1],q[1]),max(B[2],q[2]),max(B[3],q[3]))
        x+=gs[g].width*k+track+(kern[i] if i<len(kern) else 0)
    return ' '.join(out),B,x
def bez(P,n=60):
    R=[]
    for s in range(0,len(P)-1,3):
        a,b,c,d=P[s:s+4]
        for i in range(n+(s+3>=len(P)-1)):
            t=i/n;u=1-t;R.append(tuple(u**3*a[j]+3*u*u*t*b[j]+3*u*t*t*c[j]+t**3*d[j] for j in (0,1)))
    return R
def brush(P,w):      # 굵기가 변하는 획
    C=bez(P);n=len(C);L=[];R=[]
    for i,(x,y) in enumerate(C):
        x0,y0=C[max(0,i-1)];x1,y1=C[min(n-1,i+1)];d=math.hypot(x1-x0,y1-y0) or 1;nx,ny=-(y1-y0)/d,(x1-x0)/d;h=w(i/(n-1))/2
        L.append((x+nx*h,y+ny*h));R.append((x-nx*h,y-ny*h))
    return 'M'+'L'.join('%.2f %.2f'%p for p in L+R[::-1])+'Z'
def patch(px):
    i=Image.open('patch.png').convert('RGBA');i.thumbnail((px,px),3);b=io.BytesIO();i.save(b,'PNG');return base64.b64encode(b.getvalue()).decode()
SC=lambda n:glob.glob(f'f/*{n}*/package/files/*-latin-400-normal.woff2')[0]
PT=lambda w:f'pt/package/dist/public/static/Pretendard-{w}.otf'
