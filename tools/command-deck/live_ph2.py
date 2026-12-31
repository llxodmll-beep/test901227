"""23쪽(국면 2 표지) 배경: 새로 그린 공격전략 그림(x4/w2/out.png)의 불 · 연기 · 물줄기 · 바닥 빛만 흐르게 한 8초 되풀이 영상(2026-12-31).
  그려진 결을 두 갈래로 흘려 번갈아 섞으므로 그림체가 그대로 남고 처음과 끝이 이어진다.   python live_ph2.py still | <몇째> <갈래 수>  (낱장 x4/o/)"""
import sys, os, cv2, numpy as np
cv2.setNumThreads(1); os.chdir('/tmp/claude-0/s/181949613437/scratchpad/x4'); F = np.float32; W, H, N = 1920, 1080, 240; K = W / 1672
I = F(cv2.resize(cv2.imread('w2/out.png'), (W, H), interpolation=cv2.INTER_LANCZOS4)); Y, X = np.mgrid[0:H, 0:W].astype(F)
B, G, R = I[..., 0], I[..., 1], I[..., 2]
def reg(P, b):      # 다각형(그림 원래 좌표) → 부드러운 덮개
    m = np.zeros((H, W), F); cv2.fillPoly(m, [np.int32(np.array(P) * K)], 1.); return cv2.GaussianBlur(m, (0, 0), b)
hot = np.clip((R - B - 60) / 60, 0, 1) * np.clip((R - 120) / 60, 0, 1)
WIN = np.maximum(reg([(1335, 193), (1453, 192), (1453, 247), (1335, 249)], 1.5), reg([(1508, 188), (1625, 186), (1625, 243), (1508, 246)], 1.5))
RACK = reg([(1085, 235), (1222, 225), (1222, 400), (1150, 408), (1150, 500), (1085, 500)], 6)
hz = cv2.GaussianBlur(hot, (0, 0), 7); MF = np.clip(WIN * np.clip(hz * 2.2, 0, 1) + RACK * np.clip(hz * 1.8, 0, 1), 0, 1)
dark = cv2.GaussianBlur(np.clip((118 - (R + G + B) / 3) / 40, 0, 1) * np.clip(1 - (np.maximum(B, R) - G) / 26, 0, 1), (0, 0), 9)
MS = np.clip(dark * 1.7, 0, 1) * reg([(1265, -40), (1600, -40), (1600, 60), (1475, 132), (1400, 132), (1265, 30)], 10)
MI = reg([(1070, 240), (1215, 232), (1190, 300), (1110, 330), (1060, 300)], 12) * .9      # 문 안 연기
A0, A1 = np.array([1001, 468.]) * K, np.array([1185, 345.]) * K; D = (A1 - A0) / np.hypot(*(A1 - A0)); U = (X - A0[0]) * D[0] + (Y - A0[1]) * D[1]; V = -(X - A0[0]) * D[1] + (Y - A0[1]) * D[0]; Ln = np.hypot(*(A1 - A0))
MJ = np.clip(U / 10, 0, 1) * np.clip((Ln * 1.12 - U) / 60, 0, 1) * np.clip(1.25 - np.abs(V) / (8 + .27 * np.maximum(U, 0)), 0, 1) * (1 - reg([(1148, 408), (1300, 400), (1300, 620), (1148, 620)], 2))
# 창살 · 상자 · 선반 기둥은 불에서 떼어 두었다가 제자리에 다시 얹는다
lum = cv2.GaussianBlur(R, (0, 0), .7); thin = cv2.morphologyEx(R, cv2.MORPH_CLOSE, np.ones((1, 17), np.uint8)) - lum; ST = np.clip((70 - lum) / 22, 0, 1) * np.maximum(WIN, RACK) * 1.; ST = np.maximum(ST, np.clip((thin - 45) / 40, 0, 1) * np.clip((150 - lum) / 30, 0, 1) * RACK)
for x in (1372, 1421, 1545, 1591): ST[int(186 * K):int(250 * K), int((x - 2.4) * K):int((x + 2.6) * K)] = WIN[int(186 * K):int(250 * K), int((x - 2.4) * K):int((x + 2.6) * K)]
for x0, x1, y0, y1 in ((1350, 1409, 231, 250), (1510, 1586, 227, 246)): q = np.s_[int(y0 * K):int(y1 * K), int(x0 * K):int(x1 * K)]; ST[q] = np.maximum(ST[q], np.clip((165 - lum[q]) / 25, 0, 1) * WIN[q])      # 창 안 상자
ST = cv2.GaussianBlur(F(ST), (0, 0), .8); IF = F(cv2.inpaint(np.uint8(np.clip(I, 0, 255)), np.uint8(cv2.dilate(ST, np.ones((3, 3))) > .25) * 255, 5, cv2.INPAINT_TELEA))
for x0, x1, y0, y1 in ((1337, 1452, 196, 246), (1511, 1623, 191, 241)):      # 창틀이 불에 끌려 들어오지 않게 창 안의 불로 둘레를 채운다
    x0, x1, y0, y1 = [int(v * K) for v in (x0, x1, y0, y1)]; p = 34; IF[y0 - p:y1 + p, x0 - p:x1 + p] = cv2.copyMakeBorder(IF[y0:y1, x0:x1], p, p, p, p, cv2.BORDER_REFLECT)
IF[..., 1] = np.where(MF > .1, np.minimum(IF[..., 1], .80 * IF[..., 2]), IF[..., 1])
warm = cv2.GaussianBlur(np.clip((R - B - 10) / 60, 0, 1), (0, 0), 3); FL = np.clip((Y - 585 * K) / 40, 0, 1)
def body():      # 바닥 위 사람 · 호스는 흔들리지 않게
    m = np.zeros((H, W), F)
    for x0, y0, x1, y1 in ((610, 330, 995, 690), (1140, 400, 1410, 650), (1445, 250, 1610, 705), (225, 595, 640, 660)): m[int(y0 * K):int(y1 * K), int(x0 * K):int(x1 * K)] = 1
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
    q = flow(IF, MF, 4, -44, 11, (a, b * .6), 3.6, t); fl = 1 + .13 * np.sin(6.2832 * (9 * t / 8 + X / 700)) * np.sin(6.2832 * 5 * t / 8 + 1) + .10 * a * MF; o += (q * fl[..., None] - o) * (MF * (1 - ST))[..., None]
    g = .5 + .5 * np.sin(6.2832 * 9 * t / 8) * np.sin(6.2832 * 5 * t / 8 + 1)
    for (cx, cy, r, k) in ((1394, 225, 95, .20), (1567, 220, 95, .20), (1175, 390, 120, .16)):      # 둘레 벽에 어른거리는 불빛
        e = np.exp(-((X - cx * K) ** 2 + (Y - cy * K) ** 2) / (r * K) ** 2) * k * (g - .35); o += o * e[..., None] * F([.25, .75, 1.5])
    q = flow(o, MJ, float(D[0]) * 46, float(D[1]) * 46, 20, (a, b), .8, t); o += (q - o) * MJ[..., None]
    L = np.zeros((H, W), np.uint8)
    for s, c, d, e, h in STR:
        u = (s + t * (10 + round(6 * h)) / 8) % 1; sp = (3 + .25 * u * Ln) * (c - .5) * 1.3; u2 = max(0, u - .05 - .04 * d); sp2 = (3 + .25 * u2 * Ln) * (c - .5) * 1.3; sag = 10 * u * u; pt = lambda uu, ss, z: (int((A0[0] + D[0] * uu * Ln - D[1] * ss) * 16), int((A0[1] + D[1] * uu * Ln + D[0] * ss + z) * 16))
        cv2.line(L, pt(u2, sp2, 10 * u2 * u2), pt(u, sp, sag), int((60 + 130 * e) * (1 - .75 * u)), 1, cv2.LINE_AA, 4)
    k = (F(L) / 255 * np.clip(MJ * 1.6, 0, 1))[..., None]; o = o * (1 - k) + F([252, 246, 240]) * k
    q = cv2.remap(o, F(X + MR * 3.2 * np.sin(6.2832 * (Y / 19 - 8 * t / 8)) * np.clip((Y - 640) / 300, .25, 1)), Y, cv2.INTER_LINEAR); o += (q - o) * MR[..., None]; o *= (1 + MR * .16 * (g - .5))[..., None]
    for s, c, d, e, h, z in EMB:      # 불티
        n = 1 + int(2 * e); u = (s + n * t / 8) % 1; bx, by = ((1200 + 20 * c, 330) if z < .5 else (1445 + 60 * (c - .5), 128)); x = (bx - (50 if z < .5 else -30) * u * (h + .3) + 8 * np.sin(6.283 * (2 * u + d))) * K; y = (by - (90 if z < .5 else 135) * u) * K; al = np.sin(np.pi * u) ** .7 * .9
        r = 1.1 + 1.1 * h; x0, y0 = int(x) - 7, int(y) - 7
        if y0 < 0: continue
        gy, gx = np.mgrid[y0:y0 + 15, x0:x0 + 15].astype(F); w = (np.exp(-((gx - x) ** 2 + (gy - y) ** 2) / (r * r)) + .22 * np.exp(-((gx - x) ** 2 + (gy - y) ** 2) / (r * r * 7)))[..., None] * al; o[y0:y0 + 15, x0:x0 + 15] += w * F([50, 150, 255])
    return np.clip(o, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    os.makedirs('o', exist_ok=True)
    if sys.argv[1] == 'still':
        cv2.imwrite('mask.jpg', cv2.resize(np.uint8(255 * np.clip(np.stack([MJ, MS + MI, MF + MR * .5], -1), 0, 1)), (960, 540)))
        q = [frame(i)[100:700, 1140:1900] for i in (0, 8, 16, 60)]; cv2.imwrite('st.jpg', np.vstack([np.hstack(q[:2]), np.hstack(q[2:])]))
    else: a, b = map(int, sys.argv[1:3]); [cv2.imwrite(f'o/{i:04d}.png', frame(i), [16, 1]) for i in range(a * N // b, (a + 1) * N // b)]
