"""레퍼런스 헬멧 나머지(2026-12-26): 부축하는 구조대원 2명(정면 헬멧 = ref-008/helmet-red-front.webp) → firstin-s-aid24-h.webp · 복식사다리 돋보기 → firstin-s-lens-ladder3.jpg"""
from r23_helmet import *
from PIL import Image
def lens():
    a = cv2.imread(M + 'firstin-s-lens-ladder2.jpg').astype(np.float32); r = cv2.imread(M + 'firstin-s-re02.png', -1); t = r[2:64, 80:139]; b = (0, 0, 0, 0)
    for k in np.arange(1.3, 1.65, .01):
        q = cv2.resize(t, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); m = (q[..., 3] > 200).astype(np.float32); s = cv2.matchTemplate(a[380:620, 300:500], q[..., :3].astype(np.float32), cv2.TM_CCORR_NORMED, mask=cv2.merge([m] * 3)); s[~np.isfinite(s)] = 0; _, v, _, l = cv2.minMaxLoc(s); b = max(b, (v, k, l[0] + 300, l[1] + 380))
    v, k, x, y = b; print('돋보기 헬멧', b); W = np.float32([[k, 0, x - 80 * k], [0, k, y - 2 * k]]); s = cv2.warpAffine(a, W, (213, 120), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP, borderValue=(255, 255, 255)); al = r[:120, :, 3:]
    x0 = np.dstack([s, al]).clip(0, 255).astype(np.uint8); n = side(x0, 4)[..., :3].astype(np.float32); c = np.abs(n - x0[..., :3]).max(2) > 4; c[84:] = 0      # 바뀐 자리는 새 헬멧 면을 통째로 옮긴다(차이만 더하면 옛 단추 테두리가 남는다)
    c = cv2.morphologyEx(c.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9))) * (al[..., 0] > 200); up = lambda q: cv2.warpAffine(q, W, (a.shape[1], a.shape[0]), flags=cv2.INTER_CUBIC); n = up(n); n += (n - cv2.GaussianBlur(n, (0, 0), 1.2)) * .6; c = cv2.GaussianBlur(up(c.astype(np.float32)), (0, 0), .9).clip(0, 1)[..., None]
    cv2.imwrite(M + 'firstin-s-lens-ladder3.jpg', (a * (1 - c) + n * c).clip(0, 255).astype(np.uint8), [1, 92])
def aid():
    a = cv2.imread(M + 'firstin-s-aid24.webp', -1).astype(np.float32); R = np.asarray(Image.open(M + 'ref-008/helmet-red-front.webp').convert('RGB')).astype(np.float32)[..., ::-1]; H, W = R.shape[:2]; g = W / 495.
    # 헬멧 껍데기만(턱끈 · 안쪽 · 목 덮개 · 바탕 빼기)
    sh = [(98, 245), (100, 190), (103, 150), (112, 118), (135, 80), (165, 50), (205, 26), (222, 16), (242, 13), (262, 16), (280, 26), (318, 48), (350, 78), (372, 112), (384, 145), (388, 200), (386, 244), (377, 236), (366, 204), (340, 197), (243, 194), (148, 197), (124, 204), (114, 236)]
    m = cv2.GaussianBlur(cv2.fillPoly(np.zeros((H, W), np.uint8), [np.int32(np.array(sh) * g)], 255), (0, 0), 1.6 * g).astype(np.float32) / 255; P = np.dstack([R * m[..., None], m * 255]); w = 260; n = a.shape[1] // w; o = a.copy(); pos = []
    for i in range(n):
        f = a[:, i * w:(i + 1) * w]; r, h = red(f[..., :3]); r &= f[..., 3] > 200; yy, xx = np.mgrid[:f.shape[0], :w]
        for j, z in enumerate((xx < w * .5, xx >= w * .5)):
            q = cv2.morphologyEx((r & z & (yy < 80)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5))); c, l, st, _ = cv2.connectedComponentsWithStats(q); k = 1 + np.argmax(st[1:, 4]); pos.append((st[k][0] + st[k][2] / 2, st[k][1], st[k][2]))
    pos = np.array(pos, float).reshape(n, 2, 3); pos[..., 2] = np.median(pos[..., 2], 0); pos = np.stack([np.stack([np.convolve(np.pad(pos[:, j, k], 1, 'wrap'), [.25, .5, .25], 'valid') for k in range(3)], -1) for j in range(2)], 1); print('부축 헬멧', pos[0].round(1).tolist(), pos[:, 0].std(0).round(1))
    for i in range(n):
        for j in range(2):
            x, y, d = pos[i, j]; k = d * 1.10 / (290 * g); sg = 1 if j == 0 else -1; t = math.radians(6 * sg); c, s = math.cos(t) * k, math.sin(t) * k; cx, cy = 243 * g, 13 * g; mt = np.float32([[c, -s, x - c * cx + s * cy], [s, c, y - 1.5 - s * cx - c * cy]]); L = cv2.warpAffine(cv2.GaussianBlur(P, (0, 0), .42 / k), mt, (w, a.shape[0]), flags=cv2.INTER_AREA)
            al = L[..., 3:] / 255; gr = L[..., :3] * np.float32([.93, .84, .86]); b = o[:, i * w:(i + 1) * w]; nz = np.maximum(b[..., 3:] / 255, 0); A = al + nz * (1 - al); rgb = (gr + b[..., :3] * nz * (1 - al)) / np.maximum(A, 1e-3); o[:, i * w:(i + 1) * w] = np.dstack([rgb, A * 255])
    Image.fromarray(cv2.cvtColor(o.clip(0, 255).astype(np.uint8), cv2.COLOR_BGRA2RGBA)).save(M + 'firstin-s-aid24-h.webp', quality=92, method=4)
import math, sys; lens(); None if 'lens' in sys.argv else aid()
