"""구조대원(적색 헬멧)에게 공기호흡기 면체를 씌운다(2026-12-27 사용자 요청 「RIT 대원들도 화재진압대원처럼 면체 착용」 · 「32페이지도 … 실제로도 착용하고 들어가거든」).
진압대원 조각(firstin-s-en24-d-v)의 면체 · 두건을 떼어 얼굴 자리에 맞추고, 헬멧 챙은 그 위에 남긴다. 용기의 네모 구멍도 메운다.
  python3 r37_mask.py            → 32 · 42쪽 조각의 새 판(…-m.webp)
  from r37_mask import wear      → 28쪽 영상(r30_door.py)의 RIT 대원"""
import os, numpy as np, cv2
from PIL import Image
M = os.path.dirname(os.path.abspath(__file__)) + '/../../../taestep/media/'
_e = np.asarray(Image.open(M + 'firstin-s-en24-d-v.webp').convert('RGBA'))[:, :265].astype(np.float32); _e[..., :3] *= _e[..., 3:] / 255
_m = np.zeros(_e.shape[:2], np.uint8); cv2.fillPoly(_m, [np.int32([(64, 49), (84, 50), (101, 51), (106, 58), (110, 69), (106, 80), (99, 87), (89, 87), (86, 93), (76, 97), (65, 94), (58, 86), (60, 78), (64, 75)]) * 8], 255, cv2.LINE_AA, 3); PIECE = _e * (_m / 255.)[..., None]
def wear(s, k=1., ang=13, sc=1.0):
    """s = 미리 곱한 RGBA(빨강 먼저) float, 왼쪽을 보는 구조대원. k = 기준 조각(213×349) 대비 크기"""
    s = s.copy(); a = np.maximum(s[..., 3:], 1) / 255; c = s[..., :3] / a; r, g, b = c[..., 0], c[..., 1], c[..., 2]; H, W = s.shape[:2]; yy, xx = np.mgrid[:H, :W]
    red = (r > 120) & (g < 75) & (b < 85) & (s[..., 3] > 200) & (yy < H * .30); hx = xx[red].mean()
    skin = (b > 82) & (r - b > 22) & (r - b < 105) & (r > 125) & (r > g + 14) & (s[..., 3] > 120) & (yy < H * .26) & (yy > H * .09) & (xx < hx)
    skin = cv2.morphologyEx(skin.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)) > 0; n, lb, st, _ = cv2.connectedComponentsWithStats(skin.astype(np.uint8)); skin = lb == 1 + int(st[1:, 4].argmax()); rc = cv2.morphologyEx(red.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)) > 0; tx = np.nonzero(rc.any(0))[0][0]; ty = np.nonzero(rc[:, tx:tx + max(2, int(2 * k))].any(1))[0].mean(); nx, ny = tx - 5.5 * k, ty + 20.5 * k      # 헬멧 챙 끝을 기준으로 얼굴 자리를 잡는다
    t = np.deg2rad(ang); R = np.float32([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]) * sc * k; p0 = np.float32([66, 50]); q0 = np.float32([tx - 3.5 * k, ty + 3.5 * k]); A = np.c_[R, q0 - R @ p0]; src = cv2.GaussianBlur(PIECE, (0, 0), .45 / (sc * k)) if sc * k < .8 else PIECE; P = cv2.warpAffine(src, A, (W, H), flags=cv2.INTER_LINEAR)
    bx = lambda x, y: (nx + (x - 80.5) * k, ny + (y - 57) * k); x0, y0 = bx(84, 38.5); x1, y1 = bx(113, 56); cap = np.clip((y0 + (xx - x0) * (y1 - y0) / (x1 - x0) - yy) + .5, 0, 1)      # 헬멧 챙 아래선
    keep = np.clip(1 - cap, 0, 1); keep[(xx > bx(107, 0)[0]) & (cv2.morphologyEx(red.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0)] = 0; s[(xx < nx + 4 * k) & (yy > ty + 4 * k) & (yy < ny + 12 * k)] = 0
    old = cv2.dilate(skin.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32) * keep; old = cv2.GaussianBlur(old, (0, 0), .5 * k)[..., None]; hood = (xx > nx + 9 * k)[..., None]; s = np.where(hood, s * (1 - old) + np.float32([26, 26, 32, 255]) * old * (s[..., 3:] / 255), s * (1 - old))
    P = P * keep[..., None]; s = s * (1 - P[..., 3:] / 255) + P
    al = (s[..., 3] > 60).astype(np.uint8); n, lb, st, _ = cv2.connectedComponentsWithStats(1 - al)      # 용기에 난 작은 구멍
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if ar < 60 * k * k and x > hx and y < H * .45 and x > 0 and x + w < W: z = cv2.dilate((lb == i).astype(np.uint8), np.ones((5, 5), np.uint8)); u = s[..., :3].clip(0, 255).astype(np.uint8); s[..., :3] = np.where(z[..., None] > 0, cv2.inpaint(u, z, 3, cv2.INPAINT_TELEA), s[..., :3]); s[..., 3] = np.where(z > 0, 255, s[..., 3])
    return s
if __name__ == '__main__':
    for n in ('firstin-s-re24-h-f', 'firstin-s-re24s-h-f'):
        a = np.asarray(Image.open(M + n + '.webp').convert('RGBA')).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; o = []
        for c in np.split(a, a.shape[1] // 213, 1):
            r = (c[..., 0] > 120) & (c[..., 1] < 75) & (c[..., 2] < 85); r[100:] = 0; f = (c[..., 2] > 82) & (c[..., 0] - c[..., 2] > 22) & (c[..., 0] > 125) & (c[..., 0] > c[..., 1] + 14); f[95:] = 0; X = np.arange(213); right = (f.sum(0) * X).sum() / f.sum() > (r.sum(0) * X).sum() / r.sum()
            q = wear(c[:, ::-1] if right else c); o.append(q[:, ::-1] if right else q)
        o = np.concatenate(o, 1); o[..., :3] /= np.maximum(o[..., 3:], 1) / 255; Image.fromarray(o.clip(0, 255).astype(np.uint8)).save(M + n + '-m.webp', quality=92, method=5); print(n + '-m')
