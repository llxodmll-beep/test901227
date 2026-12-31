# 레퍼런스 056 「AI 문체」 — 패턴 11가지와 「내용이 바뀌는 길 여섯」을 표에서 「전 → 후가 클릭으로 바뀌는 줄」로
# (2026-12-31 사용자 지시 「예시 붙이기」) 교안 JSON 을 그 자리에서 고친다. 한 번만 돌린다. 예문 · 낱말은 표에 있던 그대로다.
import json, glob, sys, re

P = glob.glob('taestep/decks/레퍼런스 056*.json')[0]
D = json.load(open(P, encoding='utf-8'))
S = {s['id']: s for s in D['slides']}
if any(e['id'].startswith('x-') for s in D['slides'] for e in s['els']):
    sys.exit('이미 고쳐져 있습니다 — 다시 돌리지 않습니다')

NAVY, ORG, MUTE, LINE = '#0B1B33', '#E8590C', '#4A5A75', '#B8C2D3'
FIX, BAD = '#BA3E0C', '#C0392B'
n = [0]


def nid(k):
    n[0] += 1
    return 'x-%s-%02d' % (k, n[0])


def shp(k, x, y, w, h, fill, html='', fs=24, color='#FFFFFF', **kw):
    e = {'id': nid(k), 'type': 'shape', 'shape': 'round', 'x': x, 'y': y, 'w': w, 'h': h, 'fill': fill, 'radius': kw.pop('radius', 12), 'html': html, 'fs': fs, 'color': color, 'weight': 800, 'anim': kw.pop('anim', 'fade'), 'dur': 0.4}
    e.update(kw)
    return e


def txt(k, x, y, w, h, html, fs, color, weight, **kw):
    e = {'id': nid(k), 'type': 'text', 'x': x, 'y': y, 'w': w, 'h': h, 'html': html, 'fs': fs, 'color': color, 'weight': weight, 'align': 'left', 'lh': 1.2, 'valign': 'middle', 'anim': kw.pop('anim', 'fade'), 'dur': kw.pop('dur', 0.4)}
    e.update(kw)
    return e


def m(s):   # 고칠 곳(형광펜)
    return '<mark>%s</mark>' % s


def f(s, c=FIX):   # 고친 곳 · 바뀐 곳(색)
    return '<span style="color:%s">%s</span>' % (c, s)


def rows(key, data, rowh, pitch, tags, fs1, fs2, badc=None, tagw=76):
    sl = S[key]
    tb = next(e for e in sl['els'] if e['type'] == 'table')
    assert [r[0] for r in tb['rows'][1:]] == [r[0] for r in data], key   # 패턴 이름은 표 그대로
    i0 = sl['els'].index(tb)
    last = len(data) + 1
    for e in sl['els']:
        if e.get('step') == 2:
            e['step'] = last
    out = []
    for i, (name, before, after) in enumerate(data):
        y = 246 + pitch * i; k = i + 1; dl = round(0.08 * i, 2)
        half = rowh // 2; th = min(40, half - 8); tx = 478 + tagw + 18
        out += [shp(key, 110, y, 330, rowh, NAVY, name, fs=fs1 + 1, delay=dl, anim='rise'),
                shp(key, 458, y, 1352, rowh, '#FFFFFF', stroke=LINE, sw=2, delay=dl, rd=0),
                shp(key, 478, y + (half - th) // 2 + 2, tagw, th, '#E3E8F0', tags[0], fs=24, color=MUTE, radius=6, delay=dl, rd=0, pad=0),
                txt(key, tx, y + 2, 1794 - tx, half - 2, before, fs1, MUTE, 600, delay=dl, emph='mark', emphAt=k),
                shp(key, 478, y + half + (half - th) // 2 - 2, tagw, th, badc or ORG, tags[1], fs=24, radius=6, step=k, delay=0.45, rd=0, pad=0),
                txt(key, tx, y + half - 2, 1794 - tx, half - 2, after, fs2, NAVY, 800, step=k, anim='rise', dur=0.45, delay=0.55)]
    sl['els'][i0:i0 + 1] = out
    return last


P1 = [('뜻을 흐리는 비유', m('넘지 말아야 할 선') + ' 다섯 가지를 모았습니다', f('지킬 사항') + ' 다섯 가지를 모았습니다'),
      ('대상을 사람처럼', '출동 기록 데이터가 지연의 원인을 ' + m('말해 줍니다'), '출동 기록 데이터에 지연의 원인이 ' + f('나타납니다')),
      ('의의를 부풀리는 맺음말', '현장 대응에 ' + m('시사하는 바가 큽니다'), '현장 대응에 ' + f('참고할 점이 많습니다')),
      ('겹친 완곡', '줄어들 ' + m('가능성이 있을 수 있는 것으로') + ' 보입니다', '줄어들 ' + f('것으로') + ' 보입니다')]
P2 = [('앞 문장을 다시 설명', m('이 문장은') + ' 탐지, 확인, 승인을 서로 다른 상태로 ' + m('다루자는 뜻입니다'), '탐지, 확인, 승인은 서로 다른 상태로 ' + f('구분합니다')),
      ('‘A가 아니라 B’ 반복(두 번 이상)', '단순한 집계가 아니라 업무 기록입니다. ' + m('참고 자료가 아니라 보고의 근거입니다'), '단순한 집계가 아니라 업무 기록입니다. ' + f('보고할 때 근거로 사용합니다')),
      ('같은 접속사 반복(세 번 이상)', m('또한') + ' 확인합니다. ' + m('또한') + ' 보냅니다. ' + m('또한') + ' 기록을 남깁니다', f('확인하고') + ' 담당자에게 보냅니다. ' + f('기록도') + ' 남깁니다'),
      ('고르게 짧은 문장', m('작성합니다. 숫자를 봅니다. 출처를 답니다. 제출합니다'), f('작성한 뒤') + ' 숫자를 ' + f('확인하고') + ' 출처를 ' + f('달아') + ' 제출합니다')]
P3 = [('한 문장에 몰아 쓴 내용', '130자를 넘는 한 문장(조건 · 이유 · 방법이 ' + m('한꺼번에') + ')', f('세 문장으로') + ' — 할 일 / 이유 / 방법'),
      ('번역투', '화재 조사' + m('에 있어서') + ' 현장 사진은 중요한 ' + m('의미를 가지고 있습니다'), '화재 조사' + f('에서') + ' 현장 사진은 ' + f('중요합니다')),
      ('겹친 피동', '점검 결과는 매달 본부에 ' + m('보고되어집니다'), '점검 결과는 매달 본부에 ' + f('보고됩니다'))]
SIX = [('없던 사실이 생김', '관내 소화전 점검을 마쳤습니다', '관내 소화전 ' + f('128곳의', BAD) + ' 점검을 ' + f('모두', BAD) + ' 마쳤습니다'),
       ('의무 · 가능 표현이 바뀜', '문자로 ' + m('알릴 수 있습니다'), '문자로 ' + f('알리면 됩니다', BAD)),
       ('조건이 빠짐', m('한 쪽짜리') + ' 표로 정리해 ' + m('모든 조원이 확인합니다'), '점검 기준을 표로 ' + f('정리합니다', BAD)),
       ('부정어가 빠짐', '예산이 ' + m('확보되지 않으면') + ' 올해는 ' + m('교체하지 않습니다'), '올해 장비 ' + f('교체 예정', BAD)),
       ('짧게만 잘림', '작성한 뒤 숫자를 확인하고 출처를 달아 제출합니다', f('작성합니다. 확인합니다. 답니다. 제출합니다', BAD)),
       ('필요한 낱말까지 막힘', m('추락 방지용 안전망') + '을 설치합니다', f('추락을 막는 그물', BAD) + '을 설치합니다')]

for key, data in (('p1', P1), ('p2', P2)):
    last = rows(key, data, 128, 144, ('전', '후'), 27, 29)
for e in S['p2']['els']:     # 둘째 줄 이름이 길다
    if e.get('html', '').startswith('‘A가 아니라 B’'):
        e['fs'] = 26
rows('p3', P3, 176, 192, ('전', '후'), 28, 30)
rows('six', SIX, 88, 94, ('원문', '수정'), 25, 26, badc=BAD, tagw=92)

NOTE = {
    'p1': '[클릭] 장이 열리면 수정 전 문장 넷이 보인다. 1~4 = 한 줄씩 — 고칠 곳에 형광펜이 칠해지고 그 아래에 수정 후 문장이 나온다(고친 낱말은 색). 5 시킬 말 · 결론 띠.',
    'p2': '[클릭] 장이 열리면 수정 전 문장 넷. 1~4 = 한 줄씩 형광펜 → 수정 후. 5 시킬 말 · 결론 띠.',
    'p3': '[클릭] 장이 열리면 수정 전 문장 셋. 1~3 = 한 줄씩 형광펜 → 수정 후. 4 시킬 말 · 결론 띠.',
    'six': '[클릭] 장이 열리면 원문 여섯 줄. 1~6 = 한 줄씩 — 원문에서 사라질 말에 형광펜, 아래에 AI가 수정한 글(바뀐 곳은 붉은색). 7 시킬 말 · 결론 띠. 이 장은 「이렇게 고친다」가 아니라 「이렇게 틀어진다」를 보이는 장이다.',
}
for k, a in NOTE.items():
    s = S[k]
    s['notes'] = a + '\n[견본] 예문 · 패턴 이름은 표에 있던 그대로이고, 형광펜과 색으로 어디가 바뀌는지만 표시했다(표시한 자리는 우리 판단).\n' + re.sub(r'^\[클릭\][^\n]*\n?', '', s.get('notes') or '')

json.dump(D, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', sum(1 for s in D['slides'] for e in s['els'] if e['id'].startswith('x-')), '요소')
