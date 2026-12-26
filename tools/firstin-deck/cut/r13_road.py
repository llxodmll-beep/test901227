# 길 바로잡기(2026-12-26 사용자 요청 「길 · 인도가 말이 안 되게 끊겨 있는 곳」):
#  ① 화재 건물 왼쪽 골목 입구를 인도가 막고 있던 것 → 아스팔트가 큰길로 이어지고 양쪽 인도 모서리가 둥글게 끝나게
#  ② 차도를 가로지르던 뜻 없는 흰 줄 · 인도 모서리가 두 겹이던 것 ③ 맨 위 · 오른쪽 끝에서 집이 거울처럼 접히던 곳
import cv2, numpy as np, os, sys
M = 'taestep/media/firstin-g-'; X0, Y0, X1, Y1 = 780, 760, 1260, 1045; W, H, S = X1 - X0, Y1 - Y0, 4
rd = lambda n: cv2.imread(M + n + '.jpg').astype(np.float32); st = rd('street-n-h-c2'); C = st[Y0:Y1, X0:X1].copy()      # 차 · 사람이 없는 깨끗한 판
bez = lambda a, b, c, n=30: [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * b[0] + t * t * c[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * b[1] + t * t * c[1]) for t in np.linspace(0, 1, n)]
def mask(P, soft=.5, line=0):
    m = np.zeros((H * S, W * S), np.uint8); q = np.int32([[((x - X0) * S * 16, (y - Y0) * S * 16) for x, y in P]])
    if line: cv2.polylines(m, q, False, 255, max(1, int(round(line * S))), cv2.LINE_AA, 4)
    else: cv2.fillPoly(m, q, 255, cv2.LINE_AA, 4)
    return cv2.GaussianBlur(cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, (0, 0), soft)[..., None]
at = lambda x, y, r=1: np.median(st[int(y) - r:int(y) + r + 1, int(x) - r:int(x) + r + 1].reshape(-1, 3), 0)
LINE = max((at(912, y) for y in range(948, 970)), key=lambda v: v.sum()); TOP = max((at(1170, y) for y in range(836, 850)), key=lambda v: v.sum()); FACE = at(1172, 856, 2)      # 색은 원래 그림에서 뽑는다
rng = np.random.default_rng(5); g = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
# 아스팔트: 둘레의 깨끗한 노면에서 색을 이어받고, 결은 큰길 노면 조각을 겹쳐 붙인다
road = lambda x: 893 - (x - 1080) * .243      # 건물 앞 흰 차선의 가운데(예전 좌표)
src = st[922:992, 1062:1192]; det = src - g(src, 9); T = np.zeros((H, W, 3), np.float32); ww = np.zeros((H, W, 1), np.float32) + 1e-4; w1 = np.outer(np.hanning(48), np.hanning(48)).astype(np.float32)[..., None] + 1e-3
for y in range(-24, H, 24):
    for x in range(-24, W, 24):
        a, b = rng.integers(0, 70 - 48), rng.integers(0, 130 - 48); p = det[a:a + 48, b:b + 48]; y0, x0, y1, x1 = max(y, 0), max(x, 0), min(y + 48, H), min(x + 48, W)
        if y1 > y0 and x1 > x0: q = w1[y0 - y:y1 - y, x0 - x:x1 - x]; T[y0:y1, x0:x1] += p[y0 - y:y1 - y, x0 - x:x1 - x] * q; ww[y0:y1, x0:x1] += q ** 2
T /= np.sqrt(ww); known = (mask([(850, 760), (946, 760), (982, 790), (884, 812)], .5) + mask([(1020, 925), (1240, 872), (1240, 1000), (1160, 1020), (985, 1020), (970, 940)], .5) + mask([(785, 925), (840, 912), (900, 938), (860, 960), (785, 975)], .5) > .98).astype(np.float32)
base = sum(g(C * known, s) * f for s, f in ((14, 1), (40, .02), (110, .0004))) / np.maximum(sum(g(known, s)[..., None] * f for s, f in ((14, 1), (40, .02), (110, .0004))), 1e-6); asph = base + T
# 오른쪽 인도의 새 모서리: 담 끝에서 골목 방향으로 내려와 둥글게 돌아 건물 앞 턱에 붙는다
E = [(985, 772), (999, 797), (1009, 817)] + bez((1009, 817), (1034, 873), (1092, 861)) + [(1262, 819.5)]
off = lambda d, dx=0: [(x + dx, y + d) for x, y in E]; up = [(1262, 760), (1010, 760)]
left = [(811, 700), (846, 757), (873, 803), (878, 814), (880, 826), (880, 838), (876, 851), (864, 862), (852, 868), (820, 877), (780, 887)]      # 왼쪽 인도 턱의 바깥 선(그대로 둠)
A = mask([(846, 757)] + left[2:] + [(780, 1045), (1000, 1045), (1100, 1045), (1262, 1045), (1262, 880), (1100, 893), (1040, 893), (1000, 800), (988, 781), (975, 789), (960, 793), (884, 813)][:3] + [(780, 930)], .6)
region = mask([(872, 803), (985, 780), (999, 797), (1262, 760), (1262, 800), (1262, 1045), (780, 1045), (780, 887)] + left[2:][::-1], .6)
keep = mask([(1130, 760), (1262, 760), (1262, 1045), (1130, 1045)], 14)      # 오른쪽 끝은 원래 그림으로 자연스럽게
new = asph.copy(); face = off(14.5); pave = C.copy()
sh = mask(off(19) + up, 3.2); new = new * (1 - .34 * sh) + np.float32([62, 48, 50]) * .34 * sh                       # 턱 아래 그늘
k = mask(face + up, .55); fc = FACE; grad = np.clip((np.mgrid[0:H, 0:W][0][..., None] % 7) / 90., 0, .08).astype(np.float32); new = new * (1 - k) + (fc * (1 - grad) + T * .8) * k      # 턱 옆면
for x, y in E[4::5] + [(x, 861 - (x - 1092) * .2441) for x in range(1120, 1262, 28)]: j = mask([(x, y + 5), (x + .6, y + 14)], .4, line=.9); new = new * (1 - .35 * j) + np.float32([78, 62, 66]) * .35 * j      # 경계석 이음
k = mask(E + up, .5); new = new * (1 - k) + pave * k; k = mask(off(3.6, 1.2), .6, line=6.4) * mask(off(7) + up, .6); new = new * (1 - k) + TOP * k + T * .3 * k      # 인도 · 경계석 윗면
k = mask(off(-.4, 2.4), .45, line=1.); new = new * (1 - .42 * k) + np.float32([96, 74, 80]) * .42 * k
# 흰 차선: 모서리 앞에서 끊긴다(교차로에서는 비운다)
for P in ([(1104, road(1104) + .4), (1262, road(1262))], [(780, 897), (828, 885.5)]): k = mask(P, .55, line=5.2); new = new * (1 - k) + LINE * k
k = mask([(858, 968), (956, 938), (970, 944), (964, 953), (872, 982), (862, 978)], 1.2); new = new * (1 - k) + C * k      # 중앙선 토막은 그대로
k = mask([(1158, 1012), (1262, 984), (1262, 1006), (1166, 1030)], 1.2); new = new * (1 - k) + C * k
keepb = mask([(985, 1008), (1080, 1008), (1080, 1050), (985, 1050)], 3) + mask([(780, 1012), (1000, 1006), (1000, 1050), (780, 1050)], 3) + mask([(1238, 1010), (1262, 1010), (1262, 1050), (1238, 1050)], 3)
R = np.clip(region * (1 - np.clip(keep + keepb, 0, 1)), 0, 1); G = C * (1 - R) + new * R
# 판마다 붙이기 — 텐트 · 차 · 사람 앞에는 그리지 않는다
kw = 2500 / 3130; k_ = .683 * 1672 / 1920; TENT = [(740, 780), (770, 840), (832, 880), (858, 904), (868, 960), (884, 1018), (740, 1045)]
MAP = {'nw': np.float64([[kw, 0, -290 * kw], [0, kw, 200 * kw]]), 'w': np.float64([[k_, 0, -79 * 1672 / 1920], [0, k_, 87 * 1672 / 1920 - 5 * k_]]), 'n': np.float64([[1, 0, 0], [0, 1, 0]]), 'c': np.float64([[1, 0, 0], [0, 1, -5]]), 'z': np.float64([[1.8, 0, -1240.2], [0, 1.8, -279.4]])}      # z = 단면 그림(1.8배)
OBJ = {'arrive2-n-h': [(952, 760), (952, 838), (984, 960), (1010, 1012), (1262, 1045), (1262, 760)], 'handover2-n-i': [(1013, 760), (1012, 786), (1013, 838), (1018, 872), (1034, 904), (1060, 926), (1262, 950), (1262, 760)], 'request2-nw-h': [(1262, 760), (1090, 770), (1022, 830), (966, 868), (956, 915), (965, 962), (1000, 1008), (1080, 1006), (1262, 990)], 'assign-nw-h': [(1100, 800), (1090, 1045), (1262, 1045), (1262, 760), (1110, 770)]}; OBJ['handover2-i'] = OBJ['handover2-n-i']
def road_fix(n, tail, new_tail):
    im = rd(n + tail); h, w = im.shape[:2]; kind = 'z' if 'cutz' in n else 'nw' if '-nw-' in n else 'w' if '-w-f' in n else 'n' if '-n-' in n else 'c'; A = MAP[kind].copy(); P = A.copy(); A[:, 2] += A[:, 0] * X0 + A[:, 1] * Y0
    wp = lambda a, i=cv2.INTER_CUBIC, b=cv2.BORDER_REPLICATE: cv2.warpAffine(a, A, (w, h), flags=cv2.INTER_AREA if kind in ('nw', 'w') and i == 3 else i, borderMode=b)
    own = im if kind != 'n' else im; r = R[..., 0].copy(); hid = np.zeros((H, W), np.float32)
    if kind != 'z' and n != 'street-n-h' and n != 'street-w-f-h' and n != 'arrive2-n-h': hid = np.maximum(hid, mask(TENT, 1.2)[..., 0])
    if n in ('arrive2-n-h', 'request2-nw-h'):
        inv = cv2.invertAffineTransform(A); own = cv2.warpAffine(im, inv, (W, H), flags=cv2.INTER_CUBIC); d = (np.abs(own - C).max(2) > 26).astype(np.uint8) * (mask(OBJ[n], 1)[..., 0] > .5); d = cv2.morphologyEx(cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        cs, _ = cv2.findContours(d, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); d[:] = 0; [cv2.drawContours(d, [c], -1, 1, -1) for c in cs if cv2.contourArea(c) > 900]; hid = np.maximum(hid, g(d.astype(np.float32), .9)); hid = hid * (1 - mask({'a': [(930, 700), (1050, 700), (1050, 779), (1025, 789), (1009, 796), (1007, 805), (990, 815), (982, 823), (976, 828), (956, 831), (955, 857), (965, 859), (972, 846), (964, 868), (963, 900), (930, 900)], 'r': [(940, 760), (1057, 760), (1057, 836), (1003, 873), (988, 879), (973, 890), (940, 900)]}[n[0]], .7)[..., 0])      # 차 앞쪽에 붙어 있던 옛 인도 조각
        hid = np.maximum(hid, mask([(990, 985), (1262, 960), (1262, 1045), (1000, 1045)], 6)[..., 0] if n[0] == 'a' else 0)
    elif n in OBJ: hid = np.maximum(hid, mask(OBJ[n], 1.5)[..., 0])
    # 판에 있던 가짜 줄 · 두 겹 모서리도 덮는다(둘레는 깨끗한 판과 같으므로 넓게 덮어도 이어진다)
    ex = mask([(940, 830), (1130, 800), (1150, 900), (1090, 1020), (1040, 1040), (985, 940)], 7)[..., 0]; r = np.maximum(r, ex) * (1 - hid); a = wp(r, 1, cv2.BORDER_CONSTANT)[..., None]
    # 벽에 비친 불빛처럼 판마다 다른 색기는 살린다
    im = im * (1 - a) + wp(G if ex is not None else G) * a
    if not n.startswith(('street', 'cutz')):      # 건물과 옆집 사이 틈에 하늘색이 비치던 곳 → 깨끗한 판의 나무로
        q = np.zeros((1360, 2660), np.uint8); cv2.fillPoly(q, [np.int32([(1595, 178), (1622, 178), (1616, 190), (1611, 206), (1601, 226), (1602, 236), (1610, 244), (1611, 330), (1595, 330)])], 255); q = g(q.astype(np.float32) / 255, .9)
        im = im * (1 - (qa := cv2.warpAffine(q, P, (w, h), flags=cv2.INTER_AREA if kind in ('nw', 'w') else 1)[..., None])) + cv2.warpAffine(st, P, (w, h), flags=cv2.INTER_AREA if kind in ('nw', 'w') else 1) * qa
    if kind == 'nw':      # 접힌 맨 위 · 오른쪽 끝: 먼 곳처럼 흐리고 어둡게(미니어처 사진의 초점 밖)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); ty = (-127 + 200) * kw + 5; tx = (2927 - 290) * kw - 4; by = (1455 + 200) * kw
        z = np.clip(np.maximum((ty + 34 - yy) / 44, (xx - tx + 26) / 40), 0, 1)[..., None]; b1 = g(im, 9); dk = np.clip(np.maximum((ty + 20 - yy) / (ty + 20), (xx - tx) / 300), 0, 1)[..., None]; im = im * (1 - z) + b1 * z; im = im * (1 - .72 * dk) + np.float32([50, 34, 26]) * .72 * dk
    cv2.imwrite(M + n + new_tail + '.jpg', im.clip(0, 255), [1, 91]); return im
JOB = [(n, '-c2', '-c6') for n in 'arrive2-n-h cmd-n-i entry-n-i street-n-h assign-nw-h cmd0-nw-h deploy-nw-h deploy2-nw-h entry-nw-h request2-nw-h cmd-w-f-i entry-w-f-i street-w-f-h entry-i handover2-i'.split()] + [(n, '-c5', '-c7') for n in 'cmd-n-i entry-n-i handover2-n-i rescue-n-i cmd-w-f-i'.split()] + [('cutz2-n-h', '-c2', '-c6'), ('cutz2-n-h', '-c3', '-c7')]
if __name__ == '__main__':
    if len(sys.argv) > 1: cv2.imwrite(sys.argv[1], cv2.resize(np.vstack([C, G]), None, fx=3, fy=3, interpolation=3)); JOB = JOB if len(sys.argv) > 2 else []
    for j in JOB: road_fix(*j)
    # 드론 조명을 받은 바닥 그림에도 옛 인도 · 흰 줄이 있어 같은 밝기로 새 길을 비춘다 → firstin-s-lit-…-r.webp
    from PIL import Image
    if JOB:
        for lit, old, new in (('entry', 'entry-n-i-c2', 'entry-n-i-c6'), ('entry2', 'entry-n-i-c5', 'entry-n-i-c7'), ('cmd2', 'cmd-n-i-c5', 'cmd-n-i-c7'), ('hand2', 'handover2-n-i-c5', 'handover2-n-i-c7'), ('resc2', 'rescue-n-i-c5', 'rescue-n-i-c7')):
            L = np.array(Image.open('taestep/media/firstin-s-lit-%s.webp' % lit).convert('RGBA')).astype(np.float32); b, c = [rd(v)[645:645 + L.shape[0], 900:900 + L.shape[1], ::-1] for v in (old, new)]
            gain = g(L[..., :3], 7) / np.maximum(g(b, 7), 4); w = np.clip(g((np.abs(g(c, 1) - g(b, 1)).max(2) > 7).astype(np.float32), 3) * 1.8, 0, 1)[..., None]; L[..., :3] = L[..., :3] * (1 - w) + c * gain * w
            Image.fromarray(L.clip(0, 255).astype(np.uint8), 'RGBA').save('taestep/media/firstin-s-lit-%s-r.webp' % lit, quality=88)
