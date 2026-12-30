"""15쪽 3판 배치(2026-12-30 사용자 지시: 공장이 더 넓게 보이게, 차를 뚫지 않게).
바닥 좌표(m): u = 길을 따라 안쪽으로, v = 공장 벽(0)에서 길 쪽으로. 카메라는 길 건너편에서 공장 쪽으로 TH 만큼 돌려 본다.
  python op_plan.py  → 밑그림(plan_view.png) · 위에서 본 배치도(plan_top.png). 사람 길이 차 자리와 겹치면 멈춘다."""
import math, sys
from PIL import Image, ImageDraw, ImageFont
from shapely.geometry import Polygon, LineString
SC = '/tmp/claude-0/s/181949613437/scratchpad/op3/'; W, H = 1664, 936
TH, E, VC, F, X0, HZ = math.radians(30), 4., 15.5, 900., 575., 292.; c, s = math.cos(TH), math.sin(TH)
def pr(u, v, z=0.): f = u * c + (VC - v) * s; r = u * s + (v - VC) * c; return X0 + F * r / f, HZ + F * (E - z) / f
def size(u, v): return F / (u * c + (VC - v) * s)      # 1 m = 몇 px
def rect(u0, u1, v0, v1): return [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
CAR = {'물탱크차': (rect(-1.4, 6.2, 3.5, 5.9), 3.0, (226, 92, 24)), '펌프차': (rect(7.7, 14.7, 3.5, 5.9), 3.0, (232, 100, 24)), '지휘차': (rect(17.5, 22.6, 9.0, 10.9), 2.0, (200, 30, 30)), '구조공작차': (rect(26, 33.9, 9.0, 11.4), 3.1, (236, 110, 30)), '구조버스': (rect(37.5, 44.9, 9.0, 11.3), 2.8, (240, 130, 40))}
HOSE = {'급수': [(5.6, 6.0), (6.4, 7.2), (7.8, 7.5), (8.7, 7.0), (9.1, 6.0)], '방수': [(10.6, 6.0), (11.6, 7.4), (14.5, 7.9), (17.5, 7.3), (19.6, 6.0), (20.6, 5.5)]}
PATH = {'선착대장 → 만남': [(12.9, 8.7), (10.0, 10.2), (7.6, 10.7)], '지휘대장 → 만남': [(17.9, 11.7), (14.6, 12.6), (10.9, 12.5), (8.4, 11.9)], '선착대장 → 진압대': [(7.6, 10.7), (10.2, 9.9), (14.4, 9.0), (18.2, 7.4)]}
STAND = {'조작 대원': (9.9, 6.4), '진압대 1': (20.8, 5.3), '진압대 2': (19.7, 5.7)}
for n, P in PATH.items():
    for k, (q, *_) in CAR.items():
        d = LineString(P).distance(Polygon(q))
        if d < .45: raise SystemExit(f'{n} 길이 {k} 에서 {d:.2f} m: 겹침')
    print(n, '길이 %.1f m' % LineString(P).length, '· 차와 가장 가까운 곳 %.1f m' % min(LineString(P).distance(Polygon(q)) for q, *_ in CAR.values()))
if __name__ == '__main__':
    FT = lambda z: ImageFont.truetype('/home/user/test901227/.claude/skills/bookforge/assets/fonts/Pretendard-Medium.ttf', z)
    I = Image.new('RGB', (W, H), (150, 176, 216)); D = ImageDraw.Draw(I); near = lambda P: all(u * c + (VC - v) * s > .6 for u, v, *_ in P)
    def poly(P, col, o=None): 
        if near(P): D.polygon([pr(*p) for p in P], fill=col, outline=o)
    D.rectangle((0, HZ, W, H), fill=(66, 68, 74)); U0, U1, FH = -6, 56, 7.2
    def clip(P):      # 카메라 뒤로 넘어가는 부분 자르기
        o = []; g = lambda p: p[0] * c + (VC - p[1]) * s - 1.
        for a, b in zip(P, P[1:] + P[:1]):
            A, B = g(a), g(b)
            if A > 0: o.append(a)
            if (A > 0) != (B > 0): k = A / (A - B); o.append(tuple(x + (y - x) * k for x, y in zip(a, b)))
        return o
    fl = lambda u0, u1, v0, v1, col: (lambda q: q and D.polygon([pr(*p) for p in q], fill=col))(clip([(a, b, 0) for a, b in rect(u0, u1, v0, v1)]))
    fl(U0, 160, 0, 2.6, (128, 130, 134)); fl(U0, 160, 2.6, 2.8, (190, 190, 186)); fl(-9, 160, 13.6, 13.8, (210, 210, 205)); fl(-9, 160, 14.2, 17, (128, 130, 134))
    for a in range(-6, 90, 6): fl(a, a + 3, 8.1, 8.3, (240, 186, 40))
    wall = lambda u0, u1, z0, z1, col: (lambda q: q and D.polygon([pr(*p) for p in q], fill=col))(clip([(u0, 0, z0), (u1, 0, z0), (u1, 0, z1), (u0, 0, z1)]))
    wall(60, 130, 0, 6, (120, 122, 128)); roof = clip([(U0, 0, FH), (U1, 0, FH), (U1, -8, FH + 2.6), (U0, -8, FH + 2.6)]); D.polygon([pr(*p) for p in roof], fill=(70, 92, 130)); wall(U0, U1, 0, FH, (176, 168, 158)); wall(U0, U1, 0, .9, (140, 134, 128))
    for a in (1.5, 6.2, 10.9, 15.6): wall(a, a + 3.6, 4.6, 6.2, (52, 58, 70))
    for a in (20.3, 25.0, 29.7, 34.4, 39.1): wall(a, a + 3.6, 4.6, 6.2, (250, 140, 30))
    for a in (43.8, 48.5): wall(a, a + 3.6, 4.6, 6.2, (52, 58, 70))
    wall(22.4, 29.2, 0, 4.0, (22, 22, 26)); wall(22.4, 29.2, 3.4, 4.0, (120, 124, 130)); wall(32.4, 33.5, 0, 2.2, (70, 100, 140))
    _ = I.copy(); [ImageDraw.Draw(_).polygon([pr(a, 0, 4.6), pr(a + 3.6, 0, 4.6), pr(a + 3.6, 0, 6.2), pr(a, 0, 6.2)], fill=(52, 58, 70)) for a in (20.3, 25.0, 29.7, 34.4, 39.1)]; _.save(SC + 'plan_empty.png')
    for n, P in HOSE.items(): D.line([pr(*p) for p in P], fill=(226, 210, 180), width=7)
    def box(n):
        q, h, col = CAR[n]; q = [tuple(x) for x in q]; (u0, v0), (u1, _), (_, v1), _ = q; dk = tuple(int(x * .72) for x in col); lt = tuple(min(255, int(x * 1.12)) for x in col)
        for P, k in (([(u0, v1, 0), (u1, v1, 0), (u1, v1, h), (u0, v1, h)], col), ([(u0, v0, 0), (u0, v1, 0), (u0, v1, h), (u0, v0, h)], dk), ([(u0, v0, h), (u1, v0, h), (u1, v1, h), (u0, v1, h)], lt)):
            q = clip(P); q and D.polygon([pr(*p) for p in q], fill=k, outline=(30, 30, 30))
    def man(u, v, col, n=''):
        x, y = pr(u, v); m = size(u, v); D.ellipse((x - .13 * m, y - 1.8 * m, x + .13 * m, y - 1.52 * m), fill=col); D.rounded_rectangle((x - .25 * m, y - 1.5 * m, x + .25 * m, y - .8 * m), .1 * m, fill=(196, 158, 104)); D.rectangle((x - .2 * m, y - .85 * m, x - .03 * m, y), fill=(180, 142, 90)); D.rectangle((x + .03 * m, y - .85 * m, x + .2 * m, y), fill=(180, 142, 90))
    for u in (25., 26.6): man(u, .3, (240, 200, 30))
    D.polygon([pr(*p) for p in ((22.6, .5, 0), (29.0, .5, 0), (29.0, .5, .8), (22.6, .5, .7))], fill=(110, 70, 40))
    for k in ('구조버스', '구조공작차', '지휘차'): box(k)
    man(*STAND['진압대 1'], (30, 30, 30)); man(*STAND['진압대 2'], (30, 30, 30))
    for k in ('펌프차',): box(k)
    man(*STAND['조작 대원'], (30, 30, 30)); box('물탱크차'); I.save(SC + 'plan_walk.png'); man(8.4, 11.9, (43, 127, 201)); man(7.6, 10.7, (43, 127, 201)); I.save(SC + 'plan_guide.png'); D.rectangle((1083, 0, W, H), outline=(255, 160, 60), width=5); D.text((1100, 880), '오른쪽은 글 상자 자리', font=FT(30), fill='white'); I.save(SC + 'plan_view.png')
    K = 24; T = Image.new('RGB', (54 * K, 19 * K), (74, 76, 82)); D = ImageDraw.Draw(T); m = lambda u, v: ((u + 6) * K, (v + 1.5) * K); D.rectangle((0, 0, 54 * K, 1.5 * K), fill=(176, 168, 158)); D.rectangle((*m(-6, 0), *m(48, 2.6)), fill=(128, 130, 134)); D.rectangle((*m(-6, 14.2), *m(48, 18)), fill=(128, 130, 134)); D.rectangle((*m(22.4, -.5), *m(29.2, 0)), fill=(255, 110, 30)); D.text(m(22.5, -1.45), '입구(작업자 2명)', font=FT(20), fill=(20, 20, 20))
    for n, (q, h, col) in CAR.items(): D.polygon([m(*p) for p in q], fill=col, outline='white'); D.text((m(q[0][0] + .3, 0)[0], m(0, q[0][1] + .7)[1]), n, font=FT(20), fill='white')
    for P in HOSE.values(): D.line([m(*p) for p in P], fill=(230, 214, 184), width=4)
    for (n, P), col in zip(PATH.items(), ((120, 200, 255), (255, 214, 90), (150, 255, 170))): D.line([m(*p) for p in P], fill=col, width=5); a, b = m(*P[-1]); D.ellipse((a - 8, b - 8, a + 8, b + 8), fill=col); D.text((m({'선': 4.2, '지': 9.6}[n[0]] if '만남' in n else 13.2, 0)[0], m(0, 9.7 if n[0] == '선' and '만남' in n else 12.7 if n[0] == '지' else 8.0)[1]), n, font=FT(19), fill=col)
    for n, p in STAND.items(): a, b = m(*p); D.ellipse((a - 7, b - 7, a + 7, b + 7), fill=(210, 255, 80)); n[-1] != '2' and D.text((a + 10, b - 9), n.replace(' 1', ''), font=FT(17), fill=(230, 255, 160))
    T.save(SC + 'plan_top.png')
