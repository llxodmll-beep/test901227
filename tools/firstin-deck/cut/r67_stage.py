"""17쪽 지표 열세 개의 그림을 한 기준으로(2026-12-28 사용자 요청 「밸런스를 맞춰줘」).
기준: 같은 무대(남회색 벽 + 바닥, 모서리 10) · 사람은 상반신으로 크게(아래 끝에서 자름) · 차와 건물은 같은 바닥선 · 전파는 주황 세 줄 · 칸을 가득.
10점 · 7점 = 화면 230×82(세 배로 뽑음), 5점 = 231×70. 쓰는 법: python3 r67_stage.py <indic3d.py · r67_patrol.py 로 뽑은 폴더(patrol.png)> [시험 그림]"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
import cv2, numpy as np
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/'); R3 = sys.argv[1] + '/'; K = 3; W = 690; H = 246; Q = 3
def tr(a): return a.crop(a.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox())
def cut(p, box=None): a = Image.open(p).convert('RGBA'); return tr(a.crop(box) if box else a)
def fit(a, h=None, w=None): k = h / a.height if h else w / a.width; return a.resize((round(a.width * k), round(a.height * k)), Image.LANCZOS)
def flip(a): return a.transpose(Image.FLIP_LEFT_RIGHT)
def stage(h):
    z = Image.new('RGBA', (W, h)); d = ImageDraw.Draw(z); g = round(h * .74)
    for y in range(h):
        t = y / g if y < g else (y - g) / (h - g); a, b = ((62, 80, 122), (92, 112, 156)) if y < g else ((52, 62, 88), (38, 47, 70))
        d.line([(0, y), (W, y)], fill=tuple(round(p + (q - p) * t) for p, q in zip(a, b)) + (255,))
    d.line([(0, g), (W, g)], fill=(128, 146, 184, 255), width=2); return z
def glow(z, a, x, y, c, r, k):      # 물건 뒤의 빛 또는 그림자
    al = Image.new('L', z.size); al.paste(a.getchannel('A'), (round(x), round(y))); al = al.filter(ImageFilter.GaussianBlur(r)).point(lambda v: min(255, int(v * k))); l = Image.new('RGBA', z.size, c + (0,)); l.putalpha(al); z.alpha_composite(l)
def put(z, a, x, y):
    glow(z, a, x + 5, y + 4, (10, 16, 32), 7, .55); l = Image.new('RGBA', z.size); l.paste(a, (round(x), round(y))); z.alpha_composite(l)
def car(z, a, x, base):             # 바닥 그림자와 함께 바닥선에
    l = Image.new('RGBA', z.size); ImageDraw.Draw(l).ellipse([x + a.width * .03, base - 9, x + a.width * .97, base + 9], fill=(8, 12, 24, 190)); z.alpha_composite(l.filter(ImageFilter.GaussianBlur(5))); l = Image.new('RGBA', z.size); l.paste(a, (round(x), round(base - a.height))); z.alpha_composite(l)
def waves(z, cx, cy, a0, a1, rs=(26, 48, 70), w=10, c=(255, 150, 60)):
    l = Image.new('RGBA', (z.width * Q, z.height * Q)); d = ImageDraw.Draw(l)
    for k, r in enumerate(rs): d.arc([(cx - r) * Q, (cy - r) * Q, (cx + r) * Q, (cy + r) * Q], a0, a1, fill=c + (255 - 40 * k,), width=w * Q)
    z.alpha_composite(l.resize(z.size, Image.LANCZOS))
def bust(p, frac, w):               # 위에서 frac 만큼(상반신), 폭 w
    a = cut(p); return fit(a.crop((0, 0, a.width, round(a.height * frac))), w=w)
def mobile():                       # 기동복 평가자: 레퍼런스 원본(objz-p-mobile.jpg)에서 상반신만 오린다
    a = cv2.imread(M + 'iso/objz-p-mobile.jpg')[:420]; g = np.full(a.shape[:2], cv2.GC_PR_BGD, np.uint8); g[20:345, 45:265] = cv2.GC_PR_FGD; g[150:330, 95:222] = cv2.GC_FGD; g[40:92, 135:178] = cv2.GC_FGD
    cv2.grabCut(a, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_MASK); al = np.where((g == 1) | (g == 3), 255, 0).astype(np.uint8); al = cv2.GaussianBlur(cv2.erode(al, np.ones((3, 3), np.uint8)), (0, 0), .8)
    return tr(Image.fromarray(np.dstack([cv2.cvtColor(a, cv2.COLOR_BGR2RGB), al])[:300]))
def say(z, cx, cy, t, c, d):        # 말풍선(꼬리 d = -1 왼쪽 · 1 오른쪽)
    l = Image.new('RGBA', (z.width * Q, z.height * Q)); g = ImageDraw.Draw(l); b = lambda *v: [k * Q for k in v]; g.polygon([(k * Q, j * Q) for k, j in ((cx + d * 20, cy + 26), (cx + d * 62, cy + 62), (cx + d * 48, cy + 6))], fill=c + (255,)); g.rounded_rectangle(b(cx - 56, cy - 42, cx + 56, cy + 42), 26 * Q, fill=c + (255,))
    g.text((cx * Q, cy * Q), t, font=ImageFont.truetype(M + '../../.claude/skills/bookforge/assets/fonts/Pretendard-Black.ttf', 60 * Q), fill=(255, 255, 255, 255), anchor='mm'); l = l.resize(z.size, Image.LANCZOS); glow(z, l, 4, 4, (10, 16, 32), 6, .5); z.alpha_composite(l)
def done(z):
    m = Image.new('L', (z.width * 4, z.height * 4)); ImageDraw.Draw(m).rounded_rectangle([0, 0, m.width - 1, m.height - 1], 30 * 4, fill=255); z.putalpha(m.resize(z.size, Image.LANCZOS)); return z
SAY, PTL, PTR, SEN = 'iso/fig-cmdr-c-u.png', 'iso/fig-cmdr-point-l-u.webp', 'iso/fig-cmdr-point-u.webp', 'iso/fig-senior-listen.webp'
# ── 10점 ──
def assess():       # 최초 상황평가 및 보고: 불난 건물을 보며 무전 보고
    z = stage(H); b = cut(M + 'firstin-s-how-villa.webp'); b = fit(b.crop((0, 0, b.width, round(b.height * .74))), w=300); put(z, b, 22, H - b.height); a = bust(M + SAY, .40, 235); put(z, a, 385, 8); waves(z, 598, 40, -55, 55); return z
def tactic():       # 전술 우선순위 관리 및 대응: 불길에 방수
    z = stage(H); f = fit(cut(M + 'iso/fig-flame-loop.webp', (0, 0, 390, 358)), h=214); glow(z, f, 14, 26, (255, 120, 20), 26, .55); l = Image.new('RGBA', z.size); l.paste(f, (14, 26)); z.alpha_composite(l)
    t = fit(cut(M + 'firstin-s-team2.png'), w=352); x = 330; y = H - 6 - t.height; s = Image.new('RGBA', z.size); d = ImageDraw.Draw(s); nx, ny = x + 6, y + t.height * .47
    d.polygon([(nx, ny - 6), (nx, ny + 6), (150, ny + 6), (138, ny - 26)], fill=(222, 240, 255, 235)); s = s.filter(ImageFilter.GaussianBlur(2.4)); m = Image.new('RGBA', z.size); ImageDraw.Draw(m).ellipse([96, ny - 62, 196, ny + 34], fill=(226, 241, 255, 170)); z.alpha_composite(m.filter(ImageFilter.GaussianBlur(14))); z.alpha_composite(s); put(z, t, x, y); return z
def order():        # 출동대 임무 지시: 지휘관이 가리키고 진압 · 구조대원이 듣는다
    z = stage(H); c = bust(M + 'iso/fig-crew-c.png', .50, 215); r = bust(M + 'iso/fig-rescue-c.png', .50, 200); put(z, r, 500, 18); put(z, c, 360, 14); a = bust(M + PTL, .52, 400); put(z, a, 6, 4); return z
def rescue():       # 인명구조 적절성 및 대원 안전관리: 부축해 구급차로
    z = stage(H); v = fit(cut(M + 'firstin-s-side-amb-a.webp'), w=390); car(z, v, 288, H - 24); a = fit(cut(M + 'iso/s-aid-1.png'), h=234); put(z, a, 34, 6); return z
def ask():          # 평가 전반에 관한 사항(질의응답): 평가관이 묻고 평가자(기동복)가 답한다
    z = stage(H); a = bust(M + 'iso/s-sit-eval-front-b.webp', .56, 292); q = a.getchannel('A'); a = ImageEnhance.Brightness(a.convert('RGB')).enhance(1.22).convert('RGBA'); a.putalpha(q); put(z, a, 8, 6); b = fit(mobile(), w=236); put(z, b, 446, 10); say(z, 326, 62, 'Q', (238, 104, 28), -1); say(z, 404, 152, 'A', (22, 136, 148), 1); return z
# ── 7점 ──
def info():
    z = stage(H); t = fit(cut(R3 + 'term.png'), h=238); put(z, t, 16, 6); p = fit(cut(M + 'firstin-s-side-pump-a.webp'), w=352); car(z, p, 326, H - 22); waves(z, 612, 70, -140, -40, (22, 42, 62)); return z
def water():
    z = stage(H); t = fit(cut(M + 'firstin-s-side-tank-a.webp'), w=486); h = fit(cut(R3 + 'hyd.png'), w=196); put(z, h, 196 - h.width + 14, H - 20 - h.height); car(z, t, 196, H - 22); return z
def risk():
    z = stage(H); m = cut(M + 'firstin-s-monl2.webp'); m = fit(m.crop((0, 0, m.width, round(m.width * .655))), h=230); put(z, m, W - m.width - 14, 8); d = fit(cut(M + 'iso/s-drone2-e.png'), w=292); put(z, d, 12, 30); waves(z, 252, 196, -40, 40, (20, 40, 60)); return z
def radio():        # 효율적 의사 소통 및 무전통제: 무전기 → 무전받는 대원
    z = stage(H); a = fit(tr(cut(R3 + 'radio.png').rotate(8, Image.BICUBIC, True)), h=330); glow(z, a, 96, 6, (180, 204, 248), 9, .55); put(z, a, 96, 6)
    b = bust(M + 'iso/s-stand-radio-front-b.webp', .36, 250); q = b.getchannel('A'); b = ImageEnhance.Brightness(b.convert('RGB')).enhance(1.1).convert('RGBA'); b.putalpha(q); put(z, b, 392, 8); waves(z, 262, 78, -42, 42, (24, 48, 72)); return z
def hand():
    z = stage(H); b = bust(M + SEN, .46, 250); a = bust(M + PTR, .50, 330); put(z, b, 420, 6); put(z, a, 60, 6); return z
# ── 5점 ──
H5 = 210
def claim():        # 지휘권 선언: 도착한 펌프차 앞에서 무전으로 선언
    z = stage(H5); p = fit(cut(M + 'firstin-s-side-pump-a.webp'), w=378); car(z, p, 18, H5 - 16); a = bust(M + 'firstin-s-key-say-u.webp', .9, 250); put(z, a, 408, 4); return z
def plan():         # 전략 결정: 공격 · 방어 갈림길
    z = stage(H5); v = cut(M + 'firstin-s-how-villa.webp'); v = fit(v.crop((0, 0, v.width, round(v.height * .6))), w=300); put(z, v, 62, H5 - v.height); s = fit(cut(R3 + 'sign.png'), h=262); put(z, s, 384, 6); return z
def more():         # 추가 자원 요청: 소방력(고가사다리차) · 유관기관(경찰)
    z = stage(H5); a = fit(cut(M + 'firstin-s-side-tank-a.webp'), w=392); car(z, a, 8, H5 - 34); p = fit(cut(R3 + 'patrol.png'), w=296); car(z, p, 388, H5 - 6); return z
SET = dict(ten=(assess, tactic, order, rescue, ask), seven=(info, water, risk, radio, hand), five=(claim, plan, more))
if __name__ == '__main__':
    t = Image.new('RGB', (1500, 1330), (17, 24, 42))
    for c, k in enumerate(SET):
        for i, f in enumerate(SET[k]):
            z = done(f()); z.save(M + 'firstin-s-ind-%s-b.webp' % f.__name__, quality=93, method=6); s = z if c < 2 else z; s = s.resize((round(z.width * .7), round(z.height * .7)), Image.LANCZOS); t.paste(s, (10 + c * 497, 10 + i * 180), s); q = z.resize((round(z.width / 3), round(z.height / 3)), Image.LANCZOS); t.paste(q, (10 + c * 497 + (i % 2) * 240, 930 + i // 2 * 95), q)
    if len(sys.argv) > 2: t.save(sys.argv[2], quality=94)
