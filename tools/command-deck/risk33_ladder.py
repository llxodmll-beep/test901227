"""33쪽 비상탈출로(2027-01-03 사용자 지시: 복식사다리 + 사다리차). 불에서 먼 왼쪽 2층 창 두 곳에 댄다. → ladder.blend 의 메시 rl_aerial · rl_double
  risk33_ladder.py <나올 .blend>"""
import sys, os, math
H_ = os.path.dirname(os.path.abspath(__file__)); RL_OUT = os.path.abspath(sys.argv[1])
D_ = H_ + '/../firstin-deck/town'; __file__ = D_ + '/parts.py'; sys.argv = ['x', '/tmp']; exec(open(__file__, encoding='utf8').read()); reset(); mats(); exec(open(D_ + '/mini3d.py', encoding='utf8').read())
try: mats()
except Exception as e: print('mats', e)
K = {}; exec(open(H_ + '/kit.py', encoding='utf8').read()); kmats()
exec(open(H_ + '/people.py', encoding='utf8').read()); pmats(); exec(open(H_ + '/trucks.py', encoding='utf8').read()); tmats()
[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
r = aerialT(yaw=67, el=13, ext=(6.6, 6.0, 5.6, 5.2), out=(0, 2.3, 2.1, 1.9)); print('끝', r[1]); m = r[0]; m = m.data if hasattr(m, 'data') else m; m.name = 'rl_aerial'; m.use_fake_user = True
# 복식사다리(두 단): 아래 단 + 위로 뽑은 위 단, 옆 보 · 디딤대 · 도르래 줄 · 발굽
q = MB(); L1, L2, O = 4.0, 3.7, 2.35; w1, w2_ = .46, .37
q.T = Matrix.Rotation(math.radians(-90), 4, 'Y')      # x = 사다리 길이 방향 → 위
for L, w, y, o in ((L1, w1, 0, 0), (L2, w2_, .07, O)):
    for s in (-1, 1): q.box(o + L / 2, s * w / 2, y, L, .035, .075, 'chr')
    n = int(L / .30); [q.tube((o + .15 + i * (L - .3) / (n - 1), -w / 2, y), (o + .15 + i * (L - .3) / (n - 1), w / 2, y), .016, 'chr', 8) for i in range(n)]
for s in (-1, 1): q.box(.05, s * w1 / 2, 0, .12, .07, .13, 'blk'); q.box(O + L2 - .06, s * w2_ / 2, .07, .14, .05, .09, 'blk'); q.box(L1 - .10, s * w1 / 2, .04, .16, .05, .16, 'redP'); q.box(O + .12, s * w2_ / 2, .05, .16, .05, .14, 'redP')
q.tube((.5, .05, .045), (L1 - .1, .05, .045), .012, 'yelP', 6); q.tube((.5, -.02, .045), (L1 - .1, -.02, .045), .012, 'yelP', 6); q.T = Matrix.Identity(4); d = q.mesh('rl_double', .004, 1); d = d.data if hasattr(d, 'data') else d; d.name = 'rl_double'; d.use_fake_user = True
print('메시', m.name, len(m.vertices), d.name, len(d.vertices), [round(v, 2) for v in (max(v.co.z for v in d.vertices), max(v.co.x for v in d.vertices))]); bpy.ops.wm.save_as_mainfile(filepath=RL_OUT)
