"""V5 업그레이드 4회차 — 뒷부분 20 · 32 · 33장의 회색 바탕 상자를 가는 선으로(2026-12-30 사용자 「뒷부분 이어서」).
같은 장을 두 번 돌리지 않는다: python3 tools/fsm-deck/v5_r4.py 20 32 33"""
import json, sys
sys.path.insert(0, 'tools/fsm-deck')
from v5_r2 import P, A, LINE, note

def unbox(s, boxes, accent=(), text_only=False):
    """상자 → 위 가는 선. 상자 왼쪽 끝에 붙어 있던 요소(안쪽 여백 60 이내)만 선 끝에 맞춰 당긴다 — 가운데 놓인 도식은 그대로."""
    by = {e['id']: e for e in s['els']}
    for b in boxes:
        B = by[b]; x0, y0, x1, y1 = B['x'], B['y'], B['x'] + B['w'], B['y'] + B['h']
        inside = [e for e in s['els'] if e is not B and e.get('step', 0) == B.get('step', 0)
                  and x0 <= e['x'] + e['w'] / 2 <= x1 and y0 <= e['y'] + e['h'] / 2 <= y1
                  and not (text_only and e['type'] != 'text')]
        edge = [e for e in inside if 0 < e['x'] - x0 <= 60]
        if edge:
            dx = min(e['x'] for e in edge) - x0
            for e in inside:
                if 0 < e['x'] - x0 <= 60 + dx:
                    e['x'] -= dx
        B.update(h=3 if b in accent else 2, fill=A if b in accent else LINE, anim='wipe')
        B.pop('stroke', None)

def s20(s):
    unbox(s, ['c1', 'c2', 'c3', 'c4'])
    note(s, '네 칸(55 · 10 · 3 · 4)의 회색 바탕을 걷고 위 가는 선으로. 숫자 · 클릭 순서 그대로.')

def s32(s):
    unbox(s, ['c0', 'c1', 'c2', 'k0', 'k1'])
    note(s, '법령 세 칸 · 교재 예시 두 칸의 회색 바탕을 걷고 위 가는 선으로. 숫자 · 근거 그대로.')

def s33(s):
    unbox(s, ['a', 'b'], text_only=True)
    unbox(s, ['e1', 'e2'])
    note(s, '50명 이상 | 미만 두 판과 아래 두 칸의 회색 바탕을 걷고 위 가는 선으로. 가운데 조직도 · 주황 칸 그대로.')

FIX = {20: s20, 32: s32, 33: s33}
if __name__ == '__main__':
    d = json.load(open(P, encoding='utf-8'))
    for n in map(int, sys.argv[1:]):
        FIX[n](d['slides'][n - 1])
    raw = open(P, encoding='utf-8').read()
    open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
    print('고침', sys.argv[1:])
