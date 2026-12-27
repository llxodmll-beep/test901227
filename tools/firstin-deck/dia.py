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
        if k == 1: D.chain(['119현장지원시스템 등', '건물 정보 확인', '모자란 것은<br>상황실에 다시 묻는다'], c=BL, on=(1,))
        if k == 2:
            D.box(X, Y, 300, 104, '구조대상자<br>위험요인', 31, on=OR, d=.35, anim='left')
            D.pic('s-how-radio-a.webp', X + 318, Y + 14, 150, 75, .6, emph='pulse')
            for i in range(3): D.bar(X + 486 + i * 16, Y + 34 - i * 10, 5, 36 + i * 20, OR, .85 + i * .15, .3, anim='fade', radius=3, shape='round')
            for i, (n, w, h, t) in enumerate((('s-dia-pump.png', 150, 101, '펌프차'), ('s-dia-tank.png', 154, 96, '물탱크차'), ('s-dia-amb.png', 140, 99, '구급차'))):
                D.pic(n, X + 556 + i * 166, y + 58, w, h, 1.2 + i * .2)
                D.txt(X + 546 + i * 166, y + 160, 166, t, 25, '#FFFFFF', 1.3 + i * .2, 'center')
    if shot == 'declare':
        if k == 0:
            e = D.chain(['현장 도착', '도착 보고 + 지휘권 선언'], on=(1,), c=TL, w=660)
            D.txt(X + 690, Y + 6, 130, '늦어지면', 29, '#FFB0A6', e + .2); D.arr(X + 690, Y + 74, e + .3, 60)
            D.box(X + 800, Y, 242, 104, '지휘 공백', 34, on=RD, d=e + .4, anim='pop')
        if k == 1: D.tags(['출동대 명칭', '지휘권 장악', '지휘관 신원', '지휘소 위치'], num=True, c=BL, fs=33)
        if k == 2:
            for t, xx, ww, on, d in (('적절한 지휘 위치', 0, 320, None, .35), ('지휘 선언', 384, 220, None, .75), ('지휘권 확립', 668, 374, OR, 1.25)): D.box(X + xx, Y, ww, 104, t, 36 if on else 33, on=on, d=d, anim='pop' if on else 'left')
            D.txt(X + 320, Y + 14, 64, '+', 52, '#FFFFFF', .6, 'center', 74, 800); D.txt(X + 604, Y + 14, 64, '=', 52, '#FFFFFF', 1.05, 'center', 74, 800)
    if shot == 'sizeup':
        if k == 0:
            D.tags(['건물', '용도', '배치', '구조대상자'], y=y + 72, h=52, c=TL, fs=31)
            D.tags(['화재', '자원', '대응활동', '날씨'], y=y + 136, h=52, c=TL, d=.85, fs=31)
        if k == 1:
            cx, cy = X + W - 150, y + 102
            D.box(cx - 66, cy - 40, 132, 80, '건물', 28, d=.35, anim='pop')
            for t, dx, dy, d in (('A', 0, 68, .7), ('B', -98, 0, 1.0), ('C', 0, -68, 1.3), ('D', 98, 0, 1.6)): D.cell(cx + dx - 25, cy + dy - 23, 50, 46, t, 31, BL if t != 'A' else OR, d)
            D.txt(X, Y + 2, 740, '모든 출동대가 <b style="color:#FFFFFF">같은 이름</b>으로<br>위치를 말하게 한다', 34, '#D5DEEE', .5, h=104)
        if k == 2:
            D.box(X, Y, 210, 104, '고정', 38, on=OR, d=.35, anim='left'); D.box(X + 224, Y, 150, 104, '이동', 33, d=.55, anim='left'); D.box(X + 388, Y, 200, 104, '전진<br>(임무병행)', 29, d=.75, anim='left')
            D.arr(X + 602, Y + 52, 1.1); D.box(X + 660, Y, 230, 104, '3~4분 안에<br>해결 안 되면', 29, d=1.2, anim='left'); D.arr(X + 900, Y + 52, 1.5, 40)
            D.cell(X + 946, Y, 96, 104, '고정', 34, OR, 1.6)
    if shot == 'strategy':
        if k == 0:
            for i, (t, c) in enumerate((('공격', RD), ('방어', BL), ('병행', '#7A5AC2'))): D.box(X + i * 158, Y, 144, 104, t, 36, on=c, d=.35 + i * .2, anim='pop')
            D.txt(X + 500, Y + 2, 542, '가운데 하나. 모든 출동대가<br>지금의 전략을 알아야 한다', 33, '#E6ECF7', 1.0, h=104)
        if k == 1:
            D.tags(['화세 확대', '붕괴 징후', '연소 형태<br>급변', '급수 제약', '대원<br>위험 요인'], c=RD, w=860, num=True, fs=30)
            D.arr(X + 872, Y + 52, 1.2, 48); D.box(X + 930, Y, 112, 104, '방어', 36, on=BL, d=1.35, anim='pop')
        if k == 2:
            D.chain(['대원 안전 확보', '상황 전파', '내부 대원<br>밖으로 철수', '낙오 없게<br>관리'], on=(0, 1))
            D.o.append(S(X + 760, y + 18, 282, 42, 'rgba(232,89,12,.28)', '앞의 둘이 최우선', 27, '#FFC9A6', radius=21, anim='fade', delay=1.8, nogrow=1, step=3))
    if shot == 'priority':
        if k == 0: D.chain(['대원안전', '인명구조', '재산보호', '사고안정화', '환경보호'], on=(0, 1), c=OR, num=True, y=Y + 4, h=100, fs=33)
        if k == 1: D.chain(['자원이<br>모자랄 때', '무엇을 먼저 할지<br>이 순서로 정한다', '대원안전은<br>언제나 맨 앞'], on=(2,), c=OR, fs=32)
        if k == 2: D.loop(['대응', '우선순위대로 가는가', '어긋나면 조정'])
    if shot == 'deploy':
        if k == 0:
            D.chain(['발화층 · 직상층<br>먼저', '위험구역', '직전대기', '자원대기소'], on=(0,), c=TL, fs=32)
        if k == 1:
            D.bar(X, y + 150, W, 34, '#39435C', .3, .8, radius=6, shape='round')
            for i in range(12): D.bar(X + 30 + i * 86, y + 165, 44, 4, 'rgba(255,255,255,.6)', .5 + i * .05, .2)
            D.box(X + W - 128, y + 92, 128, 92, '현장', 33, on=RD, d=.9, anim='pop')
            D.box(X, y + 72, 296, 62, '<b>2단계</b> 자원대기소', 30, on=BL, d=1.9, anim='pop')
            D.box(X + 424, y + 14, 480, 86, '<b>1단계</b> 현장 100여 m 앞<br>명칭 · 도착 위치 보고 뒤 대기', 29, on=TL, d=1.2, anim='pop')
            D.pic('s-dia-pump.png', X + 640, y + 104, 122, 82, 1.0, anim='left'); D.pic('s-dia-tank.png', X + 312, y + 106, 126, 79, 1.7, anim='left')
        if k == 2:
            D.o.append(T(X + 330, y + 18, 712, 44, '1선 펌프 · 중요 탱크 지정, 소방용수 점령', 29, '#FFB98A', 700, 'right', ls=-0.03, anim='fade', nogrow=1, step=3))
            for i, (n, v, a, b) in enumerate((('40 mm', '약 300 ℓ/분', 300, 0), ('65 mm', '약 600 ℓ/분', 600, 0), ('소화전', '약 700~800 ℓ/분', 700, 800))):
                yy = y + 70 + i * 42; D.txt(X, yy - 1, 110, n, 28, '#FFFFFF', .4 + i * .3); u = .78
                D.bar(X + 120, yy, a * u, 34, '#3E8FD8' if i < 2 else OR, .5 + i * .3, .8, radius=4, shape='round')
                if b: D.bar(X + 120 + a * u, yy, (b - a) * u, 34, 'rgba(232,89,12,.42)', 1.8, .3)
                D.txt(X + 136 + (b or a) * u, yy - 1, 300, v, 28, '#FFFFFF', .9 + i * .3)
    if shot == 'assign':
        if k == 0:
            n = ['생명보호', '외부확대방지', '내부확대방지', '화재진압', '점검 · 조사']; g = (W - 5 * 186) / 4
            for i, t in enumerate(n):
                xx = X + i * (186 + g); D.box(xx, y + 70, 186, 66, 'RECEO'[i], 44, on=[OR, '#C9571B', '#A85A33', '#7D5F54', '#55627A'][i], d=.35 + i * .28, anim='flip')
                D.txt(xx - 10, y + 143, 206, t, 31, '#FFFFFF', .5 + i * .28, 'center')
                if i < 4: D.bar(xx + 186 + 3, y + 101, g - 6, 4, 'rgba(255,255,255,.5)', .55 + i * .28, .2)
        if k == 1: D.tags(['목표', '위치', '수행 임무', '단위지휘관'], num=True, c=BL, fs=36)
        if k == 2: D.loop(['임무 지시', '효과가 있는가 평가', '없으면 조정'])
    if shot == 'request':
        if k == 0:
            D.box(X, Y, 250, 104, '선착대장<br>추가 소방력 판단', 29, on=TL, d=.35, anim='left')
            D.bar(X + 266, Y + 74, 560, 8, '#39435C', .6, .7); D.bar(X + 266, Y + 74, 560, 8, OR, 1.0, 2.4)
            D.txt(X + 662, y + 17, 380, '도착까지 시간이 걸린다', 30, '#FFC9A6', .9, 'right')
            D.o.append(img('s-dia-pump.png', X + 270, Y + 2, 104, 72, fit='contain', anim='path', path='M %.0f %.0f L %.0f %.0f' % (X + 322, Y + 41, X + 776, Y + 41.5), delay=1.0, dur=2.4, rd=0, step=1))
            D.box(X + 842, Y, 200, 104, '자원 도착', 34, on=OR, d=3.2, anim='pop')
        if k == 1: D.chain(['선착대장', '상황실', '현장에 필요한<br>유관기관'], c=BL, on=(1,), fs=34)
        if k == 2:
            e = D.chain(['필요하면', '선착대장이 <b style="color:#FFC9A6">건의</b>'], w=540, fs=33); D.arr(X + 550, Y + 52, e + .1, 48)
            D.box(X + 612, y + 74, 430, 54, '대응단계 발령', 32, on=OR, d=e + .3, anim='left'); D.box(X + 612, y + 138, 430, 54, '통제단 가동', 32, on=OR, d=e + .55, anim='left')
    if shot == 'risk':
        if k == 0:
            D.lane('내부', ['급격한 연소 확대', '붕괴 징후'], y + 72, RD, fs=31); D.lane('외부', ['낙하물', '전기', '가스'], y + 134, BL, d=.9, fs=31)
        if k == 1: D.loop(['상황이 바뀐다', '다시 평가한다', '대원에게 알린다'], c='#3E8FD8')
        if k == 2:
            e = D.chain(['위험하다고 판단', '진입 금지'], on=(1,), c=RD, w=640, fs=36)
            D.txt(X + 680, Y + 2, 362, '지휘관의 <b style="color:#FFFFFF">권한</b>이자<br><b style="color:#FFFFFF">책임</b>이다', 34, '#D5DEEE', e + .2, h=104)
    if shot == 'safety':
        if k == 0:
            D.tags(['위치', '인원', '상태'], w=480, c=TL, on=(0, 1, 2), fs=36); D.arr(X + 494, Y + 52, .9, 50)
            for i, (n, w, h) in enumerate((('s-dia-pump.png', 150, 101), ('s-dia-tank.png', 154, 96), ('s-dia-amb.png', 140, 99))): D.pic(n, X + 562 + i * 164, y + 60, w, h, 1.1 + i * .2)
            D.txt(X + 556, y + 160, 486, '모든 출동대에 공유 · 전파', 27, '#FFFFFF', 1.7, 'center')
        if k == 1: D.chain(['비상탈출로 확보', '신속동료구조팀<br>(RIT)', '그다음 진입'], c=BL, on=(0, 1), fs=33)
        if k == 2:
            D.o.append(S(X + 250, y + 18, 230, 44, RD, '"긴급탈출" × 5', 29, radius=8, anim='pop', delay=.4, nogrow=1, step=3))
            D.txt(X + 500, y + 20, 210, '사이렌', 28, '#D5DEEE', .7)
            for i in range(3): D.o.append(S(X + 596 + i * 152, y + 18, 96, 44, OR, '5초', 27, radius=6, anim='wipe', delay=.8 + i * .3, nogrow=1, step=3)); 
            for i in range(2): D.txt(X + 692 + i * 152, y + 22, 56, '3초', 24, '#FFC9A6', 1.0 + i * .3, 'center')
            yy = y + 112; D.bar(X + 60, yy, W - 120, 6, 'rgba(255,255,255,.35)', 1.6, .9)
            ps = [(X + 60, '1차 전파'), (X + 60 + (W - 120) * 2 / 7, '2차 전파'), (X + W - 60, '인원점검')]
            for i, (px, t) in enumerate(ps):
                D.bar(px - 13, yy - 10, 26, 26, OR if i < 2 else WH, 1.7 + i * .5, .3, anim='pop', shape='ellipse', radius=13)
                D.txt(px - (60 if i != 1 else 90), yy + 24, 180, t, 31, '#FFFFFF', 1.8 + i * .5, 'left' if i == 0 else 'center' if i == 1 else 'left', wt=800)
            D.txt(ps[0][0] + 20, yy - 44, ps[1][0] - ps[0][0] - 40, '2분 안에', 28, '#FFC9A6', 2.1, 'center'); D.txt(ps[1][0] + 20, yy - 44, ps[2][0] - ps[1][0] - 40, '5분 안에', 28, '#FFC9A6', 2.6, 'center')
    if shot == 'radio':
        if k == 0:
            e = D.chain(['호출', '응답', '송신', '복창'], on=(3,), c=OR, w=690, fs=36, num=True, y=Y + 4, h=100)
            D.txt(X + 720, Y + 4, 322, '복창이 있어야<br><b style="color:#FFFFFF">전달된 것</b>이다', 33, '#D5DEEE', e + .2, h=100)
        if k == 1:
            D.box(X, Y, 514, 104, '불필요한 교신 <b style="color:#FFB0A6">✕</b> 막는다', 34, d=.35, anim='left'); D.box(X + 528, Y, 514, 104, '무전 불능 <b style="color:#8FC2FF">›</b> 조치를 정한다', 34, d=.7, anim='left')
        if k == 2:
            D.bar(X + 226, y + 92, 580, 10, 'rgba(255,255,255,.22)', .3, .6); D.bar(X + 226, y + 162, 580, 10, 'rgba(232,89,12,.4)', .6, .5)
            D.txt(X, y + 74, 210, '일반 무전', 30, '#AEBBD2', .4); D.txt(X, y + 144, 230, '긴급 보고', 31, '#FFB98A', .7, wt=800)
            for yy, c, x2, du, q in ((97, '#93A1BC', 420, 2.6, .9), (167, OR, 790, 1.1, 1.2)):
                D.o.append(S(X + 226, y + yy - 14, 28, 28, c, shape='ellipse', radius=14, anim='path', path='M %.0f %.0f L %.0f %.0f' % (X + 240, y + yy, X + x2, y + yy + .5), delay=q, dur=du, step=3))
            D.txt(X + 270, y + 114, 500, '위험지역 대원 · 지휘선을 건너 직접', 27, '#FFFFFF', 1.4, 'center')
            D.box(X + 822, y + 72, 220, 118, '지휘관', 36, on=OR, d=2.1, anim='pop')
    if shot == 'handover':
        if k == 0: D.chain(['가능한 대면으로', '인수인계<br>브리핑', '적절한 시점에<br>모든 구성원에게 알림'], c=TL, on=(1,), fs=32)
        if k == 1: D.tags(['구조대상자', '화재상황', '대응활동 및 추가<br>소방력 현황', '위험요소'], num=True, c=BL, fs=33)
        if k == 2:
            a = 560; D.bar(X, y + 126, a, 60, TL, .4, .8, radius=8, shape='round'); D.bar(X + a, y + 126, W - a, 60, OR, 1.9, .7, radius=8, shape='round')
            D.txt(X, y + 134, a, '선착대장이 지휘', 32, '#FFFFFF', .9, 'center', wt=800); D.txt(X + a, y + 134, W - a, '상급 지휘관이 지휘', 32, '#FFFFFF', 2.3, 'center', wt=800)
            D.bar(X + 300, y + 112, 5, 14, WH, 1.2, .3); D.bar(X + a - 3, y + 112, 6, 78, WH, 1.7, .3)
            D.txt(X + 120, y + 74, 365, '도착 즉시 이양 준비', 28, '#FFFFFF', 1.3, 'center'); D.txt(X + a - 60, y + 74, 120, '인수', 28, '#FFB98A', 1.8, 'center', wt=800)
            D.txt(X + 640, y + 74, 402, '인수하지 않으면 개입하지 않는다', 27, '#D5DEEE', 2.5, 'right')
    if shot == 'qa':
        if k == 0: D.tags(['지휘통제절차', '평가 전반'], c=TL, on=(0,), fs=36)
        if k == 1:
            D.chain(['가상(VR) 현장지휘', '확인하지 못한 역량', '질문으로<br>다시 평가 · 5분'], c=BL, on=(2,), fs=32)
        if k == 2: D.chain(['결론 먼저', '판단한 근거', '절차 용어로 짧게'], c=OR, on=(0,), fs=36, num=True, y=Y + 4, h=100)
    return D.o
