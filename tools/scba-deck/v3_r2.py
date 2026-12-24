# 공기호흡기 V3 2차 다듬기(2026-12-24 사용자 지시): 장마다 내용에 맞는 도식 · 입체 블록 · 장 넘김을 더한다.
# 지금 교안을 그 자리에서 고친다(다시 만들지 않음). 쓰기: python3 tools/scba-deck/v3_r2.py tr 4 5
import json, sys
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분) V3.json'
d = json.load(open(P, encoding='utf-8'))
GREY, WHITE, AMB = '#AEB8C6', '#FFFFFF', '#E8A45C'
def el(s, i): return next(e for e in s['els'] if e['id'] == i)
def drop(s, *ids): s['els'] = [e for e in s['els'] if e['id'] not in ids]
def put(s, e):
    drop(s, e['id']); s['els'].append(e)
def T(i, x, y, w, h, html, fs, color=WHITE, weight=500, align='left', **kw):
    return dict(id=i, type='text', x=x, y=y, w=w, h=h, html=html, fs=fs, color=color, weight=weight, align=align, lh=kw.pop('lh', 1.4), anim=kw.pop('anim', 'rise'), **kw)
def B(i, x, y, w, h, fill, depth=16, **kw):
    return dict(id=i, type='shape', shape='block', x=x, y=y, w=w, h=h, fill=fill, depth=depth, html=kw.pop('html', ''), fs=kw.pop('fs', 24), color=kw.pop('color', WHITE), radius=0, anim=kw.pop('anim', 'rise'), **kw)
def note(s, n, t):
    k = f'[V3 2차 {n}장]'
    s['notes'] = '\n'.join(l for l in s['notes'].split('\n') if not l.startswith(k)) + f'\n{k} {t}'

def tr(_=None):
    # 장 넘김: 부 표지 = 다가오며(zoom), 부 안의 장 = 옆에서 덮기(cover — 앞 장이 그대로 있고 새 장이 덮음, 빈 틈이 안 보임), 처음 · 실습 진행판 · 마무리 · 부록 = 겹치기(fade)
    for i, s in enumerate(d['slides'], 1):
        s['tr'] = 'zoom' if i in (6, 10, 14, 19) else 'fade' if i in (1, 2, 3, 26, 31, 32, 33) else 'cover'

def p4(s):
    # 가는 막대 → 시간 비율 그대로의 입체 막대 + 분 눈금
    D = 14
    for k in range(4):
        bg, b = el(s, f's4-bg{k}'), el(s, f's4-b{k}')
        bg.update(y=236, h=70, w=b['w'] - D if b['w'] > 80 else b['w'] - 8, fill='rgba(255,255,255,0.07)')
        b.update(shape='block', depth=D if b['w'] > 80 else 8, y=222, h=84, fill=AMB if k == 2 else '#7C8AA0', anim='wipe', dur=1.3 if k == 2 else 0.7)
    el(s, 's4-b0').update(html='이론', fs=26, color='#0B1626', weight=800)
    el(s, 's4-b2').update(html='직접 써 보는 시간', fs=28, color='#1A1206', weight=800)
    for i, (x, t, al) in enumerate([(128, '0', 'left'), (372, '20', 'center'), (441, '24', 'center'), (1650, '112', 'center'), (1672, '120분', 'right')]):
        w = 120 if al != 'center' else 66
        put(s, T(f's4-tk{i}', x, 316, w, 36, t, 24, GREY, 500, al, font='mono', anim='fade', delay=0.5 + i * 0.08))
    el(s, 's4-tk3').update(x=1560, w=90, align='right'); el(s, 's4-tk4').update(x=1672, w=120)
    for k in range(4):
        Y = 376 + 100 * k
        el(s, f's4-r{k}')['y'] = Y
        el(s, f's4-n{k}').update(y=Y + 14, fs=48, h=70); el(s, f's4-m{k}')['y'] = Y + 20; el(s, f's4-d{k}')['y'] = Y + 28
    el(s, 's4-r4')['y'] = 776
    el(s, 's4-gk')['y'] = 830; el(s, 's4-g')['y'] = 818; el(s, 's4-g2')['y'] = 884
    note(s, 4, '위 막대를 시간 비율 그대로의 입체 막대(이론 20 · 안내 4 · 실습 88 · 정리 8)로 바꾸고 분 눈금(0 · 20 · 24 · 112 · 120)을 붙임. 클릭 4번 그대로.')

def p5(s):
    # 줄 목록 → 올라가는 계단(입체 블록 3단): 업무 → 훈련 · 교육 → 연 1회, 맨 위에서 결론으로
    refs = [el(s, f's5-l{k}')['html'] for k in range(3)]
    drop(s, 's5-r0', 's5-r1', 's5-r2', 's5-r3', 's5-l0', 's5-l1', 's5-l2')
    H = [76, 146, 216]; BOT = 700
    for k in range(3):
        x = 128 + 555 * k; top = BOT - H[k]; st = k + 1
        put(s, B(f's5-b{k}', x, top, 548, H[k], '#22344F' if k < 2 else '#2E4466', 18, html=refs[k], fs=24, color=GREY, weight=500, align='left', step=st, dur=0.9))
        el(s, f's5-n{k}').update(x=x, y=top - 202, w=80, h=40, fs=26, step=st, delay=0.25)
        el(s, f's5-h{k}').update(x=x, y=top - 160, w=530, h=60, fs=40, step=st, delay=0.3)
        el(s, f's5-d{k}').update(x=x, y=top - 96, w=520, h=88, fs=28, step=st, delay=0.4)
    el(s, 's5-d0')['html'] = '소방시설 관리 · 소방훈련과 교육<br>화재 시 초기대응'
    el(s, 's5-ck').update(y=800, delay=1.0); el(s, 's5-c').update(y=784, delay=1.1)
    note(s, 5, '세 줄 목록을 올라가는 계단(입체 블록 3단)으로 바꿈 — 근거 조문은 블록 앞면에. 문구 · 클릭 3번 그대로.')

FIX = {'tr': tr, '4': p4, '5': p5}
for a in sys.argv[1:]: FIX[a](d['slides'][int(a) - 1] if a.isdigit() else None)
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
print('ok', sys.argv[1:])
