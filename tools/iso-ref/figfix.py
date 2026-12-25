"""오려 낸 인물 조각(fig-*.png)의 깨진 곳을 메운 판(fig-*-b.png)을 만든다.
원래 조각은 색으로 배경을 지워 장화 · 반사띠 · 로프가 반쯤 비쳤다 → 몸 안쪽은 불투명하게, 몸에서 떨어진 잔점은 지운다. 원본은 그대로 둔다."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
R = os.path.join(os.path.dirname(__file__), "..", "..", "taestep", "media", "iso")
def fix(k):
    src = os.path.join(R, "fig-%s.png" % k); out = os.path.join(R, "fig-%s-b.png" % k)
    if os.path.exists(out): return
    im = Image.open(src).convert("RGBA"); a = np.array(im)[:, :, 3]
    # 1) 바깥(완전히 투명에 가까운 곳)에서 번져 들어가 닿는 곳만 배경 — 몸 안쪽의 반투명 구멍은 몸으로 본다
    solid = (a > 24).astype(np.uint8) * 255
    pad = np.zeros((a.shape[0] + 2, a.shape[1] + 2), np.uint8); pad[1:-1, 1:-1] = solid
    m = Image.fromarray(pad).copy(); ImageDraw.floodfill(m, (0, 0), 128)
    body = (np.array(m)[1:-1, 1:-1] != 128)
    # 2) 가장 큰 덩어리만 남긴다(발밑 잔점 지움)
    lab = Image.fromarray((body * 255).astype(np.uint8)); best = None
    seen = np.zeros(body.shape, bool); arr = np.array(lab)
    ys, xs = np.nonzero(arr == 255)
    for y, x in zip(ys[::37], xs[::37]):
        if seen[y, x]: continue
        t = Image.fromarray(arr.copy()).copy(); ImageDraw.floodfill(t, (int(x), int(y)), 77); comp = (np.array(t) == 77); seen |= comp
        if best is None or comp.sum() > best.sum(): best = comp
    # 3) 발밑(아래 12%)의 가는 받침 조각은 깎아 낸다
    bm = Image.fromarray(np.where(best, 255, 0).astype(np.uint8)); op = np.array(bm.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(9))) > 0
    cut = int(best.shape[0] * 0.88); best[cut:] &= op[cut:]
    na = np.where(best, 255, 0).astype(np.uint8)
    na = np.array(Image.fromarray(na).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8)))
    na = np.minimum(na, np.where(best, 255, 0)).astype(np.uint8)
    o = np.array(im); o[:, :, 3] = na; Image.fromarray(o).save(out)
def main():
    for k in ("cmdr", "crew", "rescue", "ems", "mobile", "active", "duty", "dress"): fix(k)
if __name__ == "__main__": main()
