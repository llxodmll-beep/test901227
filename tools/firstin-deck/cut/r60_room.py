"""9쪽 양 끝 5분 구간 위 작은 그림(2회차 2026-12-28): 평가실 그림에서 머리와 화면이 잘리지 않게 칸 비율(274:134)로 오린다. 좌표는 원본 폭 2576 기준 (왼쪽, 위, 폭)."""
import os
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/firstin-'); a = Image.open(M + 'g-evalroom3-nt2-k.webp').convert('RGB'); k = a.width / 2576
for n, x, y, w in (('g-room-one', 384, 396, 806), ('g-room-three', 1340, 476, 1056)):
    a.crop([round(v * k) for v in (x, y, x + w, y + w * 134 / 274)]).resize((822, 402), Image.LANCZOS).save(M + n + '.webp', quality=88, method=6)
