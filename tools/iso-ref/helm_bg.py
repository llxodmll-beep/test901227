"""배경 그림 속 작은 대원의 헬멧을 새 헬멧으로(2026-12-27 사용자 요청 「저녁 배경 속 작은 대원들 헬멧도 새 헬멧으로」).
낮 장면 열 컷은 이미 바꿔 두었다(acts2.py scene → iso/g-*-h.jpg). 저녁 · 넓은 구도 배경은 같은 장면을 줄이고 색만 바꾼 것이라,
① 소방차로 크기를 재고 ② 그 사람이 실제로 있는 자리만 골라 ③ 옛 헬멧을 지우고 새 헬멧을 그 배경의 밝기 · 색으로 얹는다.
allpics.py 가 보기용 작은 판을 만들 때 부른다. 원본(firstin-g-*)은 고치지 않는다 — 다른 교안이 쓴다."""
import os, sys
import cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(D, '../../taestep/media/'); sys.path.insert(0, D)
import acts2
cv2.setNumThreads(1); g_ = lambda a, s: cv2.GaussianBlur(a, (0, 0), s); _b = {}
def base(k):
    if k not in _b: _b[k] = tuple(cv2.imread(M + p % k) for p in ('firstin-g-%s.jpg', 'iso/g-%s-h2.jpg' if k == 'after' else 'iso/g-%s-h.jpg'))
    return _b[k]
CAR = {'arrive': (1465, 650, 1900, 870), 'after': (1415, 680, 1890, 880), 'handover': (1010, 745, 1335, 1000), 'deploy': (1450, 690, 1840, 930), 'front': (660, 690, 1130, 910)}      # 크기를 재는 소방차 자리(그 밖은 펌프차)
gray = lambda i: cv2.cvtColor(i, cv2.COLOR_BGR2GRAY).astype(np.float32)
def tm(G, p, s): t = cv2.resize(p, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); _, v, _, l = cv2.minMaxLoc(cv2.matchTemplate(G, t, cv2.TM_CCOEFF_NORMED)); return v, l
def scene(name): return 'cmd' if name.startswith(('cut1', 'cmd')) else 'arrive' if name.startswith('arrend') else 'entry' if name.startswith('cut') else next(k for k in acts2.SCENE if name.startswith(k))
# 뒤 배경이 달라 저절로 못 찾는 사람 — 이름 앞부분: [(장면, 그 장면에서 몇 번째, 머리 가운데 x, y, 크기)]
FIX = {'arrive2-n': [('arrive', 4, 1482, 829, 1.)], 'after-n': [('after', 3, 1604, 825, 1.)], 'cmd-w-f': [('cmd', 2, 948, 541, .525)]}
def share(im, cx, cy, r, lo, hi, sat=110): y0, x0 = max(0, int(cy - r)), max(0, int(cx - r)); h = cv2.cvtColor(im[y0:int(cy + r * .6), x0:int(cx + r)], cv2.COLOR_BGR2HSV); return float((((h[..., 0] >= lo) & (h[..., 0] <= hi)) & (h[..., 1] > sat)).mean()) if h.size else 0
def helm(im, name, log=None):      # im: BGR
    k0 = scene(name); x0, y0, x1, y1 = CAR.get(k0, (1450, 640, 1880, 945)); G = gray(im); f = 960 / G.shape[1]; g = cv2.resize(G, None, fx=f, fy=f, interpolation=cv2.INTER_AREA); p = gray(base(k0)[0])[y0:y1, x0:x1]
    v, l, z0 = max((tm(g, p, z * f) + (z,) for z in np.geomspace(.4, 2.2, 44) if (x1 - x0) * z * f > 45 and (y1 - y0) * z * f < g.shape[0]), key=lambda t: t[0])
    v, l, z0 = max((tm(G, p, z) + (z,) for z in z0 * np.linspace(.965, 1.035, 8)), key=lambda t: t[0]); C = []; at = lambda H: (l[0] + (H[2] - x0) * z0, l[1] + (H[3] - y0) * z0)      # 소방차에서 잰 그 사람의 자리
    ex = {'cmd': ['assign', 'arrive'], 'arrive': ['cmd'], 'request': ['assign'], 'deploy': ['assign'], 'rescue': ['assign'], 'front': []}.get(k0, [])
    for k, H in [(k0, H) for H in acts2.SCENE[k0]] + [(k, H) for k in ex for H in acts2.SCENE[k] if H[1] == 'teal']:
        _, c, x, y, ow = H[:5]; r = ow * 1.5; q0, r0, q1, r1 = [int(i) for i in (max(0, x - r), max(0, y - ow * 1.0), x + r, y + ow * 2.4)]; p = gray(base(k)[0])[r0:r1, q0:q1]
        px, py = at(H); zs = z0 * np.geomspace(.8, 1.2, 10) if c == 'teal' else [max((tm(G, p, z) + (z,) for z in z0 * np.float64([.96, .98, 1, 1.02, 1.04])), key=lambda t: t[0])[2]]
        for z in zs:
            t = cv2.resize(p, None, fx=z, fy=z, interpolation=cv2.INTER_AREA); R = cv2.matchTemplate(G, t, cv2.TM_CCOEFF_NORMED)
            if c == 'teal':      # 지휘관은 파란(또는 빨간) 헬멧이 있는 자리만 본다 — 뒤 배경이 달라도 찾게
                hv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); u, w_ = hv[..., 0], hv[..., 1]; D_ = ((u >= 94) & (u <= 109) & (w_ > 120)) | (((u >= 170) | (u <= 4)) & (w_ > 140) if k == 'handover' else False); D_ = cv2.blur(D_.astype(np.float32), (int(ow * z * .7) | 1,) * 2); ax, ay = int((x - q0) * z), int((y - r0 - ow * .12) * z); R[D_[ay:ay + R.shape[0], ax:ax + R.shape[1]] < .5] = -1
            for _ in range(5):      # 비슷한 자세가 여럿일 수 있어 봉우리 다섯 개까지
                _, vv, _, (X, Y) = cv2.minMaxLoc(R); cx, cy = X + (x - q0) * z, Y + (y - r0) * z; R[max(0, Y - 9):Y + 10, max(0, X - 9):X + 10] = -1; rr = ow * z * .5
                if vv < .4: break
                col = None
                if c == 'teal': b_, r_ = share(im, cx, cy, rr, 94, 109, 120), share(im, cx, cy, rr, 170, 180, 140) + share(im, cx, cy, rr, 0, 4, 140); col = 'red' if r_ > .25 and k == 'handover' else 'teal' if b_ > .28 else None
                ok = (col and vv > .6) if c == 'teal' else (vv > .72 or np.hypot(cx - px, cy - py) < 14 * z)
                if ok: C.append((vv, (X, Y), z, k, H, (q0, r0, q1, r1), col))
    for n_, F in FIX.items():
        for k, i, cx, cy, z in F if name.startswith(n_) else []:
            H = acts2.SCENE[k][i]; x, y, ow = H[2:5]; r = ow * 1.5; q0, r0, q1, r1 = [int(i) for i in (max(0, x - r), max(0, y - ow), x + r, y + ow * 2.4)]; C.append((2., (int(round(cx - (x - q0) * z)), int(round(cy - (y - r0) * z))), z, k, H, (q0, r0, q1, r1), None if H[1] == 'black' else H[1]))
    out = im.astype(np.float32); done = []
    o = cv2.resize(base(k0)[0][y0:y1, x0:x1], None, fx=z0, fy=z0, interpolation=cv2.INTER_AREA).astype(np.float32); T = im[l[1]:l[1] + o.shape[0], l[0]:l[0] + o.shape[1]].astype(np.float32); o = g_(o[:T.shape[0], :T.shape[1]], 2); T = g_(T, 2)
    dk = np.float32([np.clip(np.polyfit(o[..., c].ravel(), T[..., c].ravel(), 1)[0] / max(v, .7), .3, 1.02) for c in range(3)]); of = np.clip(np.float32([np.median(T[..., c] - dk[c] * o[..., c]) for c in range(3)]), -20, 20) * .5      # 이 배경의 밝기 · 색(소방차에서 잰다)
    for vv, (X, Y), z, k, H, (q0, r0, q1, r1), col in sorted(C, key=lambda c: -c[0]):
        cx, cy = X + (H[2] - q0) * z, Y + (H[3] - r0) * z
        if any(np.hypot(cx - a, cy - b) < H[4] * z * .8 for a, b in done): continue
        o, h = (cv2.resize(i[r0:r1, q0:q1], None, fx=z, fy=z, interpolation=cv2.INTER_AREA).astype(np.float32) for i in base(k)); hh, w = o.shape[:2]
        d = np.abs(h - o).max(2); m = cv2.morphologyEx((d > 16).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3))); yy, xx = np.mgrid[:hh, :w]; m &= (np.hypot((xx - (H[2] - q0) * z) / (H[4] * z * .95), (yy - (H[3] - r0) * z) / (H[4] * z * .95)) < 1).astype(np.uint8); m = cv2.dilate(m, np.ones((3, 3)))
        T = out[Y:Y + hh, X:X + w]; near = np.hypot(xx - (H[2] - q0) * z, yy - (H[3] - r0) * z) < H[4] * z * 1.6; keep = (m == 0) & near
        P = cv2.inpaint(T.clip(0, 255).astype(np.uint8), cv2.dilate(m, np.ones((5, 5) if z > .6 else (3, 3))), 3, cv2.INPAINT_TELEA).astype(np.float32)      # 옛 헬멧을 지우고
        if H[0] in 'FS': al = g_(m.astype(np.float32), .7)[..., None]; P = T * (1 - al) + (h * dk + of) * al      # 얼굴이 보이는 자세는 낮 장면의 얼굴까지 함께 옮긴다
        out[Y:Y + hh, X:X + w] = acts2.put(P, H[0], 'teal' if col == 'red' else col or 'black',      # 지휘팀장(상급지휘관)도 청록(2026-12-28)
            (H[2] - q0) * z, (H[3] - r0) * z, H[5] * z, H[6], H[7], dk).clip(0, 255); done.append((cx, cy))      # 새 헬멧을 얹는다
        if log is not None: log.append((round(vv, 2), k, col or 'black', int(cx), int(cy)))
    if log is not None: log.append(('차', round(v, 2), '크기', round(float(z0), 3), '색', [round(float(i), 2) for i in dk]))
    return out.clip(0, 255).astype(np.uint8), len(done)
if __name__ == '__main__':      # 시험: python3 helm_bg.py <나올 폴더> <이름…>
    from concurrent.futures import ProcessPoolExecutor
    def job(n): L = []; im = cv2.imread(M + 'firstin-g-%s.jpg' % n); o, c = helm(im, n, L); cv2.imwrite(sys.argv[1] + '/%s.png' % n, o); return n, c, L
    with ProcessPoolExecutor(4) as ex:
        R = {r[0]: r[2] for r in ex.map(job, sys.argv[2:])}; import json; json.dump(R, open(sys.argv[1] + '.json', 'w')); [print(k, *v) for k, v in R.items()]
