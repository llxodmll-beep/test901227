"""35쪽 「대기단계」 큰 그림 두 칸(2026-12-29 사용자 요청 「실효성 · 시인성 좋게 업그레이드」).
  python3 r85_standby.py <r58_exscene.mjs 가 sc-deploy:3 을 뽑은 폴더>
  s-dx-wait1-a = 34쪽 클릭 3의 옆길에 선 후착 펌프차 · 물탱크차 / s-dx-wait2-a = 34쪽 자원대기소 길에 줄지어 선 펌프차 · 구급차(조각은 이미 쓰는 것)"""
import os, sys, numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/')
a = Image.open(sys.argv[1] + '/sc-deploy-3.png').convert('RGB'); k = a.width / 1920
def fin(i, n): ImageEnhance.Color(i).enhance(1.08).save(M + 'firstin-s-dx-%s.webp' % n, quality=88, method=6)
x, y, w, h = 1000, 188, 352, 280
fin(a.crop([round(v * k) for v in (x, y, x + w, y + h)]).resize((1056, 840), Image.LANCZOS), 'wait1-a')
b = Image.open(M + 'firstin-g-deploy-nw-h-c9k-u-k.webp').convert('RGB'); X, Y = 1264, 957; Z = 3      # 600 x 310 → 3배
s = b.crop((X, Y, X + 600, Y + 310)).resize((1800, 930), Image.LANCZOS); o = s.copy()
def car(n, cx, by, w, tint):      # cx = 가운데, by = 바퀴 아래
    i = Image.open(M + n).convert('RGBA'); i = i.crop(i.getbbox()); i = i.resize((w, round(i.height * w / i.width)), Image.LANCZOS); v = np.asarray(i).astype(np.float32); v[..., :3] *= np.float32(tint); i = Image.fromarray(v.clip(0, 255).astype(np.uint8), 'RGBA')
    sh = Image.new('L', o.size, 0); d = ImageDraw.Draw(sh); d.polygon([(cx - w * .46, by - w * .10), (cx - w * .2, by + 4), (cx + w * .47, by - w * .27), (cx + w * .2, by - w * .38)], fill=150); o.paste((26, 22, 44), (0, 0), sh.filter(ImageFilter.GaussianBlur(12))); o.paste(i, (round(cx - w / 2), round(by - i.height)), i)
car('firstin-s-amb3-dl-k.webp', 1262, 536, 330, (1, 1, 1)); car('iso/car-pump-k.webp', 830, 802, 440, (.76, .71, .84))
m = Image.new('L', o.size, 0); d = ImageDraw.Draw(m); f = 1800 / 930      # 앞집 지붕 · 나무는 차보다 앞
d.polygon([(v[0] * f, v[1] * f) for v in ((566, 322), (668, 223), (690, 222), (930, 318), (930, 480), (585, 480), (585, 350))], fill=255)
o = Image.composite(s, o, m.filter(ImageFilter.GaussianBlur(1.2))); o.save(sys.argv[1] + '/w2full.png')
fin(o.crop((470, 140, 470 + 990, 140 + 787)).resize((1056, 840), Image.LANCZOS), 'wait2-a')
