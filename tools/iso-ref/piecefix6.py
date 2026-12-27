# 「실기평가표 해설」 구조대원 조각(2026-12-27 사용자 요청) — 공기용기의 밝은 자리가 뚫린 것을 메운 판 firstin-s-*-f.webp. 크기 · 장 수 · 빠르기 · 반복 횟수는 그대로
import numpy as np, cv2
from PIL import Image, ImageSequence
from concurrent.futures import ProcessPoolExecutor
M = "taestep/media/firstin-s-"
def tank(im, big):
    A = np.asarray(im); B = A.copy(); n, L, st, _ = cv2.connectedComponentsWithStats((A[:, :, 3] <= 128).astype(np.uint8), connectivity=4); H, W = L.shape; t = 0
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if ar > big or x == 0 or y == 0 or x + w == W or y + h == H: continue
        x0, y0, x1, y1 = max(x - 8, 0), max(y - 8, 0), min(x + w + 8, W), min(y + h + 8, H); m = (L[y0:y1, x0:x1] == i).astype(np.uint8); a = A[y0:y1, x0:x1]; b = B[y0:y1, x0:x1]
        c = a[(cv2.dilate(m, np.ones((7, 7), np.uint8)) > 0) & (a[:, :, 3] > 200)][:, :3].astype(int)
        if len(c) < 5 or np.median(c.max(1)) < 120 or np.median(c.max(1) - c.min(1)) > 45: continue      # 둘레가 은색인 구멍만
        k = cv2.dilate(m, np.ones((3, 3), np.uint8)); rgb = cv2.inpaint(b[:, :, :3].copy(), k * 255, 3, cv2.INPAINT_TELEA); b[k > 0, :3] = rgb[k > 0]; b[k > 0, 3] = 255; t += int(ar)
    return Image.fromarray(B), t
def one(a):
    s, big = a; im = Image.open(M + s + ".webp"); lp = im.info.get("loop", 0); fr = []; du = []; t = 0
    for f in ImageSequence.Iterator(im): q, k = tank(f.convert("RGBA"), big); du.append(f.info.get("duration", 60)); fr.append(q); t += k
    kw = dict(save_all=True, append_images=fr[1:], duration=du, loop=lp) if len(fr) > 1 else {}
    fr[0].save(M + s + "-f.webp", quality=88, method=3, **kw); return s, len(fr), "loop", lp, "메운 점", t
if __name__ == "__main__":
    with ProcessPoolExecutor() as ex:
        for r in ex.map(one, [("rit-ladder", 14), ("rescue-in2-h", 260), ("retalk3-h", 260), ("re24-h", 260), ("re24-d-h", 260), ("re24s-h", 260)]): print(*r)
