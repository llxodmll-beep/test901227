"""맨손으로 보이던 뒷모습 · 걷는 인물 세 조각을 장갑 낀 손으로 새로 그린 판(2026-12-29 사용자 승인, Codex $imagegen).
흰 바탕 그림(<폴더>/w11 · w22 · c1.png, 1024×1536) → 투명 조각 iso/fig-walk1-gl · fig-walk2-gl · s-cmdr-back-gl.webp + 저녁 판 s-cmdr-back-gld.webp(clean.py 의 dusk 와 같은 식). 지난 판(fig-walk*-h · s-cmdr-back-c*-h)은 그대로 둔다.
  python3 tools/iso-ref/gloves.py <폴더>"""
import sys, cv2, numpy as np
from PIL import Image
D = sys.argv[1]; O = "taestep/media/iso/"; H = 900
def cut(f):
    o = cv2.imread(f); w = (o.min(2) > 236).astype(np.uint8); n, L, st, _ = cv2.connectedComponentsWithStats(w, connectivity=4)
    hs = cv2.cvtColor(o, cv2.COLOR_BGR2HSV); bg = np.zeros(w.shape, bool)
    for i in range(1, n):      # 바깥 바탕 + 팔다리 사이에 갇힌 순백(반사띠 · 공기통의 밝은 곳은 순백이 아님)
        q = L == i
        if i == L[0, 0] or st[i, 4] > 60 and np.median(o[q]) >= 252: bg |= q
    a = cv2.GaussianBlur((~bg).astype(np.float32), (0, 0), 1.0); a = np.clip((a - .45) / .5, 0, 1)
    n, L, st, _ = cv2.connectedComponentsWithStats((a > .3).astype(np.uint8)); a *= cv2.dilate((L == 1 + st[1:, 4].argmax()).astype(np.uint8), np.ones((3, 3)))
    core = cv2.erode((a > .99).astype(np.uint8), np.ones((3, 3))); rim = ((cv2.dilate((a > 0).astype(np.uint8), np.ones((5, 5))) > 0) & (core == 0)).astype(np.uint8)
    c = cv2.inpaint(o, rim, 3, cv2.INPAINT_TELEA); s = np.dstack([c, a * 255]).astype(np.uint8); y, x = np.nonzero(a > .02)
    return Image.fromarray(cv2.cvtColor(s[y.min():y.max() + 1, x.min():x.max() + 1], cv2.COLOR_BGRA2RGBA))
def shadow(m, ):
    k = H / m.height; m = m.convert("RGBa").resize((round(m.width * k), H), 3).convert("RGBA"); W = m.width + 40; z = np.zeros((H + 40, W), np.float32)
    al = np.array(m)[-190:, :, 3]; xs = np.nonzero(al.max(0) > 128)[0]; cv2.ellipse(z, (20 + int(xs.min() + xs.max()) // 2, H - 4), (int(xs.max() - xs.min()) // 2, 17), 0, 0, 360, 95, -1); z = cv2.GaussianBlur(z, (0, 0), 9)
    g = np.zeros((H + 40, W, 4), np.uint8); g[..., 3] = z; g = Image.fromarray(g); g.alpha_composite(m, (20, 8)); return g
def dusk(m, k=1.2, kp=.22):
    s = np.array(m).astype(np.float32); f = s[..., :3] / 255; g = f.mean(2, keepdims=True); d = np.clip((f * .8 + g * .2) ** 1.12 * np.float32([.62, .64, .87]) * k, 0, 1)
    return Image.fromarray(np.dstack([(d * (1 - kp) + f * kp) * 255, s[..., 3]]).clip(0, 255).astype(np.uint8))
if __name__ == "__main__":
    for f, n in (("w11", "fig-walk1-gl"), ("w22", "fig-walk2-gl"), ("c1", "s-cmdr-back-gl")):
        m = shadow(cut(f"{D}/{f}.png")); m.save(O + n + ".webp", quality=93, method=6); print(n, m.size)
        if f == "c1": dusk(m).save(O + n + "d.webp", quality=93, method=6)
