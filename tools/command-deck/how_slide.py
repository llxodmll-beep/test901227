"""10쪽 「가상 재난 현장에서, 무전으로 평가받는다」 — 선착대장 11쪽 짜임을 공장 화재로. 왼쪽 판(다섯 곳 추첨 · 평가장 · 돌발 상황 · 핵심)
build(T, S, I) → 요소 목록. 클릭 1 추첨 · 2 관찰 · 3 돌발 · 4 핵심"""
OR, ORL, INK, SUB, TEAL = '#D2591B', '#FFA45C', '#FFFFFF', '#D3DCEC', '#2FA4B0'


def build(T, S, I):
    o = []; t = lambda *a, **k: o.append(T(*a, **k)); s = lambda *a, **k: o.append(S(*a, **k)); i = lambda *a, **k: o.append(dict(I(*a, **k), fit='fill'))
    def card(y, h, n, name, chip, cx, cw, st, hot=0):
        s(96, y, 848, h, 'rgba(62,33,24,.94)' if hot else 'rgba(10,17,38,.94)', radius=14, stroke='rgba(240,150,84,.8)' if hot else 'rgba(255,255,255,.18)', sw=2, step=st, anim='rise', rd=0)
        s(120, y + 16, 42, 42, OR if hot else 'rgba(255,255,255,.12)', shape='ellipse', radius=21, stroke='rgba(255,255,255,.45)', sw=0 if hot else 1.5, step=st, delay=.2, anim='pop', rd=0); t(61, y + 20, 160, 34, n, 26, INK, 800, align='center', step=st, delay=.2, anim='fade', rd=0)
        t(176, y + 11, 300, 53, name, 38, ORL if hot else INK, 800, step=st, delay=.25, anim='fade')
        if chip: s(cx, y + 16, cw, 44, 'rgba(240,134,58,.2)' if hot else 'rgba(255,255,255,.08)', chip, 27, '#FFC29A' if hot else '#E4EAF5', radius=22, stroke='rgba(240,150,84,.6)' if hot else 'rgba(255,255,255,.26)', sw=1.5, step=st, delay=.3, anim='fade', weight=700)
    # 1 추첨: 매뉴얼 예시 다섯 곳 → 불빛이 돌고, 오늘 수업(공장)은 따로 둔다
    card(212, 226, '1', '가상환경 추첨', '5곳 중 1곳', 416, 190, 1)
    X = [118, 231, 344, 457, 570]
    for k, (n, f, w, h) in enumerate((('노래방', 'sing', 102, 92), ('고시원', 'gosi', 75, 92), ('공사장', 'site', 69, 92), ('빌라', 'villa', 91, 92), ('아파트', 'apt', 58, 92))):
        i(X[k] + (105 - w) / 2, 287, w, h, 'firstin-s-how-%s.webp' % f, step=1, delay=.4 + k * .1, anim='rise', rd=0)
        t(X[k] - 6, 383, 117, 40, n, 25, SUB, 700, align='center', step=1, delay=.5 + k * .1, anim='fade')
    for n, d in enumerate((1.1, 1.2, 1.32, 1.46, 1.62, 1.82, 2.04, 2.3)):      # 도는 추첨 불빛
        x = X[n % 5]; o.append(dict(S(x, 280, 105, 146, 'rgba(255,255,255,.10)', radius=12, stroke='#FFFFFF', sw=4, step=1, delay=d, anim='path', dur=.18, rd=0), path='M %d 353 L %d 353' % (x + 52, x + 52), tidy='0 0 0 0 0 0 0.1 0.08 out'))
    s(696, 228, 232, 196, 'rgba(240,134,58,.2)', radius=12, stroke=ORL, sw=2.5, step=1, delay=2.6, anim='pop', rd=0)
    t(696, 234, 232, 40, '오늘 수업', 26, '#FFC29A', 800, align='center', step=1, delay=2.7, anim='fade')
    i(712, 270, 200, 113, 'command-s-how-factory-a.webp', step=1, delay=2.75, anim='zoom', alt='창에서 불이 난 샌드위치패널 공장 미니어처', rd=0)
    t(696, 380, 232, 42, '공장', 30, INK, 800, align='center', step=1, delay=2.85, anim='fade')
    # 2 관찰: 두 방, 화면 + 무전
    card(450, 246, '2', '관찰 방식', '화면 + 무전', 118, 218, 2); o[-1]['y'] = 520
    t(118, 576, 240, 100, '서로 얼굴은<br>안 보인다', 34, INK, 800, step=2, delay=.45, lh=1.3, anim='fade')
    i(436, 454, 490, 239, 'command-s-how-room-a.webp', step=2, delay=.4, anim='zoom', alt='왼쪽 방에서 응시자가 공장 화재 화면을 보며 무전하고, 오른쪽 방에서 평가관 3명이 같은 화면을 보며 적는다.', rd=0)
    s(500, 654, 124, 36, 'rgba(10,17,38,.94)', '응시자', 25, INK, radius=18, step=2, delay=.9, anim='rise', weight=700)
    s(690, 654, 214, 36, 'rgba(10,17,38,.94)', '평가관 3명 이상', 25, INK, radius=18, step=2, delay=1.1, anim='rise', weight=700, ls=-.04)
    # 3 돌발: 절차대로 지휘하는 중에
    card(708, 172, '3', '돌발 상황', '지휘 중 갑자기', 380, 222, 3, 1)
    i(128, 762, 112, 115.5, 'iso/fig-cmdr-point-l-u5.webp', step=3, delay=.3, anim='rise', rd=0)
    t(262, 776, 330, 92, '절차대로 지휘하다가<br><b style="color:%s">붕괴 조짐</b>을 만난다' % ORL, 32, INK, 700, step=3, delay=.5, lh=1.34, anim='fade')
    i(694, 720, 236, 148, 'command-s-how-risk-a.webp', radius=10, step=3, delay=.9, anim='zoom', alt='지붕이 처지고 벽 패널이 밖으로 밀려 나온 공장', rd=0)
    s(694, 720, 236, 148, 'rgba(0,0,0,0)', radius=10, stroke=ORL, sw=2.5, step=3, delay=1.0, anim='fade', rd=0)
    s(610, 770, 58, 58, '#C93F3B', shape='ellipse', radius=29, step=3, delay=.75, anim='pop', emph='pulse', rd=0); t(599, 770, 80, 58, '!', 40, INK, 800, align='center', step=3, delay=.8, anim='fade', valign='middle', rd=0)
    # 핵심
    s(96, 892, 848, 108, 'rgba(10,17,38,.96)', radius=12, stroke='rgba(255,164,92,.6)', sw=2, step=4, anim='rise', rd=0)
    t(126, 892, 110, 108, '핵심', 38, '#F0863A', 800, step=4, anim='fade', valign='middle')
    t(246, 892, 560, 108, '말 없는 판단은 안 보인다<br><span style="color:%s">무전과 행동으로</span> 보여야 한다' % ORL, 35, INK, 800, step=4, delay=.2, lh=1.36, anim='fade', valign='middle')
    i(830, 884, 40, 119, 'firstin-s-radio-b.webp', step=4, delay=.3, anim='rise', rd=0); i(878, 906, 49, 58, 'firstin-s-wave-b.svg', step=4, delay=.8, anim='wipe', rd=0)
    for n, e in enumerate(e for e in o if e.get('html')): e['rk'] = round(1 + n * .01, 2)
    return o
