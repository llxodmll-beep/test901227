# 뒷모습 대원의 몸짓(2026-12-26 사용자 요청 「손으로 지목하는 모션을 중간중간」): 무전하며 고개를 움직이다가 오른팔을 들어 건물을 가리키고 다시 내린다
import cv2, numpy as np, sys, math
from PIL import Image
sys.path.insert(0, 'tools/firstin-deck/cut'); RM = 'taestep/media/'
PL, PR, PT = 70, 176, 60      # 팔이 나갈 자리(왼쪽 · 오른쪽 · 위 여백)
ARM = [(236, 142), (250, 143), (262, 158), (275, 192), (285, 236), (285, 292), (279, 312), (278, 338), (262, 356), (242, 352), (238, 330), (243, 312), (246, 300), (246, 180)]
SH = (250, 170)
def pre(a): f = a.astype(np.float32); f[..., :3] *= f[..., 3:] / 255; return f
def un(f): al = f[..., 3:].clip(0, 255); return np.dstack([(f[..., :3] / np.maximum(al / 255, .004)), al]).clip(0, 255).astype(np.uint8)
over = lambda b, t: t + b * (1 - t[..., 3:].clip(0, 255) / 255)
RP = (212., 372.)      # 레퍼런스 팔의 어깨 자리
def refarm(lime=False):
    """레퍼런스 지휘관(iso/fig-cmdr-point.webp)의 곧게 뻗어 가리키는 팔"""
    a = cv2.cvtColor(np.array(Image.open(RM + 'iso/fig-cmdr-point.webp').convert('RGBA')), cv2.COLOR_RGBA2BGRA)
    P = [(150, 372), (152, 345), (163, 320), (185, 305), (215, 297), (240, 292), (262, 297), (290, 306), (330, 309), (400, 310), (440, 304), (520, 299), (595, 297), (610, 303), (640, 303), (660, 299), (700, 297), (712, 301), (803, 301), (803, 332), (735, 332), (742, 360), (740, 382), (715, 385), (700, 394), (690, 403), (662, 403), (652, 388), (612, 387), (606, 408), (592, 413), (540, 421), (500, 426), (440, 430), (400, 433), (345, 440), (310, 445), (280, 446), (240, 443), (200, 432), (172, 414), (156, 392)]
    q = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(q, [np.int32(np.float32(P) * 16)], 255, cv2.LINE_AA, 4); h = cv2.cvtColor(a[..., :3], cv2.COLOR_BGR2HSV).astype(np.float32); org = (h[..., 1] > 200) & (h[..., 0] < 17) & (h[..., 2] > 150); xx = np.mgrid[0:a.shape[0], 0:a.shape[1]][1]; org &= ((xx > 245) & (xx < 350)) | ((xx > 448) & (xx < 548)); org = cv2.GaussianBlur(org.astype(np.float32), (0, 0), 1)[..., None]
    c = h.copy(); c[..., 0] = 34 if lime else 6; c[..., 1] = np.clip(h[..., 1] * .97, 0, 225); c[..., 2] = np.clip(h[..., 2] * (.93 if lime else .99), 0, 240); c = cv2.cvtColor(c.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32); g = a[..., :3] * (1 - org) + c * org
    l = cv2.cvtColor(g.clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32); t = np.clip((235 - xx) / 60, 0, 1); l[..., 1] *= 1 - .30 * t; l[..., 2] *= 1 - .10 * t; g = cv2.cvtColor(l.clip(0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR)      # 어깨의 주황 테두리 빛을 누른다
    return pre(np.dstack([g, np.minimum(q, a[..., 3])]))
class Act:
    def __init__(s, a, lime=False):
        s.a = pre(cv2.copyMakeBorder(a, PT, 0, PL, PR, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))); H, W = s.a.shape[:2]; s.H, s.W = H, W
        P = np.float32(ARM) + (PL, PT); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(P * 16)], 255, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), .7).astype(np.float32)[..., None] / 255
        arm = s.a * m; s.body = s.a * (1 - m); piv = np.float32(SH) + (PL, PT)
        s.piv = piv; s.arm = refarm(lime)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); s.xx, s.yy = xx, yy; X, Y = xx - PL, yy - PT
        s.wh = np.clip((138 - Y) / 34, 0, 1) * np.clip((X - 104) / 14, 0, 1); s.wr = np.exp(-(((X - 85) / 34) ** 2 + ((Y - 105) / 60) ** 2)) * np.clip((118 - X) / 14, 0, 1)
        s.wh = s.wh ** 2 * (3 - 2 * s.wh); s.X, s.Y = X, Y
    def frame(s, up=0, head=0, tip=0, rad=0):
        """up = 오른팔을 든 각도(0 = 내림 · 128 = 오른쪽 위를 가리킴) · head = 고개 돌림(도) · tip = 고개 들기(px) · rad = 무전기 손 흔들림(px)"""
        if up < 1: o = s.a
        else:
            k = .36; m = cv2.getRotationMatrix2D(RP, up - 90, k); m[:, 2] += s.piv - np.float32(RP); L = cv2.warpAffine(cv2.GaussianBlur(s.arm, (0, 0), 1.0), m, (s.W, s.H), flags=cv2.INTER_LINEAR).clip(0, 255); o = over(L, s.body)
        r = math.radians(head); dx, dy = s.X - 172, s.Y - 118; u = s.wh; mx = s.xx - u * (-(dy) * math.sin(r)) ; my = s.yy - u * (dx * math.sin(r) - tip * np.clip((118 - s.Y) / 90, 0, 1)) - s.wr * rad; mx = mx - s.wr * rad * .35
        return cv2.remap(o.astype(np.float32), mx.astype(np.float32), my.astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT).clip(0, 255)
E = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0, min(1, u)))
def save(fr, dur, name, h, loop=0, flip=False):
    im = [Image.fromarray(cv2.cvtColor(un(cv2.resize(f, (round(f.shape[1] * h / f.shape[0]), h), interpolation=cv2.INTER_AREA)), cv2.COLOR_BGRA2RGBA)) for f in fr]
    im[0].save(RM + name, save_all=True, append_images=im[1:], duration=dur, loop=loop, quality=84, method=4, alpha_quality=90); import os; print(name, im[0].size, len(im), sum(dur) / 1000, os.path.getsize(RM + name) // 1024, 'KB')
def point(A):
    """무전 3.4초 → 팔을 들어 가리킴 → 두 번 짚음 → 내림 → 잠깐 살핌"""
    F, D = [], []
    def add(d, **k): F.append(A.frame(**k)); D.append(d)
    for i in range(14): t = i / 14; add(240 if i % 7 in (3, 6) else 130, head=1.6 * math.sin(2 * math.pi * t), tip=1.5 * math.sin(4 * math.pi * t), rad=1.8 * math.sin(4 * math.pi * t + .6))
    for i in range(1, 9): u = E(i / 8); add(50, up=128 * u + (7 * math.sin(math.pi * u) if i > 5 else 0), head=2.2 * u, tip=4 * u)
    for up, d in ((131, 60), (128, 700), (121, 70), (116, 70), (124, 60), (131, 60), (128, 900), (121, 70), (117, 70), (125, 60), (130, 60), (128, 800)): add(d, up=up, head=2.2, tip=4)
    for i in range(1, 9): u = 1 - E(i / 8); add(55, up=128 * u, head=2.2 * u, tip=4 * u)
    for hd, d in ((-1, 160), (-2.4, 160), (-3, 900), (-1.5, 160), (0, 500)): add(d, head=hd, tip=2)
    return F, D
