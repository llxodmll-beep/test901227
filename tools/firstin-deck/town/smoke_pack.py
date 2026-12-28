"""끌어 돌려 보기의 살아 있는 연기 · 불(2026-12-28 사용자 요청 「드래그 멈춰도 화염 · 연기가 움직이게」).
puff.py 의 연기 덩어리 14장과 덩어리마다의 흔들림 수를 발표 화면(ts/orbit-smoke.js)이 쓰는 그림 한 장 + 자료로 내보낸다. 불길은 창에 비치는 24장.
    python3 smoke_pack.py  → taestep/media/firstin-smoke-a.webp · firstin-smoke-a.json · firstin-smokefire-a.webp"""
import os, json, base64, numpy as np, puff
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/'); sp = puff.sprites(); n = 112; o = np.zeros((n * 2, n * len(sp), 4), np.float32)
for i, s in enumerate(sp):
    a = np.clip(s[..., :1], 0, 1); c = (s[..., 0:1] * np.float32((19, 18, 21)) + s[..., 1:2] * np.float32((76, 74, 84))) / np.maximum(s[..., 0:1], 1e-3); w = s[..., 2:3] * np.float32((150, 62, 16))
    o[:n, i * n:(i + 1) * n] = np.dstack([c, a * 255]); k = w.max(-1, keepdims=True); o[n:, i * n:(i + 1) * n] = np.dstack([w * 255 / np.maximum(k, 1), k])
Image.fromarray(np.clip(o, 0, 255).astype(np.uint8), 'RGBA').save(M + 'firstin-smoke-a.webp', quality=88, method=6, exact=True)
N = 480; J = np.array([np.random.RandomState((i * 7919 + 13) % 99991).uniform(-1, 1, 8) for i in range(N)]); E = np.array([np.random.RandomState((i * 6007 + 5) % 99991).uniform(-1, 1, 8) for i in range(N)]); b = lambda a: base64.b64encode(np.round(a * 127).astype(np.int8).tobytes()).decode()
json.dump(dict(n=N, j=b(J), e=b(E)), open(M + 'firstin-smoke-a.json', 'w'), separators=(',', ':'))
f = Image.open(M + 'firstin-s-winfire2-l-k.webp'); L = []
for i in range(f.n_frames): f.seek(i); L.append(f.convert('RGBA'))
bb = np.max([np.asarray(q)[..., 3] for q in L[::5]], 0) > 60; y, x = np.where(bb); B = (int(x.min()), int(y.min()), int(x.max()) + 1, int(y.max()) + 1); K = 24; w, h = 160, 118; z = Image.new('RGBA', (w * 6, h * 4))
for k in range(K): z.paste(L[k * len(L) // K].crop(B).resize((w, h), Image.LANCZOS), (k % 6 * w, k // 6 * h))
z.save(M + 'firstin-smokefire-a.webp', quality=86, method=6); print([(q, os.path.getsize(M + q) // 1024) for q in ('firstin-smoke-a.webp', 'firstin-smoke-a.json', 'firstin-smokefire-a.webp')])
