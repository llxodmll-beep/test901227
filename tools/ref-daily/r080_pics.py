#!/usr/bin/env python3
# 레퍼런스 080 의 견본 그림 — 이미 있는 그림 두 장을 견줘 「달라진 자리 지도」를 계산하고, 필요한 곳을 오린다(새로 생성한 그림 없음).
# 필요: numpy · Pillow. 기준: 빨강 · 초록 · 파랑 가운데 가장 큰 차이가 30(0~255)을 넘으면 「달라진 점」.
import os
import numpy as np
from PIL import Image, ImageFilter
M = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "taestep", "media")) + "/"
O = M + "ref080/"


def op(f): return Image.open(M + f).convert("RGB")


def diff(a, b, out, w=1100, grow=5):  # grow = 작은 자리를 잘 보이게 넓혀 칠하는 폭(1 = 잰 그대로)
    A, B = op(a), op(b); d = np.abs(np.asarray(A, int) - np.asarray(B, int)).max(2); m = d > 30
    g = np.asarray(A.convert("L").convert("RGB"), float) * .42 + 12
    mm = np.asarray(Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.MaxFilter(grow)), float)[..., None] / 255
    o = g * (1 - mm) + np.array([255, 122, 40.]) * mm
    im = Image.fromarray(o.clip(0, 255).astype("uint8")); im = im.resize((w, round(w * im.height / im.width)), Image.LANCZOS); im.save(O + out, quality=86)
    print(out, "달라진 점 %.2f%%" % (m.mean() * 100))


def cut(f, box, out, w):
    im = op(f).crop(box); im.resize((w, round(w * im.height / im.width)), Image.LANCZOS).save(O + out, quality=90)


diff("tongje-q3-a.jpg", "tongje-q3-b.jpg", "map-redraw.jpg", grow=1); diff("tongje-q3-a.jpg", "tongje-q3-d.jpg", "map-spot.jpg")
diff("firstin-g-arrive2-n-h.jpg", "firstin-g-arrive2-n-h-c.jpg", "map-fire.jpg")
cut("firstin-g-arrive2-n-h.jpg", (760, 100, 2000, 1060), "fire-a.jpg", 1000); cut("firstin-g-arrive2-n-h-c.jpg", (760, 100, 2000, 1060), "fire-b.jpg", 1000)
im = Image.open(O + "map-fire.jpg"); k = im.width / 2660; im.crop(tuple(round(v * k) for v in (760, 100, 2000, 1060))).resize((1000, 774), Image.LANCZOS).save(O + "map-fire.jpg", quality=86)
cut("iso/act2-assign-u.jpg", (290, 150, 500, 330), "piece.jpg", 630)
