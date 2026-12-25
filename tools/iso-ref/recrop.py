"""장마다 칸 비율에 맞춰 원본 장면에서 다시 오린다(잘림 없앰). 그래도 1.3배 넘게 늘어나는 것만 잡티를 줄이고 화질을 올린다(sharpen.cjs).
결과 iso/s-<장 id>-<조각>.jpg — gen.py 의 SHARP 가 그 장에서만 바꿔 쓴다. 2026-12-25 사용자 요청(흐리거나 잘린 그림).
쓰기: python3 tools/iso-ref/recrop.py <sharpen 을 준비한 폴더>"""
import os, sys, subprocess
import numpy as np, cv2
from PIL import Image, ImageFilter
ISO = "taestep/media/iso/"
# (장 id, 조각, 원본 장면, [x, y, 너비, 높이], [칸 너비, 높이], 화질 올리기)
CUTS = [
    ('v-cmd', 'c-cmdcar', 'scene-handover.jpg', [1360, 494, 312, 242], [800, 620], True),
    ('two', 'c-pump', 'scene-arrive.jpg', [486, 546, 606, 300], [800, 396], True),
    ('v-pump', 'c-pump', 'scene-arrive.jpg', [554, 499, 470, 394], [740, 620], True),
    ('v-tank', 'c-tank-run', 'scene-enroute.jpg', [1300, 358, 350, 293], [740, 620], True),
    ('sec-b', 'c-bldg', 'scene-overhaul.jpg', [678, 20, 884, 660], [830, 620], False),
    ('fire', 'c-far', 'scene-enroute.jpg', [1085, 0, 350, 230], [526, 346], True),
    ('fire', 'c-fire', 'scene-sizeup.jpg', [990, 174, 430, 283], [526, 346], False),
    ('fire', 'c-burnt', 'scene-overhaul.jpg', [971, 300, 228, 150], [526, 346], True),
    ('triage', 'e-red', 'mci-3-triage.jpg', [760, 420, 255, 206], [384, 310], True),
    ('triage', 'e-yellow', 'mci-3-triage.jpg', [996, 422, 220, 178], [384, 310], True),
    ('triage', 'e-green', 'mci-3-triage.jpg', [1192, 416, 192, 155], [384, 310], True),
    ('triage', 'e-black', 'mci-3-triage.jpg', [1350, 427, 230, 186], [384, 310], True),
    ('eprops', 'e-tent', 'mci-4-transport.jpg', [631, 246, 487, 215], [526, 232], False),
    ('eprops', 'e-load', 'mci-4-transport.jpg', [930, 270, 385, 170], [526, 232], True),
    ('eprops', 'e-carry', 'mci-2-setup.jpg', [706, 344, 329, 145], [526, 232], True),
    ('eprops', 'e-guide', 'mci-2-setup.jpg', [977, 354, 306, 135], [526, 232], True),
    ('eprops', 'e-roll', 'mci-2-setup.jpg', [1241, 420, 431, 190], [526, 232], False),
    ('eprops', 'e-cmd', 'mci-4-transport.jpg', [1082, 570, 567, 250], [526, 232], False),
    ('k-more', 'c-cmdr-radio', 'scene-sizeup.jpg', [1001, 670, 328, 250], [304.0, 232], False),
    ('k-more', 'c-pump-b', 'scene-sizeup.jpg', [1250, 544, 410, 313], [304.0, 232], False),
    ('k-more', 'c-stow', 'scene-overhaul.jpg', [920, 700, 210, 160], [304.0, 232], True),
    ('k-more', 'c-tank', 'scene-arrive.jpg', [1190, 493, 482, 368], [304.0, 232], False),
    ('k-more', 'e-kit', 'mci-3-triage.jpg', [770, 307, 240, 183], [304.0, 232], False),
    ('k-more', 'e-walk', 'mci-1-arrive.jpg', [820, 298, 450, 343], [304.0, 232], False),
    ('dont', 'c-cmdr', 'scene-arrive.jpg', [986, 650, 267, 280], [540, 566], True),
]
def out(im, name, cell):                                        # 칸의 1.25배까지만 저장
    k = min(1, cell[0] * 1.25 / im.width); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS) if k < 1 else im
    im.save(ISO + name, quality=90)
def duo():                                                      # 11장: 지휘관 + 진압대원
    bg = Image.open(ISO + "obj-p-cmdr.jpg").convert("RGB").crop((40, 0, 420, 1080)).resize((1038, 775), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30)).convert("RGBA")
    for f, cx in (("fig-cmdr-b.png", 345), ("fig-crew-b.png", 690)):
        i = Image.open(ISO + f).convert("RGBA"); i = i.resize((round(i.width * 690 / i.height), 690), Image.LANCZOS)
        sh = Image.new("RGBA", bg.size, (0, 0, 0, 0)); m = Image.new("L", bg.size, 0)
        cv = np.zeros((775, 1038), np.uint8); cv2.ellipse(cv, (cx + 12, 728), (118, 17), 0, 0, 360, 120, -1)
        sh = Image.merge("RGBA", (*[Image.new("L", bg.size, v) for v in (40, 45, 70)], Image.fromarray(cv).filter(ImageFilter.GaussianBlur(9)))); bg.alpha_composite(sh)
        bg.alpha_composite(i, (cx - i.width // 2, 45))
    bg.convert("RGB").save(ISO + "s-sec-p-c-handover.jpg", quality=91)
if __name__ == "__main__":
    J = sys.argv[1]; todo = []; only = sys.argv[2:]                # 뒤에 장 id 를 적으면 그 장만
    for sid, k, src, (x, y, w, h), cell, up in CUTS:
        if only and sid not in only: continue
        im = Image.open(ISO + src).convert("RGB").crop((x, y, x + w, y + h)); n = "s-%s-%s" % (sid, k)
        if not up: out(im.resize((w * 2, h * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 60, 2)), n + ".jpg", cell); continue
        a = cv2.bilateralFilter(np.asarray(im), 5, 14, 2); open(J + "/io/%s.rgb" % n, "wb").write(a.tobytes()); todo.append((n, w, h, cell))
    todo.sort(key=lambda t: -t[1] * t[2]); g = [[], [], [], []]
    for t in todo: min(g, key=lambda q: sum(a[1] * a[2] for a in q)).append(t)
    ps = [subprocess.Popen(["node", "up.cjs"] + ["%s:%d:%d" % t[:3] for t in q], cwd=J) for q in g if q]
    assert not any(p.wait() for p in ps)
    for n, w, h, cell in todo: out(Image.frombytes("RGB", (w * 4, h * 4), open(J + "/io/%s.out" % n, "rb").read()), n + ".jpg", cell)
    duo()
