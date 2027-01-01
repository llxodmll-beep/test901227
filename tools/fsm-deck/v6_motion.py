"""V6 움직임 다듬기 1회차(2026-12-31 사용자 「레퍼런스 참고해서 AI 모션그래픽 · 영상 효과로 업그레이드」)
근거 레퍼런스: 002 효과 속도와 넣는 때(차분하게 · 종류 줄이기) · 039 모션그래픽(③ 따라가는 길) · 072 뜻이 보이는 글자(낱말 하나만).
처음 한 번만 돌린다(웹에서 고친 뒤에는 돌리지 않는다)."""
import json, sys
P = "taestep/decks/소방안전관리자 - 소방교육훈련과 소방계획서 (60분) V6.json"
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
if any(e.get('id') == 'loop' for e in d['slides'][11]['els']) and '--force' not in sys.argv: sys.exit('이미 돌림')
S = lambda n: d['slides'][n - 1]
def note(s, line):
    s['notes'] = s['notes'].rstrip('\n') + '\n' + line
# 1) 3D 접힘(fold) → 떠오르기(rise): 장마다 섞여 있던 효과 종류를 줄인다(002 · 072)
k = 0
for s in d['slides']:
    for e in s['els']:
        if e.get('anim') == 'fold': e['anim'] = 'rise'; k += 1
# 2) 12장: 개선(A)이 나온 뒤 점 하나가 고리를 P → D → C → A → P 로 한 바퀴 돌며 주황 선을 남긴다(039 ③ 따라가는 길)
s = S(12); cx, cy, r = 960, 608, 220
P0 = (round(cx - r * .7071, 1), round(cy - r * .7071, 1)); P2 = (round(cx + r * .7071, 1), round(cy + r * .7071, 1))
path = f"M {P0[0]} {P0[1]} A {r} {r} 0 0 1 {P2[0]} {P2[1]} A {r} {r} 0 0 1 {P0[0]} {P0[1]}"
dot = {"id": "loop", "type": "shape", "shape": "ellipse", "x": P0[0] - 17, "y": P0[1] - 17, "w": 34, "h": 34, "fill": "#FFAD44", "radius": 0,
       "step": 4, "anim": "path", "path": path, "pathTrail": "#FFAD44", "dur": 2.6, "delay": 1.3, "ease": "inout", "rd": 0}
i = next(i for i, e in enumerate(s['els']) if e['id'] == 'ring'); s['els'].insert(i + 1, dot)  # 동그라미(P · D · C · A) 밑으로 지나가고 끝에는 P 뒤에 숨는다
note(s, '[화면] 2026-12-31 · 클릭 4 에서 A 가 나온 뒤 주황 점이 고리를 P → D → C → A → P 로 한 바퀴 돌며 선을 남김(레퍼런스 039 ③ 따라가는 길). "화살표가 다시 계획으로 올라갑니다"를 말하며 점을 따라 손으로 짚으면 된다.')
# 3) 낱말 하나만 밑줄(072): 장이 열리고 제목이 다 나온 뒤 한 번 — 클릭 수는 그대로
for n, word in ((9, '멈춰 있었습니다'), (25, '위험관리 계획')):
    s = S(n); h = next(e for e in s['els'] if e['id'] == 'head')
    assert h['html'].count(word) == 1
    h['html'] = h['html'].replace(word, f'<u>{word}</u>'); h['emph'] = 'under'; h['emphEase'] = 'out'
    note(s, f'[화면] 2026-12-31 · 제목이 나온 뒤 「{word}」에 밑줄이 한 번 그어짐(레퍼런스 072 낱말 하나만). 클릭 수는 그대로.')
d['modified'] = '2026-12-31T06:00:00.000Z'
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
print('fold→rise', k)
