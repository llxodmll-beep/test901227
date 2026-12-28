"""헬멧 앞 소방새매 마크를 공식 도안(taestep/media/ref-logo/fire-symbol.png — 새매 · 육각형 · 횃불 · 관창) 그대로의 금속 부조로 바꾼다(2026-12-28 사용자 요청 「헬멧에 소방 새매 정확히 퀄리티 올려서」).
그림 엔진이 그린 마크는 날개 · 육각형 모양이 틀려서, 그 자리를 헬멧 색으로 메우고 공식 도안을 헬멧의 둥근 면에 맞춰 휘어 입힌다. 마크는 헬멧 앞쪽에만 둔다."""
import os, cv2, numpy as np
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/')


def relief(W=1600):      # 공식 도안 → 금색 부조(RGBA)
    a = cv2.imread(M + 'ref-logo/fire-symbol.png', cv2.IMREAD_UNCHANGED); a = a[..., :3] if a.shape[2] == 3 else (a[..., :3] * (a[..., 3:] / 255.) + 255 * (1 - a[..., 3:] / 255.)).astype(np.uint8)
    H = round(a.shape[0] * W / a.shape[1]); a = cv2.resize(a, (W, H), interpolation=cv2.INTER_CUBIC); a = cv2.copyMakeBorder(a, 24, 24, 24, 24, cv2.BORDER_CONSTANT, value=(255, 255, 255)); h, w = a.shape[:2]
    white = (a.min(2) > 205).astype(np.uint8); _, lb = cv2.connectedComponents(white); body = (lb != lb[0, 0]).astype(np.uint8); b, g, r = [a[..., i].astype(int) for i in range(3)]; face = ((r > 170) & (b < 120) & (body > 0)).astype(np.uint8)
    d = cv2.distanceTransform(face, cv2.DIST_L2, 5); z = np.minimum(d, 13.) / 13; z = np.sin(z * np.pi / 2) * 13; z = cv2.GaussianBlur(z, (0, 0), 2.2); gx, gy = cv2.Sobel(z, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(z, cv2.CV_32F, 0, 1, ksize=3) / 8; n = np.dstack([-gx * 1.5, -gy * 1.5, np.ones_like(gx)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    l = np.array([-.42, -.62, .66]); l /= np.linalg.norm(l); df = np.clip((n * l).sum(2), 0, 1); hv = l + np.array([0, 0, 1.]); hv /= np.linalg.norm(hv); sp = np.clip((n * hv).sum(2), 0, 1) ** 26; yy = np.linspace(0, 1, h)[:, None]
    base = np.array([255, 200, 52.]) * (1.16 - .26 * yy)[..., None]; c = base * (.42 + .84 * df)[..., None] + np.array([255, 240, 190.]) * (sp * .5)[..., None]; line = np.array([112, 66, 14.]); f = cv2.GaussianBlur(face.astype(np.float32), (0, 0), 1.2)[..., None]; c = c * f + line * (1 - f)
    return np.dstack([np.clip(c, 0, 255), cv2.GaussianBlur(body * 255., (0, 0), 1.1)]).astype(np.uint8)


_R = []


def put(im, cx, cy, w, yaw, tilt=0, s=1, clean=True, grow=1.12, box=None):
    """im = RGBA 그림, (cx, cy) = 마크 가운데, w = 지금 마크의 폭, yaw = 헬멧이 돌아간 각(오른쪽 +), tilt = 기울기(시계 +), s = 먼저 키울 배율"""
    if not _R: _R.append(relief())
    im = im.convert('RGBA'); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS) if s != 1 else im; q = np.array(im).astype(np.float32); cx, cy, w = cx * s, cy * s, w * s; h_, w_ = q.shape[:2]
    if clean:      # 원래 마크(금색과 그 테두리)를 헬멧 색으로 메운다
        r_ = w * .78; x0, x1, y0, y1 = max(0, int(cx - r_)), min(w_, int(cx + r_)), max(0, int(cy - r_ * .72)), min(h_, int(cy + r_ * .72)); p = q[y0:y1, x0:x1, :3].astype(np.uint8); hs = cv2.cvtColor(p, cv2.COLOR_RGB2HSV); g = ((hs[..., 0] > 8) & (hs[..., 0] < 46) & (hs[..., 1] > 55) & (hs[..., 2] > 70)).astype(np.uint8); e = np.zeros_like(g); cv2.ellipse(e, (int(cx - x0), int(cy - y0)), (int(w * .58), int(w * .5)), 0, 0, 360, 1, -1); g &= e
        g = cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((max(3, int(w * .2)) | 1,) * 2, np.uint8)); g = cv2.dilate(g, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (max(3, int(w * .16)) | 1,) * 2)); al = q[y0:y1, x0:x1, 3] > 200; g &= al.astype(np.uint8)
        f = cv2.inpaint(p, g, 3, cv2.INPAINT_TELEA).astype(np.float32); k = g > 0; ok = al.astype(np.float32)[..., None]
        for sg, it in ((w * .10, 40), (w * .05, 40), (w * .022, 60), (1.0, 40)):      # 둘레 색을 매끈하게 이어 채움(라플라스 풀이 흉내)
            for _ in range(it): f = np.where(k[..., None], cv2.GaussianBlur(f * ok, (0, 0), max(.8, sg)) / np.maximum(cv2.GaussianBlur(ok, (0, 0), max(.8, sg)), .05)[..., None] if ok.ndim == 3 else f, p)
        q[y0:y1, x0:x1, :3] = f
    src = _R[0]; sh, sw = src.shape[:2]; A = np.radians(24); ph = np.radians(yaw); L, R = np.sin(ph - A), np.sin(ph + A); mid = np.sin(ph); K = w * grow / (R - L); Hh = K * 2 * A * sh / sw / 2      # K = 헬멧 반지름(px)
    SS = 4; pad = int(w * .95); yy, xx = np.mgrid[0:pad * 2 * SS, 0:pad * 2 * SS].astype(np.float32); X, Y = (xx + .5) / SS - pad, (yy + .5) / SS - pad; t = np.radians(tilt); U, V = X * np.cos(t) + Y * np.sin(t), -X * np.sin(t) + Y * np.cos(t); v = np.clip(U / K + (L + R) / 2, -.9999, .9999); th = np.arcsin(v) - ph; V = V - K * .10 * (1 - np.cos(th * 1.6)) * 2
    mx = ((th / A + 1) / 2 * sw).astype(np.float32); my = ((V / Hh + 1) / 2 * sh).astype(np.float32); pm = src.astype(np.float32); pm[..., :3] *= pm[..., 3:] / 255; k = max(1, sw / (w * grow * SS)); pm = cv2.GaussianBlur(pm, (0, 0), k * .5) if k > 1.2 else pm
    o = cv2.remap(pm, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0); o = cv2.resize(o, (pad * 2, pad * 2), interpolation=cv2.INTER_AREA); ix, iy = round(cx) - pad, round(cy) - pad
    B = np.zeros((h_ + pad * 4, w_ + pad * 4, 4), np.float32); B[iy + pad * 2:iy + pad * 4, ix + pad * 2:ix + pad * 4] = o; B = B[pad * 2:pad * 2 + h_, pad * 2:pad * 2 + w_]; sd = cv2.GaussianBlur(np.roll(B[..., 3], (max(1, round(w * .02)), max(1, round(w * .012))), (0, 1)), (0, 0), max(.7, w * .018)) / 255; q[..., :3] *= (1 - .55 * sd)[..., None]; a = B[..., 3:] / 255; B[..., :] *= (q[..., 3:] / 255); a = B[..., 3:] / 255; q[..., :3] = B[..., :3] + q[..., :3] * (1 - a)
    return Image.fromarray(np.clip(q, 0, 255).astype(np.uint8))


# 큰 그림에 쓰는 사람들: 파일 → (가운데 x, y, 지금 폭, yaw, tilt)
WHO = {'iso/fig-cmdr-c-u.png': (145, 32.5, 32, 32, -4), 'iso/fig-cmdr-u.png': (149, 36.5, 32, 32, -4), 'iso/fig-cmdr-point-u.webp': (362, 95, 66, 44, 4), 'firstin-s-key-do-u.webp': (216.5, 57, 42, 36, 4), 'firstin-s-key-say-u.webp': (288, 58, 50, 32, -4), 'iso/fig-crew-c.png': (163, 40, 38, 32, -10), 'iso/fig-rescue-c.png': (124.5, 35.7, 38, 0, 0)}

SPOT = {'iso/fig-cmdr-c-u.png': (53, 256), 'iso/fig-cmdr-u.png': (58, 259)}


def person(f, s=3):
    if 'medic' in f: a = Image.open(M + f).convert('RGBA'); a = np.array(a.resize((a.width * s, a.height * s), Image.LANCZOS)); a[..., 3] = np.clip((cv2.GaussianBlur(a[..., 3], (0, 0), 3.4).astype(np.float32) - 105) * 255 / 70, 0, 255); return Image.fromarray(a)      # 구급대원 흰 헬멧에는 새매 마크를 붙이지 않는다
    im = Image.open(M + f).convert('RGBA')
    if f not in WHO: return im
    if f in SPOT:      # 팔과 멜빵 사이에 남은 흰 점
        q = np.array(im); m = np.zeros(q.shape[:2], np.uint8); x, y = SPOT[f]; m[y - 3:y + 9, x - 1:x + 6] = 1; q[..., :3] = np.where((m & (q[..., :3].min(2) > 95))[..., None] > 0, np.uint8([26, 27, 33]), q[..., :3]); im = Image.fromarray(q)
    s = 1 if im.height > 1000 else s; o = put(im, *WHO[f], s=s)
    if 'point' in f:      # 예전 마크의 날개가 헬멧 윤곽 밖으로 튀어나와 있던 것
        q = np.array(o); m = np.zeros(q.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(394, 66), (404, 109), (440, 109), (440, 66)])], 255); q[..., 3] = (q[..., 3] * (1 - cv2.GaussianBlur(m, (0, 0), .8) / 255.)).astype(np.uint8); o = Image.fromarray(q)
    return o


def pieces():      # 교안에 바로 쓰는 조각: 말하는 · 가리키는 지휘관(두 배 크기), 44쪽 세 사람은 r64_who.py
    for n in ('say', 'do'): person('firstin-s-key-%s-u.webp' % n, 2).save(M + 'firstin-s-key-%s-v.webp' % n, quality=92, method=6)


if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'pieces': pieces(); sys.exit()
    S = os.environ['SRC']; z = Image.new('RGB', (2100, 1500), (70, 80, 110)); r = Image.fromarray(relief()); r.thumbnail((640, 400)); z.paste(r, (0, 0), r); x, y = 650, 0
    a = put(Image.open(S + '/A.png'), 538, 188, 122, -27, 0, grow=1.22); L = [(a, (400, 30, 860, 430))]
    for f in WHO: p = person(f); k = 1 if p.height < 1500 and 'point' in f else 3; c = WHO[f]; L.append((p, tuple(int(v * k) for v in (c[0] - c[2] * 2.2, max(0, c[1] - c[2] * 1.6), c[0] + c[2] * 1.7, c[1] + c[2] * 2))))
    for p, b in L:
        c = p.crop(b); c = c.resize((round(c.width * 460 / c.height), 460), Image.LANCZOS)
        if x + c.width > 2100: x, y = 0, y + 470
        z.paste(c, (x, y), c); x += c.width + 6
    z.save(sys.argv[1], quality=94)
