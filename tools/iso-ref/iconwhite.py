"""흰 바탕으로 받은 새 아이콘(상황판 · 지휘 천막, 2026-12-28) → 투명 조각 iso/ic-board-n.png · ic-tent-n.png.
그림 바깥에서 이어진 흰 곳만 지워 흰 판 · 흰 지붕이 뚫리지 않게 한다. 바깥의 옅은 바닥 그림자는 검정 반투명으로 바꾼다.
쓰기: python3 tools/iso-ref/iconwhite.py board=<받은 그림.png> tent=<받은 그림.png>"""
import sys, cv2, numpy as np
from PIL import Image
for a in sys.argv[1:]:
    k, f = a.split("="); c = np.array(Image.open(f).convert("RGB")).astype(np.float32); H, W = c.shape[:2]
    mx, mn = c.max(2), c.min(2); bgish = ((mn > 196) & (mx - mn < 9)).astype(np.uint8)      # 흰 바탕 + 옅은 그림자(무채색)
    yy = np.arange(H)[:, None] > H * {'board': .74, 'tent': .66}[k]; bgish |= ((mn > 70) & (mx - mn < 24) & yy).astype(np.uint8)      # 바닥 쪽은 짙은 그림자까지
    g = cv2.Canny(cv2.GaussianBlur(c, (0, 0), 1).astype(np.uint8), 12, 30); g = np.where(yy, cv2.Canny(cv2.GaussianBlur(c, (0, 0), 1.6).astype(np.uint8), 22, 60), g).astype(np.uint8); wall = cv2.dilate(g, np.ones((3, 3), np.uint8)) > 0
    n, l = cv2.connectedComponents((bgish.astype(bool) & ~wall).astype(np.uint8), connectivity=4); out = l == l[3, 3]
    big = [i for i in range(1, n) if (l == i).sum() > 1500 and c[l == i].min() > 249]      # 다리 · 탁자 사이로 보이는 순백 바탕
    if k == "board": out |= np.isin(l, [i for i in big if np.argwhere(l == i)[:, 0].mean() > H * .62])
    out = (cv2.dilate(out.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & bgish.astype(bool) | out
    al = np.where(out, (1 - mn / 255) * 1.0, 1.0); al = np.where(al < .02, 0, al); soft = cv2.GaussianBlur(al.astype(np.float32), (0, 0), .8); al = np.where(out, al, np.minimum(1, soft * 1.0 + (soft > .9)))
    col = np.where(out[..., None], np.float32([20, 22, 30]), c)
    im = Image.fromarray(np.dstack([col, al * 255]).clip(0, 255).astype(np.uint8), "RGBA"); im = im.crop(im.getchannel("A").point(lambda v: 255 * (v > 10)).getbbox()); im.thumbnail((640, 640), Image.LANCZOS)
    im.save("taestep/media/iso/ic-%s-n.png" % k, optimize=True); print(k, im.size)
