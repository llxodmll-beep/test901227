"""조각 확인용: <파이썬> proof.py <그림.png> men|trucks"""
import sys, os; HH = os.path.dirname(os.path.abspath(__file__)); AA = sys.argv[1:]; E = os.environ.get
D_ = HH + '/../firstin-deck/town'; __file__ = D_ + '/parts.py'; sys.argv = ['x', '/tmp']; exec(open(__file__, encoding='utf8').read()); reset(); mats(); exec(open(D_ + '/mini3d.py', encoding='utf8').read()); mats()
exec(open(HH + '/kit.py', encoding='utf8').read()); kmats(); exec(open(HH + '/people.py', encoding='utf8').read()); pmats()
if os.path.exists(HH + '/trucks.py'): exec(open(HH + '/trucks.py', encoding='utf8').read())
if E('TR3'): K = {}; tmats(); exec(open(HH + '/people2.py', encoding='utf8').read()); exec(open(HH + '/trucks2.py', encoding='utf8').read()); exec(open(HH + '/trucks3.py', encoding='utf8').read())
S = bpy.context.scene; g = MB(); g.box(0, 0, -.1, 90, 90, .2, 'asph'); put(g.mesh('g'))
if AA[1] == 'men':
    tmats()
    L = (('crew', 'stand', 205), ('crew', 'brace', 235), ('crew', 'walk', 60), ('cmdr', 'radio', 215), ('cmdr', 'point', 30), ('crew', 'panel', 330)) if not E('NEW') else (('work', 'sit', 200), ('workM', 'w3', 235), ('rescM', 'help', 220), ('crew', 'therm', 60), ('cmdr', 'therm', 225), ('crewM', 'stand', 205)); [put(person(k, p, i), (i - 2.5) * 1.05 , 0, 0, r - 90 - 40) for i, (k, p, r) in enumerate(L)]; P, T_, ln = (0, -7.5, 2.6), (0, 0, .92), 40
else: P, T_, ln = lineup3() if E('TR3') else lineup()
s = S; H_ = HH
if E('LOGO') and E('TR3'): P0_ = P; bpy.context.view_layer.update(); exec(open(HH + '/logo3d.py', encoding='utf8').read())
P = P0_ if E('LOGO') and E('TR3') else P; s.render.engine = 'CYCLES'; cy = s.cycles; cy.device = 'CPU'; cy.samples = int(E('SPP', 16)); cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 4; s.render.resolution_x, s.render.resolution_y = int(E('PW', 1400)), int(E('PH', 560)); s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = .4
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = lin('B9CFE6'); w.node_tree.nodes['Background'].inputs[1].default_value = .8; l = bpy.data.lights.new('s', 'SUN'); l.energy = 3.8; l.angle = R(3); l.color = (1, .94, .85); o = bpy.data.objects.new('s', l); s.collection.objects.link(o); o.rotation_euler = (R(42), 0, R(-35))
c = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', c); s.collection.objects.link(co); s.camera = co; co.location = P; co.rotation_euler = (Vector(T_) - Vector(P)).to_track_quat('-Z', 'Y').to_euler(); c.lens = ln; s.render.filepath = os.path.abspath(AA[0]); bpy.ops.render.render(write_still=True)
