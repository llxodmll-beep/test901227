"""24쪽 장면(지휘대장 눈높이에서 본 현장, x4/s3/out.png)의 불 · 연기 · 물줄기 · 바닥 빛만 흐르게 한 8초 되풀이 영상. live_ph2.py 와 같은 방법이고 자리만 다르다.
  python live_strat.py still | <몇째> <갈래 수>  (낱장 x4/q/)"""
import sys, os, cv2, numpy as np
cv2.setNumThreads(1); os.chdir('/tmp/claude-0/s/181949613437/scratchpad/x4'); F = np.float32; W, H, N = 1456, 1092, 240; K = W / 1448
I = F(cv2.resize(cv2.imread('s3/out.png'), (W, H), interpolation=cv2.INTER_LANCZOS4)); Y, X = np.mgrid[0:H, 0:W].astype(F)
B, G, R = I[..., 0], I[..., 1], I[..., 2]
def reg(P, b):      # 다각형(그림 원래 좌표) → 부드러운 덮개
    m = np.zeros((H, W), F); cv2.fillPoly(m, [np.int32(np.array(P) * K)], 1.); return cv2.GaussianBlur(m, (0, 0), b)
hot = np.clip((R - B - 60) / 60, 0, 1) * np.clip((R - 120) / 60, 0, 1)
WIN = np.maximum(reg([(1077, 297), (1175, 297), (1175, 355), (1077, 355)], 1.5), reg([(1215, 295), (1322, 295), (1322, 353), (1215, 353)], 1.5))
OUTF = np.maximum(reg([(1074, 300), (1176, 300), (1208, 206), (1113, 206)], 3), reg([(1214, 298), (1323, 298), (1356, 178), (1247, 194)], 3))      # 창밖으로 나온 불길
RACK = reg([(863, 334), (946, 287), (989, 287), (989, 445), (904, 448), (904, 514), (824, 514), (824, 490)], 5)
hz = cv2.GaussianBlur(hot, (0, 0), 7); MF = np.clip(np.maximum(WIN, OUTF) * np.clip(hz * 2.2, 0, 1) + RACK * np.clip(hz * 1.8, 0, 1), 0, 1)
dark = cv2.GaussianBlur(np.clip((118 - (R + G + B) / 3) / 40, 0, 1) * np.clip(1 - (np.maximum(B, R) - G) / 26, 0, 1), (0, 0), 9)
MS = np.clip(dark * 1.7, 0, 1) * reg([(924, -44), (1459, -44), (1447, 77), (1325, 211), (1236, 228), (1097, 239), (1069, 206), (1113, 122), (1024, 94)], 9) * (1 - OUTF * np.clip(hz * 2, 0, 1))
MI = reg([(852, 291), (980, 287), (957, 334), (902, 356), (852, 334)], 10) * .9      # 문 안 연기
A0, A1 = np.array([769, 497.]) * K, np.array([941, 384.]) * K; D = (A1 - A0) / np.hypot(*(A1 - A0)); U = (X - A0[0]) * D[0] + (Y - A0[1]) * D[1]; V = -(X - A0[0]) * D[1] + (Y - A0[1]) * D[0]; Ln = np.hypot(*(A1 - A0))
MJ = np.clip(U / 10, 0, 1) * np.clip((Ln * 1.12 - U) / 60, 0, 1) * np.clip(1.25 - np.abs(V) / (6 + .24 * np.maximum(U, 0)), 0, 1) * (1 - reg([(908, 448), (1158, 448), (1158, 668), (908, 668)], 2))
# 창살 · 상자 · 선반 기둥은 불에서 떼어 두었다가 제자리에 다시 얹는다
lum = cv2.GaussianBlur(R, (0, 0), .7); thin = cv2.morphologyEx(R, cv2.MORPH_CLOSE, np.ones((1, 17), np.uint8)) - lum; ST = np.clip((70 - lum) / 22, 0, 1) * np.maximum(WIN, RACK) * 1.; ST = np.maximum(ST, np.clip((thin - 45) / 40, 0, 1) * np.clip((150 - lum) / 30, 0, 1) * RACK)
ST = np.maximum(ST, np.clip((thin - 28) / 30, 0, 1) * np.clip((185 - lum) / 30, 0, 1) * WIN * (Y > 322 * K))      # 창살 밑동
ST = cv2.GaussianBlur(F(ST), (0, 0), .8); IF = F(cv2.inpaint(np.uint8(np.clip(I, 0, 255)), np.uint8(cv2.dilate(ST, np.ones((3, 3))) > .25) * 255, 5, cv2.INPAINT_TELEA))
for x0, x1, y0, y1 in ((1083, 1168, 270, 345), (1222, 1315, 268, 343)):      # 창 아래 · 옆 틀이 끌려 올라오지 않게 안쪽 불로 채운다
    x0, x1, y0, y1 = [int(v * K) for v in (x0, x1, y0, y1)]; q = cv2.copyMakeBorder(IF[y0:y1, x0:x1], 0, 34, 0, 0, cv2.BORDER_REFLECT); IF[y0:y1 + 34, x0:x1] = q; IF[y0 + 25:y1 + 34, x0 - 16:x0] = q[25:, :16][:, ::-1]; IF[y0 + 25:y1 + 34, x1:x1 + 12] = q[25:, -12:][:, ::-1]
IF[..., 1] = np.where(MF > .1, np.minimum(IF[..., 1], .80 * IF[..., 2]), IF[..., 1])
warm = cv2.GaussianBlur(np.clip((R - B - 10) / 60, 0, 1), (0, 0), 3); FL = np.clip((Y - 604 * K) / 40, 0, 1)
def body():      # 바닥 위 사람 · 호스는 흔들리지 않게
    m = np.zeros((H, W), F)
    for x0, y0, x1, y1 in ((0, 300, 436, 1097), (490, 428, 774, 684), (907, 451, 1158, 659), (373, 534, 735, 668), (946, 681, 1080, 833), (1230, 623, 1330, 737), (1361, 590, 1447, 681), (1002, 595, 1447, 718)): m[int(y0 * K):int(y1 * K), int(x0 * K):int(x1 * K)] = 1
    return cv2.GaussianBlur(m, (0, 0), 8)
MR = warm * FL * (1 - body())
rs = np.random.RandomState(4)
def tile(s):      # 되풀이되는 결
    n = np.zeros((H, W), F)
    for o in range(3):
        k = rs.randint(-3, 4, (14, 2)) ; p = rs.rand(14) * 6.283; a = 1 / (1 + np.abs(k).sum(1))
        for (kx, ky), ph, q in zip(k, p, a): n += q * np.sin(6.2832 * (kx * X + ky * Y) / (s / (o + 1)) + ph) / (o + 1)
    return n / n.std()
T1, T2 = tile(240), tile(240)
def roll(n, v, t, s=240): d = v * t % s; i = int(d); f = d - i; return np.roll(n, -i, 0) * (1 - f) + np.roll(n, -i - 1, 0) * f
def flow(src, m, vx, vy, n, T, jit=0, t=0, ph0=0.):      # n = 8초 동안의 되풀이 수
    o = 0; ws = 0
    for q in (0, .5):
        p = (t * n / 8 + q + ph0) % 1; w = 1 - abs(2 * p - 1); d = p - .5; o = o + w * cv2.remap(src, F(X - m * (vx * d + jit * T[0])), F(Y - m * (vy * d + jit * T[1])), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); ws += w
    return o / ws
EMB = rs.rand(46, 6); STR = rs.rand(520, 5)
def frame(i):
    t = i / 30; o = I.copy(); a, b = roll(T1, 210, t), roll(T2, 150, t)      # 210·8, 150·8 은 240 의 배수
    q = flow(I, MS[...], 26, -64, 3, (a * .2, b * .2), 7, t); o += (q - o) * MS[..., None]
    q = flow(o, MI, 20, -46, 3, (a * .2, b * .2), 7, t, .3); o += (q - o) * MI[..., None]
    q = flow(IF, MF, 11, -42, 11, (a, b * .6), 3.6, t); fl = 1 + .13 * np.sin(6.2832 * (9 * t / 8 + X / 700)) * np.sin(6.2832 * 5 * t / 8 + 1) + .10 * a * MF; o += (q * fl[..., None] - o) * (MF * (1 - ST))[..., None]
    g = .5 + .5 * np.sin(6.2832 * 9 * t / 8) * np.sin(6.2832 * 5 * t / 8 + 1)
    for (cx, cy, r, k) in ((1130, 300, 105, .20), (1275, 290, 105, .20), (925, 380, 100, .14)):      # 둘레 벽에 어른거리는 불빛
        e = np.exp(-((X - cx * K) ** 2 + (Y - cy * K) ** 2) / (r * K) ** 2) * k * (g - .35); o += o * e[..., None] * F([.25, .75, 1.5])
    q = flow(o, MJ, float(D[0]) * 46, float(D[1]) * 46, 20, (a, b), .8, t); o += (q - o) * MJ[..., None]
    L = np.zeros((H, W), np.uint8)
    for s, c, d, e, h in STR:
        u = (s + t * (10 + round(6 * h)) / 8) % 1; sp = (3 + .25 * u * Ln) * (c - .5) * 1.3; u2 = max(0, u - .05 - .04 * d); sp2 = (3 + .25 * u2 * Ln) * (c - .5) * 1.3; sag = 10 * u * u; pt = lambda uu, ss, z: (int((A0[0] + D[0] * uu * Ln - D[1] * ss) * 16), int((A0[1] + D[1] * uu * Ln + D[0] * ss + z) * 16))
        cv2.line(L, pt(u2, sp2, 10 * u2 * u2), pt(u, sp, sag), int((60 + 130 * e) * (1 - .75 * u)), 1, cv2.LINE_AA, 4)
    k = (F(L) / 255 * np.clip(MJ * 1.6, 0, 1))[..., None]; o = o * (1 - k) + F([252, 246, 240]) * k
    q = cv2.remap(o, F(X + MR * 2.6 * np.sin(6.2832 * (Y / 19 - 8 * t / 8)) * np.clip((Y - 660) / 300, .25, 1)), Y, cv2.INTER_LINEAR); o += (q - o) * MR[..., None]; o *= (1 + MR * .16 * (g - .5))[..., None]
    for s, c, d, e, h, z in EMB:      # 불티
        n = 1 + int(2 * e); u = (s + n * t / 8) % 1; bx, by = ((930 + 20 * c, 370) if z < .3 else ((1130 if z < .65 else 1300) + 60 * (c - .5), 230)); x = (bx - (40 if z < .3 else -60) * u * (h + .3) + 8 * np.sin(6.283 * (2 * u + d))) * K; y = (by - (70 if z < .3 else 190) * u) * K; al = np.sin(np.pi * u) ** .7 * .9
        r = 1.1 + 1.1 * h; x0, y0 = int(x) - 7, int(y) - 7
        if y0 < 0: continue
        gy, gx = np.mgrid[y0:y0 + 15, x0:x0 + 15].astype(F); w = (np.exp(-((gx - x) ** 2 + (gy - y) ** 2) / (r * r)) + .22 * np.exp(-((gx - x) ** 2 + (gy - y) ** 2) / (r * r * 7)))[..., None] * al; o[y0:y0 + 15, x0:x0 + 15] += w * F([50, 150, 255])
    return np.clip(o, 0, 255).astype(np.uint8)[:1080]
if __name__ == '__main__':
    os.makedirs('q', exist_ok=True)
    if sys.argv[1] == 'still':
        cv2.imwrite('mask2.jpg', cv2.resize(np.uint8(255 * np.clip(np.stack([MJ, MS + MI, MF + MR * .5], -1), 0, 1)), (960, 540)))
        q = [frame(i)[0:660, 700:1456] for i in (0, 8, 16, 60)]; cv2.imwrite('st2.jpg', np.vstack([np.hstack(q[:2]), np.hstack(q[2:])]))
    else: a, b = map(int, sys.argv[1:3]); [cv2.imwrite(f'q/{i:04d}.png', frame(i), [16, 1]) for i in range(a * N // b, (a + 1) * N // b)]
