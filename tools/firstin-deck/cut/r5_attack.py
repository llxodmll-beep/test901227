# 33쪽 급수(2026-12-26 사용자 요청): 1선 펌프 → 관창 — 문 앞에서 방수조 2명이 관창을 잡고 진입 대기. 펌프에서 온 호스가 대원이 쥔 호스와 한 줄로 이어진다
#   python3 -I tools/firstin-deck/cut/r5_attack.py [확인 그림]
#   → firstin-s-atkcrew.webp(문 앞 방수조) · firstin-s-atk.webp(호스, 물이 흐름) · firstin-s-lens-atk.webp(돋보기)   ※ 좌표 = 예전 좌표(1920 기준)
import cv2, numpy as np, sys
from PIL import Image
D = 'taestep/media/firstin-'; kw = 2500 / 3130; Z = 3; R = (1240, 590, 1690, 990); W, H = (R[2] - R[0]) * Z, (R[3] - R[1]) * Z; G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
def crop(n):
    im = cv2.imread(D + 'g-%s-nw-h-c2.jpg' % n); A = np.float32([[Z / kw, 0, (290 - R[0]) * Z], [0, Z / kw, (-205 - R[1]) * Z]]); a = cv2.warpAffine(im, A, (W, H), flags=cv2.INTER_CUBIC); return np.clip(a.astype(np.float32) * 1.45 - G(a, 3.2).astype(np.float32) * .45, 0, 255)
dep, base = crop('deploy2'), crop('cmd0'); P = lambda L: np.float32([((x - R[0]) * Z, (y - R[1]) * Z) for x, y in L])
g_ = lambda a: G(cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32), 1.5); tp = g_(dep)[60:222, 170:520]; rs = cv2.matchTemplate(g_(base)[20:262, 120:570], tp, cv2.TM_CCOEFF_NORMED); _, cc, _, (mx, my) = cv2.minMaxLoc(rs); dx, dy = 50 - mx, 40 - my; print('문 맞춤', round(cc, 3), dx, dy)      # 두 그림의 출입문 자리를 맞춘다
base = cv2.warpAffine(base.astype(np.float32), np.float32([[1, 0, dx], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
# 현장지휘관: 바탕에 구워진 예전 조각은 손과 헬멧 사이가 메워져 있다 → 둘레를 옆 길바닥으로 메우고 온전한 조각을 같은 자리에 놓는다(2026-12-26)
def piece(n, f, x, y): t = cv2.imread('taestep/media/iso/%s.png' % n, -1).astype(np.float32); t[..., :3] *= t[..., 3:] / 255; return cv2.warpAffine(t, np.float32([[f, 0, x], [0, f, y]]), (W, H), flags=cv2.INTER_CUBIC).clip(0, 255)
def seat():                                                                       # 예전 조각이 놓인 배율 · 자리(머리 · 어깨로 맞춤)
    t = cv2.imread('taestep/media/iso/s-back-cmdr-cd.png', -1).astype(np.float32); b = (0,)
    for f in np.arange(1.16, 1.42, .01): p = cv2.resize(t, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)[:int(200 * f)]; q_ = cv2.matchTemplate(dep[540:1000, 60:640], p[..., :3], cv2.TM_CCORR_NORMED, mask=np.dstack([(p[..., 3] > 200).astype(np.float32)] * 3)); q_[~np.isfinite(q_)] = 0; _, v, _, l = cv2.minMaxLoc(q_); b = max(b, (v, f, l[0] + 60, l[1] + 540))
    return b
sc_, cf, cx_, cy_ = seat(); print('지휘관 자리', sc_, cf, cx_, cy_); old, cnew = piece('s-back-cmdr-cd', cf, cx_, cy_), piece('s-back-cmdr-ed', cf, cx_, cy_)
ring = G(cv2.dilate((old[..., 3] > 40).astype(np.float32), np.ones((17, 17))), 1.5)[..., None]; YY, XX = np.mgrid[0:H, 0:W].astype(np.float32); mid = cx_ + 135 * cf * 1.0; lf = cv2.remap(dep, XX - 125, YY + 38, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); rt = cv2.remap(dep, XX + 165, YY - 32, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); k__ = np.clip((XX - mid) / 30 + .5, 0, 1)[..., None]
dlens = dep * (1 - ring) + (lf * (1 - k__) + rt * k__) * ring; ca = cnew[..., 3:] / 255; dlens = dlens * (1 - ca) + cnew[..., :3]
def poly(L, b): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(P(L) * 16)], 255, cv2.LINE_AA, 4); return G(m.astype(np.float32) / 255, b)
patch = poly([(1296, 668), (1418, 668), (1418, 792), (1380, 792), (1372, 784), (1346, 783), (1336, 790), (1296, 790), (1270, 782), (1270, 738), (1296, 730)], 4)                          # 서 있던 대원 2명 자리 → 빈 출입문
cmdr = cv2.ellipse(np.zeros((H, W), np.uint8), tuple(np.int32(P([(1349, 806)])[0])), (19 * Z, 20 * Z), 0, 0, 360, 255, -1).astype(np.float32) / 255; cmdr = np.maximum(G(cmdr, 1.5), poly([(1290, 806), (1330, 800), (1330, 830), (1290, 830)], 2))
# 방수조(레퍼런스 미니어처): 관창을 쥔 앞사람 + 호스를 받치는 뒷사람. 꼬리는 잘라 내고 새 호스로 잇는다
t = np.asarray(Image.open(D + 's-team-d.png' if __import__('os').path.exists(D + 's-team-d.png') else D + 's-team.png').convert('RGBA')).astype(np.float32); th, tw = t.shape[:2]; BX, BY, BW = 1312, 668, 176; s = BW / tw
yy, xx = np.mgrid[0:th, 0:tw].astype(np.float32); u, v = xx * 1.5 * 656 / tw, yy * 1.5 * 448 / th; t[..., 3] *= 1 - np.clip((u - 812) / 4, 0, 1) * ((v > 325) & (v < 410) & (u > 812) & (v < 440 - (u - 812) * .0)) * (1 - ((u < 846) & (v > 404)))
t[..., 3] *= 1 - ((u > 185) & (u < 235) & (v > 280) & (v < 316) & (t[..., :3].min(2) > 165)); t[..., :3] *= t[..., 3:] / 255; T = cv2.warpAffine(G(t, max(.1, .3 / (s * Z))), np.float32([[s * Z, 0, (BX - R[0]) * Z], [0, s * Z, (BY - R[1]) * Z]]), (W, H), flags=cv2.INTER_AREA); Ta = T[..., 3] / 255 * (1 - cmdr); q = lambda U, V: (BX + U / 1.5 * tw / 656 * s, BY + V / 1.5 * th / 448 * s)
sh = np.zeros((H, W), np.uint8)
for U, V, a in ((150, 655, 13), (490, 662, 12), (590, 566, 12), (845, 550, 11)): x, y = P([q(U, V)])[0]; cv2.ellipse(sh, (int(x + 6), int(y + 2)), (a * Z, 4 * Z), -6, 0, 360, 255, -1)
sh = G(sh.astype(np.float32) / 255, 5) * .5 * (1 - cmdr); crew = dep * (1 - (patch * (1 - cmdr))[..., None]) + base * (patch * (1 - cmdr))[..., None]; crew = crew * (1 - sh[..., None]) + np.float32([34, 20, 22]) * sh[..., None]; crew = crew * (1 - Ta[..., None]) + T[..., [2, 1, 0]] * ((1 - cmdr)[..., None])
al = np.clip(np.maximum.reduce([patch, sh * 2, Ta]), 0, 1) ; al = np.where(al > .02, np.maximum(al, 0), 0)
# 호스: 펌프 방수구(왼쪽 아래 결합구) → 차 앞을 돌아 → 방수조 뒷사람이 쥔 호스
E0, E1 = (1441.6, 726.6), (1434.5, 724.0);                                 # 뒷사람 장갑 속까지 들어가 이음매가 보이지 않는다
PT = np.float32([(1634, 858), (1634, 884), (1624, 916), (1588, 944), (1530, 954), (1478, 938), (1446, 900), (1434, 856), (1441, 812), (1459, 772), (1462, 750), (1457, 735), (1449.5, 729.2), E0, E1])
def spline(p, n=60):
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); o = []
    for i in range(1, len(p) - 2):
        for k in np.linspace(0, 1, n, endpoint=False): a, b, c, d = p[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * k + (2 * a - 5 * b + 4 * c - d) * k * k + (3 * b - a - 3 * c + d) * k ** 3))
    return np.float32(o + [p[-2]])
gl_ = ((T[..., 3] > 200) & (T[..., :3].max(2) < 96)).astype(np.uint8); bx_ = np.zeros((H, W), np.uint8); (ax, ay), (bx1, by1) = P([(1426, 716), (1443, 731)]); bx_[int(ay):int(by1), int(ax):int(bx1)] = 1; gl_ = cv2.morphologyEx(gl_ & bx_, cv2.MORPH_CLOSE, np.ones((9, 9))); n_, lb, st_, _ = cv2.connectedComponentsWithStats(gl_); glove = G((lb == 1 + np.argmax(st_[1:, 4])).astype(np.float32), .7)
c = spline(PT); C = P(c); seg = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]; tn = np.gradient(C, axis=0); tn /= np.linalg.norm(tn, axis=1, keepdims=True) + 1e-6; nr = np.c_[-tn[:, 1], tn[:, 0]]; WD = np.interp(seg, [0, seg[-1] * .5, seg[-1]], [8.0, 7.6, 28 / 1.5 * tw / 656 * s * 1.06]) * Z
def ln(off, k, sel=None, sc=1.):
    L = np.zeros((H, W), np.uint8); r = np.int32((C + nr * (WD * off)[:, None]) * 8); [cv2.line(L, tuple(r[i]), tuple(r[i + 1]), 255, max(1, int(round(WD[i] * k))), cv2.LINE_AA, 3) for i in range(len(r) - 1) if sel is None or sel[i]]; return L.astype(np.float32) / 255
class Lay:                                                                        # 알파 곱한 값으로 쌓는 판
    def __init__(s): s.a = np.zeros((H, W, 4), np.float32)
    def add(s, col, m): m = m[..., None]; s.a[..., :3] = s.a[..., :3] * (1 - m) + np.float32(col) * m; s.a[..., 3:] = s.a[..., 3:] * (1 - m) + m
B = Lay(); body = ln(0, 1); up = -np.sign(nr[:, 1]); up[up == 0] = 1; WDs = WD.copy(); lit = lambda o: o * up
shd = np.roll(np.roll(ln(0, 1.15), 5 * Z // 2, 0), 2, 1); B.add((20, 18, 34), G(shd, 5) * .55); B.add((92, 78, 84), G(ln(0, 1.18), .6)); B.add((176, 160, 164), body); B.add((142, 126, 134), G(ln(lit(-.27), .34), 1.2) * .75 * body); B.add((212, 198, 200), G(ln(lit(.14), .42), 1.6) * .9 * body); B.add((240, 230, 230), G(ln(lit(.24), .13), .9) * .85 * body)
wv = np.zeros((H, W), np.uint8); st = np.arange(0, seg[-1], 1.35)
for i, d in enumerate(st):                                                        # 천 겉감의 짜임
    j = int(np.searchsorted(seg, d)); j = min(j, len(C) - 1); h = WD[j] * .46; a, b = C[j] + nr[j] * h + tn[j] * 2.4, C[j] - nr[j] * h - tn[j] * 2.4; cv2.line(wv, tuple(np.int32(a * 8)), tuple(np.int32(b * 8)), 255, 1, cv2.LINE_AA, 3)
B.add((112, 98, 106), wv.astype(np.float32) / 255 * .30 * body)
def coup(d, L=9., big=1.34):                                                      # 금속 결합구: 몸통 + 홈 세 줄 + 반짝임
    for a, b, k, col in ((-L / 2, L / 2, big + .16, (44, 46, 58)), (-L / 2 + .5, L / 2 - .5, big, (150, 156, 172)), (-L / 2 + 1.1, -L / 2 + 2.3, big + .14, (196, 202, 216)), (L / 2 - 2.3, L / 2 - 1.1, big + .14, (196, 202, 216)), (-.7, .7, big + .10, (112, 118, 134))):
        i0, i1 = [int(np.clip(np.searchsorted(seg, d + e), 0, len(C) - 1)) for e in (a, b)]; p = [C[i0] + nr[i0] * WD[i0] * k / 2, C[i1] + nr[i1] * WD[i1] * k / 2, C[i1] - nr[i1] * WD[i1] * k / 2, C[i0] - nr[i0] * WD[i0] * k / 2]; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(np.float32(p) * 16)], 255, cv2.LINE_AA, 4); B.add(col, G(m.astype(np.float32) / 255, .5))
    i0, i1 = [int(np.clip(np.searchsorted(seg, d + e), 0, len(C) - 1)) for e in (-L / 2 + 1, L / 2 - 1)]; m = np.zeros((H, W), np.uint8); a, b = [C[i] + nr[i] * WD[i] * .26 * up[i] for i in (i0, i1)]; cv2.line(m, tuple(np.int32(a)), tuple(np.int32(b)), 255, 3, cv2.LINE_AA); B.add((250, 252, 255), G(m.astype(np.float32) / 255, 1) * .9)
coup(5.5, 11, 1.42); coup(seg[-1] * .47, 11, 1.32)
# 펌프 쪽 방수구: 둥근 받침(플랜지)
x, y = C[0]; m = np.zeros((H, W), np.uint8); cv2.ellipse(m, (int(x), int(y)), (int(7.4 * Z), int(5.6 * Z)), 0, 0, 360, 255, -1, cv2.LINE_AA); F_ = Lay(); F_.add((40, 42, 54), m / 255.); m[:] = 0; cv2.ellipse(m, (int(x), int(y - 1)), (int(6.1 * Z), int(4.4 * Z)), 0, 0, 360, 255, -1, cv2.LINE_AA); F_.add((170, 176, 190), m / 255.); a = B.a[..., 3:]; B.a = B.a + F_.a * (1 - a)
fr = []; big = []; N = 14
for f in range(N):
    L = Lay(); L.a = B.a.copy(); w = (seg / 62 - f / N) % 1; ok = (seg > 13) & (np.abs(seg - seg[-1] * .47) > 8); g = ln(0, .42, ((w < .30) & ok)[:-1]); L.add((112, 204, 246), G(g, 2.2) * .72 * body); L.add((226, 248, 255), G(ln(lit(.05), .14, ((w > .07) & (w < .24) & ok)[:-1]), 1.0) * .85 * body); L.a *= ((1 - cmdr) * (1 - glove))[..., None]; big.append(L.a)
b0 = np.argwhere(big[0][..., 3] > .01); (r0, c0), (r1, c1) = b0.min(0), b0.max(0) + 1; r0, c0 = r0 // Z * Z, c0 // Z * Z; r1, c1 = -(-r1 // Z) * Z, -(-c1 // Z) * Z
def pil(a, sc): p = cv2.resize(a, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA); al_ = p[..., 3:]; return Image.fromarray(np.dstack([np.where(al_ > .003, p[..., :3] / np.maximum(al_, .003), 0), al_ * 255]).clip(0, 255).astype(np.uint8), 'RGBA')
fr = [pil(a[r0:r1, c0:c1], 1.5 / Z) for a in big]; fr[0].save(D + 's-atk-b.webp', save_all=True, append_images=fr[1:], duration=62, loop=0, quality=88, method=4); print('ATKBOX', (R[0] + c0 / Z, R[1] + r0 / Z, (c1 - c0) / Z, (r1 - r0) / Z), fr[0].size)
# 장면에 얹는 방수조(s-atkcrew.webp)는 바뀐 것이 없어 그대로 쓴다
bx = (1296, 652, 1504, 846); o = []
am = cv2.dilate((np.maximum(old[..., 3], cnew[..., 3]) > 10).astype(np.float32), np.ones((25, 25))); am = G(am, 2)[..., None]; keep = np.maximum(sh, Ta)[..., None] * (1 - ca); full = crew * (1 - am) + (dlens * (1 - keep) + crew * keep) * am
for a in big: v = full * (1 - a[..., 3:]) + a[..., [2, 1, 0]]; v = v[(bx[1] - R[1]) * Z:(bx[3] - R[1]) * Z, (bx[0] - R[0]) * Z:(bx[2] - R[0]) * Z]; o.append(Image.fromarray(v.clip(0, 255).astype(np.uint8)[..., ::-1]))
o[0].save(D + 's-lens-atk-b.webp', save_all=True, append_images=o[1:], duration=62, loop=0, quality=86, method=4); print('돋보기', o[0].size)
if len(sys.argv) > 1: v = full * (1 - big[3][..., 3:]) + big[3][..., [2, 1, 0]]; cv2.imwrite(sys.argv[1], v.clip(0, 255))
