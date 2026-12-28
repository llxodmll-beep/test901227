"""44쪽 그림(2026-12-28 사용자 요청): 구조대상자 정보를 아는 사람 셋(지휘관 · 진압대원 · 구조대원) = firstin-s-who-cmdr/crew/resc-a.webp(308×252 · 154×126 칸의 두 배),
  신속동료구조팀 = firstin-s-dx-rit2-wa.webp(400×240 · 200×120 칸의 두 배): 면체를 쓰고 출입구 앞에 대기하는 두 명. SRC=<firstin-s-rescarry-sheet.png 폴더> python3 r64_who.py"""
import os, cv2, numpy as np
from PIL import Image, ImageFilter
M = os.path.dirname(os.path.abspath(__file__)) + '/../../../taestep/media/'
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import r74_emblem as EM      # 헬멧 마크 = 공식 도안(-b, 2026-12-28)
for k, f, c, sc, dx in (('cmdr', 'iso/fig-cmdr-c-u.png', (43, 127, 201), 1.10, 0), ('crew', 'iso/fig-crew-c.png', (120, 128, 142), .92, 6), ('resc', 'iso/fig-rescue-c.png', (214, 48, 58), 1.12, 0), ('ems', 'iso/fig-medic.png', (240, 130, 40), .98, 0)):
    if os.environ.get('ONLY') and k not in os.environ['ONLY'].split(','): continue
    W, H = 616, 504; yy = np.linspace(0, 1, H)[:, None, None]; bg = np.float32([[[30, 44, 74]]]) * (1 - yy) + np.float32([[[16, 25, 46]]]) * yy; bg = np.repeat(bg, W, 1); o = Image.fromarray(bg.astype(np.uint8)).convert('RGBA')
    a = EM.person(f); a = a.crop(a.getbbox()); hd = np.array(a)[:int(a.height * .12), :, 3]; hx = np.nonzero(hd.max(0) > 100)[0].mean(); a = a.resize((round(a.width * sc / 1.5), round(a.height * sc / 1.5)), Image.LANCZOS); X_ = round(W / 2 - hx * sc / 1.5 + dx * 2); o.alpha_composite(a.crop((max(0, -X_) if k == 'ems' else 0, 0, a.width, min(a.height, H - 28))), (max(0, X_), 28)); q = Image.new('RGBA', (W, 20), c + (255,)); o.paste(q, (0, H - 20)); o.convert('RGB').save(M + 'firstin-s-who-%s-b.webp' % k, quality=92)
if not os.environ.get('SRC'): sys.exit()
W, H = 400, 240; b = Image.open(M + 'firstin-g-ex-safety.jpg').convert('RGB').crop((760, 400, 1260, 700)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.2)); b = np.array(b).astype(np.float32) * np.float32([.62, .60, .74]); xx = np.linspace(0, 1, W)[None, :, None]; b *= .85 + .3 * xx; o = Image.fromarray(b.clip(0, 255).astype(np.uint8)).convert('RGBA')
s = Image.open(os.environ['SRC'] + '/firstin-s-rescarry-sheet.png').convert('RGBA').crop((0, 0, 768, 768)); a = np.array(s)
def cut(pts):
    m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(pts)], 255, cv2.LINE_AA); q = a.copy(); q[..., 3] = (q[..., 3] * (cv2.GaussianBlur(m, (0, 0), .7) / 255.)).astype(np.uint8); return Image.fromarray(q)
A = cut([(110, 120), (330, 120), (330, 300), (308, 312), (306, 430), (110, 430)]); B = cut([(516, 50), (700, 50), (700, 330), (588, 330), (588, 206), (548, 204), (516, 232)])
K = 1.06; ox, oy = -92, -92      # 왼쪽 앞 = A, 오른쪽 뒤 = B
def put(q, dx, dy, dim): q = q.resize((round(768 * K), round(768 * K)), Image.LANCZOS); r = np.array(q).astype(np.float32); r[..., :3] *= dim; q = Image.fromarray(r.clip(0, 255).astype(np.uint8)); l = Image.new('RGBA', (W, H)); l.paste(q, (round((ox + dx) * K), round((oy + dy) * K))); o.alpha_composite(l)
put(B, -262, 40, .90); put(A, 0, -22, 1.0); o.convert('RGB').save(M + 'firstin-s-dx-rit2-wa.webp', quality=92)
