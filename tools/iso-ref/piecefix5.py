# 정기 4회차(2026-12-27) — ① 조명 드론: 조명 상자 모서리 · 날개 축 둘레의 뚫린 틈을 메움 → iso/s-drone2-e.png
# ② 구조대원 공기용기의 밝은 곳이 뚫린 것을 메움 → iso/s-*-f.webp ③ 부축 · 들것 띠 → 제자리에서 걷는 조각 iso/s-aid-w · s-carry-w.webp
import numpy as np, cv2
from PIL import Image, ImageSequence
from concurrent.futures import ProcessPoolExecutor
M = "taestep/media/"
def fill(im, big=260, close=0):      # 둘레가 막힌 작은 구멍만 메운다(다리 사이 · 고리 속처럼 큰 틈은 그대로)
    A = np.asarray(im.convert("RGBA")).copy(); a = A[:, :, 3]; s = (a > 128).astype(np.uint8)
    if close: s = cv2.morphologyEx(s, cv2.MORPH_CLOSE, np.ones((close, close), np.uint8))
    n, L, st, _ = cv2.connectedComponentsWithStats(1 - s, connectivity=4); keep = np.zeros_like(s)
    H, W = s.shape
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if ar <= big and x > 0 and y > 0 and x + w < W and y + h < H: keep[L == i] = 1
    if close: keep |= s & (a <= 128)
    if not keep.any(): return Image.fromarray(A), 0
    k2 = cv2.dilate(keep, np.ones((3, 3), np.uint8)); bad = k2 & (a < 250).astype(np.uint8) | keep
    rgb = cv2.inpaint(A[:, :, :3], ((a < 200) & (cv2.dilate(k2, np.ones((9, 9), np.uint8)) > 0)).astype(np.uint8) * 255, 3, cv2.INPAINT_TELEA)
    A[bad > 0, :3] = rgb[bad > 0]; A[bad > 0, 3] = 255; return Image.fromarray(A), int(keep.sum())
def tank(im):      # 은색 용기 속 구멍만: 둘레가 밝은 회색인 것
    A = np.asarray(im.convert("RGBA")); s = (A[:, :, 3] > 128).astype(np.uint8); n, L, st, _ = cv2.connectedComponentsWithStats(1 - s, connectivity=4); B = A.copy(); t = 0; H, W = s.shape
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if ar > 260 or x == 0 or y == 0 or x + w == W or y + h == H: continue
        m = (L == i).astype(np.uint8); r = (cv2.dilate(m, np.ones((7, 7), np.uint8)) > 0) & (A[:, :, 3] > 200)
        c = A[r][:, :3].astype(int)
        if len(c) < 5: continue
        if np.median(c.max(1)) < 120 or np.median(c.max(1) - c.min(1)) > 45: continue
        k = cv2.dilate(m, np.ones((3, 3), np.uint8)); rgb = cv2.inpaint(B[:, :, :3], k * 255, 3, cv2.INPAINT_TELEA); B[k > 0, :3] = rgb[k > 0]; B[k > 0, 3] = 255; t += ar
    return Image.fromarray(B), t
def anim(a):
    s, o = a; im = Image.open(M + s); fr = []; du = []; t = 0
    for f in ImageSequence.Iterator(im): q, k = tank(f.convert("RGBA")); fr.append(q); du.append(f.info.get("duration", 60)); t += k
    kw = dict(save_all=True, append_images=fr[1:], duration=du, loop=0) if len(fr) > 1 else {}
    fr[0].save(M + o, quality=84, method=3, **kw); return o, len(fr), t
def strip(a):
    s, n, o, ms = a; g = Image.open(M + s).convert("RGBA"); w = g.width // n; assert g.width % n == 0
    fr = [g.crop((i * w, 0, (i + 1) * w, g.height)) for i in range(n)]
    fr[0].save(M + o, save_all=True, append_images=fr[1:], duration=ms, loop=0, quality=84, method=4); return o, n
if __name__ == "__main__":
    q, t = fill(Image.open(M + "iso/s-drone2-c.png"), 400, 5); q.save(M + "iso/s-drone2-e.png", optimize=True); print("drone", t)
    with ProcessPoolExecutor() as ex:
        for r in ex.map(anim, [("firstin-s-re24-h.webp", "iso/s-re24-hf.webp"), ("firstin-s-re24-d-h.webp", "iso/s-re24-d-hf.webp"), ("firstin-s-retalk3-h.webp", "iso/s-retalk3-hf.webp")]): print(r)
        for r in ex.map(strip, [("firstin-s-aid24-h.webp", 25, "iso/s-aid-w.webp", 50), ("firstin-s-carry20.webp", 21, "iso/s-carry-w.webp", 55)]): print(r)
