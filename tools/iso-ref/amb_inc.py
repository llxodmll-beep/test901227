"""낮 · 옆모습 구급차 그림의 앞문에 인천소방 로고를 넣는다(2027-01-02 사용자 요청). 선착대장 교안의 구급차와 같은 방법: 소방새매 자리를 문 색으로 메우고 그 자리에 로고 하나.
새매가 없는 차는 앞문 빈 자리에 얹는다. 원본은 그대로 두고 iso/…-i.webp 를 만든다. 자리 숫자는 확대해 눈으로 잡았다 — 실제 인천 구급차의 로고 위치 · 크기와는 대조하지 못했다.   python3 tools/iso-ref/amb_inc.py"""
import os, sys, cv2, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import inclogo as L
M = os.path.join(L.ISO, "..") + "/"
# 원본: [(가운데 x, y, 기울기, 로고 지름, 가로 비율, 지울 새매 너비 · 높이 — 없으면 0, 지울 자리를 내리는 값)]
A = {"iso/obj-amb.jpg": [(937, 630, .21, 68, .92, 102, 72, 4)], "iso/obj-v2-amb-np.jpg": [(925, 650, .33, 58, .9, 0, 0)], "iso/s-e-amb-e-amb-k.webp": [(514, 534, .21, 66, .92, 96, 70, 2)], "iso/obj-e-ambnp.jpg": [(1018, 596, .27, 38, .9, 0, 0)],
     "iso/e-ambrow.jpg": [(57, 94, .4, 14, .85, 15, 17), (160.5, 131.5, .4, 15, .85, 15, 18)], "tongje-n-amb.png": [(273, 264, -.1, 34, .92, 0, 0)], "firstin-o-amb.png": [(868, 600, -.3, 62, .92, 0, 0)], "iso/mci-amb-mini.png": [(181.5, 201, .18, 32, .92, 45, 32, 1.5)],
     "firstin-s-side-amb-a.webp": [(537, 341, 0, 62, 1, 122, 66)], "tongje-ic-29.png": [(279, 304, .18, 46, .92, 69, 48, 3)], "iso/s-amb3d-f.png": [(123, 150, .08, 15, .9, 0, 0)]}
# 장면 속 작은 구급차(같은 날 둘째 요청). 새매가 뒷문에 있던 차(g-request · act2)는 그 자리에 그대로 둔다
S = {"iso/mci-1-arrive-u-k-in.webp": [(873, 323, .27, 20, .92, 23, 21)], "iso/mci-2-setup-u-k-in.webp": [(865, 340, .27, 18, .92, 20, 19), (1017.5, 319, .27, 18, .92, 20, 19)], "iso/mci-3-triage-u-k-in.webp": [(865, 341, .27, 18, .92, 20, 19), (1016, 319, .27, 18, .92, 20, 19)],
     "iso/mci-4-transport-u-k-in.webp": [(807, 204, .35, 12.5, .85, 13, 14), (910.5, 241.5, .35, 14, .88, 15, 15)], "iso/obj-e-s-queue-k.webp": [(864, 251, .42, 14, .85, 0, 0), (1049, 319, .42, 14, .85, 0, 0), (1271, 407, .4, 16, .88, 0, 0), (984, 700, -.3, 21, .92, 0, 0)],
     "iso/obj-e-s-heli-k.webp": [(828, 595, .5, 18, .85, 0, 0)], "iso/s-extra-mci-5-handover-u.jpg": [(278, 80, .35, 7, .88, 8, 8), (318.5, 95.3, .35, 7.5, .88, 8, 8)], "iso/s-extra-x-terminal-u.jpg": [(269, 165.3, .3, 6, .88, 7, 6), (309, 174.5, .3, 6.5, .88, 7, 6)],
     "iso/g-request-h-u-k-b8-in.webp": [(1155, 931, -.13, 29, .95, 46, 29)], "iso/act2-request-u-k.webp": [(302, 786, -.13, 104, .95, 182, 108)], "iso/t-firstin-g-request-n-hm-u-k-b8.webp": [(331, 319, -.15, 10, .95, 16, 9)],
     "iso/t-firstin-g-request-nw-hm-u-k-b8.webp": [(206, 299, -.15, 8, .95, 11, 7)], "iso/t-firstin-g-request-nw-d-hm-u-k-b8.webp": [(206, 299, -.15, 8, .95, 11, 7)],
     "iso/t-mci-place-soft.webp": [(103.5, 114.5, .3, 14, .9, 15, 15), (231.5, 99, .3, 14, .9, 15, 15)], "iso/s-k-more-e-walk.jpg": [(44, 20.5, .27, 17, .92, 19, 18)], "iso/t-mci-goal-01.webp": [(395, 31.5, .3, 24, .92, 29, 27)]}
A.update(S)
new = lambda f: "iso/" + os.path.basename(f).rsplit(".", 1)[0] + "-i.webp"
def erase(I, x, y, sl, w, h):
    """새매를 덮은 네모(문 기울기를 따라 기운 것)를 둘레 색에서 부드럽게 이어 메운다"""
    Y, X = np.mgrid[:I.shape[0], :I.shape[1]]; m = (abs(X - x) <= w / 2) & (abs(Y - y - sl * (X - x)) <= h / 2); ys, xs = np.where(m); p = 6; a, b, c, d = max(ys.min() - p, 0), ys.max() + p, max(xs.min() - p, 0), xs.max() + p
    R = cv2.GaussianBlur(I[a:b, c:d], (0, 0), .8).astype(np.float32); k = m[a:b, c:d]; q = cv2.inpaint(R.astype(np.uint8), k.astype(np.uint8), 3, cv2.INPAINT_TELEA).astype(np.float32)
    for _ in range(4000): n = cv2.blur(q, (3, 3)); q[k] = n[k]
    e = cv2.GaussianBlur(k.astype(np.float32), (0, 0), .8)[..., None]; g = np.random.default_rng(1).normal(0, 1, k.shape)[..., None]; O = I.copy(); O[a:b, c:d] = np.clip(I[a:b, c:d] * (1 - e) + (q + g) * e, 0, 255); return O
def make(f):
    im = Image.open(M + f).convert("RGBA"); a = np.array(im); P = 80; I = cv2.copyMakeBorder(a[..., 2::-1].copy(), P, P, P, P, cv2.BORDER_REPLICATE)  # 그림 끝에 붙은 차도 되게 둘레를 늘린다
    for x, y, sl, s, r, w, h, *dy in A[f]:
        x += P; y += P
        if w: I = erase(I, x, y + (dy or [0])[0], sl, w, h)
        I = L.logo(I, (x, y), (s * r, s * r * sl), (0, s), blur=.3 if s < 40 else .45)
    a[..., 2::-1] = I[P:-P, P:-P]; o = Image.fromarray(a); o = o if a[..., 3].min() < 250 else o.convert("RGB"); o.save(M + new(f), quality=92, method=6); return o
if __name__ == "__main__":
    import allpics as AP; os.chdir(os.path.join(M, "..", ".."))
    ns = {"__file__": os.path.join(L.HERE, "crop.py")}; exec(open(os.path.join(L.HERE, "crop.py"), encoding="utf-8").read().split("for f in sorted")[0], ns)
    for f in A:
        o = make(f); k = os.path.basename(f)[4:-4]
        if "/obj-" in f: b = ns["box"](Image.open(M + f).convert("RGB")); (ns["whole"](o, b, 296 / 234) if k in ns["COL5"] else ns["cut"](o, b, 1.5, 1.2)).save(M + "iso/objz-%s-i.webp" % k, quality=86, method=6)
        elif os.path.exists(M + "iso/t-" + os.path.basename(f).rsplit(".", 1)[0] + ".webp"): t = "taestep/" + AP.t(new(f)); os.path.exists(t) and os.remove(t); AP.one((new(f), 700, 464, 0, 0))
        print(new(f), o.size)
