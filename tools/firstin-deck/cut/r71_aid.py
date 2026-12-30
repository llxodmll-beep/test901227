"""부축해 걷기(면체 착용)를 새로 그린 걸음으로(2026-12-30 사용자 요청) → firstin-s-aid12-n.webp
걸음 = tools/iso-ref/aidwalk.py(입체 미니어처 교안 78쪽과 같은 그림). 면체 = 새 그림체 진압대원(iso/i50-26-b.webp)의 면체를 두 대원 얼굴에 한 번만 붙임 — 허리 위는 모든 컷이 같은 그림이라 면체가 흔들리지 않는다."""
import os, sys, cv2, numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../iso-ref'); import aidwalk as W
M = H + '/../../../taestep/media/'
s = np.array(Image.open(M + 'iso/i50-26-b.webp').convert('RGBA')).astype(np.float32)
P = [(385, 205), (409, 182), (461, 171), (525, 176), (577, 195), (598, 221), (596, 274), (577, 326), (551, 353), (564, 382), (593, 416), (622, 463), (631, 516), (598, 516), (593, 474), (561, 432), (525, 418), (504, 405), (472, 421), (448, 428), (417, 416), (407, 387), (411, 363), (389, 321), (384, 263)]
m = np.zeros(s.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(P)], 255, cv2.LINE_AA); s = np.dstack([s[..., :3], m.astype(np.float32)])
def put(b, k, cx, top, flip):      # k = 배율, cx = 면체 가운데가 놓일 x, top = 면체 윗줄 y
    S = 4; q = s.copy(); q[..., :3] *= q[..., 3:] / 255; f = -1 if flip else 1
    q = cv2.warpAffine(q, np.float32([[f * k * S, 0, (cx - f * k * 491) * S], [0, k * S, (top - k * 171) * S]]), (768 * S, 512 * S), flags=cv2.INTER_AREA); q = cv2.resize(q, (768, 512), interpolation=cv2.INTER_AREA); a = q[..., 3:] / 255
    r = b[..., :3]; red = (r[..., 0] - r[..., 1] > 70) & (r[..., 0] - r[..., 2] > 60) & (W.yy < 64); red = cv2.GaussianBlur(cv2.morphologyEx(red.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), .5)[..., None]; a = a * (1 - red)
    b[..., :3] = r * (1 - a) + q[..., :3] * (1 - red); b[..., 3] = np.maximum(b[..., 3], a[..., 0] * 255)
put(W.u, .212, 299, 57, True); put(W.u, .212, 482, 57, False)
GAP = {0: (276, 389, 499), 1: (268, 387, 494), 2: (269, 389, 495)}      # 컷마다 세 사람의 두 다리 사이 x
def legs(f, k, st, sw):      # 딛는 다리(그림 왼쪽) · 나가는 다리의 길이를 따로 줄이거나 늘인 중간 컷
    o = f.copy(); o[..., :3] *= o[..., 3:] / 255; L, C, R = W.parts(f); q = o.copy(); q[W.yy >= 250] = 0
    for M, g in zip((C, L, R), (GAP[k][1], GAP[k][0], GAP[k][2])):
        for side, z in ((M & (W.xx < g), st), (M & (W.xx >= g), sw)):
            y0 = 250; v = o * side[..., None]; v[:y0] = 0; v = cv2.warpAffine(v, np.float32([[1, 0, 0], [0, z, y0 - y0 * z]]), (768, 512), flags=cv2.INTER_LINEAR); a = v[..., 3:] / 255; q = v + q * (1 - a)
    q[..., :3] /= np.maximum(q[..., 3:] / 255, 1e-3); return q
K = [(W.F[0], 0), (legs(W.F[0], 0, .985, .97), 2), (W.F[1], 4), (legs(W.F[2], 2, 1.01, .8), 3), (W.F[2], 2), (legs(W.F[2], 2, .93, 1.03), 1)]
G = [W.frame(f, fl, d) for fl in (0, 1) for f, d in K]
def stand():      # 멈춰 선 자세 = 딛는 다리를 사람마다 좌우로 하나씩
    f = W.F[2]; o = f.copy(); o[..., :3] *= o[..., 3:] / 255; L, C, R = W.parts(f); q = o.copy(); q *= ((np.where(np.abs(W.xx - 380) < 54, 256, 276) - W.yy) / 3).clip(0, 1)[..., None]
    for M, g, ax in zip((C, L, R), (GAP[2][1], GAP[2][0], GAP[2][2]), (W.AX[1], W.AX[0], W.AX[2])):
        v = o * (M & (W.xx < g - (0 if ax == W.AX[1] else 5)))[..., None]; v[:250] = 0; z = cv2.warpAffine(v, np.float32([[-1, 0, 2 * ax - (0 if ax == W.AX[1] else 9)], [0, .975, 250 * .025]]), (768, 512))
        for t in (z, v): q = t + q * (1 - t[..., 3:] / 255)
    q[..., :3] /= np.maximum(q[..., 3:] / 255, 1e-3); return W.frame(q, 0, 0)
G.insert(0, stand())      # 첫 칸 = 멈춘 자세(엔진 규칙: 칸 수 = sheet + 1)
if __name__ == '__main__':
    w, h = 336, 416; o = np.concatenate([g for g in G], 1).clip(0, 255); o[..., :3] *= o[..., 3:] / 255; o = cv2.resize(o, (w * 13, h), interpolation=cv2.INTER_AREA); o[..., :3] /= np.maximum(o[..., 3:] / 255, 1e-3)
    Image.fromarray(o.clip(0, 255).astype(np.uint8)).save(M + 'firstin-s-aid12-n.webp', quality=90, method=6); print(o.shape)
