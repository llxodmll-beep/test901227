"""34쪽부터의 중요 탱크를 도착 장면(23쪽)과 같은 물탱크차로 맞춘다(2026-12-28 사용자 요청 「미니어처들도 아쉬운 부분을 정확히 캐치해서 다 보완」).
전에는 23쪽 = 네모난 차체, 34쪽부터 = 둥근 탱크라 같은 차가 딴 차로 바뀌었다. 소화전 수관 · 돋보기도 금속 결합구가 있는 새 판으로.
  python3 r56_tank.py <시험 그림> → s-keytank3.png · g-deploy(2)-nw-h-c9k.jpg · s-sup6-h.webp · s-lens-tank2.webp"""
import sys, cv2, numpy as np
from PIL import Image, ImageFilter
import r47_supply as R
M = R.M; SC, LX, BY = .74, 1234, 728      # 바탕(2500×1410) px: 차의 배율 · 왼쪽 끝 · 바퀴 바닥
src = Image.open(M + 's-tank-e-dl.png').convert('RGBA')


def truck(im, x0, y0, z):      # im 의 왼쪽 위 = 바탕 (x0, y0), 배율 z
    k = SC * z; t = src.convert('RGBa').resize((round(src.width * k), round(src.height * k)), Image.LANCZOS).convert('RGBA')
    if z > 1.5:      # 크게 볼 때: 겉은 살리고 가장자리 톱니만 고르게
        al = t.getchannel('A').filter(ImageFilter.GaussianBlur(z * .8)).point(lambda v: max(0, min(255, round((v - 100) * 2.1)))); t = t.convert('RGB').filter(ImageFilter.UnsharpMask(2.2, 70, 2)); t.putalpha(al)
    im.alpha_composite(t, (round((LX - x0) * z - 161 * k), round((BY - y0) * z - 412 * k)))


K = (1190, 500, 1530, 760); a = Image.new('RGBA', ((K[2] - K[0]) * 2, (K[3] - K[1]) * 2)); truck(a, K[0], K[1], 2); a.save(M + 's-keytank3.png', optimize=True)
old = Image.open(M + 's-keytank.png').getchannel('A').point(lambda v: 255 if v > 3 else 0).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(2.5)); en = Image.open(M + 'g-entry-nw-h-c9h.jpg').convert('RGB'); P = {}
for n in ('deploy', 'deploy2'):
    d = Image.open(M + 'g-%s-nw-h-c9h.jpg' % n).convert('RGB'); d.paste(en.crop((1190, 540, 1510, 780)), (1190, 540), old); P[n + '0'] = d.copy()
    d = d.convert('RGBA'); truck(d, 0, 0, 1); d = d.convert('RGB'); d.save(M + 'g-%s-nw-h-c9k.jpg' % n, quality=93); P[n] = d
pl = lambda X, Y: ((X * .67 - 194.3) / .83888, (Y * .67 + 137.4) / .83888)
R.BOX = (2060, 420, 2300, 680); R.W, R.H = 240, 260; H = [(2246, 455), (2231, 461), (2224, 492), (2238, 548), (2228, 592), (2196, 616), (2158, 620), (2120, 612)]; none = np.zeros((R.H * R.Z, R.W * R.Z), np.float32)
R.NF = 16; R.build('h', H, None, none, tank=False, collar=True)
# 돋보기
z, (x0, y0, x1, y1) = 3, (1330, 492, 1610, 746); b = P['deploy20'].crop((x0, y0, x1, y1)).resize(((x1 - x0) * z, (y1 - y0) * z), Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 90, 2)).convert('RGBA'); R.OUTK = z * .67 / .83888; R.NM = 's-x-%s.webp'      # 이 중간 파일은 쓰지 않는다
fr = []; F = R.build('lens', H, None, none, tank=False, collar=True); ox, oy = pl(2060, 420)
for h in F: c = b.copy(); L = Image.new('RGBA', c.size); L.paste(h, (round((ox - x0) * z), round((oy - y0) * z))); c.alpha_composite(L); truck(c, x0, y0, z); fr.append(c.convert('RGB'))
fr[0].save(M + 's-lens-tank2.webp', save_all=True, append_images=fr[1:], duration=60, loop=0, quality=80, method=4)
t = Image.new('RGB', (1900, 1400)); t.paste(P['deploy2'].crop((1050, 440, 1650, 820)).resize((1200, 760)), (0, 0)); t.paste(fr[4], (0, 770)); t.paste(P['deploy0'].crop((1150, 480, 1550, 780)).resize((680, 510)), (1210, 0)); t.save(sys.argv[1], quality=92)
