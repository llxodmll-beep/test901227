# 현장지휘관 뒷모습 고화질판(2026-12-26 사용자 요청): 무전기를 든 구조대원 뒷모습 원본(iso/s-rescue-back-c.png)의 옷 주름 · 장비를 살려
# 레퍼런스 지휘관 복장(파란 헬멧 · 주황+은색 반사띠 · 은색 용기, 로프 · 카라비너 없음)으로 바꾼다 → firstin-s-cmdr-hd(-d).webp
import cv2, numpy as np, sys
sys.path.insert(0, 'tools/firstin-deck/cut'); RM = 'taestep/media/'
def poly(sh, P, b=.8): q = np.zeros(sh, np.uint8); cv2.fillPoly(q, [np.int32(np.float32(P) * 16)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(q, (0, 0), b).astype(np.float32) / 255
def build():
    a = cv2.imread(RM + 'iso/s-rescue-back-c.png', -1); H, W = a.shape[:2]; f = a[..., :3].copy(); al = a[..., 3].copy(); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); rng = np.random.default_rng(3)
    # ① 로프 · 카라비너 · 다리끈 자리를 옷으로 되돌린다
    rope = [(88, 292), (128, 290), (190, 300), (192, 372), (150, 368), (138, 372), (134, 425), (100, 428), (70, 414), (70, 345), (86, 330)]
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); body = np.zeros((H, W), np.float32)
    left = [(101, 284), (101, 300), (99, 330), (98, 352), (95, 380), (92, 410), (90, 430)]      # 상의 자락 · 바지의 왼쪽 옆선
    reg = poly((H, W), left + [(200, 430), (246, 340), (246, 290)], .7)
    # 옷감 = 바지 아래쪽 천을 가져와 밝기만 맞춘다
    src = f[425:475, 108:146].astype(np.float32); tex = np.tile(np.vstack([src, src[::-1]]), (2, 5, 1))[:150, :160]; lo = cv2.GaussianBlur(tex, (0, 0), 3.2); tex = (tex - lo) * .4 + src.reshape(-1, 3).mean(0)
    cl = np.zeros((H, W, 3), np.float32); cl[284:434, 90:250] = tex; sh = np.clip(.80 + .26 * np.clip(np.sin(np.clip((xx - 92) / 150, 0, 1) * np.pi), 0, 1) ** .8, .7, 1.1); cl *= sh[..., None]
    hem = lambda x: 345 - (x - 100) * .055      # 상의 자락 끝
    cl *= np.where((yy > hem(xx)) & (yy < hem(xx) + 12), .62 + .38 * np.clip((yy - hem(xx)) / 12, 0, 1), 1)[..., None]
    for x0 in (133, 172): cl *= (1 - .16 * np.exp(-((xx - x0 - (yy - 300) * .05) / 5) ** 2))[..., None]
    y1 = hem(xx) - 31; t = (yy - y1) / 22; band = np.clip(np.minimum(t, 1 - t) * 14, 0, 1); lime = np.array([48, 226, 205], np.float32); silver = np.array([205, 200, 196], np.float32)
    col = np.where(((t > .33) & (t < .67))[..., None], silver, lime) * sh[..., None]; cl = cl * (1 - band[..., None]) + col * band[..., None]
    k = np.maximum(poly((H, W), rope, 1.2), poly((H, W), [(128, 298), (246, 292), (246, 336), (236, 352), (180, 392), (128, 384)], 1.2)) * reg      # 바뀌는 곳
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
