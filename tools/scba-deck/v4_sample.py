#!/usr/bin/env python3
"""공기호흡기 V4 시안 — V3 를 복사해 5장(4 · 5 · 7 · 8 · 12)에 레퍼런스 처방을 입힌다.
색: 레퍼런스 010 「현장 마감」(#17181A · #ECE9E2 · #B9B4AA · #E8A45C · #F2705F) / 글자 크기 5단계 96·54·40·30·24(011) /
숫자 글꼴 Bebas Neue(011 조합 13) / 평면 도식(017 · 013: 입체 · 그림자 없음) / 위쪽 메뉴 줄 + 모핑(004).
쓰기: python3 tools/scba-deck/v4_sample.py   (V4 가 없으면 V3 에서 새로 만들고, 있으면 5장만 V3 에서 다시 만든다)"""
import json, re, colorsys, datetime, sys
# 2026-12-25 V4 가 최종본이 됐다. 이 도구는 V3 에서 V4 를 통째로 다시 만들므로 그 뒤 고친 V4 내용이 사라진다 — --force 없이는 돌지 않는다.
D = 'taestep/decks/'
V3 = D + '공기호흡기 착용 이론 · 실습 (소방안전관리자 120분) V3.json'
N4 = '공기호흡기 착용 이론 · 실습 (소방안전관리자 120분) V4'
V4 = D + N4 + '.json'
BG, INK, HEAD, SUB, AMB, WARN = '#17181A', '#ECE9E2', '#F4F1EA', '#B9B4AA', '#E8A45C', '#F2705F'
MENU = ['도입', '1 비치 대상', '2 장비 알기', '3 안전하게 쓰기', '4 실습', '정리']
MX = [128, 240, 432, 624, 868, 1010]; MW = [72, 152, 152, 204, 102, 72]
NUM = 'Bebas Neue'

def grey(hexv):
    h = hexv.lstrip('#'); r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    l = (max(r, g, b) + min(r, g, b)) / 2; hh = colorsys.rgb_to_hls(r, g, b)[0] * 360
    if l >= 0.45 or not (190 <= hh <= 250) and (max(r, g, b) - min(r, g, b)) > 0.08: return hexv      # 뜻이 있는 색(주황 · 파랑 · 초록)은 그대로, 남색 면만 무채색으로
    v = round(max(0.15, min(0.34, l * 0.8)) * 255)
    return '#%02X%02X%02X' % (v, v, v + 3)

def scale(fs):
    return 54 if fs >= 56 and fs < 90 else 40 if 34 <= fs < 56 else 30 if 26 <= fs < 34 else fs

def skin(s, mi, keep=()):
    out = []; tail = ''
    for e in s['els']:
        e = dict(e)
        if e['type'] == 'text' and e['x'] == 128 and e['y'] < 80:      # 꼬리표(1부 · …) → 메뉴 줄이 대신하고, 뒷말만 오른쪽에 남긴다
            t = re.sub('<[^>]+>', '', e.get('html') or ''); tail = t.split(' · ', 1)[1] if ' · ' in t else ''; continue
        if e['type'] == 'shape' and e.get('shape') == 'block':          # 입체 블록 → 평면
            d = max(2, min(e.get('depth') or 16, e['w'] / 2, e['h'] / 2))
            e.update(shape='rect', x=e['x'], y=e['y'] + d, w=e['w'] - d, h=e['h'] - d); e.pop('depth', None)
        f = e.get('fill')
        if isinstance(f, str) and re.match(r'^#[0-9A-Fa-f]{6}$', f) and f.upper() != AMB: e['fill'] = grey(f)
        c = (e.get('color') or '').upper()
        e['color'] = {'#FFFFFF': INK, '#AEB8C6': SUB, '#C9D3E3': '#D6D2C9', '#7C8AA0': SUB}.get(c, e.get('color'))
        if e['type'] == 'text':
            if e['id'] not in keep: e['fs'] = scale(e.get('fs') or 32)
            e['html'] = (e.get('html') or '').replace('#FFFFFF', HEAD).replace('#AEB8C6', SUB)
            if e['x'] == 128 and 96 <= e['y'] <= 116 and (e.get('fs') or 0) >= 50: e.update(y=116, h=84 if e['h'] <= 100 else e['h'], fs=54, weight=800, ls=-0.03, color=HEAD)
        out.append(e)
    hd = [dict(id='v4-ml', type='shape', shape='rect', x=128, y=92, w=1664, h=1, fill='rgba(236,233,226,0.16)', html='', fs=24, color=INK, anim='none')]
    for k, t in enumerate(MENU):
        on = mi is not None and k == mi
        hd.append(dict(id=f'v4-m{k}', type='text', x=MX[k], y=48, w=MW[k] + 8, h=40, html=t, fs=24, color=HEAD if on else '#A9A59C', weight=700 if on else 500, anim='none'))
    if mi is not None: hd.append(dict(id='v4-mu', type='shape', shape='rect', x=MX[mi], y=90, w=MW[mi], h=4, fill=AMB, html='', fs=24, color=INK, anim='none'))
    if tail and not any(e['type'] == 'text' and e['y'] < 90 and e['x'] > 900 for e in out):
        hd.append(dict(id='v4-tail', type='text', x=1132, y=48, w=660, h=40, html=tail, fs=24, color=SUB, weight=500, align='right', anim='fade'))
    s['els'] = hd + out
    s['bg'] = {'fill': BG, 'off': True}; s['finish'] = 'plain'
    return s

def el(s, i): return next(e for e in s['els'] if e['id'] == i)
def has(s, i): return any(e['id'] == i for e in s['els'])
def big(e, fs, unit='', usz=30):
    m = re.match(r'(<span data-count="[^"]+">[^<]+</span>)(.*)', e['html'])
    e['html'] = m.group(1) + (f'<span style="font-size:{usz}px;font-weight:700;font-family:var(--font);letter-spacing:0"> {unit or m.group(2).strip()}</span>' if (unit or m.group(2).strip()) else '')
    e.update(fs=fs, font=NUM, weight=400, lh=1, ls=0.01)

def p4(s):
    for k in range(4):
        n = el(s, f's4-n{k}'); big(n, 88, '분', 30); n.update(y=n['y'] - 14, h=92, w=260)
        if k == 2: n['color'] = AMB
        el(s, f's4-m{k}').update(fs=40, y=el(s, f's4-m{k}')['y'] - 4); el(s, f's4-d{k}').update(fs=30, y=el(s, f's4-d{k}')['y'] - 4, w=880)
        if has(s, f's4-bg{k}'): el(s, f's4-bg{k}')['fill'] = 'rgba(236,233,226,0.06)'
    for k in (0, 1, 3): el(s, f's4-b{k}')['fill'] = '#4A4B4F'
    el(s, 's4-b0').update(color=INK, fs=30); el(s, 's4-b2').update(color='#17181A', fs=30, weight=800)
    el(s, 's4-g2')['fs'] = 30
def p5(s):
    for k in range(3): el(s, f's5-b{k}').update(color=SUB, fs=24)
    for k, f in enumerate(('#26272A', '#2E2F33', '#3A3B3E')): el(s, f's5-b{k}')['fill'] = f
def p7(s):
    for k in (0, 1):
        b = el(s, f's7-b{k}'); big(b, 120, '층 이상', 34); b.update(y=380, h=120, w=330); el(s, f's7-g{k}')['y'] = 344
    el(s, 's7-h2').update(fs=30)
    for e in s['els']:                                   # 건물 층을 8장과 같은 이름으로 — 모핑으로 그대로 이어진다
        m = re.match(r's7-f(\d)(\d)$', e['id'])
        if m: e['id'] = f'bld-{m.group(1)}{m.group(2)}'; e['fill'] = '#3A3B3E'
def p8(s):
    for e in s['els']:
        m = re.match(r's8-f(\d)(\d)$', e['id'])
        if m:
            e['id'] = f'bld-{m.group(1)}{m.group(2)}'; e['fill'] = '#3A3B3E'; e['color'] = SUB
            e.pop('step', None); e['anim'] = 'fade'      # 건물은 처음부터, 공기호흡기 자리만 클릭마다
        if re.match(r's8-m\d+$', e['id']): e['fill'] = AMB
    for k in range(4): el(s, f's8-a{k}')['fs'] = 30; el(s, f's8-l{k}')['fs'] = 26
    el(s, 's8-gr').pop('step', None)
def p12(s):
    for k in range(4):
        n = el(s, f's12-n{k}'); n.update(fs=200, font=NUM, weight=400, lh=1, y=336, h=180, ls=0.01)
        el(s, f's12-u{k}').update(fs=30, y=528); el(s, f's12-d{k}').update(fs=26)
    el(s, 's12-n1')['color'] = WARN; el(s, 's12-pa')['fill'] = WARN
    el(s, 's12-pt1').update(html='▲ 55 · 경보', color=WARN, weight=700); el(s, 's12-pt2')['html'] = '270 · 착용 전(교재 예시)'
    el(s, 's12-pb')['fill'] = '#2E2F33'; el(s, 's12-p270')['fill'] = INK

def p30(s):
    # 숫자만 숫자 글꼴로, 단위는 옆에 따로(숫자 글꼴에는 소문자가 없어 bar 가 BAR 로 보이므로)
    for g in (0, 1):
        for k in range(4):
            n = el(s, f'nm{g}n{k}'); m = re.match(r'([\d,]+)<span[^>]*>\s*(.*?)</span>', n['html']); num, unit = m.group(1), m.group(2)
            n.update(html=num, fs=96, font=NUM, weight=400, lh=1, ls=0.01, y=n['y'] - 6)
            s['els'].append(dict(id=f'nm{g}u{k}', type='text', x=n['x'] + 40 * len(num) + 14, y=n['y'] + 46, w=200, h=40, html=unit, fs=28, color=SUB, weight=700, anim=n.get('anim', 'rise'), step=n.get('step'), delay=n.get('delay', 0)))
def p15(s): el(s, 's15-za')['fill'] = '#4A4B4F'; el(s, 's15-zb')['fill'] = '#232427'
def none(s): pass
SEC = [(1, 5, 0), (6, 9, 1), (10, 13, 2), (14, 18, 3), (19, 26, 4), (27, 31, 5), (32, 33, None)]
PHOTO = {1, 2, 3, 6, 10, 14, 16, 19, 31}          # 사진 · 영상이 주인공인 장은 V3 그대로
HOOK = {4: p4, 5: p5, 7: p7, 8: p8, 12: p12, 15: p15, 30: p30}
def sec(n): return next(m for a, b, m in SEC if a <= n <= b)
RC = {'#FFFFFF': INK, '#AEB8C6': SUB, '#9AA7BA': SUB, '#C9D3E3': '#D6D2C9', '#7C8AA0': SUB}
def menu(mi):
    hd = [dict(id='v4-ml', type='shape', shape='rect', x=128, y=92, w=1664, h=1, fill='rgba(236,233,226,0.16)', html='', fs=24, color=INK, anim='none')]
    for k, t in enumerate(MENU):
        on = k == mi
        hd.append(dict(id=f'v4-m{k}', type='text', x=MX[k], y=48, w=MW[k] + 8, h=40, html=t, fs=24, color=HEAD if on else '#A9A59C', weight=700 if on else 500, anim='none'))
    hd.append(dict(id='v4-mu', type='shape', shape='rect', x=MX[mi], y=90, w=MW[mi], h=4, fill=AMB, html='', fs=24, color=INK, anim='none'))
    return hd

def photo(s, n, mi):
    """사진 · 영상이 주인공인 장: 그림 · 구도 · 문구는 그대로 두고 글자 색 · 숫자 글꼴 · 메뉴 줄만 맞춘다."""
    for e in s['els']:
        c = (e.get('color') or '').upper()
        if c in RC: e['color'] = RC[c]
        if e.get('html'):
            for k, v in RC.items(): e['html'] = e['html'].replace(k, HEAD if k == '#FFFFFF' else v)
        if e['type'] == 'text' and (e.get('fs') or 0) >= 60 and (e.get('weight') or 0) >= 800: e.update(color=HEAD, ls=-0.03)
        f = e.get('fill')
        if f == '#0A0F17': e['fill'] = BG
        if isinstance(f, str) and f.startswith('rgba(255,255,255'): e['fill'] = f.replace('rgba(255,255,255', 'rgba(236,233,226')
    if n == 2:
        s['bg'] = {'off': True, 'fill': BG}
        for k in range(3):                                        # 숫자 줄: 숫자만 숫자 글꼴(한글 단위는 기본 글꼴로 나온다)
            e = el(s, f's2-stat-{k}'); m = re.match(r'<span[^>]*>(<span data-count="\d+">\d+</span>)(.)</span>(.*)', e['html'])
            e['html'] = f'<span style="font-size:72px;font-weight:400;color:{HEAD};letter-spacing:0.01em">{m.group(1)}</span><span style="font-size:30px;font-weight:700;color:{HEAD}"> {m.group(2)}</span>{m.group(3)}'
            e.update(font=NUM, y=e['y'] - 12, h=e['h'] + 12)
    if n in (6, 10, 14, 19):                                      # 부 표지: 차례 숫자를 숫자 글꼴로
        k = {6: 1, 10: 2, 14: 3, 19: 4}[n]
        el(s, f'c{k}-n').update(font=NUM, fs=54, weight=400, y=276, h=64, ls=0.02)
        el(s, f'c{k}-of').update(font=NUM, fs=54, weight=400, y=276, h=64, ls=0.02, x=188)
        el(s, f'c{k}-p').update(x=318, fs=26)
    if n == 16:                                                   # 경보 55: 12장과 같은 경고색 · 숫자 글꼴
        s['els'] = [e for e in s['els'] if e['id'] != 's16-k']
        el(s, 's16-n').update(font=NUM, fs=190, weight=400, color=WARN, ls=0.01, lh=1, x=124, y=170, w=240, h=180)
    if mi is not None and n not in (1, 2): s['els'] = menu(mi) + s['els']
    return s

PLAN = {}
for n in range(1, 34):
    if n in PHOTO: continue
    same = n > 1 and sec(n - 1) == sec(n) and (n - 1) not in (1, 2)
    PLAN[n] = (sec(n), HOOK.get(n, none), 'morph' if same else 'fade')
PTR = {1: 'fade', 2: 'fade', 3: 'fade', 6: 'fade', 10: 'fade', 14: 'fade', 16: 'morph', 19: 'fade', 31: 'morph'}
import os
KEEP = json.load(open(os.path.join(os.path.dirname(__file__), 'v4_keep.json'))) if os.path.exists(os.path.join(os.path.dirname(__file__), 'v4_keep.json')) else {}
NOTE = '[V4] 레퍼런스 처방 적용 — 색 「현장 마감」(010) · 글자 5단계와 숫자 글꼴 Bebas Neue(011, 인터넷이 없으면 기본 글꼴) · 평면 도식(017 · 013) · 위쪽 메뉴 줄(004). 문구 · 수치 · 근거 · 클릭 수는 V3 그대로(2026-12-25)'
NOTE_P = '[V4] 사진 · 영상 장 — 그림 · 구도 · 문구는 V3 그대로, 글자 색(현장 마감) · 숫자 글꼴 · 위쪽 메뉴 줄만 맞춤(2026-12-25)'

def main():
    if '--force' not in sys.argv: sys.exit('V4 는 최종본입니다. 이 도구는 V4 를 V3 에서 다시 만들어 덮어씁니다. 정말 필요하면 사용자에게 먼저 묻고 --force 로 돌리세요.')
    v3 = json.load(open(V3, encoding='utf-8'))
    try: d = json.load(open(V4, encoding='utf-8'))
    except FileNotFoundError:
        d = json.loads(json.dumps(v3)); d['id'] = d['title'] = N4; d['created'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
    d['fonts'] = [NUM]; d['accent'] = AMB
    for n, (mi, fn, tr) in PLAN.items():
        s = json.loads(json.dumps(v3['slides'][n - 1])); skin(s, mi, set(KEEP.get(str(n), []))); fn(s); s['tr'] = tr
        s['notes'] = (s.get('notes') or '') + '\n' + NOTE
        d['slides'][n - 1] = s
    for n, tr in PTR.items():
        s = json.loads(json.dumps(v3['slides'][n - 1])); photo(s, n, sec(n)); s['tr'] = tr
        s['notes'] = (s.get('notes') or '') + '\n' + NOTE_P
        d['slides'][n - 1] = s
    d['modified'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
    open(V4, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
    ix = json.load(open(D + 'index.json', encoding='utf-8')); raw = open(D + 'index.json', encoding='utf-8').read()
    if not any(i['id'] == N4 for i in ix['items']):
        b = dict(next(i for i in ix['items'] if i['id'].endswith('(소방안전관리자 120분) V3'))); b.update(id=N4, title=N4, modified=d['modified'])
        if 'created' in b: b['created'] = d['created']
        ix['items'].insert(0, b)
    else: next(i for i in ix['items'] if i['id'] == N4)['modified'] = d['modified']
    m = re.match(r'\{\n( +)', raw); open(D + 'index.json', 'w', encoding='utf-8').write(json.dumps(ix, ensure_ascii=False, indent=len(m.group(1)) if m else None) + ('\n' if raw.endswith('\n') else ''))
    print('ok', N4)
main()
