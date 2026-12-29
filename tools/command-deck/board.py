"""회의 장면의 전술상황판 그림(1440×792). 배치는 site.py 의 자리를 그대로 줄여 그린다. 쓰는 법: board.py <나올 파일> [글꼴]"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
F_ = sys.argv[2]; f = lambda s: ImageFont.truetype(F_, s); W = Image.new('RGB', (1440, 792), 'white'); D = ImageDraw.Draw(W); K = '#1B1D1F'
D.rectangle((0, 0, 1440, 78), fill='#2A2E33'); D.text((28, 14), '전술상황판', font=f(44), fill='white'); D.text((1412, 22), '완진 전 단위지휘관 회의', font=f(34), fill='white', anchor='ra')
P = lambda x, y: (430 + (x - 20) * 7.2, 430 - (y - 7) * 7.2); R = lambda a, b, c, d, **k: D.rectangle((*P(a, d), *P(c, b)), **k)
R(-36, -17, 76, -3, fill='#D5D8DB'); R(-36, 24, 76, 34, fill='#D5D8DB'); R(0, 0, 40, 24, fill='#C9DAEF', outline=K, width=4); R(17.5, 0, 37, 12, fill='#F3C9A8', outline='#B5460F', width=4); D.text(P(27, 6), '붕괴 구역', font=f(26), fill='#8E3207', anchor='mm')
for n, x, y in (('A', 20, -6.6), ('B', -5, 12), ('C', 20, 29), ('D', 45, 12)): a, b = P(x, y); D.ellipse((a - 24, b - 24, a + 24, b + 24), fill='#1F4E9C' if n != 'D' else '#7B8087'); D.text((a, b), n, font=f(32), fill='white', anchor='mm')
for n, x, y in (('고가', 58, -11.5), ('소형', -11, -12.5), ('굴절', -20, 29.2), ('무인방수', 61, 30)): a, b = P(x, y); w = 24 + 14 * len(n); D.rounded_rectangle((a - w, b - 20, a + w, b + 20), 6, fill='#D8591C'); D.text((a, b), n, font=f(25), fill='white', anchor='mm')
x0 = 880; D.text((x0, 104), '방면별 확인', font=f(34), fill=K); H = ('방면', '검색', '잔불', '배연'); C = (x0, x0 + 150, x0 + 290, x0 + 430, 1412)
for i in range(6): D.line((x0, 160 + i * 74, 1412, 160 + i * 74), fill='#8A9097', width=3 if i in (0, 5) else 2)
for i, h in enumerate(H): D.text(((C[i] + C[i + 1]) / 2, 197), h, font=f(30), fill='#444A50', anchor='mm')
for r, n in enumerate('ABCD'):
    y = 271 + r * 74; D.text(((C[0] + C[1]) / 2, y), n + '방면', font=f(30), fill=K, anchor='mm')
    for c in (1, 2, 3): D.text(((C[c] + C[c + 1]) / 2, y), '완료', font=f(30), fill='#1F4E9C', anchor='mm')
D.text((x0, 566), '붕괴 구역 : 드론 · 열화상 확인', font=f(29), fill=K); D.text((x0, 616), '추가붕괴 감시요원 배치 유지', font=f(29), fill=K); D.text((x0, 666), '특이사항 없음', font=f(34), fill='#B5460F'); W.save(sys.argv[1])
