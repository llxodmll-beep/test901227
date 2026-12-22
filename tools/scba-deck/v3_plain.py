# 공기호흡기 교안 V3 — V2 를 복사하고, 시안 5장(4 · 7 · 17 · 25 · 30장)에 '현장 마감'(F-plain)을 건다 (2026-12-22)
# 원칙: 꼬리표 배지 · 유리 카드 · 빛 · 숫자 굴리기 · 제목 낱말 칠하기를 덜어 내고, 강조색은 한 장에 한 군데만.
import json, re, time, sys
SRC = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분) V2.json'
NAME = '공기호흡기 착용 이론 · 실습 (소방안전관리자 120분) V3'
DST = f'taestep/decks/{NAME}.json'
ORANGE = '#E8A45C'   # 차분한 호박색(채도를 낮춘 주황)
MUTED = '#9AA7BA'

d = json.load(open(SRC, encoding='utf-8'))
now = time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime())
d['id'] = d['title'] = NAME
d['folder'] = d.get('guestFrom') or '소방안전관리자 교육'   # 게스트 폴더에는 넣지 않는다(공개 여부는 사용자가 앱에서 정함)
d.pop('guestFrom', None)
d['created'] = d['modified'] = now

def strip_color(h):
    # 제목 · 본문 안의 색 칠하기 span 을 벗긴다(굵기는 남김)
    return re.sub(r'<span style="color:#[0-9A-Fa-f]{6};font-weight:700">(.*?)</span>', r'<b>\1</b>', h)

def plain(s, title=None, keep=()):
    s['finish'] = 'plain'
    s['tr'] = 'fade'
    if isinstance(s.get('bg'), dict):
        s['bg'].pop('fx', None); s['bg']['motion'] = 'none'
    out = []
    for e in s['els']:
        i = e['id']
        if i in ('hdline', 'hdbadge') or (e['type'] == 'shape' and e.get('y', 999) < 100 and e.get('fill') == '#163A68'):
            continue                                   # 오른쪽 위 배지 · 주황 짧은 선 삭제
        if i == 'hdkick':
            e['color'] = MUTED; e['ls'] = 0.18; e['x'] = 128; e['weight'] = 600
        e.pop('look', None); e.pop('count', None); e.pop('emph', None); e.pop('idle', None)
        if e.get('font') == 'mono': e.pop('font')
        if e.get('anim') not in (None, 'none'):
            e['anim'] = 'mask' if (e['type'] == 'text' and e.get('fs') == 56) else ('fade' if e['type'] == 'shape' else 'rise')
        e.pop('dur', None)
        if e['type'] == 'text' and e.get('fs') == 56:          # 제목: 요즘 고딕(Pretendard) 굵게 · 자간 좁게(명조 · 궁서 느낌 금지 — 사용자 지시)
            e['fs'] = 62; e['lh'] = 1.2; e['weight'] = 800; e['ls'] = -0.025; e['_t'] = 1
        if e.get('html') and i not in keep:
            h = strip_color(e['html']).replace('<mark>', '').replace('</mark>', '')
            h = re.sub(r'<span data-count="[^"]*">([^<]*)</span>', r'\1', h)
            e['html'] = h
        if e['type'] == 'shape' and e.get('fill') == '#163A68':
            e['shape'] = 'card'; e['fill'] = 'card'
        out.append(e)
    s['els'] = out
    if title:
        for e in out:
            if e.pop('_t', None): e['html'] = title
    return s

S = {s['id']: s for s in d['slides']}

# 4장 — 진행 순서: 실습 84분만 주황, 나머지 무채색. 막대도 무채색 + 실습만 주황
s = plain(S['agenda'], '진행 순서 · 120분')
for e in s['els']:
    if e['id'] in ('agbar0', 'agbar1', 'agbar3'): e['fill'] = '#3A4558'; e['color'] = '#FFFFFF'
    if e['id'] == 'agbar2': e['fill'] = '#B9773A'
    if e['id'] in ('s0088', 's0092', 's0100'): e['color'] = 'title'
    if e['id'] == 's0096': e['color'] = ORANGE
    if e['id'] == 's0098': e['color'] = 'fg'
    if e['id'] == 's0106': e['html'] = '<b>오늘 목표</b>　착용 · 상호 확인 · 중지 판단 — 명찰의 레인 번호(1~6)와 순번을 확인해 두십시오.'

# 7장 — 비치 대상: 번호 알약 → 작은 숫자, 구분선 회색, '공기호흡기만' 칸만 주황 선
s = plain(S['target'], '공기호흡기를 둬야 하는 건물')
for e in s['els']:
    if e['id'] in ('s0136', 's0142', 's0148'):
        e['type'] = 'text'; e.pop('shape', None); e.pop('fill', None); e.pop('radius', None)
        e['html'] = {'s0136': '01', 's0142': '02', 's0148': '03'}[e['id']]; e['color'] = MUTED; e['align'] = 'left'; e['fs'] = 26
    if e['id'] in ('s0139', 's0145'): e['fill'] = '#3A4558'
    if e['id'] == 's0151': e['fill'] = ORANGE
    if e['id'] == 's0157': e['html'] = '<b>활동지 1번</b>　아는 건물 하나를 떠올려 해당되는지 판단해 보십시오.'

# 17장 — 보관함 점검: 체크 동그라미 삭제, 번호는 회색, 오른쪽 두 상자 제목 흰색, 강조는 '5년마다' 하나만
s = plain(S['check'], '보관함 점검 — 열기 전에 볼 것', keep=('s0391',))
s['els'] = [e for e in s['els'] if e['id'] not in ('s0370', 's0374', 's0378', 's0382', 's0386')]
for e in s['els']:
    if e['id'] in ('s0371', 's0375', 's0379', 's0383', 's0387'): e['x'] = 160; e['w'] = 240; e['color'] = MUTED
    if e['id'] == 's0368': e['color'] = MUTED
    if e['id'] in ('s0390', 's0394'): e['color'] = 'title'
    if e['id'] == 's0391':
        e['html'] = re.sub(r'<span style="color:#[0-9A-Fa-f]{6};font-weight:700">(5년마다)</span>', '<span style="color:' + ORANGE + ';font-weight:700">\\1</span>', e['html'])
        e['html'] = re.sub(r'<span style="color:#[0-9A-Fa-f]{6};font-weight:700">([^<]*)</span>', r'<b>\1</b>', e['html'])

# 25장 — 안전 수칙: 왼쪽 색 띠 삭제, 항목 이름 흰색, '즉시 중지' 하나만 주황
s = plain(S['safety'], '실습 안전 수칙')
s['els'] = [e for e in s['els'] if e['id'] not in ('s0559', 's0563', 's0567', 's0571')]
for e in s['els']:
    if e['id'] in ('s0560', 's0568', 's0572'): e['color'] = 'title'
    if e['id'] == 's0564': e['color'] = ORANGE

# 30장 — 꼭 기억할 숫자: 숫자는 흰색, 55 bar 하나만 주황, 줄 이름 회색
s = plain(S['nums'], '꼭 기억할 숫자 여덟 개')
for e in s['els']:
    if re.match(r'nm[01]n\d', e['id']):
        e['color'] = ORANGE if e['id'] == 'nm1n1' else 'title'
        e['html'] = re.sub(r'color:#C3CFDF', 'color:#9AA7BA', e['html'])
    if e['id'] in ('nmlab0', 'nmlab1'): e['color'] = MUTED

for k in ('agenda', 'target', 'check', 'safety', 'nums'):
    S[k]['notes'] = (S[k].get('notes') or '') + '\n[V3 시안] 현장 마감(plain) — 배지 · 유리 카드 · 빛 · 숫자 굴리기 · 제목 칠하기 덜어 냄, 강조색 한 군데(2026-12-22)'

raw = open(SRC, encoding='utf-8').read()
open(DST, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))

ip = 'taestep/decks/index.json'; r2 = open(ip, encoding='utf-8').read(); ix = json.loads(r2)
src = next(i for i in ix['items'] if i['id'].endswith('V2') and i['id'].startswith('공기호흡기'))
if not any(i['id'] == NAME for i in ix['items']):
    n = dict(src); n['id'] = n['title'] = NAME; n['modified'] = now; n['folder'] = d['folder']
    ix['items'].insert(ix['items'].index(src) + 1, n)
open(ip, 'w', encoding='utf-8').write(json.dumps(ix, ensure_ascii=False, indent=1) + ('\n' if r2.endswith('\n') else ''))
print('ok', DST, d['folder'])
