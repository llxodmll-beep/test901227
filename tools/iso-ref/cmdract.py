"""초록 배경으로 받은 현장지휘관 동작 여덟 컷을 투명 조각(iso/fig-cmdr-*.webp)으로 만든다. 2026-12-26 사용자 요청.
원본(1024×1536 PNG)은 사용자 PC 에만 있다. 쓰기: python3 tools/iso-ref/cmdract.py <원본 폴더>"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "taestep", "media", "iso")
KEYS = ["run1", "run2", "run3", "run4", "leap", "land", "rise", "point"]
def cut(src):
    a = np.asarray(Image.open(src).convert("RGB")).astype(float)
    m = a[..., [0, 2]].max(2); g = np.clip(a[..., 1] - m, 0, 255)          # 초록이 다른 색보다 얼마나 센가
    near = np.asarray(Image.fromarray(((g > 150) * 255).astype("uint8")).filter(ImageFilter.MaxFilter(9))) > 0
    near |= (g > 40) & (a[..., 2] > 45) & (a[..., 0] < 150)                # 투명한 얼굴 가리개에 비친 배경(연두 띠는 파랑이 거의 0 이라 빠진다)
    al = np.where(near, 1 - g / 255, 1.0); al = np.clip((al - .08) / .84, 0, 1)   # 헬멧의 연두 띠는 배경에서 떨어져 있어 그대로 남는다
    a[..., 1] = np.where(near, np.minimum(a[..., 1], m), a[..., 1])        # 가장자리에 번진 초록 빼기
    im = Image.fromarray(np.dstack([a, al * 255]).round().astype("uint8"), "RGBA")
    return im.crop(im.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox())
if __name__ == "__main__":
    for k in KEYS:
        im = cut(os.path.join(sys.argv[1], "act-%s.png" % k)); px = np.asarray(im)
        left = int(((px[..., 3] > 40) & (px[..., 1].astype(int) - px[..., [0, 2]].max(2) > 120)).sum())
        assert left == 0, "%s: 초록이 %d점 남음" % (k, left)
        im.save(os.path.join(OUT, "fig-cmdr-%s.webp" % k), quality=90, method=6); print(k, im.size)
