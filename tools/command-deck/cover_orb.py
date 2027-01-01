"""표지(2쪽) 모니터 속 드론 영상(2027-01-02 사용자 요청: 드론이 현장을 한 바퀴 돌며 찍는 화면). 표지 그림과 같은 현장을 입체로: 긴 공장 · 앞 고가사다리차 · 왼쪽 굴절사다리차 · 뒤 무인방수탑차 · 물탱크차 둘 · 오른쪽은 비움.
원점 = 공장 가운데(44 × 20 m) · 앞 = -y · 왼쪽 = -x.   <bpy 파이썬> cover_orb.py <나올 폴더> 처음 끝 간격    → %04d.png + cam.json. 불 · 연기 · 물줄기는 cover_live.py 가 얹는다"""
import sys, os, math, random, json
import numpy as np
H_ = os.path.dirname(os.path.abspath(__file__)); A_ = sys.argv[1:]; E = os.environ.get
D_ = H_ + '/../firstin-deck/town'; __file__ = D_ + '/parts.py'; sys.argv = ['x', '/tmp']; exec(open(__file__, encoding='utf8').read()); reset(); mats()
exec(open(D_ + '/mini3d.py', encoding='utf8').read())
try: mats()
except Exception as e: print('mats', e)
K = {}; exec(open(H_ + '/kit.py', encoding='utf8').read()); kmats(); exec(open(H_ + '/people.py', encoding='utf8').read()); pmats(); exec(open(H_ + '/trucks.py', encoding='utf8').read()); tmats()
[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
def col(m, h, r=None):
    b = M[m].node_tree.nodes['Principled BSDF']; [M[m].node_tree.links.remove(l) for l in list(b.inputs['Base Color'].links)]; b.inputs['Base Color'].default_value = lin(h)
    if r is not None: b.inputs['Roughness'].default_value = r
col('rBlue', '2F62C4', .45); col('asph', '2A2F42', .22); col('rdB', 'E8541A'); col('orB', 'E8541A')
burnt = lambda p: min(math.hypot((p.x - a) / 1.35, p.y - b) - r for a, b, r in ((-2., 1., 3.6), (6., -1., 3.2), (13.5, .5, 2.2))) + .35 * math.sin(p.x * 1.7) * math.cos(p.y * 1.3)
q = factory('main', 44, 20, H=7., wall='wGray', roof='rBlue', tr='trim', seed=3, burnt=burnt, doors=(('s', .5, 6., 4.6, .9),)); put(q.mesh('main'))
g = MB(); g.box(0, 0, -.2, 900, 900, .4, 'asph'); put(g.mesh('ground'))
TIP = {}
def truck(fn, k, x, y, rot, s=1.12, **a):
    me, t = fn(**a); put(me, x, y, 0, rot, s); c, n = math.cos(math.radians(rot)), math.sin(math.radians(rot)); t = Vector(t) * s; TIP[k] = [x + c * t.x - n * t.y, y + n * t.x + c * t.y, t.z]
truck(aerialT, 'A', 12, -19, 0, yaw=112, el=50, ext=(7.4, 6.0, 5.4, 4.8), out=(0, 4.6, 4.0, 3.4)); truck(knuckT, 'B', -32, -6, 0, yaw=12, a1=62, a2=8); truck(towerT, 'C', -4, 21, 0, yaw=-70, els=(74, 40, 6, -20))
tk = tankT(); put(tk, 27, -20, 0, 0, 1.12); put(tk, -34, -14, 0, 0, 1.12)
h = MB(); h.pipe([(21.4, -19.5, .1), (20.4, -21.5, .07), (18, -21.4, .07), (16.5, -20.4, .3)], .1, 'hose', 10); h.pipe([(-28.4, -14, .5), (-26.5, -12, .07), (-27, -9, .07), (-29, -7.4, .3)], .1, 'hose', 10); put(h.mesh('hose'))
s = bpy.context.scene; wd = bpy.data.worlds.new('w'); s.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes['Background']; bg.inputs[0].default_value = lin('3B4B9A'); bg.inputs[1].default_value = .95
def lt(k, loc, en, c, size=1.):
    l = bpy.data.lights.new(k, k); l.energy = en; l.color = c; l.specular_factor = 0. if k == 'SUN' else .12
    if k == 'SUN': l.angle = .3
    else: l.shadow_soft_size = size
    o = bpy.data.objects.new(k, l); o.visible_camera = False; o.visible_glossy = False; s.collection.objects.link(o); o.location = loc
    if k == 'SUN': o.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
lt('SUN', (-30, -40, 60), 2.4, (.86, .88, 1)); [lt('POINT', (x, y, 11), 5200, (1, .42, .10), 2.5) for x, y in ((-2, 0), (6, -1), (13, 0))]; lt('POINT', (0, -14, 3), 1500, (1, .45, .12))
s.render.engine = 'CYCLES'; cy = s.cycles; cy.samples = int(E('SPP', 8)); cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 2; cy.use_adaptive_sampling = True; s.render.use_persistent_data = True; s.render.threads_mode = 'FIXED'; s.render.threads = int(E('TH', 1))
s.render.resolution_x, s.render.resolution_y = 448, 296; s.view_settings.view_transform = 'Standard'; s.render.image_settings.file_format = 'PNG'
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); s.collection.objects.link(cam); s.camera = cam; cd.lens = 23; cd.clip_end = 900; N = 384; R = 55.; Z = 38.
def view(i):      # 앞(-y)에서 시작해 위에서 볼 때 시계 방향(앞 → 왼쪽 → 뒤 → 오른쪽)
    a = -math.pi / 2 - 2 * math.pi * i / N; c = Vector((R * math.cos(a), R * .92 * math.sin(a), Z)); cam.location = c; cam.rotation_euler = (Vector((0, 0, 2.5)) - c).to_track_quat('-Z', 'Y').to_euler(); bpy.context.view_layer.update(); return c
if __name__ != 'x':
    O = A_[0]; os.makedirs(O, exist_ok=True); i0, i1, st = map(int, A_[1:4])
    if i0 == 0 and st > 0:
        C = []
        for i in range(N): view(i); C.append([list(r) for r in cam.matrix_world.inverted()])
        json.dump(dict(tip=TIP, cam=C, f=23 / 36 * 448, W=448, H=296), open(O + '/cam.json', 'w'))
    for i in range(i0, i1, st):
        f = O + '/%04d.png' % i
        if os.path.exists(f): continue
        view(i); s.render.filepath = f; bpy.ops.render.render(write_still=True)
