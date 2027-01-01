from lock import *
CX,CY,R=170,220,149
def arc(a0,a1,r,cx=CX,cy=CY):      # 원호를 베지에로(각도는 화면 기준, 시계 방향이 +)
    n=max(1,int(abs(a1-a0)//45)+1);P=[];d=math.radians((a1-a0)/n);k=4/3*math.tan(d/4)
    for i in range(n):
        a=math.radians(a0)+i*d;b=a+d;p0=(cx+r*math.cos(a),cy+r*math.sin(a));p3=(cx+r*math.cos(b),cy+r*math.sin(b))
        P+=[] if i else [p0];P+=[(p0[0]-k*r*math.sin(a),p0[1]+k*r*math.cos(a)),(p3[0]+k*r*math.sin(b),p3[1]-k*r*math.cos(b)),p3]
    return P
def glyphs(n,ks,sz=330):
    f=font(SC(n));return outline(f,'KTU',sz,0,0,0,ks)
def mark(n,ks,st,H=222,sig='#fff',sw='#F0863A',bg='#0e1428',ink='#fff',sub='#C3CBDC',tail=(-60,-22),x0=322,y0=88,full=True,rimpx=600):
    p,b,_=glyphs(n,ks);s=H/(b[3]-b[1]);w=(b[2]-b[0])*s;tx,ty=x0-b[0]*s,y0-b[1]*s;x1=x0+w;y1=y0+H;r=R+13;yb=CY+r
    P=[(x1+tail[0],y1+tail[1]),(x1+tail[0]+26,y1+tail[1]+4),(x1+6,y1-52),(x1+44,y1-46),(x1+96,y1-36),(x1+66,yb-16),(x1-70,yb-3),(x1-250,yb+14),(CX+190,yb),(CX,yb)]+arc(90,196,r)[1:]
    d=brush(P,lambda t:(2.2+8.6*math.sin(math.pi*min(1,t/.62))**1.2 if t<.31 else 2.0+8.8*(1-(t-.31)/.69)**1.15))
    L=''
    if full:
        fb=font(PT('Bold'));fm=font(PT('Medium'));y=yb+52
        a,_,xe=outline(fm,'제작',30,x0+6,y,1);c,_,xe2=outline(fb,'김태의',34,xe+12,y,2);e,_,xe3=outline(fm,'인천소방학교 지휘역량강화센터',26,xe2+36,y-1,0)
        L=f'<path d="{a}" fill="{sub}"/><path d="{c}" fill="{ink}"/><rect x="{xe2+14}" y="{y-22}" width="2" height="24" fill="{sub}" opacity=".6"/><path d="{e}" fill="{sub}"/>'
    W=int(max(x1+110,xe3+14 if full else 0));HH=int(yb+(72 if full else 16))
    bgr=f'<rect width="{W}" height="{HH}" y="40" fill="{bg}"/>' if bg else ''
    return W,HH-40,f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{HH-40}" viewBox="0 40 {W} {HH-40}">{bgr}<path d="{d}" fill="{sw}"/><image x="{CX-R}" y="{CY-R*951/938}" width="{2*R}" height="{2*R*951/938:.1f}" xlink:href="data:image/png;base64,{patch(rimpx)}"/><path transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})" d="{p}" fill="{sig}" stroke="{sig}" stroke-width="{st/s:.2f}" stroke-linejoin="round"/>{L}</svg>'''
if __name__=='__main__':
    O=[mark('allura',(4,14),.6),mark('mrs-saint-delafield',(6,26),2.2,tail=(-58,-14)),mark('allura',(4,14),.6,sig='#14213D',bg='#ffffff',ink='#14213D',sub='#55607A',sw='#D9601A'),mark('herr-von-muellerhoff',(4,26),1.8,tail=(-44,-50))]
    open('t.html','w').write('<body style="margin:0;display:grid;grid-template-columns:940px 940px;gap:10px;background:#444">'+''.join(o[2] for o in O))
