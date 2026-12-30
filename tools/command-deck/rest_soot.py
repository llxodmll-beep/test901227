"""합격 조건 장 배경: 쉬는 대원 · 구조대원에게 그을음을 군데군데(2026-12-30 사용자 요청 「자연스럽게」), 지휘대장 뒤 공기호흡기 밸브 · 호스 복원 → command-rest-d.webp
ps/rest2.png(깨끗한 판) 위에 크게 잘라 다시 그린 네 조각(gr/nL1 · nR1 · nS1 · nG1)을 자리에 맞춰 넣는다. 옷 바탕색은 그대로, 묻은 곳만 검게. 작업 폴더에서 실행"""
import cv2, numpy as np
from PIL import Image
A = cv2.imread('ps/rest2.png').astype(np.float32); O = A.copy(); UP = .45      # 작은 화면에서도 보이게 그을음만 조금 더
gr = lambda i: cv2.GaussianBlur(cv2.cvtColor(i.astype(np.uint8), cv2.COLOR_BGR2GRAY), (0, 0), 1.2)
def put(n, b, polys, up=UP):
    x0, y0, x1, y1 = b; w, h = x1 - x0, y1 - y0; s = w / 915; g = cv2.resize(cv2.imread('gr/%s/out.png' % n), (w, h), interpolation=cv2.INTER_AREA); c = A[y0:y1, x0:x1]
    m = np.zeros((h, w), np.float32)
    for p in polys: cv2.fillPoly(m, [np.int32(np.array(p) * s)], 1)
    f = cv2.GaussianBlur(cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM).calc(gr(c), gr(g), None), (0, 0), 6); Y, X = np.mgrid[0:h, 0:w].astype(np.float32); print(n, '어긋남', round(float(np.abs(f[m > 0]).max()), 1))
    g = cv2.remap(g, X + f[..., 0], Y + f[..., 1], cv2.INTER_CUBIC).astype(np.float32)
    H = cv2.cvtColor(c.astype(np.uint8), cv2.COLOR_BGR2HSV); cloth = ((H[..., 0] > 8) & (H[..., 0] < 24) & (H[..., 1] > 70) & (H[..., 2] > 90)).astype(np.float32)      # 황갈색 천
    d = cv2.GaussianBlur(c.mean(2) - g.mean(2), (0, 0), 2.2); soot = np.clip((d - 6) / 20, 0, 1) * cv2.GaussianBlur(cloth, (0, 0), 1.5); g = g * (1 - up * soot * .5)[..., None]
    k = cv2.GaussianBlur(m, (0, 0), 3)[..., None]; O[y0:y1, x0:x1] = O[y0:y1, x0:x1] * (1 - k) + g * k
put('nG1', (1200, 745, 1584, 961), [[(40, 60), (780, 30), (780, 255), (40, 255)], [(320, 225), (545, 225), (545, 500), (320, 500)]], 0)
put('nL1', (1070, 575, 1454, 791), [[(70, 45), (325, 45), (330, 240), (400, 420), (400, 478), (250, 498), (170, 480), (70, 340)], [(440, 70), (660, 70), (700, 250), (780, 440), (770, 475), (500, 488), (440, 300)]])
put('nR1', (1430, 562, 1814, 778), [[(75, 20), (300, 20), (405, 140), (405, 270), (350, 370), (290, 515), (180, 515), (120, 300)], [(440, 45), (650, 45), (765, 260), (765, 495), (455, 505), (440, 300)]])
put('nS1', (1536, 785, 1920, 1001), [[(55, 30), (360, 30), (420, 300), (600, 300), (520, 30), (800, 100), (825, 340), (800, 450), (610, 485), (300, 485), (70, 455)]])
o = np.clip(O, 0, 255).astype(np.uint8); cv2.imwrite('ps/rest4.png', o); Image.fromarray(o[..., ::-1]).save('med/command-rest-d.webp', quality=92, method=6)
