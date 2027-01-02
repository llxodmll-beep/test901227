"""렌더한 장(f0001~f0300.png)에 경보등 · 구역 표시등 빛을 입히고, 처음과 끝을 표지 그림과 잇는다.
쓰는 법: python3 glow.py <렌더 폴더(pos.json 포함)> <표지 그림 1920x1080> <나올 폴더>
  - 경보등: 처음부터 켜짐(표지와 같음), 1.2초마다 천천히 밝아졌다 어두워짐(깜빡임이 아니라 숨쉬기 — 빠른 번쩍임 금지)
  - 구역 표시등: 2.8초부터 7.7초까지 초당 2번 켜졌다 꺼짐(화면 전체가 아니라 작은 칸 하나)
  - 1~10장 = 표지 그대로, 10~18장 표지 → 렌더로 넘어감 / 276~290장 렌더 → 표지, 290~300장 = 표지 그대로"""
import sys, os, json, math
import numpy as np
from PIL import Image
R, COVER, OUT = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True)
pos = json.load(open(os.path.join(R, 'pos.json'))); cov = np.asarray(Image.open(COVER).convert('RGB').resize((1920, 1080)), dtype=np.float32) / 255
H, W = 1080, 1920; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
# 표지 장의 왼쪽 그늘(engine.css .ts-bg-shade.tone-left, 어두운 판 --shade 6,16,30 · dim .62)을 영상에 미리 넣는다 — 영상은 그늘 위에 깔리므로
xs = np.linspace(0, 1, W, dtype=np.float32)
al = np.interp(xs, [0, .38, .72, 1], [.87, .62, .155, 0]).astype(np.float32)[None, :, None]
SH = np.array([int(x) for x in os.environ.get('SHADE', '6,16,30').split(',')], np.float32) / 255   # 그늘 색 = 테마 --shade(남색 6,16,30 · 코코아 26,17,13)
def shade(a): return a * (1 - al) + SH * al
Image.fromarray((np.clip(shade(cov), 0, 1) * 255 + .5).astype(np.uint8)).save(os.path.join(OUT, 'poster.jpg'), quality=92)
def blob(cx, cy, r): return np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r * r))
def sm(a, b, t): t = min(1, max(0, (t - a) / (b - a))); return t * t * (3 - 2 * t)
for f in range(1, 301):
    im = np.asarray(Image.open(os.path.join(R, 'f%04d.png' % f)).convert('RGB'), dtype=np.float32) / 255
    p = pos[str(f)]; k = 9.95 / p['d']             # 가까울수록 크게
    br = .78 + .22 * math.sin(f / 30 * 2 * math.pi / 1.2)
    lx, ly = p['lamp']; add = np.zeros_like(im)
    red = np.array([1, .14, .07], np.float32)
    add += (blob(lx, ly, 9 * k) * 1.25 * br)[..., None] * np.array([1, .55, .45], np.float32)  # 등의 심
    add += (blob(lx, ly, 26 * k) * .85 * br)[..., None] * red
    add += (blob(lx, ly + 40 * k, 150 * k) * .16 * br)[..., None] * red                        # 벽 · 상자에 번지는 붉은빛
    if 84 <= f <= 232 and ((f - 84) // 15) % 2 == 0:
        zx, zy = p['zone']; add += (blob(zx, zy, 7 * k) * 1.1)[..., None] * np.array([1, .3, .2], np.float32)
        add += (blob(zx, zy, 20 * k) * .45)[..., None] * red
    im = 1 - (1 - im) * (1 - np.clip(add, 0, 1))   # 화면 섞기(screen)
    a = 1 - sm(10, 18, f) if f < 60 else sm(276, 290, f)
    im = shade(im * (1 - a) + cov * a)
    Image.fromarray((np.clip(im, 0, 1) * 255 + .5).astype(np.uint8)).save(os.path.join(OUT, 'g%04d.png' % f))
print('ok')
