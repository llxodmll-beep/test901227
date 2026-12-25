# 3차 보완: 현장 그림 모두에 전기차(B방면 골목) · 임시의료소와 구급차(A · B방면 모서리 길가)를 심고 저녁 색을 입힌다 → media/firstin-g-*-e.jpg
# 조각도 만든다: 구급차 · 의료소 천막 · 드론 이착륙장(조종자 · 라바콘 · 장비함) · 옥상 구조대상자 · 드론 조명이 비춘 자리(밝은 그림)
#   python3 tools/firstin-deck/cut/r3_bake.py
import cv2, numpy as np, sys
ARGV = sys.argv[1:]
sys.argv = ['x', '/tmp/claude-0/s/007334237680/scratchpad/w8/o']; exec(open('tools/firstin-deck/cut/dusk.py', encoding='utf-8').read().split("if __name__")[0])
RM = 'taestep/media/'
def cutc(a, poly, seed=(), bg=(), it=6, close=7, er=3):
    g = np.full(a.shape[:2], cv2.GC_BGD, np.uint8); cv2.fillPoly(g, [np.int32(poly)], cv2.GC_PR_FGD)
    for p in seed: cv2.fillPoly(g, [np.int32(p)], 1)
    for p in bg: cv2.fillPoly(g, [np.int32(p)], 0)
    cv2.grabCut(a, g, None, np.zeros((1, 65)), np.zeros((1, 65)), it, cv2.GC_INIT_WITH_MASK); q = ((g == 1) | (g == 3)).astype(np.uint8); q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((close, close)))
    cs, _ = cv2.findContours(q, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); q[:] = 0; cv2.drawContours(q, [max(cs, key=cv2.contourArea)], -1, 1, -1); al = cv2.GaussianBlur(cv2.erode(q, np.ones((er, er))).astype(np.float32), (0, 0), .8); return np.dstack([a.astype(np.float32), al * 255])
def paste(d, s, cx, cy, w, shadow=.36, sdx=-6, sdy=7):
    """d(그림)에 s(조각)를 가운데 cx · cy, 너비 w 로 얹는다"""
    k = w / s.shape[1]; al = s[..., 3:] / 255; p = np.dstack([s[..., :3] * al, s[..., 3] / 255]); p = cv2.resize(p, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); h, w_ = p.shape[:2]
    H, W = d.shape[:2]; A = np.float32([[1, 0, cx - w_ / 2], [0, 1, cy - h / 2]]); L = cv2.warpAffine(p, A, (W, H)).clip(0, None); a = np.clip(L[..., 3:], 0, 1); d = d.astype(np.float32)
    if shadow:
        sh = cv2.GaussianBlur(cv2.warpAffine(a[..., 0], np.float32([[1, 0, sdx * k * 2], [0, 1, sdy * k * 2]]), (W, H)), (0, 0), max(2, 6 * k)); low = np.clip((np.arange(H) - (cy - h * .05)) / (h * .25), 0, 1)[:, None]; d = d * (1 - (sh * low * shadow)[..., None])
    return (d * (1 - a) + L[..., :3]).clip(0, 255).astype(np.uint8)
st, rq = rd('street-n'), rd('request-n')
# 구급차(추가 자원 도착 그림에서): 빈 거리와 다른 곳
x0, y0, x1, y1 = 945, 800, 1300, 1020; c = rq[y0:y1, x0:x1]
sys.path.insert(0, 'tools/firstin-deck/cut'); from r3_amb import ambcut; amb = ambcut()   # 온전한 구급차(예전 조각은 범퍼 · 지붕이 깎여 있었음)
# 의료소 천막
t = cv2.imread(RM + 'iso/e-tent.jpg'); q = np.zeros(t.shape[:2], np.uint8)
cv2.fillPoly(q, [np.int32(np.float32([(15, 80), (22, 60), (125, 5), (152, 26), (226, 47), (262, 82), (281, 98), (286, 140), (298, 192), (291, 201), (281, 176), (240, 200), (205, 208), (150, 210), (24, 206), (20, 186), (4, 148), (12, 110)]) * 16)], 255, cv2.LINE_AA, 4); al = cv2.GaussianBlur(q.astype(np.float32), (0, 0), .7); tent = np.dstack([t.astype(np.float32), al])
# 전기차: 사용자 PC 가 그린 조각(하늘색 전기차 번호판, r3_new9.py 가 만든 firstin-s-ev.png)
ev = cv2.imread(M + 's-ev.png', -1).astype(np.float32)
POLE = [(754.5, 420), (776.5, 420), (777.5, 760), (753.5, 760)]
def put(a, k, ox, oy, aid=True, car=True):
    """예전 좌표(x, y) → 그림 좌표 k·x+ox, k·y+oy"""
    o = a.astype(np.float32); a = paste(a, ev, 826 * k + ox, 634 * k + oy, 172 * k, .34)
    pm = np.zeros(o.shape[:2], np.uint8); cv2.fillPoly(pm, [np.int32([((x * k + ox) * 16, (y * k + oy) * 16) for x, y in POLE])], 255, cv2.LINE_AA, 4); pm = cv2.GaussianBlur(pm.astype(np.float32) / 255, (0, 0), .6 * k)[..., None]; a = (a * (1 - pm) + o * pm).clip(0, 255).astype(np.uint8)   # 전봇대가 전기차를 가린다(차 앞에 서 있음)
    if aid and car: a = paste(a, amb, AMB[0] * k + ox, AMB[1] * k + oy, AMB[2] * k)
    if aid: a = paste(a, tent, TENT[0] * k + ox, TENT[1] * k + oy, TENT[2] * k, .3)
    return a
AMB, TENT = (470, 1004, 290), (752, 926, 262)   # 구급차가 화면 왼쪽 끝에서 잘리지 않는 자리(2026-12-25 사용자 지적). 넓게 보는 -nw 판은 화면이 더 오른쪽에서 시작해 구급차를 넣지 않는다
WAMB = ('cmd', 'entry', 'handover2', 'rescue', 'after')      # 구급차가 있는 그림 = -i
def we(n, a, q=88): cv2.imwrite(M + 'g-%s-%s.jpg' % (n, 'i' if n.split('-')[0] in WAMB and not n.endswith('-nw') else 'h'), a, [1, q])
def tentkeep(sh, k, ox, oy):
    m = np.zeros(sh[:2], np.uint8); s = TENT[2] / 310.; f = lambda x, y: ((TENT[0] - TENT[2] / 2 + x * s) * k + ox, (TENT[1] - 107.5 * s + y * s) * k + oy); cv2.fillPoly(m, [np.int32([f(*p) for p in ((30, 80), (260, 85), (285, 190), (30, 200))])], 1); return soft(m, 5 * k) * .78
N = I3(1, 0, -(Y0 - 5)); F = lambda A, k: [(A[0, 0] * 1240 + A[0, 2], A[1, 1] * (450 + Y0) + A[1, 2], 88 * k)]; day = {}
for n in ('street', 'arrive2', 'cmd', 'entry', 'handover2', 'rescue', 'after'):
    aid = n not in ('street', 'arrive2'); a = put(rd(n + '-n'), 1, 0, 5, aid); day[n] = a
    d = dusk(a, N, [] if n in ('after', 'rescue') else F(N, 1), keep=tentkeep(a.shape, 1, 0, 5) if aid else None, off=(985, 30, 1600, 770) if n == 'after' else None); we(n + '-n', d); day[n + 'd'] = d
    if n in ('cmd', 'entry', 'handover2'): we(n, d[5:1085, :1920])
kw = 2500 / (SW - 290); NW = I3(kw, -290 * kw, 0)
for n in ('cmd0', 'entry', 'deploy', 'assign', 'request'): a = put(rd(n + '-nw'), kw, -290 * kw, 205 * kw, car=False); we(n + '-nw', dusk(a, NW, F(NW, kw), keep=tentkeep(a.shape, kw, -290 * kw, 205 * kw)))
kf = .683 * 1672 / 1920; WF = I3(kf, -79 * 1672 / 1920, 87 * 1672 / 1920 - kf * Y0)
for n in ('cmd', 'entry', 'street'): a = put(rd(n + '-w-f'), kf, WF[0, 2], 87 * 1672 / 1920, n != 'street'); we(n + '-w-f', dusk(a, WF, F(WF, kf), keep=tentkeep(a.shape, kf, WF[0, 2], 87 * 1672 / 1920) if n != 'street' else None))
if 'plates' in ARGV: raise SystemExit   # 현장 그림만 다시 구울 때
# 장면에서 움직이는 구급차 · 천막 조각
def spd(s, k, kp=0): f = s[..., :3]; d = grade(f.clip(0, 255).astype(np.uint8), k) * 255; return np.dstack([d * (1 - kp) + f * kp, s[..., 3]]).clip(0, 255).astype(np.uint8)
cv2.imwrite(M + 's-amb2-dl.png', cv2.copyMakeBorder(spd(cv2.resize(amb, (290, 225), interpolation=cv2.INTER_AREA), 1.08), 150, 150, 150, 150, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)))
if 'amb' in ARGV: raise SystemExit
cv2.imwrite(M + 's-tent-d.png', spd(tent, 1.1, .45)); print('구급차', amb.shape, '천막', tent.shape, '전기차', ev.shape)
# 드론 이착륙장(iso/obj-d-s-lz.jpg)
z = cv2.imread(RM + 'iso/obj-d-s-lz.jpg'); s = 832 / 1500.; ox, oy = int(z.shape[1] * .5), int(z.shape[0] * .6); X0, Y0_, X1, Y1 = [int(v * s) for v in (255, 250, 1240, 662)]; c = z[oy + Y0_:oy + Y1, ox + X0:ox + X1]; c = cv2.resize(c, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); q2 = lambda L: np.int32([((x * s - X0) * 2, (y * s - Y0_) * 2) for x, y in L])
hs = cv2.cvtColor(c, cv2.COLOR_BGR2HSV); road = cv2.GaussianBlur(c, (0, 0), 1.2).astype(np.float32); rc = np.median(c.reshape(-1, 3), 0); print('길 색', rc); far = (np.abs(road - rc).max(2) > 26).astype(np.uint8)
allow = np.zeros(c.shape[:2], np.uint8)
for p in ([(262, 370), (430, 370), (440, 470), (430, 560), (860, 560), (700, 470), (700, 380), (850, 440), (860, 600), (780, 640), (640, 660), (500, 660), (400, 640), (260, 580)], [(940, 258), (1085, 258), (1090, 420), (1235, 400), (1235, 580), (1070, 612), (960, 612), (940, 400)]): cv2.fillPoly(allow, [q2(p)], 1)
q = cv2.morphologyEx(far & allow, cv2.MORPH_CLOSE, np.ones((7, 7))); k_, lab, st_, _ = cv2.connectedComponentsWithStats(q); q = np.isin(lab, [i for i in range(1, k_) if st_[i, 4] > 160]).astype(np.uint8); cs, _ = cv2.findContours(q, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); q[:] = 0; cv2.drawContours(q, cs, -1, 1, -1)
cv2.fillPoly(q, [q2([(362, 463), (440, 452), (655, 434), (747, 560), (430, 594)])], 1); cv2.fillPoly(q, [q2([(440, 300), (660, 300), (660, 419), (440, 419)])], 0); cv2.fillPoly(q, [q2([(380, 280), (730, 280), (730, 386), (600, 432), (450, 432), (420, 386), (380, 370)])], 0)
al = cv2.GaussianBlur(q.astype(np.float32), (0, 0), 1.1) * 255; lz = np.dstack([c.astype(np.float32), al]); cv2.imwrite(M + 's-lz-d.png', spd(lz, 1.2, .25)); print('이착륙장', lz.shape)
# 옥상 구조대상자(roof-r 그림에서)
r = rd('roof-r'); print('옥상 그림', r.shape)
fx = r.shape[1] / 632.; x0, y0, x1, y1 = [int(v * fx) for v in (225, 90, 312, 212)]; c = r[y0:y1, x0:x1]; f = c.astype(np.int32); H_, W_ = c.shape[:2]
man = cutc(c, [(W_ * .06, H_ * .1), (W_ * .2, H_ * .02), (W_ * .9, H_ * .01), (W_ * .92, H_ * .16), (W_ * .74, H_ * .42), (W_ * .74, H_ * .95), (W_ * .2, H_ * .97), (W_ * .22, H_ * .42)], seed=[[(W_ * .36, H_ * .3), (W_ * .6, H_ * .3), (W_ * .6, H_ * .48), (W_ * .36, H_ * .48)], [(W_ * .36, H_ * .55), (W_ * .42, H_ * .55), (W_ * .42, H_ * .8), (W_ * .34, H_ * .8)], [(W_ * .5, H_ * .55), (W_ * .58, H_ * .55), (W_ * .6, H_ * .8), (W_ * .54, H_ * .8)]], close=3, er=2); cv2.imwrite(M + 's-roofman.png', spd(man, 1.25, .5)); print('옥상 사람', man.shape)
# 드론 조명이 비춘 자리: 진입 그림의 밝은 판을 타원으로 오린 것(예전 좌표 기준 상자)
def lit(n, name, box, ells, k=1.0):
    x0, y0, x1, y1 = box; a = day[n][y0 + 5:y1 + 5, x0:x1].astype(np.float32); m = np.zeros(a.shape[:2], np.float32)
    for cx, cy, rx, ry, ang, bl in ells: t = np.zeros_like(m); cv2.ellipse(t, (int(cx - x0), int(cy - y0)), (rx, ry), ang, 0, 360, 1, -1); m = np.maximum(m, cv2.GaussianBlur(t, (0, 0), bl))
    a = np.clip(a * np.float32([.93, 1.0, 1.04]) * k, 0, 255); from PIL import Image; Image.fromarray(np.dstack([a[..., ::-1], m * 245]).clip(0, 255).astype(np.uint8), 'RGBA').save(M + 's-%s.webp' % name, quality=86, method=5)
for n, tag in (('entry', 'entry'), ('cmd', 'cmd'), ('handover2', 'hand'), ('rescue', 'resc')): lit(n, 'lit-' + tag, (900, 640, 1900, 1075), [(1390, 850, 400, 150, -12, 26)])
lit('entry', 'lit-roof', (1000, 0, 1600, 240), [(1290, 118, 210, 74, 4, 20)], 1.06)
