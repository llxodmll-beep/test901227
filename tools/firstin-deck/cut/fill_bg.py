# 장면 그림에 주택가 배경을 입힌다 (2026-12-25 사용자 요청 "확대된 화면도 배경이 있는 화면을 기준으로")
#   python3 tools/firstin-deck/cut/fill_bg.py <받은 그림 폴더> <결과 폴더>
# 바탕 = 주택가로 꽉 채운 판(-w-f). 그 위에 같은 카메라의 넓은 판(-w)에서 우리 건물 · 도로 · 차량만 또렷하게 얹고,
# 넓은 판이 없는 장면(도착 · 추가 도착 · 구조 후)은 예전 그림끼리 견줘 달라진 부분만 옮긴다.
# 좌표 = 예전 그림(1920x1080) 그대로 → 꼬리표 · 대원 자리를 다시 잡지 않는다. 저장: -n(확대 구도) · -nw(넓은 구도)
import cv2, numpy as np, sys
M = 'taestep/media/firstin-g-'; IN = sys.argv[1]; OUT = sys.argv[2]
W, H, Y0 = 3420, 1765, 205
E = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
def rd(p): return cv2.resize(cv2.imread(p), (1920, 1080), interpolation=cv2.INTER_AREA)
def sheet(o, k=1., tx=0., ty=0.):      # 예전 좌표 그림 → 도화지
    c = np.zeros((H, W, 3), np.uint8); c[Y0:Y0 + 1080, :1920] = o; return c
def wide(p):                            # 넓은 판(배율 .683, -79, 87) → 도화지
    im = cv2.imread(p); s = im.shape[1] / 1920.
    B = np.float64([[.683, 0, -79], [0, .683, 87 - .683 * Y0]]) * s
    return cv2.warpAffine(im, B, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT_101)
def low(a, b): return np.abs(cv2.GaussianBlur(a, (0, 0), 4).astype(np.float32) - cv2.GaussianBlur(b, (0, 0), 4)).max(2)
def soft(q, s): return cv2.GaussianBlur(q.astype(np.float32), (0, 0), s)[..., None]
def mix(a, b, m): return (a * m + b * (1 - m)).astype(np.uint8)
def blue(o):                            # 빈 바탕(연보라 · 하늘 — 파랑이 세고 매끈한 곳)
    h = o.astype(np.float32); return ((h[..., 0] - h[..., 2]) > 14) & (cv2.GaussianBlur(np.abs(cv2.Laplacian(cv2.cvtColor(o, 6), 5)).astype(np.float32), (0, 0), 4) < 7)
def comps(m, mn):
    k, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8)); q = np.zeros(m.shape, np.uint8)
    for i in range(1, k):
        if st[i, 4] > mn: q[lab == i] = 1
    return q
FILL = {n: wide(IN + '/%s-w-f.jpg' % n) for n in ('cmd', 'entry', 'street')}
def crisp(wf, F):
    X = wide(wf); d = low(X, F)
    keep = comps(cv2.morphologyEx((blue(X) & (d > 12)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((13, 13))), 1200)
    near = cv2.dilate(keep, np.ones((45, 45))); big = cv2.morphologyEx((d > 13).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5)))
    z = np.s_[0:Y0 + 1010, 960:2200]; big[z] = keep[z]
    k, lab = cv2.connectedComponents(big); hit = np.unique(lab[near > 0]); keep[np.isin(lab, hit[hit > 0])] = 1
    keep = cv2.dilate(keep, E(41)); keep[Y0 + 90:Y0 + 275, 1950:2170] = 1; keep[:, 2830:] = 1
    return mix(X, F, soft(1 - keep, 10))
R = {}
for n, f in dict(cmd='cmd', cmd0='cmd', entry='entry', deploy='entry', assign='entry').items(): R[n] = crisp(M + n + '-w.jpg', FILL[f])
# 빈 거리: 건물 크기가 다른 판이라 바탕 판을 쓰고, 지휘 판과 같은 곳만 또렷한 것으로
F = FILL['street']; m = cv2.erode((low(R['cmd'], F) < 9).astype(np.uint8), E(9)); R['street'] = mix(R['cmd'], F, soft(m, 5))
def obj(o, box, rect):                  # 차량 한 대만 오려 내기(grabCut)
    x0, y0, x1, y1 = box; a = o[y0:y1, x0:x1].copy(); g = np.zeros(a.shape[:2], np.uint8)
    cv2.grabCut(a, g, rect, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_RECT)
    q = comps((g == 1) | (g == 3), 4000); q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((9, 9))); return a, q
def moved(o, r, base, thr=9, cut=None):
    m = cv2.morphologyEx((low(o, r) > thr).astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7)))
    m[:, :960] = 0
    if cut is not None: m[cut] = 0
    q = comps(m, 900); q = cv2.dilate(cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((15, 15))), E(11))
    q[cv2.dilate(comps(blue(o), 2500), np.ones((9, 9))) > 0] = 0; q[Y0 + 1060:] = 0; q[:Y0 + 4] = 0; q[:, 1905:] = 0
    if cut is not None: q[cut] = 0
    return mix(o, base, soft(q, 2.5))
O = {n: sheet(rd(M + n + '.jpg')) for n in ('arrive', 'street', 'request', 'cmd', 'rescue')}
R['arrive'] = moved(O['arrive'], O['street'], R['street'])
# 현장지휘관은 주택가 그림의 가로수 자리에 서 있게 되므로 두 소방차 사이 빈 도로로 옮긴다. 앞쪽 가로수는 대원보다 앞에 온다
a = R['arrive']; g = np.zeros((H, W)); g[Y0 + 880:, 1625:] = 1; g[Y0 + 840:, 1672:1745] = 1; a = mix(R['street'], a, soft(g, 2))
hs = cv2.cvtColor(R['street'], cv2.COLOR_BGR2HSV); g = ((hs[..., 0] > 28) & (hs[..., 0] < 62) & (hs[..., 1] > 95)).astype(np.uint8); g[:Y0 + 950] = 0; g[:, :1225] = 0; g[:, 1445:] = 0
a = mix(R['street'], a, soft(cv2.morphologyEx(g, cv2.MORPH_CLOSE, E(9)), 1))
cm = cv2.imread('taestep/media/firstin-s-cmdr.png', -1); cm = cv2.resize(cm, (96, 207), interpolation=cv2.INTER_AREA); cx, cy = 1475, Y0 + 905
g = np.zeros((H, W), np.uint8); cv2.ellipse(g, (cx - 30, cy + 90), (62, 13), -8, 0, 360, 1, -1); a = (a * (1 - soft(g, 7) * .38)).astype(np.uint8)
r = np.s_[cy - 103:cy + 104, cx - 48:cx + 48]; m = cm[..., 3:] / 255.; a[r] = (cm[..., :3] * m + a[r] * (1 - m)).astype(np.uint8); R['arrive'] = a
b = R['cmd'].copy(); b[:Y0 + 225] = R['street'][:Y0 + 225]; R['rescue'] = moved(O['rescue'], O['cmd'], b)
# 인계: 위층(불 · 연기)은 진입 판, 아래(도로)는 빈 거리 + 인계 판에서 달라진 차량 · 사람 · 문
b = mix(R['entry'], R['street'], soft((np.arange(H) < Y0 + 590)[:, None] * np.ones((1, W)), 6))
R['handover'] = b; hv, sv = wide(IN + '/handover-w.jpg'), wide(M + 'street-w.jpg')
m = cv2.morphologyEx((low(hv, sv) > 11).astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7))); m[:Y0 + 600] = 0; m[:, :1000] = 0; m[:, 1960:] = 0; m[Y0 + 1010:] = 0
q = cv2.dilate(cv2.morphologyEx(comps(m, 900), cv2.MORPH_CLOSE, np.ones((21, 21))), E(13)); R['handover'] = mix(hv, b, soft(q, 3))
# 추가 도착: 지휘 판 + 구급차(오려 냄) + 사다리차 조각(회색 받침 제거)
rq = moved(O['request'], O['cmd'], R['cmd'], cut=np.s_[Y0 + 600:, :1290]); g = np.zeros((H, W)); g[:Y0 + 668, 1712:] = 1; g[:, 1850:] = 1; rq = mix(R['cmd'], rq, soft(g, 2))   # 예전 그림 끝에 잘려 있던 사다리차는 빼고
a, q = obj(O['request'], (920, Y0 + 740, 1330, Y0 + 1040), (38, 45, 328, 215)); s = np.zeros((H, W), np.float32); s[Y0 + 740:Y0 + 1040, 920:1330] = q
am = sheet(np.zeros((1080, 1920, 3), np.uint8)); am[Y0 + 740:Y0 + 1040, 920:1330] = a; cv2.imwrite(OUT + '/amb.png', np.dstack([a, q * 255]))
sh = soft(np.roll(np.roll(s, 10, 0), 8, 1), 9) * .35; rq = (rq * (1 - sh)).astype(np.uint8); rq = mix(am, rq, soft(s, 1.2))
ld = cv2.imread(IN + '/ladder.png'); a, q = obj(ld, (0, 0, ld.shape[1], ld.shape[0]), (300, 40, 1110, 780))
cv2.imwrite(OUT + '/lad.png', np.dstack([a, q * 255]))
k = .5; a2 = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); q2 = cv2.resize(q.astype(np.float32), None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
ys, xs = np.where(q2 > .5); X1, Y1 = 1905, Y0 + 742                  # 조각의 왼쪽 끝 · 아래 끝이 놓일 자리(펌프차 뒤 도로)
ox, oy = X1 - xs.min(), Y1 - ys.max(); s = np.zeros((H, W), np.float32); L = np.zeros((H, W, 3), np.uint8)
s[oy:oy + a2.shape[0], ox:ox + a2.shape[1]] = q2; L[oy:oy + a2.shape[0], ox:ox + a2.shape[1]] = a2; rq = mix(L, rq, soft(s, 1.2)); R['request'] = rq
for n, im in R.items(): cv2.imwrite(OUT + '/%s-n.jpg' % ('arrive2' if n == 'arrive' else n),   # 고친 판은 새 이름
                                           im[Y0 - 5:Y0 + 1355, :2660], [cv2.IMWRITE_JPEG_QUALITY, 82])
Z = np.float64([[1.8011, 0, -1240.6], [0, 1.8011, -277.0 + Y0 - 1.8011 * Y0]]); z = sheet(rd(M + 'cutz2.jpg'))
G = cv2.warpAffine(R['entry'], Z, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
q = 1 - comps(cv2.dilate(blue(z).astype(np.uint8), np.ones((9, 9))), 700); q[:Y0 + 2] = 0; q[Y0 + 1076:] = 0; q[:, 1914:] = 0
R['cutz2'] = mix(z, G, soft(cv2.erode(q, np.ones((9, 9))), 3)); cv2.imwrite(OUT + '/cutz2-n.jpg', R['cutz2'][Y0 - 5:Y0 + 1355, :2660], [cv2.IMWRITE_JPEG_QUALITY, 82])
for n in ('cmd0', 'cmd', 'entry', 'deploy', 'assign', 'request'): cv2.imwrite(OUT + '/%s-nw.jpg' % n, cv2.resize(R[n][:, 290:], (2500, round(2500 * H / (W - 290))), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 82])
np.savez(OUT + '/R.npz', street=R['street'], cmd=R['cmd'])   # fill_bg2.py 가 쓴다
