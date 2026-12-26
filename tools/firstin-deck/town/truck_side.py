"""51쪽 점수 길 위를 달리는 펌프차 옆모습(2026-12-26). 쓰는 법: python truck_side.py <parts.blend> <출력 폴더> → side0.png · side1.png(경광등 왼쪽 · 오른쪽)"""
import bpy, sys, math
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; R = math.radians
with bpy.data.libraries.load(sys.argv[1]) as (a, b): b.meshes = ['K_pump']; b.materials = list(a.materials)
o = bpy.data.objects.new('p', bpy.data.meshes['K_pump']); s.collection.objects.link(o); o.rotation_euler[2] = math.pi; bpy.context.view_layer.update()
P = [o.matrix_world @ v.co for v in o.data.vertices]; lo = [min(p[i] for p in P) for i in range(3)]; hi = [max(p[i] for p in P) for i in range(3)]; print('크기', lo, hi)
c = Vector([(lo[i] + hi[i]) / 2 for i in range(3)]); cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); s.collection.objects.link(co); s.camera = co; cam.type = 'ORTHO'; cam.ortho_scale = (hi[0] - lo[0]) * 1.12
v = Vector((math.sin(R(8)), -math.cos(R(8)), math.tan(R(9)))); co.location = c + v * 40; co.rotation_euler = (-v).to_track_quat('-Z', 'Y').to_euler(); cam.clip_end = 200
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.62, .62, .82, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .75
for d, e, col in (((.5, .8, -1), 2.3, (1, .93, .88)), ((-.8, .5, -.4), .8, (.8, .8, 1))): l = bpy.data.lights.new('s', 'SUN'); l.energy = e; l.color = col; l.angle = .2; q = bpy.data.objects.new('s', l); s.collection.objects.link(q); q.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler()
bl = bpy.data.lights.new('b', 'POINT'); bl.energy = 260; bl.color = (1, .06, .03); bl.shadow_soft_size = .3; bo = bpy.data.objects.new('b', bl); s.collection.objects.link(bo)
r = s.render; r.engine = 'CYCLES'; s.cycles.samples = 48; s.cycles.use_denoising = True; s.cycles.max_bounces = 4; r.film_transparent = True; s.view_settings.view_transform = 'Standard'; r.resolution_x, r.resolution_y = 720, 400; r.threads_mode = 'FIXED'; r.threads = 2; r.image_settings.color_mode = 'RGBA'
for k, y in enumerate((-.7, .7)): bo.location = (2.75, y, 3.6); r.filepath = '%s/side%d.png' % (sys.argv[2], k); bpy.ops.render.render(write_still=True)
