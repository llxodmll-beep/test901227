"""단면 그림 4층 구조대상자(2026-12-27 사용자 요청 「미니어처랑 비율을 비슷하게」): 사진 같은 상반신에 다리를 이은 사람 대신, 옥상 구조대상자와 같은 미니어처 인물에 4층 사람의 회색 긴팔을 입힌다.
쓰는 법: python r32_victim.py <나올 폴더>   (바탕 = 사람 없는 단면을 r26_rooms.put 으로 다시 만든다)"""
import sys, cv2, numpy as np
sys.path.insert(0, 'tools/firstin-deck/cut'); M = 'taestep/media/'
def figure():
    g = cv2.imread(M + 'firstin-s-roofman2.png', -1); h, w = g.shape[:2]; k = 4; g = cv2.resize(g, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); b = g[..., :3].astype(np.float32); hsv = cv2.cvtColor(g[..., :3], cv2.COLOR_BGR2HSV); H, S_, V = [hsv[..., i].astype(np.float32) for i in range(3)]
    yy, xx = np.mgrid[0:h * k, 0:w * k].astype(np.float32) / k
    shirt = ((H > 66) & (H < 104) & (S_ > 45)).astype(np.uint8); shirt = cv2.morphologyEx(shirt, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); shirt = (cv2.dilate(shirt, np.ones((5, 5), np.uint8)) * (yy < 226)).astype(np.float32); poly = lambda P: cv2.fillPoly(np.zeros(g.shape[:2], np.float32), [np.int32(np.array(P) * k)], 1)
    arm = np.maximum(poly(ARM_L), poly(ARM_R)) * (1 - shirt)      # 손목까지 소매
    # 소매를 도톰하게: 팔보다 넓은 띠를 새로 칠하고(가운데 밝고 가장자리 어둡게) 셔츠 소매와 잇는다
    tube = np.zeros(g.shape[:2], np.float32); lit = np.zeros_like(tube)
    for (x0, y0, r0), (x1, y1, r1) in (((62, 83, 6.4), (97, 128, 11)), ((214, 71, 6), (178, 113, 11))):
        dx, dy = x1 - x0, y1 - y0; n = (dx * dx + dy * dy) ** .5; t = ((xx - x0) * dx + (yy - y0) * dy) / n / n; r = r0 + (r1 - r0) * np.clip(t, 0, 1); c = ((xx - x0) * dy - (yy - y0) * dx) / n; c = c if dx > 0 else -c; e = c / r
        k_ = np.clip((r - np.abs(c)) * 1.6, 0, 1) * np.clip((t + .0) * n * 1.4, 0, 1) * (t < 1.02); u = 168 - 62 * np.clip(np.abs(e + .18) - .15, 0, 1) ** 1.4 + 7 * np.sin(t * 15 + e * 1.4) - 22 * np.exp(-((t * n - 2.6) / 1.5) ** 2); lit = np.where(k_ > tube, u, lit); tube = np.maximum(tube, k_)
    m = np.clip(cv2.GaussianBlur(np.maximum(shirt, arm), (0, 0), 1.6) * 1.3, 0, 1)[..., None]
    L = cv2.cvtColor(g[..., :3], cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32); ls = np.where(shirt > 0, L * 1.02 + 38, np.clip(L, 75, 255) * .78 + 20); lum = np.clip(cv2.GaussianBlur(ls, (0, 0), 1.2), 40, 205)[..., None]
    b = b * (1 - m) + lum * np.float32([.93, .965, .985]) * m; al = g[..., 3].astype(np.float32); tb = (tube * (1 - cv2.GaussianBlur(shirt, (0, 0), 5)))[..., None]; b = b * (1 - tb) + lit[..., None] * np.float32([.93, .965, .985]) * tb; al = np.maximum(al, tb[..., 0] * 255); o = np.dstack([b, al]).clip(0, 255)
    # 다리 길이 .80 · 몸 너비 1.10 — 대원 미니어처와 같은 통통한 비율
    y0 = 236 * k; lg = o[y0:]; lg = cv2.resize(lg, (lg.shape[1], int(lg.shape[0] * .80)), interpolation=cv2.INTER_AREA); o = np.vstack([o[:y0], lg]); return cv2.resize(o, (int(o.shape[1] * 1.10), o.shape[0]), interpolation=cv2.INTER_LINEAR).clip(0, 255)
ARM_L = [(53, 85), (65, 75), (104, 112), (96, 145), (78, 138)]; ARM_R = [(212, 62), (225, 73), (194, 130), (178, 128), (174, 100)]
def put(o, fx, fy, hh):
    v = figure(); q = np.where(v[..., 3] > 30); v = v[q[0].min():q[0].max() + 1, q[1].min():q[1].max() + 1]; ww = round(v.shape[1] * hh / v.shape[0]); a = v[..., 3:] / 255; v = np.dstack([v[..., :3] * a, a]); v = cv2.resize(v, (ww, hh), interpolation=cv2.INTER_AREA)
    x, y = int(fx - ww * .5), fy - hh; H, W = o.shape[:2]; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); s = .5 * np.exp(-(((xx - fx) / 40) ** 2 + ((yy - fy + 3) / 8) ** 2)); o = o * (1 - s[..., None]); p = o[y:y + hh, x:x + ww]; o[y:y + hh, x:x + ww] = p * (1 - v[..., 3:]) + v[..., :3] * np.float32([.92, .97, 1.02]); return o
if __name__ == '__main__':
    OUT = sys.argv[1]; f = figure(); cv2.imwrite(OUT + '/vic.png', f.astype(np.uint8)); R = sys.argv[2] if len(sys.argv) > 2 else None
    if R:      # R = 네 집 그림 폴더(town/rooms3d.py). 불타기 전 · 뒤 두 장
        sys.argv = ['r26_rooms.py', R, OUT]; import r26_rooms as A
        for s, d in (('c6', 'c16'), ('c11', 'c17')): cv2.imwrite('%s/firstin-g-cutz2-n-h-%s.jpg' % (OUT, d), put(A.put(cv2.imread(M + 'firstin-g-cutz2-n-h-%s.jpg' % s)), 1000, 352, 204).clip(0, 255).astype(np.uint8), [1, 92])
