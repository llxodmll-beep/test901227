"""입체 장면(30쪽 이후) 차량 앞문에 인천소방 로고를 붙이고, 문 둘레만 다시 그린다(2027-01-01 사용자 요청 「30쪽 이후도 로고 넣기」).
anim.py 가 LOGO=<로고 png> 일 때 부른다. 로고는 모형에 붙으므로 어느 각도 · 어느 장에서도 자리가 같다. 바둑 띠는 trucks2.py 가 앞문에서만 비운다(흰 띠는 그대로).
나오는 것: OUTD/p_<장>_<번호>.png(문 둘레 조각) + OUTD/p_<장>.json(자리) → logo3d_comp.py 가 이미 뽑아 둔 낱장에 끼운다"""
import re as re_
LG = {}      # 차 → (앞 x, 가운데 z, 반지름, 옆면 y, 다시 그릴 x0 x1 z0 z1)
for n_, x0_ in dict(pump=-4.2, tank=-5.0, resc=-4.3, aerial=-6.7, knuckle=-5.75, mini=-4.0, tower=-6.0).items(): LG[n_] = (x0_ + .73, 1.345, .235, CW / 2 - .01, x0_ + .22, x0_ + 1.44, 1.02, 1.64)
LG['cmd'] = LG['life'] = (-.60, .90, .185, .95, -.84, -.36, .68, 1.12); LG['bus'] = (-2.42, 1.30, .25, 1.03, -2.94, -1.98, 1.02, 1.58)
def _lmat():
    m = bpy.data.materials.new('inclogo'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N['Principled BSDF']; t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(E('LOGO')); t.interpolation = 'Cubic'; L.new(t.outputs['Color'], p.inputs['Base Color']); L.new(t.outputs['Alpha'], p.inputs['Alpha']); p.inputs['Roughness'].default_value = .30; return m
LM = _lmat(); LQ = []
for o in list(bpy.data.objects):
    k_ = o.type == 'MESH' and re_.match(r'[a-z]+', o.data.name); k_ = k_ and k_.group(0)
    if k_ not in LG: continue
    x_, z_, r_, y_, *bx = LG[k_]
    for s_ in (-1, 1):
        y = s_ * (y_ + .007); P = [(x_ + s_ * a * r_ * -1, y, z_ + b * r_) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]      # 보는 쪽에서 왼쪽 → 오른쪽
        me = bpy.data.meshes.new('inclogo'); me.from_pydata(P, [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', c) for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; me.materials.append(LM); me.update()
        q_ = bpy.data.objects.new('inclogo', me); bpy.context.collection.objects.link(q_); q_.parent = o; q_.visible_shadow = False
        LQ.append((k_, o, s_, [Vector((a, y, b)) for a, b in ((bx[0], bx[2]), (bx[1], bx[2]), (bx[1], bx[3]), (bx[0], bx[3]))], (Vector((x_, y, z_)), r_)))
print('로고', len(LQ), flush=True)
def logo_boxes():
    from bpy_extras.object_utils import world_to_camera_view as wc
    bpy.context.view_layer.update(); W, H = s.render.resolution_x, s.render.resolution_y; R_ = []; cp = co.matrix_world.translation
    for k_, o, s_, Q, (c, r_) in LQ:
        m = o.matrix_world; n = (m.to_3x3() @ Vector((0, s_, 0))).normalized(); v = cp - m @ c
        if n.dot(v.normalized()) < .05: continue
        pr = lambda p: (lambda w: (w.x * W, (1 - w.y) * H, w.z))(wc(s, co, m @ p)); q = [pr(p) for p in Q]; e = [pr(c + Vector((r_ * math.cos(a), 0, r_ * math.sin(a)))) for a in np.linspace(0, 6.28, 13)[:-1]]
        if min(p[2] for p in q) < .3: continue
        X, Y = [p[0] for p in q], [p[1] for p in q]
        if max(X) < 0 or min(X) > W or max(Y) < 0 or min(Y) > H: continue
        R_.append(dict(k=k_, q=[[round(a, 2) for a in p[:2]] for p in q], w=round(max(p[0] for p in e) - min(p[0] for p in e), 1), h=round(max(p[1] for p in e) - min(p[1] for p in e), 1), c=[round(a, 1) for a in pr(c)[:2]], b=[min(X), min(Y), max(X), max(Y)]))
    return R_
def logo_render(fr):
    import json as js; W, H = s.render.resolution_x, s.render.resolution_y; L = [d for d in logo_boxes() if max(d['w'], d['h']) >= float(E('LMIN', 2.5))]; B = []
    for d in L:
        a, b, c, e = d.pop('b'); m = 14; B.append([max(0, int(a) - m), max(0, int(b) - m), min(W, int(c) + m), min(H, int(e) + m)])
    go_ = True
    while go_:      # 가까운 상자는 하나로 묶는다
        go_ = False
        for i in range(len(B)):
            for j in range(i + 1, len(B)):
                a, b = B[i], B[j]; u = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]
                if (u[2] - u[0]) * (u[3] - u[1]) < 1.25 * ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1])) + 9000: B[i] = u; B.pop(j); go_ = True; break
            if go_: break
    js.dump(dict(L=L, B=B), open('%s/p_%04d.json' % (OD, fr), 'w'))
    if E('LOGO_SIZE'): print('크기', fr, [(d['k'], d['w'], d['h'], d['c']) for d in L], B, flush=True); return
    s.render.use_border = s.render.use_crop_to_border = True
    for i, (a, b, c, e) in enumerate(B): s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = (a + .2) / W, (c + .2) / W, (H - e + .2) / H, (H - b + .2) / H; s.render.filepath = '%s/p_%04d_%d.png' % (OD, fr, i); bpy.ops.render.render(write_still=True)
