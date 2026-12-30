"""13쪽 「별표 다섯」 칸 그림(2026-12-30 사용자 요청 「선착대장 해설집 그림체로」).  python3 star_pics.py <받은 그림 폴더> <나올 폴더>
값 = 왼쪽 · 위 · 너비(그림 크기에 대한 비율). 칸 비율 333:404"""
import sys
from PIL import Image
CUT = dict(report=(.20, .16, .74), rescue=(.06, .06, .90), water=(.0, .0, 1), org=(.0, .0, 1), rit=(.02, .0, .97))
SIX = dict(go=(0, 0), attack=(.5, .6), escape=(.5, .3), defense=(.5, .3), radio=(.3, .2), finish=(.4, .5))      # 14쪽 여섯 국면: 273:212 로 자를 때 남는 쪽을 어디에서 뺄지(왼쪽 · 위 비율)
if __name__ == '__main__':
    for k, (x, y, w) in CUT.items():
        a = Image.open('%s/%s/out.png' % (sys.argv[1], k)).convert('RGB'); W, H = a.size; cw = w * W; ch = cw * 404 / 333
        if y * H + ch > H: ch = H - y * H; cw = ch * 333 / 404
        l = x * W + (w * W - cw) / 2; a.crop((round(l), round(y * H), round(l + cw), round(y * H + ch))).resize((832, 1010), 1).save('%s/command-s5-%s-a.webp' % (sys.argv[2], k), quality=84, method=5)
    import os
    for k, (px, py) in SIX.items():
        f = '%s/%s/out.png' % (sys.argv[1], k)
        if not os.path.exists(f): print('없음', k); continue
        a = Image.open(f).convert('RGB'); W, H = a.size; cw, ch = (W, W * 212 / 273) if W * 212 / 273 <= H else (H * 273 / 212, H); l, u = (W - cw) * px, (H - ch) * py
        a.crop((round(l), round(u), round(l + cw), round(u + ch))).resize((819, 636), 1).save('%s/command-s6-%s-a.webp' % (sys.argv[2], k), quality=85, method=5)
