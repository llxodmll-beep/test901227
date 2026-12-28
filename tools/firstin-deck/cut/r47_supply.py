"""물탱크차 → 1선 펌프 급수 수관 새 판(2026-12-27 사용자 요청 「물탱크차에서 연결되어 펌프차로 들어오는 수관이 애매하게 연결이 안되어 있지 … 완성도있게」).
전에는 다른 배치의 나무 모양으로 파낸 자국이 남아 끊겨 보였다. 장면(펌프차 자리)마다 길을 따로 그리고, 결합구는 배경 그림에 있는 것을 떠서 쓰며, 그 장면의 실제 대원 · 나무 뒤로만 지나가게 한다.
  python3 r47_supply.py [시험 그림]  → firstin-s-sup5-e|d|a|r.webp   네모(예전 그림 px) = BOX
  e = 진입(펌프실 열림) · d = 배치(펌프차가 40px 아래) · a = 임무부여(문 닫힘, 차 밑으로) · r = 요청 · 지휘 · 구조(문 앞에 선 대원 뒤)"""
import os, sys, cv2, numpy as np
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/firstin-'); BOX = (1610, 640, 2060, 930); Z = 4; NM = 's-sup7-%s.webp'; TX = (18, -4); OUTK = 1.6; W, H = BOX[2] - BOX[0], BOX[3] - BOX[1]; NF = 20
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r3_fx.py'), encoding='utf-8').read(); exec(src[src.index('def spline('):src.index('def hose(')])
k = 2097.2 / 2500; PS, PX, PY = 298.8 / 446, 763.1 - 1609 * 298.8 / 446, 563.1 - 636 * 298.8 / 446
def plate(n):      # 배경을 BOX 자리로(예전 그림 px × Z)
    a = cv2.imread(M + 'g-' + n + '.jpg'); A = np.float32([[Z, 0, -BOX[0] * Z], [0, Z, (-BOX[1] - 5) * Z]]) if '-nw' not in n else np.float32([[Z * k / PS, 0, ((-120.7 - PX) / PS - BOX[0]) * Z], [0, Z * k / PS, ((-.4 - PY) / PS - BOX[1]) * Z]]); return cv2.warpAffine(a, A, (W * Z, H * Z), flags=cv2.INTER_CUBIC)
q = lambda x, y: ((x - BOX[0]) * Z, (y - BOX[1]) * Z)
def person(b, x0, y0, x1, y1):
    c = cv2.resize(b, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); (a, d), (e, f) = q(x0, y0), q(x1, y1); m = np.zeros(c.shape[:2], np.uint8); cv2.grabCut(c, m, (int(a / 2), int(d / 2), int((e - a) / 2), int((f - d) / 2)), np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_RECT); m = ((m == 1) | (m == 3)).astype(np.uint8); m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); n, l, s, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + s[1:, 4].argmax()).astype(np.float32); return cv2.GaussianBlur(cv2.resize(m, b.shape[1::-1]), (0, 0), 1.6)
def tree(b):
    h = cv2.cvtColor(b, cv2.COLOR_BGR2HSV); g = ((h[..., 0] > 24) & (h[..., 0] < 72) & (h[..., 1] > 85)).astype(np.uint8); g[:int(110 * Z)] = 0; g = cv2.morphologyEx(cv2.morphologyEx(g, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); n, l, s, _ = cv2.connectedComponentsWithStats(g); o = np.zeros(g.shape, np.float32)
    g = cv2.copyMakeBorder(g, 0, 60, 60, 60, cv2.BORDER_REPLICATE); g = cv2.morphologyEx(g, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)))[:-60, 60:-60]; n, l, s, _ = cv2.connectedComponentsWithStats(g)
    for i in range(1, n):
        if s[i, 4] > 900 * Z * Z / 4 * 2 and s[i, 1] + s[i, 3] > H * Z * .72: o[l == i] = 1
    return cv2.GaussianBlur(o, (0, 0), 1.4)
E0 = plate('entry-n-i-c11h')
# 배경의 결합구: 주황 차 · 검은 판에서 은빛만
CP = np.float32([q(*p) for p in ((1622, 802), (1633, 794), (1641, 797), (1655, 819), (1654, 825), (1646, 827), (1632, 820), (1624, 812))]); cm = np.zeros(E0.shape[:2], np.uint8); cv2.fillPoly(cm, [np.int32(CP)], 255, cv2.LINE_AA); lum = E0.max(2).astype(np.float32); cm = cv2.GaussianBlur(cm.astype(np.float32) / 255 * np.clip((cv2.GaussianBlur(lum, (0, 0), 3) - 48) / 40, 0, 1), (0, 0), 1.2)
def couple(o, dx, dy, dim=1.):
    A = np.float32([[1, 0, dx * Z], [0, 1, dy * Z]]); m = cv2.warpAffine(cm, A, E0.shape[1::-1])[..., None]; c = cv2.warpAffine(E0, A, E0.shape[1::-1]).astype(np.float32) * dim; s = cv2.GaussianBlur(cv2.warpAffine(m, np.float32([[1, 0, -3 * Z / 2], [0, 1, 5 * Z / 2]]), E0.shape[1::-1]), (0, 0), 6)[..., None] * .55
    for col, a in ((np.float32([26, 14, 16]), s), (c, m)): o[..., :3] = o[..., :3] * (1 - a) + col * a; o[..., 3:] = o[..., 3:] * (1 - a) + a
def gain(b, lit):      # 드론 조명을 받는 자리의 밝기 · 색 배율(2026-12-28): 조명 판(oimg 900,640,1000,435)을 배경에 얹은 것 ÷ 배경
    a = np.array(Image.open(M + 's-lit-%s.webp' % lit).convert('RGBA')).astype(np.float32); T = np.float32([[1000 / a.shape[1] * Z, 0, (900 - BOX[0]) * Z], [0, 435 / a.shape[0] * Z, 0]]); a[..., :3] *= a[..., 3:] / 255; a = cv2.warpAffine(a, T, (W * Z, H * Z), flags=cv2.INTER_AREA); l = a[..., [2, 1, 0]] + b * (1 - a[..., 3:] / 255); g = lambda v: cv2.GaussianBlur(v.astype(np.float32), (0, 0), 9 * Z); r = (g(l) / np.maximum(g(b), 8)).clip(1, 2.2); return r * .35 + r.mean(2, keepdims=True) * .65
ONLY = os.environ.get('ONLY', '').split()
def build(name, pts, cp, occ, clip=None, tank=True, collar=False, lit=None):
    if ONLY and name not in ONLY: return [Image.open(M + NM % name).convert('RGBA')] * NF
    c = spline(pts, 900); P = (c - BOX[:2]) * Z; seg = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]; w = 11.5; hh, ww = H * Z, W * Z
    def line(off, th, sel=None):
        L = np.zeros((hh, ww), np.uint8); r = np.int32((P + np.float32(off) * Z) * 8)
        if sel is None: cv2.polylines(L, [r], False, 255, max(1, int(th * Z)), cv2.LINE_AA, 3)
        else: [cv2.line(L, tuple(r[i]), tuple(r[i + 1]), int(255 * sel[i]), max(1, int(th * Z)), cv2.LINE_AA, 3) for i in range(len(r) - 1) if sel[i] > .02]
        return L.astype(np.float32) / 255
    B = np.zeros((hh, ww, 4), np.float32)
    def ov(o, col, a): a = a[..., None]; o[..., :3] = o[..., :3] * (1 - a) + np.float32(col) * a; o[..., 3:] = o[..., 3:] * (1 - a) + a
    ov(B, (34, 18, 20), cv2.GaussianBlur(line((-2.5, 6.5), w * .95), (0, 0), 2.6 * Z) * .62); ov(B, (30, 16, 18), cv2.GaussianBlur(line((-.8, 2.6), w), (0, 0), 1.0 * Z) * .5)
    for u in np.linspace(0, 1, 11): ov(B, np.float32([104, 92, 108]) * (1 - u ** .8) + np.float32([205, 214, 233]) * u ** .8, line((-.5 * u * 1.2, -2.2 * u), w * (1 - .86 * u)))      # 둥근 관: 아래가 어둡고 위가 밝다
    ov(B, (236, 240, 250), cv2.GaussianBlur(line((-.8, -3.0), 1.1), (0, 0), 1.2) * .55)
    for s0 in np.arange(9, seg[-1] - 6, 5.2):      # 짜임 결
        i = int(np.searchsorted(seg, s0)); d = c[min(i + 3, len(c) - 1)] - c[max(i - 3, 0)]; n = np.float32([-d[1], d[0]]) / max(1e-3, np.hypot(*d)); a, b = P[i] - n * w * .44 * Z, P[i] + n * w * .44 * Z; L = np.zeros((hh, ww), np.uint8) if s0 == 9 else L; cv2.line(L, tuple(np.int32(a * 8)), tuple(np.int32(b * 8)), 255, 2, cv2.LINE_AA, 3)
    ov(B, (150, 150, 172), cv2.GaussianBlur(L.astype(np.float32) / 255, (0, 0), 1.1) * .22)
    fr = []
    for f in range(NF):
        d = B.copy(); u = (seg / 62 - f / NF) % 1; g = np.clip(1 - np.abs(u[:-1] - .5) / .24, 0, 1) ** 1.2; ov(d, (255, 214, 120), cv2.GaussianBlur(line((-.4, -1.0), w * .46, g), (0, 0), 1.4 * Z) * .80); ov(d, (255, 250, 228), cv2.GaussianBlur(line((-.7, -2.4), w * .16, g), (0, 0), .7 * Z) * .75)
        if tank: couple(d, 1990 - 1654 + 1 + TX[0], 668 - 826 + TX[1], .92)      # 물탱크차 쪽 결합구
        if collar: g = (seg[:-1] < 9).astype(np.float32); ov(d, (58, 52, 60), line((0, .6), w * 1.28, g)); ov(d, (176, 172, 184), line((-.5, -1.4), w * .72, g)); ov(d, (236, 234, 240), cv2.GaussianBlur(line((-.8, -3.2), w * .2, g), (0, 0), 1.2))      # 소화전 쪽 금속 결합구
        if cp: couple(d, *cp)
        if lit is not None:      # 이음쇠의 푸른 밤빛을 은빛으로
            m_ = np.maximum(d[..., 3:], 1e-3); c_ = d[..., :3] / m_; y_ = c_.mean(2, keepdims=True); w_ = np.clip((lit - 1.12) / .3, 0, 1) * np.clip((185 - c_.max(2, keepdims=True)) / 60, 0, 1); d[..., :3] = (c_ * (1 - w_) + (y_ * np.float32([.90, 1.0, 1.06]) * 1.22 + 6) * w_) * d[..., 3:]
        if lit is not None: d[..., :3] = np.minimum(d[..., :3] * (1 + (lit - 1) * np.clip(1.15 - d[..., :3].max(2, keepdims=True) / np.maximum(d[..., 3:], 1e-3) / 200, .03, 1)), 250 * d[..., 3:])      # 어두운 쇠는 많이, 이미 밝은 관은 조금
        a = 1 - occ
        if clip is not None: a = a * clip
        d[..., :3] = np.where(d[..., 3:] > 1e-3, d[..., :3] / np.maximum(d[..., 3:], 1e-3), 0); d[..., 3] *= a * 255; e = d.clip(0, 255); e[..., :3] *= e[..., 3:] / 255; e = cv2.resize(e, (int(W * OUTK), int(H * OUTK)), interpolation=cv2.INTER_AREA); e[..., :3] = np.where(e[..., 3:] > .5, e[..., :3] * 255 / np.maximum(e[..., 3:], .5), 0); fr.append(Image.fromarray(e.clip(0, 255).astype(np.uint8)[..., [2, 1, 0, 3]], 'RGBA'))
    fr[0].save(M + NM % name, save_all=True, append_images=fr[1:], duration=50, loop=0, quality=86, method=4); print(name, fr[0].size, os.path.getsize(M + NM % name) // 1024, 'KB'); return fr
TK = [(1991 + TX[0], 668 + TX[1]), (2026, 684), (2032, 714), (2008, 758), (1938, 808)]; sh = lambda m, dx, dy: cv2.warpAffine(m, np.float32([[1, 0, dx * Z], [0, 1, dy * Z]]), m.shape[1::-1])
if __name__ == '__main__':
    yy, xx = np.mgrid[0:H * Z, 0:W * Z].astype(np.float32); X, Y = xx / Z + BOX[0], yy / Z + BOX[1]; pe = person(E0, 1660, 744, 1734, 890); pe = pe * (1 - np.clip((Y - 806) * .5, 0, 1) * np.clip(((1689.5 - 6 * np.clip((Y - 862) / 6, 0, 1)) - X) * 1.5 + .5, 0, 1))      # 다리 왼쪽 틈으로 수관이 보이게
    pe = pe * (1 - ((X < 1677) & (Y > 790)))      # 팔꿈치 아래 그늘이 이음쇠를 먹지 않게(2026-12-28)
    d_, a_, r_ = plate('deploy2-nw-h-c9h'), plate('assign-nw-h-c9h'), plate('request3-nw-h-c9h'); pr = person(r_, 1668, 762, 1736, 884); mx = np.maximum
    EP = (TK + [(1866, 842), (1796, 866), (1742, 873), (1704, 871), (1684, 856), (1676, 833), (1672, 809)], (17, -18), mx(pe, tree(E0))); RP = (TK + [(1872, 848), (1820, 872), (1780, 872), (1758, 852), (1753, 824)], (98, -4), mx(pr, tree(r_)))
    R = {'e': build('e', *EP),
         'd': build('d', TK[:-1] + [(1944, 812), (1872, 856), (1806, 890), (1750, 905), (1710, 906), (1690, 893), (1681, 871), (1677, 847)], (22, 21), mx(sh(pe, 5, 39), tree(d_))),
         'a': build('a', TK + [(1872, 846), (1812, 872), (1766, 875), (1740, 860), (1728, 840)], None, tree(a_), np.clip((Y - (862.5 - (X - 1700) * .36)) * 1.5, 0, 1) * 1. + (X > 1800) * (1 - np.clip((Y - (862.5 - (X - 1700) * .36)) * 1.5, 0, 1))),
         'r': build('r', *RP), 'el': build('el', *EP, lit=gain(E0, 'entry-rh')), 'rl': build('rl', *RP, lit=gain(r_, 'cmd2-rh-u'))}      # r = 대원 오른쪽 차체의 흡수구에 물린다(전에는 대원 뒤에서 끝나 끊겨 보였다)
    if len(sys.argv) > 1:
        z = Image.new('RGB', (1810, 1170))
        for i, (n, b) in enumerate((('e', E0), ('el', E0), ('rl', r_), ('r', r_))): p = Image.fromarray(b[..., ::-1]).resize((900, 580)).convert('RGBA'); p.alpha_composite(R[n][5].resize((900, 580))); z.paste(p.convert('RGB'), (i % 2 * 905, i // 2 * 585))
        z.save(sys.argv[1], quality=93)
