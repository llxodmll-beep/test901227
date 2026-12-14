"""공기호흡기 교안 — 살아 있는 장치(widget) · 글자마다 차례로(chars) 입히기 (2026-12-14)
13장: 사용시간 계산기(airtime) · 26장: 실습 회전 시계(rotation) · 27장: 압력계 3개(gauge) · 큰 제목: chars
같은 결과가 나오도록 다시 돌려도 된다(이미 바뀐 장은 건너뜀)."""
import json, sys, datetime
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분).json'
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
S = {s['id']: s for s in d['slides']}
def cut(s, a, b):  # s0aaa ~ s0bbb 를 뺀 자리 번호
    ids = {f's0{n}' for n in range(a, b + 1)}; i = next(k for k, e in enumerate(s['els']) if e['id'] in ids)
    s['els'] = [e for e in s['els'] if e['id'] not in ids]; return i
# 13장 사용시간 계산기
s = S['time']
if not any(e.get('type') == 'widget' for e in s['els']):
    i = cut(s, 312, 326)
    s['els'].insert(i, {'id': 'wgair', 'type': 'widget', 'kind': 'airtime', 'x': 128, 'y': 296, 'w': 1664, 'h': 700, 'anim': 'fade',
        'vol': 6.8, 'bar': 300, 'scale': 60, 'rates': [[40, '가만히 앉아 숨 쉴 때', 3], [80, '긴장하고 계단을 오를 때', 4]], 'bars': [300, 270, 200, 150], 'rateOpts': [50, 60, 80],
        'cap': '교재 예시 · 6.8 L 용기를 300 bar 로 채웠을 때', 'foot': '제품에 적힌 시간은 가만히 숨 쉴 때 기준 — 실제로는 훨씬 짧아집니다'})
    n = s['notes']
    n = n.replace('"가만히 앉아 1분에 40리터씩 쉬면 약 50분입니다."', '"가만히 앉아 1분에 40리터씩 쉬면 약 51분, 대략 50분입니다." (왼쪽 용기가 차오르고 막대가 늘어남)')
    n = n.replace('[출처]', '(클릭 4 뒤 · 시간 있으면) 아래 단추로 충전 압력(300 · 270 · 200 · 150 bar)과 아래 막대의 분당 호흡량(50 · 60 · 80 L)을 눌러 바꿉니다 — 용기 · 계산 · 막대 · 분이 바로 바뀝니다. 예: 270 bar 로만 채워도 80 L 에서 약 22분. 장을 다시 열면 교재 예시(300 bar · 40/80 L)로 돌아옵니다.\n[화면] 분은 소수점 아래를 버린 값(2,040 ÷ 40 = 51 → 51분, ÷ 80 = 25.5 → 25분)\n[출처]', 1)
    s['notes'] = n
# 27장 압력계 3개
s = S['q3']
if not any(e.get('type') == 'widget' for e in s['els']):
    for a, b, x, v, st, nm in [(622, 650, 230, 280, 1, 'A'), (653, 681, 790, 150, 3, 'B'), (684, 712, 1350, 70, 5, 'C')]:
        i = cut(s, a, b)
        s['els'].insert(i, {'id': 'wgg' + nm, 'type': 'widget', 'kind': 'gauge', 'x': x, 'y': 300, 'w': 340, 'h': 340, 'step': st, 'anim': 'zoom', 'dur': .7,
            'value': v, 'max': 300, 'red': 80, 'green': 270, 'ans': st + 1})
    s['notes'] = s['notes'].replace('[그림] 압력계는 설명용으로 그린 모형(0~300 bar)', '[화면] 홀수 클릭에 압력계가 나오며 바늘이 0에서 그 값까지 돌아가 멈추고(살짝 떨림), 짝수 클릭에 판단과 함께 숫자(280 · 150 · 70)가 뜹니다. C 는 빨간 구간이 깜빡입니다.\n[그림] 압력계는 설명용으로 그린 모형(0~300 bar · 빨강 80 아래 · 초록 270 위)')
# 26장 실습 회전 시계
s = S['board']
if not any(e.get('type') == 'widget' for e in s['els']):
    i = cut(s, 578, 606)
    s['els'].insert(i, {'id': 'wgrot', 'type': 'widget', 'kind': 'rotation', 'x': 128, 'y': 284, 'w': 900, 'h': 640, 'anim': 'rise', 'key': 'scba120',
        'cap': '회전표 · 교육 시작부터 지난 시간', 'start': 28, 'len': 12, 'groups': ['12명 · 6쌍'] * 6 + ['8명 · 4쌍 + 재실습 2레인'],
        'phases': [[0, 1, '입장 · 배정', 's0612'], [1, 6, 'A 착용 → 탈착', 's0613'], [6, 7, '소독 · 교대', 's0614'], [7, 12, 'B 착용 → 탈착', 's0615']]})
    s['notes'] = s['notes'].replace('[출처]', '[실습 시계] 실습을 시작할 때 회전표 아래 [▶ 시작]을 누르면 교육 28분째(1조 시작)부터 시계가 갑니다. 지금 조는 주황 테두리와 진행 막대, 남은 시간이 나오고, 다음 조는 2분 전부터 파란 점선으로 깜빡이며 「대기선으로」가 뜹니다. 오른쪽 「한 회전 12분」의 지금 단계 글자도 주황으로 빛납니다. 회전이 바뀔 때 · 단계가 바뀔 때 알림 소리(🔔 로 끄고 켬). 늦어지면 [−1분], 당겨지면 [+1분], 쉬는 동안 [⏸ 멈춤], 처음으로 [↺]. 시작 시각은 이 기기 브라우저에 남아 창을 닫았다 열어도 이어집니다(다른 기기에는 안 남음).\n[출처]', 1)
# 큰 제목: 글자마다 차례로
for s in d['slides']:
    for e in s['els']:
        if e.get('type') == 'text' and (e.get('fs') or 0) >= 56 and not e.get('metal') and not e.get('step') and s['id'] not in ('spec',) and e['id'] != 's0364':
            e['anim'] = 'chars'
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec='seconds')
d['modified'] = now
out = json.dumps(d, ensure_ascii=False, indent=1 if '\n "' in raw[:200] else None)
open(P, 'w', encoding='utf-8').write(out + ('\n' if raw.endswith('\n') else ''))
I = 'taestep/decks/index.json'; ir = open(I, encoding='utf-8').read(); ix = json.loads(ir)
for it in ix['items']:
    if it.get('id') == d['id'] or it.get('title') == d['title']: it['modified'] = now
open(I, 'w', encoding='utf-8').write(json.dumps(ix, ensure_ascii=False, indent=1 if '\n "' in ir[:200] else None) + ('\n' if ir.endswith('\n') else ''))
print('ok', now)
