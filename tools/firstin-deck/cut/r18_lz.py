# 39쪽 드론 이착륙장(2026-12-26): 새 임시의료소와 겹치지 않게 조종자 옆 빈 도로로 옮기고, 윗부분이 잘려 있던 고깔을 온전한 것으로 바꾼다 → firstin-s-lz4-d.png
import os
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'taestep', 'media') + '/'
a = Image.open(M + 'firstin-s-lz2-d.png').convert('RGBA'); pad = Image.new('RGBA', a.size); pad.paste(a.crop((0, 0, 700, 458)), (0, 0)); op = a.copy(); op.paste((0, 0, 0, 0), (0, 0, 700, 458))
cone = a.crop((594, 243, 652, 318)); pad.paste((0, 0, 0, 0), (566, 342, 628, 382)); c2 = Image.new('RGBA', a.size); c2.paste(cone, (570, 304)); pad.alpha_composite(c2)
K = .53; q = pad.convert('RGBa').resize((round(a.width * K), round(a.height * K)), Image.LANCZOS).convert('RGBA'); L = Image.new('RGBA', a.size); L.paste(q, (round(605 - 320 * K), round(160 - 297 * K))); L.alpha_composite(op); L.save(M + 'firstin-s-lz4-d.png', optimize=True)
