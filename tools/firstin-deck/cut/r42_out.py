"""40쪽 결과 A 「구조를 계속했다」(2026-12-27 사용자 요청 「주출입구쪽으로 내려오고 창가에 있는 4층 구조대상자는 그 타이밍에 안보이게」):
  firstin-s-door-out-a.webp   출입구 — 진입하던 두 대원 없이 양쪽 문이 열리고 호스만 안으로 이어진 조각(진입 배경 entry-nw-h-c9h 위에 겹친다)
  firstin-s-win4-empty-a.webp 4층 창 — 사람이 없는 열린 창
  firstin-s-aid24-m.webp      어깨동무 부축 걸음 — 구조대원 두 명은 면체 착용(aid24-h 에서)"""
import os, sys, cv2, numpy as np
M = os.path.dirname(os.path.abspath(__file__)) + '/../../../taestep/media/firstin-'
rd = lambda n: cv2.imread(M + 'g-%s.jpg' % n).astype(np.float32); E, A, C = rd('entry-nw-h-c9h'), rd('assign-nw-h-c9h'), rd('cmd0-nw-h-c9h'); H, W = E.shape[:2]
def soft(P, s, sh=(H, W)): m = np.zeros(sh, np.uint8); cv2.fillPoly(m, [np.int32(np.float32(P) * 8)], 255, cv2.LINE_AA, 3); return cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), s)[..., None]
def save(n, im, m, b): x0, y0, x1, y1 = b; o = np.dstack([im, m[..., 0] * 255])[y0:y1, x0:x1].clip(0, 255).astype(np.uint8); cv2.imwrite(M + n, o, [1, 95]); print(n, b)
Z = 3.; O = np.float32([790, 620]); q = lambda *p: [O + np.float32(v) / Z for v in p]      # 확대표(×3) 좌표
def door():
    im = C.copy(); d = soft(q((60, 118), (118, 96), (271, 74), (362, 96), (362, 384), (270, 356), (118, 330), (118, 396), (72, 412), (60, 396)), .6); im = im * (1 - d) + A * d
    # 안쪽에 남은 두 줄 호스를 지우고, 밖의 호스와 잇는 한 줄을 새로 그린다
    u = im.clip(0, 255).astype(np.uint8); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(q((750 - 634, 318), (870 - 634, 318), (906 - 634, 362), (890 - 634, 372), (800 - 634, 352), (750 - 634, 344)))], 255); im = cv2.inpaint(u, m, 4, cv2.INPAINT_TELEA).astype(np.float32)
    P = np.float32(q((178, 668), (163, 618), (170, 560), (192, 500), (214, 440), (222, 396), (214, 366), (190, 340), (160, 322), (134, 312))); t = np.linspace(0, len(P) - 1, 240); i = np.clip(t.astype(int), 0, len(P) - 2); f = (t - i)[:, None]; g = lambda k: P[np.clip(i + k, 0, len(P) - 1)]
    c = .5 * (2 * g(0) + (g(1) - g(-1)) * f + (2 * g(-1) - 5 * g(0) + 4 * g(1) - g(2)) * f * f + (3 * g(0) - g(-1) - 3 * g(1) + g(2)) * f ** 3); S = 6; big = cv2.resize(im[600:880, 760:1020], None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC); c = (c - np.float32([760, 600])) * S; w = np.interp(np.arange(240), [0, 120, 239], [11.6, 9.6, 7.2]) * S / 2
    sh = np.zeros(big.shape[:2], np.float32)
    for p, r in zip(c, w): cv2.circle(sh, (int(p[0] + r * .55), int(p[1] + r * .5)), int(r * 1.05), 1., -1)
    big *= 1 - .42 * cv2.GaussianBlur(sh, (0, 0), 7)[..., None]
    for k, col in ((1., (96, 88, 104)), (.82, (142, 134, 152)), (.6, (170, 164, 182)), (.3, (190, 186, 202))):
        for j, (p, r) in enumerate(zip(c, w)): dk = 1 - .62 * np.clip((j - 196) / 43, 0, 1); cv2.circle(big, (int(p[0] - r * (1 - k) * .5), int(p[1] - r * (1 - k) * .35)), int(r * k), tuple(float(v * dk) for v in col), -1, cv2.LINE_AA)
    im[600:880, 760:1020] = cv2.resize(big, (260, 280), interpolation=cv2.INTER_AREA)
    keep = soft(q((52, 92), (120, 72), (352, 62), (366, 110), (366, 420), (366, 560), (330, 596), (220, 600), (212, 664), (140, 664), (140, 560), (52, 520)), 2.2); save('s-door-out-a.webp', im, keep, (790, 620, 930, 860)); return im * keep + E * (1 - keep)
def window():
    im = E.copy(); X0, Y0, S = 710, 350, 6; b = cv2.resize(im[Y0:Y0 + 120, X0:X0 + 140], None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC); s0 = b.copy()      # 6배로 키워 창틀 결을 옮긴다
    b[250:340, 498:575] = s0[172:262, 498:575][::-1]      # 오른쪽 문틀에 얹힌 손 → 바로 위 문틀
    for x in range(232, 372): y = int(round(526 - (x - 232) * .119)); xs = x + 128; ys = int(round(526 - (xs - 232) * .119)); b[y - 34:y + 40, x] = s0[ys - 34:ys + 40, xs]      # 아래 문틀의 손 → 오른쪽 문틀
    m = np.zeros(b.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(233, 201), (500, 169), (500, 494), (233, 525)])], 255); k = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 2)[..., None]
    yy, xx = np.mgrid[:b.shape[0], :b.shape[1]].astype(np.float32); f = np.float32([14, 9, 9]) + np.float32([16, 12, 14]) * np.clip((yy - 330) / 190, 0, 1)[..., None] * np.clip((xx - 260) / 200, 0, 1)[..., None]; b = b * (1 - k) + f * k
    o = im.copy(); o[Y0:Y0 + 120, X0:X0 + 140] = cv2.resize(b, (140, 120), interpolation=cv2.INTER_AREA); g = soft([(740, 372), (808, 372), (808, 446), (740, 446)], 1.4); save('s-win4-empty-a.webp', o, g, (732, 364, 816, 454)); return o * g + E * (1 - g)
def masks():
    """앞을 보는 구조대원 둘(붉은 헬멧) 얼굴에 면체. 2026-12-27 「면체가 계속 흔들려」: 장마다 얼굴을 따로 찾던 것을, 헬멧 자리(24장을 매끈하게 이은 값)에 한 덩어리로 묶었다"""
    from PIL import Image
    a = np.asarray(Image.open(M + 's-aid24-h.webp').convert('RGBA')).astype(np.float32); C = [c.copy() for c in np.split(a, a.shape[1] // 260, 1)]; F = 24; S = 8; R = 30
    for sd in (0, 1):
        P = []
        for c in C[:F]:
            r = (c[..., 0] > 110) & (c[..., 1] < 70) & (c[..., 2] < 80) & (c[..., 3] > 200); r[56:] = 0; r[:, 130:] &= sd == 1; r[:, :130] &= sd == 0; n, lb, st, ce = cv2.connectedComponentsWithStats(cv2.morphologyEx(r.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))); k = 1 + st[1:, 4].argmax(); x, y, w, h = st[k][:4]; P.append((x + w / 2., y + h / 2.))
        P = np.array(P); q = np.fft.rfft(P, axis=0); q[4:] = 0; Q = np.fft.irfft(q, F, axis=0); print('헬멧 자리 어긋남(px)', np.abs(P - Q).max(0).round(2)); w, h = 41., 27.
        t = np.zeros((2 * R * S, 2 * R * S, 4), np.float32); E_ = lambda u, v, a_, b_, col: cv2.ellipse(t, (int((R + u) * S), int((R + v) * S)), (int(a_ * S), int(b_ * S)), 0, 0, 360, (*col, 255.), -1, cv2.LINE_AA)
        E_(0, 0, w * .33, h * .54, (24, 24, 30)); E_(0, -h * .10, w * .255, h * .31, (12, 13, 18)); E_(0, -h * .10, w * .235, h * .28, (70, 84, 100)); E_(-1.8, -h * .20, w * .14, h * .12, (138, 156, 172)); E_(3.2, -h * .02, w * .07, h * .10, (98, 114, 130)); E_(0, h * .34, w * .14, h * .165, (46, 46, 54)); E_(0, h * .36, w * .075, h * .09, (94, 94, 104)); E_(0, h * .36, w * .04, h * .05, (40, 40, 48))
        cut = np.clip((np.mgrid[0:2 * R * S, 0:2 * R * S][0] / S - R + h * .44) / 1.2, 0, 1)[..., None]; t[..., :3] *= t[..., 3:] / 255; t *= cut
        for i, c in enumerate(C):
            fx, fy = Q[i % F] + np.float32([0, h * .5 + h * .24 - .6])
            X, Y = int(np.floor(fx)) - R, int(np.floor(fy)) - R; dx, dy = fx - np.floor(fx), fy - np.floor(fy); u = cv2.resize(cv2.warpAffine(t, np.float32([[1, 0, dx * S], [0, 1, dy * S]]), (2 * R * S, 2 * R * S)), (2 * R, 2 * R), interpolation=cv2.INTER_AREA)
            hx, hy = slice(max(X, 0), min(X + 2 * R, 260)), slice(max(Y, 0), Y + 2 * R); T = u[hy.start - Y:hy.stop - Y, hx.start - X:hx.stop - X]; al = T[..., 3:] / 255; c[hy, hx, :3] = c[hy, hx, :3] * (1 - al) + T[..., :3]; c[hy, hx, 3:] = np.maximum(c[hy, hx, 3:], T[..., 3:])
    o = Image.fromarray(np.concatenate(C, 1).clip(0, 255).astype(np.uint8)); o.save(M + 's-aid24-m2.webp', quality=92, method=5); return o
if __name__ == '__main__':
    d = door(); w = window(); m = masks(); T = '/tmp/claude-0/s/007334237680/scratchpad/'
    cv2.imwrite(T + 'z2.jpg', np.hstack([cv2.resize(v[350:470, 710:850], None, fx=6, fy=6, interpolation=3) for v in (E, w)]).clip(0, 255).astype(np.uint8))
    from PIL import Image; z = Image.new('RGB', (1560, 560), (120, 110, 130))
    for k in range(3): c = m.crop((k * 8 * 260, 0, k * 8 * 260 + 260, 268)).resize((520, 536), 3); z.paste(c, (k * 520, 0), c)
    z.save(T + 'z.jpg', quality=92)
