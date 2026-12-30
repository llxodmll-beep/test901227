"""현장지휘관 Ⅱ 표지(2026-12-30): 선착대장 쪽 「현장지휘관 Ⅰ」(tools/firstin-deck/town/patch_lux.py)과 같은 재질 · 비율. 영문은 운영매뉴얼 자격체계 2단계 「긴급구조현장지휘대장(Advanced Incident Commander)」.
   python3 tools/command-deck/patch2.py → taestep/media/command-patch-adv-a.png"""
import os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', ''); W, H, Q = 1760, 500, 2
F = lambda s, w: ImageFont.truetype(R + '.claude/skills/bookforge/assets/fonts/Pretendard-%s.ttf' % w, s * Q)
def mask(fn): im = Image.new('L', (W * Q, H * Q)); fn(ImageDraw.Draw(im)); return np.asarray(im.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
rr = lambda i, r: mask(lambda d: d.rounded_rectangle([i * Q, i * Q, (W - i) * Q - 1, (H - i) * Q - 1], r * Q, fill=255)); g = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
def text(x, y, w, s, f, wt):      # 폭 w 에 자간을 맞춰 한 글자씩
    ft = F(f, wt); L = [ft.getlength(c) / Q for c in s]; sp = (w - sum(L)) / (len(s) - 1)
    def fn(d):
        X = x
        for c, l in zip(s, L): d.text((X * Q, y * Q), c, font=ft, fill=255, anchor='ls'); X += l + sp
    return mask(fn)
hexa = lambda cx, cy, r: mask(lambda d: d.polygon([((cx + r * np.cos(np.pi / 6 + k * np.pi / 3)) * Q, (cy + r * np.sin(np.pi / 6 + k * np.pi / 3)) * Q) for k in range(6)], fill=255))
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); rng = np.random.RandomState(3)
body = rr(6, 60); ring = body - rr(20, 48); hair = rr(36, 34) - rr(39, 32)
ko = text(118, 282, 960, '현장지휘관', 218, 'ExtraBold'); en = text(122, 384, 950, 'ADVANCED INCIDENT COMMANDER', 56, 'SemiBold')
CX, CY = 1452, 250; hx, h1, h2 = hexa(CX, CY, 176), hexa(CX, CY, 150), hexa(CX, CY, 142); div = mask(lambda d: d.rectangle([1176 * Q, 128 * Q, 1179 * Q, 372 * Q], fill=255))
one = mask(lambda d: [d.rounded_rectangle([v * Q for v in b], 5 * Q, fill=255) for b in ((CX - 49, CY - 84, CX - 15, CY + 84), (CX + 15, CY - 84, CX + 49, CY + 84), (CX - 76, CY - 88, CX + 76, CY - 66), (CX - 76, CY + 66, CX + 76, CY + 88))])
# 높이 → 빛
twill = np.sin((xx + yy) * 2 * np.pi / 7) * .5 + np.sin((xx - yy) * 2 * np.pi / 7) * .18; thr = np.sin((xx * .35 + yy) * 2 * np.pi / 5)
Z = g(body, 5) * 14 + twill * .10 * body + g(ring, 3.2) * 17 + np.sin((np.arctan2(yy - H / 2, (xx - W / 2) * .35) * 260)) * .22 * ring + g(hair, .9) * 2.2 + g(ko, 2.6) * 9 + thr * .16 * ko + g(en, 1.3) * 4 + g(div, 1) * 2 + g(hx, 5) * 17 - g(h1, 2) * 5 + g(h2, 2) * 5 + g(one, 1.6) * 5.5
gx, gy = cv2.Sobel(Z, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(Z, cv2.CV_32F, 0, 1, ksize=3) / 8; n = np.dstack([-gx, -gy, np.ones_like(Z)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
l = np.float32([-.42, -.62, .66]); l /= np.linalg.norm(l); hv = l + [0, 0, 1]; hv /= np.linalg.norm(hv); dif = (n @ l).clip(0, 1); spec = (n @ hv).clip(0, 1)
lerp = lambda a, b, t: np.float32(a) * (1 - t[..., None]) + np.float32(b) * t[..., None]; tv = yy / H
band = .5 + .5 * np.sin((xx * .8 + yy) / 260 + .6)      # 금속에 비치는 넓은 결
gold = lerp((250, 218, 150), (186, 128, 52), np.clip(tv * .75 + .35 * (1 - band), 0, 1)); col = lerp((27, 33, 49), (13, 17, 28), tv)
def lay(c, m): global col; col = col * (1 - m[..., None]) + c * m[..., None]
lay(gold, ring); lay(gold * .92, hair * .85); lay(gold * .9, div * .55); lay(lerp((255, 255, 255), (206, 213, 226), ((yy - 100) / 190).clip(0, 1)), ko); lay(np.float32([240, 206, 140]) * np.ones((H, W, 1), np.float32), en); lay(gold, hx); lay(gold * .72, h1 - h2); lay(np.float32([20, 24, 38]) * np.ones((H, W, 1), np.float32), one)
met = np.clip(ring + hx * (1 - one), 0, 1); out = col * (.42 + .78 * dif)[..., None] + (spec ** 26)[..., None] * (met * 95 + ko * 26 + en * 20)[..., None] * np.float32([1, .93, .78]) + (spec ** 90)[..., None] * (met * 120)[..., None]
sh = g(np.roll(np.roll(np.maximum(np.maximum(ko, en), hx), 5, 0), 3, 1), 5) * (1 - np.maximum(np.maximum(ko, en), hx)) * body * (1 - ring); out *= (1 - .45 * sh)[..., None]
Image.fromarray(np.dstack([out.clip(0, 255), body * 255]).round().astype(np.uint8), 'RGBA').save(R + 'taestep/media/command-patch-adv-a.png')
