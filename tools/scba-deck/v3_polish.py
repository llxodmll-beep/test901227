# 공기호흡기 교안 V3(최종본) — 장별 다듬기: AI 느낌을 덜고 고급 자료처럼 (2026-12-22~, 사용자 지시 「1장부터」)
# 사용: python3 tools/scba-deck/v3_polish.py 1   (장 번호 여러 개 가능). 해당 장 함수만 고친다.
import json, sys
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분) V3.json'
AMBER = '#E8A45C'; MUTED = '#9AA7BA'; SOFT = '#C9D3E3'

def el(s, i): return next(e for e in s['els'] if e['id'] == i)

def p1(s):
    """표지: 꼬리표 한 줄 · 제목 두 줄(밑줄 강조) · 한 줄 설명 · 한 줄 정보 · 기관과 강사."""
    s['els'] = [e for e in s['els'] if e['id'] not in ('s0003', 's0006', 's0008', 's0009')]
    k = el(s, 's0001'); k.update(y=214, h=36, html='소방안전관리자반 · 인명구조기구 실습', color=MUTED, weight=600, ls=0.14, fs=24, anim='rise', delay=0)
    t = el(s, 's0004'); t.update(y=278, h=280, fs=104, lh=1.14, ls=-0.04, weight=800, color='#FFFFFF', anim='mask', delay=0.2,
                                 html='공기호흡기,<br><u>내 손으로</u> 써 봅니다', emph='under')
    d = el(s, 's0005'); d.update(y=594, h=56, fs=34, lh=1.45, color=SOFT, weight=500, html='직접 착용하고, 짝과 함께 안전을 확인합니다', anim='rise', delay=0.9)
    m = el(s, 's0007'); m.update(y=674, h=44, w=820, fs=26, color=MUTED, weight=500, ls=0.02, html='교육생 약 80명　·　120분　·　2인 1조 착용 실습', anim='rise', delay=1.05)
    ln = el(s, 's0010'); ln.update(y=866, delay=1.2)
    el(s, 's0011').update(delay=1.25); el(s, 's0012').update(delay=1.3)
    s['notes'] = s['notes'].replace("1급 · 2급반은 표지 맨 위 「소방안전관리자반」 글을 「소방안전관리자 1급반」처럼 고쳐 씀",
                                    "1급 · 2급반은 표지 맨 위 꼬리표의 「소방안전관리자반」을 「소방안전관리자 1급반」처럼 고쳐 씀") + \
        '\n[V3 다듬기 1장] 꼬리표 두 줄 → 한 줄, 시간 내역 · 「대상/시간」 견출 틀 빼고 한 줄 정보로, 제목 빈 줄 없앰, 강조는 「내 손으로」 아래 호박색 밑줄이 그어짐(2026-12-22)'

def p2(s):
    """교수요원: 영어 꼬리표 · 작은 글씨(12~21) · 금/주황 두 강조색 · 연혁 점선 · 자격 16개 나열 → 한국어 · 24 이상 · 강조 한 곳 · 핵심만."""
    old = {e['id']: e for e in s['els']}
    s['finish'] = 'plain'; s['tr'] = 'fade'
    s['bg'] = {'off': True, 'fill': '#080D14'}
    def T(i, x, y, w, h, html, fs, color='#FFFFFF', weight=500, **k):
        e = dict(id=i, type='text', x=x, y=y, w=w, h=h, html=html, fs=fs, color=color, weight=weight, align='left', lh=k.pop('lh', 1.4), anim=k.pop('anim', 'rise'))
        e.update(k); return e
    def R(i, x, y, w, h, fill, **k):
        e = dict(id=i, type='shape', x=x, y=y, w=w, h=h, shape='rect', fill=fill, html='', fs=24, color='#FFFFFF', radius=0, anim=k.pop('anim', 'fade'))
        e.update(k); return e
    X = 760
    STAT = lambda n, t: f'<span style="font-size:56px;font-weight:800;color:#FFFFFF;letter-spacing:-0.03em">{n}</span>&nbsp;&nbsp;{t}'
    CAR = [('2015.06', '구급대원 임용'), ('2018.12', '119특수구조단<br>항공 · 구조 · 구급'), ('2020.07', '소방학교<br>구급훈련교관'),
           ('2022.07', '소방본부<br>구급정책'), ('2023.07', '장기119안전센터<br>현장 구급'), ('2024.07', '계양 현장대응단<br>지휘 · 훈련'),
           ('2025 —', '지휘역량강화센터<br>소방청 드론리더팀')]
    TL = []
    for k, (yr, role) in enumerate(CAR):
        cx = X + 8 + k * 156; up = k % 2 == 0; last = k == len(CAR) - 1
        dl = 0.25 + k * 0.38   # 호박색 선이 지나가는 때에 맞춰 점이 켜짐
        TL.append(R(f's2-career-dot-{k}', cx - 7, 761, 14, 14, AMBER if last else '#C9D3E3', step=2, delay=dl, radius=7, shape='round'))
        TL.append(R(f's2-career-tick-{k}', cx - 0.5, 700 if up else 775, 1, 61 if up else 22, 'rgba(255,255,255,0.22)', step=2, delay=dl))
        if up:
            TL.append(T(f's2-career-date-{k}', cx - 2, 604, 300, 34, yr, 24, AMBER if last else '#FFFFFF', 700, step=2, delay=dl + 0.05))
            TL.append(T(f's2-career-role-{k}', cx - 2, 636, 300, 66, role, 24, '#FFFFFF' if last else '#C9D3E3', 700 if last else 500, lh=1.35, step=2, delay=dl + 0.08))
        else:
            TL.append(T(f's2-career-date-{k}', cx - 2, 798, 300, 34, yr, 24, '#FFFFFF', 700, step=2, delay=dl + 0.05))
            TL.append(T(f's2-career-role-{k}', cx - 2, 830, 300, 66, role, 24, '#C9D3E3', 500, lh=1.35, step=2, delay=dl + 0.08))
    els = [dict(old['s2-bg'], fill='#0A0F17'), old['s2-right-panel'],
           dict(old['s2-portrait'], src='media/scba-instructor-portrait-b.jpg'),   # 파란 배경 → 남색, 오른쪽 · 아래가 어둠에 녹음(업그레이드 1)
           # 왼쪽 아래: 이름
           T('s2-rank', 72, 676, 400, 42, '소방위', 30, '#C9D3E3', 600),
           T('s2-name', 66, 712, 560, 130, '김태의', 112, '#FFFFFF', 800, lh=1.1, ls=-0.04, anim='mask', delay=0.1),
           T('s2-org', 72, 852, 540, 90, '인천소방학교<br>지휘역량강화센터 교수요원', 28, '#E8EDF5', 600, delay=0.25),
           # 오른쪽 위: 한 줄 소개
           T('s2-kicker', X, 72, 600, 36, '강사 소개', 24, MUTED, 600, ls=0.14),
           T('s2-title-1', X, 108, 1100, 84, '현장을 정책으로, 정책을 <u>교육으로.</u>', 62, '#FFFFFF', 800, lh=1.2, ls=-0.035, anim='mask', delay=0.15, emph='under'),
           # 핵심 숫자 줄(업그레이드 2) — 부제 대신
           T('s2-stat-0', X, 206, 300, 70, STAT('11년', '현장 경력'), 24, MUTED, 600, lh=1.1, delay=0.5),
           R('s2-stat-sep-0', X + 290, 222, 1, 44, 'rgba(255,255,255,0.18)', delay=0.55),
           T('s2-stat-1', X + 320, 206, 320, 70, STAT('16개', '전문자격'), 24, MUTED, 600, lh=1.1, delay=0.6),
           R('s2-stat-sep-1', X + 610, 222, 1, 44, 'rgba(255,255,255,0.18)', delay=0.65),
           T('s2-stat-2', X + 640, 206, 460, 70, STAT('2026', '인천119대상'), 24, MUTED, 600, lh=1.1, delay=0.7),
           # 클릭 1: 수상 · 성과
           dict(old['s2-award-photo'], x=X, y=314, w=246, h=246, step=1, delay=0, anim='fade', radius=0),
           T('s2-award-date', X + 282, 312, 760, 36, '2026. 11. 9.　소방의 날 기념식', 24, MUTED, 600, step=1, delay=0.08),
           T('s2-award-title', X + 282, 344, 760, 80, '인천119대상', 64, '#FFFFFF', 800, lh=1.15, ls=-0.035, step=1, delay=0.15),
           T('s2-award-city', X + 282, 420, 760, 44, '소방위 특별승진 · 인천광역시장 표창', 30, '#E8EDF5', 600, step=1, delay=0.25),
           R('s2-award-rule', X + 282, 474, 818, 1, 'rgba(255,255,255,0.16)', step=1, delay=0.3),
           T('s2-ai-title', X + 282, 486, 760, 40, '119 AI 챌린지 공동 대상', 28, '#FFFFFF', 700, step=1, delay=0.4),
           T('s2-ai-sub', X + 282, 522, 760, 36, 'AI 지휘역량강화 플랫폼 「S·A·CH·IL」 · 전국 최초 드론 지휘 4단계 체계', 24, MUTED, 500, step=1, delay=0.5),
           # 클릭 2: 경력 — 가로 타임라인(선 위아래로 번갈아, 사용자 지시 「기존 타임라인 같이」)
           R('s2-career-line', X, 767, 1100, 2, 'rgba(255,255,255,0.22)', step=2, delay=0, anim='fade'),
           R('s2-career-prog', X, 767, 952, 2, AMBER, step=2, delay=0.25, dur=2.4, anim='wipe'),   # 2015 → 지금까지 차오르는 선(업그레이드 3)
           T('s2-career-now', X + 944 - 2, 790, 200, 34, '지금', 24, AMBER, 700, step=2, delay=2.75),
           ] + TL + [
           # 클릭 3: 자격 — 오늘 실습과 이어지는 것부터
           R('s2-lic-rule', X, 918, 1100, 1, 'rgba(255,255,255,0.16)', step=3, delay=0),
           T('s2-lic-label', X, 930, 400, 36, '전문자격 16개', 24, MUTED, 600, ls=0.14, step=3, delay=0.05),
           T('s2-lic-b0', X, 966, 360, 76, '<b>인명구조사 2급</b><br><b>화재대응능력 2급</b>', 24, '#E8EDF5', 500, lh=1.5, step=3, delay=0.12),
           T('s2-lic-b1', X + 380, 966, 360, 76, '응급구조사 1급<br>수상구조사 · 잠수기능사', 24, '#E8EDF5', 500, lh=1.5, step=3, delay=0.18),
           T('s2-lic-b2', X + 760, 966, 360, 76, '드론 실기평가조종자<br>화재감식평가기사 외', 24, '#E8EDF5', 500, lh=1.5, step=3, delay=0.24),
           ]
    s['els'] = els
    if '[V3 다듬기 2장]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 2장] 영어 꼬리표(SPEAKER · CAREER PATH 등) → 한국어, 글자 24 이상, 금/주황 두 강조색 → 「교육으로.」 밑줄 하나, 연혁 점선 7칸 → 연도 · 경력 두 줄 목록, 자격은 오늘 실습과 이어지는 것(인명구조사 2급 · 화재대응능력 2급)부터 6줄, 오른쪽 위 교표 · 영문 기관명 뺌(2026-12-22). 클릭 순서(수상 → 경력 → 자격)는 그대로.'
    if '[V3 다듬기 2장 · 타임라인 복원]' not in s['notes']:
        pass
    if '[V3 다듬기 2장 · 업그레이드]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 2장 · 업그레이드] ① 강사 사진 파란 배경을 남색으로 낮추고 오른쪽 · 아래를 어둠에 녹임(media/scba-instructor-portrait-b.jpg, 원본 사진 손질 — 얼굴은 그대로) ② 부제 대신 숫자 줄: 11년 현장 경력 · 16개 전문자격 · 2026 인천119대상 ③ 클릭 2에서 호박색 선이 2015 → 지금까지 차오르고 「지금」 표시(2026-12-22)'
    if '[V3 다듬기 2장 · 타임라인 복원]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 2장 · 타임라인 복원] 경력은 사용자 요청으로 가로 타임라인으로 되돌림(글자 24 · 선 위아래 번갈아 · 현재 직위만 호박색 점과 연도, 2026-12-22)'

def p2fx(s):
    """2장 움직임(2026-12-22 사용자 「고급 모션으로 흥미롭게 · 임팩트 있게, 어울리게」): 빛 · 번쩍임 없이 움직임의 질로."""
    E = {e['id']: e for e in s['els']}
    E['s2-portrait'].update(kb='zoom-in', kbAmt=0.22, kbSpeed=0.5, anim='fade', dur=1.4)          # 사진이 아주 천천히 다가옴
    E['s2-name'].update(anim='chars', delay=0.25, stg=110)                                           # 이름이 한 글자씩 올라섬
    E['s2-rank'].update(anim='rise', delay=0.1); E['s2-org'].update(anim='rise', delay=0.75)
    for i, n in ((0, '11'), (1, '16'), (2, '2026')):                                                 # 숫자 줄: 기계식 계수기처럼 굴러 멈춤
        e = E[f's2-stat-{i}']; e['count'] = 'odo'; e['delay'] = 0.55 + i * 0.18
        e['html'] = e['html'].replace(f'>{n}', f'><span data-count="{n}">{n}</span>', 1)
    E['s2-award-photo'].update(anim='wipe', dur=1.0, delay=0)                                       # 수상 사진이 왼쪽부터 열림
    E['s2-award-title'].update(anim='chars', delay=0.2)                                             # 「인천119대상」 한 글자씩
    E['s2-career-dot-6'].update(emph='pulse')                                                       # 「지금」 점이 두 번 두근
    if '[V3 다듬기 2장 · 움직임]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 2장 · 움직임] 사진 천천히 다가옴 · 이름과 「인천119대상」 한 글자씩 · 숫자 11 · 16 · 2026 계수기처럼 굴러 멈춤 · 수상 사진 왼쪽부터 열림 · 「지금」 점 두근(2026-12-22)'

def p2color(s):
    """2장 글씨색 두 단계(2026-12-22 사용자 결정): 흰색(이름 · 제목 · 숫자 · 수상명 · 연도) + 회색 한 가지(나머지), 호박색은 밑줄 · 차오르는 선 · 「지금」 점만."""
    WHITE = {'s2-name', 's2-title-1', 's2-award-title', 's2-ai-title', 's2-career-now'} | {f's2-career-date-{k}' for k in range(7)}
    GRAY = '#AEB8C6'
    for e in s['els']:
        if e['type'] != 'text': continue
        e['color'] = '#FFFFFF' if e['id'] in WHITE else GRAY
    E = {e['id']: e for e in s['els']}                                  # 밑줄 강조를 제목 → 「인천119대상」으로 옮김(사용자 지시)
    E['s2-title-1']['html'] = E['s2-title-1']['html'].replace('<u>', '').replace('</u>', ''); E['s2-title-1'].pop('emph', None)
    E['s2-award-title']['html'] = '<u>인천119대상</u>'; E['s2-award-title']['emph'] = 'under'
    if '[V3 다듬기 2장 · 밑줄]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 2장 · 밑줄] 호박색 밑줄을 제목 「교육으로.」에서 「인천119대상」으로 옮김(클릭 1에서 글자가 올라선 뒤 그어짐, 2026-12-22)'
    if '[V3 다듬기 2장 · 글씨색]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 2장 · 글씨색] 흰색 + 회색(#AEB8C6) 두 단계, 호박색은 「교육으로.」 밑줄 · 타임라인 차오르는 선 · 「지금」 점만(2026-12-22)'

def p2tidy(s):
    """2장 다듬기(2026-12-22 사용자 선택): 숫자 줄 겹침 정리 · AI 챌린지 줄 두 칸 · 아래 여백."""
    E = {e['id']: e for e in s['els']}; X = 760
    # ① 숫자 줄 셋째: 「2026 인천119대상」(아래 수상과 겹침) → 「6회 표창」(사용자 확인 2026-12-22 — 「김태의 프로필」 교안의 '표창 5회'보다 최신)
    E['s2-stat-2']['html'] = '<span style="font-size:56px;font-weight:800;color:#FFFFFF;letter-spacing:-0.03em"><span data-count="6">6</span>회</span>&nbsp;&nbsp;표창'
    # ② AI 챌린지 · 드론 체계를 두 칸으로
    a, b = E['s2-ai-title'], E['s2-ai-sub']
    a.update(x=X + 282, w=400, fs=26, html='119 AI 챌린지 공동 대상')
    b.update(x=X + 282, w=400, html='AI 지휘역량강화 플랫폼 「S·A·CH·IL」')
    i = s['els'].index(b)
    s['els'][i + 1:i + 1] = [
        dict(a, id='s2-drone-title', x=X + 712, w=400, html='전국 최초 드론 지휘 4단계 체계', delay=a.get('delay', 0) + 0.12),
        dict(b, id='s2-drone-sub', x=X + 712, w=400, html='지휘역량강화센터 교육체계', delay=b.get('delay', 0) + 0.12),
        dict(type='shape', id='s2-ai-sep', x=X + 690, y=a['y'] + 6, w=1, h=66, shape='rect', fill='rgba(255,255,255,0.16)', html='', fs=24, color='#FFFFFF', radius=0, anim='fade', step=1, delay=0.45),
    ]
    # ③ 아래 여백: 타임라인 14 올림, 자격은 한 줄 묶음(꼬리표 왼쪽 + 세 칸)
    for e in s['els']:
        if e['id'].startswith('s2-career'): e['y'] = round(e['y'] - 14, 1)
    E['s2-lic-rule']['y'] = 898
    E['s2-lic-label'].update(y=926, w=200, h=76, html='전문자격<br>16개', lh=1.5)
    for k, x in enumerate((X + 210, X + 520, X + 830)): E[f's2-lic-b{k}'].update(x=x, y=926, w=300)
    if '[V3 다듬기 2장 · 정리]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 2장 · 정리] 숫자 줄 셋째 「2026 인천119대상」 → 「5회 표창」(근거: 「김태의 프로필」 교안 — 표창 5회 · 하트세이버 1회 · 브레인세이버 1회) · AI 챌린지와 드론 4단계 체계를 두 칸으로 · 타임라인 올리고 자격을 한 줄로 묶어 아래 여백 확보(2026-12-22)'
    s['notes'] = s['notes'].replace('11년 현장 경력 · 16개 전문자격 · 2026 인천119대상', '11년 현장 경력 · 16개 전문자격 · 6회 표창').replace('16개 전문자격 · 5회 표창', '16개 전문자격 · 6회 표창')
    s['notes'] = s['notes'].replace("「5회 표창」(근거: 「김태의 프로필」 교안 — 표창 5회 · 하트세이버 1회 · 브레인세이버 1회)", "「6회 표창」(본인 확인 2026-12-22 — 「김태의 프로필」 교안의 '표창 5회'는 그 전 기준)")
    s['notes'] = s['notes'].replace('인천119대상·특별승진·표창 5회·', '인천119대상·특별승진·표창 6회(본인 확인 2026-12-22)·')

def p3(s):
    """3장 첫 질문(2026-12-22): 줄 사이 빈 줄 · 둘째 줄 통째 주황 · 꼬리표와 본문 반복 → 흰 제목 + 「어디에」 밑줄, 손 들기 두 단계를 클릭마다."""
    s['bg'].update(motion='zoom-in', speed=0.35, amt=0.35)          # 면체 사진이 아주 천천히 다가옴
    W, G = '#FFFFFF', '#AEB8C6'
    s['els'] = [
        dict(id='s3-k', type='text', x=128, y=236, w=700, h=40, html='첫 질문', fs=24, color=G, weight=600, align='left', lh=1.4, ls=0.18, anim='rise', delay=0.15),
        dict(id='s3-t', type='text', x=128, y=290, w=940, h=250, html='일하는 건물의 공기호흡기,<br><u>어디에</u> 있는지 아십니까?', fs=84, color=W, weight=800, align='left', lh=1.22, ls=-0.035, anim='mask', delay=0.3, emph='under'),
        dict(id='s3-r1', type='shape', x=128, y=640, w=760, h=1, shape='rect', fill='rgba(255,255,255,0.18)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.9, step=1),
        dict(id='s3-n1', type='text', x=128, y=664, w=90, h=50, html='01', fs=30, color=G, weight=800, align='left', lh=1.4, font='mono', anim='rise', step=1, delay=0.15),
        dict(id='s3-a1', type='text', x=220, y=660, w=520, h=50, html='보관함 위치를 안다', fs=34, color=W, weight=700, align='left', lh=1.4, anim='chars', step=1, delay=0.2),
        dict(id='s3-h1', type='text', x=640, y=666, w=248, h=44, html='손 들기', fs=26, color=G, weight=500, align='right', lh=1.4, anim='rise', step=1, delay=0.7),
        dict(id='s3-r2', type='shape', x=128, y=740, w=760, h=1, shape='rect', fill='rgba(255,255,255,0.18)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.9, step=2),
        dict(id='s3-n2', type='text', x=128, y=764, w=90, h=50, html='02', fs=30, color=G, weight=800, align='left', lh=1.4, font='mono', anim='rise', step=2, delay=0.15),
        dict(id='s3-a2', type='text', x=220, y=760, w=520, h=50, html='직접 써 본 적이 있다', fs=34, color=W, weight=700, align='left', lh=1.4, anim='chars', step=2, delay=0.2),
        dict(id='s3-h2', type='text', x=640, y=766, w=248, h=44, html='손 그대로', fs=26, color=G, weight=500, align='right', lh=1.4, anim='rise', step=2, delay=0.7),
        dict(id='s3-r3', type='shape', x=128, y=840, w=760, h=1, shape='rect', fill='rgba(255,255,255,0.18)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.9, step=2, delay=0.3),
    ]
    s['notes'] = s['notes'].replace('[시간] 소개 포함 1분 · 클릭 1번', '[시간] 소개 포함 1분 · 클릭 2번')
    if '[V3 다듬기 3장]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 3장] 제목 흰색 + 「어디에」 호박색 밑줄(그어짐) · 빈 줄 없앰 · 꼬리표 「첫 질문」만 · 클릭 1 「01 보관함 위치를 안다 — 손 들기」, 클릭 2 「02 직접 써 본 적이 있다 — 손 그대로」(글자 한 자씩 · 가는 선 그어짐) · 배경 면체 천천히 다가옴(2026-12-22)'

def p4(s):
    """4장 진행 순서(2026-12-22): 꼬리표 = 제목 반복 · 굵은 주황 막대 · 빈 카드 → 메시지 제목 + 가는 시간 막대 + 줄 목록, 숫자 굴림."""
    W, G, A = '#FFFFFF', '#AEB8C6', '#E8A45C'
    s['bg'].update(motion='zoom-in', speed=0.35, amt=0.3)
    els = [
        dict(id='s4-k', type='text', x=128, y=62, w=900, h=36, html='진행 순서 · 120분', fs=24, color=G, weight=600, align='left', lh=1.4, ls=0.18, anim='rise'),
        dict(id='s4-t', type='text', x=128, y=104, w=1500, h=90, html='120분 가운데 88분은 직접 써 봅니다', fs=62, color=W, weight=800, align='left', lh=1.25, ls=-0.03, anim='mask', delay=0.15),
    ]
    ROWS = [('20', '이론', '왜 · 어디에 · 어떻게 · 주의 · 시범', 128, 273),          # 2026-12-22 사용자 결정: 이론 24 → 20, 실습 84 → 88
            ('4', '실습 안내', '레인 · 순번 · 레인 카드 · 안전', 409, 55),
            ('88', '실습 14차례', '이어달리기 · 6레인 · 차례당 6분 · 여유 4분', 472, 1203),
            ('8', '정리', '활동지 풀이 · 질의 · 장비 정리', 1683, 109)]
    for k, (n, name, desc, bx, bw) in enumerate(ROWS):
        st = k + 1; y = 300 + k * 112; hot = n == '88'
        els.append(dict(id=f's4-bg{k}', type='shape', x=bx, y=232, w=bw, h=10, shape='rect', fill='rgba(255,255,255,0.14)', html='', fs=24, color=W, radius=0, anim='fade', dur=0.5))
        els.append(dict(id=f's4-b{k}', type='shape', x=bx, y=232, w=bw, h=10, shape='rect', fill=A if hot else '#8A96A8', html='', fs=24, color=W, radius=0, anim='wipe', dur=1.2 if hot else 0.6, step=st))
        els.append(dict(id=f's4-r{k}', type='shape', x=128, y=y, w=1664, h=1, shape='rect', fill='rgba(255,255,255,0.16)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.8, step=st))
        els.append(dict(id=f's4-n{k}', type='text', x=128, y=y + 18, w=240, h=76, html=f'<span data-count="{n}">{n}</span>분', count='odo', fs=52, color=A if hot else W, weight=800, align='left', lh=1.3, ls=-0.03, anim='rise', step=st, delay=0.1))
        els.append(dict(id=f's4-m{k}', type='text', x=420, y=y + 26, w=440, h=60, html=name, fs=38, color=W, weight=700, align='left', lh=1.4, ls=-0.02, anim='rise', step=st, delay=0.2))
        els.append(dict(id=f's4-d{k}', type='text', x=900, y=y + 34, w=760, h=48, html=desc, fs=28, color=G, weight=400, align='left', lh=1.5, anim='rise', step=st, delay=0.3))
    els += [
        dict(id='s4-r4', type='shape', x=128, y=748, w=1664, h=1, shape='rect', fill='rgba(255,255,255,0.16)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.8, step=4, delay=0.3),
        dict(id='s4-gk', type='text', x=128, y=808, w=240, h=40, html='오늘 목표', fs=24, color=G, weight=600, align='left', lh=1.4, ls=0.18, anim='rise', step=4, delay=0.7),
        dict(id='s4-g', type='text', x=420, y=796, w=1100, h=60, html='착용 · 상호 확인 · 중지 판단', fs=40, color=W, weight=800, align='left', lh=1.4, ls=-0.02, anim='rise', step=4, delay=0.8),
        dict(id='s4-g2', type='text', x=420, y=862, w=1100, h=44, html='명찰의 레인 번호(1~6)와 순번을 확인해 두십시오.', fs=28, color=G, weight=400, align='left', lh=1.5, anim='rise', step=4, delay=0.95),
    ]
    s['els'] = els
    s['notes'] = s['notes'].replace('"이론은 24분만 하겠습니다. (클릭) 안내 4분 뒤에 (클릭) 84분 동안', '"이론은 20분만 하겠습니다. (클릭) 안내 4분 뒤에 (클릭) 88분 동안').replace('120분 가운데 84분은 직접 써 봅니다', '120분 가운데 88분은 직접 써 봅니다')
    if '[V3 다듬기 4장]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 4장] 꼬리표와 같던 제목 → 「120분 가운데 84분은 직접 써 봅니다」 · 굵은 막대와 빈 카드 → 가는 시간 막대(클릭마다 그 구간이 그어짐, 실습만 호박색) + 줄 목록 · 시간 숫자 계수기처럼 굴러 멈춤 · 오늘 목표는 카드 없이 마지막 클릭에(2026-12-22)'

def p5(s):
    """5장 왜 배우나(2026-12-22): 똑같은 카드 세 개 · 짧은 대시 · 아래 「핵심」 카드 · 1분에 클릭 4번 → 근거 세 줄 목록 + 결론 한 줄(「직원 교육」 밑줄), 클릭 3번."""
    W, G = '#FFFFFF', '#AEB8C6'
    s['bg'].update(dim=0.9, motion='zoom-in', speed=0.35, amt=0.3)
    els = [
        dict(id='s5-k', type='text', x=128, y=62, w=900, h=36, html='도입 · 왜 배우나', fs=24, color=G, weight=600, align='left', lh=1.4, ls=0.18, anim='rise'),
        dict(id='s5-t', type='text', x=128, y=104, w=1500, h=90, html='장비를 관리할 사람이 쓸 줄도 알아야 합니다', fs=62, color=W, weight=800, align='left', lh=1.25, ls=-0.03, anim='mask', delay=0.15),
    ]
    ROWS = [('01', '소방안전관리자의 업무', '소방시설 관리 · 소방훈련과 교육 · 화재 시 초기대응', '화재예방법 제24조 제5항'),
            ('02', '근무자 소방훈련 · 교육', '근무자에게 소화 · 통보 · 피난 훈련과 교육', '화재예방법 제37조 제1항'),
            ('03', '연 1회 이상 실시', '결과 기록부 2년 보관', '같은 법 시행규칙 제36조')]
    for k, (n, t, d, law) in enumerate(ROWS):
        st = k + 1; y = 272 + k * 140
        els += [
            dict(id=f's5-r{k}', type='shape', x=128, y=y, w=1664, h=1, shape='rect', fill='rgba(255,255,255,0.16)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.8, step=st),
            dict(id=f's5-n{k}', type='text', x=128, y=y + 30, w=80, h=50, html=n, fs=30, color=G, weight=800, align='left', lh=1.4, font='mono', anim='rise', step=st, delay=0.1),
            dict(id=f's5-h{k}', type='text', x=220, y=y + 24, w=1000, h=60, html=t, fs=42, color=W, weight=800, align='left', lh=1.35, ls=-0.02, anim='rise', step=st, delay=0.15),
            dict(id=f's5-d{k}', type='text', x=220, y=y + 84, w=1000, h=44, html=d, fs=28, color=G, weight=400, align='left', lh=1.5, anim='rise', step=st, delay=0.25),
            dict(id=f's5-l{k}', type='text', x=1292, y=y + 34, w=500, h=40, html=law, fs=24, color=G, weight=500, align='right', lh=1.4, anim='rise', step=st, delay=0.3),
        ]
    els += [
        dict(id='s5-r3', type='shape', x=128, y=692, w=1664, h=1, shape='rect', fill='rgba(255,255,255,0.16)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.8, step=3, delay=0.3),
        dict(id='s5-ck', type='text', x=128, y=768, w=90, h=40, html='그래서', fs=24, color=G, weight=600, align='left', lh=1.4, anim='rise', step=3, delay=0.9),
        dict(id='s5-c', type='text', x=220, y=752, w=1500, h=70, html='선임되면 오늘 배운 순서를 <u>직원 교육</u>에 그대로 씁니다', fs=48, color=W, weight=800, align='left', lh=1.35, ls=-0.03, anim='mask', step=3, delay=1.0, emph='under'),
    ]
    s['els'] = els
    s['notes'] = s['notes'].replace('[시간] 1분 · 클릭 4번', '[시간] 1분 · 클릭 3번')
    if '[V3 다듬기 5장]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 5장] 똑같은 카드 세 개 · 짧은 대시 · 아래 「핵심」 카드 → 근거 세 줄 목록(조문은 오른쪽에 작게) + 셋째 클릭에 결론 「선임되면 오늘 배운 순서를 직원 교육에 그대로 씁니다」(「직원 교육」 호박색 밑줄) · 1분에 맞춰 클릭 4 → 3번 · 배경 사진 더 어둡게(2026-12-22)'

def pch(s, n, part, title, sub):
    """부 표지(6 · 10 · 14 · 19장, 2026-12-22): 은빛 금속 큰 숫자 · 느슨한 줄 간격 · 숫자와 제목 사이 끼인 꼬리표 → 「01 / 04 · 1부」 작은 색인 + 큰 제목 + 가는 선 + 부제."""
    W, G, A = '#FFFFFF', '#AEB8C6', '#E8A45C'
    s['els'] = [
        dict(id=f'c{n}-n', type='text', x=128, y=292, w=200, h=50, html=f'<span data-count="{n}">0{n}</span>', count='odo', fs=34, color=A, weight=800, align='left', lh=1.4, font='mono', anim='rise'),
        dict(id=f'c{n}-of', type='text', x=182, y=292, w=200, h=50, html='/ 04', fs=34, color=G, weight=500, align='left', lh=1.4, font='mono', anim='rise', delay=0.1),
        dict(id=f'c{n}-p', type='text', x=310, y=298, w=500, h=40, html=part, fs=26, color=G, weight=600, align='left', lh=1.4, ls=0.08, anim='rise', delay=0.15),
        dict(id=f'c{n}-t', type='text', x=128, y=360, w=900, h=240, html=title, fs=92, color=W, weight=800, align='left', lh=1.22, ls=-0.035, anim='mask', delay=0.3),
        dict(id=f'c{n}-r', type='shape', x=128, y=632, w=140, h=2, shape='rect', fill=A, html='', fs=24, color=W, radius=0, anim='wipe', dur=0.9, delay=0.8),
        dict(id=f'c{n}-s', type='text', x=128, y=660, w=860, h=50, html=sub, fs=30, color=G, weight=400, align='left', lh=1.5, anim='rise', delay=0.95),
    ]
    if '[V3 다듬기 부 표지]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 부 표지] 은빛 금속 큰 숫자 · 느슨한 줄 간격 · 숫자와 제목 사이 꼬리표 → 「0N / 04 · N부」 작은 색인(숫자 굴러 멈춤) + 큰 제목 + 가는 호박색 선(그어짐) + 부제 — 네 부 표지 같은 틀(2026-12-22)'

CH = {6: (1, '1부 · 비치 대상 건물', '어떤 건물이<br>비치 대상입니까?', '어떤 건물에, 몇 개를, 어디에 두는가'),
      10: (2, '2부 · 장비 알기', '공기호흡기는<br>무엇으로 되어 있나', '구성 · 성능 · 몇 분 쓸 수 있나'),
      14: (3, '3부 · 안전하게 쓰기', '이것만은<br>반드시 지킵니다', '사용 원칙 · 경보 · 점검과 관리'),
      19: (4, '4부 · 실습', '한 명은 착용하고<br>한 명은 확인합니다', '6레인 · 차례당 6분 · 이상 시 즉시 중지')}

def p7(s):
    """7장 비치 대상(2026-12-22): 똑같은 카드 세 개 · 짧은 대시 · 셋째 칸만 글이 넘침 · 아래 카드 → 대상 | 갖출 것 두 칸 표, 공기호흡기만 흰 글씨 굵게(모든 대상에 공통)."""
    W, G, A = '#FFFFFF', '#AEB8C6', '#E8A45C'
    AIR = '<span style="color:#FFFFFF;font-weight:800">공기호흡기</span>'
    s['bg'].update(dim=0.88, motion='zoom-in', speed=0.35, amt=0.3)
    line = lambda i, y, st, d=0: dict(id=i, type='shape', x=128, y=y, w=1664, h=1, shape='rect', fill='rgba(255,255,255,0.16)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.8, step=st, delay=d)
    els = [
        dict(id='s7-k', type='text', x=128, y=62, w=900, h=36, html='1부 · 비치 대상', fs=24, color=G, weight=600, align='left', lh=1.4, ls=0.18, anim='rise'),
        dict(id='s7-t', type='text', x=128, y=104, w=1500, h=90, html='공기호흡기를 둬야 하는 건물', fs=62, color=W, weight=800, align='left', lh=1.25, ls=-0.03, anim='mask', delay=0.15),
        dict(id='s7-ha', type='text', x=220, y=246, w=600, h=40, html='대상 건물', fs=24, color=G, weight=600, align='left', lh=1.4, ls=0.08, anim='rise', delay=0.3),
        dict(id='s7-hb', type='text', x=1180, y=246, w=600, h=40, html='갖출 것', fs=24, color=G, weight=600, align='left', lh=1.4, ls=0.08, anim='rise', delay=0.3),
    ]
    ROWS = [('01', '7층 이상 관광호텔', '지하층 포함 층수 · 관광호텔 용도로 쓰는 층', '방열복 또는 방화복<br>' + AIR + ' · 인공소생기', 150),
            ('02', '5층 이상 병원', '지하층 포함 층수 · 병원 용도로 쓰는 층', '방열복 또는 방화복<br>' + AIR, 150),
            ('03', '영화상영관 · 대규모점포 · 지하역사 · 지하상가<br>이산화탄소소화설비 설치 대상', '영화상영관은 수용인원 100명 이상 · 호스릴 방식은 제외', AIR + '만', 210)]
    y = 296
    for k, (n, t, sub, eq, h) in enumerate(ROWS):
        st = k + 1; two = '<br>' in t
        els += [
            line(f's7-r{k}', y, st),
            dict(id=f's7-n{k}', type='text', x=128, y=y + 32, w=80, h=50, html=n, fs=30, color=G, weight=800, align='left', lh=1.4, font='mono', anim='rise', step=st, delay=0.1),
            dict(id=f's7-h{k}', type='text', x=220, y=y + 26, w=920, h=110 if two else 60, html=t, fs=36 if two else 42, color=W, weight=800, align='left', lh=1.4, ls=-0.02, anim='rise', step=st, delay=0.15),
            dict(id=f's7-s{k}', type='text', x=220, y=y + (138 if two else 88), w=920, h=44, html=sub, fs=26, color=G, weight=400, align='left', lh=1.5, anim='rise', step=st, delay=0.25),
            dict(id=f's7-e{k}', type='text', x=1180, y=y + 30, w=612, h=100, html=eq, fs=32, color=G, weight=400, align='left', lh=1.55, anim='rise', step=st, delay=0.35),
        ]
        y += h
    els += [
        line('s7-r3', y, 3, 0.3),
        dict(id='s7-wk', type='text', x=128, y=y + 62, w=200, h=44, html='활동지 1번', fs=28, color=A, weight=800, align='left', lh=1.4, anim='rise', step=4),
        dict(id='s7-w', type='text', x=320, y=y + 54, w=1400, h=56, html='아는 건물 하나를 떠올려 해당되는지 판단해 보십시오', fs=38, color=W, weight=700, align='left', lh=1.4, ls=-0.02, anim='mask', step=4, delay=0.15),
    ]
    s['els'] = els
    if '[V3 다듬기 7장]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 7장] 똑같은 카드 세 개 · 짧은 대시 · 셋째 칸만 글이 넘침 · 아래 카드 → 「대상 건물 | 갖출 것」 두 칸 표, 세 대상에 공통인 「공기호흡기」만 흰 굵은 글씨 · 층수는 지하층 포함임을 표에 적음 · 「활동지 1번」만 호박색(2026-12-22) — 법령 내용은 바꾸지 않음'

def p8(s):
    """8장 수량과 위치(2026-12-22): 머리줄 카드 + 줄마다 카드 다섯 개 · 아래 「핵심」 카드 · 1분에 클릭 5번 → 가는 선 표 4줄 + 결론 한 줄(「출입구 바깥」 밑줄), 클릭 4번."""
    W, G = '#FFFFFF', '#AEB8C6'
    s['bg'].update(dim=0.88, motion='zoom-in', speed=0.35, amt=0.3)
    line = lambda i, y, st, d=0: dict(id=i, type='shape', x=128, y=y, w=1664, h=1, shape='rect', fill='rgba(255,255,255,0.16)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.8, step=st, delay=d)
    COL = [(128, 660, '대상'), (820, 300, '수량'), (1150, 500, '위치'), (1592, 200, '근거')]
    els = [
        dict(id='s8-k', type='text', x=128, y=62, w=900, h=36, html='1부 · 수량과 위치', fs=24, color=G, weight=600, align='left', lh=1.4, ls=0.18, anim='rise'),
        dict(id='s8-t', type='text', x=128, y=104, w=1500, h=90, html='몇 개를, 어디에 둡니까?', fs=62, color=W, weight=800, align='left', lh=1.25, ls=-0.03, anim='mask', delay=0.15),
    ]
    for j, (x, w, h) in enumerate(COL):
        els.append(dict(id=f's8-h{j}', type='text', x=x, y=246, w=w, h=40, html=h, fs=24, color=G, weight=600, align='right' if j == 3 else 'left', lh=1.4, ls=0.08, anim='rise', delay=0.3))
    ROWS = [('관광호텔', '각 2개 이상', '로비 · 프런트 등 잘 보이는 곳', '제1호', 116),
            ('병원', '각 2개 이상', '로비 · 접수 · 수납처 등 잘 보이는 곳', '제2호', 116),
            ('영화상영관 · 대규모점포<br>지하역사 · 지하상가', '층마다 2개 이상', '층마다<br>일부는 직원 상주 인근 사무실 가능', '제3호', 150),
            ('이산화탄소소화설비 설치 대상', '1개 이상', '설비 장소 출입구 바깥 가까운 곳', '제4호', 116)]
    y = 296
    for k, (t, q, loc, law, h) in enumerate(ROWS):
        st = k + 1; two = '<br>' in t
        els += [
            line(f's8-r{k}', y, st),
            dict(id=f's8-a{k}', type='text', x=128, y=y + 28, w=660, h=h - 40, html=t, fs=34, color=W, weight=800, align='left', lh=1.4, ls=-0.02, anim='rise', step=st, delay=0.1),
            dict(id=f's8-q{k}', type='text', x=820, y=y + 28, w=300, h=50, html=q, fs=34, color=W, weight=700, align='left', lh=1.4, anim='rise', step=st, delay=0.2),
            dict(id=f's8-l{k}', type='text', x=1150, y=y + 32, w=480, h=h - 40, html=loc, fs=28, color=G, weight=400, align='left', lh=1.45, anim='rise', step=st, delay=0.3),
            dict(id=f's8-c{k}', type='text', x=1592, y=y + 34, w=200, h=40, html=law, fs=24, color=G, weight=500, align='right', lh=1.4, anim='rise', step=st, delay=0.35),
        ]
        y += h
    els += [
        line('s8-r4', y, 4, 0.3),
        dict(id='s8-ck', type='text', x=128, y=y + 60, w=90, h=40, html='핵심', fs=24, color=G, weight=600, align='left', lh=1.4, anim='rise', step=4, delay=0.9),
        dict(id='s8-c', type='text', x=220, y=y + 44, w=1560, h=70, html='이산화탄소소화설비 장소는 들어가기 전에 쓰도록 <u>출입구 바깥</u>에 둡니다', fs=44, color=W, weight=800, align='left', lh=1.35, ls=-0.03, anim='mask', step=4, delay=1.0, emph='under'),
    ]
    s['els'] = els
    s['notes'] = s['notes'].replace('[시간] 1분 · 클릭 5번', '[시간] 1분 · 클릭 4번')
    if '[V3 다듬기 8장]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 8장] 머리줄 카드 + 줄마다 카드 · 아래 「핵심」 카드 → 가는 선으로 나눈 4줄 표(대상 · 수량 흰 글씨, 위치 · 근거 회색) + 넷째 클릭에 결론 한 줄(「출입구 바깥」 호박색 밑줄) · 1분에 맞춰 클릭 5 → 4번(2026-12-22) — 기준 내용은 바꾸지 않음'

def p9(s):
    """9장 표지와 반출(2026-12-22): 그림을 감싼 큰 카드 · 오른쪽 카드 세 개 · 형광 초록 「빛남」(둘째 강조색) · 아래 「핵심」 카드(노트는 클릭 3번인데 실제 4번) → 그림만 크게 · 가는 선 목록 3줄 · 결론 한 줄, 클릭 3번."""
    W, G = '#FFFFFF', '#AEB8C6'
    s['bg'].update(dim=0.9, motion='zoom-in', speed=0.35, amt=0.3)
    line = lambda i, x, y, w, st, d=0: dict(id=i, type='shape', x=x, y=y, w=w, h=1, shape='rect', fill='rgba(255,255,255,0.16)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.8, step=st, delay=d)
    els = [
        dict(id='s9-k', type='text', x=128, y=62, w=900, h=36, html='1부 · 표지와 반출', fs=24, color=G, weight=600, align='left', lh=1.4, ls=0.18, anim='rise'),
        dict(id='s9-t', type='text', x=128, y=104, w=1500, h=90, html='보이고, 바로 꺼낼 수 있어야 합니다', fs=62, color=W, weight=800, align='left', lh=1.25, ls=-0.03, anim='mask', delay=0.15),
        dict(id='sgimg', type='image', x=128, y=270, w=760, h=470, src='media/scba-sign-glow-b.jpg', fit='cover', radius=6, anim='zoom', delay=0.3),
        dict(id='s9-c1', type='text', x=128, y=756, w=380, h=40, html='평소 · 불 켜짐', fs=24, color=G, weight=500, align='center', lh=1.4, anim='rise', delay=0.5),
        dict(id='s9-c2', type='text', x=508, y=756, w=380, h=40, html='정전 · 연기 속 — <span style="color:#FFFFFF;font-weight:800">빛남</span>', fs=24, color=G, weight=500, align='center', lh=1.4, anim='rise', delay=0.6),
    ]
    ROWS = [('화재 시 쉽게 꺼낼 수 있는 곳', '잠긴 창고 · 물건에 가린 곳은 안 됩니다', '제4조 제2항'),
            ('가까운 곳에 「인명구조기구」 축광식표지', '어두운 연기 속에서도 보이도록', '제4조 제3항'),
            ('그 옆에 사용방법 표지', '처음 쓰는 사람도 따라 할 수 있게', '제4조 제3항')]
    for k, (t, sub, law) in enumerate(ROWS):
        st = k + 1; y = 270 + k * 157
        els += [
            line(f's9-r{k}', 960, y, 832, st),
            dict(id=f's9-h{k}', type='text', x=960, y=y + 26, w=832, h=56, html=t, fs=34, color=W, weight=800, align='left', lh=1.4, ls=-0.02, anim='rise', step=st, delay=0.1),
            dict(id=f's9-s{k}', type='text', x=960, y=y + 88, w=600, h=44, html=sub, fs=26, color=G, weight=400, align='left', lh=1.5, anim='rise', step=st, delay=0.2),
            dict(id=f's9-l{k}', type='text', x=1572, y=y + 90, w=220, h=40, html=law, fs=24, color=G, weight=500, align='right', lh=1.4, anim='rise', step=st, delay=0.3),
        ]
    els += [
        line('s9-r3', 960, 741, 832, 3, 0.3),
        line('s9-r4', 128, 830, 1664, 3, 0.6),
        dict(id='s9-ck', type='text', x=128, y=890, w=90, h=40, html='핵심', fs=24, color=G, weight=600, align='left', lh=1.4, anim='rise', step=3, delay=0.9),
        dict(id='s9-c', type='text', x=220, y=874, w=1560, h=70, html='선임되면 <u>보관함 앞</u> · 표지 · 사용방법 표지부터 확인합니다', fs=44, color=W, weight=800, align='left', lh=1.35, ls=-0.03, anim='mask', step=3, delay=1.0, emph='under'),
    ]
    s['els'] = els
    if '[V3 다듬기 9장]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 9장] 그림을 감싼 카드 · 오른쪽 카드 세 개 · 형광 초록 「빛남」 · 아래 「핵심」 카드 → 그림만 크게(테두리 없음) · 가는 선 목록 3줄(조항은 오른쪽 아래 작게) · 셋째 클릭에 결론 한 줄(「보관함 앞」 호박색 밑줄) · 노트의 클릭 3번과 실제 클릭 수를 맞춤(4 → 3, 2026-12-22) — 기준 내용은 바꾸지 않음'

def p11(s):
    """11장 구성(2026-12-22): 꼬리표가 제목을 되풀이 · 「기억 포인트」 전부 굵게 · 원색 네 가지(하늘 · 주황 · 빨강 · 연두) · 점이 계속 깜빡임 → 제목을 메시지로, 네 덩어리를 색 점과 함께 한 줄로, 색은 채도를 낮춘 네 가지, 깜빡임 없앰. 부품 위치 · 선은 그대로."""
    G = '#AEB8C6'
    CM = {'#5CD3FF': '#8CC4DE', 'rgba(92,211,255,0.55)': 'rgba(140,196,222,0.55)', '#B9773A': '#C8935A', '#FFA94D': '#D9A066',
          '#FF7B7B': '#D98C8C', '#C3E86A': '#AFC98A'}
    for e in s['els']:
        for k in ('fill', 'stroke'):
            if e.get(k) in CM: e[k] = CM[e[k]]
        for k in ('idleC', 'idleA', 'idleP', 'idleAt'): e.pop(k, None)
    E = {e['id']: e for e in s['els']}
    E['s0217'].update(html='2부 · 장비 알기', color=G)
    E['s0218'].update(html='부품은 열 개, 기억은 네 덩어리')
    dot = lambda c, t: f'<span style="color:{c}">●</span>&nbsp;{t}'
    E['s0219'].update(html='&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;'.join([dot('#8CC4DE', '면체 계통'), dot('#D9A066', '용기 계통'), dot('#D98C8C', '압력 · 경보'), dot('#AFC98A', '등지게')]), color='#C9D3E3', fs=26)
    E['s0220'].update(color=G)
    if '[V3 다듬기 11장]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 11장] 꼬리표 「2부 · 장비 알기」 · 제목을 노트의 결론 「부품은 열 개, 기억은 네 덩어리」로 · 제목 아래 네 덩어리를 색 점으로 한 줄(그림의 색과 같음) · 원색 네 가지를 채도 낮춘 색으로 · 점 깜빡임 없앰(2026-12-22) — 부품 번호 · 위치 · 설명 · 55 bar 는 그대로'

def p12(s):
    """12장 성능 기준(2026-12-22): 높은 카드 네 개 · 아래 「판단」 카드(노트 클릭 4번인데 실제 5번) → 카드 없이 세로 가는 선으로 나눈 숫자 네 칸(숫자 굴러 멈춤, 55만 호박색) + 결론 한 줄, 클릭 4번."""
    W, G, A = '#FFFFFF', '#AEB8C6', '#E8A45C'
    s['bg'].update(dim=0.86, motion='zoom-in', speed=0.35, amt=0.3)
    els = [
        dict(id='s12-k', type='text', x=128, y=62, w=900, h=36, html='2부 · 성능 기준', fs=24, color=G, weight=600, align='left', lh=1.4, ls=0.18, anim='rise'),
        dict(id='s12-t', type='text', x=128, y=104, w=1500, h=90, html='시험 조건과 실제 사용시간을 구분합니다', fs=62, color=W, weight=800, align='left', lh=1.25, ls=-0.03, anim='mask', delay=0.15),
        dict(id='s12-top', type='shape', x=128, y=272, w=1664, h=1, shape='rect', fill='rgba(255,255,255,0.16)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.9, delay=0.3),
    ]
    COLS = [('사용시간', '30', '분 이상', '40 L/분으로 숨 쉴 때<br>15분 단위(30 · 45 · 60분 …)', W),
            ('경보 압력 예시', '55', 'bar 이하', '교재 예시<br>실제 값은 제품별 확인', A),
            ('경보 때 남은 공기', '200', 'L 이상', '경보가 울려도<br>이만큼은 남아 있어야 함', W),
            ('경보 소리', '90', 'dB 이상', '1 m 거리<br>2,000 ~ 4,000 Hz', W)]
    for k, (lab, n, unit, desc, c) in enumerate(COLS):
        st = k + 1; x = 128 + k * 416 + (0 if k == 0 else 40)
        if k:
            els.append(dict(id=f's12-v{k}', type='shape', x=128 + k * 416, y=300, w=1, h=430, shape='rect', fill='rgba(255,255,255,0.16)', html='', fs=24, color=W, radius=0, anim='fade', step=st))
        els += [
            dict(id=f's12-l{k}', type='text', x=x, y=306, w=360, h=40, html=lab, fs=26, color=G, weight=600, align='left', lh=1.4, anim='rise', step=st),
            dict(id=f's12-n{k}', type='text', x=x, y=350, w=360, h=160, html=f'<span data-count="{n}">{n}</span>', count='odo', fs=140, color=c, weight=800, align='left', lh=1.1, ls=-0.04, anim='rise', step=st, delay=0.1),
            dict(id=f's12-u{k}', type='text', x=x, y=516, w=360, h=50, html=unit, fs=34, color=W, weight=700, align='left', lh=1.4, anim='rise', step=st, delay=0.25),
            dict(id=f's12-d{k}', type='text', x=x, y=590, w=350, h=100, html=desc, fs=26, color=G, weight=400, align='left', lh=1.5, anim='rise', step=st, delay=0.35),
        ]
    els += [
        dict(id='s12-r', type='shape', x=128, y=780, w=1664, h=1, shape='rect', fill='rgba(255,255,255,0.16)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.8, step=4, delay=0.5),
        dict(id='s12-jk', type='text', x=128, y=842, w=90, h=40, html='판단', fs=24, color=G, weight=600, align='left', lh=1.4, anim='rise', step=4, delay=1.0),
        dict(id='s12-j', type='text', x=220, y=826, w=1560, h=70, html='경보가 <u>울리기 전에</u> 철수하고, 울리면 즉시 멈추고 대피합니다', fs=44, color=W, weight=800, align='left', lh=1.35, ls=-0.03, anim='mask', step=4, delay=1.1, emph='under'),
    ]
    s['els'] = els
    if '[V3 다듬기 12장]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 12장] 높은 카드 네 개 · 아래 「판단」 카드 → 카드 없이 세로 가는 선으로 나눈 숫자 네 칸(클릭마다 숫자가 굴러 멈춤, 55 만 호박색) · 넷째 클릭에 결론 한 줄(「울리기 전에」 호박색 밑줄) · 노트의 클릭 4번과 실제 클릭 수를 맞춤(5 → 4, 2026-12-22) — 숫자 · 출처는 그대로'

def p13(s):
    """13장 몇 분 쓸 수 있나(2026-12-22): 계산 위젯의 광택 파란 용기 · 그러데이션 막대 · 주황 빛 번짐 · 빛나는 단추 → 위젯 look:'flat'(차분한 회색 + 호박색 하나, engine.css .wa-flat). 숫자 · 계산 · 단추 기능은 그대로."""
    G = '#AEB8C6'
    s['bg'].update(dim=0.86, motion='zoom-in', speed=0.35, amt=0.3)
    for e in s['els']:
        if e['id'] == 'hdkick': e['color'] = G
        if e['id'] == 's0329': e['color'] = '#FFFFFF'
        if e.get('kind') == 'airtime': e['look'] = 'flat'
    if '[V3 다듬기 13장]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 13장] 계산 위젯을 차분한 마감(look: flat)으로 — 광택 파란 용기 · 그러데이션 막대 · 주황 빛 번짐 · 빛나는 단추를 덜어 내고 회색 + 호박색(2,040 L · 80 L 줄) 하나로. 계산 · 단추 기능 · 숫자는 그대로(2026-12-22)'

def p15(s):
    """15장 사용 원칙(2026-12-22): 2×2 카드 · 왼쪽 세로 막대 · 큰 번호 · 제목 「네 가지 원칙」 → 가는 선 목록 4줄(번호 · 원칙 · 설명 · 근거), 「즉시 나온다」만 호박색 밑줄."""
    W, G = '#FFFFFF', '#AEB8C6'
    s['bg'].update(dim=0.88, motion='zoom-in', speed=0.35, amt=0.3)
    line = lambda i, y, st, d=0: dict(id=i, type='shape', x=128, y=y, w=1664, h=1, shape='rect', fill='rgba(255,255,255,0.16)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.8, step=st, delay=d)
    els = [
        dict(id='s15-k', type='text', x=128, y=62, w=900, h=36, html='3부 · 사용 원칙', fs=24, color=G, weight=600, align='left', lh=1.4, ls=0.18, anim='rise'),
        dict(id='s15-t', type='text', x=128, y=104, w=1500, h=90, html='쓸 때 지킬 네 가지 원칙', fs=62, color=W, weight=800, align='left', lh=1.25, ls=-0.03, anim='mask', delay=0.15),
    ]
    ROWS = [('01', '깨끗한 공기가 있는 곳에서 착용 · 탈착', '연기가 보이지 않아도 오염 가능성이 있으면 벗지 않습니다', '교재 130쪽 ④', ''),
            ('02', '경보가 울리면 <u>즉시 나온다</u>', '하던 일을 멈추고 안전한 경로로 대피합니다', '소방전술 2 · 95쪽', 'under'),
            ('03', '산소를 넣지 않는다', '용기에는 ‘공기’만 — 제품에 붉은 글씨로 표시돼 있습니다', '형식승인 고시 제20조', ''),
            ('04', '오늘 실습은 안전한 장소에서만', '짝과 함께 연습합니다 · 화재 현장 진입은 실습 범위에서 제외', '강사 안내', '')]
    for k, (n, t, d, src, em) in enumerate(ROWS):
        st = k + 1; y = 272 + k * 150
        h = dict(id=f's15-h{k}', type='text', x=220, y=y + 24, w=1150, h=60, html=t, fs=40, color=W, weight=800, align='left', lh=1.4, ls=-0.02, anim='rise', step=st, delay=0.15)
        if em: h['emph'] = em
        els += [
            line(f's15-r{k}', y, st),
            dict(id=f's15-n{k}', type='text', x=128, y=y + 30, w=80, h=50, html=n, fs=30, color=G, weight=800, align='left', lh=1.4, font='mono', anim='rise', step=st, delay=0.1),
            h,
            dict(id=f's15-d{k}', type='text', x=220, y=y + 86, w=1200, h=44, html=d, fs=28, color=G, weight=400, align='left', lh=1.5, anim='rise', step=st, delay=0.25),
            dict(id=f's15-s{k}', type='text', x=1492, y=y + 34, w=300, h=40, html=src, fs=24, color=G, weight=500, align='right', lh=1.4, anim='rise', step=st, delay=0.3),
        ]
    els.append(line('s15-r4', 872, 4, 0.3))
    s['els'] = els
    if '[V3 다듬기 15장]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 15장] 2×2 카드 · 왼쪽 세로 막대 · 큰 번호 → 가는 선 목록 4줄(번호 · 원칙 · 설명 · 근거), 제목 「네 가지 원칙」 → 「쓸 때 지킬 네 가지 원칙」, 「즉시 나온다」만 호박색 밑줄(2026-12-22) — 원칙 · 근거는 그대로'

def p16(s):
    """16장 경보(2026-12-22): 55 와 「bar」 사이가 멀리 떨어짐 · 세 줄 제목의 줄 간격이 넓음 · 꼬리표 없음 → 꼬리표 · 55(굴러 멈춤) 바로 옆에 bar 와 설명 · 제목 한 덩어리 · 「기다리지 말고」 밑줄 · 보충 두 줄 위에 가는 선."""
    W, G = '#FFFFFF', '#AEB8C6'
    s['els'] = [
        dict(id='s16-k', type='text', x=128, y=140, w=700, h=36, html='3부 · 경보', fs=24, color=G, weight=600, align='left', lh=1.4, ls=0.18, anim='rise'),
        dict(id='s16-n', type='text', x=120, y=188, w=260, h=150, html='<span data-count="55">55</span>', count='odo', fs=150, color='#E8A45C', weight=800, align='left', lh=1, ls=-0.04, anim='rise', delay=0.2),
        dict(id='s16-l', type='text', x=362, y=214, w=500, h=40, html='교재의 경보 예시', fs=26, color=G, weight=500, align='left', lh=1.4, anim='rise', delay=0.4),
        dict(id='s16-u', type='text', x=362, y=258, w=300, h=64, html='bar', fs=48, color=W, weight=800, align='left', lh=1.3, anim='rise', delay=0.45),
        dict(id='s16-t', type='text', x=128, y=396, w=900, h=340, html='경보가 울리면,<br><u>기다리지 말고</u><br>나옵니다', fs=92, color=W, weight=800, align='left', lh=1.22, ls=-0.035, anim='mask', delay=0.6, emph='under'),
        dict(id='s16-r', type='shape', x=128, y=790, w=620, h=1, shape='rect', fill='rgba(255,255,255,0.22)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.8, step=1),
        dict(id='s16-s', type='text', x=128, y=816, w=860, h=110, html='제품마다 경보 압력이 다릅니다<br>경보 후 남은 시간은 보장되지 않습니다', fs=30, color=G, weight=400, align='left', lh=1.55, anim='rise', step=1, delay=0.2),
    ]
    if '[V3 다듬기 16장]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 16장] 꼬리표 「3부 · 경보」 · 55(장이 열리면 굴러 멈춤) 바로 옆에 「교재의 경보 예시 / bar」 · 세 줄 제목 줄 간격을 좁혀 한 덩어리로 · 「기다리지 말고」 호박색 밑줄 · 보충 두 줄 위에 가는 선(2026-12-22) — 영상 배경 · 내용은 그대로'

def p17(s):
    """17장 점검과 관리(2026-12-22): 점검표 줄마다 카드 다섯 개 · 오른쪽 카드 두 개 · 「●」 뜻이 화면에 없음 · 제목이 오른쪽(재검사 · 보관)을 담지 못함 → 가는 선 점검표 + 오른쪽 두 단락, ● 뜻 표시, 제목 「점검은 점검표대로, 용기는 기한대로」."""
    W, G = '#FFFFFF', '#AEB8C6'
    s['bg'].update(dim=0.9, motion='zoom-in', speed=0.35, amt=0.3)
    ln = lambda i, x, y, w, st, d=0: dict(id=i, type='shape', x=x, y=y, w=w, h=1, shape='rect', fill='rgba(255,255,255,0.16)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.8, step=st, delay=d)
    els = [
        dict(id='s17-k', type='text', x=128, y=62, w=900, h=36, html='3부 · 점검과 관리', fs=24, color=G, weight=600, align='left', lh=1.4, ls=0.18, anim='rise'),
        dict(id='s17-t', type='text', x=128, y=104, w=1500, h=90, html='점검은 점검표대로, 용기는 <u>기한대로</u>', fs=62, color=W, weight=800, align='left', lh=1.25, ls=-0.03, anim='mask', delay=0.15, emph='under'),
        dict(id='s17-lh', type='text', x=128, y=262, w=900, h=40, html='자체점검표 · 인명구조기구', fs=26, color=G, weight=600, align='left', lh=1.4, anim='rise', delay=0.3),
    ]
    ROWS = [('20-E-001', '쉽게 꺼낼 수 있는 곳에 있는가'), ('20-E-002', '「인명구조기구」 표시 · 사용방법 표지가 있는가'), ('20-E-003', '변형 · 손상이 없는가'),
            ('20-E-004', '용도 · 장소별 종류와 개수가 맞는가 ●'), ('9-N-003', '이산화탄소 방호구역 출입구 외부 인근에 있는가')]
    for k, (c, t) in enumerate(ROWS):
        y = 312 + k * 96; d = 0.12 * k
        els += [ln(f's17-r{k}', 128, y, 940, 1, d),
                dict(id=f's17-c{k}', type='text', x=128, y=y + 26, w=190, h=44, html=c, fs=24, color=G, weight=700, align='left', lh=1.5, font='mono', anim='rise', step=1, delay=d + 0.1),
                dict(id=f's17-i{k}', type='text', x=330, y=y + 22, w=740, h=50, html=t, fs=30, color=W, weight=600, align='left', lh=1.4, anim='rise', step=1, delay=d + 0.15)]
    els += [ln('s17-r5', 128, 792, 940, 1, 0.6),
            dict(id='s17-lg', type='text', x=128, y=808, w=900, h=40, html='● 종합점검 때 보는 항목', fs=24, color=G, weight=500, align='left', lh=1.4, anim='rise', step=1, delay=0.7)]
    SEC = [(2, 312, '용기 재검사', '만든 지 10년 이하 → <b>5년마다</b><br>10년 넘음 → <b>3년마다</b>', '「고압가스 안전관리법 시행규칙」 별표 22', 90),
           (3, 562, '보관', '점검 · 세척 · 건조한 뒤 보관<br>용기는 <b>40 ℃ 이하</b> · 직사광선 피함<br>완전히 충전한 상태로', '교재 138~139쪽', 135)]
    for k, (st, y, h, b, src, bh) in enumerate(SEC):
        els += [ln(f's17-sr{k}', 1150, y, 642, st),
                dict(id=f's17-sh{k}', type='text', x=1150, y=y + 24, w=642, h=56, html=h, fs=36, color=W, weight=800, align='left', lh=1.4, ls=-0.02, anim='rise', step=st, delay=0.1),
                dict(id=f's17-sb{k}', type='text', x=1150, y=y + 84, w=642, h=bh + 10, html=b, fs=28, color='#C9D3E3', weight=400, align='left', lh=1.55, anim='rise', step=st, delay=0.2),
                dict(id=f's17-ss{k}', type='text', x=1150, y=y + 96 + bh, w=642, h=40, html=src, fs=24, color=G, weight=500, align='left', lh=1.4, anim='rise', step=st, delay=0.3)]
    els.append(ln('s17-sr2', 1150, 868, 642, 3, 0.4))
    s['els'] = els
    if '[V3 다듬기 17장]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 17장] 점검표 줄마다 카드 · 오른쪽 카드 두 개 → 가는 선 점검표(번호 · 항목) + 오른쪽 두 단락(재검사 · 보관), 화면에 「● 종합점검 때 보는 항목」 뜻 표시, 제목 「보관함 점검 — 열기 전에 볼 것」 → 「점검은 점검표대로, 용기는 기한대로」(「기한대로」 밑줄)(2026-12-22) — 항목 · 기한 · 출처는 그대로'

def p18(s):
    """18장 강사 시범(2026-12-22): 오른쪽 카드 · 번호 동그라미 네 개 · 넷째만 주황 동그라미 → 가는 선 목록(숫자 글꼴 번호), 「확인자」 밑줄, 영상 설명 줄 회색."""
    W, G = '#FFFFFF', '#AEB8C6'
    s['bg'].update(dim=0.86, motion='zoom-in', speed=0.35, amt=0.3)
    E = {e['id']: e for e in s['els']}
    keep = [dict(E['hdkick'], color=G), dict(E['s0415'], color=W, html='먼저 한 번 보여 드립니다', y=104, h=90, ls=-0.03, delay=0.15),
            dict(E['s0401'], y=272, radius=14), dict(E['s0402'], y=884, color=G, html='중앙소방학교 교육 영상 · 장착 장면 43초 — 누르면 재생')]
    ln = lambda i, y, st, d=0: dict(id=i, type='shape', x=1250, y=y, w=542, h=1, shape='rect', fill='rgba(255,255,255,0.16)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.8, step=st, delay=d)
    els = keep + [dict(id='s18-lh', type='text', x=1250, y=272, w=542, h=40, html='시범 때 짝이 하는 일', fs=26, color=G, weight=600, align='left', lh=1.4, anim='rise', delay=0.3)]
    ROWS = ['강사 1명이 착용', '교육생 1명이 착용 카드를<br>소리 내어 읽음', '착용자는 단계마다 복창', '오늘 실습에서는<br><u>확인자</u>가 이 역할']
    for k, t in enumerate(ROWS):
        st = k + 1; y = 330 + k * 140
        tx = dict(id=f's18-i{k}', type='text', x=1330, y=y + 26, w=462, h=100, html=t, fs=30, color=W, weight=600, align='left', lh=1.4, anim='rise', step=st, delay=0.15)
        if k == 3: tx['emph'] = 'under'
        els += [ln(f's18-r{k}', y, st),
                dict(id=f's18-n{k}', type='text', x=1250, y=y + 28, w=70, h=44, html=f'0{k + 1}', fs=28, color='#E8A45C' if k == 3 else G, weight=800, align='left', lh=1.4, font='mono', anim='rise', step=st, delay=0.1),
                tx]
    els.append(ln('s18-r4', 890, 4, 0.3))
    s['els'] = els
    if '[V3 다듬기 18장]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 18장] 오른쪽 카드 · 번호 동그라미 → 가는 선 목록(숫자 글꼴 번호, 넷째만 호박색), 「확인자」 밑줄, 제목 굵은 글씨 빼고 한 가지 흰색, 영상 설명 회색(2026-12-22) — 영상 · 역할 · 클릭 4번 그대로'

def p20(s):
    """20장 운영 방식(2026-12-22): 사용자가 마음에 든다고 한 살아 있는 레인 장면(scbalanes)은 그대로 두고 둘레만 정리 — 바깥 카드 · 아래 둥근 상자 두 개 · 강의석 카드 → 가는 선 + 글, 제목 굵은 글씨 빼고 한 가지 흰색."""
    W, G = '#FFFFFF', '#AEB8C6'
    ln = lambda i, x, y, w, st: dict(id=i, type='shape', x=x, y=y, w=w, h=1, shape='rect', fill='rgba(255,255,255,0.16)', html='', fs=24, color=W, radius=0, anim='wipe', dur=0.8, step=st)
    out = []
    for e in s['els']:
        i = e['id']
        if i in ('s0422', 's0450', 's0451', 's0458'): continue
        if i == 'hdkick': e['color'] = G
        if i == 's0463': e.update(html='6레인에서 한 명씩 이어 갑니다', color=W, y=104, h=90, ls=-0.03, delay=0.15)
        if i == 's0423': e.update(color=G, x=168)
        if i == 's0449': e['color'] = G
        if i == 's0459': e.update(color=G, y=652, fs=26, x=1352)
        if i == 's0460': e.update(html='나머지 인원은<br>활동지를 풉니다 · 5문항', y=700, h=100, x=1352, w=440)
        out.append(e)
        if i == 's0449':
            out += [ln('s20-r0', 168, 806, 1100, 3),
                    dict(id='s20-b0', type='text', x=168, y=826, w=540, h=44, html='강사 1명이 6레인 전체를 돕니다', fs=28, color=W, weight=600, align='left', lh=1.4, anim='rise', step=3, delay=0.1),
                    dict(id='s20-b1', type='text', x=728, y=826, w=540, h=44, html='레인마다 레인 카드 · 소독제', fs=28, color=W, weight=600, align='left', lh=1.4, anim='rise', step=3, delay=0.2)]
        if i == 's0457':
            out.append(ln('s20-r1', 1352, 628, 440, 5))
    s['els'] = out
    if '[V3 다듬기 20장]' not in s['notes']:
        s['notes'] += '\n[V3 다듬기 20장] 레인 장면(scbalanes)은 그대로(사용자가 마음에 들어 한 장), 바깥 카드 · 아래 둥근 상자 두 개 · 강의석 카드를 가는 선 + 글로, 제목 한 가지 흰색(2026-12-22) — 역할 · 클릭 5번 그대로'

# ---- 21~33장 (2026-12-23): 카드 · 색 알약 · 동그라미 → 가는 선 + 글, 의미 색은 채도 낮춘 색, 강조색 한 군데 ----
FLAT_W, FLAT_G = '#FFFFFF', '#AEB8C6'
FLAT_COL = {'#2B8A3E': '#AFC98A', '#2F9E44': '#AFC98A', '#E8590C': '#E8A45C', '#C92A2A': '#D98C8C', '#E03131': '#D98C8C',
            '#B9773A': FLAT_G, '#3A4558': FLAT_G, '#868E96': FLAT_G}

def _hl(i, x, y, w, st=None, d=0):
    e = dict(id=i, type='shape', x=x, y=y, w=w, h=1, shape='rect', fill='rgba(255,255,255,0.16)', html='', fs=24, color='#FFFFFF', radius=0, anim='wipe', dur=0.8, delay=d)
    if st: e['step'] = st
    return e

def flat(s, tag, note, keep=(), nolines=(), center=(), bigtext=None):
    """카드 · 알약 · 동그라미를 걷어 내고 가는 선 + 글로 바꾼다. keep: 건드리지 않을 id, nolines: 위 선을 긋지 않을 id, center: 가운데 맞춤 유지."""
    out = []
    for e in s['els']:
        for k in ('idleP', 'idleA', 'idleC', 'idleAt', 'idleR'): e.pop(k, None)
        i = e['id']
        if i in keep: out.append(e); continue
        if i == 'hdkick': e['color'] = FLAT_G
        if e['type'] == 'text' and e.get('color') == 'title': e['color'] = FLAT_W
        if e['type'] == 'text' and e.get('color') == 'fg': e['color'] = '#C9D3E3'
        if e['type'] == 'text' and e.get('color') == 'muted': e['color'] = FLAT_G
        if e['type'] == 'text' and e.get('color') == '#9AA7BA': e['color'] = FLAT_G
        if e['type'] != 'shape' or e.get('shape') not in ('card', 'round', 'ellipse'):
            out.append(e); continue
        st, h = e.get('step'), e.get('h', 80)
        if not (e.get('html') or '').strip():
            out.append(_hl(i + '-l', e['x'], e['y'], e['w'], st, e.get('delay', 0))); continue
        fill = e.get('fill', 'card'); fs = e.get('fs', 28)
        col = FLAT_COL.get(fill, FLAT_W)
        if e['shape'] == 'ellipse':
            t = dict(id=i, type='text', x=e['x'] - 20, y=e['y'] + (h - fs * 1.3) / 2, w=e['w'] + 40, h=fs * 1.4, html=e['html'], fs=fs, color=col, weight=800,
                     align='center', lh=1.3, font='mono', anim='rise')
        else:
            t = dict(id=i, type='text', x=e['x'], y=e['y'] + max(8, (h - fs * 1.45) / 2), w=e['w'], h=fs * 1.6 * (2 if '<br>' in e['html'] else 1), html=e['html'], fs=fs,
                     color=col, weight=e.get('weight', 600) if col == FLAT_W else 700, align='center' if i in center else 'left', lh=1.45, anim='rise')
            if i not in nolines: out.append(_hl(i + '-l', e['x'], e['y'], e['w'], st, e.get('delay', 0)))
        if st: t['step'] = st
        if e.get('delay'): t['delay'] = e['delay'] + 0.1
        out.append(t)
    s['els'] = out
    if s['bg'].get('tone') == 'full': s['bg'].update(dim=max(s['bg'].get('dim', 0.8), 0.86), motion='zoom-in', speed=0.35, amt=0.3)
    if tag not in s['notes']: s['notes'] += '\n' + tag + ' ' + note + '(2026-12-23) — 내용 · 근거 · 클릭 수 그대로'

def _set(s, i, **kw):
    for e in s['els']:
        if e['id'] == i: e.update(kw)

def p21(s):
    flat(s, '[V3 다듬기 21장]', '짝 역할 움직임 장면(pairrelay)은 그대로, 바깥 카드 · 아래 상자 세 개 · 복창 예시 상자를 가는 선 + 글로', keep=('pr-relay',))
    _set(s, 's0489', y=104, h=90, ls=-0.03)

def _cards(s, n, note):
    flat(s, f'[V3 다듬기 {n}장]', note, keep=('wgrail',))
    for e in s['els']:
        if e['id'].startswith(f'card{n - 21}n'): e.update(color=FLAT_G, font='mono', fs=56, weight=800)
        if e['id'].startswith(f'card{n - 21}s'): e.update(color='#C9D3E3')
    for e in s['els']:
        if e['type'] == 'shape' and e.get('shape') == 'rect' and e['id'].endswith('-l'): e['w'] = 490

def p22(s): _cards(s, 22, '2×2 카드 → 가는 선 칸(번호 숫자 글꼴 · 회색), 진행 줄(rail)은 그대로')
def p23(s): _cards(s, 23, '2×2 카드 → 가는 선 칸(번호 숫자 글꼴 · 회색), 진행 줄(rail)은 그대로')
def p24(s): _cards(s, 24, '2×2 카드 → 가는 선 칸(번호 숫자 글꼴 · 회색), 진행 줄(rail)은 그대로')

def p25(s):
    flat(s, '[V3 다듬기 25장]', '줄마다 카드 → 가는 선 목록, 「즉시 중지」만 호박색, 중지 신호 상자 → 가는 선 + 글', nolines=('sfkey',))
    _set(s, 's0576', html='실습 안전 수칙 네 가지', y=104, h=90, ls=-0.03)

def p26(s):
    flat(s, '[V3 다듬기 26장]', '실습 진행판 장치(rotation)와 시간 막대는 그대로, 글 색만 정리', keep=('wgrot', 's0609', 's0611', 's0616', 's0617', 'bdq2', 'bdq2c'))

def p27(s):
    flat(s, '[V3 다듬기 27장]', '판단 알약(초록 · 주황 · 빨강) → 가는 선 아래 채도 낮춘 색 글, 문제 조건 상자 → 가는 선 + 글', keep=('wggA', 'wggB', 'wggC'),
         center=('s0652', 's0683', 's0714'), nolines=('q3key',))
    _set(s, 'q3key', y=900)
    for e in s['els']:  # 전체 점검(2026-12-23): 노트는 클릭 6번인데 문제 조건이 7번째 클릭이었음 → 문제 조건은 처음부터 보이게(바늘을 읽기 전에 기준을 알아야 함)
        if e['id'] == 'q3key': e.pop('step', None)
    if '문제 조건은 처음부터' not in s['notes']: s['notes'] += '\n[V3 전체 점검] 문제 조건 줄은 처음부터 보임 — 클릭 6번과 맞춤(2026-12-23)'

def p28(s):
    flat(s, '[V3 다듬기 28장]', '줄마다 카드 · O/X 동그라미 → 가는 선 목록, O · X 는 채도 낮춘 초록 · 붉은 글자')
    for e in s['els']:
        if e['id'] in ('s0720', 's0725', 's0730', 's0735', 's0740'): e.update(color=FLAT_G, font='mono', fs=34, y=e['y'] + 8)
        if e['id'] in ('s0722', 's0727', 's0732', 's0737', 's0742'): e.pop('font', None); e['fs'] = 52  # O 가 숫자 0 으로 보이지 않게 숫자 글꼴을 쓰지 않음
    _set(s, 's0746', html='O · X 로 다섯 문제', y=104, h=90, ls=-0.03)

def p29(s):
    flat(s, '[V3 다듬기 29장]', '카드 · 번호 동그라미 · 판정 알약 → 가는 선 + 글, 불량은 채도 낮춘 붉은 글자 · 양호는 초록 글자')
    _set(s, 's0749', color='#C9D3E3')

def p30(s):
    flat(s, '[V3 다듬기 30장]', '숫자 카드 여덟 개 → 가는 선 4칸 × 2줄, 55만 호박색, 마무리 상자 → 가는 선 + 글', nolines=('nmkey',))
    for e in s['els']:
        if e['id'].startswith(('nm0n', 'nm1n')): e['html'] = e['html'].replace('color:#9AA7BA', 'color:#AEB8C6')
        if e['type'] == 'shape' and e['id'].endswith('-l'): e['w'] = 381
    _set(s, 'nmkey', y=944)

def p31(s):
    if '[V3 다듬기 31장]' not in s['notes']: s['notes'] += '\n[V3 다듬기 31장] 장면 · 글 배치가 이미 정돈돼 손대지 않음(2026-12-23)'

def p32(s):
    flat(s, '[V3 다듬기 32장]', '구분 색 알약(법 · 규칙 · 고시 …) → 회색 글자 꼬리표', nolines=tuple(e['id'] for e in s['els'] if e.get('shape') == 'round'))
    for e in s['els']:
        if e['id'] in ('s0770', 's0773', 's0776', 's0779', 's0782', 's0785', 's0788', 's0791', 's0794'): e.update(color=FLAT_G, fs=24, weight=700, y=e['y'] + 2)
    _set(s, 's0799', y=104, h=90, fs=62, ls=-0.03)

def p33(s):
    flat(s, '[V3 다듬기 33장]', '영상 출처 카드 → 가는 선 + 글')
    for e in s['els']:
        if e['id'] in ('s0803', 's0804', 's0805'): e['x'] = 1270
    _set(s, 's0808', y=104, h=90, fs=62, ls=-0.03)

FIX = {1: p1, 2: lambda s: (p2(s), p2fx(s), p2tidy(s), p2color(s)), 3: p3, 4: p4, 5: p5, 7: p7, 8: p8, 9: p9, 11: p11, 12: p12, 13: p13, 15: p15, 16: p16, 17: p17, 18: p18, 20: p20, 21: p21, 22: p22, 23: p23, 24: p24, 25: p25, 26: p26, 27: p27, 28: p28, 29: p29, 30: p30, 31: p31, 32: p32, 33: p33, **{k: (lambda v: (lambda s: pch(s, *v)))(v) for k, v in CH.items()}}
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
for n in map(int, sys.argv[1:]): FIX[n](d['slides'][n - 1])
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
print('ok', sys.argv[1:])
