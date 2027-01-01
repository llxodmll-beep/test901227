"""xc 연기 계산에서 옆 공장 몫을 빼고, 위로 갈수록 벌어지며 바람에 눕는 기둥 모양만 남긴다. <들어올 폴더> <나갈 폴더> 처음 끝 간격"""
import bpy, numpy as np, sys, os
bpy.utils.expose_bundled_modules(); import openvdb as vdb
from scipy.ndimage import zoom
I, O, a, b, st = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6]); os.makedirs(O, exist_ok=True); r = np.random.RandomState(4); N0 = [r.rand(7, 7, 9), r.rand(14, 14, 18)]
for f in range(a, b + 1, st):
    q = '%s/f_%04d.vdb' % (O, f)
    if os.path.exists(q): continue
    G = []
    for n in ('density', 'flame', 'temperature'):
        g = vdb.read('%s/f_%04d.vdb' % (I, f), n); b0, b1 = g.evalActiveVoxelBoundingBox()
        if n == 'density': B0, sh = b0, [b1[i] - b0[i] + 1 for i in range(3)]; dx = g.transform.voxelSize()[0]; o = g.transform.indexToWorld(B0); X, Y, Z = [o[i] + dx * np.arange(sh[i]) for i in range(3)]; X, Y, Z = np.meshgrid(X, Y, Z, indexing='ij', sparse=True)
        A = np.zeros(sh, np.float32); g.copyToArray(A, ijk=B0)
        if n == 'density':
            gx = lambda P, k: np.stack([((X + 40) * k) % 1 * 0], 0)
            def smp(N, k, dr):      # 부드러운 덩이 무늬(위로 흘러간다)
                from scipy.ndimage import map_coordinates as mc; c = np.broadcast_arrays(X / k, Y / k, (Z - dr) / k); return mc(N, [v.astype(np.float32) for v in c], order=1, mode='grid-wrap')
            ns = smp(N0[0], 11.0, f * .16) * .65 + smp(N0[1], 5.0, f * .16) * .35; h = np.clip(Z - 7, 0, None); cy = 11 + .10 * h; R = 7.2 + .17 * h + .0009 * h * h + (ns - .5) * 13 * np.clip(h / 14, .25, 1); D = np.sqrt((Y - cy) ** 2 + ((X - 28 - .25 * h) * .55) ** 2); m = np.clip((R + 1.2 - D) / 3.4, 0, 1); m = m * m * (3 - 2 * m); m *= np.clip((66 + (ns - .5) * 30 - Z) / 20, 0, 1)
        h_ = vdb.FloatGrid(); h_.copyFromArray((A * m).astype(np.float32), ijk=B0, tolerance=.002); h_.transform = g.transform; h_.name = n; h_.gridClass = g.gridClass; G.append(h_)
    vdb.write(q, grids=G)
print('끝')
