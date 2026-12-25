"""40장 걷는 대원 두 조각을 원본 장면(firstin-g-arrive.jpg)에서 다시 오린다 — iso/fig-walk1.png · fig-walk2.png. 2026-12-25 사용자 요청.
예전 조각(firstin-s-c1/c2.png)은 가로 약 100px 라 흐리고, 얼굴 옆 빨간 자국 · 빠진 공기통이 있었다. 다른 도구가 쓰므로 그대로 둔다.
쓰기: python3 tools/iso-ref/walkfix.py <sharpen 을 준비한 폴더>(recrop.py 참고) → gen.py"""
import sys, subprocess, os
import numpy as np, cv2
from PIL import Image, ImageFilter
J = sys.argv[1]; T = "taestep/media/"
BOX = {1: (1150, 884, 1244, 1078), 2: (1302, 856, 1412, 1050)}
S = cv2.imread(T + "firstin-g-arrive.jpg")[:, :, ::-1]; ps = []
for i, (x0, y0, x1, y1) in BOX.items():
    if os.path.exists(J + "/io/wk%d.out" % i): continue
    open(J + "/io/wk%d.rgb" % i, "wb").write(cv2.bilateralFilter(S[y0:y1, x0:x1].copy(), 5, 12, 2).tobytes()); ps.append(subprocess.Popen(["node", "up.cjs", "wk%d:%d:%d" % (i, x1 - x0, y1 - y0)], cwd=J))
assert not any(p.wait() for p in ps)
for i, (x0, y0, x1, y1) in BOX.items():
    w, h = x1 - x0, y1 - y0; a = np.frombuffer(open(J + "/io/wk%d.out" % i, "rb").read(), np.uint8).reshape(h * 4, w * 4, 3)
    o = cv2.imread(T + "firstin-s-c%d.png" % i, -1); px, py = {1: (1140, 885), 2: (1295, 857)}[i]; m = np.zeros(S.shape[:2], np.uint8)
    hh = min(o.shape[0], 1080 - py); m[py:py + hh, px:px + o.shape[1]] = o[:hh, :, 3]; m = cv2.resize(m[y0:y1, x0:x1], (w * 4, h * 4), interpolation=cv2.INTER_CUBIC)
    g = np.full(m.shape, cv2.GC_BGD, np.uint8); near = cv2.dilate((m > 200).astype(np.uint8), np.ones((25, 25), np.uint8)); g[near > 0] = cv2.GC_PR_BGD
    g[m > 200] = cv2.GC_PR_FGD; g[cv2.erode((m > 235).astype(np.uint8), np.ones((17, 17), np.uint8)) > 0] = cv2.GC_FGD
    cyl = {1: None, 2: ((1346, 896), (1336, 926), 8)}[i]                       # 공기통 축(원본 좌표)과 반지름
    if cyl:
        (ax, ay), (bx, by), r = cyl; p = lambda x, y: (round((x - x0) * 4), round((y - y0) * 4)); c = np.zeros_like(g)
        cv2.line(c, p(ax, ay), p(bx, by), 1, r * 2 * 4 + 22); g[(c > 0) & (g != cv2.GC_FGD)] = cv2.GC_PR_FGD; c[:] = 0; cv2.line(c, p(ax, ay), p(bx, by), 1, r * 4); g[c > 0] = cv2.GC_FGD
    cv2.grabCut(a[:, :, ::-1].copy(), g, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
    f = ((g == 1) | (g == 3)).astype(np.uint8); hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV)
    red = ((hsv[:, :, 0] < 9) | (hsv[:, :, 0] > 172)) & (hsv[:, :, 1] > 190) & (hsv[:, :, 2] > 150); f[red] = 0                 # 뒤쪽 차체의 빨강
    f = cv2.morphologyEx(f, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); n, L, st, _ = cv2.connectedComponentsWithStats(f); f = (L == 1 + st[1:, 4].argmax()).astype(np.uint8)
    al = cv2.GaussianBlur(cv2.erode(f, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.8); al = np.clip((al - .25) / .55, 0, 1)
    rgb = cv2.inpaint(a.copy(), (cv2.erode(f, np.ones((7, 7), np.uint8)) == 0).astype(np.uint8) * (cv2.dilate(f, np.ones((9, 9), np.uint8))), 3, cv2.INPAINT_TELEA)
    im = Image.fromarray(np.dstack([rgb, (al * 255).astype(np.uint8)]), "RGBA"); im = im.crop(im.getbbox())
    W, H = im.width + 60, im.height + 40; c = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh = np.zeros((H, W), np.uint8)
    cv2.ellipse(sh, (W // 2, H - 34), (int(im.width * .42), 13), 0, 0, 360, 95, -1); k = Image.new("RGBA", (W, H), (30, 34, 50, 0)); k.putalpha(Image.fromarray(sh).filter(ImageFilter.GaussianBlur(8)))
    c.alpha_composite(k); c.alpha_composite(im, (30, 6)); c.save(T + "iso/fig-walk%d.png" % i, optimize=True); print(i, c.size)
