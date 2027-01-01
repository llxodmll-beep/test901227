"""메인 화면 인물에 닿는 불꽃 빛(2027-01-01 사용자 결정 「추천안대로」).
인물 그림(hub-f1~3.webp)의 윤곽에서 불꽃(오른쪽) 쪽을 보는 가장자리만 골라 주황빛 그림으로 만든다.
쓰기: python3 tools/hub-mini/rim.py <판>   → taestep/ts/art/hub-rm<1~3>-<판>.webp
얼굴 안쪽에는 빛을 올리지 않고(윤곽만), 천의 주름이 살도록 원래 밝기를 곱한다."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
A = Path(__file__).resolve().parents[2] / 'taestep/ts/art'; V = sys.argv[1]; OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else A
# 얼굴 자리(그림 높이 비율): 이 위쪽은 넓은 빛을 빼고 가는 윤곽만 둔다
FACE = {1: .225, 2: .27, 3: .33}
for f in (1, 2, 3):
    im = Image.open(A / f'hub-f{f}.webp').convert('RGBA'); w, h = im.size; k = h / 900
    a = np.asarray(im.split()[3], float) / 255; L = np.asarray(im.convert('RGB').convert('L').filter(ImageFilter.GaussianBlur(1.2 * k)), float) / 255
    # 그림 밖(아래 · 옆)은 몸이 이어진다고 본다 — 잘린 밑변에 빛이 맺히지 않게
    p = int(120 * k); big = Image.fromarray((np.pad(a, p, mode='edge') * 255).astype('uint8'))
    bl = lambda s: np.asarray(big.filter(ImageFilter.GaussianBlur(s * k)), float)[p:-p, p:-p] / 255
    def side(s, lx=.96, ly=-.28):
        b = bl(s); gy, gx = np.gradient(b); n = -(gx * lx + gy * ly) * s * k * 2.5
        return np.clip(n, 0, 1) * np.clip((1 - b) * 2, 0, 1)
    thin, mid, wide = side(3.2), side(11), side(34)
    y = np.linspace(0, 1, h)[:, None]; body = np.clip((y - FACE[f]) / .05, 0, 1); low = np.clip((1.0 - y) / .35, 0, 1) ** .6
    tone = .32 + .8 * np.minimum(L, .6)   # 흰 패치 · 계급장이 물들어 안 읽히지 않게
    m = (thin * (.34 + .6 * body) * (.6 + .6 * L) + mid * body * tone * 1.1 + wide * body * tone * .9) * low * a
    m = np.clip(m, 0, 1) ** .9
    hot = np.clip(thin * 1.2, 0, 1)[..., None]
    c = np.array([255, 128, 46.]) * (1 - hot * .6) + np.array([255, 206, 150.]) * hot * .6
    o = np.dstack([c, m * 255 * .92]).clip(0, 255).astype('uint8')
    Image.fromarray(o, 'RGBA').save(OUT / f'hub-rm{f}-{V}.webp', quality=82, alpha_quality=80, method=6)
    print(f, w, h, round(m.max(), 2), (OUT / f'hub-rm{f}-{V}.webp').stat().st_size)
