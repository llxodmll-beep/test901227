# 3차 보완: 펌프차 · 물탱크차 조각을 원래 그림(media/firstin-g-enroute.jpg)에서 비율 그대로 다시 오린다 — 예전 -b 조각은 도로 기울기에 맞추느라 눌려 넓적했고 지붕에 뚫린 자리가 있었다
#   python3 tools/firstin-deck/cut/r3_cars.py → firstin-s-pump-c.png · firstin-s-tank-c.png · (저녁 · 여백 150px) …-dl.png
import cv2, numpy as np, sys
sys.argv = ['x', '/tmp/claude-0/s/007334237680/scratchpad/w8/o']; exec(open('tools/firstin-deck/cut/dusk.py', encoding='utf-8').read().split("if __name__")[0])
a = cv2.imread('taestep/media/firstin-g-enroute.jpg'); print(a.shape); hs = cv2.cvtColor(a, cv2.COLOR_BGR2HSV)
def car(box, hull, out):
    x0, y0, x1, y1 = box; c = a[y0:y1, x0:x1]; g = np.full(c.shape[:2], cv2.GC_BGD, np.uint8); P = np.int32([(x - x0, y - y0) for x, y in hull]); cv2.fillPoly(g, [P], cv2.GC_PR_FGD)
    h = hs[y0:y1, x0:x1]; body = ((h[..., 0] < 32) | (h[..., 0] > 172)) & (h[..., 1] > 130) & (h[..., 2] > 70); g[body & (g == cv2.GC_PR_FGD)] = 1
    cv2.grabCut(c, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK); q = ((g == 1) | (g == 3)).astype(np.uint8)
    q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))); cs, _ = cv2.findContours(q, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); q[:] = 0; cv2.drawContours(q, [max(cs, key=cv2.contourArea)], -1, 1, -1)   # 바깥 테두리 안은 모두 채운다
    old = cv2.imread(M + 's-%s.png' % out[:-2], -1); r = cv2.matchTemplate(c, old[..., :3], cv2.TM_CCORR_NORMED, mask=(old[..., 3] > 250).astype(np.uint8) * 255); _, v, _, (mx, my) = cv2.minMaxLoc(r); print(out, '맞춤', round(v, 3), mx, my)
    t = (old[..., 3] > 235).astype(np.uint8); t[:int(old.shape[0] * .45), int(old.shape[1] * .13):] = 0; q[my:my + t.shape[0], mx:mx + t.shape[1]] |= t; q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((5, 5)))      # 바퀴는 예전 조각의 테두리를 함께 쓴다
    h_ = hs[y0:y1, x0:x1]; q[(h_[..., 0] > 19) & (h_[..., 0] < 75) & (h_[..., 1] > 60) & (np.arange(q.shape[0])[:, None] < q.shape[0] * .3)] = 0
    al = cv2.GaussianBlur(cv2.erode(q, np.ones((3, 3))).astype(np.float32), (0, 0), .9); ys, xs = np.where(al > .02); y, Y, x, X = ys.min() - 8, ys.max() + 26, xs.min() - 14, xs.max() + 14
    c = cv2.copyMakeBorder(c, 40, 40, 40, 40, cv2.BORDER_REPLICATE)[y + 40:Y + 40, x + 40:X + 40]; al = cv2.copyMakeBorder(al, 40, 40, 40, 40, cv2.BORDER_CONSTANT)[y + 40:Y + 40, x + 40:X + 40]
    sh = cv2.GaussianBlur(np.float32(cv2.warpAffine(al, np.float32([[1, 0, -5], [0, 1, 13]]), al.shape[::-1])), (0, 0), 8) * .42; top = np.clip((np.arange(al.shape[0]) / al.shape[0] - .45) * 4, 0, 1)[:, None]; sh = sh * top   # 바퀴 밑 그림자
    A = al + sh * (1 - al); rgb = c.astype(np.float32) * (al / np.maximum(A, .003))[..., None]; o = np.dstack([rgb, A * 255]).clip(0, 255).astype(np.uint8); cv2.imwrite(M + 's-%s.png' % out, o)
    hh = cv2.cvtColor(o[..., :3], cv2.COLOR_BGR2HSV); m = soft(((hh[..., 0] < 4) | (hh[..., 0] > 173)) & (hh[..., 1] > 120) & (hh[..., 2] > 235), 1.2); f = o[..., :3].astype(np.float32); d = grade(o[..., :3], 1.12) * 255
    cv2.imwrite(M + 's-%s-dl.png' % out, cv2.copyMakeBorder(np.dstack([(d * (1 - m) + f * m).clip(0, 255).astype(np.uint8), o[..., 3]]), 150, 150, 150, 150, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))); print(out, o.shape)
k = 1920 / 955.
S_ = lambda L: [(x * k, y * k) for x, y in L]
car((1010, 610, 1440, 960), S_([(512, 372), (536, 358), (570, 345), (575, 330), (630, 320), (655, 318), (696, 330), (700, 340), (706, 402), (700, 415), (686, 420), (684, 436), (668, 440), (640, 438), (604, 454), (600, 468), (584, 472), (570, 464), (512, 452)]), 'pump-c')
car((1490, 440, 1890, 730), S_([(748, 276), (775, 262), (806, 262), (835, 238), (905, 225), (922, 228), (933, 262), (933, 290), (918, 300), (914, 318), (896, 322), (880, 330), (832, 338), (830, 352), (812, 356), (798, 350), (750, 336)]), 'tank-c')
