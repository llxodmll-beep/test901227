"""12쪽 「5 · 100 · 14 · 5 › 평가표의 뼈대」 — 선착대장 14쪽(흩어진 칸이 제자리로 · 숫자 넷)을 바탕으로, 칸 길이 = 배점 · 칸 안에 지표 이름을 더함(2026-12-30 사용자 요청)
build(T, S, I, C, CP, IT) → 요소 목록. 클릭 1 항목 · 2 배점 · 3 지표 이름 · 4 주요행동지표 · 5 현장대응관리 · 6 핵심"""
import random
INK, DARK, SUB, OR, ORL = '#FFFFFF', '#0B1121', '#D3DCEC', '#D2591B', '#FFA45C'
COL = {3: '#22304C', 5: '#34496F', 7: '#6A8CC4', 10: '#CCD9F0'}
BR = {'출동 중 정보수집·전파·지원': '출동 중 정보수집·<br>전파·지원', '지휘권 인수 및 선언': '지휘권 인수<br>및 선언', '출동대 임무 지시 및 조정': '출동대 임무<br>지시 및 조정', '필요자원 판단 및 요청': '필요자원<br>판단 및 요청', '효율적 의사 소통 및 무전통제': '효율적 의사 소통<br>및 무전통제',
      '인명구조 적절성 및 대원 안전관리': '인명구조 적절성<br>및 대원 안전관리', '대응조직 구축 및 진행상황 관리': '대응조직 구축<br>및 진행상황 관리', '소방력 배치 및 급수체계 운영': '소방력 배치<br>및 급수체계 운영', '전술 우선순위 관리 및 대응': '전술 우선순위<br>관리 및 대응', '최초 상황평가 및 보고': '최초 상황평가<br>및 보고'}
X0, U, Y0, PI, H = 424, 35, 372, 107, 100      # 줄 시작, 1점 = 35px


def build(T, S, I, C, CP, IT):
    o = []; t = lambda *a, **k: o.append(T(*a, **k)); s = lambda *a, **k: o.append(S(*a, **k)); rnd = random.Random(14)
    # 숫자 넷
    for i, (n, u, lab, hot) in enumerate(((5, '개', '평가항목', 0), (100, '점', '만점<br>합격선 70점', 0), (14, '개', '행동지표', 0), (5, '개', '★ 주요행동지표<br>5 × 10점', 1))):
        x = 96 + i * 438; s(x, 210, 414, 138, 'rgba(62,33,24,.92)' if hot else 'rgba(13,20,39,.84)', radius=12, stroke='rgba(240,150,84,.8)' if hot else 'rgba(255,255,255,.2)', sw=2, step=i + 1, delay=.1, anim='wipe', rd=0)
        t(x + 24, 214, 240, 126, '<span data-count="%d">%d</span><span style="font-size:34px">%s</span>' % (n, n, u), 88, ORL if hot else INK, 800, step=i + 1, delay=.25, anim='mask', lh=126 / 88, rk=i + .1)
        t(x + 176, 214, 218, 130, lab, 28, ORL if hot else SUB, 700, align='right', step=i + 1, delay=.4, anim='mask', valign='middle', lh=1.36, rk=i + .2)
    # 흩어진 칸 → 제자리
    n = 0; stars = []
    for r, (c, p) in enumerate(zip(C, CP)):
        y = Y0 + r * PI; x = X0
        t(96, y + 10, 310, 44, c, 32, INK, 800, step=1, delay=.1 * r, rk=10 + r)
        t(96, y + 54, 310, 38, '<b style="color:%s">%d점</b>' % (ORL, p), 28, ORL, 800, step=2, delay=.3 + .1 * r, rk=10 + r + .01)
        t(170, y + 54, 200, 38, '· 지표 %d개' % len(IT[r]), 28, SUB, 700, step=3, delay=.1 * r, anim='rise', rk=10 + r + .02)
        for k, (name, q, st) in enumerate(IT[r]):
            w = q * U - 6; cx, cy = x + w / 2, y + H / 2; dl = 2.62 + n * .045; dark = q >= 7
            dx, dy = rnd.uniform(140, 1780) - cx, rnd.uniform(250, 900) - cy; a = rnd.uniform(-28, 28)
            o.append(dict(S(x, y, w, H, '#3B4F78', str(q), 42, '#C9D5EC', 9, delay=0, dur=3.8, rd=0), anim='path', path='M %.0f %.0f L %.0f %.0f' % (cx, cy, cx, cy), tidy='%.0f %.0f %.0f %.0f %.0f %.0f %.2f %.2f out' % (dx, dy, a, dx + rnd.uniform(-60, 60), dy + rnd.uniform(-40, 40), a + rnd.uniform(-14, 14), 1.9 + n * .045, 1.15)))
            s(x, y, w, H, COL[q], radius=9, delay=dl, dur=.4, anim='pop', rd=0)
            t(x, y, w, H, str(q), 42, DARK if dark else INK, 800, align='center', delay=dl + .1, exit=3, lh=H / 42, rd=0)
            if q == 3:      # 3점 칸은 이름을 칸 오른쪽에
                t(x, y, w, H, '3', 42, INK, 800, align='center', step=3, lh=H / 42, rd=0); t(x + w + 18, y + 8, 520, H - 16, name, 28, INK, 700, step=3, delay=.15 + n * .05, anim='fade', valign='middle', lh=1.3, rk=10 + r + .1 + k * .01)
            elif q == 5:
                t(x + 12, y + 5, 90, 38, '5', 30, INK, 800, step=3, lh=1.2, rd=0); t(x + 10, y + 42, w - 6, 56, BR.get(name, name), 24, INK, 700, step=3, delay=.1 + n * .05, anim='fade', lh=1.1, ls=-.055, rk=10 + r + .1 + k * .01)
            else:      # 숫자는 왼쪽, 이름은 오른쪽 가운데
                L, fs = (76, 28) if q == 10 else (48, 25)
                t(x + 14, y, L - 14, H, str(q), 42, DARK, 800, step=3, lh=H / 42, rd=0); t(x + L, y, w - L - 4, H, BR.get(name, name), fs, DARK, 700, step=3, delay=.1 + n * .05, anim='fade', valign='middle', lh=1.22, ls=-.055, rk=10 + r + .1 + k * .01)
            if st: stars.append((x, y, w))
            x += q * U; n += 1
    for i, (x, y, w) in enumerate(stars):
        s(x - 3, y - 3, w + 6, H + 6, 'rgba(0,0,0,0)', radius=12, stroke=OR, sw=5, step=4, delay=i * .16, anim='pop', rd=0); t(x + w - 66, y + 2, 56, 50, '★', 38, OR, 800, align='right', step=4, delay=i * .16, anim='pop', lh=1.3, rd=0)
    y5 = Y0 + 4 * PI; s(X0 + 392, y5 + 18, 46, 40, 'rgba(0,0,0,0)', radius=8, stroke=OR, sw=5, step=4, delay=.9, rd=0)
    t(X0 + 456, y5 + 10, 900, 56, '주황 테두리 ★ = 주요행동지표', 30, ORL, 700, step=4, delay=.9, rd=0, lh=56 / 30)
    # 가운데 지휘대장이 흩어진 칸을 보다가 사라진다
    q = dict(anim='path', rd=0); o.append(dict(I(868, 470, 184, 420, 'iso/fig-cmdr-b-u-k.webp', delay=0, dur=2.7), fit='fill', path='M 960 680 L 960 680', tidy='0 0 0 0 0 0 2 0.7 out', **q))
    # 머리 둘레 물음표 셋: 선착대장 14쪽과 같은 자리 · 시간(2027-01-02 사용자 요청). 칸이 정리될 때 위로 떠오르며 사라진다
    for x, y, td, dl, du in ((800, 400, '0 10 -14 0 -14 14 1.7 0.5 out', 0, 2.2), (1060, 380, '0 10 12 0 -14 -12 1.8 0.5 out', .15, 2.3), (930, 330, '0 10 4 0 -14 -4 1.9 0.5 out', .3, 2.4)):
        o.append(dict(type='text', x=x, y=y, w=80, h=110, html='?', fs=84, color='#FF9A4D', weight=800, align='center', lh=1.2, path='M %d %d L %d %d' % (x + 40, y + 41, x + 40, y + 55), tidy=td, delay=dl, dur=du, **q))
    # 현장대응관리만 밝게
    for r in (0, 2, 3, 4): s(80, Y0 + r * PI - 4, 1760, PI + (0 if r != 4 else -3), 'rgba(11,17,33,.74)', step=5, exit=6, delay=r * .04, anim='fade', rd=0)
    s(84, Y0 + PI - 6, 1748, H + 12, 'rgba(0,0,0,0)', radius=14, stroke='#FFFFFF', sw=3, step=5, exit=6, delay=.2, anim='fade', rd=0)
    return o
