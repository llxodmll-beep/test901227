"""다수사상자 교안 V2 — 1단계: 원본을 복사해 V2 를 만들고 빛 번짐 · 계속 움직이는 효과를 덜어 낸다.
기준(레퍼런스 029 「표시는 한 번에 한 곳」 · 056 AI 문체 · 프로필 교안 규칙):
 - 글자 text-shadow(빛 번짐) 삭제
 - 내용 장 배경: 둥근 그라데이션 → 단색 남색, 빛 무리(aura · dust · shine · sweep) 삭제
 - 사진 장: 비 · 경광등 · 고리(현장 효과)는 남기고 sweep 만 삭제
 - 계속 움직이는 효과(idle)는 장마다 한 곳(travel > ripple > shine 순으로 하나), glow 는 모두 삭제
 - 클릭 강조(emph: mark · pulse 등)는 그대로
이미 V2 가 있으면 덮어쓰지 않는다(웹에서 고친 내용 보호). 다시 만들려면 --force.
"""
import json, re, sys, os
D = 'taestep/decks/'
SRC = '다수사상자 현장, 지휘관은 무엇을 세는가'
V2 = SRC + ' V2'
out = D + V2 + '.json'
if os.path.exists(out) and '--force' not in sys.argv:
    sys.exit('V2 가 이미 있습니다 — 덮어쓰지 않습니다')
d = json.load(open(D + SRC + '.json'))
d['id'] = V2; d['title'] = SRC  # 화면 제목은 그대로(판 번호는 파일 이름에만)
TS = re.compile(r'text-shadow:[^;"]*;?')
KEEP_FX = {'rain', 'beacon', 'ring', 'smoke', 'glow', 'embers'}
PRI = {'travel': 0, 'ripple': 1, 'shine': 2}
cnt = {'ts': 0, 'fx': 0, 'idle': 0, 'grad': 0}
for s in d['slides']:
    bg = s.get('bg') or {}
    if 'gradient' in str(bg.get('fill', '')):
        bg['fill'] = '#0A1426'; cnt['grad'] += 1
    if bg.get('fx'):
        n0 = len(bg['fx']); bg['fx'] = [f for f in bg['fx'] if f.get('t') in KEEP_FX]; cnt['fx'] += n0 - len(bg['fx'])
        if not bg['fx']: bg.pop('fx')
    for e in s.get('els', []):
        h = e.get('html')
        if isinstance(h, str) and 'text-shadow' in h:
            e['html'] = TS.sub('', h).replace(' style=""', ''); cnt['ts'] += 1
    idl = [e for e in s.get('els', []) if e.get('idle')]
    keep = None
    cand = [e for e in idl if e['idle'] in PRI]
    if cand: keep = min(cand, key=lambda e: PRI[e['idle']])
    for e in idl:
        if e is not keep:
            for k in [k for k in e if k.startswith('idle')]: e.pop(k)
            cnt['idle'] += 1
json.dump(d, open(out, 'w'), ensure_ascii=False, indent=1)
ix = json.load(open(D + 'index.json'))
src = next(x for x in ix['items'] if x['id'] == SRC)
if not any(x['id'] == V2 for x in ix['items']):
    it = dict(src); it['id'] = V2; it['title'] = SRC + ' V2'; ix['items'].append(it)
    json.dump(ix, open(D + 'index.json', 'w'), ensure_ascii=False, indent=1)
print(cnt)
