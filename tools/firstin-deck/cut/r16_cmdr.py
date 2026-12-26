# 현장지휘관 뒷모습 고화질판(2026-12-26 사용자 요청): 무전기를 든 구조대원 뒷모습 원본(iso/s-rescue-back-c.png)의 옷 주름 · 장비를 살려
# 레퍼런스 지휘관 복장(파란 헬멧 · 주황+은색 반사띠 · 은색 용기, 로프 · 카라비너 없음)으로 바꾼다 → firstin-s-cmdr-hd(-d).webp
import cv2, numpy as np, sys, math
sys.path.insert(0, 'tools/firstin-deck/cut'); RM = 'taestep/media/'
def poly(sh, P, b=.8): q = np.zeros(sh, np.uint8); cv2.fillPoly(q, [np.int32(np.float32(P) * 16)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(q, (0, 0), b).astype(np.float32) / 255
def nomark(a):
    """뒷모습 헬멧의 소방새매 마크 지우기(2026-12-26 사용자 지적: 마크는 헬멧 앞쪽에만 있다) — 헬멧 색 · 명암을 둘레에서 이어 채운다"""
    a = a.copy(); y0, y1, x0, x1 = 30, 100, 130, 222; c = a[y0:y1, x0:x1].astype(np.float32); h = cv2.cvtColor(c[..., :3].astype(np.uint8), cv2.COLOR_BGR2HSV); yy, xx = np.mgrid[y0:y1, x0:x1]
    box = (xx > 154) & (xx < 212) & (yy > 50) & (yy < 86); shell = ((h[..., 0] < 9) | (h[..., 0] > 168)) & (h[..., 1] > 120) & (h[..., 2] > 70) & (c[..., 3] > 240)
    m = cv2.dilate((box & ~shell & (c[..., 3] > 200) & ~((xx > 206) & (h[..., 2] < 80))).astype(np.uint8), np.ones((5, 5))).astype(bool) & (yy < 87) & (c[..., 3] > 200); ok = shell & ~m; f = c[..., :3].copy(); f[m] = c[ok][:, :3].mean(0); w = (ok | m).astype(np.float32)
    for i in range(1500):
        n = sum(np.roll(f * w[..., None], d, ax) for d, ax in ((1, 0), (-1, 0), (1, 1), (-1, 1))); k = sum(np.roll(w, d, ax) for d, ax in ((1, 0), (-1, 0), (1, 1), (-1, 1))); f[m] = (n / np.maximum(k, 1)[..., None])[m]
    f[m] += np.random.default_rng(1).normal(0, 1.1, (int(m.sum()), 1)); a[y0:y1, x0:x1, :3] = f.clip(0, 255).astype(np.uint8); return a
def build():
    a = nomark(cv2.imread(RM + 'iso/s-rescue-back-c.png', -1)); H, W = a.shape[:2]; f = a[..., :3].copy(); al = a[..., 3].copy(); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); rng = np.random.default_rng(3)
    # ① 로프 · 카라비너 · 다리끈 자리를 옷으로 되돌린다
    rope = [(88, 292), (128, 290), (190, 300), (192, 372), (150, 368), (138, 372), (134, 425), (100, 428), (70, 414), (70, 345), (86, 330)]
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); body = np.zeros((H, W), np.float32)
    left = [(101, 284), (101, 300), (99, 330), (98, 352), (95, 380), (92, 410), (90, 436)]      # 상의 자락 · 바지의 왼쪽 옆선
    reg = poly((H, W), left + [(200, 430), (246, 340), (246, 290)], .7)
    # 옷감 = 바지 아래쪽 천을 가져와 밝기만 맞춘다
    base = f[425:475, 108:146].reshape(-1, 3).astype(np.float32).mean(0); nz = lambda sx, sy: cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), sx, sigmaY=sy); nz1 = lambda sx, sy: (lambda q: q / q.std())(nz(sx, sy))
    sh = np.clip(.80 + .26 * np.clip(np.sin(np.clip((xx - 92) / 150, 0, 1) * np.pi), 0, 1) ** .8, .7, 1.1); tex = 1 + .012 * nz1(.7, .7) + .022 * nz1(5, 16) + .016 * nz1(16, 4)
    hem = lambda x: 345 - (x - 100) * .055      # 상의 자락 끝
    def fold(ax_, ay, bx, by, w, d):      # 옷 주름 한 줄(어두운 골 + 밝은 등)
        L = math.hypot(bx - ax_, by - ay); u = ((xx - ax_) * (bx - ax_) + (yy - ay) * (by - ay)) / L; v = ((xx - ax_) * (by - ay) - (yy - ay) * (bx - ax_)) / L + 5 * np.sin(np.clip(u / L, 0, 1) * np.pi); e = np.clip(np.minimum(u, L - u) / (L * .35), 0, 1); return 1 - d * e * np.exp(-(v / w) ** 2) + d * .55 * e * np.exp(-((v - w * 1.7) / (w * 1.2)) ** 2)
    for q in ((174, 392, 128, 372, 3.2, .16), (178, 388, 222, 366, 3.2, .15), (170, 402, 118, 398, 3, .13), (112, 352, 124, 392, 3.6, .10), (226, 350, 214, 384, 3.6, .10), (118, 296, 112, 334, 4, .10), (150, 296, 156, 330, 4, .08)): tex = tex * fold(*q)
    tex *= 1 - .20 * np.exp(-((xx - 176) / 2.2) ** 2) * np.clip((yy - 352) / 40, 0, 1)      # 가운데 봉제선
    cl = base * sh[..., None] * tex[..., None]; t = np.clip((yy - hem(xx) + .7) / 1.4, 0, 1); cl *= (1 - t * (.40 * np.exp(-np.clip(yy - hem(xx), 0, 99) / 6)))[..., None]
    y1 = hem(xx) - 31; t = (yy - y1) / 22; band = np.clip(np.minimum(t, 1 - t) * 14, 0, 1); lime = np.array([48, 226, 205], np.float32); silver = np.array([205, 200, 196], np.float32)
    mid = np.clip((.18 - np.abs(t - .5)) * 14 + .5, 0, 1)[..., None]; col = (silver * mid + lime * (1 - mid)) * sh[..., None]; cl = cl * (1 - band[..., None]) + col * band[..., None]
    k = np.maximum(poly((H, W), rope, 1.2), poly((H, W), [(128, 298), (246, 292), (246, 336), (238, 372), (214, 398), (180, 404), (128, 410)], 1.2)); k = np.maximum(k, poly((H, W), [(60, 340), (142, 340), (142, 446), (60, 446)], 1.2)); k *= np.clip((np.where(xx < 142, 447, 426) - yy) / np.where(xx < 142, 13, 26), 0, 1); k = cv2.GaussianBlur(k, (0, 0), 1.2) if 0 else k; k *= np.maximum(reg, xx < 112)      # 바뀌는 곳
    k *= 1 - poly((H, W), [(176, 288), (240, 288), (240, 322), (190, 322)], .8)      # 용기 밸브는 남긴다
    keep = al.astype(np.float32) * (1 - poly((H, W), rope, .6)); al = np.maximum(keep, reg * 255 * (np.maximum(poly((H, W), rope, .6), 0) > 0)).clip(0, 255); g = f.astype(np.float32) * (1 - k[..., None]) + cl * k[..., None]
    # 다리끈(남은 검은 띠) 지우기
    st = (poly((H, W), [(196, 372), (242, 330), (246, 365), (200, 392), (150, 392), (150, 370)], .5) > .5) & (cv2.cvtColor(g.clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY) < 78)
    g = cv2.inpaint(g.clip(0, 255).astype(np.uint8), cv2.dilate(st.astype(np.uint8), np.ones((5, 5))), 4, cv2.INPAINT_TELEA)
    # ② 색: 헬멧 빨강 → 파랑, 형광 띠 → 주황
    h = cv2.cvtColor(g, cv2.COLOR_BGR2HSV).astype(np.float32); hu, sa, va = h[..., 0], h[..., 1], h[..., 2]
    red = ((hu < 10) | (hu > 168)) & (sa > 95) & (yy < 112) & (xx > 104); red = cv2.GaussianBlur(cv2.morphologyEx(red.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3))).astype(np.float32), (0, 0), .7) * (~((hu > 14) & (hu < 60) & (sa > 90))); red *= ~((xx < 136) & (yy > 82))
    b = h.copy(); b[..., 0] = 101; b[..., 1] = np.clip(sa * .92, 0, 225); b[..., 2] = np.clip(va * .98 + 4, 0, 255); b = cv2.cvtColor(b.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
    lm = cv2.GaussianBlur((((hu > 24) & (hu < 48) & (sa > 88) & (va > 60)) & (yy > 112)).astype(np.float32), (0, 0), .7); o = h.copy(); o[..., 0] = 7.5; o[..., 1] = np.clip(sa * 1.08, 0, 238); o[..., 2] = np.clip(va * 1.03, 0, 250); o = cv2.cvtColor(o.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
    g = g.astype(np.float32); g = g * (1 - red[..., None]) + b * red[..., None]; g = g * (1 - lm[..., None]) + o * lm[..., None]
    # ③ 용기: 검정 → 은색(솔질한 금속)
    cy = poly((H, W), [(188, 170), (190, 156), (198, 145), (210, 139), (224, 139), (235, 145), (242, 156), (244, 172), (243, 275), (238, 286), (228, 292), (205, 292), (194, 287), (188, 277)], .7); gy = cv2.cvtColor(g.clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
    strap = np.maximum(poly((H, W), [(178, 184), (248, 188), (248, 210), (178, 207)], .6), poly((H, W), [(178, 250), (248, 253), (248, 277), (178, 274)], .6)); u = np.clip((xx - 188) / 56, 0, 1)
    m = 112 + 104 * np.exp(-((u - .34) / .17) ** 2) + 34 * np.exp(-((u - .80) / .10) ** 2) - 34 * np.exp(-((u - 1.0) / .10) ** 2) - 26 * np.exp(-(u / .08) ** 2); m *= 1 - .22 * np.clip((yy - 262) / 30, 0, 1); m *= np.clip(.62 + (yy - 139) / 34, 0, 1.0)
    m += cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), .6, sigmaY=5) * 22 + (gy - cv2.GaussianBlur(gy, (0, 0), 4)) * .5
    for y0 in (182, 209, 249, 277): m *= 1 - .30 * np.exp(-((yy - y0) / 3) ** 2)
    kc = (cy * (1 - strap))[..., None]; g = g * (1 - kc) + np.dstack([m * 1.03, m, m * .985]) * kc
    return np.dstack([g, al]).clip(0, 255).astype(np.uint8)
if __name__ == '__main__':
    from PIL import Image
    a = build()
    Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGRA2RGBA)).save(RM + 'firstin-s-cmdr-hd.webp', quality=93, method=5)
