"""흰 바탕으로 받은 새 아이콘 → 투명 조각 media/tongje-n-<이름>.png (긴 변 480px), 이름이 i50-NN-n 이면 media/iso/i50-NN-n.webp (760px).
바깥에서 이어진 흰 바탕만 지우고(안쪽 흰 면은 남음), 바닥 그림자는 검정 반투명으로 바꿔 밝은 장 · 어두운 장 모두에서 맞게 한다. 쓰기: python3 tools/tongje-icons/cut.py 이름=<그림> …"""
import sys, cv2, numpy as np
from PIL import Image
# 이름: (바닥 시작 높이, 그림자로 볼 가장 어두운 값, 그림자로 볼 색기)
P = {"goal": (.86, 60, 135), "safe": (.86, 60, 135), "clip": (.8, 70, 45), "sup": (.76, 78, 26), "mor": (.74, 150, 14), "vest": (.84, 105, 60), "hyd": (.8, 90, 90), "hyd-b": (.8, 90, 90), "radio": (.8, 90, 30), "amb": (.74, 90, 22), "pump": (.74, 78, 26), "i50-17-n": (.7, 110, 30), "i50-19-n": (.71, 110, 16), "i50-24-n": (.56, 100, 34), "i50-47-n": (.84, 100, 34), "i50-10-n": (.7, 150, 16), "i50-22-n": (.8, 110, 24), "i50-31-n": (.55, 110, 24), "i50-37-n": (.74, 120, 18)}
HOLE = {"i50-19-n": (.3, .5, 248), "i50-24-n": (.5, .95, 200), "i50-10-n": (.05, .35, 248), "i50-31-n": (.1, .9, 236), "hyd-b": (.3, .75, 232)}      # 안에 갇힌 바탕(모니터 밑 · 다리 사이): 높이 범위, 밝기
for a in sys.argv[1:]:
    k, f = a.split("="); m = Image.open(f).convert("RGB"); z = 1254 / m.width; m = m.resize((1254, round(m.height * z)), 3); c = np.array(m).astype(np.float32); H, W = c.shape[:2]; fy, lo, sat = P[k]
    mx, mn = c.max(2), c.min(2); yy = np.arange(H)[:, None] > H * fy; bg = (mn > 240) & (mx - mn < 9) | yy & (mn > lo) & (mx - mn < sat)
    e = cv2.Canny(cv2.GaussianBlur(c, (0, 0), 1.2).astype(np.uint8), 14, 34); e = np.where(yy, cv2.Canny(cv2.GaussianBlur(c, (0, 0), 1.6).astype(np.uint8), 26, 64), e); wall = cv2.dilate(e, np.ones((3, 3), np.uint8)) > 0
    n, l, st, ce = cv2.connectedComponentsWithStats((bg & ~wall).astype(np.uint8), connectivity=4); ids = set(np.unique(np.r_[l[0], l[-1], l[:, 0], l[:, -1]])) - {0}
    if k in HOLE: a0, a1, br = HOLE[k]; ids |= {i for i in range(1, n) if st[i, 4] > 500 and a0 * H < ce[i][1] < a1 * H and mn[l == i].mean() > br}
    out = np.isin(l, list(ids)); out |= (cv2.dilate(out.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & bg
    fg = (~out).astype(np.uint8); fg = np.where(yy, cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((11, 11), np.uint8)), fg).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(fg); keep = l == 1 + st[1:, 4].argmax()
    al = cv2.GaussianBlur(cv2.erode(keep.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.0)
    sh = np.clip(1 - mn / 255 - .02, 0, .55) * (~keep) * yy; sh = cv2.GaussianBlur(sh.astype(np.float32), (0, 0), 3); A = al + (1 - al) * sh      # 바깥 = 그림자 농도
    col = (c * al[..., None] + np.float32([20, 22, 30]) * ((1 - al) * sh)[..., None]) / np.maximum(A, 1e-3)[..., None]
    im = Image.fromarray(np.dstack([col, A * 255]).clip(0, 255).astype(np.uint8), "RGBA"); im = im.crop(im.getchannel("A").point(lambda v: 255 * (v > 24)).getbbox()); q = k.startswith("i50"); im.thumbnail(((760,) * 2 if q else (480,) * 2), Image.LANCZOS); im.save("taestep/media/iso/%s.webp" % k, quality=94, method=5) if q else im.save("taestep/media/tongje-n-%s.png" % k, optimize=True); print(k, im.size)
