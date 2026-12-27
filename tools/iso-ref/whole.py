"""칸 비율과 그림 비율이 달라 위아래(지붕 · 프로펠러 · 발)가 잘리던 칸용 — 대상 전체가 보이게 칸 비율로 다시 만든다.
모자란 폭은 그림의 옅은 하늘 바탕을 옆으로 이어 채운다(대상은 늘이지 않는다). 결과 iso/s-<장 id>-<원본 이름>.jpg.
2026-12-25 사용자 요청(흐리거나 잘린 그림). 쓰기: python3 tools/iso-ref/whole.py → gen.py"""
import os
import numpy as np, cv2
from PIL import Image
T = "taestep/media/"; ISO = T + "iso/"
g = {"__file__": "tools/iso-ref/crop.py"}; exec(open("tools/iso-ref/crop.py", encoding="utf-8").read().split("for f in sorted(")[0], g)
def ext(a, l, r):                                               # 가장자리 색을 부드럽게 이어 붙이기
    def side(col, n):
        c = cv2.GaussianBlur(col.astype(np.float32).reshape(-1, 1, 3), (1, 61), 0)
        s = np.repeat(c, n, 1); return np.clip(s + np.random.default_rng(1).normal(0, 0.8, s.shape), 0, 255).astype(np.uint8)
    p = ([side(a[:, :6].mean(1), l)] if l > 0 else []) + [a] + ([side(a[:, -6:].mean(1), r)] if r > 0 else [])
    return np.concatenate(p, 1)
def save(a, sid, k, cell):
    im = Image.fromarray(a); w = min(im.width, round(cell[0] * 1.6)); im.resize((w, round(w * cell[1] / cell[0])), Image.LANCZOS).save(ISO + "s-%s-%s.jpg" % (sid, k), quality=90)
def full(sid, f, cell, both=False, trim=0):                      # 장면 전체 높이 + 왼쪽(또는 양쪽) 바탕 잇기
    a = np.asarray(Image.open(T + f).convert("RGB"))[:, trim:]; H, W = a.shape[:2]; need = round(H * cell[0] / cell[1]) - W
    if need > 0: a = ext(a, need // 2 if both else need, need - need // 2 if both else 0)
    save(a, sid, os.path.basename(f).rsplit(".", 1)[0], cell)
def mid(sid, f, cell, x0):                                       # 오른쪽 끝까지 다 그려진 장면: 대상을 가운데로(왼쪽 빈 곳을 덜고 오른쪽 바탕을 잇는다)
    a = np.asarray(Image.open(T + f).convert("RGB")); H, W = a.shape[:2]; w = round(H * cell[0] / cell[1]); l = max(round(W * (x0 + 1) / 2 - w / 2), 0)
    a = ext(a[:, l:], 0, w - (W - l)); save(a[:, :w].copy(), sid, os.path.basename(f).rsplit(".", 1)[0], cell)
def obj(sid, k, cell, pad=1.1, name=None):                       # 품목: 대상 둘레를 칸 비율로
    im = Image.open(ISO + k + ".jpg").convert("RGB"); a = np.asarray(im); H, W = a.shape[:2]
    x0, y0, x1, y1 = g["box"](im)[:4]; R = cell[0] / cell[1]
    w = max((x1 - x0) * pad, (y1 - y0) * pad * R); h = min(w / R, H); w = max(w, h * R) if h < H else max(h * R, (x1 - x0) * 1.04)
    cy = min(max((y0 + y1) / 2 - h / 2, 0), H - h); l = round((x0 + x1) / 2 - w / 2); r = round(l + w)
    a = ext(a[int(cy):int(cy + h), max(l, 0):min(r, W)], max(-l, 0), max(r - W, 0))
    hh, ww = a.shape[:2]
    if ww / hh > R * 1.01:                                       # 대상이 그림 높이보다 넓으면 위아래 바탕을 잇는다
        n = round(ww / R) - hh; a = np.rot90(ext(np.rot90(a), n // 2, n - n // 2), -1)
    save(a.copy(), sid, name or "objz-" + k[4:], cell)
if __name__ == "__main__":
    for k in "m300 m30t m4t m200 mini4 avata2 elios pilot".split(): obj("d-fleet", "obj-d-" + k, (382, 234))
    for k in "eq1 eq2 eq3 eq4".split(): obj("d-use", "obj-d-" + k, (296, 234))
    for k, x in (("mci-5-handover", .40), ("x-xvr-room", .39), ("x-terminal", .41)): mid("extra", "iso/%s.jpg" % k, (527, 232), x)
    for k in ("x-d-light", "x-d-tether"): obj("extra", k, (527, 232), name=k)
    for k in "street road cmd0".split(): full("k-bg", "firstin-g-%s.jpg" % k, (533, 232))
    for k in "street-w cmd-w-t entry-w".split(): mid("k-bg", "firstin-g-%s.jpg" % k, (533, 232), .29)
    for k in "cut cutz cutz2 front".split(): full("k-cut", "firstin-g-%s.jpg" % k, (533, 232))
    mid("k-cut", "firstin-g-qa-t.jpg", (533, 232), .39)
    obj("sec-v", "obj-aerial", (830, 620), name="c-pump-run"); obj("e-amb", "obj-amb", (740, 620), name="e-amb")
    im = Image.open(ISO + "obj-e-s-inside.jpg").convert("RGB"); save(np.asarray(im.crop((im.width - 1325, 0, im.width, 990))), "sec-e", "e-red", (830, 620))
