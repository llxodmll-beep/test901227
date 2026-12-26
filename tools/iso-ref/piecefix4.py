"""다른 교안이 쓰는 깨진 조각 셋(2026-12-26 사용자 요청 「세 교안 조각도 모두 고쳐서 올려줘」) — 원래 파일은 그대로 두고 새 이름으로.
  firstin-s-lz5-d.png        실기평가표 39장 이착륙장: 조종자 발밑 도로 조각 · 고깔 옆 찌꺼기(온전한 iso/s-lz-ed.png 를 lz4-d 와 같은 자리 · 크기로)
  firstin-s-monl-b · monl3-b.webp  실기평가표 41 · 44 · 46장 드론 영상 화면: 가운데 다리의 빈 속(원본 iso/obj-d-s-monitor.jpg)
  iso/mci-tags-cut-b.png     다수사상자 미니어처 판 9장 분류표: 둘레 얼룩(원본 iso/obj-e-tags.jpg 에서 다시 오림)
쓰기: python3 tools/iso-ref/piecefix4.py"""
import numpy as np, cv2
from PIL import Image, ImageSequence
MM = "taestep/media/"; R = MM + "iso/"
# 이착륙장(cut/r18_lz.py 와 같은 자리)
a = Image.open(R + "s-lz-ed.png").convert("RGBA"); K = .53; pad = a.copy(); pad.paste((0, 0, 0, 0), (700, 0, a.width, a.height)); op = a.copy(); op.paste((0, 0, 0, 0), (0, 0, 700, a.height))
q = pad.convert("RGBa").resize((round(a.width * K), round(a.height * K)), Image.LANCZOS).convert("RGBA"); L = Image.new("RGBA", a.size); L.paste(q, (round(605 - 320 * K), round(160 - 297 * K))); L.alpha_composite(op); L.save(MM + "firstin-s-lz5-d.png", optimize=True)
# 삼각대: piecefix3.py 의 다리(leg · cut)를 그대로 쓴다
src = open("tools/iso-ref/piecefix3.py", encoding="utf-8").read().split("# 드론 영상 화면의 다리")[1].split("im = Image.open")[0]; exec(src.split("\n", 1)[1]); cut = round((444 / 4 - 9) * 2)
for n in ("monl", "monl3"):
    im = Image.open(MM + "firstin-s-%s.webp" % n); F_ = []; du = []
    for f in ImageSequence.Iterator(im):
        z = f.convert("RGBA").copy(); z.paste((0, 0, 0, 0), (0, cut, z.width, z.height)); t = Image.new("RGBA", z.size); t.paste(leg, (0, 0)); F_.append(Image.alpha_composite(t, z)); du.append(f.info.get("duration", 67))
    F_[0].save(MM + "firstin-s-%s-b.webp" % n, save_all=True, append_images=F_[1:], duration=du, loop=0, quality=66, method=4); print(n, len(F_), set(du))
# 분류표: 몸통 + 고리 구멍 + 끈
b = cv2.imread(R + "obj-e-tags.jpg"); h = cv2.cvtColor(b, cv2.COLOR_BGR2HSV); H, W = b.shape[:2]; m = np.zeros((H, W), np.uint8)
T = [[(576, 371), (697, 371), (737, 410), (734, 480), (710, 640), (700, 652), (500, 651), (490, 640), (491, 625), (540, 420), (545, 402)],
     [(800, 371), (918, 371), (955, 408), (956, 430), (947, 643), (938, 654), (742, 654), (732, 643), (733, 625), (761, 418), (766, 404)],
     [(1014, 371), (1133, 371), (1174, 405), (1177, 430), (1188, 643), (1180, 655), (984, 655), (972, 645), (972, 625), (979, 420), (982, 405)],
     [(1252, 371), (1345, 371), (1395, 404), (1400, 425), (1431, 640), (1424, 656), (1226, 656), (1215, 645), (1214, 630), (1201, 428), (1205, 412)]]
X = [(620, 800), (840, 1020), (1055, 1220), (1275, 1420)]
for i in range(3):
    x0, x1 = X[i]; p = np.zeros((H, W), np.uint8); cv2.fillPoly(p, [np.int32(T[i])], 1); d = cv2.dilate(p, np.ones((9, 9))); c = (h[..., 1] > 130).astype(np.uint8)
    r = np.zeros_like(p); r[250:402, x0:x1] = c[250:402, x0:x1]; n_, lab, st, _ = cv2.connectedComponentsWithStats(r); r = np.isin(lab, [k for k in range(1, n_) if st[k, 4] > 150]).astype(np.uint8); r = cv2.morphologyEx(r, cv2.MORPH_CLOSE, np.ones((5, 5)))
    body = cv2.morphologyEx(cv2.morphologyEx(c & d, cv2.MORPH_CLOSE, np.ones((9, 9))), cv2.MORPH_OPEN, np.ones((9, 9))); q = np.zeros_like(p); cs = cv2.findContours(body, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]; cv2.drawContours(q, [max(cs, key=cv2.contourArea)], -1, 1, -1)
    ring = np.zeros_like(p); cv2.ellipse(ring, ((643, 397), (861, 394), (1078, 396))[i], (27, 15), 0, 0, 360, 1, -1)
    o = np.maximum(np.maximum(q, r), ring); n_, lab, st, _ = cv2.connectedComponentsWithStats(o); m = np.maximum(m, (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8) * 255)
# 검은 표는 받침과 색이 가까워 원본을 7배로 키워 눈으로 짚은 테두리로 오린다(끈 바깥 · 끈 안쪽 구멍 · 몸통)
LOOP = [(1276, 372), (1276, 354), (1279, 346), (1284, 340), (1286, 330), (1287, 318), (1290, 306), (1296, 295), (1304, 284), (1313, 275), (1325, 267), (1340, 261), (1355, 258), (1368, 258), (1382, 260), (1395, 265), (1405, 273), (1410, 281), (1411, 288), (1409, 297), (1404, 305), (1395, 311), (1380, 319), (1365, 325), (1350, 331), (1335, 336), (1322, 342), (1313, 347), (1314, 356), (1313, 372)]
HOLE = [(1299, 339), (1299, 322), (1302, 311), (1307, 301), (1314, 293), (1325, 284), (1340, 276), (1355, 272), (1368, 271), (1380, 273), (1390, 277), (1397, 283), (1399, 289), (1397, 295), (1390, 301), (1380, 306), (1368, 310), (1355, 315), (1340, 319), (1325, 325), (1313, 330), (1306, 335), (1302, 339)]
BODY = [(1258, 371), (1329, 371), (1338, 376), (1393, 411), (1396, 418), (1399, 440), (1404, 470), (1410, 505), (1416, 540), (1422, 575), (1427, 603), (1431, 625), (1431, 638), (1428, 650), (1420, 657), (1410, 659), (1235, 659), (1225, 656), (1218, 649), (1215, 640), (1212, 605), (1208, 550), (1203, 480), (1201, 435), (1202, 418), (1207, 411), (1250, 376)]
k = np.zeros((H, W), np.uint8); cv2.fillPoly(k, [np.int32(LOOP)], 255, cv2.LINE_AA); cv2.fillPoly(k, [np.int32(HOLE)], 0, cv2.LINE_AA); cv2.fillPoly(k, [np.int32(BODY)], 255, cv2.LINE_AA); m = np.maximum(m, k)
al = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3))), (0, 0), .9); x0, y0, x1, y1 = 450, 251, 1491, 717
o = np.dstack([b, al])[y0:y1, x0:x1].astype(np.float32); o[..., :3] *= o[..., 3:] / 255; o = cv2.resize(o, (960, 430), interpolation=cv2.INTER_AREA); o[..., :3] /= np.maximum(o[..., 3:], 1) / 255; cv2.imwrite(R + "mci-tags-cut-b.png", o.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 9])
