"""메인 화면 열화상 렌즈의 그림(taestep/ts/art/hub-th<1~3>-<판>.webp) — python3 heat.py [판]
배경 + 인물을 겹쳐 R = 열(살갗 · 불 · 불빛 = 뜨거움), G = 윤곽선으로 담는다. 실제 온도를 잰 것이 아니라 연출이다.
배경 · 인물 그림을 바꾸면 다시 만든다. F = jarvis.js 의 F 와 같은 숫자[너비, 높이, 배경 속 x, y]"""
import sys, os, cv2, numpy as np
from PIL import Image
A = os.path.join(os.path.dirname(__file__), '../../taestep/ts/art/'); V = sys.argv[1] if len(sys.argv) > 1 else 'a'
F = {1: (354, 828, 1124, 196), 2: (500, 924, 1020, 100), 3: (410, 571, 1075, 166)}
BOX = {2: [(1200, 170, 1360, 330), (1150, 270, 1240, 390), (1430, 740, 1510, 870), (500, 480, 620, 640)]}   # 옷 빛깔이 살갗과 비슷한 장면은 살갗 자리를 정해 준다
SPOT = {1: [(884, 660, 60, .5), (980, 690, 90, .25), (570, 780, 50, .35)], 2: [(860, 620, 110, .45), (590, 720, 60, .4), (560, 500, 90, .3)], 3: [(1010, 700, 70, .4), (1440, 800, 60, .3)]}  # 엔진 · 전동기 · 노트북
for f, (w, h, x, y) in F.items():
    b = Image.open(f'{A}hub-bg{f}.jpg').convert('RGB'); g = Image.open(f'{A}hub-f{f}.webp').convert('RGBA'); b.paste(g, (x, y), g)
    al = np.zeros((1024, 1536), np.float32); ga = np.asarray(g)[:, :, 3].astype(np.float32) / 255; hh = min(h, 1024 - y); ww = min(w, 1536 - x); al[y:y + hh, x:x + ww] = ga[:hh, :ww]
    im = cv2.bilateralFilter(np.asarray(b)[:, :, ::-1].copy(), 7, 40, 7); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(np.float32); H, S, L = hsv[..., 0], hsv[..., 1], hsv[..., 2] / 255
    gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    skin = ((H < 19) | (H > 174)) & (S > 48) & (S < 172) & (L > .26)
    if f in BOX:
        m = np.zeros_like(skin)
        for a, c, d, e in BOX[f]: m[c:e, a:d] = 1
        skin &= m > 0
    skin = cv2.morphologyEx(skin.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3))); skin = cv2.morphologyEx(skin, cv2.MORPH_CLOSE, np.ones((7, 7))); skin = cv2.GaussianBlur(skin.astype(np.float32), (0, 0), 3.4)
    warm = ((H < 24) | (H > 172)) & (S > 150) & (L > .5); fire = cv2.GaussianBlur((warm & (al < .4)).astype(np.float32), (0, 0), 3) * L ** .6
    soft = cv2.GaussianBlur(gray, (0, 0), 1.6); body = cv2.GaussianBlur(al, (0, 0), 26)   # 몸 가운데가 더 따뜻하다
    heat = .05 + soft ** .8 * .34                                      # 주변: 밝기의 흔적만
    heat = heat * (1 - al) + al * (.20 + body * .16 + soft * .24)                    # 옷을 입은 몸: 가운데 온도
    heat = np.maximum(heat, fire * 1.05)
    heat = heat * (1 - skin) + skin * (.56 + soft * .52)               # 살갗: 가장 따뜻함
    yy, xx = np.mgrid[0:1024, 0:1536]
    for a, c, r, k in SPOT[f]: heat += k * np.exp(-((xx - a) ** 2 + (yy - c) ** 2) / (2 * (r * .5) ** 2)) * (1 - al) * (.35 + gray)
    e = np.zeros_like(gray)
    for s in (.8, 1.3):
        q = cv2.GaussianBlur(gray, (0, 0), s); e = np.maximum(e, np.hypot(cv2.Sobel(q, cv2.CV_32F, 1, 0), cv2.Sobel(q, cv2.CV_32F, 0, 1)) * s)
    ea = cv2.GaussianBlur(al, (0, 0), 1.4); e = np.clip(e * 1.5 - .12, 0, .8) * (.30 + .55 * (1 - al)) * (1 - skin * .7) + np.clip(np.hypot(cv2.Sobel(ea, cv2.CV_32F, 1, 0), cv2.Sobel(ea, cv2.CV_32F, 0, 1)) * .45, 0, 1)
    edge = np.minimum(1, np.minimum(xx / 1536 * 0 + 1, 1))
    o = np.dstack([np.clip(heat, 0, 1), np.clip(e, 0, 1) * edge, al]); o = cv2.resize((o * 255).astype(np.uint8), (1536, 1024), interpolation=cv2.INTER_AREA)
    p = f'{A}hub-th{f}-{V}.webp'; Image.fromarray(o).save(p, quality=80, method=6); print(p, os.path.getsize(p) // 1024, 'KB')
