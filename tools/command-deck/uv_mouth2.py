"""16쪽: 선착대장이 말하는 세 장면의 입을 지휘대장(uv_mouth.py)과 같은 방식으로(2027-01-02 사용자 요청). 원본은 벌린 입 · 다문 입 둘만 느리게 오가거나 벌린 채 멈춰 있었다.
  f 마주 보고 보고하는 얼굴 · s 현장을 가리키는 옆얼굴 · w 대원에게 지시하는 얼굴. 얼굴마다 소리별 입 모양 다섯(m i u eo a)을 그려 얼굴 움직임에 붙이고, 아래 문장의 글자 소리 차례로 잇는다(화면에 소리는 나오지 않는다).
  함께: f 에서 무전기 안테나 위쪽이 끊겨 벽을 따라 떠다니던 것을 지우고 무전기에 붙은 온전한 안테나로 바꾼다.
  python uv_mouth2.py track | strip <f|s|w> | run <k> <n>      들어가는 것 usr/o_d2 → 나오는 것 usr/o_d2m"""
import os, sys, json, cv2, numpy as np
SP = '/tmp/claude-0/s/181949613437/scratchpad/'; F = np.float32; N = 640; O = SP + 'usr/o_d2/'; Q = SP + 'usr/o_d2m/'
rd = lambda i: cv2.imread(O + '%04d.jpg' % i)
# 기준 낱장, 바탕 네모(x, y, 한 변), 구간, 따라갈 얼굴 자리(1024 기준), 입 둘레 마스크(1024 기준), 말(글자, 쉼 = 공백), 글자당 장 수
V = dict(
    f=(271, (545, 215, 300), (207, 290), [(150, 250), (540, 200), (545, 400), (480, 470), (200, 470)], [(330, 470), (400, 500), (505, 470), (520, 560), (495, 625), (420, 655), (320, 620), (265, 560), (280, 490)], ' 안에작업자두명이고립됐습니다', 5.6),
    s=(355, (400, 370, 240), (290, 403), [(60, 40), (520, 30), (610, 250), (560, 480), (420, 560), (290, 560), (240, 300), (60, 300)], [(455, 600), (560, 606), (670, 640), (670, 860), (610, 1000), (400, 1015), (325, 940), (385, 760)], '저안쪽입니다 불길에막혀있습니다 두개조가방수중', 5.2),
    w=(550, (1100, 130, 160), (511, 607), [(110, 60), (600, 60), (610, 330), (520, 420), (330, 290), (140, 260)], [(140, 335), (280, 325), (410, 345), (440, 470), (400, 585), (265, 625), (150, 600), (110, 450)], '이쪽은계속방수하고 저창문도막아주십시오', 5.6))
CHO, JUNG, JONG = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ', 'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ', ['', *'ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ']
SH = dict(zip(JUNG, ('a', ('eo', 'i', .45), 'a', ('eo', 'i', .45), 'eo', ('eo', 'i', .5), 'eo', ('eo', 'i', .5), 'u', 'a', ('eo', 'i', .4), ('u', 'eo', .6), 'u', 'u', 'eo', ('eo', 'i', .4), ('u', 'i', .6), 'u', 'i', 'i', 'i')))
def keys(txt, st):
    K = [(0., 'm')]; t = 2.; r = np.random.RandomState(4)
    for c in txt:
        if c == ' ': K.append((t + 1, 'm')); t += st * 1.1; K.append((t, 'm')); continue
        k = ord(c) - 0xAC00; a, b, e = CHO[k // 588], JUNG[k % 588 // 28], JONG[k % 28]; d = st * r.uniform(.88, 1.15); s = SH[b]; op = r.uniform(.58, .8) if s == 'a' else r.uniform(.78, 1.)
        if a in 'ㅁㅂㅃㅍ': K.append((t, 'm')); K.append((t + d * .18, 'm'))
        K.append((t + d * .48, ('m', s, op) if isinstance(s, str) else s)); K.append((t + d * .70, ('m', s, op * .92) if isinstance(s, str) else s))
        if e and e in 'ㅁㅂㅄㅍ': K.append((t + d * .96, 'm'))
        t += d
    K.append((t + 3, 'm')); return K
_c = {}
def img(v, k):
    q = (v, k)
    if q not in _c: _c[q] = F(cv2.resize(cv2.imread(SP + f'mo2/{v}/{k}/out.png'), (N, N), interpolation=cv2.INTER_AREA))
    return _c[q]
def flow(a, b):
    g = [cv2.cvtColor(np.uint8(np.clip(q, 0, 255)), cv2.COLOR_BGR2GRAY) for q in (a, b)]; D = cv2.DISOpticalFlow_create(2); D.setFinestScale(1); return [cv2.GaussianBlur(q, (0, 0), 3) for q in (D.calc(*g, None), D.calc(g[1], g[0], None))]
def mor(v, ka, kb, k):
    if k <= 0 or ka == kb: return shape(v, ka)
    if k >= 1: return shape(v, kb)
    a, b = shape(v, ka), shape(v, kb); q = ('f', v, ka, kb)
    if q not in _c: _c[q] = flow(a, b)
    f, r = _c[q]; y, x = np.mgrid[0:N, 0:N].astype(F); A = cv2.remap(a, x - k * f[..., 0], y - k * f[..., 1], 1, borderMode=1); B = cv2.remap(b, x - (1 - k) * r[..., 0], y - (1 - k) * r[..., 1], 1, borderMode=1); s = np.clip((k - .5) * (5 if v == 'w' else 1.8) + .5, 0, 1); return A * (1 - s) + B * s
def shape(v, k):
    if isinstance(k, str): return img(v, k)
    k = (k[0], k[1], round(k[2], 2)); q = (v, k)
    if q not in _c: _c[q] = mor(v, *k)
    return _c[q]
def at(v, t):
    K = _c.setdefault(('K', v), keys(V[v][5], V[v][6]))
    if t <= 0 or t >= K[-1][0]: return img(v, 'm')
    for (a, p), (b, q) in zip(K, K[1:]):
        if a <= t <= b: u = (t - a) / max(.01, b - a); return mor(v, p, q, u * u * (3 - 2 * u))
def poly(v): m = np.zeros((1024, 1024), np.uint8); cv2.fillPoly(m, [np.int32(V[v][4])], 255); return cv2.GaussianBlur(cv2.resize(F(m) / 255, (N, N), interpolation=cv2.INTER_AREA), (0, 0), 7)
def follow(G, b, p0, rng):
    T = {b: np.float64([[1, 0, 0], [0, 1, 0]])}
    for st, e in ((1, rng[1]), (-1, rng[0] - 1)):
        for i in range(b + st, e, st):
            A = T[i - st]; g = cv2.transform(p0, A).astype(F); q, s, _ = cv2.calcOpticalFlowPyrLK(cv2.warpAffine(G[b], A, (1920, 1080), borderMode=1), G[i], g, None, winSize=(21, 21), maxLevel=3); o = s.ravel() == 1; B, inl = cv2.estimateAffinePartial2D(p0[o], q[o], ransacReprojThreshold=1.2) if o.sum() > 6 else (None, None); T[i] = B if B is not None and inl.sum() > 8 else A
            if i % 15 == 0: print(i, int(inl.sum()) if B is not None else '없음', np.round(T[i], 3).tolist())
    return T
def feats(g, P): M = np.zeros_like(g); cv2.fillPoly(M, [np.int32(P)], 255); return cv2.goodFeaturesToTrack(g, 300, .004, 3, mask=M)
AN = dict(ref=207, rod=[(692, 421), (708, 426), (732, 350), (716, 344)], radio=[(655, 425), (712, 425), (712, 500), (650, 500)], lamp=[(690, 326), (732, 326), (732, 346), (690, 346)], tip=[(697, 420), (713, 346), (719, 342), (733, 345), (733, 360), (727, 420)])
def track(vs):
    D = json.load(open(SP + 'mo2/face.json')) if os.path.exists(SP + 'mo2/face.json') else {}
    for v in vs:
        b, (X, Y, S), rng, P = V[v][:4]; G = {i: cv2.cvtColor(rd(i), cv2.COLOR_BGR2GRAY) for i in range(*rng)}; D[v] = {i: t.tolist() for i, t in follow(G, b, feats(G[b], [(X + x * S / 1024, Y + y * S / 1024) for x, y in P]), rng).items()}
        if v == 'f':
            for k in ('radio', 'lamp'): D[k] = {i: t.tolist() for i, t in follow(G, AN['ref'], feats(G[AN['ref']], AN[k]), rng).items()}
    json.dump(D, open(SP + 'mo2/face.json', 'w'))
TR = {}
def tr(k, i):
    if not TR: TR.update(json.load(open(SP + 'mo2/face.json')))
    return np.float64(TR[k][str(i)])
def put(I, v, i):
    b, (X, Y, S), rng = V[v][:3]; A = np.vstack([tr(v, i), [0, 0, 1]]) @ np.float64([[S / N, 0, X], [0, S / N, Y], [0, 0, 1]]); s = np.hypot(*A[:2, 0]); P = at(v, i - rng[0]); P = cv2.GaussianBlur(P, (0, 0), max(.01, .40 / s)) if s < .8 else P; MK = _c.setdefault(('M', v), poly(v))
    q = cv2.warpAffine(P, A[:2], (1920, 1080), flags=cv2.INTER_AREA if s < .7 else cv2.INTER_LINEAR, borderMode=1); m = cv2.warpAffine(MK, A[:2], (1920, 1080)); ys, xs = np.where(m > .004)
    if not len(ys): return I
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; r = F(I[y0:y1, x0:x1]); q = q[y0:y1, x0:x1]; m = m[y0:y1, x0:x1]; e = (m > .05) & (m < .5); d = np.median((r - q)[e], 0) if e.sum() > 30 else 0; I = I.copy(); I[y0:y1, x0:x1] = np.uint8(np.clip(r + (q + np.clip(d, -14, 14) - r) * m[..., None], 0, 255)); return I
def antenna(I, i):
    L, Rr = tr('lamp', i), tr('radio', i); m = np.zeros(I.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(cv2.transform(F([AN['tip']]), L)[0].round())], 255); cv2.fillPoly(m, [np.int32(cv2.transform(F([AN['rod']]), Rr)[0].round())], 255); m = cv2.dilate(m, np.ones((7, 7), np.uint8)); x0, y0, x1, y1 = 640, 300, 860, 480; w = cv2.inpaint(I[y0:y1, x0:x1], m[y0:y1, x0:x1], 6, cv2.INPAINT_TELEA); k = cv2.GaussianBlur(F(m[y0:y1, x0:x1]) / 255, (0, 0), 1.2)[..., None]; I = I.copy(); w = cv2.GaussianBlur(w, (0, 0), 1.0); I[y0:y1, x0:x1] = np.uint8(I[y0:y1, x0:x1] * (1 - k) + w * k)
    Z = 8; W_, H_ = (x1 - x0) * Z, (y1 - y0) * Z; c = np.zeros((H_, W_, 4), F); p = lambda q: tuple(int(v) for v in (cv2.transform(F([[q]]), Rr)[0, 0] - (x0, y0)) * Z); z = np.hypot(*Rr[:, 0]); a, b = np.array((700., 424.)), np.array((723.5, 349.)); n = np.array((b[1] - a[1], a[0] - b[0])); n /= np.hypot(*n); u = lambda t: a + (b - a) * t
    def cap(t0, t1, r0, r1, col): cv2.fillConvexPoly(c, np.int32([p(u(t0) + n * r0), p(u(t1) + n * r1), p(u(t1) - n * r1), p(u(t0) - n * r0)]), col, cv2.LINE_AA); cv2.circle(c, p(u(t1)), int(r1 * z * Z), col, -1, cv2.LINE_AA)
    cap(0, .80, 5.2, 4.2, (38, 32, 34, 255)); cap(.80, .955, 5.2, 4.9, (30, 25, 27, 255)); [cv2.line(c, p(u(t) + n * 5), p(u(t) - n * 5), (18, 14, 16, 255), int(1.1 * Z)) for t in (.16, .32, .80)]; cv2.line(c, p(u(.06) + n * 2.4), p(u(.78) + n * 2.0), (92, 78, 78, 255), int(1.3 * Z), cv2.LINE_AA); cv2.line(c, p(u(.84) + n * 2.6), p(u(.94) + n * 2.4), (100, 86, 86, 255), int(1.3 * Z), cv2.LINE_AA); cv2.line(c, p(u(.05) - n * 3.9), p(u(.95) - n * 3.9), (48, 74, 120, 255), int(.9 * Z), cv2.LINE_AA)
    c = cv2.GaussianBlur(cv2.resize(c, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA), (0, 0), .5); k = c[..., 3:] / 255; I[y0:y1, x0:x1] = np.uint8(np.clip(I[y0:y1, x0:x1] * (1 - k) + c[..., :3], 0, 255)); return I
def fix(i):
    I = rd(i)
    for v in V:
        if V[v][2][0] <= i < V[v][2][1] and str(i) in (TR or (tr('f', 207) is None) or TR).get(v, {}): I = put(I, v, i); I = antenna(I, i) if v == 'f' else I
    return I
if __name__ == '__main__':
    os.makedirs(Q, exist_ok=True); a = sys.argv
    if a[1] == 'track': track(a[2:])
    elif a[1] == 'strip':
        v = a[2]; X, Y, S = V[v][1]; r = []; st = max(1, (V[v][2][1] - V[v][2][0]) // 30)
        for i in range(V[v][2][0], V[v][2][1], int(a[3]) if len(a) > 3 else st):
            c = tr(v, i) @ np.float64([X + S * .5, Y + S * .55, 1]); h = S * .42 * np.hypot(*tr(v, i)[:, 0]); x, y = c; I = cv2.copyMakeBorder(fix(i), 300, 300, 300, 300, 1); J = cv2.resize(I[int(y - h) + 300:int(y + h) + 300, int(x - h) + 300:int(x + h) + 300], (300, 300), interpolation=3); cv2.putText(J, str(i), (4, 290), 0, .6, (0, 255, 255), 2); r.append(J)
        r = r[:30]; r += [r[0] * 0] * (-len(r) % 6); cv2.imwrite(SP + 'out/k.jpg', np.vstack([np.hstack(r[k:k + 6]) for k in range(0, len(r), 6)]), [1, 92])
    else:
        for i in range(int(a[2]), 993, int(a[3])): cv2.imwrite(Q + '%04d.jpg' % i, fix(i), [1, 97]) if any(V[v][2][0] <= i < V[v][2][1] for v in V) else __import__('shutil').copy(O + '%04d.jpg' % i, Q + '%04d.jpg' % i)
