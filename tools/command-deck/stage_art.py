# -*- coding: utf-8 -*-
"""3부 단계 표지의 그림(2027-01-02 사용자 승인): 새로 그린 장면(cvx/<이름>/out.png)의 차 앞문에 로고를 넣고 카드 크기로 자른다. → med/command-s-st-<이름>-a.webp"""
import os, sys, numpy as np
from PIL import Image
os.chdir('/tmp/claude-0/s/181949613437/scratchpad/'); M = '/home/user/wt-fix/taestep/media/'
import cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from logo_door import door
# 규칙: 운전석 쪽 앞문 한 자리, 로고 자리의 노란 칸은 뗀다, 하얀 띠는 그대로. 640×360 좌표: (떼는 칸, 손잡이, 로고 가운데, 높이, 가로 눌림, 기울기)
L = {'safe': [((41, 182.5, 189, 65, 182.5, 188.6), (59.3, 185.3, 64.6, 190.6), (52, 187.5), 9, .95, 0)],
     'water': [((156.3, 142, 158.5, 198.6, 138.5, 158.5), (187, 148, 197.5, 156.8), (172, 150.5), 14, .9, -.08), ((489.5, 150, 156.5, 512.5, 147.3, 155.6), (506.3, 147.3, 512.6, 152.7), (498.5, 154), 8, .9, -.04)],
     'more': [((270, 178, 186.8, 295, 174, 183.3), (290.3, 180, 296.3, 187.3), (280.5, 181.5), 11, .85, -.12), ((473.2, 167.3, 173, 484.8, 165.5, 171.8), (482.3, 168, 486, 172.6), (478, 169.8), 7, .85, -.12)],
     'done': [((54, 159.6, 167.8, 81.3, 158, 165), (75, 158.3, 81.2, 164.2), (66, 164), 11, .95, -.05), (None, None, (572.5, 183), 9, .9, -.08)],
     'risk': [((358.6, 220.4, 226.6, 376, 220.4, 226.4), (371.3, 219.3, 376.2, 223.6), (365.5, 224.5), 8.5, .9, 0), (None, None, (29.3, 219.5), 4.6, .8, .05)],
     'side': [(None, None, (414, 209), 25, 1, 0)], 'bg3': [((555, 195.6, 199.5, 562.5, 195.6, 199.3), None, (558.8, 197.2), 4.6, .9, 0)], 'bg5': [((406.3, 146.6, 150, 412, 146.4, 149.6), None, (409, 147.8), 4.4, .9, 0)], 'bg6': [((433.8, 151, 155.3, 439.2, 150.4, 154.4), None, (436.4, 152.8), 4.2, .85, -.05), ((410.2, 153.6, 158.6, 415.8, 153.4, 158.3), None, (412.6, 156), 4.4, .85, 0)]}
BOX = {'risk': (0, 34, 640), 'safe': (38, 78, 560), 'water': (0, 62, 640), 'more': (0, 38, 494), 'done': (48, 58, 540), 'car2': (0, 50, 640)}      # 자를 왼쪽 · 위 · 너비(640 기준), 높이는 카드 비율 520:212
def logo(k):
    a = cv2.imread('cvx/%s/out.png' % k); s = a.shape[1] / 640; r = lambda q: tuple(int(round(v * s)) for v in q)
    for w, kp, c, h, q, m in L.get(k, []): h *= s; a = door(a, r(w) if w else None, r(kp) if kp else None, (c[0] * s, c[1] * s), (h * q, h * q * m), (0, h))
    return Image.fromarray(a[..., ::-1]), s
if __name__ == '__main__':
    for k in sys.argv[1:] or list(BOX) + list(L)[-4:]:
        a, s = logo(k)
        if k in ('water', 'more'):      # 4단계의 네모난 칸(352:300): 차가 온전히 보이게
            a_, _ = logo(k); w = 420; h = w * 300 / 352; x, y = (8, 1) if k == 'water' else (0, 2); a_.crop((round(x * s), round(y * s), round((x + w) * s), round((y + h) * s))).resize((704, 600), Image.LANCZOS).save('med/command-s-st-%s4-a.webp' % k, quality=90, method=6)
        if k in BOX: x, y, w = BOX[k]; h = w * 212 / 520; a = a.crop((round(x * s), round(y * s), round((x + w) * s), round((y + h) * s))).resize((1040, 424), Image.LANCZOS); a.save('med/command-s-st-%s-a.webp' % k.replace('car2', 'car'), quality=90, method=6)
        elif k == 'side':
            b = np.float32(a); g = b[..., 1] - np.maximum(b[..., 0], b[..., 2]); al = np.clip(1 - (g - 24) / 110, 0, 1); b[..., 1] = np.minimum(b[..., 1], np.maximum(b[..., 0], b[..., 2]) + 6); c = Image.fromarray(np.uint8(np.dstack([b, al * 255]))); c = c.crop(Image.fromarray(np.uint8((al > .5) * 255)).getbbox()); print('옆모습', c.size); c.resize((600, round(600 * c.height / c.width)), Image.LANCZOS).save('med/command-s-side-cmd-a.webp', quality=92, method=6)
        else: a.resize((1920, 1080), Image.LANCZOS).save('cvx/%s.png' % k)
