"""움직이는 불꽃(투명 바탕 · 끊김 없이 도는 약 2초) — iso/fig-flame-loop.webp
tools/firstin-deck/cut/flame.py 를 고쳐 그린 판: 위 · 아래 여유를 두어 잘리지 않고, 바닥은 둥글게 스러지며, 불길이 위로 흐른다."""
import numpy as np, cv2, os
from PIL import Image
W, H, N = 460, 420, 32
rng = np.random.default_rng(11)

def tile(sy, sx):                                               # 위아래 · 좌우로 이어지는 잡음(세로로 긴 결)
    f = np.fft.fft2(rng.standard_normal((H, W)))
    ky = np.fft.fftfreq(H)[:, None]; kx = np.fft.fftfreq(W)[None, :]
    n = np.real(np.fft.ifft2(f * np.exp(-(ky * sy) ** 2 - (kx * sx) ** 2)))
    return ((n - n.mean()) / n.std()).astype(np.float32)

n1, n2, n3, nw = tile(110, 62), tile(58, 30), tile(26, 14), tile(120, 120)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
u = (xx - W / 2) / (W / 2 * .90)
floor = .085 + .10 * np.abs(u) ** 2.4                           # 바닥: 가운데가 낮고 양 끝이 살짝 들린 곡선
v = ((1 - yy / H) - floor) / (.95 - floor)                      # 0 = 바닥, 1 = 불꽃 끝(판 위쪽에 여유)
vc = np.clip(v, 0, 1)
frames = []
for i in range(N):
    t = i / N
    up = lambda n, k, ph=0: np.roll(n, -int(round((t * k + ph) * H)), axis=0)     # 위로 k 바퀴 → 이어 돈다
    wob = up(nw, 1) * 16 * vc                                   # 위로 갈수록 좌우로 흔들림
    nz = .62 * up(n1, 1) + .42 * up(n2, 1, .3) + .20 * up(n3, 2)
    nz = cv2.remap(nz, (xx + wob) % (W - 1), yy, cv2.INTER_LINEAR)
    width = 1 - .74 * vc ** .95
    side = np.clip(1 - (np.abs(u + .07 * np.sin(6.283 * (t - vc * .9)) * vc) / width) ** 2.4, 0, 1)
    body = side * (1 - vc ** 1.15)
    heat = body * 1.12 + nz * .33 * (.25 + vc) * np.clip(body * 3.2, 0, 1) - .06 - .16 * vc
    heat *= np.clip((1 - v) / .16, 0, 1)                        # 꼭대기에서 스러짐
    rag = np.clip(.011 * up(n2, 1, .6) + .007 * up(n3, 2, .1), -.03, .03)             # 바닥 끝도 불규칙하게 일렁인다
    foot = np.clip((v + rag * np.clip(1 - v * 5, 0, 1)) / .12, 0, 1); foot = foot * foot * (3 - 2 * foot)            # 바닥에서 스러짐
    heat = cv2.GaussianBlur(np.clip(heat, 0, 1) * (.12 + .88 * foot), (0, 0), 1.5)
    stops = [0, .22, .46, .72, .95]; cols = np.array([[170, 30, 0], [232, 72, 6], [255, 138, 20], [255, 203, 64], [255, 243, 190]], np.float32)
    rgb = np.stack([np.interp(heat, stops, cols[:, c]) for c in range(3)], -1)
    al = np.clip((heat - .07) / .20, 0, 1) * np.clip(foot * 1.6, 0, 1) * .97
    al[al < .03] = 0
    frames.append(Image.fromarray(np.dstack([rgb, al * 255]).astype(np.uint8), 'RGBA'))
bb = np.max([np.asarray(f)[:, :, 3] for f in frames], 0) > 8; ys, xs = np.where(bb)      # 여유 10픽셀만 남기고 자른다
box = (max(xs.min() - 10, 0), max(ys.min() - 10, 0), min(xs.max() + 11, W), min(ys.max() + 11, H)); frames = [f.crop(box) for f in frames]; W, H = frames[0].size
P = 'taestep/media/iso/fig-flame-loop.webp'
frames[0].save(P, save_all=True, append_images=frames[1:], duration=62, loop=0, quality=84, method=4)
A = [np.asarray(f)[:, :, 3] for f in frames]
print(os.path.getsize(P) // 1024, 'KB · 가장자리 최대 위', max(a[0].max() for a in A), '아래', max(a[-1].max() for a in A), '왼', max(a[:, 0].max() for a in A), '오른', max(a[:, -1].max() for a in A))
if os.environ.get('SHEET'):
    sh = Image.new('RGB', (W * 4, H * 2), 'white')
    for j in range(8):
        q = Image.new('RGBA', (W, H), ((255, 255, 255) if j < 4 else (25, 32, 48)) + (255,)); q.alpha_composite(frames[(j % 4) * (1 if j < 4 else 8)]); sh.paste(q.convert('RGB'), ((j % 4) * W, (j // 4) * H))
    sh.save(os.environ['SHEET'], quality=88)
