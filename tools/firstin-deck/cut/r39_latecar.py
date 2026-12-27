"""34쪽부터 서 있는 후착 펌프차 · 물탱크차(2026-12-27 사용자 지적 「소방차량 디테일 좀 올려줘 · 너무 성의없다」):
단순한 입체 모형 대신 선착대 차와 같은 그림(s-pump-e-dl · s-tank-e-dl)을 옆길 방향으로 돌려 쓴다. 좌우를 뒤집으면 거꾸로 되는 「119」는 그 자리에서 다시 바로 세우고, 옆길 기울기에 맞춰 눕힌다.
→ firstin-s-late-pump-f.png · -late-tank-f.png (바탕 2500×1410 의 네모 1330,200~1770,560 · 2배, 제자리)"""
import os, sys, cv2, numpy as np
from PIL import Image
M = os.path.dirname(os.path.abspath(__file__)) + '/../../../taestep/media/firstin-'; BX = (1330, 200, 1770, 560); Q = 2
CAR = {'pump': dict(cx=62.6, hw=36, cy=130, hh=27, s=.40, W=176, foot=(199, 206), at=(1622, 447)),
       'tank': dict(cx=69.5, hw=29, cy=112, hh=22, s=.43, W=186, foot=(196, 178), at=(1482, 349))}
def car(k):
    c = CAR[k]; a = Image.open(M + 's-%s-e-dl.png' % k).convert('RGBA'); a = a.crop(a.getbbox()).transpose(0); U = 3; a = a.resize((a.width * U, a.height * U), 3); f = np.asarray(a).astype(np.float32); al = f[..., 3:] / 255; p = np.dstack([f[..., :3] * al, f[..., 3:]])
    H, W = p.shape[:2]; yy, xx = np.mgrid[:H, :W].astype(np.float32); X, Y = xx / U, yy / U; mx = 2 * c['cx'] - X; my = Y + c['s'] * (mx - X); q = cv2.remap(p, mx * U, my * U, cv2.INTER_CUBIC)
    v = Y - (c['cy'] + c['s'] * (X - c['cx'])); m = np.clip((c['hw'] - abs(X - c['cx'])) / 3, 0, 1) * np.clip((c['hh'] - abs(v)) / 3, 0, 1); p = p * (1 - m[..., None]) + q * m[..., None]
    z = c['W'] * Q / (W / 1.); sx, sh = z * .93, .17; A = np.float32([[sx, 0, 0], [sh * sx, z, 0]]); fx, fy = c['foot'][0] * U, c['foot'][1] * U; tx, ty = (c['at'][0] - BX[0]) * Q, (c['at'][1] - BX[1]) * Q
    A[0, 2] = tx - A[0, 0] * fx; A[1, 2] = ty - A[1, 0] * fx - A[1, 1] * fy; R = 3; o = cv2.warpAffine(p, A * R, ((BX[2] - BX[0]) * Q * R, (BX[3] - BX[1]) * Q * R), flags=cv2.INTER_LINEAR); o = cv2.resize(o, None, fx=1 / R, fy=1 / R, interpolation=cv2.INTER_AREA)
    al = np.maximum(o[..., 3:] / 255, 1e-3); rgb = o[..., :3] / al; rgb = rgb + (rgb - cv2.GaussianBlur(rgb, (0, 0), 1.1)) * .35; a1 = o[..., 3] / 255
    g = lambda pts: cv2.GaussianBlur(cv2.fillPoly(np.zeros(a1.shape, np.float32), [np.int32([((x * U * A[0, 0] + A[0, 2]), (x * U * A[1, 0] + y * U * A[1, 1] + A[1, 2])) for x, y in pts])], 1.), (0, 0), 7)      # 바퀴 밑 그늘 — 길에 붙어 보이게
    a2 = g(dict(pump=[(14, 178), (150, 262), (282, 286), (384, 246), (392, 226), (120, 150)], tank=[(8, 122), (170, 214), (268, 246), (356, 222), (362, 200), (120, 110)])[k]) * .62; a = a1 + a2 * (1 - a1); rgb = (rgb * a1[..., None] + np.float32([22, 22, 38]) * (a2 * (1 - a1))[..., None]) / np.maximum(a, 1e-3)[..., None]
    o = np.dstack([rgb, a * 255]).clip(0, 255).astype(np.uint8); o[o[..., 3] < 3] = 0; return Image.fromarray(o, 'RGBA')
if __name__ == '__main__':
    b = Image.open(M + 'g-deploy-nw-h-c9h.jpg').convert('RGBA').crop(BX).resize((880, 720), 3); b.alpha_composite(Image.open(M + 's-late-road.png').convert('RGBA'))
    for k in ('tank', 'pump'): t = car(k); t.save(M + 's-late-%s-f.png' % k, optimize=True); b.alpha_composite(t)
    fg = Image.open(M + 's-late-fg3.png').convert('RGBA'); b.alpha_composite(fg.crop(((1330 - 1130) * 2, 280, 1280, 1000)), (0, 0)); b.convert('RGB').resize((1760, 1440), 3).save(sys.argv[1], quality=93)
