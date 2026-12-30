"""10쪽 배경: 새로 그린 대원 부분(gr/1a · gr/2b)을 원래 그림(ps/rest.png)에 맞춰 넣는다 → command-rest-b.webp
python3 rest_people.py  (작업 폴더에서)"""
import cv2, numpy as np
from PIL import Image, ImageFilter
A = cv2.imread('ps/rest.png').astype(np.float32); o = A.copy()
def put(f, b, polys):
    x0, y0, x1, y1 = b; w, h = x1 - x0, y1 - y0; g = cv2.resize(cv2.imread(f), (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
    m = np.zeros((h, w), np.float32)
    for p in polys: cv2.fillPoly(m, [np.array([(x * w / 1000, y * h / 563) for x, y in p], np.int32)], 1)
    m = cv2.GaussianBlur(m, (0, 0), 3.5)[..., None]; o[y0:y1, x0:x1] = o[y0:y1, x0:x1] * (1 - m) + g * m
put('gr/1a/out.png', (1070, 500, 1838, 932), [[(22, 110), (120, 110), (300, 125), (520, 80), (640, 80), (840, 95), (905, 240), (905, 355), (620, 365), (605, 480), (22, 480)]])
put('gr/2b/out.png', (1296, 729, 1920, 1080), [[(78, 172), (152, 172), (160, 225), (225, 235), (225, 300), (200, 510), (50, 510), (50, 240), (78, 225)], [(420, 110), (945, 110), (945, 415), (420, 415)]])
o = Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)[..., ::-1]); o.save('ps/rest2.png'); o.save('med/command-rest-b.webp', quality=91, method=6)
o.crop((1040, 740, 1500, 1080)).resize((1380, 1020), 1).save('out/r3.jpg', quality=92)
