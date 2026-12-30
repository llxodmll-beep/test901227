"""13쪽 「대응조직」 칸 그림: 뒤쪽 공장과 화면 속 공장에만 그을음을 입힌다(기준 = 낡고 그을린 공장).  python3 org_soot.py <받은 그림> <나올 그림>
창 · 문 위로 번지는 그을음 = 창 자리에서 위로 갈수록 넓어지고 옅어지는 얼룩 × 구름 무늬. 앞의 천막 · 사람은 건드리지 않는다"""
import sys, numpy as np, cv2
a = cv2.imread(sys.argv[1]).astype(np.float32); H, W = a.shape[:2]; k = W / 640; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) / k
r = np.random.default_rng(7)
def cloud(s, sx=1): return cv2.resize(cv2.GaussianBlur(r.random((H // s + 2, W // (s * sx) + 2)).astype(np.float32), (0, 0), 1.1), (W, H), interpolation=cv2.INTER_CUBIC)
def norm(n): return np.clip((n - n.mean()) / n.std() * .28 + .62, 0, 1)
N = norm(cloud(int(14 * k))) * .6 + norm(cloud(int(5 * k))) * .4; V = norm(cloud(int(4 * k)).mean(0, keepdims=True).repeat(H, 0) + cloud(int(9 * k)) * .3)
def plume(x0, x1, y, up, dn, amp):      # y = 창 아래 끝, up = 위로 번지는 길이, dn = 아래로 흘러내린 길이
    t = np.clip((y - yy) / up, 0, 1); c = (x0 + x1) / 2; hw = (x1 - x0) / 2 * (1.02 + .55 * t); e = np.clip((hw - np.abs(xx - c)) / (3 + 13 * t) + .5, 0, 1)
    U = (yy <= y) * e * (1 - t) ** .55 * np.clip((yy - (y - up)) / 6, 0, 1); D = (yy > y) * np.clip((hw - np.abs(xx - c)) / 5 + .3, 0, 1) * np.clip(1 - (yy - y) / dn, 0, 1) * V * .6
    return amp * (U + D)
M = np.maximum.reduce([plume(325, 398, 128, 72, 40, .95), plume(423, 489, 128, 84, 46, 1.0), plume(515, 581, 128, 76, 42, .95), plume(606, 660, 128, 66, 34, .8), plume(336, 466, 152, 62, 1, .8)])
M = np.clip(M * (.45 + .9 * N), 0, .93)
hsv = cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_BGR2HSV); bright = np.clip((xx * 0 + 1), 0, 1)
canopy = (yy > 228 - np.abs(xx - 332) * .0) | ((yy > 226 - 0) & (yy > 0)); M[canopy] = 0
M[(yy > 212)] *= 0
G = np.array([30, 28, 27], np.float32); tex = .75 + .5 * (cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)[..., None] / 255)
o = a * (1 - M[..., None]) + G * tex * M[..., None]
# 화면 속 공장: 오른쪽 지붕과 벽에 작은 그을음
m2 = np.clip(1 - (((xx - 512) / 40) ** 2 + ((yy - 392) / 26) ** 2), 0, 1) ** .6 * (.4 + .9 * N) * .8; m2[(xx < 370) | (xx > 570) | (yy < 338) | (yy > 440)] = 0
o = o * (1 - m2[..., None]) + G * m2[..., None]; cv2.imwrite(sys.argv[2], np.clip(o, 0, 255).astype(np.uint8))
