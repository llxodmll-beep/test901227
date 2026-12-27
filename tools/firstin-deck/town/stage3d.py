"""후착대(펌프차 · 물탱크차)를 현장 그림과 같은 눈높이로, 소화전 옆 옆길 방향을 보게 뽑는다(2026-12-26 사용자 요청 33쪽 "소화전 쪽 도로에 크기와 위치에 맞게 물탱크차도 대기").
쓰는 법: LIB=<parts.blend> CARS8=1 HQ=1 python stage3d.py <pump|tank> <나올 PNG> <방향 각도> [표본 수]. 1m = PX px"""
import sys, os
KIND, OUTF, ANG = sys.argv[1], sys.argv[2], float(sys.argv[3]); N = int(sys.argv[4]) if len(sys.argv) > 4 else 60; D0 = os.path.dirname(os.path.abspath(__file__)); sys.argv = ['x', 'none', '/tmp', '0', '0']
_t = open(D0 + '/town.py', encoding='utf8').read(); __file__ = D0 + '/town.py'; exec(_t[:_t.index("if MODE in ('orb'")])
sc = bpy.context.scene; PX = 60
o = bpy.data.objects.new('car', K[KIND]); sc.collection.objects.link(o); o.rotation_euler[2] = math.radians(ANG)
bpy.ops.mesh.primitive_plane_add(size=60); g = bpy.context.object; g.is_shadow_catcher = True
AL, EL = math.atan(.393), math.asin(.618); v = Vector((math.sin(AL) * math.cos(EL), math.cos(AL) * math.cos(EL), -math.sin(EL))); cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'
T = Vector((0, 0, 1.4)); cam.location = T - v * 40; cam.rotation_euler = v.to_track_quat('-Z', 'Y').to_euler(); WP = 700; cam.data.ortho_scale = WP / PX; sc.render.resolution_x = sc.render.resolution_y = WP; sc.render.resolution_percentage = 150
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.62, .58, .88, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .75
for d, en, c in (((.5, .55, -1), 2.2, (1, .93, .92)), ((-.8, .5, -.7), 1.0, (.80, .76, 1.))): l = bpy.data.lights.new('s', 'SUN'); l.energy = en; l.color = c; l.angle = .35; q = bpy.data.objects.new('s', l); sc.collection.objects.link(q); q.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler()
sc.render.engine = 'CYCLES'; sc.cycles.samples = N; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.render.threads_mode = 'FIXED'; sc.render.threads = 4; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = OUTF; bpy.ops.render.render(write_still=True); print('DONE')
