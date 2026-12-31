# 「디자인 — 색 · 글꼴 · 그래프 종합 자료집」 96~99장(스타일 이름 스무 개) — 이름마다 작은 견본을 붙인다
# (2026-12-31 사용자 지시 「예시 붙이기」 · 기준 docs/레퍼런스-공통.md 3-1) 교안 JSON 을 그 자리에서 고친다. 한 번만 돌린다.
# 견본은 모두 CSS 로 직접 그린 것이다(남의 화면 · 그림을 옮기지 않음). 생성기 tools/skin-ref/gen.py 는 돌리지 않는다.
import json, glob, sys, datetime

P = glob.glob('taestep/decks/디자인 스킨 레퍼런스*.json')[0]
D = json.load(open(P, encoding='utf-8'))
S = {s['id']: s for s in D['slides']}
if any(e['id'].startswith('ex-st20') for s in D['slides'] for e in s['els']):
    sys.exit('이미 견본이 붙어 있습니다 — 다시 돌리지 않습니다')

W, H = 230, 112


def d(st, inner=''):
    return '<div style="position:absolute;%s">%s</div>' % (st, inner)


def sw(bg, *kids, line=False):
    return ('<div style="width:%dpx;height:%dpx;position:relative;overflow:hidden;border-radius:10px;box-sizing:border-box;%sbackground:%s">%s</div>'
            % (W, H, 'border:1px solid #B8C2D3;' if line else '', bg, ''.join(kids)))


def bar(x, y, w, h, c, r=3):
    return d('left:%dpx;top:%dpx;width:%dpx;height:%dpx;background:%s;border-radius:%dpx' % (x, y, w, h, c, r))


def px(rows, s, x0, y0, pal):
    return ''.join(d('left:%dpx;top:%dpx;width:%dpx;height:%dpx;background:%s' % (x0 + c * s, y0 + r * s, s, s, pal[ch]))
                   for r, row in enumerate(rows) for c, ch in enumerate(row) if ch in pal)


GLASS = 'background:rgba(255,255,255,.2);border:1px solid rgba(255,255,255,.55);-webkit-backdrop-filter:blur(7px);backdrop-filter:blur(7px)'
NEU = '#E3E8EF'
SW = [
    # 01 글래스모피즘 — 색 덩어리 위에 떠 있는 반투명 판
    sw('#241A52', d('left:-14px;top:-26px;width:110px;height:110px;border-radius:50%;background:#FF7A59'),
       d('left:128px;top:38px;width:120px;height:120px;border-radius:50%;background:#6C5CE7'),
       d('left:34px;top:22px;width:162px;height:68px;border-radius:12px;' + GLASS),
       bar(50, 38, 70, 8, 'rgba(255,255,255,.9)'), bar(50, 56, 110, 6, 'rgba(255,255,255,.6)'), bar(50, 70, 86, 6, 'rgba(255,255,255,.6)')),
    # 02 리퀴드 글래스 — 물방울처럼 흐르고 가장자리가 굴절되는 유리
    sw('linear-gradient(120deg,#0A84FF,#5E5CE6 55%,#FF375F)',
       d('left:22px;top:30px;width:132px;height:52px;border-radius:26px;background:radial-gradient(ellipse at 30% 20%,rgba(255,255,255,.75),rgba(255,255,255,.12) 55%,rgba(255,255,255,.4));border:1px solid rgba(255,255,255,.85);box-shadow:inset 0 -6px 10px rgba(255,255,255,.35),0 6px 14px rgba(0,0,0,.25);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)'),
       d('left:140px;top:38px;width:62px;height:42px;border-radius:50% 46% 54% 48%;background:radial-gradient(ellipse at 35% 25%,rgba(255,255,255,.8),rgba(255,255,255,.1) 60%,rgba(255,255,255,.45));border:1px solid rgba(255,255,255,.85);box-shadow:0 5px 12px rgba(0,0,0,.25)')),
    # 03 뉴모피즘 — 바탕과 같은 색, 밝은 그림자 + 어두운 그림자
    sw(NEU, d('left:24px;top:22px;width:68px;height:68px;border-radius:18px;background:%s;box-shadow:6px 6px 12px #B9C0CB,-6px -6px 12px #FFFFFF' % NEU),
       d('left:118px;top:24px;width:88px;height:28px;border-radius:14px;background:%s;box-shadow:inset 4px 4px 8px #B9C0CB,inset -4px -4px 8px #FFFFFF' % NEU),
       d('left:118px;top:64px;width:88px;height:28px;border-radius:14px;background:%s;box-shadow:5px 5px 10px #B9C0CB,-5px -5px 10px #FFFFFF' % NEU)),
    # 04 클레이모피즘 — 도톰한 덩어리, 안쪽 밝은 빛 + 색 그림자
    sw('#FFE9D6', d('left:22px;top:20px;width:86px;height:70px;border-radius:26px;background:#FF8FA3;box-shadow:inset 5px 6px 10px rgba(255,255,255,.65),inset -5px -7px 10px rgba(180,40,80,.3),0 10px 14px rgba(255,110,140,.5)'),
       d('left:126px;top:30px;width:82px;height:50px;border-radius:25px;background:#7FC8F8;box-shadow:inset 4px 5px 8px rgba(255,255,255,.7),inset -4px -6px 8px rgba(20,90,160,.3),0 9px 12px rgba(90,170,240,.5)')),
    # 05 플랫 디자인 — 그림자 없이 색면과 글줄만
    sw('#EEF2F8', bar(18, 18, 76, 76, '#0B1B33', 0), bar(108, 18, 104, 12, '#0B1B33', 0), bar(108, 40, 80, 8, '#B8C2D3', 0), bar(108, 54, 94, 8, '#B8C2D3', 0),
       bar(108, 72, 104, 22, '#E8590C', 0), line=True),
    # 06 미니멀리즘 — 거의 비우고 하나만
    sw('#FFFFFF', bar(28, 34, 92, 10, '#0B1B33', 0), bar(28, 54, 54, 4, '#B8C2D3', 0), bar(28, 74, 30, 4, '#E8590C', 0), line=True),
    # 07 브루탈리즘 — 굵은 테두리, 원색, 어긋난 칸
    sw('#FFE500', d('left:16px;top:14px;width:104px;height:56px;background:#FFFFFF;border:4px solid #000;box-shadow:6px 6px 0 #000;box-sizing:border-box'),
       d('left:112px;top:46px;width:98px;height:46px;background:#FF3B30;border:4px solid #000;box-shadow:6px 6px 0 #000;box-sizing:border-box;transform:rotate(-3deg)'),
       bar(26, 26, 60, 10, '#000', 0), bar(26, 44, 40, 10, '#000', 0)),
    # 08 비비드 블록 — 채도 높은 색 블록을 큼직하게
    sw('#FFFFFF', d('left:0;top:0;width:96px;height:112px;background:#FF2D55'), d('left:96px;top:0;width:134px;height:54px;background:#0A84FF'),
       d('left:96px;top:54px;width:70px;height:58px;background:#FFD60A'), d('left:166px;top:54px;width:64px;height:58px;background:#30D158'),
       bar(14, 76, 62, 10, '#FFFFFF', 0), bar(14, 92, 40, 6, '#FFFFFF', 0)),
    # 09 모션 드리븐 — 움직인 자취(정지 그림으로 나타냄)
    sw('#0B1B33', *[d('left:%dpx;top:%dpx;width:44px;height:44px;border-radius:10px;background:#E8590C;opacity:%s' % (18 + i * 30, 52 - i * 8, o))
                     for i, o in enumerate(('.12', '.22', '.38', '.6', '1'))],
       d('left:178px;top:30px;width:38px;height:2px;background:#FFFFFF;transform:rotate(-15deg);transform-origin:left'),
       d('left:206px;top:14px;width:0;height:0;border-left:10px solid #FFFFFF;border-top:6px solid transparent;border-bottom:6px solid transparent;transform:rotate(-15deg)')),
    # 10 소프트 UI 에볼루션 — 부드러운 그림자는 두되 대비는 분명하게
    sw('#F4EEF7', d('left:18px;top:16px;width:194px;height:80px;border-radius:16px;background:#FFFFFF;box-shadow:0 8px 18px rgba(120,90,150,.22)'),
       bar(34, 32, 84, 10, '#2B2140'), bar(34, 50, 120, 6, '#8E84A3'), d('left:34px;top:66px;width:78px;height:20px;border-radius:10px;background:#6B4FA0'),
       d('left:122px;top:66px;width:70px;height:20px;border-radius:10px;background:#FFFFFF;border:2px solid #6B4FA0;box-sizing:border-box')),
    # 11 오로라 UI — 여러 색이 흐릿하게 번지는 바탕
    sw('#0B1026', d('left:-30px;top:-30px;width:150px;height:120px;border-radius:50%;background:#22D3A6;filter:blur(26px);opacity:.85'),
       d('left:80px;top:10px;width:150px;height:120px;border-radius:50%;background:#7C5CFF;filter:blur(28px);opacity:.85'),
       d('left:150px;top:-40px;width:120px;height:110px;border-radius:50%;background:#FF5CA8;filter:blur(26px);opacity:.8'),
       bar(24, 70, 96, 10, 'rgba(255,255,255,.95)'), bar(24, 88, 60, 6, 'rgba(255,255,255,.7)')),
    # 12 벤토 박스 그리드 — 크기가 다른 칸을 빈틈없이
    sw('#EEF2F8', d('left:10px;top:10px;width:100px;height:92px;border-radius:10px;background:#0B1B33'), d('left:116px;top:10px;width:104px;height:42px;border-radius:10px;background:#FFFFFF;border:1px solid #B8C2D3;box-sizing:border-box'),
       d('left:116px;top:58px;width:49px;height:44px;border-radius:10px;background:#E8590C'), d('left:171px;top:58px;width:49px;height:44px;border-radius:10px;background:#FFFFFF;border:1px solid #B8C2D3;box-sizing:border-box'),
       bar(22, 76, 50, 8, '#FFFFFF'), bar(128, 22, 60, 8, '#0B1B33'), line=True),
    # 13 OLED 다크모드 — 순검정 바탕에 내용만 밝게
    sw('#000000', *[bar(22 + i * 26, 84 - h, 16, h, c, 2) for i, (h, c) in enumerate(((22, '#1F6FEB'), (34, '#1F6FEB'), (28, '#1F6FEB'), (52, '#30D158'), (44, '#1F6FEB')))],
       bar(22, 90, 126, 2, '#2A2A2A', 0), bar(164, 26, 46, 8, '#FFFFFF'), bar(164, 42, 30, 6, '#8A8A8A'), bar(164, 70, 46, 14, '#30D158', 7)),
    # 14 오가닉 바이오필릭 — 곡선, 흙색, 잎 모양
    sw('#F1EADB', d('left:-24px;top:44px;width:170px;height:110px;border-radius:58% 42% 0 0 / 70% 60% 0 0;background:#8A9A5B'),
       d('left:96px;top:60px;width:170px;height:90px;border-radius:50% 50% 0 0 / 80% 70% 0 0;background:#B5651D;opacity:.85'),
       d('left:150px;top:14px;width:46px;height:46px;border-radius:0 100% 0 100%;background:#4F6F3A'), d('left:36px;top:18px;width:30px;height:30px;border-radius:50%;background:#E0A458')),
    # 15 스위스 모더니즘 2.0 — 엄격한 격자, 왼쪽 맞춤, 빨강 한 곳
    sw('#FFFFFF', *[d('left:%dpx;top:0;width:1px;height:112px;background:#E3E6EC' % x) for x in (58, 115, 172)],
       d('left:14px;top:14px;width:44px;height:44px;background:#E30613'), bar(72, 14, 140, 16, '#111111', 0), bar(72, 38, 100, 16, '#111111', 0),
       bar(14, 74, 198, 2, '#111111', 0), bar(72, 84, 86, 6, '#111111', 0), bar(72, 96, 60, 6, '#8A8A8A', 0), line=True),
    # 16 AI 네이티브 UI — 대화 입력 칸, 흘러나오는 글, 입력 중 점 셋
    sw('#F6F3FF', bar(18, 16, 130, 8, '#3A2E6B'), bar(18, 32, 170, 8, '#3A2E6B'), bar(18, 48, 60, 8, '#B7A8EA'),
       *[d('left:%dpx;top:47px;width:9px;height:9px;border-radius:50%%;background:#7C5CFF;opacity:%s' % (86 + i * 14, o)) for i, o in enumerate(('1', '.6', '.3'))],
       d('left:14px;top:70px;width:202px;height:30px;border-radius:15px;background:#FFFFFF;border:2px solid #7C5CFF;box-sizing:border-box'),
       bar(28, 82, 90, 6, '#B8B3CC'), d('left:186px;top:75px;width:20px;height:20px;border-radius:50%;background:#7C5CFF'), line=True),
    # 17 사이버펑크 UI — 어두운 바탕에 빛나는 마젠타 · 시안, 어긋난 겹침
    sw('#0A0014', d('left:18px;top:20px;width:120px;height:44px;border:2px solid #00F0FF;box-shadow:0 0 12px #00F0FF,inset 0 0 10px rgba(0,240,255,.35);box-sizing:border-box;transform:skewX(-12deg)'),
       d('left:30px;top:36px;width:84px;height:10px;background:#FF00D4;box-shadow:0 0 12px #FF00D4'), d('left:34px;top:39px;width:84px;height:10px;background:#00F0FF;opacity:.6'),
       d('left:150px;top:30px;width:62px;height:62px;border:2px solid #FF00D4;box-shadow:0 0 14px #FF00D4;box-sizing:border-box'),
       bar(18, 82, 110, 4, '#FF00D4', 0), bar(18, 92, 70, 4, '#00F0FF', 0)),
    # 18 마이크로 인터랙션 — 누른 자리의 물결, 켜지는 스위치
    sw('#FFFFFF', d('left:20px;top:36px;width:98px;height:40px;border-radius:10px;background:#0B1B33'),
       d('left:74px;top:38px;width:36px;height:36px;border-radius:50%;background:rgba(255,255,255,.28)'), d('left:82px;top:46px;width:20px;height:20px;border-radius:50%;background:rgba(255,255,255,.55)'),
       d('left:140px;top:40px;width:70px;height:32px;border-radius:16px;background:#E8590C'), d('left:180px;top:43px;width:26px;height:26px;border-radius:50%;background:#FFFFFF;box-shadow:0 2px 4px rgba(0,0,0,.3)'),
       *[d('left:%dpx;top:52px;width:8px;height:8px;border-radius:50%%;background:#FFFFFF;opacity:%s' % (150 + i * 10, o)) for i, o in enumerate(('.25', '.45'))], line=True),
    # 19 픽셀 아트 / 레트로 퓨처리즘 — 픽셀 그림, 줄무늬 해, 빛나는 격자
    sw('linear-gradient(#1A0B3B,#3B0F5C 60%,#0A0014 60%)',
       d('left:128px;top:10px;width:64px;height:64px;border-radius:50%;background:repeating-linear-gradient(#FFD23F 0 9px,#FF5E7E 9px 12px)'),
       d('left:0;top:67px;width:230px;height:45px;background:repeating-linear-gradient(90deg,rgba(255,0,212,.8) 0 2px,transparent 2px 26px),repeating-linear-gradient(rgba(255,0,212,.8) 0 2px,transparent 2px 12px)'),
       px(['.XX..XX.', 'XXXXXXXX', 'XXXXXXXX', '.XXXXXX.', '..XXXX..', '...XX...'], 8, 24, 12, {'X': '#00F0FF'})),
    # 20 HUD / 홀로그래픽 — 얇은 선, 모서리 꺾쇠, 옅은 빛
    sw('#04121C', d('left:78px;top:16px;width:80px;height:80px;border-radius:50%;border:2px solid #37D5F2;box-shadow:0 0 10px rgba(55,213,242,.7);box-sizing:border-box'),
       d('left:96px;top:34px;width:44px;height:44px;border-radius:50%;border:1px dashed #37D5F2;box-sizing:border-box'),
       d('left:117px;top:8px;width:2px;height:96px;background:rgba(55,213,242,.55)'), d('left:66px;top:55px;width:104px;height:2px;background:rgba(55,213,242,.55)'),
       *[d('%s:12px;%s:12px;width:20px;height:20px;border-%s:2px solid #37D5F2;border-%s:2px solid #37D5F2;box-sizing:border-box' % (a, b, a, b))
         for a in ('left', 'right') for b in ('top', 'bottom')],
       bar(20, 46, 34, 4, '#37D5F2', 0), bar(20, 56, 22, 4, '#37D5F2', 0), bar(182, 46, 28, 4, '#37D5F2', 0)),
]
assert len(SW) == 20

X, TW = 1580, 1040
k = 0
for n, sid in enumerate(('st20-1', 'st20-2', 'st20-3', 'st20-4')):
    sl = S[sid]
    rows = [e for e in sl['els'] if e.get('type') == 'text' and e.get('x') == 510]
    assert len(rows) == 5, sid
    for i, e in enumerate(rows):
        e['w'] = TW
        sl['els'].append({'id': 'ex-st20-%02d' % (k + 1), 'type': 'dpv', 'x': X, 'y': e['y'] + 2, 'w': W, 'h': H, 'bw': W, 'bh': H,
                          'html': SW[k], 'step': 0, 'anim': 'fade', 'dur': 0.5, 'delay': 0.1 + i * 0.08, 'rd': 0})
        k += 1
    sl['els'].append({'id': 'ex-st20-h%d' % n, 'type': 'text', 'x': X - 40, 'y': 200, 'w': W + 40, 'h': 34, 'html': '견본(직접 그림)', 'fs': 24,
                      'color': '#4A5A75', 'weight': 600, 'align': 'right', 'valign': 'top', 'rd': 0})
    sl['notes'] = (sl.get('notes') or '').rstrip() + '\n\n[견본] 오른쪽 그림은 설명에 적힌 특징만 살려 직접 그린 작은 견본입니다(실제 서비스 화면이 아님). 09 모션 드리븐 · 18 마이크로 인터랙션은 움직임을 정지 그림(자취 · 물결)으로 나타냈습니다.'

D['modified'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
json.dump(D, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
I = 'taestep/decks/index.json'
raw = open(I, encoding='utf-8').read()
i = raw.index('"' + D['id']); j = raw.index('"modified"', i); a = raw.index('"', j + 10) + 1; b = raw.index('"', a)
open(I, 'w', encoding='utf-8').write(raw[:a] + D['modified'] + raw[b:])
print('붙임', k)
