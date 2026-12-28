"""48쪽 상급지휘관(지휘팀장) → iso/fig-senior-listen.webp(투명 원본) · firstin-s-meet-r-b.webp(밤 색 + 발밑 그림자, 사람 키 600px).
2026-12-28 사용자 지적 「상급지휘관 헬멧 · 디테일이 이상하다」: 뒷모습 · 흐린 그림 → 선착대장과 마주 보고 듣는 앞모습을 Codex 로 새로 그림.
쓰기: python3 r80_senior.py <자홍 바탕 원본.png>  /  python3 r80_senior.py clear [미리보기] = 투명 보안면을 뺀 판(-b → meet-r-c)
2026-12-28 사용자 지적 「지휘팀장 얼굴 · 헬멧이 불완전해 보인다」: 이 인물만 보안면이 있어 작은 화면에서 얼굴 앞의 뿌연 네모로 보였다 → 보안면을 지우고 마크는 공식 도안으로."""
import os, sys, cv2, numpy as np
from PIL import Image
M = os.path.dirname(os.path.abspath(__file__)) + '/../../../taestep/media/'
CLEAR = sys.argv[1] == 'clear'; OUT = 'firstin-s-meet-r-%s.webp' % ('c' if CLEAR else 'b')
if CLEAR:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import r74_emblem as EM
    v = np.array(Image.open(M + 'iso/fig-senior-listen.webp').convert('RGBA')); K = 4
    def mask(draw): m = np.zeros((v.shape[0] * K, v.shape[1] * K), np.uint8); draw(m); return cv2.resize(m, (v.shape[1], v.shape[0]), interpolation=cv2.INTER_AREA)
    pt = lambda L: np.int32([[(x + .5) * K, (y + .5) * K] for x, y in L])
    ln = mask(lambda m: [cv2.polylines(m, [pt(L)], False, 255, int(w * K), cv2.LINE_AA) for L, w in (([(174, 123.5), (190, 122.3), (206, 122.8), (230, 125), (260, 128.6), (290, 131.6), (314, 134.2), (316, 137), (315, 145), (313, 157), (311, 166), (309, 178)], 3.4), ([(198, 209), (206, 209), (222, 209.8), (235, 211.4), (258, 212.5), (275, 212), (290, 209.2), (304, 203.6), (314, 198), (320, 192), (327, 184)], 3.4), ([(206.5, 209), (207.5, 213)], 2.6))])
    v[..., :3] = cv2.inpaint(v[..., :3].copy(), (ln > 40).astype(np.uint8), 4, cv2.INPAINT_TELEA)
    er = mask(lambda m: cv2.fillPoly(m, [pt([(160, 122.4), (187, 122.6), (190, 126.2), (198, 130), (198, 138.4), (200.4, 143.8), (201.8, 152), (203, 157.5), (200, 165.6), (198.2, 173), (198.4, 184.7), (199.2, 198.4), (200.2, 209.3), (200.6, 216), (160, 216)])], 255, cv2.LINE_AA)); v[..., 3] = (v[..., 3] * (1 - er / 255.)).astype(np.uint8)
    a = EM.put(Image.fromarray(v, 'RGBA'), 241, 79, 70, -20, 4); a.save(M + 'iso/fig-senior-listen-b.webp', quality=95)
else:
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
im = Image.fromarray(o.clip(0, 255).astype(np.uint8), 'RGBA'); im.save(M + OUT, quality=93); print(im.size)
