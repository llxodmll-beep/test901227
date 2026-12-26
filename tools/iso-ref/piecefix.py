"""깨진 조각 다섯을 온전한 원본에서 다시 오린다(2026-12-26 정기 2회차) — 원래 파일은 다른 교안이 쓰므로 그대로 둔다.
  iso/s-drone-e.png        드론: 다리 · 카메라 밑에 남은 회색 받침(원본 iso/obj-d-eq1.jpg)
  iso/s-lz-ed.png          드론 이착륙장(저녁): 조종자 발밑 도로 조각 · 윗부분이 잘린 고깔(원본 iso/obj-d-s-lz.jpg)
  iso/s-tank-ed · s-pump-ed.png  물탱크차 · 펌프차(저녁): 뒤 모서리 구멍 — 온전한 낮 조각(firstin-s-tank · iso/car-pump)에 저녁 색
  iso/s-cmdr-back2-e(.png · d.png)  지휘관 · 무전: 손과 헬멧 사이에 남은 배경(원본 firstin-g-cmd.jpg)
준비(clean.py 와 같음): 원본을 아래 SRC 대로 잘라 <폴더>/<이름>.png → node cutout.mjs → <이름>-o.png
쓰기: python3 tools/iso-ref/piecefix.py <폴더> prep  (자르기) → cutout.mjs drone pilot case cr → python3 tools/iso-ref/piecefix.py <폴더>"""
import sys, os
import numpy as np, cv2
D = sys.argv[1]; MM = "taestep/media/"
SRC = dict(drone=("iso/obj-d-eq1.jpg", (420, 150, 1700, 820), 1), pilot=("iso/obj-d-s-lz.jpg", (1340, 695, 1450, 910), 4), case=("iso/obj-d-s-lz.jpg", (1410, 775, 1530, 890), 4), cr=("firstin-g-cmd.jpg", (1268, 780, 1410, 1080), 4))
if "prep" in sys.argv:
    for n, (f, (x0, y0, x1, y1), k) in SRC.items(): cv2.imwrite(D + "/%s.png" % n, cv2.resize(cv2.imread(MM + f)[y0:y1, x0:x1], None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC))
    raise SystemExit
exec(open("tools/iso-ref/clean.py", encoding="utf-8").read().split("\nF = dict(")[0].split("import numpy as np, cv2", 1)[1])     # load · small · dusk · ground 를 그대로 쓴다
def cutpoly(s, P):
    m = np.zeros(s.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(P)], 255); s = s.copy(); s[..., 3] = (s[..., 3] * (1 - cv2.GaussianBlur(m, (0, 0), 1.) / 255.)).astype(np.uint8); return s
# 드론
cv2.imwrite(R + "s-drone-e.png", small(load("drone"), 460), [cv2.IMWRITE_PNG_COMPRESSION, 9])
# 지휘관 · 무전
s, x, y = load("cr", at=(0, 0)); GAP = [(209, 160), (231, 160), (234, 204), (250, 217), (241, 232), (242, 244), (205, 256), (166, 287), (163, 282), (182, 268), (203, 236), (209, 200)]
save("s-cmdr-back2-e", ground(cutpoly(s, [(a - x, b - y) for a, b in GAP])))
# 이착륙장: 판 · 고깔 · 드론 그림자는 지금 조각을 쓰고, 사람 · 상자 · 잘린 고깔만 원본에서 다시 얹는다
z = cv2.imread(MM + "firstin-s-lz2-d.png", -1); H, W = z.shape[:2]; day = cv2.resize(cv2.imread(MM + "iso/obj-d-s-lz.jpg")[699:930, 973:1520], None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)[:H]
z[:, 700:] = 0; z[290:420, 562:601] = 0; z[322:420, 562:640] = 0                          # 사람 · 상자 · 잘린 고깔과 옆 고깔에 붙은 찌꺼기
c = z.astype(np.float32); c = np.dstack([c[..., :3] * c[..., 3:] / 255, c[..., 3]])
def put(s, x, y): s = pre(s); h, w = s.shape[:2]; c[y:y + h, x:x + w] = over(c[y:y + h, x:x + w], s)
over = lambda d, s: s + d * (1 - s[..., 3:] / 255.)
m = np.zeros(day.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(590, 311), (603, 311), (615, 364), (579, 364)])], 255); cv2.ellipse(m, (597, 365), (25, 11), 0, 0, 360, 255, -1)
put(dusk(np.dstack([day, cv2.GaussianBlur(m, (0, 0), .9)])[300:385, 565:630], 1.2, .25), 565, 300)
lz = lambda n, x0, y0: (lambda t: (small(t[0], round(t[0].shape[0] / 2)), round((t[1] / 4 + x0 - 973) * 2), round((t[2] / 4 + y0 - 699) * 2)))(load(n, at=(0, 0)))
s, x, y = lz("case", 1410, 775); put(dusk(s, 1.2, .25), x, y)
s, x, y = lz("pilot", 1340, 695); s = dusk(s[:, ::-1], 1.2, .25); x = 782                 # 건물 쪽(오른쪽)을 보게 뒤집는다 — 예전 조각과 같은 자리
sh = np.zeros((H, W, 4), np.float32); a = np.zeros((H, W), np.float32); cv2.ellipse(a, (x + 58, y + s.shape[0] - 8), (56, 9), 0, 0, 360, 90, -1); sh[..., 3] = cv2.GaussianBlur(a, (0, 0), 5); c[:] = over(c, sh); put(s, x, y)
cv2.imwrite(R + "s-lz-ed.png", unpre(c), [cv2.IMWRITE_PNG_COMPRESSION, 9])
# 차량: 경광등만 켜진 색 그대로 두고 저녁 색(r3_cars.py 와 같은 규칙)
for f, o in ((MM + "firstin-s-tank.png", "s-tank-ed"), (R + "car-pump.png", "s-pump-ed")):
    s = cv2.imread(f, -1); h = cv2.cvtColor(s[..., :3], cv2.COLOR_BGR2HSV); q = (((h[..., 0] < 4) | (h[..., 0] > 173)) & (h[..., 1] > 120) & (h[..., 2] > 235) & (np.arange(s.shape[0])[:, None] < s.shape[0] * .5)).astype(np.float32)
    w = cv2.GaussianBlur(q, (0, 0), 1.2)[..., None]; d = dusk(s, 1.12, 0).astype(np.float32); d[..., :3] = d[..., :3] * (1 - w) + s[..., :3] * w; cv2.imwrite(R + o + ".png", d.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print(o, s.shape)
