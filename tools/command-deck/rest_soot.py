"""합격 조건 장 배경: 쉬는 대원 네 명의 방화복에 옅은 그을음(2026-12-30 사용자 요청, 「자연스럽게」) → command-rest-c.webp
rest_people.py 결과(ps/rest2.png) 위에, 그을린 판(gr/sb · gr/sa)을 대원 자리에만 M 만큼 섞는다. 작업 폴더에서 실행"""
import cv2, numpy as np
from PIL import Image
M = .96; x0, y0, x1, y1 = 1070, 500, 1838, 932; w, h = x1 - x0, y1 - y0
A = cv2.imread('ps/rest2.png'); b = A[y0:y1, x0:x1].copy()
m = np.zeros((h, w), np.float32); s = w / 1664
for p in ([(60, 200), (300, 200), (300, 370), (372, 470), (372, 600), (180, 625), (60, 480)], [(395, 225), (620, 225), (680, 420), (715, 600), (440, 610), (395, 480)], [(845, 150), (1060, 150), (1150, 270), (1150, 390), (1100, 480), (1050, 610), (940, 610), (880, 400)], [(1180, 175), (1440, 175), (1480, 600), (1180, 600)]):
    cv2.fillPoly(m, [np.int32(np.array(p) * s)], 1)
gr = lambda i: cv2.GaussianBlur(cv2.cvtColor(i, cv2.COLOR_BGR2GRAY), (0, 0), 1.2)
Y, X = np.mgrid[0:h, 0:w].astype(np.float32); G = 0
for n, q in (('sb', .6), ('sa', .4)):      # sb = 고르게 밴 그을음, sa = 군데군데 얼룩
    g = cv2.resize(cv2.imread('gr/%s/out.png' % n), (w, h), interpolation=cv2.INTER_AREA); f = cv2.GaussianBlur(cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM).calc(gr(b), gr(g), None), (0, 0), 5); print(n, '어긋남', round(float(np.abs(f[m > 0]).max()), 1))
    G = G + q * cv2.remap(g, X + f[..., 0], Y + f[..., 1], cv2.INTER_CUBIC).astype(np.float32)      # 겹쳐도 번지지 않게 자리 맞춤
g = G
hs = cv2.cvtColor(b, cv2.COLOR_BGR2HSV); band = ((hs[..., 0] > 26) & (hs[..., 0] < 45) & (hs[..., 1] > 110) & (hs[..., 2] > 130)).astype(np.float32); band = cv2.GaussianBlur(cv2.dilate(band, np.ones((3, 3))), (0, 0), 1.2)
k = (cv2.GaussianBlur(m, (0, 0), 4) * M * (1 - .6 * band))[..., None]      # 형광 띠는 또렷하게
A[y0:y1, x0:x1] = np.clip(b * (1 - k) + g * k, 0, 255); cv2.imwrite('ps/rest3.png', A)
Image.fromarray(A[..., ::-1]).save('med/command-rest-c.webp', quality=91, method=6)
cv2.imwrite('out/soot.jpg', cv2.resize(np.vstack([b[80:290], A[y0 + 80:y0 + 290, x0:x1]]), None, fx=2.1, fy=2.1, interpolation=cv2.INTER_CUBIC), [1, 93])
