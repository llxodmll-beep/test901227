"""26쪽 끌어 돌려 보기의 창 불(taestep/ts/orbit-smoke.js 가 그때그때 그리는 것)도 같은 불로: 창 벽면을 똑바로 본 60장(4초, 초당 15장)을 6×10 한 장에 담는다(2026-12-30).
  python3 smokesheet.py <win 계산> <나올 webp>     한 칸 = 창 너비를 1 로 볼 때 가로 -0.75 ~ 1.65, 세로(위로) 창 높이의 -0.04 ~ 2.4"""
import sys, glob, numpy as np, cv2, firecut
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
from firesim import BOX, HX, HZ
F = np.float32; c_ = lambda a: np.clip(a, 0, 1); CW, CH, SS = 320, 200, 2; C = dict(firecut.SC['win'], S=13)
def one(i):
    k = i * 2; LL = [(k + firecut.XF, 1.)]
    if k >= firecut.LOOP - firecut.XF: t = (k - firecut.LOOP + firecut.XF + 1) / (firecut.XF + 1); t = t * t * (3 - 2 * t); LL = [(k + firecut.XF, 1 - t), (k + firecut.XF - firecut.LOOP, t)]
    W, H = CW * SS, CH * SS; v, u = np.mgrid[0:H, 0:W].astype(F); x = ((u + .5) / W * 2.4 - .75 - .5) * 2 * HX; z = (2.4 - (v + .5) / H * 2.44) * HZ; X0, X1, Y0, Y1, Z0, Z1 = BOX['win']; tot = 0
    hole = cv2.GaussianBlur((c_((HX - abs(x)) / .01) * c_(z / .01) * c_((HZ - z) / .01)).astype(F), (0, 0), .7)[..., None]
    for n, wt in LL:
        L, h = firecut.layers('win', C, n); c = np.zeros((H, W, 4), F)
        for y, g in L:
            q = max(0, -y); zz = z + q * .12; xx = x - C['lean'] * np.clip(zz - 1.55, 0, None) ** 1.12; r = np.maximum(cv2.remap(g, ((xx - X0) / h - .5).astype(F), ((zz - Z0) / h - .5).astype(F), cv2.INTER_LINEAR), 0)
            if y >= 0: r = r * hole
            c = c * (1 - np.minimum(r[..., 3:], 1)) + r
        tot = tot + c * wt
    fade = c_((2.3 - z / HZ) / .7) * c_(np.minimum(u, W - u) / 40); tot = tot * fade[..., None].astype(F); o = firecut.out(tot, C).astype(F) / 255; a = o[..., 3:]; P = np.dstack([o[..., :3] * a, a]); d = lambda q: cv2.resize(q.astype(F), (CW, CH), interpolation=cv2.INTER_AREA); hl, x, z = d(hole[..., 0]), d(x), d(z); vz = (z - HZ) / (.53 * HZ)
    hs = c_((vz + .06) / .06) * c_((1 - vz) / .05); wl = c_((1.05 * HX - abs(x)) / (.05 * HX)) * hs; b = np.zeros((CH, CW, 4), F); ov = lambda b, col, al: b * (1 - al[..., None]) + np.dstack([np.broadcast_to(col, (CH, CW, 3)) * al[..., None], al]); b = ov(b, F([.27, .26, .33]), wl); b = ov(b, F([.045, .055, .085]) + c_(1 - z / HZ)[..., None] * F([.03, .12, .34]), hl); b = b * (1 - P[..., 3:]) + P
    al = b[..., 3:]; return (np.dstack([b[..., 2::-1] / np.maximum(al, 1e-3), al]).clip(0, 1) * 255).round().astype(np.uint8)
if __name__ == '__main__':
    firecut.L_ = sorted(glob.glob(sys.argv[1] + '/f*.npz')); S = Image.new('RGBA', (CW * 6, CH * 10))
    with ProcessPoolExecutor(2) as e:
        for i, a in enumerate(e.map(one, range(60))): S.paste(Image.fromarray(a), (i % 6 * CW, i // 6 * CH))
    S.save(sys.argv[2], quality=72, method=6, alpha_quality=80)
