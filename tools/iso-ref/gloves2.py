"""맨손으로 보이던 지휘관 손을 검은 장갑으로(2026-12-31 사용자 승인 「좋아」 — 18쪽 지휘권 인수인계). 손가락 모양 · 음영은 그대로, 색만 바꾼다. 원본은 두고 -gl 판을 만든다.
동작 그림(act2)에서 손 자리를 정하고, 같은 사람이 나오는 큰 장면에는 그 자리를 찾아 똑같이 입힌다.   python3 tools/iso-ref/gloves2.py [확인용 폴더]"""
import os, sys, cv2, numpy as np
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'taestep/media/iso/')
P = {'act2-handover-u-k.webp': [[(649, 89), (658, 71), (670, 57), (690, 44), (710, 31), (716, 25), (722, 26), (724, 31), (718, 37), (710, 46), (706, 55), (705, 63), (710, 67), (715, 74), (713, 84), (704, 91), (690, 99), (676, 109), (666, 118), (661, 116), (656, 105)],
                                [(530, 404), (539, 408), (546, 418), (548, 430), (547, 439), (539, 447), (536, 440), (537, 428), (534, 416)],
                                [(776, 531), (771, 542), (769, 554), (775, 568), (786, 576), (802, 580), (809, 578), (808, 572), (802, 564), (807, 560), (808, 550), (805, 541), (796, 539), (785, 533)]],
     'act2-assign-u-k.webp': [[(570, 199), (580, 187), (598, 176), (618, 166), (638, 157), (646, 157), (647, 163), (636, 173), (625, 182), (619, 189), (627, 194), (635, 203), (635, 211), (624, 221), (610, 230), (592, 231), (586, 230), (578, 216)]],
     'act2-check-u.jpg': [[(588, 397), (599, 394), (614, 398), (622, 409), (620, 423), (612, 436), (604, 449), (591, 456), (575, 452), (565, 446), (563, 441), (569, 429), (572, 416), (577, 404)]],
     'act2-sizeup-u.jpg': [[(373, 467), (370, 480), (373, 492), (382, 501), (392, 503), (401, 498), (403, 490), (400, 480), (394, 474), (382, 467)]]}
WIDE = {'scene-handover-h-u-k-b8.webp': 'act2-handover-u-k.webp', 'g-handover-h-u-k-b8.webp': 'act2-handover-u-k.webp', 'g-assign-h-u-k.webp': 'act2-assign-u-k.webp'}
rd = lambda n: np.asarray(Image.open(M + n).convert('RGB')).astype(np.float32)
def mask(sh, q, A=None):      # 네 배로 그려 부드럽게
    q = np.float32(q); q = q if A is None else q * A[0] + A[1:]
    z = np.zeros((sh[0] * 4, sh[1] * 4), np.uint8); cv2.fillPoly(z, [np.int32((q + .5) * 4)], 255); return cv2.resize(z, (sh[1], sh[0]), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
def glove(f, a, k=1.):
    r = cv2.GaussianBlur(a, (0, 0), 2.2 * k); a = np.clip((r - .5) * 3.2 * k + .5, 0, 1); a = cv2.GaussianBlur(a, (0, 0), .8 * k)      # 모서리를 둥글린다
    y = f @ np.float32([.3, .55, .15]); p = np.percentile(y[a > .8], [4, 30, 70, 98]); p = np.maximum.accumulate(p + np.float32([0, 1, 2, 3])); n = np.interp(y, p, [7, 22, 40, 74])[..., None] * np.float32([.97, .98, 1.05])
    m = f.mean(2, keepdims=True); sat = (f.max(2) - f.min(2))[..., None]; h = cv2.GaussianBlur(cv2.dilate((a > .3).astype(np.float32), np.ones((9, 9)) if k == 1 else np.ones((3, 3))), (0, 0), 1.2 * k)[..., None] * np.clip((62 - sat) / 20, 0, 1)      # 둘레에 남은 옅은 살색 기운을 뺀다
    f = f * (1 - h) + (m + (f - m) * .15) * h; a = a[..., None]; return f * (1 - a) + n * a
def save(f, n, d=M):
    b, e = n.rsplit('.', 1); Image.fromarray(f.clip(0, 255).round().astype(np.uint8)).save(d + b + '-gl.' + e, **({'quality': 93, 'subsampling': 0} if e == 'jpg' else {'quality': 94, 'method': 6}))
if __name__ == '__main__':
    src = {n: rd(n) for n in P}
    for n, L in P.items():
        f = src[n]
        for q in L: f = glove(f, mask(f.shape, q))
        save(f, n)
    g = lambda i: cv2.cvtColor(i.astype(np.uint8), cv2.COLOR_RGB2GRAY)
    for n, s in WIDE.items():
        f = rd(n); G = g(f); T = g(src[s]); h, w = T.shape; best = max(((cv2.minMaxLoc(cv2.matchTemplate(G, cv2.resize(T[int(h * .02):int(h * .8), int(w * .2):int(w * .8)], None, fx=z, fy=z, interpolation=cv2.INTER_AREA), cv2.TM_CCOEFF_NORMED))[1::2], z) for z in np.linspace(.18, .3, 25)), key=lambda t: t[0][0])
        (v, (x, y)), z = best; A = (z, x - int(w * .2) * z, y - int(h * .02) * z); print(n, round(v, 3), round(z, 3), [round(i) for i in A[1:]])
        if v < .8: continue
        for q in P[s]: f = glove(f, mask(f.shape, q, A), .55)
        save(f, n)
    # 74쪽 「조명 · 이양」 두 지휘관(2026-12-31 사용자 요청): 원본에서 손만 칠하고, 보기용 판에는 손 둘레만 옮긴다
    LIT = [[(576.5, 153), (579, 151), (583, 148.3), (587, 145.4), (590, 144.8), (591.3, 147.3), (588.3, 150.6), (585.3, 153), (587.8, 154.4), (588, 158), (586.4, 160.8), (583, 161.4), (580, 162.8), (577, 160.5), (576, 157)],
           [(601.6, 252.3), (607, 254), (612.8, 251.6), (613.4, 257), (611, 261), (607, 263.8), (603, 262.2), (600.8, 257)]]
    z = 4; b = Image.open(M + '../firstin-s-lit-hand-w-u.webp').convert('RGBA'); b = b.crop(b.getchannel('A').point(lambda v: 255 if v > 12 else 0).getbbox()); o = Image.open(M + 't-firstin-s-lit-hand-w-u.webp').convert('RGBA'); f = np.asarray(o).astype(np.float32).copy()
    for q in LIT:
        q = np.float32(q); x0, y0 = (q.min(0) - 9).astype(int); x1, y1 = (q.max(0) + 9).astype(int); c = np.asarray(b.convert('RGB').crop((x0, y0, x1, y1)).resize(((x1 - x0) * z, (y1 - y0) * z), Image.BICUBIC)).astype(np.float32); g_ = glove(c, mask(c.shape, (q - (x0, y0)) * z))
        d = np.zeros((b.height, b.width, 3), np.float32); d[y0:y1, x0:x1] = cv2.resize(g_ - c, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); f[..., :3] += cv2.resize(d, o.size, interpolation=cv2.INTER_AREA)
    Image.fromarray(f.clip(0, 255).round().astype(np.uint8)).save(M + 't-firstin-s-lit-hand-w-u-gl.webp', quality=94, method=6, exact=True)
