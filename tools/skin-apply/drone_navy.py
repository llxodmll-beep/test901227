#!/usr/bin/env python3
"""드론 교안(흰색 판)을 복사해 스킨 「결재 남색」(taestep/skins.html#rep-1)을 입힌 판을 만든다.
- 원본 두 판(어두운 · 흰색)은 건드리지 않는다. 결과: taestep/decks/현장지휘관의 두 번째 눈 드론 활용 전략 (결재 남색).json
- 다시 돌리면 웹에서 고친 「결재 남색」 판의 내용이 사라진다 — 돌리기 전에 사용자에게 묻는다.
- 색 규칙: 주황(강조) → 남색 #1F4E9C(어두운 사진 장의 글 · 선은 밝은 남색 #8FB4F0), 청록(둘째 색) → 둘째 강조 #B4530A(어두운 장 #E9B26B),
  제목 · 본문 · 보조 글은 스킨 값으로, 짙은 갈색 면 → 짙은 남색. 그림 파일 안의 색은 바꾸지 못한다."""
import json, re, colorsys, sys, datetime
SRC = 'taestep/decks/현장지휘관의 두 번째 눈 드론 활용 전략 (화이트).json'
NAME = '현장지휘관의 두 번째 눈 드론 활용 전략 (결재 남색)'
ACC, ACC_D, A2, A2_D = '#1F4E9C', '#8FB4F0', '#B4530A', '#E9B26B'
EXACT_L = {'#0F172A': '#0B1F3A', '#334155': '#1F2D3D', '#252F3C': '#1F2D3D', '#475465': '#1F2D3D', '#64748B': '#5B6B7E', '#637185': '#5B6B7E'}
INK = {'#1A0D04', '#1C1410'}
LIT = re.compile(r'#[0-9a-fA-F]{6}\b|rgba?\(\s*[\d.]+\s*,\s*[\d.]+\s*,\s*[\d.]+\s*(?:,\s*[\d.]+\s*)?\)')
PROP = re.compile(r'(fill|stroke|color|background(?:-color)?|stop-color|border[a-z-]*|box-shadow|text-shadow)\s*[:=]')
stat = {}

def parse(c):
    if c[0] == '#': return [int(c[i:i + 2], 16) for i in (1, 3, 5)], None
    n = [float(x) for x in re.findall(r'[\d.]+', c)]
    return [int(round(v)) for v in n[:3]], (n[3] if len(n) > 3 else None)
def fmt(hexc, a, like):
    if a is None and like[0] == '#': return hexc
    r, g, b = [int(hexc[i:i + 2], 16) for i in (1, 3, 5)]
    return f'rgb({r}, {g}, {b})' if a is None else f'rgba({r},{g},{b},{a:g})'
def kind(rgb):
    h, l, s = colorsys.rgb_to_hls(*[v / 255 for v in rgb]); h *= 360
    if 8 <= h <= 40 and s >= .55 and .3 <= l <= .8: return 'orange'
    if 175 <= h <= 200 and s >= .5 and .25 <= l <= .7: return 'cyan'
    return ''
def swap(c, dark, big):
    rgb, a = parse(c); hx = '#%02X%02X%02X' % tuple(rgb); k = kind(rgb); out = None
    if k == 'orange': out = ACC if (not dark or big) else ACC_D
    elif k == 'cyan': out = A2_D if dark else A2
    elif hx in INK: out = '#0B1F3A'  # 주황 기운의 짙은 갈색 면 → 짙은 남색 면
    elif not dark and hx in EXACT_L: out = EXACT_L[hx]
    if not out: return c
    stat[(k or 'neutral', 'D' if dark else 'L')] = stat.get((k or 'neutral', 'D' if dark else 'L'), 0) + 1
    return fmt(out, a, c)
def is_dark(s):
    b = json.dumps(s.get('bg')); return 'rgb(9, 13, 20)' in b or '#101720' in b

def main():
    d = json.load(open(SRC, encoding='utf-8'))
    for s in d['slides']:
        dk = is_dark(s)
        for e in s.get('els', []):
            sized = min(e.get('w', 0), e.get('h', 0)) > 12
            for key in ('color', 'fill', 'stroke', 'html'):
                v = e.get(key)
                if not isinstance(v, str): continue
                if key == 'html':
                    # 옮긴 요소(dpv) · 글 안의 색: 바로 앞의 속성 이름으로 면(fill · background)인지 본다
                    def rep(m):
                        pre = PROP.findall(v[max(0, m.start() - 40):m.start()])
                        face = bool(pre) and pre[-1].startswith(('fill', 'background')) and e.get('type') == 'dpv' and e.get('kind') == 'shape'
                        _, a = parse(m.group(0))
                        return swap(m.group(0), dk, face and sized and (a is None or a >= .5))
                    e[key] = LIT.sub(rep, v)
                else:
                    big = False
                    if key == 'fill' and e.get('type') == 'shape' and LIT.fullmatch(v):
                        _, a = parse(v); big = sized and (a is None or a >= .5)
                    e[key] = LIT.sub(lambda m: swap(m.group(0), dk, big), v)
        if not dk and isinstance(s.get('bg'), dict):
            s['bg']['fill'] = '#FFFFFF'
            if s['bg'].get('src') == 'media/drone2nd-white-bg.jpg': s['bg']['src'] = 'media/drone2nd-navy-bg.jpg'
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
    d.update(id=NAME, title='현장지휘관의 두 번째 눈, 드론 활용 전략 (결재 남색)', theme='paper', accent=ACC, created=now, modified=now, folder='')
    d.pop('guestFrom', None)
    json.dump(d, open(f'taestep/decks/{NAME}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    ix = json.load(open('taestep/decks/index.json', encoding='utf-8'))
    ix['items'] = [x for x in ix['items'] if x['id'] != NAME]
    src = next(x for x in ix['items'] if x['id'].endswith('(화이트)'))
    ix['items'].append(dict(src, id=NAME, title=d['title'], subtitle='스킨 「결재 남색」 · 흰 바탕 · 남색 하나', modified=now, folder=''))
    json.dump(ix, open('taestep/decks/index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(d['slides']), 'slides', stat)
if __name__ == '__main__': main()
