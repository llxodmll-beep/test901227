"""유관기관(경찰) 순찰차 — 우리 레퍼런스의 119 순찰차 그림(objz-v2-patrol.jpg)을 흰색 · 파랑 경찰차로 바꿔 오린다(2026-12-28).
도색은 뜻을 알아보게 단순화한 것으로 실물 규격이 아니다. 쓰는 법: python3 r67_patrol.py <저장할 png>"""
import sys, os, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/'); f = 1442 / 900
a = cv2.imread(M + 'iso/objz-v2-patrol.jpg'); h, w = a.shape[:2]; P = lambda q: (np.array(q, float) * f).round().astype(np.int32)
hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); H, Sa, V = [hsv[..., i].astype(int) for i in range(3)]
# 1) 119 글자 지우기
z = np.zeros((h, w), np.uint8); cv2.fillPoly(z, [P([(188, 252), (268, 246), (268, 318), (188, 304)])], 255); red = (((H < 12) | (H > 168)) & (Sa > 60)).astype(np.uint8) * 255
b = cv2.inpaint(a, cv2.dilate(red & z, np.ones((9, 9), np.uint8)), 7, cv2.INPAINT_TELEA)
hsv = cv2.cvtColor(b, cv2.COLOR_BGR2HSV); H, Sa, V = [hsv[..., i].astype(float) for i in range(3)]; yy, xx = np.mgrid[0:h, 0:w] / f
# 2) 붉은 줄 위 노랑 → 흰색, 아래 노랑 → 파랑, 붉은 줄 → 짙은 파랑
yel = np.clip((Sa - 70) / 60, 0, 1) * ((H > 14) & (H < 36)); line = 250 + (xx - 60) * (395 - 250) / (425 - 60); low = (yy > line) & (xx < 428) & (yel > 0)
Y = V[..., None] / 255; out = b.astype(float); wht = np.dstack([np.clip(Y[..., 0] * 262, 0, 252), np.clip(Y[..., 0] * 256, 0, 249), np.clip(Y[..., 0] * 252, 0, 247)]); blu = np.dstack([Y[..., 0] * 205, Y[..., 0] * 92, Y[..., 0] * 26])
k = yel[..., None]; out = out * (1 - k) + np.where(low[..., None], blu, wht) * k
r = (np.clip((Sa - 70) / 50, 0, 1) * ((H < 12) | (H > 168)))[..., None]; st = ((np.abs(yy - line) < 34) & (xx > 58) & (xx < 432) & (yy > 235))[..., None]; out = out * (1 - r * st) + np.dstack([Y[..., 0] * 215, Y[..., 0] * 100, Y[..., 0] * 30]) * r * st
bar = ((yy < 142) & (yy > 60) & (xx > 438) & (xx < 540))[..., None]; g = out.copy(); out = out * (1 - r * bar) + g[..., ::-1] * r * bar      # 경광등 오른쪽은 파랑
o = Image.fromarray(cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB)).convert('RGBA')
# 3) 문짝에 「경찰」
F = ImageFont.truetype(os.path.join(M, '../../.claude/skills/bookforge/assets/fonts/Pretendard-Black.ttf'), 200); t = Image.new('RGBA', (440, 240)); ImageDraw.Draw(t).text((20, 10), '경찰', font=F, fill=(24, 72, 176, 255)); t = t.crop(t.getbbox())
src = np.float32([(0, 0), (t.width, 0), (t.width, t.height), (0, t.height)]); dst = np.float32([(198, 254), (272, 281), (270, 322), (196, 294)]) * f
t = cv2.warpPerspective(np.array(t), cv2.getPerspectiveTransform(src, dst), (w, h), flags=cv2.INTER_AREA); o.alpha_composite(Image.fromarray(t))
# 4) 오리기: 위는 하늘색 바탕을 빼고, 아래는 바퀴 · 범퍼를 따라
q = [(40, -5), (545, -5), (545, 122), (600, 148), (652, 206), (690, 203), (695, 244), (782, 304), (812, 332), (826, 400), (822, 462), (800, 482), (786, 498), (750, 506), (712, 500), (640, 516), (560, 526), (546, 548), (516, 566), (482, 572), (450, 560), (428, 526), (412, 478), (300, 436), (210, 402), (188, 432), (156, 440), (126, 424), (106, 388), (96, 372), (92, 352), (58, 318), (50, 200)]
m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [P(q)], 255); gc = np.where(m > 0, cv2.GC_PR_FGD, cv2.GC_BGD).astype(np.uint8); hs = cv2.cvtColor(a, cv2.COLOR_BGR2LAB).astype(int); bg = (np.abs(hs - hs[20, 20]).sum(2) < 26); gc[bg & (yy < 330) & ((xx < 70) | (yy < 60) | (xx > 700))] = cv2.GC_BGD
inn = cv2.erode(m, np.ones((61, 61), np.uint8)); gc[(inn > 0) & (yy > 150)] = cv2.GC_FGD; gc[(yy > 330) & (m > 0)] = cv2.GC_FGD
cv2.grabCut(a, gc, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK); al = np.where((gc == 1) | (gc == 3), 255, 0).astype(np.uint8); n, lb, stt, _ = cv2.connectedComponentsWithStats(al); al = np.where(lb == 1 + np.argmax(stt[1:, 4]), 255, 0).astype(np.uint8)
al = cv2.GaussianBlur(cv2.erode(al, np.ones((3, 3), np.uint8)), (0, 0), 1.1); o.putalpha(Image.fromarray(al)); o.crop(o.getbbox()).save(sys.argv[1])
