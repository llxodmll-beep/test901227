"""33쪽 현장에 사다리차 · 복식사다리를 세운다.  risk33_set.py <들어갈 .blend> <ladder.blend> <나올 .blend>"""
import bpy, sys, math
bpy.ops.wm.open_mainfile(filepath=sys.argv[1])
with bpy.data.libraries.load(sys.argv[2]) as (s, d): d.meshes = ['rl_aerial', 'rl_double']
def put(n, loc, rot): o = bpy.data.objects.new(n, bpy.data.meshes[n]); o.location = loc; o.rotation_euler = [math.radians(v) for v in rot]; o.rotation_mode = 'XYZ'; bpy.context.collection.objects.link(o); return o
put('rl_aerial', (-25.0, -24.5, 0), (0, 0, 0))
o = put('rl_double', (-10.5, -14.6, 0), (0, 19, 90)); o.scale = (1.35, 1.3, 1.02)      # 벽 쪽으로 기댐(약 70도)
bpy.context.view_layer.update()
for o in bpy.data.objects:
    if o.name.startswith('rl_'): b = [o.matrix_world @ __import__('mathutils').Vector(c) for c in o.bound_box]; print('놓음', o.name, [round(f(p[i] for p in b), 1) for i in range(3) for f in (min, max)])
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[3])
