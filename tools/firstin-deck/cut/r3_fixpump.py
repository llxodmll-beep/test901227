# 36장 도착 그림의 1선 펌프: 옆면 무늬 · 꼬리가 깨져 있던 것(2026-12-25)을 같은 자리 · 같은 크기의 온전한 펌프차(cmd0)로 바꾼다 → firstin-g-request2-nw-e.jpg
import cv2, numpy as np
M = 'taestep/media/firstin-g-'; r = cv2.imread(M + 'request-nw-e.jpg').astype(np.float32); a = cv2.imread(M + 'cmd0-nw-e.jpg').astype(np.float32)
m = np.zeros(r.shape[:2], np.float32); cv2.fillPoly(m, [np.int32([(1010, 640), (1080, 628), (1262, 628), (1262, 760), (1275, 850), (1100, 870), (1010, 850)])], 1); m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]
o = (r * (1 - m) + a * m).clip(0, 255).astype(np.uint8)
# 범퍼 왼쪽: 남은 얼룩을 길로 덮고, 호스 두 줄이 범퍼 밑까지 자연스럽게 이어지게 한다
h = r[:, :, :].copy()
for x in range(926, 984):
    xe = 938 + (np.arange(o.shape[0]) - 826) * 44 / 38.                       # 범퍼 아래 모서리(이보다 왼쪽이 길)
    for y in range(808, 866):
        if x >= xe[y] - 1 or y < 822: continue
        src = r[y, 916] if 825 <= y <= 853 else a[y, x]
        k = 1 - .35 * min(1, max(0, (x - 926) / 30.)); o[y, x] = np.clip(src * (k if 825 <= y <= 853 else 1), 0, 255)
cv2.imwrite(M + 'request2-nw-e.jpg', o, [1, 90])
