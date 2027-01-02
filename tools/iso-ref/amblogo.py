"""저녁 배경의 작은 판(iso/t-…)에 구급차 인천소방 로고를 옮겨 넣는다(정기 16 · 17회차, 2027-01-02). 선착대장 교안의 로고 없는 판(-in)과 있는 판(-in-am)의 차이만
작은 판에 더한다. 자리는 구급차 둘레(안 되면 그림 전체)를 맞대어 찾고, 잘 맞지 않으면(0.9 아래) 만들지 않는다.   python3 tools/iso-ref/amblogo.py"""
import os, cv2, numpy as np
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "taestep/media/"); rd = lambda f: np.asarray(Image.open(M + f).convert("RGB"))
P = {"request3-nw-h-c9h-u-k-b8-in.webp": "request3-nw-h-c9h-u-k-b8-in", "cmd-n-i-c9h-b8-in.webp": "cmd-n-i-c9h-k-b8-in", "entry-n-i-c9h-b8-in.webp": "entry-n-i-c9h-k-b8-in", "rescue-n-i-c12h-u-b8-in.webp": "rescue-n-i-c12h-u-k-b8-in", "entry-n-i-c12h-b8-in.webp": "entry-n-i-c12h-k-b8-in",
     "cmd-w-f-i-c9h-b8.jpg": "cmd-w-f-i-c9h-k-b8-in", "entry-w-f-i-c9h-b8.jpg": "entry-w-f-i-c9h-k-b8-in", "cmd-w-f-i-c12h-b8.jpg": "cmd-w-f-i-c12h-k-b8-in", "enroute-f-g-in.webp": "enroute-f-g-k-in", "cmd-n-i-c12h-b8-in.webp": "cmd-n-i-c12h-k-b8-in", "entry-n-i-c11h-b8-in.webp": "entry-n-i-c11h-k-b8-in"}
out = lambda s: "iso/t-firstin-g-" + s.rsplit(".", 1)[0] + "-am.webp"
def one(s):
    o = P[s]
    if os.path.exists(M + out(s)): return
    t, a, b = rd("iso/t-firstin-g-" + s), rd("firstin-g-%s.webp" % o), rd("firstin-g-%s-am.webp" % o); g = lambda q: cv2.cvtColor(q, cv2.COLOR_RGB2GRAY); D = np.abs(a.astype(int) - b).max(2) > 24
    n, lb, st, c = cv2.connectedComponentsWithStats(cv2.dilate(D.astype(np.uint8), np.ones((25, 25)))); r = t.astype(float); rep = []
    for i in range(1, n):      # 구급차마다: 둘레를 잘라 작은 판에서 찾는다
        x, y, w, h, A = st[i]
        if (D & (lb == i)).sum() < 40: continue
        p = int(max(w, h) * 1.6); X0, Y0, X1, Y1 = max(0, x - p), max(0, y - p), min(a.shape[1], x + w + p), min(a.shape[0], y + h + p); best = (0,)
        for k in np.linspace(.22, .95, 220):
            q = cv2.resize(g(a[Y0:Y1, X0:X1]), None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
            if q.shape[0] >= t.shape[0] or q.shape[1] >= t.shape[1] or min(q.shape) < 16: continue
            _, v, _, l = cv2.minMaxLoc(cv2.matchTemplate(g(t), q, cv2.TM_CCOEFF_NORMED)); best = max(best, (v, k, l))
        rep.append((round(best[0], 3), round(float(best[1]), 3) if len(best) > 1 else 0, int(w)))
        if best[0] < .9: continue
        v, k, (lx, ly) = best; f = lambda q: cv2.resize(q[Y0:Y1, X0:X1], None, fx=k, fy=k, interpolation=cv2.INTER_AREA).astype(float); d = f(b) - f(a); d[np.abs(d).max(2) < 5] = 0; r[ly:ly + d.shape[0], lx:lx + d.shape[1]] += d
    if (np.abs(r - t) > 5).sum() == 0:      # 구급차가 칸 끝에서 잘린 배경: 작은 판 전체를 큰 그림에서 찾는다
        best = (0,)
        for k in np.linspace(.3, .7, 161):
            q = cv2.resize(g(a), None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
            if q.shape[0] < t.shape[0] or q.shape[1] < t.shape[1]: continue
            _, v, _, l = cv2.minMaxLoc(cv2.matchTemplate(q, g(t), cv2.TM_CCOEFF_NORMED)); best = max(best, (v, k, l))
        rep = best
        if best[0] > .9: v, k, (x, y) = best; f = lambda q: cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)[y:y + t.shape[0], x:x + t.shape[1]].astype(float); d = f(b) - f(a); d[np.abs(d).max(2) < 5] = 0; r += d
    print(s, rep)
    if (np.abs(r - t) > 5).any(): Image.fromarray(np.clip(r, 0, 255).astype(np.uint8)).save(M + out(s), quality=92, method=6)
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor() as ex: list(ex.map(one, P))
