# 표지: 들것 운반 2인 1조(미니어처 레퍼런스 s-eprops-e-carry) — 오려서 저녁 색을 입히고, 다리를 엇갈려 걷는 8컷 띠를 만든다
import cv2, numpy as np, os, math, sys
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/'); OUT = sys.argv[1] if len(sys.argv) > 1 else M
im = cv2.imread(M + 'iso/s-eprops-e-carry.jpg')[0:290, 60:560]; S = 4; im = cv2.resize(im, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC); H, W = im.shape[:2]; q = S / 3
P = lambda pts: np.array([[int(x * q), int(y * q)] for x, y in pts], np.int32)
def poly(*ps):
    m = np.zeros((H, W), np.uint8); [cv2.fillPoly(m, [P(p)], 255, cv2.LINE_AA) for p in ps]; return m
L_UP = [(330, 70), (375, 84), (404, 140), (400, 160), (376, 162), (374, 196), (350, 216), (352, 262), (362, 330), (360, 420), (372, 505), (392, 530), (392, 575), (350, 575), (330, 520), (300, 480), (196, 470), (190, 415), (198, 300), (212, 240), (240, 208), (284, 182), (276, 150), (264, 144), (266, 110), (290, 80)]
R_UP = [(1180, 96), (1226, 108), (1246, 150), (1240, 180), (1226, 200), (1270, 230), (1300, 280), (1320, 360), (1320, 460), (1200, 480), (1180, 580), (1140, 586), (1132, 540), (1158, 510), (1168, 455), (1144, 440), (1158, 330), (1166, 238), (1142, 220), (1138, 185), (1120, 178), (1120, 140), (1144, 108)]
BED = [(362, 440), (365, 385), (400, 348), (440, 346), (500, 370), (508, 400), (680, 396), (724, 402), (735, 414), (860, 412), (1020, 455), (1050, 450), (1096, 416), (1112, 430), (1118, 516), (1150, 522), (1160, 535), (1146, 580), (840, 586), (390, 576), (352, 520)]
L1 = [(192, 425), (300, 440), (278, 590), (218, 690), (190, 716), (224, 768), (218, 794), (165, 792), (104, 756), (108, 728), (132, 706), (130, 690), (180, 620), (204, 540)]
L2 = [(250, 440), (340, 470), (368, 560), (374, 660), (388, 735), (386, 752), (446, 774), (450, 800), (420, 811), (326, 809), (322, 780), (330, 748), (318, 690), (268, 580)]
R1 = [(1200, 440), (1290, 440), (1262, 520), (1226, 610), (1190, 690), (1176, 750), (1178, 798), (1110, 802), (1062, 784), (1062, 762), (1116, 744), (1124, 700), (1140, 610), (1176, 560)]
R2 = [(1210, 450), (1320, 450), (1316, 510), (1304, 590), (1345, 650), (1374, 706), (1370, 724), (1396, 762), (1386, 786), (1320, 813), (1286, 806), (1284, 786), (1322, 756), (1318, 742), (1270, 690), (1226, 610)]
allm = poly(L_UP, R_UP, BED, L1, L2, R1, R2)
g = np.where(allm > 0, cv2.GC_PR_FGD, cv2.GC_BGD).astype(np.uint8); core = cv2.erode(allm, np.ones((23, 23))); g[core > 0] = cv2.GC_FGD; g[(cv2.dilate(allm, np.ones((9, 9))) > 0) & (allm == 0)] = cv2.GC_PR_BGD
cv2.grabCut(im, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
a = np.where((g == 1) | (g == 3), 255, 0).astype(np.uint8); a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((7, 7))); a = cv2.GaussianBlur(cv2.erode(a, np.ones((5, 5))), (0, 0), 1.6).astype(np.float32) / 255
C = im.astype(np.float32)
ARM = cv2.dilate(poly([(262, 270), (356, 270), (366, 420), (396, 520), (396, 585), (340, 582), (322, 520), (296, 470)], [(1160, 270), (1250, 270), (1256, 380), (1204, 500), (1180, 590), (1125, 590), (1125, 520), (1160, 480)]), np.ones((13, 13))) > 0
NAVY = C[int(500 * q):int(560 * q), int(215 * q):int(260 * q)].reshape(-1, 3).mean(0)
CL = C.copy(); CL[ARM | ((im[..., 2] > im[..., 0].astype(int) + 25))] = NAVY      # 다리 조각에 묻은 팔 · 손 · 윗옷은 바지 색으로
aL = np.maximum(a, (ARM * 1.0).astype(np.float32))
def layer(p, leg=False):
    k = cv2.GaussianBlur(poly(p), (0, 0), 1.2).astype(np.float32) / 255; al = (aL if leg else a) * k; c = CL if leg else C
    return np.dstack([c * al[..., None], al])
def rot(l, piv, deg, lift=0):
    A_ = cv2.getRotationMatrix2D((piv[0] * q, piv[1] * q), deg, 1 - lift); return cv2.warpAffine(l, A_, (W, H), flags=cv2.INTER_LINEAR)
over = lambda b, t: t + b * (1 - t[..., 3:4])
up = layer(L_UP); up = over(layer(BED), up); up = over(up, layer(R_UP))
# (다리, 엉덩이 자리, 원래 각도, 위상, 어두움) — 뒤쪽 다리를 먼저 그린다
LEG = [(layer(L1, True), (246, 455), -17, 0, 1), (layer(L2, True), (300, 460), 14, math.pi, 1), (layer(R2, True), (1262, 455), 17, 0, 1), (layer(R1, True), (1236, 455), -14, math.pi, 1)]
PEL = over(layer([(194, 425), (345, 440), (348, 500), (320, 540), (205, 540)], True), layer([(1176, 440), (1320, 440), (1316, 505), (1290, 540), (1172, 540)], True))      # 움직이지 않는 허리
N = int(os.environ.get('N', 8)); fr = []
sh = np.zeros((H, W, 4), np.float32)
for cx, rx in ((280, 200), (1230, 195)): cv2.ellipse(sh, (int(cx * q), int(792 * q)), (int(rx * q), int(26 * q)), 0, 0, 360, (0, 0, 0, .42), -1)
cv2.ellipse(sh, (int(755 * q), int(800 * q)), (int(400 * q), int(20 * q)), 0, 0, 360, (0, 0, 0, .22), -1); sh = cv2.GaussianBlur(sh, (0, 0), 16)
G = np.array([.92, .74, .76], np.float32)       # 저녁 색(B, G, R)
for n in range(N):
    ph = 2 * math.pi * n / N; o = np.zeros((H, W, 4), np.float32)
    for l, hp, r0, p0, dk in LEG:
        sw = 15.5 * math.cos(ph + p0) * (1 if p0 else -1) * (1 if True else 1)
        tgt = -abs(r0) * math.cos(ph) if r0 < 0 else abs(r0) * math.cos(ph); vel = math.sin(ph) * (1 if r0 < 0 else -1)
        o = over(o, rot(l, hp, tgt - r0, .055 * max(0, vel)))
    o = over(o, PEL); bob = 3.0 * abs(math.sin(ph)) * S / 2
    u = cv2.warpAffine(up, np.float32([[1, 0, 0], [0, 1, -bob]]), (W, H)); o = over(o, u)
    o[..., :3] = np.clip(o[..., :3] * G, 0, 255); fr.append(over(sh, o))
fr = [f[:, ::-1] for f in [fr[0 if N == 8 else N // 4]] + fr]      # [서 있는 컷 + 걷는 8컷], 좌우 뒤집음(왼쪽으로 가며 환자 발이 앞)
k = .34; w, h = int(W * k), int(H * k); st = np.hstack([cv2.resize(f, (w, h), interpolation=cv2.INTER_AREA) for f in fr]); al = st[..., 3:4]; rgb = np.where(al > .003, st[..., :3] / np.maximum(al, .003), 0)
from PIL import Image
Image.fromarray(np.dstack([rgb[..., ::-1], al * 255]).clip(0, 255).astype(np.uint8)).save(OUT + 'firstin-s-carry%d.webp' % N, quality=88, method=6); print(w, h, st.shape)
if N != 8: sys.exit()      # 컷 수만 바꿔 만들 때는 들것 띠만
# 표지: 뛰어 들어오는 구조대원 띠(발밑 그림자를 더한 판)
b = Image.open(M + 'firstin-s-re-d.png').convert('RGBA'); cw, ch = b.width // 5, b.height; o = Image.new('RGBA', (b.width, ch + 12))
from PIL import ImageDraw, ImageFilter
sd = Image.new('RGBA', o.size); d = ImageDraw.Draw(sd); [d.ellipse((cw * i + 34, ch - 20, cw * i + 186, ch + 6), fill=(8, 10, 26, 120)) for i in range(5)]
o = Image.alpha_composite(sd.filter(ImageFilter.GaussianBlur(6)), o); o.alpha_composite(b, (0, 0)); o.save(OUT + 'firstin-s-rerun.webp', quality=90, method=6)
