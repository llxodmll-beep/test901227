"""다수사상자 교안 V2 — 5단계: 32장 포켓 카드에 '멈추는 때'(레퍼런스 046 「현장 점검표 — 멈추는 때를 정해 둔다」).
다섯 줄의 내용은 그대로 두고, 줄마다 언제 꺼내 볼지를 이름 아래에 붙인다. V2 를 그 자리에서 고친다."""
import json, sys
P = 'taestep/decks/다수사상자 현장, 지휘관은 무엇을 세는가 V2.json'
d = json.load(open(P))
s = next(x for x in d['slides'] if x['id'] == 'pocket')
if '멈추는 때' in s['notes']: sys.exit('이미 적용됨')
E = {e['id']: e for e in s['els']}
WHEN = {'x0572': '도착 즉시', 'x0576': '숫자가 바뀔 때마다', 'x0580': '보고 직전', 'x0584': '의료소 세울 때', 'x0588': '보건소장 도착 때'}
for k, w in WHEN.items():
    e = E[k]
    e.update(w=270, html=f'{e["html"]}<br><span style="font-size:24px;font-weight:600;color:#9FB0C8">{w}</span>', lh=1.25)
for k in ('x0573', 'x0577', 'x0581', 'x0585', 'x0589'):
    E[k].update(x=570, w=1190)
E['x0570']['html'] = '지휘관 포켓 카드　<span style="color:#FF8A3D;">다수사상자</span><span style="font-size:24px;font-weight:600;color:#9FB0C8">　· 이름 아래 = 꺼내 볼 때</span>'
E['x0570']['w'] = 1500
E['x0569'].pop('idle', None); E['x0569'].pop('idleP', None)
s['notes'] = s['notes'].replace('[출처]', """[멈추는 때 — 레퍼런스 046 「현장 점검표는 멈추는 때를 정해 둔다」] 줄마다 이름 아래 회색 글 = 이 줄을 꺼내 보는 순간. "외우지 말고, 이 다섯 순간에만 멈춰서 보십시오 — 도착하자마자, 숫자가 바뀔 때마다, 보고하기 직전, 의료소 자리 잡을 때, 보건소장이 왔을 때."
[구분] 멈추는 때는 강사 정리— 매뉴얼에 '멈추는 때'라는 항목은 없음. 아래 [출처] 쪽의 순서를 줄마다 짝지은 것
[출처]""").replace('[보완 2026-12-24]', '[보완 V2 · 2026-12-30] 줄마다 멈추는 때를 붙임, 카드 테두리 반짝임 뺌. 세로 카드 그림(mci-pocket-card.jpg)에는 아직 멈추는 때가 없음 — 남은 것.\n[보완 2026-12-24]')
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('ok')
