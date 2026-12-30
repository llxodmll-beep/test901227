"""V5 업그레이드 2회차 — 16 · 27 · 30 · 34장의 회색 바탕 상자를 걷고 묶음 위 가는 선으로(2026-12-30 사용자 「응」).
같은 장을 두 번 돌리지 않는다: python3 tools/fsm-deck/v5_r2.py 16 27 30 34"""
import json, sys
P = "taestep/decks/소방안전관리자 - 소방교육훈련과 소방계획서 (60분) V5.json"
A, LINE = '#E8A45C', 'rgba(236,233,226,0.30)'

def unbox(s, boxes, dx, accent=()):
    """상자 → 위 가는 선. 상자 안에 든 요소(같은 클릭)는 상자 안쪽 여백만큼 왼쪽으로 당겨 선과 맞춘다."""
    by = {e['id']: e for e in s['els']}
    for b in boxes:
        B = by[b]; x0, y0, x1, y1 = B['x'], B['y'], B['x'] + B['w'], B['y'] + B['h']
        for e in s['els']:
            if e is B or e.get('step', 0) != B.get('step', 0):
                continue
            if x0 <= e['x'] + e['w'] / 2 <= x1 and y0 <= e['y'] + e['h'] / 2 <= y1:
                e['x'] = e['x'] - dx
        B.update(h=3 if b in accent else 2, fill=A if b in accent else LINE, anim='wipe')
        B.pop('stroke', None)

def note(s, t):
    s['notes'] = s['notes'].rstrip() + '\n[화면] 2026-12-30 V5 — ' + t

def s16(s):
    unbox(s, ['a', 'b'], 36)
    note(s, '두 판의 회색 바탕을 걷고 위 가는 선으로 나눔(훈련자 | 진행팀). 칸 · 문구 · 클릭 순서 그대로.')

def s27(s):
    unbox(s, ['q0', 'q1', 'q2', 'q3'], 28, accent=('q3',))
    for e in s['els']:
        if e['id'] in ('q0', 'q1', 'q2', 'q3'):
            e['y'] = 690
        if e['id'] in ('qt0', 'qt1', 'qt2', 'qt3'):
            e.update(y=706, h=184, valign='top')
    note(s, '아래 회색 칸 네 개를 가는 선으로(실행우선 칸만 주황 선). 문구 · 클릭 순서 그대로.')

def s30(s):
    unbox(s, ['c1', 'c2', 'c3', 'c4', 'c5'], 30)
    note(s, '다섯 묶음의 회색 바탕을 걷고 묶음 위 가는 선으로. 호 번호 · 개수(2 · 4 · 1 · 2 · 6 = 15) · 클릭 순서 그대로.')

def s34(s):
    unbox(s, [f'c{i}' for i in range(6)], 24)
    unbox(s, ['k2', 'k3', 'k4', 'k5'], 30)
    order = [f'{p}{i}' for i in range(6) for p in ('cv', 'cd')] + \
            [x for k in (2, 3, 4, 5) for x in (f'kk{k}', f'kv{k}', f'kd{k}') + (('x3',) if k == 3 else ())] + ['src']
    for e in s['els']:
        if e['id'] in order:
            e['rk'] = order.index(e['id']) + 1
    note(s, '피난약자 여섯 칸 · 아래 네 칸의 회색 바탕을 걷고 위 가는 선으로. 집결지 예(74m · 1분) 주황 칸은 그대로.')

FIX = {16: s16, 27: s27, 30: s30, 34: s34}
if __name__ == '__main__':
    d = json.load(open(P, encoding='utf-8'))
    for n in map(int, sys.argv[1:]):
        FIX[n](d['slides'][n - 1])
    raw = open(P, encoding='utf-8').read()
    open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
    print('고침', sys.argv[1:])
