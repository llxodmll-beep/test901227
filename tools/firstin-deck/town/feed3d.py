"""39쪽 드론 영상송출 화면(2026-12-26 사용자 요청: "펌프차가 움직이는 거 같구, 의료소랑 대기하는 대원들 지휘관이 영상보는 모습도 보이게"). town.py feed 가 exec 한다.
3D 대원(검정 헬멧 = 진압 · 적색 = 구조 · 파랑 = 현장지휘관, 공기용기는 은색, 헬멧에 로고 없음) · 임시의료소 · 영상송출장비(모니터 + 받침대) · 사다리차. 사람의 앞 = -Y"""
def fmats():
    for k, *v in (('coat', 'B98A45', .85), ('pant', 'A87A3A', .85), ('refl', 'E8F04A', .4, 0, 0, .5), ('hblk', '1B1C20', .3), ('hred', 'C21722', .3), ('hblu', '1F7FD0', .3), ('skin', 'E0A985', .7), ('mask', '23262C', .2), ('silv', 'D2D6DB', .25, .7), ('boot', '15161A', .6), ('orgc', 'E8621B', .8), ('navy', '232C44', .8)): M[k] = mat(k, *v)
    for k, *v in (('cloth', 'F1EFEA', .85), ('wall_', 'DCD6C8', .9), ('band', 'E8590C', .7), ('mat_', '56605A', .95), ('pad', '4E6A45', .8), ('pil', 'EDEFF2', .8), ('sheet', 'BFD6DE', .8), ('scrn', '7FB6E8', .3, 0, 0, 2.2)): M[k] = mat(k, *v)
def limb(a, b, r, m):      # a → b 원통 + 끝 둥글게
    a, b = Vector(a), Vector(b); d = b - a; o = cyl(0, 0, 0, r, d.length, m, .01, v=14); o.location = (a + b) / 2; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); return [o, ball(*a, r, m), ball(*b, r, m)]
def fig(helm='hblk', pose='stand', scba=True, coat='coat', pant='pant'):
    o = []; C, P_ = M[coat], M[pant]; rf = coat == 'coat'
    for s in (-1, 1):
        o += limb((s * .11, .0, .82), (s * .14, .02, .14), .092, P_) + [box(s * .14, -.04, .06, .15, .30, .13, M['boot'], .04)]
        if rf: o.append(cyl(s * .137, .015, .30, .102, .06, M['refl'], .006, v=14))
    o += [poly([(-.22, .74), (-.24, 1.05), (-.25, 1.36), (-.17, 1.46), (.17, 1.46), (.25, 1.36), (.24, 1.05), (.22, .74)], .27, C, bev=.06)]
    if rf: o += [box(0, 0, .86, .485, .30, .055, M['refl'], .01), box(0, 0, 1.17, .50, .30, .055, M['refl'], .01)]
    hand = dict(stand=((-.20, -.10, .86), (.20, -.10, .86)), radio=((-.16, -.20, 1.42), (.20, -.10, .86)), point=((-.22, -.08, .86), (.34, -.52, 1.36)), pad=((-.13, -.36, 1.05), (.13, -.36, 1.05)))[pose]
    for s, h in zip((-1, 1), hand):
        sh = (s * .25, 0, 1.36); h = Vector(h); el = (Vector(sh) + h) / 2 + Vector((s * .10, .05, -.06)); o += limb(sh, el, .075, C) + limb(el, h, .065, C) + [ball(*h, .062, M['skin'] if not rf else M['boot'])]
        if rf: q = el.lerp(h, .6); o.append(ball(*q, .078, M['refl']))
    if pose == 'radio': o += [box(-.16, -.21, 1.52, .06, .045, .2, M['black'], .01)]
    if pose == 'pad': o += [box(0, -.42, 1.06, .34, .2, .05, M['black'], .02), cyl(0, -.44, 1.16, .008, .2, M['black'], .001, v=6)]
    o += [ball(0, -.01, 1.60, .125, M['skin']), cyl(0, 0, 1.49, .07, .1, M['skin'], .01, v=14)]
    if helm:
        h = M[helm]; o += [ball(0, .01, 1.665, .165, h), cyl(0, .01, 1.655, .20, .025, h, .008, v=24), box(0, .01, 1.80, .045, .30, .05, h, .02)] + [box(0, -.12, 1.60, .17, .06, .11, M['mask'], .03)] + [box(s * .155, .02, 1.70, .02, .10, .05, M['refl'], .008) for s in (-1, 1)]
    else: o.append(ball(0, .015, 1.655, .13, M['hblk']))
    if scba: o += [box(0, .17, 1.12, .28, .06, .52, M['boot'], .03), cyl(0, .26, 1.13, .092, .52, M['silv'], .05, v=20), cyl(0, .26, .84, .035, .08, M['boot'], .01, v=10)] + [box(s * .13, -.135, 1.22, .05, .03, .44, M['boot'], .01) for s in (-1, 1)]
    return join(o, 'fig')
def tent():
    src = open(D_ + '/tent3d.py', encoding='utf8').read(); a = src.index('def tri('); b = src.index('AL, EL = '); before = set(bpy.data.objects); L, W, E, PK = 3.2, 2.4, 2.42, 3.12; import re as _re
    for k in set(_re.findall(r"M\['(\w+)'\]", src[a:b])): M.setdefault(k, M['white'])
    g = dict(globals(), L=L, W=W, E=E, PK=PK, PX=80); exec(src[a:b], g); return join([o for o in bpy.data.objects if o not in before], 'tent')
def monitor3():
    o = [box(0, 0, 1.62, 1.34, .08, .80, M['black'], .03), box(0, -.045, 1.62, 1.24, .01, .70, M['scrn'], .003), cyl(0, .05, 1.1, .035, .5, M['dark'], .005, v=12)]
    # 화면 속: 건물과 불빛
    o += [box(-.02, -.054, 1.56, .34, .006, .46, M['stone'], .002), box(-.08, -.059, 1.60, .10, .006, .07, M['win'], .002), box(.02, -.054, 1.32, 1.2, .006, .06, M['road'], .002), box(.40, -.06, 1.36, .22, .006, .06, M['red'], .002)]
    for a in (90, 210, 330): o += limb((0, .05, .95), (.48 * math.cos(R(a)), .05 + .48 * math.sin(R(a)), .02), .022, M['dark'])
    return join(o, 'mon')
def aerial():
    """사다리차: 펌프차 운전실 + 긴 차대 + 회전대 + 접은 사다리 세 겹"""
    W = 2.4; L0 = -4.9; o = cab(2.35, L0, False); b0, b1 = -2.4, 4.9
    o += [box((b0 + b1) / 2, 0, 1.18, b1 - b0, W, 1.02, M['org'], .06), box(0, 0, .6, 9.2, 1.5, .34, M['dark'], .04), box((b0 + b1) / 2, 0, 1.71, b1 - b0 - .1, W - .1, .05, M['steel'], .01)]
    for s in (-1, 1):
        y = s * (W / 2 + .012); o += shutter(b0 + .15, .2, y, .86, 1.5) + shutter(1.0, 2.0, y, .86, 1.5) + checker(b0 + .06, b1 - .06, y, 1.62, .22) + [text('119', 3.9, s * (W / 2 + .05), 1.2, .6, M['red'], (90, 0, 0 if s < 0 else 180))]
        o += wheel(-3.9, s * 1.02, s=s) + wheel(2.45, s * 1.02, s=s) + wheel(3.5, s * 1.02, s=s) + [box(x, s * (W / 2 + .42), .16, .5, .5, .1, M['yel'], .03) for x in (-2.0, 4.4)] + [box(x, s * (W / 2 + .2), .5, .2, .5, .16, M['steel'], .03) for x in (-2.0, 4.4)]
    o += [cyl(3.4, 0, 1.95, .95, .42, M['org2'], .06, v=36), box(3.7, 0, 2.5, 1.2, 1.3, .8, M['org'], .08), box(3.2, 1.0, 2.4, .7, .6, .9, M['glass'], .05)]
    for i, (w_, z) in enumerate(((.98, 3.05), (.78, 3.24), (.58, 3.42))): o += ladder(-5.2 + i * .1, 4.2 - i * .3, 0, z, w_) + [box((-5.2 + 4.2) / 2, s * w_ / 2, z + .16, 9.0 - i * .4, .035, .035, M['steel'], .006) for s in (-1, 1)] + [box(-4.8 + j * 1.0, s * w_ / 2, z + .08, .035, .03, .16, M['steel'], .004) for s in (-1, 1) for j in range(9)]
    return join(o + [box(-5.3, 0, 2.95, .8, 1.3, .1, M['steel'], .02)] + [box(-5.3 + a, b, 3.25, *(.8, .04) if not a else (.04, 1.3), .6, M['org'], .02) for a, b in ((0, .65), (0, -.65), (-.4, 0), (.4, 0))] + tailend(b1, W, 1.75), 'aerial')
def feedset():
    """현장 배치 — 37 · 39쪽 그림과 같은 순서로 누적된 모습: 의료소 · 구급차(왼쪽) · 지휘관과 모니터 · 대기 대원 · 1선 펌프 · 중요 탱크 · 사다리차 · 옆길의 후착 펌프차 · 물탱크차 · 구급차"""
    fmats(); ff, rs, cm, op, md = fig('hblk'), fig('hred'), fig('hblu', 'radio'), fig(None, 'pad', False, 'navy', 'navy'), fig(None, 'stand', False, 'orgc', 'navy')
    XS = 24.5      # 옆길 가운데
    for q in list(bpy.context.scene.objects):
        if q.type == 'MESH' and q.data and q.name.split('.')[0] in KNAMES and XS - 7.5 < q.location.x < XS + 7.5 and -7.6 < q.location.y < 62 and q.data is not K['pole']: bpy.data.objects.remove(q)
    box(XS, 26, .06, 7.6, 67, .20, M['road'], .0); [box(XS + s * 4.6, 28, .09, 1.6, 71, .24, M['walk'], .02) for s in (-1, 1)]; [box(XS, 1 + i * 6, .165, .14, 2.6, .012, M['line'], 0) for i in range(8)]; [box(XS - 3.2 + i * .92, -9.6 + 1.6, .02, .5, 2.4, .02, M['line'], 0) for i in range(8)]
    place(K['pump'], XS - 1.85, 3.5, .15, 90); place(K['tank'], XS - 1.85, 14.2, .15, 90); place(K['amb'], XS + 1.85, 6.0, .15, 90); place(aerial(), 22.8, -11.1)
    place(tent(), -13.6, -15.0, .0, 0); [place(ff, x, y, 0, a) for x, y, a in ((-8.7, -9.9, 158), (-7.6, -9.6, 172), (-6.5, -9.9, 188))]; [place(rs, x, y, 0, a) for x, y, a in ((-10.9, -10.3, 150), (-10.0, -9.8, 165))]
    place(monitor3(), -5.9, -13.6, 0, -24); place(cm, -6.9, -15.4, 0, 180 - 24); place(op, -9.4, -14.9, 0, 180); place(md, -12.6, -13.2, 0, 160); place(md, -16.9, -13.6, 0, 200)
    place(ff, 3.9, -13.2, 0, 90); place(ff, -1.0, -6.6, .14, 180); place(ff, .1, -6.2, .14, 175); place(ff, 5.6, -7.3, .14, 130); place(ff, 6.6, -7.7, .14, 120)      # 1선 펌프 조작 · 출입구 진압조 · D방면 연소확대 방지
    box(-9.4, -12.2, .015, 1.5, 1.5, .02, M['band'], .0); box(-9.4, -12.2, .022, 1.3, 1.3, .02, M['white'], .0); box(-9.4, -12.2, .03, .9, .9, .02, M['dark'], .0)      # 드론 이착륙장
    q = bpy.data.lights.new('tl', 'AREA'); q.energy = 90; q.color = (1, .82, .58); q.size = 1.6; o = bpy.data.objects.new('tl', q); bpy.context.scene.collection.objects.link(o); o.location = (-13.6, -15.1, 2.2)
    q = bpy.data.lights.new('sl', 'AREA'); q.energy = 900; q.color = (1, .92, .8); q.size = 5; o = bpy.data.objects.new('sl', q); bpy.context.scene.collection.objects.link(o); o.location = (-9, -13.5, 9)
