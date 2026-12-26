"""7쪽 「인증은 3단계」: 입체 현장지휘관이 무릎 · 팔을 움직여 21단(단계마다 7단)을 걸어 오르고, 정상에서 돌아서 경례하면 현장지휘관 패치가 날아와 붙는 영상(블렌더 bpy).
쓰는 법: <bpy 파이썬> climb.py x <나올 폴더> <시작> <끝> [간격]   (W · H · SPP · FPS 환경 변수) · 시작 -1 = 이름표용 화면 좌표 JSON 만"""
import os, sys, math, json, time, random
HERE = os.path.dirname(os.path.abspath(__file__)); _f = __file__; __file__ = os.path.join(HERE, 'parts.py'); exec(open(__file__, encoding='utf-8').read()); __file__ = _f
from mathutils import Vector, Matrix
OUT, F0, F1 = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); ST = int(sys.argv[5]) if len(sys.argv) > 5 else 1; E = lambda k, d: int(os.environ.get(k, d)); FPS = E('FPS', 20)
bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; mats(); U = math.pi / 2
for k, v in dict(coat=('B98A4C', .8), coat2=('A87A3E', .85), band=('FF6A1A', .5), refl=('E9ECEF', .3, .3), glove=('1B1C1F', .7), boot=('141416', .55), helm=('1C74C4', .22, 0, .8), skin=('E3B08C', .6), scba=('C6CCD4', .25, .7), gold=('F2B632', .3, .7), stair=('2C3A58', .6), floor=('0C1326', .35), vest=('24262B', .7)).items(): M[k] = mat(k, *v)
NS, TR_, RI, WD = 21, .56, .118, 1.9; SC = ('3F7FE0', '12A3A0', 'FF5A08'); WT = .5; T0 = .9; TOP = RI * NS; X0 = lambda j: (j + .5) * TR_
ease = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u))); hexc = lambda h: tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))
hz = lambda j: RI * max(0, min(NS, j + 1))
# ── 계단: 단마다 따로 불이 켜진다 ──
SM = []
for j in range(NS):
    m = mat('st%d' % j, '2C3A58', .5); e = mat('le%d' % j, '3A4A6C', .4, 0, 0, .1); SM.append((m, e)); h = hz(j)
    box(X0(j), 0, h / 2, TR_ - .006, WD, h, m, .012); box(X0(j) - TR_ / 2 + .02, 0, h - .012, .05, WD + .01, .03, e, .008); box(X0(j), -WD / 2 - .004, h - .03, TR_ - .03, .02, .05, e, .006)
PX = NS * TR_; box(PX + 2.6, 0, TOP / 2, 5.2, WD + 1.2, TOP, M['stair'], .02); PL = mat('pl', 'FF7A20', .4, 0, 0, .1); box(PX + 2.6, -WD / 2 - .605, TOP - .04, 5.16, .02, .06, PL, .008)
cyl(PX + 2.05, 0, TOP + .02, .86, .04, M['stair'], .01, v=64); RG = mat('rg', 'FFB45A', .3, 0, 0, .1); tor(PX + 2.05, 0, TOP + .045, .86, .022, RG) if 'tor' in globals() else None
f_ = box(6, 100, -.05, 400, 260, .1, M['floor'], 0)
# ── 사람 ──
def grp(name, objs): o = place(join(objs, name)); return o
def limb(name, L, r0, r1, m, extra=()):       # 원점에서 +Z 로 뻗은 팔 · 다리
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=r0, radius2=r1, depth=L, location=(0, 0, L / 2)); c = bpy.context.object; c.data.materials.append(m); return grp(name, [c, ball(0, 0, 0, r0 * 1.0, m), ball(0, 0, L, r1 * 1.0, m)] + list(extra))
def rings(z, r, w=.03): return [cyl(0, 0, z - w, r, w, M['band'], .004, v=24), cyl(0, 0, z, r * 1.004, w * .9, M['refl'], .004, v=24), cyl(0, 0, z + w, r, w, M['band'], .004, v=24)]
L1, L2, A1, A2 = .42, .42, .29, .27; LM = {}
for sd in (-1, 1):
    LM['th', sd] = limb('th', L1, .112, .088, M['coat'], [box(0, sd * .085, .2, .13, .05, .16, M['coat2'], .02)]); LM['sh', sd] = limb('sh', L2, .088, .08, M['coat'], rings(.27, .088) + [box(.075, 0, .03, .04, .12, .17, M['glove'], .02)])
    LM['ua', sd] = limb('ua', A1, .082, .068, M['coat'], rings(.17, .084)); LM['fa', sd] = limb('fa', A2, .066, .056, M['coat'], rings(.19, .066) + [ball(0, 0, A2 + .05, .062, M['glove']), box(0, 0, A2 + .11, .035, .08, .1, M['glove'], .018)])
    LM['ft', sd] = grp('ft', [box(.055, 0, -.045, .29, .115, .09, M['boot'], .035), cyl(-.02, 0, .03, .066, .13, M['boot'], .02), box(.055, 0, -.088, .3, .12, .02, M['dark'], .008)])
tor_ = [poly([(-.13, 0), (-.155, .28), (-.14, .54), (-.06, .62), (.07, .62), (.135, .52), (.155, .28), (.14, 0)], .36, M['coat'], bev=.06), box(0, 0, .03, .31, .4, .05, M['band'], .015), box(0, 0, .075, .312, .402, .045, M['refl'], .015), box(0, 0, .12, .31, .4, .035, M['band'], .015), box(0, 0, .2, .32, .39, .055, M['vest'], .015), box(.156, 0, .2, .03, .09, .07, M['steel'], .01),
        box(.004, 0, .345, .305, .385, .03, M['band'], .012), box(.004, 0, .375, .307, .387, .03, M['refl'], .012), cyl(0, 0, .62, .1, .1, M['coat2'], .03), cyl(-.23, 0, .36, .085, .42, M['scba'], .05, v=32), cyl(-.23, 0, .16, .05, .05, M['dark'], .01), box(-.165, 0, .34, .04, .24, .44, M['vest'], .02)]
for sd in (-1, 1): tor_ += [box(.135, sd * .115, .42, .05, .055, .34, M['vest'], .02), box(0, sd * .115, .615, .26, .055, .035, M['vest'], .015)]
TO = grp('to', tor_ + [box(.165, .115, .47, .03, .05, .09, M['band'], .012)])
HD = grp('hd', [ball(0, 0, .105, .128, M['skin']), box(.118, 0, .115, .03, .03, .04, M['skin'], .012), box(.108, -.045, .15, .03, .022, .022, M['dark'], .008), box(.108, .045, .15, .03, .022, .022, M['dark'], .008), box(.106, -.045, .178, .03, .04, .01, M['dark'], .003), box(.106, .045, .178, .03, .04, .01, M['dark'], .003), box(.11, 0, .062, .02, .05, .01, M['curt'], .003)])
bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=20, radius=.168, location=(0, 0, .175)); hc = bpy.context.object; hc.data.materials.append(M['helm']); hc.scale = (1.06, .98, .92)
import bmesh; bm = bmesh.new(); bm.from_mesh(hc.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -.02], context='VERTS'); bm.to_mesh(hc.data); bm.free(); [setattr(p, 'use_smooth', True) for p in hc.data.polygons]
HM = grp('hm', [hc, tor(0, 0, .172, .172, .014, M['helm']) if 'tor' in globals() else ball(0, 0, .2, .01, M['helm']), box(.17, 0, .168, .09, .2, .016, M['helm'], .008), box(.168, 0, .235, .02, .07, .05, M['gold'], .012), box(0, 0, .322, .14, .03, .016, M['helm'], .006)] + [box(.02, q * .163, .225, .15, .014, .03, M['yel'], .004) for q in (-1, 1)])
def put(o, p, rot): o.matrix_world = Matrix.Translation(p) @ rot.to_4x4()
def seg(o, a, b, fwd): z = (b - a).normalized(); y = z.cross(fwd).normalized(); x = y.cross(z); put(o, a, Matrix((x, y, z)).transposed())
def ik(a, b, l1, l2, pole):
    d = b - a; n = min(d.length, (l1 + l2) * .999); u = d.normalized(); k = (l1 * l1 - l2 * l2 + n * n) / (2 * n); h = math.sqrt(max(0, l1 * l1 - k * k)); p = (pole - u * pole.dot(u)).normalized(); return a + u * k + p * h, a + u * n
# ── 패치: 앞면 그림 + 두께 ──
def pimg():
    import numpy as np; from PIL import Image
    im = Image.open(MEDIA + 'firstin-patch-iic.png').convert('RGBA'); a = np.asarray(im).astype(np.float32); al = a[..., 3] > 200; h, w = al.shape; col = [c for c in range(w) if al[:, c].sum() > h * .6]; c0, c1 = col[0], col[-1]
    t0, t1, b0, b1 = [float(v) for v in (np.argmax(al[:, c0 + 24]), np.argmax(al[:, c1 - 24]), h - 1 - np.argmax(al[::-1, c0 + 24]), h - 1 - np.argmax(al[::-1, c1 - 24]))]
    q = im.transform((1000, 290), Image.QUAD, (c0 - 3, t0 - 2, c0 - 3, b0 - 5, c1 + 3, b1 - 5, c1 + 3, t1 - 2), Image.BICUBIC); a = np.asarray(q).astype(np.float32)[::-1] / 255; g = bpy.data.images.new('pt', 1000, 290, alpha=True); g.colorspace_settings.name = 'sRGB'; g.pixels.foreach_set(np.ascontiguousarray(a).ravel()); g.pack(); return g
PG = pimg(); pm = bpy.data.materials.new('pt'); pm.use_nodes = True; nt = pm.node_tree; b_ = nt.nodes['Principled BSDF']; ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = PG; nt.links.new(ti.outputs['Color'], b_.inputs['Base Color']); nt.links.new(ti.outputs['Color'], b_.inputs['Emission Color']); nt.links.new(ti.outputs['Alpha'], b_.inputs['Alpha']); b_.inputs['Emission Strength'].default_value = .55; b_.inputs['Roughness'].default_value = .4
PW, PH = 3.0, .87
def patch(w):
    h = w * .29; me = bpy.data.meshes.new('p'); me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', c) for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; me.materials.append(pm); o = bpy.data.objects.new('p', me); s.collection.objects.link(o)
    k = box(0, w * .014 + .004, 0, w * .97, w * .028, h * .93, M['gold'], w * .012); k.parent = o; return o, k
BP, BK = patch(4.4); SP, SK = patch(.27)
# 금빛 조각
random.seed(4); GM = mat('spk', 'FFC24A', .3, 0, 0, 5); SPK = []
for i in range(70): o = ball(0, 0, 0, random.uniform(.012, .034), GM); a = random.uniform(0, 2 * math.pi); SPK.append((o, Vector((math.cos(a) * random.uniform(.8, 3.4), random.uniform(-1.6, .2), math.sin(a) * random.uniform(.8, 2.2) + 1.1)), random.uniform(1.0, 2.1)))
# ── 빛 · 카메라 ──
def lamp(t, e, c, loc, **k): l = bpy.data.lights.new('l', t); l.energy = e; l.color = c; [setattr(l, a, b) for a, b in k.items()]; o = bpy.data.objects.new('l', l); s.collection.objects.link(o); o.location = loc; return o
def aim(o, p): o.rotation_euler = (Vector(p) - o.location).to_track_quat('-Z', 'Y').to_euler()
aim(lamp('AREA', 900, (1, .93, .85), (2, -9, 9), size=6), (6, 0, 1)); RM_ = lamp('AREA', 700, (.45, .62, 1), (9, 7, 7), size=5); aim(RM_, (8, 0, 2)); FO = lamp('SPOT', 2300, (1, .9, .76), (0, -5, 7), spot_size=R(24), spot_blend=.6, shadow_soft_size=.4); FL = lamp('POINT', 0, (1, .72, .3), (PX + 2.05, -1.4, TOP + 2.4), shadow_soft_size=.5)
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.012, .02, .05, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 1
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); s.collection.objects.link(co); s.camera = co; cam.lens = 57; cam.shift_y = .0382 if os.environ.get('TALL') else 0; co.location = (5.6, -29, 6.4); aim(co, (8.15, 0, 2.16))
s.render.engine = 'CYCLES'; s.cycles.samples = E('SPP', 10); s.cycles.use_denoising = True; s.cycles.max_bounces = 3; s.render.resolution_x, s.render.resolution_y = E('W', 1728), E('H', 450); s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 94; s.render.use_persistent_data = True; s.view_settings.view_transform = 'Standard'; s.view_settings.exposure = .2
# ── 움직임 ──
JE = NS + 3; TW = T0 + WT * (JE + 1.0); TT = TW + .05; TS = TT + .75; TP = TS + .35; TL = TP + .85; N = int((TL + 2.6) * FPS)      # 걷기 끝 · 돌아서기 · 경례 · 패치 날아옴 · 붙음
def foot(j): j = min(j, JE); return Vector((X0(j), 0, hz(j)))
def frame(f):
    t = f / FPS; u = (t - T0) / WT; u = max(-1.0, min(JE + 1.0, u)); yaw = -(U) * ease((t - TT) / .7) - 0.0; Rz = Matrix.Rotation(yaw, 3, 'Z'); fwd = Rz @ Vector((1, 0, 0)); left = Rz @ Vector((0, 1, 0)); up = Vector((0, 0, 1))
    b = u - .42; hx = X0(max(-1.42, min(JE, b if b < JE - .9 else JE - .9 + (b - JE + .9) * .7 if b < JE else JE))); hx = X0(max(-1.42, min(JE, b)))
    g = RI * max(0, min(NS, b + 1.0)); lo = .80 + .035 * math.cos(2 * math.pi * (u - .5)) * (1 if u < JE else 0); st = ease((u - JE + .4) / 1.0); lo = lo + (.845 - lo) * max(st, 1 - ease((u + 1) / .6)); H = Vector((hx, 0, g + lo + .09))
    lean = R(8) * (1 - st) * ease((u + 1) / .8) ; sw = math.cos(math.pi * u) * (1 - st) * ease((u + 1) / .8); Rt = Rz @ Matrix.Rotation(lean, 3, 'Y') @ Matrix.Rotation(sw * R(6), 3, 'Z')
    put(TO, H, Rt); neck = H + Rt @ Vector((0.01, 0, .66)); Rh = Rz @ Matrix.Rotation(lean * .3 - R(4) * (1 - st), 3, 'Y'); put(HD, neck, Rh); put(HM, neck, Rh)
    # 발: 단 j 를 딛는 때 = u == j. 왼발 = 짝수
    for sd in (-1, 1):
        k = math.floor(u); j0 = k if (k % 2 == 0) == (sd > 0) else k - 1      # 지금(또는 막) 딛고 있는 단
        a, c = foot(max(j0, -2 if sd < 0 else -1) if j0 < -1 else j0), foot(j0 + 2); s_ = (u - j0 - 1 - .02) / .98
        if u >= JE + .98: a = c = foot(JE)
        if j0 < -1: a = Vector((X0(-1.42), 0, 0))
        s_ = max(0., min(1., s_)); e = ease(s_); p = a.lerp(c, e); p.z = max(p.z, a.z + (c.z - a.z) * min(1, s_ * 1.7)); lift = math.sin(math.pi * s_ ** .85) * (.13 if (c - a).length > .05 else 0); p.z += lift; pit = R(38) * math.sin(math.pi * min(1, s_ * 1.55)) * (1 if s_ < .645 else 0) - R(9) * math.sin(math.pi * max(0, (s_ - .645) / .355)) if (c - a).length > .05 else 0
        ank = Vector((p.x, 0, p.z + .1)); ank = Vector((hx, 0, 0)) + Rz @ Vector((ank.x - hx, sd * .105, 0)) + up * ank.z; hp = H + Rz @ Vector((0, sd * .1, -.02)); kn, an = ik(hp, ank, L1, L2, fwd + left * sd * .06); seg(LM['th', sd], hp, kn, fwd); seg(LM['sh', sd], kn, an, fwd); put(LM['ft', sd], an, Rz @ Matrix.Rotation(pit, 3, 'Y'))
    sal = ease((t - TS) / .45)
    for sd in (-1, 1):
        sh = H + Rt @ Vector((0, sd * .215, .55)); q = sw * -sd; idle = 1 - max(st, 1 - ease((u + 1) / .8)); hand = sh + Rt @ Vector((.03 + .27 * q * idle + .10 * idle, sd * .06, -.50 + .13 * idle + .09 * abs(q) * idle)); pole = -fwd + left * sd * .5 - up * .2
        if sd < 0: tg = neck + Rh @ Vector((.13, -.155, .165)); hand = hand.lerp(tg, sal) + left * -.22 * math.sin(math.pi * sal); pole = pole.lerp(left * -1.0 - up * .5 + fwd * .1, sal)
        el, ha = ik(sh, hand, A1, A2 + .06, pole); seg(LM['ua', sd], sh, el, fwd); seg(LM['fa', sd], el, ha, fwd if sd > 0 or sal < .01 else (fwd * (1 - sal) + (up * .6 + fwd * .2) * sal))
    # 단에 불
    for j, (m, e) in enumerate(SM):
        on = ease((u - j + .06) / .22); c = hexc(SC[j // 7]); b0 = hexc('2C3A58'); m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = tuple(x + (y - x) * on for x, y in zip(b0, c)) + (1,); fl = math.exp(-max(0, u - j) * 1.6) * on; bs = m.node_tree.nodes['Principled BSDF']; bs.inputs['Emission Color'].default_value = c + (1,); bs.inputs['Emission Strength'].default_value = .12 * on + .55 * fl
        be = e.node_tree.nodes['Principled BSDF']; be.inputs['Emission Color'].default_value = tuple(min(1, x * .6 + .35) for x in c) + (1,); be.inputs['Emission Strength'].default_value = .06 + 1.1 * on + 2.2 * fl
    top_ = ease((t - TW + .4) / .6); hit = max(0, t - TL); fl = math.exp(-hit * 2.6) if hit > 0 else 0
    PL.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .1 + 1.4 * top_; RG.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .1 + 2.2 * top_ + 3 * fl
    # 큰 패치: 멀리서 돌며 날아와 사람 옆(오른쪽)에 서고, 부딪치는 순간 빛 · 조각이 튄다. 가슴에도 작은 패치
    v = max(0, min(1, (t - TP) / (TL - TP))); e = 1 - (1 - v) ** 3; on = v > 0; end = Vector((PX + 2.62, -2.5, 1.42)); p = Vector((PX + 1.2, -12, TOP + 4.2)).lerp(end, e); BP.location = p; bob = math.sin((t - TL) * 2.2) * .02 if hit > 0 else 0; BP.location.z += bob; ov = 1 + .16 * math.exp(-hit * 7) * math.cos(hit * 22) if hit > 0 else 1; sc = (.25 + .75 * e) * ov
    BP.scale = (sc,) * 3; BP.rotation_euler = (R(-24) * (1 - e), 0, 2 * math.pi * 1.5 * (1 - e) ** 1.3 + R(-7) + (R(5) * math.sin(hit * 1.6) if hit > 0 else 0)); [setattr(o, 'hide_render', not on) for o in (BP, BK)]
    [setattr(o, 'hide_render', hit <= 0) for o in (SP, SK)]; ch = H + Rt @ Vector((.185, -.085, .49)); SP.matrix_world = Matrix.Translation(ch) @ (Rt @ Matrix.Rotation(U, 3, 'Z')).to_4x4() @ Matrix.Scale(.62 * (1 + .8 * fl), 4)
    FL.data.energy = 1500 * fl; FL.location = end + Vector((-.6, -1.6, .2))
    for o, vv, lf in SPK: o.hide_render = not (0 < hit < lf); o.location = end + vv * hit * 1.1 + Vector((0, 0, -1.7 * hit * hit)); k = max(.01, 1 - hit / lf); o.scale = (k,) * 3
    FO.location = (hx - .8, -5.5, g + 6.4); aim(FO, (hx, 0, g + .9))
    bpy.context.view_layer.update()
if F0 < 0:
    from bpy_extras.object_utils import world_to_camera_view as wv; bpy.context.view_layer.update(); q = lambda x, y, z: (lambda v: [round(v.x, 4), round(1 - v.y, 4)])(wv(s, co, Vector((x, y, z))))
    json.dump(dict(n=N, fps=FPS, on=[round(T0 + WT * j, 2) for j in range(NS)], TW=TW, TS=TS, TL=TL, base=[q(j * TR_, -WD / 2, 0) for j in range(NS + 1)], top=[q(X0(j), 0, hz(j) + 1.8) for j in range(NS)], front=[q(X0(j), -WD / 2, hz(j)) for j in range(NS)], patch=[q(PX + .42, -2.5, 2.06), q(PX + 4.82, -2.5, .78)], man=q(PX + 2, 0, TOP + 2)), open(OUT + '/climb.json', 'w')); print('N', N); sys.exit()
# 시험(2026-12-26): 사람을 빼고 계단만 — 단이 켜진 단계별 그림 22장 + 패치가 날아와 붙는 장면
ppl = list(LM.values()) + [TO, HD, HM]
for n in range(NS + 1):
    p_ = OUT + '/st_%02d.jpg' % n
    if os.path.exists(p_): continue
    t = T0 + WT * (n - .5) - .01 if n < NS else TW - .4; frame(t * FPS)
    for j, (m, e) in enumerate(SM):      # 막 밟은 번쩍임은 합성에서 넣으므로 켜진 상태로 고정
        on = j < n; c = hexc(SC[j // 7]); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (c if on else hexc('2C3A58')) + (1,); b.inputs['Emission Color'].default_value = c + (1,); b.inputs['Emission Strength'].default_value = .12 * on; q = e.node_tree.nodes['Principled BSDF']; q.inputs['Emission Strength'].default_value = .06 + 1.1 * on
    [setattr(o, 'hide_render', True) for o in ppl + [BP, BK, SP, SK] + [o for o, _, _ in SPK]]; FL.data.energy = 0; s.render.filepath = p_; bpy.ops.render.render(write_still=True); print('st', n, flush=True)
f0 = int((TW - .4) * FPS)
for f in list(range(f0, N)):
    p_ = OUT + '/pt_%03d.jpg' % (f - f0)
    if os.path.exists(p_): continue
    frame(f); [setattr(o, 'hide_render', True) for o in ppl + [SP, SK]]; s.render.filepath = p_; bpy.ops.render.render(write_still=True); print('pt', f - f0, flush=True)
print('f0', f0, N, TW, TS, TP, TL)
