"""지휘대장 교안 배경: 밀집공장 방어전략 장면(견본). 배치 치수는 site.py 와 같다(불난 공장 남서 모서리 = 0,0 · x 동 · y 북 · m).
쓰는 법: <bpy 파이썬> tools/command-deck/scene.py <나올 그림.png> [연기.vdb]
환경: PW PH SPP(크기 · 표본) CAM(main|truck|wide|site) FIRE=0(불 없이) BLEND=파일(저장)"""
import sys, os, json, math, random, time
H_ = os.path.dirname(os.path.abspath(__file__)); A_ = sys.argv[1:]; E = os.environ.get; t0 = time.time()
D_ = H_ + '/../firstin-deck/town'; __file__ = D_ + '/parts.py'; sys.argv = ['x', '/tmp']; exec(open(__file__, encoding='utf8').read()); reset(); mats()
exec(open(D_ + '/mini3d.py', encoding='utf8').read())
try: mats()
except Exception as e: print('mats', e)
K = {}; exec(open(H_ + '/kit.py', encoding='utf8').read()); kmats(); exec(open(H_ + '/people.py', encoding='utf8').read()); pmats(); exec(open(H_ + '/trucks.py', encoding='utf8').read()); tmats()
if E('HD2', '1') == '1': os.environ.setdefault('HDQ', '1.5'); exec(open(H_ + '/people2.py', encoding='utf8').read()); exec(open(H_ + '/trucks2.py', encoding='utf8').read()); exec(open(H_ + '/trucks3.py', encoding='utf8').read()) if E('TR3') else None
rn = random.Random(11); STG = E('STAGE', 'def'); CUT = E('CUT', ''); GO = STG in ('go', 'atk', 'in', 'crit', 'col'); SOUND = STG in ('go', 'atk', 'in'); FELL = STG in ('def', 'cho', 'wan', 'mtg'); COLD = STG in ('cho', 'wan', 'mtg')      # 단계: go 출동 · atk 공격전략 · crit 확대와 붕괴 직전(철수) · def 방어전략. GO = 방어전략의 특수차 · 대원 · 수관을 빼고 단계별로 따로 놓는다
exec(open(H_ + '/parts2.py', encoding='utf8').read())
def wipe():      # 조각을 만들며 남은 물체를 치운다
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
tkm = tankT(); t1, t2 = tree(5.2, 1), tree(4.2, 5); hyd = hydrant(); hed = hedge(5, 1)
def T119(x, y, z, s, rot, m='red'): return text('119', x, y, z, s, M[m], rot, .25, .02)
S = bpy.context.scene
# ── 땅 ──
g = MB(); g.box(0, 5, -.3, 420, 300, .4, 'cyard'); Zr = -.02
for x0, y0, x1, y1 in ((-205, -17, 170, -3), (-48, 24, 130, 34), (-48, -60, -38, 90), (78, -60, 88, 90), (-128, -60, -116, 90)): g.box((x0 + x1) / 2, (y0 + y1) / 2, -.09 + (.004 if x1 - x0 < 20 else 0), x1 - x0, y1 - y0, .06, 'asph' if x1 - x0 > 20 else 'asph2')
g.box(-5, 10.5, -.09, 10, 27, .05, 'asph2')
cross = ((-48, -38), (78, 88), (-128, -116))
def cl(x, pad=2.5): return any(a - pad < x < b + pad for a, b in cross)
for i in range(-68, 57):      # 차선
    x = i * 3 
    if not cl(x): g.box(x, -10, -.052, 1.7, .14, .012, 'lineY')
    if not cl(x): [g.box(x, y, -.052, 3.0, .11, .012, 'lineW') for y in (-16.2, -3.8)]
for a, b in cross[:2]:
    for sx in (a - 2.4, b + 2.4): [g.box(sx, -15.9 + i * .95, -.05, 3.0, .5, .014, 'lineW') for i in range(13)]
    for sy in (-19.0, -1.0): [g.box(a + .7 + i * .95, sy, -.05, .5, 2.6, .014, 'lineW') for i in range(10)]
def walk(x0, x1, y, w=1.6): g.box((x0 + x1) / 2, y, -.03, x1 - x0, w, .16, 'pave'); g.box((x0 + x1) / 2, y + (w / 2 if y < -10 else -w / 2), -.01, x1 - x0, .16, .2, 'kerb')
for x0, x1 in ((-116, -49), (-37, -10.4), (.4, 77), (89, 130)): walk(x0, x1, -2.2)
for x0, x1 in ((-116, -49), (-37, 77), (89, 130)): walk(x0, x1, -17.8)
for x, y in ((30, -10.6), (-60, -9), (-5, 6), (52, 27), (8, -11), (-28, -12)): g.tube((x, y, -.06), (x, y, -.045), .36, 'galvd', 24)
for x in range(-110, 125, 12):
    if not cl(x): g.box(x, -3.45, -.045, .9, .34, .02, 'galvd')
put(g.mesh('ground'))
# 젖은 바닥(방수한 물): 가장자리가 번진다
m = M['wet']; nt_ = m.node_tree; b_ = nt_.nodes['Principled BSDF']; at = nt_.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'soot'; ns = nt_.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = .55; ns.inputs['Detail'].default_value = 6; gp = nt_.nodes.new('ShaderNodeNewGeometry'); nt_.links.new(gp.outputs['Position'], ns.inputs['Vector']); ad = nt_.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; nt_.links.new(ns.outputs['Fac'], ad.inputs[0]); ad.inputs[1].default_value = 1.7; ad.inputs[2].default_value = -1.25; a2 = nt_.nodes.new('ShaderNodeMath'); a2.operation = 'ADD'; nt_.links.new(ad.outputs[0], a2.inputs[0]); nt_.links.new(at.outputs['Fac'], a2.inputs[1]); mr = nt_.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0; mr.inputs['From Max'].default_value = .5; mr.inputs['To Max'].default_value = .78; nt_.links.new(a2.outputs[0], mr.inputs['Value']); nt_.links.new(mr.outputs['Result'], b_.inputs['Alpha'])
for i, (x, y, a, b) in enumerate(((10, -6.5, 15, 3.4), (27, -7.5, 13, 3.6), (-4.8, 5, 4.4, 14), (17, -12, 14, 3), (-14, -8, 9, 3.4), (52, -13, 8, 2.4))):
    if STG == 'go' or i > (1 if STG in ('atk', 'in', 'crit', 'col') else 9): break
    p_ = MB(); n = 36; k = 7; p_.raw([(x + a * r / k * math.cos(2 * math.pi * j / n), y + b * r / k * math.sin(2 * math.pi * j / n), -.0445 + i * .0004) for r in range(k + 1) for j in range(n)], [(r * n + j, r * n + (j + 1) % n, (r + 1) * n + (j + 1) % n, (r + 1) * n + j) for r in range(k) for j in range(n)], 'wet'); put(p_.mesh('wet', soot=lambda p: 1 - math.hypot((p.x - x) / a, (p.y - y) / b)))
# ── 공장 ──
def fac(x0, y0, x1, y1, **k): q = factory('f', x1 - x0, y1 - y0, **k); return q, (x0 + x1) / 2, (y0 + y1) / 2
HOLE = ((20, 8, 4.4), (24.5, 13, 5.0), (29, 7.5, 4.7), (33, 13.5, 4.3), (26, 4, 3.0), (17.5, 14, 2.4), (35.5, 9, 2.4))
HK = dict(crit=.62, col=.62).get(STG, 1)
def burnt(p): x, y = p.x + 20, p.y + 12; return -9. if STG == 'in' else 9. if SOUND else min(math.hypot(x - a, (y - b)) - r * HK for a, b, r in HOLE) + .35 * math.sin(x * 1.7) * math.cos(y * 1.3) if not (STG == 'col' or FELL) or not gone(x, y) else -9.
def soot(p):
    x, y, z = p.x + 20, p.y + 12, p.z; d = 9 if SOUND else min(math.hypot(x - a, y - b) - r * HK for a, b, r in HOLE); s = max(0, 1 - d / 4.6) * (.35 + .65 * min(1, max(0, z / 7)))
    for wx, ww in ((11.5, 3.0), (20.3, 1.7), (24.3, 1.8), (28.3, 1.8), (32.3, 1.7)):      # 앞면 셔터 · 창 위로 번진 그을음
        if y < .6 and z < 7.2: s = max(s, max(0, 1 - abs(x - wx) / (ww * (1.0 + .10 * max(0, z - 3)))) * min(1, max(0, (z - (3.6 if wx < 15 else 5.6)) / 1.1)) * (0 if STG == 'go' else .8 if SOUND else 1.15))
    return min(1, s)
q, cx, cy = fac(0, 0, 40, 24, wall='wWhite', roof='rBlue', tr='trim', seed=3, burnt=burnt, doors=(('s', 11.5 / 40, 7.0, 4.5, .9),), bare=('n', 's', 'w', 'e') if STG == 'in' else ('n',), junk='open' if STG == 'in' else not SOUND, plan=PLAN, wskip=(lambda p: p.z > 2.9 or (p.y < -11.5 and 8 < p.x + 20 < 15)) if STG == 'in' else (lambda p: p.y < -11.5 and gone(p.x + 20, .5)) if STG == 'col' or FELL else None, fell=(lambda x, y: gone(x + 20, y + 12)) if STG == 'col' or FELL else None, clear=(lambda x, y: x + 20 < 15.6 + .6 * math.sin(y * 1.3) and y + 12 < 11 + .8 * math.sin(x)) if STG == 'wan' else None)
if STG == 'in': interior(q)
put(q.mesh('fire_factory', soot=soot), cx, cy)
RUB = rubble() if STG == 'col' or FELL else []
def near(p, x, y, w): return max(0, 1 - math.hypot(p.x - x, p.y - y) / w) * .55
SPEC = [((-38, 0, -10, 24), dict(wall='wCream', roof='rRed', tr='trimg', seed=2, ridge='y', doors=(('s', .3, 4.6, 4.5), ('s', .74, 4.6, 4.5), ('e', .4, 4.4, 4.4)))),
 ((-38, 34, -6, 58), dict(wall='wWhite', roof='rGreen', tr='trimg', seed=5, doors=(('s', .3, 5, 4.6), ('s', .75, 5, 4.6)))), ((-2, 34, 36, 58), dict(wall='wBlue', roof='rGray', tr='trim', seed=6, doors=(('s', .25, 5, 4.6), ('s', .7, 5, 4.6)))),
 ((40, 34, 78, 58), dict(wall='wCream', roof='rBlue', tr='trim', seed=7, doors=(('s', .5, 5, 4.6),))), ((-2, -44, 36, -20), dict(wall='wWhite', roof='rGray', tr='trimg', seed=8, doors=(('n', .3, 5, 4.6), ('n', .7, 5, 4.6)))), ((40, -44, 78, -20), dict(wall='wTan', roof='rGreen', tr='trimg', seed=9, doors=(('n', .5, 5, 4.6),))),
 ((-80, 0, -48, 24), dict(wall='wWhite', roof='rBlue', tr='trim', seed=12, doors=(('s', .3, 5, 4.6), ('s', .72, 5, 4.6)))), ((-116, 0, -84, 24), dict(wall='wGray', roof='rRed', tr='trimg', seed=13)), ((-116, -44, -84, -20), dict(wall='wCream', roof='rGray', tr='trimg', seed=14, doors=(('n', .4, 5, 4.6),))),
 ((88, 0, 118, 24), dict(wall='wWhite', roof='rGray', tr='trim', seed=15)), ((88, 34, 118, 58), dict(wall='wGray', roof='rGreen', tr='trimg', seed=16)), ((88, -44, 118, -20), dict(wall='wBlue', roof='rRed', tr='trimg', seed=17, doors=(('n', .4, 5, 4.6),)))]
for i in range(-3, 5):      # 뒤쪽 공장 줄(먼 배경)
    for j in range(3): SPEC.append(((-6 + i * 41 - 20, 68 + j * 34, -6 + i * 41 + 16, 92 + j * 34), dict(wall=rn.choice(('wCream', 'wWhite', 'wGray', 'wBlue', 'wTan')), roof=rn.choice(('rBlue', 'rGray', 'rGreen', 'rRed', 'rBlue')), tr=rn.choice(('trim', 'trimg')), seed=30 + i * 3 + j, ridge=rn.choice('xxy'), doors=(('s', .5, 5, 4.6),))))
for i in range(-8, 5):      # 남쪽 · 서쪽 먼 공장
    for y0 in (-78, -112): SPEC.append(((-2 + i * 41, y0, 34 + i * 41, y0 + 24), dict(wall=rn.choice(('wCream', 'wWhite', 'wGray', 'wBlue', 'wTan')), roof=rn.choice(('rBlue', 'rGray', 'rGreen', 'rRed', 'rBlue')), tr=rn.choice(('trim', 'trimg')), seed=60 + i * 2 + (y0 < -90), doors=(('n', .5, 5, 4.6),))))
for i in range(4):
    for y0 in (-44, 0, 34, 68, 102): SPEC.append(((-166 - i * 41, y0, -132 - i * 41, y0 + 24), dict(wall=rn.choice(('wCream', 'wWhite', 'wGray', 'wBlue', 'wTan')), roof=rn.choice(('rBlue', 'rGray', 'rGreen', 'rRed', 'rBlue')), tr=rn.choice(('trim', 'trimg')), seed=90 + i * 5 + y0 // 20, ridge=rn.choice('xxy'), doors=(('s', .5, 5, 4.6),))))
for x0, y0 in ((-80, 34), (-116, 34), (-80, -44), (-120, 68), (-79, 68)): SPEC.append(((x0, y0, x0 + 32, y0 + 24), dict(wall=rn.choice(('wCream', 'wWhite', 'wBlue')), roof=rn.choice(('rGreen', 'rGray', 'rBlue')), tr='trimg', seed=130 + x0 % 7 + y0 % 5, doors=(('s', .5, 5, 4.6),)))) if (x0, y0) != (-80, -44) else None      # (-80,-44) 는 의료소 자리라 비운다
_seen = []; SPEC = [q_ for q_ in SPEC if not any(q_[0][0] < b[2] + 1 and b[0] < q_[0][2] + 1 and q_[0][1] < b[3] + 1 and b[1] < q_[0][3] + 1 for b in _seen) and not _seen.append(q_[0])]
for (x0, y0, x1, y1), k in SPEC:
    k = dict(k, roof=('rGray', 'rGr2', 'rGr3')[k.get('seed', 0) % 3])
    q, cx, cy = fac(x0, y0, x1, y1, H=7.0 + (0 if y0 < 30 else rn.uniform(-.4, .8)), **k)
    if y0 < 60 and rn.random() < .5:      # 붙은 사무동
        pass
    ex = cx, cy; s_ = None
    if (x0, y0) == (-2, 34) and not SOUND: s_ = lambda p: max(0, 1 - (p.y + 12) / 5.0) * max(0, 1 - abs(p.x - 2.5) / 10) * .8 * min(1, max(.1, (p.z - 2) / 4))
    put(q.mesh('fac', soot=s_), cx, cy)
# 먼 산(나무로 덮인 언덕)
from mathutils import noise as mn
for n_, a_, b_, sc in (('hill', '4C6B4A', '5F7D54', .30), ('hill2', '6F8A84', '7B958D', .16), ('hill3', '98ADB9', 'A6B9C3', .06)):
    M[n_] = mat(n_, a_, 1, 0, 0); t_ = M[n_].node_tree; g_ = t_.nodes.new('ShaderNodeNewGeometry'); v_ = t_.nodes.new('ShaderNodeTexVoronoi'); v_.inputs['Scale'].default_value = sc; r_ = t_.nodes.new('ShaderNodeValToRGB'); r_.color_ramp.elements[0].color = lin(b_); r_.color_ramp.elements[1].color = lin(a_); r_.color_ramp.elements[1].position = .75; t_.links.new(g_.outputs['Position'], v_.inputs['Vector']); t_.links.new(v_.outputs['Distance'], r_.inputs[0]); t_.links.new(r_.outputs[0], t_.nodes['Principled BSDF'].inputs['Base Color']); u_ = t_.nodes.new('ShaderNodeBump'); u_.invert = True; u_.inputs['Strength'].default_value = .5; u_.inputs['Distance'].default_value = 1.6; t_.links.new(v_.outputs['Distance'], u_.inputs['Height']); t_.links.new(u_.outputs[0], t_.nodes['Principled BSDF'].inputs['Normal'])
for R_, hh, mt, sd in ((400, 26, 'hill', 1), (600, 52, 'hill2', 2), (860, 96, 'hill3', 3)):
    hl = MB(); n = 260; vs = []
    for j in range(7):
        for i in range(n + 1): a = math.radians(0 + 360 * i / n); r_ = R_ + j * 26; zf = hh * math.sin(math.pi / 2 * j / 6) * (.35 + .95 * mn.fractal(Vector((math.cos(a) * 2.3 + sd * 7, math.sin(a) * 2.3, sd)), 1, 2, 5) * .8 + .45); vs.append((r_ * math.cos(a), r_ * math.sin(a), max(-2, zf + 7 * mn.fractal(Vector((r_ * math.cos(a), r_ * math.sin(a), sd * 50)) / 70, 1, 2, 4) * (j > 0)) - 1))
    hl.raw(vs, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(6) for i in range(n)], mt); put(hl.mesh('hill', smooth=80))
def clump(sd):
    r = random.Random(sd); me_ = MB(); [me_.ball(r.uniform(-.45, .45), r.uniform(-.45, .45), .75 + r.uniform(-.25, .45), r.uniform(.38, .62), 'hleaf%d' % (sd % 3), (1, 1, 1.15), 9, 6) for _ in range(6)]; me = me_.mesh('clump', smooth=60)
    for v in me.vertices: v.co += Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1))) * .055
    return me
for i, c_ in enumerate(('3F6136', '55743F', '6B8549')): M['hleaf%d' % i] = mat('hleaf%d' % i, c_, 1, 0, 0)
CLP = [clump(i) for i in range(6)]
bg0 = MB(); bg0.box(0, 0, -.5, 1900, 1900, .3, 'hill'); put(bg0.mesh('far'))
# ── 담장 · 마당 소품 ──
fm = {}
def fence_run(x0, y0, x1, y1): L = math.hypot(x1 - x0, y1 - y0); k = round(L, 1); fm.setdefault(k, None); fm[k] = fm[k] or fence(L); put(fm[k], (x0 + x1) / 2, (y0 + y1) / 2, 0, math.degrees(math.atan2(y1 - y0, x1 - x0)))
fence_run(40.6, -1.0, 52, -1.0); fence_run(62, -1.0, 77, -1.0); fence_run(77.2, -.6, 77.2, 23.6); fence_run(40.6, 23.6, 77, 23.6)
P5, P9, P14 = pallets(5, 1), pallets(9, 2), pallets(14, 3); LS, LB, LD = load('sack', 1), load('box', 2), load('drum', 3); RK, C1, C2, C3, FK, UP = piperack(), container('cont1'), container('cont2'), container('cont3'), forklift(), upole()
for i in range(9): put_ = [g2.box(43 + i * 3.6, 18.6, -.075, .12, 8.0, .012, 'lineW')] if (g2 := globals().get('g2') or MB()) is not None else 0; globals()['g2'] = g2
put(g2.mesh('lot'))      # D방면 빈터: 주차선만 남기고 비운다(건물 · 사람 · 차량 · 자재 없음)
for m_, x, y, r_ in ((LS, -35.4, -1.05 + .3, 0), (P9, -20.6, -.85, 3), (LB, -19.2, -.8, -5), (LD, -11.4, -.85, 0), (P5, 36.7, -.9, 0), (LD, 38.2, -.85, 0), (P9, 30.6, -.85, -6), (P5, 34.8, -18.9, 0), (LB, 33.2, -18.95, 4), (LS, 42, -18.95, 0), (P14, 44, -18.95, 3), (LD, 75, -18.95, 0), (P9, 74, 32.7, 0), (LB, 14, 33.0, 0), (LS, 16, 33.0, 0)): put(m_, x, y, .04, r_)
for x in (-34.0, -11.5, 38.9, 60.5): put(UP, x, -2.4 if x > -40 else 0, 0, 90)
for x in (-60, -86, 96, 118): put(UP, x, -2.4, 0, 90)
w = MB()
XP = [-112, -86, -60, -34.0, -11.5, 38.9, 60.5, 96, 118]
for a, b in zip(XP, XP[1:]):
    for z, dy in ((10.2, -1), (10.2, -.35), (10.2, .35), (10.2, 1), (8.4, .1)): pts = [(a + (b - a) * t, -2.4 + dy, z - (b - a) ** 2 * .0011 * 4 * t * (1 - t)) for t in (i / 10 for i in range(11))]; [w.tube(p, q_, .018, 'blk', 5, cap=False) for p, q_ in zip(pts, pts[1:])]
None if STG == 'in' else put(w.mesh('wire'))
for x in (-30, -24, 66, 70.5, 75, -56, -66, -76, 92, 104, -100): put(t1 if int(x) % 2 else t2, x, -1.9 if x < 60 or x > 80 else .7, .04, rn.uniform(0, 360), rn.uniform(.85, 1.05))
if E('ANIM'):      # 길가 · 마당 나무를 촘촘히
    [put(rn.choice((t1, t2)), x, y, .02, rn.uniform(0, 360), rn.uniform(.7, 1.1)) for x, y in ((-34, -22), (-28, -21.5), (-10, -21), (-47, 36), (-36.5, 27) if 0 else (-50, 27), (-83, -21), (-83, -30), (-50, -21), (-50, -28), (-113, 27) if 0 else (-82, 28), (-131, -8 + 5.6), (-124, 1), (-160, -1.9), (-152, -1.9), (-146, -1.9), (-136, -1.9), (-109, -1.9), (-104, -1.9), (-92, -1.9), (-82, -1.9), (-71, -1.9), (-52, -1.9), (-160, -18.5), (-150, -18.5), (-140, -18.5), (-110, -18.5), (-104, -18.5), (-97, -18.5), (-90, -18.5), (-80, -18.5), (-63, -18.5), (83 + 7, -20), (98, -18.6))]
for x in (-33, -25, 48, 56, 64, 71, 93, 101, 109, 6, 24, -54, -72): put(t1 if int(x) % 2 else t2, x, -18.4, .04, rn.uniform(0, 360), rn.uniform(.85, 1.05))
for i in range(8): put(hed, 43.5 + i * 0 if 0 else 65 + (i % 2) * 5.2, 22.7, -.05) if i < 0 else None
for x, y in ((-37, -18.4), (76.8, -1.4), (-49.2, -1.4), (89, -1.4)): put(hyd, x, y, .05)
# ── 소방차 ──
def rel(cx, cy, tx, ty): return math.degrees(math.atan2(ty - cy, tx - cx))
JET = []
for (me, noz), x, y, tg_ in () if GO else ((aerialT(143, 50), 56, -13.8, (27.5, 8.5, 5.5)), (miniT(66, 46), -9.7, -15.2, (18.2, 7.5, 5.6)), (knuckT(-38, 60, -22), -20, 29.2, (17.5, 14.5, 6.2)), (towerT(-150), 59.7, 30, (31.5, 13.5, 5.5))): GO or put(me, x, y, -.06); GO or JET.append((Vector((x, y, -.06)) + noz, Vector(tg_)))
for x, y, r_ in ((70, -15, 0), (-23, -15, 0), (-34, 28.5, 0), (72.4, 30, 0)): GO or put(tkm, x, y, -.06, r_)
# ── 수관: 소화전 → 물탱크차 → 특수차 ──
h = MB()
def hose(P, r=.058, m='hoseT', wob=.28, seed=0, still=(0, 0)):
    rr = random.Random(seed); P = [Vector(p) for p in P]; Q = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for k in range(14): t = k / 14; Q.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    Q.append(P[-1]); u_ = Vector((0, 0, 1)); vs = []; n = 14
    for i, p in enumerate(Q):
        d = (Q[min(i + 1, len(Q) - 1)] - Q[max(i - 1, 0)]).normalized(); sd = d.cross(u_).normalized(); up = sd.cross(d); p = p + sd * wob * math.sin(i * .33 + seed) * min(1, max(0, i - still[0]) / 8, max(0, len(Q) - 1 - still[1] - i) / 8); vs += [p + (sd * math.cos(2 * math.pi * j / n) + up * math.sin(2 * math.pi * j / n)) * r for j in range(n)]
    h.raw(vs, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(Q) - 1) for j in range(n)], m)
z = .035
hose([(76.8, -1.75, .55), (76.6, -3.6, z), (76.9, -8.6, z), (75.6, -12.4, z), (73.9, -13.2, z), (73.0, -13.78, .75)], seed=1); hose([(66.6, -13.78, .75), (65.8, -12.9, z), (64.9, -12.4, z), (64.1, -12.9, z), (62.9, -13.5, .75)], seed=2, wob=.1); hose([(66.0, -13.78, .75), (65.2, -12.1, z), (64.5, -11.6, z), (63.8, -12.2, z), (62.95, -13.2, .75)], seed=5, wob=.1)
hose([(-37, -18.05, .55), (-36.4, -16.6, z), (-32, -12.6, z), (-27.2, -12.2, z), (-25.6, -13.1, z), (-25.2, -13.78, .75)], seed=3); hose([(-19.4, -13.78, .75), (-18.6, -12.8, z), (-14, -12.2, z), (-7, -12.6, z), (-5.3, -13.9, z), (-5.72, -14.9, .75)], seed=4)
hose([(89, -1.05, .55), (87.2, 1.6, z), (84.6, 10, z), (84.0, 21, z), (81.4, 27.4, z), (78.9, 29.3, z), (77.65, 29.7, .75)], seed=6); hose([(71.5, 28.78, .75), (70.6, 27.6, z), (68.9, 27.3, z), (67.0, 28.4, z), (66.0, 29.4, .75)], seed=7, wob=.15)
hose([(-49.2, -1.05, .55), (-46.6, 1.2, z), (-44.6, 10, z), (-44.0, 19, z), (-42, 24.8, z), (-38.6, 26.2, z), (-36.9, 27.28, .75)], seed=8); hose([(-30.7, 27.28, .75), (-29.4, 26.0, z), (-25.4, 25.9, z), (-22.6, 26.9, z), (-21.8, 27.98, .75)], seed=9)
[h.tube((x, y - .05, zz), (x, y + .02, zz), .1, 'silv', 14) for x, y, zz in ((76.8, -1.72, .55), (-37, -18.02, .55))]
if GO: h = MB()
def rod_noz(p, q_): h.tube(p, q_, .035, 'blk', 12); h.tube(q_, tuple(Vector(q_) + (Vector(q_) - Vector(p)) * .25), .045, 'silv', 12)
CALM = STG in ('atk', 'in')      # 초기: 붕괴 조짐 없음
if GO and STG != 'go': stage_go(hose, rod_noz)
if STG != 'go': put(h.mesh('hose'))
# ── 대원 ──
C = {}
def gz(x, y):      # 땅 높이(2026-12-29 화면에서 재어 맞춤): 공터 -.10 · 찻길 -.06 · 보도 .05 · 불난 공장 바닥 .11
    return .11 if 0 < x < 60 and 0 < y < 24.5 else .0 if 0 < y < 24.5 and STG not in ('def', 'cho', 'wan', 'mtg') else -.06 if -16.9 < y < -3.1 or 24.5 <= y < 34 else .05 if -18.6 < y <= -16.9 or -3.1 <= y < -1.25 else -.10
def pm(x, y, rot, kind='crew', pose='stand'): k = (kind, pose); C[k] = C.get(k) or person(kind, pose, len(C)); put(C[k], x, y, gz(x, y), rot + 180, 1.0)
if FELL or CUT:      # 자원대기소 자리(-112~-48, 34~70)는 비워 둔 빈터다. 배경 공장을 치운다(난수 차례는 그대로 두려고 만든 뒤에 지운다)
    for o in list(bpy.data.objects):
        if o.type == 'MESH' and -114 < o.location.x < -46 and 34 < o.location.y < 72: bpy.data.objects.remove(o)
stage_men(pm)
if CUT: globals()['cut_' + CUT](pm)
# 바스켓 안 대원
if not GO: bk = JET[0][0]; fw = Vector((math.cos(R(143)), math.sin(R(143)), 0)); sd_ = Vector((-fw.y, fw.x, 0)); p_ = bk - fw * 1.45 + sd_ * .60; put(C.get(('crew', 'panel')) or person('crew', 'panel', 5), p_.x, p_.y, bk.z - 1.37, 143 + 180)
# 통제 고깔
cn = MB(); cn.tube((0, 0, .03), (0, 0, .7), .17, 'tento', 14, .03); cn.box(0, 0, .02, .42, .42, .04, 'blk'); cn.tube((0, 0, .32), (0, 0, .46), .112, 'whiteP', 14, .082); cn = cn.mesh('cone')
for i in range(0 if GO else 9): put(cn, 41 + i * 1.6, -6.2, -.06)
for i in range(0 if GO else 6): put(cn, -36 + i * 1.7, -5.2, -.06)
# 지휘소 천막 · 지휘차 자리
q = tent(6, 6); GO or put(q.mesh('cp'), -14, -26, -.08); [GO or T119(-14, -26 + sd * 3.17, 2.24, .3, (90, 0, 0 if sd < 0 else 180), 'white') for sd in (-1, 1)]
# ── 방수 줄기 ──
FW = CUT in ('hand', 'ask', 'rit') or os.environ.get('ANIM') == 'atk'      # 창 불길이 하얗게 타지 않게(주황) · 창 안쪽을 채움 · 물줄기 또렷하게
wm = bpy.data.materials.new('water'); wm.use_nodes = True; nt_ = wm.node_tree; nt_.nodes.clear(); o_ = nt_.nodes.new('ShaderNodeOutputMaterial'); pv = nt_.nodes.new('ShaderNodeVolumePrincipled'); pv.inputs['Color'].default_value = (.96, .98, 1, 1); at = nt_.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'density'; mm = nt_.nodes.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; mm.inputs[1].default_value = .005 if FW else 2.6; pv.inputs['Emission Color'].default_value = (.85, .93, 1, 1); pv.inputs['Anisotropy'].default_value = .5; nt_.links.new(at.outputs['Fac'], mm.inputs[0]); nt_.links.new(mm.outputs[0], pv.inputs['Density']); em = nt_.nodes.new('ShaderNodeMath'); em.operation = 'MULTIPLY'; em.inputs[1].default_value = .55; nt_.links.new(at.outputs['Fac'], em.inputs[0]); nt_.links.new(em.outputs[0], pv.inputs['Emission Strength']); nt_.links.new(pv.outputs[0], o_.inputs['Volume'])
if E('FIRE', '1') == '1':
    import numpy as np; bpy.utils.expose_bundled_modules(); import openvdb as vdb
    def jet(a, b, i):
        """물줄기: 포물선을 따라 갈수록 굵어지고 갈라지는 안개 부피"""
        dx = .09; L = (b - a).length; v = [a.lerp(b, t) + Vector((0, 0, L * .05 * 4 * t * (1 - t))) for t in np.linspace(0, 1, 160)]; P_ = np.array([tuple(p) for p in v]); lo = P_.min(0) - 2.2; n = np.ceil((P_.max(0) + 2.2 - lo) / dx).astype(int); D = np.zeros(n, np.float32); rs = np.random.RandomState(i)
        for k in range(26000):
            t = rs.rand() ** .8; j = t * 159; p = P_[int(j)] * (1 - j % 1) + P_[min(159, int(j) + 1)] * (j % 1); w_ = .035 + .07 * t + 1.15 * max(0, t - .3) ** 2; c_ = rs.randn(3) * w_; c_[2] -= abs(rs.randn()) * .5 * max(0, t - .4) ** 1.5; q_ = ((p + c_ - lo) / dx).astype(int)
            if (q_ >= 0).all() and (q_ < n).all(): D[tuple(q_)] += .55
        from scipy.ndimage import gaussian_filter as gf; D = gf(D, .6) * 1.5 + gf(D, 2.0) * .8; h_ = vdb.FloatGrid(); h_.copyFromArray(D, tolerance=.004); h_.transform = vdb.createLinearTransform([[dx, 0, 0, 0], [0, dx, 0, 0], [0, 0, dx, 0], [*[float(c) for c in lo + dx / 2], 1]]); h_.name = 'density'; h_.gridClass = vdb.GridClass.FOG_VOLUME; f = '%s.jet%d.vdb' % (os.path.abspath(A_[0]), i); vdb.write(f, grids=[h_]); vo = bpy.data.volumes.new('jet'); vo.filepath = f; vo.materials.append(wm); o = bpy.data.objects.new('jet', vo); bpy.context.collection.objects.link(o)
    for i, (a, b) in enumerate(JET): jet(a, b, i)
    # 불 · 연기
    if len(A_) > 1:
        vo = bpy.data.volumes.new('smoke'); vo.filepath = os.path.abspath(A_[1]); o = bpy.data.objects.new('smoke', vo); o.visible_glossy = STG != 'atk'; bpy.context.collection.objects.link(o); vd = bpy.data.volumes.new('door') if len(A_) > 2 else None
        if vd: vd.filepath = os.path.abspath(A_[2]); o = bpy.data.objects.new('door', vd); bpy.context.collection.objects.link(o)
        m = bpy.data.materials.new('smoke'); m.use_nodes = True; t = m.node_tree; N, L = t.nodes, t.links; N.clear(); out = N.new('ShaderNodeOutputMaterial'); p = N.new('ShaderNodeVolumePrincipled'); L.new(p.outputs[0], out.inputs['Volume'])
        def attr(n): a = N.new('ShaderNodeAttribute'); a.attribute_name = n; return a.outputs['Fac']
        def mth(op, a, b): x = N.new('ShaderNodeMath'); x.operation = op; [L.new(v, x.inputs[i]) if not isinstance(v, (int, float)) else setattr(x.inputs[i], 'default_value', v) for i, v in enumerate((a, b))]; return x.outputs[0]
        dn = attr('density'); fl = attr('flame'); tp = attr('temperature'); tc_ = N.new('ShaderNodeNewGeometry'); n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = .55; n1.inputs['Detail'].default_value = 5; n1.inputs['Roughness'].default_value = .62; L.new(tc_.outputs['Position'], n1.inputs['Vector']); er = mth('MAXIMUM', mth('SUBTRACT', dn, mth('MULTIPLY', mth('SUBTRACT', n1.outputs['Fac'], .32), .95)), 0); L.new(mth('MULTIPLY', er, float(E('DENS', {'def': .85, 'go': .9, 'atk': .4, 'in': 0., 'cho': .13, 'wan': .10, 'mtg': .10}.get(STG, 1.6)))), p.inputs['Density']); p.inputs['Color'].default_value = (.62, .63, .65, 1) if COLD else (.20, .19, .19, 1); p.inputs['Anisotropy'].default_value = .25
        r = N.new('ShaderNodeValToRGB'); L.new(fl, r.inputs[0]); e = r.color_ramp.elements; e[0].position = .02; e[0].color = (.45, .03, .0, 1); e[1].position = .85; e[1].color = (1, .24, .012, 1) if FW else (1, .62, .20, 1); q = e.new(.35); q.color = (1, .07, .002, 1) if FW else (1, .19, .015, 1); L.new(r.outputs[0], p.inputs['Emission Color']); L.new(mth('MULTIPLY', mth('POWER', fl, 1.5), (2.6 if FW else 15.01) if STG not in ('go', 'cho', 'wan', 'mtg') else 0.), p.inputs['Emission Strength']); vo.materials.append(m); md = m.copy() if vd else None
        if vd: vd.materials.append(md); [setattr(x.inputs[1], 'default_value', 3.4) for x in md.node_tree.nodes if x.type == 'MATH' and x.operation == 'MULTIPLY' and (abs(x.inputs[1].default_value - 15.01) < .02 or (x.inputs[1].default_value == 0 and x.inputs[0].links and x.inputs[0].links[0].from_node.type == 'MATH' and x.inputs[0].links[0].from_node.operation == 'POWER'))]
    if E('DUST') and STG == 'col':
        vu = bpy.data.volumes.new('dust'); vu.filepath = os.path.abspath(E('DUST') + '/f_0001.vdb'); o = bpy.data.objects.new('dust', vu); bpy.context.collection.objects.link(o); mu_ = bpy.data.materials.new('dustm'); mu_.use_nodes = True; N, L = mu_.node_tree.nodes, mu_.node_tree.links; N.clear(); ot = N.new('ShaderNodeOutputMaterial'); pv = N.new('ShaderNodeVolumePrincipled'); at = N.new('ShaderNodeAttribute'); at.attribute_name = 'density'; mm = N.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; mm.inputs[1].default_value = .62; gn = N.new('ShaderNodeNewGeometry'); ns = N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = .75; ns.inputs['Detail'].default_value = 6; ns.inputs['Roughness'].default_value = .66; L.new(gn.outputs['Position'], ns.inputs['Vector']); s1 = N.new('ShaderNodeMath'); s1.operation = 'MULTIPLY_ADD'; s1.inputs[1].default_value = -1.9; s1.inputs[2].default_value = .72; L.new(ns.outputs['Fac'], s1.inputs[0]); a1 = N.new('ShaderNodeMath'); a1.operation = 'ADD'; L.new(at.outputs['Fac'], a1.inputs[0]); L.new(s1.outputs[0], a1.inputs[1]); m0 = N.new('ShaderNodeMath'); m0.operation = 'MAXIMUM'; m0.inputs[1].default_value = 0; L.new(a1.outputs[0], m0.inputs[0]); L.new(m0.outputs[0], mm.inputs[0]); L.new(mm.outputs[0], pv.inputs['Density']); pv.inputs['Color'].default_value = (.78, .71, .62, 1); pv.inputs['Anisotropy'].default_value = .2; L.new(pv.outputs[0], ot.inputs['Volume']); vu.materials.append(mu_)
    for x, y, z, en, r_ in ((24.5, 11, 9.5, 5200, 2.5), (31, 9, 9, 3600, 2.2), (19, 8, 8.5, 2600, 2)) + FLX.get(STG, ()) if not COLD else (): l_ = bpy.data.lights.new('fire', 'POINT'); l_.energy = en * (0 if CALM and z > 8 else 1.5 if z > 8 else 1); l_.color = (1, .36, .09); l_.specular_factor = 0 if STG == 'atk' else .25; l_.shadow_soft_size = r_; o = bpy.data.objects.new('fire', l_); bpy.context.collection.objects.link(o); o.location = (x, y, z)
# 언덕 나무(물체가 많아 맨 나중에 놓는다)
print('조각', round(time.time() - t0), 's', flush=True)
bpy.context.view_layer.update(); hs_ = [o for o in bpy.data.objects if o.name.startswith('hill')]; bv = __import__('mathutils.bvhtree', fromlist=['x']).BVHTree.FromPolygons([tuple(v.co) for v in hs_[0].data.vertices], [tuple(p.vertices) for p in hs_[0].data.polygons]); QD = [([], []) for _ in CLP]
for i in range(9000):      # 작은 네모마다 나무 한 덩이를 찍는다(면 복제 — 물체 수가 늘지 않는다)
    a = math.radians(rn.uniform(118, 262) if STG != 'go' else rn.uniform(-62, 40)); r_ = 392 + 160 * rn.random() ** .8; loc = bv.ray_cast(Vector((r_ * math.cos(a), r_ * math.sin(a), 400)), Vector((0, 0, -1)))[0]
    if loc: vs, fs = QD[i % len(CLP)]; k = rn.uniform(4.2, 7.0) / 2; w_ = rn.uniform(0, 6.28); n = len(vs); vs += [(loc.x + k * math.sqrt(2) * math.cos(w_ + j * math.pi / 2), loc.y + k * math.sqrt(2) * math.sin(w_ + j * math.pi / 2), loc.z - 1.2) for j in range(4)]; fs.append((n, n + 1, n + 2, n + 3))
for c_, (vs, fs) in zip(CLP, QD): me = bpy.data.meshes.new('grove'); me.from_pydata(vs, [], fs); me.update(); p_ = put(me); p_.instance_type = 'FACES'; p_.use_instance_faces_scale = True; p_.show_instancer_for_render = False; put(c_).parent = p_
print('나무', round(time.time() - t0), 's', flush=True)
# ── 빛 · 카메라 ──
s = S; s.render.engine = 'CYCLES'; cy = s.cycles; cy.device = 'CPU'; cy.samples = int(E('SPP', 32)); cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 5; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.volume_bounces = 1; cy.transparent_max_bounces = 8; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .04; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 4
for k, v in (('volume_step_rate', 3.2 if STG == 'atk' else 1.5), ('volume_max_steps', 160), ('volume_biased', True)):
    try: setattr(cy, k, v)
    except Exception as e: print(k, e)
s.render.resolution_x, s.render.resolution_y = int(E('PW', 960)), int(E('PH', 540)); s.render.image_settings.file_format = 'PNG'; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = float(E('EXP', .35))
wd = bpy.data.worlds.new('w'); s.world = wd; wd.use_nodes = True; nt = wd.node_tree; bg = nt.nodes['Background']; tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); rp = nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs['Z'], rp.inputs[0]); nt.links.new(rp.outputs[0], bg.inputs[0]); e = rp.color_ramp.elements; e[0].position = 0; e[0].color = lin('C9DCEC'); e[1].position = .45; e[1].color = lin('5E95CF'); bg.inputs[1].default_value = .75
l = bpy.data.lights.new('sun', 'SUN'); l.energy = 4.2; l.angle = R(1.6); l.color = (1, .93, .82); so = bpy.data.objects.new('sun', l); s.collection.objects.link(so); so.rotation_euler = (R(38), 0, R(56))
if E('TOD') == 'night':      # 야간: 짙은 남색 하늘 · 달빛 · 가로등 · 켜진 창 · 차 등 · 현장 조명
    e[0].color = lin('D9A98C'); q_ = e.new(.10); q_.color = lin('A3A5BE'); e[-1].color = lin('38527F'); e[-1].position = .5; bg.inputs[1].default_value = float(E('NSKY', .85)); l.energy = 1.5; l.color = (.62, .76, 1); so.rotation_euler = (R(42), 0, R(56)); s.view_settings.exposure = float(E('EXP', .75))
    lp = MB(); LX = [x for x in range(-163, 80, 27)]
    for i, x in enumerate(LX):
        y, d_ = (-18.0, 1) if i % 2 else (-2.0, -1)
        if d_ < 0 and -4 < x < 40: continue
        lp.tube((x, y, 0), (x, y, 7.6), .08, 'galvd', 10, .055); lp.tube((x, y, 7.6), (x, y + d_ * 1.9, 7.9), .045, 'galvd', 8); lp.box(x, y + d_ * 2.1, 7.9, .26, .62, .10, 'fend'); lp.box(x, y + d_ * 2.1, 7.84, .20, .52, .03, 'lampE')
        k_ = bpy.data.lights.new('lamp', 'SPOT'); k_.energy = 1300; k_.color = (1, .80, .56); k_.spot_size = R(118); k_.spot_blend = .7; k_.shadow_soft_size = .3; k_.specular_factor = 0; o = bpy.data.objects.new('lamp', k_); s.collection.objects.link(o); o.location = (x, y + d_ * 2.1, 7.75)
    M['lampE'] = mat('lampE', 'FFE2B0', .5, 0, 0, 14); setattr(put(lp.mesh('lamps')), 'visible_glossy', False)
    if STG != 'go':      # 현장 조명(차량 조명탑)
        for x, y, z, tx, ty in ((15.5, -9.0, 5.2, 16, 0), (-4, -10, 5.4, 6, -8), (-11, -15, 5.0, 2, -13)):
            k_ = bpy.data.lights.new('work', 'SPOT'); k_.energy = 1300; k_.color = (.90, .95, 1); k_.spot_size = R(96); k_.spot_blend = .8; k_.shadow_soft_size = .4; k_.specular_factor = 0; o = bpy.data.objects.new('work', k_); s.collection.objects.link(o); o.location = (x, y, z); o.rotation_euler = (Vector((tx, ty, 0)) - o.location).to_track_quat('-Z', 'Y').to_euler()
    if STG == 'wan': b_ = M['therS'].node_tree.nodes['Principled BSDF']; b_.inputs['Base Color'].default_value = (.03, .05, .35, 1); b_.inputs['Emission Color'].default_value = (.08, .16, 1, 1)      # 열이 남지 않은 화면은 찬 색
    if STG == 'wan':      # 안을 비추는 이동식 조명 둘(삼각 받침)
        for x, y, tx, ty, en in ((14.7, 1.5, 6.0, 8.0, 2000), (3.0, 4.2, 8.5, 9.5, 1300)):
            z0 = gz(x, y); wq = MB(); [wq.tube((x, y, z0 + 1.0), (x + .55 * math.cos(a), y + .55 * math.sin(a), z0), .018, 'blk', 8) for a in (.4, 2.5, 4.6)]; wq.tube((x, y, z0 + .9), (x, y, z0 + 2.15), .022, 'galvd', 10); a = math.atan2(ty - y, tx - x); wq.T = Matrix.Translation((x, y, z0 + 2.25)) @ Matrix.Rotation(a, 4, 'Z'); [(wq.box(0, s_ * .24, 0, .10, .40, .28, 'tento'), wq.box(.055, s_ * .24, 0, .01, .35, .23, 'lampW')) for s_ in (1, -1)]; wq.T = Matrix.Identity(4); M['lampW'] = mat('lampW', 'F4F8FF', .4, 0, 0, 9); put(wq.mesh('wklamp', .006, 2))
            k_ = bpy.data.lights.new('inlamp', 'SPOT'); k_.energy = en; k_.color = (.95, .97, 1); k_.spot_size = R(140); k_.spot_blend = 1; k_.shadow_soft_size = .25; k_.specular_factor = .15; o = bpy.data.objects.new('inlamp', k_); s.collection.objects.link(o); o.location = (x + .2 * math.cos(a), y + .2 * math.sin(a), z0 + 2.25); o.rotation_euler = (Vector((tx, ty, .6)) - o.location).to_track_quat('-Z', 'Y').to_euler()
    n_ = M['glassf'].node_tree; N, L = n_.nodes, n_.links; oi = N.new('ShaderNodeNewGeometry'); vs = N.new('ShaderNodeVectorMath'); vs.operation = 'SNAP'; vs.inputs[1].default_value = (6.5, 6.5, 9); L.new(oi.outputs['Position'], vs.inputs[0]); wn = N.new('ShaderNodeTexWhiteNoise'); L.new(vs.outputs[0], wn.inputs[0]); gt = N.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = .80; L.new(wn.outputs['Value'], gt.inputs[0]); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 2.2; L.new(gt.outputs[0], mu.inputs[0]); P_ = N['Principled BSDF']; L.new(mu.outputs[0], P_.inputs['Emission Strength']); P_.inputs['Emission Color'].default_value = (1, .70, .36, 1)
    for k, c, v in (('hlam', (1, .95, .84, 1), 6.), ('refl', (.62, .85, .05, 1), .35), ('refs', (.8, .85, .9, 1), .25), ('refo', (1, .3, .05, 1), .3), ('neon', (.7, .9, .05, 1), .5), ('lbar2', (1, .05, .03, 1), 4.)): b_ = M[k].node_tree.nodes['Principled BSDF']; b_.inputs['Emission Color'].default_value = c; b_.inputs['Emission Strength'].default_value = v
if FW: firewin()      # 불난 창 안쪽을 불빛으로 채운다
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); s.collection.objects.link(co); s.camera = co; cam.clip_end = 900
VW = dict(s_hand=((11.0, -18.9, 3.0), (14.6, -7.6, 1.55), 29), s_rit=((-2.6, -22.5, 13.5), (9.4, -2.6, .8), 33), s_area=((-24, -132, 150), (-24, 5, 0), 35), s_chk=((-42.2, -16.4, 5.0), (-25.5, -8.6, 1.5), 27), s_atk=((41, -17, 9.8), (16.5, -3.2, 3.0), 29), s_in=((8, -24, 31), (17.5, 9.5, .8), 36), s_crit=((-18.5, -21.5, 9.6), (13.5, -2.0, 3.8), 27), s_col=((-18.5, -21.5, 9.6), (13.5, -2.0, 3.6), 27), s_def=((108, -30, 40), (24, 4, 6.5), 29), s_defA=((-46, -47, 38), (22, 6, 5), 31), s_cho=((-8, -58, 37), (21, 3, 2.5), 32), s_wan=((0.5, -11.8, 4.2), (10.8, -.3, 1.6), 30), s_mtg=((-15.0, -37.4, 3.1), (-18.7, -29.6, 1.3), 30), cside=((94, 27.2, 17), (30, 24.5, 8.2), 29), main=((106, -13.6, 33), (25, 3.4, 10.2), 28.5), mid=((84, -36, 34), (17, 1, 5), 33), cl_aer=((43, -6.8, 7.5), (19, -7.5, 6.8), 27), cl_bk=((30, -14, 27), (19.5, -3.5, 24), 60), cl_tank=((70, -8, 7), (57, -15, 1.6), 36), cl_men=((38.5, -7.2, 2.6), (31, -12.6, 1.2), 42), cl_door=((33, -13, 4.5), (18, 0, 3.2), 32), nw=((-46, 62, 30), (4, 18, 6), 34), old=((62, -74, 50), (12, 4, 4.5), 38), west=((-52, -34, 30), (12, 2, 6), 33), truck=((43, -36, 15), (17, -8, 6), 40), wide=((110, -120, 95), (8, 5, 0), 34), site=((15, -95, 130), (15, 6, 0), 34), back=((-52, 82, 48), (6, 14, 4), 36), fire=((44, -30, 26), (18, 8, 9), 40))
for o in bpy.data.objects:
    if o.type == 'LIGHT' and o.data.type in ('POINT', 'SPOT'): o.visible_camera = o.visible_glossy = False
p, tg, ln = VW[E('CAM', 'main')]; co.location = p; co.rotation_euler = (Vector(tg) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); cam.lens = ln
if E('BLEND'): bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(E('BLEND')))
s.render.filepath = os.path.abspath(A_[0]); print('장면', round(time.time() - t0), 's · 물체', len(bpy.data.objects), '· 면', sum(len(o.data.polygons) for o in bpy.data.objects if o.type == 'MESH'), flush=True); t1_ = time.time()
if E('ANIM'): exec(open(H_ + '/anim.py', encoding='utf8').read())
elif E('RENDER', '1') == '1': bpy.ops.render.render(write_still=True); print('렌더', round(time.time() - t1_), 's')
