"""26쪽 첫 장면(위에서 본 펌프차) 문에 로고(2027-01-01): 이미 뽑아 둔 낱장(x6/all)에 logo_door.py 가 바꾼 몫만 같은 카메라로 더한다.  python prio_logo.py <몇째> <갈래 수>  → x6n/"""
import cv2, sys, os, numpy as np
os.chdir('/tmp/claude-0/s/181949613437/scratchpad'); F = np.float32; W, H = 1456, 1080; TT, XF = 6.4, .40
def E(t, a, b): x = min(1, max(0, (t - a) / (b - a))); return x * x * (3 - 2 * x)
r = lambda f: F(cv2.resize(cv2.imread(f), (1456, 1092), interpolation=cv2.INTER_LANCZOS4))[:H]; D = r('l4/top26.png') - r('x6/plate/out.png'); D[np.abs(D).max(2) < 2.5] = 0
def add(a, n):
    t = n / 30; g = E(t, TT - 1.0, TT + .1) ** 1.6; z = 1.0 + .13 * E(t, 0, 5.6) + 1.0 * g; cx, cy = 728 + 6 * E(t, 0, 5), 540 - 50 * E(t, .2, 5.2); tx, ty = 728 * (1 - g) + 779 * g, 540 * (1 - g) + 442 * g; cx, cy = cx * (1 - g) + 714 * g, cy * (1 - g) + 750 * g
    o = cv2.warpAffine(D, np.float64([[z, 0, tx - z * cx], [0, z, ty - z * cy]]), (W, H), flags=cv2.INTER_LINEAR)
    if g > .03:
        for j in (.5, .25, .125): o = sum(cv2.warpAffine(o, np.float64([[s, 0, (1 - s) * tx], [0, s, (1 - s) * ty]]), (W, H)) for s in (1 - .05 * g * j, 1 + .05 * g * j)) / 2
        k = 1 + 2 * int(14 * g); o = cv2.blur(cv2.blur(o, (1, k)), (1, k))
    k = E(t, TT - XF, TT); q = 1 + 2 * int(60 * k); o = cv2.blur(cv2.blur(o, (1, q)), (1, q)) * (1 - k) if k > 0 else o; return np.uint8(np.clip(F(a) + o, 0, 255))
if __name__ == '__main__':
    os.makedirs('x6n', exist_ok=True)
    for n in range(int(sys.argv[1]), 192, int(sys.argv[2])): cv2.imwrite(f'x6n/{n:04d}.png', add(cv2.imread(f'x6/all/{n:04d}.png'), n), [16, 1])
