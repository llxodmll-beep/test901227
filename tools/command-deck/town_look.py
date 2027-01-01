"""16 · 17쪽 출동 장면을 선착대장 21쪽 그림체로(2027-01-01 사용자 요청). anim.py 가 차를 다 놓은 뒤 HOOK 으로 이어서 실행한다.
town.py 의 빛(보랏빛 저녁 하늘 · 분홍 지평선 · 노란 창 · 주황 길 띠)을 공장지대에 그대로 입힌다.
환경: SHOTS = 이름=t:카메라6:렌즈[:옵션] 을 ; 로 이음"""
U_ = math.pi / 2
s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; s.view_settings.exposure = float(E('XEXP', .38))
el_ = wd.node_tree.nodes['Color Ramp'].color_ramp.elements; el_[0].color = lin('D79A94'); el_[1].position = .16; el_[1].color = lin('8F7FAE'); el_[2].position = .6; el_[2].color = lin('4C4F88'); bg = wd.node_tree.nodes['Background']; bg.inputs[1].default_value = .85
l = bpy.data.lights['sun']; so = bpy.data.objects['sun']; l.energy = 1.15; l.angle = R(18); l.color = (1, .74, .66); so.rotation_euler = (R(52), R(-20), R(20))
for o in bpy.data.objects:
    if o.type == 'LIGHT' and o.name.startswith('lamp'): o.data.energy *= .55; o.data.color = (1, .76, .46)
gn_ = M['glassf'].node_tree.nodes; [n for n in gn_ if n.type == 'MATH' and n.operation == 'GREATER_THAN'][0].inputs[1].default_value = .58; [n for n in gn_ if n.type == 'MATH' and n.operation == 'MULTIPLY'][0].inputs[1].default_value = 1.1; gn_['Principled BSDF'].inputs['Emission Color'].default_value = (*lin('FFB93A')[:3], 1)
M['lampE'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3
for k, c, st in (('route', 'FF6A10', 1.0), ('chev', 'FFF1DC', 1.15)): M[k] = mat(k, c, .3, 0, 0, st)
me, W_ = movingT(pumpT); PB = put(me, -139.5, Y_, -.06, 180); [setattr(put(wm_, x, y, r), 'parent', PB) for wm_, x, y, r in W_]
CARS = [(CONV[0][1], 0), (PB, 12.5), (CONV[1][1], 25.0), (CONV[2][1], 37.5)]
for b, g in CARS: b.animation_data_clear()
for b, g in CARS:
    h = bpy.data.lights.new('hd', 'SPOT'); h.energy = 420; h.color = (1, .9, .72); h.spot_size = R(62); h.spot_blend = .8; o = bpy.data.objects.new('hd', h); s.collection.objects.link(o); o.parent = b; o.location = (-3.6, 0, 1.0); o.rotation_euler = (R(78), 0, R(90)); o.visible_camera = False
if E('LOGO'): bpy.context.view_layer.update(); exec(open(H_ + '/logo3d.py', encoding='utf8').read())
# 연기: 옆 공장은 아직 타지 않는다(옆 공장 쪽 연기를 지움) · 굵고 검게
if VS and bpy.data.materials.get('smoke'):
    tt = bpy.data.materials['smoke'].node_tree; N, L = tt.nodes, tt.links; p_ = [n for n in N if n.type == 'PRINCIPLED_VOLUME'][0]; g_ = N.new('ShaderNodeNewGeometry'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(g_.outputs['Position'], sx.inputs[0]); lt = N.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = 26; L.new(sx.outputs['Y'], lt.inputs[0])
    fd = N.new('ShaderNodeMapRange'); fd.interpolation_type = 'SMOOTHSTEP'; fd.inputs['From Min'].default_value = 30; fd.inputs['From Max'].default_value = 58; fd.inputs['To Min'].default_value = 1; fd.inputs['To Max'].default_value = 0; nz_ = N.new('ShaderNodeTexNoise'); nz_.inputs['Scale'].default_value = .11; L.new(g_.outputs['Position'], nz_.inputs['Vector']); ad = N.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = 34; L.new(nz_.outputs['Fac'], ad.inputs[0]); zz = N.new('ShaderNodeMath'); zz.operation = 'SUBTRACT'; zz.inputs[1].default_value = 17; L.new(sx.outputs['Z'], zz.inputs[0]); L.new(zz.outputs[0], ad.inputs[2]); L.new(ad.outputs[0], fd.inputs['Value']); lm = N.new('ShaderNodeMath'); lm.operation = 'MULTIPLY'; L.new(lt.outputs[0], lm.inputs[0]); L.new(fd.outputs[0], lm.inputs[1]); lt = lm      # 높이 오를수록 흩어진다
    for k_, g in (('Density', float(E('DK', 1.6))), ('Emission Strength', float(E('FK', 1)))):
        i_ = p_.inputs[k_]; ml = N.new('ShaderNodeMath'); ml.operation = 'MULTIPLY'; m2 = N.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; m2.inputs[1].default_value = g
        if i_.links: L.new(i_.links[0].from_socket, ml.inputs[0])
        else: ml.inputs[0].default_value = i_.default_value
        L.new(lt.outputs[0], ml.inputs[1]); L.new(ml.outputs[0], m2.inputs[0]); L.new(m2.outputs[0], i_)
if E('SIM2'):      # 도착 장면: 창의 불(SIM) + 지붕 위 검은 연기(SIM2)
    v2 = bpy.data.volumes.new('smoke2'); v2.filepath = os.path.abspath(E('SIM2')); m3 = bpy.data.materials['smoke'].copy(); v2.materials.append(m3); o = bpy.data.objects.new('smoke2', v2); s.collection.objects.link(o); p3 = [n for n in m3.node_tree.nodes if n.type == 'PRINCIPLED_VOLUME'][0]
    for lk in list(p3.inputs['Emission Strength'].links): m3.node_tree.links.remove(lk)
    p3.inputs['Emission Strength'].default_value = 0; [setattr(n.inputs[1], 'default_value', float(E('DK2', 3.6))) for n in [p3.inputs['Density'].links[0].from_node]]
for k_ in ('fire', 'fwin'):
    for m_ in bpy.data.materials:
        if m_.name.startswith('glow') and m_.use_nodes and 'Principled BSDF' in m_.node_tree.nodes: m_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = min(1.2, m_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value)
RT_ = []
def flat(vs, mt_):
    me = bpy.data.meshes.new('rt'); me.from_pydata(vs, [], [tuple(range(len(vs)))]); me.materials.append(M[mt_]); o = bpy.data.objects.new('rt', me); s.collection.objects.link(o); o.visible_shadow = False; RT_.append(o)
def route_(x0, x1, ph):
    [bpy.data.objects.remove(o) for o in RT_]; RT_.clear(); y = Y_
    if x1 <= x0 + 1: return
    flat([(x0, y - .62, .02), (x1, y - .62, .02), (x1, y + .62, .02), (x0, y + .62, .02)], 'route'); x = x0 + ph % 3.3
    while x < x1 - .8: flat([(x, y - .5, .035), (x + .28, y - .5, .035), (x + .68, y, .035), (x + .28, y + .5, .035), (x, y + .5, .035), (x + .4, y, .035)], 'chev'); x += 3.3
co.animation_data_clear()
for sh in E('SHOTS').split(';'):
    nm, v = sh.split('='); v = v.split(':'); X = float(v[0]); c_ = [float(x) for x in v[1].split(',')]; op = v[3] if len(v) > 3 else ''
    s.frame_set(20); hide = 'pov' in op; nocar = 'nocar' in op; FI = int(E('SIM0', 60)) + 20
    for b, g in CARS: b.location = (X - g, Y_, -.06); b.hide_render = nocar or hide and g == 0; [setattr(k_, 'hide_render', b.hide_render) for k_ in b.children]
    route_(X + 4.5, float(E('REND', 14)), X) if 'noroute' not in op else route_(0, 0, 0)
    p, q = Vector(c_[:3]), Vector(c_[3:6]); co.location = p; co.rotation_euler = (q - p).to_track_quat('-Z', 'Y').to_euler(); cam.lens = float(v[2]); mxl.inputs['To Min'].default_value = 3; mxl.inputs['To Max'].default_value = 1
    for i, o in enumerate(beac): o.data.energy = 0 if nocar and o.parent in [b for b, g in CARS] else 200
    if VS: VS.filepath = os.path.abspath('%s/f_%04d.vdb' % (E('SIM'), FI))
    for i, v_ in enumerate(VJ): v_.filepath = jetf(i, 30)
    s.render.use_motion_blur = False; s.render.filepath = '%s/%s.png' % (OD, nm); tm = time.time(); bpy.ops.render.render(write_still=True)
    L = [[n_, *[round(k_, 4) for k_ in w2c(s, co, b.location + Vector((0, 0, 3.2)))]] for n_, (b, g) in zip(('지휘차', '펌프차', '구조공작차', '구조버스'), CARS)] + [['불', *[round(k_, 4) for k_ in w2c(s, co, Vector((27, 0, 6.3)))]], ['연기', *[round(k_, 4) for k_ in w2c(s, co, Vector((26, 8, 17)))]]]
    json.dump(L, open('%s/%s.json' % (OD, nm), 'w'), ensure_ascii=False); print('콘티', nm, round(time.time() - tm), flush=True)
os._exit(0)
