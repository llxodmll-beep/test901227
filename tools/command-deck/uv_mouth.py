"""지휘대장이 「지금부터 내가 지휘한다」고 말하는 장면의 입(2027-01-01 사용자 요청): 원본은 입을 다물 때 인중이 뭉개지고 벌린 모양이 하나뿐이었다.
  소리별 입 모양 다섯(mo/m · i · u · eo · a — 같은 얼굴에 입만 다시 그린 것)을 얼굴 움직임에 붙여, 글자 소리 차례로 이어 바꾼다.
  python uv_mouth.py track | strip"""
import os, sys, json, cv2, numpy as np
SP = '/tmp/claude-0/s/181949613437/scratchpad/'; F = np.float32; BASE = 1282; OX, OY = 1130, 150; N = 640; K = N / 400; A0, A1 = 1187, 1293; SAY = 1229
# (장, 모양들 {이름: 몫}) 지·금·부·터 내·가 지·휘·한·다
KEY = [(0, 'm'), (3, 'i'), (6, ('m', 'i', .55)), (8.5, 'm'), (10, 'm'), (12.5, 'u'), (14.5, 'u'), (17.5, 'eo'), (20.5, ('m', 'eo', .45)), (23.5, ('eo', 'a', .35)), (25, ('eo', 'a', .1)), (28, ('eo', 'a', .8)), (31, ('m', 'i', .6)), (33.5, 'i'), (37, 'u'), (40, 'i'), (43.5, ('eo', 'a', .75)), (46.5, ('m', 'eo', .5)), (49.5, ('eo', 'a', .55)), (52, 'eo'), (57, 'm')]
_c = {}
def img(k):
    if k not in _c: _c[k] = F(cv2.resize(cv2.imread(SP + f'mo/{k}/out.png'), (N, N), interpolation=cv2.INTER_AREA))
    return _c[k]
def flow(a, b):
    g = [cv2.cvtColor(np.uint8(np.clip(q, 0, 255)), cv2.COLOR_BGR2GRAY) for q in (a, b)]; D = cv2.DISOpticalFlow_create(2); D.setFinestScale(1); return [cv2.GaussianBlur(q, (0, 0), 3) for q in (D.calc(*g, None), D.calc(g[1], g[0], None))]
def mor(ka, kb, k):
    if k <= 0: return shape(ka)
    if k >= 1: return shape(kb)
    if ka == kb: return shape(ka)
    a, b = shape(ka), shape(kb); q = ('f', ka, kb)
    if q not in _c: _c[q] = flow(a, b)
    f, r = _c[q]; y, x = np.mgrid[0:N, 0:N].astype(F); A = cv2.remap(a, x - k * f[..., 0], y - k * f[..., 1], 1, borderMode=1); B = cv2.remap(b, x - (1 - k) * r[..., 0], y - (1 - k) * r[..., 1], 1, borderMode=1); s = np.clip((k - .5) * 1.8 + .5, 0, 1); return A * (1 - s) + B * s
def shape(k):
    if isinstance(k, str): return img(k)
    if k not in _c: _c[k] = mor(k[0], k[1], k[2])
    return _c[k]
def at(t):      # t: 말을 시작한 뒤 몇 장째
    if t <= 0 or t >= KEY[-1][0]: return img('m')
    for (a, p), (b, q) in zip(KEY, KEY[1:]):
        if a <= t <= b: u = (t - a) / (b - a); return mor(p, q, u * u * (3 - 2 * u))
m_ = np.zeros((1024, 1024), np.uint8); cv2.fillPoly(m_, [np.int32([(352, 560), (395, 588), (455, 598), (515, 588), (560, 560), (640, 560), (668, 600), (655, 640), (636, 700), (618, 745), (596, 800), (545, 838), (470, 846), (400, 822), (345, 770), (308, 700), (290, 620), (300, 570)])], 255); MASK = cv2.GaussianBlur(cv2.resize(F(m_) / 255, (N, N), interpolation=cv2.INTER_AREA), (0, 0), 5)
def track():
    os.chdir(SP + 'usr'); G = {i: cv2.imread(f'fr/{i+1:04d}.jpg', 0) for i in range(A0, A1 + 1)}; b = G[BASE]; M = np.zeros_like(b); cv2.fillPoly(M, [np.int32([(OX + x * 400 / 1024, OY + y * 400 / 1024) for x, y in ((285, 240), (560, 235), (745, 290), (770, 480), (650, 560), (500, 585), (400, 585), (290, 520))])], 255); p0 = cv2.goodFeaturesToTrack(b, 400, .004, 4, mask=M); T = {BASE: np.float64([[1, 0, 0], [0, 1, 0]])}
    for st, e in ((1, A1 + 1), (-1, A0 - 1)):
        for i in range(BASE + st, e, st):
            A = T[i - st]; g = cv2.transform(p0, A).astype(F); q, s, _ = cv2.calcOpticalFlowPyrLK(cv2.warpAffine(b, A, (1920, 1080), borderMode=1), G[i], g, None, winSize=(21, 21), maxLevel=3); o = s.ravel() == 1; B, inl = cv2.estimateAffinePartial2D(p0[o], q[o], ransacReprojThreshold=1.2); T[i] = B if B is not None and inl.sum() > 25 else A
            if i % 12 == 0: print(i, int(inl.sum()), np.round(B, 3).tolist())
    I = sorted(T); V = np.array([T[i].ravel() for i in I]); json.dump({i: T[i].tolist() for i in I}, open(SP + 'mo/face.json', 'w'))
TR = {}
def put(I, i, t):
    """원본 i 번째 장의 아래 얼굴을 t 번째 입 모양으로 바꾼다"""
    if not TR: TR.update({int(k): np.float64(v) for k, v in json.load(open(SP + 'mo/face.json')).items()})
    A = np.vstack([TR[i], [0, 0, 1]]) @ np.float64([[1 / K, 0, OX], [0, 1 / K, OY], [0, 0, 1]]); s = np.hypot(*A[:2, 0]); P = at(t); P = cv2.GaussianBlur(P, (0, 0), max(.01, .42 / s)) if s < .8 else P
    x0, y0 = (A @ (200, 330, 1))[:2].astype(int) - 8; w = int(N * s * .45) + 24; w2 = int(N * s * .42) + 24; x0, y0 = max(0, x0 - int(40 * s)), max(0, y0 - 4); B = A[:2].copy(); B[:, 2] -= (x0, y0); w = min(w, 1920 - x0); w2 = min(w2, 1080 - y0)
    if w < 8 or w2 < 8: return I
    q = cv2.warpAffine(P, B, (w, w2), flags=cv2.INTER_AREA if s < .7 else cv2.INTER_LINEAR, borderMode=1); m = cv2.warpAffine(MASK, B, (w, w2)); r = F(I[y0:y0 + w2, x0:x0 + w]); e = (m > .06) & (m < .5); d = np.median((r - q)[e], 0) if e.sum() > 30 else 0
    I = I.copy(); I[y0:y0 + w2, x0:x0 + w] = np.uint8(np.clip(r + (q + np.clip(d, -12, 12) - r) * m[..., None], 0, 255)); return I
if __name__ == '__main__':
    if sys.argv[1] == 'track': track()
    else:
        os.chdir(SP + 'usr'); r = []
        for i in [1188, 1200, 1212, 1222] + list(range(SAY, SAY + 60, 2)) + [1290, 1293]:
            a = put(cv2.imread(f'fr/{i+1:04d}.jpg'), i, i - SAY); c = TR[i] @ np.float64([1312, 340, 1]); z = np.hypot(*TR[i][:, 0]); h = int(95 * z); x, y = np.int32(c); J = cv2.resize(a[max(0, y - h):y + h, max(0, x - h):x + h], (310, 310), interpolation=3); cv2.putText(J, str(i), (4, 300), 0, .6, (0, 255, 255), 2); r.append(J)
        r += [r[0] * 0] * (-len(r) % 6); cv2.imwrite(SP + 'out/k.jpg', np.vstack([np.hstack(r[k:k + 6]) for k in range(0, len(r), 6)]), [1, 93])
