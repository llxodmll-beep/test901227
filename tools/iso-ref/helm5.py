"""미니어처 교안에만 있는 진압대원 그림의 옛 헬멧(직사각 띠)을 실물 기준 헬멧으로(2026-12-30 정기 10회차).
해설집의 도구 tools/firstin-deck/cut/helm5(찾기 · 끼우기)를 그대로 쓰고, 결과만 iso/<이름>-h5.webp 로 둔다. 원본은 그대로.
더한 것: 옛 헬멧 테두리가 새 헬멧 위로 실처럼 남는 것을 지움 · 얼굴 앞 투명창이 내려온 대원(SHELL)은 껍데기와 목 덮개만 바꾸고 창은 그대로.
  python3 tools/iso-ref/helm5.py [이름 조각…]"""
import os, sys
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../..")); M_ = os.environ.get("SRC", R + "/taestep/media/"); O_ = os.environ.get("TO", R + "/taestep/media/iso/"); sel = sys.argv[1:]
os.chdir(R + "/tools/firstin-deck/cut/helm5"); sys.path.insert(0, os.getcwd())
import cv2, numpy as np, tpl
L = ["firstin-s-en02-g.webp", "firstin-s-en0-d2-g.webp", "firstin-s-team2-g.webp", "firstin-s-team-d2-g.webp", "firstin-s-dx-enter-a.webp", "iso/fig-crew-c.png", "iso/objw-p-crew.jpg", "iso/objs-p-crew.jpg", "iso/s-sec-p-c-handover-u.jpg"]
SHELL = ["iso/s-crew-front-c-g.webp", "iso/s-walk-crew-c-g.webp"] + ["iso/walk4-%d-g.webp" % i for i in range(9)] + ["iso/s-nozzle-c-g.webp"]      # 저녁 판(-cd)은 낮 판에서 clean.py 의 dusk 와 같은 식으로
sh = any(q in n for n in SHELL for q in sel)
if sh: tpl.T["d"] = ("t7d", "n7d", (250, 150, 620, 560), (300, 185, 580, 345))
import swap; from find import look, frames
if sh:
    m = np.ones((1024, 1024), np.float32); cv2.fillPoly(m, [np.int32([(388, 418), (402, 384), (450, 364), (520, 354), (590, 351), (640, 345), (640, 620), (388, 620)])], 0); swap.RM["d"] = swap.RM["d"] * cv2.GaussianBlur(m, (0, 0), 2.5); swap.SM["d"][:] = 0      # 색은 새 헬멧 그대로
def tidy(f, h, M):      # 새 머리 바깥에 남은 옛 머리의 가장자리(투명 조각만)
    v, k, s, x, y, w = h[:6]; A, N, B, S = swap.TT[k]; H, W = f.shape[:2]
    wp = lambda q: cv2.warpAffine(q, M.astype(np.float32), (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
    z = np.zeros((1024, 1024), np.float32); z[max(0, B[1] - 40):S[1] + int((S[3] - S[1]) * (.55 if k == "a" else .75)), B[0] - 40:B[2] + 40] = 1
    n = cv2.dilate(wp(N[..., 3].astype(np.float32)), np.ones((3, 3))) / 255; o = cv2.dilate(wp(swap.AL[k][..., 3]), np.ones((7, 7))) / 255; near = cv2.dilate((n > .5).astype(np.uint8), np.ones((max(3, int(w / 9)) | 1,) * 2)) > 0
    g = (wp(z) > .5) & near
    if sh: q = np.zeros_like(z); q[B[1] - 40:505, B[0] - 60:360] = 1; g |= (wp(q) > .5) & (cv2.dilate((n > .5).astype(np.uint8), np.ones((int(w / 2.5) | 1,) * 2)) > 0)      # 옛 헬멧 옆 고리
    f[..., 3] = np.where(g, np.minimum(f[..., 3], (n * 255).clip(0, 255)), f[..., 3]).astype(np.uint8)
if __name__ == "__main__":
    for n in L + SHELL:
        if sel and not any(q in n for q in sel): continue
        f = next(frames(M_ + n)).copy(); fl = "nozzle" in n; f = f[:, ::-1].copy() if fl else f
        H = look(f, "d" if "crew" in n or "handover" in n or n in SHELL else "a") or look(f); clear = f[..., 3].min() < 5; r = []
        for h in H:
            c, M = swap.refine(f, h); swap.apply(f, h); r.append((h[1], round(float(h[0]), 2), round(h[5]), round(float(c), 2)))
            if clear: tidy(f, h, M)
        f = f[:, ::-1].copy() if fl else f; print(n, f.shape[1::-1], r, flush=True)
        if H: swap.save([f], M_ + n, O_ + os.path.basename(n).rsplit(".", 1)[0] + "-h5.webp")
        if H and n in SHELL and "walk4" not in n:
            s = f.astype(np.float32); c = s[..., :3] / 255; e = c.mean(2, keepdims=True); d = np.clip((c * .8 + e * .2) ** 1.12 * np.float32([.62, .64, .87]) * 1.2, 0, 1); s[..., :3] = (d * .78 + c * .22) * 255
            swap.save([s.clip(0, 255).astype(np.uint8)], M_ + n, O_ + os.path.basename(n).replace("-c-g.webp", "-cd-g-h5.webp"))
