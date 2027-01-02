"""렌더한 장에 장 표지의 왼쪽 그늘을 입히고, 처음과 끝을 표지 사진과 잇는다(2026-12-31).
쓰는 법: python3 post.py <렌더 폴더> <표지 사진 1920x1080> <dim> <나올 폴더>
  1~12장 · 228~240장 = 표지 사진 그대로(카메라 제자리), 12~20장 사진 → 렌더, 220~228장 렌더 → 사진."""
import sys, os
import numpy as np
from PIL import Image
R, PHOTO, DIM, OUT = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]; os.makedirs(OUT, exist_ok=True)
ph = np.asarray(Image.open(PHOTO).convert('RGB').resize((1920, 1080)), np.float32) / 255
xs = np.linspace(0, 1, 1920, dtype=np.float32)   # engine.css .ts-bg-shade.tone-left (어두운 판 --shade 6,16,30)
al = np.interp(xs, [0, .38, .72, 1], [min(1, DIM + .25), DIM, DIM * .25, 0]).astype(np.float32)[None, :, None]
SH = np.array([int(x) for x in os.environ.get('SHADE', '6,16,30').split(',')], np.float32) / 255   # 그늘 색 = 테마 --shade(남색 6,16,30 · 코코아 26,17,13)
def shade(a): return a * (1 - al) + SH * al
def sm(a, b, t): t = min(1, max(0, (t - a) / (b - a))); return t * t * (3 - 2 * t)
def save(a, p, **k): Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).save(p, **k)
save(shade(ph), os.path.join(OUT, 'poster.jpg'), quality=92)
for f in range(1, 241):
    if 12 <= f <= 228:
        im = np.asarray(Image.open(os.path.join(R, 'f%04d.png' % f)).convert('RGB'), np.float32) / 255
        a = 1 - sm(12, 20, f) if f < 120 else sm(220, 228, f)
        im = im * (1 - a) + ph * a
    else: im = ph
    save(shade(im), os.path.join(OUT, 'g%04d.png' % f))
print('ok')
