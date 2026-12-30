"""부축해 걷기를 새로 그린 판으로(2026-12-30 사용자 요청 「78쪽 새로 그리기」) → iso/s-aid-n.webp(움직임) · iso/s-aid-n1.png(멈춘 그림)
받은 그림 src/aid-steps.webp(Codex $imagegen, 768×512 칸 넷 가운데 앞의 셋 = 딛고 · 들고 · 내딛는 반걸음)
나머지 반걸음은 사람마다 허리 아래를 좌우로 뒤집어 만든다. 허리 위는 첫 컷으로 고정해 얼굴 · 손이 흔들리지 않는다."""
import os, cv2, numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(H, '..', '..', 'taestep', 'media', 'iso', '')
m = np.array(Image.open(H + '/src/aid-steps.webp').convert('RGB')).astype(np.float32)
def cut(c):      # 흰 바탕 지우기(밖에서 이어진 흰 곳 + 팔다리 사이 갇힌 흰 틈 — 반사 띠의 은색은 노란 띠에 둘러싸여 있어 남긴다)
    lo = c.min(2); w = (lo > 218).astype(np.uint8); n, l, s, _ = cv2.connectedComponentsWithStats(w, connectivity=4); bg = np.zeros_like(w)
    yel = (c[..., 0] - c[..., 2] > 90) & (c[..., 1] > 170)
    for i in range(1, n):
        if s[i, 4] < 5 or (s[i, 1] > 425 and s[i, 4] < 80 and s[i, 0]): continue
        q = l == i; ring = (cv2.dilate(q.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0) & ~q
        if s[i, 0] == 0 or (s[i, 1] > 185 and (s[i, 1] > 226 or 320 < s[i, 0] < 342 or 428 < s[i, 0] < 440) and yel[ring].mean() < .12 and c[q].min(1).mean() > 224 - 14 * (226 < s[i, 1] < 425)) or (318 < s[i, 1] < 338 and any(b < s[i, 0] + s[i, 2] / 2 < b + 12 for b in (270, 380, 492))): bg[q] = 1
    for x, y in ((388, 335), (496, 325), (276, 325)):      # 다리 사이에 낀 흰 점
        v = c[y - 14:y + 15, x - 8:x + 9]; bg[y - 14:y + 15, x - 8:x + 9] |= ((v.min(2) > 165) & (v.max(2) - v.min(2) < 40)).astype(np.uint8)
    core = (cv2.erode(1 - bg, np.ones((5, 5), np.uint8)) > 0); _, lb = cv2.distanceTransformWithLabels((~core).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    ref = np.zeros((lb.max() + 1, 3), np.float32); ref[lb[core]] = c[core]; q = ref[lb]; ed = ~core & (bg == 0)      # 테두리 두 줄은 안쪽 색으로 되살려 흰 실금을 없앰
    a = np.where(bg > 0, 0., np.where(ed, ((255 - lo) / np.maximum(255 - q.min(2), 40)).clip(0, 1), 1.)); far = cv2.distanceTransform((~core).astype(np.uint8), cv2.DIST_L2, 5) > 5; a = np.where(far & (bg == 0), 1., a)
    rgb = np.where((ed & ~far & (a < .97))[..., None], q, c)
    return np.dstack([rgb, a * 255])
F = [cut(m[y:y + 512, x:x + 768]) for x, y in ((0, 0), (768, 0), (0, 512))]
u = F[0]; hem = np.full(768, 221)      # 사람마다 허리 줄: 대원 = 허리띠 아래, 구조대상자 = 윗옷 자락
for x in range(329, 432):
    col = u[195:228, x, :3]; g = np.where((col.mean(1) > 78) & (np.abs(col[:, 0] - col[:, 2]) < 26))[0]; hem[x] = 195 + g.max() + 1 if len(g) else 206
hem[329:432] = cv2.medianBlur(hem[329:432].astype(np.float32).reshape(1, -1), 5)[0]
yy, xx = np.mgrid[:512, :768]; up = yy < hem[None]
def big(q):      # 부스러기 버리기
    n, l, s, _ = cv2.connectedComponentsWithStats(q.astype(np.uint8), connectivity=4); return np.isin(l, [i for i in range(1, n) if s[i, 4] > 400])
def parts(f):      # 허리 아래를 세 사람으로 나눔(맞닿은 곳은 옷 색으로)
    tan = f[..., 0] - f[..., 2] > 22; low = (yy >= hem[None] - 4) & (f[..., 3] > 0) & ((yy >= hem[None]) | (xx < 326) | (xx > 436))
    foot = yy > 395; L = low & np.where(foot, xx < 340, (xx < 318) | ((xx < 338) & tan)); R = low & np.where(foot, xx > 448, (xx > 441) | ((xx > 424) & tan)); L, R = [(cv2.morphologyEx(big(q).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)) > 0) & low for q in (L, R)]
    return L, big(low & ~L & ~R), R
AX = []
for k, M in enumerate(parts(u)):
    q = np.where(M[232 if k != 1 else 224] & (u[232 if k != 1 else 224, :, 3] > 200))[0]; AX.append((q.min() + q.max()) / 2)
AX[1] = 380.
def layer(f, M): z = f.copy(); z[~M] = 0; return z
def over(b, t):
    A = t[..., 3:] / 255; B = b[..., 3:] / 255; o = A + B * (1 - A); return np.dstack([(t[..., :3] * A + b[..., :3] * B * (1 - A)) / np.maximum(o, 1e-4), o * 255])
def frame(f, flip, dy):
    o = np.zeros((512, 768, 4), np.float32); P = parts(f)
    for k in (1, 0, 2):
        z = layer(f, P[k])
        if k == 1:      # 바지 허리를 윗옷 속까지 올려 뒤집어도 틈이 없게
            for x in range(326, 436):
                q = np.where(z[205:260, x, 3] > 250)[0]
                if len(q): t = 205 + q[0] + 2; z[196:t, x] = z[t, x]
        if flip: M = np.float32([[-1, 0, 2 * AX[k]], [0, 1, 0]]); z[..., :3] *= z[..., 3:] / 255; z = cv2.warpAffine(z, M, (768, 512)); z[..., :3] /= np.maximum(z[..., 3:] / 255, 1e-3)
        if k == 1: z[..., 3] *= (yy >= hem[None] + 1) | (u[..., 3] > 200)
        o = over(o, z)
    T = u.copy(); T[..., 3] *= np.where((xx < 326) | (xx > 436), ((hem[None] - yy) / 4).clip(0, 1), up); o = over(o, T); q = np.zeros((520, 768, 4), np.float32); q[8 - dy:520 - dy] = o
    s = np.zeros((520, 768), np.float32); cv2.ellipse(s, (388, 480), (178, 20), 0, 0, 360, 1, -1); s = cv2.GaussianBlur(s, (0, 0), 9) * 82
    return over(np.dstack([np.full((520, 768), 38.), np.full((520, 768), 40.), np.full((520, 768), 52.), s]), q)[:, 180:600]
G = [frame(F[i], fl, d) for fl in (0, 1) for i, d in ((0, 0), (1, 4), (2, 2))]; G = [Image.fromarray(g.clip(0, 255).astype(np.uint8)) for g in G]
if __name__ == '__main__':
    G[0].save(O + 's-aid-n1.png', optimize=True); G[0].save(O + 's-aid-n.webp', save_all=True, append_images=G[1:], duration=[170, 150, 150] * 2, loop=0, quality=90, method=5); print(AX, G[0].size)
