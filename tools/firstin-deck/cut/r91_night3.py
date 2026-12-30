"""41쪽 요약의 「낙하물」 작은 그림을 큰 그림과 같은 길바닥 잔해로(2026-12-31 밤 업그레이드).
예전 것(fall-ta)은 금 간 벽이라 바로 옆 「붕괴 징후」와 같은 그림처럼 보였다."""
import os
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'taestep', 'media')
im = Image.open(os.path.join(M, 'firstin-s-dx-fall-ja.webp')).convert('RGB')
w, h = 352, 253                          # 칸 비율 183.3 : 132
x, y = 84, 226                           # 잔해가 「외부」 딱지 아래 · 이름표 위에 오게
im.crop((x, y, x + w, y + h)).resize((598, 430), Image.LANCZOS).save(os.path.join(M, 'firstin-s-dx-fallg-ta.webp'), quality=86, method=6)
