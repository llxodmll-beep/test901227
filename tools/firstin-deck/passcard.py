# -*- coding: utf-8 -*-
"""「합격은 두 조건을 모두 채워야 한다」 왼쪽 판(2026-12-30 사용자 요청 — 선착대장 12쪽 · 지휘대장 10쪽이 함께 쓴다).
조건 1 = 선착대장 모양(0~70 회색, 합격선부터 청록) / 조건 2 = 지휘대장 모양(별 칸 + 과반수 문장) / 평가 뒤 기한 = 시간 자(10일 · 30일을 실제 길이로) + 합격 · 불합격 갈래 / 핵심.
클릭 1 조건 1 · 2 조건 2 · 3 불합격이 되는 경우 · 4 평가 뒤 · 5 핵심.  build(별 개수, 핵심 문장) → 요소 목록"""
OR, ORL, TEAL, RED, INK, SUB, MUTE = '#D2591B', '#FFB98A', '#1F8A93', '#C8433A', '#FFFFFF', '#D3DCEC', '#A9B7D0'
CARD, LINE = 'rgba(13,20,39,.88)', 'rgba(255,255,255,.16)'


def T(x, y, w, h, html, fs, color, weight=800, align='left', **k): return dict(dict(id='', type='text', x=x, y=y, w=w, h=h, html=html, fs=fs, color=color, weight=weight, align=align, lh=1.32, ls=-.02, anim='fade'), **k)
def S(x, y, w, h, fill, html='', fs=26, color='#FFFFFF', **k): return dict(dict(id='', type='shape', x=x, y=y, w=w, h=h, shape='round', fill=fill, html=html, fs=fs, color=color, radius=0, weight=700, align='center', anim='fade', lh=1.25), **k)


def build(stars, key):
    o = []; n = [10]
    def t(x, y, w, h, html, fs, col=INK, al='left', wt=800, **k): n[0] += 1; k.setdefault('rk', n[0]); o.append(T(x, y, w, h, html, fs, col, wt, al, **dict(dict(nogrow=1, ls=-.03, lh=round(h / fs, 3) if '<br>' not in html else 1.36), **k)))
    def s(x, y, w, h, fill, html='', fs=26, r=10, **k): o.append(S(x, y, w, h, fill, html, fs, '#FFFFFF', shape='round' if r else 'rect', radius=r, **dict(dict(nogrow=1), **k)))
    big = lambda a, b, c=38: '<b style="font-size:%dpx;color:%s">%s</b>%s' % (c, ORL, a, b)
    # 조건 1
    s(96, 212, 848, 164, CARD, r=14, stroke=LINE, sw=2, step=1, anim='wipe'); s(124, 238, 108, 44, TEAL, '조건 1', step=1, delay=.2, rd=0); t(252, 222, 420, 78, '<span data-count="70">70</span>점 이상', 62, step=1, delay=.3, anim='mask'); t(668, 240, 248, 40, '총점 100점 만점', 29, SUB, 'right', 700, step=1, delay=.4)
    X, W, Y = 124, 792, 314; q = X + W * .7
    s(X, Y, W, 18, 'rgba(255,255,255,.1)', r=9, step=1, rd=0); s(X, Y, W * .7, 18, '#8FA6C6', r=9, step=1, anim='wipe', delay=.35, dur=1.3, rd=0); s(q, Y, W * .3, 18, '#2BA7A0', r=9, step=1, anim='wipe', delay=1.7, dur=.6, rd=0); s(q - 3, Y - 8, 6, 34, OR, r=0, step=1, anim='pop', delay=1.6, rd=0)
    t(X, Y + 24, 80, 34, '0', 25, MUTE, step=1, rd=0); t(q - 60, Y + 24, 120, 34, '70', 28, ORL, 'center', step=1, delay=1.6, rd=0); t(X + W - 80, Y + 24, 80, 34, '100', 25, MUTE, 'right', step=1, rd=0)
    # 조건 2
    s(96, 390, 848, 164, 'rgba(62,33,24,.92)', r=14, stroke='rgba(240,150,84,.72)', sw=2, step=2, anim='wipe'); s(124, 414, 108, 44, OR, '조건 2', step=2, delay=.2, rd=0); t(252, 398, 420, 78, '최저점 없음', 62, step=2, delay=.3, anim='mask'); t(628, 416, 288, 40, '주요행동지표 %d개' % stars, 29, ORL, 'right', 700, step=2, delay=.4)
    for i in range(stars):
        last = i == stars - 1; x = 124 + i * 68
        s(x, 478, 58, 58, 'rgba(255,255,255,.16)', r=10, step=2, delay=round(.5 + .1 * i, 2), anim='pop', rd=0); t(x - 10, 478, 78, 58, '★', 34, ORL, 'center', step=2, delay=round(.5 + .1 * i, 2), anim='pop', rd=0, **(dict(exit=3) if last else {}))
        if last: s(x, 478, 58, 58, RED, r=10, step=3, anim='pop', rd=0); t(x - 10, 478, 78, 58, '✕', 34, INK, 'center', step=3, anim='pop', rd=0)
    x = 124 + stars * 68 + 10; t(x, 470, 944 - 16 - x, 76, '하나라도 평가관 <b>과반수</b>가 최저점을 주면<br><b style="color:#FFA7A0">총점과 상관없이 불합격</b>', 27 if stars > 4 else 29, step=3, delay=.2, anim='mask', wt=700)
    # 평가 뒤: 시간 자
    k = dict(step=4); s(96, 568, 848, 310, 'rgba(13,20,39,.95)', r=14, stroke=LINE, sw=2, anim='rise', **k)
    A, D = 160, 16.7; B, C = A + 10 * D, A + 40 * D
    s(A, 640, B - A, 12, OR, r=0, anim='wipe', dur=.5, delay=.4, rd=0, **k); s(B, 640, C - B, 12, '#5C8FD6', r=0, anim='wipe', dur=1.1, delay=1.0, rd=0, **k)
    t(A - 14, 578, B - A + 28, 54, big(10, '일 이내'), 27, al='center', rk=41, delay=.5, **k); t(B, 578, C - B, 54, big(30, '일 이내'), 27, al='center', rk=43, delay=1.2, **k)
    for px, lab, w, d, rk, c in ((A, '평가 종료', 130, .35, 40, '#8FA6C6'), (B, '결과 통보', 150, .9, 42, OR), (C, '이의신청 마감', 210, 2.0, 44, '#5C8FD6')):
        s(px - 14, 632, 28, 28, c, r=14, stroke='#FFFFFF', sw=3, anim='pop', delay=d, rd=0, **k); t(px - w / 2, 664, w, 38, lab, 28, al='center', rk=rk, delay=d, **k)
    # 갈래: 합격 / 불합격
    g = 'rgba(255,255,255,.45)'; s(B - 1, 702, 3, 24, g, r=0, anim='fade', delay=2.2, rd=0, **k); s(B, 712, 412, 3, g, r=0, anim='wipe', delay=2.3, rd=0, **k); s(B + 410, 712, 3, 14, g, r=0, delay=2.5, rd=0, **k)
    for x, w, c, lab, sub, d in ((112, 402, TEAL, '합격', '인증 다음 해부터', 2.3), (526, 402, RED, '불합격', '미응시도 포함', 2.6)):
        s(x, 726, w, 140, 'rgba(255,255,255,.07)', r=10, stroke=c, sw=2, anim='rise', delay=d, rd=0, **k); pw = 84 if lab == '합격' else 104
        s(x + 14, 736, pw, 36, c, lab, 25, 8, anim='rise', delay=d, rk=50 if lab == '합격' else 60, **k); t(x + pw + 28, 736, 270, 36, sub, 26, SUB, wt=700, anim='rise', delay=d, **dict(k, rk=51 if lab == '합격' else 61))
    for i in range(3): s(126 + i * 126, 782, 120, 34, ('#1F8A93', '#1B7680', '#17626C')[i], '2년', 24, 6, anim='wipe', dur=.35, delay=round(2.6 + .3 * i, 2), rd=0, **k)
    t(126, 822, 392, 40, big(2, '년마다 보수교육', 34), 27, rk=52, delay=2.9, anim='fade', **k)
    for x, w, lab, c, d in ((540, 92, '✕ 1회', '#8E3A36', 2.9), (638, 92, '✕ 2회', RED, 3.15), (768, 146, '다음 회차', 'rgba(255,255,255,.05)', 3.5)):
        s(x, 782, w, 34, c, r=6, anim='pop', delay=d, rd=0, **dict(k, **(dict(stroke='rgba(255,255,255,.4)', sw=2) if w > 100 else {}))); t(x - 10, 782, w + 20, 34, lab, 24, INK, 'center', anim='fade', delay=d, rd=0, **k)
    t(734, 780, 30, 38, '→', 28, ORL, 'center', delay=3.4, rd=0, **k); t(540, 822, 382, 40, big(2, '회 연속이면 다음 회차 응시 불가', 32), 25, rk=62, delay=3.2, anim='fade', **k)
    # 핵심
    s(96, 892, 848, 84, 'rgba(10,17,38,.95)', r=10, stroke='rgba(255,164,92,.42)', sw=2, step=5, anim='wipe', rk=800); s(96, 892, 132, 84, 'rgba(0,0,0,0)', '<span style="color:#FFA45C">핵심</span>', 38, 10, step=5, anim='left', rk=800); t(246, 892, 686, 84, key, 34, step=5, delay=.25, anim='mask', rk=801)
    for i, e in enumerate(o): e['id'] = 'pc%02d' % i
    return o
