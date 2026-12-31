# 레퍼런스 054 · 052 · 058 — 한 장씩 직접 그린 견본 붙이기 (2026-12-31 사용자 지시 「예시 붙이기」)
# 쓰는 법: python3 tools/ref-daily/ex_small.py 054|052|058   교안 JSON 을 그 자리에서 고친다. 편마다 한 번만 돌린다.
# 견본은 모두 우리가 CSS 로 직접 그린 것이다(소방청 캐릭터 · 사이트 화면 · 실제 기기 배치를 옮기지 않음).
import json, glob, sys

NUM = sys.argv[1]
P = glob.glob('taestep/decks/레퍼런스 %s*.json' % NUM)[0]
D = json.load(open(P, encoding='utf-8'))
S = {s['id']: s for s in D['slides']}
if any(e['id'].startswith('x-') for s in D['slides'] for e in s['els']):
    sys.exit('이미 견본이 붙어 있습니다 — 다시 돌리지 않습니다')

NAVY, ORG, MUTE, LINE, PALE = '#0B1B33', '#E8590C', '#4A5A75', '#B8C2D3', '#EEF2F8'
FONT = "Pretendard,'Noto Sans KR',sans-serif"
n = [0]


def nid(k):
    n[0] += 1
    return 'x-%s-%02d' % (k, n[0])


def d(st, inner=''):
    return '<div style="position:absolute;%s">%s</div>' % (st, inner)


def box(w, h, bg, *kids, extra=''):
    return '<div style="width:%dpx;height:%dpx;position:relative;overflow:hidden;background:%s;%s">%s</div>' % (w, h, bg, extra, ''.join(kids))


def dpv(k, x, y, w, h, html, **kw):
    e = {'id': nid(k), 'type': 'dpv', 'x': x, 'y': y, 'w': w, 'h': h, 'bw': w, 'bh': h, 'html': html, 'anim': 'fade', 'dur': 0.5, 'rd': 0}
    e.update(kw)
    return e


def txt(k, x, y, w, h, html, fs=24, color=MUTE, weight=600, **kw):
    e = {'id': nid(k), 'type': 'text', 'x': x, 'y': y, 'w': w, 'h': h, 'html': html, 'fs': fs, 'color': color, 'weight': weight, 'align': 'center', 'lh': 1.3, 'anim': 'fade', 'dur': 0.4, 'rd': 0}
    e.update(kw)
    return e


def bar(x, y, w, h=8, c='#B9BEC8'):
    return d('left:%dpx;top:%dpx;width:%dpx;height:%dpx;background:%s;border-radius:2px' % (x, y, w, h, c))


def put(key, els):
    s = S[key]
    k = s['els'].index(next(e for e in s['els'] if e.get('html') == '시킬 말'))
    s['els'][k:k] = els


def note(key, t):
    S[key]['notes'] = t + '\n' + (S[key].get('notes') or '')


BORDER = 'box-shadow:inset 0 0 0 2px #8F97A6;border-radius:8px'

if NUM == '054':
    # 9장: 캐릭터 자리만 비운 시안 두 장
    tb = next(e for e in S['pick']['els'] if e['type'] == 'table')
    tb.update(w=1180, fs=26)
    SLOT = "border:3px dashed %s;box-sizing:border-box;border-radius:10px;color:%s;font:800 24px/1.2 %s;display:flex;align-items:center;justify-content:center" % (ORG, ORG, FONT)
    COVER = box(236, 300, '#FFFFFF', bar(20, 30, 130, 20, NAVY), bar(20, 60, 96, 20, NAVY), bar(20, 104, 110), bar(20, 122, 84),
                d('left:122px;top:138px;width:96px;height:144px;' + SLOT, '자리'), extra=BORDER)
    STOP = box(236, 300, '#FFFFFF', bar(20, 26, 120, 14, NAVY),
               d('left:20px;top:96px;width:64px;height:64px;border-radius:50%;border:8px solid #C0392B;box-sizing:border-box'), d('left:48px;top:96px;width:8px;height:64px;background:#C0392B;transform:rotate(45deg)'),
               bar(20, 176, 96, 12, '#C0392B'), bar(20, 198, 76),
               d('left:126px;top:84px;width:92px;height:138px;' + SLOT, '자리'), bar(20, 262, 150), extra=BORDER)
    put('pick', [dpv('pick', 1316, 256, 236, 300, COVER, step=1, delay=0.2), dpv('pick', 1572, 256, 236, 300, STOP, step=1, delay=0.3),
                 txt('pick', 1316, 566, 236, 70, '표지<br>제목 반대쪽', step=1, delay=0.3), txt('pick', 1572, 566, 236, 70, '금지 안내<br>문장 바로 옆', step=1, delay=0.4),
                 txt('pick', 1316, 660, 492, 110, '시안에는 캐릭터 자리만 비워 둔다 — 그림은 화면에서 받아 나중에 놓는다', color=NAVY, weight=700, step=1, delay=0.5)])
    note('pick', '[견본] 오른쪽 두 장은 캐릭터가 들어갈 자리(점선)만 비운 시안의 모양을 우리가 직접 그린 것이다. 캐릭터 그림은 싣지 않는다(소방청 캐릭터 — 10장). 동작 스무 가지의 모습은 사이트 화면에서 본다.')

if NUM == '052':
    # 3장: 네 칸마다 그 걸음의 모양
    for e in S['how']['els']:
        if e['type'] == 'text' and e.get('h') == 432:
            e.update(h=222, fs=33, lh=1.4)
    LAMP = 'width:14px;height:14px;border-radius:50%;background:#7C8492'

    def panel(x, y):   # 여러 제품에 공통인 모양만 — 상자 · 표시등 줄 · 스위치 줄
        k = [d('left:%dpx;top:%dpx;width:104px;height:124px;background:#D5D9E0;border:3px solid #5B6472;box-sizing:border-box;border-radius:4px' % (x, y)),
             d('left:%dpx;top:%dpx;width:20px;height:20px;border-radius:50%%;background:#7C8492' % (x + 16, y + 14))]
        for r in range(2):
            for c in range(4):
                k.append(d('left:%dpx;top:%dpx;%s' % (x + 14 + c * 21, y + 48 + r * 22, LAMP)))
        for c in range(4):
            k.append(d('left:%dpx;top:%dpx;width:14px;height:20px;background:#5B6472;border-radius:2px' % (x + 14 + c * 21, y + 94)))
        return ''.join(k)

    def browser(*kids):
        return box(351, 200, '#F4F6FA', d('left:0;top:0;width:351px;height:26px;background:#C9CED6'),
                   *[d('left:%dpx;top:8px;width:10px;height:10px;border-radius:50%%;background:#8A919E' % (10 + 16 * i)) for i in range(3)], *kids, extra=BORDER)

    M1 = box(351, 200, PALE, d('left:70px;top:22px;width:258px;height:96px;border-radius:16px 16px 4px 16px;background:' + NAVY), bar(92, 46, 200, 10, '#8FA0B8'), bar(92, 66, 214, 10, '#8FA0B8'), bar(92, 86, 150, 10, '#8FA0B8'),
             d("left:188px;top:134px;width:140px;height:44px;border:3px solid %s;box-sizing:border-box;border-radius:8px;color:%s;font:800 24px/38px %s;text-align:center;background:#fff" % (ORG, ORG, FONT), '원문 붙임'), extra='border-radius:8px')
    M2 = box(351, 200, '#2B2D31', d('left:0;top:0;width:351px;height:200px;background:repeating-linear-gradient(0deg,rgba(255,255,255,.07) 0 1px,transparent 1px 25px),repeating-linear-gradient(90deg,rgba(255,255,255,.07) 0 1px,transparent 1px 25px)'),
             d('left:0;top:150px;width:351px;height:2px;background:#C0392B'), d('left:175px;top:0;width:2px;height:200px;background:#3E8E41'),
             d('left:124px;top:38px;width:104px;height:124px;border:2px solid #F2A65A;box-sizing:border-box;background:rgba(213,217,224,.25)'),
             d('left:228px;top:46px;width:18px;height:124px;border:2px solid #F2A65A;box-sizing:border-box;transform:skewY(24deg);transform-origin:left top;background:rgba(213,217,224,.12)'), extra='border-radius:8px')
    M3 = browser(panel(124, 50), d("left:252px;top:76px;font:800 54px/1 %s;color:%s" % (FONT, MUTE), '⟲'))
    M4 = browser(panel(22, 50), d('left:150px;top:38px;width:186px;height:150px;background:#fff;border:2px solid %s;box-sizing:border-box;border-radius:6px' % LINE),
                 d("left:162px;top:50px;width:34px;height:34px;border-radius:50%%;background:%s;color:#fff;font:800 24px/34px %s;text-align:center" % (ORG, FONT), '1'),
                 bar(206, 60, 110, 12, NAVY), bar(162, 100, 160), bar(162, 118, 140), bar(162, 136, 150), bar(162, 160, 70, 14, ORG))
    ON = '<div style="width:20px;height:20px;border-radius:50%;background:#E5281E;box-shadow:0 0 0 5px rgba(229,40,30,.25),0 0 14px 6px rgba(229,40,30,.55)"></div>'
    put('how', [dpv('how', 138, 590, 351, 200, M1, step=1, delay=0.25), dpv('how', 569, 590, 351, 200, M2, step=2, delay=0.25),
                dpv('how', 1000, 590, 351, 200, M3, step=3, delay=0.25), dpv('how', 1000 + 124 + 16, 590 + 50 + 14, 20, 20, ON, step=3, delay=1.3, anim='pop'),
                dpv('how', 1431, 590, 351, 200, M4, step=4, delay=0.25), dpv('how', 1431 + 22 + 16, 590 + 50 + 14, 20, 20, ON, step=4, delay=0.5)])
    for e in S['how']['els']:
        if e['id'] == 'kk':
            e['html'] = e['html'].rstrip() + ' · 그림은 모양만 보인 견본'
    note('how', '[견본] 카드 아래 그림 넷은 걸음마다의 모양을 우리가 직접 그린 것이다 — 1 요청 글과 붙인 원문, 2 Blender 화면의 모형, 3 브라우저에서 돌려 보는 장면(셋째 클릭 1초쯤 뒤 표시등 하나가 켜진다 = 「누를 수 있는」), 4 오른쪽 안내 패널이 붙은 교육자료. 수신기는 상자 · 표시등 줄 · 스위치 줄만 그린 것이고 실제 기기의 배치 · 표시등 이름이 아니다. 사이트 예제 화면을 옮긴 것도 아니다.')

if NUM == '058':
    # 6장: 종합 방식 여섯 — 누가 쓰고 누가 판정하나
    def c(g='', col=NAVY, s=32):
        return '<span style="width:%dpx;height:%dpx;border-radius:50%%;background:%s;color:#fff;font:800 24px/%dpx %s;text-align:center;display:block;flex:none">%s</span>' % (s, s, col, s, FONT, g)

    def col(*k):
        return '<div style="display:flex;flex-direction:column;gap:4px">%s</div>' % ''.join(k)

    AR = '<span style="font:800 34px/1 %s;color:%s">→</span>' % (FONT, MUTE)
    J = c('', ORG, 44)

    def row(*k):
        return '<div style="width:236px;height:112px;display:flex;align-items:center;justify-content:flex-end;gap:9px">%s</div>' % ''.join(k)

    GR = '<span style="width:40px;height:22px;border-radius:6px;border:3px solid %s;box-sizing:border-box;display:block"></span>' % NAVY
    DG = {'일반': row(col(c(), c(), c()), AR, J),
          '브레인스토밍': row(col(c(), c(), c()), AR, col(GR, GR, GR), AR, c('3', ORG, 44)),
          '찬반 투표': row(col(c('O'), c('X'), c('O')), AR, J),
          '정반합': row(col(c('+'), c('−')), AR, J),
          '티키타카': row(c(), '<span style="font:800 28px/1 %s;color:%s">⇄</span>' % (FONT, NAVY), c(), AR, J),
          '다면 평가': row(c(), AR, col(c('', '#5B6B85', 28), c('', '#5B6B85', 28), c('', '#5B6B85', 28)), AR, J)}
    add = []
    els = S['synth']['els']
    for e in els:
        if e['type'] == 'text' and e.get('html') in DG and e.get('h') == 114:
            add.append(dpv('synth', e['x'] + 262, e['y'] + 1, 236, 112, DG[e['html']], step=e['step'], delay=0.2))
            e['w'] = 250
    put('synth', add)
    for e in els:
        if e['id'] == 'kk':
            e['html'] = e['html'].rstrip() + ' · 주황 = 평가(심판) AI'
    note('synth', '[견본] 카드 오른쪽 위 도식은 우리가 직접 그린 것이다 — 남색 원 = 답을 쓰는 AI, 주황 원 = 평가(심판) AI. 일반: 셋이 답하고 하나가 평가 / 브레인스토밍: 묶은 뒤 상위 3개 / 찬반 투표: 찬성 · 반대를 밝히고 판정 / 정반합: 긍정(+)과 반론(−)을 통합 / 티키타카: 둘이 번갈아 토론 뒤 판정 / 다면 평가: 초안 하나를 여럿이 리뷰한 뒤 종합. 원의 개수는 보기일 뿐이고 프로그램의 실제 AI 수 설정이 아니다.')

json.dump(D, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', NUM, sum(1 for s in D['slides'] for e in s['els'] if e['id'].startswith('x-')), '요소')
