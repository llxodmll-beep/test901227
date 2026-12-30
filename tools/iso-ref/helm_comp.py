"""카드 · 장면 속에 오려 붙인 지휘관 헬멧(옛 네모 띠)을 helm_blue.py 로 고친 원본에 맞춰 바꾼다.
고친 원본 ↔ 그림 속 헬멧을 겹쳐 맞추고(ECC), 달라진 자리만 그림의 밝기 · 색으로 옮긴다. 결과 = <이름>-u5.webp"""
import os, sys, cv2, numpy as np
from PIL import Image, ImageSequence
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import helm_blue as H
SRC = [('iso/fig-%s-u.webp' % k, 'iso/fig-%s-u5.webp' % k) for k in ['cmdr-land'] + [k for k in H.SIDE if k != 'officer']] + [('firstin-s-cmdr-hd3-d-u.webp', 'firstin-s-cmdr-hd3-d-u-u5.webp'), ('firstin-s-meet-r-c.webp', 'firstin-s-meet-r-c-u5.webp')]
FILES = 'firstin-s-meet-l-a firstin-s-dx-do-iba firstin-s-dx-do-kba firstin-s-dx-do-sa firstin-s-dx-do-wa firstin-s-key-do-v firstin-s-dx-run-ka firstin-s-dx-run-ta firstin-g-ex-handover-b firstin-g-meet-ag-b firstin-g-meet-th-b firstin-s-dx-pair-sc firstin-s-dx-icp-kca firstin-s-dx-arr-kba firstin-s-dx-pin-ic firstin-s-dx-pin-ka firstin-s-dx-pin-kba firstin-s-lens-atk-w-u-h5'.split()
Q = 160      # 맞출 때의 헬멧 너비
def crop(a, b, pad=.35):
    x, y, w, h = b; z = Q / w; p = int(Q * pad); A = np.float32([[z, 0, p - x * z], [0, z, p - y * z]]); n = (Q + 2 * p, int(Q * 1.0) + p); return A, n
def heads(a):
    h = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2HSV); k = ((h[..., 0] > 97) & (h[..., 0] < 118) & (h[..., 1] > 120) & (h[..., 2] > 60) & (a[..., 3] > 200)).astype(np.uint8)
    y = ((h[..., 0] > 24) & (h[..., 0] < 48) & (h[..., 1] > 110) & (h[..., 2] > 90)).astype(np.uint8); n, l, S, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(k, 3, np.ones((7, 7), np.uint8))); o = []
    for x, yy, w, hh, ar in S[1:]:
        if w >= 34 and 20 < hh < w * 1.5 and w < hh * 2.2 and ar > w * hh * .4 and y[yy:yy + hh, x:x + w].sum() > w * hh * .02: o.append((x, yy, w, hh))
    return sorted(o, key=lambda b: -b[2])[:3]
def over(a, c=128): al = a[..., 3:].astype(np.float32) / 255; return a[..., :3] * al + c * (1 - al)
def prep():
    L = []
    for o, n in SRC:
        A, B = (np.array(Image.open(H.M + f).convert('RGBA')) for f in (o, n))
        for fl in (0, 1):
            a, b = (A[:, ::-1].copy(), B[:, ::-1].copy()) if fl else (A, B); T, sz = crop(a, H.shell(a)); g = [cv2.warpAffine(over(v).astype(np.float32), T, sz, flags=cv2.INTER_AREA if T[0, 0] < 1 else cv2.INTER_CUBIC, borderValue=(128,) * 3) for v in (a, b)]
            hv = cv2.warpAffine(a[..., 3], T, sz); hel = np.zeros(sz[::-1], np.uint8); p = int(Q * .35); hel[p - 8:p + int(Q * .82), p - 6:p + Q + 6] = 255; hel = cv2.bitwise_and(hel, (hv > 200).astype(np.uint8) * 255); L.append((o, fl, g[0], g[1], hel))
    return L
def gray(v): return cv2.GaussianBlur(cv2.cvtColor(np.clip(v, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY), (0, 0), 1).astype(np.float32)
def match(a, b, L):
    T, sz = crop(a, b); t = cv2.warpAffine(over(a).astype(np.float32), T, sz, flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); best = None
    for o, fl, A, B, hel in L:
        W = np.eye(2, 3, dtype=np.float32)
        try: cc, W = cv2.findTransformECC(gray(t), gray(A), W, cv2.MOTION_AFFINE, (3, 60, 1e-4), None, 5)
        except cv2.error: continue
        wa = cv2.warpAffine(A, W, sz, flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP); m = cv2.warpAffine(hel, W, sz, flags=cv2.INTER_NEAREST | cv2.WARP_INVERSE_MAP) > 0
        if m.sum() < 4000: continue
        c = np.corrcoef(wa[m].ravel(), t[m].ravel())[0, 1]
        if best is None or c > best[0]: best = (c, o, fl, W, m, wa, cv2.warpAffine(B, W, sz, flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP), T, sz, t)
    return best
def apply(a, M_):
    c, o, fl, W, m, wa, wb, T, sz, t = M_; out = wb.copy()
    for j in range(3): X = np.c_[wa[m], np.ones(m.sum())]; k, *_ = np.linalg.lstsq(X, t[m][:, j], rcond=None); out[..., j] = wb @ k[:3] + k[3]
    d = ((np.abs(wb - wa).max(2) > 24) & (cv2.erode(m.astype(np.uint8), np.ones((5, 5))) > 0)).astype(np.uint8); n_, l_, S_, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(d, 3, np.ones((3, 3), np.uint8)))
    d = cv2.dilate(np.isin(l_, [j for j in range(1, n_) if S_[j][4] > 60 and min(S_[j][2:4]) > 6]).astype(np.uint8), np.ones((5, 5)))      # 압축 때문에 생긴 윤곽의 가는 차이는 옮기지 않는다; d = cv2.GaussianBlur(d.astype(np.float32), (0, 0), 1.6)
    i = cv2.invertAffineTransform(T); hw = a.shape[1], a.shape[0]; f = cv2.INTER_AREA
    # 줄일 때 계단이 지지 않게 먼저 흐린다
    s = max(0, T[0, 0] - 1) * .42; bl = (lambda v: cv2.GaussianBlur(v, (0, 0), s)) if s > .15 else (lambda v: v)
    O = cv2.warpAffine(bl(out.astype(np.float32)), i, hw, flags=cv2.INTER_LINEAR); D = cv2.warpAffine(bl(d), i, hw, flags=cv2.INTER_LINEAR)[..., None].clip(0, 1); r = a.copy(); r[..., :3] = np.clip(a[..., :3] * (1 - D) + O * D, 0, 255).round(); return r
def one(f):
    L = prep(); im = Image.open(H.M + f + '.webp'); mode = im.mode; F, du = [], []
    for v in ImageSequence.Iterator(im): F.append(np.array(v.convert('RGBA'))); du.append(v.info.get('duration', 0))
    R, log = [], []
    for a in F:
        r = a
        for b in heads(a):
            z = match(a, b, L)
            if z: log.append((round(float(z[0]), 3), z[1].split('/')[-1][:24], z[2], b))
            if z and z[0] > .86: r = apply(r, z)
        R.append(r)
    P = [Image.fromarray(r).convert(mode) for r in R]; o = H.M + f + '-u5.webp'
    if len(P) > 1: P[0].save(o, save_all=True, append_images=P[1:], duration=du, loop=im.info.get('loop', 0), quality=86, method=4)
    else: P[0].save(o, quality=90, method=6)
    return f, log[:4], F[0], R[0]
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    H.run('officer')
    with ProcessPoolExecutor() as ex:
        for r in ex.map(one, FILES): print(r[0], r[1])
