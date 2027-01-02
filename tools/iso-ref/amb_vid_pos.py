"""영상 속 구급차 문의 로고 자리 구하기(Blender 파이썬으로 돌린다): 해설집 입체 동네(tools/firstin-deck/town/town.py)를 그대로 세워, 장마다 구급차 앞문 두 곳의 네 모서리(화면 비율)와 가려진 곳(G×G 눈금)을 적는다. 그림은 그리지 않는다.
  LIB=… MINI=1 CARS8=1 HQ=1 FPS=30(feed 는 FPS=15 W=1280 H=860) <bpy 파이썬> amb_vid_pos.py <loop|arr|orb|feed> <나올 json> <시작> <끝> [간격]"""
import os, sys, json
H_ = os.path.dirname(os.path.abspath(__file__)); T_ = os.path.join(H_, '../firstin-deck/town/town.py'); MD, OUTJ, A0, A1 = sys.argv[1], os.path.abspath(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); SP = int(sys.argv[5]) if len(sys.argv) > 5 else 1
os.environ.setdefault('W', '1920'); os.environ.setdefault('H', '1080')
sys.argv = ['town.py', MD, os.path.dirname(OUTJ) + '/_x', '0', '0']; __file__ = os.path.abspath(T_); exec(compile(open(T_, encoding='utf8').read(), T_, 'exec'))
from bpy_extras.object_utils import world_to_camera_view as WV
G, LX, LZ, LS = 20, -.57, .80, .54      # 눈금 · 앞문 가운데(모형 좌표) · 로고 지름(m)
for b_ in [globals().get('SB')] + list(globals().get('FB', [])) + [globals().get('VB'), globals().get('RB')]:
    if b_: b_[0].hide_viewport = True      # 연기 · 불 · 사람 그림판은 네모 판이라 가림에서 뺀다
RO.hide_viewport = True; [setattr(o, 'hide_viewport', True) for o in RT]
E_ = TR['amb'][0]; R_ = {}; from mathutils import Matrix
EXTRA = [Matrix.Translation((26.35, 6.0, .15)) @ Matrix.Rotation(math.pi / 2, 4, 'Z')] if MD == 'feed' else []      # 드론 영상 화면: 옆길의 둘째 구급차(feed3d.py 와 같은 자리)
for f in range(A0, min(A1, N), SP):
    frame(f); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); c0 = co.matrix_world.translation; r = []
    for mw, sd in [(m_, d_) for m_ in [E_.matrix_world.copy()] + EXTRA for d_ in (-1, 1)]:
        y = sd * (1.98 / 2 + .02); pt = lambda u, v: mw @ Vector((LX + (-sd) * (u - .5) * LS, y, LZ + (.5 - v) * LS))      # u 는 글 읽는 방향
        n = mw.to_3x3() @ Vector((0, sd, 0)); m = pt(.5, .5); fc = (c0 - m).normalized().dot(n)
        if fc <= .04: r.append(None); continue
        q = [WV(s, co, pt(*a)) for a in ((0, 0), (1, 0), (1, 1), (0, 1))]
        if min(v.z for v in q) < 1 or max(v.x for v in q) < 0 or min(v.x for v in q) > 1 or max(v.y for v in q) < 0 or min(v.y for v in q) > 1: r.append(None); continue
        vis = ''
        for j in range(G):
            for i in range(G):
                p = pt((i + .5) / G, (j + .5) / G); d = p - c0; L_ = d.length; h = s.ray_cast(dg, c0, d / L_, distance=L_ - .02); vis += '0' if h[0] else '1'
        r.append(dict(q=[[round(v.x, 6), round(1 - v.y, 6)] for v in q], fc=round(fc, 3), vis=vis))
    R_[f] = r
json.dump(dict(n=N, G=G, f=R_), open(OUTJ, 'w')); print(MD, N, len(R_), 'ok')
