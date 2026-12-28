"""22쪽 「함께 출동」 = 진압대 · 구조대 · 구급대(2026-12-29 사용자 결정): 구조공작차 칸 그림.
구조공작차 미니어처(iso/obj-rescue.jpg)를 오려 옆 칸(펌프차 · 구급차)과 같은 밤 도로 위에 같은 크기 · 밝기로 세운다.  → firstin-s-dx-resq-jba.webp
쓰는 법: python3 r82_units.py [시험.jpg]"""
import os, sys, numpy as np, cv2
from PIL import Image, ImageFilter, ImageDraw
M = os.path.dirname(os.path.abspath(__file__)) + '/../../../taestep/media/'; W, H = 724, 566
def car():
    a = cv2.imread(M + 'iso/obj-rescue.jpg'); h, w = a.shape[:2]; m = np.full((h, w), cv2.GC_BGD, np.uint8); m[215:830, 630:1520] = cv2.GC_PR_FGD; b, f = np.zeros((1, 65)), np.zeros((1, 65)); cv2.setRNGSeed(1); cv2.grabCut(a, m, None, b, f, 6, cv2.GC_INIT_WITH_MASK); k = ((m == 1) | (m == 3)).astype(np.uint8) * 255
    low = [(150, 0), (150, 505), (168, 517), (210, 537), (214, 553), (228, 556), (228, 580), (262, 582), (264, 556), (302, 562), (398, 571), (402, 578), (436, 573), (446, 594), (470, 614), (498, 620), (524, 613), (545, 588), (553, 566), (569, 574), (572, 553), (770, 501), (776, 516), (800, 528), (836, 534), (864, 526), (885, 498), (903, 498), (906, 470), (975, 452), (1002, 441), (1040, 300), (1040, 0)]
    c = np.zeros((h, w), np.uint8); cv2.fillPoly(c, [np.int32(low) + (480, 200)], 255); k = cv2.min(k, c); hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); y, x = np.mgrid[0:h, 0:w]; k[(hsv[..., 0] > 95) & (hsv[..., 0] < 135) & (hsv[..., 1] > 28) & (hsv[..., 2] > 170) & (y < 400) & (x > 900)] = 0      # 난간 사이의 하늘색
    k = cv2.GaussianBlur(cv2.erode(k, np.ones((3, 3), np.uint8)), (0, 0), .9); r = np.dstack([a[..., ::-1], k]); i = Image.fromarray(r); return i.crop(i.getbbox())
def scene():
    b = Image.open(M + 'firstin-g-road2-d.jpg').convert('RGB'); w = 600; x, y = 400, 520; b = b.crop((x, y, x + w, y + round(w * H / W))).resize((W, H), Image.LANCZOS)      # 빈 저녁 도로
    c = car(); cw = 590; c = c.resize((cw, round(c.height * cw / c.width)), Image.LANCZOS); a = c.getchannel('A'); r = np.asarray(c.convert('RGB')).astype(np.float32); r = 255 * (r / 255) ** 1.22 * np.float32((.83, .77, .90)); c = Image.fromarray(np.clip(r, 0, 255).astype(np.uint8)); c.putalpha(a)
    px, py = (W - cw) // 2 + 6, H - c.height - 72; k = cw / 858
    sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh); P = lambda q: [(px + u * k, py + v * k) for u, v in q]; d.polygon(P([(10, 500), (60, 556), (330, 604), (420, 572), (800, 452), (850, 420), (815, 380), (300, 430)]), fill=215); sh = sh.filter(ImageFilter.GaussianBlur(7)); t = Image.new('L', (W, H), 0); d = ImageDraw.Draw(t); d.polygon(P([(270, 560), (330, 598), (400, 580), (380, 540)]), fill=235); d.polygon(P([(620, 480), (675, 512), (730, 488), (700, 450)]), fill=235); t = t.filter(ImageFilter.GaussianBlur(4))
    b.paste((17, 16, 34), (0, 0), sh); b.paste((10, 9, 20), (0, 0), t); b.paste(c, (px, py), c); return b
if __name__ == '__main__': o = scene(); o.save(sys.argv[1] if len(sys.argv) > 1 else M + 'firstin-s-dx-resq-jba.webp', quality=88, method=6)
