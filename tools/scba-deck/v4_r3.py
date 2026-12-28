#!/usr/bin/env python3
"""공기호흡기 V4 3차 다듬기(2026-12-27 사용자 지시: 한 장씩 박스 · 글씨 · 애니메이션을 발전).
V4 파일을 그 자리에서 고친다(같은 장을 다시 돌려도 결과가 같다).  쓰기: python3 tools/scba-deck/v4_r3.py 1 [2 …]"""
import json, sys, datetime
D = 'taestep/decks/'
N4 = '공기호흡기 착용 이론 · 실습 (소방안전관리자 120분) V4'
V4 = D + N4 + '.json'
BG, INK, HEAD, SUB, AMB, WARN = '#17181A', '#ECE9E2', '#F4F1EA', '#B9B4AA', '#E8A45C', '#F2705F'
LINE = 'rgba(236,233,226,0.16)'
NUM = 'Bebas Neue'
def el(s, i): return next(e for e in s['els'] if e['id'] == i)
def drop(s, *ids): s['els'] = [e for e in s['els'] if e['id'] not in ids and not any(e['id'].startswith(p[:-1]) for p in ids if p.endswith('*'))]
def T(i, x, y, w, h, html, fs=24, color=INK, weight=500, **kw):
    return dict(dict(id=i, type='text', x=x, y=y, w=w, h=h, html=html, fs=fs, color=color, weight=weight, align='left', lh=1.3, anim='rise'), **kw)
def R(i, x, y, w, h, fill=LINE, **kw):
    return dict(dict(id=i, type='shape', shape='rect', x=x, y=y, w=w, h=h, fill=fill, html='', fs=24, color=INK, radius=0, anim='wipe'), **kw)
def big(n, unit, size=76, usz=30):
    return f'<span style="font-size:{size}px;font-weight:400;color:{HEAD};letter-spacing:0.01em">{n}</span><span style="font-size:{usz}px;font-weight:700;color:{HEAD}"> {unit}</span>'
def cnt(v): return f'<span data-count="{v}">{v}</span>'
def note(s, n, t):
    k = f'[V4 3차 {n}장]'; s['notes'] = '\n'.join(l for l in (s.get('notes') or '').split('\n') if not l.startswith(k)) + f'\n{k} {t}'

def p1(s):
    # 한 줄로 흘려 쓴 「교육생 약 80명 · 120분 · 2인 1조 착용 실습」 → 숫자 세 칸(가는 선 사이, 숫자는 굴러서 멈춤)
    drop(s, 's0007', 'r3-1*')
    el(s, 's0001').update(y=206, delay=0)
    el(s, 's0004').update(y=268, delay=0.15)
    el(s, 's0005').update(y=580, delay=0.85)
    X = [128, 420, 712]; lab = ['교육생', '교육 시간', '착용 실습']
    val = [f'<span style="font-size:30px;font-weight:700;color:{HEAD}">약 </span>' + big(cnt(80), '명'), big(cnt(120), '분'),
           big('2', '인') + '&nbsp;' + big('1', '조')]
    add = [R('r3-1l', 128, 676, 820, 1, delay=1.05, dur=0.7)]
    for k in range(3):
        if k: add.append(R(f'r3-1v{k}', X[k] - 28, 700, 1, 104, anim='fade', delay=1.15 + k * 0.1))
        add.append(T(f'r3-1a{k}', X[k], 696, 250, 36, lab[k], 24, SUB, 600, ls=0.06, delay=1.15 + k * 0.1))
        add.append(T(f'r3-1b{k}', X[k], 728, 262, 84, val[k], 24, HEAD, 600, font=NUM, lh=1.1, delay=1.2 + k * 0.1, **({'count': 'odo'} if k < 2 else {})))
    i = next(j for j, e in enumerate(s['els']) if e['id'] == 's0010'); s['els'][i:i] = add
    el(s, 's0010').update(anim='wipe', delay=1.6, dur=0.7)
    el(s, 's0011').update(delay=1.75); el(s, 's0012').update(delay=1.8)
    note(s, 1, '아래 한 줄 정보를 숫자 세 칸(교육생 약 80명 · 교육 시간 120분 · 착용 실습 2인 1조)으로, 가는 선이 먼저 그어지고 숫자가 굴러서 멈춤. 문구 · 수치는 그대로(「교육 시간」 꼬리표만 더함)')

def p2(s):
    # 수상 묶음을 한 판(상자)에 담고, 인물 사진과 바탕의 경계를 흐리게, 경력 줄은 선이 그어지는 속도에 맞춰 점 · 글이 차례로
    drop(s, 'r3-2*')
    i = next(j for j, e in enumerate(s['els']) if e['id'] == 's2-portrait') + 1
    N = 24; W = 10                                        # 엔진의 채움은 단색만 받으므로 얇은 띠 24개로 경계를 흐린다
    s['els'][i:i] = [R(f'r3-2f{k}', 650 - (N - k) * W, 0, W + 1, 1080, 'rgba(23,24,26,%.3f)' % (((k + 1) / N) ** 1.6), anim='none', step=0) for k in range(N)]
    i = next(j for j, e in enumerate(s['els']) if e['id'] == 's2-award-photo')
    s['els'][i:i] = [R('r3-2p', 744, 298, 1132, 278, '#1F2023', step=1, dur=0.7, delay=0), R('r3-2pb', 744, 298, 4, 278, AMB, step=1, anim='fade', delay=0.45)]
    el(s, 's2-award-photo').update(delay=0.15, dur=0.8)
    seq = ['s2-award-date', 's2-award-title', 's2-award-city', 's2-award-rule', 's2-ai-title', 's2-ai-sub', 's2-ai-sep', 's2-drone-title', 's2-drone-sub']
    for k, i in enumerate(seq):
        e = el(s, i); e['delay'] = round(0.3 + k * 0.07, 2)
        if e['anim'] == 'swingr': e['anim'] = 'wipe' if e['type'] == 'shape' else 'rise'
    el(s, 's2-career-line').update(anim='fade', delay=0); el(s, 's2-career-prog').update(delay=0.2, dur=2.4)
    for k in range(7):
        t = [0.2, 0.35, 0.55, 0.78, 1.05, 1.45, 2.1][k]          # 선이 그 자리에 닿는 때(선은 빨리 나가다 천천히 멈춘다)
        el(s, f's2-career-dot-{k}').update(anim='pop', delay=t)
        el(s, f's2-career-tick-{k}').update(anim='fade', delay=round(t + 0.05, 2))
        el(s, f's2-career-date-{k}').update(anim='rise', delay=round(t + 0.1, 2))
        el(s, f's2-career-role-{k}').update(anim='rise', delay=round(t + 0.17, 2))
    el(s, 's2-career-now').update(anim='rise', delay=2.35)
    el(s, 's2-lic-rule').update(anim='wipe', delay=0, dur=0.7); el(s, 's2-lic-label').update(anim='rise', delay=0.15)
    for k in range(3): el(s, f's2-lic-b{k}').update(anim='rise', delay=round(0.25 + k * 0.1, 2))
    for e in s['els']: e.pop('ao', None)                       # 회전 등장의 기준점이 남으면 점이 줄 밖에서 날아온다
    note(s, 2, '수상 묶음을 한 판(어두운 상자 + 호박색 세로 줄)에 담음, 인물 사진과 바탕 경계를 흐리게, 경력 줄은 선이 그어지는 속도에 맞춰 점 · 연도 · 직책이 차례로(3D 회전 등장 → 떠오르기). 문구 · 클릭 3번 그대로')
    # 전체 점검(2026-12-28): 휴대폰 세로 목록에서 연도 바로 아래에 직책이 오게(rk), 시간은 3장 1분에 포함이라 비움(합계 120분)
    s['time'] = ''
    R_ = ['s2-stat-0', 's2-stat-1', 's2-stat-2', 's2-award-date', 's2-award-title', 's2-award-city', 's2-ai-title', 's2-ai-sub', 's2-drone-title', 's2-drone-sub']
    R_ += [f's2-career-{t}-{k}' for k in range(7) for t in ('date', 'role')] + ['s2-career-now', 's2-lic-label', 's2-lic-b0', 's2-lic-b1', 's2-lic-b2']
    for k, i in enumerate(R_): el(s, i)['rk'] = k + 1


def p3(s):
    # 두 줄 목록 → 클릭마다 하나씩 켜지는 큰 응답판 두 개(2장 수상 상자와 같은 결)
    drop(s, 'r3-3*', 's3-r1', 's3-r2', 's3-r3')
    el(s, 's3-k').update(y=196); el(s, 's3-t').update(y=244, h=230)
    X = [128, 560]; W = 412; Y = 580; H = 250
    for k in (1, 2):
        x = X[k - 1]
        i = next(j for j, e in enumerate(s['els']) if e['id'] == f's3-n{k}')
        s['els'][i:i] = [R(f'r3-3p{k}', x, Y, W, H, 'rgba(38,39,43,0.92)', step=k, dur=0.6, delay=0),
                         R(f'r3-3b{k}', x, Y, W, 4, AMB, step=k, dur=0.7, delay=0.25),
                         R(f'r3-3l{k}', x + 32, Y + 172, W - 64, 1, step=k, dur=0.5, delay=0.6)]
        n = el(s, f's3-n{k}'); n.pop('ao', None)
        n.update(x=x + 32, y=Y + 28, w=100, h=64, html=str(k), font=NUM, fs=60, weight=400, lh=1, color=SUB, anim='rise', delay=0.3, dur=0.6)
        el(s, f's3-a{k}').update(x=x + 32, y=Y + 100, w=W - 48, h=56, fs=40, color=HEAD, lh=1.3, ls=-0.02, anim='rise', delay=0.4)
        h = el(s, f's3-h{k}'); h.pop('ao', None)
        h.update(x=x + 32, y=Y + 188, w=W - 64, h=44, fs=30, color=AMB, weight=700, align='left', anim='rise', delay=0.7, dur=0.6)
    note(s, 3, '두 줄 목록을 큰 응답판 두 개로 — 클릭 1 「보관함 위치를 안다 · 손 들기」, 클릭 2 「직접 써 본 적이 있다 · 손 그대로」. 판이 깔리고 위 호박색 선이 그어진 뒤 글이 올라옴. 문구 · 클릭 2번 그대로')

def p4(s):
    # 막대 + 네 줄 목록(표) → 비율 그대로의 큰 막대 하나. 설명은 구간에 바로 붙인다(짧은 구간은 위, 긴 구간은 아래)
    drop(s, 'r3-4*', 's4-bg*', 's4-r0', 's4-r1', 's4-r2', 's4-r3')
    for e in s['els']: e.pop('ao', None)
    U = 1664 / 120; Y = 392; H = 116
    X = lambda m: round(128 + m * U)
    seg = [(0, 20), (20, 24), (24, 112), (112, 120)]
    i = next(j for j, e in enumerate(s['els']) if e['id'] == 's4-b0')
    s['els'][i:i] = [R('r3-4bg', 128, Y, 1664, H, 'rgba(236,233,226,0.07)', anim='wipe', dur=1.0, delay=0.3)]
    for k, (a, b) in enumerate(seg):
        if k == 2: continue                                   # 실습은 아래에서 칸 14개로
        el(s, f's4-b{k}').update(x=X(a), y=Y, w=X(b) - X(a) - 4, h=H, anim='wipe', dur=0.6, delay=0)
    # 실습 구간 = 6분 칸 14개 + 여유 4분
    drop(s, 's4-b2'); i = next(j for j, e in enumerate(s['els']) if e['id'] == 's4-b1') + 1
    cells = [R(f'r3-4c{c}', X(24 + 6 * c), Y, X(30 + 6 * c) - X(24 + 6 * c) - 4, H, AMB, step=3, dur=0.32, delay=round(0.07 * c, 2)) for c in range(14)]
    nums = [T(f'r3-4cn{c}', e['x'], Y + H // 2 - 28, e['w'], 56, str(c + 1), 48, '#17181A', 400, font=NUM, lh=1.17, align='center', step=3, anim='fade', dur=0.35, delay=round(0.12 + 0.07 * c, 2), rd=0) for c, e in enumerate(cells)]
    spare = R('r3-4cs', X(108), Y, X(112) - X(108) - 4, H, '#6E563B', step=3, dur=0.32, delay=0.98)
    s['els'][i:i] = cells + nums + [spare, T('r3-4ct', X(108) - 4, Y + H // 2 - 18, X(112) - X(108) + 4, 36, '여유', 24, HEAD, 700, ls=-0.04, lh=1.5, align='center', step=3, anim='fade', dur=0.4, delay=1.15, rd=0)]
    for k, m in enumerate((0, 20, 24, 112, 120)):
        t = el(s, f's4-tk{k}'); w = 100
        t.update(y=Y + H + 10, w=w, x=X(m) - (0 if k == 0 else w if k == 4 else w // 2), align='left' if k == 0 else 'right' if k == 4 else 'center')
    def num(k, fs, u):
        n = el(s, f's4-n{k}'); v = n['html'].split('data-count="')[1].split('"')[0]
        n.update(fs=fs, lh=1, anim='rise', dur=0.6, delay=0.25, html=f'<span data-count="{v}">{v}</span><span style="font-size:{u}px;font-weight:700;font-family:var(--font);letter-spacing:0"> 분</span>')
        return n
    # 위: 안내(20분 자리) · 정리(120분 자리)
    for k, x, al, lx in ((1, X(20), 'left', X(20)), (3, 1092, 'right', 1790)):
        w = 700
        num(k, 72, 30).update(x=x if al == 'left' else 1652, y=228, w=140, h=76, align=al)
        el(s, f's4-m{k}').update(x=x + 92 if al == 'left' else 1162, y=238, w=540, h=58, fs=40, align=al, anim='rise', dur=0.6, delay=0.33)
        el(s, f's4-d{k}').update(x=x, y=306, w=w, h=46, fs=30, align=al, anim='rise', dur=0.6, delay=0.41)
        s['els'].append(R(f'r3-4l{k}', lx, 358, 2, 34, SUB, step=k + 1, anim='fade', dur=0.5, delay=0.15))
    # 아래: 이론 · 실습
    num(0, 104, 34).update(x=128, y=586, w=300, h=108)
    el(s, 's4-m0').update(x=128, y=700, w=320, h=58, fs=40, anim='rise', dur=0.6, delay=0.33)
    el(s, 's4-d0').update(x=128, y=760, w=330, h=92, fs=30, lh=1.45, html='왜 · 어디에 · 어떻게<br>주의 · 시범', anim='rise', dur=0.6, delay=0.41)
    num(2, 230, 54).update(x=X(24), y=584, w=420, h=230, delay=0.5)
    s['els'].append(T('r3-4k', X(24) + 312, 604, 700, 44, '직접 써 보는 시간', 30, color=AMB, weight=700, step=3, anim='rise', dur=0.6, delay=0.65))
    el(s, 's4-m2').update(x=X(24) + 312, y=650, w=700, h=84, fs=62, weight=800, lh=1.3, color=HEAD, anim='rise', dur=0.6, delay=0.75)
    el(s, 's4-d2').update(x=X(24) + 312, y=744, w=800, h=50, fs=32, anim='rise', dur=0.6, delay=0.85)
    el(s, 's4-r4').update(y=872, delay=0.5)
    el(s, 's4-gk').update(y=906, anim='rise', dur=0.6, delay=0.7)
    el(s, 's4-g').update(x=X(24), y=890, w=600, anim='rise', dur=0.6, delay=0.78)
    el(s, 's4-g2').update(x=1052, y=898, w=740, align='right', anim='rise', dur=0.6, delay=0.86)
    # 휴대폰 세로의 읽기 글: 칸 번호 · 눈금은 빼고(rd=0) 이론 → 안내 → 실습 → 정리 → 목표 순서로(rk)
    el(s, 's4-b0')['rd'] = 0
    for k in range(5): el(s, f's4-tk{k}')['rd'] = 0
    for k in range(4):
        for j, c in enumerate('mnd'): el(s, f's4-{c}{k}')['rk'] = 10 * k + 10 + j
    el(s, 'r3-4k')['rk'] = 29
    for j, i in enumerate(('s4-gk', 's4-g', 's4-g2')): el(s, i)['rk'] = 60 + j
    note(s, 4, '막대 아래 네 줄(표 모양)을 없애고 비율 그대로의 큰 막대 하나로 — 실습 구간은 6분 칸 14개 + 여유 4분이 왼쪽부터 차례로 채워짐. 설명은 해당 구간에 바로 붙임(안내 · 정리는 위, 이론 · 실습은 아래). 문구 · 수치 · 클릭 4번 그대로')

def p5(s):
    # 빈 회색 블록 위에 떠 있던 글 → 글을 품은 계단 세 단. 호박색 선이 단을 따라 올라가고, 결론은 아래 판에
    drop(s, 'r3-5*')
    for e in s['els']: e.pop('ao', None)
    X = [128, 684, 1240]; W = 552; TOP = [460, 370, 280]; BOT = 800
    F = lambda n, t: f'<span style="font-family:var(--font);font-size:{n}px;font-weight:700;letter-spacing:-0.02em">{t}</span>'
    for k in range(3):
        x, y, st = X[k], TOP[k], k + 1
        b = el(s, f's5-b{k}'); s['els'].remove(b)
        b.update(x=x, y=y, w=W, h=BOT - y, html='', fill=['#212225', '#292A2D', '#323337'][k], anim='wipe', dur=0.6, delay=0)
        i = next(j for j, e in enumerate(s['els']) if e['id'] == f's5-n{k}')
        add = [b, R(f'r3-5t{k}', x, y, W + (4 if k < 2 else 0), 4, AMB, step=st, dur=0.7, delay=0.3 if k else 0.2), R(f'r3-5l{k}', x + 32, 726, W - 64, 1, step=st, dur=0.5, delay=0.7),
               T(f'r3-5c{k}', x + 32, 740, W - 64, 40, ['화재예방법 제24조 제5항', '화재예방법 제37조 제1항', '같은 법 시행규칙 제36조'][k], 24, SUB, 500, lh=1.5, step=st, delay=0.8, dur=0.6)]
        if k: add.append(R(f'r3-5r{k}', x, y, 4, 94, AMB, step=st, anim='fade', dur=0.3, delay=0.15))
        s['els'][i:i] = add
        el(s, f's5-n{k}').update(x=x + 32, y=y + 24, w=100, h=60, html=str(k + 1), font=NUM, fs=56, weight=400, lh=1, color=SUB, anim='rise', dur=0.6, delay=0.35)
        el(s, f's5-h{k}').update(x=x + 32, y=y + 88, w=W - 48, h=58, anim='rise', dur=0.6, delay=0.45, color=HEAD)
        el(s, f's5-d{k}').update(x=x + 32, y=y + 148, w=W - 48, h=90, anim='rise', dur=0.6, delay=0.55)
    el(s, 's5-d1').update(y=544, h=170, html=f'근무자에게<br><span style="font-size:46px;font-weight:800;color:{HEAD}">소화 · 통보 · 피난</span><br>훈련과 교육', rdh='근무자에게 소화 · 통보 · 피난 훈련과 교육')
    el(s, 's5-h2').update(y=366, h=150, fs=150, font=NUM, weight=400, lh=1, ls=0, html=F(40, '연&nbsp;') + cnt(1) + F(40, '&nbsp;회 이상 실시'), count='odo', rdh='연 1회 이상 실시')
    el(s, 's5-d2').update(y=540, h=150, fs=150, font=NUM, weight=400, lh=1, ls=0, color=INK, html=F(30, '결과 기록부&nbsp;') + cnt(2) + F(30, '&nbsp;년 보관'), count='odo', rdh='결과 기록부 2년 보관')
    i = next(j for j, e in enumerate(s['els']) if e['id'] == 's5-ck')
    s['els'][i:i] = [R('r3-5p', 128, 844, 1664, 112, '#212225', step=3, dur=0.8, delay=1.0), R('r3-5pb', 128, 844, 4, 112, AMB, step=3, anim='fade', dur=0.4, delay=1.0)]
    el(s, 's5-ck').update(x=160, y=880, w=100, h=40, lh=1.5, anim='rise', dur=0.6, delay=1.3)
    el(s, 's5-c').update(x=270, y=862, w=1480, h=78, fs=50, color=HEAD, delay=1.4)
    el(s, 's5-ck')['rk'] = 1; el(s, 's5-c')['rk'] = 2        # 휴대폰 세로 읽기 글에서 결론은 맨 뒤
    note(s, 5, '빈 블록 위에 떠 있던 글을 계단 안에 담음 — 클릭마다 한 단씩 깔리고 호박색 선이 단을 따라 올라감. 「소화 · 통보 · 피난」 크게, 「1회 · 2년」 큰 숫자(굴러서 멈춤), 결론은 아래 판에. 문구 · 근거 조문 · 클릭 3번 그대로')

def chap(s, n, k, items, X=(128, 420, 712), W=262):
    # 부 표지 네 장(6 · 10 · 14 · 19)의 같은 틀: 큰 번호 + 네 토막 진행 줄 + 제목 + 이 부에서 다룰 세 가지(가는 선이 그어지며 하나씩)
    c = f'c{k}-'; drop(s, f'r3-{n}*', c + 'r')
    el(s, c + 'n').update(x=110 if k == 1 else 124, rd=0, y=142, w=240, h=250, fs=250, lh=1, ls=0, html=cnt(k), anim='rise', dur=0.8, delay=0.1)
    of = 212 if k == 1 else 246
    el(s, c + 'of').update(x=of, y=300, w=120, h=64, html='/ 4', fs=54, delay=0.3, rd=0)
    px = of + 100
    el(s, c + 'p').update(x=px, y=314, w=520, h=42, fs=28, ls=0.02, color=INK, delay=0.45)
    s['els'] += [R(f'r3-{n}s{j}', px + j * 84, 296, 76, 4, AMB if j < k else 'rgba(236,233,226,0.22)', dur=0.35, delay=round(0.4 + j * 0.1, 2)) for j in range(4)]
    el(s, c + 't').update(x=128, y=404, w=960, h=250, fs=96, delay=0.6)
    el(s, c + 's').update(x=X[0], y=742, w=W, h=56, html=items[0], fs=36, weight=700, color=HEAD, lh=1.4, ls=-0.02, delay=1.35)
    s['els'].append(R(f'r3-{n}l', X[0], 712, X[2] + W - X[0], 1, delay=1.05, dur=0.8))
    for j in range(3):
        s['els'].append(R(f'r3-{n}m{j}', X[j], 710, 64, 4, AMB, delay=round(1.3 + j * 0.2, 2), dur=0.4))
        if j: s['els'].append(dict(el(s, c + 's'), id=f'r3-{n}i{j}', x=X[j], html=items[j], delay=round(1.35 + j * 0.2, 2)))

def p6(s):
    chap(s, 6, 1, ['어떤 건물에', '몇 개를', '어디에 두는가'])
    note(s, 6, '부 표지 새 틀 — 번호를 크게(굴러서 멈춤), 네 토막 진행 줄로 4부 가운데 몇 번째인지, 부제 한 줄을 다룰 내용 세 칸으로 나눠 차례로. 문구 · 배경 영상 그대로. 10 · 14 · 19장도 같은 틀(chap)을 쓴다')

def p7(s):
    # 회색 막대 → 땅 아래로 내려간 층과 불 켜진 창이 있는 건물. 「지하층 포함」을 지하 바닥부터 옥상까지 재는 세로 선으로 보인다
    drop(s, 'r3-7*', 's7-l*', 's7-r3')
    for e in s['els']: e.pop('ao', None)
    G = 440; FH = 38; P = 42; X = [128, 690, 1252]; BW = [188, 188, 308]; N = [7, 5, 2]; B = [2, 1, 1]      # B = 지하층 수(설명용 예)
    el(s, 's7-gr').update(y=G, fill='rgba(236,233,226,0.45)', h=2)
    for k in range(3):
        st = k + 1; x = X[k]; w = BW[k]
        for f in range(N[k]):
            ab = f - B[k]                                     # 0 이상이면 지상
            y = G - (ab + 1) * P + 2 if ab >= 0 else G + 6 + (-ab - 1) * P
            t = round(f * 0.08, 2)
            el(s, f'bld-{k}{f}').update(x=x, y=y, w=w, h=FH, fill='#3A3B3E' if ab >= 0 else '#2D2F34', anim='rise', dur=0.5, delay=t)
            if ab == -1: s['els'].append(T(f'r3-7u{k}', x + w // 2 - 28, y + 1, 56, 36, '지하', 24, INK, 600, lh=1.5, align='center', step=st, anim='fade', dur=0.4, delay=0.6, rd=0))
            if ab >= 0:
                n = 5 if k < 2 else 8; gap = w / n
                s['els'] += [R(f'r3-7w{k}{f}{c}', round(x + gap * c + gap / 2 - 9), y + 10, 18, 18, 'rgba(232,164,92,0.85)' if (c * 3 + f * 2 + k) % 4 else '#55565A', step=st, anim='fade', dur=0.4, delay=round(0.55 + f * 0.07 + c * 0.03, 2)) for c in range(n)]
        if k < 2:
            top = G - (N[k] - B[k]) * P + 2; bot = G + 6 + B[k] * P - 4; lx = x + w + 20
            s['els'] += [R(f'r3-7v{k}', lx, top, 2, bot - top, AMB, step=st, anim='fade', dur=0.6, delay=0.8)] + \
                        [R(f'r3-7{c}{k}', lx - 10, yy, 22, 2, AMB, step=st, dur=0.3, delay=0.75) for c, yy in (('a', top), ('b', bot - 2))]
            el(s, f's7-g{k}').update(x=lx + 28, y=250, w=300, h=40, fs=28, color=AMB, weight=700, anim='rise', dur=0.6, delay=0.9)
            el(s, f's7-b{k}').update(x=lx + 28, y=292, w=330, h=150, fs=150, lh=1, anim='rise', dur=0.6, delay=0.7, color=HEAD)
            el(s, f's7-h{k}').update(y=552, h=76, fs=52, color=HEAD, lh=1.35)
            el(s, f's7-s{k}').update(y=636, h=44)
        else:
            el(s, 's7-h2').update(y=540, h=126, color=HEAD); el(s, 's7-s2').update(y=666, h=80)
        el(s, f's7-h{k}').update(anim='rise', dur=0.6, delay=0.45); el(s, f's7-s{k}').update(anim='rise', dur=0.6, delay=0.55)
        i = next(j for j, e in enumerate(s['els']) if e['id'] == f's7-e{k}')
        s['els'][i:i] = [R(f'r3-7p{k}', x, 756, 540, 116, '#212225', step=st, dur=0.6, delay=0.7)]
        el(s, f's7-e{k}').update(x=x + 28, y=768, w=500, h=92, fs=30, lh=1.5, anim='rise', dur=0.6, delay=0.95)
    el(s, 's7-e2').update(y=790, h=48)
    i = next(j for j, e in enumerate(s['els']) if e['id'] == 's7-wk')
    s['els'][i:i] = [R('r3-7q', 128, 896, 1664, 88, '#212225', step=4, dur=0.7), R('r3-7qb', 128, 896, 4, 88, AMB, step=4, anim='fade', dur=0.4)]
    el(s, 's7-wk').update(x=156, y=918, h=44, anim='rise', dur=0.6, delay=0.3); el(s, 's7-w').update(x=340, y=911, delay=0.4)
    # 휴대폰 세로 읽기 글: 건물마다 이름 → 층수 → 설명 → 갖출 것
    for k in range(3):
        for j, c in enumerate('hgbse'):
            if k < 2 or c in 'hse': el(s, f's7-{c}{k}')['rk'] = 10 * k + 10 + j
    el(s, 's7-wk')['rk'] = 50; el(s, 's7-w')['rk'] = 51
    note(s, 7, '회색 막대를 건물로 — 층이 아래에서부터 쌓이고 창에 불이 켜짐. 땅 아래로 내려간 어두운 층 + 지하 바닥부터 옥상까지 재는 호박색 세로 선으로 「지하층 포함」을 보임(지하 2 · 1층은 설명용 예, 법령이 정한 지하층 수가 아님). 갖출 것과 활동지는 판에 담음. 문구 · 근거 · 클릭 4번 그대로')

def p8(s):
    # 7장의 건물을 그대로 이어받고(같은 층 높이 · 땅 높이) 창은 불을 끈다 → 호박색은 공기호흡기가 놓인 자리에만
    drop(s, 'r3-8*', 'r3-7*', 's8-r4')                      # 창 · 「지하」는 7장과 같은 id(r3-7w · r3-7u) — 넘길 때 건물과 함께 움직인다
    for e in s['els']: e.pop('ao', None)
    G = 440; FH = 38; P = 42; X = [128, 552, 976, 1400]; W = 168; B = [2, 1, 1]; N = [7, 5, 3]
    unit = '<span style="font-size:30px;font-weight:700;font-family:var(--font);letter-spacing:0">%s</span>'
    el(s, 's8-gr').update(y=G, h=2, fill='rgba(236,233,226,0.45)')
    add = s['els'].append
    def scba(i, st, x, y, t, k=1.0):                          # 용기 모양: 몸통(s8-m..) + 밸브
        el(s, i).update(x=x, y=round(y + 5 * k), w=round(15 * k), h=round(25 * k), shape='round', radius=round(5 * k), anim='drop', dur=0.5, delay=t)
        s['els'].append(R('r3-8c' + i[4:], round(x + 4.5 * k), y, round(6 * k), round(4 * k), AMB, step=st, anim='drop', dur=0.5, delay=t))
    for k in range(3):
        st = k + 1; x = X[k]
        for f in range(N[k]):
            ab = f - B[k]; y = G - (ab + 1) * P + 2 if ab >= 0 else G + 6 + (-ab - 1) * P
            el(s, f'bld-{k}{f}').update(x=x, y=y, w=W, h=FH, fill='#3A3B3E' if ab >= 0 else '#2D2F34', html='', anim='fade', dur=0.6)
            put = ab == 0 if k < 2 else True                   # 공기호흡기를 두는 층
            if ab >= 0 and not put:
                s['els'] += [R(f'r3-7w{k}{f}{c}', round(x + 33.6 * c + 7.8), y + 10, 18, 18, '#55565A', anim='none') for c in range(5)]
            if ab == -1: add(T(f'r3-7u{k}', x + (6 if k == 2 else W // 2 - 28), y + 1, 56, 36, '지하', 24, INK, 600, lh=1.5, align='center', anim='none', rd=0))
            if put:
                j = f if k == 2 else 0; t = 0.45 + 0.18 * (f if k == 2 else 0)
                add(R(f'r3-8h{k}{f}', x, y, W, FH, 'rgba(232,164,92,0.20)', step=st, dur=0.5, delay=round(t - 0.25, 2)))
                add(R(f'r3-8v{k}{f}', x + W + 12, y, 3, FH, AMB, step=st, anim='fade', dur=0.4, delay=round(t + 0.1, 2)))
                for n in (0, 1):
                    i = f's8-m{k}{n}' if k < 2 else f's8-m2{f}{n}'
                    m = el(s, i); s['els'].remove(m); add(m)   # 자리 표시 위에 얹는다
                    scba(i, st, x + 64 + n * 25, y + 4, round(t + n * 0.12, 2))
    # 이산화탄소소화설비 장소: 문은 오른쪽, 용기는 문 바깥
    x = X[3]
    el(s, 'bld-30').update(x=x, y=314, w=W, h=124, color=INK, weight=600, anim='fade', dur=0.6, rd=0)
    room = el(s, 'bld-30'); s['els'].remove(room)              # 맨 앞에 두어 차례 늦춤 없이 바로 나온다
    s['els'][:0] = [room, R('r3-8d', x + W - 8, 362, 8, 76, INK, anim='fade', dur=0.6)]
    scba('s8-m30', 4, x + W + 14, 378, 0.45, 2.0)
    for k in range(4):
        st = k + 1; x = X[k] + W + (32 if k < 3 else 64)
        el(s, f's8-p{k}').update(x=x, y=254, w=200, h=40, fs=28, color=AMB, weight=700, anim='rise', dur=0.6, delay=0.65)
        num = '1' if k == 3 else '2'
        el(s, f's8-q{k}').update(x=x, y=300, w=220, h=132, html=(unit % '각 ' if k < 2 else '') + f'<span data-count="{num}">{num}</span>' + unit % ' 개 이상',
                                 fs=130, lh=1, font=NUM, weight=400, ls=0.01, color=HEAD, count='odo', anim='rise', dur=0.6, delay=0.55)
        el(s, f's8-a{k}').update(x=X[k], y=552 if k < 2 else 542, w=392, h=96, fs=52 if k < 2 else 34, lh=1.35, color=HEAD, anim='rise', dur=0.6, delay=0.35)
        i = next(j for j, e in enumerate(s['els']) if e['id'] == f's8-l{k}')
        s['els'][i:i] = [R(f'r3-8p{k}', X[k], 664, 392, 200, '#212225', step=st, dur=0.6, delay=0.5)]
        el(s, f's8-l{k}').update(x=X[k] + 24, y=684, w=360, h=92, fs=30, lh=1.5, color=INK, weight=500, anim='rise', dur=0.6, delay=0.75)
        el(s, f's8-c{k}').update(x=X[k] + 24, y=804, w=362, h=40, anim='rise', dur=0.6, delay=0.85)
        for j, c in enumerate('apqlc'): el(s, f's8-{c}{k}')['rk'] = 10 * k + 10 + j
    i = next(j for j, e in enumerate(s['els']) if e['id'] == 's8-ck')
    s['els'][i:i] = [R('r3-8q', 128, 896, 1664, 88, '#212225', step=4, dur=0.7, delay=0.6), R('r3-8qb', 128, 896, 4, 88, AMB, step=4, anim='fade', dur=0.4, delay=0.6)]
    el(s, 's8-ck').update(x=156, y=914, h=44, fs=30, color=AMB, weight=800, anim='rise', dur=0.6, delay=0.9, rk=60)
    el(s, 's8-c').update(x=256, y=907, w=1520, h=66, rk=61)
    note(s, 8, '7장의 건물을 그대로 이어받아(같은 층 · 땅 높이, 지하층 포함) 창의 불을 끄고, 공기호흡기가 놓이는 자리만 호박색으로 켬 — 로비 층 · 층마다 · CO₂ 설비 장소의 문 바깥. 수량을 큰 숫자로, 위치와 근거는 판에 담음. 「층마다」는 숫자 위로 옮김. 건물 · 층수는 설명용 그림. 근거 · 클릭 4번 그대로')

def p9(s):
    # 한 벽에서: 평소 → (클릭 2) 불이 나가고 표지만 빛남 → (클릭 3) 다시 켜짐. 그림의 번호 틀 1 · 2 · 3 이 오른쪽 세 칸과 짝
    drop(s, 'r3-9*', 's9-r*', 'sgimg')
    for e in s['els']: e.pop('ao', None)
    X0, Y0, PW, PH = 128, 232, 491, 628; q = PH / 992
    def pic(i, f, **kw): return dict(dict(id=i, type='image', x=X0, y=Y0, w=PW, h=PH, src=f'media/{f}.jpg', fit='cover', color=None, mask='none'), **kw)
    def bar(i, **kw): return R(i, X0, Y0 + PH - 52, PW, 52, 'rgba(23,24,26,0.88)', **kw)
    day = '불이 켜진 평소. 벽에 인명구조기구 표지가 있고 그 아래 공기호흡기 보관함, 보관함 옆에 사용방법 표지가 있다.'
    cap = dict(x=X0, y=Y0 + PH - 45, w=PW, h=40, fs=26, align='center', lh=1.45)
    c1, c2 = el(s, 's9-c1'), el(s, 's9-c2'); s['els'] = [e for e in s['els'] if e not in (c1, c2)]
    c1.update(cap, color=INK, weight=600, anim='fade', delay=0.3, rk=5); c1.pop('step', None)
    c2.update(cap, color=INK, weight=600, anim='fade', step=2, delay=0.3, dur=0.5, rk=24)
    scene = [pic('sgimg', 'scba-sign-day', anim='fade', dur=0.6, alt=day), bar('r3-9b1', anim='fade', dur=0.6), c1,
             pic('r3-9dk', 'scba-sign-dark', step=2, anim='fade', dur=0.35, delay=0.1, alt='같은 벽이 정전되고 연기가 찬 때. 표지 글자만 초록빛으로 빛난다.'), bar('r3-9b2', step=2, anim='fade', dur=0.35, delay=0.1), c2,
             pic('r3-9on', 'scba-sign-day', step=3, anim='fade', dur=0.5, alt=day), bar('r3-9b3', step=3, anim='fade', dur=0.5),
             dict(c1, id='r3-9c3', step=3, delay=0.1, dur=0.5, rd=0)]
    # 그림 속 자리(원본 px): 보관함 · 표지 · 사용방법 표지
    for k, (a, b, c, d) in enumerate(((157, 372, 509, 845), (128, 145, 685, 302), (534, 430, 698, 729))):
        x, y = round(X0 + a * q) - 7, round(Y0 + b * q) - 7; w, h = round((c - a) * q) + 14, round((d - b) * q) + 14; st = k + 1
        t = 0.2 if k != 1 else 0.9
        scene += [R(f'r3-9f{k}', x, y, w, h, 'rgba(0,0,0,0)', stroke=AMB, sw=4, step=st, anim='fade', dur=0.4, delay=t),
                  R(f'r3-9t{k}', x, y - (0 if k == 0 else 40), 40, 40, AMB, step=st, anim='fade', dur=0.4, delay=t),
                  T(f'r3-9n{k}', x, y + (2 if k == 0 else -38), 40, 40, str(k + 1), 32, '#17181A', 400, font=NUM, lh=1.2, align='center', step=st, anim='fade', dur=0.4, delay=t, rd=0)]
    X, W, H = 667, 1125, 196
    for k in range(3):
        y = 232 + k * 216; st = k + 1; t = 0.35 if k != 1 else 0.7
        scene += [R(f'r3-9p{k}', X, y, W, H, '#212225', step=st, dur=0.6, delay=round(t - 0.15, 2)), R(f'r3-9e{k}', X, y, 4, H, AMB, step=st, anim='fade', dur=0.4, delay=round(t - 0.15, 2)),
                  T(f'r3-9g{k}', X + 32, y + 28, 80, 140, str(k + 1), 130, AMB, 400, font=NUM, lh=1.05, step=st, anim='rise', dur=0.6, delay=t, rd=0)]
        el(s, f's9-h{k}').update(x=X + 128, y=y + 22, w=980 if k != 1 else 624, h=56, color=HEAD, anim='rise', dur=0.6, delay=round(t + 0.05, 2), rk=20 + 10 * k)
        el(s, f's9-s{k}').update(x=X + 128, y=y + 82, w=620, h=44, color=INK, anim='rise', dur=0.6, delay=round(t + 0.15, 2), rk=21 + 10 * k)
        el(s, f's9-l{k}').update(x=X + 128, y=y + 136, w=400, h=40, align='left', html=f'NFPC 302 제4조 제{2 if k == 0 else 3}항', anim='rise', dur=0.6, delay=round(t + 0.25, 2), rk=22 + 10 * k)
    scene.append(pic('r3-9z', 'scba-sign-dark-close', x=X + W - 24 - 340, y=232 + 216 + 26, w=340, h=144, step=2, anim='fade', dur=0.6, delay=1.0, alt='정전 때 초록빛으로 빛나는 인명구조기구 표지'))
    scene += [R('r3-9q', 128, 896, 1664, 88, '#212225', step=3, dur=0.7, delay=0.6), R('r3-9qb', 128, 896, 4, 88, AMB, step=3, anim='fade', dur=0.4, delay=0.6)]
    i = next(j for j, e in enumerate(s['els']) if e['id'] == 's9-h0'); s['els'][i:i] = scene
    el(s, 's9-ck').update(x=156, y=914, h=44, fs=30, color=AMB, weight=800, anim='rise', dur=0.6, delay=0.9, rk=60)
    el(s, 's9-c').update(x=256, y=907, w=1520, h=66, rk=61)
    note(s, 9, '나란히 놓은 비교 그림을 한 벽의 장면으로 — 클릭 1 보관함에 번호 틀, 클릭 2 불이 나가고 표지만 빛남(빛나는 표지는 둘째 칸에 남음), 클릭 3 다시 켜지고 사용방법 표지에 번호 틀. 그림은 기존 설명도를 둘로 나눈 것(새로 그리지 않음). 근거는 「NFPC 302 제4조 제N항」으로 풀어 씀. 문구 · 클릭 3번 그대로')

def p10(s):
    chap(s, 10, 2, ['구성', '성능', '몇 분 쓸 수 있나'], X=(128, 340, 552))   # 면체(x 905~)에 닿지 않게 좁힘
    note(s, 10, '6장과 같은 부 표지 틀(chap) — 큰 번호 2 · 네 토막 진행 줄 · 부제를 다룰 내용 세 칸으로. 문구 · 배경 영상 그대로')

def p11(s):
    # 제목 옆 네 칸(4 · 3 · 2 · 1 = 10)이 클릭마다 켜지고, 이름표 → 밑줄 → 이끎선 → 점 순서로 부품을 짚는다. 사진 · 번호 · 짚는 자리는 교재 그대로
    drop(s, 'r3-11*', 's0219')
    for e in s['els']: e.pop('ao', None)
    E = {e['id']: e for e in s['els']}
    C = ['#8CC4DE', '#D9A066', '#D98C8C', '#AFC98A']; NAME = ['면체 계통', '용기 계통', '압력 · 경보', '등지게']; CNT = [4, 3, 2, 1]
    E['s0220'].update(y=48, h=40, rk=90)
    tiles = []
    for g in range(4):
        x = 872 + g * 232; st = g + 1
        tiles += [R(f'r3-11b{g}', x, 116, 224, 104, '#212225', anim='fade', dur=0.4),
                     R(f'r3-11u{g}', x, 116, 224, 4, C[g], step=st, dur=0.5),
                     T(f'r3-11n{g}', x + 18, 126, 60, 92, str(CNT[g]), 84, C[g], 400, font=NUM, lh=1.1, step=st, anim='rise', dur=0.5, delay=0.1, rd=0),
                     T(f'r3-11g{g}', x + 72, 147, 150, 48, NAME[g], 28, HEAD, 700, ls=-0.02, anim='fade', dur=0.4, rk=10 + 20 * g)]
    s['els'][:0] = tiles                                       # 맨 앞 — 차례 늦춤 없이 제목과 함께 나온다
    # (이름표, 밑줄, 설명, 그림자 선, 선, 고리, 점) — 묶음별, 부품 하나씩 차례로
    P = [[(8, 9, 10, 11, 12, 13, 14), (15, 16, 17, 18, 19, 20, 21), (1, 2, 3, 4, 5, 6, 7), (22, 23, 24)],
         [(25, 26, 27, 28, 29, 30, 31), (39, 40, 41, 42, 43, 44, 45), (32, 33, 34, 35, 36, 37, 38)],
         [(53, 54, 55, 56, 57, 58, 59), (46, 47, 48, 49, 50, 51, 52)], [(60, 61, 62, 63, 64, 65, 66)]]
    if E['pk01']['x'] == 398:                                  # 왼쪽 · 오른쪽 여백을 다른 장과 같은 128 · 1792 로(한 번만)
        for i in ('pk-stby', 'pk01', 'pk02', 'pk03', 'pk04', 'pk05', 'pk06', 'pk07'): E[i]['x'] = round(E[i]['x'] + 18, 1)
        for i in ('pk08', 'pk10', 'pk15', 'pk17'): E[i]['x'] = 128
        for i in ('pk09', 'pk16'): E[i].update(x=128, w=342)
        for i in ('pk26', 'pk47', 'pk54', 'pk61'): E[i]['w'] = 342
        E['pk23']['w'] = 200
    import re as _re
    for g, parts in enumerate(P):
        for n, q in enumerate(parts):
            t = 0.15 + 0.32 * n; e = [E[f'pk{i:02d}'] for i in q]; at = lambda d: round(t + d, 2)
            m = _re.search('[①②③④⑤⑥⑦⑧⑨⑩]', e[0]['html']).group(0)
            nm = _re.sub('<[^>]+>', '', e[0]['html']).replace(m, '').strip()
            e[0].update(html=f'<span style="color:{C[g]}">{m}</span> {nm}', fs=32, weight=800, color=HEAD, ls=-0.02, anim='rise', dur=0.5, delay=at(0), rk=11 + 20 * g + 2 * n)
            e[1].update(h=2, fill=C[g], op=1, anim='wipe', dur=0.35, delay=at(0.1))
            e[2].update(fs=26, color=INK, anim='rise', dur=0.5, delay=at(0.15), rk=12 + 20 * g + 2 * n)
            if len(e) > 3:
                e[3].update(anim='wipe', dur=0.35, delay=at(0.4)); e[4].update(fill=C[g], h=3, anim='wipe', dur=0.35, delay=at(0.4))
                e[5].update(anim='pop', dur=0.45, delay=at(0.7)); e[6].update(fill=C[g], anim='pop', dur=0.45, delay=at(0.7))
    E['pk-stby'].update(anim='fade', dur=0.5, delay=0.75, stroke=C[0]); E['pk-aux'].update(anim='fade', dur=0.5, delay=1.1)
    E['pk27'].update(html=f'고압 공기 충전 용기 — <span style="color:{HEAD};font-weight:800">산소 아님</span>')
    E['pk48'].update(html=f'교재 예시 약 <span style="color:{HEAD};font-weight:800">55 bar</span>')
    note(s, 11, '네 덩어리의 색 점을 숫자 네 칸(4 · 3 · 2 · 1 = 부품 열 개)으로 바꿔 클릭마다 켜지게 함 — "넷, 셋, 둘, 하나, 합쳐서 열 개"로 짚어 주면 좋음. 이름표 → 선 → 점 순서로 부품을 차례로 짚음. 면체 계통 선이 회색이던 것을 하늘색으로 바로잡음. 부품 사진 · 번호 · 짚는 자리 · 설명 · 55 bar · 클릭 4번 그대로')

def p12(s):
    # 숫자 네 칸(표) → 누운 공기용기 하나. 클릭 2 에서 공기가 270 → 55 로 줄고, 숫자는 그 둘레에 선다. 0 ~ 300 bar = x 128 ~ 1712
    drop(s, 'r3-12*', 's12-top', 's12-v1', 's12-v2', 's12-v3', 's12-r', 's12-pb', 's12-pa', 's12-p270', 's12-pt0')
    for e in s['els']: e.pop('ao', None)
    E = {e['id']: e for e in s['els']}; X = lambda bar: round(128 + 5.28 * bar, 1)
    Y, H, SH = 456, 132, '#2A2B2F'
    cyl = [R('r3-12body', 128, Y, 1584, H, SH, shape='round', radius=30, anim='none'),
           R('r3-12neck', 1708, Y + 40, 34, H - 80, '#5A5B60', anim='none'),
           R('r3-12knob', 1742, Y + 22, 50, H - 44, '#77787C', shape='round', radius=8, anim='none'),
           R('r3-12air', 128, Y, X(270) - 128, H, '#8D8E90', shape='round', radius=30, anim='wipe', dur=0.9, delay=0.2),
           R('r3-12dr', X(55), Y, X(270) - X(55), H, SH, rot=180, step=2, anim='wipe', dur=1.3),
           R('r3-12r1', 128, Y, 120, H, WARN, shape='round', radius=30, step=2, anim='fade', dur=0.35, delay=1.2),
           R('r3-12r2', 168, Y, X(55) - 168, H, WARN, step=2, anim='fade', dur=0.35, delay=1.2),
           R('r3-12t270', X(270) - 1.5, Y, 3, H, INK, anim='fade', dur=0.4, delay=0.8),
           R('r3-12t55', X(55) - 1.5, Y - 28, 3, H + 28, WARN, step=2, anim='fade', dur=0.35, delay=1.2),
           R('r3-12br', 128, Y + H + 14, X(55) - 128, 4, WARN, step=3, dur=0.6)]
    s['els'][:0] = cyl
    E['s12-pt1'].update(x=X(55) + 14, y=Y + H + 12, step=2, anim='fade', dur=0.4, delay=1.3, rk=26)
    E['s12-pt2'].update(x=X(270) - 420, y=Y + H + 12, anim='fade', dur=0.4, delay=0.8, rk=6); E['s12-pt3'].update(x=1562, w=150, y=Y + H + 12, anim='fade', dur=0.4, delay=0.8, rk=7)
    for e in ('s12-pt2', 's12-pt3'): E[e].pop('step', None)
    pos = [(1000, 222, 150, '30', '분 이상'), (128, 222, 150, '55', 'bar 이하'), (128, 652, 218, '200', 'L 이상'), (1000, 652, 150, '90', 'dB 이상')]
    for k, (x, y, dx, n, u) in enumerate(pos):
        st = k + 1; t = 1.2 if k == 1 else 0
        E[f's12-l{k}'].update(x=x, y=y, w=420, fs=30, color=INK, weight=700, step=st, anim='rise', dur=0.5, delay=t, rk=10 * st)
        E[f's12-n{k}'].update(x=x, y=y + 34, w=dx + 20, h=170, fs=170, step=st, anim='rise', dur=0.5, delay=round(t + 0.1, 2), rk=10 * st + 1)
        E[f's12-u{k}'].update(x=x + dx, y=y + 44, w=240, h=46, fs=32, color=HEAD, weight=800, step=st, anim='rise', dur=0.5, delay=round(t + 0.3, 2), rk=10 * st + 2)
        E[f's12-d{k}'].update(x=x + dx, y=y + 90, w=370, h=76, fs=26, color='#D6D2C9', step=st, anim='rise', dur=0.5, delay=round(t + 0.4, 2), rk=10 * st + 3)
    add = []
    for i in range(4):                                         # 15분 한 칸 — 30분은 두 칸, 45 · 60분은 이어 붙는 칸
        x = 1520 + i * 69; on = i < 2
        add.append(R(f'r3-12q{i}', x, 278, 64, 64, INK if on else 'rgba(0,0,0,0)', step=1, anim='pop', dur=0.4, delay=round(0.4 + 0.12 * i, 2), **({} if on else {'stroke': '#77787C', 'sw': 2})))
        if i: add.append(T(f'r3-12qt{i}', x - 20, 350, 84, 36, str(15 * (i + 1)), 24, HEAD if on else SUB, 700 if on else 500, align='right', step=1, anim='fade', dur=0.4, delay=round(0.5 + 0.12 * i, 2), rd=0))
    for i, h in enumerate([26, 54, 88, 120, 74, 108, 120, 64, 96, 50, 72, 30]):   # 경보음 — 소리 모양 그림(측정값 아님)
        add.append(R(f'r3-12w{i}', 1520 + i * 23.8, 765 - h / 2, 10, h, WARN, step=4, anim='pop', dur=0.4, delay=round(0.35 + 0.04 * i, 2)))
    add += [R('r3-12kb', 128, 896, 1664, 88, '#212225', step=4, anim='fade', dur=0.4, delay=0.9),
            R('r3-12ke', 128, 896, 4, 88, AMB, step=4, anim='fade', dur=0.4, delay=0.9)]
    i = s['els'].index(E['s12-jk']); s['els'][i:i] = add
    E['s12-jk'].update(x=156, y=920, h=40, fs=26, color=AMB, weight=700, anim='fade', dur=0.4, delay=1.0, rk=50)
    E['s12-j'].update(x=256, y=908, w=1500, h=64, fs=38, color=HEAD, delay=1.1, rk=51)
    note(s, 12, '숫자 네 칸 → 누운 공기용기 하나(0 ~ 300 bar). 클릭 1 사용시간(15분 칸 네 개 가운데 두 칸 = 30분) · 클릭 2 공기가 270 에서 55 까지 줄며 경보 구간이 빨갛게 켜짐 · 클릭 3 그 구간에 남은 200 L · 클릭 4 경보 소리(막대는 소리 모양 그림, 측정값 아님)와 결론. 문구 · 수치 · 클릭 4번 그대로')

def p13(s):
    # 계산 위젯을 V4 전용 마감(look: field)으로 — 용기를 크게, 막대 한 칸 = 1분(51칸 : 25칸). 계산 · 단추 · 클릭 4번은 위젯 그대로
    el(s, 'wgair').update(y=204, h=796, look='field')
    note(s, 13, '계산 위젯을 새 마감(field)으로 — 가는 막대를 한 칸 1분(60칸)의 눈금 막대로 바꿔 51칸과 25칸이 눈으로 견줘짐. 용기 · 숫자를 크게. 계산 · 단추 · 문구 · 클릭 4번 그대로')

def p14(s):
    chap(s, 14, 3, ['사용 원칙', '경보', '점검과 관리'], X=(128, 380, 600))
    note(s, 14, '6 · 10장과 같은 부 표지 틀(chap) — 큰 번호 3 / 4 · 네 토막 진행 줄 · 다룰 내용 세 칸. 문구 · 배경 그대로, 클릭 없음')

def p15(s):
    # 글 네 덩어리 + 빈 상자 → 사진이 있는 네 칸. 한 번 누를 때마다 사진이 열리고 번호 → 원칙 → 설명 순서로 나온다
    drop(s, 'r3-15*', 's15-ar', 's15-ah', 's15-l2', 's15-l3')
    for e in s['els']: e.pop('ao', None)
    E = {e['id']: e for e in s['els']}; PH, TX = 378, 512
    H = ['깨끗한 공기가 있는<br>곳에서 착용 · 탈착', '경보가 울리면<br><u>즉시 나온다</u>', '산소를<br>넣지 않는다', '오늘 실습은<br>안전한 장소에서만']
    D2 = {0: '연기가 보이지 않아도<br>오염 가능성이 있으면 벗지 않습니다', 1: '하던 일을 멈추고<br>안전한 경로로 대피합니다'}
    ALT = ['공기호흡기 면체를 두 손으로 얼굴에 맞추는 모습.', '연기 찬 어두운 복도에서 공기호흡기를 멘 사람이 벽을 짚고 빛이 드는 쪽으로 가는 모습.', '등지게에 고정된 은색 공기용기.', '밝은 실습장에서 한 사람이 공기호흡기를 멘 짝을 살펴보는 모습.']
    back = []; tags = []
    for k in range(4):
        x, y, st = 128 + (k % 2) * 840, 212 + (k // 2) * 394, k + 1; c = WARN if k == 1 else AMB
        back += [R(f'r3-15b{k}', x, y, 824, PH, '#212225', step=st, anim='fade', dur=0.35),
                 dict(id=f'r3-15p{k}', type='image', x=x + 484, y=y, w=340, h=PH, src=f'media/scba-rule-{k + 1}.jpg', fit='cover', mask='none', color=None, alt=ALT[k], step=st, anim='wipe', dur=0.8, delay=0.1),
                 R(f'r3-15e{k}', x, y, 4, PH, c, step=st, anim='fade', dur=0.35)]
        E[f's15-n{k}'].update(x=x + 32, y=y + 18, w=120, h=96, html=str(k + 1), fs=96, lh=1, font=NUM, weight=400, color=c, step=st, anim='rise', dur=0.5, delay=0.2, rk=10 * st)
        E[f's15-h{k}'].update(x=x + 32, y=y + 118, w=446, h=112, html=H[k], fs=42, lh=1.25, color=HEAD, ls=-0.03, step=st, anim='rise', dur=0.55, delay=0.35, rk=10 * st + 1)
        E[f's15-d{k}'].update(x=x + 32, y=y + 238, w=450, h=76, fs=26, color='#D6D2C9', step=st, anim='rise', dur=0.5, delay=0.55, rk=10 * st + 2, **({'html': D2[k]} if k in D2 else {}))
        E[f's15-s{k}'].update(x=x + 32, y=y + 328, w=440, h=36, color=SUB, step=st, anim='fade', dur=0.5, delay=0.75, rk=10 * st + 4)
    for k, i in enumerate(('s15-za', 's15-zb')):               # 사진 아래 자리 이름 — 01 깨끗한 곳 · 02 오염 구역
        E[i].update(x=612 + k * 840, y=212 + PH - 48, w=340, h=48, fill='rgba(23,24,26,0.86)', color=INK, fs=24, step=k + 1, anim='fade', dur=0.4, delay=0.8, rk=10 * (k + 1) + 3)
    s['els'][:0] = back
    note(s, 15, '글 네 덩어리와 빈 상자를 사진이 있는 네 칸으로 — 클릭마다 사진이 열리고 번호 → 원칙 → 설명 순서. 1 면체 착용(중앙소방학교 영상 화면) · 2 연기 찬 복도와 4 실습 장면(설명용 생성 그림) · 3 공기용기(교재 138쪽 그림), 모두 있던 그림을 잘라 새 이름으로 저장. 경보 원칙만 빨강 번호. 02 → 01 화살표는 뺌. 문구 · 근거 · 클릭 4번 그대로')

def p16(s):
    # 배경 영상 · 구도 그대로. 55 를 부 표지 번호만큼 키우고 12장의 경보음 모양을 이어 받음, 클릭 뒤 두 문장은 한 줄씩
    drop(s, 'r3-16*')
    for e in s['els']: e.pop('ao', None)
    el(s, 's16-n').update(x=122, y=142, w=260, h=250, fs=250, lh=1, ls=0, dur=0.8, delay=0.1)
    el(s, 's16-l').update(x=352, y=140, w=300, h=150, lh=5.36, fs=28, color=INK, weight=600)   # 상자를 위로 늘려 세로 읽기에서 55 앞에 오게(보이는 자리는 같음)
    el(s, 's16-u').update(x=352, y=290, w=160, h=76, fs=56, color=HEAD)
    s['els'] += [R(f'r3-16w{i}', 520 + i * 22, 328 - h / 2, 9, h, WARN, anim='pop', dur=0.4, delay=round(0.5 + 0.04 * i, 2)) for i, h in enumerate([18, 36, 58, 76, 46, 68, 76, 40, 60, 32, 46, 20])]
    el(s, 's16-t').update(y=404, w=900, h=372, fs=100, lh=1.2, dur=0.9, delay=0.9)
    el(s, 's16-r').update(y=812, w=724, step=1, dur=0.6)
    el(s, 's16-s').update(x=128, y=830, w=860, h=50, html='제품마다 경보 압력이 다릅니다', fs=32, lh=1.4, color=INK, weight=600, step=1, anim='rise', dur=0.5, delay=0.2)
    s['els'] += [R('r3-16m', 128, 810, 64, 4, WARN, step=1, dur=0.4),
                 T('r3-16s2', 128, 884, 860, 58, '경보 후 남은 시간은 보장되지 않습니다', 38, HEAD, 800, lh=1.4, ls=-0.03, step=1, anim='rise', dur=0.55, delay=0.55)]
    for k, i in enumerate(('s16-l', 's16-n', 's16-u', 's16-t', 's16-s', 'r3-16s2'), 1): el(s, i)['rk'] = k
    note(s, 16, '55 를 부 표지 번호 크기로 키우고 옆에 12장의 경보음 모양(그림, 측정값 아님)을 이어 붙임 · 제목을 키움 · 클릭 뒤 두 문장을 한 줄씩, 둘째 문장(남은 시간은 보장되지 않음)을 굵게. 문구 · 배경 영상 · 클릭 1번 그대로')

def p17(s):
    # 줄 표 → 비치 그림 위 번호와 점검 항목을 짝지음. 재검사는 5년 · 3년 칸, 보관은 아래 칸
    drop(s, 'r3-17*', 's17-r0', 's17-r1', 's17-r2', 's17-r3', 's17-r4', 's17-r5', 's17-sr0', 's17-sr1', 's17-tb', 's17-ta', 's17-tm0', 's17-tm1', 's17-tm2', 's17-tm3')
    for e in s['els']: e.pop('ao', None)
    back = [dict(id='r3-17p', type='image', x=128, y=212, w=535, h=684, src='media/scba-sign-day.jpg', fit='cover', mask='none', color=None, alt='벽에 걸린 「인명구조기구」 표지 아래 공기호흡기 보관함이 있고, 옆에 착용 순서 그림이 붙어 있는 모습.', anim='wipe', dur=0.9, delay=0.2),
            R('r3-17a', 1270, 212, 522, 400, '#212225', step=2, anim='fade', dur=0.4), R('r3-17ae', 1270, 212, 4, 400, AMB, step=2, anim='fade', dur=0.4),
            R('r3-17b', 1270, 628, 522, 268, '#212225', step=3, anim='fade', dur=0.4), R('r3-17be', 1270, 628, 4, 268, AMB, step=3, anim='fade', dur=0.4)]
    el(s, 's17-lh').update(x=704, y=206, w=530, h=44, color=SUB, anim='rise', delay=0.5)
    def dot(i, cx, cy, n, dl, on=True):
        c = dict(id=i, type='shape', shape='round', radius=26, x=cx - 26, y=cy - 26, w=52, h=52, fill='#17181A' if on else 'rgba(0,0,0,0)', stroke=AMB if on else '#8B877F', sw=3, step=1, anim='pop', dur=0.4, delay=dl)
        return [c, T(i + 't', cx - 26, cy - 24, 52, 48, str(n), 34, AMB if on else SUB, 400, lh=48 / 34, font=NUM, align='center', step=1, anim='pop', dur=0.4, delay=dl, rd=0)]
    PIN = {0: [(245, 472)], 1: [(196, 366), (607, 509)], 2: [(318, 650)], 3: [(404, 700)]}
    H = {1: '「인명구조기구」 표시 ·<br>사용방법 표지가 있는가', 4: '이산화탄소 방호구역<br>출입구 외부 인근에 있는가'}
    y = 264; front = []
    for k in range(5):
        dl = round(0.1 + 0.28 * k, 2); two = k in H
        for j, (cx, cy) in enumerate(PIN.get(k, [])): front += dot(f'r3-17m{k}{j}', cx, cy, k + 1, dl)
        front += dot(f'r3-17n{k}', 730, y + 34, k + 1, dl, k in PIN)       # 5번은 그림에 없는 곳이라 빈 동그라미
        el(s, f's17-c{k}').update(x=778, y=y, w=300, h=34, lh=1.35, step=1, anim='fade', dur=0.4, delay=dl + 0.1)
        el(s, f's17-i{k}').update(x=778, y=y + 34, w=466, h=84 if two else 44, lh=1.38, color=HEAD, step=1, anim='rise', dur=0.5, delay=dl + 0.12, **({'html': H[k]} if two else {}))
        y += 140 if two else 102
    el(s, 's17-lg').update(x=778, y=856, w=440, h=38, step=1, anim='fade', dur=0.4, delay=1.5)
    # 용기 재검사
    el(s, 's17-sh0').update(x=1302, y=226, w=460, h=54, fs=38, color=HEAD, step=2, anim='rise', dur=0.5, delay=0.15, rk=1)
    el(s, 's17-sb0').update(x=1302, y=286, w=230, h=38, html='만든 지 10년 이하', fs=26, lh=1.4, color='#D6D2C9', weight=500, step=2, anim='rise', dur=0.5, delay=0.3, rk=2)
    front += [T('r3-17t1', 1548, 286, 230, 38, '10년 넘음', 26, '#D6D2C9', 500, lh=1.4, step=2, anim='rise', dur=0.5, delay=0.75, rk=5)]
    for k, (x, n, c, dl, w) in enumerate(((1302, 5, HEAD, 0.4, 0), (1548, 3, AMB, 0.85, 0))):
        front += [T(f'r3-17y{k}', x, 322, 64, 112, str(n), 112, c, 400, lh=1, font=NUM, step=2, anim='rise', dur=0.55, delay=dl, rk=3 + 3 * k),
                  T(f'r3-17z{k}', x + 52, 374, 140, 50, '년마다', 34, c, 800, lh=1.4, step=2, anim='rise', dur=0.55, delay=dl + 0.05, rk=4 + 3 * k)]
    U = 460 / 18; X = lambda v: 1302 + v * U
    for k, (a, b) in enumerate(((0, 5), (5, 10), (10, 13), (13, 16), (16, 18))):
        front.append(R(f'r3-17s{k}', round(X(a), 1), 452, round((b - a) * U - 4, 1), 34, INK if k < 2 else AMB if k < 4 else '#5A4A38', step=2, dur=0.3, delay=round(0.6 + 0.2 * k, 2)))
    el(s, 's17-t0').update(x=1302, y=494, w=80, step=2, anim='fade', dur=0.4, delay=0.6, rd=0)
    for k, v in enumerate((5, 10, 13, 16)):
        el(s, f's17-tl{k}').update(x=round(X(v) - 52), y=494, w=100, align='center', color=INK if k < 2 else AMB, step=2, anim='fade', dur=0.4, delay=round(0.8 + 0.2 * k, 2), rd=0)
    el(s, 's17-ss0').update(x=1302, y=556, w=476, h=38, step=2, anim='fade', dur=0.4, delay=1.5, rk=14)
    # 보관
    el(s, 's17-sh1').update(x=1302, y=640, w=300, h=54, fs=38, color=HEAD, step=3, anim='rise', dur=0.5, delay=0.15, rk=20)
    el(s, 's17-sb1').update(x=1302, y=700, w=476, h=136, fs=28, lh=1.6, html='점검 · 세척 · 건조한 뒤 보관<br>용기는 <b style="color:#E8A45C">40 ℃ 이하</b> · 직사광선 피함<br>완전히 충전한 상태로', step=3, anim='rise', dur=0.55, delay=0.3, rk=21)
    el(s, 's17-ss1').update(x=1302, y=846, w=476, h=38, step=3, anim='fade', dur=0.4, delay=0.7, rk=22)
    s['els'][:0] = back; s['els'] += front
    note(s, 17, '줄 표를 비치 그림(설명용 생성 그림)과 번호로 바꿈 — 그림 위 1~4 와 오른쪽 점검 항목이 같은 번호, 5(이산화탄소 방호구역)는 그림에 없는 곳이라 빈 동그라미. 번호는 화면에서 짝을 찾는 표시이고 점검표 번호가 아님 · 재검사는 5년 · 3년을 크게, 햇수 칸 길이로 비교(예시) · 보관은 아래 칸. 문구 · 근거 · 클릭 3번 그대로(화살표 → 는 자리로 대신)')

def p18(s):
    # 영상을 제목 바로 아래까지 키우고, 줄 목록 → 누가(작게) · 무엇을(크게) 네 칸. 마지막 칸(오늘 실습의 확인자)만 호박색으로 채움
    drop(s, 'r3-18*', 's18-r0', 's18-r1', 's18-r2', 's18-r3', 's18-r4')
    for e in s['els']: e.pop('ao', None)
    el(s, 's0401').update(x=128, y=212, w=1180, h=664, delay=0.2)
    el(s, 's0402').update(y=888, w=1180, delay=0.4)
    el(s, 's18-lh').update(x=1340, y=208, w=452, h=44, color=SUB)
    W = [('강사 1명이', '착용'), ('교육생 1명이 착용 카드를', '소리 내어 읽음'), ('착용자는 단계마다', '복창'), ('오늘 실습에서는', '확인자가 이 역할')]
    back = []; front = []
    for k, (a, b) in enumerate(W):
        y, st, on = 264 + k * 156, k + 1, k == 3; ink = '#17181A' if on else HEAD
        back += [R(f'r3-18b{k}', 1340, y, 452, 144, AMB if on else '#212225', step=st, anim='wipe', dur=0.45)]
        if not on: back += [R(f'r3-18e{k}', 1340, y, 4, 144, AMB, step=st, anim='fade', dur=0.35)]
        n = el(s, f's18-n{k}'); n.update(x=1368, y=y + 30, w=64, h=88, html=str(k + 1), fs=88, lh=1, font=NUM, weight=400, color='#17181A' if on else AMB, step=st, anim='rise', dur=0.5, delay=0.15, rk=10 * st)
        i = el(s, f's18-i{k}'); i.pop('emph', None)
        i.update(x=1442, y=y + 24, w=344, h=38, html=a, fs=27, lh=1.4, weight=600, color='#2A2118' if on else '#D6D2C9', step=st, anim='rise', dur=0.5, delay=0.25, rk=10 * st + 1)
        front += [T(f'r3-18v{k}', 1442, y + 60, 344, 62, b, 42, ink, 800, lh=1.4, ls=-0.03, step=st, anim='rise', dur=0.55, delay=0.38, rk=10 * st + 2)]
    s['els'][:0] = back; s['els'] += front
    note(s, 18, '영상을 가로 1180 으로 키움 · 줄 목록 → 네 칸: 누가 하는지는 작게, 하는 일(착용 · 읽음 · 복창 · 확인자)은 크게. 넷째 칸만 호박색으로 채워 오늘 실습과 이음(밑줄 대신). 문구 · 영상 · 클릭 4번 그대로')

def p19(s):
    chap(s, 19, 4, ['6레인', '차례당 6분', '이상 시 즉시 중지'], X=(128, 286, 516), W=284)      # 오른쪽 아래 공기호흡기(x 840~)에 닿지 않게 800 안쪽
    note(s, 19, '6 · 10 · 14장과 같은 부 표지 틀(chap) — 큰 번호 4 / 4 · 네 토막이 다 찬 진행 줄 · 실습 약속 세 칸. 문구 · 배경 그대로, 클릭 없음')

def p20(s):
    # 레인 장면(사용자가 마음에 들어 한 장)은 색 · 움직임 그대로 1.16배로 키우고, 둘레 글만 칸으로 정리
    drop(s, 'r3-20*', 's20-r0', 's20-r1')
    for e in s['els']: e.pop('ao', None)
    K = 1.16; X0 = 128 - 168 * K; Y0 = 262 - 378 * K
    el(s, 'sc-lanes').update(x=round(X0, 1), y=round(Y0, 1), w=round(1920 * K, 1), h=round(1080 * K, 1))
    el(s, 's0423').update(x=128, y=206, w=600, h=44, color=SUB, weight=600)
    for k, i in enumerate(('s0425', 's0429', 's0433', 's0437', 's0441', 's0445')):
        el(s, i).update(x=round(X0 + (168 + 186 * k) * K, 1), y=273, w=round(168 * K, 1), h=44, fs=28, color='#D6D2C9', anim='fade', dur=0.4, delay=round(0.1 + 0.08 * k, 2), rd=0)
    el(s, 's0449').update(x=128, y=700, w=1276, h=48, fs=32, html='<b style="color:#FFD08A">대기선</b> — 다음 확인자가 서서 앞 차례를 지켜봄', color=INK, weight=600, anim='rise', dur=0.5, delay=0.3)
    G = '#4FD67A'; back = []
    def panel(i, x, y, w, h, c, st, dl=0): back.extend([R(f'r3-20{i}', x, y, w, h, '#212225', step=st, anim='wipe', dur=0.45, delay=dl), R(f'r3-20{i}e', x, y, 4, h, c, step=st, anim='fade', dur=0.35, delay=dl)])
    panel('i', 128, 776, 630, 120, G, 3); panel('c', 774, 776, 630, 120, '#8B877F', 3, 0.2)      # 초록 = 장면 속 강사 점
    el(s, 's20-b0').update(x=160, y=810, w=580, h=52, fs=34, color=HEAD, weight=700, anim='rise', dur=0.5, delay=0.2)
    el(s, 's20-b1').update(x=806, y=810, w=580, h=52, fs=34, color=HEAD, weight=700, anim='rise', dur=0.5, delay=0.4)
    for i, y, c, dl, (o, a, b) in (('a', 262, '#E8590C', 0, ('s0452', 's0453', 's0454')), ('b', 472, '#4A9BFF', 0.25, ('s0455', 's0456', 's0457'))):
        panel(i, 1440, y, 352, 194, c, 4, dl)
        el(s, o).update(x=1464, y=y + 55, w=84, h=84, fs=38, color='#FFFFFF', anim='pop', dur=0.45, delay=round(dl + 0.2, 2))
        el(s, a).update(x=1568, y=y + 48, w=216, h=54, fs=38, color=HEAD, weight=800, anim='rise', dur=0.5, delay=round(dl + 0.3, 2))
        el(s, b).update(x=1568, y=y + 106, w=220, h=40, fs=24, color='#D6D2C9', anim='rise', dur=0.5, delay=round(dl + 0.4, 2))
    panel('d', 1440, 704, 352, 192, '#8B877F', 5)
    el(s, 's0459').update(x=1468, y=722, w=300, h=46, color=SUB, anim='rise', dur=0.5, delay=0.2)
    el(s, 's0460').update(x=1468, y=774, w=316, h=100, fs=29, lh=1.55, color=HEAD, weight=600, anim='rise', dur=0.5, delay=0.35)
    for k, i in enumerate(('s0423', 's0425', 's0429', 's0433', 's0437', 's0441', 's0445', 's0449', 's20-b0', 's20-b1', 's0452', 's0453', 's0454', 's0455', 's0456', 's0457', 's0459', 's0460'), 1): el(s, i)['rk'] = k
    s['els'][:0] = back
    note(s, 20, '레인 장면(scbalanes)은 색 · 움직임 그대로 두고 1.16배로 키움 · 둘레 글을 칸으로(강사 = 장면 속 초록 점과 같은 색, 착용자 주황 · 확인자 파랑) · 「대기선」을 점선과 같은 색으로. 문구 · 클릭 5번 그대로')

def p21(s):
    # 순번이 바뀌는 장면(pairrelay)은 그대로. 오가는 말은 화살표 위에 얹고, 아래 세 칸 · 복창 예시는 주고받는 대화 칸으로
    drop(s, 'r3-21*', 's0465-l', 'pr-Ap-l', 'pr-Bp-l', 'pr-sw-l', 's0491-l')
    for e in s['els']: e.pop('ao', None)
    O, B = '#E8590C', '#4A9BFF'; back = []; front = []
    el(s, 'pr-At').update(x=414, y=342, h=70, fs=48, weight=800, color=HEAD, anim='rise', dur=0.5, delay=0.2)
    el(s, 'pr-As').update(x=414, y=424, anim='rise', dur=0.5, delay=0.3)
    el(s, 'pr-Bt').update(x=960, y=342, h=70, fs=48, weight=800, color=HEAD, anim='rise', dur=0.5, delay=0.2)
    el(s, 'pr-Bs').update(y=424, anim='rise', dur=0.5, delay=0.3)
    # 오가는 말: 파랑은 오른쪽(확인자)에서 왼쪽으로, 주황은 왼쪽(착용자)에서 오른쪽으로 그어짐
    a = el(s, 'pr-arB'); a.pop('rev', None); a.update(y=593, sw=6, rot=180, anim='wipe', dur=0.7, delay=0)
    el(s, 'pr-arA').update(y=613, sw=6, anim='wipe', dur=0.7, delay=0.7)
    for k, (t, y, dl) in enumerate((('pr-r1', 530, 0.35), ('pr-r2', 612, 1.05))):
        front.append(R(f'r3-21k{k}', 640, y, 640, 64, '#212225', step=3, anim='fade', dur=0.35, delay=dl))
        e = el(s, t); s['els'].remove(e); e.update(x=640, y=y + 7, w=640, h=50, fs=34, lh=1.47, color=HEAD, weight=600, anim='fade', dur=0.4, delay=round(dl + 0.1, 2)); front.append(e)
    for i, t, x, c, st in (('a', 'pr-Ap', 128, O, 1), ('m', 'pr-sw', 688, AMB, 4), ('b', 'pr-Bp', 1248, B, 2)):
        back += [R(f'r3-21{i}', x, 704, 544, 96, '#212225', step=st, anim='wipe', dur=0.45, delay=0.3), R(f'r3-21{i}e', x, 704, 4, 96, c, step=st, anim='fade', dur=0.35, delay=0.3)]
        el(s, t).update(x=x + 32, y=727, w=500, h=50, fs=34, lh=1.47, color=HEAD, anim='rise', dur=0.5, delay=0.5)
    # 복창 예시
    el(s, 's0491').update(x=128, y=850, w=176, h=48, html='복창 예시', fs=32, lh=1.45, weight=700, color=SUB, anim='rise', dur=0.4, delay=0)
    for k, (w, q, c) in enumerate((('확인자', '“압력은요?”', B), ('착용자', '“280 bar입니다.”', O), ('확인자', '“계기와 일치합니다.”', B))):
        x = 310 + k * 500; dl = round(0.2 + 0.7 * k, 2)
        back += [R(f'r3-21q{k}', x, 824, 482, 104, '#212225', step=5, anim='fade', dur=0.35, delay=dl), R(f'r3-21q{k}e', x, 824, 4, 104, c, step=5, anim='fade', dur=0.35, delay=dl)]
        front += [T(f'r3-21w{k}', x + 28, 834, 300, 36, w, 24, '#8FC1FF' if c == B else '#FF9A5C', 700, lh=1.4, step=5, anim='rise', dur=0.4, delay=round(dl + 0.1, 2)),
                  T(f'r3-21s{k}', x + 28, 868, 444, 52, q, 35, HEAD, 700, lh=1.4, step=5, anim='rise', dur=0.45, delay=round(dl + 0.18, 2))]
    s['els'][:0] = back; s['els'] += front
    for k, i in enumerate(('pr-At', 'pr-As', 'pr-Ap', 'pr-Bt', 'pr-Bs', 'pr-Bp', 'pr-r1', 'pr-r2', 'pr-sw', 's0491', 'r3-21w0', 'r3-21s0', 'r3-21w1', 'r3-21s1', 'r3-21w2', 'r3-21s2'), 1): el(s, i)['rk'] = k
    note(s, 21, '순번이 바뀌는 장면(pairrelay)은 색 · 움직임 그대로 · 오가는 말을 화살표 위에 얹고 확인자 → 착용자 → 확인자 방향대로 그어지게 · 아래 세 칸과 복창 예시(대화 세 칸, 차례로 나옴)에 역할 색(착용자 주황 · 확인자 파랑). 문구 · 클릭 5번 그대로(예시 사이 화살표 → 는 순서대로 나오는 칸으로 대신)')

def rail(s):
    # 길잡이: 알약 · 빛 없이 글자와 숫자만(engine look:"flat"). 22~24장 공통
    el(s, 'wgrail').update(look='flat', y=200, h=60)

PX, PY, PW, PH = 1060, 296, 732, 544
def rows(s, n, pre):
    # 착용 카드 공통(22~24장): 왼쪽 네 줄(큰 번호). 뒤에 깔 칸을 돌려줌
    X, W, H, G = 128, 900, 140, 12; back = []; tiles = []
    for k in range(4):
        y = PY + k * (H + G); st = k + 1
        back += [R(f'r3-{n}b{k}', X, y, W, H, '#212225', step=st, anim='wipe', dur=0.45, delay=0), R(f'r3-{n}e{k}', X, y, 4, H, AMB, step=st, anim='fade', dur=0.35, delay=0)]
        el(s, f'{pre}n{k}').update(x=X + 36, y=y + 24, w=90, h=96, fs=100, lh=0.98, weight=400, font=NUM, color=AMB, anim='rise', dur=0.45, delay=0.15)
        el(s, f'{pre}h{k}').update(x=X + 140, y=y + 18, w=740, h=56, fs=42, lh=1.3, color=HEAD, anim='rise', dur=0.45, delay=0.22)
        el(s, f'{pre}s{k}').update(x=X + 140, y=y + 76, w=744, h=46, fs=31, lh=1.4, color='#D6D2C9', anim='rise', dur=0.45, delay=0.3)
        tiles.append([st, [f'r3-{n}e{k}', f'{pre}n{k}', f'{pre}h{k}', f'{pre}s{k}']])
    el(s, 'wgrail')['tiles'] = tiles; return back
def pic(n, k, src, py, alt): return dict(id=f'r3-{n}p{k}', type='image', src=f'media/scba-p-{src}.jpg', x=PX, y=PY, w=PW, h=PH, fit='cover', px=50, py=py, mask='none', color=None, alt=alt, step=k + 1, anim='wipe', dur=0.6, delay=0.1, rd=0)
def ring(i, cx, cy, r, st, dl): return dict(id=i, type='shape', shape='ellipse', x=round(cx - r), y=round(cy - r), w=2 * r, h=2 * r, fill='transparent', stroke=AMB, sw=5, html='', fs=24, color=INK, step=st, anim='zoom', dur=0.45, delay=dl)
BOOK, FILM = '한국소방안전원 1급 교재 장비 사진', '중앙소방학교 교육 영상 화면'
def cred(n, st, t): return [R(f'r3-{n}c{st}', PX, PY + PH, PW, 52, '#212225', step=st, anim='fade', dur=0.3, delay=0.1), T(f'r3-{n}c{st}t', PX + 24, PY + PH + 7, PW - 48, 40, t, 26, SUB, 400, lh=1.45, step=st, anim='fade', dur=0.3, delay=0.2, rd=0)]

def p22(s):
    # 네 칸 표 → 왼쪽 네 줄(큰 번호) + 오른쪽 사진이 클릭마다 그 단계의 실제 사진으로 바뀜
    drop(s, 'r3-22*', 'card1t*'); rail(s)
    for e in s['els']: e.pop('ao', None)
    back = rows(s, 22, 'card1')
    el(s, 'card1s3')['html'] = '턱부터 밀착 → 설명서에 따라 얼굴과 면체의 밀착 확인'
    # 오른쪽 사진: 처음에는 다 쓴 모습, 클릭마다 그 단계
    Y = PY
    b = el(s, 's0508'); b.pop('kb', None); b.update(x=PX, y=Y, w=PW, h=PH, py=8, fit='cover', rd=0)
    cap = el(s, 's0509'); s['els'].remove(cap); cap.update(x=PX + 24, y=Y + PH + 7, w=PW - 48, h=40, fs=26, lh=1.45, color=SUB, anim='fade')
    pics = []
    for k, (src, py, alt) in enumerate((('check', 60, '무릎을 꿇은 대원이 바닥에 놓인 공기호흡기의 용기를 잡고 살펴본다.'), ('harness', 12, '대원이 공기호흡기 등지게를 메고 몸을 숙여 양손으로 끈을 당긴다.'),
                                        ('hose', 50, '면체에서 나온 호스가 등지게 어깨끈 쪽 연결부에 끼워져 있는 장비 사진.'), ('mask', 8, '무릎을 꿇은 대원이 면체를 두 손으로 잡아 얼굴에 맞춘다.'))):
        pics.append(pic(22, k, src, py, alt))
    z = PW / 860
    pics.insert(3, ring('r3-22ring', PX + 755 * z, Y + 265 * z, 62, 3, 0.75))
    # 사진 출처 줄: 3번만 교재 사진
    strip = [R('r3-22c', PX, Y + PH, PW, 52, '#212225', anim='none'), cap]
    swap = cred(22, 3, BOOK) + cred(22, 4, FILM)
    s['els'][:0] = back; s['els'] += pics + strip + swap
    note(s, 22, '네 칸 표를 큰 번호 네 줄로, 오른쪽 사진은 클릭마다 그 단계의 실제 사진으로 바뀜(처음 화면은 다 쓴 모습). 3번은 교육 영상에 연결 장면이 따로 없어 한국소방안전원 1급 교재 제2권 138쪽 장비 사진에서 연결부를 동그라미로 짚음 · 길잡이는 빛 · 알약 모양 없이 글자와 숫자만. 문구 · 클릭 4번 그대로')

def p23(s):
    # 22장과 같은 틀. 5번은 교재 장비 사진(영상은 메기 전에 바닥에서 밸브를 열어 교재 순서와 다름), 6~8번은 교육 영상의 그 동작
    drop(s, 'r3-23*', 'card2t*'); rail(s)
    for e in s['els']: e.pop('ao', None)
    back = rows(s, 23, 'card2')
    el(s, 'card2s0')['html'] = '압력 읽기 → 기준과 대조 · 교재 예시 270 bar 이상'
    el(s, 'card2s2')['html'] = '강사 시범과 제품 설명서에 따라 작동 여부 확인'
    el(s, 'card2s3')['html'] = '설명서대로 양압 확인 — 지속 누설 시 중지 · 보고'
    b = el(s, 's0530'); b.pop('kb', None); b.update(x=PX, y=PY, w=PW, h=PH, py=8, fit='cover', rd=0)
    cap = el(s, 's0531'); s['els'].remove(cap); cap.update(x=PX + 24, y=PY + PH + 7, w=PW - 48, h=40, fs=26, lh=1.45, color=SUB, anim='fade')
    z = PW / 570; at = lambda x, y: (PX + (x - 790) * z, PY + (y - 500) * z)
    vx, vy = at(1020, 722); gx, gy = at(1265, 662)
    tag = lambda i, x, y, t, dl, al: T(i, round(x), round(y), 200, 44, t, 30, HEAD, 700, lh=1.4, align=al, step=1, anim='fade', dur=0.35, delay=dl, rd=0)
    pics = [pic(23, 0, 'gauge', 50, '공기 용기 아래의 용기밸브와 어깨끈에 달린 둥근 압력계.'),
            ring('r3-23ra', vx, vy, 60, 1, 0.7), tag('r3-23ta', vx + 34, vy + 54, '용기밸브', 0.85, 'left'), ring('r3-23rb', gx, gy, 66, 1, 1.1), tag('r3-23tb', gx - 262, gy + 24, '압력계', 1.25, 'right'),
            pic(23, 1, 'breath', 50, '면체를 쓴 대원이 두 손으로 면체 앞 양압조정기를 잡고 있다.'), pic(23, 2, 'bypass', 50, '면체를 쓴 대원이 면체 옆 밸브를 손으로 잡고 확인한다.'), pic(23, 3, 'seal', 50, '면체를 쓴 대원이 한 손은 면체 앞에, 한 손은 면체 옆 가장자리에 대고 양압 상태를 확인한다.')]
    s['els'][:0] = back; s['els'] += pics + [R('r3-23c', PX, PY + PH, PW, 52, '#212225', anim='none'), cap] + cred(23, 1, BOOK) + cred(23, 2, FILM)
    note(s, 23, '22장과 같은 틀(큰 번호 네 줄 · 클릭마다 그 단계의 사진). 5번은 1급 교재 138쪽 장비 사진에서 용기밸브 · 압력계를 짚음 — 교육 영상은 등지게를 메기 전에 바닥에서 용기밸브를 열어 이 교안(수강생 교재 순서)과 달라 쓰지 않음. 6~8번은 교육 영상 「양압전환, 양압상태확인, 바이패스 밸브 확인」 구간의 화면(6번 2:01 · 8번 2:03 · 7번 2:07). 문구 · 270 bar · 클릭 4번 그대로')

def p24(s):
    # 22 · 23장과 같은 틀. 처음 화면은 벗는 영상(먼저 보여 줌), 클릭하면 영상이 멈추고 그 단계의 사진
    drop(s, 'r3-24*', 'card3t*'); rail(s)
    for e in s['els']: e.pop('ao', None)
    back = rows(s, 24, 'card3')
    for k in range(4):
        el(s, f'card3n{k}')['x'] = 128 + 28
        for j, c in enumerate('nhs'): el(s, f'card3{c}{k}')['rk'] = k * 3 + j + 1
    b = el(s, 's0552'); b.update(x=PX, y=PY, w=PW, h=PH, radius=0, pauseStep=1, vfit='cover')
    cap = el(s, 's0553'); s['els'].remove(cap); cap.update(x=PX + 24, y=PY + PH + 7, w=PW - 48, h=40, fs=26, lh=1.45, color=SUB, anim='fade')
    z = PW / 439; cx, cy = PX + (434 - 147) * z, PY + 226 * z
    pics = [pic(24, 0, 'standby', 50, '면체 앞쪽을 가까이 본 사진. 양압조정기 아래에 파란 대기호흡장치가 있다.'), ring('r3-24ra', cx, cy, 70, 1, 0.75),
            R('r3-24tab', round(cx) - 330, round(cy) + 62, 236, 56, 'rgba(23,24,26,0.92)', step=1, anim='fade', dur=0.35, delay=0.9), T('r3-24ta', round(cx) - 330, round(cy) + 68, 236, 44, '대기호흡장치', 30, HEAD, 700, lh=1.4, align='center', step=1, anim='fade', dur=0.35, delay=0.95, rd=0),
            pic(24, 1, 'unmask', 50, '대원이 두 손으로 면체 양옆의 끈을 잡고 면체를 벗는다.'), pic(24, 2, 'putdown', 50, '대원이 등지게를 두 손으로 잡고 바닥에 내려놓는다.'), pic(24, 3, 'bleed', 50, '대원이 한 손에 면체를 들고 다른 손으로 용기 쪽 밸브를 만진다.')]
    s['els'][:0] = back; s['els'] += pics + [R('r3-24c', PX, PY + PH, PW, 52, '#212225', anim='none'), cap] + cred(24, 1, BOOK.replace('장비 ', '')) + cred(24, 2, FILM)
    note(s, 24, '22 · 23장과 같은 틀. 처음에는 벗는 영상이 보이고, 다음을 누르면 영상이 멈추면서 그 단계의 사진으로 바뀜(영상을 다시 보려면 이전으로 돌아가서 누름). 9번은 교육 영상에 동작이 따로 보이지 않아 1급 교재 138쪽 대기호흡장치 사진으로 짚음(공기차단 버튼은 사진에서 확인되지 않아 표시하지 않음 — 실물로 보여 줌). 10~12번은 교육 영상 5:11 · 5:37 · 5:43 화면. 문구 · 클릭 4번 그대로')

def p25(s):
    # (2026-12-28 사용자 지시) 걷던 대원 → 「실기평가표 해설」 8장처럼 계단을 뛰어올라 정상에서 앞을 가리키고 「공기호흡기 착용 마스터」 표식이 붙는다.
    # 계단 · 대원 · 표식 영상은 tools/scba-deck/climb25_*.py. 수칙 네 칸은 계단 아래, 마지막 클릭(6번째)이 정상
    drop(s, 'r3-25*', 's25-wk*', 's25-b0', 's25-b1', 's25-b2')
    for e in s['els']: e.pop('ao', None)
    VER = 'a'; LAND = (1.86, 1.35, 1.35, 1.35)
    def V(i, src, **kw): return dict(dict(id=i, type='image', src=src, x=0, y=94, w=1920, h=556, fit='fill', radius=0, anim='none', rd=0), **kw)
    back = [V('r3-25v0', f'media/scba-climb-0{VER}.webp', alt='아래에서 위로 네 구간으로 올라가는 계단과 맨 위 받침')]
    back += [V(f'r3-25v{k}', f'media/scba-climb-{k}{VER}.webp', vsrc=f'media/scba-climb-{k}{VER}.mp4', loop=False, step=k if k < 5 else 6, delay=0,
               alt='공기호흡기를 멘 대원이 계단을 뛰어올라 ' + (f'{k}번째 계단참에 선다' if k < 5 else '정상에서 앞을 가리키고, 「공기호흡기 착용 마스터」 표식이 붙는다')) for k in range(1, 6)]
    NX = ((357, 585), (654, 521), (949, 458), (1240, 395))
    for k, (x, y) in enumerate(NX):
        back += [T(f'r3-25m{k}', x - 60, y, 120, 52, str(k + 1), 46, '#8F8B83', 400, font=NUM, lh=1.1, align='center', anim='none', rd=0),
                 T(f'r3-25n{k}', x - 60, y, 120, 52, str(k + 1), 46, '#17181A' if k > 1 else '#FFF6E8', 400, font=NUM, lh=1.1, align='center', anim='fade', step=k + 1, delay=LAND[k], dur=0.2, rd=0)]
    X = (128, 550, 972, 1394); W = 398; Y = 664; H = 214
    ids = (('s0560', 's0561'), ('s0564', 's0565'), ('s0568', 's0569'), ('s0572', 's0573')); when = ('착용 전', '착용 중', '착용 중', '교대 전')
    for k, (h, t) in enumerate(ids):
        st = k + 1; d = round(LAND[k] - 0.45, 2)
        back += [R(f'r3-25b{k}', X[k], Y, W, H, '#212225', step=st, anim='wipe', dur=0.45, delay=d), dict(R(f'r3-25e{k}', X[k], Y, W, 4, AMB, step=st, anim='wipe', dur=0.6, delay=d + 0.1), exit=st + 1, exitAnim='fade'),
                 T(f'r3-25k{k}', X[k] + 24, Y + 20, 40, 56, str(st), 46, AMB, 400, font=NUM, lh=1.1, step=st, delay=d + 0.15, dur=0.4, rd=0),
                 T(f'r3-25w{k}', X[k] + W - 144, Y + 28, 120, 38, when[k], 26, SUB, 600, lh=1.3, align='right', step=st, anim='fade', delay=d + 0.3, dur=0.4, rk=k * 3 + 1)]
        el(s, h).update(x=X[k] + 60, y=Y + 18, w=200, h=54, fs=38, lh=1.3, color=AMB if k == 1 else HEAD, anim='rise', dur=0.45, delay=d + 0.2, rk=k * 3 + 2)
        el(s, t).update(x=X[k] + 24, y=Y + 80, w=W - 36, h=126, fs=28, lh=1.42, anim='rise', dur=0.45, delay=d + 0.3, rk=k * 3 + 3)
    el(s, 's0569')['html'] = '뛰지 않음 · 제자리 걷기만 ·<br>등지게는 내려놓기<br>(던지지 않음)'
    el(s, 's0561')['html'] = '착용이 어렵거나 건강이 염려되면<br>강사에게 알리고<br>확인자 · 관찰자로 참여'
    y = 896; h = 88; key = el(s, 'sfkey'); s['els'].remove(key)
    key.update(rk=20, x=156, y=y + 18, w=200, h=52, html='<b>중지 신호</b>', fs=36, lh=1.4, color=AMB, anim='rise', dur=0.45, delay=0.15)
    el(s, 's25-l').update(x=128, y=y, w=1664, h=h, fill='#212225', dur=0.6)
    tail = [R('r3-25k', 128, y, 4, h, AMB, step=5, anim='fade', dur=0.35), key]
    for k, (x, w, t) in enumerate(((390, 260, '착용자가 손을 들면'), (722, 420, '확인자는 즉시 강사를 부릅니다.'), (1207, 520, '안전 확인 전에는 재개하지 않습니다.'))):
        tail.append(T(f'r3-25f{k}', x, y + 20, w, 50, t, 32, HEAD, 600, lh=1.5, step=5, anim='rise', dur=0.45, delay=0.35 + k * 0.45, rk=21 + k))
        if k: tail.append(T(f'r3-25a{k}', x - 64, y + 20, 36, 50, '→', 32, AMB, 600, lh=1.5, step=5, anim='fade', dur=0.35, delay=0.2 + k * 0.45, rd=0))
    s['els'][:0] = back[:6]; j = next(k for k, e in enumerate(s['els']) if e['id'] == 's0576') + 1; s['els'][j:j] = back[6:]; s['els'] += tail      # 계단 → 제목 → 칸 차례(제목이 늦게 뜨지 않게)
    n = s['notes'].replace('[시간] 1분 · 클릭 5번', '[시간] 1분 · 클릭 6번')
    a = '(클릭) 핵심 — "이상하면 참지 말고 손을 드십시오."'; assert a in n
    b = '(클릭) 대원이 정상으로 뛰어올라 앞을 가리키고 표식이 붙는다(약 3초) — 붙을 때까지 말을 멈추고, "이 네 가지를 지키면서 끝까지 해내시면, 오늘 여러분이 공기호흡기 착용 마스터입니다. 화면 속 대원은 뛰었지만, 실습장에서는 뛰지 않습니다." (표식은 응원하는 뜻이며 자격증 · 합격 표시가 아니다)'
    n = '\n'.join(l for l in n.split('\n') if not l.startswith('(클릭) 대원이 정상으로') and not l.startswith('[움직임] '))
    s['notes'] = n.replace(a, a + '\n' + b)
    note(s, 25, '걷는 대원을 「실기평가표 해설」 8장처럼 바꿈: 클릭마다 한 구간씩 계단을 뛰어올라 계단참에 서고(수칙 1~4), 중지 신호 다음 클릭에 정상으로 도약 · 착지 · 앞을 가리키면 「공기호흡기 착용 마스터」 표식이 붙음. 시간 줄(착용 전 · 착용 중 · 교대 전)은 칸 오른쪽 위 글로. 수칙 문구 그대로, 클릭 5 → 6번(2026-12-28 사용자 지시)')

def p26(s):
    # 진행판: 88분 띄워 두는 화면 — 지금 차례 · 남은 시간을 크게(rotation look 'flat'), 오른쪽은 한 차례 구성 · 영상 · 활동지 사진
    for e in s['els']: e.pop('ao', None)
    el(s, 'wgrot').update(x=128, y=224, w=940, h=676, look='flat', anim='fade')
    X = 1092; W = 700; b1 = round((W - 6) * 5 / 6); g = 344
    el(s, 's0607').update(x=X, y=226, w=W, h=44, fs=28, lh=1.5, color=SUB, weight=600, anim='fade')
    el(s, 's0609').update(x=X, y=282, w=b1, h=96, shape='rect', radius=0, fill='#3A3A3E', fs=34, color=HEAD, anim='wipe', dur=0.6, delay=0.2)
    el(s, 's0611').update(x=X + b1 + 6, y=282, w=W - b1 - 6, h=96, shape='rect', radius=0, fill='#2D2D30', fs=32, color=HEAD, anim='wipe', dur=0.35, delay=0.7)
    el(s, 's0612').update(x=X, y=404, w=W, h=50, fs=32, lh=1.5, color='#D6D2C9', anim='rise', dur=0.45, delay=0.4)
    t = el(s, 's0613'); t.update(x=X, y=464, w=W, h=50, fs=32, lh=1.5, color='#D6D2C9', anim='rise', dur=0.45, delay=0.8)
    if '<b>' not in t['html']: t['html'] = t['html'].replace('5~6분', '<b>5~6분</b>')
    for i, c, x in (('s0616', 's0617', X), ('bdq2', 'bdq2c', X + W - g)):
        el(s, i).update(x=x, y=584, w=g, h=264, radius=0, anim='fade', delay=0.5)
        el(s, c).update(x=x, y=848, w=g, h=52, shape='rect', radius=0, fill='#212225', fs=26, color='#D6D2C9', anim='fade', delay=0.5)
    n = s['notes']
    for a, b in (('다음 차례가 파랗게 깜빡이면(2분 전)', '왼쪽 큰 칸 아래 「다음 ○차」 줄이 주황으로 켜지며 「대기선으로」가 뜨면(2분 전)'),
                 ('지금 차례는 주황 테두리와 진행 막대, 남은 시간이 나오고, 다음 차례는 2분 전부터 파란 점선으로 깜빡이며 「대기선으로」가 뜹니다. 오른쪽 「한 차례 6분」의 지금 단계 글자도 주황으로 빛납니다.', '왼쪽 큰 칸에 지금 차례 · 착용자와 확인자 순번 · 남은 시간이 크게 나오고 그 아래 막대가 차오릅니다(막대의 검은 금 = 교대가 시작되는 5분). 다음 차례는 2분 전부터 「다음 ○차」 줄이 주황으로 켜지며 「대기선으로」가 뜹니다. 오른쪽 「한 차례 6분」의 지금 단계 글자도 주황으로 바뀝니다.')):
        if a in n: n = n.replace(a, b)
        else: assert b in n, a
    s['notes'] = n
    note(s, 26, '88분 띄워 두는 화면이라 지금 차례와 남은 시간을 크게 앞에 둠. 차례표는 일곱 칸씩 두 줄, 색은 호박색 하나(파랑 · 진한 주황 뺌). 시계 기능 · 0:00 시작 · 단추 · 문구 · 시간은 그대로')

def p27(s):
    # 압력계 세 문제: 칸 세 개를 처음부터 깔고, 홀수 클릭에 바늘 · 짝수 클릭에 판단. 압력계는 납작한 모양(숫자가 눈금 바깥)
    drop(s, 'r3-27*')
    for e in s['els']: e.pop('ao', None)
    W = 538; X = (128, 691, 1254); Y = 216; back = []
    for k, (g, a, t, l, c, h1, h2) in enumerate((('wggA', 's0651', 's0652', 's0652-l', '#AFC98A', '압력 기준 충족', '다른 항목도 확인'), ('wggB', 's0682', 's0683', 's0683-l', AMB, '사용 보류', '충전 또는 교체'), ('wggC', 's0713', 's0714', 's0714-l', WARN, '사용 금지', '담당자에게 알림'))):
        x = X[k]; st = k * 2 + 1
        back.append(R(f'r3-27b{k}', x, Y, W, 484, '#212225', anim='fade', delay=0.1 + k * 0.08))
        el(s, g).update(x=x + (W - 440) // 2, y=Y + 26, w=440, h=440, look='flat', anim='fade')
        el(s, a).update(x=x + 28, y=Y + 20, w=70, h=84, fs=80, lh=1.05, font=NUM, weight=400, color=HEAD, align='left', anim='rise', dur=0.45, rk=k * 2 + 1)
        el(s, l).update(x=x, y=Y + 488, w=W, h=132, fill='#2D2D30', anim='wipe', dur=0.45, delay=0)
        s['els'].append(R(f'r3-27e{k}', x, Y + 488, 6, 132, c, step=st + 1, anim='fade', dur=0.35))
        r = el(s, t); s['els'].remove(r); s['els'].append(r)
        r.update(x=x + 32, y=Y + 502, w=W - 50, h=106, html=f'{h1}<br><span style="font-size:32px;font-weight:600;color:#D6D2C9">{h2}</span>', fs=44, lh=1.2, weight=800, color=c, align='left', anim='rise', dur=0.45, delay=0.2, rk=k * 2 + 2)
    el(s, 'q3key').update(x=128, y=864, w=1664, h=48, fs=30, lh=1.5, color='#D6D2C9', anim='fade')
    s['els'][:0] = back
    note(s, 27, '압력계를 납작한 모양으로 바꿈 — 숫자를 눈금 바깥에 두어 바늘이 가리지 않음(전에는 B · C 에서 바늘이 150 · 50 을 덮었음). 세 칸은 처음부터 깔리고, 판단은 압력계 아래 칸에 크게. 눈금 범위 · 값 · 문구 · 클릭 6번 그대로')

def p28(s):
    # 한 문제씩 크게(위) → 정답이 떨어지면 아래 다섯 칸에 쌓임. 홀수 클릭 문제 · 짝수 클릭 정답 그대로
    drop(s, 'r3-28*', 's28-gr')
    for e in s['els']: e.pop('ao', None)
    Q = [('s0721', 's0722', 's0723'), ('s0726', 's0727', 's0728'), ('s0731', 's0732', 's0733'), ('s0736', 's0737', 's0738'), ('s0741', 's0742', 's0743')]
    Y = 216; H = 420; TY = 656; TH = 244; W = 320
    back = [R('r3-28b', 128, Y, 1664, H, '#212225', anim='fade', delay=0.1)]; top = []
    for k, (q, o, a) in enumerate(Q):
        st = k * 2 + 1; x = 128 + k * (W + 16); out = dict(exit=st + 2, exitAnim='fade') if k < 4 else {}
        el(s, f's28-p{k}').update(x=x, y=TY, w=W, h=TH, fill='#212225', html='', anim='fade', delay=0.15 + k * 0.06); el(s, f's28-p{k}').pop('step', None)
        b = el(s, f's28-p{k}'); s['els'].remove(b); back.append(b)   # 칸이 글 뒤로 가게
        e = el(s, q); ox = el(s, o); ex = el(s, a); c = ox['color']
        top += [dict(T(f'r3-28n{k}', 168, Y + 34, 130, 200, str(k + 1), 190, '#8B877F', 400, lh=1, font=NUM, step=st, anim='rise', dur=0.45, rd=0), **out),
                dict(T(f'r3-28q{k}', 318, Y + 34, 1010, 230, e['html'].replace('면체를 벗', '면체를<br>벗').replace('산소를 넣', '산소를<br>넣').replace('일을 마', '일을<br>마').replace('하는 곳', '하는<br>곳').replace('교육은 연', '교육은<br>연'), 84, HEAD, 800, lh=1.28, step=st, anim='rise', dur=0.5, delay=0.1, rdx=st + 1, rk=90), **out),
                dict(R(f'r3-28x{k}', 1372, Y, 420, H, '#2D2D30', step=st + 1, anim='wipe', dur=0.4), **out),
                dict(T(f'r3-28o{k}', 1372, Y + 30, 420, 360, ox['html'], 300, c, 800, lh=1.2, align='center', step=st + 1, anim='zoom', dur=0.45, delay=0.15, rd=0), **out),
                R(f'r3-28e{k}', x, TY, W, 4, AMB, step=st, anim='wipe', dur=0.45, **out)]
        h = ex['html']
        if '<span' not in h: b1, b2 = h.split('<br>'); h = f'{b1}<br><span style="font-size:28px;font-weight:500;color:#B9B4AA">{b2}</span>'
        ex.update(x=318, y=Y + 278, w=1030, h=116, html=h, fs=38, lh=1.4, weight=700, color='#D6D2C9', anim='rise', dur=0.45, delay=0.35, rk=91, **out)
        back_n = T(f'r3-28m{k}', x + 20, TY + 22, 80, 56, str(k + 1), 48, '#8B877F', 400, lh=1.1, font=NUM, anim='fade', delay=0.2 + k * 0.06, rd=0); top.append(back_n)
        ox.update(x=x + W - 92, y=TY + 16, w=72, h=68, fs=56, lh=1.2, align='right', anim='drop', dur=0.4, delay=0.6, rk=k * 2 + 2)
        e.update(x=x + 20, y=TY + 98, w=W - 36, h=130, fs=28, lh=1.42, weight=600, color='#D6D2C9', valign='top', anim='fade', dur=0.4, delay=0.6, step=st + 1, rk=k * 2 + 1)
    s['els'][:0] = back; s['els'] += top
    note(s, 28, '다섯 문제를 한꺼번에 늘어놓던 것을 한 문제씩 크게 띄우고, 정답이 나오면 아래 다섯 칸에 O · X 로 쌓이게 바꿈. 풀이와 근거는 그 문제를 풀 때 위 큰 칸에 나오고 다음 문제로 넘어가면 사라짐(다시 보려면 이전). 문구 · 근거 · 정답 · 클릭 10번 그대로')

def p29(s):
    # 사진을 가리던 꼬리표를 사진 아래 판정 칸 넷으로 내리고, 사진에는 가 · 나 · 다 · 라 고리만. 고리가 어긋나지 않게 사진 움직임은 뺌
    drop(s, 'r3-29*', 's0748-l', 's0750-l', 's0754-l', 'q2tag*')
    for e in s['els']: e.pop('ao', None)
    LW = 640; Y1 = 344; Y2 = 638; H = 277
    back = [R('r3-29b1', 128, Y1, LW, H, '#212225', anim='fade', delay=0.1), R('r3-29b2', 128, Y2, LW, H, '#212225', anim='fade', delay=0.18),
            R('r3-29e1', 128, Y1, 6, H, AMB, step=1, anim='fade', dur=0.35, exit=2, exitAnim='fade'), R('r3-29e2', 128, Y2, 6, H, AMB, step=2, anim='fade', dur=0.35)]
    el(s, 's0749').update(x=128, y=216, w=LW, h=108, fs=32, lh=1.45, weight=600, color='#D6D2C9', valign='middle', anim='fade', html='활동지 1번은 떠올린 건물마다 답이 다릅니다<br>→ <b>한 분</b>만 발표')
    for y, st, n, h, t in ((Y1, 1, 's0751', 's0752', 's0753'), (Y2, 2, 's0755', 's0756', 's0757')):
        el(s, n).update(x=156, y=y + 22, w=70, h=100, fs=92, lh=1.05, font=NUM, weight=400, color='#8B877F', align='left', anim='rise', dur=0.45, step=st)
        el(s, h).update(x=236, y=y + 26, w=516, h=112, fs=40, lh=1.35, weight=800, color=HEAD, anim='rise', dur=0.45, delay=0.08, step=st)
        el(s, t).update(x=236, y=y + 152, w=516, h=104, fs=30, lh=1.55, weight=500, color='#D6D2C9', anim='rise', dur=0.45, delay=0.2, step=st)
    el(s, 's0752')['html'] = '떠올린 건물은 대상인가?<br>몇 개를 어디에?'
    el(s, 's0756')['html'] = '사진 속 보관함 —<br>점검표 20-E 4항목 판정'
    im = el(s, 'q2img'); im.update(x=792, y=216, w=1000, h=563, radius=0, anim='wipe', dur=0.7, step=2)
    for k in ('kb', 'kbSpeed', 'kbAmt'): im.pop(k, None)
    top = []; W = 241; CY = 795
    C = (1392, 666), (1722, 362), (1352, 419), (1532, 452)
    for k, (g, lab, v, c) in enumerate((('가', '반출', '불량', WARN), ('나', '표지', '불량', WARN), ('다', '손상', '양호', '#AFC98A'), ('라', '개수', '불량', WARN))):
        x = 792 + k * 253; d = 0.15 + k * 0.25; cx, cy = C[k]
        back.append(R(f'r3-29c{k}', x, CY, W, 120, '#2D2D30', step=2, anim='fade', delay=0.3 + k * 0.08))
        back.append(R(f'r3-29t{k}', x, CY, W, 5, c, step=3, anim='wipe', dur=0.35, delay=d))
        el(s, f'q2ring{k}').update(x=cx - 28, y=cy - 28, w=56, h=56, fill='#17181A', stroke=c, sw=5, anim='pop', step=3, delay=d)
        top += [T(f'r3-29g{k}', cx - 28, cy - 21, 56, 42, g, 28, HEAD, 700, lh=1.5, align='center', step=3, anim='fade', dur=0.3, delay=d + 0.1, rd=0),
                T(f'r3-29m{k}', x + 18, CY + 18, 40, 40, g, 28, '#B9B4AA', 700, lh=1.4, step=2, anim='fade', delay=0.4 + k * 0.08, rd=0),
                T(f'r3-29l{k}', x + 58, CY + 18, 150, 40, lab, 28, '#D6D2C9', 600, lh=1.4, step=2, anim='fade', delay=0.4 + k * 0.08, rk=80 + k * 2)]
        el(s, f'q2chip{k}').update(x=x + 58, y=CY + 56, w=170, h=58, html=v, fs=42, lh=1.3, weight=800, color=c, align='left', anim='rise', dur=0.4, delay=d + 0.05, step=3, rk=81 + k * 2)
    s['els'][:0] = back; s['els'] += top
    note(s, 29, '판정 꼬리표가 사진 속 용기 · 상자 · 보관함을 가리던 것을 사진 아래 칸 넷(가 반출 · 나 표지 · 다 손상 · 라 개수)으로 내리고, 사진에는 같은 글자의 고리만 남김. 두 번째 클릭에 항목 이름이 먼저 보이고 세 번째 클릭에 판정이 차례로 열림. 고리가 어긋나지 않게 사진이 천천히 커지던 움직임은 뺌. 발표 인원 「두세 명」은 1번 칸 · 노트와 같은 「한 분」으로 맞춤(사용자 결정 2026-12-28). 다른 문구 · 근거 · 클릭 3번 그대로')

def p30(s):
    # 숫자마다 뜻이 보이는 작은 그림: 층수 · 좌석 100 · 층마다 둘 / 15분 칸 · 용기 눈금 · 나가는 문
    drop(s, 'r3-30*', 'nm-*', 'nm0u*', 'nm1u*')
    for e in s['els']: e.pop('ao', None)
    G = '#D6D2C9'; D = '#4A4946'; M = '#8B877F'; pic_ = []
    def B(i, x, y, w, h, c, st, d, **kw): pic_.append(R(f'r3-30p{i}', x, y, w, h, c, step=st, dur=0.35, delay=round(d, 2), **{'anim': 'fade', **kw}))
    def draw(kind, i, cx, y, st, d):   # 그림 자리: 가운데 cx, 높이 120
        if kind in (7, 5):   # 맨 아래 한 층은 땅 밑(지하층 포함) — 아래층부터 쌓임
            for f in range(kind): B(f'{i}f{f}', cx - 42, y + 107 - f * 17 - (4 if f else 0), 84, 13, M if f == 0 else G, st, d + 0.1 + f * 0.07)
            B(f'{i}g', cx - 54, y + 102, 108, 3, M, st, d)
        elif kind == 100:
            pic_.append({'id': f'r3-30p{i}', 'type': 'image', 'x': cx - 56, 'y': y + 4, 'w': 112, 'h': 112, 'src': 'media/scba-n-seats.svg', 'radius': 0, 'fit': 'contain', 'step': st, 'anim': 'wipe', 'dur': 0.8, 'delay': d + 0.1, 'mask': 'none', 'color': None, 'alt': '좌석을 나타내는 점 100개'})
        elif kind == 2:
            for f in range(3):
                B(f'{i}l{f}', cx - 54, y + 36 + f * 40, 108, 3, M, st, d + f * 0.12)
                for t in (0, 1): B(f'{i}c{f}{t}', cx - 28 + t * 38, y + 8 + f * 40, 18, 28, G, st, d + 0.1 + f * 0.12, shape='round', radius=6)
        elif kind == 30:
            for q in range(4): B(f'{i}q{q}', cx - 54 + q % 2 * 56, y + 6 + q // 2 * 56, 52, 52, G if q < 2 else D, st, d + 0.1 + q * 0.1)
        elif kind in (55, 270):
            fh = round(102 * kind / 300); B(f'{i}n', cx - 13, y, 26, 12, M, st, d); B(f'{i}t', cx - 32, y + 14, 64, 106, D, st, d, shape='round', radius=12)
            B(f'{i}v', cx - 30, y + 118 - fh, 60, fh, AMB if kind == 55 else G, st, d + 0.25, shape='round', radius=10, anim='rise')
        else:
            B(f'{i}d', cx - 38, y + 2, 76, 116, 'transparent', st, d, stroke=G, sw=5)
            pic_.append(T(f'r3-30p{i}a', cx - 38, y + 26, 76, 66, '→', 48, G, 700, lh=1.3, align='center', step=st, anim='left', dur=0.45, delay=d + 0.25, rd=0))
    N = (('7', '층 이상'), ('5', '층 이상'), ('100', '명 이상'), ('2', '개 이상')), (('30', '분 이상'), ('55', 'bar 이하'), ('200', 'L 이상'), ('270', 'bar 이상'))
    back = []; top = []; W = 406; H = 290
    for g in (0, 1):
        x0 = (128, 972)[g]; st = g + 1
        el(s, f'nmlab{g}').update(x=x0, y=210, w=820, h=44, fs=30, lh=1.4, color='#D6D2C9', anim='rise', dur=0.4, rk=1 + g * 20)
        for k in range(4):
            x = x0 + (k % 2) * (W + 8); y = 264 + (k // 2) * (H + 8); d = 0.1 + k * 0.14; n, u = N[g][k]; hot = n == '55'
            back.append(R(f'r3-30b{g}{k}', x, y, W, H, '#212225', anim='fade', delay=0.05 + (g * 4 + k) * 0.03))
            if hot: back.append(R('r3-30e', x, y, 6, H, AMB, step=st, anim='fade', dur=0.35, delay=d))
            el(s, f'nm{g}n{k}').update(x=x + 24, y=y + 18, w=200, h=128, fs=132, lh=0.98, color=AMB if hot else HEAD, anim='rise', dur=0.45, delay=d, rk=2 + g * 20 + k * 4, html=n)
            top.append(T(f'r3-30u{g}{k}', x + 34 + len(n) * 53, y + 92, 130, 42, u, 28, SUB, 700, lh=1.4, step=st, anim='rise', dur=0.45, delay=d, rk=2.5 + g * 20 + k * 4))
            draw(int(n), f'{g}{k}', x + 334, y + 24, st, d + 0.1)
            el(s, f'nm{g}l{k}').update(x=x + 24, y=y + 156, w=W - 36, h=84, fs=28, lh=1.4, weight=700, color='#ECE9E2', valign='top', anim='rise', dur=0.45, delay=d + 0.08, rk=3 + g * 20 + k * 4)
            el(s, f'nm{g}s{k}').update(x=x + 24, y=y + 242, w=W - 36, h=36, fs=24, lh=1.4, color='#B9B4AA', valign='top', anim='fade', dur=0.45, delay=d + 0.15, rk=4 + g * 20 + k * 4)
    back.append(R('r3-30k', 128, 868, 1664, 76, '#2D2D30', step=3, anim='wipe', dur=0.45))
    el(s, 'nmkey')['html'] = el(s, 'nmkey')['html'].replace('이상 · 기록', '이상\u00a0· 기록')
    el(s, 'nmkey').update(x=156, y=880, w=1600, h=52, fs=34, lh=1.5, weight=600, color='#D6D2C9', anim='rise', dur=0.45, delay=0.2, rk=60)
    s['els'][:0] = back; s['els'] += top + pic_
    note(s, 30, '가지 그림을 숫자마다 뜻이 보이는 작은 그림으로 바꿈 — 7 · 5는 층(맨 아래 한 칸은 지하층), 100은 좌석 점 100개, 2는 층마다 용기 둘, 30은 15분 칸 두 개, 55 · 270은 300 bar 용기에 찬 높이, 200은 나가는 문. 그림은 설명용. 숫자 · 문구 · 근거 · 클릭 3번 그대로')

def p31(s):
    # 마무리: 질문을 크게, 짝에게 말할 문장은 칸으로, 확인 네 가지는 줄 칸으로. 글은 그림의 어두운 왼쪽(x 1010 까지)만
    drop(s, 'r3-31*'); W = 880
    el(s, 's0763').update(y=136, fs=28, h=44, color='#D6D2C9', anim='fade')
    el(s, 's0764').update(y=184, w=900, h=236, fs=92, lh=1.24, anim='mask', delay=0.05, dur=0.6)
    back = [R('r3-31b', 128, 440, W, 148, '#212225', anim='wipe', dur=0.45, delay=0.35), R('r3-31e', 128, 440, 6, 148, AMB, anim='fade', dur=0.3, delay=0.3)]
    el(s, 's0765').update(x=160, y=454, w=W - 44, h=120, fs=34, lh=1.7, weight=600, color=HEAD, anim='rise', dur=0.45, delay=0.4,
        html='짝에게 점검할 장소와 항목을 하나씩 말해 보세요.<br><span style="font-size:30px;font-weight:500;color:#D6D2C9">예시\u3000“내일 로비 보관함 앞의 장애물을 확인하겠습니다.”</span>')
    for k, i in enumerate(('s0766', 's0767', 's0768', 's0769')):
        y = 612 + k * 84; d = 0.6
        back += [R(f'r3-31r{k}', 128, y, W, 76, '#212225', anim='wipe', dur=0.45, delay=d), R(f'r3-31c{k}', 128, y, 72, 76, '#2D2D30', anim='fade', dur=0.35, delay=d)]
        e = el(s, i); e['html'] = e['html'].replace('<b>✓</b>', '✓')
        e.update(x=148, y=y + 12, w=W - 30, h=52, fs=34, lh=1.5, weight=700, color='#ECE9E2', anim='rise', dur=0.4, delay=d + 0.12)
    # 나오는 차례 = 목록 차례(순서마다 조금씩 늦게 시작): 제목 → 말할 문장 → 확인 네 줄
    by = {e['id']: e for e in s['els'] + back}
    order = ['s0763', 's0764', 'r3-31b', 'r3-31e', 's0765'] + [i for k, t in enumerate(('s0766', 's0767', 's0768', 's0769')) for i in (f'r3-31r{k}', f'r3-31c{k}', t)]
    s['els'] = [by[i] for i in order] + [e for e in s['els'] if e['id'] not in order]
    note(s, 31, '질문 글자를 키우고, 짝에게 말할 문장은 주황 선 칸으로, 확인 네 가지는 줄 칸으로 하나씩 이어 나옴(클릭 없음). 그림 · 구도 · 문구 · 근거 그대로')

def p32(s):
    # 근거 목록: 한 줄 표 → 근거마다 카드 한 장(구분 · 이름 · 번호와 시행일 · 조문). 교재 두 권은 카드 둘로
    drop(s, 'r3-32*')
    L = [('법', '「화재의 예방 및 안전관리에 관한 법률」', '법률 제21396호, 2026. 2. 27. 시행', '제24조 제5항 · 제37조 제1항'),
         ('규칙', '같은 법 시행규칙', '행정안전부령 제628호, 2026. 7. 1. 시행', '제36조'),
         ('시행령', '「소방시설 설치 및 관리에 관한 법률 시행령」', '대통령령 제36728호, 2026. 10. 2. 시행', '별표 4 제3호 나목'),
         ('고시', '「인명구조기구의 화재안전성능기준(NFPC 302)」', '소방청고시 제2025-16호, 2025. 12. 1. 시행', '제3조 · 제4조'),
         ('공고', '「인명구조기구의 화재안전기술기준(NFTC 302)」', '국립소방연구원공고 제2026-12호, 2026. 3. 1. 시행', '표 2.1.1.1 · 12. 20. 원문 확인'),
         ('고시', '「공기호흡기의 형식승인 및 제품검사의 기술기준」', '소방청고시 제2024-12호, 2024. 4. 19. 개정', '제3 · 4 · 10 · 20조'),
         ('고시', '「소방시설 자체점검사항 등에 관한 고시」', '소방청고시 제2022-71호', '별지 제4호서식 · 20-E-001~004 · 9-N-003'),
         ('규칙', '「고압가스 안전관리법 시행규칙」', '산업통상부령 제15호, 2026. 6. 11. 시행', '제39조 · 별표 22'),
         ('교재', '「1급 소방안전관리자」 제2권', '한국소방안전원 · 2026', '1급 제2권 135~141쪽'),
         ('교재', '「화재대응능력 2급」 · 「소방전술 1 · 2」', '중앙소방학교 2026 공통교재', '125~139 · 386~388쪽 등')]
    ids = [(f's0{770 + k * 3}', f's0{771 + k * 3}', f's0{772 + k * 3}') for k in range(9)] + [('r3-32t', 'r3-32n', 'r3-32a')]
    s['els'] = [e for e in s['els'] if e['id'] not in sum(ids, ())]
    W = 826; H = 132; back = []; top = []
    for k, ((t, n, m, a), (i1, i2, i3)) in enumerate(zip(L, ids)):
        x = 128 + (k // 5) * (W + 12); y = 212 + (k % 5) * (H + 10)
        kw = dict(anim='none')   # 질문이 나왔을 때 바로 보게 한 번에
        back += [R(f'r3-32b{k}', x, y, W, H, '#212225', **kw), R(f'r3-32c{k}', x, y, 108, H, '#2D2D30', **kw)]
        top += [T(i1, x, y + 46, 108, 42, t, 28, '#D6D2C9', 700, lh=1.45, align='center', rk=k * 3 + 1, **kw),
                T(i2, x + 130, y + 11, W - 140, 78, f'{n}<br><span style="font-size:24px;font-weight:500;color:#B9B4AA">{m}</span>', 28, HEAD, 700, lh=1.38, rk=k * 3 + 2, **kw),
                T(i3, x + 130, y + 87, W - 140, 38, a, 26, '#ECE9E2', 700, lh=1.4, rk=k * 3 + 3, **kw)]
    for i in ('s0799', 'v4-tail'): el(s, i)['anim'] = 'none'
    s['tr'] = 'none'   # 겹쳐 넘기면 31장 글과 겹쳐 보여, 바로 바뀌게
    s['els'][:0] = back; s['els'] += top
    note(s, 32, '한 줄씩 늘어선 표를 근거마다 카드 한 장으로 바꿈 — 왼쪽 구분, 이름, 번호 · 시행일, 조문 순. 교재 두 권은 카드 둘로 나눔. 장이 열리면 한 번에 보임. 법령 이름 · 번호 · 날짜 · 조문 · 쪽수는 그대로(다시 조회하지는 않음, 확인일은 위 [부록] 줄)')

def p33(s):
    # 전체 영상: 영상을 키우고, 옆에 구간 시각 일곱 개(노트에 있던 것, 영상과 대조함). 실습 범위 밖 구간은 흐리게
    drop(s, 'r3-33*', 's0802-l')
    v = el(s, 's0801'); v.update(x=128, y=212, w=1180, h=664, radius=0, anim='fade', delay=0)
    X = 1320; W = 472; H = 62; back = []; top = []
    L = [('0:10', '조립 · 장착'), ('1:26', '등지게'), ('1:50', '면체'), ('2:00', '양압 확인'), ('2:50', '경보기 · 비상호흡'), ('4:50', '탈착'), ('5:40', '장비 확인')]
    for k, (t, n) in enumerate(L):
        y = 212 + k * (H + 6); out = k == 4
        back += [R(f'r3-33b{k}', X, y, W, H, '#1B1C1E' if out else '#212225', anim='none'),
                 R(f'r3-33c{k}', X, y, 112, H, '#232325' if out else '#2D2D30', anim='none')]
        top += [T(f'r3-33t{k}', X, y + 8, 112, 48, t, 38, '#8F8B83' if out else HEAD, 400, font=NUM, lh=1.25, align='center', anim='fade', dur=0.3, rk=10 + k * 2),
                T(f'r3-33n{k}', X + 130, y + 12, 230 if out else W - 140, 40, n, 28, '#8F8B83' if out else INK, 600, lh=1.35, anim='fade', dur=0.3, rk=11 + k * 2)]
    top.append(T('r3-33o', X + 352, 212 + 4 * (H + 6) + 13, 108, 38, '범위 밖', 24, '#B9B4AA', 500, lh=1.4, align='right', anim='fade', dur=0.3, rk=19.5))
    back += [R('r3-33w', X, 700, W, 176, '#212225', anim='none'), R('r3-33we', X, 700, 5, 176, AMB, anim='none'),
             R('r3-33s', 128, 888, 1664, 72, '#212225', anim='none')]
    w = el(s, 's0805'); w.update(x=X + 24, y=710, w=W - 40, h=156, fs=24, color='#ECE9E2', weight=500, lh=1.5, valign='middle', anim='none', rk=30)
    a = el(s, 's0803'); a.update(x=150, y=903, w=130, h=42, fs=26, color='#B9B4AA', weight=700, lh=1.5, anim='none', rk=31)
    b = el(s, 's0804'); b.update(x=290, y=903, w=1490, h=42, fs=26, color='#ECE9E2', weight=500, lh=1.5, anim='none', rk=32,
        html='중앙소방학교 「[화재 2급] 공기호흡기 장착 및 비상호흡법」<span style="color:#B9B4AA">\u2003공공누리 제1유형 (출처 표시 · 상업적 이용 · 변경 가능)</span>')
    el(s, 's0808')['anim'] = 'none'
    s['els'] = [v] + back + top + [e for e in s['els'] if e is not v]   # 영상 먼저, 그다음 구간 시각 차례로
    note(s, 33, '영상을 키우고, [구간] 시각을 화면 오른쪽에 목록으로 올림(영상과 대조함 2026-12-28) — 영상 아래 막대에서 그 시각으로 옮겨 틉니다. 「범위 밖」 표시는 2:50 경보기 · 비상호흡 구간. 출처 문구는 그대로, 아래 한 줄로')

FN = {1: p1, 2: p2, 3: p3, 4: p4, 5: p5, 6: p6, 7: p7, 8: p8, 9: p9, 10: p10, 11: p11, 12: p12, 13: p13, 14: p14, 15: p15, 16: p16, 17: p17, 18: p18, 19: p19, 20: p20, 21: p21, 22: p22, 23: p23, 24: p24, 25: p25, 26: p26, 27: p27, 28: p28, 29: p29, 30: p30, 31: p31, 32: p32, 33: p33}
def main():
    d = json.load(open(V4, encoding='utf-8'))
    for a in sys.argv[1:]:
        n = int(a); FN[n](d['slides'][n - 1]); print('ok', n)
    d['modified'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
    open(V4, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
    p = D + 'index.json'; ix = json.load(open(p, encoding='utf-8'))
    for i in ix['items']:
        if i['id'] == N4: i['modified'] = d['modified']
    raw = open(p, encoding='utf-8').read(); ind = 1 if raw.startswith('{\n "') else 2 if raw.startswith('{\n  "') else None
    open(p, 'w', encoding='utf-8').write(json.dumps(ix, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else ''))
main()
