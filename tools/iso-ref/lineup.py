"""① 구급대원 등판 「119」 위에 작은 「소방」을 얹은 판(obj-p-medic-b.jpg) ② 15장 인물 8종을 같은 키로 오린 판(objs-<key>.jpg)
2026-12-25 사용자 지시("등판 글자도 「소방 119」로", "대원들 크기 비슷하게"). 이미 있으면 덮어쓰지 않는다.
쓰기: python3 tools/iso-ref/lineup.py (opencv 필요) → gen.py"""
import io, os, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "..", "..", "taestep", "media", "iso")
def out(n, i):
    p = os.path.join(R, n)
    if os.path.exists(p): print("이미 있음", n)
    else: i.save(p, quality=94); print(n, i.size)
# ① 등판 글자 — 기준: .claude/skills/gpt-image/ref/fire-uniform-back.jpg (119 위 왼쪽에 작은 소방)
im = Image.open(os.path.join(R, "obj-p-medic.jpg")).convert("RGB")
K = 8; x0, y0, w, h = 860, 176, 90, 28
f = ImageFont.truetype(os.path.join(H, "..", "..", ".claude/skills/bookforge/assets/fonts/Pretendard-Black.ttf"), 17 * K)
t = Image.new("L", (w * K, h * K), 0); ImageDraw.Draw(t).text((w * K // 2 - 8, h * K // 2), "소방", font=f, fill=255, anchor="mm")
sh = 0.25; t = t.transform(t.size, Image.AFFINE, (1, sh, -sh * h * K / 2, 0, 1, 0), Image.BICUBIC)
m = t.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.35))
base = np.asarray(im).astype(float).copy(); reg = base[y0:y0 + h, x0:x0 + w]
lum = reg.mean(2, keepdims=True); col = np.array([234, 230, 238]) * (1 + (lum - np.median(lum)) / 255 * 0.8)   # 천의 명암을 조금 남긴다
a = np.asarray(m)[:, :, None] / 255.0; base[y0:y0 + h, x0:x0 + w] = reg * (1 - a) + np.clip(col, 0, 255) * a
out("obj-p-medic-b.jpg", Image.fromarray(base.astype(np.uint8)))
# ② 같은 키 — 투명 조각(fig-*)을 원본에서 찾아 키와 발 위치를 알아낸다
CELL = 180 / 440; SHARE = 0.86; FOOT = 0.935
for k, src, fig in [("cmdr",) * 3, ("crew",) * 3, ("rescue",) * 3, ("ems", "medic", "medic"), ("mobile",) * 3, ("active",) * 3, ("duty",) * 3, ("dress",) * 3]:
    if k in ("cmdr", "crew", "rescue"):      # 이 셋의 원본은 나중에 다른 그림으로 바뀌었다 → 15 · 39장이 쓰는 정면 그림은 처음 받은 판(8edeaa5)에서 꺼낸다
        o = Image.open(io.BytesIO(subprocess.check_output(["git", "-C", H, "show", "8edeaa5:taestep/media/iso/obj-p-%s.jpg" % src]))).convert("RGB")
    else: o = Image.open(os.path.join(R, "obj-p-%s.jpg" % src)).convert("RGB")
    W, Hh = o.size
    g = Image.open(os.path.join(R, "fig-%s.png" % ("medic" if fig == "medic" else fig + "-b"))); g = g.crop(g.getchannel("A").point(lambda v: 255 * (v > 60)).getbbox())
    q = 512 / Hh; small = np.asarray(o.resize((int(W * q), 512), Image.LANCZOS)); best = None
    def score(hh):
        global best
        ww = max(4, round(g.width * hh / g.height)); s = g.resize((ww, hh), Image.LANCZOS); sa = np.asarray(s)
        mk = (sa[:, :, 3] > 200).astype(np.float32); r = cv2.matchTemplate(small, sa[:, :, :3].copy(), cv2.TM_SQDIFF, mask=np.dstack([mk] * 3).astype(np.uint8)) / mk.sum()
        v, _, loc, _ = cv2.minMaxLoc(r)
        if best is None or v < best[0]: best = (v, hh, loc, ww)
    for hh in range(230, 500, 10): score(hh)
    for hh in range(best[1] - 8, best[1] + 9, 2): score(hh)
    v, hh, (lx, ly), ww = best; ph = hh / q; foot = (ly + hh) / q; cx = (lx + ww / 2) / q
    ch = ph / SHARE; cw = ch * CELL; top = foot - ch * FOOT; l = cx - cw / 2
    pad = int(max(0, -top, top + ch - Hh, -l, l + cw - W)) + 1
    a = cv2.copyMakeBorder(np.asarray(o), pad, pad, pad, pad, cv2.BORDER_REPLICATE)
    c = Image.fromarray(a).crop((round(l + pad), round(top + pad), round(l + cw + pad), round(top + ch + pad)))
    print(k, "오차 %.0f 키 %d 덧댐 %d" % (v, ph, pad)); out("objs-p-%s.jpg" % k, c)
