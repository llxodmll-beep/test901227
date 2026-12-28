import sys,math; sys.path.insert(0,'tools/command-deck'); sys.dont_write_bytecode=True
import site as _; import importlib.util as U
sp=U.spec_from_file_location('st','tools/command-deck/site.py'); s=U.module_from_spec(sp); sp.loader.exec_module(s)
from PIL import Image,ImageDraw
YAW,EL=math.radians(22),math.radians(50)
def proj(x,y,z=0): u=x*math.cos(YAW)-y*math.sin(YAW); v=x*math.sin(YAW)+y*math.cos(YAW); return u,v*math.sin(EL)+z*math.cos(EL)
def draw(out,cx,cy,span,veh=None,W=1920,H=1080):
    u0,v0=proj(cx,cy); k=W/span; im=Image.new('RGB',(W*2,H*2),(150,152,150)); D=ImageDraw.Draw(im)
    P=lambda x,y,z=0:((proj(x,y,z)[0]-u0)*k*2+W,H-(proj(x,y,z)[1]-v0)*k*2)
    def poly(pts,c,o=(40,40,46)): D.polygon([P(*p) for p in pts],fill=c); D.line([P(*p) for p in pts+[pts[0]]],fill=o,width=4)
    R=lambda b:[(b[0],b[1]),(b[2],b[1]),(b[2],b[3]),(b[0],b[3])]
    for g in s.ROAD.values(): D.polygon([P(*p) for p in R(g.bounds)],fill=(84,86,96))
    for a in (-160,): D.polygon([P(*p) for p in [(-160,-3),(122,-3),(122,0),(-160,0)]],fill=(196,192,186)); D.polygon([P(*p) for p in [(-160,-20),(122,-20),(122,-17),(-160,-17)]],fill=(196,192,186))
    for n in ('B골목','서쪽 길','동쪽 길','이면도로'): D.polygon([P(*p) for p in R(s.ROAD[n].bounds)],fill=(84,86,96))
    for x in range(-156,120,10): D.line([P(x,-10),P(x+5,-10)],fill=(235,235,235),width=5)
    for g in s.LOT.values(): poly(R(g.bounds),(128,132,140))
    poly(R(s.DLOT.bounds),(128,132,140))
    B=[(b.bounds,0) for b in s.BLD.values()]+[(s.F.bounds,1)]
    I=[('b',b,m) for b,m in B]+[('h',(x,y,x,y),0) for x,y in s.HYD.values()]
    for t,b,m in sorted(I,key=lambda q:-(((q[1][0]+q[1][2])/2)*math.sin(YAW)+((q[1][1]+q[1][3])/2)*math.cos(YAW))):
        x0,y0,x1,y1=b
        if t=='h': X,Y=P(x0,y0); r=k*2*.7; D.ellipse([X-r,Y-r*3,X+r,Y],fill=(225,30,30)); continue
        h,rz=7,9.5; ym=(y0+y1)/2; roof=(58,104,176) if m else (120,124,134); wl=(226,224,216) if m else (190,188,184)
        poly([(x0,y0),(x0,y1),(x0,y1,h),(x0,ym,rz),(x0,y0,h)],tuple(int(c*.8) for c in wl)); poly([(x0,y0),(x1,y0),(x1,y0,h),(x0,y0,h)],wl)
        poly([(x0,y1,h),(x1,y1,h),(x1,ym,rz),(x0,ym,rz)],tuple(int(c*.82) for c in roof)); poly([(x0,y0,h),(x1,y0,h),(x1,ym,rz),(x0,ym,rz)],roof)
        if m:
            poly([(8,0),(15,0),(15,0,4.5),(8,0,4.5)],(120,122,126)); poly([(18,0),(19.6,0),(19.6,0,2.4),(18,0,2.4)],(70,70,74))
            for q in range(3,38,4): poly([(q,0,5),(q+2.6,0,5),(q+2.6,0,6.3),(q,0,6.3)],(250,214,120))
            poly([(0,18),(0,16),(0,16,2.4),(0,18,2.4)],(70,70,74)); D.line([P(-1,5),P(-1,12,3.6)],fill=(235,160,60),width=14)
    im.resize((W,H),3).save(out)
if __name__=='__main__':
    draw('fac/g1.png',-10,2,200); draw('fac/g2.png',22,8,122)
    a=Image.open('fac/g1.png').resize((976,549)); b=Image.open('fac/g2.png').resize((976,549)); S=Image.new('RGB',(1960,549)); S.paste(a,(0,0)); S.paste(b,(982,0)); S.save('s4/fg.jpg')
