# 전체 검수(2026-12-26): ① 구조 완료 그림의 탄 창문을 평평한 검은 칸 → after 그림의 탄 창틀로 ② 긴급탈출 단면에서 4층 구조대상자를 뺀 판(구조된 뒤 철수)
import cv2, numpy as np, os
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/firstin-g-')
r = cv2.imread(M + 'rescue-n-i-c2.jpg').astype(np.float32); a = cv2.imread(M + 'after-n-i.jpg').astype(np.float32)
m = np.zeros(r.shape[:2], np.float32); cv2.fillPoly(m, [np.array([(1131 + 38, 367 + 34), (1131 + 188, 367 + 22), (1131 + 188, 367 + 120), (1131 + 38, 367 + 138)])], 1); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((7, 7))), (0, 0), 3)[..., None]
cv2.imwrite(M + 'rescue-n-i-c3.jpg', r * (1 - m) + a * m, [1, 93])
c = cv2.imread(M + 'cutz2-n-h-c2.jpg'); f = lambda x, y: (int(706 + x / 1.6), int(192 + (y - 620) / 1.6))
x0, y0 = f(375, 690); x1, y1 = f(645, 930); dx = 206; dy = -7
src = c[y0 + dy:y1 + dy, x0 + dx:x1 + dx].copy(); mk = np.zeros(src.shape[:2], np.float32); mk[5:-3, 5:-5] = 1; mk = cv2.GaussianBlur(mk, (0, 0), 2.5)[..., None]
dst = c[y0:y1, x0:x1].astype(np.float32); s = src.astype(np.float32)
for ch in range(3):      # 왼쪽으로 갈수록 살짝 달라지는 벽 밝기를 맞춘다(줄마다 양 끝의 차이를 이어 준다)
    dl = cv2.GaussianBlur((dst - s)[:, 0:6, ch].mean(1).reshape(-1, 1), (0, 0), 6); dr = cv2.GaussianBlur((dst - s)[:, -6:, ch].mean(1).reshape(-1, 1), (0, 0), 6); u = np.linspace(0, 1, s.shape[1])[None]
    s[..., ch] += dl * (1 - u) + dr * u
o = c.astype(np.float32); o[y0:y1, x0:x1] = dst * (1 - mk) + s * mk
cv2.imwrite(M + 'cutz2-n-h-c3.jpg', o.clip(0, 255), [1, 93])
