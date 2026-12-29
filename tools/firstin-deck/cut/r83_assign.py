"""36쪽 배경 새 판(2026-12-29 사용자 요청 「호스들이 소방차량 밑에서 나오는 느낌」): 문이 닫힌 펌프차 · 차 밑으로 들어가던 호스를
38쪽 첫 화면(진입 판)의 펌프실이 열린 펌프차 · 조작 대원 · 방수구에 물린 호스 · 문으로 들어가는 대원으로 바꾼다. 현장지휘관과 지시받는 대원은 그대로.
  python3 r83_assign.py  → firstin-g-assign-nw-h-c10h-u-k.webp"""
import os, cv2, numpy as np
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/firstin-g-')
a, e = [cv2.imread(M + n).astype(np.float32) for n in ('assign-nw-h-c9h-u.jpg', 'entry-nw-h-c9h.jpg')]
print(a.shape, e.shape)
q = lambda L: np.int32([(640 + x / 1.28, 640 + y / 1.28) for x, y in L]) * 1
P = q([(205, -10), (560, -10), (830, -10), (830, 330), (700, 330), (700, 400), (300, 400), (266, 330), (264, 272), (252, 252), (252, 215), (205, 190)])
m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [P], 255, cv2.LINE_AA); m = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 1.6)[..., None]
o = a * (1 - m) + e * m; cv2.imwrite(M + 'assign-nw-h-c10h-u-k.webp', o.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 86])
