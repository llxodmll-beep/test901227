#!/usr/bin/env python3
"""TAESTEP 모션 · 효과 레퍼런스 교안 만들기 — 효과마다 코드(A1 · E2 · N4 …)를 붙여 실제로 움직이는 견본 장으로 보여 줌.
    python3 tools/motion-ref/gen.py            → taestep/decks/TAESTEP 모션 · 효과 레퍼런스.json + index.json
코드 표는 docs/TAESTEP-모션-레퍼런스.md 와 같게 맞춘다.
"""
import json, os, datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ID = 'TAESTEP 모션 · 효과 레퍼런스'
NAVY, INK, MUTED, LINE, CARD, OR, SKY, WHITE = '#0B1B33', '#1D2A40', '#5C6C84', '#D5DCE8', '#FFFFFF', '#E8590C', '#2E7DD7', '#FFFFFF'
PALE = '#F3F6FB'
N = [0]
TOTAL = 20


def nid():
    N[0] += 1
    return 'e%04d' % N[0]


def T(x, y, w, h, html, fs=24, color=INK, weight=500, align='left', lh=1.4, **k):
    d = dict(id=k.pop('id', nid()), type='text', x=x, y=y, w=w, h=h, html=html, fs=fs, color=color, weight=weight, align=align, lh=lh)
    d.update(k); return d


def S(x, y, w, h, shape='round', fill=CARD, **k):
    d = dict(id=k.pop('id', nid()), type='shape', x=x, y=y, w=w, h=h, shape=shape, fill=fill, radius=k.pop('radius', 22), html=k.pop('html', ''), fs=k.pop('fs', 26), color=k.pop('color', WHITE))
    d.update(k); return d


def head(no, kicker, title, dark=False):
    """머리 줄 · 바닥 줄 · 진행 막대 — id 를 장끼리 같게 해 T8 morph 로 이어짐(제목 id 는 장마다 다르게)."""
    fg, mu, ln = (WHITE, '#C9D3E3', '#4A5A75') if dark else (NAVY, MUTED, LINE)
    return [S(110, 88, 56, 6, 'rect', OR, radius=0, id='hb', anim='wipe', dur=0.6),
            T(184, 70, 1400, 40, kicker, 24, mu, 700, id='hk', anim='fade', dur=0.5, ls=0.12),
            T(110, 116, 1700, 96, title, 56, fg, 800, id='ht%02d' % no, anim='blur', dur=0.7, lh=1.25),
            S(110, 1010, 1700, 2, 'rect', ln, radius=0, id='fl', anim='fade', dur=0.4),
            T(110, 1022, 1100, 36, 'TAESTEP 모션 · 효과 레퍼런스', 24, mu, 500, id='fn', anim='fade', dur=0.4),
            T(1510, 1022, 300, 36, '%d / %d' % (no, TOTAL), 24, fg, 800, align='right', id='fp', anim='fade', dur=0.4),
            S(110, 1007, round(1700 * no / TOTAL), 6, 'rect', OR, radius=0, id='fb', anim='wipe', dur=0.7)]


def LIGHT(*fx):
    base = [dict(t='aura', x=88, y=14, r=26, c='orange', a=0.35, s=0.6), dict(t='aura', x=8, y=88, r=30, c='sky', a=0.35, s=0.5),
            dict(t='dust', x=60, y=60, r=80, c='navy', n=10, a=0.25)]
    return dict(src='media/drone2nd-white-bg.jpg', tone='none', dim=0, motion='zoom-in', speed=0.5, amt=0.4, fx=base + list(fx))


def tile(code, name, desc, x, y, w, h, step=0, anim='rise', dur=0.7, sample=None, sample_kw=None, delay=0):
    """효과 견본 칸: 카드 + 코드 + 이름 + 쓰는 곳(+ 견본 글)."""
    m = dict(step=step, anim=anim, dur=dur)
    if delay: m['delay'] = delay
    out = [S(x, y, w, h, 'round', CARD, stroke=LINE, sw=2, **m),
           T(x + 32, y + 26, 150, 44, code, 30, OR, 800, font='mono', **m),
           T(x + 32, y + 76, w - 64, 48, name, 30, NAVY, 800, **m),
           T(x + 32, y + 130, w - 64, h - 150 if not sample else 80, desc, 24, MUTED, 500, lh=1.45, **m)]
    if sample:
        sk = dict(m); sk.update(sample_kw or {})
        out.append(T(x + 32, y + h - 96, w - 64, 70, sample, 40, NAVY, 800, **sk))
    return out


def slide(sid, no, kicker, title, els, notes, bg=None, tr='morph', dark=False, time='1분', pre=()):
    s = dict(id=sid, layout='free', bare=True, els=list(pre) + head(no, kicker, title, dark) + els, notes=notes, time=time, tr=tr)
    s['bg'] = bg if bg is not None else LIGHT()
    return s


def grid(n_cols, n_rows, top=250, bottom=960, left=110, right=1810, gap=36):
    w = (right - left - gap * (n_cols - 1)) / n_cols; h = (bottom - top - gap * (n_rows - 1)) / n_rows
    return [(round(left + c * (w + gap)), round(top + r * (h + gap)), round(w), round(h)) for r in range(n_rows) for c in range(n_cols)]


slides = []

# 1 표지 — C1 시네마틱 표지 견본
slides.append(dict(id='cover', layout='free', bare=True, tr='fade', time='20초', els=[
    T(110, 300, 900, 44, 'TAESTEP  MOTION  REFERENCE', 26, OR, 800, font='mono', anim='fade', dur=0.8, ls=0.2),
    T(110, 360, 1500, 260, 'TAESTEP<br>모션 · 효과 레퍼런스', 104, NAVY, 800, lh=1.15, anim='chars', dur=0.9, id='ct'),
    S(110, 650, 120, 8, 'rect', OR, radius=0, anim='wipe', dur=0.8, delay=0.6),
    T(110, 690, 1500, 120, '효과마다 붙은 <b>코드</b>로 부르면 그대로 넣습니다<br>예) 「5장 제목 A9 · 숫자 N1 · 넘김 T8」', 34, INK, 500, lh=1.5, anim='rise', dur=0.8, delay=0.8),
    T(110, 900, 1300, 40, '지휘역량강화센터 지휘역량팀  ·  2026. 12.', 26, MUTED, 600, anim='fade', dur=0.8, delay=1.1)],
    bg=LIGHT(dict(t='orbit', x=78, y=42, r=30, c='sky', a=0.5, s=0.5), dict(t='flow', y=82, r=18, c='navy', a=0.35),
             dict(t='dots', x=86, y=78, r=14, c='navy', a=0.35), dict(t='ring', x=78, y=42, r=10, c='orange', a=0.5, s=0.7),
             dict(t='shine', a=0.4, d=1.5)),
    notes='[시간] 20초 · 클릭 없음\n이 교안은 TAESTEP 에서 쓸 수 있는 움직임을 코드로 모아 둔 사전입니다. 장마다 효과가 실제로 움직이니 발표 화면(▶)으로 넘기며 보세요.\n[이 장의 효과] 제목 A11(글자마다) · 선 A8(닦아내기) · 배경 F7 aura · F11 orbit · F8 ring · F10 flow · F9 dots · F13 shine = 조합 C1 「시네마틱 표지」'))

# 2 쓰는 법
rows = [['코드', '무엇', '예'], ['A', '등장 — 요소가 나타나는 방식', 'A1 떠오르기 · A7 튀어나오기'], ['E', '강조 — 나온 뒤 한 번 더 눈길', 'E1 두근 · E3 빛나기'],
        ['X', '퇴장 — 클릭에 사라짐', 'X1 서서히 · X2 떨어지기'], ['T', '장 넘김 — 다음 장으로 갈 때', 'T1 겹치기 · T8 모핑'],
        ['B', '배경 움직임 — 그림이 천천히', 'B1 다가가기 · B3 왼쪽 흐름'], ['F', '살아 있는 효과 — 불빛 · 연기 · 입자', 'F1 경광등 · F7 색 번짐'],
        ['N', '숫자 · 그래프', 'N1 카운트 · N4 꺾은선 그리기'], ['S', '글자 효과', 'S2 금속 글자 · S4 명조 제목'], ['C', '조합 레시피 — 여러 효과 묶음', 'C2 결론 먼저 · C5 정답 공개']]
slides.append(slide('howto', 2, 'HOW TO', '코드 하나로 지시합니다', [
    dict(id=nid(), type='table', x=110, y=250, w=1040, h=700, rows=rows, head=True, stripe=True, fs=24, anim='rise', dur=0.8),
    S(1200, 250, 610, 700, 'round', PALE, stroke=LINE, sw=2, anim='rise', dur=0.8, delay=0.2),
    T(1240, 280, 540, 44, '이렇게 말씀하시면 됩니다', 28, OR, 800, anim='fade', delay=0.3),
    T(1240, 340, 540, 600, '「3장 숫자 세 개 <b>N1</b>, 마지막 숫자 <b>E3</b>」<br><br>「표지는 <b>C1</b>, 나머지 장 넘김은 <b>T8</b>」<br><br>「7장 사진에 <b>F1</b> 경광등 두 개, 연기 <b>F3</b>」<br><br>「결론 장은 <b>C2</b> 로」', 28, NAVY, 600, lh=1.45, anim='rise', delay=0.4)],
    '[시간] 1분 · 클릭 없음\n코드는 글자(종류) + 번호입니다. 장 번호와 요소(제목 · 숫자 · 사진 · 카드)를 함께 말씀하시면 그 자리에 넣습니다. 세부 값(빠르기 · 늦춤 · 클릭 순서)은 따로 말씀이 없으면 이 레퍼런스의 기본값으로 넣습니다.'))

# 3 마스터 원칙
rules = [('의미 순서로 등장', '결론 → 근거 → 세부. 말하는 순서와 클릭 순서를 1 : 1로'), ('한 장에 등장 효과 1~2 계열', '여러 효과를 섞으면 내용보다 효과가 보임'),
         ('빠르기 0.5~0.8초', '큰 덩어리(사진 · 표)는 0.8~1초, 작은 글은 0.5초'), ('강조(E)는 한 장에 한 번', '핵심 숫자 · 결론 한 곳에만'),
         ('배경 효과(F)는 글 뒤에서 옅게', '한 장 12개 이내 · 글자 자리 피해서'), ('움직임 없이도 뜻이 통하게', '유인물 · PDF · 휴대폰에서도 읽히는 배치가 먼저'),
         ('클릭은 노트에 적기', '노트 첫 줄 [시간] · [클릭 1] 무엇이 나오는지'), ('결재 보고는 차분하게', 'A2 · A1 · A8 · T1 · T8 위주, 튀는 효과(A7 · E2)는 아껴서')]
els = []
for i, (t, d) in enumerate(rules):
    x, y, w, h = grid(2, 4, gap=28)[i]
    els += [S(x, y, w, h, 'round', CARD, stroke=LINE, sw=2, anim='rise', dur=0.6, delay=round(i * 0.08, 2)),
            T(x + 28, y + 22, 80, 60, '%02d' % (i + 1), 40, OR, 800, font='mono', anim='fade', delay=round(i * 0.08, 2)),
            T(x + 120, y + 18, w - 150, 50, t, 32, NAVY, 800, anim='fade', delay=round(i * 0.08, 2)),
            T(x + 120, y + 74, w - 150, 70, d, 24, MUTED, 500, anim='fade', delay=round(i * 0.08, 2))]
slides.append(slide('rules', 3, 'MASTER RULES', '모션 마스터 원칙 8', els,
                    '[시간] 1분 · 클릭 없음\n효과는 내용을 돕는 도구입니다. 이 여덟 가지는 교안을 만들 때 Claude 가 기본으로 지키는 기준입니다(경험에 따른 권장 — 법정 기준 아님).'))

# 4 A1~A6
A1 = [('A1', 'rise · 떠오르기', '가장 무난한 기본. 본문 · 카드', 'rise'), ('A2', 'fade · 서서히', '배경 글 · 출처 · 보조 설명', 'fade'),
      ('A3', 'drop · 위에서', '제목 띠 · 알림 배너', 'drop'), ('A4', 'left · 왼쪽에서', '흐름의 시작 · 시간 순서', 'left'),
      ('A5', 'right · 오른쪽에서', '다음 단계 · 결과 쪽', 'right'), ('A6', 'zoom · 커지며', '사진 · 지도 · 큰 숫자', 'zoom')]
els = []
for i, (c, n, d, a) in enumerate(A1):
    els += tile(c, n, d, *grid(3, 2)[i], step=i + 1, anim=a, dur=0.8)
slides.append(slide('anim1', 4, 'A · 등장 ①', '나타나는 방식 — 클릭마다 하나씩', els,
                    '[시간] 1분 30초 · 클릭 6번\n[클릭 1~6] A1 → A6 순서로 하나씩 나옵니다. 지시 예) 「4장 카드 A1」 「사진 A6」.\n[JSON] 요소의 anim(rise · fade · drop · left · right · zoom), step(클릭 번호), dur(초), delay(초)'))

# 5 A7~A11
A2 = [('A7', 'pop · 튀어나오기', '정답 · 도장 · 배지(아껴서)', 'pop'), ('A8', 'wipe · 닦아내기', '선 · 막대 · 밑줄 · 진행 막대', 'wipe'),
      ('A9', 'blur · 흐림→선명', '제목 · 핵심 문장', 'blur'), ('A10', 'flip · 넘기듯', '카드 뒤집기 · 퀴즈', 'flip'),
      ('A11', 'chars · 글자마다', '표지 제목 · 한 문장 장', 'chars')]
els = []
for i, (c, n, d, a) in enumerate(A2):
    x, y, w, h = grid(3, 2)[i]
    if a == 'chars':
        m = dict(step=i + 1, anim='fade', dur=0.5)
        els += [S(x, y, w, h, 'round', CARD, stroke=LINE, sw=2, **m), T(x + 32, y + 26, 150, 44, c, 30, OR, 800, font='mono', **m),
                T(x + 32, y + 76, w - 64, 48, n, 30, NAVY, 800, **m), T(x + 32, y + 130, w - 64, 70, d, 24, MUTED, 500, **m),
                T(x + 32, y + h - 100, w - 64, 70, '현장은 기다리지 않는다', 40, NAVY, 800, step=i + 1, anim='chars', dur=0.9, delay=0.3)]
    else:
        els += tile(c, n, d, x, y, w, h, step=i + 1, anim=a, dur=0.8)
x, y, w, h = grid(3, 2)[5]
els += [S(x, y, w, h, 'round', PALE, stroke=LINE, sw=2, anim='fade'),
        T(x + 32, y + 30, w - 64, 44, '장 유형에도 같은 이름', 28, OR, 800, anim='fade'),
        T(x + 32, y + 90, w - 64, h - 110, 'bullets · cards · steps 장의 항목은 <b>itemAnim</b> 에 같은 이름(rise · pop …)을 넣으면 클릭마다 그 효과로 나옴', 24, INK, 500, lh=1.5, anim='fade')]
slides.append(slide('anim2', 5, 'A · 등장 ②', '눈에 띄게 나타나기', els,
                    '[시간] 1분 30초 · 클릭 5번\n[클릭 1~5] A7 → A11. A7 · A10 은 한 교안에 몇 번만 — 자주 쓰면 가벼워 보입니다.\n[JSON] anim: pop · wipe · blur · flip · chars(글상자만)'))

# 6 E
E = [('E1', 'pulse · 두근', '핵심 숫자 · 결론 한 줄', 'pulse', '46%'), ('E2', 'shake · 흔들기', '위험 · 금지 · 틀린 답', 'shake', '금지'),
     ('E3', 'glow · 빛나기', '이번 장의 단 하나', 'glow', '골든타임'), ('E4', 'blink · 깜빡임', '경보 · 주의(짧게)', 'blink', '경보')]
els = []
for i, (c, n, d, e, smp) in enumerate(E):
    x, y, w, h = grid(4, 1, top=260, bottom=900)[i]
    els += [S(x, y, w, h, 'round', CARD, stroke=LINE, sw=2, anim='rise', delay=i * 0.08),
            T(x + 30, y + 26, 150, 44, c, 30, OR, 800, font='mono', anim='fade'), T(x + 30, y + 76, w - 60, 48, n, 30, NAVY, 800, anim='fade'),
            T(x + 30, y + 130, w - 60, 80, d, 24, MUTED, 500, anim='fade'),
            T(x + 30, y + 330, w - 60, 120, smp, 72, OR if e != 'shake' else '#C92A2A', 800, align='center', anim='zoom', emph=e, emphAt=i + 1)]
els.append(T(110, 930, 1700, 40, '클릭 1 → E1 · 클릭 2 → E2 · 클릭 3 → E3 · 클릭 4 → E4', 24, MUTED, 600, anim='fade'))
slides.append(slide('emph', 6, 'E · 강조', '이미 나온 것을 한 번 더', els,
                    '[시간] 1분 · 클릭 4번\n[클릭 1~4] 각 칸의 큰 글자가 E1 → E4 로 움직입니다.\n[JSON] emph(pulse · shake · glow · blink) + emphAt(강조할 클릭 번호, 없으면 나오자마자)'))

# 7 X
X = [('X1', 'fade · 서서히 사라짐', '다 쓴 설명 치우기', 'fade'), ('X2', 'fall · 떨어지기', '틀린 보기 · 버리는 안', 'fall'), ('X3', 'zoom · 작아지며', '지난 단계 정리', 'zoom')]
els = []
for i, (c, n, d, xa) in enumerate(X):
    x, y, w, h = grid(4, 1, top=260, bottom=880)[i]
    m = dict(anim='rise', delay=i * 0.08, exit=i + 1, exitAnim=xa)
    els += [S(x, y, w, h, 'round', CARD, stroke=LINE, sw=2, **m), T(x + 30, y + 26, 150, 44, c, 30, OR, 800, font='mono', **m),
            T(x + 30, y + 76, w - 60, 90, n, 30, NAVY, 800, **m), T(x + 30, y + 180, w - 60, 80, d, 24, MUTED, 500, **m)]
x, y, w, h = grid(4, 1, top=260, bottom=880)[3]
els += [T(x, y - 4, w, 40, 'X4 · 교체(퇴장 + 등장)', 26, OR, 800, anim='fade'),
        S(x, y + 50, w, 250, 'round', '#FDECEC', stroke='#F3B4B4', sw=2, anim='rise', exit=4, exitAnim='fall'),
        T(x + 30, y + 80, w - 60, 200, '현재<br><b>종이 점검표</b><br>집계 2일', 30, '#8A1C1C', 600, lh=1.4, anim='rise', exit=4, exitAnim='fall'),
        S(x, y + 330, w, 250, 'round', '#E7F5EC', stroke='#9BD3AE', sw=2, step=4, anim='pop'),
        T(x + 30, y + 360, w - 60, 200, '개선<br><b>태블릿 점검</b><br>집계 즉시', 30, '#1B5E36', 600, lh=1.4, step=4, anim='pop')]
els.append(T(110, 930, 1700, 40, '클릭 1~3 → 칸이 하나씩 사라짐 · 클릭 4 → 현재 안이 떨어지고 개선 안이 나옴', 24, MUTED, 600, anim='fade'))
slides.append(slide('exit', 7, 'X · 퇴장', '사라지게 해서 시선을 옮김', els,
                    '[시간] 1분 · 클릭 4번\n[클릭 1~3] X1 → X3 로 칸이 사라집니다. [클릭 4] X4 교체 — 같은 클릭에 앞 안은 사라지고(exit) 새 안은 나옵니다(step).\n[JSON] exit(사라질 클릭) + exitAnim(fade · fall · zoom · none)'))

# 8 T 목록 (이 장은 T5 wipe 로 넘어옴)
TR = [('T1', 'fade', '부드럽게 겹치기 — 기본'), ('T2', 'slide', '옆으로 밀어내기 — 순서'), ('T3', 'up', '위로 밀어 올리기 — 다음 단계'),
      ('T4', 'cover', '옆에서 덮기 — 장면 전환'), ('T5', 'wipe', '닦아내기 — 이 장이 그 예'), ('T6', 'zoom', '다가오며 — 챕터 표지'),
      ('T7', 'blur', '흐려졌다 선명하게 — 회상 · 가정'), ('T8', 'morph', '모핑 — 같은 요소가 이어 움직임'), ('T9', 'none', '효과 없음 — 표 · 부록')]
els = []
for i, (c, k, d) in enumerate(TR):
    x, y, w, h = grid(3, 3, gap=28)[i]
    hl = c in ('T5', 'T8')
    els += [S(x, y, w, h, 'round', PALE if hl else CARD, stroke=OR if hl else LINE, sw=2 if not hl else 3, anim='rise', delay=round(i * 0.06, 2)),
            T(x + 28, y + 24, 120, 44, c, 30, OR, 800, font='mono', anim='fade', delay=round(i * 0.06, 2)),
            T(x + 140, y + 24, w - 170, 44, k, 30, NAVY, 800, font='mono', anim='fade', delay=round(i * 0.06, 2)),
            T(x + 28, y + 86, w - 56, 90, d, 26, INK, 500, anim='fade', delay=round(i * 0.06, 2))]
slides.append(slide('trans', 8, 'T · 장 넘김', '다음 장으로 넘어가는 방식', els,
                    '[시간] 1분 · 클릭 없음\n이 장은 T5(wipe)로 넘어왔습니다. 교안 전체 기본은 transition, 장마다 바꿀 때는 그 장의 tr 에 넣습니다(그 장으로 「들어올 때」 효과).\n밝은 장끼리는 T8(morph)로 머리 줄 · 진행 막대가 이어집니다 — 이 교안의 다른 장이 모두 그 예입니다.',
                    tr='wipe'))

# 9 · 10 morph 견본
slides.append(slide('morph1', 9, 'T8 · 모핑 견본 ①', '같은 id 의 요소가 다음 장에서 이어 움직임', [
    S(110, 300, 520, 300, 'round', NAVY, id='mcard', radius=28, anim='rise'),
    T(150, 330, 440, 60, '현장지휘 4단계', 36, WHITE, 800, id='mcap'),
    T(150, 400, 440, 160, '상황 판단 → 목표 → 전략 → 전술', 28, '#C9D3E3', 500, id='mcd', lh=1.5),
    S(700, 330, 120, 120, 'ellipse', OR, id='mdot', radius=0, anim='pop'),
    T(860, 330, 900, 300, '다음 장으로 넘기면(→)<br>왼쪽 남색 카드가 <b>화면 가득 커지고</b>,<br>주황 동그라미가 <b>오른쪽 위로 이동</b>합니다.', 34, INK, 500, lh=1.6, anim='fade'),
    T(110, 700, 1700, 120, '만드는 법: 장을 [복제] → 복제한 장에서 요소의 자리 · 크기만 바꿈(id 가 같아 이어짐) → 뒤 장의 장 넘김을 T8 로', 28, MUTED, 600, lh=1.5, anim='fade')],
    '[시간] 30초 · 클릭 없음\n다음 장으로 넘기면 모핑이 보입니다. 같은 id(mcard · mdot)를 가진 요소가 자리와 크기를 바꾸며 이어집니다.', time='30초'))
slides.append(slide('morph2', 10, 'T8 · 모핑 견본 ②', '카드가 커지며 다음 내용으로', [
    S(110, 250, 1700, 700, 'round', NAVY, id='mcard', radius=28),
    T(170, 290, 1200, 70, '현장지휘 4단계', 48, WHITE, 800, id='mcap'),
    T(170, 380, 1400, 80, '상황 판단 → 목표 → 전략 → 전술', 36, '#C9D3E3', 500, id='mcd'),
    S(1650, 280, 120, 120, 'ellipse', OR, id='mdot', radius=0),
    T(170, 520, 1560, 380, '쓰는 곳<br>· 목차 칸 하나가 커지며 그 챕터 표지로<br>· 지도 한 곳이 확대되며 상세 장으로<br>· 숫자 카드가 커지며 그 숫자의 근거 표로', 32, WHITE, 500, lh=1.6, anim='fade', delay=0.6)],
    '[시간] 30초 · 클릭 없음\n앞 장의 카드가 그대로 커졌습니다. 「확대해서 자세히」를 보여 줄 때 가장 효과가 큰 장 넘김입니다.', time='30초'))

# 11 B + F 어두운 장
fxd = [dict(t='glow', x=60.6, y=26, r=9, c='fire', a=0.9, s=1.0), dict(t='glow', x=39.4, y=49, r=7, c='fire', a=0.9, s=1.3, d=0.4),
       dict(t='glow', x=88, y=30, r=6, c='fire', a=0.8, s=0.9, d=0.2), dict(t='smoke', x=44, y=10, r=22, a=0.5, s=0.6),
       dict(t='embers', x=58, y=30, r=30, c='fire', n=26, a=0.8), dict(t='beacon', x=4.6, y=83.8, r=1.6, c='red', a=0.95, s=0.8),
       dict(t='beacon', x=91.4, y=83.2, r=1.6, c='blue', a=0.95, s=0.7, d=0.3), dict(t='sweep', d=1.2, a=0.35), dict(t='rain', a=0.25)]
lab = lambda x, y, w, t: T(x, y, w, 44, t, 24, WHITE, 800, fill='rgba(11,27,51,.82)', radius=10, pad=10, valign='middle', anim='fade', delay=0.8)
slides.append(slide('fxdark', 11, 'B · F  어두운 장', '그림이 살아 움직이게 — 사진 위 효과', [
    lab(1190, 300, 300, 'F2 glow 불빛 일렁임'), lab(700, 470, 230, 'F4 embers 불티'), lab(420, 250, 220, 'F3 smoke 연기'),
    lab(110, 820, 240, 'F1 beacon 경광등'), lab(1500, 820, 300, 'F1 beacon (파랑)'),
    T(110, 900, 1700, 90, '<b>B1 zoom-in</b> 배경이 천천히 다가감 · <b>F6 sweep</b> 빛줄기 한 번 · <b>F5 rain</b> 비<br>B 는 6가지: B1 다가가기 · B2 물러나기 · B3 왼쪽 · B4 오른쪽 · B5 위로 · B6 아래로 (speed · amt 로 빠르기 · 크기)', 24, WHITE, 600, lh=1.5,
      fill='rgba(11,27,51,.86)', radius=12, pad=18, anim='rise', delay=1.0)],
    '[시간] 1분 · 클릭 없음\n사진 속 실제 불빛 · 연기 · 차량 자리에 효과를 얹었습니다(발표 화면에서만 움직임). 효과는 그림의 실제 자리와 맞아야 자연스럽습니다.\n[JSON] 장 bg.motion(zoom-in …) · speed · amt, bg.fx: beacon · glow · smoke · embers · rain · sweep (x · y · r = %, c = red · blue · amber · fire · white)\n[그림] drone-fire-wide.jpg(이 저장소의 예시 생성 그림)',
    bg=dict(src='media/drone-fire-wide.jpg', tone='bottom', dim=0.35, motion='zoom-in', speed=1, amt=0.6, fx=fxd), dark=True,
    pre=[S(0, 40, 1920, 200, 'rect', 'rgba(11,27,51,.78)', radius=0, anim='fade', dur=0.5), S(0, 996, 1920, 84, 'rect', 'rgba(11,27,51,.82)', radius=0, anim='fade', dur=0.5)]))

# 12 F 밝은 장
fxl = [dict(t='aura', x=20, y=40, r=22, c='orange', a=0.6, s=0.6), dict(t='aura', x=50, y=40, r=22, c='sky', a=0.6, s=0.5),
       dict(t='ring', x=80, y=40, r=10, c='orange', a=0.7, s=0.7), dict(t='dots', x=20, y=78, r=12, c='navy', a=0.6),
       dict(t='orbit', x=50, y=76, r=14, c='sky', a=0.7, s=0.6), dict(t='dust', x=80, y=76, r=18, c='navy', n=16, a=0.6),
       dict(t='flow', y=86, r=12, c='navy', a=0.45), dict(t='shine', a=0.5, d=0.8)]
els = []
L = [('F7', 'aura', '은은한 색 번짐', 20, 40), ('F7', 'aura (하늘)', '두 색을 대각선으로', 50, 40), ('F8', 'ring', '퍼지는 가는 고리 — 강조 자리', 80, 40),
     ('F9', 'dots', '점 격자 — 빈 구석 채움', 20, 76), ('F11', 'orbit', '도는 계측 고리 — 드론 · 레이더', 50, 76), ('F12', 'dust', '떠다니는 미세 입자', 80, 76)]
for c, n, d, px, py in L:
    x = round(px / 100 * 1920) - 230; y = round(py / 100 * 1080) - 70
    els += [T(x, y, 460, 44, c + '  ' + n, 30, OR, 800, align='center', font='mono', anim='fade'), T(x, y + 50, 460, 40, d, 24, NAVY, 600, align='center', anim='fade')]
els.append(T(110, 945, 1700, 44, '<b>F10 flow</b> 아래쪽 흐르는 띠 · <b>F13 shine</b> 가끔 지나가는 빛 — 모두 글 뒤에서 아주 옅게', 24, INK, 600, anim='fade'))
slides.append(slide('fxlight', 12, 'F · 밝은 장', '흰 바탕을 지루하지 않게', els,
                    '[시간] 1분 · 클릭 없음\n밝은 장 기본 조합: 옅은 배경 그림 + aura 2개 + dots + flow(아래 띠) + orbit + dust + shine — 장마다 자리를 바꿔 얹습니다(이 견본은 보이게 진하게 놓음, 실제 교안은 a 0.3~0.5).\n[JSON] bg.fx t: aura · ring · dots · flow · orbit · dust · shine, c: navy · orange · sky',
                    bg=dict(src='media/drone2nd-white-bg.jpg', tone='none', dim=0, motion='none', fx=fxl)))

# 13 F 표지급 (드론 지정 보고 표지와 같은 판)
cov = dict(src='media/dronecenter-v-cover.mp4', poster='media/dronecenter-v-cover.jpg', vkb=True, dim=0, tone='none', motion='zoom-out', speed=1.0, amt=0.8, px=72, py=50, fx=[
    dict(t='sweep', d=0.6, a=0.3), dict(t='glint', x=76, y=87, r=48, h=24, n=44, c='amber', a=0.9), dict(t='glint', x=92.5, y=67, r=15, h=12, n=26, c='amber', k='dot', a=0.75),
    dict(t='beacon', x=94.3, y=61, r=1.4, c='red', a=0.9, s=0.6), dict(t='orbit', x=71.9, y=47.7, r=30, c='sky', a=0.55, s=0.5),
    dict(t='layer', src='media/dronecenter-drone-d.png', x=71.745, y=45.185, r=50.052, ar=2.9121, ax=14, ay=-26, az=1.35, d=0.2, s=1, fx=[
        dict(t='beam', x=49.4, y=94, r=32, h=66, c='white', a=1, s=1), dict(t='beacon', x=18.9, y=46.4, r=3.2, c='amber', a=0.9, s=0.9),
        dict(t='beacon', x=77.3, y=37, r=3.2, c='amber', a=0.9, s=0.9, d=0.3), dict(t='glow', x=50, y=83, r=4, c='fire', a=0.9, s=1.4)]),
    dict(t='scan', x=71.9, y=47.7, r=16.7, h=27, c='orange', a=0.8, d=3.8, s=0.9)])
slides.append(slide('fxcover', 13, 'F · 표지급', '오려 낸 물체가 날아 들어오는 표지', [
    T(110, 250, 640, 660, '<b style="color:#FFB68A">F14 layer</b><br>그림에서 오려 낸 물체(투명 PNG)가 날아 들어와 제자리 비행<br><br><b style="color:#FFB68A">F15 beam</b>  흔들리는 탐색등<br><b style="color:#FFB68A">F16 glint</b>  도시 불빛 · 물결 반짝임<br><b style="color:#FFB68A">F17 scan</b>  위→아래 조준선<br><br>준비물: 물체를 지운 배경 + 오려 낸 PNG', 30, WHITE, 500, lh=1.5,
      fill='rgba(11,27,51,.84)', radius=16, pad=30, anim='left', dur=0.8, delay=0.4)],
    '[시간] 1분 · 클릭 없음\n「드론 전문교육기관 지정 보고」 표지와 같은 판입니다. 표지 · 챕터 표지처럼 한 교안에 한두 장만 씁니다.\n[JSON] bg.fx layer { src(투명 PNG), x · y(가운데 %), r(너비 %), ar(가로세로비), ax · ay · az(날아 들어올 출발), fx(층 위 효과) } · beam · glint(k = line · dot) · scan\n[준비] 배경 그림에서 물체를 지운 판과 오려 낸 PNG 두 장이 필요 — Claude 가 만들어 드림(그림을 주시면)',
    bg=cov, dark=True))

# 14 N 숫자
els = []
NUMS = [('N1', '46', '%', '심정지 생존 퇴원율 견본'), ('N1', '1,200', '명', '연간 교육 인원 견본'), ('N1', '4.6', '점', '만족도 견본')]
for i, (c, v, u, d) in enumerate(NUMS):
    x, y, w, h = grid(3, 1, top=250, bottom=560)[i]
    m = dict(step=i + 1, anim='rise')
    els += [S(x, y, w, h, 'round', CARD, stroke=LINE, sw=2, **m), T(x + 30, y + 24, 120, 44, c, 28, OR, 800, font='mono', **m),
            T(x + 30, y + 80, w - 60, 130, '<span data-count="%s">%s</span><span style="font-size:48px"> %s</span>' % (v, v, u), 100, NAVY, 800, **m),
            T(x + 30, y + 220, w - 60, 40, d, 24, MUTED, 500, **m)]
bars = [('교육 운영', 0.92), ('장비 확보', 0.64), ('교관 양성', 0.38)]
els += [T(110, 600, 900, 44, 'N2  진행 막대 — 막대가 왼쪽부터 차오름 (클릭 4)', 28, OR, 800, step=4, anim='fade')]
for i, (k, p) in enumerate(bars):
    y = 670 + i * 92
    els += [T(110, y, 260, 50, k, 28, NAVY, 700, step=4, anim='fade', delay=i * 0.15),
            S(380, y + 10, 1200, 30, 'round', '#E4E9F2', radius=15, step=4, anim='fade', delay=i * 0.15),
            S(380, y + 10, round(1200 * p), 30, 'round', OR if i == 0 else SKY, radius=15, step=4, anim='wipe', dur=1.0, delay=0.2 + i * 0.15),
            T(1600, y, 210, 50, '<span data-count="%d">%d</span>%%' % (p * 100, p * 100), 32, NAVY, 800, align='right', step=4, anim='fade', delay=0.2 + i * 0.15)]
slides.append(slide('num', 14, 'N · 숫자', '숫자는 0에서 올라가며', els,
                    '[시간] 1분 · 클릭 4번\n[클릭 1~3] N1 숫자 카운트(0 → 값, 쉼표 · 소수 그대로) [클릭 4] N2 진행 막대가 차오르고 끝 숫자도 셈.\n숫자는 모두 견본입니다. 연도 · 날짜 · 문서번호에는 카운트를 쓰지 않습니다.\n[JSON] 글 안 <span data-count="46">46</span> · 막대 = 도형(round) + anim wipe'))

# 15 N 그래프
q = grid(2, 2, top=240, bottom=990, gap=30)
els = []
def qbox(i, code, name, step):
    x, y, w, h = q[i]
    return [S(x, y, w, h, 'round', CARD, stroke=LINE, sw=2, anim='fade'), T(x + 26, y + 18, 110, 40, code, 28, OR, 800, font='mono', anim='fade'),
            T(x + 130, y + 18, w - 160, 40, name, 28, NAVY, 800, anim='fade'), T(x + w - 230, y + 18, 200, 40, '클릭 %d' % step, 24, MUTED, 600, align='right', anim='fade')]
x, y, w, h = q[0]; els += qbox(0, 'N3', '막대 그래프 — 닦아내기', 1)
els.append(dict(id=nid(), type='chart', x=x + 30, y=y + 70, w=w - 60, h=h - 90, kind='bar', data=[['2023', 820], ['2024', 960], ['2025', 1080], ['2026', 1200]], unit='명', values=True, fs=24, color='accent', step=1, anim='wipe', dur=1.2))
x, y, w, h = q[1]; els += qbox(1, 'N4', '꺾은선 — 선이 그려지듯', 2)
els.append(dict(id=nid(), type='chart', x=x + 30, y=y + 70, w=w - 60, h=h - 90, kind='line', data=[['1월', 12], ['3월', 18], ['5월', 15], ['7월', 26], ['9월', 31], ['11월', 38]], values=True, fs=24, color='accent', step=2, anim='wipe', dur=1.6))
x, y, w, h = q[2]; els += qbox(2, 'N5', '도넛 — 튀어나오기 + 가운데 숫자', 3)
els += [dict(id=nid(), type='chart', x=x + 30, y=y + 70, w=w - 60, h=h - 90, kind='donut', data=[['완료', 62], ['진행', 25], ['예정', 13]], pct=True, fs=24, color='accent', step=3, anim='pop', dur=0.9)]
x, y, w, h = q[3]; els += qbox(3, 'N6', '막대 하나씩 — 도형으로 그림', 4)
vals = [('1단계', 0.35), ('2단계', 0.55), ('3단계', 0.78), ('목표', 1.0)]
bw = 120; gap = (w - 80 - bw * 4) / 3; base = y + h - 70
for i, (k, p) in enumerate(vals):
    bx = round(x + 40 + i * (bw + gap)); bh = round((h - 170) * p)
    els += [S(bx, base - bh, bw, bh, 'rect', OR if k == '목표' else SKY, radius=8, step=4, anim='rise', dur=0.6, delay=round(i * 0.25, 2)),
            T(bx - 20, base + 8, bw + 40, 40, k, 24, NAVY, 700, align='center', step=4, anim='fade', delay=round(i * 0.25, 2))]
slides.append(slide('chart', 15, 'N · 그래프', '그래프는 그려지듯이', els,
                    '[시간] 1분 30초 · 클릭 4번\n[클릭 1] N3 막대 그래프 닦아내기 [클릭 2] N4 꺾은선이 왼쪽부터 그려지듯 [클릭 3] N5 도넛 튀어나오기 [클릭 4] N6 막대를 도형으로 그려 하나씩 떠오르게(가장 자연스러운 「막대가 차례로」)\n숫자는 모두 견본입니다.\n[JSON] chart { kind: bar · hbar · line · pie · donut, data [[항목, 값]], unit, values, pct } + anim'))

# 16 S 글자
q = grid(3, 2, gap=30)
els = []
SS = [('S1', '글자마다 (A11)', T(0, 0, 0, 0, '선착대가 판을 짠다', 44, NAVY, 800, anim='chars', dur=1.0, step=1)),
      ('S2', '금속 글자 — 금', T(0, 0, 0, 0, '최우수 교관', 52, NAVY, 800, metal='gold', fill=NAVY, radius=18, anim='zoom', step=2)),
      ('S3', '금속 글자 — 은', T(0, 0, 0, 0, '2위 · 우수', 52, NAVY, 800, metal='silver', fill=NAVY, radius=18, anim='zoom', step=3)),
      ('S4', '명조 큰 제목', T(0, 0, 0, 0, '현장은 기다리지 않는다', 44, NAVY, 800, font='serif', anim='blur', step=4)),
      ('S5', '형광 + 빛나기', T(0, 0, 0, 0, '골든타임은 <mark>4분</mark>', 44, NAVY, 800, anim='rise', step=5, emph='glow')),
      ('S6', '강조색 한 낱말', T(0, 0, 0, 0, '안전이 <span style="color:#E8590C">먼저</span>다', 44, NAVY, 800, anim='rise', step=6))]
for i, (c, n, smp) in enumerate(SS):
    x, y, w, h = q[i]
    els += [S(x, y, w, h, 'round', CARD, stroke=LINE, sw=2, anim='fade'), T(x + 30, y + 24, 120, 44, c, 30, OR, 800, font='mono', anim='fade'),
            T(x + 140, y + 24, w - 170, 44, n, 28, NAVY, 800, anim='fade')]
    smp.update(x=x + 30, y=y + 120, w=w - 60, h=h - 150, align='center', valign='middle'); els.append(smp)
slides.append(slide('type', 16, 'S · 글자', '글자 자체로 무게를 줌', els,
                    '[시간] 1분 · 클릭 6번\n[클릭 1~6] S1 → S6. S2 · S3 금속 글자는 발표 화면에서 빛이 천천히 흐릅니다(시상 · 수료 · 표지에만).\n[JSON] text 의 metal(gold · silver) · font(serif — 교안 fonts 에 Noto Serif KR) · <mark> · <span style="color">'))

# 17 C 레시피 목록
C = [('C1', '시네마틱 표지', '배경 B1 + F7 aura 2 + F11 orbit + 제목 A11 + 선 A8 (1장 표지)'), ('C2', '결론 먼저', '제목 A9 → 결론 카드 A1 → 핵심 숫자 N1 + E3 한 번'),
     ('C3', '현재 → 개선', '왼쪽 현재 A4, 클릭에 X2 로 떨어지고 오른쪽 개선 A7 (X4 교체)'), ('C4', '단계 흐름', '단계 카드 A4 차례로 + 사이 화살표 A8 닦아내기'),
     ('C5', '질문 → 정답 공개', '질문 장 A9 → 클릭에 정답 A7 + 숫자 N1 → E1'), ('C6', '스포트라이트', '카드 여럿 중 고른 하나만 남기고 X1 → 남은 것 E3'),
     ('C7', '확대해서 자세히', '앞 장 요소를 복제 → 다음 장에서 크게 (T8 모핑)'), ('C8', '현장 사진 브리핑', '사진 B1 + 실제 불빛 F1 · F2 + 글은 어두운 면에 A1')]
els = []
for i, (c, n, d) in enumerate(C):
    x, y, w, h = grid(2, 4, gap=26)[i]
    els += [S(x, y, w, h, 'round', CARD, stroke=LINE, sw=2, anim='rise', delay=round(i * 0.06, 2)),
            T(x + 26, y + 22, 100, 44, c, 32, OR, 800, font='mono', anim='fade', delay=round(i * 0.06, 2)),
            T(x + 130, y + 20, w - 160, 48, n, 32, NAVY, 800, anim='fade', delay=round(i * 0.06, 2)),
            T(x + 130, y + 74, w - 160, 80, d, 24, MUTED, 500, lh=1.45, anim='fade', delay=round(i * 0.06, 2))]
slides.append(slide('recipe', 17, 'C · 조합 레시피', '자주 쓰는 묶음 8가지', els,
                    '[시간] 1분 · 클릭 없음\n레시피 코드 하나로 여러 효과를 한꺼번에 넣습니다. 예) 「6장 C2」 → 제목 흐림→선명, 결론 카드 떠오르기, 숫자 카운트, 숫자 한 번 빛나기.'))

# 18 C5 · C6 견본
els = [T(110, 250, 820, 44, 'C5  질문 → 정답 공개', 30, OR, 800, anim='fade'),
       T(110, 310, 820, 160, '심정지 후 뇌 손상이 시작되기까지<br>걸리는 시간은?', 42, NAVY, 800, lh=1.35, anim='blur'),
       S(110, 500, 820, 300, 'round', NAVY, step=1, anim='pop', radius=26),
       T(150, 540, 740, 200, '약 <span data-count="4">4</span>분', 120, WHITE, 800, align='center', valign='middle', step=1, anim='pop', emph='pulse', emphAt=2),
       T(110, 820, 820, 80, '클릭 1 → 정답 A7 + N1 · 클릭 2 → E1 두근<br>(견본 문구 — 실제 교안에는 근거 확인 후)', 24, MUTED, 600, lh=1.4, anim='fade'),
       T(990, 250, 820, 44, 'C6  스포트라이트', 30, OR, 800, anim='fade')]
for i, (t, keep) in enumerate([('상황 판단', False), ('목표 설정', True), ('전략 수립', False)]):
    y = 320 + i * 170
    m = dict(anim='rise', delay=i * 0.1)
    if not keep: m.update(exit=3, exitAnim='fade')
    else: m.update(emph='glow', emphAt=4)
    els += [S(990, y, 820, 140, 'round', PALE if not keep else '#FFF1E8', stroke=LINE if not keep else OR, sw=2 if not keep else 3, **m),
            T(1030, y + 40, 740, 60, '%d  %s' % (i + 1, t), 40, NAVY, 800, **m)]
els.append(T(990, 840, 820, 60, '클릭 3 → 나머지 X1 · 클릭 4 → 남은 카드 E3', 24, MUTED, 600, anim='fade'))
slides.append(slide('combo', 18, 'C · 조합 견본', '정답 공개 · 스포트라이트', els,
                    '[시간] 1분 30초 · 클릭 4번\n[클릭 1] 정답이 튀어나오며 숫자 셈 [클릭 2] 정답 두근 [클릭 3] 고른 카드만 남기고 사라짐 [클릭 4] 남은 카드 빛나기.\n「4분」은 견본 문구입니다 — 실제 교안에 넣을 때는 가이드라인으로 확인합니다.'))

# 19 아직 없는 효과
NO = [('경로 따라 움직이기', '선을 따라 이동(모션 패스) — 대피 동선 · 진입로'), ('아래에서 자라는 세로 막대', '지금은 N6(떠오르기)로 대신'),
      ('타자기 효과', '한 글자씩 커서와 함께 — 무전 · 지령 문구'), ('3D 회전 · 기울이기', '카드 · 기기 사진을 입체로'),
      ('지도 핀 떨어지기 + 파문', '출동 지점 · 후보지 표시'), ('소리 효과', '경보음 · 무전음 — 강의실 장비 확인 필요')]
els = []
for i, (t, d) in enumerate(NO):
    x, y, w, h = grid(2, 3, gap=28)[i]
    els += [S(x, y, w, h, 'round', CARD, stroke=LINE, sw=2, dash=6, anim='rise', delay=round(i * 0.06, 2)),
            T(x + 30, y + 26, w - 60, 48, t, 32, NAVY, 800, anim='fade', delay=round(i * 0.06, 2)),
            T(x + 30, y + 86, w - 60, 80, d, 26, MUTED, 500, anim='fade', delay=round(i * 0.06, 2))]
slides.append(slide('todo', 19, '아직 없는 효과', '말씀하시면 앱에 새로 넣을 수 있는 것', els,
                    '[시간] 30초 · 클릭 없음\n이 장의 효과들은 지금 TAESTEP 에 없습니다. 필요하면 「○○ 효과 넣어 줘」라고 하시면 앱에 기능을 더한 뒤 이 레퍼런스에 코드를 붙여 넣습니다.', time='30초'))

# 20 마무리
slides.append(slide('end', 20, '정리', '지시는 「장 · 요소 · 코드」 세 가지', [
    T(110, 260, 1700, 320, '「<b>3장</b> <b>숫자</b> <span style="color:#E8590C">N1</span>, 마지막 숫자 <span style="color:#E8590C">E3</span>」<br>「<b>표지</b> <span style="color:#E8590C">C1</span>, 나머지 장 넘김 <span style="color:#E8590C">T8</span>」<br>「<b>7장 사진</b>에 <span style="color:#E8590C">F1</span> 두 개, <span style="color:#E8590C">F3</span> 연기」', 44, NAVY, 700, lh=1.6, anim='rise', dur=0.8),
    S(110, 640, 1700, 2, 'rect', LINE, radius=0, anim='wipe'),
    T(110, 670, 1700, 260, '· 빠르기 · 클릭 순서를 말하지 않으면 이 레퍼런스의 기본값으로 넣음<br>· 효과를 넣은 뒤 컴퓨터 · 노트북 · 휴대폰 화면에서 확인하고 보고함<br>· 코드 표: 저장소 docs/TAESTEP-모션-레퍼런스.md', 30, INK, 500, lh=1.6, anim='fade', delay=0.4)],
    '[시간] 30초 · 클릭 없음\n장 번호 · 요소 · 코드만 말씀하시면 됩니다.', time='30초'))

assert len(slides) == TOTAL, len(slides)
deck = dict(app='taestep', v=1, id=ID, title=ID, subtitle='코드로 부르는 효과 사전 — 등장 · 강조 · 퇴장 · 장 넘김 · 배경 · 숫자 · 그래프 · 글자 · 조합',
            audience='교안 제작자(김태의) — 지시용 레퍼런스', minutes=20, theme='paper', transition='fade', accent=OR,
            org='인천소방학교 지휘역량강화센터 지휘역량팀', footer='TAESTEP 모션 · 효과 레퍼런스', folder='레퍼런스', stagger=0,
            fonts=['Noto Serif KR'], slides=slides)
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
p = os.path.join(ROOT, 'taestep', 'decks', ID + '.json')
if os.path.exists(p):
    old = json.load(open(p, encoding='utf-8')); deck['created'] = old.get('created', now)
else:
    deck['created'] = now
deck['modified'] = now
json.dump(deck, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
ip = os.path.join(ROOT, 'taestep', 'decks', 'index.json')
raw = open(ip, encoding='utf-8').read(); ix = json.loads(raw)
item = dict(id=ID, title=ID, subtitle=deck['subtitle'], audience=deck['audience'], minutes=deck['minutes'], slides=len(slides), theme='paper', folder='레퍼런스', modified=now)
ix['items'] = [i for i in ix['items'] if i['id'] != ID] + [item]
json.dump(ix, open(ip, 'w', encoding='utf-8'), ensure_ascii=False, indent=1 if '\n ' in raw[:80] else None)
print(p, len(slides))
