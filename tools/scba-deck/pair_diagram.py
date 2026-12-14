"""공기호흡기 교안 21장(id pair) 「둘 다 한 번씩 씁니다」를 20장처럼 도식으로: A(착용자) ↔ B(확인자)가 마주 보고,
   읽어 주기(B→A) · 복창(A→B) 화살표 위로 빛이 오간다. 글 내용(8줄)은 그대로 자리만 옮긴다. (2026-12-14) 다시 돌려도 같다."""
import json, sys, time
p = sys.argv[1]; d = json.load(open(p))
s = [x for x in d['slides'] if x['id'] == 'pair'][0]
if any(e['id'] == 'pr-arA' for e in s['els']): print('이미 적용됨'); sys.exit()
keep = {e['id']: e for e in s['els']}
head = [keep[k] for k in ('hdline', 'hdkick', 's0489', 'hdbadge')]
stage = dict(keep['s0465']); stage.update(x=128, y=290, w=1664, h=580); stage.pop('step', None); stage['anim'] = 'fade'
key = dict(keep['s0491']); key['step'] = 5
O, B = '#E8590C', '#4A9BFF'
def T(id, x, y, w, h, html, fs, step, color='fg', weight=400, align='left', anim='rise', delay=0):
    e = dict(id=id, type='text', x=x, y=y, w=w, h=h, html=html, fs=fs, color=color, weight=weight, align=align, lh=1.35, step=step, anim=anim)
    if delay: e['delay'] = delay
    return e
def C(id, x, fill, txt, step):
    return dict(id=id, type='shape', x=x, y=336, w=164, h=164, shape='ellipse', fill=fill, html=txt, fs=76, color='#FFFFFF', weight=800, radius=16, step=step, anim='pop')
def PILL(id, x, w, html, step, delay=0, trace=False):
    e = dict(id=id, type='shape', x=x, y=744, w=w, h=86, shape='round', fill='#163A68', html=html, fs=30, color='#FFFFFF', radius=18, weight=600, step=step, anim='rise')
    if delay: e['delay'] = delay
    if trace: e.update(idle='trace', idleC='255,140,60', idleA=0.6, idleP=8, idleAt=0.3)
    return e
def ARROW(id, y, color, rgb, rev, step, delay=0):
    e = dict(id=id, type='line', x=304, y=y, w=1312, h=0, stroke=color, sw=5, arrow='end', step=step, anim='wipe', dur=0.9,
             idle='travel', idleC=rgb, idleA=0.9, idleP=3.4, idleAt=0.6 + delay)
    if rev: e['rev'] = True
    if delay: e['delay'] = delay
    return e
els = head + [stage,
    # 1 · A 착용자
    C('pr-A', 206, O, 'A', 1),
    T('pr-At', 400, 350, 560, 66, '착용자', 48, 1, 'title', 700),
    T('pr-As', 400, 424, 560, 48, '카드 순서대로 착용', 31, 1),
    PILL('pr-Ap', 168, 520, '이상하면 <span style="color:#FFA94D;font-weight:700">즉시 손을 든다</span>', 1, 0.3),
    # 2 · B 확인자
    C('pr-B', 1550, B, 'B', 2),
    T('pr-Bt', 960, 350, 560, 66, '확인자', 48, 2, 'title', 700, 'right'),
    T('pr-Bs', 960, 424, 560, 48, '끈 꼬임 · 밸브 · 압력계 확인', 31, 2, align='right'),
    PILL('pr-Bp', 1232, 520, '<span style="color:#9CC3FF;font-weight:700">압력 값을 읽어 줌</span>', 2, 0.3),
    # 3 · 주고받기: B→A 읽어 주기, A→B 복창
    T('pr-r1', 560, 508, 800, 48, '카드를 한 줄씩 읽어 줌', 30, 3, '#C9D3E3', 600, 'center', 'fade'),
    ARROW('pr-arB', 552, B, '140,195,255', True, 3),
    T('pr-r2', 560, 622, 800, 48, '단계마다 <span style="color:#E8590C;font-weight:700">소리 내어 복창</span>', 30, 3, '#C9D3E3', 600, 'center', 'fade', 0.7),
    ARROW('pr-arA', 666, O, '255,140,60', False, 3, 0.7),
    # 4 · 교대
    PILL('pr-sw', 712, 496, '끝나면 면체 소독 → <span style="color:#FFA94D;font-weight:700">역할 교대</span>', 4, 0, True),
    key]
s['els'] = els
s['notes'] = ('[시간] 1분 · 클릭 5번\n'
 '(클릭) "A는 착용자입니다. 카드 순서대로 씁니다. 어지럽거나 답답하면 참지 말고 바로 손을 드십시오."\n'
 '(클릭) "B는 확인자입니다. 끈이 꼬였는지, 밸브가 열렸는지 보고, 압력계가 몇을 가리키는지 소리 내어 읽어 줍니다."\n'
 '(클릭) "B가 카드를 한 줄씩 읽어 주면, A는 그 단계를 하면서 소리 내어 복창합니다. 화살표처럼 말이 오가야 합니다."\n'
 '(클릭) "A가 끝나면 B가 면체를 소독해서 넘기고, 역할을 바꿉니다. 둘 다 한 번씩 씁니다."\n'
 '(클릭) 핵심 띠 — "복창은 확인자가 틀린 단계를 바로 잡게 해 줍니다."\n'
 '[화면] 2026-12-14 도식으로 바꿈: A ↔ B 마주 보기, 읽어 주기(파랑 B→A) · 복창(주황 A→B) 화살표에 빛이 오감. 글 8줄은 그대로.\n'
 '[출처] 「공기호흡기 착용 교육 구성안(소방안전관리자 120분)」 Ⅴ 실습 구성(짝 역할)')
now = time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime()); d['modified'] = now
open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
ip = 'taestep/decks/index.json'; raw = open(ip).read(); x = json.loads(raw)
for it in x['items']:
    if it['id'] == d['id']: it['modified'] = now
open(ip, 'w', encoding='utf-8').write(json.dumps(x, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
print('ok', len(els))
