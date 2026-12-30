"""V5 업그레이드 3회차 — 앞부분 6 · 10 · 12장의 회색 바탕 상자를 가는 선으로(2026-12-30 사용자 「응」).
같은 장을 두 번 돌리지 않는다: python3 tools/fsm-deck/v5_r3.py 6 10 12"""
import json, sys
sys.path.insert(0, 'tools/fsm-deck')
from v5_r2 import P, unbox, note

def s6(s):
    unbox(s, ['fl', 'fr'], 34)
    unbox(s, ['fn'], 34)
    note(s, '과태료 두 판 · 아래 한 줄의 회색 바탕을 걷고 위 가는 선으로. 막대 · 금액 · 클릭 순서 그대로.')

def s10(s):
    unbox(s, ['b0', 'b1'], 34)
    note(s, '오른쪽 「그래서 지금」 두 칸의 회색 바탕을 걷고 위 가는 선으로(왼쪽 사고 뒤 두 칸은 붉은 표시가 있어 그대로).')

def s12(s):
    unbox(s, ['c1', 'c2', 'c3', 'c4'], 34)
    order = ['t1', 'd1', 't2', 'd2', 't3', 'd3', 't4', 'd4', 'rc1', 'rc2', 'src']
    for e in s['els']:
        if e['id'] in ('n1', 'n2', 'n3', 'n4'):
            e['rd'] = 0
        if e['id'] in order:
            e['rk'] = order.index(e['id']) + 1
    note(s, 'PDCA 네 칸의 회색 바탕을 걷고 위 가는 선으로. 가운데 고리 · 클릭 순서 그대로. 휴대폰 세로 읽기를 계획 → 실행 → 평가 → 개선 → 매년 한 바퀴 더 순서로.')

FIX = {6: s6, 10: s10, 12: s12}
if __name__ == '__main__':
    d = json.load(open(P, encoding='utf-8'))
    for n in map(int, sys.argv[1:]):
        FIX[n](d['slides'][n - 1])
    raw = open(P, encoding='utf-8').read()
    open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
    print('고침', sys.argv[1:])
