# 출동 중(19장) · 진압 뒤(47장) 장면의 주택가 배경 — 2026-12-25 사용자 요청 "19, 47 페이지도 배경 늘린걸로"
#   python3 tools/firstin-deck/cut/fill_bg2.py <fill_bg.py 결과 폴더(R 판 street-n.png · cmd-n.png)> → taestep/media/ 에 저장
# 출동 = 같은 동네 길을 오른쪽으로 더 나아간 자리(불난 건물은 왼쪽 끝 밖). 진압 뒤 = 빈 거리 + 예전 그림에서 달라진 것(그을린 창 · 차량 · 대원)
import cv2, numpy as np, sys
M = 'taestep/media/'; IN = sys.argv[1]; Y0 = 205
R = np.load(IN + '/R.npz'); st, W = R['street'], R['street'].shape[1]; H = st.shape[0]
soft = lambda q, s: cv2.GaussianBlur(q.astype(np.float32), (0, 0), s)[..., None]
def mix(a, b, m): return (a * m + b * (1 - m)).astype(np.uint8)
def sharp(a): return np.clip(a.astype(np.float32) * 1.55 - cv2.GaussianBlur(a, (0, 0), 1.6).astype(np.float32) * .55, 0, 255).astype(np.uint8)
def put(c, name, cx, cy, w, h):        # 차량 조각(가운데 자리)
    s = cv2.resize(cv2.imread(M + 'firstin-s-%s.png' % name, -1), (w, h), interpolation=cv2.INTER_AREA); x, y = int(cx - w / 2), int(cy - h / 2)
    m = s[..., 3:] / 255.; c[y:y + h, x:x + w] = (s[..., :3] * m + c[y:y + h, x:x + w] * (1 - m)).astype(np.uint8)
# 화면 = 예전 좌표 (1386, 40)부터 1.2516배, 1920x1350 (장면에서 보이는 곳 = 왼쪽 256 을 뺀 나머지)
QX, QY, QK = 1386, 40, 1.2516
A = np.float64([[QK, 0, -QX * QK], [0, QK, -(QY + Y0) * QK]]); pt = lambda x, y: (round((x - QX) * QK), round((y - QY) * QK))
road = sharp(cv2.warpAffine(st, A, (1920, 1350), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)); cv2.imwrite(M + 'firstin-g-road2.jpg', sharp(cv2.warpAffine(st[:, :2925], A, (2660, 1350), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)), [1, 88])   # 오른쪽은 평가표 뒤 여백용
# 길 앞쪽 집 · 나무: 달려오는 차보다 앞에 온다
hs = cv2.cvtColor(road, cv2.COLOR_BGR2HSV); g = ((hs[..., 0] > 28) & (hs[..., 0] < 62) & (hs[..., 1] > 95)).astype(np.uint8)
y0, x0 = pt(0, 572)[1], pt(2200, 0)[0]; g[:y0] = 0; g[:, :x0] = 0
g = cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((9, 9))); cv2.fillPoly(g, [np.int32([pt(2318, 742), pt(2542, 630), pt(2696, 712), pt(2696, 1100), pt(2334, 1100)])], 1)
a = soft(g, .8); cv2.imwrite(M + 'firstin-g-road2-top.png', np.dstack([road, (a * 255).astype(np.uint8)]))
en = road.copy(); put(en, 'tank-b', 1545, 548, 492, 264); put(en, 'pump-b', 1010, 694, 482, 320); en = mix(road, en, a); cv2.imwrite(M + 'firstin-g-enroute2.jpg', en[:1080], [1, 88])
# ── 진압 뒤
rd = lambda n: cv2.resize(cv2.imread(M + 'firstin-g-%s.jpg' % n), (1920, 1080), interpolation=cv2.INTER_AREA)
af = np.zeros((H, W, 3), np.uint8); af[Y0:Y0 + 1080, :1920] = rd('after')
b = st.copy()
g = np.zeros((H, W)); cv2.fillPoly(g, [np.int32([(1001, Y0 + 114), (1204, Y0 + 92), (1207, Y0 + 47), (1288, Y0 + 39), (1366, Y0 + 77), (1368, Y0 + 96), (1586, Y0 + 186), (1586, Y0 + 655), (1420, Y0 + 735), (1240, Y0 + 760), (1122, Y0 + 742), (1003, Y0 + 655)])], 1)
b = mix(af, b, soft(cv2.erode(g, np.ones((5, 5))), 1.5))      # 건물 통째로(그을린 3층 창 · 열린 출입문, 연기 없음)
def cutout(box, rect, dx, dy, it=6, holes=True, fg=()):
    global b
    x0, y0, x1, y1 = box; a = af[Y0 + y0:Y0 + y1, x0:x1].copy(); g = np.zeros(a.shape[:2], np.uint8)
    B, F = np.zeros((1, 65)), np.zeros((1, 65)); cv2.grabCut(a, g, rect, B, F, 1, cv2.GC_INIT_WITH_RECT)
    for p in fg: cv2.fillPoly(g, [np.int32(p) - (x0, y0)], 1)
    cv2.grabCut(a, g, None, B, F, it, cv2.GC_INIT_WITH_MASK); q = ((g == 1) | (g == 3)).astype(np.uint8)
    k, lab, s, _ = cv2.connectedComponentsWithStats(q); q = np.isin(lab, [i for i in range(1, k) if s[i, 4] > 900]).astype(np.uint8)
    if holes: q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((7, 7)))
    m = soft(q, .9); r = np.s_[Y0 + y0 + dy:Y0 + y1 + dy, x0 + dx:x1 + dx]
    sh = soft(np.roll(np.roll(q, 9, 0), -8, 1), 8) * .3; b[r] = (b[r] * (1 - sh)).astype(np.uint8); b[r] = mix(a, b[r], m)
cutout((1455, 625, 1915, 890), (12, 12, 440, 245), 0, 0)      # 물탱크차
cutout((945, 725, 1310, 995), (10, 8, 345, 255), 0, 0, fg=[[(1150, 812), (1318 - 12, 792), (1306, 905), (1240, 925), (1140, 950)], [(1106, 770), (1290, 748), (1290, 790), (1130, 806)]])        # 펌프차와 장비를 넣는 대원
cutout((1335, 870, 1560, 1035), (14, 10, 200, 145), -30, -30)   # 호스를 마는 대원 2명
cutout((1660, 830, 1770, 1045), (12, 6, 88, 202), -100, -40, fg=[[(1684, 866), (1690, 851), (1702, 847), (1714, 852), (1720, 866)], [(1690, 885), (1712, 885), (1728, 910), (1718, 1005), (1690, 1005), (1684, 910)], [(1677, 1018), (1708, 1018), (1708, 1030), (1680, 1030)], [(1713, 1012), (1732, 1012), (1733, 1022), (1716, 1023)]])    # 현장지휘관
cv2.imwrite(M + 'firstin-g-after-n.jpg', sharp(b[Y0 - 5:Y0 + 1355, 0:2660]), [1, 88])
