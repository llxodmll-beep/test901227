"""13쪽 「별표 다섯」 칸 그림(2026-12-30 사용자 요청 「선착대장 해설집 그림체로」).  python3 star_pics.py <받은 그림 폴더> <나올 폴더>
값 = 왼쪽 · 위 · 너비(그림 크기에 대한 비율). 칸 비율 333:404"""
import sys
from PIL import Image
CUT = dict(report=(.20, .16, .74), rescue=(.06, .06, .90), water=(.0, .0, 1), org=(.0, .0, 1), rit=(.02, .0, .97))
if __name__ == '__main__':
    for k, (x, y, w) in CUT.items():
        a = Image.open('%s/%s/out.png' % (sys.argv[1], k)).convert('RGB'); W, H = a.size; cw = w * W; ch = cw * 404 / 333
        if y * H + ch > H: ch = H - y * H; cw = ch * 333 / 404
        l = x * W + (w * W - cw) / 2; a.crop((round(l), round(y * H), round(l + cw), round(y * H + ch))).resize((832, 1010), 1).save('%s/command-s5-%s-a.webp' % (sys.argv[2], k), quality=84, method=5)
