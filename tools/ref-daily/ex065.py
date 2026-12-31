# 레퍼런스 065 「웹 디자인 트렌드와 시각 스타일 42가지」 — 스타일 · 배치 · 움직임 칸에 직접 그린 견본 붙이기
# (2026-12-31 사용자 지시 「예시 붙이기」) 교안 JSON 을 그 자리에서 고친다. 한 번만 돌린다.
# 견본은 모두 우리가 CSS 로 직접 그린 것이다(남의 화면 · 그림을 옮기지 않음). 사진 두 칸은 우리 입체 미니어처 그림.
import json, glob, sys, re

P = glob.glob('taestep/decks/레퍼런스 065*.json')[0]
D = json.load(open(P, encoding='utf-8'))
S = {s['id']: s for s in D['slides']}
if any(e['id'].startswith('x-') for s in D['slides'] for e in s['els']):
    sys.exit('이미 견본이 붙어 있습니다 — 다시 돌리지 않습니다')

NAVY, ORG, PALE, LINE, MUTE = '#0B1B33', '#E8590C', '#EEF2F8', '#B8C2D3', '#4A5A75'
n = [0]


def nid(k):
    n[0] += 1
    return 'x-%s-%02d' % (k, n[0])


def d(st, inner=''):
    return '<div style="position:absolute;%s">%s</div>' % (st, inner)


def sw(bg, *kids, w=226, h=138):
    return '<div style="width:%dpx;height:%dpx;position:relative;overflow:hidden;border-radius:10px 10px 0 0;background:%s">%s</div>' % (w, h, bg, ''.join(kids))


FULL = 'left:0;top:0;width:226px;height:138px;'
BUB = 'border-radius:50%;background:radial-gradient(circle at 32% 28%,rgba(255,255,255,.95),rgba(255,255,255,.15) 45%,rgba(255,255,255,.35));border:1px solid rgba(255,255,255,.8)'
BEV = 'border:2px solid;border-color:#fff #404040 #404040 #fff;box-sizing:border-box'


def pixels(rows, px, x0, y0, pal):
    o = []
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch in pal:
                o.append(d('left:%dpx;top:%dpx;width:%dpx;height:%dpx;background:%s' % (x0 + c * px, y0 + r * px, px, px, pal[ch])))
    return ''.join(o)


SW1 = [
    # 스큐어모피즘
    sw('linear-gradient(#9a6a3a,#6b4420)',
       d('left:18px;top:18px;width:190px;height:102px;border-radius:12px;background:linear-gradient(#f4f1ea,#cfc8bb);box-shadow:inset 0 2px 0 #fff,inset 0 -3px 6px rgba(0,0,0,.25),0 6px 10px rgba(0,0,0,.45)'),
       d('left:40px;top:40px;width:58px;height:58px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#b9b2a6 55%,#7d776c);box-shadow:0 4px 6px rgba(0,0,0,.45),inset 0 -2px 3px rgba(0,0,0,.3)'),
       d('left:67px;top:46px;width:4px;height:16px;background:#C0392B;border-radius:2px'),
       d('left:122px;top:54px;width:66px;height:30px;border-radius:15px;background:linear-gradient(#3d7f2f,#6dbb52);box-shadow:inset 0 3px 5px rgba(0,0,0,.5)'),
       d('left:160px;top:56px;width:26px;height:26px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#d5d0c6);box-shadow:0 2px 3px rgba(0,0,0,.5)')),
    # 플랫
    sw(PALE, d('left:18px;top:20px;width:86px;height:98px;background:#0B1B33'), d('left:118px;top:20px;width:90px;height:14px;background:#0B1B33'),
       d('left:118px;top:44px;width:66px;height:10px;background:#B8C2D3'), d('left:118px;top:62px;width:78px;height:10px;background:#B8C2D3'),
       d('left:118px;top:88px;width:90px;height:30px;background:#E8590C;border-radius:4px')),
    # 뉴모피즘
    sw('#E3E8EF', d('left:24px;top:26px;width:86px;height:86px;border-radius:20px;background:#E3E8EF;box-shadow:7px 7px 14px #b9c0cb,-7px -7px 14px #fff'),
       d('left:130px;top:34px;width:74px;height:30px;border-radius:15px;background:#E3E8EF;box-shadow:inset 4px 4px 8px #b9c0cb,inset -4px -4px 8px #fff'),
       d('left:130px;top:78px;width:74px;height:30px;border-radius:15px;background:#E3E8EF;box-shadow:5px 5px 10px #b9c0cb,-5px -5px 10px #fff')),
    # 글래스모피즘
    sw('#2a1f5c', d('left:-10px;top:-20px;width:120px;height:120px;border-radius:50%;background:#ff7a59'), d('left:120px;top:50px;width:130px;height:130px;border-radius:50%;background:#7c5cff'),
       d('left:90px;top:-30px;width:80px;height:80px;border-radius:50%;background:#22d3ee'),
       d('left:30px;top:30px;width:166px;height:78px;border-radius:14px;background:rgba(255,255,255,.22);backdrop-filter:blur(9px);-webkit-backdrop-filter:blur(9px);border:1px solid rgba(255,255,255,.55);box-sizing:border-box'),
       d('left:46px;top:48px;width:90px;height:10px;border-radius:5px;background:rgba(255,255,255,.85)'), d('left:46px;top:68px;width:60px;height:8px;border-radius:4px;background:rgba(255,255,255,.55)')),
    # 리퀴드 글래스
    sw('repeating-linear-gradient(115deg,#0f766e 0 22px,#f59e0b 22px 44px,#1d4ed8 44px 66px)',
       d('left:26px;top:38px;width:174px;height:62px;border-radius:31px;background:rgba(255,255,255,.16);backdrop-filter:blur(3px) saturate(1.6);-webkit-backdrop-filter:blur(3px) saturate(1.6);box-shadow:inset 0 2px 3px rgba(255,255,255,.9),inset 0 -6px 10px rgba(255,255,255,.25),inset 10px 0 12px rgba(255,255,255,.2),0 6px 14px rgba(0,0,0,.35);border:1px solid rgba(255,255,255,.6);box-sizing:border-box'),
       d('left:50px;top:46px;width:70px;height:10px;border-radius:5px;background:rgba(255,255,255,.75)')),
    # 클레이모피즘
    sw('#FDE7D6', d('left:26px;top:24px;width:92px;height:92px;border-radius:30px;background:#FF9F8A;box-shadow:inset -8px -8px 14px rgba(160,60,40,.35),inset 8px 8px 14px rgba(255,255,255,.55),0 12px 16px rgba(200,110,80,.35)'),
       d('left:136px;top:44px;width:66px;height:52px;border-radius:26px;background:#8FD3C8;box-shadow:inset -6px -6px 10px rgba(30,110,100,.35),inset 6px 6px 10px rgba(255,255,255,.6),0 10px 12px rgba(90,160,150,.35)')),
    # 오로라
    sw('radial-gradient(at 18% 25%,#7c5cff 0,transparent 55%),radial-gradient(at 85% 20%,#00d4ff 0,transparent 50%),radial-gradient(at 60% 95%,#ff5fa8 0,transparent 55%),#0d1030',
       d('left:24px;top:84px;width:100px;height:12px;border-radius:6px;background:rgba(255,255,255,.9)'), d('left:24px;top:104px;width:64px;height:8px;border-radius:4px;background:rgba(255,255,255,.6)')),
    # 미니멀리즘
    sw('#FFFFFF', d('left:28px;top:60px;width:46px;height:4px;background:#111'), d('left:28px;top:76px;width:110px;height:4px;background:#C9CDD3'), d('left:184px;top:104px;width:12px;height:12px;border-radius:50%;background:#111')),
    # 스위스
    sw('#FFFFFF', d('left:0;top:0;width:62px;height:138px;background:#E30613'), d('left:76px;top:6px;font:900 64px/1 Helvetica,Arial,sans-serif;color:#111;letter-spacing:-3px', 'Aa'),
       d('left:78px;top:88px;width:130px;height:3px;background:#111'), d('left:78px;top:100px;width:96px;height:6px;background:#111'), d('left:78px;top:114px;width:60px;height:6px;background:#9aa0a6')),
    # 에디토리얼
    sw('#F6F1E7', d("left:16px;top:2px;font:700 84px/1 Georgia,'Noto Serif KR',serif;color:#1b1b1b", '가'), d('left:112px;top:22px;width:96px;height:2px;background:#1b1b1b'),
       d('left:112px;top:36px;width:96px;height:6px;background:#3a3a3a'), d('left:112px;top:50px;width:80px;height:6px;background:#8a857b'), d('left:112px;top:64px;width:92px;height:6px;background:#8a857b'),
       d('left:18px;top:100px;width:190px;height:1px;background:#1b1b1b'), d('left:18px;top:106px;font:italic 400 24px/1 Georgia,serif;color:#8a2b1b', 'No. 12')),
    # 웹 브루탈리즘
    sw('#FFFFFF', d('left:10px;top:10px;width:206px;height:118px;border:3px solid #000;box-sizing:border-box'), d("left:22px;top:16px;font:400 40px/1 'Times New Roman',serif;color:#0000EE;text-decoration:underline", 'link'),
       d('left:22px;top:70px;width:120px;height:8px;background:#000'), d('left:22px;top:86px;width:170px;height:8px;background:#000'), d('left:22px;top:102px;width:60px;height:14px;background:#C0C0C0;border:2px solid #000;box-sizing:border-box')),
    # 네오 브루탈리즘
    sw('#FFD600', d('left:22px;top:20px;width:130px;height:84px;background:#fff;border:4px solid #000;box-shadow:7px 7px 0 #000;box-sizing:border-box'), d('left:34px;top:34px;width:80px;height:10px;background:#000'),
       d('left:34px;top:52px;width:56px;height:8px;background:#000'), d('left:120px;top:84px;width:84px;height:36px;background:#FF5CA8;border:4px solid #000;box-shadow:5px 5px 0 #000;border-radius:18px;box-sizing:border-box')),
    # 안티 디자인
    sw('#C6FF00', d('left:30px;top:-12px;width:120px;height:70px;background:#FF00C8;transform:rotate(-13deg)'), d('left:96px;top:54px;width:150px;height:44px;background:#0000FF;transform:rotate(7deg)'),
       d("left:8px;top:40px;font:900 70px/1 'Times New Roman',serif;color:#000;transform:scaleX(1.7) rotate(-6deg);transform-origin:left", '가!'),
       d('left:150px;top:6px;width:60px;height:60px;border:6px dashed #000;border-radius:50%;box-sizing:border-box')),
    # 맥시멀리즘
    sw('repeating-linear-gradient(45deg,#7b2cbf 0 12px,#f72585 12px 24px)', d('left:8px;top:8px;width:100px;height:60px;background:radial-gradient(#ffd60a 30%,transparent 32%) 0 0/14px 14px,#0b6e4f'),
       d('left:92px;top:40px;width:90px;height:90px;border-radius:50%;background:repeating-radial-gradient(circle,#00b4d8 0 6px,#fff 6px 12px);border:5px solid #ffd60a;box-sizing:border-box'),
       d('left:14px;top:82px;width:70px;height:44px;background:repeating-linear-gradient(90deg,#ff7b00 0 8px,#111 8px 16px);transform:rotate(-8deg)'),
       d('left:166px;top:10px;width:50px;height:50px;background:#ffd60a;transform:rotate(45deg);border:4px solid #111;box-sizing:border-box')),
]

SW2 = [
    # 멤피스
    sw('#FFE3EC', d('left:18px;top:18px;width:60px;height:60px;border-radius:50%;background:#FFD400'), d('left:96px;top:22px;width:0;height:0;border-left:34px solid transparent;border-right:34px solid transparent;border-bottom:58px solid #00B8A9'),
       d('left:20px;top:96px;width:120px;height:20px;background:linear-gradient(135deg,#111 25%,transparent 25%) -10px 0/20px 20px,linear-gradient(225deg,#111 25%,transparent 25%) -10px 0/20px 20px,linear-gradient(315deg,#111 25%,transparent 25%) 0 0/20px 20px,linear-gradient(45deg,#111 25%,transparent 25%) 0 0/20px 20px'),
       d('left:150px;top:70px;width:64px;height:56px;background:radial-gradient(#3D5AFE 32%,transparent 34%) 0 0/16px 16px'), d('left:170px;top:14px;width:40px;height:14px;background:#FF4081;transform:rotate(-25deg)')),
    # 아르데코
    sw('#111111', d('left:13px;top:38px;width:200px;height:200px;border-radius:50%;background:repeating-conic-gradient(from -90deg at 50% 50%,#C9A227 0 6deg,#111 6deg 12deg)'),
       d('left:73px;top:98px;width:80px;height:80px;border-radius:50%;background:#111;border:3px solid #C9A227;box-sizing:border-box'),
       d('left:6px;top:6px;width:214px;height:126px;border:2px solid #C9A227;box-sizing:border-box'), d('left:11px;top:11px;width:204px;height:116px;border:1px solid #C9A227;box-sizing:border-box')),
    # 바우하우스
    sw('#F2EDE1', d('left:18px;top:22px;width:70px;height:70px;border-radius:50%;background:#D62828'), d('left:98px;top:40px;width:64px;height:64px;background:#1D4E9E'),
       d('left:150px;top:16px;width:0;height:0;border-left:32px solid transparent;border-right:32px solid transparent;border-bottom:56px solid #F2B705'), d('left:18px;top:114px;width:190px;height:6px;background:#111')),
    # Y2K
    sw('linear-gradient(135deg,#c8d7ff,#e9c8ff 50%,#b8fff2)',
       d('left:22px;top:28px;width:130px;height:44px;border-radius:22px;background:linear-gradient(#7fd3ff,#2a6bff);box-shadow:inset 0 3px 0 rgba(255,255,255,.8),inset 0 -6px 8px rgba(0,0,60,.35),0 3px 6px rgba(0,0,80,.3);border:2px solid #fff;box-sizing:border-box'),
       d('left:34px;top:33px;width:106px;height:13px;border-radius:10px;background:rgba(255,255,255,.65)'), d('left:150px;top:56px;width:62px;height:62px;border-radius:50%;background:radial-gradient(circle at 30% 28%,#fff,#ff8fe6 40%,#b400ff)'),
       d('left:28px;top:84px;width:44px;height:44px;background:linear-gradient(#fff,#9aa7c7);clip-path:polygon(50% 0,61% 35%,98% 35%,68% 57%,79% 91%,50% 70%,21% 91%,32% 57%,2% 35%,39% 35%)'),
       d('left:88px;top:100px;width:50px;height:8px;background:#fff;border-radius:4px')),
    # 프루티거 에어로
    sw('linear-gradient(#4fb3ff 0,#bfe9ff 55%,#7ed957 56%,#2f9e44)', d('left:20px;top:16px;width:54px;height:54px;' + BUB), d('left:84px;top:44px;width:28px;height:28px;' + BUB),
       d('left:118px;top:84px;width:92px;height:36px;border-radius:18px;background:linear-gradient(#b8f08a,#3fa62b);box-shadow:inset 0 14px 0 rgba(255,255,255,.35),0 2px 5px rgba(0,60,0,.4);border:1px solid #fff;box-sizing:border-box')),
    # 초기 웹
    sw('#008080', d('left:18px;top:14px;width:190px;height:110px;background:#C0C0C0;' + BEV), d('left:22px;top:18px;width:182px;height:22px;background:#000080'),
       d('left:184px;top:21px;width:16px;height:16px;background:#C0C0C0;' + BEV), d('left:30px;top:52px;width:162px;height:26px;background:#fff;border:2px solid;border-color:#404040 #fff #fff #404040;box-sizing:border-box'),
       d('left:120px;top:88px;width:72px;height:26px;background:#C0C0C0;' + BEV)),
    # 콜라주
    sw('#E9E1CF', d('left:14px;top:16px;width:96px;height:76px;background:#fff;transform:rotate(-7deg);box-shadow:2px 3px 5px rgba(0,0,0,.3)'), d('left:22px;top:24px;width:80px;height:50px;background:#4a6fa5;transform:rotate(-7deg)'),
       d('left:104px;top:40px;width:104px;height:80px;background:#F3C9A9;transform:rotate(5deg);clip-path:polygon(0 6%,12% 0,30% 5%,52% 0,74% 6%,100% 0,100% 100%,0 100%)'),
       d('left:70px;top:6px;width:70px;height:20px;background:rgba(255,221,87,.75);transform:rotate(12deg)'), d('left:120px;top:70px;width:70px;height:8px;background:#222;transform:rotate(5deg)'),
       d('left:122px;top:86px;width:50px;height:8px;background:#222;transform:rotate(5deg)')),
    # 손그림
    sw('#FFFDF7', d('left:18px;top:18px;width:120px;height:70px;border:3px solid #222;border-radius:255px 15px 225px 15px/15px 225px 15px 255px;box-sizing:border-box'),
       d('left:34px;top:40px;width:70px;height:0;border-top:3px solid #222;transform:rotate(-2deg)'), d('left:34px;top:58px;width:50px;height:0;border-top:3px solid #222;transform:rotate(1.5deg)'),
       d('left:150px;top:30px;width:56px;height:52px;border:3px solid #E8590C;border-radius:48% 52% 55% 45%/52% 46% 54% 48%;box-sizing:border-box;transform:rotate(-8deg)'),
       d('left:24px;top:102px;width:170px;height:12px;border-bottom:3px solid #222;border-radius:0 0 60% 40%/0 0 100% 100%;transform:rotate(-1.5deg)')),
    # 자연 · 유기적
    sw('#EFE8DA', d('left:-10px;top:30px;width:130px;height:120px;background:#7A9E7E;border-radius:60% 40% 55% 45%/50% 60% 40% 50%'), d('left:96px;top:-14px;width:120px;height:100px;background:#C9A77C;border-radius:45% 55% 40% 60%/60% 45% 55% 40%'),
       d('left:130px;top:70px;width:80px;height:60px;background:#4F6F52;border-radius:0 80% 0 80%;transform:rotate(-20deg)')),
    # 초현실
    sw('linear-gradient(#f7b267 0,#f4845f 45%,#3d405b 46%,#2b2d42)',
       d('left:-40px;top:64px;width:306px;height:120px;background:repeating-conic-gradient(#e9e4d8 0 25%,#2b2d42 0 50%) 0 0/36px 36px;transform:perspective(160px) rotateX(58deg);transform-origin:top'),
       d('left:82px;top:98px;width:64px;height:12px;border-radius:50%;background:rgba(0,0,0,.45);filter:blur(2px)'), d('left:84px;top:14px;width:58px;height:58px;border-radius:50%;background:radial-gradient(circle at 32% 28%,#fff,#9ad1d4 35%,#1b4965)'),
       d('left:170px;top:22px;width:30px;height:58px;background:#fff;border:2px solid #2b2d42;box-sizing:border-box')),
    # 시네마틱(우리 그림)
    sw('#000000', '<img alt="" src="media/firstin-g-deploy.jpg" style="position:absolute;left:-190px;top:-74px;width:440px;filter:brightness(.6) contrast(1.1) saturate(.9)">',
       d('left:0;top:0;width:226px;height:16px;background:#000'), d('left:0;top:122px;width:226px;height:16px;background:#000'),
       d('left:16px;top:94px;width:110px;height:8px;background:#fff'), d('left:16px;top:108px;width:64px;height:6px;background:rgba(255,255,255,.7)')),
    # 픽셀 아트
    sw('#1b1f3b', pixels(['...O....', '..OO....', '..OOO.O.', '.OOYOOO.', '.OYYYOO.', 'OOYWYYOO', 'OOYWWYOO', '.OYYYYO.', '..OOOO..'], 12, 30, 14, {'O': '#ff5a1f', 'Y': '#ffc300', 'W': '#ffffff'}),
       pixels(['..G', '.GG', 'GGG'], 12, 160, 86, {'G': '#7f8bb3'})),
    # ASCII
    sw('#0d0d0d', d("left:16px;top:14px;font:700 24px/1.3 'Courier New',monospace;color:#d7ffd9;white-space:pre", '+------+<br>| 119! |<br>+------+')),
    # 도파민 컬러
    sw('#FFFFFF', d('left:0;top:0;width:120px;height:86px;background:#FF2E93'), d('left:120px;top:0;width:106px;height:52px;background:#FFD400'), d('left:120px;top:52px;width:106px;height:86px;background:#2D5BFF'),
       d('left:0;top:86px;width:120px;height:52px;background:#FF7A00'), d('left:84px;top:50px;width:72px;height:72px;border-radius:50%;background:#00D27F')),
]

SW3 = [
    # 듀오톤(우리 그림)
    sw('#0B1B33', '<img alt="" src="media/iso/c-pump.jpg" style="position:absolute;left:-20px;top:-16px;width:266px;filter:grayscale(1) contrast(1.25);mix-blend-mode:screen">', d(FULL + 'background:#FF6A3D;mix-blend-mode:multiply')),
    # 하프톤
    sw('#F4EFE6', d(FULL + 'background:radial-gradient(#111 38%,transparent 40%) 0 0/9px 9px;-webkit-mask-image:linear-gradient(100deg,#000 10%,transparent 75%);mask-image:linear-gradient(100deg,#000 10%,transparent 75%)'),
       d('left:120px;top:28px;width:84px;height:84px;border-radius:50%;background:#E63946'), d('left:120px;top:28px;width:84px;height:84px;border-radius:50%;background:radial-gradient(#F4EFE6 22%,transparent 24%) 0 0/7px 7px')),
    # 사이버펑크
    sw('#12021f', d('left:16px;top:18px;width:150px;height:72px;background:#1d0b33;border:2px solid #ff2bd6;box-shadow:inset 0 0 12px rgba(255,43,214,.5);box-sizing:border-box'),
       d('left:30px;top:36px;width:90px;height:6px;background:#00f0ff;box-shadow:0 0 8px #00f0ff'), d('left:30px;top:54px;width:60px;height:6px;background:#ff2bd6;box-shadow:0 0 8px #ff2bd6'),
       d('left:176px;top:22px;width:34px;height:34px;border:2px solid #00f0ff;box-shadow:0 0 8px #00f0ff;box-sizing:border-box'), d('left:0;top:112px;width:226px;height:14px;background:repeating-linear-gradient(-45deg,#fcee0a 0 12px,#111 12px 24px)')),
    # SF HUD(우리 메인 색: 먹색 + 주황)
    sw('#121314', d('left:20px;top:20px;width:98px;height:98px;border-radius:50%;background:conic-gradient(#F0863A 0 250deg,#3a3b3d 250deg 360deg)'), d('left:30px;top:30px;width:78px;height:78px;border-radius:50%;background:#121314'),
       d('left:36px;top:36px;width:66px;height:66px;border-radius:50%;background:repeating-conic-gradient(#8a8b8d 0 2deg,transparent 2deg 15deg)'), d('left:42px;top:42px;width:54px;height:54px;border-radius:50%;background:#121314'),
       d('left:134px;top:20px;width:76px;height:98px;border:1px solid #6b6c6e;box-sizing:border-box'), d('left:144px;top:34px;width:56px;height:4px;background:#C5C5C5'), d('left:144px;top:48px;width:36px;height:4px;background:#6b6c6e'),
       d('left:144px;top:88px;width:56px;height:16px;background:repeating-linear-gradient(90deg,#F0863A 0 4px,transparent 4px 8px)')),
    # 신스웨이브
    sw('linear-gradient(#2b0a5c 0,#8b1e8f 45%,#ff5e8a 62%,#14002b 63%)',
       d('left:73px;top:14px;width:80px;height:80px;border-radius:50%;background:linear-gradient(#ffe45e,#ff3d81);-webkit-mask-image:linear-gradient(#000 50%,transparent 50%),repeating-linear-gradient(#000 0 8px,transparent 8px 12px);mask-image:linear-gradient(#000 50%,transparent 50%),repeating-linear-gradient(#000 0 8px,transparent 8px 12px)'),
       d('left:-60px;top:87px;width:346px;height:110px;background:repeating-linear-gradient(90deg,#ff4fd8 0 2px,transparent 2px 28px),repeating-linear-gradient(0deg,#ff4fd8 0 2px,transparent 2px 16px),#14002b;transform:perspective(120px) rotateX(55deg);transform-origin:top')),
    # 홀로그램
    sw('#e9e9f2', d('left:22px;top:20px;width:182px;height:98px;border-radius:14px;background:linear-gradient(115deg,#b8f3ff,#e6c6ff 22%,#fff6b8 42%,#b8ffd9 60%,#ffc6e6 80%,#b8d4ff);box-shadow:0 4px 10px rgba(80,80,140,.25)'),
       d('left:22px;top:20px;width:182px;height:98px;border-radius:14px;background:linear-gradient(115deg,transparent 35%,rgba(255,255,255,.75) 48%,transparent 60%)'), d('left:38px;top:90px;width:70px;height:8px;border-radius:4px;background:rgba(40,40,80,.55)')),
    # 크롬
    sw('#0c0c10', d('left:36px;top:14px;width:150px;height:110px;border-radius:58% 42% 50% 50%/48% 60% 40% 52%;background:linear-gradient(170deg,#fff 0,#aeb6c4 18%,#3a3f4b 36%,#e9edf5 50%,#6d7584 64%,#15171c 80%,#c9d0dc 100%);box-shadow:inset 0 0 14px rgba(0,0,0,.6)'),
       d('left:66px;top:28px;width:44px;height:14px;border-radius:50%;background:rgba(255,255,255,.9);filter:blur(2px);transform:rotate(-16deg)')),
    # 글리치
    sw('#0a0a0a', d('left:34px;top:22px;font:900 80px/1 sans-serif;color:#fff;text-shadow:4px 0 #ff00c8,-4px 0 #00fff0;white-space:nowrap', '가나'), d('left:0;top:58px;width:226px;height:9px;background:#0a0a0a'),
       d('left:30px;top:58px;width:150px;height:9px;background:repeating-linear-gradient(90deg,#00fff0 0 20px,#ff00c8 20px 34px,#fff 34px 60px)'), d('left:0;top:112px;width:226px;height:3px;background:#00fff0'),
       d(FULL + 'background:repeating-linear-gradient(0deg,rgba(255,255,255,.07) 0 1px,transparent 1px 4px)')),
    # 터미널
    sw('#000000', d("left:16px;top:16px;font:700 26px/1.35 'Courier New',monospace;color:#33ff66;white-space:nowrap", '$ ls 119/<br>출동 훈련'), d('left:136px;top:55px;width:14px;height:28px;background:#33ff66')),
    # 다크 테크
    sw('#07090d', d(FULL + 'background:repeating-linear-gradient(90deg,rgba(255,255,255,.06) 0 1px,transparent 1px 24px),repeating-linear-gradient(0deg,rgba(255,255,255,.06) 0 1px,transparent 1px 24px)'),
       d('left:26px;top:28px;width:174px;height:84px;border-radius:10px;background:#0d1117;border:1px solid rgba(255,255,255,.14);box-sizing:border-box;box-shadow:0 -1px 0 rgba(90,160,255,.8),0 -8px 24px -8px rgba(60,130,255,.7)'),
       d('left:42px;top:46px;width:8px;height:8px;border-radius:50%;background:#5aa0ff;box-shadow:0 0 10px 2px rgba(90,160,255,.9)'), d('left:60px;top:47px;width:80px;height:6px;border-radius:3px;background:rgba(255,255,255,.75)'),
       d('left:42px;top:70px;width:120px;height:5px;border-radius:3px;background:rgba(255,255,255,.3)'), d('left:42px;top:86px;width:84px;height:5px;border-radius:3px;background:rgba(255,255,255,.3)')),
    # 대형 타이포그래피
    sw('#F5F5F0', d('left:-10px;top:-22px;font:900 170px/1 sans-serif;color:#0B1B33;letter-spacing:-10px;white-space:nowrap', '소방'), d('left:14px;top:120px;width:60px;height:6px;background:#E8590C')),
    # 아이소메트릭(우리 그림)
    sw('#DCE6F5', '<img alt="" src="media/iso/obj-aerial.jpg" style="position:absolute;left:-150px;top:-80px;width:520px">'),
    # 리소그래프
    sw('#F3EEDD', d('left:26px;top:22px;width:96px;height:96px;border-radius:50%;background:#FF48B0;mix-blend-mode:multiply'), d('left:86px;top:30px;width:110px;height:84px;background:#0078BF;mix-blend-mode:multiply'),
       d('left:92px;top:36px;width:110px;height:84px;border:2px solid #0078BF;box-sizing:border-box;mix-blend-mode:multiply'), d(FULL + 'background:radial-gradient(rgba(0,0,0,.18) 18%,transparent 20%) 0 0/4px 4px;mix-blend-mode:multiply')),
    # Y3K
    sw('radial-gradient(at 50% 40%,#1b2a4a,#05060d 70%)',
       d('left:30px;top:20px;width:110px;height:90px;border-radius:60% 40% 30% 70%/55% 30% 70% 45%;background:linear-gradient(140deg,#d9fbff,#8aa0ff 30%,#27304a 55%,#b8ffe1 75%,#f3c6ff);box-shadow:0 0 18px rgba(140,200,255,.55)'),
       d('left:110px;top:54px;width:90px;height:66px;border-radius:30% 70% 60% 40%/60% 40% 60% 40%;background:linear-gradient(200deg,#f3c6ff,#6fe7d2 40%,#1c2238 60%,#cfe3ff);box-shadow:0 0 16px rgba(150,255,220,.45)'),
       d('left:14px;top:10px;width:198px;height:118px;border:1px solid rgba(180,230,255,.45);border-radius:50%;box-sizing:border-box;transform:rotate(-12deg)')),
]


def tiles(sl, pre, first, cnt, cols, tw, gap, sws, stepof, sww):
    """칸을 「견본(위) + 띠 + 이름 + 낱말」 타일로 다시 놓는다. 이름 · 낱말 글은 그대로."""
    by = {e['id']: e for e in sl['els']}
    add = []
    for k in range(cnt):
        ids = ['%s-%03d' % (pre, first + 4 * k + j) for j in range(4)]
        card, bar, name, eng = [by[i] for i in ids]
        r, c = divmod(k, cols)
        x, y = 110 + c * (tw + gap), 246 + r * 284
        st = stepof(k); dl = 0.05 * c
        card.update(x=x, y=y, w=tw, h=272, step=st, delay=dl)
        bar.update(x=x + 2, y=y + 140, w=tw - 4, h=8, step=st, delay=dl + 0.05)
        bar.pop('stroke', None); bar.pop('sw', None)
        name.update(x=x + 12, y=y + 152, w=tw - 24, h=62, step=st, delay=dl + 0.08, valign='middle')
        eng.update(x=x + 12, y=y + 214, w=tw - 24, h=56, lh=1.2, step=st, delay=dl + 0.1)
        if sws[k] is not None:
            add.append((ids[0], sws[k](st, x + 2, y + 2, dl) if callable(sws[k]) else
                        [{'id': nid(pre), 'type': 'dpv', 'x': x + 2, 'y': y + 2, 'w': sww, 'h': 138, 'bw': sww, 'bh': 138, 'html': sws[k], 'step': st, 'anim': 'fade', 'dur': 0.5, 'delay': dl + 0.05, 'rd': 0}]))
    els = sl['els']
    for cid, new in add:
        i = next(j for j, e in enumerate(els) if e['id'] == cid)
        els[i + 1:i + 1] = new
    return els


def relast(sl, pre, first, cnt, old_last, new_last):
    chip = {'%s-%03d' % (pre, first + j) for j in range(4 * cnt)}
    for e in sl['els']:
        if e['id'] not in chip and not e['id'].startswith('x-') and e.get('step') == old_last:
            e['step'] = new_last


for key, first, sws in (('st1', 47, SW1), ('st2', 108, SW2), ('st3', 169, SW3)):
    sl = S[key]
    relast(sl, key, first, 14, 5, 3)
    tiles(sl, key, first, 14, 7, 230, 15, sws, lambda k: 1 + k // 7, 226)
    nt = re.sub(r'^\[클릭\][^\n]*\n?', '', sl.get('notes') or '')
    sl['notes'] = ('[클릭] 1 윗줄 일곱 칸, 2 아랫줄 일곱 칸, 3 시킬 말 · 결론 띠.\n'
                   '[견본] 칸마다 위의 작은 그림은 그 스타일의 눈에 띄는 특징(면 · 선 · 그림자 · 색 · 글자)을 우리가 CSS 로 직접 그린 것이다 — 사이트의 예시 그림이나 남의 화면을 옮긴 것이 아니고, 한 가지 해석일 뿐이다. '
                   '띠 색: 주황 = 우리가 씀, 회색 = 쓰지 않음, 남색 = 판정 없음. 사진이 든 칸은 우리 입체 미니어처(설명용 그림).\n') + nt


# ── 8장 배치 넷 · 움직임 여섯 ─────────────────────────────────
W8 = 323


def lay_sw(*kids):
    return sw(PALE, *kids, w=W8, h=138)


CELL = 'background:#fff;border:2px solid #B8C2D3;border-radius:8px;box-sizing:border-box'
L_BENTO = lay_sw(d('left:12px;top:12px;width:140px;height:70px;' + CELL), d('left:160px;top:12px;width:70px;height:70px;background:#0B1B33;border-radius:8px'),
                 d('left:238px;top:12px;width:73px;height:114px;' + CELL), d('left:12px;top:90px;width:66px;height:36px;background:#E8590C;border-radius:8px'), d('left:86px;top:90px;width:144px;height:36px;' + CELL))
L_CARD = lay_sw(*[d('left:%dpx;top:%dpx;width:93px;height:54px;%s' % (12 + c * 103, 12 + r * 62, CELL), d('left:0;top:0;width:89px;height:14px;background:#0B1B33;border-radius:6px 6px 0 0')) for r in range(2) for c in range(3)])
L_SPLIT = lay_sw(d('left:0;top:0;width:161px;height:138px;background:#0B1B33'), d('left:20px;top:34px;width:100px;height:12px;background:#fff'), d('left:20px;top:58px;width:70px;height:8px;background:rgba(255,255,255,.55)'),
                 d('left:20px;top:86px;width:64px;height:24px;background:#E8590C;border-radius:4px'), d('left:186px;top:28px;width:112px;height:82px;' + CELL))
NODE = 'width:74px;height:36px;' + CELL
L_NODE = sw('radial-gradient(#B8C2D3 14%,transparent 16%) 0 0/18px 18px,' + PALE,
            d('left:86px;top:36px;width:70px;height:3px;background:#0B1B33;transform:rotate(18deg);transform-origin:left'), d('left:86px;top:96px;width:150px;height:3px;background:#0B1B33;transform:rotate(-17deg);transform-origin:left'),
            d('left:18px;top:18px;' + NODE), d('left:150px;top:44px;width:74px;height:36px;background:#0B1B33;border-radius:8px'), d('left:18px;top:84px;' + NODE), d('left:232px;top:30px;width:74px;height:36px;background:#E8590C;border-radius:8px'),
            d('left:222px;top:60px;width:14px;height:3px;background:#0B1B33'), w=W8, h=138)
L_3D = sw(NAVY, d('left:112px;top:30px;width:0;height:0', '<div style="position:absolute;left:0;top:26px;width:70px;height:60px;background:#E8590C;transform:skewY(20deg)"></div><div style="position:absolute;left:70px;top:26px;width:50px;height:60px;background:#a8410a;transform:skewY(-28deg);transform-origin:left"></div><div style="position:absolute;left:25px;top:0;width:70px;height:26px;background:#ff8a4a;transform:skewX(-62deg) translateX(0);transform-origin:bottom left"></div>'),
          d('left:28px;top:96px;width:56px;height:26px;border-bottom:3px solid #fff;border-radius:0 0 50% 50%;box-sizing:border-box'), d('left:238px;top:96px;width:56px;height:26px;border-bottom:3px solid #fff;border-radius:0 0 50% 50%;box-sizing:border-box'),
          d('left:226px;top:8px;width:89px;height:36px;background:rgba(255,255,255,.14);border-radius:6px'), d('left:226px;top:8px;width:89px;height:36px;font:700 24px/36px sans-serif;color:#fff;text-align:center', '정지'), w=W8, h=138)


def stage(k, st, x, y, dl=0):
    return {'id': nid(k), 'type': 'shape', 'shape': 'rect', 'x': x, 'y': y, 'w': W8, 'h': 138, 'fill': NAVY, 'radius': 0, 'html': '', 'step': st, 'anim': 'fade', 'dur': 0.3, 'rd': 0}


def el(k, st, typ, x, y, w, h, **kw):
    e = {'id': nid(k), 'type': typ, 'x': x, 'y': y, 'w': w, 'h': h, 'step': st, 'rd': 0, 'anim': kw.pop('anim', 'fade'), 'dur': kw.pop('dur', 0.4)}
    if typ == 'shape':
        e.update(shape=kw.pop('shape', 'rect'), fill=kw.pop('fill', '#FFFFFF'), radius=kw.pop('radius', 0), html=kw.pop('html', ''))
    e.update(kw)
    return e


def T(k, st, x, y, w, h, html, fs, color='#FFFFFF', **kw):
    return el(k, st, 'text', x, y, w, h, html=html, fs=fs, color=color, weight=kw.pop('weight', 900), align=kw.pop('align', 'center'), lh=1.1, valign='middle', **kw)


def m_kin(st, x, y, dl):
    return [stage('mk', st, x, y), T('mk', st, x + 30, y + 24, 150, 90, '대피', 64, anim='pop', dur=0.35, delay=0.25),
            T('mk', st, x + 176, y + 48, 120, 60, '먼저', 40, color='#FF9A57', anim='rise', dur=0.45, delay=0.8)]


def m_scroll(st, x, y, dl):
    o = [stage('ms', st, x, y)]
    for i in range(3):
        t = 0.3 + 0.9 * i
        o.append(el('ms', st, 'shape', x + 20, y + 26 + 34 * i, 120 - 20 * i, 12, fill='#FFFFFF' if i < 2 else '#FF9A57', delay=t))
        o.append(el('ms', st, 'shape', x + 176 + 44 * i, y + 84 - 26 * i, 36, 30 + 26 * i, fill='#FFFFFF' if i < 2 else ORG, anim='rise', dur=0.5, delay=t))
    return o


def m_prog(st, x, y, dl):
    o = [stage('mp', st, x, y), el('mp', st, 'shape', x + 37, y + 22, 2, 94, fill='rgba(255,255,255,0.3)')]
    for i in range(4):
        o.append(el('mp', st, 'shape', x + 30, y + 16 + 28 * i, 16, 16, shape='ellipse', fill='#5C6B85'))
        o.append(el('mp', st, 'shape', x + 64, y + 20 + 28 * i, 90 - (i % 2) * 24, 8, fill='rgba(255,255,255,0.45)'))
    o.append(el('mp', st, 'shape', x + 27, y + 13, 22, 22, shape='ellipse', fill=ORG, anim='path', path='M %d %d L %d %d' % (x + 38, y + 24, x + 38, y + 24 + 56), dur=2.4, delay=0.4, ease='inout'))
    o.append(el('mp', st, 'shape', x + 190, y + 20, 110, 98, fill='rgba(255,255,255,0.12)'))
    return o


def m_para(st, x, y, dl):
    return [stage('mx', st, x, y), el('mx', st, 'shape', x + 80, y + 22, 150, 80, fill='#33466A', anim='path', path='M %d %d L %d %d' % (x + 155, y + 62, x + 131, y + 62), dur=2.6, delay=0.4, ease='inout'),
            el('mx', st, 'shape', x + 200, y + 70, 70, 52, fill=ORG, anim='path', path='M %d %d L %d %d' % (x + 235, y + 96, x + 95, y + 96), dur=2.6, delay=0.4, ease='inout')]


def m_micro(st, x, y, dl):
    return [stage('mm', st, x, y), el('mm', st, 'shape', x + 86, y + 44, 150, 52, shape='round', radius=8, fill='#FFFFFF', html='저장', fs=26, color=NAVY, weight=800, emph='pulse', delay=0.1),
            el('mm', st, 'shape', x + 86, y + 44, 150, 52, shape='round', radius=8, fill=ORG, html='저장됨', fs=26, color='#FFFFFF', weight=800, anim='pop', dur=0.3, delay=1.1)]


def m_3d(st, x, y, dl):
    return [{'id': nid('m3'), 'type': 'dpv', 'x': x, 'y': y, 'w': W8, 'h': 138, 'bw': W8, 'bh': 138, 'html': L_3D, 'step': st, 'anim': 'fade', 'dur': 0.5, 'rd': 0}]


sl = S['lay']
relast(sl, 'lay', 230, 10, 4, 8)
tiles(sl, 'lay', 230, 10, 5, 327, 16, [L_BENTO, L_CARD, L_SPLIT, L_NODE, m_kin, m_scroll, m_prog, m_para, m_micro, m_3d], lambda k: 1 if k < 4 else k - 2, W8)
nt = re.sub(r'^\[클릭\][^\n]*\n?', '', sl.get('notes') or '')
sl['notes'] = ('[클릭] 1 배치 네 칸(정지 그림), 2 키네틱 타이포그래피, 3 스크롤텔링, 4 진행 안내 스크롤, 5 패럴랙스, 6 마이크로인터랙션, 7 인터랙티브 3D, 8 시킬 말 · 결론 띠. 움직임 칸은 클릭한 때 한 번 움직인다(다시 보려면 ← 뒤 →).\n'
               '[견본] 배치 넷은 직접 그린 칸 나눔 그림. 움직임: 키네틱 = pop · rise, 스크롤텔링 = 글 한 줄이 나올 때마다 오른쪽 도식이 하나씩 자람, 진행 안내 = 목차의 주황 점이 내려감, 패럴랙스 = 뒤 판은 조금 · 앞 판은 많이 움직임(같은 시간), 마이크로인터랙션 = 단추가 한 번 뛰고 「저장됨」으로 바뀜. '
               '인터랙티브 3D 는 보는 사람이 돌리는 것이라 슬라이드에서는 정지 그림으로만 보인다. 스크롤에 맞춰 움직이는 것은 슬라이드에 없어 클릭 한 번으로 흉내 낸 것이다.\n') + nt

# 판정 말은 줄 끝에서 쪼개지지 않게(「우리가 / 씀」 → 「우리가 씀」이 함께 내려감)
for key in ('st1', 'st2', 'st3', 'lay'):
    for e in S[key]['els']:
        if e.get('type') == 'text' and e.get('fs') == 24 and ' · ' in e.get('html', ''):
            for w in ('우리가 씀', '쓰지 않음', '메인 화면에만'):
                e['html'] = e['html'].replace(w, w.replace(' ', '&nbsp;'))

json.dump(D, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', sum(1 for s in D['slides'] for e in s['els'] if e['id'].startswith('x-')), '요소')
