"""48쪽에서 마주 보게 바뀐 인수인계(r65_meet · r80_senior)를 옛 뒷모습이 남아 있던 5 · 45 · 49 · 53쪽에도 맞춘다(5회차, 2026-12-28).
  node tools/firstin-deck/cut/r58_exscene.mjs <폴더> sc-handover:2  →  python3 tools/firstin-deck/cut/r66_meetall.py <폴더>
원본은 그대로, 새 이름: g-meet-a(48쪽 전체 장면 · 53쪽) · g-meet-ag-a(5쪽) · g-meet-th-a(53쪽 끝) · g-ex-handover(49쪽 왼쪽) · s-dx-pair-sb(49쪽 작은 그림) · g-handover2-n-i-c13t-v(45쪽 표지)"""
import sys, cv2, numpy as np
from PIL import Image
M = 'taestep/media/firstin-'; a = cv2.imread(sys.argv[1] + '/sc-handover-2.png'); q = a.shape[1] / 1920
def cut(x, y, w, h, W, n, k=86):
    c = a[round(y * q):round((y + h) * q), round(x * q):round((x + w) * q)]; W2 = (W, round(W * h / w)); c = cv2.resize(c, W2, interpolation=cv2.INTER_AREA if c.shape[1] > W else cv2.INTER_CUBIC)
    Image.fromarray(c[..., ::-1]).save(M + n + '.webp', quality=k, method=6)
cut(0, 0, 1920, 1080, 2560, 'g-meet-b', 82)
cut(560, 560, 480, 438, 822, 'g-meet-ag-b'); cut(520, 600, 580, 328, 1000, 'g-meet-th-b')
cut(610, 560, 480, 518, 1600, 'g-ex-handover-b'); cut(620, 705, 215, 215, 360, 's-dx-pair-sc', 88)
# 45쪽 표지: 넓은 판에서 옛 두 사람을 길바닥으로 메우고 새 두 사람을 같은 자리에
p = cv2.imread(M + 'g-handover2-n-i-c13t-u.jpg'); m = np.zeros(p.shape[:2], np.uint8)
P = lambda *v: cv2.fillPoly(m, [np.int32([(1400 + x / 4, 760 + y / 4) for x, y in v])], 255)
P((190, 270), (290, 150), (440, 145), (530, 160), (590, 110), (650, 150), (640, 205), (560, 210), (460, 340), (480, 800), (500, 870), (320, 880), (200, 830), (50, 780), (60, 660), (220, 660)); P((640, 590), (640, 480), (700, 330), (710, 230), (745, 190), (800, 185), (850, 210), (910, 380), (920, 830), (780, 870), (620, 870), (430, 790), (440, 650), (640, 700))
r = cv2.inpaint(p, m, 5, cv2.INPAINT_TELEA); g = np.random.default_rng(3).normal(0, 3.2, p.shape[:2]); g = cv2.GaussianBlur(g, (0, 0), .7) * 1.6; f = cv2.GaussianBlur(m, (0, 0), 1.5)[..., None] / 255.
r = (r + g[..., None] * f).clip(0, 255).astype(np.uint8); z = Image.fromarray(r[..., ::-1]).convert('RGBA')
for n, W, H, fx, fy in (('s-meet-r-c', 85.2, 178, 1596, 964), ('s-meet-l-a', 116.3, 178, 1478, 966)):      # 발 자리(가로 가운데, 아래)
    i = Image.open(M + n + '.webp').convert('RGBA').resize((round(W), H), Image.LANCZOS); z.alpha_composite(i, (round(fx - W / 2), fy - H + 4))
z = z.convert('RGB'); z.save(M + 'g-handover2-n-i-c13t-w.webp', quality=84, method=6); z.crop((1300, 640, 1800, 1010)).resize((1000, 740)).save(sys.argv[1] + '/v45.jpg')
