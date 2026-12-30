"""대원 방화복의 주황 띠를 형광연두로(2026-12-30 사용자 지적 — 주황 형광띠는 대원 것이 아니다).
python3 band_fix.py <그림> <나올 그림> x0,y0,x1,y1 ...  칸 안의 주황 띠만 바꾼다. 앞에 n 을 붙인 칸(얼굴 · 바닥 불빛)은 뺀다."""
import sys, cv2, numpy as np
a = cv2.imread(sys.argv[1]); h, s, v = [c.astype(np.float32) for c in cv2.split(cv2.cvtColor(a, cv2.COLOR_BGR2HSV))]; M = np.zeros(a.shape[:2], np.float32)
for q in sys.argv[3:]: x0, y0, x1, y1 = map(int, q.strip('n').split(',')); M[y0:y1, x0:x1] = 0 if q[0] == 'n' else 1
core = ((h > 3.2) & (h < 11.5) & (s > 135) & (v > 115)).astype(np.uint8) * M.astype(np.uint8)
n, L, st, _ = cv2.connectedComponentsWithStats(core, connectivity=8); core = np.isin(L, [i for i in range(1, n) if st[i, 4] >= 10]).astype(np.uint8)
near = cv2.dilate(core, np.ones((5, 5), np.uint8)); m = np.maximum(core, near * ((h > 2) & (h < 15) & (s > 60) & (v > 110))).astype(np.float32) * M; m = cv2.GaussianBlur(m, (0, 0), .8)[..., None]
b = cv2.cvtColor(np.dstack([np.full_like(h, 32), np.clip(s * .92, 0, 215), np.clip(v * .97, 0, 245)]).astype(np.uint8), cv2.COLOR_HSV2BGR)
cv2.imwrite(sys.argv[2], (a * (1 - m) + b * m).astype(np.uint8)); print(sys.argv[2], int(core.sum()))
