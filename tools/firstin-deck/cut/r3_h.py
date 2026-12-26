# -h 판(전봇대가 전기차를 가림 · 구급차가 화면 끝에서 안 잘림)의 나머지: deploy2 · cutz2 · request2 와, 19장과 같은 소방차를 놓은 해설 그림 enroute3
#   python3 tools/firstin-deck/cut/r3_bake.py plates → python3 tools/firstin-deck/cut/r3_h.py
import cv2, numpy as np
M = 'taestep/media/firstin-'; r = lambda n: cv2.imread(M + n + '.jpg').astype(np.float32); w = lambda n, a: cv2.imwrite(M + n + '.jpg', a.clip(0, 255).astype(np.uint8), [1, 89])
# 배치 뒤(deploy2) · 도착(request2): 바뀐 자리만 새 바탕 위로 옮긴다
for src, base, new, out in (('deploy2-nw-e', 'deploy-nw-e', 'deploy-nw-h', 'deploy2-nw-h'), ('request2-nw-e', 'request-nw-e', 'request-nw-h', 'request2-nw-h')):
    a, b = r('g-' + src), r('g-' + base); m = (np.abs(a - b).max(2) > 14).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3))); m = cv2.dilate(m, np.ones((9, 9))); ys, xs = np.nonzero(m); print(out, xs.min(), xs.max(), ys.min(), ys.max())
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2)[..., None]; w('g-' + out, r('g-' + new) * (1 - m) + a * m)
# 단면 확대판: 전봇대를 전기차 앞으로
a, d = r('g-cutz2-n-e'), r('g-cutz2-n-d'); m = np.zeros(a.shape[:2], np.float32); cv2.fillPoly(m, [np.int32([(120, 600), (161, 600), (162, 925), (119, 925)])], 1); m = cv2.GaussianBlur(m, (0, 0), 1)[..., None]; w('g-cutz2-n-h', a * (1 - m) + d * m)
# 출동 해설(20장): 19장과 같은 길 · 같은 소방차 · 같은 크기
a = r('g-road2-d')
def put(a, n, cx, cy, sc):
    s = cv2.imread(M + 's-' + n + '.png', -1).astype(np.float32); al = s[..., 3:] / 255; p = cv2.resize(np.dstack([s[..., :3] * al, al]), None, fx=sc, fy=sc, interpolation=cv2.INTER_CUBIC); h, w_ = p.shape[:2]
    L = cv2.warpAffine(p, np.float32([[1, 0, cx - w_ / 2], [0, 1, cy - h / 2]]), (a.shape[1], a.shape[0])); k = L[..., 3:].clip(0, 1); return a * (1 - k) + L[..., :3].clip(0, None)
a = put(a, 'tank-e-dl', 1330, 604, 1.15); a = put(a, 'pump-e-dl', 790, 765, 1.15)
t = cv2.imread(M + 'g-road2-top-d.png', -1).astype(np.float32); k = t[..., 3:] / 255; a[:, :t.shape[1]] = a[:, :t.shape[1]] * (1 - k) + t[..., :3] * k; w('g-enroute3-e', a)
