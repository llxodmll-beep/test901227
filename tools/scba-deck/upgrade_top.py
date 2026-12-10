#!/usr/bin/env python3
# 공기호흡기 교안 — 최상위판 다듬기(2026-12-10). 이미 있는 교안 JSON 위에 덧입힌다(여러 번 돌려도 결과가 같다).
#   - 내용 장끼리 장 넘김 morph: 머리 줄(주황 선 · 꼭지 · 오른쪽 꼬리표) id 를 같게 해 머리는 그대로 두고 본문만 바뀐다
#   - '핵심' 띠: 빛 띠가 주기적으로 지나감(idle shine)
#   - 장 구분 번호 01~04: 은빛 금속 글자(metal silver)
#   - 4장 진행 순서: 120분 비율 막대(이론 24 · 안내 4 · 실습 84 · 정리 8) + 분 숫자 카운트
#   - 13장 25분 카드: 숨쉬는 빛(idle glow) · 16장 75 bar: 고동(pulse) / 20장 대기선: 빛 점이 흐름(idle travel)
#   - 25장 안전 수칙: 다른 내용 장처럼 마지막 클릭에 '핵심' 띠
#   - 26장 실습 진행판: 활동지 2번 보관함 사진을 영상 옆에 작게(정답 없이)
#   - 사진: 천천히 다가가는 움직임(kb) · 교수요원 사진 빛줄기(shine)
# 사용: python3 tools/scba-deck/upgrade_top.py "taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분).json"
import json, sys

P = sys.argv[1]
raw = open(P, encoding='utf-8').read()
d = json.loads(raw)
S = {s['id']: s for s in d['slides']}
ORG, ACC, NAVY = '#E8590C', '#4A9BFF', '#163A68'


def el(s, i):
    return next((e for e in s.get('els', []) if e['id'] == i), None)


def put(s, e, after=None):
    """요소를 넣는다(같은 id 가 있으면 바꿔 끼움)."""
    els = s['els']
    for k, x in enumerate(els):
        if x['id'] == e['id']:
            els[k] = e
            return
    if after and el(s, after):
        els.insert(els.index(el(s, after)) + 1, e)
    else:
        els.append(e)


def header(s):
    """내용 장의 머리 줄: 주황 짧은 선 · 꼭지 글 · 오른쪽 꼬리표."""
    els = s.get('els', [])
    line = next((e for e in els if e['type'] == 'shape' and e['x'] == 128 and e['y'] == 80 and e['w'] == 44 and e['h'] == 4), None)
    kick = next((e for e in els if e['type'] == 'text' and e['x'] == 188 and e['y'] == 62 and e.get('fs') == 24), None)
    badge = next((e for e in els if e['type'] == 'shape' and e['y'] == 60 and e['h'] == 48 and e['x'] >= 1400 and e.get('shape') == 'round'), None)
    return line, kick, badge


# 1. 머리 줄 id 통일 + morph
prev_content = False
for s in d['slides']:
    line, kick, badge = header(s)
    content = bool(line and kick) and not s.get('bare')
    if content:
        line['id'], kick['id'] = 'hdline', 'hdkick'
        if badge:
            badge['id'] = 'hdbadge'
        if prev_content:
            s['tr'] = 'morph'
    prev_content = content

# 2. '핵심' 띠 — 빛 띠
for s in d['slides']:
    for e in s.get('els', []):
        if e['type'] == 'shape' and e['y'] == 892 and e['h'] == 80 and '핵심' in (e.get('html') or ''):
            e.update(idle='shine', idleP=7, idleA=0.35, idleC='255,169,77')

# 3. 장 구분 번호 — 은빛 금속 글자
for sid, eid in (('ch1', 's0130'), ('ch2', 's0211'), ('ch3', 's0331'), ('ch4', 's0417')):
    e = el(S.get(sid, {'els': []}), eid)
    if e and e.get('html') in ('01', '02', '03', '04'):
        e['metal'] = 'silver'

# 4. 진행 순서 — 120분 비율 막대 + 분 카운트
ag = S.get('agenda')
if ag:
    for eid, m in (('s0088', 24), ('s0092', 4), ('s0096', 84), ('s0100', 8)):
        e = el(ag, eid)
        if e and e['html'] == f'{m}분':
            e['html'] = f'<span data-count="{m}">{m}</span>분'
    segs = [(24, '이론 24분', ACC, '#FFFFFF'), (4, '', '#868E96', '#FFFFFF'),
            (84, '실습 84분', ORG, '#FFFFFF'), (8, '', '#9CC3FF', NAVY)]
    gap, x, total = 6, 128, 1664 - 6 * 3
    for k, (m, t, c, fc) in enumerate(segs):
        w = round(total * m / 120)
        put(ag, dict(id=f'agbar{k}', type='shape', x=x, y=214, w=w, h=48, shape='round', fill=c, html=t,
                     fs=24, color=fc, radius=10, weight=700, step=k + 1, anim='wipe', dur=0.7), after='hdkick')
        x += w + gap

# 5. 강조 숨쉬기 · 흐르는 빛
for sid, eid, kw in (('time', 's0323', dict(idle='glow', idleC='232,89,12', idleP=3.2, idleA=0.55)),
                     ('layout', 's0448', dict(idle='travel', idleC='255,169,77', idleP=3, idleA=0.9))):
    e = el(S.get(sid, {'els': []}), eid)
    if e:
        e.update(kw)

# 6. 25장 안전 수칙 — 핵심 띠
sf = S.get('safety')
if sf:
    put(sf, dict(id='sfkey', type='shape', x=128, y=892, w=1664, h=80, shape='round', fill=NAVY,
                 html='<span style="color:#FFA94D;font-weight:700">핵심</span>　이상하면 참지 말고 손을 드십시오 — 코치가 공기차단 후 면체를 벗겨 드립니다.',
                 fs=28, color='#FFFFFF', radius=18, align='left', weight=500, step=5, anim='wipe', dur=0.9,
                 idle='shine', idleP=7, idleA=0.35, idleC='255,169,77'))
    n = sf.get('notes', '')
    if '[시간] 1분 · 클릭 4번' in n:
        n = n.replace('[시간] 1분 · 클릭 4번', '[시간] 1분 · 클릭 5번')
        n = n.replace('"면체는 사람이 바뀔 때마다 소독합니다."',
                      '"면체는 사람이 바뀔 때마다 소독합니다."\n(클릭) 핵심 — "이상하면 참지 말고 손을 드십시오."')
    sf['notes'] = n

# 7. 26장 실습 진행판 — 영상 옆에 활동지 2번 사진
bd = S.get('board')
if bd and el(bd, 's0616'):
    v, cap = el(bd, 's0616'), el(bd, 's0617')
    v.update(x=1080, y=524, w=350, h=260, fit='cover', radius=12)
    if cap:
        cap.update(x=1080, y=796, w=350, h=64, html='대기석 영상(소리 없음)', shape='round', radius=12)
    put(bd, dict(id='bdq2', type='image', x=1442, y=524, w=350, h=260, src='media/scba-q2-box.jpg', fit='cover',
                 radius=12, anim='zoom', kb='zoom-in', kbSpeed=0.5, kbAmt=0.06), after='s0617')
    put(bd, dict(id='bdq2c', type='shape', x=1442, y=796, w=350, h=64, shape='round', radius=12,
                 fill='rgba(11,27,51,0.78)', html='<span style="color:#FFA94D;font-weight:700">활동지 2번</span> 이 보관함',
                 fs=24, color='#FFFFFF', weight=500, anim='fade'), after='bdq2')
    n = bd.get('notes', '')
    if '활동지 2번 사진' not in n:
        n = n.replace('오른쪽 아래 영상은', '오른쪽 아래 왼쪽 영상은')
        n = n.replace('\n[출처]', '\n오른쪽 아래 사진은 활동지 2번(보관함 판정) 문제 사진입니다 — 활동지 2번 사진. 정답은 29장에서 함께 봅니다.\n[출처]', 1)
    bd['notes'] = n

# 7-1. 16장 75 bar: 나타난 뒤 한 번 고동(상자 빛은 쓰지 않음 — 글 상자 테두리가 드러남)
al = S.get('alarm')
e = el(al, 's0364') if al else None
if e:
    for k in ('idle', 'idleC', 'idleP', 'idleA'):
        e.pop(k, None)
    e['emph'] = 'pulse'

# 8. 사진 움직임
for sid, eid, kw in (('inst', 's0020', dict(shine=True)),
                     ('q12', 'q2img', dict(kb='zoom-in', kbSpeed=0.5, kbAmt=0.06))):
    e = el(S.get(sid, {'els': []}), eid)
    if e:
        e.update(kw)

open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
print('morph 장:', sum(1 for s in d['slides'] if s.get('tr') == 'morph'))
