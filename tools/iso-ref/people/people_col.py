# 옷 · 얼굴 · 등판 글자 색. PP/P900.ttf = Pretendard 가장 굵은 글꼴(ts/fonts/PretendardVariable.woff2 를 fonttools 로 wght 900 으로 굳힌 것)
import numpy as np,glob,subprocess
from PIL import Image,ImageDraw,ImageFont
from people1 import *
hx=lambda h:np.float32([int(h[i:i+2],16) for i in(0,2,4)])/255
def font(sz,*a): return ImageFont.truetype(__import__('os').environ['PP'] + '/P900.ttf',sz)
def decal():      # 「소방」 + 기울인 119(아래쪽 속도선)
    W,H=900,820; a=Image.new('L',(W,H),0); D=ImageDraw.Draw(a); f=font(250); D.text((W/2+30,20),'소방',255,font=f,anchor='mt')
    b=Image.new('L',(W,H),0); D=ImageDraw.Draw(b); f=font(500); D.text((W/2,300),'119',255,font=f,anchor='mt',stroke_width=10,stroke_fill=255); x=np.array(b); r=np.where(x.any(1))[0]; h=r[-1]-r[0]
    for t in(.66,.78,.90): y=int(r[0]+h*t); x[y:y+int(h*.035)]=0
    b=Image.fromarray(x).transform((W,H),Image.AFFINE,(1,.26,-.26*(r[0]+h/2),0,1,0),Image.BICUBIC); return np.maximum(np.array(a),np.array(b)).astype(np.float32)/255
DC=decal()
def flag():
    a=Image.new('RGB',(480,420),(28,52,130)); D=ImageDraw.Draw(a); D.rectangle((24,24,456,300),fill=(245,245,245)); D.pieslice((172,94,308,230),180,360,fill=(205,40,50)); D.pieslice((172,94,308,230),0,180,fill=(20,70,160)); D.ellipse((172,128,240,196),fill=(205,40,50)); D.ellipse((240,128,308,196),fill=(20,70,160))
    for x,y in((95,85),(385,85),(95,240),(385,240)): [D.rectangle((x-32,y-22+i*17,x+32,y-13+i*17),fill=(25,25,28)) for i in range(3)]
    D.text((240,360),'KOREA',(245,245,245),font=font(84),anchor='mm'); return np.array(a).astype(np.float32)/255
FL=flag()
EM=np.array(Image.open('/home/user/test901227/.claude/skills/gpt-image/ref/fire-uniform-emblem.jpg').convert('RGB').resize((400,400))).astype(np.float32)/255
def samp(I,x,y):   # x,y 0~1, 밖은 -1
    h,w=I.shape[:2]; X=np.clip(x*(w-1),0,w-1.001); Y=np.clip(y*(h-1),0,h-1.001); i,j=X.astype(int),Y.astype(int); a,b=X-i,Y-j
    if I.ndim==3: a,b=a[:,None],b[:,None]
    return (I[j,i]*(1-a)+I[j,i+1]*a)*(1-b)+(I[j+1,i]*(1-a)+I[j+1,i+1]*a)*b
line=lambda d,w:np.clip(1-np.abs(d)/w,0,1)
def mixc(c,k,o): return c*(1-k[:,None])+o*k[:,None]
def color(m,part,P,N):
    n=len(P); blk=m.kit=='blk'; one=lambda h:np.repeat(hx(h)[None],n,0); q=m.T(P); u,v,z=q.T; OR,NV=(hx('2B2D33'),hx('24262B')) if blk else (hx('F07F16'),hx('27305A')); ln=hx('0C0D11') if blk else hx('151A33')
    gr=1+.035*np.sin(P@np.float32([310,120,260]))*np.sin(P@np.float32([-90,330,190]))
    if part=='jk':
        dt=m.torso(P); ds=[m.sleeve(P,i) for i in(0,1)]; dm=np.minimum(*ds); arm=dm<dt-.002; c=one('000000')+OR
        yk=(~arm)&(z>.875); c[yk]=NV; side=(~arm)&(z<=.875)&(np.abs(u)>.158-.05*np.clip((.875-z)/.4,0,1))&(v>-.075)&(v<.035); c[side]=NV
        c=mixc(c,line(z-.875,.0035)*(~arm),ln); c=mixc(c,line(dm-dt+.002,.0040)*(z>.74),ln)
        bk=(~arm)&(N[:,1]<-.15); x,y=u/.268+.5,(1.032-z)/.158; k=samp(DC,x,y)*bk*((x>0)&(x<1)&(y>0)&(y<1)); c=mixc(c,k,hx('E9EBEF'))
        fr=(~arm)&(N[:,1]>.1); c=mixc(c,line(u,.0035)*fr*(z>.53),hx('8C9099')*(.6 if blk else 1)); 
        for g in(-1,1): X,Z=np.abs(u-g*.088)-.045,np.abs(z-.80)-.055; b=np.maximum(X,Z); c=mixc(c,line(b,.0028)*fr,ln*1.0); c=mixc(c,line(z-.832,.0028)*(X<0)*fr,ln)
        c=mixc(c,np.clip((.527-z)/.004,0,1)*(~arm)*.35,ln)
        for i,I in((1,FL),(0,EM)):      # 오른팔 태극기 · 왼팔 소방마크
            Sx,E,_,_=m.A[i]; d=(E-Sx)/np.linalg.norm(E-Sx); o=np.float32([-1 if i==0 else 1,-.35,0]); o=o-d*(o@d); o/=np.linalg.norm(o); t=np.cross(d,o)*(1); r=P-(Sx+(E-Sx)*.52); x=(r@t)/.062+.5; y=(r@d)/.056+.5; k=arm&(N@o>.25)&(x>0)&(x<1)&(y>0)&(y<1)&(ds[i]<ds[1-i])
            if k.any():
                cc=samp(I,x[k],y[k])
                if i==0: w=1-np.clip((np.abs(cc-cc.max(1,keepdims=True)).max(1)*0+(np.hypot(x[k]-.5,y[k]-.5)-.46)/.03),0,1); c[k]=mixc(c[k],w,cc*(.75 if blk else 1))
                else: c[k]=cc*(.8 if blk else 1)
        return c*gr[:,None]
    if part=='col': return (np.zeros((n,3),np.float32)+NV*1.08)*gr[:,None]
    if part=='cuff': return (np.zeros((n,3),np.float32)+NV)*gr[:,None]
    if part=='leg': 
        c=(np.zeros((n,3),np.float32)+(hx('2A2C32') if blk else hx('2C355F')))
        if m.stand: Z=P[:,2]; c=mixc(c,((Z>.905)&(Z<.945)).astype(np.float32),hx('121317'))
        return c*gr[:,None]
    SK=hx('EDB48F')
    if part in('hl','hr','neck'): return np.zeros((n,3),np.float32)+SK*(.94 if part=='neck' else 1)
    if part=='head':
        q=m.H(P); c=np.zeros((n,3),np.float32)+SK; f=q[:,1]>.03; ch=np.exp(-(((np.abs(q[:,0])-.045)/.022)**2+((q[:,2]+.030)/.02)**2))*f; c=mixc(c,ch*.22,hx('E07B60')); e=np.exp(-((np.abs(q[:,0])-.0905)/.006)**2)*(np.abs(q[:,1])<.02); c=mixc(c,e*.12,hx('C96A50'))
        w=np.abs(q[:,0])-.034; c=mixc(c,np.clip(1.6-np.hypot(w/.017,(q[:,2]-.026-.004*np.cos(w*90))/.0042)*1.5,0,1)*f,hx('241C1A')); c=mixc(c,np.clip(4-np.hypot(w/.0135,(q[:,2]-.002)/.0066)*4,0,1)*f,hx('F4F1EE')); c=mixc(c,np.clip(4-np.hypot(w/.0066,(q[:,2]-.002)/.0068)*4,0,1)*f,hx('1E1715')); c=mixc(c,np.clip(1.5-np.hypot(w/.0155,(q[:,2]-.0082)/.0022)*1.3,0,1)*f,hx('201817')); c=mixc(c,np.clip(1.6-np.hypot(q[:,0]/.021,(q[:,2]+.0625)/.0030)*1.4,0,1)*f,hx('A4523F')); return c
    if part=='hair':
        q=m.H(P); th=np.arctan2(q[:,0],-(q[:,1]+.035)); el=q[:,2]; s=np.sin(th*17+el*26+np.sin(el*40))*.4+np.sin(th*34-el*31+1.3)*.35+np.sin(th*110+el*60)*.3; hi=np.exp(-((el-.075)/.035)**2); return np.clip(hx('1C1A1D')*(1+.22*s[:,None])+(np.clip(s,0,1)*hi*.17)[:,None]*np.float32([1,.98,1]),0,1)
    if part=='cups': q=m.H(P); r=np.hypot(q[:,1],q[:,2]+.014); o=np.abs(q[:,0])>.120; c=one('16171B'); c[o&(r<.021)]=hx('474D59'); c[o&(r<.0065)]=hx('FF8A2A'); return c
    if part=='band': q=m.H(P); c=one('17181C'); c[(np.hypot(q[:,0]*1.05,q[:,2]-.018)>.131)&(np.abs(q[:,1]+.004)<.0045)]=hx('8D949F'); return c
    if part=='tool' and m.pen: return one('1D3560')
    if part=='tool': c=one('17181C'); return c
    if part[:2]=='sh': q=m.foot(P,int(part[2])); c=one('1D1E23'); return mixc(c,line((q[:,2]-.075)-.0*q[:,1],.003)*(q[:,1]>.0),hx('08090B'))
    return one('1D1E23') if part=='boom' else one('0B0C0E')
def normals(v,f): n=np.zeros_like(v); t=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); [np.add.at(n,f[:,i],t) for i in range(3)]; return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
if __name__=='__main__':
    import sys; O=__import__('os').environ['PP'] + '/'; Image.fromarray((DC*255).astype(np.uint8)).save(O+'decal.png')
    for k in sys.argv[1:] or CASTS:
        m=Man(**CASTS[k]); z=np.load(O+k+'.npz'); V=[];F=[];C=[];b=0
        for p in sorted({x[:-2] for x in z.files}): v,f=z[p+'_v'],z[p+'_f']; N=normals(v,f); c=np.clip(color(m,p,v,N),0,1); V.append(v);F.append(f+b);C.append(c);b+=len(v); print(end='' if k!='c0' else p+' %.2f '%((N*(v-v.mean(0))).sum(1)>0).mean())
        np.savez(O+k+'_c.npz',v=np.concatenate(V),f=np.concatenate(F),c=np.concatenate(C))
    print()
