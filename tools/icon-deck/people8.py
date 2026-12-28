"""8쪽 인물 26~30번을 새 그림(Codex $imagegen, 2026-12-28 사용자 요청)으로 바꾼다.
그림 엔진이 뭉갠 세 가지를 정확한 것으로 입힌다: 새매 = 공식 도안(media/ref-logo/fire-symbol.png, r74_emblem.put), 태극기 = 국기 제작 비율(원 지름 : 괘 길이 · 두께 · 간격)로 직접 그림, 왼팔 소방 표장 = 실물 사진(.claude/skills/gpt-image/ref/fire-uniform-emblem.jpg)의 가운데 원.
쓰기: python3 tools/icon-deck/people8.py <받은 그림 폴더(p26.png …)> → media/ref-icon/icon-26-b.jpg …"""
import sys, os, cv2, numpy as np
sys.path.insert(0, "tools/firstin-deck/cut")
import r74_emblem as E
from PIL import Image, ImageChops
S = 3      # 이 배율로 그려 넣고 줄인다


def flag(W=900):      # 3:2, 원 지름 = 높이의 절반
    H = W * 2 // 3; D = H / 2; a = np.full((H, W, 3), 255, np.uint8); c = np.array([W / 2, H / 2]); u = np.array([3, 2.]) / 13 ** .5; R, B, K = (205, 46, 58), (0, 71, 160), (0, 0, 0)
    yy, xx = np.mgrid[0:H, 0:W]; x, y = xx + .5 - c[0], yy + .5 - c[1]; r = np.hypot(x, y); t = -x * u[1] + y * u[0]      # t < 0 = 대각선 위쪽
    a[r <= D / 2] = B; a[(r <= D / 2) & (t < 0)] = R
    for s, col in ((-1, R), (1, B)): p = u * s * D / 4; a[np.hypot(x - p[0], y - p[1]) <= D / 4] = col
    for sx, sy, bars in ((-1, -1, (1, 1, 1)), (1, -1, (0, 1, 0)), (-1, 1, (1, 0, 1)), (1, 1, (0, 0, 0))):      # 건 · 감 · 이 · 곤
        d = np.array([3 * sx, 2 * sy]) / 13 ** .5; n = np.array([-d[1], d[0]]); al = x * d[0] + y * d[1] - D * (.5 + .25 + 1 / 6); ac = x * n[0] + y * n[1]
        for i, solid in enumerate(bars):
            m = (abs(al - (i - 1) * D / 8) <= D / 24) & (abs(ac) <= D / 4)
            if not solid: m &= abs(ac) > D / 48
            a[m] = K
    return a


def warp_in(q, src, quad, inset=0):      # src 를 네 점(왼위 · 오른위 · 오른아래 · 왼아래)에 곱하기로 얹는다
    h, w = src.shape[:2]; big = cv2.GaussianBlur(src, (0, 0), 1.2); M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(quad))
    return cv2.warpPerspective(big, M, (q.shape[1], q.shape[0]), flags=cv2.INTER_AREA, borderValue=(255, 255, 255))


def taegukgi(q, quad, up=0):      # up = 위 변이 둥글게 솟은 만큼(px)
    quad = np.float32(quad) * S; c = quad.mean(0); m = np.zeros(q.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(np.insert(c + (quad - c) * .985, 1, [quad[0] * .7 + quad[1] * .3 - [0, up * S], quad[0] * .2 + quad[1] * .8 - [0, up * S]], 0))], 255); m = cv2.GaussianBlur(m, (0, 0), 2.5)[..., None] / 255.
    q[:] = q * (1 - m) + np.array([244, 244, 248.]) * m
    tl, tr, br, bl = quad; w, h = (np.linalg.norm(tr - tl) + np.linalg.norm(br - bl)) / 2, (np.linalg.norm(bl - tl) + np.linalg.norm(br - tr)) / 2; k = min(1, (w * 2 / 3) / h); f = (1 - k) / 2      # 3:2 를 지키고 위아래는 흰 여백
    lo, hi = lambda p, r: p + (r - p) * f, lambda p, r: p + (r - p) * (1 - f); q[:] = q * (warp_in(q, flag(), [lo(tl, bl), lo(tr, br), hi(tr, br), hi(tl, bl)]) / 255.)


def badge(q, cx, cy, rx, ry, rot):
    b = np.array(Image.open(".claude/skills/gpt-image/ref/fire-uniform-emblem.jpg").convert("RGB")).astype(np.float32); C, r0 = (151.5, 149.5), 60.; b = cv2.resize(b, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC); t = np.radians(rot); ct, st = np.cos(t), np.sin(t)
    A = np.array([[ct * rx, -st * ry], [st * rx, ct * ry]]) * S / (r0 * 4); T = np.array([cx, cy]) * S - A @ (np.array(C) * 4); M = np.hstack([A, T[:, None]]); o = cv2.warpAffine(cv2.GaussianBlur(b, (0, 0), 1.5), M, (q.shape[1], q.shape[0]), flags=cv2.INTER_AREA)
    m = np.zeros(q.shape[:2], np.uint8); cv2.ellipse(m, (round(cx * S), round(cy * S)), (round(rx * S), round(ry * S)), rot, 0, 360, 255, -1); m = cv2.GaussianBlur(m, (0, 0), 1.6)[..., None] / 255.; q[:] = q * (1 - m) + np.clip(o * 1.08 + 4, 0, 255) * m


W = {26: dict(eagle=[(628, 212, 125, -22, 2)]), 27: dict(eagle=[(552, 204, 125, -20, 2)]),
     28: dict(up=5, eagle=[(778, 668, 74, 8, 6)], flag=[(245, 655), (345, 665), (327, 743), (224, 736)], badge=(912, 728, 23, 30, -8)),
     29: dict(eagle=[(560, 98, 88, 6, -16), (748, 632, 78, 4, 3)], flag=[(255, 643), (330, 654), (308, 730), (228, 716)], badge=(957, 699, 36, 38, 0)),
     30: dict(eagle=[(660, 162, 96, 8, 4), (790, 668, 78, 6, 4)], flag=[(230, 680), (319, 692), (302, 771), (207, 763)], badge=(973, 757, 28, 33, 0))}
for no, d in W.items():
    im = Image.open("%s/p%d.png" % (sys.argv[1], no)).convert("RGB"); im = im.resize((im.width * S, im.height * S), 3); q = np.array(im).astype(np.float32)
    if "flag" in d: taegukgi(q, d["flag"], d.get("up", 0)); badge(q, *d["badge"])
    im = Image.fromarray(q.clip(0, 255).astype(np.uint8))
    for x, y, w, yaw, tilt in d["eagle"]: im = E.put(im, x * S, y * S, w * S, yaw, tilt, clean=False, grow=1)
    im = im.convert("RGB").resize((im.width // S, im.height // S), Image.LANCZOS)
    if len(sys.argv) > 2: im.save("%s/f%d.png" % (sys.argv[2], no))
    im.resize((512, 512), 3).point(lambda v: 255 if v > 249 else v).save("taestep/media/ref-icon/icon-%d-b.jpg" % no, quality=93)
