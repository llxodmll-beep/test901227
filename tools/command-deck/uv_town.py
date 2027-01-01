"""15쪽(2027-01-01 사용자 요청 「건물들이 다 너무 똑같이 생겼어 … 지붕색도 조금은 달라야」): 기준 장에서 다시 칠한 이웃 공장들을 카메라 움직임에 맞춰 낱장마다 옮겨 입힌다. 불난 공장 · 차 · 사람 · 연기는 원본 그대로.
  python uv_town.py still <장…>   (TEST=1 이면 지붕색만 바꾼 임시 그림으로 시험)"""
import cv2, numpy as np, sys, os
cv2.setNumThreads(2); R = '/tmp/claude-0/s/181949613437/scratchpad/'; S = R + 'w15/'; F = np.float32; W, H = 1920, 1080; rd = lambda i: cv2.imread(R + f'usr/fr/{i + 1:04d}.jpg')
SH = {'A': (4, 127, 14), 'B': (128, 222, 220), 'C': (226, 318, 227), 'E': (422, 566, 538), 'G': (1619, 1787, 1787)}
# 기준 장에서 손대지 않을 자리(불난 공장 · 도로 · 차)
NO = {'A': [[(1345, 78), (1690, 40), (1700, -10), (1930, -10), (1930, 1090), (1000, 1090), (-10, 1090), (-10, 800), (330, 690), (1250, 440), (1290, 330), (1270, 260), (1180, 225), (1260, 205), (1325, 230), (1345, 200)]],
      'B': [[(-10, -10), (360, -10), (380, 110), (485, 225), (490, 480), (-10, 1090)], [(-10, 560), (480, 480), (900, 420), (1930, 110), (1930, 1090), (-10, 1090)]],
      'C': [[(75, 375), (1310, 75), (1290, -10), (1640, -10), (1600, 70), (1640, 85), (1800, 220), (1800, 480), (1930, 560), (1930, 1090), (150, 1090), (230, 860)]],
      'E': [[(40, 298), (1215, 88), (1215, -10), (1440, -10), (1400, 60), (1585, 150), (1590, 380), (1930, 420), (1930, 1090), (60, 1090), (250, 690), (75, 480)]],
      'G': [[(150, 372), (240, 358), (1228, 262), (1222, 150), (1350, 150), (1350, 250), (1400, 241), (1526, 338), (1520, 440), (1600, 510), (1930, 482), (1930, 1090), (-10, 1090), (-10, 990), (58, 968), (54, 580), (-10, 560), (-10, 425), (150, 408)]]}
Z = {k: np.load(S + f'h{k}.npz') for k in 'ABCEFG' if os.path.exists(S + f'h{k}.npz')}; hh = lambda k, i: Z[k]['H'][int(np.abs(Z[k]['i'] - i).argmin())]
def hom(k, i):
    c = SH[k][2]; M = hh(k, min(i, 543)) if k == 'E' else hh(k, i); M = M @ np.linalg.inv(hh(k, c)); return hh('F', i) @ np.linalg.inv(hh('F', 543)) @ M if k == 'E' and i > 543 else M
K = {}
def load(k):
    a = rd(SH[k][2])
    if os.environ.get('TEST'):
        h = cv2.cvtColor(F(a) / 255, cv2.COLOR_BGR2HSV); m = cv2.GaussianBlur(F((h[..., 0] > 200) & (h[..., 0] < 235) & (h[..., 1] > .6)), (0, 0), 1)[..., None]; g = F(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY))[..., None]; e = a * (1 - m) + g * F([.9, 1.3, 2.1]) * m
    else:
        e = F(cv2.resize(cv2.imread(S + f'b{k}/out.png'), (W, H), interpolation=cv2.INTER_AREA)); g = lambda z: cv2.GaussianBlur(cv2.Laplacian(cv2.cvtColor(np.uint8(np.clip(z, 0, 255)), cv2.COLOR_BGR2GRAY), cv2.CV_32F), (0, 0), 1.5); M = np.eye(2, 3, dtype=F)
        try: _, M = cv2.findTransformECC(g(a), g(e), M, cv2.MOTION_AFFINE, (3, 80, 1e-6), None, 5); e = cv2.warpAffine(e, M, (W, H), flags=cv2.INTER_CUBIC + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE); print(k, '맞춤', np.round(M, 4).tolist())
        except cv2.error: print(k, '맞춤 실패')
    n = np.zeros((H, W), np.uint8); [cv2.fillPoly(n, [np.int32(p)], 255) for p in NO[k]]; al = cv2.GaussianBlur(F(cv2.erode(255 - n, np.ones((5, 5)))) / 255, (0, 0), 3); K[k] = (F(a), np.clip(e, 0, 255), al)
def town(i):
    """원본 i 장의 이웃 공장을 새 모습으로 → 그림"""
    k = next((k for k, (a, b, _) in SH.items() if a <= i <= b), None); I = rd(i)
    if not k: return I
    if k not in K: load(k)
    a, e, al = K[k]; M = hom(k, i); wp = lambda z, f=cv2.INTER_CUBIC: cv2.warpPerspective(z, M, (W, H), flags=f)
    A = wp(a, cv2.INTER_LINEAR); ok = wp(np.ones((H, W), F), cv2.INTER_LINEAR); g = lambda z: cv2.GaussianBlur(cv2.cvtColor(np.uint8(np.clip(z, 0, 255)), cv2.COLOR_BGR2GRAY), (0, 0), .8)
    ga, gi = F(g(A)), F(g(I)); v = ok > .99; s = (gi[v].mean() / max(1, ga[v].mean())); ga = np.uint8(np.clip(ga * s, 0, 255) * v + gi * ~v); gi = np.uint8(gi)
    D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); D.setFinestScale(1); f = D.calc(gi, ga, None); f = np.dstack([cv2.medianBlur(f[..., 0], 5), cv2.medianBlur(f[..., 1], 5)]); f = cv2.GaussianBlur(f, (0, 0), 5); n = np.linalg.norm(f, axis=2, keepdims=True); f *= np.minimum(1, 40 / (n + 1e-3))
    Y, X = np.mgrid[0:H, 0:W].astype(F); P = np.linalg.inv(M); x, y = X + f[..., 0], Y + f[..., 1]; w = P[2, 0] * x + P[2, 1] * y + P[2, 2]; mx, my = F((P[0, 0] * x + P[0, 1] * y + P[0, 2]) / w), F((P[1, 0] * x + P[1, 1] * y + P[1, 2]) / w); rm = lambda z, b: cv2.remap(z, mx, my, cv2.INTER_CUBIC if z.ndim == 3 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT if b else cv2.BORDER_REPLICATE)
    A, E_, m = rm(a, 0), rm(e, 0), rm(al, 0); out = (mx < -1) | (mx > W) | (my < -1) | (my > H); m = m * ~((mx < -90) | (mx > W + 90) | (my < -60) | (my > H + 60))
    if k == 'A': ss = F([(I[..., c].mean() + .5) / (A[..., c].mean() + .5) for c in range(3)]) if i < 14 else F([1, 1, 1]); A, E_ = A * ss, E_ * ss      # 어둠에서 밝아지는 처음
    d = cv2.GaussianBlur(np.abs(A - I).mean(2), (0, 0), 3); m = m * np.maximum(np.clip((34 - d) / 12, 0, 1), cv2.GaussianBlur(F(out), (0, 0), 4) if k == 'A' else 0); m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]      # 다른 것이 가린 자리(차 · 연기)는 원본
    return np.uint8(np.clip(I * (1 - m) + (E_ + (I - A) * .25) * m, 0, 255))
if __name__ == '__main__':
    q = [cv2.resize(town(int(i)), (960, 540), interpolation=cv2.INTER_AREA) for i in sys.argv[2:]]; q += [q[0] * 0] * (len(q) % 2); cv2.imwrite(R + 'out/k.jpg', np.vstack([np.hstack(q[j:j + 2]) for j in range(0, len(q), 2)]), [1, 92])
