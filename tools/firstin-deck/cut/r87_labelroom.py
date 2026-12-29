"""이름표가 그림 위에 얹히는 마감(fine.py)으로 바뀐 뒤 가려지거나 잘린 작은 그림 네 가지를 다시 오림(2026-12-30 밤).
SHOT = r58_exscene.mjs 로 뽑은 폴더(sc-sizeup 클릭 3). 결과(모두 새 이름, 옛 그림은 그대로):
  dx-pin-ic   25쪽 「지휘소 위치」 — 깃발 핀 위가 잘리던 것
  dx-face-ib · -tb   37쪽 「위치」 — A 표시가 이름표에 덮이던 것
  dx-dusk-lb   22쪽 「시간대」 — 차 창틀과 빈 하늘만 보이던 것
  dx-crew-sb   33쪽 「대원안전은 언제나 맨 앞」 — 아래에 잘린 파란 헬멧 조각"""
import os
from PIL import Image, ImageEnhance, ImageFilter
M = 'taestep/media/firstin-s-dx-'
rd = lambda n: Image.open(M + n + '.webp').convert('RGB')
sv = lambda a, n: a.save(M + n + '.webp', quality=86, method=6)
a = Image.open(os.environ['SHOT'] + '/sc-sizeup-3.png').convert('RGB'); k = a.width / 1920
x, y, w = 232, 515, 560
sv(ImageEnhance.Color(a.crop([round(v * k) for v in (x, y, x + w, y + w / 1.95)]).resize((1100, 564), Image.LANCZOS)).enhance(1.08), 'pin-ic')
a = rd('sideA-ia')
h = 474; w = round(h * 1.95); sv(a.crop((120, 90, 120 + w, 564)).resize((1100, 564), Image.LANCZOS), 'face-ib')
h = 434; w = round(h * 2.3); sv(a.crop((70, 130, 70 + w, 564)).resize((598, 260), Image.LANCZOS), 'face-tb')
a = rd('dusk-la'); b = a.crop((52, 200, 520, 559)); W, H = 520, 738; hh = round(b.height * W / b.width)      # 창틀 아래만, 이름표 자리는 도로 색으로 이어 둔다
b = b.resize((W, hh), Image.LANCZOS); o = Image.new('RGB', (W, H), (30, 32, 58))
m = Image.new('L', (W, hh), 255); m.paste(Image.linear_gradient('L').rotate(180).resize((W, 60)), (0, hh - 60)); o.paste(b, (0, 0), m); sv(o, 'dusk-lb')
sv(rd('crew-ha').crop((130, 0, 654, 524)).resize((300, 300), Image.LANCZOS), 'crew-sb')
