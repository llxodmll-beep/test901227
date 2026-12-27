"""40쪽 선택 상자의 그림(2026-12-27 사용자 요청 「글과 함께 미니어처를 넣어 주면 고르기 쉽다」): 장면 바탕 둘(firstin-s-ch-bg-a|b) + 얻는 것 · 감수할 것 작은 그림 넷(firstin-s-ch-a1|a2|b1|b2). 사람 · 차 · 물줄기는 교안에서 움직이는 조각을 얹는다."""
import os
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance, ImageSequence
M = os.path.dirname(os.path.abspath(__file__)) + '/../../../taestep/media/firstin-'; O = lambda n: Image.open(M + n).convert('RGBA')
P = O('g-entry-nw-h-c9h.jpg'); D = P.copy(); D.alpha_composite(O('s-door-out-a.webp'), (790, 620))
def fr(n, i): a = Image.open(M + n); a.seek(i); return a.convert('RGBA')
def crop(im, b, size, blur=0, dim=1.): a = im.crop(b).resize(size, Image.LANCZOS); a = a.filter(ImageFilter.GaussianBlur(blur)) if blur else a.filter(ImageFilter.UnsharpMask(2, 90, 2)); return ImageEnhance.Brightness(a).enhance(dim)
def rnd(a, r): m = Image.new('L', (a.width * 4, a.height * 4)); ImageDraw.Draw(m).rounded_rectangle((0, 0, m.width - 1, m.height - 1), r * 4, 255); a.putalpha(m.resize(a.size, Image.LANCZOS)); return a
def put(a, p, w, x, y): p = p.crop(p.getbbox()); p = p.resize((w, round(p.height * w / p.width)), Image.LANCZOS); a.alpha_composite(p, (x, y)) if x >= 0 and y >= 0 else a.alpha_composite(p, (max(x, 0), max(y, 0)), (max(-x, 0), max(-y, 0)))
def save(a, n): rnd(a, 20 if a.width > 400 else 18).save(M + 's-ch-%s.webp' % n, quality=92, method=6); print(n, a.size)
save(crop(D, (672, 648, 1012, 763), (1064, 360), 2.4, .82), 'bg-a')
save(crop(P, (230, 560, 540, 665), (1064, 360), 7, .62), 'bg-b')
a = crop(P, (690, 215, 830, 355), (224, 224), 1.6, .8); put(a, O('s-roofman2.png'), 132, 46, 20); save(a, 'a1')
t = O('s-tent4-dl.png'); bg = lambda: crop(P, (120, 640, 260, 780), (224, 224), 6, .55)
a = bg(); f = fr('s-winfire2f.webp', 12); put(a, f, 190, 74, -4); put(a, t, 178, 4, 52); f2 = fr('s-winfire2f.webp', 30); put(a, f2, 96, 132, 120); save(a, 'a2')
a = bg(); put(a, t, 200, 12, 26); save(a, 'b1')
a = crop(P, (728, 362, 868, 502), (224, 224), 0, .95); w = 224 / 140; f = fr('s-winfire2f.webp', 20); f = f.crop(f.getbbox()); put(a, f, 146, int((746 - 728) * w), 224 - 96); save(a, 'b2')
