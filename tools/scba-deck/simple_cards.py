"""공기호흡기 교안 — 착용 카드(22~24장)를 핵심 낱말 타일 2×2 + 단계 길잡이(rail)로 단순화, 30장 앞에 「꼭 기억할 숫자」 장 추가 (2026-12-14 사용자 지시)
화면은 핵심 낱말만, 자세한 말은 노트 멘트 그대로. 다시 돌려도 결과가 같다."""
import json, copy, datetime
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분).json'
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
S = {s['id']: s for s in d['slides']}
SKY, ORG = '110,175,255', '255,140,60'
GROUPS = [['착용', 4], ['양압 확인', 4], ['벗기', 4]]
CARDS = {
 'card1': (0, [('1', '점검', '압력 · 밸브 잠김 · 용기 고정 · 연결'), ('2', '등지게 메기', '어깨끈을 당겨 등에 밀착'), ('3', '호스 연결', '커플링 소켓에 끼우고 대기호흡 위치'), ('4', '면체 쓰기', '턱부터 대고, 끈을 당겨 밀착')]),
 'card2': (1, [('5', '밸브 열기', '압력계 270 bar 이상 · 복창'), ('6', '첫 숨', '양압 위치에서 숨 한 번 → 공기가 나옴'), ('7', '비상밸브 확인', '열어서 공기 확인 → 바로 잠금'), ('8', '양압 확인', '면체 옆에 손가락 → 공기가 새면 정상')]),
 'card3': (2, [('9', '공기 끊기', '안전한 곳에서 · 대기호흡 + 공기차단'), ('10', '면체 벗기', '끈을 느슨하게 → 턱부터'), ('11', '내려놓기', '멜빵 · 벨트 풀고 충격 없이'), ('12', '잔압 빼기', '밸브 잠금 → 바이패스로 0 bar')]),
}
KEEP = ('hdline', 'hdkick', 'hdbadge')
for sid, (g, tiles) in CARDS.items():
    s = S[sid]
    if any(e['id'] == 'wgrail' for e in s['els']): continue
    head = [e for e in s['els'] if e['id'] in KEEP or (e['type'] == 'text' and (e.get('fs') or 0) >= 56) or (e['type'] == 'shape' and e.get('y', 0) < 120)]
    media = [e for e in s['els'] if e['type'] in ('image', 'embed') or (e['type'] == 'text' and e.get('y', 0) >= 880 and e.get('x', 0) >= 1200)]
    new = [{'id': 'wgrail', 'type': 'widget', 'kind': 'rail', 'x': 128, 'y': 206, 'w': 1040, 'h': 64, 'anim': 'fade', 'groups': GROUPS, 'g': g,
            'tiles': [[k + 1, [f'{sid}t{k}', f'{sid}n{k}', f'{sid}h{k}', f'{sid}s{k}']] for k in range(4)]}]
    for k, (no, h, sub) in enumerate(tiles):
        x, y = 128 + (k % 2) * 530, 296 + (k // 2) * 308
        st = k + 1
        new += [{'id': f'{sid}t{k}', 'type': 'shape', 'shape': 'card', 'fill': 'card', 'html': '', 'x': x, 'y': y, 'w': 510, 'h': 284, 'radius': 18, 'fs': 28, 'color': '#FFFFFF', 'step': st, 'anim': 'rise', 'idle': 'trace', 'idleC': SKY, 'idleA': .5, 'idleP': 8, 'idleAt': .6 * k},
                {'id': f'{sid}n{k}', 'type': 'text', 'html': no, 'x': x + 34, 'y': y + 20, 'w': 180, 'h': 90, 'fs': 76, 'weight': 800, 'font': 'mono', 'color': '#FF8A3D', 'align': 'left', 'lh': 1.1, 'step': st, 'anim': 'pop', 'delay': .1},
                {'id': f'{sid}h{k}', 'type': 'text', 'html': h, 'x': x + 34, 'y': y + 116, 'w': 450, 'h': 70, 'fs': 54, 'weight': 800, 'color': 'title', 'align': 'left', 'lh': 1.2, 'step': st, 'anim': 'rise', 'delay': .12},
                {'id': f'{sid}s{k}', 'type': 'text', 'html': sub, 'x': x + 34, 'y': y + 196, 'w': 450, 'h': 84, 'fs': 31, 'weight': 500, 'color': '#C3CFDF', 'align': 'left', 'lh': 1.35, 'step': st, 'anim': 'fade', 'delay': .25}]
    s['els'] = head + new + media
    if '[화면]' not in s['notes']:
        s['notes'] = s['notes'].replace('[출처]', '[화면] 화면에는 핵심 낱말만 — 자세한 설명은 위 멘트대로 말함. 위쪽 길잡이(착용 › 양압 확인 › 벗기)에 지금 단계가 주황으로 켜지고, 지난 타일은 한발 물러나 어두워짐\n[출처]', 1)
# 「꼭 기억할 숫자」 장
if 'nums' not in S:
    q = S['q12']; base = copy.deepcopy(q)
    def hd(eid): return copy.deepcopy(next(e for e in q['els'] if e['id'] == eid))
    els = [hd('hdline'), hd('hdkick'), hd('hdbadge')]
    els[1]['html'] = '정리 · 꼭 기억할 숫자'
    els[2]['html'] = '법령 · 고시 · 교재'; els[2]['x'] = 1792 - 300; els[2]['w'] = 300
    t = copy.deepcopy(next(e for e in q['els'] if e['id'] == 's0760')); t['id'] = 'nmtitle'; t['html'] = '<span style="color:#E8590C;font-weight:700">꼭 기억할</span> 숫자 여덟 개'; els.append(t)
    rows = [('어디에 · 몇 개 — 비치 기준', '#8FC7FF', SKY, 1, [
              ('7', '층 이상', '관광호텔 · 지하층 포함 층수', '시행령 별표 4'),
              ('5', '층 이상', '병원 · 지하층 포함 층수', '시행령 별표 4'),
              ('100', '명 이상', '영화상영관 수용인원', '시행령 별표 4'),
              ('2', '개 이상', '층마다 — 영화상영관 · 대규모점포 · 지하역사 · 지하상가', 'NFPC 302 제4조')]),
            ('장비 숫자 — 형식승인 기준 · 교재', '#FF9A5C', ORG, 2, [
              ('30', '분 이상', '사용시간 · 1분에 40 L 숨 쉴 때', '형식승인 고시 제3조'),
              ('75', 'bar 안팎', '경보 압력 · 7.5 ± 0.5 MPa', '형식승인 고시 제4조'),
              ('200', 'L 이상', '경보 때 남은 공기 · 나가는 데 씀', '형식승인 고시 제4조'),
              ('270', 'bar 이상', '착용 전 압력계 확인', '교재 136쪽')])]
    for r, (lab, c, ic, st, items) in enumerate(rows):
        y0 = 282 + r * 318
        els.append({'id': f'nmlab{r}', 'type': 'text', 'html': lab, 'x': 128, 'y': y0, 'w': 1000, 'h': 40, 'fs': 28, 'weight': 700, 'color': c, 'align': 'left', 'step': st, 'anim': 'left'})
        for k, (n, u, l, src) in enumerate(items):
            x, y = 128 + k * 421, y0 + 50
            els += [{'id': f'nm{r}t{k}', 'type': 'shape', 'shape': 'card', 'fill': 'card', 'html': '', 'x': x, 'y': y, 'w': 401, 'h': 258, 'radius': 18, 'fs': 28, 'color': '#FFFFFF', 'step': st, 'anim': 'rise', 'delay': .09 * k, 'idle': 'trace', 'idleC': ic, 'idleA': .5, 'idleP': 9, 'idleAt': .5 * k + r},
                    {'id': f'nm{r}n{k}', 'type': 'text', 'html': f'<span data-count="{n}">{n}</span><span style="font-size:36px;color:#C3CFDF;font-weight:700"> {u}</span>', 'x': x + 28, 'y': y + 18, 'w': 360, 'h': 110, 'fs': 92, 'weight': 800, 'color': c, 'align': 'left', 'lh': 1.15, 'step': st, 'anim': 'pop', 'delay': .09 * k + .1},
                    {'id': f'nm{r}l{k}', 'type': 'text', 'html': l, 'x': x + 28, 'y': y + 128, 'w': 350, 'h': 76, 'fs': 28, 'weight': 600, 'color': 'title', 'align': 'left', 'lh': 1.3, 'step': st, 'anim': 'fade', 'delay': .09 * k + .2},
                    {'id': f'nm{r}s{k}', 'type': 'text', 'html': src, 'x': x + 28, 'y': y + 208, 'w': 350, 'h': 36, 'fs': 24, 'weight': 500, 'color': 'muted', 'align': 'left', 'step': st, 'anim': 'fade', 'delay': .09 * k + .3}]
    els.append({'id': 'nmkey', 'type': 'shape', 'shape': 'round', 'fill': '#163A68', 'x': 128, 'y': 930, 'w': 1664, 'h': 72, 'radius': 18, 'fs': 28, 'color': '#FFFFFF', 'align': 'left', 'weight': 500, 'step': 3, 'anim': 'wipe', 'dur': .9, 'idle': 'shine', 'idleP': 7, 'idleA': .35, 'idleC': '255,169,77',
                'html': '<span style="color:#FFA94D;font-weight:700">선임되면</span>　근무자 소방훈련 · 교육 <b>연 1회</b> 이상 · 기록 <b>2년</b> 보관'})
    base['id'] = 'nums'; base['els'] = els; base['tr'] = 'morph'
    base['notes'] = '''[시간] 1분 · 클릭 3번
(클릭) "어디에 몇 개 두는지, 숫자 네 개입니다. 7층 이상 관광호텔, 5층 이상 병원 — 둘 다 지하층을 포함한 층수입니다. 수용인원 100명 이상 영화상영관, 그리고 대규모점포 · 지하역사 · 지하상가는 층마다 2개 이상입니다."
(클릭) "장비 숫자 네 개입니다. 사용시간은 1분에 40리터씩 숨 쉴 때 30분 이상, 경보는 75 bar 안팎에서 울리고, 그때도 200리터 이상 남아 있습니다. 쓰기 전에는 압력계가 270 bar 이상인지 봅니다."
(클릭) "선임되면 근무자 소방훈련과 교육을 연 1회 이상 하고, 기록은 2년 보관합니다."
[출처] 「소방시설 설치 및 관리에 관한 법률 시행령」(대통령령 제36728호, 2026. 10. 2. 시행) 별표 4 제3호 나목 / 「인명구조기구의 화재안전성능기준(NFPC 302)」(소방청고시 제2025-16호, 2025. 12. 1. 시행) 제4조 제1항 / 「공기호흡기의 형식승인 및 제품검사의 기술기준」(소방청고시 제2024-12호, 2024. 4. 19. 개정) 제3조 제1항 · 제4조 제9항 제1호 / 중앙소방학교 2026 공통교재 「화재대응능력 2급」 136쪽 ⑮ / 「화재의 예방 및 안전관리에 관한 법률 시행규칙」(행정안전부령 제628호, 2026. 7. 1. 시행) 제36조
[구분] 270 bar 는 교재 기준(착용 시 확인) — 나머지는 법령 · 고시 기준. 숫자는 이 교안 7 · 12 · 27 · 28장과 같음(2026-12-14 대조)'''
    i = next(k for k, s in enumerate(d['slides']) if s['id'] == 'closing'); d['slides'].insert(i, base)
    c = S['closing']; c['notes'] = c['notes'].replace('[시간] 4분 — 질의응답', '[시간] 3분(꼭 기억할 숫자 장에 1분) — 질의응답', 1)
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec='seconds'); d['modified'] = now
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
I = 'taestep/decks/index.json'; ir = open(I, encoding='utf-8').read(); ix = json.loads(ir)
for it in ix['items']:
    if it.get('id') == d['id']: it['modified'] = now; it['slides'] = len(d['slides'])
open(I, 'w', encoding='utf-8').write(json.dumps(ix, ensure_ascii=False, indent=1) + ('\n' if ir.endswith('\n') else ''))
print('ok', len(d['slides']))
