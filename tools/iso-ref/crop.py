"""받은 품목 그림(obj-<key>.jpg)을 대상 둘레로 오려 칸에서 크게 보이게 한 판을 만든다.
objz-<key>.jpg = 칸용(차량 · 드론 · 장비는 가로 1.5, 인물은 세로 0.45), objw-<key>.jpg = 품목 장의 큰 그림(0.87).
원본 obj-*.jpg 는 그대로 둔다. 장면 컷(d-s-*, e-s-*)은 오리지 않는다. 2026-12-25 사용자 지시("너무 작은 건 키우고").
쓰기: python3 tools/iso-ref/crop.py  → 그 뒤 gen.py"""
import glob, os
import numpy as np
from PIL import Image, ImageFilter
ISO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "taestep", "media", "iso")
WIDE = {"p-cmdr": 0.87, "p-crew": 1.19}
def person(k): return k.startswith("p-")
def box(im):
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(3))).astype(int)
    edge = (a[:, :12].mean(1) + a[:, -12:].mean(1)) / 2          # 줄마다 배경색(위아래 그러데이션)
    m = np.abs(a - edge[:, None, :]).sum(2) > 70
    ys, xs = np.where(m)
    if len(xs) < 500: return None
    x0, x1 = np.percentile(xs, [0.3, 99.7]); y0, y1 = np.percentile(ys, [0.3, 99.7])
    top = m[int(y0):int(y0 + (y1 - y0) * 0.12)]                   # 머리 줄 → 인물의 가로 가운데
    hx = np.where(top)[1]
    return x0, y0, x1, y1, (hx.mean() if len(hx) else (x0 + x1) / 2)
def cut(im, b, R, pad, cx=None):
    W, H = im.size; x0, y0, x1, y1, hx = b
    cx = (x0 + x1) / 2 if cx is None else cx; cy = (y0 + y1) / 2
    h = max((y1 - y0) * pad, (x1 - x0) * pad / R) if cx == (x0 + x1) / 2 else (y1 - y0) * pad
    w = h * R
    if w > W: w = W; h = w / R
    if h > H: h = H; w = h * R
    l = min(max(cx - w / 2, 0), W - w); t = min(max(cy - h / 2, 0), H - h)
    return im.crop((int(l), int(t), int(l + w), int(t + h)))
# 한 줄에 다섯 칸인 장(v2-c · v2-d)은 칸이 좁아 긴 차의 끝이 잘린다 → 차 전체가 들어가게 자르고, 모자란 위아래는 바탕색을 이어 붙인다
COL5 = {"v2-" + x for x in "invest invest-fsi light smoke sat gen repair tow cargo food recover laundry fuel moto atv patrol kids promo".split()}
def whole(im, b, R):
    W, H = im.size; x0, y0, x1, y1, _ = b
    w = min((x1 - x0) * 1.05, W); h = max(w / R, (y1 - y0) * 1.08); w = min(h * R, W); h = w / R
    l = int(min(max((x0 + x1) / 2 - w / 2, 0), W - w)); t = int((y0 + y1) / 2 - h / 2); a = np.asarray(im)
    if y1 > H - 25: t = min(t, H - int(h))                      # 받침이 아래 끝에 닿은 그림은 하늘 쪽만 늘린다
    if y0 < 25: t = min(t, -20)
    ys = np.clip(np.arange(t, t + int(h)), 0, H - 1)
    return Image.fromarray(a[ys][:, l:l + int(w)])
for f in sorted(glob.glob(os.path.join(ISO, "obj-*.jpg"))):
    k = os.path.basename(f)[4:-4]
    if k.startswith(("d-s-", "e-s-")) or k.startswith(("p-medic", "victim")): continue   # p-medic 은 두 사람이라 원본 그대로 쓴다
    im = Image.open(f).convert("RGB"); b = box(im)
    if not b: print("건너뜀", k); continue
    if k in COL5: c = whole(im, b, 296 / 234)
    elif person(k): c = cut(im, b, 0.45, 1.10, cx=b[4])
    else: c = cut(im, b, 1.5, 1.2)
    c.save(os.path.join(ISO, "objz-%s.jpg" % k), quality=92); print(k, c.size)
    if k in WIDE: cut(im, b, WIDE[k], 1.10, cx=b[4]).save(os.path.join(ISO, "objw-%s.jpg" % k), quality=92)
