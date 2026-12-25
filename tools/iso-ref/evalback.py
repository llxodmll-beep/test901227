"""평가실 두 칸(네 사람) · 119종합상황실(두 사람) 그림의 등판에 「119」 위 작은 「소방」을 얹은 판 — iso/evalroom2-b.jpg · control2-b.jpg(2배 크기). 2026-12-26 사용자 요청.
원본 firstin-g-evalroom2.jpg 는 「실기평가표 해설」이 쓰므로 그대로 둔다. 기준: .claude/skills/gpt-image/ref/fire-uniform-back.jpg. 쓰기: python3 tools/iso-ref/evalback.py → gen.py"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(H, "..", "..", "taestep", "media")
K = 6; FT = os.path.join(H, "..", "..", ".claude/skills/bookforge/assets/fonts/Pretendard-Black.ttf"); w, h = 120, 70
for src, dst, fs, pts in [("firstin-g-evalroom2.jpg", "evalroom2-b.jpg", 15, [(299, 407, -7), (965.5, 518, 0), (1201, 517.5, 0), (1456, 516.5, 4)]),
                          ("firstin-g-control2.jpg", "control2-b.jpg", 18, [(625, 451, 2), (1119, 451, 2)])]:       # 원본 좌표 · 기울기(도, 반시계 +)
    o = os.path.join(M, "iso", dst)
    if os.path.exists(o): print("이미 있음", dst); continue
    im = Image.open(os.path.join(M, src)).convert("RGB"); im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS); b = np.asarray(im).astype(float).copy(); f = ImageFont.truetype(FT, fs * 2 * K)
    for cx, cy, ang in pts:
        t = Image.new("L", (w * K, h * K), 0); ImageDraw.Draw(t).text((w * K // 2, h * K // 2), "소방", font=f, fill=255, anchor="mm")
        t = t.transform(t.size, Image.AFFINE, (1, .25, -.25 * h * K / 2, 0, 1, 0), Image.BICUBIC).rotate(ang, Image.BICUBIC)
        a = np.asarray(t.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8)))[:, :, None] / 255
        x, y = round(cx * 2 - w / 2), round(cy * 2 - h / 2); r = b[y:y + h, x:x + w]; l = r.mean(2, keepdims=True)
        b[y:y + h, x:x + w] = r * (1 - a) + np.clip(np.array([228, 229, 238]) * (1 + (l - np.median(l)) / 255 * .8), 0, 255) * a
    Image.fromarray(b.astype(np.uint8)).save(o, quality=88, optimize=True, progressive=True)
