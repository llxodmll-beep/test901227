# 공기호흡기 V3 2차 다듬기(2026-12-24 사용자 지시): 장마다 내용에 맞는 도식 · 입체 블록 · 장 넘김을 더한다.
# 지금 교안을 그 자리에서 고친다(다시 만들지 않음). 쓰기: python3 tools/scba-deck/v3_r2.py tr 4 5
import json, sys
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분) V3.json'
d = json.load(open(P, encoding='utf-8'))
GREY, WHITE, AMB = '#AEB8C6', '#FFFFFF', '#E8A45C'
def el(s, i): return next(e for e in s['els'] if e['id'] == i)
def drop(s, *ids): s['els'] = [e for e in s['els'] if e['id'] not in ids]
def put(s, e):
    drop(s, e['id']); s['els'].append(e)
def T(i, x, y, w, h, html, fs, color=WHITE, weight=500, align='left', **kw):
    return dict(id=i, type='text', x=x, y=y, w=w, h=h, html=html, fs=fs, color=color, weight=weight, align=align, lh=kw.pop('lh', 1.4), anim=kw.pop('anim', 'rise'), **kw)
def B(i, x, y, w, h, fill, depth=16, **kw):
    return dict(id=i, type='shape', shape='block', x=x, y=y, w=w, h=h, fill=fill, depth=depth, html=kw.pop('html', ''), fs=kw.pop('fs', 24), color=kw.pop('color', WHITE), radius=0, anim=kw.pop('anim', 'rise'), **kw)
def note(s, n, t):
    k = f'[V3 2차 {n}장]'
    s['notes'] = '\n'.join(l for l in s['notes'].split('\n') if not l.startswith(k)) + f'\n{k} {t}'

def tr(_=None):
    # 장 넘김: 부 표지 = 다가오며(zoom), 부 안의 장 = 옆에서 덮기(cover — 앞 장이 그대로 있고 새 장이 덮음, 빈 틈이 안 보임), 처음 · 실습 진행판 · 마무리 · 부록 = 겹치기(fade)
    for i, s in enumerate(d['slides'], 1):
        s['tr'] = 'zoom' if i in (6, 10, 14, 19) else 'fade' if i in (1, 2, 3, 26, 31, 32, 33) else 'cover'

def p4(s):
    # 가는 막대 → 시간 비율 그대로의 입체 막대 + 분 눈금
    D = 14
    for k in range(4):
        bg, b = el(s, f's4-bg{k}'), el(s, f's4-b{k}')
        bg.update(y=236, h=70, w=b['w'] - D if b['w'] > 80 else b['w'] - 8, fill='rgba(255,255,255,0.07)')
        b.update(shape='block', depth=D if b['w'] > 80 else 8, y=222, h=84, fill=AMB if k == 2 else '#7C8AA0', anim='wipe', dur=1.3 if k == 2 else 0.7)
    el(s, 's4-b0').update(html='이론', fs=26, color='#0B1626', weight=800)
    el(s, 's4-b2').update(html='직접 써 보는 시간', fs=28, color='#1A1206', weight=800)
    for i, (x, t, al) in enumerate([(128, '0', 'left'), (372, '20', 'center'), (441, '24', 'center'), (1650, '112', 'center'), (1672, '120분', 'right')]):
        w = 120 if al != 'center' else 66
        put(s, T(f's4-tk{i}', x, 316, w, 36, t, 24, GREY, 500, al, font='mono', anim='fade', delay=0.5 + i * 0.08))
    el(s, 's4-tk3').update(x=1560, w=90, align='right'); el(s, 's4-tk4').update(x=1672, w=120)
    for k in range(4):
        Y = 376 + 100 * k
        el(s, f's4-r{k}')['y'] = Y
        el(s, f's4-n{k}').update(y=Y + 14, fs=48, h=70); el(s, f's4-m{k}')['y'] = Y + 20; el(s, f's4-d{k}')['y'] = Y + 28
    el(s, 's4-r4')['y'] = 776
    el(s, 's4-gk')['y'] = 830; el(s, 's4-g')['y'] = 818; el(s, 's4-g2')['y'] = 884
    note(s, 4, '위 막대를 시간 비율 그대로의 입체 막대(이론 20 · 안내 4 · 실습 88 · 정리 8)로 바꾸고 분 눈금(0 · 20 · 24 · 112 · 120)을 붙임. 클릭 4번 그대로.')

def p5(s):
    # 줄 목록 → 올라가는 계단(입체 블록 3단): 업무 → 훈련 · 교육 → 연 1회, 맨 위에서 결론으로
    refs = [el(s, f's5-l{k}')['html'] for k in range(3)]
    drop(s, 's5-r0', 's5-r1', 's5-r2', 's5-r3', 's5-l0', 's5-l1', 's5-l2')
    H = [76, 146, 216]; BOT = 700
    for k in range(3):
        x = 128 + 555 * k; top = BOT - H[k]; st = k + 1
        put(s, B(f's5-b{k}', x, top, 548, H[k], '#22344F' if k < 2 else '#2E4466', 18, html=refs[k], fs=24, color=GREY, weight=500, align='left', step=st, dur=0.9))
        el(s, f's5-n{k}').update(x=x, y=top - 202, w=80, h=40, fs=26, step=st, delay=0.25)
        el(s, f's5-h{k}').update(x=x, y=top - 160, w=530, h=60, fs=40, step=st, delay=0.3)
        el(s, f's5-d{k}').update(x=x, y=top - 96, w=520, h=88, fs=28, step=st, delay=0.4)
    el(s, 's5-d0')['html'] = '소방시설 관리 · 소방훈련과 교육<br>화재 시 초기대응'
    el(s, 's5-ck').update(y=800, delay=1.0); el(s, 's5-c').update(y=784, delay=1.1)
    note(s, 5, '세 줄 목록을 올라가는 계단(입체 블록 3단)으로 바꿈 — 근거 조문은 블록 앞면에. 문구 · 클릭 3번 그대로.')

def H(i, x, y, w, st=None, d=0, a=0.16):
    e = dict(id=i, type='shape', shape='rect', x=x, y=y, w=w, h=1, fill=f'rgba(255,255,255,{a})', html='', fs=24, color=WHITE, radius=0, anim='wipe', dur=0.8)
    if st: e['step'] = st
    if d: e['delay'] = d
    return e

def p7(s):
    # 줄 목록 → 건물 세 채(입체 블록으로 쌓은 층): 7층 관광호텔 · 5층 병원 · 낮고 넓은 다중이용 건물
    drop(s, 's7-ha', 's7-hb', 's7-r0', 's7-r1', 's7-r2', 's7-n0', 's7-n1', 's7-n2')
    X = [128, 690, 1252]; BASE = 500; FL = [7, 5, 2]; BW = [200, 200, 320]
    put(s, H('s7-gr', 128, BASE, 1664, None, 0.3, 0.3))
    for k in range(3):
        st = k + 1; x = X[k]
        for f in range(FL[k]):
            put(s, B(f's7-f{k}{f}', x, BASE - 34 - 26 * f, BW[k], 34, '#2B3D5C' if f < FL[k] - 1 else '#3A5078', 12, step=st, dur=0.5, delay=round(0.07 * f, 2)))
        if k < 2:
            put(s, T(f's7-g{k}', x + 232, BASE - 118, 280, 36, '지하층 포함', 24, GREY, 500, step=st, delay=0.5))
            put(s, T(f's7-b{k}', x + 232, BASE - 84, 300, 80, f'<span data-count="{FL[k]}">{FL[k]}</span>층 이상', 56, WHITE, 800, step=st, delay=0.55, count='odo', ls=-0.03, lh=1.3))
        el(s, f's7-h{k}').update(x=x, y=536, w=540, h=126, fs=38 if k < 2 else 30, step=st, delay=0.6, lh=1.35)
        el(s, f's7-s{k}').update(x=x, y=664 if k == 2 else 596, w=530, h=80, fs=26, step=st, delay=0.7)
        put(s, H(f's7-l{k}', x, 756, 510, st, 0.8))
        el(s, f's7-e{k}').update(x=x, y=770, w=530, h=90, fs=28, step=st, delay=0.85)
    el(s, 's7-h0')['html'] = '관광호텔'; el(s, 's7-h1')['html'] = '병원'
    el(s, 's7-h2')['html'] = '영화상영관 · 대규모점포<br>지하역사 · 지하상가<br>이산화탄소소화설비 설치 대상'
    el(s, 's7-s0')['html'] = '지하층 포함 7층 이상 · 관광호텔 용도로 쓰는 층'; el(s, 's7-s1')['html'] = '지하층 포함 5층 이상 · 병원 용도로 쓰는 층'
    el(s, 's7-s2')['html'] = '영화상영관은 수용인원 100명 이상<br>호스릴 방식은 제외'
    el(s, 's7-r3').update(y=884); el(s, 's7-wk').update(y=914); el(s, 's7-w').update(y=906, fs=36)
    note(s, 7, '줄 목록을 건물 세 채(입체 블록으로 쌓은 층 — 7층 · 5층 · 낮고 넓은 건물)로 바꿈. 건물 그림은 층수를 보여 주는 설명용 도식(실제 건물 모양 아님). 문구 · 근거 · 클릭 4번 그대로.')

def p8(s):
    # 표 → 건물 네 채 위에 공기호흡기 자리(호박색 블록)를 직접 놓은 배치 그림. 호박색 = 공기호흡기 한 가지 뜻
    drop(s, 's8-h0', 's8-h1', 's8-h2', 's8-h3', 's8-r0', 's8-r1', 's8-r2', 's8-r3')
    X = [128, 552, 976, 1400]; BASE = 560; NAVY, TOP = '#2B3D5C', '#3A5078'
    put(s, H('s8-gr', 128, BASE, 1664, None, 0.3, 0.3))
    def mark(i, x, y, st, d): put(s, B(i, x, y, 26, 32, AMB, 7, step=st, anim='drop', dur=0.5, delay=d))
    for k in range(4):
        st = k + 1; x = X[k]
        if k < 2:
            n = 7 if k == 0 else 5
            for f in range(n): put(s, B(f's8-f{k}{f}', x, BASE - 34 - 26 * f, 180, 34, TOP if f == 0 else NAVY, 12, step=st, dur=0.45, delay=round(0.06 * f, 2)))
            for j in range(2): mark(f's8-m{k}{j}', x + 196 + 34 * j, BASE - 32, st, 0.6 + 0.15 * j)
            put(s, T(f's8-p{k}', x + 196, BASE - 76, 200, 36, '로비', 24, GREY, 500, step=st, delay=0.7))
        elif k == 2:
            for f in range(3):
                put(s, B(f's8-f2{f}', x, BASE - 50 - 42 * f, 250, 50, NAVY, 12, step=st, dur=0.45, delay=round(0.1 * f, 2)))
                for j in range(2): mark(f's8-m2{f}{j}', x + 262 + 34 * j, BASE - 40 - 42 * f, st, 0.5 + 0.12 * f + 0.1 * j)
            put(s, T('s8-p2', x + 262, BASE - 164, 140, 36, '층마다', 24, GREY, 500, step=st, delay=0.9))
        else:
            put(s, B('s8-f30', x, BASE - 120, 210, 120, NAVY, 14, step=st, dur=0.6, html='CO₂ 설비<br>장소', fs=24, color=GREY, weight=500))
            mark('s8-m30', x + 232, BASE - 32, st, 0.6)
            put(s, T('s8-p3', x + 222, BASE - 76, 180, 36, '출입구 바깥', 24, GREY, 500, step=st, delay=0.7))
        el(s, f's8-a{k}').update(x=x, y=588, w=400, h=84, fs=28, lh=1.4, delay=0.3)
        el(s, f's8-q{k}').update(x=x, y=676, w=400, h=60, fs=42, weight=800, ls=-0.02, delay=0.4)
        el(s, f's8-l{k}').update(x=x, y=740, w=400, h=80, fs=26, delay=0.5)
        el(s, f's8-c{k}').update(x=x, y=828, w=400, h=36, fs=24, align='left', delay=0.6)
    el(s, 's8-a3')['html'] = '이산화탄소소화설비<br>설치 대상'
    el(s, 's8-l0')['html'] = '로비 · 프런트 등<br>잘 보이는 곳'; el(s, 's8-l1')['html'] = '로비 · 접수 · 수납처 등<br>잘 보이는 곳'
    el(s, 's8-l2')['html'] = '층마다 · 일부는 직원 상주<br>인근 사무실 가능'; el(s, 's8-l3')['html'] = '설비 장소 출입구<br>바깥 가까운 곳'
    for k in range(4): el(s, f's8-c{k}')['html'] = 'NFPC 302 제4조 제1항 ' + ['제1호', '제2호', '제3호', '제4호'][k]
    el(s, 's8-r4').update(y=884); el(s, 's8-ck').update(y=930); el(s, 's8-c').update(y=914, fs=42)
    note(s, 8, '표를 배치 그림으로 바꿈 — 건물 네 채(입체 블록)에 공기호흡기 자리를 호박색 블록으로 놓음(로비 2 · 로비 2 · 층마다 2 · 출입구 바깥 1). 건물은 설명용 도식. 문구 · 근거 · 클릭 4번 그대로(근거 꼬리표는 「NFPC 302 제4조 제1항 제N호」로 풀어 씀).')

def p12(s):
    # 숫자 네 개 아래에 압력 눈금 막대(0 ~ 300 bar): 경보 55 · 착용 전 270(교재 예시)
    X0, WD, Y = 128, 1664, 716
    px = lambda v: round(X0 + (WD - 12) * v / 300)
    put(s, B('s12-pb', X0, Y, WD, 40, '#33435F', 12, step=2, anim='wipe', dur=0.9))
    put(s, B('s12-pa', X0, Y, px(55) - X0 + 12, 40, AMB, 12, step=2, anim='wipe', dur=0.9, delay=0.6))
    put(s, dict(id='s12-p270', type='shape', shape='rect', x=px(270), y=Y + 12, w=3, h=28, fill='#FFFFFF', html='', fs=24, color=WHITE, radius=0, anim='fade', step=2, delay=1.0))
    for i, (v, t, al) in enumerate([(0, '0', 'left'), (55, '55 · 경보', 'left'), (270, '270 · 착용 전(교재 예시)', 'right'), (300, '300 bar', 'right')]):
        x = px(v) if al == 'left' else px(v) - 420 + (3 if v == 270 else 12)
        if v == 270: x = px(270) - 440
        put(s, T(f's12-pt{i}', x, Y + 46, 420 if al == 'right' else 300, 36, t, 24, AMB if v == 55 else GREY, 600 if v == 55 else 500, al, font='mono' if v in (0,) else None, anim='fade', step=2, delay=1.1 + 0.08 * i))
    for e in s['els']:
        if e['id'].startswith('s12-pt') and e.get('font') is None: e.pop('font', None)
    el(s, 's12-pt0')['x'] = X0; el(s, 's12-pt1')['x'] = px(55) + 10; el(s, 's12-pt0')['html'] = ''
    el(s, 's12-pt2').update(x=px(270) - 432, w=420); el(s, 's12-pt3').update(x=X0 + WD - 160, w=160)
    for k in range(4): el(s, f's12-d{k}').update(y=586)
    el(s, 's12-r').update(y=826); el(s, 's12-jk').update(y=880); el(s, 's12-j').update(y=864)
    note(s, 12, '숫자 아래에 압력 눈금 막대(0 ~ 300 bar)를 더함 — 경보 55 bar 구간은 호박색, 착용 전 270 bar(교재 예시)는 흰 눈금. 300 bar = 형식승인 기준 30 MPa. 클릭 2에 함께 나옴. 클릭 4번 그대로.')

def R(i, x, y, w, h, fill, **kw):
    return dict(id=i, type='shape', shape='rect', x=x, y=y, w=w, h=h, fill=fill, html='', fs=24, color=WHITE, radius=0, anim=kw.pop('anim', 'wipe'), **kw)

def p15(s):
    # 줄 목록 → 두 구역 그림: 깨끗한 공기 구역(왼쪽 밝은 바닥) ↔ 연기 구역(오른쪽 어두운 바닥), 경보 때 나오는 화살
    drop(s, 's15-r0', 's15-r1', 's15-r2', 's15-r3', 's15-r4')
    put(s, B('s15-za', 128, 478, 800, 96, '#2E4466', 18, html='깨끗한 공기가 있는 곳', fs=26, color='#C9D3E3', weight=600, step=1, dur=0.8))
    put(s, B('s15-zb', 944, 478, 848, 96, '#161D2B', 18, html='연기 · 오염 가능 구역', fs=26, color=GREY, weight=600, step=2, dur=0.8))
    put(s, R('s15-ar', 560, 452, 900, 3, AMB, step=2, dur=0.9, delay=0.5))
    put(s, dict(id='s15-ah', type='shape', shape='triangle', x=538, y=442, w=24, h=24, rot=-90, fill=AMB, html='', fs=24, color=WHITE, anim='fade', step=2, delay=1.2))
    for k, x in ((0, 128), (1, 944)):
        st = k + 1
        el(s, f's15-n{k}').update(x=x, y=262, w=80, h=44, fs=26)
        el(s, f's15-h{k}').update(x=x + 70, y=254, w=730, h=60, fs=38)
        el(s, f's15-d{k}').update(x=x + 70, y=316, w=730, h=84, fs=26)
        el(s, f's15-s{k}').update(x=x + 70, y=400, w=500, h=36, align='left')
    el(s, 's15-d0')['html'] = '연기가 보이지 않아도 오염 가능성이 있으면<br>벗지 않습니다'
    put(s, H('s15-l2', 128, 648, 800, 3)); put(s, H('s15-l3', 944, 648, 848, 4))
    for k, x in ((2, 128), (3, 944)):
        el(s, f's15-n{k}').update(x=x, y=680, w=80, h=44, fs=26)
        el(s, f's15-h{k}').update(x=x + 70, y=672, w=730, h=60, fs=38)
        el(s, f's15-d{k}').update(x=x + 70, y=734, w=730, h=84, fs=26)
        el(s, f's15-s{k}').update(x=x + 70, y=826, w=500, h=36, align='left')
    el(s, 's15-d2')['html'] = '용기에는 ‘공기’만<br>제품에 붉은 글씨로 표시돼 있습니다'
    el(s, 's15-d3')['html'] = '짝과 함께 연습합니다<br>화재 현장 진입은 실습 범위에서 제외'
    note(s, 15, '줄 목록을 두 구역 그림으로 바꿈 — 왼쪽 밝은 바닥(깨끗한 공기) · 오른쪽 어두운 바닥(연기 · 오염 가능), 경보 때 나오는 호박색 화살. 03 · 04 는 아래 두 칸. 문구 · 근거 · 클릭 4번 그대로.')

def p17(s):
    # 용기 재검사 글 아래에 햇수 줄(0 ~ 18년): 10년까지 5년마다, 그 뒤 3년마다
    X0, WD, Y = 1150, 642, 512; px = lambda v: round(X0 + (WD - 8) * v / 18)
    put(s, B('s17-tb', X0, Y, WD, 22, '#33435F', 8, step=2, anim='wipe', dur=0.9, delay=0.3))
    put(s, B('s17-ta', px(10), Y, X0 + WD - px(10), 22, '#55688A', 8, step=2, anim='wipe', dur=0.6, delay=0.9))
    for i, v in enumerate((5, 10, 13, 16)):
        put(s, R(f's17-tm{i}', px(v) - 1, Y + 8, 3, 14, WHITE, anim='fade', step=2, delay=1.1 + 0.12 * i))
        put(s, T(f's17-tl{i}', px(v) - 50, Y + 28, 100, 36, f'{v}년', 24, WHITE if v <= 10 else GREY, 600, 'center', anim='fade', step=2, delay=1.15 + 0.12 * i))
    put(s, T('s17-t0', X0, Y + 28, 120, 36, '제조', 24, GREY, 500, anim='fade', step=2, delay=1.0))
    el(s, 's17-ss0').update(y=582)
    el(s, 's17-sr1')['y'] = 644; el(s, 's17-sh1')['y'] = 664; el(s, 's17-sb1')['y'] = 722; el(s, 's17-ss1')['y'] = 868
    drop(s, 's17-sr2')
    note(s, 17, '용기 재검사 글 아래에 햇수 줄을 더함(제조 뒤 5 · 10년, 그 뒤 13 · 16년 — 10년 이하 5년마다 · 10년 넘으면 3년마다를 그림으로 옮긴 예시. 실제 재검사일은 용기 각인 · 검사 기록으로 확인). 클릭 3번 그대로.')

def p25(s):
    # 네 줄 목록 → 실습 한 차례의 시간 줄(착용 전 · 착용 중 · 교대 전) 위에 수칙을 건 그림
    drop(s, 's0558-l', 's0562-l', 's0566-l', 's0570-l')
    SEG = [('s25-b0', 128, 420, '착용 전', 1), ('s25-b1', 556, 820, '착용 중', 2), ('s25-b2', 1384, 408, '교대 전', 4)]
    for i, x, w, t, st in SEG:
        put(s, B(i, x, 312, w, 76, '#2E4466' if st == 2 else '#22344F', 16, html=t, fs=28, color='#C9D3E3', weight=700, step=st, anim='wipe', dur=0.8))
    for h, d, x, w in (('s0560', 's0561', 128, 400), ('s0564', 's0565', 556, 380), ('s0568', 's0569', 976, 380), ('s0572', 's0573', 1384, 400)):
        el(s, h).update(x=x, y=428, w=w, h=56, fs=36)
        el(s, d).update(x=x, y=490, w=w, h=200, fs=26, lh=1.5, color='#C9D3E3')
    put(s, H('s25-l', 128, 738, 1664, 5))
    el(s, 'sfkey').update(y=782, h=100, fs=32)
    note(s, 25, '네 줄 목록을 실습 한 차례의 시간 줄(착용 전 · 착용 중 · 교대 전, 입체 블록)에 건 그림으로 바꿈 — 사전 확인은 착용 전, 즉시 중지 · 동작은 착용 중, 위생은 교대 전. 문구 · 클릭 5번 그대로.')

def p30(s):
    # 4칸 × 2줄 → 가운데 「공기호흡기」에서 두 갈래(비치 기준 · 장비 숫자)로 뻗는 숫자 지도
    drop(s, *[f'nm{g}t{k}-l' for g in (0, 1) for k in range(4)])
    put(s, B('nm-hub', 800, 486, 320, 132, '#2E4466', 18, html='공기호흡기', fs=38, color=WHITE, weight=800, anim='zoom', dur=0.8, delay=0.3))
    LN = 'rgba(255,255,255,0.34)'
    for g, (lx, sx, bx0, bx1, tx0, tx1) in enumerate(((128, 700, 660, 700, 700, 800), (1280, 1220, 1220, 1260, 1120, 1220))):
        st = g + 1
        put(s, R(f'nm-tr{g}', tx0, 552, tx1 - tx0, 2, LN, step=st, dur=0.4))
        put(s, R(f'nm-sp{g}', sx, 342, 2, 452, LN, step=st, dur=0.6, delay=0.2, anim='fade'))
        el(s, f'nmlab{g}').update(x=lx, y=246, w=520, fs=26, delay=0.1)
        for k in range(4):
            y0 = 300 + 150 * k
            put(s, R(f'nm-br{g}{k}', bx0, y0 + 42, bx1 - bx0, 2, LN, step=st, dur=0.3, delay=0.4 + 0.1 * k))
            n = el(s, f'nm{g}n{k}'); n.update(x=lx, y=y0, w=310, h=88, fs=72, delay=0.45 + 0.1 * k, lh=1.15)
            n['html'] = n['html'].replace('font-size:36px', 'font-size:30px')
            el(s, f'nm{g}l{k}').update(x=lx, y=y0 + 84, w=520, h=76, fs=26, delay=0.5 + 0.1 * k)
            el(s, f'nm{g}s{k}').update(x=lx + 316, y=y0 + 14, w=206, h=70, fs=24, delay=0.55 + 0.1 * k, valign='bottom')
    el(s, 'nm0l3')['html'] = '층마다 — 영화상영관 · 대규모점포<br>지하역사 · 지하상가'
    note(s, 30, '4칸 × 2줄을 숫자 지도로 바꿈 — 가운데 「공기호흡기」에서 왼쪽 비치 기준 네 개 · 오른쪽 장비 숫자 네 개로 뻗음. 숫자 · 문구 · 근거 · 클릭 3번 그대로.')

def p28(s):
    # 다섯 줄 문답 → 받침 다섯 개: 문제는 받침 위에, 정답 O · X 가 받침으로 떨어짐
    put(s, H('s28-gr', 128, 664, 1664, None, 0.2, 0.3))
    for k in range(5):
        b = 19 + 5 * k; x = 128 + 336 * k; qs, an = 2 * k + 1, 2 * k + 2
        drop(s, f's07{b}-l', f's07{b + 1}')
        put(s, B(f's28-p{k}', x, 600, 316, 64, '#22344F', 14, html=str(k + 1), fs=28, color=GREY, weight=700, font='mono', step=qs, dur=0.6))
        el(s, f's07{b + 2}').update(x=x, y=290, w=306, h=170, fs=30, lh=1.4, step=qs, delay=0.15)
        el(s, f's07{b + 3}').update(x=x, y=466, w=302, h=128, fs=110, lh=1.1, align='center', anim='drop', step=an, weight=800)
        ex = el(s, f's07{b + 4}'); ex['html'] = ex['html'].replace(' — ', '<br>— ') if '<br>— ' not in ex['html'] else ex['html']
        el(s, f's07{b + 4}').update(x=x, y=690, w=306, h=200, fs=24, lh=1.5, step=an, delay=0.25, valign='top')
    note(s, 28, '다섯 줄 문답을 받침 다섯 개로 바꿈 — 문제가 받침 위에 뜨고(홀수 클릭) 정답 O · X 가 받침으로 떨어짐(짝수 클릭), 풀이는 받침 아래. 문구 · 근거 · 클릭 10번 그대로.')

def p29(s):
    # 사진을 크게 키우고 판정 네 개를 사진 속 그 자리에 꽂음
    drop(s, 'q2chip0-l', 'q2chip1-l', 'q2chip2-l', 'q2chip3-l')
    PX, PY, PW, PH = 792, 262, 1000, 563
    el(s, 'q2img').update(x=PX, y=PY, w=PW, h=PH)
    el(s, 's0748-l').update(w=620, y=262); el(s, 's0749').update(x=128, y=282, w=620, h=100, fs=28)
    for l, n, h, d, y in (('s0750-l', 's0751', 's0752', 's0753', 408), ('s0754-l', 's0755', 's0756', 's0757', 648)):
        el(s, l).update(w=620, y=y); el(s, n).update(x=128, y=y + 26, w=56, h=44, fs=30)
        el(s, h).update(x=190, y=y + 22, w=560, h=90, fs=30, lh=1.4); el(s, d).update(x=190, y=y + 112, w=560, h=120, fs=26, lh=1.5)
    PIN = [(0.60, 0.80, 1424, 690), (0.93, 0.26, 1548, 446), (0.56, 0.36, 1098, 440), (0.74, 0.42, 1440, 536)]
    for k, (fx, fy, tx, ty) in enumerate(PIN):
        t = el(s, f'q2chip{k}'); c = t['color']; cx, cy = PX + PW * fx, PY + PH * fy
        put(s, dict(id=f'q2ring{k}', type='shape', shape='ellipse', x=round(cx - 19), y=round(cy - 19), w=38, h=38, fill='rgba(8,14,26,0.55)', stroke=c, sw=4, html='', fs=24, color=WHITE, anim='pop', step=3, delay=0.2 * k))
        put(s, R(f'q2tag{k}', tx, ty, 236, 52, 'rgba(8,14,26,0.88)', anim='fade', step=3, delay=0.1 + 0.2 * k))
        t.update(x=tx, y=ty + 6, w=236, h=42, fs=26, align='center', weight=700, delay=0.15 + 0.2 * k)
        s['els'] = [e for e in s['els'] if e['id'] != t['id']] + [t]
    note(s, 29, '사진을 크게 키우고 판정 네 개(반출 · 표지 · 손상 · 개수)를 사진 속 그 자리에 고리와 꼬리표로 꽂음. 문구 · 클릭 3번 그대로.')

FIX = {'tr': tr, '4': p4, '5': p5, '7': p7, '8': p8, '12': p12, '15': p15, '17': p17, '25': p25, '28': p28, '29': p29, '30': p30}
for a in sys.argv[1:]: FIX[a](d['slides'][int(a) - 1] if a.isdigit() else None)
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
print('ok', sys.argv[1:])
