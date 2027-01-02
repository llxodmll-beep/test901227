"""33쪽 탈출 장면의 움직이는 인물: 뛰는 걸음 16단계씩 만들어 저장한다.  risk33_men.py <나올 .blend> <갈래: crew|resc|work|cmdr>   이름 = m_<갈래>_<단계>"""
import sys, os, math, time
import numpy as np
H_ = os.path.dirname(os.path.abspath(__file__)); RK_OUT, WHO = sys.argv[1:3]; E = os.environ.get
D_ = H_ + '/../firstin-deck/town'; __file__ = D_ + '/parts.py'; sys.argv = ['x', '/tmp']; exec(open(__file__, encoding='utf8').read()); reset(); mats(); exec(open(D_ + '/mini3d.py', encoding='utf8').read())
try: mats()
except Exception as e: print('mats', e)
K = {}; exec(open(H_ + '/kit.py', encoding='utf8').read()); kmats(); exec(open(H_ + '/people.py', encoding='utf8').read()); pmats(); os.environ['HDQ'] = '1.35'; exec(open(H_ + '/people2.py', encoding='utf8').read())
[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
def gait(p, A, lift, lean):      # p 한 걸음 자리 · A 발 벌림 · 딛는 발은 뒤로, 드는 발은 무릎을 들어 앞으로
    ft = lambda q: (A * math.cos(q) - .05, lift * max(0, -math.sin(q)) ** 1.2 * (1.25 if math.cos(q) < 0 else .8)); a, b = 2 * math.pi * p, 2 * math.pi * p + math.pi; (xl, zl), (xr, zr) = ft(a), ft(b); w = math.cos(a)
    return [(xl, .10, zl), (xr, -.10, zr), (-.06 - .15 * w, .31, 1.20), (.16 - .22 * w, .27, 1.10 + .07 * abs(w)), (-.06 + .15 * w, -.31, 1.20), (.16 + .22 * w, -.27, 1.10 + .07 * abs(w)), lean]
for i in range(16 if WHO != 'cmdr' else 8):
    t0 = time.time(); p = i / 16
    if WHO == 'crew': q = gait(p, .40, .30, .17)
    elif WHO == 'resc': q = gait(p, .28, .17, .11); q[2], q[3] = (-.05, .40, 1.34), (-.02, .66, 1.34)      # 왼팔로 작업자를 감싼다
    elif WHO == 'work': q = gait(p, .25, .13, .22); q[4], q[5] = (-.04, -.42, 1.42), (.02, -.68, 1.47)      # 오른팔을 구조대원 어깨에
    else: w = math.sin(2 * math.pi * i / 8); q = [(.10, .14), (-.08, -.14), (.06, .42, 1.62), (.16 + .07 * w, .40 - .09 * w, 1.93), (.17, -.32, 1.20), (.20, -.15, 1.47), .03]      # 왼팔을 높이 들어 부르고 오른손은 무전기
    POSE['act'] = tuple(q); me = person({'crew': 'crewM', 'resc': 'rescM', 'work': 'work', 'cmdr': 'cmdr'}[WHO], 'act', 3); me.name = 'm_%s_%02d' % (WHO, i); me.use_fake_user = True; z = [v.co.z for v in me.vertices]; print(me.name, len(z), round(min(z), 2), round(max(z), 2), round(time.time() - t0, 1), flush=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(RK_OUT))
