"""연기 기둥을 투명 배경으로 그린다(서쪽에서 본 모습, 46m × 60m). town_plume_vdb.py 가 다듬은 계산을 앞에서 뒤로 쌓아 그리고, 위 하늘빛 · 옆 노을빛 · 밑동 불빛을 계산한다.
쓰는 법: python3 town_plume.py <vdb 폴더> <나갈 폴더> 걸음 …"""
import bpy, numpy as np, sys, os, cv2, glob
bpy.utils.expose_bundled_modules(); import openvdb as vdb
from scipy.ndimage import zoom, gaussian_filter as gf, map_coordinates as mc
I, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True); W, H, Y0, Z0, PX = 690, 900, -12.0, 7.0, 60 / 900; r = np.random.RandomState(8); NS = [r.rand(32, 32, 32).astype(np.float32) for _ in range(2)]; cv2.setNumThreads(1)
def frame(f):
    g = vdb.read('%s/f_%04d.vdb' % (I, f), 'density'); fl = vdb.read('%s/f_%04d.vdb' % (I, f), 'flame'); b0, b1 = g.evalActiveVoxelBoundingBox(); sh = [b1[i] - b0[i] + 1 for i in range(3)]; A = np.zeros(sh, np.float32); B = np.zeros(sh, np.float32); g.copyToArray(A, ijk=b0); fl.copyToArray(B, ijk=b0); o = g.transform.indexToWorld(b0); dx = .4
    A = np.clip(A, 0, 3.0); K = .55      # 1m 마다 가려지는 정도
    up = np.exp(-K * .42 * dx * (np.cumsum(A[:, :, ::-1], 2)[:, :, ::-1] - A)); sd = np.exp(-K * .50 * dx * (np.cumsum(A, 1) - A)); fr = np.exp(-K * .5 * dx * (np.cumsum(A, 0) - A)); up, sd = gf(up, 1.0), gf(sd, 1.0)
    X = (o[0] + dx * np.arange(sh[0]))[:, None, None]; Y = (o[1] + dx * np.arange(sh[1]))[None, :, None]; Z = (o[2] + dx * np.arange(sh[2]))[None, None, :]
    gl = np.exp(-np.sqrt((Y - 10) ** 2 + (X - 22) ** 2 * .5 + (Z - 5) ** 2) / 4.6)
    ys = Y0 + (W - 1 - np.arange(W) + .5) * PX; zs = Z0 + (H - 1 - np.arange(H) + .5) * PX; yi, zi = ((ys - o[1]) / dx).astype(np.float32), ((zs - o[2]) / dx).astype(np.float32); mx, my = np.meshgrid(zi, yi, indexing='xy'); mx, my = mx.T.copy(), my.T.copy()      # 행 = 높이, 열 = 옆
    T = np.ones((H, W), np.float32); C = np.zeros((H, W, 3), np.float32); al = np.zeros((H, W), np.float32); ss = lambda S: cv2.remap(S, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT); yy, zz = np.meshgrid(ys, zs)
    for i in range(sh[0]):
        if A[i].max() < .01: continue
        x = o[0] + dx * i; d = ss(A[i]).clip(0, None); zq = zz - f * .17
        n = 0
        for N, k, w in ((NS[0], 2.6, .6), (NS[1], 1.15, .4)): u = (x / k) % 32; u0 = int(u); s_ = N[u0] * (1 - u + u0) + N[(u0 + 1) % 32] * (u - u0); n = n + w * cv2.remap(s_, ((zq / k) % 32).astype(np.float32), ((yy / k) % 32).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
        d = np.clip(d - np.clip(n - .36, 0, 1) * 1.15, 0, None) * (1.15 + .5 * n); a = 1 - np.exp(-K * 1.9 * dx * d); q = T * a; U, S, G = ss(up[i]), ss(sd[i]), ss(gl[i])
        c = np.float32([15, 13, 16]) + U[..., None] * np.float32([36, 29, 42]) + S[..., None] * np.float32([44, 22, 24]) + G[..., None] * np.float32([430, 150, 30]); C += q[..., None] * c; T *= 1 - a
        if T.max() < .01: break
    al = 1 - T; out = np.dstack([C / np.maximum(al, 1e-3)[..., None], al * 255]).clip(0, 255); e = np.clip(np.minimum(np.arange(W), W - 1 - np.arange(W)) / 40, 0, 1)[None]; out[..., 3] *= e; return out[..., [2, 1, 0, 3]].astype(np.uint8)
for f in map(int, sys.argv[3:]):
    p = '%s/pl_%04d.png' % (O, f)
    if not os.path.exists(p): cv2.imwrite(p, frame(f))
