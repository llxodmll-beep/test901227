"""25 · 27 · 29쪽 그림(2026-12-31 사용자 요청 「같은 방식으로」): 새로 그린 세로 그림(x3/<이름>/out.png)을 가로판(…-l) · 세로판(…-p)으로 자르고, 29쪽의 위에서 본 구역 그림 · 옆모습 거리 그림을 만든다.  python uv_ex.py"""
import os, sys, json, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import orb21_post as P
S = P.SP; O = S + 'med/command-s-n'; F = P.F32
Y0 = dict(a1=200, a2=60, a3=110, p2=60, p3=120, p5=130, r1=70, r2=180, r3=250, r4=290, r5=90, z1=60, s1=30, s2=170, s3=40)      # 가로판의 위쪽 자리(원본 1024 × 1536)
PX = dict(a2=430, s2=520, s3=540, a3=512)
for k, y in Y0.items():
    a = Image.open(S + 'x3/%s/out.png' % k).convert('RGB'); s = a.width / 1024
    a.crop((0, int(y * s), a.width, int((y + 848) * s))).resize((896, 742), Image.LANCZOS).save(O + k + 'l-a.webp', quality=88)
    h = 1290; w = h * 372 / 640; x = min(1024 - w, max(0, PX.get(k, 512) - w / 2)); a.crop((int(x * s), 0, int((x + w) * s), int(h * s))).resize((744, 1280), Image.LANCZOS).save(O + k + 'p-a.webp', quality=88)
for k in ('z1', 'r2', 'p2'): a = Image.open(S + 'x3/%s/out.png' % k).convert('RGB'); h = a.height; w = h * 640 / 1080; x = (a.width - w) / 2; q = a.crop((int(x), 0, int(x + w), h)).resize((900, 1519), Image.LANCZOS); n = 300; c = Image.new('RGB', (900, 1519)); c.paste(q.crop((0, 0, 900, n)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(26)), (0, 0)); c.paste(q, (0, n)); c.save(O + k + 't-a.webp', quality=88)
a = Image.open(S + 'usr/fr/1200.jpg').convert('RGB') if 0 else Image.open(S + 'med/command-s-uvtd-a.webp').convert('RGB'); a.crop((0, int(a.height * .10), a.width, int(a.height * .10 + a.width * .828))).resize((896, 742), Image.LANCZOS).save(O + 'p4l-a.webp', quality=88)
if os.path.exists(S + 'x3/r6/out.png'): a = Image.open(S + 'x3/r6/out.png').convert('RGB'); w = a.height * 1.12; x = max(0, (a.width - w) * .55); a.crop((int(x), 0, int(x + w), int(w * .828))).resize((896, 742), Image.LANCZOS).save(O + 'r5l-a.webp', quality=88)
def shot(n, gain): q = np.load(P.D + n + '/orb_0000.npz'); j = json.load(open(P.D + n + '/orb_0000.json')); return np.clip(P.tone(np.nan_to_num(q['c'].astype(F)) * gain), 0, 255), np.array(j['loc']), np.array(j['rot']), j['lens']
def pj(p, l, r, f, W, H): v = (np.array(p, float) - l) @ r; k = f / 36 * W; return round(float(W / 2 + v[0] / -v[2] * k), 1), round(float(H / 2 - v[1] / -v[2] * k), 1)
a, l, r, f = shot('zw', 1.45); Image.fromarray(a.astype(np.uint8)).save(O + 'zone-a.webp', quality=88)
print('zone', {n: pj(p, l, r, f, 1920, 1080) for n, p in dict(d0=(-29, 20.5, 0), d1=(29, -20.8, 0), s0=(-50, 31, 0), s1=(50, -35, 0), cp=(27, -27, 0), out=(-60, -27, 0), mid=(0, 0, 9)).items()})
a, l, r, f = shot('zs', .62); h, w = a.shape[:2]; a *= F(np.linspace(.62, 1, h))[:, None, None] ** 1.2; I = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); I.save(O + 'side-a.webp', quality=88)
Q = {n: pj(p, l, r, f, w, h) for n, p in dict(g=(20, -12, 0), top=(20, -12, 10.4), ridge=(20, 0, 10.4), h1=(20, -22.4, 0), h15=(20, -27.6, 0), far=(20, 12, 0)).items()}; print('side', w, h, Q)
for n, e, c in (('fall', 'h1', (240, 134, 58)), ('coll', 'h15', (226, 62, 40))):      # 한 장으로 모일 때의 작은 그림: 선만
    q = I.copy().convert('RGBA'); L = Image.new('RGBA', q.size); d = ImageDraw.Draw(L); (x0, y0), (x1, _) = Q['g'], Q[e]; yt = Q['top'][1]; d.rectangle((x1, yt, x0, y0), fill=c + (70,)); d.line((x0, y0, x0, yt), fill=(255, 255, 255, 255), width=8); d.line((x0, yt, Q['ridge'][0], yt), fill=(255, 255, 255, 170), width=3); d.line((x1, y0 + 4, x0, y0 + 4), fill=c + (255,), width=14)
    for x, s in ((x1, 1), (x0, -1)): d.polygon([(x, y0 + 4), (x + s * 34, y0 - 16), (x + s * 34, y0 + 24)], fill=c + (255,))
    q = Image.alpha_composite(q, L).convert('RGB'); cy = y0 - 30; q.crop((int(x1 - 160), int(cy - 180), int(x1 - 160) + 1060, int(cy + 180))).save(O + n + 'l-a.webp', quality=88)
