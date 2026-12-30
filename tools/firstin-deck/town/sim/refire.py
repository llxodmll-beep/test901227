"""정지 카드 · 확대 그림 속 옛 불을 계산한 불로(2026-12-30). 원래 장면(큰 그림 · 단면 그림)과 특징점을 맞춰 창 · 방 자리를 찾고, 그 자리에 같은 원근으로 얹는다.
쓰는 법: python3 refire.py <win 계산> <room 계산> <나올 폴더> [이름 …]   → firstin-<이름>-w.webp(새 이름)"""
import sys, os, json, glob, numpy as np, cv2, firecut
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
F = np.float32; M_ = os.environ.get('MEDIA', '../wt/taestep/media/') + 'firstin-'; c_ = lambda a: np.clip(a, 0, 1)
W_ = [(n, 'cmd-n-i-c9h-k') for n in ('g-ex-risk-k', 'g-keep-fire-a', 's-dx-arr-kba-u5', 's-dx-bld2-sa', 's-dx-crack-ga', 's-dx-crack-ia', 's-dx-fall-ta', 's-dx-fire-sa', 's-dx-lay2-sa', 's-dx-pin-ka-u5', 's-dx-pin-kba-u5', 's-dx-size-kba', 's-dx-sky2-la', 's-dx-vic-sa', 's-dx-vic-ta')]
R_ = [(n, 'cutz2-n-h-c16h-k') for n in ('g-ex-priority-k-h5', 's-dx-act-ba-h5', 's-dx-act-ia-h5', 's-dx-act-ja-h5', 's-dx-act-ta-h5', 's-dx-adj-wa-h5', 's-dx-both-ba-h5', 's-dx-both-ta-h5', 's-dx-cut-ia-h5', 's-dx-cut-ta-h5')]
def reg(a, base, mk=None):      # 바탕 그림 → 카드 의 자리 맞춤
    s = 700 / max(a.shape[:2]); s = max(1, s); k = cv2.SIFT_create(6000, contrastThreshold=.02); g = lambda q: cv2.cvtColor(q, 6); q_ = cv2.resize(a, None, fx=s, fy=s); p, d = k.detectAndCompute(g(q_), None if mk is None else cv2.resize(mk, q_.shape[1::-1], interpolation=0)); P, D = k.detectAndCompute(g(base), None); m = cv2.BFMatcher().knnMatch(d, D, 2); m = [x for x, y in m if x.distance < .75 * y.distance]
    if len(m) < 8: return None, 0
    A, i = cv2.estimateAffinePartial2D(F([P[x.trainIdx].pt for x in m]), F([p[x.queryIdx].pt for x in m]), ransacReprojThreshold=3); return (A / s, int(i.sum())) if A is not None else (None, 0)
def sprite(K, D, z, n=66):      # 그 확대에 맞는 선명도로 한 장
    if K == 'room' and os.environ.get('FINE'): q = cv2.imread('%s/%03d.png' % (os.environ['FINE'], n // 2), -1).astype(F) / 255; return q, firecut.SC[K]['b']      # 잔 불꽃 결을 넣은 조각(detail.py) → 이름 끝 -x
    firecut.L_ = sorted(glob.glob(D + '/f*.npz')); C = dict(firecut.SC[K]); b = C['b']; C['w'] = int(min(1700, max(300, (b[2] - b[0]) * z))); q = firecut.out(firecut.draw(K, C, n), C).astype(F) / 255; return q, b
def one(j):
    (n, bn), K = j; a = np.asarray(Image.open(M_ + n + '.webp').convert('RGBA')); al = a[..., 3]; a = a[..., 2::-1].copy(); base = np.asarray(Image.open(M_ + 'g-' + bn + '.webp').convert('RGB'))[..., ::-1].copy(); mk = None
    if n in SPL: yy = np.arange(a.shape[0])[:, None] / a.shape[0]; mk = ((SPL[n][0] + (SPL[n][1] - SPL[n][0]) * yy - 6 > np.arange(a.shape[1])[None]) * 255).astype(np.uint8)
    A, cnt = reg(a, base, mk)
    if n in VIA:      # 특징점이 모자란 확대 그림은 같은 장면의 다른 카드를 거쳐 맞춘다
        v = np.asarray(Image.open(M_ + VIA[n] + '.webp').convert('RGB'))[..., ::-1].copy(); A1, _ = reg(v, base); A2, cnt = reg(a, v, mk); A = (np.vstack([A2, [0, 0, 1]]) @ np.vstack([A1, [0, 0, 1]]))[:2] if A1 is not None and A2 is not None else None
    if A is None or cnt < 12: return n, cnt, '못 맞춤'
    z = np.hypot(A[0, 0], A[1, 0]); H, W = a.shape[:2]; im = a.astype(F) / 255; q, b = sprite(K, sys.argv[1] if K == 'win' else sys.argv[2], z); s = (b[2] - b[0]) / q.shape[1]; T = A @ np.vstack([F([[s, 0, b[0]], [0, s, b[1]]]), [0, 0, 1]]); al_ = q[..., 3:]; r = cv2.warpAffine(np.dstack([q[..., :3] * al_, al_]), T, (W, H), flags=cv2.INTER_AREA if s * z < 1 else cv2.INTER_CUBIC); r = c_(r)
    B = cv2.warpAffine(base, A, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(F) / 255; Y, X = np.mgrid[0:H, 0:W].astype(F); I = cv2.invertAffineTransform(A); bx, by = I[0, 0] * X + I[0, 1] * Y + I[0, 2], I[1, 0] * X + I[1, 1] * Y + I[1, 2]
    poly = lambda p, f: cv2.GaussianBlur(cv2.fillPoly(np.zeros((H, W), np.uint8), [np.int32(F(p) @ A[:, :2].T + A[:, 2])], 255).astype(F) / 255, (0, 0), max(.6, f * z))
    if K == 'win':      # 옛 불 · 연기를 걷고(바탕의 깨끗한 벽 · 하늘) 새 불을 얹는다
        o = poly([(1160, 505), (1330, 500), (1340, 440), (1450, 330), (1560, 150), (1720, 6), (1360, 6), (1330, 120), (1290, 250), (1296, 340), (1180, 372), (1150, 400)], 3); dif = np.abs(im - B).max(2); same = (o < .02) & (np.abs(im - B).max(2) < .30); g = [np.median(im[same][:, c]) / max(np.median(B[same][:, c]), .02) for c in range(3)] if same.sum() > 300 else [1, 1, 1]
        if n in ('s-dx-bld2-sa', 's-dx-lay2-sa'): m = o * 0      # 어둡게 가린 그림은 흰 테두리를 지키려고 바탕을 바꾸지 않는다
        else: m = o * c_((cv2.GaussianBlur(dif, (0, 0), 2 * z) - .05) / .08)
        if 'crack' in n: g_ = cv2.cvtColor((a.astype(F) / 255), 6); bh = cv2.morphologyEx(g_, cv2.MORPH_BLACKHAT, np.ones((int(9 * z / 2) | 1,) * 2)); keep = cv2.GaussianBlur(cv2.dilate(((bh > .30) & (bx > 1322) & (g_ < .30)).astype(F), np.ones((3, 3))), (0, 0), .8); m = m * (1 - c_(keep * 1.5))      # 금 간 자리는 지키고
        dk = (np.minimum(im.min(2), 1) > .86).astype(F) if n in ('s-dx-bld2-sa', 's-dx-lay2-sa') else 0 * o; im = im * (1 - m[..., None]) + c_(B * F(g)) * m[..., None]; w = poly(firecut.SC['win']['q'], .6)[..., None]; dark = F([.045, .055, .085]) + c_((by - 418) / 70)[..., None] * F([.03, .12, .34]); im = im * (1 - w * .9) + dark * w * .9; o2 = im * (1 - r[..., 3:]) + r[..., :3]
        if n == 'g-ex-risk-k':      # 골목의 전기차 불도 같은 결로
            e_ = Image.open('out/firstin-s-simev.webp'); e_.seek(20); e_ = np.asarray(e_.convert('RGBA')).astype(F)[..., [2, 1, 0, 3]] / 255; zo = poly([(670, 380), (980, 380), (980, 720), (670, 720)], 4); hs = cv2.cvtColor((o2 * 255).clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV); og = cv2.GaussianBlur(cv2.dilate(((hs[..., 0] < 24) & (hs[..., 1] > 120) & (hs[..., 2] > 150)).astype(F), np.ones((9, 9))), (0, 0), 4) * zo; o2 = o2 * (1 - og[..., None]) + B * F(g) * og[..., None]; T2 = A @ np.vstack([F([[294 / e_.shape[1], 0, 678.75], [0, 325.9 / e_.shape[0], 392.8]]), [0, 0, 1]]); x_ = c_(cv2.warpAffine(np.dstack([e_[..., :3] * e_[..., 3:], e_[..., 3:]]), T2, (W, H), flags=cv2.INTER_CUBIC)); o2 = o2 * (1 - x_[..., 3:]) + x_[..., :3]
        im = o2 * (1 - dk[..., None]) + (a.astype(F) / 255) * dk[..., None]
    else:      # 방: 주황 불길을 걷고 새 불, 물줄기 · 대원은 앞에 둔다
        zone = poly([(780, 400), (1130, 385), (1130, 625), (780, 645)], 2); hsv = cv2.cvtColor((im * 255).astype(np.uint8), cv2.COLOR_BGR2HSV); org = ((hsv[..., 0] < 24) & (hsv[..., 1] > 130) & (hsv[..., 2] > 165)).astype(F); org = c_(cv2.GaussianBlur(cv2.dilate(org, np.ones((3, 3), np.uint8), iterations=int(max(1, 5 * z))), (0, 0), 2.5 * z) * 1.6) * zone * (bx < 1090); wat = c_((im.min(2) - .60) / .16) * c_(1 - (hsv[..., 1].astype(F) - 45) / 40) * zone * c_((610 - by) / 6); wat = np.maximum(cv2.GaussianBlur(wat, (0, 0), .8 * z) , wat); src = im.copy(); im = im * (1 - org[..., None]) + B * org[..., None]
        ppl = c_((bx - 1085) / 25)[..., None]; r = r * (1 - ppl * .85); im = im * (1 - r[..., 3:]) + r[..., :3]; wat = wat[..., None] * .92; im = im * (1 - wat) + src * wat
        if 'adj' in n or 'both' in n:      # 비스듬히 나눈 두 장: 오른쪽 반은 그대로
            k = np.asarray(json.loads(os.environ['CUT_' + n[5:8]]) if 'CUT_' + n[5:8] in os.environ else SPL[n], F); mm = c_((k[0] + (k[1] - k[0]) * Y / H - X) / 1.2)[..., None]; im = im * mm + (a.astype(F) / 255) * (1 - mm)
    out = np.dstack([(c_(im) * 255).round().astype(np.uint8)[..., ::-1], al]); i = Image.fromarray(out) if al.min() < 255 else Image.fromarray(out[..., :3]); i.save('%s/firstin-%s-%s.webp' % (sys.argv[3], n, 'x' if os.environ.get('FINE') else 'w'), quality=88, method=6); return n, cnt, round(float(z), 2), i.size
VIA = {'s-dx-both-ta-h5': 's-dx-act-ta-h5', 's-dx-crack-ga': 's-dx-crack-ia', 's-dx-pin-kba-u5': 's-dx-pin-ka-u5'}
SPL = {'s-dx-adj-wa-h5': (684, 586), 's-dx-both-ba-h5': (526, 201), 's-dx-both-ta-h5': (330, 259)}      # 비스듬히 나눈 선(위 · 아래 x)
if __name__ == '__main__':
    os.makedirs(sys.argv[3], exist_ok=True); L = [(q, 'win') for q in W_] + [(q, 'room') for q in R_]; L = [q for q in L if len(sys.argv) < 5 or q[0][0] in sys.argv[4:]]; cv2.setNumThreads(1)
    with ProcessPoolExecutor(2) as e:
        for r in e.map(one, L): print(*r, flush=True)
