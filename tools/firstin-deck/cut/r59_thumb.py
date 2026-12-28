"""해설 쪽(ex-*) 도식 칸에 넣는 작은 장면 그림(2026-12-28 사용자 요청 「다음 페이지들도 이어서 업그레이드」).
앞 장면 쪽을 글자 없이 찍은 화면(SHOT=폴더, <장>_<클릭>.jpg, 3840×2160)과 미니어처 조각에서 잘라 만든다.
한 이름에 두 비율: firstin-s-dx-<이름>-s(1:1 옆 그림) · -t(2.3:1 위 그림). 좌표는 1920×1080 기준 (가운데 x, y, 폭)."""
import os, sys
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/'); SH = os.environ.get('SHOT', '')
V = 'a'
_c = {}


def op(n):
    if n not in _c: _c[n] = Image.open((SH + '/' if n[0].isdigit() else M + 'firstin-') + n).convert('RGBA')
    return _c[n]


def crop(n, cx, cy, w, ar, W=1920):
    a = op(n); k = a.width / W; w *= k; h = w / ar; x = min(max(0, cx * k - w / 2), max(0, a.width - w)); y = min(max(0, cy * k - h / 2), max(0, a.height - h))
    return a.crop((int(x), int(y), int(x + w), int(y + h)))


# 이름: s=(파일, x, y, 폭) / t=(…) / 조각 얹기 add=[(조각, 가로 가운데 0~1, 아래 0~1, 높이 비율)]
BG = '24_0.jpg'
D = {
 'cab': dict(s=('21_2.jpg', 760, 860, 470), t=('21_2.jpg', 760, 850, 760)),
 'bld': dict(s=('24_0.jpg', 850, 400, 560), t=('24_0.jpg', 850, 380, 800)),
 'ctl': dict(s=('g-control3-nt-k.webp', 1050, 1010, 820), t=('g-control3-nt-k.webp', 930, 900, 1330)),
 'pump': dict(s=('35_1.jpg', 790, 680, 300), t=('35_1.jpg', 790, 675, 420)),
 'say': dict(bg=(BG, 1300, 350, 700), add=[('s-key-say-u.webp', .5, 1.06, .98)]),
 'do': dict(bg=(BG, 500, 300, 700), add=[('s-key-do-u.webp', .52, 1.06, .92)]),
 'who': dict(bg=(BG, 500, 300, 700), add=[('iso/fig-cmdr-b-u-k', .5, 1.9, 1.75)]),
 'run': dict(bg=(BG, 1300, 560, 500), add=[('iso/fig-cmdr-run1-u', .5, 1.0, .94)]),
 'pin': dict(s=('26_3.jpg', 512, 620, 300), t=('26_3.jpg', 512, 610, 420)),
 'use': dict(bg=(BG, 1200, 300, 700), add=[('s-how-sing', .5, .98, .92)]),
 'lay': dict(s=('26_0.jpg', 700, 480, 900), t=('26_0.jpg', 700, 480, 1000)),
 'vic': dict(s=('24_2.jpg', 838, 258, 190), t=('24_2.jpg', 838, 258, 270)),
 'fire': dict(s=('24_2.jpg', 848, 372, 230), t=('24_2.jpg', 848, 366, 330)),
 'res': dict(s=('35_5.jpg', 880, 580, 640), t=('35_5.jpg', 880, 590, 720)),
 'act': dict(s=('43_1.jpg', 850, 385, 270), t=('43_1.jpg', 770, 390, 560)),
 'sky': dict(s=('24_0.jpg', 960, 160, 420), t=('24_0.jpg', 960, 150, 520)),
 'go': dict(s=('29_2.jpg', 760, 620, 420), t=('29_2.jpg', 830, 590, 720)),
 'def': dict(s=('37_2.jpg', 980, 480, 400), t=('37_2.jpg', 980, 480, 520)),
 'ball': dict(s=('29_4.jpg', 400, 400, 560), t=('29_4.jpg', 390, 440, 740)),
 'hot': dict(s=('29_1.jpg', 330, 330, 560), t=('29_1.jpg', 390, 440, 720)),
 'hyd': dict(s=('35_5.jpg', 230, 200, 420), t=('35_5.jpg', 330, 180, 290)),
 'down': dict(s=('29_4.jpg', 940, 700, 480), t=('29_4.jpg', 940, 720, 640)),
 'crew': dict(s=('s-lens-atk-w-u.webp', 860, 830, 1240), t=('s-lens-atk-w-u.webp', 890, 500, 1300)),
 'out': dict(s=('46_1.jpg', 805, 570, 230), t=('46_1.jpg', 810, 575, 330)),
 'all': dict(s=('43_3.jpg', 960, 690, 280), t=('43_3.jpg', 940, 690, 400)),
 'resc': dict(s=('43_1.jpg', 730, 170, 270), t=('43_1.jpg', 740, 175, 380)),
 'burn': dict(s=('46_0.jpg', 800, 330, 460), t=('46_0.jpg', 800, 300, 560)),
 'env': dict(s=('24_0.jpg', 900, 800, 460), t=('24_0.jpg', 960, 800, 620)),
 'cut': dict(s=('43_1.jpg', 700, 330, 560), t=('43_1.jpg', 700, 300, 900)),
 'door': dict(s=('35_1.jpg', 590, 640, 260), t=('35_1.jpg', 590, 640, 340)),
 'near': dict(s=('35_3.jpg', 430, 740, 260), t=('35_3.jpg', 435, 788, 380)),
 'far': dict(s=('35_6.jpg', 1240, 330, 330), t=('35_6.jpg', 1240, 330, 460)),
 'stage': dict(s=('35_2.jpg', 1213, 938, 220), t=('35_2.jpg', 1217, 956, 440)),      # 자원대기소 새 자리(35쪽 파란 원 · 3번 핀, 2026-12-28)
 'face': dict(s=('26_2.jpg', 1020, 480, 700), t=('26_2.jpg', 1020, 520, 900)),
 'lead': dict(s=('37_1.jpg', 480, 770, 260), t=('37_1.jpg', 500, 760, 360)),
 'ev': dict(s=('s-ch-ev5.webp', 960, 1000, 1700), t=('s-ch-ev5.webp', 960, 1150, 1900)),
 'lad': dict(s=('43_2.jpg', 960, 560, 300), t=('43_2.jpg', 960, 560, 420)),
 'rit': dict(s=('g-ex-safety-k.webp', 550, 560, 420), t=('g-ex-safety-k.webp', 550, 560, 560)),
 'pole2': dict(bg=(BG, 1300, 350, 700), add=[('s-prop-elec-b', .5, 1.0, 1.0)]),
 'gas2': dict(bg=(BG, 500, 300, 700), add=[('s-prop-gas-b', .5, .99, .92)]),
 'crack': dict(s=('24_2.jpg', 960, 470, 200), t=('24_2.jpg', 930, 470, 300), fx='crack'),
 'fall': dict(s=('24_2.jpg', 960, 400, 220), t=('24_2.jpg', 950, 400, 330), fx='fall'),
 'pair': dict(s=('48_3.jpg', 1010, 690, 260), t=('48_3.jpg', 1020, 690, 380)),
 'mon': dict(s=('46_1.jpg', 680, 660, 220), t=('46_1.jpg', 690, 660, 320)),
 'exam': dict(s=('g-evalroom3-nt-k.webp', 620, 560, 640), t=('g-evalroom3-nt-k.webp', 560, 520, 940)),
 'judge': dict(s=('g-evalroom3-nt-k.webp', 1340, 600, 640), t=('g-evalroom3-nt-k.webp', 1380, 580, 860)),
}


def cut(n):
    for e in ('', '.webp', '.png'):
        for p in ('firstin-', ''):
            f = M + p + n + e
            if os.path.isfile(f): return Image.open(f).convert('RGBA')
    raise SystemExit('없음 ' + n)


def fx(a, k):
    import random; R = random.Random(7); W, H = a.size; o = a.copy(); z = Image.new('RGBA', (W * 2, H * 2)); g = ImageDraw.Draw(z)
    if k.startswith('crack'):      # 벽을 가로지르는 갈라짐(굵은 줄기 하나 + 잔가지)
        def go(x, y, dx, dy, w, n):
            for i in range(n):
                nx, ny = x + dx * R.uniform(.6, 1.3) + R.uniform(-9, 9), y + dy * R.uniform(.6, 1.3) + R.uniform(-9, 9)
                g.line((x + 3, y + 3, nx + 3, ny + 3), fill=(255, 226, 226, 150), width=round(w)); g.line((x, y, nx, ny), fill=(24, 14, 24, 255), width=max(2, round(w)))
                if w > 5 and R.random() < .42: go(nx, ny, R.choice((-1, 1)) * R.uniform(14, 30), R.uniform(8, 24), w * .45, R.randint(3, 6))
                x, y = nx, ny; w = max(2, w * .965)
        go(W * .72, 0, W * .02, H * .075, 15, 32)
        if k == 'crack': go(W * 1.42, H * 2, W * .012, -H * .07, 10, 20)
        a.alpha_composite(z.resize((W, H), Image.LANCZOS))
    else:      # 외장재가 떨어진 자국 + 아래로 떨어지는 조각
        c = cut('s-scar-b'); c = c.crop((round(c.width * .04), round(c.height * .22), c.width, c.height)); c = c.crop(c.getchannel('A').point(lambda v: 255 if v > 60 else 0).getbbox()); h = H * .86; c = c.resize((round(c.width * h / c.height), round(h)), Image.LANCZOS); cx = round(W * .3 - c.width / 2); a.alpha_composite(c, (max(0, cx), 4))
        for i in range(9):
            x, y, r = W * 2 * R.uniform(.5, .9), H * 2 * R.uniform(.12, .92), R.uniform(16, 44); P = [(x + r * R.uniform(-1, 1), y + r * R.uniform(-1, 1)) for _ in range(4)]; P = sorted(P, key=lambda p: __import__('math').atan2(p[1] - y, p[0] - x))
            g.line((x, y - r * 4, x, y - r), fill=(255, 255, 255, 70), width=5); g.polygon([(p[0] + 5, p[1] + 6) for p in P], fill=(40, 26, 40, 255)); g.polygon(P, fill=(205, 176, 190, 255))
        a.alpha_composite(z.resize((W, H), Image.LANCZOS))
    # 벽(분홍빛 면)에만 남긴다 — 창 · 문 · 나무 위로 지나가지 않게
    r, g_, b, _ = o.split(); m = Image.new('L', a.size); m.putdata([255 if p > 168 and q > 110 and t > 118 and p > q + 14 else 0 for p, q, t in zip(r.getdata(), g_.getdata(), b.getdata())])
    m = m.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8)) if k.startswith('crack') else Image.new('L', a.size, 255)
    return Image.composite(a, o, m)


def make(n, form):
    if n == 'both':      # 공격과 방어를 비스듬히 나눠 한 칸에
        a, b = make('act', form), make('def', form); W, H = a.size; m = Image.new('L', (W, H)); ImageDraw.Draw(m).polygon([(W * .56, 0), (W, 0), (W, H), (W * .44, H)], fill=255); a = Image.composite(b, a, m); ImageDraw.Draw(a).line((W * .56, 0, W * .44, H), fill=(255, 255, 255), width=5); return a
    d = D[n]; ar, W, H = (1, 300, 300) if form == 's' else (2.3, 598, 260)
    if form in d: a = crop(*d[form], ar).resize((W, H), Image.LANCZOS)
    else:
        a = crop(*d['bg'], ar).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(5)); a = Image.blend(a, Image.new('RGBA', a.size, (16, 24, 48, 255)), .42)
        for q, cx, by, hh in d['add']:
            c = cut(q); c = c.crop(c.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()); h = H * hh; k = min(h / c.height, W * 1.02 / c.width); c = c.resize((round(c.width * k), round(c.height * k)), Image.LANCZOS)
            if c.height < h * .99 and by <= 1.1: by = min(by, 1.02)
            a.alpha_composite(c, (max(0, round(W * cx - c.width / 2)), 0) if 0 else (0, 0)) if 0 else a.paste(c, (round(W * cx - c.width / 2), round(H * by - c.height)), c)
    if d.get('fx'): a = fx(a, d['fx'])
    bg = Image.new('RGBA', a.size, (13, 20, 40, 255)); bg.alpha_composite(a); return ImageEnhance.Color(bg.convert('RGB')).enhance(1.08)


# 화면을 채우는 큰 그림(가로) — 클릭 한 번에 한 묶음씩 크게 보여 주는 해설 쪽(gen.py 의 STAGE, 2026-12-28). -g = 1.42:1(여섯 칸) · -h = 2.1:1(네 칸)
# f(칸 모양) → (가로/세로, 그림 폭). g·h = 30쪽, i = 두 칸 줄(549×282), j = 세 칸 줄(360×282), k = 한 줄 세 칸(360×600)
WIDE = {
 'g': (1.42, 724, {'ball': ('29_4.jpg', 300, 400, 560), 'crack': ('24_2.jpg', 905, 395, 215), 'hot': ('29_1.jpg', 345, 455, 470), 'hyd': ('35_5.jpg', 365, 185, 215), 'down': ('29_4.jpg', 980, 680, 620), 'def': ('37_2.jpg', 960, 510, 560)}),
 'h': (2.1, 1100, {'crew': ('s-lens-atk-w-u.webp', 760, 560, 1500), 'out': ('46_1.jpg', 870, 556, 290), 'all': ('g-ex-safety.jpg', 650 * 1.92, 552 * 1.92, 580 * 1.92), 'say': None}),
 'i': (1.95, 1100, {'resc': ('43_1.jpg', 740, 172, 340), 'cut': ('43_1.jpg', 720, 300, 760), 'door': ('35_2b.jpg', 628, 588, 340), 'near': ('35_2b.jpg', 445, 716, 420), 'stage': ('35_2b.jpg', 1217, 920, 380), 'def': ('37_2.jpg', 960, 510, 620),
      'fire': ('24_2.jpg', 848, 362, 300), 'face': ('26_2.jpg', 1020, 500, 820), 'act': ('43_1.jpg', 770, 392, 480), 'lead': ('37_1.jpg', 495, 762, 330), 'vic': ('24_2.jpg', 838, 254, 240), 'res': ('35_5.jpg', 880, 590, 640), 'ev': ('s-ch-ev5.webp', 960, 1150, 1800), 'ball': ('29_4.jpg', 330, 430, 640), 'crack': ('24_2.jpg', 905, 405, 260)}),
 'j': (1.28, 724, {'def': ('37_2.jpg', 960, 510, 520), 'burn': ('46_0.jpg', 800, 310, 480), 'env': ('24_0.jpg', 930, 800, 520), 'go': ('29_2.jpg', 790, 610, 540), 'act': ('43_1.jpg', 790, 392, 360), 'fall': ('41_5.jpg', 512, 700, 290), 'pole2': ('auto',), 'gas2': ('auto',)}),
 'k': (.6, 724, {'pin': ('26_3.jpg', 512, 600, 240), 'run': ('auto',), 'go': ('29_2.jpg', 700, 612, 275)}),
}


def sides4(out):      # 27쪽 방면 넷 — 26쪽 드론 영상에서(r68_sizeup.py 와 같은 자리, 넓은 판)
    import cv2
    v = cv2.VideoCapture(M + 'firstin-v-orbit-g.mp4'); L = []
    for n, t, cx, cy, w in (('A', .3, 1040, 575, 900), ('B', 3.4, 960, 575, 900), ('C', 7.6, 880, 560, 940), ('D', 13.2, 960, 540, 940)):
        v.set(cv2.CAP_PROP_POS_MSEC, t * 1000); f = v.read()[1]; a = Image.fromarray(f[..., ::-1]); k = a.width / 1920; w *= k; h = w / 1.95; x = min(max(0, cx * k - w / 2), a.width - w); y = min(max(0, cy * k - h / 2), a.height - h)
        a = ImageEnhance.Color(a.crop((round(x), round(y), round(x + w), round(y + h))).resize((1100, 564), Image.LANCZOS)).enhance(1.08); a.save(out + 'firstin-s-dx-side%s-i%s.webp' % (n, V), quality=84, method=6); L.append(a)
    return L


def wide(n, f):
    ar, W, Q = WIDE[f]; H = round(W / ar)
    if Q[n] is None:      # 무전하는 지휘관(상반신)
        a = crop(BG, 1300, 350, 700, ar).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(9)); a = Image.blend(a, Image.new('RGBA', a.size, (16, 24, 48, 255)), .35); c = cut('s-key-say-u.webp'); c = c.crop(c.getbbox()); k = H * 1.12 / c.height; c = c.resize((round(c.width * k), round(c.height * k)), Image.LANCZOS); a.paste(c, ((W - c.width) // 2, round(H * .05)), c)
    elif Q[n][0] == 'auto':      # 흐린 배경 + 조각 하나
        d = D[n]; a = crop(*d['bg'], ar).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(8)); a = Image.blend(a, Image.new('RGBA', a.size, (16, 24, 48, 255)), .42); q = d['add'][0][0]; c = cut(q); c = c.crop(c.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()); k = min(H * .9 / c.height, W * .84 / c.width); c = c.resize((round(c.width * k), round(c.height * k)), Image.LANCZOS); a.paste(c, ((W - c.width) // 2, H - c.height - round(H * (.03 if ar > 1 else .14))), c)
    else: a = crop(*Q[n], ar).resize((W, H), Image.LANCZOS)
    if n == 'crack': a = fx(a, 'crack1')
    return ImageEnhance.Color(a.convert('RGB')).enhance(1.08)


# 화면을 채우는 큰 그림(세로) — 30쪽 견본: 이름 → (파일, x, y, 폭) · 비율은 폭/높이
BIG = {
 'act': (('43_1.jpg', 770, 330, 360), .74), 'def': (('37_2.jpg', 975, 520, 400), .74),
 'ball': (('29_4.jpg', 330, 440, 330), .49), 'crack': (('24_2.jpg', 905, 440, 150), .49), 'hot': (('29_1.jpg', 330, 420, 330), .49), 'hyd': (('35_5.jpg', 375, 200, 200), .49), 'down': (('29_4.jpg', 1000, 640, 360), .49),
 'crew': (('s-lens-atk-w-u.webp', 620, 700, 900), .6), 'out': (('46_1.jpg', 805, 590, 180), .6), 'all': (('43_3.jpg', 930, 700, 220), .6),
}


def big(n):
    if n == 'say':
        a = crop(BG, 1300, 350, 400, .6).resize((600, 1000), Image.LANCZOS).filter(ImageFilter.GaussianBlur(9)); a = Image.blend(a, Image.new('RGBA', a.size, (16, 24, 48, 255)), .35); c = cut('s-key-say-u.webp'); c = c.crop(c.getbbox()); k = 640 / c.width; c = c.resize((640, round(c.height * k)), Image.LANCZOS); a.paste(c, (-10, 1000 - c.height - 60), c); return a.convert('RGB')
    if n == 'both':
        a, b = big('act'), big('def'); W, H = a.size; m = Image.new('L', (W, H)); ImageDraw.Draw(m).polygon([(W * .72, 0), (W, 0), (W, H), (W * .28, H)], fill=255); a = Image.composite(b, a, m); ImageDraw.Draw(a).line((W * .72, 0, W * .28, H), fill=(255, 255, 255), width=9); return a
    q, ar = BIG[n]; a = crop(*q, ar).resize((round(1000 * ar), 1000), Image.LANCZOS)
    if n == 'crack': a = fx(a, 'crack')
    return ImageEnhance.Color(a.convert('RGB')).enhance(1.08)


if __name__ == '__main__' and sys.argv[1:2] == ['wide']:
    J = [(n, f) for f in (sys.argv[3] if len(sys.argv) > 3 else WIDE) for n in WIDE[f][2]]; z = Image.new('RGB', (5 * 390, (len(J) + 4) // 5 * 310), (20, 20, 24)); g = ImageDraw.Draw(z)
    for i, (n, f) in enumerate(J): a = wide(n, f); a.save(os.environ['OUT'] + 'firstin-s-dx-%s-%s%s.webp' % (n, f, V), quality=84, method=6); a.thumbnail((384, 304)); z.paste(a, (i % 5 * 390, i // 5 * 310)); g.text((i % 5 * 390 + 4, i // 5 * 310 + 4), n + f, fill='yellow')
    z.save(sys.argv[2], quality=92)
elif __name__ == '__main__' and sys.argv[1:2] == ['big']:
    L = ['act', 'def', 'both', 'ball', 'crack', 'hot', 'hyd', 'down', 'crew', 'say', 'out', 'all']; z = Image.new('RGB', (12 * 300, 500))
    for i, n in enumerate(L):
        a = big(n); a.save(os.environ['OUT'] + 'firstin-s-dx-%s-b%s.webp' % (n, V), quality=84, method=6); a.thumbnail((296, 500)); z.paste(a, (i * 300, 0))
    z.save(sys.argv[2], quality=90)
elif __name__ == '__main__':
    names = sys.argv[2:] or list(D) + ['both']; z = Image.new('RGB', (7 * 290, (len(names) + 6) // 7 * 250), (20, 20, 24)); g = ImageDraw.Draw(z)
    for i, n in enumerate(names):
        x, y = i % 7 * 290, i // 7 * 250
        for f in 'st':
            a = make(n, f)
            if os.environ.get('OUT'): a.save(os.environ['OUT'] + 'firstin-s-dx-%s-%s%s.webp' % (n, f, V), quality=86, method=6)
            z.paste(a.resize((110, 110) if f == 's' else (285, 124)), (x, y + (14 if f == 's' else 126)))
        g.text((x + 120, y + 50), n, fill='yellow')
    z.save(sys.argv[1], quality=92)
