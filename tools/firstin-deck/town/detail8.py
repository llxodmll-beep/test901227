"""하늘에서 본 출동 행렬 · 도착 영상의 차량 보강(2026-12-27 사용자 요청: "출동중 차량 디테일 살려", "주변 주차 차량이 너무비슷해 트럭이랑 등등 다르게").
town.py 가 CARS8=1 일 때 부른다: ① 주차 차량을 cars3d.py 의 8종으로 ② 펌프차 · 물탱크차 · 구급차에 뒤 경고 사선 · 손잡이 · 발판 · 지붕 119 · 안테나 · 흡수관 · 옆 표시등을 더한다"""
_s = open(D_ + '/cars3d.py', encoding='utf8').read(); exec(_s[_s.index("for k, *v in (('silver'"):_s.index('# ── 빛:')])
if os.environ.get('CARFRONT', '1') == '1': exec(open(D_ + '/carfront.py', encoding='utf8').read())      # 앞모습(2026-12-28)
_mx = __import__('mathutils').Matrix.Rotation(math.pi / 2, 4, 'Z')
for n_ in V_: q_ = V_[n_](); q_.transform(_mx); K['p_' + n_] = q_
def more(k, objs): o = bpy.data.objects.new('t', K[k].copy()); bpy.context.collection.objects.link(o); K[k] = join([o] + objs, k)
def warn(x, W, z0, z1):      # 뒤 아래쪽 노랑 · 빨강 경고 사선
    o = [box(x, 0, (z0 + z1) / 2, .02, W, z1 - z0, M['yel'], .004)]; h = z1 - z0; n = int(W / .3)
    for i in range(n):
        s = -1 if i < n / 2 else 1; c = -W / 2 + W * (i + .5) / n; q = poly([(c - .075 - s * h * .3, z0), (c + .075 - s * h * .3, z0), (c + .075 + s * h * .3, z1), (c - .075 + s * h * .3, z1)], .012, M['red'], bev=0, rot=(0, 0, 90)); q.location.x = x + .014; o.append(q)
    return o
for k, x, zt, xc, tz, sz in (('pump', 3.45, 2.77, -1.62, 2.80, .95), ('tank', 4.2, 2.62, -2.72, 2.80, .62)):
    o = warn(x + .10, 2.0, .80, 1.02) + [text('119', xc, 0, tz + .01, sz, M['white'], (0, 0, 90)), box(x + .30, 0, .50, .34, 2.1, .05, M['steel'], .01)] + [rod((x + .13, s * 1.10, 1.5), (x + .13, s * 1.10, zt - .55), .022, M['steel']) for s in (-1, 1)] + [rod((x + .02, s * 1.10, z), (x + .13, s * 1.10, z), .018, M['steel']) for s in (-1, 1) for z in (1.5, zt - .55)]
    o += [rod((xc + .55, s * .95, 2.78), (xc + .72, s * .95, 3.75), .013, M['dark']) for s in (-1,)] + [box(x - .4 - i * 1.1, s * 1.19, .80, .10, .03, .05, M['sg'], .01) for i in range(6 if k == 'tank' else 4) for s in (-1, 1)] + [box(x - .55, s * .98, .30, .03, .32, .34, M['dark'], .01) for s in (-1, 1)]
    if k == 'pump': o += [cyl(1.35, s * .98, 2.95, .085, 3.6, M['dark'], .02, (0, 90, 0), 20) for s in (1,)] + [cyl(1.35 + d, .98, 2.95, .10, .10, M['steel'], .01, (0, 90, 0), 20) for d in (-1.75, 0, 1.75)] + [cyl(-.55, .55, 3.05, .03, .5, M['steel'], .005), box(-.55, .55, 3.36, .14, .46, .18, M['white'], .03)]
    else: o += [rod((-1.8, y, 2.98), (3.9, y, 2.98), .02, M['steel']) for y in (-.5, .5)] + [rod((4.3, y, 1.1), (4.3, y, 2.95), .022, M['steel']) for y in (.55, .85)] + [rod((4.3, .55, z), (4.3, .85, z), .016, M['steel']) for z in (1.35, 1.65, 1.95, 2.25, 2.55, 2.8)]
    more(k, o)
more('amb', warn(2.86, 1.7, .62, .80) + [text('119', .95, 0, 2.79, .95, M['red'], (0, 0, 90)), box(-.05, 0, 2.80, .5, .7, .10, M['white'], .04)] + [box(2.9, 0, .38, .30, 1.6, .05, M['steel'], .01)] + [rod((2.80, s * .90, 1.62), (2.80, s * .90, 2.12), .018, M['steel']) for s in (-1, 1)])
PK = ((14, 'p_sedan'), (22.5, 'p_boxt'), (30, 'p_suv'), (41, 'p_taxi'), (49, 'p_cargo'), (56.5, 'p_van'))
K['c1'], K['c2'], K['c3'] = K['p_hatch'], K['p_kei'], K['p_suv']
