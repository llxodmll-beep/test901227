"""메인 메뉴 미니어처 — 실물 재질판(탄소섬유 · 가죽 · 솔질한 금속 · 유리 · 켜진 화면).
쓰는 법: v/bin/python tools/hub-mini/real.py <나올 폴더> [이름 …]   (환경 변수 PX · SPP · TURN 은 make.py 와 같다)
모양 도구는 make.py 의 앞부분(box · cyl · ball · tor · poly · group)을 그대로 쓴다."""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); exec(open(os.path.join(HERE, 'make.py'), encoding='utf8').read().split('\ndef deck()')[0])

# ── 재질 ──
def nodes(name, col, rough, metal=0, coat=0):
    m = mat(name, col, rough, metal, coat); t = m.node_tree; return m, t, t.nodes, t.nodes['Principled BSDF']
def coords(t, scale):
    c = t.nodes.new('ShaderNodeTexCoord'); p = t.nodes.new('ShaderNodeMapping'); p.inputs['Scale'].default_value = scale; t.links.new(c.outputs['Object'], p.inputs['Vector']); return p.outputs['Vector']
def bump(t, b, h, strength, dist=.02):
    n = t.nodes.new('ShaderNodeBump'); n.inputs['Strength'].default_value = strength; n.inputs['Distance'].default_value = dist; t.links.new(h, n.inputs['Height']); t.links.new(n.outputs['Normal'], b.inputs['Normal'])
def ramp(t, f, stops):
    r = t.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    while len(e) < len(stops): e.new(.5)
    for q, (p, c) in zip(e, stops): q.position = p; q.color = lin(c)
    t.links.new(f, r.inputs['Fac']); return r.outputs['Color']
def noise(t, v, scale, detail=6, rough=.55):
    n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail; n.inputs['Roughness'].default_value = rough; t.links.new(v, n.inputs['Vector']); return n.outputs['Fac']
def leather(name, dark, light):
    m, t, n, b = nodes(name, light, .46, 0, .18); v = coords(t, (1, 1, 1)); vo = n.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = 27; t.links.new(v, vo.inputs['Vector'])
    t.links.new(ramp(t, noise(t, v, 2.2), [(.32, dark), (.66, light)]), b.inputs['Base Color']); mx = n.new('ShaderNodeMath'); mx.operation = 'MINIMUM'; mx.inputs[1].default_value = .12; t.links.new(vo.outputs['Distance'], mx.inputs[0]); bump(t, b, mx.outputs[0], .34, .06); return m
def brushed(name, col, rough=.26, axis=(1.5, 60, 60)):
    m, t, n, b = nodes(name, col, rough, 1); f = noise(t, coords(t, axis), 3, 3); mr = n.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = rough-.08; mr.inputs['To Max'].default_value = rough+.16; t.links.new(f, mr.inputs['Value']); t.links.new(mr.outputs[0], b.inputs['Roughness']); bump(t, b, f, .10, .01); return m
def carbon(name):
    m, t, n, b = nodes(name, '2A2D31', .3, .35, 1); v = coords(t, (1, 1, 1)); r = n.new('ShaderNodeMapping'); r.inputs['Rotation'].default_value = (0, 0, R(45)); t.links.new(v, r.inputs['Vector'])
    c = n.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value = 17; c.inputs['Color1'].default_value = lin('24272B'); c.inputs['Color2'].default_value = lin('4C5157'); t.links.new(r.outputs[0], c.inputs['Vector']); t.links.new(c.outputs['Color'], b.inputs['Base Color']); bump(t, b, c.outputs['Fac'], .25, .02); return m
def pages(name):
    m, t, n, b = nodes(name, 'EDE4D0', .8); f = noise(t, coords(t, (.6, .6, 34)), 2.4, 3); t.links.new(ramp(t, f, [(.3, 'A99C82'), (.6, 'F3ECDC')]), b.inputs['Base Color']); bump(t, b, f, .5, .02); return m
def glass(name, col='0B0D12'):
    m, t, n, b = nodes(name, col, .03, .1, 1); b.inputs['Coat Roughness'].default_value = .0; b.inputs['Coat IOR'].default_value = 1.9; return m
def painted(name, col): return mat(name, col, .3, .0, 1)
def pal():
    global OR, CH, ST, DK, CB, PG, GL, LO, LG, RB, GO, LED, WP
    OR = painted('or', 'E9650F'); CH = mat('ch', '33373C', .5, 0, .2); ST = brushed('st', 'C9CCD0'); DK = brushed('dk', '6A6F76', .32); CB = carbon('cb'); PG = pages('pg'); GL = glass('gl'); RB = mat('rb', '1B1D20', .75)
    LO = leather('lo', 'A8400A', 'E8701E'); LG = leather('lg', '26292D', '474C53'); GO = brushed('go', 'E9C48A', .24); LED = mat('led', 'FF6410', .3, 0, 0, 4.2); WP = painted('wp', 'E9E7E1')

def fabric(name, col, dark, scale=34):
    m, t, n, b = nodes(name, col, .85); v = coords(t, (1, 1, 1)); w = []
    for a in ('X', 'Z'):
        q = n.new('ShaderNodeTexWave'); q.wave_type = 'BANDS'; q.bands_direction = a; q.inputs['Scale'].default_value = scale/6; q.inputs['Distortion'].default_value = .6; t.links.new(v, q.inputs['Vector']); w.append(q)
    mx = n.new('ShaderNodeMath'); mx.operation = 'MULTIPLY'; t.links.new(w[0].outputs['Fac'], mx.inputs[0]); t.links.new(w[1].outputs['Fac'], mx.inputs[1]); t.links.new(ramp(t, mx.outputs[0], [(.0, dark), (.45, col)]), b.inputs['Base Color']); bump(t, b, mx.outputs[0], .5, .03); b.inputs['Sheen Weight'].default_value = .3; return m
def clear(name, a=.045):
    m, t, n, b = nodes(name, 'D8E2E6', .04, 0, 1); b.inputs['Alpha'].default_value = a; return m
def lit(name, col, power): return mat(name, col, .4, 0, 0, power)

def screen(path):   # 상황판 그림 — 층 평면도 · 막대 · 선(글자는 넣지 않는다: 뜻 없는 글자 금지)
    from PIL import Image, ImageDraw, ImageFilter
    w, h = 1280, 800; im = Image.new('RGB', (w, h), (19, 23, 28)); d = ImageDraw.Draw(im); o, l, g = (255, 108, 18), (236, 233, 224), (92, 98, 106)
    d.rectangle((0, 0, w, 74), fill=(28, 32, 37)); d.rounded_rectangle((34, 24, 330, 50), 8, fill=o)
    for i in range(3): d.ellipse((1130+i*42, 26, 1154+i*42, 50), fill=o if i == 0 else g)
    d.rounded_rectangle((34, 104, 800, 764), 14, fill=(30, 35, 41), outline=(60, 66, 73), width=4)
    for a in [((90, 160), (744, 160)), ((744, 160), (744, 708)), ((744, 708), (90, 708)), ((90, 708), (90, 160)), ((90, 400), (330, 400)), ((330, 160), (330, 330)), ((330, 470), (330, 708)), ((520, 160), (520, 440)), ((520, 440), (744, 440)), ((520, 560), (520, 708))]: d.line(a, fill=l, width=15)
    p = [(420, 700), (420, 520), (430, 380), (430, 260)]; 
    for (x1, y1), (x2, y2) in zip(p, p[1:]):
        for k in range(0, 10, 2): d.line((x1+(x2-x1)*k/10, y1+(y2-y1)*k/10, x1+(x2-x1)*(k+1.1)/10, y1+(y2-y1)*(k+1.1)/10), fill=o, width=14)
    d.polygon([(650, 215), (700, 310), (600, 310)], fill=o); d.ellipse((396, 214, 464, 282), fill=o); d.ellipse((414, 232, 446, 264), fill=l)
    d.rounded_rectangle((834, 104, 1246, 420), 14, fill=(30, 35, 41), outline=(60, 66, 73), width=4)
    for i, v in enumerate((90, 150, 120, 205, 250)): d.rounded_rectangle((870+i*72, 396-v, 918+i*72, 396), 6, fill=o if i == 4 else (150, 155, 162))
    d.rounded_rectangle((834, 450, 1246, 764), 14, fill=(30, 35, 41), outline=(60, 66, 73), width=4); q = [(864, 716), (930, 660), (1000, 684), (1074, 590), (1146, 612), (1216, 500)]; d.line(q, fill=o, width=13, joint='curve'); d.ellipse((1196, 480, 1236, 520), fill=l)
    b = im.filter(ImageFilter.GaussianBlur(14)); Image.blend(im, b, .22).save(path)
def panel(x, y, z, sx, sz, img, power=1.5, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(x, y, z), rotation=(R(90+rot[0]), 0, 0)); o = bpy.context.object; o.scale = (sx, sz, 1); m, t, n, b = nodes('scr', '000000', .32, 0, .12); im = n.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(img); t.links.new(im.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = power; o.data.materials.append(m); return o

def deck():      # 교안: 불 켜진 상황판
    p = os.path.join(OUT, 'screen.png'); screen(p)
    parts = [box(0, 0, 0, 3.3, .2, 2.14, DK, .09), box(0, -.07, 0, 3.2, .14, 2.04, RB, .06), panel(0, -.146, .02, 3.02, 1.87, p, 1.5), box(0, .18, 0, 2.2, .22, 1.3, CH, .08), box(0, -.12, -1.0, .5, .06, .03, LED, .01)]
    for x in (-1.56, 1.56):
        for z in (-.98, .98): parts.append(cyl(x, -.145, z, .035, .03, ST, .008, (90, 0, 0)))
    group(parts, (0, 0, 1.78), (-7, 0, 0))
    box(0, .22, .52, .46, .15, 1.0, ST, .05, (-6, 0, 0)); box(0, .05, .07, 1.9, 1.15, .13, DK, .06); box(0, .05, .145, 1.62, .9, .02, RB, .01); box(0, -.5, .08, 1.1, .05, .035, LED, .01)
def drone():     # 드론: 탄소섬유 팔 · 도장한 몸체 · 짐벌 카메라 · 경광등
    b = box(0, 0, 1.13, 1.08, 1.66, .56, OR, .24); box(0, .02, .92, .92, 1.5, .2, CB, .08); box(0, .28, 1.44, .56, .66, .12, CB, .05); box(0, -.42, 1.405, .4, .36, .05, GL, .02); box(0, .8, 1.1, .5, .06, .2, RB, .02)
    for i in range(4): box(-.21+i*.14, .845, 1.1, .07, .03, .06, LED, .01)
    cyl(0, .28, 1.54, .17, .1, ST, .02); ball(0, .28, 1.62, .15, LED, (1, 1, .8))                        # 등
    cyl(0, -.62, .74, .09, .24, ST, .02); box(0, -.7, .62, .8, .14, .1, DK, .04)                                       # 짐벌
    for s in (-1, 1): box(s*.38, -.78, .46, .07, .24, .34, DK, .03)
    ball(0, -.80, .42, .33, CH); cyl(0, -1.08, .42, .27, .2, DK, .03, (90, 0, 0)); tor(0, -1.19, .42, .245, .035, OR, (90, 0, 0)); cyl(0, -1.18, .42, .2, .03, GL, .005, (90, 0, 0)); tor(0, -1.2, .42, .15, .012, ST, (90, 0, 0)); ball(0, -1.17, .42, .13, GL, (1, .6, 1)); ball(-.05, -1.25, .47, .026, WP)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx*1.12, sy*.98; a = math.degrees(math.atan2(y-sy*.4, x-sx*.3)); ln = math.hypot(x-sx*.3, y-sy*.4); cyl((x+sx*.3)/2, (y+sy*.4)/2, 1.08, .145, ln, CB, .01, (0, 90, a))
            cyl(sx*.52, sy*.55, 1.08, .19, .16, ST, .03, (0, 90, a)); cyl(x, y, 1.1, .29, .36, CH, .06); cyl(x, y, 1.33, .24, .14, ST, .03); tor(x, y, 1.24, .27, .032, OR); cyl(x, y, 1.45, .09, .12, DK, .02)
            r = 24*sx*sy+(40 if sx > 0 else 0)
            for k in (-1, 1):
                poly([(.05, -.09), (.26, -.2), (.68, -.16), (.8, -.02), (.7, .09), (.05, .09)], .04, CB, (x, y, 1.5), (90, 0, r+(180 if k < 0 else 0)), .012); c, q = math.cos(R(r))*k, math.sin(R(r))*k; box(x+c*.72, y+q*.72, 1.5, .17, .27, .055, OR, .025, (0, 0, r))
            cyl(x, y, .74, .05, .46, CB, .01); ball(x, y, .5, .1, RB); ball(x, y, .9, .09, LED)
def book(w, d, h, lea, tz, rz, x=0, emblem=False):
    c = .085; o = [box(0, 0, h/2-c/2, w, d, c, lea, .035), box(0, 0, -h/2+c/2, w, d, c, lea, .035), box(.05, 0, 0, w-.2, d-.16, h-c*2, PG, .015)]
    sp = cyl(-w/2+.03, 0, 0, h/2, d, lea, .03, (90, 0, 0)); sp.scale = (.5, 1, 1); o.append(sp)
    for y in (-.6, -.2, .2, .6): t = cyl(-w/2+.03, y*d/1.7, 0, h/2+.028, .075, lea, .025, (90, 0, 0)); t.scale = (.56, 1, 1); o.append(t)
    for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):                                                                  # 금속 모서리
        X, Y = sx*(w/2+.012), sy*(d/2+.012); q = .4 if sx > 0 else .3; pts = [(0, 0), (-sx*q, 0), (-sx*q*.55, -sy*q*.55), (0, -sy*q)]
        for z in (h/2+.002, -h/2-.002): o.append(poly(pts, .03, GO, (X, Y, z), (-90, 0, 0), .008))
        if sx > 0: o.append(box(X-.01, Y-sy*q/2, h/2-c/2, .03, q, c+.02, GO, .008))
        o.append(box(X-sx*q/2, Y-sy*.01, h/2-c/2, q, .03, c+.02, GO, .008))
    if emblem:                                                                                                          # 금속으로 박은 불꽃 무늬
        def curve(P, n=7):
            r = []
            for i in range(len(P)):
                a, b, c, e = (P[(i+k) % len(P)] for k in (-1, 0, 1, 2))
                for t in (k/n for k in range(n)): r.append(tuple(.5*(2*b[q]+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-e[q])*t*t+(3*b[q]-a[q]-3*c[q]+e[q])*t**3) for q in (0, 1)))
            return r
        fl = [(.06, .50), (.11, .30), (.25, .12), (.30, -.10), (.22, -.32), (.02, -.42), (-.20, -.33), (-.29, -.12), (-.23, .06), (-.15, .16), (-.11, .05), (-.04, .24)]; inn = [(.03, .10), (.09, -.02), (.14, -.16), (.09, -.29), (-.01, -.33), (-.11, -.27), (-.13, -.14), (-.06, -.04)]
        o += [poly(curve(fl), .05, GO, (.08, 0, h/2+.012), (-90, 0, 0), .012), poly(curve(inn), .06, lea, (.08, 0, h/2+.016), (-90, 0, 0), .008), tor(.08, 0, h/2+.004, .62, .024, GO)]
    return group(o, (x, 0, tz), (0, 0, rz))
def library():   # 자료실: 금속 모서리를 댄 가죽 교범
    book(2.7, 1.95, .62, LG, .33, 7); book(2.5, 1.8, .56, LO, .93, -9, .02); book(2.3, 1.66, .5, LG, 1.47, 5, 0, True)
    box(.35, -.98, 1.0, .16, .5, .02, OR, .006, (38, 0, -9))

def skins():     # 스킨: 실제 천 · 가죽 · 금속 견본을 고리로 묶은 부채
    tan, og = fabric('tan', 'B98A4E', '7C5628'), fabric('og', 'EC6A16', 'A63E06'); yl = lit('yl', 'E8D23A', .35); sv = brushed('sv', 'E4E7EA', .3, (40, 40, 40))
    for i, m in enumerate((ST, LG, tan, og)):
        p = [box(0, 0, 1.4, 1.05, .1, 2.7, m, .05)]; y = -.055
        if i == 3: p += [box(0, y, 1.5, 1.06, .03, .4, yl, .008), box(0, y-.012, 1.5, 1.065, .03, .2, sv, .008)]
        if i == 2: p += [box(0, y, 1.95, 1.06, .03, .34, yl, .008), box(0, y-.012, 1.95, 1.065, .03, .17, sv, .008)]
        for x in (-.45, .45):
            if i: p += [box(x, y+.002, .3+k*.2, .022, .02, .11, PG, .004) for k in range(12) if not (i == 3 and 1.25 < .3+k*.2 < 1.75) and not (i == 2 and 1.72 < .3+k*.2 < 2.18)]
        p.append(tor(0, y, .36, .15, .03, ST, (90, 0, 0))); group(p, (0, -.13*i, .1), (0, -(48-i*30)+3, 0))
    cyl(0, -.2, .46, .12, .75, ST, .03, (90, 0, 0)); cyl(0, -.6, .46, .2, .08, GO, .03, (90, 0, 0)); tor(0, -.66, .46, .12, .025, DK, (90, 0, 0))
def indoor():    # 지도: 층이 보이는 유리 건물 단면 + 진입 경로 + 위치 핀
    gl = clear('cg'); wl = painted('wl', 'D9D7D0'); fl = mat('fl', '8A8F96', .5, .2, .3); warm = lit('warm', 'FFC98A', 1.5)
    box(0, 0, .08, 3.1, 2.6, .16, DK, .06); box(0, -1.28, .09, 1.6, .05, .04, LED, .01)
    for i in range(3):
        z = .2+i*.86; box(0, 0, z, 2.6, 2.1, .1, fl, .03); box(0, -1.06, z, 2.62, .04, .1, OR if i == 0 else ST, .01)
        box(0, .98, z+.43, 2.5, .1, .78, wl, .02); box(-1.22, 0, z+.43, .1, 2.0, .78, wl, .02); box(-.35+i*.28, .45, z+.43, .08, 1.0, .78, wl, .02); box(-.8, .92, z+.5, .5, .03, .36, warm, .01); box(.62, .92, z+.5, .7, .03, .36, warm, .01)
        for q in ((1.24, -.98), (-1.22, -.98), (1.24, .96)): cyl(q[0], q[1], z+.43, .045, .8, ST, .01)
        box(1.26, 0, z+.43, .03, 1.9, .76, gl, .005); box(0, -1.0, z+.43, 2.4, .03, .76, gl, .005)
        for k in range(5): cyl(-.85+k*.36, -.45-(.1 if k % 2 else 0), z+.075, .085, .05, LED, .01)
    zt = .2+3*.86; box(-.75, .5, zt, 1.1, 1.1, .1, fl, .03)
    ball(.55, -.35, zt+.5, .58, OR); bpy.ops.mesh.primitive_cone_add(radius1=.02, radius2=.525, depth=1.08, vertices=96, location=(.55, -.35, zt-.3)); fin(bpy.context.object, OR); cyl(.55+.27, -.35-.46, zt+.57, .27, .14, ST, .04, (90, 0, 30)); cyl(.55+.29, -.35-.5, zt+.58, .17, .14, GL, .03, (90, 0, 30))
def star(r1, r2): return [((r1 if i % 2 == 0 else r2)*math.sin(R(i*36)), (r1 if i % 2 == 0 else r2)*math.cos(R(i*36))) for i in range(10)]
def ictc():      # 센터: 금속 메달과 받침대, 뒤에 솔질한 금속 막대
    box(0, .1, .13, 3.1, 1.9, .26, DK, .08); box(0, .1, .28, 2.86, 1.66, .05, RB, .02); box(0, -.87, .13, 1.5, .05, .04, LED, .01)
    for i, (h, m) in enumerate(((.8, ST), (1.35, ST), (2.0, OR))): box(-1.14+i*.56, .5, .3+h/2, .46, .5, h, m, .05); box(-1.14+i*.56, .5, .3+h+.005, .36, .4, .03, RB, .01)
    og = fabric('rib', 'EC6A16', 'A63E06'); p = []
    for k in (-1, 1): p += [poly([(0, 0), (k*.42, 0), (k*.62, 1.15), (k*.2, 1.15)], .06, og, (0, .05+k*.03, .5), bev=.01), poly([(k*.12, 0), (k*.2, 0), (k*.4, 1.15), (k*.32, 1.15)], .075, WP, (0, .05+k*.03, .5), bev=.005)]
    p += [cyl(0, 0, 0, .8, .18, GO, .05, (90, 0, 0)), tor(0, -.08, 0, .7, .055, GO, (90, 0, 0)), cyl(0, -.085, 0, .6, .04, brushed('go2', 'B98A3E', .35, (50, 50, 50)), .01, (90, 0, 0)), poly(star(.5, .21), .14, GO, (0, -.14, 0), bev=.035), tor(0, 0, .84, .11, .035, GO, (0, 0, 0))]
    p += [ball(.7*math.cos(R(a)), -.12, .7*math.sin(R(a)), .035, GO) for a in range(0, 360, 20)]
    group(p, (.86, -.42, 1.02), (-6, 0, 0), .9)
def doc():       # 문서: 서류가 든 가죽 결재판 · 금속 집게 · 만년필
    p = [box(0, .1, 0, 2.5, .14, 3.1, LO, .07), box(0, .02, 0, 2.12, .04, 2.82, LG, .02)]
    for i, r in enumerate((3.2, -1.6, 0)): p.append(box(.02*i, -.03-i*.035, -.12, 1.86, .03, 2.44, PG if i < 2 else WP, .006, (0, r, 0)))
    p += [box(-.42, -.125, .66, .8, .012, .13, OR, .003)]+[box(0 if j % 3 else -.12, -.125, .38-j*.2, 1.5 if j % 3 else 1.26, .012, .055, mat('ink', '8D9096', .8), .003) for j in range(6)]+[box(.48, -.125, -1.05, .62, .012, .34, mat('ln', 'C9C6BD', .8), .003), poly([(.32, -1.1), (.44, -.94), (.5, -1.12), (.62, -.95), (.7, -1.06), (.7, -1.1), (.61, -1.0), (.5, -1.17), (.43, -1.0)], .02, OR, (-.02, -.135, 0), bev=.002)]
    p += [box(0, -.1, 1.3, 1.15, .2, .26, ST, .05), box(0, -.16, 1.44, .56, .16, .2, ST, .06), cyl(0, -.2, 1.46, .07, .18, DK, .02, (90, 0, 0))]
    for x in (-1, 1):
        for z in (-1, 1): p.append(poly([(0, 0), (-x*.34, 0), (0, -z*.34)], .19, GO, (x*1.27, .1, z*1.57), bev=.02))
    group(p, (0, 0, 1.6), (-9, 0, 0))
    group([cyl(0, 0, 0, .085, 1.5, CH, .03), cyl(0, 0, .28, .092, .06, GO, .01), cyl(0, 0, .74, .08, .06, GO, .02), box(0, -.1, .5, .04, .03, .46, GO, .01)], (1.32, -.5, 1.05), (-14, 14, 0)); bpy.ops.mesh.primitive_cone_add(radius1=.085, radius2=.012, depth=.3, vertices=48)
    c = fin(bpy.context.object, GO); c.rotation_euler = (R(180-14), R(14), 0); c.location = (1.32-.218, -.5-.21, 1.05-.85)
def send():      # 전송: 현장용 태블릿과 무전기
    p = os.path.join(OUT, 'screen2.png'); from PIL import Image, ImageDraw
    im = Image.new('RGB', (900, 640), (24, 28, 34)); d = ImageDraw.Draw(im); o, l = (255, 108, 18), (236, 233, 224)
    for y, c, s1 in ((215, o, 1), (430, l, -1)):
        q = [(170, y-38), (560, y-38), (560, y-105), (735, y), (560, y+105), (560, y+38), (170, y+38)]; d.polygon([(x if s1 > 0 else 905-x, z) for x, z in q], fill=c)
    im.save(p)
    a = [box(0, 0, 0, 2.7, .26, 2.0, CH, .14), box(0, -.06, 0, 2.5, .2, 1.8, DK, .06), panel(0, -.165, 0, 2.2, 1.56, p, 1.5)]
    for x in (-1.28, 1.28):
        for z in (-.92, .92): a.append(box(x, 0, z, .36, .34, .36, OR, .12))
    group(a, (-.35, .35, 1.25), (-8, 0, 0))
    r = [box(0, 0, 0, .82, .5, 1.7, CH, .13), box(0, -.25, -.44, .6, .06, .56, RB, .04), box(0, -.02, -.95, .84, .52, .2, OR, .08), cyl(-.24, .02, 1.42, .075, 1.3, RB, .05), cyl(-.24, .02, .92, .11, .16, ST, .02), cyl(.2, 0, .93, .13, .2, OR, .03), box(0, -.255, .4, .58, .04, .36, GL, .02), box(-.1, -.28, .43, .28, .02, .07, LED, .004), box(-.44, 0, .25, .08, .3, .55, OR, .04), box(.1, -.28, .32, .3, .02, .04, WP, .004)]
    for i in range(6): r.append(box(0, -.285, -.25-i*.08, .46, .03, .03, ST, .008))
    group(r, (1.35, -.55, 1.08), (-4, 0, 6))
def note():      # 회의록: 금속 망 마이크
    ch = brushed('mch', 'DADDE1', .2, (3, 3, 40)); bpy.ops.mesh.primitive_uv_sphere_add(radius=.86, segments=30, ring_count=18, location=(0, 0, 2.2)); o = bpy.context.object; o.scale = (1, .84, 1.24); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(ST); w = o.modifiers.new('w', 'WIREFRAME'); w.thickness = .05; w.use_even_offset = True
    ball(0, 0, 2.2, .78, RB, (1, .84, 1.24)); tor(0, 0, 2.2, .87, .085, ch, (90, 0, 0)).scale = (1, 1.24, 1); tor(0, 0, 2.2, .87, .06, ch, (90, 0, 90)).scale = (.84, 1.24, 1)
    cyl(0, 0, 2.2, .9, .24, OR, .05).scale = (1, .86, 1); 
    for z in (2.33, 2.07): tor(0, 0, z, .89, .03, GO).scale = (1, .86, 1)
    box(0, -.79, 2.2, .3, .05, .13, LED, .02); cyl(0, 0, 1.06, .52, .5, ch, .1).scale = (1, .9, 1); cyl(0, 0, .72, .3, .3, DK, .04); cyl(0, 0, .46, .13, .5, ST, .02)
    cyl(0, 0, .13, 1.02, .26, DK, .09); tor(0, 0, .25, .84, .03, LED); cyl(0, 0, .27, .6, .06, RB, .02)
def home():      # 홈: 불 켜진 작은 집(금속 지붕)
    wl = painted('wl', 'DAD7CF'); warm = lit('warm', 'FFB868', 2.6); box(0, 0, .1, 3.0, 2.5, .2, DK, .08); box(0, .05, .95, 2.0, 1.7, 1.5, wl, .05); poly([(-1.0, 0), (1.0, 0), (0, .95)], 1.68, wl, (0, .05, 1.68), bev=.02)
    for k in (-1, 1): box(k*.68, .05, 2.2, 1.78, 2.12, .16, OR, .05, (0, k*43.5, 0)); [box(k*(.68+.02), -.8+j*.42, 2.29, 1.74, .035, .05, OR, .01, (0, k*43.5, 0)) for j in range(5)]
    box(0, .05, 2.86, .34, 2.14, .1, ST, .04); box(.62, .4, 2.55, .32, .32, .75, LG, .04); box(.62, .4, 2.94, .4, .4, .07, ST, .02)
    box(-.38, -.82, .78, .7, .08, 1.2, ST, .03); box(-.38, -.86, .76, .56, .08, 1.08, LG, .03); ball(-.18, -.93, .76, .05, GO); box(.48, -.82, 1.08, .68, .08, .68, ST, .03); box(.48, -.85, 1.08, .56, .06, .56, warm, .01); box(.48, -.9, 1.08, .04, .04, .58, ST, .005); box(.48, -.9, 1.08, .58, .04, .04, ST, .005); cyl(0, -.82, 2.1, .2, .08, ST, .02, (90, 0, 0)); cyl(0, -.86, 2.1, .15, .05, warm, .01, (90, 0, 0)); box(-.38, -1.06, .24, .8, .4, .1, ST, .03)

ITEMS = dict(skins=(skins, -14, 24), indoor=(indoor, -32, 28), ictc=(ictc, -20, 24), doc=(doc, -20, 22), send=(send, -14, 24), note=(note, -20, 22), home=(home, -30, 26), deck=(deck, -22, 22), drone=(drone, -30, 32), library=(library, -34, 38))
def light(loc, sx, sy, power, col=(1, 1, 1), at=(0, 0, 1.1)):
    l = bpy.data.lights.new('l', 'AREA'); l.shape = 'RECTANGLE'; l.size = sx; l.size_y = sy; l.energy = power; l.color = col; o = bpy.data.objects.new('l', l); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(at)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
for k, (f, yaw, el) in ITEMS.items():
    if ONLY and k not in ONLY: continue
    if os.path.exists(os.path.join(OUT, f'{k}.png')) and os.environ.get('SKIP'): continue
    reset(); pal(); f(); sc = bpy.context.scene; bpy.context.view_layer.update()
    root = [o for o in sc.objects if o.parent is None]; bpy.ops.object.empty_add(); e = bpy.context.object
    for o in root: o.parent = e
    e.rotation_euler = (0, 0, R(yaw)); bpy.context.view_layer.update()
    # 스튜디오: 위 큰 소프트박스 · 왼쪽 키 · 뒤 양쪽 테두리 빛(어두운 화면에서 윤곽이 살게) · 앞 채움
    light((-1, -1.5, 7), 5, 4, 420); light((-6.5, -2.4, 3.6), 1.4, 5, 420); light((5.5, 4, 3.2), 1.0, 5, 900, (1, .74, .48)); light((-5, 4.5, 3.5), 1.0, 5, 700, (.96, .98, 1)); light((3.5, -6, 2.2), 4, 2, 170)
    wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes['Background']; bg.inputs[0].default_value = (.62, .64, .68, 1); bg.inputs[1].default_value = .42
    cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 85
    N = int(os.environ.get('TURN', 0)); angs = [max(yaw, -10 if k in ('deck', 'doc', 'send') else -90)+42*math.sin(math.pi*(j/(N-1)-.5)) for j in range(N)] if N > 1 else [yaw]
    dv = Vector((0, -math.cos(R(el)), math.sin(R(el)))); cam.rotation_euler = (-dv).to_track_quat('-Z', 'Y').to_euler(); q = cam.rotation_euler.to_matrix(); rx, uy = q @ Vector((1, 0, 0)), q @ Vector((0, 1, 0)); xs, ys = [], []
    for a in angs[::4]+[angs[-1]]:
        e.rotation_euler = (0, 0, R(a)); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
        for o in sc.objects:
            if o.type == 'MESH':
                ev = o.evaluated_get(dg)
                for v in ev.data.vertices: p = ev.matrix_world @ v.co; xs.append(p.dot(rx)); ys.append(p.dot(uy))
    span = max(max(xs)-min(xs), max(ys)-min(ys)); ctr = rx*((max(xs)+min(xs))/2)+uy*((max(ys)+min(ys))/2)
    cam.location = ctr+dv*(span*1.1*85/36+1.2); r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = int(os.environ.get('SPP', 160)); sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'; r.use_persistent_data = True
    r.resolution_x = r.resolution_y = int(os.environ.get('PX', 640)); r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'
    sc.view_settings.view_transform = 'Filmic'; sc.view_settings.look = 'High Contrast'; sc.view_settings.exposure = float(os.environ.get('EV', .35))
    for j, a in enumerate(angs):
        e.rotation_euler = (0, 0, R(a)); r.filepath = os.path.join(OUT, f'{k}-{j:02d}.png' if N > 1 else k+'.png'); bpy.ops.render.render(write_still=True)
