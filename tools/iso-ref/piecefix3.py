"""깨진 조각 넷을 온전한 판으로(2026-12-26 정기 3회차) — 원래 파일은 다른 교안이 쓰므로 그대로 둔다.
  iso/s-amb3d-e.png    흰 구급차(왼쪽 앞): 앞바퀴 휠의 구멍 — 같은 차를 뒤집은 tongje-ic-06.png 의 온전한 바퀴로 메움
  iso/s-ic06-e.png     흰 구급차(오른쪽 앞): 지붕 · 보닛의 구멍과 바닥 찌꺼기 — 메운 판을 뒤집은 것
  iso/s-sup2-e.webp    급수 호스 ①: 「실기평가표 해설」 33장에서 나무 뒤로 지나가게 지운 자리를 지우지 않은 판(r3_supply.py 와 같은 길)
  iso/s-monl-e.webp    드론 영상 화면: 가운데 다리의 빈 속 — 원본 iso/obj-d-s-monitor.jpg 의 다리를 그대로
  iso/s-aid-1.png · s-carry-1.png  부축 · 들것 걷기 띠(firstin-s-aid12 · carry8)에서 한 컷
쓰기: python3 tools/iso-ref/piecefix3.py"""
import numpy as np, cv2
from PIL import Image, ImageSequence
MM = "taestep/media/"; R = MM + "iso/"
def bb(a, t=8): ys, xs = np.where(a[..., 3] > t); return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
# 구급차 두 방향
a = cv2.imread(MM + "mci-amb3d.png", -1).astype(np.float32); b = cv2.flip(cv2.imread(MM + "tongje-ic-06.png", -1), 1)
g = lambda s: cv2.cvtColor((s[..., :3] * (s[..., 3:] / 255.) + 255 * (1 - s[..., 3:] / 255.)).astype(np.uint8), cv2.COLOR_BGR2GRAY)
W = np.eye(2, 3, dtype=np.float32); x0, y0, x1, y1 = bb(a); u0, v0, u1, v1 = bb(b)
k = (u1 - u0) / (x1 - x0); W = np.float32([[k, 0, u0 - k * x0], [0, k, v0 - k * y0]])
cc, W = cv2.findTransformECC(g(a), g(b), W, cv2.MOTION_AFFINE, (3, 400, 1e-7), None, 5); print("맞춤", round(cc, 4))
w = cv2.warpAffine(b, W, (a.shape[1], a.shape[0]), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP).astype(np.float32)
al = a[..., 3]; hole = (al < 250).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(hole, connectivity=4); m = np.zeros_like(al)
for i in range(1, n):                                                         # 바깥과 이어지지 않은 빈 곳 = 구멍
    x, y, ww, hh, ar = st[i]
    if x > 0 and y > 0 and x + ww < a.shape[1] and y + hh < a.shape[0] and ar > 12: m[lab == i] = 255; print("구멍", st[i])
m = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3))), (0, 0), .8)[..., None] / 255.
o = a.copy(); wa = w[..., 3:] / 255.; fill = w[..., :3] * wa + np.float32([205, 205, 205]) * (1 - wa); o[..., :3] = a[..., :3] * (1 - m) + fill * m; o[..., 3:] = np.maximum(a[..., 3:], 255 * m)
o = o.clip(0, 255).astype(np.uint8); cv2.imwrite(R + "s-amb3d-e.png", o, [cv2.IMWRITE_PNG_COMPRESSION, 9]); cv2.imwrite(R + "s-ic06-e.png", o[:, ::-1], [cv2.IMWRITE_PNG_COMPRESSION, 9])
# 급수 호스 ①
fx = open("tools/firstin-deck/cut/r3_fx.py", encoding="utf-8").read().split("if not ONLY or 'hose'")[0].replace("ONLY = sys.argv[1:]", "ONLY = []"); keep = []; exec(fx)
save = lambda fr, name, ms, q=84, loop=0: keep.append((fr, ms, q)); hose("sup2", [(1990, 666), (2025, 704), (2002, 754), (1927, 814), (1848, 855), (1776, 884), (1690, 897), (1651, 890), (1639, 848)], 10, 14)
fr, ms, q = keep[0]; fr[0].save("taestep/media/iso/s-sup2-e.webp", save_all=True, append_images=fr[1:], duration=ms, loop=0, quality=q, method=4); print("호스", len(fr), fr[0].size)
# 드론 영상 화면의 다리
b = cv2.imread("taestep/media/iso/obj-d-s-monitor.jpg"); S = 3; c = cv2.resize(b[704:904, 1268:1430], None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC); P = lambda L: np.int32([((x / 4 + 1255 - 1268) * S * 16, (y / 4 + 695 - 704) * S * 16) for x, y in L])
m = np.zeros(c.shape[:2], np.uint8); F = lambda L: cv2.fillPoly(m, [P(L)], 255, cv2.LINE_AA, 4)      # 좌표는 원본을 4배로 키운 그림에서 읽은 값
F([(342, 440), (400, 440), (400, 462), (418, 468), (421, 490), (402, 503), (389, 520), (387, 640), (389, 668), (383, 678), (384, 775), (388, 782), (386, 806), (372, 813), (359, 806), (357, 782), (361, 775), (360, 678), (354, 670), (354, 640), (356, 520), (342, 503), (320, 490), (322, 468), (342, 462)])
F([(326, 493), (343, 503), (273, 612), (270, 628), (257, 634), (214, 698), (208, 714), (192, 718), (182, 708), (187, 690), (240, 618), (240, 604), (252, 596)])
F([(398, 503), (415, 493), (484, 596), (495, 606), (496, 622), (537, 688), (543, 704), (534, 716), (518, 714), (470, 632), (460, 622), (460, 606)])
F([(272, 616), (355, 640), (355, 652), (270, 627)]); F([(386, 641), (462, 616), (465, 627), (386, 653)])
m = cv2.GaussianBlur(m, (0, 0), 1.); c = (c.astype(np.float32) * np.float32([1., .86, .84])).clip(0, 255).astype(np.uint8); leg = Image.fromarray(np.dstack([c[..., ::-1], m]), "RGBA").resize((c.shape[1] * 2 // 3, c.shape[0] * 2 // 3), Image.LANCZOS)
im = Image.open(MM + "firstin-s-monl.webp"); L = []; du = []; cut = round((444 / 4 - 9) * 2)
for f in ImageSequence.Iterator(im): z = f.convert("RGBA").copy(); z.paste((0, 0, 0, 0), (0, cut, z.width, z.height)); t = Image.new("RGBA", z.size); t.paste(leg, (0, 0)); L.append(Image.alpha_composite(t, z)); du.append(f.info.get("duration", 66))
L[0].save("taestep/media/iso/s-monl-e.webp", save_all=True, append_images=L[1:], duration=du, loop=0, quality=66, method=4); print("화면", len(L), L[0].size)
# 걷기 띠에서 한 컷(교안에 바로 얹는 정지 조각)
for n, w, i, o in (("aid12", 260, 1, "s-aid-1"), ("carry8", 680, 0, "s-carry-1")): Image.open(MM + "firstin-s-%s.webp" % n).convert("RGBA").crop((w * i, 0, w * (i + 1), Image.open(MM + "firstin-s-%s.webp" % n).height)).save(R + o + ".png", optimize=True)
