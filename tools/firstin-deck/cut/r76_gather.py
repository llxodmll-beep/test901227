"""40쪽 「대응단계 발령」 칸(2026-12-28 사용자 요청 「소방차량이 여럿 모여 있고 진압대원 · 구조대원이 함께 모인 모습」). 바탕 = town/icp3d.py EMPTY=1, 차량 = 아이콘 50종 조각, 대원 = iso/fig-*.
쓰는 법: python3 r76_gather.py <바탕 png> <나올 webp> [미리보기]"""
import sys, os; from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/'); z = Image.open(sys.argv[1]).convert('RGBA'); W, H = z.size; U = W / 724
CARS = (('iso/i50-03-a', 235, 452, 400), ('iso/i50-02-a', 540, 486, 400), ('iso/i50-05-a', 196, 660, 360), ('iso/i50-01-a', 540, 716, 372), ('iso/i50-06-a', 200, 868, 300))      # 이름 · 가운데 x · 바퀴 바닥 y · 너비
MEN = (('iso/fig-crew-c.png', 392, 1010, 430), ('iso/fig-rescue-c.png', 610, 1030, 440), ('iso/fig-rescue-c.png', 268, 1126, 480), ('iso/fig-crew-c.png', 500, 1140, 490))      # 이름 · 가운데 x · 발 y · 키
def put(n, x, y, w=0, h=0, dim=1):
    a = Image.open(M + (n if '.' in n else n + '.webp')).convert('RGBA'); a = a.crop(a.getchannel('A').point(lambda p: 255 if p > 60 else 0).getbbox()); k = (w or h * a.width / a.height) * U / a.width; a = a.resize((round(a.width * k), round(a.height * k)), Image.LANCZOS)
    if w and '03' not in n:      # 바퀴 사이에 남은 밝은 바닥 찌꺼기를 지운다 — 바깥(투명)과 이어진 밝은 무채색만(바퀴 휠 · 번호판은 그대로)
        import numpy as np, cv2; v = np.array(a); c = v[..., :3].astype(int); low = (np.arange(len(v)) / len(v) > .80)[:, None]; m = ((c.min(2) > 105) & (c.max(2) - c.min(2) < 30) & (v[..., 3] > 0) & low).astype(np.uint8); out = cv2.dilate((v[..., 3] < 40).astype(np.uint8), np.ones((5, 5))); K, L = cv2.connectedComponents(m, connectivity=4)
        ok = [q_ for q_ in range(1, K) if (out[L == q_] > 0).mean() > .12]; g = cv2.GaussianBlur(cv2.dilate(np.isin(L, ok).astype(np.uint8) * 255, np.ones((3, 3))), (0, 0), .8) / 255.; v[..., 3] = (v[..., 3] * (1 - g)).astype(np.uint8); a = Image.fromarray(v, 'RGBA')
    q = a.convert('RGB'); q = ImageEnhance.Brightness(q).enhance(dim); r, g, b = q.split(); q = Image.merge('RGB', (r.point(lambda p: int(p * .96)), g.point(lambda p: int(p * .95)), b.point(lambda p: min(255, int(p * 1.03 + 3))))); q.putalpha(a.getchannel('A')); X, Y = round(x * U - a.width / 2), round(y * U - a.height)
    s = Image.new('L', z.size); d = ImageDraw.Draw(s); e = a.width * (.50 if w else .42); t = a.height * (.10 if w else .035); d.ellipse((x * U - e, y * U - t * 1.5, x * U + e * 1.06, y * U + t * .7), fill=190 if w else 170); s = s.filter(ImageFilter.GaussianBlur((9 if w else 6) * U)); o = Image.new('RGBA', z.size, (8, 10, 26, 0)); o.putalpha(s); z.alpha_composite(o)
    o = Image.new('RGBA', z.size); o.paste(q, (X, Y)); z.alpha_composite(o)
for i, (n, x, y, w) in enumerate(CARS): put(n, x, y, w=w, dim=.90 + i * .02)
for n, x, y, h in MEN: put(n, x, y, h=h)
z = z.convert('RGB'); z.save(sys.argv[2], quality=88, method=6)
if len(sys.argv) > 3: z.save(sys.argv[3], quality=94)
