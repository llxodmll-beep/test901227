"""출동 차 밑그림(2026-12-31): 3D 모형을 공장 위 장면과 똑같은 각도(축측 25° · 36°)로 뽑는다. 이 위에 그린 그림은 비틀지 않고 그대로 얹힌다.
  python op_guide.py <차> <나올 폴더>   → <차>.png(자홍 바탕) · <차>.json(그림 점 → 미터)"""
import sys, os, json, math
N, OUT = sys.argv[1], sys.argv[2]; OUT_ = os.path.abspath(OUT); sys.argv = sys.argv[:1]
src = open(os.path.dirname(os.path.abspath(__file__)) + '/scene.py', encoding='utf8').read().split("rn = random.Random(11)")[0]; exec(src)
OUT = OUT_; F_ = dict(tank=tankT, pump=pumpT, cmd=cmdT, resc=rescT, bus=busT); reset2 = [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
me = F_[N](); ob = bpy.data.objects.new(N, me); bpy.context.scene.collection.objects.link(ob); sc = bpy.context.scene
A, B = math.radians(25), math.radians(36); ca, sa, cp, sp = math.cos(A), math.sin(A), math.cos(B), math.sin(B)
rt, up = Vector((ca, -sa, 0)), Vector((sa * sp, ca * sp, cp)); f = up.cross(rt); f = f if f.z < 0 else -f      # 보는 방향
R = Matrix((rt, up, -f)).transposed().to_4x4(); V = [v.co for v in me.vertices]; X = [v.dot(rt) for v in V]; Y = [v.dot(up) for v in V]; cx, cy = (min(X) + max(X)) / 2, (min(Y) + max(Y)) / 2; W_, H2 = 1536, 864; w = max((max(X) - min(X)) * 1.14, (max(Y) - min(Y)) * 1.16 * W_ / H2)
c = bpy.data.cameras.new('g'); c.type = 'ORTHO'; c.ortho_scale = w; c.clip_end = 500; co = bpy.data.objects.new('g', c); sc.collection.objects.link(co); co.matrix_world = Matrix.Translation(rt * cx + up * cy - f * 60) @ R; sc.camera = co
for d, e in (((-.35, -.55, 1), 3.2), ((.6, -.8, .5), 1.2)): l = bpy.data.lights.new('s', 'SUN'); l.energy = e; l.angle = .3; lo = bpy.data.objects.new('s', l); sc.collection.objects.link(lo); lo.rotation_euler = Vector(d).to_track_quat('Z', 'Y').to_euler()
wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; wd.node_tree.nodes['Background'].inputs[0].default_value = (.75, .8, .9, 1); wd.node_tree.nodes['Background'].inputs[1].default_value = .8
sc.render.engine = 'CYCLES'; sc.cycles.samples = 10; sc.cycles.use_denoising = True; sc.render.film_transparent = True; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W_, H2, 100; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.filepath = f'{OUT}/{N}_a.png'; bpy.ops.render.render(write_still=True)
import numpy as np; from PIL import Image; a = Image.open(f'{OUT}/{N}_a.png'); b = Image.new('RGB', a.size, (255, 0, 255)); b.paste(a, (0, 0), a); b.save(f'{OUT}/{N}.png'); json.dump(dict(k=W_ / w, cx=cx, cy=cy, w=W_, h=H2, x0=min(v.x for v in V), x1=max(v.x for v in V), y0=min(v.y for v in V), y1=max(v.y for v in V), bbox=a.getbbox()), open(f'{OUT}/{N}.json', 'w')); print(N, '끝')
