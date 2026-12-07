#!/usr/bin/env python3
# 다원 사진을 taestep/media/ref-dawon/ 으로 옮긴다(한 번만). 인자: 내려받은 폴더(img/<상품번호>/… + items.json + crop/)
import sys, os, json
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
import photos
SRC = sys.argv[1]; ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "taestep", "media", "ref-dawon"); os.makedirs(OUT, exist_ok=True)
it = json.load(open(os.path.join(SRC, "items.json")))
need = []
for c in [photos.ACT, photos.MOB, photos.DUTY, photos.DRESS, photos.RANK, photos.PATCH]:
    for i in c["items"]:
        need += i.get("photos", [])
from PIL import ImageChops
def trim(im, pad=0.05):
    """가장자리와 같은 색(흰 · 옅은 회색) 여백을 잘라 물건이 칸에 크게 보이게."""
    bg = Image.new("RGB", im.size, im.getpixel((2, 2)))
    diff = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 18 else 0)
    bb = diff.getbbox()
    if not bb: return im
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    if w * h > 0.8 * im.width * im.height: return im
    px, py = int(w * pad), int(h * pad)
    return im.crop((max(0, bb[0] - px), max(0, bb[1] - py), min(im.width, bb[2] + px), min(im.height, bb[3] + py)))
names = []
for ph in need:
    dst = os.path.join(ROOT, "taestep", ph["src"])
    if "crop" in ph:
        k, n = ph["crop"]; f = os.path.join(SRC, "crop", "%s-%02d.jpg" % (k, n))
    else:
        f = os.path.join(SRC, it[ph["no"]]["files"][ph["k"]])
    im = trim(Image.open(f).convert("RGB")); im.thumbnail((1100, 1100), Image.LANCZOS)
    im.save(dst, quality=86, optimize=True)
    nm = it[ph["no"]]["name"] if "no" in ph else "계급장 %s" % photos.R[ph["crop"][1] - 1]
    names.append((ph["src"], "다원 상품 사진 — %s · %s" % (nm, ph["label"])))
ix = os.path.join(ROOT, "taestep", "media", "index.json"); d = json.load(open(ix))
d["items"] = [x for x in d["items"] if not x["src"].startswith("media/ref-dawon/")]; have = set()
for s, n in dict(names).items():
    if s not in have: d["items"].append({"src": s, "name": n})
json.dump(d, open(ix, "w"), ensure_ascii=False, indent=1)
print(len(set(s for s, _ in names)))
