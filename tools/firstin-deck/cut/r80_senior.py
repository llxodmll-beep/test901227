"""48쪽 상급지휘관(지휘팀장) → iso/fig-senior-listen.webp(투명 원본) · firstin-s-meet-r-b.webp(밤 색 + 발밑 그림자, 사람 키 600px).
2026-12-28 사용자 지적 「상급지휘관 헬멧 · 디테일이 이상하다」: 뒷모습 · 흐린 그림 → 선착대장과 마주 보고 듣는 앞모습을 Codex 로 새로 그림.
쓰기: python3 r80_senior.py <자홍 바탕 원본.png>"""
import os, sys, cv2, numpy as np
from PIL import Image
M = os.path.dirname(os.path.abspath(__file__)) + '/../../../taestep/media/'
c = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
bg = np.median(np.r_[c[:20].reshape(-1, 3), c[-20:].reshape(-1, 3)], 0)
ex = np.minimum(c[..., 0], c[..., 2]) - c[..., 1]; al = 1 - np.clip(ex / (min(bg[0], bg[2]) - bg[1]), 0, 1); al = np.clip((al - .06) / .88, 0, 1)
n, lb, st, _ = cv2.connectedComponentsWithStats((al > .1).astype(np.uint8)); al *= lb == 1 + np.argmax(st[1:, 4])
f = (c - bg * (1 - al[..., None])) / np.maximum(al[..., None], .05); f = f.clip(0, 255); lim = np.maximum(f[..., 1], 0) + 14      # 자홍 물 빼기: 빨강 · 파랑이 함께 초록보다 높은 만큼
sp = np.maximum(np.minimum(f[..., 0], f[..., 2]) - lim, 0); f[..., 0] -= sp; f[..., 2] -= sp
a = Image.fromarray(np.dstack([f, al * 255]).clip(0, 255).astype(np.uint8), 'RGBA'); a = a.crop(a.getchannel('A').point(lambda v: 255 * (v > 8)).getbbox())
a.save(M + 'iso/fig-senior-listen.webp', quality=95)
a = a.resize((round(a.width * 600 / a.height), 600), Image.LANCZOS); W, H = a.width + 80, 650
q = np.zeros((H, W), np.float32); cv2.ellipse(q, (int(40 + a.width * .5), 600), (120, 28), 0, 0, 360, .62, -1); q = cv2.GaussianBlur(q, (0, 0), 14)
q *= np.minimum(np.minimum(np.arange(W), np.arange(W)[::-1]) / 24, 1); q *= np.minimum(np.arange(H)[::-1] / 16, 1)[:, None]      # 그림자가 네모로 잘려 보이지 않게
o = np.zeros((H, W, 4), np.float32); p = np.array(a).astype(np.float32); al = p[..., 3:] / 255; k = p[..., :3] * np.float32([.90, .85, .97])
s = o[14:614, 40:40 + a.width]; o[..., 3] = q; pre = np.float32([10, 10, 28]) * q[..., None]; pre[14:614, 40:40 + a.width] = pre[14:614, 40:40 + a.width] * (1 - al) + k * al; s[..., 3:] = s[..., 3:] * (1 - al) + al
o[..., :3] = pre / np.maximum(o[..., 3:], 1e-3); o[..., 3] *= 255
im = Image.fromarray(o.clip(0, 255).astype(np.uint8), 'RGBA'); im.save(M + 'firstin-s-meet-r-b.webp', quality=93); print(im.size)
