"""메인 화면 인물 뒤 먼 연무의 무늬(2027-01-01). 가로로 끝없이 이어지는 옅은 연기 한 장 — 꾸밈(jarvis.css .jv-hz)이 천천히 흘려 보낸다.
쓰기: python3 tools/hub-mini/haze.py <판>   → taestep/ts/art/hub-hz-<판>.webp"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
A = Path(__file__).resolve().parents[2] / 'taestep/ts/art'; W, H = 1024, 384; r = np.random.default_rng(119)
def noise(n, sx, sy, lo=0):
    """주파수에서 만든 무늬 — 저절로 끝이 이어진다"""
    fy = np.fft.fftfreq(H)[:, None] * H * sy; fx = np.fft.fftfreq(W)[None] * W * sx; k = np.hypot(fx, fy); k[0, 0] = 1; k = np.hypot(k, lo)
    z = np.fft.ifft2(np.fft.fft2(r.standard_normal((H, W))) / k ** n).real; z -= z.mean(); return z / z.std()
def roll(z, dx, dy):
    y, x = np.mgrid[0:H, 0:W]; X = x + dx; Y = y + dy; x0 = np.floor(X).astype(int); y0 = np.floor(Y).astype(int); u = X - x0; v = Y - y0
    g = lambda a, b: z[b % H, a % W]; return (g(x0, y0) * (1 - u) + g(x0 + 1, y0) * u) * (1 - v) + (g(x0, y0 + 1) * (1 - u) + g(x0 + 1, y0 + 1) * u) * v
base = noise(1.9, 1, 1.7, 3.2); w1, w2 = noise(2.4, 1, 1), noise(2.4, 1, 1); z = roll(base, w1 * 34, w2 * 16)
a = np.clip((z + .35) / 2.5, 0, 1); a = a * a * (3 - 2 * a)
y = np.linspace(0, 1, H)[:, None]; e = np.clip(y / .32, 0, 1) * np.clip((1 - y) / .32, 0, 1); e = e * e * (3 - 2 * e); a *= e
for n, c in (('hz', (236, 230, 224)), ('hw', (255, 138, 58))):   # hz = 무채색, hw = 불꽃 빛을 머금은 것
    o = np.dstack([np.full((H, W), float(v)) for v in c] + [a * 235]).astype('uint8'); f = A / f'hub-{n}-{sys.argv[1]}.webp'; Image.fromarray(o, 'RGBA').save(f, quality=50, alpha_quality=92, method=6); print(f.name, f.stat().st_size)
