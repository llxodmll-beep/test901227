#!/usr/bin/env python3
# 블로그 PDF 에서 뽑은 그림(pdfimages -png → <폴더>/i-NNN.png)을 taestep/media/ref-blog/ 로 옮긴다. 인자: 그림 폴더
import sys, os, json, glob
from PIL import Image, ImageChops
sys.path.insert(0, os.path.dirname(__file__))
from blog import PH, src
SRC = sys.argv[1]; ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.makedirs(os.path.join(ROOT, "taestep", "media", "ref-blog"), exist_ok=True)
def trim(im, pad=0.04):
    bg = Image.new("RGB", im.size, im.getpixel((2, 2)))
    bb = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 18 else 0).getbbox()
    if not bb: return im
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    if w * h > 0.85 * im.width * im.height: return im
    px, py = int(w * pad), int(h * pad)
    return im.crop((max(0, bb[0] - px), max(0, bb[1] - py), min(im.width, bb[2] + px), min(im.height, bb[3] + py)))
names = {}
for iid, lst in PH.items():
    for n, label, f in lst:
        fn = glob.glob(os.path.join(SRC, "i-%03d.*" % n))[0]
        im = trim(Image.open(fn).convert("RGB"))
        im.save(os.path.join(ROOT, "taestep", src(f)), quality=88, optimize=True)
        names[src(f)] = "블로그 FIRE ALARM 「소방차의 종류 (한국 2)」 사진(사용자 제공 PDF) — %s · %s" % (iid, label)
ix = os.path.join(ROOT, "taestep", "media", "index.json"); d = json.load(open(ix))
d["items"] = [x for x in d["items"] if not x["src"].startswith("media/ref-blog/")]
d["items"] += [{"src": s, "name": n} for s, n in names.items()]
json.dump(d, open(ix, "w"), ensure_ascii=False, indent=1)
print(len(names))
