"""메인 메뉴 미니어처 — 불씨를 품은 유물판(2026-12-30 사용자 요청 「신비로우면서 유니크하며 매력적이게」).
받침대 없이 빛 고리 위에 떠 있는 검은 유리(흑요석) · 수정 · 속에서 타는 불씨. 메인의 불꽃 구체(자비스)와 같은 식구로 보이게 한다.
쓰는 법: real.py 와 같다. 도는 판(TURN)에서는 물건이 좌우로 도는 동안 고리(SPIN)가 따로 돈다."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); exec(open(os.path.join(HERE, 'lab.py'), encoding='utf8').read().split('\nITEMS = ')[0])
_pal2 = pal; SPIN = []
def pal():
    global OB, VE, MO, EM, CR, CS, CO, HL, IV
    _pal2(); SPIN.clear(); OB = mat('ob', '0B0C0E', .12, .15, 1); VE = vein('ve'); MO = molten('mo'); EM = mat('em', 'FF5A0C', .3, 0, 0, 3.0); HL = mat('hl', 'FFD9A8', .3, 0, 0, 2.6); IV = mat('iv', 'F4EFE6', .25, 0, .8, .25)
    CR = crystal('cr', 'DCE4E8', .10, .72, 'FFD2A0', .5); CS = crystal('cs', '15181B', .55, .95, 'FF7A24', .9); CO = crystal('co', 'FF7A1C', .28, .85, 'FFB060', 1.3)
def crystal(name, col, a0, a1, rim, k):          # 수정: 정면은 비치고 가장자리로 갈수록 빛을 머금는다
    m, t, n, b = nodes(name, col, .05, 0, 1); lw = n.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .45
    mr = n.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = a0; mr.inputs['To Max'].default_value = a1; t.links.new(lw.outputs['Facing'], mr.inputs['Value']); t.links.new(mr.outputs[0], b.inputs['Alpha'])
    p = n.new('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = 3; t.links.new(lw.outputs['Facing'], p.inputs[0]); q = n.new('ShaderNodeMath'); q.operation = 'MULTIPLY'; q.inputs[1].default_value = k; t.links.new(p.outputs[0], q.inputs[0])
    b.inputs['Emission Color'].default_value = lin(rim); t.links.new(q.outputs[0], b.inputs['Emission Strength']); return m
def vein(name, s=1.7, w=.035):                    # 흑요석: 갈라진 틈으로 속불이 샌다
    m, t, n, b = nodes(name, '0D0E10', .16, .1, 1); vo = n.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = s; t.links.new(coords(t, (1, 1, 1)), vo.inputs['Vector'])
    t.links.new(ramp(t, vo.outputs['Distance'], [(0, 'FFB45A'), (w*.45, 'FF5208'), (w*1.6, '2A0A02'), (w*3, '000000')]), b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 3.2; return m
def molten(name):                                 # 속불: 아래는 밝고 위로 갈수록 붉다
    m, t, n, b = nodes(name, '200400', .5); tc = n.new('ShaderNodeTexCoord'); sx = n.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Generated'], sx.inputs[0]); f = noise(t, tc.outputs['Generated'], 4.5, 3)
    ad = n.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = .55; t.links.new(f, ad.inputs[0]); t.links.new(sx.outputs['Z'], ad.inputs[2])
    t.links.new(ramp(t, ad.outputs[0], [(.22, 'FFE9BC'), (.5, 'FF9A2E'), (.82, 'FF4A06'), (1.0, 'C02400')]), b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 2.7; return m
def arc(r, t, a0, a1, m, z=0, tilt=(0, 0, 0), loc=(0, 0, 0)):   # 끊어진 고리 한 토막
    c = bpy.data.curves.new('a', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = t; c.bevel_resolution = 6; c.use_fill_caps = True; s = c.splines.new('POLY'); n = max(8, int(abs(a1-a0)/3)); s.points.add(n)
    for i in range(n+1): a = R(a0+(a1-a0)*i/n); s.points[i].co = (r*math.cos(a), r*math.sin(a), z, 1)
    o = bpy.data.objects.new('a', c); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active = o; [q.select_set(False) for q in bpy.context.selected_objects]; o.select_set(True); bpy.ops.object.convert(target='MESH'); o = bpy.context.object
    o.location = loc; o.rotation_euler = [R(a) for a in tilt]; return fin(o, m)
def halo(r=1.3, z=.12, k=1):                      # 떠 있게 하는 빛 고리: 끊어진 검은 고리 + 가는 불빛 + 눈금(천천히 돈다)
    p = [arc(r, .062, a+7, a+113, OB, z) for a in (0, 120, 240)]+[arc(r*.985, .018, a+9, a+111, EM, z+.058) for a in (0, 120, 240)]
    p += [box(r*math.cos(R(a)), r*math.sin(R(a)), z, .1, .1, .1, HL, .02, (0, 0, a)) for a in (0, 120, 240)]
    SPIN.append((group(p), 60*k)); q = [arc(r*.74, .014, a, a+58, L2, z-.02) for a in (10, 100, 190, 280)]; SPIN.append((group(q), -90*k)); tor(0, 0, z-.03, r*.45, .012, L1); ball(0, 0, z-.02, .07, HL, (1, 1, .5))
def loft(rs, m, seg=40):                          # rs = [(z, 반지름, x 치우침, y 치우침)]
    vs, fs = [], []
    for z, r, x, y in rs: vs += [(x+r*math.cos(2*math.pi*k/seg), y+r*math.sin(2*math.pi*k/seg), z) for k in range(seg)]
    for i in range(len(rs)-1): fs += [(i*seg+k, i*seg+(k+1) % seg, (i+1)*seg+(k+1) % seg, (i+1)*seg+k) for k in range(seg)]
    fs += [tuple(range(seg-1, -1, -1)), tuple((len(rs)-1)*seg+k for k in range(seg))]; me = bpy.data.meshes.new('l'); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new('l', me); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active = o; return fin(o, m)
def flame(x, y, z, h, w, sw=.16, m=None, lean=0):
    pf = [(0, .30), (.06, .62), (.16, .92), (.28, 1), (.42, .86), (.56, .62), (.7, .40), (.83, .21), (.93, .09), (1, .01)]
    return loft([(z+u*h, max(.004, q*w), x+math.sin(u*5.2+lean)*sw*u+lean*.1*u, y+math.cos(u*4+lean)*sw*.4*u) for u, q in pf], m or MO)
def fire(x, y, z, h, w): return [flame(x, y, z, h, w), flame(x-w*.72, y+.02, z, h*.56, w*.5, .12, EM, 2.4), flame(x+w*.74, y-.02, z, h*.46, w*.46, .12, EM, .6)]
def gem(x, y, z, r, h, m, n=6, rot=0, top=.55):   # 깎은 결정
    vs = [(x+r*math.cos(R(rot+k*360/n)), y+r*math.sin(R(rot+k*360/n)), z+h*top) for k in range(n)]; vs += [(x+r*.9*math.cos(R(rot+k*360/n)), y+r*.9*math.sin(R(rot+k*360/n)), z+.0) for k in range(n)]+[(x, y, z+h)]
    fs = [(k, (k+1) % n, 2*n) for k in range(n)]+[(n+k, n+(k+1) % n, (k+1) % n, k) for k in range(n)]+[tuple(range(2*n-1, n-1, -1))]; me = bpy.data.meshes.new('g'); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new('g', me); bpy.context.collection.objects.link(o); return fin(o, m, .02, 3, False)

def deck():      # 교안: 떠 있는 검은 유리 상황판 — 평면도가 속불로 그어져 있고 진입 경로가 앞으로 떠오른다
    halo(1.25); p = [box(0, 0, 0, 3.2, .16, 2.0, OB, .1), box(0, -.09, 0, 3.0, .02, 1.8, CS, .06)]+frame(0, -.09, 0, 3.12, 1.92, EM, .028, .03); y = -.13
    p += stroke([(-1.3, -.7), (-1.3, .72), (.36, .72), (.36, -.7), (-1.3, -.7)], y, IV, .06)+stroke([(-1.3, .02), (-.74, .02)], y, IV, .05)+stroke([(-.24, .72), (-.24, .2), (.36, .2)], y, IV, .05)+stroke([(-.24, -.7), (-.24, -.3), (.36, -.3)], y, IV, .05)
    for i, h in enumerate((.42, .7, 1.05, 1.42)): p.append(box(.66+i*.24, y-.02, -.7+h/2, .15, .08, h, MO if i == 3 else CR, .02))
    p += stroke([(-.5, -.62), (-.5, .34)], y-.18, EM, .09, .06)+[ball(-.5, y-.2, .42, .17, MO), arc(.29, .018, 0, 360, HL, 0, (90, 0, 0), (-.5, y-.2, .42))]
    group(p, (0, 0, 1.72), (-8, 0, 0))
def drone():     # 드론: 흑요석 몸체 틈으로 속불이 새고, 날개는 빛 고리로 돈다
    ball(0, 0, 1.08, .92, OB, (.86, 1.2, .42)); ball(0, .04, 1.2, .8, MO, (.84, 1.16, .52)); tor(0, 0, 1.12, .88, .05, OB).scale = (.88, 1.22, 1); cyl(0, .08, 1.6, .44, .14, OB, .05).scale = (.9, 1.25, 1); tor(0, .08, 1.68, .3, .035, HL).scale = (.9, 1.25, 1); box(0, .62, 1.52, .5, .5, .1, OB, .04, (-24, 0, 0))
    ball(0, -1.04, .9, .34, OB); ball(0, -1.22, .88, .22, HL, (1, .7, 1)); tor(0, -1.26, .88, .26, .04, TI, (90, 0, 0))
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx*1.3, sy*1.12; a = math.degrees(math.atan2(y-sy*.3, x-sx*.3)); ln = math.hypot(x-sx*.3, y-sy*.3); box((x+sx*.3)/2, (y+sy*.3)/2, 1.1, ln, .28, .17, OB, .06, (0, 0, a)); box((x+sx*.4)/2, (y+sy*.4)/2, 1.175, ln*.6, .07, .03, EM, .006, (0, 0, a))
            tor(x, y, 1.2, .68, .09, OB); tor(x, y, 1.28, .68, .045, EM); cyl(x, y, 1.16, .16, .24, TI, .04); ball(x, y, 1.32, .09, HL)
            SPIN.append((group([arc(.18+i*.13, .022-.003*i, 20+i*26+c, 88+i*26+c, (HL, EM, L2, L2)[i], 0) for i in range(4) for c in (0, 180)], (x, y, 1.23)), 300*sx*sy))
def library():   # 자료실: 펼친 책에서 불꽃이 솟는다
    halo(1.35); g = []
    for s in (-1, 1):
        w = [(0, 0), (s*.35, .2), (s*.8, .24), (s*1.3, .1), (s*1.36, .02)]; 
        for i in range(4): d = .055*i; g.append(poly([(x*(1-.012*i), z+.12+d) for x, z in w]+[(x*(1-.012*i), z+.08+d) for x, z in reversed(w)], 1.86, IV if i < 3 else CR, bev=.008))
        g += [poly([(x*1.07, z+.05) for x, z in w]+[(x*1.07, z-.05) for x, z in reversed(w)], 2.06, OB, bev=.02), box(s*1.44, 0, .02, .03, 2.04, .06, EM, .008)]
        for j in range(4): g.append(box(s*.86, -.62+j*.3, .47-.0*j, .62 if j % 2 else .74, .05, .02, EM if j == 0 else GF, .004, (0, s*5, 0)))
    g.append(cyl(0, 0, .0, .09, 2.06, EM, .02, (90, 0, 0))); group(g, (0, 0, .62), (14, 0, 0)); fire(0, .1, 1.0, 1.75, .42); tor(0, .1, 1.18, .62, .016, HL); SPIN.append((group([arc(.86, .014, a, a+70, EM, 0) for a in (0, 120, 240)], (0, .1, 1.5), (12, 0, 0)), 120))
def skins():     # 스킨: 서로 다른 결의 결정 날 다섯 장이 부채처럼 펼쳐진다
    halo(1.1); ms = (TI, CR, VE, CO, MO); es = (HL, HL, EM, HL, EM)
    for i, m in enumerate(ms):
        b = [(-.3, .5), (-.44, 1.5), (-.36, 2.3), (0, 2.72), (.36, 2.3), (.44, 1.5), (.3, .5), (0, .3)]; o = [poly(b, .1, m, bev=.03)]+[arc(.02, .018, 0, 1, es[i])]*0
        o += stroke([(x*1.0, z) for x, z in b]+[b[0]], 0, OB if m is MO else es[i], .028, .12); group(o, (0, -.15*i+.3, .1), (0, -52+i*26, 0))
    ball(0, -.45, .42, .24, OB); tor(0, -.6, .42, .19, .03, EM, (90, 0, 0)); ball(0, -.66, .42, .11, MO)
def indoor():    # 지도: 층마다 빛이 도는 수정 건물 위에 불씨를 품은 위치 핀이 떠 있다
    halo(1.55, .08); w, d = .98, .78
    for i in range(4):
        z = .42+i*.56; box(0, 0, z, 2*w, 2*d, .09, OB, .02)
        for s in (-1, 1): box(0, s*d, z+.02, 2*w, .035, .035, EM, .008); box(s*w, 0, z+.02, .035, 2*d, .035, EM, .008)
    box(0, 0, 1.27, 2*w-.04, 2*d-.04, 1.66, CR, .02)
    for k, (x, y, z) in enumerate(((-.6, -.3, .55), (-.1, -.3, .55), (.3, -.3, .8), (.3, -.1, 1.15), (.1, 0, 1.6))): ball(x, y, z, .085, HL)
    zt = 2.1; ball(0, 0, zt+1.02, .5, CO); bpy.ops.mesh.primitive_cone_add(radius1=.015, radius2=.445, depth=.86, vertices=96, location=(0, 0, zt+.4)); fin(bpy.context.object, MO); ball(0, 0, zt+1.02, .34, MO); ball(0, -.0, zt+1.02, .13, HL); tor(0, 0, zt+1.02, .56, .03, EM, (68, 0, 20)); SPIN.append((group([arc(.72, .016, 0, 130, HL, 0), arc(.72, .016, 180, 310, HL, 0)], (0, 0, zt+1.02), (24, 0, 0)), 180))
def ictc():      # 센터: 불씨 결정 막대와 확인 표시를 품은 인장 — 바깥 고리가 돈다
    halo(1.45)
    for i, h in enumerate((.95, 1.5, 2.15)): x = -1.12+i*.5; gem(x, .45, .3, .25, h, (CR, CR, MO)[i], 6, 15, .84)
    p = [cyl(0, .03, 0, .84, .16, OB, .05, (90, 0, 0)), cyl(0, -.06, 0, .7, .03, CS, .01, (90, 0, 0)), tor(0, -.07, 0, .74, .032, EM, (90, 0, 0))]
    p += [poly([(-.42, .02), (-.27, .17), (-.08, -.03), (.32, .38), (.46, .22), (-.08, -.33)], .14, IV, (0, -.12, 0), bev=.02)]
    g = group(p, (.62, -.5, 1.18), (-6, 0, 0)); h = group([arc(.99, .045, a+6, a+84, OB, 0) for a in (0, 90, 180, 270)]+[arc(.99, .016, a+8, a+82, HL, .045) for a in (0, 90, 180, 270)]); e = group([h], (.62, -.5, 1.18), (84, 0, 0)); SPIN.append((h, 90))
def doc():       # 문서: 떠 있는 유리 문서 세 겹, 앞장에 속불로 쓴 글줄과 날개 펜
    halo(1.2)
    for i, (x, y, z, r) in enumerate(((.34, .52, .16, 7), (.16, .26, .06, 3))): group([box(0, 0, 0, 2.0, .05, 2.6, CO if i == 0 else CR, .03)]+frame(0, 0, 0, 2.0, 2.6, EM if i == 0 else HL, .024, .07), (x, y, 1.78+z), (-8, r, 0))
    p = [box(0, 0, 0, 2.05, .1, 2.66, OB, .06), box(0, -.055, 0, 1.92, .02, 2.52, CS, .03)]+frame(0, -.05, 0, 2.0, 2.6, EM, .026, .03); y = -.09
    p += [box(-.4, y, .94, .96, .03, .17, MO, .02)]+[box(-.84+w/2, y, .56-j*.27, w, .03, .085, IV, .015) for j, w in enumerate((1.68, 1.5, 1.68, 1.1))]+[ball(.5, y-.02, -.82, .26, MO, (1, .3, 1)), tor(.5, y-.02, -.82, .36, .022, HL, (90, 0, 0))]+[box(-.84+w/2, y, -.7-j*.24, w, .03, .07, TI, .015) for j, w in enumerate((.8, .6))]
    group(p, (0, 0, 1.78), (-8, 0, 0))
    f = [(0, -.95), (.05, -.6), (.24, -.2), (.3, .35), (.2, .8), (0, 1.15), (-.1, .7), (-.15, .2), (-.1, -.3), (-.03, -.6)]; group([poly(f, .05, IV, bev=.015)]+stroke([(0, -1.05), (.03, -.4), (.04, .3), (.02, .95)], -.035, EM, .032, .03)+[ball(0, 0, -1.08, .07, HL)], (1.22, -.6, 1.2), (-10, 22, -8))
def send():      # 전송: 빛의 문을 뚫고 날아가는 종이비행기
    halo(1.15); po = [arc(1.12, .075, a+5, a+115, OB, 0) for a in (0, 120, 240)]+[arc(1.03, .026, 0, 360, EM, 0)]; h = group(po); group([h], (-.28, .3, 1.62), (90, 0, 62)); SPIN.append((h, 60)); h2 = group([arc(.82, .014, a, a+66, HL, 0) for a in (0, 120, 240)]); group([h2], (-.28, .3, 1.62), (90, 0, 62)); SPIN.append((h2, -120))
    def tri(v, m, th=.035): me = bpy.data.meshes.new('t'); me.from_pydata(v, [], [(0, 1, 2)]); me.update(); o = bpy.data.objects.new('t', me); bpy.context.collection.objects.link(o); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = th; s.offset = 0; o.data.materials.append(m); return o
    n = (1.5, 0, .12); k = (-.72, 0, -.42); p = [tri([n, (-1.05, .95, .2), (-.8, .16, .08)], IV), tri([n, (-1.05, -.95, .2), (-.8, -.16, .08)], IV), tri([n, (-.8, .16, .08), k], MO), tri([n, (-.8, -.16, .08), k], MO)]
    group(p, (.5, -.32, 1.72), (12, -20, -28), 1.02)
    for i, (dy, dz, l) in enumerate(((.0, 0, 1.3), (.3, .1, .85), (-.3, .05, .95))): group([cyl(-1.0-l/2, dy, dz-.02, .028, l, (HL, EM, EM)[i], .01, (0, 90, 0))], (.5, -.32, 1.72), (12, -20, -28))
def note():      # 회의록: 수정 마이크 속에서 목소리가 불꽃으로 탄다
    halo(1.15); r, t, b = .62, 2.62, 1.72; ball(0, 0, t, r, CR); cyl(0, 0, (t+b)/2, r, t-b, CR, .004); ball(0, 0, b, r, OB); fire(0, 0, 1.78, 1.18, .27)
    for i in range(4): z = b+.2+i*.3; q = r if z < t else math.sqrt(max(.01, r*r-(z-t)**2)); tor(0, 0, z, q+.005, .026, OB)
    for k in range(4): tor(0, 0, t, r, .022, OB, (90, 0, k*45)).scale = (1, 1, 1)
    tor(0, 0, b, r+.02, .06, EM); n = 26; pt = [(-.92, 2.2)]+[(.92*math.cos(R(180+k*180/n)), 1.74+.92*math.sin(R(180+k*180/n))) for k in range(n+1)]+[(.92, 2.2)]
    for (x1, z1), (x2, z2) in zip(pt, pt[1:]): cyl((x1+x2)/2, 0, (z1+z2)/2, .075, math.hypot(x2-x1, z2-z1)+.02, OB, .004, (0, math.degrees(math.atan2(x2-x1, z2-z1)), 0), 24)
    for x in (-.92, .92): ball(x, 0, 2.2, .1, HL)
    cyl(0, 0, .56, .085, .56, TI, .02)
    for q, m in ((1.22, EM), (1.5, L2)):
        for s in (0, 180): arc(q, .03 if q < 1.3 else .022, s-24, s+24, m, 0, (90, 0, 0), (0, 0, 2.3))
def home():      # 홈: 창마다 불이 켜진 수정 집
    halo(1.5); w, d = .9, .75; box(0, 0, .36, 2*w+.12, 2*d+.12, .1, OB, .03); fire(0, .05, .45, 1.15, .3)
    for sy in (-1, 1): poly([(-w, .4), (w, .4), (w, 1.45), (0, 2.25), (-w, 1.45)], .04, CR, (0, sy*d, 0), bev=.004); group(stroke([(-w, .4), (-w, 1.45), (0, 2.25), (w, 1.45), (w, .4), (-w, .4)], 0, EM, .055, .06), (0, sy*d, 0))
    for k in (-1, 1): box(k*.54, 0, 1.95, 1.5, 2*d+.34, .11, GF, .04, (0, k*41.6, 0)); box(k*.54, -d-.17, 1.95, 1.46, .02, .035, HL, .004, (0, k*41.6, 0))

ITEMS = dict(skins=(skins, -14, 20), indoor=(indoor, -32, 24), ictc=(ictc, -14, 20), doc=(doc, -16, 18), send=(send, -6, 22), note=(note, -12, 18), home=(home, -28, 24), deck=(deck, -16, 18), drone=(drone, -28, 36), library=(library, -18, 30))
_t = _s[_j:]; _a = "e.rotation_euler = (0, 0, R(a)); r.filepath"; assert _t.count(_a) == 1
_t = _t.replace(_a, "[setattr(q, 'rotation_euler', (q.rotation_euler[0], q.rotation_euler[1], R(v*j/max(1, N-1)))) for q, v in SPIN]; "+_a)
exec(_t)
