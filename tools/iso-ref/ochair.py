"""앉은 사람 조각 — 사무용 의자(입체 모형)를 그려 등받이 앞뒤로 사람을 끼운다(2026-12-28 사용자 요청 「새 의자랑 통제석 인물 넣어줘」).
python(bpy) ochair.py 결과폴더   → chair-back · chair-back-f(등받이만) · chair-front · desk .png,  python3 ochair.py 결과폴더 사람폴더 → taestep/media/iso/*.webp"""
import sys, os, math
DST = OUT = os.path.abspath(sys.argv[1]) + '/'; ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if len(sys.argv) > 2:
    from PIL import Image
    import numpy as np
    Q = sys.argv[2] + '/'; IS = ROOT + '/taestep/media/iso/'; o = lambda n: Image.open(OUT + n + '.png').convert('RGBA')
    def save(a, n): b = a.getbbox(); a = a.crop((max(0, b[0] - 14), max(0, b[1] - 14), b[2] + 14, b[3] + 14)); a.save(IS + n + '.webp', quality=92, method=5); print(n, a.size)
    for a, n in (('chair-back', 's-ochair-back-a'), ('chair-front', 's-ochair-front-a'), ('desk', 's-desk-control-a')): save(o(a), n)
    for a, n in (('q_blk0', 's-sit-control-a'), ('q_blk2', 's-sit-control-boom-a'), ('q_sit0', 's-sit-eval-a'), ('q_sit2', 's-sit-eval-write-a')):
        c = o('chair-back'); p = Image.open(Q + a + '.png').convert('RGBA'); p = p.crop((0, 0, p.width, 412)); k = .97 / 412 / (1.75 / 1200); p = p.resize((round(p.width * k), round(p.height * k)), Image.LANCZOS)
        px = c.width // 2 - p.width // 2 + (0 if '0' in a else -10); py = round(1200 * SY) - p.height if (SY := .665) else 0; 
        st = np.array(o('chair-seat'))[..., 3] > 128; xs = np.where(st.any(0))[0]; low = np.array([np.where(st[:, x])[0].max() for x in xs]); cut = np.interp(np.arange(c.width), xs, low, 9999, 9999) - 40; L = Image.new('RGBA', c.size); L.paste(p, (px, py + 14)); A = np.array(L); yy = np.arange(c.height)[:, None]; A[..., 3] = (A[..., 3] * np.clip((cut[None] - yy) / 2 + .5, 0, 1)).astype(np.uint8); c.alpha_composite(Image.fromarray(A)); c.alpha_composite(o('chair-back-f')); save(c, n)
    sys.exit()
sys.argv = [sys.argv[0], '/tmp']; P = ROOT + '/tools/firstin-deck/town/parts.py'
exec(open(P, encoding='utf8').read().replace('os.path.abspath(__file__)', 'P'))
OUT = DST; reset(); mats(); ocyl = cyl; G = []; BK = []
def box(x,y,z,w,d,h,m,b=.02,rot=(0,0,0)):
    a,c,e=w/2,d/2,h/2; me=bpy.data.meshes.new('b'); me.from_pydata([(i*a,j*c,k*e) for i in(-1,1) for j in(-1,1) for k in(-1,1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); me.materials.append(m); o=bpy.data.objects.new('b',me); bpy.context.scene.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=[R(q) for q in rot]
    if b>=.02 and min(w,d,h)>.04: g=o.modifiers.new('b','BEVEL'); g.width=min(b,min(w,d,h)*.3); g.segments=2
    return o
for k,v in dict(fl=('7F838C',.75),fl2=('8D8478',.8),flh=('5C616C',.8),wl=('D9DCE2',.6),wt=('F4F5F7',.5),base=('1A2438',.6),desk=('EDEEF0',.45),chair=('24272D',.6),orgp=('E8762C',.5),blup=('2C6FC4',.5),scrb=('3D9BE8',.3,0,0,.9),blk=('15171B',.5),wood=('A98253',.7),blank=('39435A',.7),step=('9499A3',.8),tl=('1FA7A0',.5),pap=('FBFBF8',.6),ink=('1D3560',.5),redm=('D81E26',.35),grnm=('1E8A4C',.4),clip=('4A3A2C',.6),key=('2B2F37',.5),amb=('FFB02E',.3,0,0,1.5),cfr=('5A6270',.38),cst=('343A46',.8),cme=('252A34',.7),cln=('828B9A',.6)).items(): M[k]=mat(k,*v)
def desk(x,y,w,d,h=.74): G.append(box(x,y,h,w,d,.05,M['desk'],.02)); [G.append(box(x+a*(w/2-.06),y+b*(d/2-.06),h/2,.05,.05,h,M['steel'],.005)) for a in(-1,1) for b in(-1,1)]
def pm(vs,fs,m):
    me=bpy.data.meshes.new('p'); me.from_pydata(vs,[],fs); me.materials.append(M[m]); [setattr(q,'use_smooth',True) for q in me.polygons]; me.set_sharp_from_angle(angle=.7); o=bpy.data.objects.new('p',me); bpy.context.scene.collection.objects.link(o); G.append(o); return o
def slab(P,th,m,cr=.0,n=7):     # 둥근 모서리 판: P(u,v)→자리, 두 겹 + 옆면
    N=36; ring=[]
    for i in range(N): t=2*math.pi*i/N; c,s=math.cos(t),math.sin(t); ring.append((math.copysign(abs(c)**(2/n),c),math.copysign(abs(s)**(2/n),s)))
    R_=[.0,.5,.86,1.]; vs=[];fs=[]
    for side in(0,1):
        for q in R_[1:]: vs+=[P(q*u,q*v,side*th+(cr*(1 if side else -1)*(1-q**4))) for u,v in ring]
        vs.append(P(0,0,side*th+cr*(1 if side else -1)))
    L=(len(R_)-1)*N+1
    for side in(0,1):
        b=side*L; e=b+L-1; g=lambda *q:tuple(q) if side else tuple(reversed(q)); fs+=[g(b+i,b+(i+1)%N,e) for i in range(N)]
        for k in range(len(R_)-2): fs+=[g(b+(k+1)*N+i,b+(k+1)*N+(i+1)%N,b+k*N+(i+1)%N,b+k*N+i) for i in range(N)]
    a=(len(R_)-2)*N; fs+=[(a+i,a+(i+1)%N,L+a+(i+1)%N,L+a+i) for i in range(N)]
    return pm(vs,fs,m)
def ochair(x,y,a):              # 사무용 의자: 바퀴 다섯 · 기둥 · 방석 · 휜 등받이(테두리 + 망) · 팔걸이
    r=R(a); f=lambda u,v:(x+u*math.cos(r)-v*math.sin(r),y+u*math.sin(r)+v*math.cos(r)); W=lambda u,v,z:(*f(u,v),z)
    def bar(p,q,w,h,m):
        p,q=Vector(W(*p)),Vector(W(*q)); k=q-p; o=box(0,0,0,w,h,k.length,M[m],.012); o.location=(p+q)/2; o.rotation_euler=k.to_track_quat('Z','Y').to_euler(); G.append(o)
    for i in range(5):
        t=math.radians(90+72*i+18); c,s=math.cos(t),math.sin(t); bar((.03*c,.03*s,.125),(.29*c,.29*s,.085),.05,.035,'cfr'); p=f(.29*c,.29*s); rc(*p,.032,.032,.045,'blk',(90,0,math.degrees(t)+a+90))
    rc(x,y,.13,.045,.07,'cfr'); rc(x,y,.27,.026,.25,'steel'); rb(x,y,.395,.22,.26,.04,'blk',a,.012)
    slab(lambda u,v,h:W(.245*u,.02+.235*v,.42+h+.012*u*u),.065,'cst',.012)
    i0=len(G)
    bk=lambda g,wx,hz,o0:(lambda u,v,h:(lambda z:W(wx*u*(1-.10*max(0,v)),-.235-.055*(z-.52)/.45+.055*(wx*u/.232)**2-o0-h,z))(.705+hz*v))
    slab(bk(0,.232,.19,.0),.030,'cfr',.0); slab(bk(0,.195,.153,.031),.012,'cme',.0)
    for z in(.60,.655,.71,.765,.82): pm([W(.17*u*(1-.10*max(0,(z-.705)/.19)),-.235-.055*(z-.52)/.45+.055*(u*.73)**2-.048,z+dz) for u in(-1,-.5,0,.5,1) for dz in(-.004,.004)],[(2*i+1,2*i,2*i+2,2*i+3) for i in range(4)],'cln')
    bar((0,-.12,.40),(0,-.30,.43),.07,.03,'cfr'); bar((0,-.30,.42),(0,-.315,.64),.07,.03,'cfr'); BK.extend(G[i0:])
    for s in(-1,1): bar((s*.24,.0,.42),(s*.30,-.01,.45),.05,.03,'cfr'); bar((s*.30,-.01,.44),(s*.30,-.01,.655),.045,.03,'cfr'); rb(*f(s*.30,.02),.67,.07,.25,.032,'blk',a,.012)
def rb(x,y,z,w,d,h,m,a=0,b=.0): G.append(box(x,y,z,w,d,h,M[m],b,(0,0,a)))
def rc(x,y,z,rad,h,m,rot=(0,0,0)): G.append(ocyl(x,y,z,rad,h,M[m],.002,rot,v=18))
def mic(x,y,z,a=0,s=1.25):      # 탁상 마이크: 둥근 받침 + 굽은 목 + 머리
    rc(x,y,z+.018*s,.075*s,.036*s,'blk'); rb(x+.05*s,y-.03*s,z+.04*s,.02,.02,.01,'redm'); P=[(0,0),(.005,.11),(.0,.2),(-.045,.28),(-.11,.33)]
    c,q=math.cos(R(a)),math.sin(R(a))
    for (u0,v0),(u1,v1) in zip(P,P[1:]):
        p,e=Vector((x+u0*s*c,y+u0*s*q,z+v0*s)),Vector((x+u1*s*c,y+u1*s*q,z+v1*s)); k=(e-p); o=ocyl(0,0,0,.011*s,k.length+.01,M['blk'],.001,v=10); o.location=(p+e)/2; o.rotation_euler=k.to_track_quat('Z','Y').to_euler(); G.append(o)
    G.append(ball(e.x,e.y,e.z,.034*s,M['blk']))
def clipb(x,y,z,a=0):           # 평가표 클립보드 + 펜
    q=R(a); f=lambda u,v:(x+u*math.cos(q)-v*math.sin(q),y+u*math.sin(q)+v*math.cos(q))
    rb(x,y,z+.008,.27,.37,.016,'clip',a,.003); rb(*f(0,-.012),z+.019,.235,.31,.005,'pap',a); rb(*f(0,.165),z+.027,.11,.035,.02,'steel',a)
    rb(*f(0,.115),z+.023,.2,.026,.003,'orgp',a); [rb(*f(-.03,.07-i*.036),z+.023,.13,.008,.003,'ink',a) or rb(*f(.075,.07-i*.036),z+.023,.028,.014,.003,'tl' if i%3 else 'redm',a) for i in range(6)]
    p=f(.18,.0); rc(*p,z+.012,.008,.15,'ink',(0,90,a+72))
def walkie(x,y,z,a=0,st=True):  # 무전기(충전 받침에 세움)
    rb(x,y,z+.03,.13,.11,.06,'key',a,.01); rb(x,y,z+.15,.075,.05,.2,'blk',a,.01); rc(x-.02,y,z+.31,.008,.14,'blk'); rb(x+.02*math.sin(R(a))*0,y-.027,z+.19,.05,.004,.045,'scrb',a); G.append(ball(x+.024,y,z+.26,.011,M['amb']))
def keyb(x,y,z,a=0): rb(x,y,z+.012,.44,.15,.022,'key',a,.004); [rb(x+(j-.0)*.052*math.sin(-R(a))*1,y+j*.052*math.cos(R(a)),z+.026,.4,.03,.006,'steel',a) for j in(-1,0,1)]
def tv(x,y,z,w,h,ax='x',m='scrb'):
    if ax=='x': G.extend([box(x,y,z,w+.08,.07,h+.08,M['blk'],.01),box(x,y-.045,z,w,.02,h,M[m],.002)])
    else: G.extend([box(x,y,z,.07,w+.08,h+.08,M['blk'],.01),box(x+.045,y,z,.02,w,h,M[m],.002)])
w = bpy.data.worlds.new('w'); sc = bpy.context.scene; sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.62, .68, .85, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .8
sc.render.engine = 'CYCLES'; sc.cycles.use_denoising = True; sc.cycles.samples = 48; sc.render.threads_mode = 'FIXED'; sc.render.threads = 2; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); sc.collection.objects.link(cam); sc.camera = cam; cd.type = 'ORTHO'
sun = bpy.data.lights.new('s', 'SUN'); sun.energy = 2.3; sun.angle = .15; so = bpy.data.objects.new('s', sun); sc.collection.objects.link(so)
def shot(n, az, el, at, span, W, H_):
    a, e = math.radians(az), math.radians(el); v = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), -math.sin(e))); cam.location = Vector(at) - v * 20; cam.rotation_euler = v.to_track_quat('-Z', 'Y').to_euler(); so.rotation_euler = Vector((v.x * .6 + .5, v.y * .6 + .1, -1.1)).to_track_quat('-Z', 'Y').to_euler()
    cd.ortho_scale = span; sc.render.resolution_x, sc.render.resolution_y = W, H_; sc.render.resolution_percentage = 100; sc.render.filepath = OUT + n + '.png'; bpy.ops.render.render(write_still=True); print('OK', n, flush=True)
ochair(0, 0, 0); C = list(G); k = 1.75      # 세로 1200px = 1.75
shot('chair-back', -24, 36, (0, 0, .62), k, 900, 1200)
for o in C: o.hide_render = o not in BK
shot('chair-back-f', -24, 36, (0, 0, .62), k, 900, 1200)
for o in C: o.hide_render = o.data.materials[0] is not M['cst']
shot('chair-seat', -24, 36, (0, 0, .62), k, 900, 1200)
for o in C: o.hide_render = False
shot('chair-front', 150, 30, (0, 0, .5), 1.35, 900, 1000)
for o in C: o.hide_render = True
desk(0, 0, 1.9, .8); tv(-.05, .2, 1.06, .62, .38); rb(-.05, .22, .8, .05, .05, .12, 'blk'); rb(-.05, .2, .772, .26, .15, .016, 'blk'); scr = bpy.data.materials.new('scr'); scr.use_nodes = True; nt = scr.node_tree; e_ = nt.nodes.new('ShaderNodeEmission'); t_ = nt.nodes.new('ShaderNodeTexImage'); t_.image = bpy.data.images.load(ROOT + '/taestep/media/firstin-v-floor-screens-a.jpg'); nt.links.new(t_.outputs[0], e_.inputs[0]); nt.links.new(e_.outputs[0], next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL').inputs[0])
q = pm([(-.05 + a * .31, .142, 1.06 + b * .19) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 2, 3)], 'scrb'); q.data.materials[0] = scr; u = q.data.uv_layers.new(name='u'); [setattr(u.data[i], 'uv', c) for i, c in enumerate(((.01, .34), (.99, .34), (.99, .99), (.01, .99)))]
keyb(-.05, -.14, .765, 0); mic(-.55, .12, .765, -90, 1.0); walkie(.55, .1, .765); clipb(.5, -.2, .765, -6)
shot('desk', -28, 34, (0, 0, .62), 2.5, 1300, 1000); os._exit(0)
