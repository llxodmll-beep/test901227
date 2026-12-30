"""40쪽 선택 상자의 작은 불 그림(s-ch-a3 · b3 · ev4 · ev5)을 계산한 불로(2026-12-30).  python3 choice.py <나올 폴더>"""
import sys, os, numpy as np, cv2, refire, firecut
from PIL import Image
F = np.float32; M = refire.M_; O = sys.argv[1]; c_ = lambda a: np.clip(a, 0, 1)
def fr(n):
    i = Image.open(M + n + '.webp'); r = []; d = []
    for k in range(getattr(i, 'n_frames', 1)): i.seek(k); r.append(np.asarray(i.convert('RGBA')).copy()); d.append(i.info.get('duration') or 70)
    return r, d
def sv(L, d, n): I = [Image.fromarray(a) for a in L]; I[0].save('%s/firstin-%s.webp' % (O, n), save_all=True, append_images=I[1:], duration=d, loop=0, quality=84, method=6); print(n, len(I), os.path.getsize('%s/firstin-%s.webp' % (O, n)))
def lay(im, s, A):      # s(RGBA) 를 A 로 옮겨 얹기
    s = s.astype(F) / 255; al = s[..., 3:]; r = c_(cv2.warpAffine(np.dstack([s[..., :3] * al, al]), F(A), im.shape[1::-1], flags=cv2.INTER_AREA)); return im * (1 - r[..., 3:]) + r[..., :3]
win, wd = fr('s-simwin-a'); mini, md = fr('s-simmini-a')
P = np.asarray(Image.open(M + 'g-cmd-n-i-c9h-k.webp').convert('RGB')).astype(F) / 255
# b3: 3층 창 — 새 불 · 연기가 다 보이게 조금 넓게
x0, y0, w = 1120, 352, 260; W = 201; z = W / w; T = F([[z, 0, -x0 * z], [0, z, -y0 * z]]); bg = cv2.warpAffine(cv2.GaussianBlur(P, (0, 0), .5), T, (W, W), flags=cv2.INTER_AREA); b = firecut.SC['win']['b']; s = (b[2] - b[0]) / win[0].shape[1]
A3, _ = fr('s-ch-a3-k'); al = A3[0][..., 3]; B3 = []
for f in win: q = lay(bg.copy(), f, [[s * z, 0, (b[0] - x0) * z], [0, s * z, (b[1] - y0) * z]]); B3.append(np.dstack([(c_(q) * 255).astype(np.uint8), al]))
sv(B3, wd, 's-ch-b3-sim')
# a3: 의료소 뒤 · 옆으로 다가온 불
D = cv2.GaussianBlur(P[560:760, 500:700], (0, 0), 6) * .5; D = cv2.resize(D, (W, W)); D = D.mean(2, keepdims=True) * F([.62, .60, .74]); t = Image.open(M + 's-tent4-dl.png').convert('RGBA'); t = t.crop(t.getbbox()); k = 158 / t.width; ta = np.asarray(t); A = []
mh, mw = mini[0].shape[:2]; k2 = 205 / mh
for f in mini: q = D.copy(); q += np.exp(-((np.arange(W) - 165) / 60.) ** 2)[None, :, None] * F([.28, .13, .02]); q = lay(q, f, [[k2, 0, 150 - mw * k2 / 2], [0, k2, 198 - mh * k2]]); q = lay(q, ta, [[k, 0, 2], [0, k, 42]]); q = lay(q, mini[(len(A) + 23) % len(mini)], [[k2 * .5, 0, 170 - mw * k2 / 4], [0, k2 * .5, 203 - mh * k2 / 2]]); A.append(np.dstack([(c_(q) * 255).astype(np.uint8), al]))
sv(A, md, 's-ch-a3-sim')
# ev4 · ev5: 옛 불꽃 자리만 새 불 장면으로(물줄기 · 덮개는 그대로)
new, nd = fr('s-lens-simev-a'); old = np.asarray(Image.open(M + 's-lens-ev.webp').convert('RGB'))[..., ::-1].copy(); r0 = new[0].shape[1] / old.shape[1]
def org(a): h = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2HSV); return ((h[..., 0] < 26) & (h[..., 1] > 105) & (h[..., 2] > 120)).astype(np.uint8)
for n in ('s-ch-ev4-k', 's-ch-ev5'):
    L, d = fr(n); A_, c = refire.reg(L[0][..., 2::-1].copy(), old); print(n, c, A_); R = []; T = A_ @ np.vstack([[1 / r0, 0, 0], [0, 1 / r0, 0], [0, 0, 1]]); n0 = org(L[0]).sum()
    for i, a in enumerate(L):
        m = cv2.dilate(org(a), np.ones((9, 9), np.uint8)); v = cv2.warpAffine(new[(i * 2) % len(new)], T, a.shape[1::-1], flags=cv2.INTER_CUBIC); o = org(a).sum() / n0; x = a[..., :3].astype(int); wat = ((x.min(2) > 165) & (x.max(2) - x.min(2) < 45)).astype(np.uint8); wat = cv2.morphologyEx(wat, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)) if 'ev5' in n else wat; m = m | (cv2.dilate(org(v), np.ones((3, 3), np.uint8)) if o > .8 else 0); m = cv2.GaussianBlur((m * (1 - wat)).astype(F), (0, 0), 2)[..., None]; q = a[..., :3] * (1 - m) + v[..., :3] * m; R.append(np.dstack([q.clip(0, 255).astype(np.uint8), a[..., 3]]))
    sv(R, d, n.replace('-k', '') + '-sim')
