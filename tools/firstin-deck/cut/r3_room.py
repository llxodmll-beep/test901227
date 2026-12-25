# 3차 보완: 평가실을 두 칸으로 나눈다(선착대장 혼자 / 평가관 3명) — 48쪽 사용자 요청. 원래 그림 media/firstin-g-qa.jpg 의 사람 · 책상은 그대로 두고 가운데에 벽을 세운다
#   python3 tools/firstin-deck/cut/r3_room.py → firstin-g-qa2-e.jpg · firstin-g-control.jpg(119종합상황실 미니어처)
import cv2, numpy as np
M = 'taestep/media/firstin-g-'; a = cv2.imread(M + 'qa-d.jpg').astype(np.float32); H, W = a.shape[:2]; k = 1920 / 865.; P = lambda L: np.float32([(x * k, y * k) for x, y in L])
def mask(p, s=.8): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(np.round(p))], 255, cv2.LINE_AA); return cv2.GaussianBlur(m, (0, 0), s)[..., None].astype(np.float32) / 255
o = a.copy()
# 왼쪽 화면을 칸막이 왼쪽으로 좁혀 옮긴다(화면 비율에 맞춰 왼쪽만 잘라 쓴다)
scr = P([(368, 124), (572, 105), (572, 229), (369, 249)]); new = P([(368, 124), (505, 111.5), (505, 236), (369, 249)])
wall = o[int(262 * k):int(266 * k), int(420 * k):int(480 * k)].mean((0, 1)); base = o.copy(); m = mask(P([(364, 120), (577, 100), (577, 236), (365, 254)])); navy = np.float32([74, 46, 38]); navy = o[int(96 * k):int(100 * k), int(400 * k):int(560 * k)].mean((0, 1)); o = o * (1 - m) + navy * m
src_ = P([(368, 124), (572, 105), (572, 229), (369, 249)]); q = cv2.warpPerspective(a, cv2.getPerspectiveTransform(src_, P([(368, 124), (505, 111.5), (505, 236), (369, 249)])), (W, H), flags=cv2.INTER_AREA)
# 가로로 눌리지 않게: 화면 안 그림은 원본의 가운데 67%를 같은 높이로 쓴다
in_s = P([(410, 120.1), (547, 107.3), (547, 231.5), (411, 245.2)]); q = cv2.warpPerspective(a, cv2.getPerspectiveTransform(in_s, new), (W, H), flags=cv2.INTER_CUBIC); m = mask(new); o = o * (1 - m) + q * m
fr = np.zeros((H, W, 3), np.uint8); L = np.zeros((H, W), np.uint8); cv2.polylines(L, [np.int32(new)], True, 255, 9, cv2.LINE_AA); l = L[..., None] / 255.; o = o * (1 - l) + np.float32([24, 20, 20]) * l
q = (a.max(2) < 92).astype(np.float32); hd = mask(P([(434, 236), (440, 230), (456, 230), (463, 238), (466, 256), (432, 256)]), .6)[..., 0]; q = cv2.GaussianBlur(cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((7, 7))) * hd, (0, 0), .8)[..., None]; o = o * (1 - q) + a * q      # 화면 앞에 선 사람의 머리
# 앞에 다시 얹을 것(왼쪽 책상 · 무전기 탁자): 칸막이 왼쪽에 있으므로 벽보다 앞
front = o.copy()
back, frt = (517, 291), (566, 441); hb, hf = 203, 214; T = 7      # 벽 밑선(뒤 → 앞), 높이, 두께
face = P([back, frt, (frt[0], frt[1] - hf), (back[0], back[1] - hb)]); side = P([frt, (frt[0] + T, frt[1] - 1), (frt[0] + T, frt[1] - hf - 1), (frt[0], frt[1] - hf)]); top = P([(back[0], back[1] - hb), (frt[0], frt[1] - hf), (frt[0] + T, frt[1] - hf - 1), (back[0] + T, back[1] - hb - 1)])
sh = mask(P([(frt[0] + T, frt[1] - 1), (back[0] + T, back[1]), (back[0] + 34, back[1] - 3), (frt[0] + 46, frt[1] - 14)]), 9) * .42; o = o * (1 - sh)      # 오른쪽 바닥 그림자
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); g = np.clip((yy / k - 90) / 350, 0, 1)[..., None]; m = mask(face); o = o * (1 - m) + (np.float32([112, 74, 58]) * (1.05 - .28 * g)) * m
for f in (.33, .66):                                                                                                                # 벽판 이음선
    x = back[0] + (frt[0] - back[0]) * f; yb = back[1] + (frt[1] - back[1]) * f; ht = hb + (hf - hb) * f; p0, p1 = P([(x, yb), (x, yb - ht)]); L[:] = 0; cv2.line(L, tuple(np.int32(p0)), tuple(np.int32(p1)), 255, 2, cv2.LINE_AA); l = L[..., None] / 255. * .5; o = o * (1 - l) + np.float32([70, 44, 34]) * l
m = mask(P([back, frt, (frt[0], frt[1] - 7), (back[0], back[1] - 7)])); o = o * (1 - m) + np.float32([196, 134, 70]) * m                 # 걸레받이(원래 방과 같은 파란 선)
m = mask(side); o = o * (1 - m) + np.float32([196, 204, 210]) * m; m = mask(top); o = o * (1 - m) + np.float32([226, 232, 236]) * m
# 왼쪽 책상의 오른쪽 끝이 벽보다 앞에 보이게(밝은 상판 · 다리)
z = front[int(296 * k):int(402 * k), int(505 * k):int(541 * k)]; lum = z.min(2); q = np.zeros((H, W), np.float32); q[int(296 * k):int(402 * k), int(505 * k):int(541 * k)] = np.clip((lum - 118) / 40, 0, 1); q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((5, 5))); q = cv2.GaussianBlur(q, (0, 0), .8)[..., None]; o = o * (1 - q) + front * q
cv2.imwrite(M + 'qa2-e.jpg', o.clip(0, 255).astype(np.uint8), [1, 90])
# 119종합상황실: 오른쪽 칸(화면 + 근무자 2명)을 따로 떼어 낸 미니어처
c = a[int(66 * k):int(424 * k), int(556 * k):int(792 * k)]; cv2.imwrite(M + 'control.jpg', c.clip(0, 255).astype(np.uint8), [1, 92]); print(c.shape)
# 지휘권을 받는 사람(지휘차 쪽)의 헬멧 = 빨강
for n in ('handover-n',):
    h = cv2.imread(M + n + '.jpg'); hs = cv2.cvtColor(h, cv2.COLOR_BGR2HSV); x0, y0, x1, y1 = 1555, 775, 1640, 850; r = hs[y0:y1, x0:x1]; q = ((r[..., 0] > 85) & (r[..., 0] < 118) & (r[..., 1] > 90)).astype(np.uint8); q = cv2.dilate(cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((5, 5))), np.ones((3, 3))); n_, lab, st, _ = cv2.connectedComponentsWithStats(q); print('헬멧', st[1:, 4]); q = (lab == 1 + st[1:, 4].argmax()).astype(np.float32); q = cv2.GaussianBlur(q, (0, 0), .8)[..., None]
    v = r[..., 2:].astype(np.float32); s = r[..., 1:2].astype(np.float32) / 255; red = np.dstack([v * (1 - s * 1.02), v * (1 - s * 1.0), v * 1.08]).clip(0, 255); h[y0:y1, x0:x1] = (h[y0:y1, x0:x1] * (1 - q) + red * q).astype(np.uint8); cv2.imwrite(M + 'handover2-n.jpg', h, [1, 90])
