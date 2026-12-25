"""실기평가표 해설 교안의 미니어처 장면에서 동작을 하나씩 오려 낸다(act-*.jpg) · 걷기 컷을 한 장씩 나눈다(walk3-*.png).
원본은 그대로 두고 taestep/media/iso/ 에 새 이름으로 만든다. 이미 있으면 다시 만들지 않는다."""
import os
from PIL import Image
R = os.path.join(os.path.dirname(__file__), "..", "..", "taestep", "media")
# (이름, 장면, 가운데 x, 가운데 y, 너비) — 원본 1920×1080 좌표, 4:3 으로 오림
ACT = [
 ("dismount", "arrive", 1094, 927, 250), ("dismount-front", "front", 868, 845, 300), ("dismount-tank", "arrive", 1581, 816, 250),
 ("run", "arrive", 1268, 944, 290), ("sizeup", "arrive", 1703, 938, 250), ("radio", "cmd", 1338, 915, 290),
 ("standby", "cmd", 1691, 857, 290), ("assign", "assign", 1224, 915, 370), ("door", "deploy", 1341, 735, 250),
 ("hose-in", "entry", 1367, 735, 270), ("pump", "entry", 1720, 863, 270), ("request", "request", 1300, 900, 440),
 ("rescue", "rescue", 1358, 700, 250), ("handover", "handover", 1529, 938, 310), ("roll", "after", 1444, 944, 290),
 ("stow", "after", 1200, 903, 270), ("check", "after", 1699, 927, 250), ("eval-radio", "qa", 998, 720, 540),
 ("eval-desk", "qa", 1508, 705, 480), ("eval-tablet", "qa", 1780, 572, 280),
]
def main():
    for k, sc, cx, cy, w in ACT:
        out = os.path.join(R, "iso", "act-%s.jpg" % k)
        if os.path.exists(out): continue
        im = Image.open(os.path.join(R, "firstin-g-%s.jpg" % sc)).convert("RGB"); W, H = im.size
        if k == "eval-tablet": w2, h = w, int(w * 1.45)
        else: w2, h = w, int(w * 0.75)
        x0 = max(0, min(W - w2, cx - w2 // 2)); y0 = max(0, min(H - h, cy - h // 2))
        im.crop((x0, y0, x0 + w2, y0 + h)).resize((w2 * 2, h * 2), Image.LANCZOS).save(out, quality=90)
    sp = Image.open(os.path.join(R, "firstin-s-ff3.png")); fw = sp.size[0] // 9
    fr = [sp.crop((i * fw, 0, (i + 1) * fw, sp.size[1])) for i in range(9)]
    bb = [f.getbbox() for f in fr]; pad = 6   # 아홉 칸에 같은 테두리로 여백을 잘라 인물을 크게
    x0 = max(0, min(b[0] for b in bb) - pad); y0 = max(0, min(b[1] for b in bb) - pad); x1 = min(fw, max(b[2] for b in bb) + pad); y1 = min(sp.size[1], max(b[3] for b in bb) + pad)
    for i in range(9):
        out = os.path.join(R, "iso", "walk3b-%d.png" % i)
        if not os.path.exists(out): fr[i].crop((x0, y0, x1, y1)).save(out)
if __name__ == "__main__": main()
