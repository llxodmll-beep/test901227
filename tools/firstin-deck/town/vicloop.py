"""구조대상자 영상의 반복 이음매(2026-12-29 사용자 요청 「얼굴 겹침 고쳐줘」): dxfire.py 가 끝 30장을 처음과 겹쳐 이어 4초마다 얼굴 · 팔이 두 겹으로 보였다.
연기 · 벽은 그대로 두고 사람이 있는 칸만, 몸짓이 멈추는 두 끝점 사이를 갔다가 되돌아오게 다시 잇는다(겹침 없음). 사이 장면은 움직임을 따라 옮겨 만든다.
쓰는 법: python3 vicloop.py <vic|size> <나올 폴더>   → e0000.png …(120장)"""
import sys, os, numpy as np, cv2
K, O = sys.argv[1:3]; M = os.path.dirname(os.path.abspath(__file__)) + '/../../../taestep/media/'; os.makedirs(O, exist_ok=True)
A, B = 4, 71      # 몸을 왼쪽으로 가장 기울인 두 장(그 사이 두 번 왕복) — 겹쳐 이은 90장 이후는 쓰지 않는다
X0, Y0, X1, Y1, FE = dict(vic=(246, 104, 573, 464, 5), size=(255, 149, 327, 229, 1.5))[K]
v = cv2.VideoCapture(M + 'firstin-v-dx-%s-a.mp4' % K); F = []
while True:
    ok, f = v.read()
    if not ok: break
    F.append(f)
N = len(F); H, W = F[0].shape[:2]; m = np.zeros((H, W), np.float32); m[Y0:Y1, X0:X1] = 1; m = cv2.GaussianBlur(m, (0, 0), FE / 2)[..., None]
P = 40; box = (slice(max(0, Y0 - P), min(H, Y1 + P)), slice(max(0, X0 - P), min(W, X1 + P))); dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); g = [cv2.cvtColor(f[box], cv2.COLOR_BGR2GRAY) for f in F[:B + 2]]; yy, xx = np.mgrid[0:g[0].shape[0], 0:g[0].shape[1]].astype(np.float32)
def at(t):
    i = int(t); u = t - i; a, b = F[i][box], F[i + 1][box]
    if u < .02: return a.astype(np.float32)
    fl, bk = dis.calc(g[i], g[i + 1], None), dis.calc(g[i + 1], g[i], None); w = lambda s, q, k: cv2.remap(s, xx - q[..., 0] * k, yy - q[..., 1] * k, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    return w(a, fl, u) * (1 - u) + w(b, bk, 1 - u) * u
def roof(c):
    """규모 그림의 옥상 구조대상자를 지운다(2026-12-29 사용자 요청 — 40쪽에서 처음 찾는 사람이 미리 보였음): 하늘은 양옆에서 잇고, 가려진 실외기는 왼쪽의 같은 실외기에서 옮긴다"""
    l, r = c[24:72, 214:220].mean(1), c[24:72, 264:270].mean(1); u = np.linspace(0, 1, 46)[None, :, None]; s = c[24:72, 220:266] * 0 + l[:, None] * (1 - u) + r[:, None] * u; w = np.minimum(1, np.minimum(np.arange(46), np.arange(46)[::-1]) / 3)[None, :, None]; c[24:72, 220:266] = c[24:72, 220:266] * (1 - w) + s * w
    c[70:84, 232:254] = c[70:84, 175:197]; return c      # 두 실외기 사이 = 57
for q in range(N):
    p = (2 * q / N) % 2; t = A + (B - A) * (p if p <= 1 else 2 - p); c = F[q].astype(np.float32); k = m[box]; c[box] = c[box] * (1 - k) + at(t) * k; c = roof(c) if K == 'size' else c; cv2.imwrite('%s/e%04d.png' % (O, q), np.clip(c, 0, 255).astype(np.uint8))
