"""관창을 든 대원의 팔과 몸 사이에 남은 배경 조각(하늘색 · 흰색)을 비운다(정기 9회차, 2026-12-29).
낮 그림에서 자리를 찾고, 같은 구도의 저녁 그림에는 같은 자리를 비운다. 원본은 그대로 두고 새 이름(…-g)으로 만든다. 쓰기: python3 tools/iso-ref/armgap.py"""
import os, cv2, numpy as np
from PIL import Image
M = "taestep/media/"
P = [("iso/s-crew-front-c.png", "iso/s-crew-front-cd.png"), ("iso/s-nozzle-c.png", "iso/s-nozzle-cd.png"), ("iso/s-walk-crew-c.png", "iso/s-walk-crew-cd.png"),
     ("firstin-s-en02.png", "firstin-s-en0-d2.png"), ("firstin-s-team2.png", "firstin-s-team-d2.png"), ("firstin-s-en24-v.webp", "firstin-s-en24-d-w.webp"), ("firstin-s-radiocrew.webp", None)] + [("iso/walk4-%d.png" % i, None) for i in range(9)]
def gap(a):
    r, g, b, al = [a[..., i].astype(int) for i in range(4)]; mn = np.minimum(np.minimum(r, g), b)
    blue = (b - r > 24) & (b > 205) & (g >= r) & (r > 165); white = mn > 236; out = np.zeros(al.shape, np.uint8); N = []
    for m, lo in ((blue, 60),) if a.shape[1] == 3420 else ((blue, 60), (white, 40)):      # 걷기 띠는 하늘색만(흰색은 공기통 반짝임)
        n, l, s, _ = cv2.connectedComponentsWithStats((m & (al > 200)).astype(np.uint8), connectivity=8)
        for i in range(1, n):
            x, y, w, h, k = s[i]
            if k >= lo and k > w * h * .3 and .25 < (y + h / 2) / a.shape[0] < .62 and w < 26 and h < 32: out[l == i] = 1; N.append((int(x), int(y), int(w), int(h), int(k)))
    return out, N
def small(a):      # 78쪽 방수조: 작아서 색이 섞였다 — 팔 안쪽 두 자리만 본다
    m = np.zeros(a.shape[:2], np.uint8); N = []
    for x, y, w, h in ((203, 191, 11, 13), (90, 194, 11, 12)):
        c = a[y:y + h, x:x + w].astype(int); q = (c[..., :3].min(2) > 176) & (c[..., 2] - c[..., 0] > 8); m[y:y + h, x:x + w] = q; N.append((x, y, w, h, int(q.sum())))
    return m, N
def cut(a, m):
    k = cv2.dilate(m, np.ones((3, 3), np.uint8)); q = cv2.GaussianBlur(k.astype(np.float32), (0, 0), .7); a = a.copy(); a[..., 3] = (a[..., 3] * (1 - np.where(k > 0, np.maximum(q, .92 * m), q * .5))).astype(np.uint8); return a
if __name__ == "__main__":
    for d, n in P:
        im = Image.open(M + d); a = np.array(im.convert("RGBA")); m, N = gap(a) if "radiocrew" not in d else small(a); print(d, a.shape[1::-1], len(N), N[:4])
        for f in (d, n):
            if not f or not N: continue
            c = np.array(Image.open(M + f).convert("RGBA")); assert c.shape == a.shape, (f, c.shape, a.shape); o = f[:f.rindex(".")] + "-g.webp"
            i = Image.fromarray(cut(c, m)); i.save(M + o, quality=93, method=6)
