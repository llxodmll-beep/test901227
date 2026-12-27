#!/usr/bin/env python3
"""공기호흡기 V4 3차 다듬기(2026-12-27 사용자 지시: 한 장씩 박스 · 글씨 · 애니메이션을 발전).
V4 파일을 그 자리에서 고친다(같은 장을 다시 돌려도 결과가 같다).  쓰기: python3 tools/scba-deck/v4_r3.py 1 [2 …]"""
import json, sys, datetime
D = 'taestep/decks/'
N4 = '공기호흡기 착용 이론 · 실습 (소방안전관리자 120분) V4'
V4 = D + N4 + '.json'
BG, INK, HEAD, SUB, AMB, WARN = '#17181A', '#ECE9E2', '#F4F1EA', '#B9B4AA', '#E8A45C', '#F2705F'
LINE = 'rgba(236,233,226,0.16)'
NUM = 'Bebas Neue'
def el(s, i): return next(e for e in s['els'] if e['id'] == i)
def drop(s, *ids): s['els'] = [e for e in s['els'] if e['id'] not in ids and not any(e['id'].startswith(p[:-1]) for p in ids if p.endswith('*'))]
def T(i, x, y, w, h, html, fs=24, color=INK, weight=500, **kw):
    return dict(dict(id=i, type='text', x=x, y=y, w=w, h=h, html=html, fs=fs, color=color, weight=weight, align='left', lh=1.3, anim='rise'), **kw)
def R(i, x, y, w, h, fill=LINE, **kw):
    return dict(dict(id=i, type='shape', shape='rect', x=x, y=y, w=w, h=h, fill=fill, html='', fs=24, color=INK, radius=0, anim='wipe'), **kw)
def big(n, unit, size=76, usz=30):
    return f'<span style="font-size:{size}px;font-weight:400;color:{HEAD};letter-spacing:0.01em">{n}</span><span style="font-size:{usz}px;font-weight:700;color:{HEAD}"> {unit}</span>'
def cnt(v): return f'<span data-count="{v}">{v}</span>'
def note(s, n, t):
    k = f'[V4 3차 {n}장]'; s['notes'] = '\n'.join(l for l in (s.get('notes') or '').split('\n') if not l.startswith(k)) + f'\n{k} {t}'

def p1(s):
    # 한 줄로 흘려 쓴 「교육생 약 80명 · 120분 · 2인 1조 착용 실습」 → 숫자 세 칸(가는 선 사이, 숫자는 굴러서 멈춤)
    drop(s, 's0007', 'r3-1*')
    el(s, 's0001').update(y=206, delay=0)
    el(s, 's0004').update(y=268, delay=0.15)
    el(s, 's0005').update(y=580, delay=0.85)
    X = [128, 420, 712]; lab = ['교육생', '교육 시간', '착용 실습']
    val = [f'<span style="font-size:30px;font-weight:700;color:{HEAD}">약 </span>' + big(cnt(80), '명'), big(cnt(120), '분'),
           big('2', '인') + '&nbsp;' + big('1', '조')]
    add = [R('r3-1l', 128, 676, 820, 1, delay=1.05, dur=0.7)]
    for k in range(3):
        if k: add.append(R(f'r3-1v{k}', X[k] - 28, 700, 1, 104, anim='fade', delay=1.15 + k * 0.1))
        add.append(T(f'r3-1a{k}', X[k], 696, 250, 36, lab[k], 24, SUB, 600, ls=0.06, delay=1.15 + k * 0.1))
        add.append(T(f'r3-1b{k}', X[k], 728, 262, 84, val[k], 24, HEAD, 600, font=NUM, lh=1.1, delay=1.2 + k * 0.1, **({'count': 'odo'} if k < 2 else {})))
    i = next(j for j, e in enumerate(s['els']) if e['id'] == 's0010'); s['els'][i:i] = add
    el(s, 's0010').update(anim='wipe', delay=1.6, dur=0.7)
    el(s, 's0011').update(delay=1.75); el(s, 's0012').update(delay=1.8)
    note(s, 1, '아래 한 줄 정보를 숫자 세 칸(교육생 약 80명 · 교육 시간 120분 · 착용 실습 2인 1조)으로, 가는 선이 먼저 그어지고 숫자가 굴러서 멈춤. 문구 · 수치는 그대로(「교육 시간」 꼬리표만 더함)')

FN = {1: p1}
def main():
    d = json.load(open(V4, encoding='utf-8'))
    for a in sys.argv[1:]:
        n = int(a); FN[n](d['slides'][n - 1]); print('ok', n)
    d['modified'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
    open(V4, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
    p = D + 'index.json'; ix = json.load(open(p, encoding='utf-8'))
    for i in ix['items']:
        if i['id'] == N4: i['modified'] = d['modified']
    raw = open(p, encoding='utf-8').read(); ind = 1 if raw.startswith('{\n "') else 2 if raw.startswith('{\n  "') else None
    open(p, 'w', encoding='utf-8').write(json.dumps(ix, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else ''))
main()
