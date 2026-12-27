"""7쪽 단계 그림 셋(2026-12-27 사용자 요청): 1단계 온라인 강의를 듣는 모습 · 2단계 강의실에 앉은 소방관들 · 3단계 기동복 응시자가 평가실에서 화면을 보며 무전하는 모습.
평가실 미니어처(firstin-g-evalroom3.jpg)의 인물 · 방을 그대로 써서 50쪽과 같은 그림체로 만든다. 화면 속 내용은 <폴더>/cyber.png · class.png(HTML 을 찍은 것).
    python3 r40_steps.py <화면 그림 폴더> <판>   → firstin-s-st-cyber|class|exam-<판>.webp"""
import sys, os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
M = os.path.join(os.path.dirname(__file__), '../../../taestep/media/'); D, V = sys.argv[1], sys.argv[2]
A = np.array(Image.open(M + 'firstin-g-evalroom3.jpg').convert('RGB')).astype(np.float32); H, W = A.shape[:2]; k = W / 1700; yy, xx = np.mgrid[:H, :W]
def soft(m, s=1.2): return cv2.GaussianBlur(m.astype(np.float32), (0, 0), s)[..., None]
HEADS = [(1937, 930), (2389, 930), (2720 + 144, 934)]
head = np.zeros((H, W), bool)
for cx, cy in HEADS: head |= ((xx - cx) / 57) ** 2 + ((yy - cy) / 69) ** 2 < 1
B = A.copy()
# 벽: 모니터 셋을 지운다 — 모니터 사이 빈 벽(x 1096)의 세로 색을 이어 쓴다
wall = A[:, int(1093 * k):int(1100 * k)].mean(1); rng = np.random.default_rng(1); grain = cv2.GaussianBlur(rng.normal(0, 3, (H, W)).astype(np.float32), (0, 0), .8)[..., None]
top = A[int(300 * k), :].copy(); shade = cv2.GaussianBlur((top.mean(1) / top[int(1096 * k)].mean())[None], (0, 0), 30)[0]
desk0 = 921; m = (xx > 895 * k) & (xx < 1521 * k) & (yy > 312 * k) & (yy < desk0) & ~head; f = soft(m); B = B * (1 - f) + (wall[:, None] * shade[None, :, None] + grain) * f
# 책상: 모니터 받침을 지운다
prof = A[:, 2160:2184].mean(1); P = prof[:, None] + grain * .6
for x0, x1 in ((1838, 2052), (2262, 2494), (2690, 2905)): m = (xx > x0) & (xx < x1) & (yy >= desk0 - 1) & (yy < 984) & ~head; f = soft(m); B = B * (1 - f) + P * f
def screen(img, src, x0, y0, x1, y1, bez=9):      # 모니터(테두리 · 화면 · 살짝 번진 빛)
    g = np.zeros((H, W), np.float32); cv2.rectangle(g, (x0 - 6, y0 + 4), (x1 + 6, y1 + 16), 1, -1); g = cv2.GaussianBlur(g, (0, 0), 16)[..., None] * .45; img = img * (1 - g)
    im = Image.fromarray(img.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); d.rounded_rectangle((x0 - bez, y0 - bez, x1 + bez, y1 + bez + 4), 9, fill=(17, 18, 22)); d.line((x0 - bez + 6, y0 - bez + 1, x1 + bez - 6, y0 - bez + 1), fill=(92, 96, 108), width=2)
    im.paste(Image.open(src).convert('RGB').resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0)); return np.array(im).astype(np.float32)
def keephead(img, ref):  f = soft(head & (yy > 862), 1.0); return img * (1 - f) + ref * f
def out(img, x0, y0, w, name): h = round(w / 1.2736); a = Image.fromarray(img[y0:y0 + h, x0:x0 + w].clip(0, 255).astype(np.uint8)).resize((1080, 848), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 60, 2)); a.save(M + 'firstin-s-st-%s-%s.webp' % (name, V), quality=90); a.save(D + '/st-%s.png' % name)
# 1단계: 혼자 온라인 강의를 듣는다(머리에 헤드셋)
C = B.copy(); m = (xx > 1900) & (xx < 2160) & (yy >= desk0) & (yy < 1150); f = soft(m); C = C * (1 - f) + P * f; m = (xx > 1900) & (xx < 2200) & (yy > 800) & (yy < desk0); f = soft(m); C = C * (1 - f) + (wall[:, None] + grain) * f
m = (xx > 2618) & (xx < 2760) & (yy >= desk0) & (yy < 1150); f = soft(m); C = C * (1 - f) + P * f
st = np.zeros((H, W), np.float32); cv2.ellipse(st, (2389, 950), (118, 17), 0, 0, 360, 1, -1); f = soft(st > 0) * soft(~head, 1); C = C * (1 - f) + np.float32([38, 40, 46]) * f
C = screen(C, D + '/cyber.png', 2140, 590, 2658, 894); C = keephead(C, A)
im = Image.fromarray(C.clip(0, 255).astype(np.uint8)); L = Image.new('RGBA', (W * 2 // 8, 600), 0); Z = 4; L = Image.new('RGBA', (220 * Z, 200 * Z), 0); d = ImageDraw.Draw(L); q = lambda *v: tuple(int(a * Z) for a in v)
d.arc(q(44, 26, 176, 168), 188, 352, fill=(30, 32, 38, 255), width=11 * Z); d.arc(q(47, 29, 173, 165), 200, 300, fill=(120, 126, 140, 255), width=3 * Z)
for s, x in ((1, 38), (-1, 160)): d.rounded_rectangle(q(x, 82, x + 22, 128), 9 * Z, fill=(26, 28, 34, 255)); d.rounded_rectangle(q(x + (2 if s > 0 else 13), 90, x + (9 if s > 0 else 20), 120), 3 * Z, fill=(240, 106, 26, 255))
L = L.resize((220, 200), Image.LANCZOS); im.paste(L, (2389 - 110, 930 - 95), L); out(np.array(im).astype(np.float32), 2052, 572, 690, 'cyber')
# 2단계: 강의실 — 큰 화면 앞에 강사, 앞을 보고 앉은 소방관 셋
E = screen(B.copy(), D + '/class.png', 2086, 262, 2946, 746, 11); ins = Image.open(M + 'iso/fig-mobile-c.png').convert('RGBA'); s = 1.36; ins = ins.resize((round(ins.width * s), round(ins.height * s)), Image.LANCZOS); im = Image.fromarray(E.clip(0, 255).astype(np.uint8))
sh = Image.new('L', im.size, 0); sh.paste(ins.getchannel('A').point(lambda v: v // 2), (1772 + 12, 436 + 8)); sh = sh.filter(ImageFilter.GaussianBlur(14)); im = Image.composite(Image.new('RGB', im.size, (8, 14, 34)), im, sh); im.paste(ins, (1772, 436), ins); E2 = np.array(im).astype(np.float32)
f = soft((yy >= desk0) | head, .9); E2 = E2 * (1 - f) + B * f; f = soft(head & (yy > 862), 1.); E2 = E2 * (1 - f) + A * f; out(E2, 1738, 196, 1326, 'class')
# 3단계: 평가실에서 화면을 보며 무전
out(A, 440, 196, 1160, 'exam')
