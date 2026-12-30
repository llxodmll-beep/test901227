"""동작 그림 스무 컷 중 대원이 나오는 17컷의 헬멧을 레퍼런스 헬멧(챙 없는 둥근 셸 · 형광 반사 조각 · 목 가리개)으로 바꾼다(2026-12-26 사용자 요청 「14 · 40 · 42장 헬멧 업그레이드」).
원본 장면(firstin-g-*.jpg)에서 다시 오려 → 4배 화질 올리기(ESRGAN — 결과 RGB 파일을 넘겨줌) → 옛 헬멧을 지우고 새 헬멧을 얹는다 → iso/act2-*.jpg"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, '../../taestep/media/')
# 이름: (장면, 왼쪽, 위, 너비, 높이) — 1920×1080 좌표
CROP = {'dismount': ('arrive', 969, 834, 250, 187), 'run': ('arrive', 1123, 836, 290, 217), 'hose-in': ('entry', 1232, 634, 270, 202), 'pump': ('entry', 1585, 762, 270, 202), 'handover': ('handover', 1374, 822, 310, 232), 'roll': ('after', 1299, 836, 290, 217),
 'dismount-front': ('front', 718, 714, 300, 225), 'dismount-tank': ('arrive', 1420, 722, 250, 187), 'sizeup': ('arrive', 1578, 834, 250, 187), 'radio': ('cmd', 1193, 776, 290, 217), 'standby': ('cmd', 1546, 749, 290, 217),
 'assign': ('assign', 1039, 777, 370, 277), 'door': ('deploy', 1216, 606, 250, 187), 'request': ('request', 1080, 735, 440, 330), 'rescue': ('rescue', 1233, 590, 250, 187), 'stow': ('after', 1065, 802, 270, 202), 'check': ('after', 1574, 834, 250, 187)}
import cv2, numpy as np
Z = 4; g_ = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
def poly(sh, P, s=.7): return g_(cv2.fillPoly(np.zeros(sh, np.uint8), [np.int32(np.float32(P) * 8)], 255, cv2.LINE_AA, 3), s).astype(np.float32) / 255
def tint(f, c):      # 빨간 헬멧 → 검정 · 청록(반사 조각 · 목 가리개는 그대로)
    if c == 'red': return f
    h = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); r = ((h[..., 0] < 11) | (h[..., 0] > 166)) & (h[..., 1] > 95); m = g_(r.astype(np.float32), .6)[..., None]; q = f.astype(np.float32); hi, lo = q.max(2), q.min(2)
    t = np.dstack([14 + .19 * hi + .95 * lo, 12 + .17 * hi + .93 * lo, 11 + .16 * hi + .92 * lo]) if c == 'black' else np.dstack([.63 * hi + .55 * lo, .66 * hi + .55 * lo, .06 * hi + .80 * lo]); return (q * (1 - m) + t * m).clip(0, 255).astype(np.uint8)
def photo(n, P, c):
    a = cv2.imread(M + 'ref-008/helmet-%s-%s.webp' % ('black' if c == 'black' else 'red', n)); w = np.abs(a.astype(np.float32) - np.float32([246, 243, 241])).max(2); al = np.clip((w - 26) / 40, 0, 1); al = cv2.morphologyEx((al > .4).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((25, 25))).astype(np.float32); al = g_(cv2.erode(al, np.ones((5, 5))), 1.5) * poly(al.shape, P, 1.2)
    return np.dstack([tint(a, c), al * 255])
SR = [(48, 252), (62, 208), (90, 160), (130, 100), (190, 55), (270, 25), (345, 27), (425, 55), (495, 105), (540, 160), (564, 220), (572, 290), (598, 350), (590, 366), (648, 420), (697, 480), (700, 510), (660, 536), (580, 554), (528, 550), (468, 505), (428, 452), (392, 412), (340, 405), (290, 385), (255, 350), (246, 325), (225, 300), (130, 270), (55, 262)]
KP = [(135, 300), (145, 190), (170, 120), (230, 60), (320, 25), (380, 10), (440, 25), (530, 70), (585, 130), (605, 195), (612, 300), (600, 380), (660, 480), (660, 530), (560, 556), (390, 566), (200, 556), (95, 530), (92, 480), (160, 380), (155, 310)]
BP = [(108, 64), (107, 50), (110, 38), (117, 26), (127, 16), (138, 9), (152, 4), (172, 5), (192, 14), (204, 26), (210, 40), (215, 60), (216, 84), (206, 92), (209, 99), (219, 112), (214, 120), (195, 122.5), (184, 126), (145, 127.5), (138, 121), (139.5, 111), (146, 93), (138, 87), (130, 79), (120, 72.5), (111, 69)]
FP = [(77, 83), (80, 60), (82, 44), (91, 28), (104, 13), (120, 4), (140, -2), (161, 3), (177, 13), (189, 27), (196, 47), (198.5, 60), (193, 67), (180, 68), (150, 73), (125, 79), (117, 83), (116, 100), (110, 130), (100, 138), (81, 136), (75, 122), (83, 105), (87, 92), (79, 90)]
def cutp(p, P): a = cv2.imread(M + p, -1); q = a.copy(); q[..., 3] = (a[..., 3] * poly(a.shape[:2], P)).astype(np.uint8); return q
def strip(q): h = cv2.cvtColor(q[..., :3].astype(np.uint8), cv2.COLOR_BGR2HSV); return (h[..., 1] > 120) & (h[..., 2] > 90)      # 반사 조각 · 목 덮개(색이 있는 곳)
def jet(q):      # BGRA → 껍데기만 무채색 검정으로(정뒷모습 본과 같은 색, 2026-12-31 사용자 요청)
    f = q.astype(np.float32); y = f[..., :3] @ np.float32([.114, .587, .299]); n = np.interp(y, [0, 40, 70, 100, 150, 200, 255], [0, 12, 27, 52, 118, 185, 240]).astype(np.float32)
    c = strip(q).astype(np.uint8); c = cv2.morphologyEx(c, cv2.MORPH_OPEN, np.ones((3, 3))); c = cv2.GaussianBlur(cv2.dilate(c, np.ones((2, 2))).astype(np.float32), (0, 0), .6)[..., None]
    yy, xx = np.mgrid[:q.shape[0], :q.shape[1]]; low = np.interp(xx, [138, 150, 170, 190, 206], [88, 93.5, 95.5, 94.5, 90.5]); c = np.maximum(c, np.clip(yy - low + .5, 0, 1)[..., None].astype(np.float32))      # 테 아래 목 덮개는 그대로
    f[..., :3] = f[..., :3] * c + n[..., None] * (1 - c); return f
_c = {}
def piece(k, c):      # (조각, 헬멧 가운데 x, y, 헬멧 너비) — k: B 뒤 비스듬(왼쪽 봄) · S 옆(왼쪽 봄) · K 뒤 · F 앞 비스듬(오른쪽 봄)
    if (k, c) in _c: return _c[k, c]
    if k == 'B': q = cutp('iso/s-rescue-back-e3.png', BP); q[..., :3] = tint(q[..., :3], 'black' if c == 'black_old' else c); q = jet(q) if c == 'black' else q; r = (q, 161, 49, 103)
    elif k == 'S': r = (photo('right', SR, c), 322, 205, 535)
    elif k == 'K': r = (photo('back', KP, c), 375, 215, 470)
    else: q = cutp('iso/fig-%s-c.png' % {'black': 'crew', 'teal': 'cmdr', 'red': 'rescue'}[c], FP); r = (q, 139, 45, 119)
    _c[k, c] = r; return r
def put(im, k, c, x, y, w, rot=0, flip=0, dark=1.):      # im: BGR 또는 BGRA(float), 좌표는 im 기준
    q, cx, cy, hw = piece(k, c); q = q.astype(np.float32); q[..., :3] *= q[..., 3:] / 255
    if flip: q = q[:, ::-1]; cx = q.shape[1] - 1 - cx
    s = w / hw; n = max(1, int(round(1 / s / 1.0))) if s < 1 else 1
    if s < .7: q = g_(q, .42 / s)
    A = cv2.getRotationMatrix2D((cx, cy), rot, s); A[:, 2] += (x - cx, y - cy); H, W = im.shape[:2]; t = cv2.warpAffine(q, A, (W, H), flags=cv2.INTER_CUBIC, borderValue=0).clip(0, 255); al = t[..., 3:] / 255
    sh = g_(np.roll(t[..., 3], int(w * .035), 0), w * .035)[..., None] / 255 * .42
    if im.shape[2] == 4: sh = sh * (im[..., 3:] / 255); rgb = im[..., :3] * (1 - sh); a0 = im[..., 3:] / 255; oa = al + a0 * (1 - al); rgb = (t[..., :3] * dark + rgb * a0 * (1 - al)) / np.maximum(oa, 1e-3); return np.dstack([rgb, oa * 255])
    return im * (1 - sh) * (1 - al) + t[..., :3] * dark
def old(im, x, y, w, blue, low=.30):      # 옛 헬멧 자리(색으로 찾음)
    h = cv2.cvtColor(im[..., :3].clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV); H, W = h.shape[:2]; yy, xx = np.mgrid[:H, :W]
    m = ((h[..., 0] > 88) & (h[..., 0] < 118) & (h[..., 1] > 95)) if blue else ((h[..., 2] < 135) & (h[..., 1] < 95)); near = (np.hypot((xx - x) / (w * (.66 if blue else .56)), (yy - y) / (w * (.52 if blue else .44))) < 1) & (yy < y + w * low); return cv2.morphologyEx((m & near).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9)))
# 이름: [(조각, 색, 가운데 x, y, 옛 너비, 새 너비, 회전(+ = 왼쪽으로), 뒤집기)] — 오린 그림 좌표
HEAD = {'dismount': [('B', 'black', 109, 37, 28, 26, 0, 0), ('B', 'black', 218, 67, 31, 28, 0, 0)], 'run': [('B', 'black', 64, 65, 29, 27, 0, 0), ('B', 'black', 244, 38, 29, 27, 0, 1)], 'hose-in': [('K', 'black', 117, 38, 21, 20, 0, 0), ('B', 'black', 152, 82, 27, 26, 0, 0)],
 'pump': [('B', 'black', 144, 28, 31, 28, 0, 0)], 'handover': [('S', 'teal', 118, 26, 40, 37, 6, 1), ('B', 'teal', 232, 42, 36, 32, -8, 0)], 'roll': [('S', 'black', 116, 60, 33, 31, -12, 1), ('S', 'black', 190, 76, 33, 31, 12, 0)],
 'dismount-front': [('S', 'black', 95, 62, 35, 33, 8, 0), ('F', 'black', 180, 29, 30, 28, 0, 1)], 'dismount-tank': [('B', 'black', 158, 47, 26, 24, 0, 0)], 'sizeup': [('B', 'teal', 128, 31, 36, 32, 0, 0)], 'radio': [('B', 'teal', 153, 36, 44, 40, 0, 0)],
 'standby': [('F', 'black', 120, 28, 29, 27, 0, 1), ('B', 'black', 176, 73, 33, 30, 0, 0)], 'assign': [('B', 'teal', 99, 60, 38, 35, 0, 1), ('K', 'black', 204, 74, 37, 32, 0, 0), ('K', 'black', 282, 72, 37, 32, 0, 0)], 'door': [('K', 'black', 96, 83, 20, 18.5, 0, 0), ('K', 'black', 157, 81, 19, 18, 0, 0)],
 'request': [('B', 'teal', 264, 75, 43, 40, 0, 0)], 'rescue': [('F', 'black', 116, 64, 22, 22, 0, 0), ('F', 'black', 168, 61, 22, 22, 0, 1)], 'stow': [('S', 'black', 139, 52, 28, 27, 4, 0)], 'check': [('B', 'teal', 128, 28, 40, 34, 0, 0)]}
def act(k, io):
    x0, y0, w, h = CROP[k][1:]; p = os.path.join(io, 'a_%s.out' % k)
    if not os.path.exists(p): return print(k, '화질 올린 판 없음')
    im = np.frombuffer(open(p, 'rb').read(), np.uint8).reshape(h * 4, w * 4, 3)[..., ::-1].copy()
    for K_, c, x, y, ow, nw, rot, fl in HEAD[k]: m = old(im, x * 4, y * 4, ow * 4, c == 'teal', .5 if c == 'teal' else .3); up = cv2.dilate(m, cv2.getStructuringElement(2, (19, 19) if k == 'check' else (35, 35) if c == 'teal' or k in ('assign', 'door', 'run') else (25, 25) if k == 'pump' else (17, 17))); up[int(y * 4 + ow * .4):] = 0; im = cv2.inpaint(im, np.maximum(cv2.dilate(m, np.ones((11, 11))), up), 5, cv2.INPAINT_TELEA)      # 위쪽은 옛 헬멧의 밝은 테까지 넉넉히
    f = im.astype(np.float32)
    for K_, c, x, y, ow, nw, rot, fl in HEAD[k]: f = put(f, K_, c, x * 4, y * 4, nw * 4, rot, fl)
    if k == 'door': f = f[:-16]
    cv2.imwrite(M + 'iso/act2-%s.jpg' % k, f.clip(0, 255).astype(np.uint8), [1, 90]); print(k, f.shape[1::-1])
# 장면에서 오려 쓰던 다른 칸(7 · 18 · 46 · 68장)의 헬멧도 같은 식으로 — (원본, 나올 이름, 키울 배수, 헬멧들) 좌표는 원본 그림 기준
REST = [('iso/s-v-pump-c-pump.jpg', 'iso/s-v-pump-c-pump-h.jpg', 1, [('S', 'black', 303, 349, 66, 62, 8, 0), ('F', 'black', 450, 286, 54, 51, 0, 1)]),
 ('iso/c-hose-b.jpg', 'iso/c-hose-c.jpg', 1, [('K', 'black', 97, 40, 42, 38, 0, 0), ('B', 'black', 170, 127, 52, 47, 0, 0), ('B', 'black', 860, 270, 64, 56, 0, 0)]),
 ('iso/s-k-more-c-cmdr-radio.jpg', 'iso/s-k-more-c-cmdr-radio-h.jpg', 2, [('B', 'teal', 198, 41, 46, 41, 0, 0)]),
 ('iso/s-k-more-c-pump-b.jpg', 'iso/s-k-more-c-pump-b-h.jpg', 2, [('F', 'black', 184, 122, 24, 22.5, 0, 1), ('B', 'black', 231, 160, 28, 25.5, 0, 0)]),
 ('iso/s-k-more-c-stow.jpg', 'iso/s-k-more-c-stow-h.jpg', 2, [('S', 'black', 231, 76, 42, 40, 4, 0)]),
 ('iso/s-k-more-c-tank.jpg', 'iso/s-k-more-c-tank-h.jpg', 2, [('S', 'black', 109, 121, 23, 22, 8, 0)]),
 ('firstin-s-lens-pump-b.webp', 'iso/s-lens-pump-h.webp', 1, [('B', 'black', 463, 54, 100, 88, 0, 0)]),
 ('firstin-s-lit-cmd.webp', 'iso/s-lit-cmd-h.webp', 1, [('B', 'teal', 456, 145, 36, 33, 0, 0), ('F', 'black', 746, 109, 23, 22, 0, 1), ('B', 'black', 803, 143, 27, 25, 0, 0)]),
 ('firstin-s-lit-entry.webp', 'iso/s-lit-entry-h.webp', 1, [('K', 'black', 449, 22, 18, 17, 0, 0), ('B', 'black', 488, 65, 23, 21, 0, 0), ('B', 'black', 803, 122, 25, 23, 0, 0)]),
 ('firstin-s-lit-hand.webp', 'iso/s-lit-hand-h.webp', 1, [('K', 'black', 443, 12, 18, 17, 0, 0), ('B', 'black', 483, 41, 22, 21, 0, 0), ('S', 'teal', 593, 165, 32, 30, 6, 1), ('B', 'red', 694, 177, 28, 26, 0, 0)]),
 ('firstin-s-lit-resc.webp', 'iso/s-lit-resc-h.webp', 1, [('F', 'black', 449, 16, 18, 18, 0, 0), ('F', 'black', 500, 12, 18, 18, 0, 1), ('B', 'teal', 456, 152, 36, 33, 0, 0), ('F', 'black', 746, 112, 23, 22, 0, 1), ('B', 'black', 803, 143, 27, 25, 0, 0)])]
def rest(src, dst, z, H):
    im = cv2.imread(M + src); im = cv2.resize(im, None, fx=z, fy=z, interpolation=cv2.INTER_LANCZOS4); dk = np.float32([1.02, .77, .74]) if 'lens' in src else 1.
    for K_, c, x, y, ow, nw, rot, fl in H:
        m = old(im, x * z, y * z, ow * z, c == 'teal', .5 if c == 'teal' else .3)
        if c == 'teal': h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); yy, xx = np.mgrid[:im.shape[0], :im.shape[1]]; m = ((h[..., 0] > 74) & (h[..., 0] < 112) & (h[..., 1] > 70) & (np.hypot((xx - x * z) / (ow * z * .66), (yy - y * z) / (ow * z * .56)) < 1)).astype(np.uint8)
        if c == 'red': h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); yy, xx = np.mgrid[:im.shape[0], :im.shape[1]]; m = (((h[..., 0] < 8) | (h[..., 0] > 168)) & (h[..., 1] > 130) & (np.hypot((xx - x * z) / (ow * z * .7), (yy - y * z) / (ow * z * .56)) < 1)).astype(np.uint8)
        n = 3 if c == 'teal' and ('after' in dst or 'overhaul' in dst) else int(ow * z * .1) | 1;      # 정리 장면 — 넓히면 머리 바로 위 차체의 주황이 번진다
        up = cv2.dilate(m, cv2.getStructuringElement(2, (n * 2 + 1, n * 2 + 1))); up[int((y + ow * .1) * z):] = 0; im = cv2.inpaint(im, np.maximum(cv2.dilate(m, np.ones((n, n))), up), 4, cv2.INPAINT_TELEA)
    f = im.astype(np.float32)
    for K_, c, x, y, ow, nw, rot, fl in H: f = put(f, K_, c, x * z, y * z, nw * z, rot, fl, dk)
    if dst.endswith('webp'):      # 움직이는 그림 — 머리 둘레만 모든 컷에 갈아 끼운다
        from PIL import Image, ImageSequence
        q = Image.open(M + src); F = []; D_ = []; al = Image.fromarray(f.clip(0, 255).astype(np.uint8)[..., ::-1]); BX = [tuple(int(v) for v in (h[2] - h[4] * .75, max(0, h[3] - h[4] * .6), h[2] + h[4] * .75, h[3] + h[4] * .8)) for h in H]
        for g in ImageSequence.Iterator(q): D_.append(g.info.get('duration', 80)); g = g.convert('RGBA'); A0 = g.getchannel('A'); [g.paste(al.crop(bx), bx[:2]) for bx in BX]; g.putalpha(A0); F.append(g)
        F[0].save(M + dst, save_all=True, append_images=F[1:], duration=D_, loop=0, quality=84, method=4); return
    cv2.imwrite(M + dst, f.clip(0, 255).astype(np.uint8), [1, 91])
# 34 · 36 · 37장의 장면 전체에도(1920×1080 그대로) — 컷에서 잰 자리를 장면 좌표로 옮겨 쓴다. 같은 사람이 여러 장면에 나온다
def _h(k): x0, y0 = CROP[k][1:3]; return [(a[0], a[1], a[2] + x0, a[3] + y0) + a[4:] for a in HEAD[k]]
SCENE = {'arrive': _h('dismount') + _h('run')[1:] + _h('dismount-tank') + _h('sizeup'), 'cmd': _h('radio') + _h('standby'), 'assign': _h('assign'), 'deploy': _h('door') + _h('radio'), 'entry': _h('hose-in') + _h('pump'), 'request': _h('radio') + _h('standby'),
 'rescue': _h('rescue') + _h('radio') + _h('standby'), 'handover': _h('handover') + _h('hose-in'), 'after': _h('stow') + _h('roll') + _h('check'), 'front': _h('dismount-front') + [('B', 'teal', 1293, 788, 45, 40, 0, 0), ('B', 'black', 1527, 742, 32, 29, 0, 0)]}
if __name__ == '__main__' and sys.argv[1] == 'scene': [rest('firstin-g-%s.jpg' % k, 'iso/g-%s-h%s.jpg' % (k, '2' if k == 'after' else ''), 1, v) for k, v in SCENE.items()]; q = 1672 / 1920; [rest('iso/scene-%s.jpg' % n, 'iso/scene-%s-h.jpg' % n, 1, [(h[0], h[1]) + tuple(v * q for v in h[2:6]) + h[6:] for h in SCENE[k]]) for n, k in (('arrive', 'front'), ('dismount', 'arrive'), ('sizeup', 'cmd'), ('entry', 'entry'), ('handover', 'handover'), ('overhaul', 'after'))]      # 표지 · 6컷 = 같은 장면의 1672 판
elif __name__ == '__main__' and sys.argv[1] == 'rest': [rest(*a) for a in REST]
elif __name__ == '__main__': [act(k, sys.argv[1]) for k in CROP if len(sys.argv) < 3 or k in sys.argv[2:]]
