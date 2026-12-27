"""40쪽 선택 상자의 「감수할 것」 불 — 멈춘 그림 → 실제로 타오르는 그림(2026-12-27 사용자 요청 「불도 뭔가 싸구려 같아 … 화염도 움직이게 고퀄로」).
  → firstin-s-ch-a3.webp(의료소로 번지는 불) · ch-b3.webp(3층에서 4층으로 오르는 불). 41장 되풀이, 불빛이 천막 · 벽에 어른거린다"""
import os, numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance
M = os.path.dirname(os.path.abspath(__file__)) + '/../../../taestep/media/firstin-'; W = 336; N = 41; O = lambda n: Image.open(M + n).convert('RGBA'); P = O('g-entry-nw-h-c9h.jpg')
def seq(n):
    a = Image.open(M + n); L = []
    for i in range(a.n_frames): a.seek(i); L.append(a.convert('RGBA').copy())
    b = [x.getbbox() for x in L]; b = (min(q[0] for q in b), min(q[1] for q in b), max(q[2] for q in b), max(q[3] for q in b)); return [np.array(x.crop(b)).astype(np.float32) / 255 for x in L]
def loop(L, off=0): return [L[(i + off) % N] if i >= 8 else L[(i + off) % N] for i in range(N)]
F = seq('s-winfire2f.webp'); K = seq('s-smokev.webp'); nF = len(F)
def at(L, i, k):      # 되풀이 이음새를 섞는다
    n = len(L); a = L[(i + k) % n]; return a
def lay(c, s, w, x, y, a=1., foot=.16, tint=None, flip=False):
    im = Image.fromarray((s.clip(0, 1) * 255).astype(np.uint8), 'RGBA'); im = im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im; h = round(im.height * w / im.width); im = im.resize((w, h), Image.LANCZOS); q = np.array(im).astype(np.float32) / 255; q[..., 3] *= a * np.clip((h - np.arange(h)) / (h * foot + 1e-3), 0, 1)[:, None] * np.clip(np.minimum(np.arange(w), w - 1 - np.arange(w)) / (w * .06), 0, 1)
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, W)
    if x1 > x0 and y1 > y0: q = q[y0 - y:y1 - y, x0 - x:x1 - x]; c[y0:y1, x0:x1] = c[y0:y1, x0:x1] * (1 - q[..., 3:]) + q[..., :3] * q[..., 3:]
def glow(c, cx, cy, r, a, m=None):
    yy, xx = np.mgrid[0:W, 0:W]; g = np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2. * r * r))[..., None] * a; g = g if m is None else g * m; col = np.float32([1., .46, .12]); c[:] = 1 - (1 - c) * (1 - col * g)
arr = lambda im: np.array(im.convert('RGB')).astype(np.float32) / 255
def flick(i, s): t = 2 * np.pi * i / N; return .82 + .1 * np.sin(3 * t + s) + .08 * np.sin(7 * t + 2 * s)
def end(L, n):
    m = Image.new('L', (W * 4, W * 4)); ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 4 - 1, W * 4 - 1), 26 * 4, 255); m = m.resize((W, W), Image.LANCZOS); fr = []
    for i in range(N):      # 끝 8장을 앞 장면과 섞어 끊김 없이 잇는다
        c = L[i + 8] if i < N - 8 else L[i + 8] * (1 - (i - N + 9) / 9) + L[i + 8 - N] * ((i - N + 9) / 9); im = Image.fromarray((c.clip(0, 1) * 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(1.2, 50, 2)); im.putalpha(m); fr.append(im)
    fr[0].save(M + 's-ch-%s.webp' % n, save_all=True, append_images=fr[1:], duration=66, loop=0, quality=82, method=4); print(n, os.path.getsize(M + 's-ch-%s.webp' % n) // 1024, 'KB'); return fr
def a3():
    b = arr(ImageEnhance.Brightness(P.crop((120, 640, 260, 780)).resize((W, W), Image.LANCZOS).filter(ImageFilter.GaussianBlur(7))).enhance(.50)); t = O('s-tent4-dl.png'); t = t.crop(t.getbbox()); tw = 256; t = np.array(t.resize((tw, round(t.height * tw / t.width)), Image.LANCZOS)).astype(np.float32) / 255; L = []
    for i in range(N + 8):
        c = b.copy(); f = flick(i, 0); lay(c, at(K, i, 5), 250, 92, -96, .85, .05); glow(c, 258, 150, 92, .75 * f); lay(c, at(F, i, 22), 200, 146, 8, .96, .1, flip=True); lay(c, at(F, i, 0), 236, 128, 40, 1, .12)
        tt = t.copy(); hh, ww = t.shape[:2]; g = np.clip((np.arange(ww) / ww - .30) / .7, 0, 1)[None, :, None] * .62 * f; tt[..., :3] = 1 - (1 - tt[..., :3]) * (1 - np.float32([1, .42, .10]) * g * (.35 + .65 * tt[..., :3])); x, y = 2, W - hh - 6; q = tt[:min(hh, W - y)]; c[y:y + len(q), x:x + ww] = c[y:y + len(q), x:x + ww] * (1 - q[..., 3:]) + q[..., :3] * q[..., 3:]
        lay(c, at(F, i, 37), 142, 214, 206, 1, .10); glow(c, 300, 300, 60, .35 * f); L.append(c)
    return end(L, 'a3')
def b3():
    b = arr(P.crop((728, 352, 878, 502)).resize((W, W), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2))) * .80; L = []
    for i in range(N + 8):
        c = b.copy(); f = flick(i, 2); lay(c, at(K, i, 0), 230, 62, -112, .9, .05); glow(c, 122, 210, 100, .62 * f); lay(c, at(F, i, 40), 120, 52, 10, .62, .35, flip=True); lay(c, at(F, i, 12), 148, 24, 206 - round(F[0].shape[0] * 148 / F[0].shape[1]), .98, .05); L.append(c)
    return end(L, 'b3')
if __name__ == '__main__':
    import sys
    A = a3(); B = b3()
    if len(sys.argv) > 1:
        z = Image.new('RGB', (W * 5, W * 2), (20, 32, 60))
        for j, L in enumerate((A, B)):
            for i, k in enumerate((0, 9, 18, 27, 36)): z.paste(L[k], (i * W, j * W), L[k])
        z.save(sys.argv[1], quality=92)
