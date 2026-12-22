# 공기호흡기 교안 V3 — 시안 5장에 쓴 현장 마감(F-plain)을 나머지 장에도 건다 (2026-12-22, 사용자 결정 「28장 전체 적용」)
# 원칙: 고급스러움은 남기고 AI 느낌은 뺀다 — 배지 · 짧은 주황 선 · 유리 카드 · 빛 · 숫자 굴리기 · 글자 칠하기 제거,
#       제목은 Pretendard 굵게 · 자간 좁게, 강조색(호박색)은 한 장에 한 군데만, 움직임은 천천히 떠오르기 하나로.
# 2장(교수요원, 드론 교안에서 옮긴 장)은 손대지 않는다. 그림 · 영상 · 위젯(레인 · 게이지 등) 안쪽은 바꾸지 않는다.
import json, re, sys
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분) V3.json'
ORANGE = '#E8A45C'; MUTED = '#9AA7BA'; GREY = '#3A4558'; AMBERF = '#B9773A'
DONE = {'agenda', 'target', 'check', 'safety', 'nums', 'inst'}
SEMANTIC = {'layout', 'pair', 'board', 'q3'}          # 색이 위젯과 짝을 이루는 장 — 도형 색은 그대로
WARM = {'#FFA94D', '#FF8A3D', '#E8590C', '#FF9A5C', '#FF6A13', '#EA580C'}
COOL = {'accent', '#9CC3FF', '#8FC7FF', '#4A9BFF', '#5CD3FF', '#3FD3F2'}
SPAN = r'<span style="color:\s*(?:#[0-9A-Fa-f]{6}|rgb\([^)]*\));\s*font-weight:\s*\d+;?">(.*?)</span>'
TITLES = {'parts': '공기호흡기 구성 — 부품 10개', 'time': '실제 사용시간은 적힌 시간보다 짧습니다'}
ACCENT_EL = {'cover': 's0004', 'ask': 's0085', 'ch1': 's0130', 'ch2': 's0211', 'ch3': 's0331', 'ch4': 's0417',
             'alarm': 's0364', 'closing': 's0764', 'spec': 's0294'}   # 이 장에서 호박색을 남길 한 곳

d = json.load(open(P, encoding='utf-8'))
for s in d['slides']:
    if s['id'] in DONE: continue
    s['finish'] = 'plain'; s['tr'] = 'fade'
    if isinstance(s.get('bg'), dict): s['bg'].pop('fx', None); s['bg']['motion'] = 'none'
    acc = ACCENT_EL.get(s['id'])
    # 짧은 주황 선: 바로 옆에 꼬리표 글(24)이 붙어 있으면 장식 선 → 지우고 꼬리표를 그 자리로 당김. 아니면 회색 선으로
    kick = {}
    for L in s['els']:
        if L['type'] == 'shape' and L.get('shape') == 'rect' and L.get('h', 9) <= 6 and L.get('w', 0) <= 80 and L.get('fill') in WARM:
            for K in s['els']:
                if K['type'] == 'text' and (K.get('fs') or 0) == 24 and abs(K.get('y', 0) + K.get('h', 0) / 2 - L['y']) < 30 and 0 < K.get('x', 0) - L['x'] < 110:
                    kick[L['id']] = K['id']; K['_kx'] = L['x']
    out = []
    for e in s['els']:
        t = e['type']; fs = e.get('fs') or 0; i = e['id']
        # 1) 삭제: 짧은 주황 선 · 오른쪽 위 배지
        if i in kick: continue
        if i in ('hdline', 'hdbadge') or (t == 'shape' and e.get('y', 999) < 100 and e.get('fill') == '#163A68'):
            continue
        for k in ('look', 'count', 'emph', 'idle', 'dur'): e.pop(k, None)
        if e.get('font') == 'mono': e.pop('font')
        h = e.get('html') or ''
        # 2) 글자 칠하기 → 굵게(강조 한 곳만 호박색)
        if h:
            h = h.replace('<mark>', '').replace('</mark>', '')
            h = re.sub(r'<span data-count="[^"]*">([^<]*)</span>', r'\1', h)
            if i == acc and re.search(SPAN, h):
                h = re.sub(SPAN, lambda m: f'<span style="color:{ORANGE};font-weight:800">{m.group(1)}</span>', h)
            else:
                h = re.sub(SPAN, r'<b>\1</b>', h)
            e['html'] = h
        # 3) 글자 색
        if t == 'text':
            c = e.get('color')
            if i == acc and not re.search(r'color:' + ORANGE, h): e['color'] = ORANGE
            elif c in WARM or c in COOL:
                e['color'] = 'title' if fs >= 40 else MUTED
            if '_kx' in e or i == 'hdkick':                                  # 단원 꼬리표
                e['color'] = MUTED; e['ls'] = 0.18; e['weight'] = 600
                e['x'] = e.pop('_kx', 128)
            if fs == 56 or (fs == 60 and e.get('anim') == 'mask'):            # 장 제목
                e['fs'] = 62; e['lh'] = 1.2; e['weight'] = 800; e['ls'] = -0.025
                if s['id'] in TITLES: e['html'] = TITLES[s['id']]
            elif fs >= 76 and e.get('anim') == 'mask':                        # 큰 문장(표지 · 질문 · 장 표지)
                e['weight'] = 800; e['ls'] = -0.03
        # 4) 도형 색
        if t == 'shape' and e.get('fill') == '#163A68': e['shape'] = 'card'; e['fill'] = 'card'   # 파란 단추 → 평평한 면
        elif t == 'shape' and s['id'] not in SEMANTIC:
            f = e.get('fill')
            if f in WARM: e['fill'] = GREY if s['id'] in ('why', 'rules') else AMBERF   # 장식 막대는 회색, 강조는 한 곳만
            elif f in COOL: e['fill'] = GREY
        # 5) 움직임 — 천천히 떠오르기 하나로
        a = e.get('anim')
        if a not in (None, 'none'):
            if t == 'text': e['anim'] = 'mask' if a == 'mask' else 'rise'
            elif t == 'shape': e['anim'] = 'fade'
            elif t in ('image', 'embed', 'line'): e['anim'] = 'fade'
        out.append(e)
    s['els'] = out
    s['notes'] = (s.get('notes') or '') + '\n[V3] 현장 마감(plain) — 배지 · 유리 카드 · 빛 · 숫자 굴리기 · 글자 칠하기 덜어 냄, 강조색 한 군데(2026-12-22)'
raw = open(P, encoding='utf-8').read()
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
print('ok')
