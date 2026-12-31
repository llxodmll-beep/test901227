# 레퍼런스 057 「업무별 프롬프트 16가지」 — 요청문 옆에 「받는 결과의 모양」 견본 붙이기
# (2026-12-31 사용자 지시 「예시 붙이기」) 교안 JSON 을 그 자리에서 고친다. 한 번만 돌린다.
# 견본 속 메모 · 문장 · 숫자는 모두 모양을 보이려고 지어낸 가상 자료다(화면에 「가상」이라고 적는다).
import json, glob, sys

P = glob.glob('taestep/decks/레퍼런스 057*.json')[0]
D = json.load(open(P, encoding='utf-8'))
S = {s['id']: s for s in D['slides']}
if any(e['id'].startswith('x-') for s in D['slides'] for e in s['els']):
    sys.exit('이미 견본이 붙어 있습니다 — 다시 돌리지 않습니다')

NAVY, ORG, MUTE, LINE, PALE = '#0B1B33', '#E8590C', '#4A5A75', '#B8C2D3', '#EEF2F8'
BAD, FIX = '#C0392B', '#BA3E0C'
n = [0]


def nid(k):
    n[0] += 1
    return 'x-%s-%02d' % (k, n[0])


def shp(k, x, y, w, h, fill, html='', fs=24, color='#FFFFFF', **kw):
    e = {'id': nid(k), 'type': 'shape', 'shape': 'round', 'x': x, 'y': y, 'w': w, 'h': h, 'fill': fill, 'radius': kw.pop('radius', 10), 'html': html, 'fs': fs, 'color': color, 'weight': 800, 'pad': 0, 'anim': kw.pop('anim', 'fade'), 'dur': 0.4, 'rd': 0}
    e.update(kw)
    return e


def txt(k, x, y, w, h, html, fs=24, color=NAVY, weight=600, **kw):
    e = {'id': nid(k), 'type': 'text', 'x': x, 'y': y, 'w': w, 'h': h, 'html': html, 'fs': fs, 'color': color, 'weight': weight, 'align': 'left', 'lh': 1.25, 'valign': 'middle', 'anim': kw.pop('anim', 'fade'), 'dur': 0.4}
    e.update(kw)
    return e


def shrink(key, extra, tail):
    """카드 넷을 위로 줄이고(글은 그대로, 빈 줄만 뺌) 아래에 견본 띠를 넣는다. 견본 = 새 클릭 하나."""
    s = S[key]
    last = max(e.get('step') or 0 for e in s['els'])
    for e in s['els']:
        if e.get('step') == last:
            e['step'] = last + 1
        if e['type'] == 'shape' and e.get('h') == 560:
            e['h'] = 330
        elif e['type'] == 'text' and e.get('h') == 64 and e.get('y') == 264:
            e.update(y=256, h=54, fs=32)
        elif e['type'] == 'text' and e.get('h') == 432:
            e.update(y=312, h=254, fs=25, lh=1.3, html=e['html'].replace('<br><br>', '<br>'))
    k = s['els'].index(next(e for e in s['els'] if e.get('html') == '시킬 말'))
    for e in extra:
        e['step'] = last
    s['els'][k:k] = extra
    s['notes'] = tail + '\n' + (s.get('notes') or '').replace('5 결론 띠', '5 견본, 6 결론 띠')


def cell(k, x, y, w, h, html, head=False, **kw):
    if head:
        return txt(k, x, y, w, h, html, fs=24, color='#FFFFFF', weight=800, fill=NAVY, pad=12, rd=0, **kw)
    return txt(k, x, y, w, h, html, fs=24, color=NAVY, weight=600, fill='#FFFFFF', stroke=LINE, sw=1, pad=12, lh=1.2, **kw)


# ── 11장 회의 메모: 메모 두 문장 → 할 일 표 두 줄 ──
ex = [shp('memo', 110, 592, 380, 44, ORG, '받은 메모 · 가상', fs=24, radius=8),
      txt('memo', 110, 644, 380, 162, '“배치도는 김 주임이 고쳐 주세요.”<br>“장비 점검은 다음 주까지 끝냅시다.”', fs=24, color=NAVY, weight=600, fill='#FDEBDD', pad=16, lh=1.4, radius=10),
      txt('memo', 496, 680, 44, 60, '→', fs=34, color=ORG, weight=800, align='center', rd=0)]
X = [548, 808, 988, 1288]
W = [260, 180, 300, 522]
rows = [('작업', '담당', '기한', '근거 문장'),
        ('배치도 수정', '김 주임', '<span style="color:%s">명시 안 됨</span>' % BAD, '“배치도는 김 주임이 고쳐 주세요.”'),
        ('장비 점검', '<span style="color:%s">명시 안 됨</span>' % BAD, '다음 주까지<br>(회의일 기준 확인 필요)', '“장비 점검은 다음 주까지 끝냅시다.”')]
ys = [592, 644, 722]
hs = [52, 78, 84]
for r, row in enumerate(rows):
    for c, v in enumerate(row):
        ex.append(cell('memo', X[c], ys[r], W[c], hs[r], v, head=(r == 0), delay=round(0.25 + 0.12 * r, 2)))
shrink('memo', ex, '[견본] 아래 띠는 「받는 결과의 모양」을 보이려고 우리가 지어낸 가상 메모 두 문장과 할 일 표다. 첫 줄은 기한이 메모에 없어 「명시 안 됨」, 둘째 줄은 담당이 없어 「명시 안 됨」이고 「다음 주까지」는 원문 그대로 + (회의일 기준 확인 필요) — 왼쪽 위 카드의 규칙 그대로다. 우리 회의록에서는 「명시 안 됨」 대신 「미정」을 쓴다.')

# ── 14장 민원 답변: 확정해 버린 문장 ↔ 확인 절차를 안내한 문장 ──
ex = [shp('civil', 110, 592, 300, 214, NAVY, '민원 요지 · 가상<br><span style="font-weight:600">“소화전 앞 주차 차량을<br>단속해 주세요”</span>', fs=24, lh=1.4),
      shp('civil', 428, 592, 1382, 100, '#FFFFFF', stroke=LINE, sw=2),
      shp('civil', 446, 622, 150, 40, BAD, '쓰지 않음', fs=24, radius=6),
      txt('civil', 614, 596, 1180, 92, '“해당 차량에 <span style="color:%s">과태료를 부과하겠습니다</span>. <span style="color:%s">이번 주 안에</span> 처리됩니다.”' % (BAD, BAD), fs=27, color=MUTE, weight=600, delay=0.15),
      shp('civil', 428, 706, 1382, 100, '#FFFFFF', stroke=ORG, sw=2, delay=0.5),
      shp('civil', 446, 736, 150, 40, ORG, '이렇게', fs=24, radius=6, delay=0.5),
      txt('civil', 614, 710, 1180, 92, '“<span style="color:%s">담당 부서가 현장을 확인한 뒤</span> 결과를 안내드리겠습니다.”' % FIX, fs=28, color=NAVY, weight=800, delay=0.6, anim='rise')]
shrink('civil', ex, '[견본] 아래 띠는 우리가 지어낸 가상 민원 요지와 답변 문장 두 가지다. 윗줄은 처분(과태료)과 처리 일정을 확정해 버린 문장, 아랫줄은 넷째 카드대로 「담당 부서가 확인한 뒤 안내한다」로 쓴 문장이다. 실제 민원 · 실제 처분 기준을 옮긴 것이 아니다.')

# ── 12장 보고서: 걸음마다 받는 것의 모양 ──
s = S['rep']
for e in s['els']:
    if e['type'] == 'text' and e.get('w') == 1412 and e.get('h') == 130:
        e.update(w=830, fs=25, pad=16, lh=1.25)
TAG = '<span style="color:%s">받는 것 · 가상</span><br>' % FIX
PV = [(246, 1, TAG + '1. 추진 배경 &nbsp;2. 현황 &nbsp;3. 계획<br>“이 목차로 쓸까요?”'),
      (390, 2, TAG + '○ 실습 장비 6세트로 80명 교육<br>○ 레인 6개로 나눠 운영'),
      (533, 3, TAG + '장비 6세트 — (붙임 1, 3쪽)<br>레인 6개 운영 — <b>제안</b>'),
      (676, 4, TAG + '· 교육 일자 [확인 필요]<br>· 예산액 [확인 필요]')]
ex = [txt('rep', 1246, y, 564, 130, h, fs=24, color=NAVY, weight=600, fill='#FFFFFF', stroke=ORG, sw=2, pad=16, lh=1.3, radius=12, step=st, delay=0.3, anim='rise', rd=0) for y, st, h in PV]
k = s['els'].index(next(e for e in s['els'] if e.get('html') == '시킬 말'))
s['els'][k:k] = ex
s['notes'] = '[견본] 오른쪽 네 칸은 걸음마다 무엇이 오는지 모양만 보이려고 우리가 지어낸 가상 자료다(숫자 · 붙임 쪽수 포함). 셋째 칸처럼 붙임에 있는 사실에는 위치가, 붙임에 없는 계획 내용에는 「제안」이 붙는다.\n' + (s.get('notes') or '')

json.dump(D, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', sum(1 for s in D['slides'] for e in s['els'] if e['id'].startswith('x-')), '요소')
