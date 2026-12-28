"""27쪽(최초 상황평가 해설) 작은 그림 새 판(6회차, 2026-12-28): 건물 · 배치 · 자원 · 날씨가 모두 「집과 펌프차」로 비슷해 보이던 것을 갈라 놓고, 방면 칸은 26쪽 드론 영상의 네 방면 실제 장면으로.
  node tools/firstin-deck/cut/r58_exscene.mjs <폴더> sc-sizeup:0 · sc-deploy:1  →  python3 tools/firstin-deck/cut/r68_sizeup.py <폴더>
나오는 것: firstin-s-dx-<bld2|lay2|res2|sky2>-sa.webp(1:1) · firstin-s-dx-side<A|B|C|D>-ta.webp"""
import sys, math, cv2, numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
M = 'taestep/media/firstin-'; P = sys.argv[1]
def crop(a, cx, cy, w, ar, W, H):
    k = a.width / 1920; w *= k; h = w / ar; x = min(max(0, cx * k - w / 2), a.width - w); y = min(max(0, cy * k - h / 2), a.height - h)
    return ImageEnhance.Color(a.crop((round(x), round(y), round(x + w), round(y + h))).resize((W, H), Image.LANCZOS)).enhance(1.08)
def save(i, n): i.convert('RGB').save(M + 's-dx-%s.webp' % n, quality=88, method=6)
s0 = Image.open(P + '/sc-sizeup-0.png').convert('RGB'); s1 = Image.open(P + '/sc-deploy-1.png').convert('RGB')
def poly(im, pts, cx, cy, w, out=(255, 255, 255), dim=.5):      # 고른 곳만 밝게 + 테두리(좌표는 1920 기준)
    W = im.width; z = Image.new('L', (W * 2, W * 2)); f = lambda p: ((p[0] - cx + w / 2) / w * W * 2, (p[1] - cy + w / 2) / w * W * 2); q = [f(p) for p in pts]
    ImageDraw.Draw(z).polygon(q, fill=255); m = z.resize((W, W), Image.LANCZOS); d = Image.blend(im, Image.new('RGB', im.size, (13, 20, 40)), dim); r = Image.composite(im, d, m)
    l = Image.new('L', (W * 2, W * 2)); ImageDraw.Draw(l).line(q + [q[0], q[1]], fill=255, width=9, joint='curve'); r.paste(out, (0, 0), l.resize((W, W), Image.LANCZOS)); return r
# 건물: 네 층 건물만 통째로 밝게
B = [(352, 262), (490, 196), (562, 196), (562, 212), (756, 262), (756, 560), (470, 660), (352, 566)]
save(poly(crop(s0, 556, 428, 640, 1, 300, 300), B, 556, 428, 640, dim=.62), 'bld2-sa')
# 배치: 불난 건물과 바로 옆 건물의 자리
N = [(800, 336), (918, 268), (1016, 330), (1010, 520), (858, 566), (800, 520)]
a = crop(s0, 700, 430, 760, 1, 300, 300); b = poly(a, B, 700, 430, 760, dim=.62); c = poly(a, N, 700, 430, 760, dim=.62); save(Image.fromarray(np.maximum(np.array(b), np.array(c))), 'lay2-sa')
save(crop(s1, 850, 610, 400, 1, 300, 300), 'res2-sa')      # 자원: 소방차가 칸을 채우게
# 날씨: 연기가 바람에 밀리는 모습 + 바람결
w = crop(s0, 640, 210, 440, 1, 300, 300); w = Image.blend(w, Image.new('RGB', w.size, (22, 34, 66)), .3); z = Image.new('L', (1200, 1200)); g = ImageDraw.Draw(z)
for x0, x1, y, r in ((60, 700, 330, 95), (190, 900, 560, 120), (90, 620, 760, 85)):      # 끝이 말린 바람 세 줄
    q = [(x, y + 16 * math.sin((x - x0) / 95)) for x in range(x0, x1, 8)]; e = q[-1]; q += [(e[0] + r * math.sin(t), e[1] - r + r * math.cos(t)) for t in np.linspace(0, 4.3, 50)]; g.line(q, fill=255, width=34, joint='curve')
    for c in (q[0], q[-1]): g.ellipse((c[0] - 17, c[1] - 17, c[0] + 17, c[1] + 17), fill=255)
z = z.resize((300, 300), Image.LANCZOS); w.paste((10, 16, 34), (3, 4), z.filter(ImageFilter.GaussianBlur(3)).point(lambda v: v * .7)); w.paste((214, 236, 255), (0, 0), z); save(w, 'sky2-sa')
# 방면 넷: 26쪽 드론 영상
v = cv2.VideoCapture(M + 'v-orbit-h.mp4')
for n, t, cx, cy, w in (('A', .3, 1040, 575, 860), ('B', 3.4, 960, 575, 860), ('C', 7.6, 880, 560, 900), ('D', 13.2, 960, 540, 900)):
    v.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = v.read(); save(crop(Image.fromarray(f[..., ::-1]), cx, cy, w, 1.55, 460, 297), 'side%s-ta' % n)
