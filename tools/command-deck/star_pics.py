"""13쪽 「별표 다섯」 칸 그림(2026-12-30 사용자 요청 「선착대장 해설집 그림체로」).  python3 star_pics.py <받은 그림 폴더> <나올 폴더>
값 = 왼쪽 · 위 · 너비(그림 크기에 대한 비율). 칸 비율 333:404"""
import sys
from PIL import Image
CUT = dict(report=(.20, .16, .74), rescue=(.06, .06, .90), water=(.0, .0, 1), org=(.0, .0, 1), rit=(.02, .0, .97))
SIX = dict(go=(0, 0), attack=(.5, .6), escape=(.5, .3), defense=(.5, .3), radio=(.3, .2), finish=(.4, .5))      # 14쪽 여섯 국면: 273:212 로 자를 때 남는 쪽을 어디에서 뺄지(왼쪽 · 위 비율)
if __name__ == '__main__':
    for k, (x, y, w) in CUT.items():
        a = Image.open('%s/r_%s/out.png' % (sys.argv[1], k)).convert('RGB'); W, H = a.size; cw = w * W; ch = cw * 404 / 333
        if y * H + ch > H: ch = H - y * H; cw = ch * 333 / 404
        l = x * W + (w * W - cw) / 2; a.crop((round(l), round(y * H), round(l + cw), round(y * H + ch))).resize((832, 1010), 1).save('%s/command-s5-%s-b.webp' % (sys.argv[2], k), quality=84, method=5)
    # 14쪽: 빛을 국면마다 다르게 다시 칠한 판(r_<이름>, 2026-12-30 「색상이 편향되지 않았어?」). DUSK = 한낮처럼 밝은 두 장을 해 질 녘으로(빨강 · 초록 · 파랑 곱)
    DUSK = dict(escape=(.80, .82, .90), radio=(.76, .80, .90))
    for k, (px, py) in SIX.items():
        a = Image.open('%s/r_%s/out.png' % (sys.argv[1], k)).convert('RGB'); W, H = a.size; cw, ch = (W, W * 212 / 273) if W * 212 / 273 <= H else (H * 273 / 212, H); l, u = (W - cw) * px, (H - ch) * py
        if k in DUSK: a = Image.merge('RGB', [c.point(lambda v, m=m: round(255 * (v / 255) ** 1.12 * (m + (1 - m) * (v / 255) ** 3))) for c, m in zip(a.split(), DUSK[k])])
        a.crop((round(l), round(u), round(l + cw), round(u + ch))).resize((819, 636), 1).save('%s/command-s6-%s-b.webp' % (sys.argv[2], k), quality=85, method=5)
