"""해설 장(3부) 오른쪽 세 칸의 도식(2026-12-28 사용자 요청 「도표 등 최신화 · 완성도 있게」).
글 상자 세 개가 13장 내내 되풀이되던 것을, 같은 내용 그대로 순서 · 묶음 · 시간 · 양 · 되풀이가 눈에 보이는 도식으로 바꾼다.
한 칸 = 1118 × 204: 왼쪽 위 제목, 아래 116 높이에 도식. 글은 24 이상, 강조색은 칸마다 한 곳."""
import os, re
from PIL import ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
_F = {}
OR, TL, BL, RD = '#E8590C', '#0B7A86', '#2F6FD0', '#D9342B'
BOX, EDGE, WH = 'rgba(255,255,255,.08)', 'rgba(255,255,255,.26)', '#F7F9FC'


def tw(t, fs):
    f = _F.setdefault(fs, ImageFont.truetype(os.path.join(HERE, '../../.claude/skills/bookforge/assets/fonts/Pretendard-ExtraBold.ttf'), fs))
    return max(f.getlength(re.sub(r'<[^>]+>', '', q)) for q in t.split('<br>')) * .985


class Dia:
    def __init__(s, T, S, img, step, x, y, w=1118):
        s.T, s.S, s.img, s.k, s.x, s.y, s.w, s.o = T, S, img, dict(step=step), x + 40, y, w - 76, []

    # ── 낱개 ──
    def box(s, x, y, w, h, t, fs=30, on=None, d=0, anim='rise', col='#FFFFFF', **k):
        s.o.append(s.S(round(x, 1), y, round(w, 1), h, on or BOX, t, fs, col, radius=k.pop('radius', 10), stroke='none' if on else EDGE, sw=0 if on else 2, lh=1.22, ls=-0.03, anim=anim, delay=round(d, 2), dur=.45, nogrow=1, **s.k, **k))

    def dot(s, x, y, n, c, d, on=False):
        s.o.append(s.S(round(x, 1), y, 36, 36, WH if on else c, shape='ellipse', radius=18, anim='pop', delay=round(d, 2), rd=0, **s.k))
        s.o.append(s.T(round(x - 12, 1), y + 1, 60, 34, str(n), 25, 'rgb(138,44,0)' if on else '#FFFFFF', 800, 'center', lh=1.36, anim='pop', delay=round(d, 2), nogrow=1, rd=0, **s.k))

    def cell(s, x, y, w, h, t, fs, on, d, anim='pop'):
        s.box(x, y, w, h, '', on=on, d=d, anim=anim)
        s.o.append(s.T(round(x - 20, 1), round(y + h / 2 - fs * .69), w + 40, round(fs * 1.4), t, fs, '#FFFFFF', 800, 'center', lh=1.36, anim=anim, delay=round(d, 2), dur=.45, nogrow=1, **s.k))

    def txt(s, x, y, w, t, fs=28, col='#D5DEEE', d=0, al='left', h=None, wt=700, anim='fade'):
        s.o.append(s.T(round(x, 1), y, round(w, 1), h or round(fs * 1.4), t, fs, col, wt, al, lh=1.35, ls=-0.03, anim=anim, delay=round(d, 2), nogrow=1, **s.k))

    def arr(s, x, y, d=0, w=44):
        s.o.append(s.img('s-arrow-a.svg', x, y - w * .27, w, w * .54, anim='left', delay=round(d, 2), rd=0, **s.k))

    def bar(s, x, y, w, h, c, d=0, dur=.6, anim='wipe', **k):
        s.o.append(s.S(round(x, 1), y, round(w, 1), h, c, shape=k.pop('shape', 'rect'), radius=k.pop('radius', 0), anim=anim, delay=round(d, 2), dur=dur, **s.k, **k))

    def pic(s, n, x, y, w, h, d=0, anim='pop', **k):
        s.o.append(s.img(n, x, y, w, h, fit='contain', anim=anim, delay=round(d, 2), rd=0, **s.k, **k))

    def drive(s, n, x, y, w, h, d=0, run=300, dur=1.4, **k):      # 옆모습 차가 왼쪽에서 달려와 (x, y)에 선다(2026-12-28) — 바퀴는 간 거리만큼 구른다
        s.o.append(s.img(n, round(x, 1), y, w, h, fit='contain', anim='path', path='M %.1f %.1f L %.1f %.1f' % (x + w / 2 - run, y + h / 2, x + w / 2, y + h / 2), ease='inout', dur=dur, delay=round(d, 2), rd=0, **s.k, **k))

    # ── 그림 칸(2026-12-28 「다음 페이지들도 이어서」) — 그림은 cut/r59_thumb.py 가 앞 장면에서 잘라 만든다 ──
    def shot(s, n, form, x, y, w, h, d, anim='fade', **k):
        s.o.append(s.img('s-dx-%s-%sa.webp' % (n, form), round(x, 1), y, round(w, 1), h, fit='cover', mask='round', radius=10, anim=anim, delay=round(d, 2), dur=.5, rd=0, **s.k, **k))

    def tops(s, its, y=None, h=132, x=None, w=None, gap=14, on=(), c=OR, fs=30, d=.3, arrow=False, num=None, st=.22, wt=None):
        """위 그림 · 아래 이름. its = [(그림, 이름)], num = 동그라미 숫자 색"""
        x, w, y = s.x if x is None else x, w or s.w, s.y + 62 if y is None else y
        n = len(its); wt = wt or [1] * n; WS = [(w - gap * (n - 1)) * v / sum(wt) for v in wt]; lb = 42; fs = min(fs, 32)
        while fs > 24 and max(tw(t, fs) - v for (_, t), v in zip(its, WS)) > -12: fs -= 1
        for i, (p, t) in enumerate(its):
            ww = WS[i]; q = d + i * st; z = c[i] if isinstance(c, (list, tuple)) else c if i in on else None
            s.shot(p, 't' if ww > 150 else 's', x, y, ww, h - lb + 10, q, 'rise')
            s.bar(x, y + h - lb, ww, lb, z or 'rgb(24,33,58)', q, .5, 'rise', radius=10, shape='round')
            s.o.append(s.T(round(x - 10, 1), y + h - lb + (lb - round(fs * 1.4)) / 2 - 2, round(ww + 20, 1), round(fs * 1.4), t, fs, '#FFFFFF', 800, 'center', lh=1.36, ls=-0.04, anim='rise', delay=round(q, 2), dur=.5, nogrow=1, **s.k))
            s.o.append(s.S(round(x, 1), y, round(ww, 1), h, 'rgba(0,0,0,0)', radius=10, stroke=z or EDGE, sw=2, anim='rise', delay=round(q, 2), dur=.5, rd=0, **s.k))
            if num: s.dot(x + 8, y + 8, i + 1, num, q + .25, i in on)
            x += ww
            if arrow and i < n - 1: s.arr(x + (gap - 34) / 2, y + (h - lb) / 2, q + .2, 34)
            x += gap
        return d + n * st

    def sides(s, its, y=None, h=120, x=None, w=None, gap=52, on=(), c=OR, fs=31, d=.3, st=.32, sep=None):
        """왼쪽 그림 · 오른쪽 글. sep = 화살표 대신 놓을 글자(+, =)"""
        x, w, y = s.x if x is None else x, w or s.w, s.y + 70 if y is None else y
        n = len(its); g = [(p[1] if isinstance(p, tuple) else h) if p else 0 for p, _ in its]; room = w - gap * (n - 1) - sum(g)
        while fs > 25 and sum(tw(t, fs) + 24 for _, t in its) > room: fs -= 1
        pad = (room - sum(tw(t, fs) for _, t in its)) / n
        for i, (p, t) in enumerate(its):
            ww = tw(t, fs) + pad + g[i]; q = d + i * st; z = c if i in on else None
            s.box(x, y, ww, h, '', on=z, d=q, anim='left', rd=0)
            if p: s.shot(p[0] if isinstance(p, tuple) else p, 'w' if isinstance(p, tuple) else 's', x, y, g[i], h, q, 'left')      # (이름, 폭) = 넓은 그림 칸
            hh = round(fs * 1.24 * (t.count('<br>') + 1)); s.o.append(s.T(round(x + g[i], 1), round(y + (h - hh) / 2), round(ww - g[i], 1), hh, t, fs, '#FFFFFF', 800, 'center', lh=1.24, ls=-0.03, anim='left', delay=round(q, 2), dur=.45, nogrow=1, **s.k))
            x += ww
            if i < n - 1:
                if sep: s.txt(x, y + h / 2 - 37, gap, sep[i], 50, '#FFFFFF', q + .2, 'center', 74, 800)
                else: s.arr(x + (gap - 42) / 2, y + h / 2, q + .22, 42)
                x += gap
        return d + n * st

    # ── 묶음 ──
    def chain(s, its, on=(), y=None, h=104, x=None, w=None, fs=31, c=OR, d=.35, num=False, gap=56):
        """차례 — 칸이 왼쪽부터 하나씩 이어진다. on = 색을 채울 칸"""
        x, w, y = s.x if x is None else x, w or s.w, s.y + 82 if y is None else y
        n = len(its); room = w - gap * (n - 1)
        while fs > 25 and sum(tw(t, fs) + 28 for t in its) > room: fs -= 1
        pad = (room - sum(tw(t, fs) for t in its)) / n
        for i, t in enumerate(its):
            ww = tw(t, fs) + pad; q = d + i * .32
            s.box(x, y, ww, h, t, fs, on=c if i in on else None, d=q, anim='left')
            if num: s.dot(x + 12, y - 20, i + 1, c, q + .2, i in on)
            x += ww
            if i < n - 1: s.arr(x + (gap - 44) / 2, y + h / 2, q + .22); x += gap
        return d + n * .32

    def tags(s, its, y=None, h=104, x=None, w=None, fs=31, on=(), c=TL, d=.35, gap=14, num=False):
        """묶음 — 순서가 없는 것. 고르게 나눠 놓는다"""
        x, w, y = s.x if x is None else x, w or s.w, s.y + 82 if y is None else y
        n = len(its); room = w - gap * (n - 1)
        while fs > 25 and sum(tw(t, fs) + (62 if num else 24) for t in its) > room: fs -= 1
        pad = (room - sum(tw(t, fs) for t in its)) / n
        for i, t in enumerate(its):
            ww = tw(t, fs) + pad; q = d + i * .12
            s.box(x, y, ww, h, t, fs, on=c if i in on else None, d=q, anim='pop')
            if num: s.dot(x + 12, y - 20, i + 1, c, q + .15)
            x += ww + gap

    def lane(s, head, its, y, c, d=.35, hw=150, h=50, fs=29):
        """줄 — 왼쪽 이름표 + 오른쪽 묶음"""
        s.box(s.x, y, hw, h, head, 28, on=c, d=d, anim='left', radius=8)
        s.tags(its, y=y, h=h, x=s.x + hw + 14, w=s.w - hw - 14, fs=fs, d=d + .25)

    def loop(s, its, c=OR, d=.35):
        """되풀이 — 세 칸을 돌아 처음으로 돌아온다(아래 돌아오는 선 위로 점이 계속 돈다)"""
        y, h, x1, x2 = s.y + 70, 82, s.x, s.x + s.w
        s.chain(its, y=y, h=h, d=d, c=c, on=(len(its) - 1,))
        q = d + len(its) * .32; yb = y + h + 30; a, b = x1 + 90, x2 - 90
        s.bar(b - 4, y + h, 4, 30, c, q, .2); s.bar(a, yb - 4, b - a, 4, c, q + .15, .5, anim='wipe'); s.bar(a, y + h + 10, 4, 20, c, q + .5, .2)
        s.o.append(s.S(a - 10, y + h + 2, 24, 14, c, shape='triangle', radius=0, anim='fade', delay=round(q + .6, 2), **s.k))
        s.o.append(s.S((a + b) / 2 - 90, yb - 21, 180, 38, '#1A2338', '되풀이', 26, '#FFB98A', radius=19, stroke=c, sw=2, anim='pop', delay=round(q + .5, 2), nogrow=1, **s.k))


def draw(shot, k, T, S, img, x, y):
    """shot 장의 k 번째(0~2) 칸 도식을 그려 요소 목록을 돌려준다"""
    D = Dia(T, S, img, k + 1, x, y); X, W, Y = D.x, D.w, y + 82
    if shot == 'enroute':
        if k == 0:
            D.lane('출동지령', ['재난유형', '규모', '인명피해'], y + 72, TL)
            D.lane('출동 중', ['신고자 추가정보', '날씨', '시간대', '대상물 정보'], y + 134, OR, d=.9)
        if k == 1: D.sides([('cab', '119현장지원<br>시스템 등'), ('bld', '건물 정보<br>확인'), ('ctl', '모자란 것은<br>상황실에 다시 묻는다')], c=BL, on=(1,), fs=32)
        if k == 2:
            D.box(X, Y, 300, 104, '구조대상자<br>위험요인', 31, on=OR, d=.35, anim='left')
            D.pic('s-radio-b.webp', X + 370, y + 52, 47, 140, .6, anim='rise')
            for i in range(3): D.bar(X + 486 + i * 16, Y + 34 - i * 10, 5, 36 + i * 20, OR, .85 + i * .15, .3, anim='fade', radius=3, shape='round')
            for i, (n, w, h, t) in enumerate((('s-half-crew-a.webp', 126, 106, '진압대원'), ('s-half-resc-a.webp', 126, 106, '구조대원'), ('s-half-ems-a.webp', 126, 106, '구급대원'))):      # 차 대신 대원(2026-12-28 사용자 요청)
                D.pic(n, X + 629 + i * 166 - w / 2, y + 154 - h, w, h, 1.0 + i * .2, anim='rise')
                D.txt(X + 546 + i * 166, y + 160, 166, t, 25, '#FFFFFF', 1.3 + i * .2, 'center')
    if shot == 'declare':
        if k == 0:
            e = D.sides([('pump', '현장<br>도착'), ('say', '도착 보고 +<br>지휘권 선언')], on=(1,), c=TL, w=660, fs=34)
            D.txt(X + 690, Y + 6, 130, '늦어지면', 29, '#FFB0A6', e + .2); D.arr(X + 690, Y + 74, e + .3, 60)
            D.box(X + 800, Y, 242, 104, '지휘 공백', 34, on=RD, d=e + .4, anim='pop')
        if k == 1: D.tops([('pump', '출동대 명칭'), ('do', '지휘권 장악'), ('who', '지휘관 신원'), ('pin', '지휘소 위치')], num=BL, fs=33)
        if k == 2:
            D.sides([('pin', '적절한<br>지휘 위치'), ('say', '지휘<br>선언'), ('do', '지휘권<br>확립')], on=(2,), sep='+=', fs=36, st=.45)
    if shot == 'sizeup':
        if k == 0:
            D.tops([('bld2', '건물'), ('use', '용도'), ('lay2', '배치'), ('vic', '구조대상자'), ('fire', '화재'), ('res2', '자원'), ('act', '대응활동'), ('sky2', '날씨')], gap=8, fs=30, st=.16)
        if k == 1:
            D.txt(X, Y + 2, 380, '모든 출동대가 <b style="color:#FFFFFF">같은 이름</b>으로<br>위치를 말하게 한다', 34, '#D5DEEE', .4, h=104)
            D.tops([('sideA', 'A 도로 쪽'), ('sideB', 'B 왼쪽'), ('sideC', 'C 뒷면'), ('sideD', 'D 오른쪽')], y=y + 16, h=178, x=X + 396, w=W - 396, gap=10, c=[OR, '#2F7FC4', '#7A5AC2', '#0B7A75'], fs=31, d=.6, st=.35)      # 26쪽 드론 영상의 네 방면(cut/r68_sizeup.py, 6회차)
        if k == 2:
            D.tops([('pin', '고정'), ('run', '이동'), ('go', '전진(임무병행)')], w=640, on=(0,), fs=32)
            D.arr(X + 648, y + 128, 1.1, 40); D.box(X + 696, y + 76, 192, 104, '3~4분 안에<br>해결 안 되면', 29, d=1.2, anim='left'); D.arr(X + 896, y + 128, 1.5, 40)
            D.cell(X + 944, y + 76, 98, 104, '고정', 34, OR, 1.6)
    if shot == 'strategy':
        if k == 0:
            D.tops([('act', '공격'), ('def', '방어'), ('both', '병행')], w=650, c=[RD, BL, '#7A5AC2'], fs=33)
            D.txt(X + 676, y + 76, 370, '모든 출동대에 알린다<br>병행 = 공격 + 방어를 동시에', 31, '#E6ECF7', 1.0, h=104)
        if k == 1:
            D.tops([('ball', '화세 확대'), ('crack', '붕괴 징후'), ('hot', '연소 형태 급변'), ('hyd', '급수 제약'), ('down', '대원 위험 요인')], w=884, gap=8, num=RD, fs=29)
            D.arr(X + 892, y + 128, 1.5, 44); D.cell(X + 944, y + 76, 98, 104, '방어', 35, BL, 1.65)
        if k == 2:
            D.tops([('crew', '대원 안전 확보'), ('say', '상황 전파'), ('out', '내부 대원 밖으로 철수'), ('all', '낙오 없게 관리')], on=(0, 1), gap=36, arrow=True, fs=30)
            D.o.append(S(X + 760, y + 18, 282, 42, 'rgba(232,89,12,.28)', '앞의 둘이 최우선', 27, '#FFC9A6', radius=21, anim='fade', delay=1.8, nogrow=1, step=3))
    if shot == 'priority':
        if k == 0: D.tops([('crew', '대원안전'), ('resc', '인명구조'), ('def', '재산보호'), ('burn', '사고안정화'), ('env', '환경보호')], on=(0, 1), gap=36, arrow=True, num=OR, fs=32)
        if k == 1: D.sides([('res', '자원이<br>모자랄 때'), (None, '무엇을 먼저 할지<br>이 순서로 정한다'), ('crew', '대원안전은<br>언제나 맨 앞')], on=(2,), c=OR, fs=33)
        if k == 2: D.loop(['대응', '우선순위대로 가는가', '어긋나면 조정'])
    if shot == 'deploy':
        if k == 0:
            D.tops([('cut', '발화층 · 직상층 먼저'), ('door', '위험구역'), ('near', '직전대기'), ('stage', '자원대기소')], on=(0,), c=TL, gap=36, arrow=True, fs=32)
        if k == 1:
            D.bar(X, y + 150, W, 34, '#39435C', .3, .8, radius=6, shape='round')
            for i in range(12): D.bar(X + 30 + i * 86, y + 165, 44, 4, 'rgba(255,255,255,.6)', .5 + i * .05, .2)
            D.box(X + W - 128, y + 92, 128, 92, '현장', 33, on=RD, d=.9, anim='pop')
            D.box(X, y + 72, 296, 62, '<b>2단계</b> 자원대기소', 30, on=BL, d=1.9, anim='pop')
            D.box(X + 424, y + 14, 480, 86, '<b>1단계</b> 현장 100여 m 앞<br>명칭 · 인원 · 도착 위치 보고 뒤 대기', 29, on=TL, d=1.2, anim='pop')
            D.drive('s-side-pump-a.webp', X + 640, y + 104, 148, 76, .9, 620, 2.2); D.drive('s-side-tank-a.webp', X + 312, y + 114, 156, 66, 1.5, 300, 1.6)
        if k == 2:
            D.o.append(T(X + 330, y + 18, 712, 44, '1선 펌프 · 중요탱크 지정, 소방용수 점령', 29, '#FFB98A', 700, 'right', ls=-0.03, anim='fade', nogrow=1, step=3))
            for i, (n, v, a, b) in enumerate((('40 mm', '약 300 ℓ/분', 300, 0), ('65 mm', '약 600 ℓ/분', 600, 0), ('소화전', '약 700~800 ℓ/분', 700, 800))):
                yy = y + 70 + i * 42; D.txt(X, yy - 1, 110, n, 28, '#FFFFFF', .4 + i * .3); u = .78
                D.bar(X + 120, yy, a * u, 34, '#3E8FD8' if i < 2 else OR, .5 + i * .3, .8, radius=4, shape='round')
                if b: D.bar(X + 120 + a * u, yy, (b - a) * u, 34, 'rgba(232,89,12,.42)', 1.8, .3)
                D.txt(X + 136 + (b or a) * u, yy - 1, 300, v, 28, '#FFFFFF', .9 + i * .3)
    if shot == 'assign':
        if k == 0:
            D.tops([('resc', '생명보호'), ('def', '외부확대방지'), ('go', '내부확대방지'), ('act', '화재진압'), ('burn', '점검 · 조사')], gap=20, fs=31, st=.28)
            g = 20; ww = (W - 80) / 5
            for i in range(5):
                xx = X + i * (ww + g); D.cell(xx + 8, y + 70, 50, 50, 'RECEO'[i], 36, OR, .55 + i * .28)
                if i < 4: D.txt(xx + ww - 10, y + 78, g + 20, '›', 40, '#FF9A4D', .6 + i * .28, 'center', 54, 800); D.o[-1]['rd'] = 0      # 짧은 줄은 빼기표로 읽혔다
        if k == 1: D.tops([('fire', '목표'), ('face', '위치'), ('act', '수행 임무'), ('lead', '단위지휘관(지정 시)')], num=BL, fs=34)
        if k == 2: D.loop(['임무 지시', '효과가 있는가 평가', '없으면 조정'])
    if shot == 'request':
        if k == 0:
            D.box(X, Y, 250, 104, '선착대장<br>추가 소방력 판단', 29, on=TL, d=.35, anim='left')
            # 판단 칸 옆에서 출발해 도착 칸까지 천천히 달린다(2026-12-29 사용자 요청). 주황 길은 차 한가운데까지만 따라 칠해지고, 차가 닿으면 도착 칸에 불이 들어온다. mv = 요약으로 모일 때도 움직임을 그대로 둔다
            D.bar(X + 266, Y + 74, 560, 8, '#39435C', .6, .7); D.bar(X + 266, Y + 74, 71, 8, OR, .6, .3); D.bar(X + 336, Y + 74, 420, 8, OR, 1.0, 7); D.o[-1].update(ease='linear', mv=1)
            D.txt(X + 662, y + 17, 380, '도착까지 시간이 걸린다', 30, '#FFC9A6', .9, 'right')
            D.drive('s-side-pump-a.webp', X + 686, Y + 2, 140, 72, 1.0, 420, 7); D.o[-1].update(ease='linear', mv=1)
            D.box(X + 842, Y, 200, 104, '자원 도착', 34, d=.5, anim='fade'); n = len(D.o); D.box(X + 842, Y, 200, 104, '자원 도착', 34, on=OR, d=8.0, anim='pop'); D.bar(X + 755, Y + 74, 71, 8, OR, 8.0, .25); [e.update(mv=1) for e in D.o[n:]]
        if k == 1: D.sides([('say', '선착대장'), ('ctl', '상황실'), (None, '현장에 필요한<br>유관기관')], c=BL, on=(1,), fs=36)
        if k == 2:
            e = D.sides([(None, '알맞은<br>단계를 바로'), ('say', '선착대장이<br><b style="color:#FFC9A6">건의</b>')], w=540, fs=34); D.arr(X + 550, Y + 52, e + .1, 48)
            D.txt(X + 362, y + 17, 680, '인천 기준 소방서 수 : 1단계 1 · 2단계 2~4 · 3단계 5 이상', 28, '#FFC9A6', e + .3, 'right')
            D.box(X + 612, y + 74, 430, 54, '대응단계 발령', 32, on=OR, d=e + .3, anim='left'); D.box(X + 612, y + 138, 430, 54, '통제단 가동', 32, on=OR, d=e + .55, anim='left')
    if shot == 'risk':
        if k == 0:
            D.tops([('ball', '급격한 연소 확대'), ('crack', '붕괴 징후')], w=440, fs=29); D.tops([('fallg', '낙하물'), ('pole2', '전기'), ('gas2', '가스')], x=X + 464, w=W - 464, d=.8, fs=32)
            D.bar(X + 452, y + 62, 2, 132, 'rgba(255,255,255,.3)', .7, .4)
            for xx, t, c, q in ((X + 8, '내부', RD, .5), (X + 472, '외부', BL, 1.0)): D.cell(xx, y + 70, 72, 40, t, 27, c, q)
        if k == 1:      # 위험을 감수하는 기준 셋(현장지휘론 p.302, 2026-12-28)
            for i, (a, b, c) in enumerate((('구조 가능한 구조대상자', '상당한 위험 감수', OR), ('보호할 가치가 있는 재산', '약간의 위험 감수', BL), ('생존 희박 · 가치 없는 재산', '감수하지 않는다', RD))):
                xx = X + i * (W + 14) / 3; ww = (W - 28) / 3; d = .35 + i * .35; D.box(xx, y + 72, ww, 54, a, 28, d=d, anim='left', radius=8); D.box(xx, y + 130, ww, 60, b, 34, on=c, d=d + .2, anim='rise', radius=8)
        if k == 2:
            e = D.sides([('say', '진입 명령<br>없이는'), ('do', '내부 진입<br>금지')], on=(1,), c=RD, w=650, fs=38)
            D.txt(X + 680, Y + 2, 362, '진입 명령은<br><b style="color:#FFFFFF">무전</b>으로 한다', 34, '#D5DEEE', e + .2, h=104)
    if shot == 'safety':
        if k == 0:
            D.tags(['위치', '인원', '상태'], w=480, c=TL, on=(0, 1, 2), fs=36); D.arr(X + 494, Y + 52, .9, 50)
            for i, n in enumerate(('crew', 'resc', 'ems')): D.o.append(D.img('s-who-%s-b.webp' % n, X + 556 + i * 166, y + 24, 154, 126, fit='cover', mask='round', radius=10, anim='pop', delay=round(1.0 + i * .28, 2), dur=.5, rd=0, **D.k))      # 정보를 아는 것은 차가 아니라 사람(2026-12-28 사용자 요청) — 진압대원 · 구조대원 · 구급대원
            D.txt(X + 556, y + 160, 486, '모든 출동대에 공유 · 전파', 27, '#FFFFFF', 1.7, 'center')
        if k == 1: D.sides([('lad', '비상탈출로<br>확보'), (('rit2', 200), '신속동료<br>구조팀(RIT)'), ('go', '그다음<br>진입')], c=BL, on=(0, 1), fs=34)
        if k == 2:
            for xx, ww, t in ((X + 226, 116, '대원 3회'), (X + 350, 138, '지휘관 5회')): D.o.append(S(xx, y + 18, ww, 44, RD, '', 26, radius=8, anim='pop', delay=.4, nogrow=1, step=3)); D.txt(xx - 10, y + 21, ww + 20, t, 27, '#FFFFFF', .45, 'center', wt=800)
            D.txt(X + 494, y + 21, 100, '사이렌', 26, '#D5DEEE', .7)
            for i in range(5): D.bar(X + 584 + i * 96, y + 18, 56, 44, OR, .8 + i * .3, .4, radius=6, shape='round'); D.txt(X + 576 + i * 96, y + 22, 72, '5초', 25, '#FFFFFF', .9 + i * .3, 'center', wt=800); 
            for i in range(4): D.txt(X + 636 + i * 96, y + 23, 48, '3초', 24, '#FFC9A6', 1.0 + i * .3, 'center')
            yy = y + 112; D.bar(X + 60, yy, W - 120, 6, 'rgba(255,255,255,.35)', 1.6, .9)
            ps = [(X + 60, '1차 전파'), (X + W / 2, '2차 전파'), (X + W - 60, '인원점검')]
            for i, (px, t) in enumerate(ps):
                D.bar(px - 13, yy - 10, 26, 26, OR if i < 2 else WH, 1.7 + i * .5, .3, anim='pop', shape='ellipse', radius=13)
                D.txt(px - (60 if i != 1 else 90), yy + 24, 180, t, 31, '#FFFFFF', 1.8 + i * .5, 'left' if i == 0 else 'center' if i == 1 else 'left', wt=800)
            D.txt(ps[0][0] + 20, yy - 44, ps[1][0] - ps[0][0] - 40, '2분 안에', 28, '#FFC9A6', 2.1, 'center'); D.txt(ps[1][0] + 20, yy - 44, ps[2][0] - ps[1][0] - 40, '5분 안에', 28, '#FFC9A6', 2.6, 'center')
    if shot == 'radio':
        if k == 0:
            e = D.tops([('say', '호출'), ('out', '응답'), ('do', '송신'), ('out', '복창')], on=(3,), c=OR, w=780, fs=34, num=OR, gap=36, arrow=True)
            D.txt(X + 806, Y + 4, 240, '복창이 있어야<br><b style="color:#FFFFFF">전달된 것</b>이다', 33, '#D5DEEE', e + .2, h=100)
        if k == 1:
            D.sides([('say', '불필요한 교신은<br><b style="color:#FFB0A6">막는다</b>')], w=514, fs=36); D.sides([(None, '무전 불능 시<br><b style="color:#8FC2FF">대면 · 전화 · 상황실</b>')], x=X + 640, w=402, d=.7, fs=36)
            D.bar(X + 528, y + 70, 120, 120, '#3A4C74', .7, .45, anim='left', radius=10, shape='round'); D.pic('s-radio-b.webp', X + 562, y + 78, 52, 104, .85); D.cell(X + 604, y + 146, 36, 36, '✕', 26, RD, 1.15)
        if k == 2:
            D.bar(X + 226, y + 92, 580, 10, 'rgba(255,255,255,.22)', .3, .6); D.bar(X + 226, y + 162, 580, 10, 'rgba(232,89,12,.4)', .6, .5)
            D.txt(X, y + 74, 210, '일반 무전', 30, '#AEBBD2', .4); D.txt(X, y + 144, 230, '긴급 보고', 31, '#FFB98A', .7, wt=800)
            D.o.append(D.img('s-signal-sum-a.svg', X + 206, y + 67, 660, 130, fit='fill', anim='fade', delay=.9, rd=0, **D.k))      # 6초마다 되풀이(2026-12-28 사용자 요청)
            D.txt(X + 270, y + 114, 500, '위험지역 대원 · 지휘선을 건너 직접', 27, '#FFFFFF', 1.4, 'center')
            D.box(X + 822, y + 72, 220, 118, '지휘관', 36, on=OR, d=2.1, anim='pop')
    if shot == 'handover':
        if k == 0: D.sides([('pair', '가능한<br>대면으로'), ('mon', '인수인계<br>브리핑'), ('all', '적절한 시점에<br>모든 구성원에게 알림')], c=TL, on=(1,), fs=32)
        if k == 1: D.tops([('vic', '구조대상자'), ('fire', '화재상황'), ('res', '대응활동 및 추가 소방력 현황'), ('ev', '위험요소')], num=BL, fs=31, wt=[1, 1, 1.75, 1])
        if k == 2:
            a = 560; D.bar(X, y + 126, a, 60, TL, .4, .8, radius=8, shape='round'); D.bar(X + a, y + 126, W - a, 60, OR, 1.9, .7, radius=8, shape='round')
            D.txt(X, y + 134, a, '선착대장이 지휘', 32, '#FFFFFF', .9, 'center', wt=800); D.txt(X + a, y + 134, W - a, '상급 지휘관이 지휘', 32, '#FFFFFF', 2.3, 'center', wt=800)
            D.bar(X + 300, y + 112, 5, 14, WH, 1.2, .3); D.bar(X + a - 3, y + 112, 6, 78, WH, 1.7, .3)
            D.txt(X + 120, y + 74, 365, '도착 즉시 이양 준비', 28, '#FFFFFF', 1.3, 'center'); D.txt(X + a - 60, y + 74, 120, '인수', 28, '#FFB98A', 1.8, 'center', wt=800)
            D.txt(X + 640, y + 74, 402, '인수하지 않으면 개입하지 않는다', 27, '#D5DEEE', 2.5, 'right')
    if shot == 'qa':
        if k == 0: D.sides([('do', '지휘통제절차'), ('judge', '평가 전반')], c=TL, on=(0,), fs=38, gap=14, sep=' ')
        if k == 1:
            D.sides([('exam', '가상(VR)<br>현장지휘'), (None, '확인하지<br>못한 역량'), ('judge', '질문으로<br>다시 평가 · 5분')], c=BL, on=(2,), fs=33)
        if k == 2: D.chain(['결론 먼저', '판단한 근거', '절차 용어로 짧게'], c=OR, on=(0,), fs=36, num=True, y=Y + 4, h=100)
    return D.o
