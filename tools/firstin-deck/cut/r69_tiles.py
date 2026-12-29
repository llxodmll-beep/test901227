"""17쪽 지표 열세 개 = 「소방 그림 — 아이콘 50종」으로만(2026-12-28 사용자 결정 「글씨를 대신하는 아이콘들은 50종으로 갈음 하는게 더 깔끔」).
기준: 단색 칸 · 아이콘 둘(임무 지시 · 이양만 셋) · 보이는 면적이 같게 · 중심선은 모든 칸에서 같은 세로줄(28.5% · 71.5%), 상반신 인물만 칸 바닥에 붙인다. 50종에 없는 것은 급수 호스 선과 경찰차(r67_patrol.py) 둘뿐.
쓰는 법: python3 r69_tiles.py <patrol.png 가 있는 폴더> [시험 그림]"""
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/'); W = 690; Q = 4; BUST = {25, 26, 27, 30}; REP = []
NEW = {15: 'tongje-n-radio-d.png', 16: 'iso/ic-board-n.png', 35: 'tongje-n-hyd-b.png', **{n: 'iso/i50-%02d-n.webp' % n for n in (10, 17, 19, 22, 31, 37, 47)}}      # 아이콘 50종 새 그림(2026-12-28, 배경 지움 = tools/tongje-icons/cut.py)
def ic(n): return Image.open(sys.argv[1] + '/patrol.png' if n == 'pol' else M + (NEW[n] if n in NEW else 'iso/ic-horn-n.png' if n == 21 else 'iso/i50-25-b.webp' if n == 25 else 'iso/i50-hand-e.webp' if n == 'hand' else 'iso/i50-%02d-%s.webp' % (n, 'b' if n in (26, 27, 30) else 'a'))).convert('RGBA')
VER = dict(hand='n', assess='n', claim='d', tactic='n', rescue='n', order='e', ask='e', info='n', water='p', risk='n', radio='n', plan='n')      # 칸 그림의 판(gen.py 의 IVER 와 같게). 2026-12-28 진압 · 구조 · 안전담당을 아이콘 50종 「인물 · 직무 6종」 새 그림으로
AREA = 35500      # 아이콘마다 실제로 보이는 면적(높이 246 칸 기준) — 눈에 같은 크기로 보이게
def tile(h, *L, hose=False):
    if L == ('hand',):      # 지휘권 이양 — 두 지휘관이 무전기를 건넨다(2026-12-28 사용자 요청: 조끼 대신). 무전기가 크게 보이게 허리 위만
        a = ic('hand'); a = a.crop((0, 0, a.width, round(a.height * .86))); k = h * .94 / a.height; a = a.resize((round(a.width * k), round(a.height * k)), Image.LANCZOS); P = [('hand', a, (W - a.width) // 2, h - a.height)]; n_ = 1
    else: P = None
    z = Image.new('RGBA', (W, h), (58, 76, 116, 255)); n_ = 1 if P else len(L); cx = (.285, .715) if n_ == 2 else (.18, .5, .82); P = P or []
    for n, c in zip(() if n_ == 1 else L, cx):
        f = isinstance(n, tuple); n = n[0] if f else n; a = ic(n); a = a.transpose(Image.FLIP_LEFT_RIGHT) if f else a; vis = np.count_nonzero(np.array(a.getchannel('A')) > 128); r = h / 246
        k = h * (.88 if n in BUST else .8) / a.height if n_ == 3 else min((AREA * r * r / vis) ** .5, h * (.94 if n in BUST else .88) / a.height, 290 / a.width); a = a.resize((round(a.width * k), round(a.height * k)), Image.LANCZOS); P.append((n, a, round(W * c - a.width / 2), h - a.height if n in BUST else round((h - a.height) / 2)))
        REP.append((n, a.size, round(np.count_nonzero(np.array(a.getchannel('A')) > 128) / (r * r))))
    if n_ == 3: g = (W - sum(q[1].width for q in P)) / 4; x = g; R = []; [(R.append((q[0], q[1], round(x), q[3])), x := x + q[1].width + g) for q in P]; P = R      # 셋은 틈이 모두 같게
    if hose:      # 소화전 → 물탱크차 뒤쪽
        (_, t, tx, ty), (_, y, yx, yy) = P; l = Image.new('RGBA', (W * Q, h * Q)); d = ImageDraw.Draw(l); x0, y0, x1, y1 = tx + t.width - 8, ty + t.height * .66, yx + 14, yy + y.height * .48; B = [((1 - s) ** 3 * x0 + 3 * (1 - s) ** 2 * s * (x0 + 34) + 3 * (1 - s) * s * s * (x1 - 66) + s ** 3 * x1, (1 - s) ** 3 * y0 + 3 * (1 - s) ** 2 * s * (y0 + 96) + 3 * (1 - s) * s * s * (y1 + 128) + s ** 3 * y1) for s in [i / 80 for i in range(81)]]
        for c, r, o in (((150, 150, 158, 255), 11, 1), ((240, 238, 232, 255), 9, 0), ((255, 255, 255, 255), 3, -3)):
            for u, v in B: d.ellipse([(u - r) * Q, (v + o - r) * Q, (u + r) * Q, (v + o + r) * Q], fill=c)
        z.alpha_composite(l.resize((W, h), Image.LANCZOS))
    for n, a, u, v in P:
        s = Image.new('L', (W, h)); s.paste(a.getchannel('A'), (u, v + 5)); s = s.filter(ImageFilter.GaussianBlur(6)).point(lambda p: int(p * .42)); q = Image.new('RGBA', (W, h), (10, 16, 34, 0)); q.putalpha(s); z.alpha_composite(q); q = Image.new('RGBA', (W, h)); q.paste(a, (u, v)); z.alpha_composite(q)
    m = Image.new('L', (W * 4, h * 4)); ImageDraw.Draw(m).rounded_rectangle([0, 0, W * 4 - 1, h * 4 - 1], 120, fill=255); z.putalpha(m.resize((W, h), Image.LANCZOS)); return z
T = dict(assess=(246, 25, 47), tactic=(246, 26, 37), order=(246, 25, 26, 27), rescue=(246, 27, 31), ask=(246, 30, (25,)),      # 10점
         info=(246, 17, 1), water=(246, 2, 35), risk=(246, 10, 22), radio=(246, 15, 19), hand=(246, 'hand'),           # 7점
         claim=(210, 25, 21), plan=(210, 16, 47), more=(210, 'pol', 5))                                                      # 5점
if __name__ == '__main__':
    t = Image.new('RGB', (1500, 1210), (17, 24, 42))
    for i, (k, v) in enumerate(T.items()):
        if VER.get(k) not in ('n', 'p'): continue      # 바뀐 칸만 다시 짠다
        z = tile(v[0], *v[1:], hose=k == 'water'); z.save(M + 'firstin-s-ind-%s-%s.webp' % (k, VER.get(k, 'c')), quality=93, method=6);      # -d = 새 지휘관(25-b) · -f = 무전기를 건네고 받는 자세
        c, r = min(i // 5, 2), i - 5 * min(i // 5, 2); s = z.resize((round(W * .7), round(z.height * .7)), Image.LANCZOS); t.paste(s, (10 + c * 497, 10 + r * 180), s); q = z.resize((230, round(z.height / 3)), Image.LANCZOS); t.paste(q, (10 + c * 497 + r % 2 * 240, 930 + r // 2 * 95), q)
    if len(sys.argv) > 2: t.save(sys.argv[2], quality=94); print(REP)
