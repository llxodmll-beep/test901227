# 32쪽 급수(2026-12-25 사용자 요청 "소방차 문 열고 보수구 연결까지 디테일"): 1선 펌프의 펌프실 문이 열리고 조작 대원이 선 그림 +
# 소화전 → 보수구 · 물탱크차 → 보수구 호스(물이 흐름) + 돋보기(펌프실 확대)
import cv2, numpy as np, sys
sys.argv = ['x', '/tmp/claude-0/s/007334237680/scratchpad/w8/o']
exec(open('tools/firstin-deck/cut/r3_bake.py', encoding='utf-8').read().split("for n in ('street', 'arrive2'")[0].replace("sys.argv = [", "_ = ["))
from PIL import Image
kw = 2500 / (SW - 290); K = lambda x, y: ((x - 290) * kw, (y + 205) * kw); dep = rd('deploy-nw').astype(np.float32); en = rd('entry-n').astype(np.float32); H, W = dep.shape[:2]
# 나무(펌프차 앞): 초록 + 줄기
hv = cv2.cvtColor(dep.astype(np.uint8), cv2.COLOR_BGR2HSV); g0 = ((hv[..., 0] > 22) & (hv[..., 0] < 75) & (hv[..., 1] > 70)).astype(np.uint8)
def treemask(cx, cy, rx, ry):
    box = np.zeros_like(g0); cv2.ellipse(box, tuple(np.int32(K(cx, cy))), (int(rx * kw), int(ry * kw)), 0, 0, 360, 1, -1)
    g = cv2.morphologyEx(g0 & box, cv2.MORPH_OPEN, np.ones((3, 3))); g = cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((15, 15))); n, lab, st_, _ = cv2.connectedComponentsWithStats(g); return cv2.GaussianBlur((lab == 1 + np.argmax(st_[1:, 4])).astype(np.float32), (0, 0), .8)
tree = treemask(1717, 960, 98, 92); tree2 = np.maximum(tree, treemask(2023, 832, 95, 85))
# 진입 그림의 펌프차(문 열림) + 조작 대원 → 배치 그림 자리로(+5, +40)
f = 1 / 2.238; P = lambda L: np.float32([(1440 + x * f, 630 + y * f) for x, y in L])
poly = P([(52, 235), (45, 215), (70, 208), (85, 218), (150, 158), (165, 135), (315, 110), (322, 90), (735, -2), (868, 78), (886, 140), (892, 385), (800, 415), (790, 460), (740, 488), (695, 478), (680, 450), (642, 462), (634, 575), (545, 582), (545, 500), (470, 508), (440, 500), (398, 508), (385, 560), (345, 578), (300, 565), (285, 530), (220, 560), (60, 472), (55, 425), (62, 380), (62, 300), (45, 285)])
m = np.zeros(en.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(poly * 16)], 255, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 1.2)
A = np.float32([[kw, 0, (5 - 290) * kw], [0, kw, (40 - 5 + 205) * kw]]); src = cv2.warpAffine(cv2.GaussianBlur(en, (0, 0), .45), A, (W, H), flags=cv2.INTER_LINEAR); mm = cv2.warpAffine(m, A, (W, H)) * (1 - tree)
new = dep * (1 - mm[..., None]) + src * mm[..., None]
a = put(new.clip(0, 255).astype(np.uint8), kw, -290 * kw, 205 * kw, car=False); NW = I3(kw, -290 * kw, 0)
d = dusk(a, NW, [(NW[0, 0] * 1240 + NW[0, 2], NW[1, 1] * (450 + Y0) + NW[1, 2], 88 * kw)], keep=tentkeep(a.shape, kw, -290 * kw, 205 * kw)) if 'tentkeep' in globals() else None
we('deploy2-nw', d)
# 호스
fx = open('tools/firstin-deck/cut/r3_fx.py', encoding='utf-8').read().split("if not ONLY or 'hose'")[0].replace("ONLY = sys.argv[1:]", "ONLY = []"); exec(fx)
_save = save
def tsave(x0, y0):
    def s_(fr, name, ms, q=84, loop=0):                                     # 나무 뒤로 지나가게 나무 자리를 뺀다
        o = []
        for i in fr:
            a = np.array(i); h, w = a.shape[:2]; t = cv2.warpAffine(tree2, np.float32([[1 / kw, 0, 290 - x0], [0, 1 / kw, -205 - y0]]), (w, h)); a[..., 3] = (a[..., 3] * (1 - t)).astype(np.uint8); o.append(Image.fromarray(a, 'RGBA'))
        _save(o, name, ms, q, loop)
    return s_
# 소화전 → 중요 탱크(sup3) → 1선 펌프(sup2) — 2026-12-25 사용자 지시. 전에는 소화전이 1선 펌프로 바로 이어졌다
HYD = [(2262, 440), (2240, 456), (2226, 492), (2240, 552), (2224, 612), (2168, 650), (2124, 646), (2106, 622), (2100, 600)]
for nm, pts in (('sup3', HYD), ('sup2', [(1990, 666), (2025, 704), (2002, 754), (1927, 814), (1848, 855), (1776, 884), (1690, 897), (1651, 890), (1639, 848)])):
    c = spline(pts); x0, y0 = c.min(0) - 30; save = tsave(float(x0), float(y0)); hose(nm, pts, 10, 14)
# 돋보기: 펌프실 확대(레퍼런스 act-pump.jpg) — 호스에 물이 흐른다
b = cv2.imread('taestep/media/iso/act-pump.jpg'); b = grade(b, 1.22) * 255 * .6 + b * .4; b = cv2.resize(b[20:404, 0:400].astype(np.float32), None, fx=1.6, fy=1.6, interpolation=cv2.INTER_CUBIC); c = (spline([(128, 158), (150, 175), (168, 205), (178, 260), (160, 320), (110, 368), (30, 398), (-30, 408)]) - (0, 20)) * 1.6; seg = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]; fr = []
for i in range(14):
    L = np.zeros(b.shape[:2], np.uint8); u = ((-seg / 95 - i / 14) % 1)                                   # 밖 → 보수구로 흐른다
    for j in range(len(c) - 1):
        if seg[j] > 62 and u[j] < .36: cv2.line(L, tuple(np.int32(c[j] * 8)), tuple(np.int32(c[j + 1] * 8)), 255, 13, cv2.LINE_AA, 3)
    al = (cv2.GaussianBlur(L.astype(np.float32) / 255, (0, 0), 3) * .85)[..., None]; v = b * (1 - al) + np.float32([255, 218, 130]) * al; fr.append(Image.fromarray(v.clip(0, 255).astype(np.uint8)[..., ::-1]))
fr[0].save(M + 'lens-pump.webp', save_all=True, append_images=fr[1:], duration=60, loop=0, quality=82, method=4); print('돋보기', fr[0].size)
# 돋보기 하나 더: 소화전 → 중요 탱크 뒤쪽 연결(배치 뒤 그림을 확대하고 호스를 그 크기로 다시 그린다)
from PIL import ImageFilter
Z = 2.55; bx = (2010, 424, 2300, 676); g = cv2.imread('taestep/media/firstin-g-deploy2-nw-h.jpg'); (x0, y0), (x1, y1) = K(bx[0], bx[1]), K(bx[2], bx[3]); c = cv2.resize(g[int(y0):int(y1), int(x0):int(x1)], (int((bx[2] - bx[0]) * Z), int((bx[3] - bx[1]) * Z)), interpolation=cv2.INTER_LANCZOS4)
c = cv2.addWeighted(c, 1.5, cv2.GaussianBlur(c, (0, 0), 2.4), -.5, 0); keep = []
save = lambda fr, name, ms, q=84, loop=0: keep.extend(fr)
pz = [((x - bx[0]) * Z, (y - bx[1]) * Z) for x, y in HYD]; hose('x', pz, 25, 16, S=1); q = spline(pz); ox, oy = q.min(0) - 30; fr = []
for h_ in keep: b = Image.fromarray(c[..., ::-1].copy()).convert('RGBA'); L = Image.new('RGBA', b.size); L.paste(h_, (int(ox), int(oy))); fr.append(Image.alpha_composite(b, L).convert('RGB'))
fr[0].save(M + 'lens-tank.webp', save_all=True, append_images=fr[1:], duration=60, loop=0, quality=82, method=4); print('탱크 돋보기', fr[0].size)
