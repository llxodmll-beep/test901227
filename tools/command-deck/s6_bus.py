"""14쪽 출동 그림: 빨간 구조버스 → 주황 중형. 새로 그린 그림에서 버스 둘레만 옮겨 붙인다(나머지는 원본 그대로).  python s6_bus.py <원본> <새 그림> <결과.webp>"""
import sys, cv2, numpy as np
a, b = cv2.imread(sys.argv[1]).astype(np.float32), cv2.imread(sys.argv[2]); h, w = a.shape[:2]; b = cv2.resize(b, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
m = np.zeros((h, w), np.float32); m[int(h * .168):int(h * .43), int(w * .772):] = 1; m = cv2.GaussianBlur(m, (0, 0), 5, borderType=cv2.BORDER_REPLICATE)[..., None]; r = (~(m > .5))[..., 0]; b += (a[r].mean(0) - b[r].mean(0))
o = a * (1 - m) + b * m; p = np.zeros((h, w), np.float32); cv2.fillPoly(p, [np.int32([(.905 * w, .400 * h), (w, .345 * h), (w, .390 * h), (.905 * w, .432 * h)])], 1.); p = cv2.GaussianBlur(p, (0, 0), 2.5)[..., None]; o = o * (1 - p) + cv2.GaussianBlur(o, (0, 0), 7) * p      # 버스 아래 그림자 결을 부드럽게
cv2.imwrite(sys.argv[3], np.clip(o, 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 90])
