#!/usr/bin/env python3
"""계양 훈련 드론 영상에서 뽑은 정지 화면(k초.png)을 자막 · 표식이 없는 자리만 잘라 V3 사진으로. 쓰기: photos.py <정지화면 폴더>"""
import sys
from PIL import Image, ImageEnhance
F = sys.argv[1]; O = 'taestep/media/'
def cut(t, box, size, name):
    im = Image.open(f'{F}/k{t}.png').convert('RGB').crop(box).resize(size, Image.LANCZOS)
    im.save(O + name, quality=88)
W, H = 960, 750                                             # 320×250 의 3배
def b(cx, cy, w): h = w * H / W; return tuple(round(v) for v in (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2))
cut('3.5', b(500, 600, 400), (W, H), 'fsm3-hap-1.jpg')      # 신고하는 사람
cut('8.6', b(800, 520, 800), (W, H), 'fsm3-hap-2.jpg')      # 자위소방대 초기 진압
cut('46.8', b(1080, 520, 860), (W, H), 'fsm3-hap-3.jpg')    # 응급의료소
cut('14.5', b(1000, 420, 760), (W, H), 'fsm3-hap-4.jpg')    # 소방차 배치
cut('54.6', b(1040, 600, 820), (W, H), 'fsm3-hap-5.jpg')    # 집합 · 강평
cut('54.6', (520, 175, 1720, 925), (1600, 1000), 'fsm3-gang.jpg')
