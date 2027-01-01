"""TAESTEP 아이콘 입체 시안. 쓰기: python ic3d.py <이름> <나올 파일>"""
import bpy, sys, math, os
from mathutils import Vector
N, OUT = sys.argv[1], sys.argv[2]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def mat(n, c, rough=.15, metal=0, emi=0, ec=None, trans=0, coat=1):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; I = b.inputs
    I['Base Color'].default_value = (*c, 1); I['Roughness'].default_value = rough; I['Metallic'].default_value = metal; I['Transmission Weight'].default_value = trans; I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .05; I['IOR'].default_value = 1.45
    if emi: I['Emission Color'].default_value = (*(ec or c), 1); I['Emission Strength'].default_value = emi
    return m
WH = mat('w', (.93, .95, 1), .2, emi=.12, ec=(.8, .88, 1)); CY = mat('c', (.03, .62, .95), .12, emi=.38, ec=(.02, .5, 1)); OR = mat('o', (1, .2, .02), .15, emi=.75, ec=(1, .2, .01))
GL = mat('g', (.55, .82, 1), .04, trans=1); NV = mat('n', (.01, .03, .12), .22); CE = mat('ce', (.2, .85, 1), .3, emi=7, ec=(.12, .75, 1)); YE = mat('y', (1, .5, .08), .3, emi=1.5, ec=(1, .42, .05)); FL = mat('f', (.006, .016, .06), .36 if N[0] not in 'mp' else .17, coat=0)
def box(x, y, z, w, d, h, m, r=.12):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z)); o = bpy.context.object; o.scale = (w, d, h); bpy.ops.object.transform_apply(location=False, scale=True); b = o.modifiers.new('b', 'BEVEL'); b.width = min(r, w * .48, d * .48, h * .48); b.segments = 8; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
def prism(pts, d, m, r=.1, loc=(0, 0, 0)):
    """xz 평면의 모양을 y 로 두껍게"""
    n = len(pts); v = [(x, -d / 2, z) for x, z in pts] + [(x, d / 2, z) for x, z in pts]; f = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
    me = bpy.data.meshes.new('p'); me.from_pydata(v, [], f); o = bpy.data.objects.new('p', me); sc.collection.objects.link(o); o.location = loc; bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(); bpy.ops.object.mode_set(mode='OBJECT')
    b = o.modifiers.new('b', 'BEVEL'); b.width = r; b.segments = 7; b.limit_method = 'ANGLE'; bpy.ops.object.shade_smooth_by_angle(angle=.9); me.materials.append(m); o.select_set(False); return o
def ring(loc, R, r, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(location=loc, rotation=rot, major_radius=R, minor_radius=r, major_segments=160, minor_segments=32); o = bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
def flame(loc, s, m, mi):
    for k, mm, y in ((1, m, 0),):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=64, location=(0, 0, 0)); o = bpy.context.object
        for v in o.data.vertices:
            x, yy, z = v.co; t = (z + 1) / 2; w = (1.05 * math.sin(math.pi * min(1, t ** .62)) ** .9 if t < 1 else 0) * (1 - .25 * t); a = math.hypot(x, yy) or 1; x, yy = x / a * w * .78, yy / a * w * .6; v.co = (x + .34 * math.sin(t * 5.4 - .5) * t ** 1.3, yy, t * 2.35)
        o.scale = (s * k,) * 3; o.location = (loc[0], loc[1] + y, loc[2] + (.06 * s if k < 1 else 0)); bpy.ops.object.shade_smooth(); o.data.materials.append(mm)
tgt, span, cam = Vector((0, 0, 1.3)), 5.2, Vector((-.55, -1, .55))
if N == 'T':       # 계단처럼 오르는 T
    prism([(-1.75, 1.55), (.38, 1.55), (.38, 0 - .55), (-.38, -.55), (-.38, .8), (-1.75, .8)], .8, WH, .11, (0, 0, .55)); prism([(.43, 1.12), (1.78, 1.12), (1.78, 1.87), (.43, 1.87)], .8, CY, .11, (0, 0, .55)); tgt = Vector((.02, 0, 1.22)); span = 3.95
elif N == 'flame': # 계단 끝의 불꽃
    for i in range(3): h = .5 + i * .55; box(-1.35 + i * 1.15, 0, h / 2, 1.08, 1.25, h, WH if i < 2 else NV, .12)
    box(.95, 0, 1.62, 1.08, 1.25, .1, YE, .05); flame((.95, 0, 1.66), .74, OR, YE); tgt = Vector((-.12, 0, 1.55)); span = 4.5
elif N == 'deck':  # 계단처럼 오르는 슬라이드 세 장
    for i in range(3): o = box(-1.0 + i * .95, .75 * i - .6, .95 + i * .48, 2.0, .13, 1.3, [WH, GL, CY][i], .06) if 0 else box(-1.0 + i * .95, .8 * (1 - i), .9 + i * .55, 1.9, .16, 1.25, [WH, WH, CY][i], .07)
    tri = prism([(-.24, -.32), (.34, 0), (-.24, .32)], .09, WH, .03, (.9, -.93, 2.0)); tgt = Vector((-.02, 0, 1.38)); span = 4.6
elif N == 'gate':  # 빛의 고리를 지나 오르는 계단
    for i in range(4): box(-1.45 + i * .86, 0, .5 + i * .52, .84, 1.15, .36, WH if i < 3 else CY, .12)
    ring((.3, 0, 1.62), 1.5, .085, CE, (math.radians(90), 0, math.radians(-38))); tgt = Vector((.0, 0, 1.45)); span = 4.5
elif N == 'spiral':# 돌아 오르는 계단
    for i in range(7):
        a = math.radians(205 + i * 42); o = box(math.cos(a) * 1.12, math.sin(a) * 1.12, .2 + i * .34, 1.3, .74, .24, WH if i < 6 else CY, .09); o.rotation_euler[2] = a
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=.3, depth=2.75, location=(0, 0, 1.3)); o = bpy.context.object; bpy.ops.object.shade_smooth_by_angle(); b = o.modifiers.new('b', 'BEVEL'); b.width = .08; b.segments = 6; o.data.materials.append(CE); cam = Vector((-.3, -1, .62)); span = 5.1; tgt = Vector((0, 0, 1.25))
elif N[0] == 'g':
    def portal(loc, R0, rot, c0, c1, e):   # 문 안쪽의 빛: 아래 가운데가 밝고 가장자리로 잦아든다
        bpy.ops.mesh.primitive_circle_add(vertices=160, radius=R0, fill_type='NGON', location=loc, rotation=rot); o = bpy.context.object; m = bpy.data.materials.new('p'); m.use_nodes = True; t = m.node_tree; t.nodes.clear()
        co = t.nodes.new('ShaderNodeTexCoord'); mp = t.nodes.new('ShaderNodeMapping'); mp.vector_type = 'POINT'; mp.inputs['Scale'].default_value = (1 / R0 / 1.15,) * 3; mp.inputs['Location'].default_value = (0, .12, 0); g = t.nodes.new('ShaderNodeTexGradient'); g.gradient_type = 'SPHERICAL'; r = t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (*c0, 1); r.color_ramp.elements[1].color = (*c1, 1); r.color_ramp.elements[1].position = .95; em = t.nodes.new('ShaderNodeEmission'); em.inputs[1].default_value = e; ou = t.nodes.new('ShaderNodeOutputMaterial')
        for a, b in ((co.outputs['Object'], mp.inputs[0]), (mp.outputs[0], g.inputs[0]), (g.outputs[0], r.inputs[0]), (r.outputs[0], em.inputs[0]), (em.outputs[0], ou.inputs[0])): t.links.new(a, b)
        o.data.materials.append(m)
    RG = mat('rg', (.1, .7, 1), .12, emi=1.5, ec=(.05, .62, 1)); RW = mat('rw', (.9, .97, 1), .12, emi=.9, ec=(.6, .9, 1)); q = math.radians
    if N == 'g1':    # 옆에서: 굵은 고리 + 세 계단, 마지막 단이 문 안에서 빛난다
        rt = (q(90), 0, q(-34)); ring((.42, .25, 1.75), 1.42, .15, RW, rt); portal((.42, .25, 1.75), 1.36, rt, (.004, .02, .09), (.01, .24, .6), 1)
        for i in range(3): box(-1.28 + i * 1.0, -.25, .42 + i * .6, .98, 1.1, .42, WH if i < 2 else CY, .14)
        tgt = Vector((.08, 0, 1.6)); span = 4.4; cam = Vector((-.5, -1, .42))
    if N in ('g2', 'g3'):   # 정면: 빛나는 문으로 곧장 올라가는 계단
        O2 = N == 'g3'; rt = (q(90), 0, 0); ring((0, 1.0, 1.78), 1.5, .17, RW if not O2 else RG, rt); portal((0, 1.02, 1.78), 1.42, rt, (.004, .03, .14) if not O2 else (.01, .03, .14), (.1, .75, 1) if not O2 else (1, .42, .06), 1.15)
        for i in range(3): box(0, -1.5 + i * .84, (.34 + i * .4) / 2, 2.15 - i * .38, .84, .34 + i * .4, WH if i < 2 else (CY if not O2 else OR), .1)
        tgt = Vector((0, 0, 1.33)); span = 4.45; cam = Vector((0, -1, .34))
elif N[0] == 'h':
    q = math.radians; yaw = q(-30); W3 = N == 'h3'
    RW = mat('rw', (.85, .95, 1), .1, emi=.55, ec=(.45, .85, 1)); RC = mat('rc', (.02, .5, 1), .1, emi=1.0, ec=(.02, .5, 1)); C2 = mat('c2', (.02, .6, 1), .1, emi=.75, ec=(.02, .58, 1)); O2 = mat('o2', (1, .22, .02), .12, emi=1.0, ec=(1, .22, .015))
    hot = (1, .16, .01) if N == 'h2' else (.0, .2, .62)
    c = (.38, .5, 1.72)
    piv = bpy.data.objects.new('pv', None); sc.collection.objects.link(piv); piv.location = c; piv.rotation_euler = (0, 0, yaw)
    if W3:   # 위가 둥근 문틀
        cu = bpy.data.curves.new('ar', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .14; cu.bevel_resolution = 10; sp = cu.splines.new('POLY'); P = [(-1.16, -1.66)] + [(1.16 * math.cos(math.pi - math.pi * k / 60), .42 + 1.16 * math.sin(math.pi * k / 60)) for k in range(61)] + [(1.16, -1.66)]; sp.points.add(len(P) - 1)
        for p, (x, z) in zip(sp.points, P): p.co = (x, 0, z, 1)
        fr = bpy.data.objects.new('ar', cu); sc.collection.objects.link(fr); cu.materials.append(RW); cu.use_fill_caps = True; fr.parent = piv
        PF = P
    else:
        fr = ring((0, 0, 0), 1.46, .155, RC if N == 'h2' else RW, (q(90), 0, 0)); fr.parent = piv; PF = [(1.42 * math.cos(2 * math.pi * k / 120), 1.42 * math.sin(2 * math.pi * k / 120)) for k in range(120)]
    me = bpy.data.meshes.new('pf'); me.from_pydata([(x, .03, z) for x, z in PF], [], [tuple(range(len(PF)))]); po = bpy.data.objects.new('pf', me); sc.collection.objects.link(po); po.parent = piv
    m = bpy.data.materials.new('pf'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); co = t.nodes.new('ShaderNodeTexCoord'); mp = t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.62, .62, .62); mp.inputs['Location'].default_value = (-.12, 0, -.02 if not W3 else .15); g = t.nodes.new('ShaderNodeTexGradient'); g.gradient_type = 'SPHERICAL'; r = t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (.003, .014, .07, 1); r.color_ramp.elements[1].color = (*hot, 1); em = t.nodes.new('ShaderNodeEmission'); em.inputs[1].default_value = .9; ou = t.nodes.new('ShaderNodeOutputMaterial')
    for a1, b1 in ((co.outputs['Object'], mp.inputs[0]), (mp.outputs[0], g.inputs[0]), (g.outputs[0], r.inputs[0]), (r.outputs[0], em.inputs[0]), (em.outputs[0], ou.inputs[0])): t.links.new(a1, b1)
    me.materials.append(m)
    for i in range(3): o = box(-1.3 + i * .88, -1.15 + i * .36, .36 + i * .62, 1.02, 1.02, .44, WH if i < 2 else (O2 if N == 'h2' else C2), .15)
    tgt = Vector((-.02, 0, 1.42)); span = 4.5; cam = Vector((-.42, -1, .36))
elif N[0] == 'k':
    q = math.radians; DARK = 1; HERE = os.path.dirname(os.path.abspath(__file__))
    piv = bpy.data.objects.new('pv', None); sc.collection.objects.link(piv); piv.location = (.34, .5, 1.74); piv.rotation_euler = (0, 0, q(-24))
    def sheet(f, w, y, e, al):
        h = w / 2; me = bpy.data.meshes.new('s'); me.from_pydata([(-h, y, -h), (h, y, -h), (h, y, h), (-h, y, h)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', c) for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
        if not al:   # 둥근 판
            me = bpy.data.meshes.new('s'); P = [(h * math.cos(2 * math.pi * k / 160), h * math.sin(2 * math.pi * k / 160)) for k in range(160)]; me.from_pydata([(x, y, z) for x, z in P], [], [tuple(range(160))]); uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', (.5 + x / w, .5 + z / w)) for i, (x, z) in enumerate(P)]
        o = bpy.data.objects.new('s', me); sc.collection.objects.link(o); o.parent = piv; m = bpy.data.materials.new('s'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); im = t.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(HERE, f)); em = t.nodes.new('ShaderNodeEmission'); em.inputs[1].default_value = e; ou = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(im.outputs[0], em.inputs[0])
        if al: mx = t.nodes.new('ShaderNodeMixShader'); tr = t.nodes.new('ShaderNodeBsdfTransparent'); t.links.new(im.outputs[1], mx.inputs[0]); t.links.new(tr.outputs[0], mx.inputs[1]); t.links.new(em.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], ou.inputs[0])
        else: t.links.new(em.outputs[0], ou.inputs[0])
        me.materials.append(m)
    fire = N in ('k1', 'k3'); R0 = 1.42
    RM = mat('rm', (.02, .5, 1) if N == 'k1' else (1, .5, .15) if N == 'k3' else (.02, .5, 1), .1, emi=1.5, ec=(.12, .72, 1) if N != 'k3' else (1, .42, .08))
    fr = ring((0, 0, 0), R0, .085 if N != 'k3' else .065, RM, (q(90), 0, 0)); fr.parent = piv
    sheet('co-b.png' if N != 'k3' else 'co-f.png', 2 * R0 / .62, .12, 1.25, 1)
    sheet('sw-f.png' if N == 'k1' else 'sw-b.png', 2 * R0, .05, 1.15, 0)
    SW = mat('sw', (.9, .94, 1), .16, emi=.3, ec=(.75, .87, 1)); last = mat('la', (1, .3, .03), .12, emi=.8, ec=(1, .24, .015)) if N != 'k2' else mat('la', (.1, .8, 1), .12, emi=.7, ec=(.06, .6, 1))
    FK = mat('fk', (1, .2, .02), .18, emi=1); _t = FK.node_tree; _b = _t.nodes['Principled BSDF']; _g = _t.nodes.new('ShaderNodeTexCoord'); _x = _t.nodes.new('ShaderNodeSeparateXYZ'); _r = _t.nodes.new('ShaderNodeValToRGB'); _e = _r.color_ramp.elements; _e[0].color = (1, .62, .12, 1); _e[0].position = .05; _e[1].color = (.75, .04, .004, 1); _e[1].position = .95; _m = _e.new(.45); _m.color = (1, .2, .012, 1); _t.links.new(_g.outputs['Generated'], _x.inputs[0]); _t.links.new(_x.outputs[2], _r.inputs[0]); _t.links.new(_r.outputs[0], _b.inputs['Emission Color'])
    if N == 'k3': flame((.42, -.3, 1.44), .6, FK, YE)
    for i in range(3): box(-1.26 + i * .82, -1.25 + i * .44, .34 + i * .47, 1.2 - i * .09, 1.0, .38, SW if i < 2 else last, .12)
    l = bpy.data.lights.new('pl', 'AREA'); l.size = 2.2; l.energy = 130; l.color = (1, .42, .1) if fire else (.15, .65, 1); lo = bpy.data.objects.new('pl', l); sc.collection.objects.link(lo); lo.location = (.3, .3, 1.8); lo.rotation_euler = (q(68), 0, q(-24)); lo.visible_camera = False; lo.visible_glossy = False
    tgt = Vector((-.0, 0, 1.47)); span = 4.55; cam = Vector((-.34, -1, .30))
elif N[0] == 'm' or N == 'p1':
    import random; random.seed(5); FR = N != 'm1'; TT = N == 'p1'
    q = math.radians; DARK = 1; HERE = os.path.dirname(os.path.abspath(__file__))
    piv = bpy.data.objects.new('pv', None); sc.collection.objects.link(piv); piv.location = (.2, .5, 1.78) if not FR else (0, .75 if TT else .5, 1.72 if TT else 1.78); piv.rotation_euler = (0, 0, q(-22 if not FR else 0 if TT else -8))
    def sheet(f, w, y, e, al):
        h = w / 2; me = bpy.data.meshes.new('s'); me.from_pydata([(-h, y, -h), (h, y, -h), (h, y, h), (-h, y, h)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', c) for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
        if not al:   # 둥근 판
            me = bpy.data.meshes.new('s'); P = [(h * math.cos(2 * math.pi * k / 160), h * math.sin(2 * math.pi * k / 160)) for k in range(160)]; me.from_pydata([(x, y, z) for x, z in P], [], [tuple(range(160))]); uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', (.5 + x / w, .5 + z / w)) for i, (x, z) in enumerate(P)]
        o = bpy.data.objects.new('s', me); sc.collection.objects.link(o); o.parent = piv; m = bpy.data.materials.new('s'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); im = t.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(HERE, f)); em = t.nodes.new('ShaderNodeEmission'); em.inputs[1].default_value = e; ou = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(im.outputs[0], em.inputs[0])
        if al: mx = t.nodes.new('ShaderNodeMixShader'); tr = t.nodes.new('ShaderNodeBsdfTransparent'); t.links.new(im.outputs[1], mx.inputs[0]); t.links.new(tr.outputs[0], mx.inputs[1]); t.links.new(em.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], ou.inputs[0])
        else: t.links.new(em.outputs[0], ou.inputs[0])
        me.materials.append(m)
    fire = True; R0 = 1.5
    RM = mat('rm', (.02, .5, 1) if True else (1, .5, .15) if N == 'k3' else (.02, .5, 1), .1, emi=1.5, ec=(.12, .72, 1) if N != 'k3' else (1, .42, .08))
    _t = RM.node_tree; _b = _t.nodes['Principled BSDF']; _g = _t.nodes.new('ShaderNodeTexCoord'); _x = _t.nodes.new('ShaderNodeMapping'); _x.inputs['Rotation'].default_value = (0, 0, q(50)); _y = _t.nodes.new('ShaderNodeSeparateXYZ'); _m = _t.nodes.new('ShaderNodeMapRange'); _m.inputs[1].default_value = -1.5; _m.inputs[2].default_value = 1.5; _r = _t.nodes.new('ShaderNodeValToRGB'); _e = _r.color_ramp.elements; _e[0].color = (.75, .98, 1, 1); _e[1].color = (.005, .22, .9, 1); _k = _e.new(.42); _k.color = (.05, .6, 1, 1)
    _t.links.new(_g.outputs['Object'], _x.inputs[0]); _t.links.new(_x.outputs[0], _y.inputs[0]); _t.links.new(_y.outputs[0], _m.inputs[0]); _t.links.new(_m.outputs[0], _r.inputs[0]); _t.links.new(_r.outputs[0], _b.inputs['Emission Color'])
    fr = ring((0, 0, 0), R0, .07, RM, (q(90), 0, 0)); fr.parent = piv
    sheet('co-m.png', 2 * R0 / .62, .12, 1.25, 1)
    sheet('sw-t.png' if TT else 'sw-f2.png' if True else 'sw-b.png', 2 * R0, .05, 1.15, 0)
    SW = mat('sw', (.9, .94, 1), .16, emi=.3, ec=(.75, .87, 1)); last = mat('la', (1, .3, .03), .12, emi=.8, ec=(1, .24, .015)) if True else mat('la', (.1, .8, 1), .12, emi=.7, ec=(.06, .6, 1))
    FK = mat('fk', (1, .2, .02), .18, emi=1); _t = FK.node_tree; _b = _t.nodes['Principled BSDF']; _g = _t.nodes.new('ShaderNodeTexCoord'); _x = _t.nodes.new('ShaderNodeSeparateXYZ'); _r = _t.nodes.new('ShaderNodeValToRGB'); _e = _r.color_ramp.elements; _e[0].color = (1, .62, .12, 1); _e[0].position = .05; _e[1].color = (.75, .04, .004, 1); _e[1].position = .95; _m = _e.new(.45); _m.color = (1, .2, .012, 1); _t.links.new(_g.outputs['Generated'], _x.inputs[0]); _t.links.new(_x.outputs[2], _r.inputs[0]); _t.links.new(_r.outputs[0], _b.inputs['Emission Color'])
    if N == 'k3': flame((.42, -.3, 1.44), .6, FK, YE)
    if TT:
        TW = mat('tw', (.95, .97, 1), .12, emi=.42, ec=(.85, .92, 1))
        for i in range(3): box(0, -1.75 + i * .60, .24 + i * .50, .92 - i * .03, .66, .40, TW, .13)
        box(0, .12, 1.80, 2.16, .80, .50, TW, .17)
    for i in range(0 if TT else 3):
        if not FR: box(-1.2 + i * .74, -1.5 + i * .5, .28 + i * .5, 1.2 - i * .1, .96, .34, SW if i < 2 else last, .13)
        else: box(-.52 + i * .26, -1.7 + i * .62, .26 + i * .42, 1.75 - i * .3, .84, .34, SW if i < 2 else last, .13)
    SP = mat('sp', (1, .5, .1), .3, emi=9, ec=(1, .42, .06))   # 문에서 날아오는 불티 몇 개
    for k in range(9):
        an = random.uniform(0, 6.28); an = k * .7 + .5; rr = random.uniform(1.62, 2.0); bpy.ops.mesh.primitive_uv_sphere_add(radius=random.choice((.008, .011, .016)), location=(.2 + rr * math.cos(an), random.uniform(-.9, .1), 1.85 + rr * .8 * math.sin(an))); o = bpy.context.object; o.scale = (1, 1, 1); o.data.materials.append(SP)
    gl = bpy.data.lights.new('gl', 'POINT'); gl.energy = 60; gl.color = (1, .35, .06); gl.shadow_soft_size = .5; go = bpy.data.objects.new('gl', gl); sc.collection.objects.link(go); go.location = (.2, -.25, 1.75); go.visible_camera = False; go.visible_glossy = False
    l = bpy.data.lights.new('pl', 'AREA'); l.size = 2.2; l.energy = 130; l.color = (1, .42, .1) if fire else (.15, .65, 1); lo = bpy.data.objects.new('pl', l); sc.collection.objects.link(lo); lo.location = (.3, .3, 1.8); lo.rotation_euler = (q(68), 0, q(-22 if not FR else 0 if TT else -8)); lo.visible_camera = False; lo.visible_glossy = False
    tgt = Vector((-.0, 0, 1.44)); span = 4.6; cam = Vector((-.3, -1, .30)) if not FR else Vector((-.10 if not TT else -.0, -1, .30))
elif N[0] == 'n' or N in ('p2', 'p3'):
    HERE = os.path.dirname(os.path.abspath(__file__)); q = math.radians; NOFL = 1
    SW = mat('sw', (.92, .95, 1), .14, emi=.3, ec=(.78, .88, 1)); HOT = mat('hot', (1, .36, .05), .1, emi=.9, ec=(1, .27, .02)); WHT = mat('wht', (1, .8, .45), .12, emi=1.1, ec=(1, .55, .16))
    tgt = Vector((0, 0, 1.4)); span = 4.4; cam = Vector((-.22, -1, .34)) if N in ('n1', 'p2', 'p3') else Vector((0, -1, .42)); dv0 = cam.normalized()
    # 카메라를 마주 보는 문 판
    bpy.ops.mesh.primitive_plane_add(size=1, location=tgt - dv0 * 2.2); o = bpy.context.object; W0 = span * 1.12 * 1.0 * (1 + 2.2 / (span * 85 / 36 * 1.12)); o.scale = (W0, W0, 1); o.rotation_euler = (-dv0).to_track_quat('-Z', 'Y').to_euler(); m = bpy.data.materials.new('s'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); im = t.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(HERE, 'sq-r.png' if N == 'p3' else 'sq-c.png' if N == 'p2' else 'sq.png' if N == 'n1' else 'sq-t.png')); em = t.nodes.new('ShaderNodeEmission'); em.inputs[1].default_value = 1.1; ou = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(im.outputs[0], em.inputs[0]); t.links.new(em.outputs[0], ou.inputs[0]); o.data.materials.append(m)
    if N in ('n1', 'p2', 'p3'):
        for i in range(3): box(-.98 + i * .86, -1.1 + i * .55, .36 + i * .62, 1.5 - i * .12, 1.1, .46, SW if i < 2 else HOT, .16)
    else:      # 계단이 모여 T: 기둥 = 오르는 세 칸, 가로획 = 빛나는 마지막 단
        for i in range(3): box(0, -1.5 + i * .62, .12 + i * .50, 1.02 - i * .10, .62, .38, SW, .13)
        box(0, .36, 1.78, 2.55, .72, .52, WHT if N == 'n2' else HOT, .17)
    gl = bpy.data.lights.new('gl', 'POINT'); gl.energy = 90; gl.color = (1, .4, .08); gl.shadow_soft_size = .6; go = bpy.data.objects.new('gl', gl); sc.collection.objects.link(go); go.location = (.2, .9, 2.5); go.visible_camera = False
if N == 'p3':   # 둥글게 잘리는 기기용: 계단을 안전한 자리 안으로 줄인다
    for o in sc.objects:
        if o.type == 'MESH' and o.name.startswith('Cube'): o.location = tgt + (o.location - tgt) * .76; o.scale = (.76,) * 3
# 바닥 · 배경(남색)
if N[0] != 'n' and N not in ('p2', 'p3'): bpy.ops.mesh.primitive_plane_add(size=900, location=(0, 0, -.02)); bpy.context.object.data.materials.append(FL)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.02, .06, .22, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .8 if N[0] not in 'kmnp' else .45 if N[0] == 'k' else .26
def area(p, s, e, c):
    l = bpy.data.lights.new('a', 'AREA'); l.size = s; l.energy = e; l.color = c; o = bpy.data.objects.new('a', l); sc.collection.objects.link(o); o.visible_glossy = p[1] < 0 and p[0] <= 0; o.location = p; o.rotation_euler = (tgt - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
area((-3.5, -5, 7), 4, 680 if N[0] not in 'kmnp' else 420, (1, 1, 1)); area((5, 2, 4), 3, 420, (.2, .7, 1) if N != 'flame' else (1, .5, .2)); area((-5, 3, 3), 3, 160, (.35, .5, 1)); area((0, -7, 2), 5, 70, (.8, .9, 1))
c = bpy.data.cameras.new('c'); c.lens = 85; o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); dv = cam.normalized(); o.location = tgt + dv * (span * 85 / 36 * 1.12); o.rotation_euler = (-dv).to_track_quat('-Z', 'Y').to_euler(); sc.camera = o
r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = int(os.environ.get('SPP', 64)); sc.cycles.use_denoising = True; r.resolution_x = r.resolution_y = int(os.environ.get('PX', 512)); r.filepath = OUT; r.image_settings.file_format = 'PNG'; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get("TH", 2)); sc.view_settings.view_transform = 'Standard'; bpy.ops.render.render(write_still=True)
