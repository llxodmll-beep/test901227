#!/usr/bin/env python3
"""소방안전관리자 60분 교안 — 밝은 판 견본 3장(표지 · 5장 · 21장). V3 를 읽기만 한다.
색: 스킨 「강습 과정」의 바탕 · 주황 + 「종이와 먹」의 먹색 글씨. 남색 · 회색 상자 · Bebas 숫자 없음. 쓰기: light_sample.py <훈련 영상 정지 화면 폴더(있을 때만 사진을 다시 자름)>"""
import json, copy, datetime, sys
from PIL import Image
V3 = '소방안전관리자 - 소방교육훈련과 소방계획서 (60분) V3'; NEW = '소방안전관리자 - 소방교육훈련과 소방계획서 (밝은 판 견본 3장)'
BG, INK, SUB, LINE, LINE2, ACC = '#F7F8FA', '#1D1F23', '#4B4E55', '#D4D6DA', '#8D9097', '#BA3E0C'
D = 'taestep/decks/'; M = 'taestep/media/'
if len(sys.argv) > 1:
    F = sys.argv[1]
    def cut(f, box, size, name): Image.open(f'{F}/{f}').convert('RGB').crop(box).resize(size, Image.LANCZOS).save(M + name, quality=90)
    cut('k8.6.png', (0, 146, 1920, 796), (1920, 650), 'fsm4-cover-jawi.jpg')
    P = (1290, 870)                                              # 860×580 의 1.5배
    for f, b, n in (('k3.5.png', (60, 260, 860, 800), 1), ('k8.6.png', (440, 140, 1418, 800), 2), ('k46.8.png', (670, 130, 1782, 880), 3), ('k14.5.png', (480, 150, 1444, 800), 4), ('k54.6.png', (560, 150, 1672, 900), 5)): cut(f, b, P, f'fsm4-hap-{n}.jpg')
v = json.load(open(D + V3 + '.json')); d = copy.deepcopy(v)
def T(i, x, y, w, h, html, fs=28, color=INK, weight=500, **kw): return dict(dict(id=i, type='text', x=x, y=y, w=w, h=h, step=0, html=html, fs=fs, color=color, weight=weight, align='left', lh=1.4, anim='rise', dur=0.6), **kw)
def R(i, x, y, w, h, fill=LINE, **kw): return dict(dict(id=i, type='shape', shape='rect', x=x, y=y, w=w, h=h, step=0, fill=fill, html='', fs=24, color=INK, radius=0, anim='wipe', dur=0.7), **kw)
def IMG(i, x, y, w, h, src, **kw): return dict(dict(id=i, type='image', x=x, y=y, w=w, h=h, step=0, src=src, fit='cover', radius=0, anim='fade', dur=0.8), **kw)
NAV = [('도입', 120, 60), ('1 훈련 개념', 236, 150), ('2 훈련 실제', 428, 150), ('3 계획 수립', 620, 150), ('4 계획서 작성', 812, 176), ('정리', 1030, 60)]
def nav(c, tail): return [R('nl', 120, 92, 1680, 1, anim='none', dur=0)] + [T(f'n{k}m', x, 48, w + 30, 40, t, 24, INK if k == c else '#62656C', 700 if k == c else 500, anim='none', rd=0) for k, (t, x, w) in enumerate(NAV)] + [R('nu', NAV[c][1], 89, NAV[c][2], 4, INK, anim='none'), T('ntail', 1230, 48, 570, 40, tail, 24, SUB, 500, align='right', anim='none')]
def head(t): return T('head', 120, 118, 1680, 88, t, 56, INK, 800, lh=1.25, ls=-0.03, delay=0.1)
def src(t): return T('src', 120, 948, 1680, 40, t, 24, SUB, 500, anim='fade', delay=0.3)
def tag(s, w=500, c=SUB): return f'<span style="font-weight:{w};color:{c}">{s}</span>'

# 1 표지 — 실제 훈련 사진을 전체 폭으로, 글은 사진에 얹지 않는다
a = copy.deepcopy(v['slides'][0])
a['els'] = [IMG('ph', 0, 0, 1920, 650, 'media/fsm4-cover-jawi.jpg', alt='흰 안전모와 노란 조끼를 입은 자위소방대원 두 사람이 소방호스로 불에 물을 쏘는 훈련 장면'),
    T('t1', 114, 706, 1500, 160, '소방교육훈련과 소방계획서', 122, INK, 800, lh=1.2, ls=-0.045, delay=.2),
    T('fl', 120, 872, 900, 60, '계획하고, 훈련하고, 고친다', 40, ACC, 700, delay=.4),
    T('mt', 120, 948, 1200, 44, '소방안전관리자 실무교육 · 60분 · 2차교재 제2편 · 제3편', 28, SUB, 500, delay=.5),
    T('cap', 1300, 664, 500, 40, '2024 계양구 긴급구조종합훈련', 24, SUB, 500, align='right', anim='fade', delay=.6)]

# 5 — 훈련한 날에서 두 기간이 함께 시작한다(30일 : 730일 = 69 : 1680)
b = copy.deepcopy(v['slides'][4]); W = 1680; m = round(W * 30 / 730)
b['els'] = nav(1, '실시 근거') + [head('훈련은 해마다, 기록은 2년'),
    T('a1', 104, 246, 760, 150, f'1{tag("회 이상", 700, INK).replace("font-weight", "font-size:46px;font-weight")}', 128, INK, 800, step=1, lh=1.15, ls=0),
    T('a2', 120, 398, 800, 52, '매년 소방훈련 · 교육 ' + tag('· 모든 급'), 34, INK, 700, step=1, delay=.1),
    R('av', 980, 262, 1, 186, LINE, step=2, anim='fade'),
    T('b1', 1024, 246, 760, 150, f'2{tag("회 범위", 700, INK).replace("font-weight", "font-size:36px;font-weight")}', 84, INK, 800, step=2, lh=1.75, ls=0),
    T('b2', 1030, 398, 780, 52, '소방본부장 · 소방서장이 요청하면 추가로', 34, INK, 700, step=2, delay=.1),
    R('day', 120, 540, 3, 376, INK, step=3, anim='fade'), T('dayt', 140, 520, 700, 44, '훈련 · 교육을 한 날', 28, SUB, 700, step=3, delay=.1),
    R('c0', 123, 584, m, 120, ACC, step=3, delay=.2), T('c1', 222, 576, 420, 136, f'30{tag("일 이내", 700, ACC).replace("font-weight", "font-size:46px;font-weight")}', 116, ACC, 800, step=3, delay=.35, lh=1.15, ls=0),
    T('c2', 650, 584, 1100, 120, '결과서를 소방본부장 · 소방서장에게 제출<br>' + tag('특급 · 1급만'), 34, INK, 700, step=3, delay=.45, valign='middle', lh=1.5),
    R('d0', 123, 756, W - 3, 40, '#6A6D74', step=4, dur=1.2), T('d1', 140, 806, 300, 104, f'2{tag("년", 700, INK).replace("font-weight", "font-size:40px;font-weight")}', 84, INK, 800, step=4, delay=.6, lh=1.2, ls=0),
    T('d2', 300, 806, 1100, 104, '결과 기록부 보관 ' + tag('· 2급 · 3급도 빠지지 않습니다'), 34, INK, 700, step=4, delay=.7, valign='middle'),
    src('근거 · 화재예방법 제37조 · 시행령 제38조 · 시행규칙 제36조 · 제37조 | 막대 길이는 실제 비율(30일 : 730일)')]

# 21 — 사진 자리는 하나, 클릭마다 바뀐다
c = copy.deepcopy(v['slides'][20])
c['els'] = nav(2, '합동소방훈련') + [head('소방차가 오기 전 세 단계는 우리가 합니다')]
G = [('발견 · 전파', '육성 전파 · 119 신고 · 비상벨 · 비상방송', '비상연락팀'), ('자체진화', '소화기와 옥내소화전으로 진화', '초기소화팀'), ('인명대피 · 구호', '비상구 개방 · 부상자 부축 · 응급조치', '피난유도팀 · 응급구조팀'), ('차단 · 반출 · 유도', '전기 · 가스 차단 · 서류 반출 · 소방차 유도', '방호안전팀 · 관할소방서'), ('소방활동 · 강평', '소방대 진압 · 이송 · 구조 · 집합 및 강평', '관할소방서')]
E = []
for k, (t, l, w) in enumerate(G):
    y = 236 + k * 124 + (0 if k < 3 else 16); st = k + 1
    E += [IMG(f'p{k}', 940, 236, 860, 580, f'media/fsm4-hap-{k + 1}.jpg', step=st, dur=.5, rd=0), R(f'l{k}', 120, y, 760, 1, INK if k == 3 else LINE, step=st)]
    E += [R(f'm{k}', 104, y + 14, 6, 96, ACC, step=st, anim='fade', dur=.3, **({'exit': st + 1, 'exitAnim': 'fade'} if k < 4 else {}))]
    E += [T(f'n{k}', 128, y + 10, 50, 54, str(k + 1), 40, INK, 800, step=st, lh=1.3), T(f't{k}', 180, y + 10, 330, 54, t, 36, INK, 700, step=st, lh=1.45, ls=-0.02), T(f'w{k}', 500, y + 14, 380, 48, w, 26, SUB, 700, step=st, align='right', lh=1.8), T(f'd{k}', 180, y + 64, 700, 46, l, 28, SUB, 500, step=st, delay=.1)]
E.sort(key=lambda e: 0 if e['type'] == 'image' else 1)
c['els'] += E + [T('pc', 940, 822, 860, 40, '사진 · 2024 계양구 긴급구조종합훈련의 비슷한 장면', 24, SUB, 500, align='right', anim='fade', step=1), R('z0', 120, 880, 1680, 1, LINE, anim='fade'),
    T('z1', 120, 890, 1680, 46, '<b>불시 소방훈련</b> · 병원 · 학교 · 노유자 시설 등은 소방서가 불시에 훈련할 수 있고, 계획서는 10일 전까지 통지됩니다', 28, INK, 500, anim='fade'),
    src('출처 · 교재 p.50~52 · 화재예방법 제37조 제4항, 시행령 제39조, 시행규칙 제36조 · 제38조')]
for s in (a, b, c):
    s['bg'] = {'fill': BG, 'off': True}; s['finish'] = 'plain'; s['stagger'] = 0; s['layout'] = 'free'; s['tr'] = 'fade'
    for k, e in enumerate(s['els']):
        if not e['id'].startswith('n') or s is not b: e.setdefault('rk', 0 if e['id'] in ('head', 'ntail') else k + 1)
a['bare'] = True
# 노트: 표지 그림이 바뀌어 어긋나는 말만 고친다
n = a['notes']; i = n.index('▶ [화면 보며]'); j = n.index('▶ [이어서]')
n = n[:i] + '▶ [화면 보며] 소방차가 오기 전입니다. 물을 쏘는 두 사람은 소방관이 아니라 자위소방대원입니다. (한 박자 쉼) 이 순간 무엇부터 하는지는 그날 정해지지 않습니다. 평소에 쓴 소방계획서, 그리고 그 계획대로 해 본 훈련이 정합니다.\n' + n[j:]
n = n.replace(' 이 방재실은 잠시 뒤에 다시 나옵니다. 그때는 여러분이 저 자리에 앉아 계실 겁니다.', '')
a['notes'] = n[:n.index('[그림]')] + '[그림] 2024 계양구 긴급구조종합훈련 드론 영상의 정지 화면(8.6초 · 영상 자막 「자위소방대 초기 진압」).\n[화면] 밝은 판 견본.'
d['slides'] = [a, b, c]
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
d.update(id=NEW, title='소방교육훈련과 소방계획서 (밝은 판 견본 3장)', theme='warm', accent=ACC, finish='plain', minutes=3, created=now, modified=now); d.pop('bg', None); d.pop('fonts', None)
open(D + NEW + '.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1)); print('ok', [max(e.get('step') or 0 for e in s['els']) for s in d['slides']])
