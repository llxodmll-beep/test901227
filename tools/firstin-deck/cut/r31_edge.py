"""사다리차 · 후착 차량 조각의 가장자리 다듬기(2026-12-27 사용자 요청) — 캔버스 크기는 원본과 같아 자리 · 움직임을 그대로 쓴다.
사다리차: 나뭇잎 · 도로 조각을 지운 판(tools/iso-ref/piecefix7.py 의 iso/s-aerial-e.png). 후착 차량: 네모나게 끊기던 그림자 끝을 풂.
쓰는 법(저장소 맨 위에서): python3 tools/firstin-deck/cut/r31_edge.py → firstin-s-aerial-e.png · late-pump-e.png · late-tank-e.png"""
import cv2, numpy as np, shutil
M = "taestep/media/"
shutil.copyfile(M + "iso/s-aerial-e.png", M + "firstin-s-aerial-e.png")
for k in ("pump", "tank"):
    p = cv2.imread(M + "firstin-s-late-%s-d.png" % k, cv2.IMREAD_UNCHANGED); y, x = np.where(p[..., 3] > 12); x0, x1, y0, y1 = x.min(), x.max(), y.min(), y.max()
    yy, xx = np.mgrid[:p.shape[0], :p.shape[1]]; al = p[..., 3].astype(np.float32)
    s = np.clip(np.minimum.reduce([xx - x0, x1 - xx, yy - y0, y1 - yy]) / ((x1 - x0) * .16), 0, 1); s = s * s * (3 - 2 * s)
    car = cv2.GaussianBlur(cv2.dilate((al > 200).astype(np.float32), np.ones((3, 3))), (0, 0), 1); p[..., 3] = (al * np.maximum(car, s)).clip(0, 255); cv2.imwrite(M + "firstin-s-late-%s-e.png" % k, p)
