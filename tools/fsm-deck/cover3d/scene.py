"""V6 표지 영상(2026-12-31): 새벽 방재실 — 표지 구도 → 화재수신기로 다가감 → 구역 표시등 깜빡임 → 표지 구도로 돌아옴.
블렌더(bpy)로 층을 깊이에 나눠 놓고 카메라를 실제로 움직인다(층마다 다르게 움직여 입체감이 생김).
  뒷벽 = Codex 로 근무자를 지운 방재실 바탕(plate.png), 수신기 = Codex 로 그린 앞판(panel.png)을 입힌 상자,
  앞 = 표지에서 오려 낸 근무자(worker.png).
쓰는 법: bv/bin/python scene.py <그림 폴더> <나올 폴더> [처음장 끝장]   (30fps · 300장 = 10초)"""
import bpy, sys, math, os
A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT = A[0], A[1]; F0, F1 = (int(A[2]), int(A[3])) if len(A) > 3 else (1, 300)
W, H = 1920, 1080; FPS = 30; N = 300
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, N
sc.render.engine = 'CYCLES'; sc.cycles.samples = int(os.environ.get('SPP', 12)); sc.cycles.use_denoising = False; sc.cycles.device = 'CPU'
sc.cycles.max_bounces = 0; sc.render.film_transparent = False
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True; sc.world.node_tree.nodes['Background'].inputs[0].default_value = (0, 0, 0, 1)
D = 10.0; FL = 35.0; SW = 36.0
PW = D * SW / FL; PH = PW * H / W           # 마지막 카메라(원점)에서 뒷벽이 화면을 꼭 채우는 크기
def img(name):
    i = bpy.data.images.load(os.path.join(SRC, name)); i.colorspace_settings.name = 'sRGB'; return i
def mat(name, image, alpha=False, gain=1.0, tint=(1, 1, 1), fade=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial'); t = nt.nodes.new('ShaderNodeTexImage'); t.image = image; t.interpolation = 'Cubic'; t.extension = 'CLIP'
    e = nt.nodes.new('ShaderNodeEmission'); e.inputs['Strength'].default_value = gain
    nt.links.new(t.outputs['Color'], e.inputs['Color'])   # 색 맞춤은 그림 파일에서 미리(panel.png 은 어둡게 · 푸르게 맞춘 판)
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader')
    if alpha:
        nt.links.new(t.outputs['Alpha'], mx.inputs[0])
    else: mx.inputs[0].default_value = 1
    if fade is not None:   # 나타나고 사라지는 값(열쇠틀)
        mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; v = nt.nodes.new('ShaderNodeValue'); v.name = 'fade'
        if alpha: nt.links.new(t.outputs['Alpha'], mu.inputs[0])
        else: mu.inputs[0].default_value = 1
        nt.links.new(v.outputs[0], mu.inputs[1]); nt.links.new(mu.outputs[0], mx.inputs[0])
        for f, val in fade: v.outputs[0].default_value = val; v.outputs[0].keyframe_insert('default_value', frame=f)
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(e.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0])
    m.blend_method = 'BLEND' if hasattr(m, 'blend_method') else None
    return m
def plane(name, w, h, loc, m):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc); p = bpy.context.object; p.name = name; p.scale = (w, h, 1); p.data.materials.append(m); return p
def px2w(x, y, d):   # 표지 그림의 한 점 → 깊이 d 에서의 세계 좌표(마지막 구도에서 같은 자리에 보이게)
    k = d / D; return ((x / W - .5) * PW * k, (.5 - y / H) * PH * k, -d)
# 1) 뒷벽
plane('wall', PW, PH, (0, 0, -D), mat('wall', img('plate.png')))
# 2) 수신기 상자(앞판 = Codex 그림). 표지 속 자리: x 895~1150 · y 238~712
DP = D - .16; x0, y0, z = px2w(895, 238, DP); x1, y1, _ = px2w(1150, 712, DP)
pw, ph = x1 - x0, y0 - y1; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
FADE = [(1, 0), (24, 0), (66, 1), (204, 1), (252, 0), (N, 0)]
front = plane('front', pw, ph, (cx, cy, z), mat('front', img('panel.png'), fade=FADE))
sd = bpy.data.materials.new('side'); sd.use_nodes = True; nt = sd.node_tree; nt.nodes.clear()
o = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value = (.055, .06, .07, 1)
tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader'); v = nt.nodes.new('ShaderNodeValue')
for f, val in FADE: v.outputs[0].default_value = val; v.outputs[0].keyframe_insert('default_value', frame=f)
nt.links.new(v.outputs[0], mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(e.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0])
bpy.ops.mesh.primitive_cube_add(size=1, location=(cx, cy, z - .084)); b = bpy.context.object; b.scale = (pw, ph, .16); b.data.materials.append(sd)
# 3) 경보등 · 구역 표시등 · 붉은 번짐 (앞판 그림 기준 자리: 등 = 가로 50% · 세로 5%, 표시창 = 가로 56~84% · 세로 12~40%)
def emit(name, rgb, strength_keys, shape='circle', w=.1, h=.1, loc=(0, 0, 0), soft=False):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value = (*rgb, 1)
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); ad = nt.nodes.new('ShaderNodeAddShader'); mx = nt.nodes.new('ShaderNodeMixShader')
    st = e.inputs['Strength']
    for f, val in strength_keys: st.default_value = val; st.keyframe_insert('default_value', frame=f)
    if soft:   # 가운데가 밝고 바깥으로 풀리는 번짐 — 투명 위에 더하기
        tc = nt.nodes.new('ShaderNodeTexCoord'); gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'
        mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (-.5, -.5, 0)
        nt.links.new(tc.outputs['UV'], mp.inputs[0]); nt.links.new(mp.outputs[0], gr.inputs[0])
        pw_ = nt.nodes.new('ShaderNodeMath'); pw_.operation = 'POWER'; pw_.inputs[1].default_value = 2.2
        nt.links.new(gr.outputs['Fac'], pw_.inputs[0]); nt.links.new(pw_.outputs[0], mx.inputs[0])
        nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(e.outputs[0], mx.inputs[2])
        nt.links.new(tr.outputs[0], ad.inputs[0]); nt.links.new(mx.outputs[0], ad.inputs[1]); nt.links.new(ad.outputs[0], o.inputs[0])
    else:
        nt.links.new(e.outputs[0], o.inputs[0])
    if shape == 'circle': bpy.ops.mesh.primitive_circle_add(vertices=48, radius=w / 2, fill_type='NGON', location=loc)
    else: bpy.ops.mesh.primitive_plane_add(size=1, location=loc); bpy.context.object.scale = (w, h, 1)
    ob = bpy.context.object; ob.name = name; ob.data.materials.append(m); return ob
lx, ly = x0 + pw * .50, y0 - ph * .118   # 앞판 그림 속 경보등 자리
BLINK = lambda a, b, lo, hi, per: [(f, hi if ((f - a) // per) % 2 == 0 else lo) for f in range(a, b + 1, per)]
# 경보등: 처음부터 켜져 있고(표지와 같음) 다가가면 천천히 숨 쉬듯
zx, zy = x0 + pw * .44, y0 - ph * .35   # 표시창 둘째 칸 · 둘째 줄(화재 신호가 들어온 구역)
LAMP3, ZONE3 = (lx, ly, z + .004), (zx, zy, z + .004)   # 빛은 렌더 뒤에 glow.py 가 입힌다(자리만 적어 둠)
# 4) 앞쪽 근무자(깊이 3.6)
DW = 3.6; plane('worker', PW * DW / D, PH * DW / D, (0, 0, -DW), mat('worker', img('worker.png'), alpha=True))
# 5) 카메라: 0~0.5초 표지 구도 → 3.2초까지 수신기로 다가감(수신기가 화면 오른쪽 절반에) → 6.8초까지 머묾 → 9.2초 표지 구도
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = FL; cam.data.sensor_width = SW; cam.data.sensor_fit = 'HORIZONTAL'
near = (cx - 1.62, cy + .05, z + 5.4)   # 수신기가 화면 높이의 약 3/4, 오른쪽 절반에 오게(왼쪽은 제목 자리로 어둡게)
def key(f, loc, yaw=0):
    cam.location = loc; cam.rotation_euler = (0, math.radians(yaw), 0); cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
key(1, (0, 0, 0)); key(14, (0, 0, 0)); key(96, near, -4); key(204, (near[0] + .05, near[1] - .04, near[2] - .16), -4.5); key(276, (0, 0, 0)); key(N, (0, 0, 0))
for fc in cam.animation_data.action.fcurves if hasattr(cam.animation_data.action, 'fcurves') else []:
    for kp in fc.keyframe_points: kp.interpolation = 'BEZIER'; kp.easing = 'AUTO'
for ob in bpy.data.objects:
    ad = ob.animation_data
for m in bpy.data.materials:
    if m.node_tree and m.node_tree.animation_data and m.node_tree.animation_data.action:
        try:
            for fc in m.node_tree.animation_data.action.fcurves:
                for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT' if m.name in ('zone', 'zglow') else 'BEZIER'
        except Exception: pass
import json, mathutils
from bpy_extras.object_utils import world_to_camera_view
pos = {}
for f in range(1, N + 1):
    sc.frame_set(f); pp = {}
    for k, v in (('lamp', LAMP3), ('zone', ZONE3)):
        c = world_to_camera_view(sc, cam, mathutils.Vector(v)); pp[k] = [c.x * W, (1 - c.y) * H]
    d0 = (cam.matrix_world.translation - mathutils.Vector(LAMP3)).length; pp['d'] = d0; pos[f] = pp
json.dump(pos, open(os.path.join(OUT, 'pos.json'), 'w'))
sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = os.path.join(OUT, 'f')
sc.frame_start, sc.frame_end = F0, F1
bpy.ops.render.render(animation=True)
