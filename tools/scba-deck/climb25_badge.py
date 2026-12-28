"""V4 25장 정상에 붙는 「공기호흡기 착용 마스터」 표식 — 「실기평가표 해설」 8장 패치(tools/firstin-deck/town/patch_lux.py)와 같은 재질. 자격증이 아니라 응원 표식이다.
python3 tools/scba-deck/climb25_badge.py → taestep/media/scba-badge-master-a.png"""
import os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', ''); W, H, Q = 1760, 640, 2
F = lambda s, w: ImageFont.truetype(R + '.claude/skills/bookforge/assets/fonts/Pretendard-%s.ttf' % w, s * Q)
def mask(fn): im = Image.new('L', (W * Q, H * Q)); fn(ImageDraw.Draw(im)); return np.asarray(im.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
rr = lambda i, r: mask(lambda d: d.rounded_rectangle([i * Q, i * Q, (W - i) * Q - 1, (H - i) * Q - 1], r * Q, fill=255)); g = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
def text(x, y, s, f, wt, sp=0):
    ft = F(f, wt)
    def fn(d):
        X = x
        for c in s: d.text((X * Q, y * Q), c, font=ft, fill=255, anchor='ls'); X += ft.getlength(c) / Q + sp
    return mask(fn)
CX, CY = 1418, H / 2
hexa = lambda r: mask(lambda d: d.polygon([((CX + r * np.cos(np.pi / 6 + k * np.pi / 3)) * Q, (CY + r * np.sin(np.pi / 6 + k * np.pi / 3)) * Q) for k in range(6)], fill=255))
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
body = rr(6, 64); ring = body - rr(22, 50); hair = rr(40, 34) - rr(43, 32)
k1 = text(108, 252, '공기호흡기 착용', 152, 'Bold', -2); k2 = text(102, 524, '마스터', 276, 'Black', 4); ko = np.maximum(k1, k2)
hx, h1, h2 = hexa(232), hexa(203), hexa(194); div = mask(lambda d: d.rectangle([1112 * Q, 150 * Q, 1115 * Q, 490 * Q], fill=255))
# 육각 안 = 면체(얼굴 창 · 코 덮개 · 양압조정기)
def face(d):
    e = lambda x0, y0, x1, y1, f: d.ellipse([(CX + x0) * Q, (CY + y0) * Q, (CX + x1) * Q, (CY + y1) * Q], fill=f); r = lambda x0, y0, x1, y1, q, f: d.rounded_rectangle([(CX + x0) * Q, (CY + y0) * Q, (CX + x1) * Q, (CY + y1) * Q], q * Q, fill=f)
    for s in (-1, 1): d.line([((CX + s * 80) * Q, (CY - 62) * Q), ((CX + s * 128) * Q, (CY - 92) * Q)], fill=255, width=20 * Q); d.line([((CX + s * 84) * Q, (CY + 22) * Q), ((CX + s * 130) * Q, (CY + 40) * Q)], fill=255, width=20 * Q)
    r(-100, -122, 100, 74, 82, 255); r(-78, -100, 78, 50, 64, 0); e(-50, 2, 50, 104, 255); e(-54, 34, 54, 142, 255); e(-36, 52, 36, 124, 0); e(-20, 68, 20, 108, 255)
one = mask(face)
twill = np.sin((xx + yy) * 2 * np.pi / 7) * .5 + np.sin((xx - yy) * 2 * np.pi / 7) * .18; thr = np.sin((xx * .35 + yy) * 2 * np.pi / 5)
Z = g(body, 5) * 14 + twill * .10 * body + g(ring, 3.2) * 17 + g(hair, .9) * 2.2 + g(ko, 2.6) * 9 + thr * .12 * ko + g(div, 1) * 2 + g(hx, 5) * 17 - g(h1, 2) * 5 + g(h2, 2) * 5 + g(one, 1.8) * 5
gx, gy = cv2.Sobel(Z, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(Z, cv2.CV_32F, 0, 1, ksize=3) / 8; n = np.dstack([-gx, -gy, np.ones_like(Z)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
l = np.float32([-.42, -.62, .66]); l /= np.linalg.norm(l); hv = l + [0, 0, 1]; hv /= np.linalg.norm(hv); dif = (n @ l).clip(0, 1); spec = (n @ hv).clip(0, 1)
lerp = lambda a, b, t: np.float32(a) * (1 - t[..., None]) + np.float32(b) * t[..., None]; tv = yy / H; band = .5 + .5 * np.sin((xx * .8 + yy) / 260 + .6)
gold = lerp((250, 214, 156), (196, 130, 62), np.clip(tv * .75 + .35 * (1 - band), 0, 1)); col = lerp((38, 39, 43), (20, 21, 24), tv); solid = lambda c: np.float32(c) * np.ones((H, W, 1), np.float32)
def lay(c, m): global col; col = col * (1 - m[..., None]) + c * m[..., None]
lay(gold, ring); lay(gold * .92, hair * .85); lay(gold * .9, div * .55); lay(lerp((255, 236, 204), (240, 196, 132), tv), k1); lay(lerp((255, 255, 255), (216, 214, 208), ((yy - 290) / 220).clip(0, 1)), k2); lay(gold, hx); lay(gold * .72, h1 - h2); lay(solid([28, 26, 26]), one)
met = np.clip(ring + hx * (1 - one), 0, 1); out = col * (.42 + .78 * dif)[..., None] + (spec ** 26)[..., None] * (met * 95 + ko * 26)[..., None] * np.float32([1, .93, .78]) + (spec ** 90)[..., None] * (met * 120)[..., None]
top = np.maximum(ko, hx); sh = g(np.roll(np.roll(top, 5, 0), 3, 1), 5) * (1 - top) * body * (1 - ring); out *= (1 - .45 * sh)[..., None]
Image.fromarray(np.dstack([out.clip(0, 255), body * 255]).round().astype(np.uint8), 'RGBA').save(R + 'taestep/media/scba-badge-master-a.png')
