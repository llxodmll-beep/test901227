# 43~47쪽(2026-12-26 사용자 요청): 41쪽에서 불이 꺼졌으므로 뒤 장도 꺼진 모습으로 — 벽에 비친 불빛을 걷고, 탄 창문은 41쪽 마지막 그림에서 옮긴다
# → firstin-g-<이름>-c5.jpg · firstin-s-lit-cmd2.webp · firstin-s-lit-entry2.webp · firstin-s-lit-hand2.webp
import cv2, numpy as np
from PIL import Image
M = 'taestep/media/firstin-'; rd = lambda n: cv2.imread(M + 'g-' + n + '.jpg').astype(np.float32); R, C = rd('rescue-n-i-c4'), rd('cmd-n-i-c4'); H, W = R.shape[:2]
# 1) 불빛의 세기 지도: 같은 자리의 「꺼진 그림 ÷ 타는 그림」. 창 · 출입문처럼 그림이 다른 자리는 빼고 둘레로 메운다
use = np.ones((H, W), np.float32)
for x0, y0, x1, y1 in ((1150, 250, 1325, 520), (1270, 580, 1475, 800)): use[y0:y1, x0:x1] = 0
ok = use * (np.abs(cv2.GaussianBlur(R, (0, 0), 3) - cv2.GaussianBlur(C, (0, 0), 3)).max(2) < 95); w = ok[..., None] * (C.min(2, keepdims=True) > 25); g = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
num = g(R * w, 16) + g(R * w, 60) * .02; den = g(C * w, 16) + g(C * w, 60) * .02; G = np.clip(num / np.maximum(den, 1e-3), .4, 1.5); near = np.zeros((H, W), np.float32); near[0:840, 700:1900] = 1; near = g(near, 50)[..., None]; G = 1 + (G - 1) * near
pm = np.zeros((H, W), np.float32); cv2.fillPoly(pm, [np.int32([(1128, 238), (1330, 218), (1352, 530), (1128, 556)])], 1.); pm = g(pm, 7); pm[:, :] = np.clip(pm, 0, 1)      # 4층 · 3층 창과 그을음
# 2) 크게 번진 그을음(사용자: 「대신 주변에 그을음 발생이 더 커져있게」): 3층 창 위로 4층 · 옥상 턱까지 퍼지고 연기가 흐르던 오른쪽으로 기운다
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); rng = np.random.default_rng(7)
def noise(sx, sy): v = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), sigmaX=sx, sigmaY=sy); return v / v.std()
n1, n2, n3 = noise(26, 34), noise(9, 20), noise(2.2, 7); wl, wr = 1183., 1306.; top = 408 - (xx - wl) * .082; up = np.clip((top - yy) / 235, -1, 1.3)      # 창 위로 얼마나 올라갔나(1 = 옥상 턱)
u = np.clip(up, 0, 1.3); cx = (wl + wr) / 2 + 40 * u ** 1.1; line = lambda k: (cv2.GaussianBlur(rng.normal(0, 1, (H, 1)).astype(np.float32), (0, 0), 18) * 6 + cv2.GaussianBlur(rng.normal(0, 1, (H, 1)).astype(np.float32), (0, 0), 5) * 1.5) * k; hw = 80 + 88 * u ** .8 + np.where(xx < cx, line(9), line(9)) + 3 * n2; edge = np.clip((hw - np.abs(xx - cx)) / (30 + 62 * u) + .1, 0, 1); plume = edge * (up > -.02) * np.clip(1.02 - .60 * u, 0, 1) * np.clip(1.32 - u, 0, .32) / .32
dx = np.maximum(np.maximum(wl - xx, xx - wr), 0); mid = 404 - (xx - wl) * .082; dy = np.maximum(np.maximum(mid - yy, yy - (mid + 118)), 0); d_ = np.hypot(dx, dy * np.where(yy > mid + 60, 1.7, 1.)) + 6 * n1 + 3 * n2; halo = np.clip(1 - d_ / 62, 0, 1) ** 1.25 * .95
drip = np.clip(1 - np.abs(yy - (mid + 128)) / 70, 0, 1) * np.clip((noise(3.5, 40) - .5) / 1.6, 0, 1) * (xx > wl - 6) * (xx < wr + 6) * (yy > mid + 112) * .5      # 물에 씻겨 흘러내린 자국
SOOT = np.clip(1 - (1 - plume * .93) * (1 - halo) * (1 - drip), 0, 1) * np.clip(1 + .10 * n2 + .07 * n3, .6, 1.25)
wall = np.zeros((H, W), np.float32); cv2.fillPoly(wall, [np.int32([(1117, 230), (1592, 187), (1590, 676), (1122, 761)])], 1.); SOOT = np.clip(cv2.GaussianBlur(SOOT.astype(np.float32), (0, 0), 1.2), 0, .95) * g(wall, 1.2)
hole = np.zeros((H, W), np.float32); cv2.fillPoly(hole, [np.int32([(1196, 418), (1294, 409), (1294, 500), (1196, 508)])], 1.); SOOT *= 1 - g(hole, 2)
def sootify(im, a): a = a[..., None]; return im * (1 - a) + (im * .10 + np.float32([20, 15, 15])) * a
def out(n, A=None):
    im = rd(n + '-c4'); h, wd = im.shape[:2]
    if A is None: gn, p, m, so = G, R, pm, SOOT
    else: gn, p, m, so = [cv2.warpAffine(v, A, (wd, h), flags=cv2.INTER_AREA if v is R else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) for v in (G, R, pm, SOOT)]
    m = m[..., None]; im = im * gn * (1 - m) + p * m; im = sootify(im, so); cv2.imwrite(M + 'g-' + n + '-c5.jpg', im.clip(0, 255), [1, 92])
cv2.imwrite(M + 'g-rescue-n-i-c5.jpg', sootify(R, SOOT).clip(0, 255), [1, 92])      # 41쪽 마지막 장면도 같은 그을음
[out(n) for n in ('cmd-n-i', 'entry-n-i', 'handover2-n-i')]; k = .683 * 1672 / 1920; kx, ky = -79 * 1672 / 1920, 87 * 1672 / 1920; out('cmd-w-f-i', np.float32([[k, 0, kx], [0, k, ky - 5 * k]]))
for a, b in (('cmd', 'cmd2'), ('entry', 'entry2'), ('hand', 'hand2')):      # 드론 조명을 받은 자리(예전 좌표 900,640 — 그림은 5px 아래)
    L = np.array(Image.open(M + 's-lit-%s.webp' % a).convert('RGBA')).astype(np.float32); q = G[645:645 + L.shape[0], 900:900 + L.shape[1], ::-1]; L[..., :3] *= q; Image.fromarray(L.clip(0, 255).astype(np.uint8), 'RGBA').save(M + 's-lit-%s.webp' % b, quality=88)
# 드론 불빛 기둥이 그을음 위에서 딱 잘린 삼각형으로 보이지 않게 — 그을린 자리는 빛을 덜 받는다 → firstin-s-cone-out.webp
K = np.array(Image.open(M + 's-cone-gnd.webp').convert('RGBA')).astype(np.float32); hh, ww = K.shape[:2]; Q = cv2.warpAffine(np.maximum(g(SOOT, 5), g(hole, 2.5)), np.float64([[ww / 1137.5, 0, -731.25 * ww / 1137.5], [0, hh / 1075, -5 * hh / 1075]]), (ww, hh)); al = g(K[..., 3], 9) * .5 + K[..., 3] * .5
near = np.clip(cv2.GaussianBlur((Q > .08).astype(np.float32), (0, 0), 22) * 1.6, 0, 1); K[..., 3] = (K[..., 3] * (1 - near) + g(K[..., 3], 16) * near) * (1 - .82 * np.clip(Q * 1.25, 0, 1)); Image.fromarray(K.clip(0, 255).astype(np.uint8), 'RGBA').save(M + 's-cone-out.webp', quality=88)
