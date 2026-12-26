"""구조대원 헬멧을 소방 레퍼런스 150쪽(적색 방화헬멧 네 방향 · media/ref-008/helmet-red-*.webp)에 맞춘다(2026-12-26 사용자 요청 「구조대원 헬멧 레퍼런스 참고해」).
옆 = 형광 반사 조각 3개(앞 · 가운데 · 뒤) + 검은 세모 부착대, 뒤 = 가운데 능선 양쪽의 형광 반사띠 2개, 목 덮개 = 황갈색. 앞쪽 소방새매는 그대로, 뒤에는 없음.
  python3 tools/firstin-deck/cut/r23_helmet.py → firstin-s-re3 · re-d3 · re03 · re0-d3.png, iso/s-rescue-back-e3 · ed3.png"""
import cv2, numpy as np, os
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/'); Q = 6
def mask(sh, P, soft=.35):
    m = cv2.fillPoly(np.zeros((sh[0] * Q, sh[1] * Q), np.uint8), [np.int32(np.array(P) * Q)], 255, cv2.LINE_AA); return cv2.resize(cv2.GaussianBlur(m, (0, 0), soft * Q), (sh[1], sh[0]), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
def fill(f, m, ok, n=900):      # m 자리를 둘레의 헬멧 색으로 이어 채운다
    f = f.copy(); f[m] = f[ok].mean(0); w = (ok | m).astype(np.float32)
    for _ in range(n):
        a = sum(np.roll(f * w[..., None], d, x) for d, x in ((1, 0), (-1, 0), (1, 1), (-1, 1))); k = sum(np.roll(w, d, x) for d, x in ((1, 0), (-1, 0), (1, 1), (-1, 1))); f[m] = (a / np.maximum(k, 1)[..., None])[m]
    f[m] += np.random.default_rng(2).normal(0, 1.1, (int(m.sum()), 1)); return f
def lime(f, polys, col, ref):      # 형광 조각: 어두운 테 + 헬멧 명암을 따라가는 밝기
    g = cv2.GaussianBlur(f.max(2), (0, 0), 1.2)[..., None] / ref; g = .55 + .45 * g.clip(.5, 1.5)
    for P in polys:
        c = np.mean(P, 0); R = [tuple(np.array(p) + (np.array(p) - c) / max(1e-3, np.linalg.norm(np.array(p) - c)) * .75) for p in P]; o = mask(f.shape, R, .3) * .75; f = f * (1 - o) + f * .28 * o; m = mask(f.shape, P, .28); f = f * (1 - m) + (np.float32(col) * g).clip(0, 255) * m
    return f
OCH = np.float32([.60, .93, 1.05])
def ochre(f, P): m = mask(f.shape, P, .8); return f * (1 - m) + (f * OCH) * m
def red(f): h = cv2.cvtColor(f.clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV); return ((h[..., 0] < 9) | (h[..., 0] > 168)) & (h[..., 1] > 110) & (h[..., 2] > 60), h
def side(a, lo=0):      # 옆모습 한 칸(lo = 옛 단추가 조금 더 아래에 있는 그림)
    f = a[..., :3].astype(np.float32); al = a[..., 3]; r, h = red(f); H, W = al.shape; yy, xx = np.mgrid[:H, :W]
    z = mask((H, W), [(102, 17), (112, 16), (141 + lo, 32), (141 + lo, 50), (112, 47 + lo), (113, 38), (102, 28)], .1)[..., 0] > .5; col = np.median(f[z & (h[..., 0] > 26) & (h[..., 0] < 42) & (h[..., 1] > 130)], 0)
    m = cv2.dilate((z & ~(r & (h[..., 1] > 165)) & (al > 60)).astype(np.uint8), np.ones((7, 7))).astype(bool) & (al > 60) & (z | r) & (yy < 41 + lo + (xx - 108) * .9); ok = r & ~m & (al > 240); b = (slice(0, 70), slice(75, 145)); f[b] = fill(f[b], m[b], ok[b])
    A = cv2.getAffineTransform(np.float32([(1537, 172), (1888, 232), (1720, 20)]), np.float32([(80, 20.5), (135, 62), (113, 2.5)])); t = lambda P: [tuple(A @ (x, y, 1)) for x, y in P]
    f = lime(f, [t([(1622, 118), (1688, 130), (1704, 180), (1688, 182), (1630, 148)]), t([(1738, 112), (1794, 112), (1828, 181), (1772, 181)]), t([(1816, 110), (1852, 116), (1868, 183), (1844, 181)])], col, np.median(f[r].max(1)))
    T = t([(1724, 136), (1776, 184), (1772, 206), (1708, 204), (1700, 184)]); k = mask((H, W), T, .3); f = f * (1 - k) + np.float32([44, 34, 34]) * k; q = mask((H, W), [tuple(np.array(p) * .55 + np.mean(T, 0) * .45 - .5) for p in T], .5) * .5; f = f * (1 - q) + np.float32([82, 70, 70]) * q
    f = ochre(f, [(110, 43), (118, 53), (130, 61), (129, 77), (121, 76), (110, 69), (105.5, 59), (107, 48)]); return np.dstack([f, al]).clip(0, 255).astype(np.uint8)
def back(a):      # 뒷모습(왼쪽 뒤에서 본 모습 · 마크를 지운 판에)
    f = a[..., :3].astype(np.float32); al = a[..., 3]; r, h = red(f); H, W = al.shape; yy, xx = np.mgrid[:H, :W]; b = (slice(25, 95), slice(110, 220))
    ly = (yy > 38) & (yy < 63) & (xx > 114) & (xx < 147); col = np.median(f[ly & (h[..., 0] > 26) & (h[..., 0] < 42) & (h[..., 1] > 130)], 0)
    d = (np.hypot((xx - 141) / 8.5, (yy - 70.5) / 9.5) < 1) & ~((xx < 136) & (yy > 76)); f[b] = fill(f[b], d[b], (r & ~d & (al > 240))[b])
    ref = np.median(f[r & (yy > 45) & (yy < 85) & (xx > 150)].max(1)); s = np.exp(-((xx - 186.5 - (yy - 60) * .03) / 1.1) ** 2) * ((yy > 44) & (yy < 86)) * np.clip((yy - 44) / 10, 0, 1); s2 = np.exp(-((xx - 183.5) / 1.6) ** 2) * ((yy > 44) & (yy < 86)) * np.clip((yy - 44) / 10, 0, 1)
    f = f * (1 - .34 * s[..., None]) + (f * .12 + np.float32([20, 18, 34])) * s2[..., None]      # 가운데 능선이 아래까지 이어지게
    f = lime(f, [[(151, 49.5), (163.5, 52), (166.5, 67.5), (155.5, 65)], [(168.5, 53.5), (181, 55), (181.5, 69.5), (170.5, 68.5)], [(189.5, 55), (207, 52), (208.5, 64.5), (190, 69.5)]], col, ref)
    T = [(142, 60.5), (150.5, 71), (149.5, 76.5), (137, 74.5), (135.5, 70)]; k = mask((H, W), T, .35); f = f * (1 - k) + np.float32([40, 30, 30]) * k; q = mask((H, W), [tuple(np.array(p) * .5 + np.mean(T, 0) * .5 - .6) for p in T], .6) * .5; f = f * (1 - q) + np.float32([80, 68, 68]) * q
    f = ochre(f, [(145, 91), (175, 95), (206, 91), (218, 114), (213, 121), (185, 124), (145, 127), (138, 121)]); return np.dstack([f, al]).clip(0, 255).astype(np.uint8)
def strip(n, o):
    a = cv2.imread(M + n, -1); w = 213; c = a.shape[1] // w; h0 = a[:95, 68:145, :3]; out = []
    for i in range(c):
        x = a[:, i * w:(i + 1) * w]; p = cv2.copyMakeBorder(x, 8, 8, 8, 8, cv2.BORDER_CONSTANT); _, _, _, l = cv2.minMaxLoc(cv2.matchTemplate(p[..., :3], h0, cv2.TM_CCOEFF_NORMED)); dx, dy = l[0] - 8 - 68, l[1] - 8; s = np.roll(p, (-dy, -dx), (0, 1)); s = cv2.copyMakeBorder(side(s[8:-8, 8:-8]), 8, 8, 8, 8, cv2.BORDER_CONSTANT); z = p.copy(); t = np.roll(s, (dy, dx), (0, 1)); y1 = 8 + 82 + dy; x0, x1 = 8 + 72 + dx, 8 + 146 + dx; z[8:y1, x0:x1] = t[8:y1, x0:x1]; out.append(z[8:-8, 8:-8]); print(n, i, dx, dy)
    cv2.imwrite(M + o, np.hstack(out))
if __name__ == '__main__':
    for s in ('', '-d'): strip('firstin-s-re%s2.png' % s, 'firstin-s-re%s3.png' % s); strip('firstin-s-re0%s2.png' % s, 'firstin-s-re0%s3.png' % s)
    for s in ('e', 'ed'): cv2.imwrite(M + 'iso/s-rescue-back-%s3.png' % s, back(cv2.imread(M + 'iso/s-rescue-back-%s2.png' % s, -1)))
