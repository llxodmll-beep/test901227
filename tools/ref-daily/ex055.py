# 레퍼런스 055 「소방 포스터 · 카드뉴스 · 웹툰」 — 기준 옆에 직접 그린 견본 붙이기
# (2026-12-31 사용자 지시 「예시 붙이기」) 교안 JSON 을 그 자리에서 고친다. 한 번만 돌린다.
# 견본은 모두 우리가 CSS 로 직접 그린 것이다(수상작 · 기관 카드뉴스 그림을 옮기지 않음). 행사 이름 · 문구는 가상이다.
import json, glob, sys

P = glob.glob('taestep/decks/레퍼런스 055*.json')[0]
D = json.load(open(P, encoding='utf-8'))
S = {s['id']: s for s in D['slides']}
if any(e['id'].startswith('x-') for s in D['slides'] for e in s['els']):
    sys.exit('이미 견본이 붙어 있습니다 — 다시 돌리지 않습니다')

NAVY, MUTE = '#0B1B33', '#4A5A75'
PAPER, INK, SA, SB, GRAY = '#F5F1E8', '#1B1F27', '#D9480F', '#2E5E8C', '#B9B4A8'   # 종이 · 먹 · 별색 둘
FONT = "Pretendard,'Noto Sans KR',sans-serif"
n = [0]


def nid(k):
    n[0] += 1
    return 'x-%s-%02d' % (k, n[0])


def d(st, inner=''):
    return '<div style="position:absolute;%s">%s</div>' % (st, inner)


def box(w, h, bg, *kids, extra=''):
    return '<div style="width:%dpx;height:%dpx;position:relative;overflow:hidden;background:%s;%s">%s</div>' % (w, h, bg, extra, ''.join(kids))


def dpv(k, x, y, w, h, html, bw=None, bh=None, **kw):
    e = {'id': nid(k), 'type': 'dpv', 'x': x, 'y': y, 'w': w, 'h': h, 'bw': bw or w, 'bh': bh or h, 'html': html, 'anim': 'fade', 'dur': 0.5, 'rd': 0}
    e.update(kw)
    return e


def txt(k, x, y, w, h, html, fs=24, color=MUTE, weight=600, **kw):
    e = {'id': nid(k), 'type': 'text', 'x': x, 'y': y, 'w': w, 'h': h, 'html': html, 'fs': fs, 'color': color, 'weight': weight, 'align': 'left', 'lh': 1.25, 'anim': 'fade', 'dur': 0.4, 'rd': 0}
    e.update(kw)
    return e


def bar(x, y, w, h=8, c=GRAY):
    return d('left:%dpx;top:%dpx;width:%dpx;height:%dpx;background:%s;border-radius:2px' % (x, y, w, h, c))


# ── 8장: 디자인 방향 다섯 — 작은 포스터 견본(200×283) ──
BORDER = 'box-shadow:inset 0 0 0 1px #8F8A7E'
EXT = d('left:%dpx;top:%dpx;width:22px;height:44px;border-radius:5px;background:' + SA) + d('left:%dpx;top:%dpx;width:10px;height:10px;background:' + INK)
M_SCENE = box(200, 283, PAPER,
              d('left:0;top:0;width:200px;height:178px;background:#D7E0E6'), d('left:0;top:150px;width:200px;height:28px;background:#B7BFC4'),
              d('left:26px;top:34px;width:70px;height:118px;background:#F5F1E8;border:4px solid %s;box-sizing:border-box' % SB), d('left:80px;top:92px;width:7px;height:7px;border-radius:50%;background:' + INK),
              d('left:116px;top:52px;width:58px;height:44px;background:#F5F1E8;border:3px solid %s;box-sizing:border-box' % INK), d('left:143px;top:52px;width:3px;height:44px;background:' + INK),
              EXT % (128, 108, 134, 100),
              bar(18, 198, 128, 16, INK), bar(18, 226, 164), bar(18, 242, 120), bar(18, 262, 60, 6, SA), extra=BORDER)
GAUGE = 'border-radius:50%;border:5px solid ' + INK + ';box-sizing:border-box;background:conic-gradient(from 270deg,#C0392B 0 60deg,#3E8E41 60deg 130deg,#E0B13A 130deg 180deg,#F5F1E8 180deg)'
M_OBJ = box(200, 283, PAPER,
            bar(18, 20, 150, 16, INK), bar(18, 44, 96),
            d('left:14px;top:82px;width:82px;height:82px;' + GAUGE), d('left:53px;top:96px;width:4px;height:30px;background:%s;transform-origin:50%% 100%%;transform:rotate(8deg)' % INK),
            d('left:104px;top:82px;width:82px;height:82px;' + GAUGE), d('left:143px;top:96px;width:4px;height:30px;background:%s;transform-origin:50%% 100%%;transform:rotate(-68deg)' % INK),
            d('left:100px;top:78px;width:90px;height:90px;border-radius:50%;border:3px solid ' + SA + ';box-sizing:border-box'),
            d('left:43px;top:174px;width:24px;height:24px;border-radius:50%;border:4px solid ' + SB + ';box-sizing:border-box'), d("left:104px;top:172px;width:82px;text-align:center;font:800 26px/1.1 %s;color:%s" % (FONT, SA), '✕'),
            bar(18, 222, 164), bar(18, 238, 140), bar(18, 262, 60, 6, SA), extra=BORDER)
M_DATE = box(200, 283, PAPER,
             bar(18, 22, 110, 12, INK), d("left:14px;top:44px;font:900 84px/1 %s;color:%s;letter-spacing:-4px" % (FONT, INK), '11.9'),
             d('left:18px;top:136px;width:164px;height:4px;background:' + INK),
             d('left:76px;top:160px;width:48px;height:92px;border-radius:10px;background:' + SA), d('left:90px;top:146px;width:20px;height:16px;background:' + INK), d('left:106px;top:150px;width:34px;height:7px;background:' + INK),
             d('left:86px;top:186px;width:28px;height:28px;background:' + PAPER), bar(18, 262, 60, 6, SB), extra=BORDER)
DASH = 'border-color:' + SA + ';border-style:dashed;border-width:0;box-sizing:border-box'
M_PATH = box(200, 283, PAPER,
             bar(18, 18, 120, 14, INK),
             d('left:18px;top:48px;width:164px;height:184px;border:4px solid %s;box-sizing:border-box' % INK),
             d('left:18px;top:118px;width:70px;height:4px;background:' + INK), d('left:112px;top:118px;width:70px;height:4px;background:' + INK),
             d('left:98px;top:48px;width:4px;height:44px;background:' + INK), d('left:98px;top:150px;width:4px;height:82px;background:' + INK),
             d('left:44px;top:78px;width:16px;height:16px;border-radius:50%;background:' + INK),
             d('left:50px;top:98px;width:4px;height:76px;%s;border-left-width:4px' % DASH), d('left:50px;top:172px;width:98px;height:4px;%s;border-top-width:4px' % DASH),
             d('left:146px;top:176px;width:4px;height:30px;%s;border-left-width:4px' % DASH),
             d('left:128px;top:204px;width:40px;height:26px;background:#3E8E41'), d('left:139px;top:206px;width:0;height:0;border-left:9px solid transparent;border-right:9px solid transparent;border-top:14px solid #fff;margin-top:5px'),
             bar(18, 246, 150), bar(18, 262, 60, 6, SA), extra=BORDER)
M_QA = box(200, 283, PAPER,
           d('left:0;top:0;width:200px;height:132px;background:' + INK), d("left:0;top:14px;width:200px;text-align:center;font:900 104px/1 %s;color:%s" % (FONT, PAPER), '?'),
           d('left:58px;top:150px;width:54px;height:84px;background:#F5F1E8;border:4px solid %s;box-sizing:border-box' % SB), d('left:98px;top:190px;width:7px;height:7px;border-radius:50%;background:' + INK),
           d("left:122px;top:158px;font:900 60px/1 %s;color:%s" % (FONT, SA), '!'),
           bar(18, 246, 150), bar(18, 262, 60, 6, SA), extra=BORDER)
MOCK8 = [M_SCENE, M_OBJ, M_DATE, M_PATH, M_QA]

sl = S['dir']
cards = [e for e in sl['els'] if e['type'] == 'shape' and e.get('w') == 556]
assert len(cards) == 5
add = []
for i, c in enumerate(cards):
    k = sl['els'].index(c)
    stripe, name, desc = sl['els'][k + 1], sl['els'][k + 2], sl['els'][k + 3]
    x = 110 + 344 * i
    st = c['step']
    c.update(x=x, y=246, w=324, h=560)
    stripe.update(x=x, y=246, w=324, h=10)
    name.update(x=x + 16, y=594, w=292, h=50, fs=31, valign='middle', align='center')
    desc.update(x=x + 18, y=648, w=288, h=150, fs=24, lh=1.3)
    add.append(dpv('dir', x + 49, 266, 226, 320, MOCK8[i], bw=200, bh=283, step=st, delay=0.12))
k = sl['els'].index(next(e for e in sl['els'] if e.get('html') == '시킬 말'))
sl['els'][k:k] = add
sl['notes'] = '[견본] 카드 위의 작은 포스터 다섯 장은 방향마다 「무엇이 지면을 차지하는가」만 보이도록 우리가 직접 그린 것이다(종이 · 먹 · 별색 둘 — 11장의 색 기준). 사이트의 예시 그림이나 수상작을 옮긴 것이 아니다. 「11.9」는 소방의 날(11월 9일)을 날짜 견본으로 쓴 것.\n' + (sl.get('notes') or '')

# ── 9장 · 14장: 포스터 견본(360×509) ──
NUM = "width:34px;height:34px;border-radius:50%%;background:%s;color:#fff;font:800 24px/34px %s;text-align:center" % (SA, FONT)
POSTER = box(360, 509, PAPER,
             d("left:24px;top:28px;font:800 33px/1.15 %s;color:%s;letter-spacing:-1.5px;white-space:nowrap" % (FONT, INK), '소방안전 체험의 날'),
             d('left:24px;top:78px;width:150px;height:6px;background:' + SA),
             d('left:0;top:104px;width:360px;height:236px;overflow:hidden', '<img src="media/iso/c-pump.jpg" style="position:absolute;left:-20px;top:-30px;width:400px;height:auto">'),
             d("left:24px;top:354px;font:800 27px/1.2 %s;color:%s;letter-spacing:-.5px" % (FONT, INK), '0월 0일(토) 10:00'),
             d("left:24px;top:390px;font:800 27px/1.2 %s;color:%s;letter-spacing:-.5px" % (FONT, SB), '○○소방학교 운동장'),
             bar(24, 438, 250, 7), bar(24, 453, 200, 7), bar(24, 478, 120, 6, INK),
             extra='box-shadow:inset 0 0 0 1px #8F8A7E')
MARKS = d('left:318px;top:28px;' + NUM, '1') + d('left:318px;top:366px;' + NUM, '2') + d('left:318px;top:436px;' + NUM, '3')
POSTER_N = POSTER[:-6] + MARKS + '</div>'


def narrow(key, right, mock):
    """기준 줄을 왼쪽으로 좁히고 오른쪽에 견본 자리를 낸다"""
    s = S[key]
    for e in s['els']:
        if e['type'] == 'text' and e.get('pad') == 24 and e['y'] < 800 and e['x'] + e['w'] == 1810:
            e.update(w=right - e['x'], fs=25, pad=14, lh=1.22)
    k = s['els'].index(next(e for e in s['els'] if e.get('html') == '시킬 말'))
    s['els'][k:k] = mock


narrow('pst', 1412, [dpv('pst', 1440, 246, 360, 509, POSTER_N, step=1, delay=0.15),
                     txt('pst', 1440, 764, 370, 40, '직접 그린 견본 · 가상 행사', step=1, delay=0.2, align='center')])
S['pst']['notes'] = '[견본] 오른쪽 포스터는 왼쪽 기준을 한 장에 옮겨 우리가 직접 그린 것이다. 번호 1 = 행사 이름, 2 = 일시 · 장소, 3 = 설명 · 문의 · 출처(위계 세 단계). 행사 이름 · 날짜 · 장소는 가상이고 그림은 우리 입체 미니어처다. 실제 포스터의 글자 크기(60pt · 28pt)를 그대로 줄인 것이 아니라 단계의 차이만 보인 것.\n' + (S['pst'].get('notes') or '')

GRAYP = '<div style="filter:grayscale(1)">%s</div>' % POSTER
narrow('chk', 1412, [dpv('chk', 1440, 246, 236, 334, POSTER, bw=360, bh=509, step=1, delay=0.15),
                     dpv('chk', 1700, 246, 100, 141, GRAYP, bw=360, bh=509, step=1, delay=0.5, anim='zoom'),
                     txt('chk', 1690, 396, 120, 80, '줄여서<br>흑백으로', fs=24, color=NAVY, weight=800, step=1, delay=0.6, align='center'),
                     txt('chk', 1440, 592, 370, 120, '줄인 그림에서 먼저 보이는 두 가지가 처음 정한 것(제목, 일시 · 장소)인지 본다', fs=24, step=1, delay=0.7),
                     txt('chk', 1440, 764, 370, 40, '직접 그린 견본 · 가상 행사', step=1, delay=0.7, align='center')])
S['chk']['notes'] = '[견본] 오른쪽은 9장의 포스터 견본(우리가 그린 것 · 가상 행사)을 작게 줄이고 흑백으로 바꾼 모습이다. 실제 15% 크기를 잰 것이 아니라 「줄이고 색을 뺀다」는 방법을 보인 것.\n' + (S['chk'].get('notes') or '')

# ── 10장: 카드뉴스 네 장 견본(180×225 = 4:5) ──
PG = "left:140px;top:187px;width:28px;height:28px;border-radius:50%%;background:%s;color:%s;font:800 24px/28px %s;text-align:center"
SOCK = 'width:50px;height:50px;border-radius:10px;border:4px solid %s;box-sizing:border-box;background:#fff'
HOLE = 'width:7px;height:7px;border-radius:50%;background:' + INK
C1 = box(180, 225, INK, d('left:0;top:0;width:180px;height:8px;background:' + SA),
         d("left:16px;top:58px;font:900 33px/1.15 %s;color:%s;letter-spacing:-1.5px" % (FONT, PAPER), '플러그<br>뽑기'),
         bar(16, 150, 96, 7, '#8E96A3'), d(PG % (SA, '#fff', FONT), '1'))
C2 = box(180, 225, PAPER, bar(16, 18, 110, 12, INK),
         d('left:16px;top:60px;' + SOCK % INK), d('left:28px;top:80px;' + HOLE), d('left:47px;top:80px;' + HOLE),
         d('left:24px;top:70px;width:34px;height:30px;border-radius:6px;background:' + INK), d('left:38px;top:98px;width:6px;height:40px;background:' + INK),
         d("left:76px;top:68px;font:900 28px/1 %s;color:%s" % (FONT, INK), '→'),
         d('left:114px;top:60px;' + SOCK % SA), d('left:126px;top:80px;' + HOLE), d('left:145px;top:80px;' + HOLE),
         d('left:122px;top:122px;width:34px;height:30px;border-radius:6px;background:' + SA), d('left:136px;top:150px;width:6px;height:26px;background:' + SA),
         bar(16, 186, 100, 7), bar(16, 200, 76, 7), d(PG % (SA, '#fff', FONT), '2'), extra='box-shadow:inset 0 0 0 1px #8F8A7E')
C3 = box(180, 225, PAPER, d('left:0;top:0;width:180px;height:128px;background:#D7E0E6'),
         d('left:22px;top:26px;width:136px;height:20px;border-radius:5px;background:#fff;border:3px solid %s;box-sizing:border-box' % INK),
         d('left:34px;top:46px;width:5px;height:60px;background:' + INK), d('left:76px;top:46px;width:5px;height:44px;background:' + INK), d('left:118px;top:46px;width:5px;height:72px;background:' + INK),
         d('left:140px;top:46px;width:5px;height:36px;background:' + SA),
         bar(16, 142, 120, 12, INK), bar(16, 166, 130, 7), bar(16, 180, 96, 7), d(PG % (SA, '#fff', FONT), '3'), extra='box-shadow:inset 0 0 0 1px #8F8A7E')
C4 = box(180, 225, PAPER, d('left:16px;top:22px;width:64px;height:64px;border-radius:50%;background:' + SA), d("left:16px;top:36px;width:64px;text-align:center;font:900 34px/1 %s;color:#fff" % FONT, '✓'),
         bar(16, 104, 140, 14, INK), bar(16, 126, 100, 14, INK), bar(16, 160, 110, 6), bar(16, 172, 80, 6),
         d('left:16px;top:194px;width:70px;height:14px;background:' + SB), d(PG % (SA, '#fff', FONT), '4'), extra='box-shadow:inset 0 0 0 1px #8F8A7E')
mock10 = []
for i, c in enumerate([C1, C2, C3, C4]):
    mock10.append(dpv('card', 1440 + 190 * (i % 2), 246 + 241 * (i // 2), 180, 225, c, step=1, delay=0.15 + 0.12 * i, anim='rise'))
mock10.append(txt('card', 1440, 734, 370, 70, '직접 그린 견본 · 문구는 가상<br>표지 → 전후 → 본문 → 마무리', step=1, delay=0.6, align='center'))
narrow('card', 1412, mock10)
S['card']['notes'] = '[견본] 오른쪽 카드 네 장은 왼쪽 기준을 옮겨 우리가 직접 그린 것이다 — 1 표지, 2 같은 사물의 전 · 후(같은 시점 · 같은 크기, 차이는 색), 3 구도를 바꾼 본문, 4 마무리(기억할 행동 · 출처 · 기관 이름 자리). 쪽수 자리와 색은 네 장이 같고 구도는 이웃한 장끼리 다르다. 「플러그 뽑기」는 배치를 보이려는 가상 문구이며 공식 수칙을 옮긴 것이 아니다.\n' + (S['card'].get('notes') or '')

json.dump(D, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', sum(1 for s in D['slides'] for e in s['els'] if e['id'].startswith('x-')), '요소')
