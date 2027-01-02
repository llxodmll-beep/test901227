"""17쪽 끝 장면: 불난 공장 앞에 지휘차가 도착한다(2027-01-01 승인 콘티 6칸). anim.py 의 HOOK 으로 실행(STAGE=atk).
PASS=vol  불 · 연기 · 물줄기만 움직이는 장(차 없음) / PASS=car  지휘차가 들어오는 장(불 · 연기 없음) / PASS=plain  차도 불도 없는 한 장(나눗셈 기준)
합치기(town_arrive_post.py): 차가 없는 불 장면 × (차 장면 ÷ 기준 장면) → 차의 그림자와 경광등 빛까지 그대로 얹힌다. F0 F1 FS"""
T_ = open(H_ + '/town_street.py', encoding='utf8').read(); SH = 'arrive'; exec(T_[T_.index('# 2) 빛'):T_.index('# 3) 거리 한 칸')])
PS = E('PASS'); YC, X1, D_ = -14.3, 6.2, 44.0; car = CONV[0][1]
s.view_layers[0].use_pass_object_index = True
gn_ = M['glassf'].node_tree.nodes; [n for n in gn_ if n.type == 'MATH' and n.operation == 'GREATER_THAN'][0].inputs[1].default_value = .55; [n for n in gn_ if n.type == 'MATH' and n.operation == 'MULTIPLY'][0].inputs[1].default_value = 1.15; gn_['Principled BSDF'].inputs['Emission Color'].default_value = (*lin('FFB730')[:3], 1)
# 아직 오지 않은 것은 뺀다: 서 있던 지휘차 · 구조공작차 · 구조버스, 그 대원들, 뒤에 생기는 통제선 · 사다리
kill = {'bus', 'cmd', 'resc', 'ritg', 'man2_crew_stand', 'man2_resc_radio'}; pos = [bpy.data.objects[n].location.copy() for n in ('bus', 'cmd', 'resc')]
for o in list(bpy.data.objects):
    if o.name in kill or o.name.startswith('man2_rescM'): [bpy.data.objects.remove(k) for k in list(o.children_recursive)]; bpy.data.objects.remove(o)
for o in list(bpy.data.objects):
    if o.type == 'LIGHT' and not o.parent and any((o.location - p).length < 5.5 for p in pos): bpy.data.objects.remove(o)
for b in [c[1] for c in CONV]: b.animation_data_clear()
for b in [c[1] for c in CONV[1:]]: b.location = (-400, 0, -50)
# 둘레 공장은 지붕 · 벽 색을 저마다 다르게(불난 공장의 파란 지붕은 그대로)
i_ = 0
for o in bpy.data.objects:
    if o.type != 'MESH': continue
    ns = [m.name if m else '' for m in o.data.materials]
    if o.name.startswith('fac') and any(n in ('rGray', 'rGr2', 'rGr3') for n in ns):
        o.data = o.data.copy(); rk, wk = ('rA', 'rB', 'rD', 'rC', 'rB', 'rG', 'rF')[i_ % 7], ('wA', 'wC', 'wB', 'wE', 'wD', 'wF')[i_ % 6]; i_ += 1
        for j, n in enumerate(ns):
            if n in ('rGray', 'rGr2', 'rGr3'): o.data.materials[j] = M[rk]
            if n in ('wWhite', 'wCream', 'wGray', 'wBlue', 'wTan'): o.data.materials[j] = M[wk]
        print('지붕', o.name, [round(v) for v in o.matrix_world.translation], rk, wk, flush=True)
h = bpy.data.lights.new('hd', 'SPOT'); h.energy = 430; h.color = (1, .9, .72); h.spot_size = R(62); h.spot_blend = .8; o = bpy.data.objects.new('hd', h); s.collection.objects.link(o); o.parent = car; o.location = (-3.6, 0, 1.0); o.rotation_euler = (R(78), 0, R(90)); o.visible_camera = o.visible_glossy = False
bpy.context.view_layer.update(); exec(open(H_ + '/logo3d.py', encoding='utf8').read())
for o in [car, *car.children_recursive]: o.pass_index = 7
if E('TR3'): glow3()
# 연기: 창의 불(SIM) + 지붕 위 기둥(SIM2)
lk_ = open(H_ + '/town_look.py', encoding='utf8').read(); os.environ.setdefault('DK', '2.5'); os.environ.setdefault('FK', '.3'); exec(lk_[lk_.index('if VS and bpy.data.materials'):lk_.index('RT_ = []')])
v2 = bpy.data.volumes.get('smoke2')
BL = [o for o in bpy.data.objects if o.type == 'LIGHT' and o in beac]; B0 = [o.location.copy() for o in BL]; print('경광등', len(BL), flush=True)
co.animation_data_clear(); p, q = Vector((-23, -20.0, 9.0)), Vector((14, -1.5, 7.6)); co.location = p; co.rotation_euler = (q - p).to_track_quat('-Z', 'Y').to_euler(); cam.lens = 23; mxl.inputs['To Min'].default_value = 3; mxl.inputs['To Max'].default_value = 1; cam.shift_y = 0
def cx(f): u = min(1, max(-.1, f / 108)); return X1 - D_ * (1 - u) ** 2
def put_(f, key=False):
    x = cx(f); dip = .018 * math.exp(-max(0, f - 100) / 9) * math.sin(max(0, f - 96) / 3.2) if f > 96 else 0
    car.location = (x, YC, -.06) if PS == 'car' else (-400, 0, -50); car.rotation_euler = (0, -R(.9) * max(0, min(1, (f - 40) / 50)) * (1 if f < 104 else math.exp(-(f - 104) / 6)) + dip, math.pi)
    if key: car.keyframe_insert('location', frame=f); car.keyframe_insert('rotation_euler', frame=f)
WC = [c for c in car.children if c.name.startswith('wh') or 'wheel' in c.name]; print('바퀴', [c.name for c in car.children][:12], len(WC), flush=True)
def lights(f):
    for i, o in enumerate(BL): a = .5 + .5 * math.sin(2 * math.pi * f / 24 + i * 2.1) if PS == 'car' else .5; o.data.energy = 60 + 120 * a
import json; bpy.utils.expose_bundled_modules(); import OpenImageIO as oiio
s.render.image_settings.media_type = 'MULTI_LAYER_IMAGE'; s.render.image_settings.file_format = 'OPEN_EXR_MULTILAYER'
rd_ = T_[T_.index('def save_(p_, a_)'):T_.index('SV = [save_]')]; exec(rd_)
s.render.use_motion_blur = PS == 'car'; s.render.motion_blur_shutter = .4
fA, fB, fS = int(E('F0', 0)), int(E('F1', 0)), int(E('FS', 1))
if PS == 'car':
    for f in range(fA - 1, fB + 2): put_(f, True)
if PS != 'vol':
    for o in bpy.data.objects:
        if o.type == 'VOLUME': o.hide_render = True
c_y = s.cycles; c_y.denoising_quality = 'BALANCED'; c_y.denoising_prefilter = 'ACCURATE'; c_y.max_bounces = 2; c_y.diffuse_bounces = 1; c_y.glossy_bounces = 2      # 반사 횟수만 줄여 빠르게
for f in range(fA, fB + 1, fS):
    fp = '%s/%s_%04d.png' % (OD, PS, f)
    if os.path.exists(fp[:-3] + 'json'): continue
    s.frame_set(f)
    if PS != 'car': put_(f)
    lights(f)
    if PS == 'vol':
        VS.filepath = os.path.abspath('%s/f_%04d.vdb' % (E('SIM'), 80 + f)); v2.filepath = os.path.abspath('%s/f_%04d.vdb' % (E('SIMR'), 206 + f))
        for i, v_ in enumerate(VJ): v_.filepath = jetf(i, f % 48)
    tm = time.time(); ex = fp[:-3] + 'exr'; s.render.filepath = ex; bpy.ops.render.render(write_still=True)
    im = oiio.ImageInput.open(ex); CHN, PXS, n_ = [], [], 0
    while im.seek_subimage(n_, 0): CHN += ['%d.%s' % (n_, c_) for c_ in im.spec().channelnames]; PXS.append(np.asarray(im.read_image(n_, 0, 0, im.spec().nchannels, 'float'))); n_ += 1
    im.close(); os.remove(ex); px = np.concatenate(PXS, -1); ix = []
    for K_ in 'RGB': ix.append([i for i, c_ in enumerate(CHN) if 'Combined' in c_ and c_.endswith('.' + K_)][0])
    ii = [i for i, c_ in enumerate(CHN) if 'Index' in c_][0]; v = np.clip(px[..., ix] * 2 ** .42, 0, 1); v = np.where(v <= .0031308, v * 12.92, 1.055 * v ** (1 / 2.4) - .055); save_(fp, (v * 255 + .5).astype(np.uint8)); save_(fp[:-4] + '_m.png', ((np.rint(px[..., ii:ii + 1]) == 7) * 255).astype(np.uint8))
    L = dict(car=[round(k_, 4) for k_ in w2c(s, co, Vector((cx(f), YC, 2.6)))], pump=[round(k_, 4) for k_ in w2c(s, co, Vector((-2.5, -8.6, 3.2)))], fire=[round(k_, 4) for k_ in w2c(s, co, Vector((27, 0, 6.3)))], smoke=[round(k_, 4) for k_ in w2c(s, co, Vector((26, 8, 17)))]); json.dump(L, open(fp[:-3] + 'json', 'w')); print('장', f, round(time.time() - tm, 1), flush=True)
os._exit(0)
