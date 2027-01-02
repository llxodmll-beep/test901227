# -*- coding: utf-8 -*-
# deck.py 가 이어서 실행한다. 세부지표 = 표준해설서 문구 그대로, 풀이는 「강사 정리」로 밝힌다.
MAN = '현장지휘관 자격인증제 운영매뉴얼'; HB = '지휘대장 실기평가표 표준해설서'; ICS = '현장지휘론(중앙소방학교)'
SOPB = '재난현장 표준작전절차(소방청, 2026. 12. 개정판)'
VIR = '교육용 가상 장면이며 축척이 아니다. 차량 · 인원 편성도 설명을 위한 예시다.'
def N(time, clk, body, warn='', so=''): return '[시간] %s%s\n%s' % (time or '강의 시간에 넣지 않음', ' · 클릭 %d번' % clk if clk else '', body.strip()) + ('\n[주의] ' + warn if warn else '') + ('\n[출처] ' + so if so else '')
I1 = ['상황실, 선착대장, 지령서, 정보카드 등 정보수집', '구조대상자 및 위험요인 등 중요정보 전파', '선착대장 활동 지원 (용수, 건물정보, 위험요인 등)']
I2 = ['지휘권 이양 절차에 따른 지휘권 선언 (도착보고-상황평가-지휘권 이양-지휘권 선언)', '긴급한 경우 도착 즉시 지휘권 선언']
I3 = ['화재현장 주요요소 활용 상세 상황평가', '방면지정(예시: A·B·C·D)', '지휘형태(고정, 이동, 전진)']
I4 = ['전략 결정(공격, 방어, 병행)', '상황변화에 따른 전략, 전술의 적절한 전환']
I5 = ['지휘활동 5단계 프로세스에 따른 대응활동 (상황평가-전략설정-대응활동계획-의사전달 및 통제-성과평가)', '전술 우선순위에 따른 대응활동계획 수립 (대원안전-인명구조-재산보호-사고안정화-환경보호)']
I6 = ['RECEO 기준 구체적 임무지시(조정) (생명보호-외부확대방지-내부확대방지-화재진압-점검·조사)', '출동대 대응활동 유효성 평가 및 조정 (지휘대 임무지시, 특수차 부서공간, 선착대 활동 유효성 평가 등)']
I7 = ['우선대응구역(발화층, 직상층) 소방력 배치', '소방력 배치 3단계 (위험구역-직전대기-자원대기소)', '대기단계 운영(1·2단계)', '1선 펌프, 중요탱크 지정', '소방용수 점령(2개소 이상) 및 급수체계 확립']
I8 = ['추가소방력·유관기관 지원요청 및 활용', '필요 시 대응단계 발령 및 통제단 가동 건의']
I9 = ['단위지휘관 지정 및 운영(지리적, 기능적)', '임시의료소 운영 (다수 구조대상자 발생에 따른 대응 등)', '초진 및 완진절차', '상황변화에 따른 지속적 진행상황관리 (자원배치, 화재진압, 배연, 구조대상자, 중요사항 등)']
I10 = ['무선교신원칙(간결, 명확 등) 및 절차 준수 (호출-응답-송신-복창)', '무전 통제 및 불필요한 무전 자제', '무전망 분리 운영 및 불능시 조치', '우선순위보고 조치']
I11 = ['지속적인 위험성 평가(내부, 외부) 및 대응', '진입 금지 명령권 확행']
I12 = ['구조대상자 정보 공유 및 전파', '대원 비상탈출로 확보 및 RIT 운영', '대원 안전 및 긴급탈출절차 준수']
I13 = ['소방활동구역 설정 및 통제선 설치 (낙하물, 붕괴 등에 따른 경계구역 설정)', '재난 문자 발송 등 주민 안전 조치']
I14 = ['지휘통제절차 등 평가 전반 질의']
C = ['① 지휘권 확립', '② 현장대응관리', '③ 의사교환', '④ 안전관리', '⑤ 질의응답']
CP_ = [23, 40, 7, 20, 10]
IT = [[('출동 중 정보수집·전파·지원', 5, 0), ('지휘권 인수 및 선언', 5, 0), ('최초 상황평가 및 보고', 10, 1), ('상황평가에 따른 전략 결정', 3, 0)], [('전술 우선순위 관리 및 대응', 10, 1), ('출동대 임무 지시 및 조정', 5, 0), ('소방력 배치 및 급수체계 운영', 10, 1), ('필요자원 판단 및 요청', 5, 0), ('대응조직 구축 및 진행상황 관리', 10, 1)], [('효율적 의사 소통 및 무전통제', 7, 0)], [('위험성 평가 및 조치', 7, 0), ('인명구조 적절성 및 대원 안전관리', 10, 1), ('소방활동구역 통제 및 시민보호 조치', 3, 0)], [('평가 전반에 관한 사항', 10, 0)]]

# ===== 도입 =====
slide('opening', copy.deepcopy(FD['opening']['els']), N('', 1, '''처음에는 마지막 장면이 멈춰 있다. (클릭) 음악과 함께 영상이 재생되고 같은 장면에서 멈춘다. 한 번 더 넘기면 표지가 나온다.
시작 전에 강의실 스피커 소리를 확인한다.''', '이 영상은 120분에 넣지 않았다. 교육용 연출 장면이다.'), '', '도입')
slide('cover', [S(0, 0, 1920, 1080, BG, anim='none'), I(0, 0, 1920, 1080, 'command-cover-c.webp', vsrc='media/command-v-cover-c.mp4', loop=True, alt='불타는 공장을 세 방면에서 특수차가 방수하고 있다. 파란 헬멧의 지휘대장이 무전하며 현장을 가리키고, 옆 모니터에는 드론이 공장을 돌며 찍는 영상이 나온다. 왼쪽에 드론을 조종하는 구조대원과 이륙장, 오른쪽에 작업자를 부축해 나오는 구조대원 두 명이 있다.'), I(0, 0, 590, 1080, 'firstin-shade-left.png', fit='fill'),      # 그림체는 선착대장 표지와 한 벌(2026-12-30 사용자 요청), 2027-01-02 방어전략 장면으로 바꿈(사용자 요청): 그림 cover_base.py, 드론 시점 cover_orb.py, 움직임 cover_live.py
  I(96, 62, 122, 124, 'mbrief/icc-patch-k.webp', fit='contain', anim='fade'), T(238, 62, 620, 76, '지휘역량강화센터', 63, INK, 800, lh=1.15, ls=.105, delay=.15), T(242, 143, 640, 36, 'INCIDENT COMMAND TRAINING CENTER', 25, '#D5DBEE', 600, ls=.005, delay=.3),
  T(96, 286, 760, 50, '지휘대장 자격인증 교육', 38, '#FFA45C', 700, delay=.45), T(90, 340, 800, 350, '실기평가표<br>해설', 144, INK, 900, lh=1.105, ls=-.045, anim='rise', delay=.55),
  T(96, 716, 800, 52, '공장 화재, 출동부터 완진까지', 38, INK, 700, delay=1.0), T(96, 772, 800, 46, '지표 %s개를 한 현장에서 따라간다' % '<b style="color:#FFA45C">14</b>', 32, INK, 600, delay=1.15),
  S(96, 926, 6, 74, '#D2591B', anim='wipe', delay=1.4), T(122, 916, 620, 48, '교수요원 &nbsp;<b style="color:#fff;font-weight:800;font-size:40px;letter-spacing:.06em">김태의</b>', 30, '#D5DBEE', 600, lh=1.1, delay=1.45), T(122, 966, 700, 40, '대상 지휘대장(소방령)　·　120분　·　2026. 12.', 28, '#D5DBEE', 600, delay=1.55), S(1500, 1030, 300, 50, 'rgba(9,14,29,.72)', '교육용 가상 장면', 24, SUB, anim='none', weight=600, rd=0)],
  N('30초', 0, '''"오늘은 실기평가표 14개 지표를 공장 화재 한 건으로 따라가 보겠습니다. 출동하는 순간부터 완진을 보고할 때까지입니다."
화면은 오늘 현장의 마지막 고비다. 안에 있던 사람이 모두 빠져나오고, 지휘대장이 방어전략으로 바꿔 세 방면에서 특수차로 방수한다. 물탱크차가 물을 대고, 오른쪽은 비워 둔다.
드론이 공장을 한 바퀴 돌고, 지휘대장 옆 모니터에는 그 드론이 보는 화면이 그대로 나온다. 둘레는 산업단지다. 왼쪽은 드론을 조종하는 구조대원과 이륙장이다.
"여러분이라면 이 순간 무엇을 가장 먼저 말하겠습니까?" 답은 듣기만 하고 넘어간다.''', VIR), '30초', '도입')
fl = copy.deepcopy(FD['floor']['els'])
for e_ in fl:
    if e_.get('screen') == 'media/firstin-v-floor-screens-a.mp4': e_['screen'] = 'media/firstin-v-floor-screens-b.mp4'      # 훈련실 화면 속 차량에 인천소방 로고(orb21_logo.py)
for e in fl:
    if e.get('html') == '13개 지표 · 100점': e['html'] = '14개 지표 · 100점'
slide('floor', fl, N('1분 30초', 4, '''"여러분이 평가받을 곳입니다. 세 곳이 동시에 움직입니다."
(클릭 1) 지휘관실 A — 평가자가 큰 화면으로 현장을 보고 무전으로 지휘한다.
(클릭 2) 통제석 — 퍼실리테이터와 무전요원이 출동대 역할로 응답하고 상황을 준다.
(클릭 3) 평가관실 — 평가관이 같은 화면을 보고 무전을 들으며 평가표를 작성한다.
(클릭 4) "말하면 움직이고, 보여 준 만큼 평가됩니다."
화면을 끌면 돌려 볼 수 있다. 다음 클릭에 제자리로 돌아온다.''', '방 번호와 자리는 평가 당일 운영에 따라 달라질 수 있다. 무전 문구는 설명을 위한 예시다.', MAN), '1분 30초', '도입')
CMX, CMY = 356, 11
# 4쪽 「평가관은 무엇을 보는가」: 선착대장 3쪽과 같은 짜임(2026-12-30 사용자 요청), 현장 · 지표 수 · 평가관 화면은 공장 화재로
ak = copy.deepcopy(FD['ask']['els'])
for e in ak:
    if e['id'] == 'i0017': bg_ = e
    if e.get('src') == 'media/firstin-v-judges-k.webp': e.update(src='media/command-judges-e.webp', vsrc='media/command-v-judges-e.mp4', alt='평가관 3명이 나란히 앉아 공장 화재 현장 화면 3개를 보며 평가표를 적는다.')
    if e.get('html') == '<span data-count="13">13</span>': e['html'] = '<span data-count="14">14</span>'
    if e.get('html') == '선착대장': e['html'] = '지휘대장'
    if e.get('html') in ('출동', '지휘', '대응', '소통'): e['html'] = {'출동': '지휘', '지휘': '대응', '대응': '소통', '소통': '안전'}[e['html']]      # 지휘대장 평가표의 다섯 항목 차례
    if e['id'] in ('s0028', 's0029', 's0030', 's0031', 't0032'): e['x'] += CMX; e['y'] += CMY
    if e['id'] in ('s0030', 's0031', 't0032'): e['x'] += 60
    if e.get('src') == 'media/firstin-s-radio3.svg': e.update(src='media/command-s-radio-a.svg', x=904, y=780, w=780, h=270)
    if e.get('html') == '무전 음성': e['x'], e['y'] = 1287, 971
ak[ak.index(bg_)] = I(0, 0, 1920, 1080, 'command-ask-e.webp', vsrc='media/command-v-ask-e.mp4', loop=True)
for e in ak:
    if 'shade-left' in (e.get('src') or ''): e['w'] = 1060      # 펌프차 앞문 로고가 그늘에 묻히지 않게
slide('ask', ak + [S(1590, 1030, 330, 50, 'rgba(9,14,29,.72)', '교육용 가상 장면', 24, SUB, anim='none', weight=600, rd=0)], N('1분', 1, '''"공장 화재 현장에 지휘대장으로 도착했다고 생각해 보십시오. 평가관은 무엇을 볼까요?" 잠깐 답을 들어 본다.
위쪽 세 칸은 지휘관이 따라야 할 기준이다: 표준작전절차(SOP) 가운데 지휘통제절차, 긴급구조현장지휘규칙, 무전교신 원칙.
(클릭) 평가표에 정해진 지표 14개를 무전 지시와 현장 지휘로 보여 주는지를 본다. 불을 얼마나 빨리 껐는지를 겨루는 평가가 아니다.
"평가관은 여러분과 같은 화면을 보고 무전을 듣습니다. 속으로 한 판단은 보이지 않습니다."''', '긴급구조현장지휘규칙은 현장지휘론이 근거로 드는 법령이며, 평가표에 이름이 직접 적혀 있지는 않다. ' + VIR, MAN + ' / 「긴급구조대응활동 및 현장지휘에 관한 규칙」(국가법령정보센터)'), '1분', '도입')
def cards3(items, y=250, h=600, step0=0):
    o = []
    for i, (im, a, b_, c) in enumerate(items):
        x = 96 + i * 586; o += [S(x, y, 556, h, 'rgba(13,20,39,.86)', radius=12, stroke='rgba(255,255,255,.18)', sw=1.5, anim='rise', delay=i * .15, rd=0), I(x, y, 556, 290, crop(im), mask='round', radius=12, anim='fade', delay=i * .15 + .1), S(x + 28, y + 322, 54, 54, OR, str(i + 1), 32, '#0B1121', 27, shape='ellipse', delay=i * .15 + .15, ls=0), T(x + 98, y + 318, 440, 64, a, 44, INK, 800, delay=i * .15 + .2), T(x + 28, y + 396, 500, 100, b_, 32, SUB, 600, delay=i * .15 + .25), T(x + 28, y + h - 70, 500, 44, c, 28, ORL, 700, delay=i * .15 + .3)]
    return o
# 5쪽 「학습목표」: 선착대장 5쪽과 같은 짜임 · 등장 차례(2026-12-30 사용자 요청). 배경과 칸 그림은 공장 화재 반복 영상(goals_pics.py), 글은 지휘대장 것
GP = {'media/firstin-g-evalroom3-nt2-k.webp': ('room', '평가장. 왼쪽에서 응시자가 공장 화재 화면을 보며 무전하고 오른쪽에서 평가관 3명이 채점한다.'), 'media/firstin-s-dx-size-kba.webp': ('fire', '불타는 공장. 창문과 처마에서 불길이 나오고 대원들이 물을 뿌린다.'), 'media/firstin-s-dx-say-iba.webp': ('say', '파란 헬멧을 쓴 지휘대장이 불빛 앞에서 무전기로 말한다.')}
gl = copy.deepcopy(FD['goals']['els']); gl[0] = I(0, 0, 1920, 1080, 'command-ask-e.webp', vsrc='media/command-v-ask-e.mp4', loop=True, rk=1)
for e in gl[1:]:
    if e.get('src') in GP: gn, ga = GP[e['src']]; e.update(src='media/command-s-goal-%s-c.webp' % gn, vsrc='media/command-v-goal-%s-c.mp4' % gn, loop=True, alt=ga)
    if e.get('html') == '지표 13개를 출동부터<br>이양까지 현장 순서에': e['html'] = '지표 14개를 출동부터<br>완진까지 현장 순서에'
    if e.get('html') == '핵심 단어를 넣어<br>무전으로 지시하고 보고': e['html'] = '핵심 낱말을 넣어<br>무전으로 지시하고 보고'
slide('goals', gl,
  N('1분', 1, '''"오늘 교육이 끝나면 세 가지를 할 수 있어야 합니다."
하나, 평가가 어떻게 진행되고 합격 조건 두 가지가 무엇인지 말한다. 둘, 지표 14개를 출동부터 완진까지 현장 순서에 연결한다. 셋, 핵심 낱말을 넣어 무전으로 지시하고 보고한다.
(클릭) 끝나기 전에 말하기 연습 5분과 확인 문제 3개가 있다.''', '교육 목표는 평가표의 항목을 바탕으로 이 교안에서 정한 것이다.'), '1분', '도입')
# 6쪽 「오늘의 진행 순서」: 선착대장 6쪽과 같은 짜임(2026-12-30 사용자 요청). 아래 시간 띠는 두 교안이 함께 쓰는 firstin-deck/timebar.py
sys.path.insert(0, os.path.join(H_, '..', 'firstin-deck')); import timebar
AGP = [('command-s-goal-room-c.webp', 40, 50, 1.0, '1부', '평가 방법', '어떻게<br>평가받는가', 8), ('command-ag-judges-b.webp', 50, 50, 1.0, '2부', '세부지표', '5항목 · 14지표<br>★ 5', 7), ('command-ag-attack-b.webp', 50, 50, 1.0, '3부', '현장 1~3단계', '인수 · 공격전략<br>전환과 탈출', 40),
       ('command-ag-rest-c.webp', 50, 50, 1.0, '', '쉬는 시간', '물 한 잔,<br>질문 받기', 10), ('command-ag-defense-c.webp', 50, 50, 1.0, '3부', '현장 4~6단계', '방어전략 · 소통<br>초진과 완진', 41), ('command-ag-meeting-c.webp', 50, 50, 1.0, '', '확인 · 정리', '확인 문제 셋<br>가져갈 셋', 9)]
ag = [e for e in copy.deepcopy(FD['agenda']['els']) if e['y'] < 730 and not (e['type'] == 'text' and e['w'] == 10)]; ag[0] = I(0, 0, 1920, 1080, 'command-who-c.webp', kb='zoom-in', kbSpeed=.5, kbAmt=.4)
for k, (f_, px_, py_, z_, p_, a_, b__, m_) in enumerate(AGP):
    x_ = 96 + 290 * k; g_ = [e for e in ag if x_ <= e['x'] < x_ + 278 and e['y'] >= 236]; tx = [e for e in g_ if e['type'] == 'text']; assert len(tx) == 3, len(tx)
    for e in g_:
        if e['type'] == 'image': e.update(src='media/' + f_, px=px_, py=py_, zoom=z_); e.pop('fx', None); e.pop('vsrc', None)
    tx[0]['html'], tx[1]['html'], tx[2]['html'] = a_, b__, '<span data-count="%d">%d</span><span style="font-size:27px">분</span>' % (m_, m_)
ag += timebar.bar(S, T, I, 'command-ag', os.path.join(H_, '../../taestep/media'), [('도입', 5, '#5C7CA8', None, 0), ('1부', 8, '#5C8FD6', 0, 0), ('2부', 7, '#5C8FD6', 1, 0), ('3부 현장 1~3단계', 40, '#D2591B', 2, 1), ('쉼', 10, '#6B7690', 3, 0), ('3부 현장 4~6단계', 41, '#D2591B', 4, 1), ('정리', 9, '#2FA4B0', 5, 0)])
ag.append(T(96, 932, 1728, 56, '3부가 본론 %s %s을 출동부터 완진까지 끝까지 따라갑니다' % (B('→'), B('공장 화재 한 건')), 36, INK, 800, 'center', anim='chars', delay=4.8))
slide('agenda', ag,
  N('1분', 0, '''"3부가 오늘의 본론입니다. 공장 화재 한 건을 처음부터 끝까지 따라갑니다."
카드 여섯 장이 차례로 넘어오고, 아래 띠가 120분을 실제 길이로 채운다(약 6초). 카드에서 내려온 색 띠를 따라가면 그 부분이 몇 분부터 몇 분까지인지 보인다.
도입 5분, 1부 8분, 2부 7분, 3부 앞 40분, 쉬는 시간 10분, 3부 뒤 41분, 정리 9분, 모두 120분이다. 쉬는 시간은 시작 60분 뒤다.''', '교시 시간이 다르면 쉬는 시간의 위치를 학교 기준에 맞춘다.'), '1분', '도입')

# ===== 1부 =====
P1_ = '1부 평가 방법'
def wide(img, items, x=96, w=900, px=50):      # 왼쪽 안내 칸 여러 개 + 오른쪽 그림
    h = 640 // len(items); o = [I(0, 0, 1920, 1080, img, px=px, kb='zoom-in', kbSpeed=.5, kbAmt=.3), I(0, 0, 1300, 1080, 'firstin-shade-left.png', fit='fill'), S(0, 0, 1040, 1080, 'rgba(9,14,29,.66)', anim='none')]
    for i, (a, b_, hot) in enumerate(items): y = 240 + i * h; o += [S(x, y, w, h - 18, 'rgba(240,134,58,.22)' if hot else 'rgba(13,20,39,.9)', radius=10, stroke=OR if hot else 'rgba(255,255,255,.18)', sw=2.5 if hot else 1.5, step=i, anim='rise', rd=0), S(x, y, 7, h - 18, OR if hot else TEAL, step=i, rd=0), T(x + 32, y + 14, w - 50, 40, a, 28, ORL if hot else '#7ADCE6', 700, step=i), T(x + 32, y + 56, w - 50, h - 80, b_, 38, INK, 700, step=i, lh=1.35)]
    return o
# 7쪽 1부 표지: 선착대장 7쪽과 같은 짜임(2027-01-01 사용자 요청). 배경 = 4쪽 공장 화재 장면. 시간 30초는 11쪽에서 가져옴(1부 8분 그대로)
p1_ = copy.deepcopy(FD['p1']['els']); p1_[0] = I(0, 0, 1920, 1080, 'command-ask-e.webp', vsrc='media/command-v-ask-e.mp4', loop=True, alt='불타는 공장 앞 도로. 펌프차와 물탱크차가 수관으로 이어져 있고, 지휘차 옆에서 파란 헬멧의 지휘대장이 불을 가리킨다.')
PX = {'선착대장 자격인증,': '지휘대장 자격인증,', '선착대장이란': '지휘대장이란', '실기평가 30분': '실기평가 35분'}; px_ = set()
for e in p1_:
    if e.get('html') in PX: px_.add(e['html']); e['html'] = PX[e['html']]
assert px_ == set(PX) and '선착' not in json.dumps(p1_, ensure_ascii=False), px_
slide('p1', p1_, N('30초', 0, '"먼저 평가가 어떻게 진행되는지 짧게 봅니다. 다섯 가지입니다."\n목록을 위에서 아래로 한 번 읽고 넘어간다. 다음 다섯 쪽이 이 순서 그대로다.'), '30초', P1_, 'zoom')
# 7쪽: 선착대장 8쪽과 같은 짜임(2026-12-30 사용자 요청). 그림 = 위에서 내려다본 공장 화재 현장(command-who-c.webp), 움직임 = cover_move.py who. 글은 지휘대장 것
wh = copy.deepcopy(FD['who']['els']); wh = [e for e in wh if not (e['x'] > 900 and e['type'] != 'image')]
wh[0] = I(0, 0, 1920, 1080, 'command-who-c.webp', vsrc='media/command-v-who-c.mp4', loop=True, alt='불타는 공장 앞 도로. 파란 헬멧을 쓴 지휘대장이 무전기를 들고 불을 가리키고, 옆에서 선착대장이 상황판을 들고 있다. 뒤에 지휘차와 구조공작차가 서 있다.')
wh[1].update(w=1010)      # 그늘은 글 칸까지만 — 지휘대장이 어두워지지 않게
WX = {'선착대장은 가장 먼저 도착한 지휘관이다': '지휘대장은 전략을 다시 짜는 지휘관이다', '선착대장': '지휘대장', '신속한 상황대처 · 초기현장 장악 및 보고': '지휘권 확립 · 직관적 의사결정 · 전략의 재구성', '팀장, 단일 출동대의 장으로서 직무수행능력을 높인다': '소방서의 지휘대장으로서 직무수행능력을 높인다', '출처: 현장지휘관 자격인증제 운영매뉴얼(개정안)': '출처: ' + MAN}; wx_ = set()
for e in wh:
    h_ = e.get('html') or ''
    if h_ in WX: wx_.add(h_); e['html'] = WX[h_]
    if h_.startswith('119안전센터'): wx_.add('who'); e.update(html='긴급구조현장지휘대장 · 지휘팀장 등<br>출동대를 지휘하는 <span style="color:#FF9A4D">보직</span>', fs=28, x=396, w=456)
    if h_.startswith('지휘팀이 오기 전'): wx_.add('key'); e['html'] = '선착대장이 만든 초기 대응을<br><span style="color:#FFA45C">넘겨받아 키우는 사람</span>을 평가한다'
assert wx_ == set(WX) | {'who', 'key'}, wx_
def tagp(px, py, bx, by, w, text, dl, hot=0):      # 그림 속 이름표: 점 → 선 → 이름. 지휘대장만 주황
    h = 58 if hot else 54; up = by < py; y0, y1 = (by + h, py - 8) if up else (py + 8, by); c = OR if hot else '#7ADCE6'
    return [S(px - 8, py - 8, 16, 16, c, shape='ellipse', stroke='#FFFFFF', sw=3, anim='pop', delay=dl, rd=0), S(px - 1.5, y0, 3, y1 - y0, c if hot else '#FFFFFF', anim='fade', delay=dl + .15, rd=0),
            S(bx, by, w, h, OR if hot else 'rgba(9,14,29,.92)', text, 36 if hot else 30, '#0B1121' if hot else INK, radius=8, stroke=OR if hot else 'rgba(255,255,255,.3)', sw=1.5, weight=800 if hot else 700, anim='wipe', delay=dl + .25, ls=-.02, rd='t')]
wh += [S(935, 926, 172, 40, 'rgba(240,134,58,.20)', shape='ellipse', stroke=OR, sw=3, anim='pop', delay=.9, emph='pulse', rd=0)] + tagp(1021, 800, 931, 724, 180, '지휘대장', .6, 1) + tagp(929, 962, 868, 996, 150, '선착대장', 1.0) + tagp(1376, 884, 1316, 800, 120, '지휘차', 1.3)
slide('who', wh,
  N('1분 30초', 4, '''"지휘대장 과정의 대상은 소방경과 소방령입니다. 오늘은 소방령 여러분을 기준으로 진행합니다."
그림에서 지휘대장 · 선착대장 · 지휘차를 차례로 짚는다. 선착대장이 상황판을 들고 설명하고, 지휘대장이 무전기를 들고 지휘를 이어받는 순간이다.
(클릭) 평가의 초점은 지휘권 확립, 직관적 의사결정, 정보습득을 통한 전략의 재구성이다.
(클릭) 평가의 목적은 소방서의 지휘대장으로서 직무수행능력을 높이는 것이다.
(클릭) 면접 없이 실기평가만 한다.
(클릭) "선착대장과 다른 점은 이미 시작된 현장을 넘겨받는다는 것입니다."''', '', MAN + ' — 평가과정 설계(긴급구조현장지휘대장)'), '1분 30초', P1_)
# 8쪽 「인증은 3단계」: 선착대장 계단 장과 같은 짜임(2026-12-30 사용자 요청). 지휘대장이 세 단계를 뛰어오르는 영상 = stairs_comp.py(공장 화재 배경 · 「현장지휘관 Ⅱ」 표지). 글 · 숫자는 지휘대장 것
st = copy.deepcopy(FD['stage3']['els']); del st[1]; st[0] = I(0, 0, 1920, 1080, 'command-climb-bg-c.webp')
SW = {'35시간 이상': '70시간 이상', '나라배움터': '각 과목 40점 이상', '출처: 현장지휘관 자격인증제 운영매뉴얼(개정안)': '출처: ' + MAN}; sw_ = set()
for e in st:
    if 'run2' in (e.get('src') or ''): e.update(src='media/command-v-climb-p-c.webp', vsrc='media/command-v-climb-c.mp4', alt='파란 헬멧을 쓴 지휘대장이 불타는 공장 앞 계단 세 구간을 뛰어올라 앞을 가리킨다.')
    if e.get('html') in SW: sw_.add(e['html']); e['html'] = SW[e['html']]
    if e.get('html') == '각 과목 40점 이상': e['fs'] = 26
    if e.get('delay') == 3.57 and e.get('html') == '60점 이상': e.update(html='평균 60점 이상', x=e['x'] - 90, w=300); st[st.index(e) + 1]['x'] -= 90
    if e['y'] > 200 and e['y'] + e['h'] < 656 and e['type'] != 'image': e['y'] = round(e['y'] - 10, 1)      # 영상 속 계단이 10 위에 있다
st.insert(2, I(0, 0, 1920, 640, 'command-v-climb-lp-c.webp', vsrc='media/command-v-climb-l-c.mp4', loop=True, anim='fade', delay=11.5, dur=.6, rd=0))      # 다 오른 뒤에도 불 · 연기가 이어진다
assert sw_ == set(SW), set(SW) - sw_
RKS = ['1부 평가 방법', '인증은 3단계, 마지막이 실기평가다', '1단계', '사이버교육', '각 과목 40점 이상', '평균 60점 이상', '2단계', '집합교육', '70시간 이상', '60점 이상', '3단계', '실기평가', 'VR 현장지휘', '70점 이상', '자격인증']      # 휴대폰 세로: 단계마다 묶어 읽는다
for e in st:
    if e.get('html') in RKS and not (e.get('rd') == 0 and e['html'].endswith('단계')): e['rk'] = 1 + RKS.index(e['html']); e.pop('rd', None)
slide('stage3', st,
  N('1분 30초', 1, '''장이 열리면 지휘대장이 세 단계를 뛰어오른다(약 12초). 멈출 때까지 보게 한 뒤 설명한다.
1단계 사이버교육: 각 과목 40점 이상, 전 과목 평균 60점 이상. 2단계 집합교육: 70시간 이상, 60점 이상. 3단계 실기평가: 가상재난(VR) 현장지휘, 70점 이상.
(클릭) "오늘 다루는 것은 3단계 실기평가입니다. 70점 이상이어야 합니다."''', '교육을 들으면 인증을 받는다는 뜻으로 말하지 않는다. 계단 끝의 「현장지휘관 Ⅱ」는 향하는 자리를 보인 그림이다. 집합교육 70시간은 원격교육 35시간 이내를 함께 할 수 있다.', MAN + ' — 지휘대장 자격인증 과정'), '1분 30초', P1_)
# 9쪽: 선착대장 10쪽과 같은 짜임(2026-12-30 사용자 요청). 길이는 35분 기준, 글 · 숫자는 지휘대장 것
t9 = copy.deepcopy(FD['time30']['els']); assert len(t9) == 40, len(t9)
t9[0] = I(0, 0, 1920, 1080, 'command-who-c.webp', anim='none')
M9 = 1728 / 35.; X1, X2 = round(96 + 5 * M9, 1), round(96 + 30 * M9, 1); W1, W2 = round(5 * M9, 1), round(25 * M9, 1)
def u9(i, was, **k): assert was in (t9[i].get('html') or t9[i].get('src') or ''), (i, was, t9[i].get('html')); t9[i].update(k)
u9(3, '실기평가는', html='25분 동안 지휘하고 5분 동안 답한다'); t9[6]['x'], t9[7]['x'] = X1 - 1, X2 - 1; u9(8, '약 30분', html='약 35분')
u9(9, 'room-one', src='media/command-s-one-b.webp', w=W1 - 12, px=50, py=50, zoom=1); u9(10, 'room-three', src='media/command-judges-e.webp', x=X2 + 12, w=W1 - 12, px=50, py=22, zoom=1); u9(11, 'alone', src='media/command-s-lead-b.webp', x=X1 + 10, w=W2 - 20, px=50, py=50, zoom=1)
for i in (12, 13, 14): t9[i]['x'] += X1 - 374
u9(14, '혼자', html='무전으로 지휘하는 <span style="color:#FFA45C">25분</span>'); t9[12]['w'] = 400; t9[14]['w'] = 366
t9[15]['w'] = W1 + 26; t9[16]['w'] = t9[17]['w'] = W1; t9[18].update(x=X1, w=W2 + 26); u9(19, '20', x=X1, w=W2, html='<span data-count="25">25</span>분'); u9(20, '가상', x=X1, w=W2); t9[21].update(x=X2, w=W1); t9[22].update(x=X2, w=W1 - 26); u9(23, '질의', x=X2, w=W1)
for i, h_, x_ in ((25, '5분', X1), (26, '30분', X2), (27, '35분', 1824)): t9[i].update(html=h_, x=x_ - 60)
u9(33, '가상 현장지휘 20분', html=t9[33]['html'].replace('20분', '25분'))
K9 = next(i for i, e in enumerate(t9) if '지표 12개' in (e.get('html') or ''))
u9(K9, '지표 12개', html='25분에 <span style="color:#FFA45C">지표 13개</span>, 하나에 2분이 안 된다', w=770); t9[K9 + 1]['x'] = 930; t9[K9 + 2].update(x=1030, w=770); u9(K9 + 3, '출처', html='출처: ' + MAN)
t9.append(T(1224, 62, 600, 60, '1인당 약 35분', 32, SUB, 700, 'right'))
R9 = ''.join('<path d="M%.1f 124v-24" stroke="#fff" stroke-width="3" stroke-opacity=".8"/>' % (W2 * k / 13) for k in range(1, 13)); timebar._w(os.path.join(H_, '../../taestep/media'), 'command-t35-rule-a.svg', W2, 124, R9)
t9.append(I(X1, 440, W2, 124, 'command-t35-rule-a.svg', fit='fill', step=5, anim='wipe', dur=1.0, delay=.3, rd=0))      # 25분을 지표 13개로 나눈 눈금
slide('time35', t9,
  N('1분 30초', 5, '''(클릭) 평가 안내 5분: 가상환경을 추첨한다. (클릭) 가상(VR) 현장지휘 25분: 화면을 보고 무전으로 지휘한다. (클릭) 질의응답 5분: 훈련에서 확인하지 못한 역량을 묻는다.
(클릭) 평가표로 보면 현장지휘 25분이 ①~④ 항목 90점, 질의응답 5분이 ⑤ 항목 10점이다.
(클릭) 막대에 눈금 13칸이 생긴다. "25분에 지표 13개입니다. 하나에 2분이 채 안 됩니다. 순서가 몸에 익어 있어야 판단에 쓸 시간이 남습니다."''', '「하나에 2분이 안 된다」는 25분을 13으로 나눈 강사 계산이다. 실제 평가가 지표마다 시간을 나누지는 않는다. 「약 35분」은 5 + 25 + 5분을 더한 값이다.', MAN + ' — 지휘대장 자격인증 평가방법'), '1분 30초', P1_)

# 10쪽 「가상 재난 현장에서, 무전으로 평가받는다」: 선착대장 11쪽 짜임을 공장 화재로(2026-12-30 사용자 요청). 왼쪽 판 = how_slide.py, 칸 그림 = how_pics.py
import how_slide
HOWTAG = [dict(e, step=n) for n, L in ((1, tagp(1262, 306, 1112, 196, 300, '오늘의 가상환경', 3.0)), (2, tagp(1566, 856, 1300, 0, 0, '', 0)[:1]), (3, tagp(1521, 414, 1416, 262, 210, '처진 지붕', 1.2, 1) + tagp(1846, 520, 1722, 600, 180, '밀린 벽', 1.5, 1))) for e in L]
HOWTAG += [S(1500, 855, 58, 3, '#FFFFFF', step=2, delay=.7, anim='fade', rd=0), S(1260, 829, 240, 54, 'rgba(9,14,29,.92)', '무전으로 말한다', 30, INK, radius=8, stroke='rgba(255,255,255,.3)', sw=1.5, step=2, delay=.8, anim='wipe', ls=-.02, rd='t')]
hw_ = copy.deepcopy(FD['how']['els']); hh_ = [e for e in hw_ if e['y'] < 200 and e['type'] != 'image' and not e.get('step')]
slide('how', [I(0, 0, 1920, 1080, 'command-how-b.webp', vsrc='media/command-v-how-b.mp4', loop=True, alt='끝쪽이 불타는 오래된 공장. 지붕 가운데가 처지고 벽 패널이 부풀었다. 펌프차 옆 조작반에서 수관 두 줄이 나와 진압대가 물을 쏘고, 지휘대장이 무전하며 처진 지붕을 가리킨다.')]
  + [dict(e, w=1180) for e in hw_ if 'shade-left' in str(e.get('src'))] + hh_ + how_slide.build(T, S, I) + HOWTAG + [dict(next(e for e in hw_ if '출처' in str(e.get('html'))), html='출처: ' + MAN), S(1420, 1022, 400, 46, 'rgba(9,14,29,.72)', '공장 · 붕괴 조짐은 교육용 설정', 24, SUB, anim='none', weight=600, rd=0)],
  N('1분 30초', 4, '''(클릭) 가상환경 다섯 곳 가운데 한 곳을 추첨하고 평가를 시작한다. 매뉴얼에 실린 예시는 노래방 · 고시원 · 공사장 · 빌라 · 아파트이고, 난이도는 자격에 따라 조절할 수 있다. 오늘 수업은 공장 화재로 진행한다.
(클릭) 평가관은 VR 화면과 무전 음성으로 행동을 관찰하고, 확인하지 못한 역량은 음성으로 묻는다. 서로 얼굴을 보지 않는다.
(클릭) 절차대로 지휘하는 중에 위기 상황이 갑자기 주어진다. 그림의 붕괴 조짐은 이 교안의 예다. "지붕이 처지고 벽이 부풀었습니다. 지금 무엇을 말하겠습니까?" 답은 듣기만 하고 넘어간다.
(클릭) "머릿속으로만 판단하면 평가관은 알 수 없습니다. 무전과 행동으로 보여야 합니다."''', '공장이 추첨 목록에 있다고 말하지 않는다. 매뉴얼의 예시 다섯 곳에는 공장이 없다. 실제 평가의 가상환경과 돌발 상황은 당일 운영에 따른다. 평가관은 3명 이상이고 운영기관 밖의 평가관이 1명 이상 들어간다.', MAN + ' — 인증평가 공통사항(가상재난 시뮬레이션 평가방법, 평가관 구성)'), '1분 30초', P1_)

# 11쪽: 왼쪽 판은 선착대장 12쪽과 함께 쓰는 firstin-deck/passcard.py, 오른쪽은 공장에서 작업자를 부축해 나오는 구조 장면(2027-01-02 사용자 결정 D안, rescue12_rig.py — 처음 8초는 두 조가 걸어 나와 멈추고, 뒤 8초를 되풀이). 앞 그림 command-rest-e 는 남겨 둠
import passcard
ps_ = copy.deepcopy(FD['pass']['els']); hd_ = [e for e in ps_ if e['y'] < 200 and e['type'] != 'image']; sh_ = next(e for e in ps_ if 'shade-left' in str(e.get('src')))
bc = lambda x, y, d: [dict(t='beacon', x=x, y=y, r=14, c='red', a=.7, s=1, d=d), dict(t='beacon', x=x, y=y, r=4.2, c='red', a=1, s=1, d=d), dict(t='beacon', x=x, y=y, r=1.5, c='white', a=1, s=1, d=d)]
slide('pass', [I(0, 0, 1920, 1080, 'command-pass-d.webp', vsrc='media/command-v-pass-d.mp4', loop=False, loopAt=8, alt='불타는 공장 출입구. 구조대원이 수건으로 입을 막은 작업자를 부축해 연기 속 출입구에서 젖은 마당으로 걸어 나오고, 뒤에서 한 조가 더 따라 나온다. 왼쪽에서 지휘대장이 무전하며 나갈 길을 가리키고, 오른쪽 안쪽에서 진압대원 두 명이 무릎을 꿇고 불에 물을 쏜다.'), sh_] + hd_
  + passcard.build(5, '총점을 챙기면서 <span style="color:#FFA45C">별표 다섯</span>을 하나도 놓치지 않는다') + [dict(next(e for e in ps_ if '출처' in str(e.get('html'))), html='출처: ' + MAN + ' · 그림: 교육용 가상 장면')],
  N('1분 30초', 5, '''"합격 조건은 두 가지입니다." (클릭) 첫째, 총점 70점 이상이다.
(클릭) 둘째, 주요행동지표 5개에 최저점이 없어야 한다. (클릭) 하나라도 평가관 과반수가 최저점을 주면 총점이 70점을 넘어도 불합격이다.
(클릭) 평가가 끝난 뒤. 자의 길이가 실제 날짜 수다. 결과는 평가 기간이 끝나고 10일 이내에 통보하고, 이의신청은 결과 통보일부터 30일 이내다. 합격하면 인증을 받은 다음 해부터 2년마다 보수교육을 받는다. 2회 연속 불합격(미응시 포함)이면 바로 다음 회차에 응시할 수 없다(질병 등 정당한 사유는 제외).
(클릭) "별표 다섯이 무엇인지 2부에서 봅니다."''', '점수 자체보다 별표 다섯을 하나도 빠뜨리지 않는 것이 요점이라고 설명한다. 「최저점」이 몇 점인지는 매뉴얼에 없다. 질문이 나오면 추측하지 말고 평가 담당 부서의 기준을 확인해 답한다.', MAN + ' — 지휘대장 합격기준, 합격자 관리, 응시제한, 이의제기 처리절차'), '1분 30초', P1_)

# ===== 2부 =====
P2_ = '2부 평가 세부지표'
# 12쪽 「5 · 100 · 14 · 5 › 평가표의 뼈대」: 선착대장 14쪽을 바탕으로(2026-12-30 사용자 요청) — bones.py. 그전 「14개 지표를 한 장으로 본다」의 항목 · 지표 이름 · 배점을 모두 옮겨 담음
import bones
_IL = [I1, I2, I3, I4, I5, I6, I7, I8, I9, I10, I11, I12, I13, I14]      # 지표 차례대로(①-1 … ⑤-1)
def picks():      # 13쪽(2027-01-02 사용자 요청): 이름이 나온 뒤 칸을 누르면 그 지표의 세부지표(표준해설서 문구 그대로)가 펼쳐진다. 위 세 줄 = 칸 아래에, 아래 두 줄 = 칸 위에
    o = []; n = 0
    for r, L in enumerate(IT):
        x = bones.X0; y = bones.Y0 + r * bones.PI
        for k, (name, q, st) in enumerate(L):
            w = q * bones.U - 6; o.append(dict(b=[x, y, w + (nl_w(name, 28) + 24 if q == 3 else 0), bones.H], no='%s-%d' % (C[r][0], k + 1), t=name, tag='%d점' % q, L=_IL[n], p=[424, bones.Y0 + (r + 1) * bones.PI + 6, 1400] if r < 3 else [424, y - 14, 1400], **(dict(hot=1) if st else {}), **(dict(up=1) if r > 2 else {}))); x += q * bones.U; n += 1
    assert n == 14
    return [T(690, bones.Y0 + 2 * bones.PI, 900, bones.H, '칸을 누르면 <b style="color:%s">세부지표</b>가 나온다' % ORL, 30, SUB, 700, step=3, exit=4, delay=1.1, anim='fade', valign='middle', rd=0), dict(id='pk13', type='widget', kind='pickcard', x=0, y=0, w=1920, h=1080, step=3, anim='none', alt='행동지표 14개. 누르면 세부지표가 펼쳐진다', head='평가표 세부지표', cells=o)]
slide('table14', back('command-ask-e.webp', .84) + head(P2_, '5 · 100 · 14 · 5 <span style="color:#FFA45C;font-weight:900">›</span> 평가표의 뼈대', '칸의 길이가 배점이다') + bones.build(T, S, I, C, CP_, IT) + band('별표 다섯이 <b style="color:%s">50점, 평가표의 절반</b>이고 합격 조건이다' % ORL, 6, y=916, h=84, fs=38) + src(MAN + ' · ' + HB) + picks(),
  N('3분', 6, '''흩어져 있던 14칸이 제자리를 찾는다(약 3초). 멈춘 뒤 시작한다.
(클릭) 평가항목 5개. (클릭) 100점 만점. 항목 점수는 23 · 40 · 7 · 20 · 10점이고, 칸이 길수록 배점이 크다. (클릭) 행동지표 14개의 이름이 칸 안에 나온다. 다 읽지 말고 줄마다 하나씩만 짚는다.
이때부터 칸을 누르면 그 지표의 세부지표가 펼쳐진다. 다른 칸을 누르면 바뀌고, 같은 칸을 다시 누르거나 빈 곳을 누르면 닫힌다. 모두 열지 말고 질문이 나온 칸이나 ★ 한두 칸만 연다. 자세한 것은 3부에서 다룬다.
(클릭) 주요행동지표 5개, 주황 테두리.
(클릭) 현장대응관리만 밝게 남는다. "40점으로 가장 크고, 별표 다섯 가운데 셋이 여기 있습니다."
(클릭) "별표 하나가 10점, 다섯이면 50점입니다. 평가표의 절반이면서, 하나라도 평가관 과반수가 최저점을 주면 불합격입니다."''', '「평가표의 절반」은 별표 다섯의 배점(각 10점)을 더한 강사 계산이다. 질의응답도 10점이지만 주요행동지표가 아니다.', MAN + ' — 평가세부지표 / ' + HB), '3분', P2_)
# 13쪽 별표 다섯: 칸 그림을 선착대장 그림체로 새로 그림(2026-12-30 사용자 요청) — star_pics.py
ST = [('report', '최초 상황평가<br>및 보고', '①-3', '방면지정 · 지휘형태', '지휘대장이 불난 공장을 가리키며 무전으로 보고한다'), ('rescue', '전술 우선순위<br>관리 및 대응', '②-1', '대원안전 다음 인명구조', '구조대원 두 명이 작업자를 한 명씩 부축해 공장에서 나온다'), ('water', '소방력 배치 및<br>급수체계 운영', '②-3', '3단계 배치 · 용수 2개소', '소화전에서 물탱크차, 펌프차 조작반, 공장까지 수관이 이어진다'), ('org', '대응조직 구축 및<br>진행상황 관리', '②-5', '단위지휘관 · 초진과 완진', '상황판 앞에서 지휘대장이 단위지휘관 세 명과 회의한다'), ('rit', '인명구조 적절성<br>및 대원 안전관리', '④-2', 'RIT · 긴급탈출', '신속동료구조팀 네 명이 장비를 펼쳐 놓고 공장 앞에서 대기한다')]
def star5():
    o = []
    for i, (im, t, no, c, alt) in enumerate(ST):
        x = 96 + i * 349; s_ = i or None
        o += [S(x, 226, 333, 668, 'rgba(13,20,39,.94)', radius=12, stroke=OR, sw=2, step=s_, anim='rise', rd=0), I(x + 2, 228, 329, 400, 'command-s5-%s-b.webp' % im, mask='round', radius=11, step=s_, delay=.1, anim='zoom', alt=alt),
              T(x + 20, 644, 300, 44, '<b style="color:%s">★</b> 지표 %s' % (OR, no), 30, ORL, 700, step=s_, delay=.2), T(x + 20, 690, 308, 108, t, 38, INK, 800, step=s_, delay=.25, lh=1.35, ls=-.04), S(x + 20, 812, 293, 2, 'rgba(255,255,255,.25)', step=s_, delay=.3, rd=0), T(x + 20, 826, 306, 48, c, 29, SUB, 600, step=s_, delay=.3, lh=1.4, ls=-.045)]
    return o
# 13쪽(2027-01-01 사용자 요청): 선착대장 16쪽처럼 왼쪽 지표 · 오른쪽 현장. 드론이 지표마다 들어갔다 물러난다 — macro13.py (칸 그림 다섯 장의 장면을 한 현장으로 풀었다. star5() 는 되돌릴 때를 위해 남김)
MQ = [('①-3', '최초 상황평가 및 보고', '본 것을 틀에 맞춰 보고하는가', '본 것을 보고한다', '#5CC8EA', (1310, 322), (1366, 642)), ('②-1', '전술 우선순위 관리 및 대응', '무엇을 먼저 할지 아는가', '무엇을 먼저 할지 안다', '#FFA552', (1310, 318), (1262, 296)), ('②-3', '소방력 배치 및 급수체계 운영', '차와 물이 제자리에 있는가', '물이 끊기지 않는다', '#C3A6FF', (1500, 66), (1660, 312)), ('②-5', '대응조직 구축 및 진행상황 관리', '나눠 맡기고 확인하는가', '나눠 맡기고 확인한다', '#FF9DB5', (1322, 206), (1375, 742)), ('④-2', '인명구조 적절성 및 대원 안전관리', '사람을 구하고 대원을 지키는가', '대원을 지킬 팀이 있다', '#7FE0A8', (1310, 208), (890, 450))]
LD = [2.3, 1.6, 2.4, 2.4, 2.4, 2.4, 1.6]; ALTM = ['위에서 내려다본 불난 공장. 지휘대장, 구조 중인 대원, 소방차와 소화전, 지휘소 천막, 대기 중인 신속동료구조팀이 한눈에 보인다', '지휘대장이 불난 공장을 가리키며 무전으로 보고한다', '구조대가 작업자 두 명을 부축해 나오고 진압대가 물을 쏜다', '소화전에서 물탱크차, 펌프차, 진압대로 수관이 이어진다', '천막 아래 상황판 앞에 단위지휘관 세 명이 모여 있다', '신속동료구조팀 네 명이 장비를 펼쳐 놓고 대기한다', '다섯 장면이 모두 보이는 현장 전체']
def macro():
    nm_ = lambda x, y, d, k, fs, c, **q: [S(x, y, d, d, c, shape='ellipse', radius=d // 2, anim='pop', rd=0, **q), T(x - 10, y, d + 20, d, str(k), fs, '#0B1121', 900, 'center', lh=d / fs, rd=0, **q)]
    o = [I(0, 0, 1920, 1080, 'command-v-macro6-e-d.webp', anim='none', alt=ALTM[0], rd=0)] + [I(0, 0, 1920, 1080, 'command-v-macro%d-d.webp' % k, vsrc='media/command-v-macro%d-d.mp4' % k, loop=False, loopAt=LD[k], anim='fade' if k else 'none', dur=.3, alt=ALTM[k], **(dict(step=k) if k else {}), **(dict(exit=k + 1, exitAnim='under', exitHold=.6) if k < 6 else {})) for k in range(7)]
    o += [I(0, 0, 900, 1080, 'firstin-shade-left.png', fit='fill'), I(0, 0, 760, 1080, 'firstin-shade-left.png', fit='fill')]
    for i, (no, nm, q, tg, c, (bx, by), (ox, oy)) in enumerate(MQ):
        k = i + 1; y = 212 + i * 136; on = dict(step=k, rk=100 + i * 10)
        o += [S(96, y, 604, 126, 'rgba(10,15,31,.90)', radius=12, stroke='rgba(255,255,255,.16)', sw=1.5, step=k, anim='left', rd=0), S(96, y, 604, 126, 'rgba(0,0,0,0)', radius=12, stroke=c, sw=3, step=k, exit=k + 1, anim='fade', delay=.15, rd=0), S(106, y + 14, 5, 98, c, radius=3, step=k, delay=.1, rd=0),
              T(130, y + 9, 400, 36, '<b style="color:%s">★</b> %s' % (OR, no), 26, SUB, 700, delay=.1, lh=36 / 26, **on), T(560, y + 7, 122, 42, '<b style="font-size:38px">10</b>점', 26, ORL, 800, 'right', delay=.1, lh=42 / 38, **on),
              T(130, y + 43, 556, 42, nm, 33, INK, 800, delay=.15, lh=42 / 33, ls=-.055, **on), *nm_(130, y + 85, 32, k, 24, c, step=k, delay=.25), T(174, y + 83, 512, 36, q, 28, c, 700, delay=.25, lh=36 / 28, ls=-.04, **on)]
        w = nl_w(tg, 40) + 120; o += [S(round(bx - w / 2), by - 38, w, 76, 'rgba(9,14,29,.92)', radius=12, stroke=c, sw=3, step=k, exit=k + 1, delay=LD[k] - .15, anim='rise', rd=0), *nm_(round(bx - w / 2) + 18, by - 23, 46, k, 33, c, step=k, exit=k + 1, delay=LD[k] - .05), T(round(bx - w / 2) + 80, by - 38, w - 92, 76, tg, 40, INK, 800, step=k, exit=k + 1, delay=LD[k] - .05, lh=76 / 40, ls=-.03, rd=0)]
        w = nl_w(tg, 28) + 58; o += [S(round(ox - w / 2), oy - 27, w, 54, 'rgba(9,14,29,.90)', radius=10, stroke=c, sw=2.5, step=6, delay=1.25 + i * .14, anim='pop', rd=0), *nm_(round(ox - w / 2) + 11, oy - 17, 34, k, 25, c, step=6, delay=1.25 + i * .14), T(round(ox - w / 2) + 55, oy - 27, w - 60, 54, tg, 28, INK, 800, step=6, delay=1.3 + i * .14, lh=54 / 28, ls=-.03, rd=0)]
    return o
slide('star5', macro() + head(P2_, '별표 다섯은 하나도 놓칠 수 없다', w=1000) + [S(96, 896, 604, 112, 'rgba(240,134,58,.20)', radius=12, stroke=OR, sw=2, step=6, anim='rise', rd=0), T(122, 896, 90, 112, '핵심', 32, OR, 800, step=6, lh=112 / 32, rk=160), T(212, 902, 480, 100, '5개 × 10점 = <b style="color:%s">50점</b><br>하나라도 과반수 최저점이면 %s' % (ORL, B('불합격')), 30, INK, 800, step=6, delay=.15, lh=50 / 30, ls=-.05, rk=161)] + src(MAN + ' · 그림: 교육용 가상 장면', w=1000),
  N('2분', 6, '''위에서 내려다본 현장 하나에 다섯 지표가 모두 들어 있다. 클릭할 때마다 드론이 그 자리로 들어갔다가, 다음 클릭에 물러나 새 자리로 간다. 2초쯤 기다렸다가 말한다. 이름만 읽고 넘어가고, 자세한 것은 3부 장면에서 다룬다.
(클릭 1) "하나, 최초 상황평가 및 보고. 지휘대장이 본 것을 틀에 맞춰 보고합니다."
(클릭 2) "둘, 전술 우선순위 관리 및 대응. 작업자 두 명을 먼저 데리고 나오고, 방수로 길을 지킵니다."
(클릭 3) "셋, 소방력 배치 및 급수체계 운영. 소화전에서 물탱크차, 펌프차로 물이 이어집니다."
(클릭 4) "넷, 대응조직 구축 및 진행상황 관리. 단위지휘관에게 나눠 맡기고 되는지 확인합니다."
(클릭 5) "다섯, 인명구조 적절성 및 대원 안전관리. 대원을 구할 팀이 따로 대기합니다."
(클릭 6) 현장 전체로 물러난다. "다섯 개를 더하면 50점입니다. 하나라도 평가관 과반수가 최저점을 주면 불합격입니다."''', '번호 옆 색 글은 지표의 뜻을 강사가 풀어 쓴 말이다.', MAN + ' — 합격기준 · 평가세부지표 / ' + HB), '2분', P2_, pv=1920)
# 14쪽 여섯 단계: 13쪽과 같은 그림체로 새로 그림(2026-12-30 사용자 요청) — star_pics.py
MP = [('go', 0, ['①-1', '①-2', '①-3 ★'], '지휘차가 앞장서고 구조공작차와 구조버스가 뒤따른다'), ('attack', 1, ['①-4', '②-1 ★', '④-3'], '진압대가 수관 두 줄을 들고 공장 안으로 들어간다'), ('escape', 2, ['④-1', '④-2 ★'], '한쪽이 무너지는 공장에서 대원들이 빠져나온다'), ('defense', 3, ['②-2', '②-3 ★', '②-4'], '사다리차와 방수포가 통제선 밖에서 물을 쏜다'), ('radio', 4, ['③-1'], '지휘대장과 단위지휘관이 무전으로 주고받는다'), ('finish', 5, ['②-5 ★', '⑤-1'], '불이 꺼진 공장 안을 열화상카메라로 확인한다')]
MC = [('#34507E', '#8FB3E8'), ('#813A36', '#EBA097'), ('#665A50', '#CDBBA8'), ('#23407A', '#86A6EC'), ('#53467E', '#B9A6F0'), ('#1D6660', '#6FD0C6')]      # 국면마다 제 색(선착대장 15쪽 방식): 이름 칸, 왼쪽 선. 주황은 별표에만
def mapp(st=0):
    o = []
    for i, (im, k, L, alt) in enumerate(MP):
        x = 96 + i * 291; d = i * .28; c1, c2 = MC[i]; nmk = PH[k].replace('초진에서 완진까지', '초진에서<br>완진까지').replace('출동과 지휘권 인수', '출동과<br>지휘권 인수').replace('전환과 긴급탈출', '전환과<br>긴급탈출')
        o += [I(x, 210, 273, 212, 'command-s6-%s-%s.webp' % (im, 'd' if im == 'go' else 'b'), mask='round', radius=12, delay=d, anim='zoom', alt=alt), S(x, 210, 273, 212, 'rgba(0,0,0,0)', radius=12, stroke='rgba(255,255,255,.3)', sw=1.5, delay=d, anim='fade', rd=0),
              S(x, 434, 273, 86, c1, radius=9, delay=d + .1, rd=0), T(x + 14, 434, 48, 86, str(i + 1), 50, c2, 900, delay=d + .15, lh=86 / 50, rd=0), T(x + 60, 434, 206, 86, nmk, 30, INK, 800, delay=d + .15, valign='middle', lh=1.2, ls=-.04)]
        if i: o.append(S(x - 25, 460, 32, 34, '#DCE4F2', shape='chevron', delay=d, anim='left', rd=0))
        for j, t in enumerate(L):
            nm, pt, _ = IT['①②③④⑤'.index(t[0])][int(t[2]) - 1]; h_ = '★' in t; y = 534 + j * 122; e = d + .25 + j * .08
            o += [S(x, y, 273, 112, 'rgba(66,36,26,.94)' if h_ else 'rgba(13,20,39,.94)', radius=9, stroke=OR if h_ else 'rgba(255,255,255,.2)', sw=3 if h_ else 1.5, delay=e, rd=0)] + ([] if h_ else [S(x + 6, y + 14, 5, 84, c2, radius=3, delay=e, rd=0)])
            o += [T(x + 20, y + 8, 160, 36, t.replace('★', '<b style="color:%s">★</b>' % OR), 27, ORL if h_ else c2, 800, delay=e), S(x + 207, y + 9, 56, 36, '#D2591B' if h_ else 'rgba(255,255,255,.13)', '', 26, INK, 18, delay=e, rd=0), T(x + 207, y + 9, 56, 36, str(pt), 26, INK, 800, 'center', lh=36 / 26, delay=e, rd=0), T(x + 20, y + 44, 250, 64, bones.BR.get(nm, nm), 26, INK, 700, delay=e, lh=1.2, ls=-.065)]
    return o
slide('map', back('command-ask-e.webp', .91) + head(P2_, '14개 지표를 현장 순서로 다시 놓는다', '왼쪽에서 오른쪽 = 현장 순서') + mapp() + band('평가표 순서가 아니라 %s로 익힌다' % B('현장에서 일어나는 순서'), 1) + src('단계 나누기는 강사 정리 · 지표는 ' + HB + ' · 그림: 교육용 가상 장면'),
  N('2분', 1, '''"평가표는 항목별로 묶여 있지만 현장은 시간 순서로 흐릅니다. 그래서 여섯 단계로 다시 놓았습니다."
왼쪽부터 훑는다. 주황 테두리가 주요행동지표다. 칸 오른쪽 숫자는 배점이다.
(클릭) 띠를 읽고 3부로 넘어간다.''', '여섯 단계는 이 교안에서 설명하기 쉽게 나눈 것이며 평가표에 있는 구분이 아니다. 전략 전환(①-4)은 2단계와 4단계에서 두 번 다룬다.', HB), '2분', P2_)

# ===== 3부 =====
P3_ = '3부 표준 해설'
def nowv(k, st, at):      # 15쪽: 사용자가 준 60초 영상에 이름표 · 「지휘권」 표찰 · 지시선을 얹은 두 토막(uv_comp.py). 앞 토막은 작업자 장면에서 기다린다(at 초부터 되풀이)
    n = 'command-v-now-%s-%s' % (k, VER.get('now' + k, VER.get('now', 'a'))); return I(0, 0, 1920, 1080, n + '.webp', vsrc='media/' + n + '.mp4', step=st, **({} if st else {'exit': 2}), **({'loopAt': at} if at else {}), anim='none', loop=False)      # 앞 토막의 끝 화면과 뒤 토막의 첫 화면이 같으므로 겹쳐 바꾸지 않는다(겹치면 잔상이 보인다)
def lab(x, y, dx, dy, t, hot=0, **k):      # 가리키는 점 + 선 + 이름표. (x, y) = 가리키는 곳, (dx, dy) = 이름표 가운데까지
    w = 36 + sum(33 if ord(c) > 255 else 17 for c in t); c = OR if hot else '#FFFFFF'; L_ = math.hypot(dx, dy); a = math.degrees(math.atan2(dy, dx)); d = k.pop('delay', .2)
    return [S(round(x + dx / 2 - L_ / 2, 1), round(y + dy / 2 - 1.5, 1), round(L_, 1), 3, c, rot=round(a, 1), anim='fade', delay=d, rd=0, **k), S(x - 8, y - 8, 16, 16, c, shape='ellipse', radius=8, anim='pop', delay=d, rd=0, **k), S(round(x + dx - w / 2, 1), round(y + dy - 28, 1), w, 56, '#C8500F' if hot else 'rgba(9,14,29,.92)', t, 32, radius=8, stroke='rgba(255,255,255,.35)', sw=1.5, anim='rise', delay=d + .1, ls=-.02, rd='t', **k)]
def pair(P, cx, cy, t, sub, delay=0, **k):      # 두 대를 묶는 이름표: 차마다 점 하나, 아래로 내려와 가로 막대 하나에서 만난다
    o = []; yb = cy - 62
    for x, y in P: o += [S(x - 8, y - 8, 16, 16, '#FFFFFF', shape='ellipse', radius=8, anim='pop', delay=delay, rd=0, **k), S(x - 1.5, y, 3, yb - y, '#FFFFFF', anim='fade', delay=delay, rd=0, **k)]
    x0, x1 = P[0][0], P[-1][0]
    return o + [S(x0 - 1.5, yb - 1.5, x1 - x0 + 3, 3, '#FFFFFF', anim='fade', delay=delay + .05, rd=0, **k), S(cx - 1.5, yb, 3, 24, '#FFFFFF', anim='fade', delay=delay + .05, rd=0, **k), S(cx - 150, yb + 22, 300, 92, 'rgba(9,14,29,.92)', '<b>%s</b><br><span style="font-size:.78em;font-weight:600">%s</span>' % (t, sub), 32, radius=8, stroke='rgba(255,255,255,.35)', sw=1.5, anim='rise', delay=delay + .12, ls=-.02, lh=1.22, rd='t', **k)]
def nowp():      # 마지막 구간(2027-01-02 사용자 요청 「선착대장 19쪽처럼, 그 이상으로」): 앞 영상의 끝 화면에서 뒤로 빠지며 공장 안이 드러나고(wide16.py, 3초 뒤 되풀이) 이름표 · 가상 시나리오 판이 나온다. 판의 줄을 누르면 현장의 그 자리만 밝아진다(장치 spot)
    R = [('건물', '공장지대 안 샌드위치패널 공장<br>해 질 녘, 옆 공장과 가까움', [[100, 262, 1130, 330]]), ('불', '창으로 불길, 지붕으로 검은 연기<br>벽은 아직 버티고 있음', [[960, 20, 480, 300], [940, 300, 350, 200]]), ('사람', '안에 작업자 2명 고립<br>불길에 막혀 못 나옴', [[628, 222, 400, 268]]), ('먼저 온 출동대', '선착대장 · 진압1대 펌프차<br>2인 1조 두 개 조가 방수 중', [[285, 448, 350, 270], [560, 512, 580, 220]]), ('나', '지휘대장 = 넘겨받을 현장지휘관<br>지휘차 뒤로 진압2대 · 구조1대', [[82, 580, 260, 222], [315, 745, 300, 280], [675, 680, 235, 280], [990, 600, 240, 272], [1222, 436, 245, 246]])]
    n = 'command-v-wide16-c'; k = dict(step=2); D = 3.1; o = [I(0, 0, 1920, 1080, n + '.webp', vsrc='media/' + n + '.mp4', loop=False, loopAt=3, anim='none', alt='위에서 내려다본 불난 공장. 열린 지붕 안에 작업자 2명이 불길에 막혀 있고, 먼저 온 두 개 조가 물을 쏜다. 길에는 지휘차와 뒤따라온 차량이 서 있다.', **k)]
    o += [S(40, 32, 620, 76, 'rgba(11,17,33,.93)', radius=9, anim='wipe', delay=.5, rd=0, **k), S(54, 53, 5, 34, OR, radius=2, anim='fade', delay=.6, rd=0, **k), T(74, 32, 580, 76, '오늘의 현장 <span style="color:%s">›</span> 샌드위치패널 공장 화재' % ORL, 40, INK, 800, anim='fade', delay=.6, lh=76 / 40, ls=-.045, rk=-5, **k)]
    for i, (x, y, dx, dy, t, h) in enumerate([(852, 385, -50, -126, '작업자 2명 고립', 1), (1040, 438, 172, -92, '불난 곳', 1), (505, 585, -100, -96, '진압1대 펌프차', 0), (826, 612, -166, 78, '선착대장', 0), (292, 706, -82, -84, '지휘대장(나)', 1), (470, 800, -76, 186, '지휘차', 0), (800, 760, 20, 158, '진압2대 펌프차', 0)]): o += lab(x, y, dx, dy, t, h, delay=D + i * .16, **k)
    o += pair([(1098, 700), (1340, 618)], 1232, 838, '구조1대', '구조공작차 + 구조버스', delay=D + 1.28, **k)      # 두 대를 한 대(隊)로 묶는다(2027-01-02 사용자 요청)
    o += [S(1474, 24, 430, 1032, 'rgba(11,17,33,.95)', radius=12, anim='left' if 0 else 'fade', delay=D - .3, rd=0, **k), T(1502, 38, 380, 62, '가상 시나리오', 38, ORL, 800, anim='fade', delay=D, lh=62 / 38, **k)]
    for i, (a, b_, _) in enumerate(R): d = D + .25 + i * .16; y = 106 + i * 148; o += [T(1504, y + 6, 380, 40, a, 28, ORL, 800, delay=d, anim='fade', lh=40 / 28, **k), T(1504, y + 46, 400, 86, b_, 29, INK, 700, delay=d, anim='fade', lh=1.36, ls=-.055, **k)]
    o += [S(1490, 866, 398, 174, '#3A2016', radius=9, delay=D + 1.1, anim='fade', rd=0, **k), T(1508, 876, 370, 158, '<b style="color:%s">보는 법</b><br>파란 헬멧 = 현장지휘관<br>빨간 헬멧 = 구조대원<br>검은 헬멧 = 진압대원' % ORL, 26, INK, 600, delay=D + 1.1, anim='fade', lh=1.44, **k)]
    return o + [dict(id='sp16', type='widget', kind='spot', x=0, y=0, w=1920, h=1080, step=2, anim='none', alt='가상 시나리오 다섯 줄. 누르면 현장의 그 자리만 밝아진다', keep=[1474, 24, 430, 1032], cells=[dict(t=a, b=[1488, 106 + i * 148, 402, 142], s=s_) for i, (a, _, s_) in enumerate(R)])]
def off(L):      # 첫 클릭에서 사라짐
    for e_ in L: e_['exit'] = 1
    return L
slide('scenario', [nowv('d1', 0, 26.25), nowv('d2', 1, 0)] + off([I(0, 0, 1920, 260, 'command-s-now-shade-a.webp', fit='fill', rd=0)] + head(P3_, '오늘의 현장: 샌드위치패널 공장 화재', w=1130)) + nowp() + [S(0, 1030, 330, 50, 'rgba(9,14,29,.72)', '교육용 가상 장면', 24, SUB, anim='none', weight=600, rd=0), S(330, 1030, 560, 50, 'rgba(9,14,29,.72)', '지휘권 이양: 선착대장 → 지휘대장', 26, INK, step=1, exit=2, anim='fade', weight=700)],
  N('1분 30초', 2, '''[소리] 장을 넘기면 사이렌과 현장 소리가 나고, 클릭하면 뒤 장면 소리로 이어진다. 끄려면 M 글쇠, 크기는 + 와 - 글쇠로 바꾼다. 앞 장에서 넘겨 올 때만 난다.
"오늘 끝까지 따라갈 현장입니다. 출동하는 길부터 보겠습니다."
장을 열면 27초 동안 저절로 이어진다. 지휘차가 앞장서고 출동대가 뒤따른다. 앞 공장 창으로 불길이, 지붕으로 검은 연기가 보인다. "차 안에서 이미 연기와 불이 보입니다."
지휘차가 도착하면 먼저 온 두 개 조가 물을 쏘고 있다. 화면은 공장 안으로 들어가 이름표로 짚어 준다. "안에 두 사람이 있습니다. 불길에 막혀 못 나옵니다." 여기서 화면이 기다린다.
묻기: "여러분이 지휘대장이면 내려서 누구에게 먼저 갑니까?"
(클릭 1) 33초 동안 이어진다. 선착대장이 지휘대장을 맞이하고 현장을 가리키며 보고한다. 「지휘권」 표찰이 누구에게 있는지 보게 한다. 표찰이 넘어가면 "지금부터 내가 지휘한다"가 나온다.
"선착대장은 이제 단위지휘관입니다. 현장으로 가서 진압을 맡습니다." 지휘대장은 달려온 대원에게 임무를 준다.
(클릭 2) 화면이 뒤로 빠지며 공장 전체가 보이고, 열린 지붕 안에 작업자 두 사람이 나타난다. 오른쪽 가상 시나리오로 현장을 다시 정리한다. 건물, 불, 사람, 먼저 온 출동대, 나.\n줄을 누르면 현장의 그 자리만 밝아진다. 말하는 순서대로 하나씩 누르고, 같은 줄이나 빈 곳을 누르면 되돌아온다.''', VIR, '사고특성 참고: ' + SOPB + ' SOP 240 p.104'), '1분 30초', P3_, snd=dict(src='media/command-snd-now1-a.m4a', vol=.6, then={'1': dict(src='media/command-snd-now2-a.m4a', vol=.6)}))

# --- 1단계
# 16 · 17쪽: 선착대장 21쪽과 같은 그림체의 출동 장면(2027-01-01 사용자 승인 콘티, town_street · town_arrive · town_cut.py)
CUR[0] = '3부 1단계. ' + PH[0]
def card(x, y, w, t, **k): return S(x, y, w, 68, 'rgba(9,14,29,.94)', t, 33, radius=8, stroke=OR, sw=2, anim='rise', weight=700, ls=-.03, rd='t', **k)
def tv(n, at, x=0, y=0, w=VW, h=1080, **k): return I(x, y, w, h, 'command-v-town-%s.webp' % n, vsrc='media/command-v-town-%s.mp4' % n, loop=False, loopAt=at, **k)
PT = [20, 16, 17, 20, 7, 20]      # 단계 점수(합 100). 4단계의 전략 전환 3점은 2단계 ①-4 에 이미 든 점수라 더하지 않는다
def stcov(k, els, cards, sub, name=None):      # 단계 표지 한 틀(2027-01-02 사용자 승인 「16쪽 넣고 표지도 진행」): 번호 · 단계 이름 · 배점과 지표 수 · 지표 그림 칸 + 아래 100점 띠 위로 지휘차가 지금 단계까지 온다
    CUR[0] = '3부 %d단계. %s' % (k + 1, PH[k]); n = len(cards); P = name or PH[k]; o = list(els) + [I(0, 0, 860, 1080, 'firstin-shade-left.png', fit='fill', anim='none'), I(0, 0, 700, 1080, 'firstin-shade-left.png', fit='fill', anim='none'), S(0, 868, 1920, 212, '#090E1D', anim='none'), S(1590, 818, 330, 50, 'rgba(9,14,29,.72)', '교육용 가상 장면', 24, SUB, anim='none', weight=600, rd=0)]
    o += [S(70, 50, 84, 84, '#C8500F', str(k + 1), 50, '#FFFFFF', shape='ellipse', radius=42, weight=800, anim='pop', rd=0), T(172, 46, 480, 42, '3부　%d단계 / 6' % (k + 1), 28, ORL, 700, rk=-3), T(172, 82, 700, 72, P, 50, INK, 800, lh=72 / 50, ls=-.045, anim='rise', rk=-2), T(70, 146, 800, 48, sub, 29, '#D3DCEC', 650, lh=48 / 29, anim='fade', rk=-1)]
    w2 = n == 4; W_ = 352 if w2 else 520; H_ = 300 if w2 else 420 if n == 1 else 300 if n == 2 else 202; W_ = 640 if n == 1 else W_; g = 14
    for i, (a, t, p, st) in enumerate(cards):
        x = 70 + (i % 2) * (W_ + g) if w2 else 70; y = 212 + (i // 2 if w2 else i) * (H_ + g); h = 86 if '<br>' in t else 62; z = .12 + i * .1; d = .8 + i * 1.5
        o += [I(x, y, W_, H_, a if '.' in a else 'command-s-%s.webp' % a, mask='round', radius=12, anim='fade', delay=z, alt='', rd=0, **(dict(px=CP_[a][0], py=CP_[a][1]) if a in CP_ else {})), S(x, y + H_ - h, W_, h, 'rgba(168,66,14,.95)' if st else 'rgba(12,18,38,.92)', radius=12, anim='fade', delay=z, rd=0), S(x, y, W_, H_, 'rgba(0,0,0,0)', radius=12, stroke='rgba(255,255,255,.28)', sw=1.5, anim='fade', delay=z, rd=0), S(x, y, W_, H_, 'rgba(0,0,0,0)', radius=12, stroke=OR, sw=4, anim='fade', delay=d, dur=.4, rd=0)]
        o += [T(x + 18, y + H_ - h, W_ - 118, h, ('<b style="color:#FFD9B8">★</b> ' if st else '') + t, 27 if w2 else 29, INK, 750, valign='middle', lh=1.3, ls=-.05, delay=z + .05), T(x + W_ - 104, y + H_ - h, 88, h, '<b style="font-size:38px">%s</b>점' % p, 26, INK if st else ORL, 800, 'right', valign='middle', delay=z + .05)]
    u = (1728 - 5 * 6) / 100; x = 96.; X = []
    for i, p in enumerate(PT): X.append((x, p * u)); x += p * u + 6
    for i, (q, p) in enumerate(zip(PH, PT)): x, w = X[i]; on = i == k; o += [S(round(x, 1), 956, round(w, 1), 52, '#D2591B' if on else 'rgba(232,112,58,.34)' if i < k else 'rgba(255,255,255,.10)', str(p), 30, '#FFFFFF', radius=9, weight=800, anim='wipe' if on else 'none', delay=.3 if on else 0, rd=0)]
    for i, q in enumerate(SH_): x, w = X[i]; o += [T(round(x + w / 2 - 190, 1), 1014, 380, 40, q, 25 if i == k else 24, INK if i == k else MUTE, 800 if i == k else 500, 'center', anim='none', rd=0, ls=-.045, lh=40 / 25)]
    c = X[k][0] + X[k][1] / 2; c0 = X[k - 1][0] + X[k - 1][1] / 2 if k else 120.; o += [dict(I(round(c - 62, 1), 883, 124, 73, 'command-s-side-cmd-a.webp', fit='fill', anim='path', dur=1.8, delay=.5, ease='inout', rd=0, alt=''), path='M %.1f 919.5 L %.1f 919.5' % (c0, c), car=1, wheels=[[.1786, .874, .078], [.8087, .874, .078]])]
    return o + [T(96, 888, 620, 40, '100점 가운데 이 단계의 자리', 26, '#D3DCEC', 600, anim='fade', lh=40 / 26, rd=0)] * (k > 2) + [T(1204, 888, 620, 40, '100점 가운데 이 단계의 자리', 26, '#D3DCEC', 600, 'right', anim='fade', lh=40 / 26, rd=0)] * (k <= 2)
SH_ = ['출동 · 지휘권 인수', '공격전략', '전환 · 긴급탈출', '방어전략', '무전 소통', '초진에서 완진까지']
CP_ = {'np2l-a': (50, 9), 'nr2l-a': (50, 8), 'nz1l-b': (50, 6)}
def bgv(n, alt, at=None, **k): return I(0, 0, 1920, 1080, n + '.webp', vsrc='media/' + n + '.mp4', loop=True, anim='none', alt=alt, **(dict(loopAt=at) if at else {}), **k)
def ph1():
    o = [tv('wide-c', .04, 250, 0, 1670, 940, anim='none'), S(0, 0, 252, 1080, BG, anim='none')]
    o = stcov(0, o, [('st-car-a', '출동 중 정보수집 · 전파 · 지원', 5, 0), ('st-hand-a', '지휘권 인수 및 선언', 5, 0), ('st-size-a', '최초 상황평가 및 보고', 10, 1)], '배점 20점 · 행동지표 3개 · <b style="color:%s">★ 주요행동지표</b>' % ORL)
    return o + lab(1040, 214, 236, -62, '불난 공장', 1, delay=1.0) + lab(1103, 587, -190, -74, '지휘차', 1, delay=1.5) + lab(1090, 628, 262, -40, '펌프차', delay=1.8) + lab(1064, 702, -234, -30, '구조공작차', delay=2.1) + lab(1031, 806, 300, -20, '구조버스', delay=2.4)
DV_ = [[96 + i * 291, 210, 273, h] for i, h in enumerate((680, 680, 558, 680, 436, 558))]; DI_ = ['go', 'attack', 'escape', 'defense', 'radio', 'finish']
def dive(k, els, late=1.5):      # 단계 진입(2027-01-02 사용자 요청): 15쪽 지도에서 그 단계 그림 속으로 들어간 뒤 이 장이 열린다. 지도 그림은 15쪽을 그대로 찍은 것이라 15쪽이 바뀌면 다시 찍는다
    for e in els:
        if e and e.get('anim') != 'none' and not e.get('step'): e['delay'] = round((e.get('delay') or 0) + late, 2)
    return els + [dict(type='widget', kind='dive', x=0, y=0, w=1920, h=1080, src='media/command-s-map15-a.webp', img='media/' + crop6(k), r=[96 + k * 291, 210, 273, 212], done=DV_[:k], rest=DV_[k + 1:], anim='none', rd=0)]
def crop6(k): return 'command-s6-%s-%s.webp' % (DI_[k], 'd' if k == 0 else 'b')
slide('ph1', dive(0, ph1()), N('30초', 0, '''[소리] 장을 넘겨 올 때 현장 소리가 난다. 끄려면 M 글쇠를 누른다.
출동대 네 대가 불난 공장으로 달려가는 장면이 계속된다. 지휘차가 맨 앞이다.
"첫 단계입니다. 차 안에서 시작해 지휘권을 넘겨받고, 현장을 다시 봅니다."
왼쪽 지표가 차례로 켜진다. 켜질 때마다 한 줄씩 말한다.
"차 안에서 정보를 모으고 나눕니다."
"선착대장의 보고를 듣고 지휘권을 넘겨받아 선언합니다."
"불, 연기, 진압 상황을 다시 평가해 보고합니다. 배점이 가장 큰 주요행동지표입니다."'''), '30초', P3_, 'fade', snd=dict(src='media/command-snd-ph1-b.m4a', vol=.5))
scene('sc-enroute', 'go', 0, IT[0][0][0], C[0], [], ['정보를 모은다', '바로 나눈다', '선착대장을 돕는다'], N('1분 30초', 4, '''하늘에서 뒤따르던 화면이 지휘차 바로 뒤로 내려온다. 멀리 검은 연기가 보인다.
묻기: "차 안에서 무엇부터 하겠습니까?" 한 사람에게 답을 듣는다.
(클릭 1) 지휘차 안으로 들어간다. "지령서와 정보카드를 펴고, 상황실과 선착대장에게 묻습니다. 앞에 보이는 검은 연기도 정보입니다."
(클릭 2) 지휘차의 무전이 뒤차로 퍼진다. "모은 것은 바로 나눕니다. 작업자 2명 고립, 샌드위치패널. 사람과 위험요인이 먼저입니다."
(클릭 3) 다시 차 안. 연기가 가까워진다. "선착대장은 이미 싸우고 있습니다. 용수, 건물정보, 위험요인을 알려 돕습니다."
(클릭 4) 불난 공장 앞에 도착한다. "내리기 전에 이미 여기까지 알고 있어야 합니다."''', VIR, HB), '1분 30초', p=5, inds=I1, ask='차 안에서 무엇부터 하겠습니까?', askd=3.2, video=tv('desc-c', 3.5, sfx='siren', sfxVol=.4, sfxDur=6, anim='none'), live=1)
def enroute():      # 클릭마다 장면이 바뀐다: 차 안 → 무전 → 차 안(가까워진 연기) → 도착
    E = SL[-1]['els']; n = 0
    for e in E:      # 「이 장면에서 볼 것」은 클릭마다 한 줄씩
        if e.get('step') == 1 and e['y'] >= 800 and e['x'] > VW:
            n += 1; e['step'] = 1 + (n - 1) // 3; e['delay'] = .5
    for e in E:      # 질문은 지휘차를 가리지 않게 오른쪽 아래
        if e.get('html') == '차 안에서 무엇부터 하겠습니까?': e.update(x=838, y=946, w=596, h=92, fs=39) if 'fs' in e else e.update(x=838, y=946, w=596, h=92, size=39)
    a, b, c, d = (dict(step=k, exit=k + 1, rdx=k + 1) for k in (1, 2, 3, 4)); d.pop('exit'); d.pop('rdx')
    v = [tv('pov1-c', 2.5, dur=.35, anim='fade', sfx='siren', sfxVol=.3, sfxDur=5, **a)]
    v += lab(690, 304, 290, -84, '검은 연기', 1, delay=2.0, **a) + [card(430, 528, 160, '상황실', delay=1.4, **a), card(606, 528, 190, '선착대장', delay=1.8, **a), card(812, 528, 160, '지령서', delay=2.2, **a), card(988, 528, 190, '정보카드', delay=2.6, **a)]
    v += [tv('radio-c', .04, dur=.4, anim='fade', **b)] + lab(560, 690, 330, 190, '지휘대장 무전', 1, delay=.5, **b) + [card(1010, 560, 380, '작업자 2명 고립', delay=1.1, **b), card(1010, 644, 380, '샌드위치패널', delay=1.5, **b)]
    v += [tv('pov2-b', 6, dur=.4, anim='fade', **c)] + [card(458, 528, 150, '용수', delay=.8, **c), card(624, 528, 200, '건물정보', delay=1.2, **c), card(840, 528, 200, '위험요인', delay=1.6, **c)] + lab(700, 236, 320, -60, '지붕으로 연기', 1, delay=3.0, **c)
    v += [tv('arrive-c', 5, dur=.5, anim='fade', sfx='siren', sfxVol=.35, sfxDur=4, **d)] + lab(856, 262, 280, 20, '지붕으로 연기', 1, delay=1.2, **d) + lab(826, 545, 230, -80, '창으로 불', 1, delay=1.6, **d) + lab(668, 740, -250, -110, '선착대 펌프차', delay=2.0, **d) + lab(1000, 760, 220, -20, '지휘차', 1, delay=5.0, **d)
    E[0]['exit'] = 1
    for e in [E[0]] + [e for e in v if e.get('vsrc') and e.get('exit')]: e.update(exitAnim='under', exitHold=.6)      # 새 영상이 다 뜬 뒤 밑의 영상을 치운다(번쩍임 · 끊김 막기, 선착대장 under.py 방식)
    k = next(i for i, e in enumerate(E) if e['x'] == VW); E[k:k] = v; tag_ = E.pop(1); E.insert(next(i for i, e in enumerate(E) if e['x'] == VW), tag_)      # 「교육용 가상 장면」은 영상 위에
enroute()
H19 = [(268, 392, 20, -112, '작업자 2명 고립'), (606, 356, -36, -112, '공장 화재')]      # 왼쪽 그림에서 가리키는 자리(x, y)와 이름표까지의 거리
def enr19(notes):      # 19쪽(2027-01-02 사용자 요청): 왼쪽은 불난 공장과 갇힌 작업자가 먼저, 오른쪽은 선착대장 22쪽처럼 클릭마다 사진 카드 → 마지막에 한 장으로 모음
    X, W, Y = 690, 1134, 232; FD = 'firstin-s-fade-0c1326-17.svg'; K = lambda n: 'command-s-e19-%s-a.webp' % n; A_, B_, C_ = '#16756A', '#C8500F', '#234A85'
    PIC = {'상황실': ('firstin-s-dx-ctl-kba.webp', 50, 40), '선착대장': (crop('uvtr'), 50, 25), '지령서': (K('order'), 50, 50), '정보카드': (K('card'), 50, 50), '구조대상자': (crop('uvwork'), 50, 50), '위험요인': (crop('how-risk'), 60, 50), '진압대': (crop('uve5'), 50, 72), '구조대': (crop('uvtc'), 50, 30), '용수': (K('water'), 50, 50), '건물정보': (K('plan'), 50, 50), '위험 요인': (crop('how-risk'), 62, 50)}
    def pic(x, y, w, h, t, c, d, a, bh=62, fs=34): im, px, py = PIC[t]; return [I(x, y, w, h, im, px=px, py=py, mask='round', radius=10, delay=d, anim='zoom', dur=.5, **a), S(x, y + h - bh, w, bh, c, t.replace('위험 요인', '위험요인'), fs, radius=10, delay=d + .1, weight=800, ls=-.03, **a), S(x, y, w, h, 'rgba(0,0,0,0)', radius=10, stroke=c, sw=2.5, delay=d, rd=0, **a)]
    def panel(k, title, right=''):
        a = dict(step=k, exit=k + 1, rdx=k + 1); return a, [S(X, Y, W, 768, 'rgba(14,21,42,.92)', radius=12, stroke='rgba(255,255,255,.16)', sw=1.5, anim='fade', rd=0, **a), S(X + 20, Y + 28, 6, 32, OR, radius=3, rd=0, **a), T(X + 40, Y + 14, 640, 60, title, 40, INK, 800, lh=1.45, ls=-.03, **a)] + ([T(X + W - 560, Y + 20, 536, 50, right, 28, ORL, 700, 'right', lh=1.7, ls=-.03, **a)] if right else [])
    tag = lambda y, h, t, c, a: [S(X + 20, y, 104, h, c, t, 30, radius=10, weight=800, anim='fade', ls=-.03, **a)]
    E = [S(0, 0, 1920, 1080, BG, anim='none'), I(0, 0, 700, 1080, 'command-v-hero19-a.webp', vsrc='media/command-v-hero19-a.mp4', loop=True, anim='none', alt='불난 공장 안에 작업자 2명이 갇혀 있고 지휘차가 도착하고 있다'), I(640, 0, 64, 1080, 'firstin-shade-right.png', fit='fill'), I(0, 760, 704, 320, 'firstin-shade-bottom.png', fit='fill'), I(0, 0, 704, 250, 'firstin-shade-top.png', fit='fill')]
    E += head('%s　·　지표 %s' % (C[0], '①-1'), IT[0][0][0], pts(5, 0), 1200)
    for n, (x, y, dx, dy, s_) in enumerate(H19): E += lab(x, y, dx, dy, s_, 1, delay=.5 + n * .25)
    lines = [(s_, 1) for s_ in I1]; hh = [n * 38 + 14 for _, n in lines]; y = 1044 - sum(hh); E += [S(56, y - 50, 540, 40, 'rgba(0,0,0,0)', '평가표 세부지표', 28, ORL, align='left', rk=-1)]
    for (s_, n), h in zip(lines, hh): E += [S(58, y + 15, 9, 9, OR, shape='ellipse', radius=5, rk=-1), T(82, y, 520, h, s_, 28, INK, 600, lh=1.34, ls=-.035, rk=-1)]; y += h
    a, e = panel(1, '어디서 모으나', '네 곳에 묻고 확인한다'); E += e; w = (W - 40 - 42) / 4
    for n, s_ in enumerate(('상황실', '선착대장', '지령서', '정보카드')): E += pic(round(X + 20 + n * (w + 14), 1), Y + 92, round(w, 1), 656, s_, A_, .1 + n * .16, a)
    a, e = panel(2, '무엇을 전하나', '함께 출동하는 대 전체에 무전으로'); E += e + tag(Y + 92, 346, '중요<br>정보', B_, a) + tag(Y + 454, 294, '함께<br>출동', C_, a); w = (W - 40 - 118 - 14) / 2
    for n, s_ in enumerate(('구조대상자', '위험요인')): E += pic(round(X + 138 + n * (w + 14), 1), Y + 92, round(w, 1), 346, s_, B_, .1 + n * .16, a)
    for n, s_ in enumerate(('진압대', '구조대')): E += pic(round(X + 138 + n * (w + 14), 1), Y + 454, round(w, 1), 294, s_, C_, .5 + n * .16, a)
    a, e = panel(3, '무엇을 돕나', '선착대장은 이미 싸우고 있다'); E += e; w = (W - 40 - 28) / 3
    for n, s_ in enumerate(('용수', '건물정보', '위험 요인')): E += pic(round(X + 20 + n * (w + 14), 1), Y + 92, round(w, 1), 656, s_, B_ if n == 0 else C_, .1 + n * .18, a)
    for r, (s_, L, c) in enumerate((('어디서 모으나', ('상황실', '선착대장', '지령서', '정보카드'), A_), ('무엇을 전하나', ('구조대상자', '위험요인'), B_), ('무엇을 돕나', ('용수', '건물정보', '위험 요인'), C_))):
        y = Y + r * 224; a = dict(step=4); d = r * .15; n_ = len(L); w = (W - 40 - 14 * (n_ - 1)) / n_; E += [S(X, y, W, 210, 'rgba(14,21,42,.92)', radius=12, stroke='rgba(255,255,255,.16)', sw=1.5, delay=d, anim='fade', rd=0, **a), S(X + 20, y + 18, 6, 32, OR, radius=3, delay=d, rd=0, **a), T(X + 40, y + 6, 700, 56, s_, 36, INK, 800, delay=d, lh=1.5, ls=-.03, **a)]
        for n, q in enumerate(L):
            x = round(X + 20 + n * (w + 14), 1); im, px, py = PIC[q]; iw = 108 if n_ == 4 else 200 if n_ == 2 else 140
            E += [S(x, y + 70, round(w, 1), 122, 'rgba(255,255,255,.07)', radius=10, stroke=c, sw=2, delay=d + .1, rd=0, **a), I(x + 5, y + 75, iw, 112, im, px=px, py=py, mask='round', radius=8, delay=d + .1, anim='fade', **a), T(x + iw + 12, y + 70, round(w - iw - 16, 1), 122, q.replace('위험 요인', '위험요인'), 32, INK, 800, 'center', delay=d + .15, lh=122 / 32, ls=-.05, **a)]
    slide('ex-enroute', E + band('도착 전부터 %s은 시작된다' % B('지휘대장의 일'), 4, X, W) + src(HB + ' · SOP 103 (자원 요청)　·　그림: 교육용 가상 장면', X, W), notes, '2분', C[0])
enr19(N('2분', 4, '''(클릭 1) "정보는 네 곳에서 옵니다. 상황실, 선착대장, 지령서, 정보카드입니다."
(클릭 2) "모은 것은 바로 나눕니다. 갇힌 사람과 위험요인이 먼저입니다."
(클릭 3) "선착대장은 이미 바쁩니다. 묻기만 하지 말고 용수, 건물정보, 위험요인을 알려 줍니다."
"출동대 규모가 모자라 보이면 출동 접수 즉시 상황실에 추가자원을 요청합니다."
(클릭 4) 띠를 함께 읽는다.''', '', HB + ' / ' + SOPB + ' SOP 103 p.12 (추가자원 요청) · SOP 240 p.104 (출동 단계 정보 전파)'))
def steps4():      # 19쪽 아래 네 칸: 평가표 순서 그대로. 영상(uv_take.py)에서 그 장면이 나올 때 하나씩 켜진다
    o = [S(0, 819, VW, 211, '#0D1428', anim='none', rd=0)]
    for i, (a_, b_, d) in enumerate([('도착보고', '지휘대장 도착', .4), ('상황평가', '선착대장 보고 듣기', 6.4), ('지휘권<br>이양', '선착대장 → 지휘대장', 11.6), ('지휘권<br>선언', '모두 듣게 무전으로', 13.0)]):
        x = 24 + i * 357; o += [S(x, 838, 337, 172, 'rgba(255,255,255,.07)', radius=10, stroke='rgba(255,255,255,.22)', sw=1.5, anim='none', rd=0), S(x, 838, 337, 172, '#5A2C16', radius=10, stroke=OR, sw=3, delay=d, dur=.4, anim='fade', rd=0)]
        o += [T(x + 18, 852, 60, 90, str(i + 1), 58, OR, 900, anim='none', lh=90 / 58, rd=0), T(x + 82, 852, 246, 90, a_, 36, INK, 800, anim='none', valign='middle', lh=1.2, ls=-.04), T(x + 18, 950, 312, 46, b_, 28, SUB, 600, anim='none', ls=-.045)]
        if i: o.append(S(x - 21, 908, 22, 32, OR, shape='chevron', anim='none', rd=0))
    return o
scene('sc-take', 'hand', 0, IT[0][1][0], C[0], [], ['얼굴을 보고 듣는다', '모두 듣게 선언한다'], N('2분', 1, '''약 15초 영상이다. 장면이 바뀔 때마다 아래 네 칸이 차례로 켜진다. 평가표에 적힌 순서 그대로다.
1 도착보고: 지휘대장이 도착해 선착대장에게 간다.
2 상황평가: 선착대장이 현장을 가리키며 보고한다. "선착대장 보고를 바탕으로 상황을 평가합니다."
3 지휘권 이양: 「지휘권」 표찰이 선착대장에게서 지휘대장에게 넘어간다.
4 지휘권 선언: "지금부터 내가 지휘한다."
(클릭 1) "가장 좋은 것은 얼굴을 보고 듣는 것입니다. 넘겨받은 뒤에는 모두가 듣게 무전으로 선언합니다. 긴급하면 도착 즉시 선언합니다."''', VIR, HB + ' / ' + SOPB + ' SOP 102 p.10 (선착대장 보고를 토대로 이양)'), '2분', p=5, inds=I2, video=I(0, 0, VW, 819, 'command-v-take-c.webp', vsrc='media/command-v-take-c.mp4', loop=False, loopAt=12.63), live=1, extra=steps4())
ex('ex-take', '①-2', IT[0][1][0], 5, 0, 'meet', I2, [('지휘권을 넘겨받는 순서', flow(['도착보고', '상황평가', '지휘권<br>이양', '지휘권<br>선언'], 1, (3,), 34)), ('선언한 다음 : 상황평가를 다시 한다', flow([('uvmeet', '선착대장 보고 듣기'), ('uvsky', '상황평가 재실시'), ('uvorder', '전략 · 계획에 반영')], 1)), ('선착대장이 선언하지 않았다면', flow(['즉시 지휘권 선언', '대원 안전 점검<br>대원 위치 파악', '진행상황<br>보고 요청'], 1, (0,)))], '넘겨받기는 %s으로 끝난다' % B('모두가 들은 선언'), HB + ' · SOP 101 · 102',
  N('2분', 4, '''(클릭 1) "네 박자입니다. 도착보고, 상황평가, 지휘권 이양, 지휘권 선언."
(클릭 2) "이양받았다고 끝이 아닙니다. 상황평가를 다시 하고 전략과 계획에 반영합니다."
(클릭 3) "선착대장이 선언하지 않은 현장이라면 바로 선언합니다. 그리고 대원 안전, 위험지역 대원의 위치, 진행상황부터 확인합니다."
(클릭 4) 세 가지가 한 장으로 모인다. 띠를 함께 읽는다.''', '세 번째 줄은 SOP 101의 다섯 가지(안전관리 점검 · 자원 배치 · 대원 위치 파악 · 전술상황 기록 · 진행상황 보고 요청) 가운데 셋을 추린 것이다.', HB + ' / ' + SOPB + ' SOP 101 p.7 (후착 지휘대장의 지휘권 확립) · SOP 102 p.10 (후착 현장지휘관 상황평가)'), '2분', C[0])
SL[-1]['els'][1].update(src='media/command-s-uvtake-a.webp', px=50)      # 20쪽 왼쪽: 무전으로 선언하는 지휘대장(uv_take.py)
def stage(panels, last):
    """선착대장 해설집 방식(2026-12-31 사용자 요청): 클릭마다 큰 그림 판이 하나씩 나오고, 마지막 클릭에 세 줄이 한 장으로 모인다. 방금 만든 장(SL[-1])을 고친다."""
    E = SL[-1]['els']; add = []
    for e in E:
        if e.get('step') and e['step'] < last: e['step'] = last; e['delay'] = .15 + min(e.get('delay') or 0, .6)
    for k, (title, L, *n0) in enumerate(panels, 1):
        n0 = n0[0] if n0 else 1; on = dict(step=k, exit=k + 1, rdx=k + 1); four = len(L) == 4; w, h = (570, 308) if four else (372, 640)
        add += [S(660, 244, 6, 40, OR, anim='wipe', rd=0, **on), T(682, 238, 1100, 52, title, 38, INK, 800, anim='rise', lh=52 / 38, rk=300, **on)]
        for i, (im, a, b_, hot) in enumerate(L):
            x, y = (660 + i % 2 * 594, 320 + i // 2 * 332) if four else (660 + i * 396, 320); d = .15 + i * .3; bh = 104 if b_ else 64
            add += [I(x, y, w, h, im, mask='round', radius=12, delay=d, anim='zoom', dur=.5, **on), S(x, y + h - bh, w, bh, 'rgba(170,66,14,.92)' if hot else 'rgba(9,14,29,.88)', radius=12, delay=d + .12, anim='fade', rd=0, **on), S(x, y, w, h, 'rgba(0,0,0,0)', radius=12, stroke=OR if hot else 'rgba(255,255,255,.24)', sw=3 if hot else 1.5, delay=d, anim='fade', rd=0, **on)]
            add += [T(x + 12, y + h - bh + 6, w - 24, 52, a, 34, INK, 800, delay=d + .15, anim='fade', align='center', lh=52 / 34, ls=-.03, rk=301 + i, **on)] + ([T(x + 12, y + h - 50, w - 24, 42, b_, 28, INK, 600, delay=d + .15, anim='fade', align='center', lh=1.4, ls=-.04, rk=301.5 + i, **on)] if b_ else [])
            add += [S(x + 14, y + 14, 52, 52, '#0B1121', str(i + n0), 30, INK, 26, shape='ellipse', delay=d + .1, anim='pop', ls=0, rd=0, **on)]
    E += add
_u = lambda n: 'command-s-uv%s-a.webp' % n
stage([('지휘권을 넘겨받는 순서', [(_u('q1'), '도착보고', '', 0), (_u('q2'), '상황평가', '', 0), (_u('q3'), '지휘권 이양', '', 0), (_u('q4'), '지휘권 선언', '', 1)]),
       ('선언한 다음 : 상황평가를 다시 한다', [(_u('tm'), '보고 듣기', '선착대장에게서', 0), (_u('ts'), '상황평가 재실시', '현장 전체를 다시', 0), (_u('to'), '전략 · 계획에 반영', '임무 지시로 이어진다', 1)]),
       ('선착대장이 선언하지 않았다면', [(_u('td'), '즉시 지휘권 선언', '', 1), (_u('tc'), '대원 안전 점검', '대원 위치 파악', 0), (_u('tr'), '진행상황 보고 요청', '', 0)])], 4)
def plan(x, y, w, h, st):      # 방면도: 위에서 본 현장(orb 카메라 TOPV) 위에 방면 글자
    P_ = lambda px_, py_, w_, t_, c='#FFFFFF', bg='rgba(9,14,29,.88)': S(x + px_ - w_ / 2, y + py_ - 25, w_, 50, bg, t_, 30, c, 8, anim='none', ls=-.03)
    o = [I(x, y, w, h, crop('plan'), mask='round', radius=12), S(x, y, w, h, 'rgba(0,0,0,0)', radius=12, stroke='rgba(255,255,255,.3)', sw=1.5, anim='none', rd=0), P_(481, 262, 180, '불난 공장'), P_(394, 414, 150, '주출입구', '#0B1121', '#FFB98A'), P_(800, 588, 130, '주도로')]
    for i, (k, px_, py_) in enumerate([('A', 560, 496), ('B', 187, 262), ('C', 481, 72), ('D', 800, 262)]): o += [S(x + px_ - 48, y + py_ - 48, 96, 96, OR if k == 'A' else '#C8500F', k, 54, INK, 48, shape='ellipse', step=st, delay=.25 + i * .35, anim='pop', ls=0, rd=0, stroke='#FFFFFF', sw=3)]
    return o + [S(x + 20, y + 20, 300, 52, 'rgba(9,14,29,.88)', 'A에서 시계 방향으로', 30, INK, 8, step=st, delay=1.5, ls=-.03)]
def top21(dx, st, **k):      # 21쪽 방면도: 드론 영상과 같은 장면(orb21.py)을 위에서 본 그림. dx = 그림을 왼쪽으로 민 만큼, st = 방면 글자가 나오는 클릭
    P_ = lambda px_, py_, w_, t_, c='#FFFFFF', bg='rgba(9,14,29,.88)', **q: S(px_ - dx - w_ / 2, py_ - 29, w_, 58, bg, t_, 34, c, 8, ls=-.03, **dict(dict(k, anim='none', rd='t'), **q))
    o = [P_(951, 396, 210, '불난 공장'), P_(812, 716, 172, '주출입구', '#0B1121', '#FFB98A'), P_(1420, 990, 150, '주도로')]
    for i, (n, px_, py_, c) in enumerate([('A', 1010, 752, '#FF6A1A'), ('B', 384, 412, '#3FA0E0'), ('C', 900, 88, '#B284F0'), ('D', 1510, 479, '#26B2A0')]): o += [S(px_ - dx - 62, py_ - 62, 124, 124, c, n, 72, '#FFFFFF', 62, shape='ellipse', ls=0, rd=0, stroke='#FFFFFF', sw=4, **dict(k, **(dict(step=st, delay=.15 + i * .4, anim='pop') if st else dict(anim='none'))))]
    return o
O21 = dict(orbit=[0.0, 1.9, 2.5, 2.97, 3.43, 4.03, 5.27, 6.5, 7.1, 7.57, 8.03, 8.63, 9.87, 11.1, 11.7, 12.17, 12.63, 13.23, 14.47, 15.7, 16.3, 16.77, 17.23, 17.83, 19.93], orbitPack='media/command-orbit21-c.bin', orbitFine='media/command-orbit21-fine-c.bin', orbitSmoke='media/command-s-orbend21-a.webp', orbitFx='ts/orbit-fx21.js')
_c21 = [('방면지정(예시: A·B·C·D)', '주도로에 접하거나 주출입구가 있는 면이 A<br>모두가 같은 이름으로 같은 곳을 말한다'), ('화재현장 주요요소 활용 상세 상황평가', '건물 · 배치 · 구조대상자<br>화재 · 자원 · 대응활동'), ('지휘형태(고정, 이동, 전진)', '규모가 크거나 빨리 번질 수 있으면<br>처음부터 <b style="color:#FFB98A">고정지휘</b>')]
slide('sc-size', [I(0, 0, 1920, 1080, 'command-v-top21-p-b.webp', vsrc='media/command-v-top21-b.mp4', loop=True, exit=2, anim='fade', rdx=2), S(60, 44, 640, 146, 'rgba(9,14,29,.90)', radius=12, anim='none', exit=2, rd=0), S(60, 44, 7, 146, OR, radius=3, anim='none', exit=2, rd=0), T(92, 58, 590, 44, '%s　·　지표 ①-3' % C[0], 30, ORL, 700, exit=2, anim='none', rk=-9), T(92, 102, 590, 76, IT[0][2][0], 52, INK, 800, exit=2, anim='none', lh=76 / 52, rk=-8), S(60, 206, 400, 62, 'rgba(9,14,29,.90)', pts(10, 1), 30, ORL, 10, exit=2, anim='none', rk=-7)] + top21(0, 1, exit=2)
  + [S(60, 976, 430, 62, 'rgba(9,14,29,.90)', 'A에서 시계 방향으로 B · C · D', 32, INK, 8, step=1, exit=2, delay=1.8, ls=-.03, anim='rise')]
  + [I(0, 0, 1920, 1080, 'command-v-orb21-p-c.webp', vsrc='media/command-v-orb21-c.mp4', loop=False, step=2, exit=3, anim='zoom', rdx=3, **O21), S(60, 56, 470, 78, 'rgba(9,14,29,.90)', radius=10, step=2, exit=3, delay=.5, anim='wipe', rd=0), S(66, 78, 4, 34, OR, step=2, exit=3, delay=.5, rd=0), T(88, 66, 440, 58, '방면 지정 › 드론으로 한 바퀴', 34, INK, 800, step=2, exit=3, delay=.6, lh=58 / 34, ls=-.03, rdx=3)]
  + [I(0, 0, 1320, 1080, 'command-v-top21-p-b.webp', vsrc='media/command-v-top21-b.mp4', loop=True, step=3, anim='fade')] + top21(300, 0, step=3) + [S(796, 32, 212, 62, 'rgba(0,0,0,0)', radius=10, stroke='#FF5A3C', sw=5, step=3, delay=.7, anim='pop', rd=0), S(1022, 33, 284, 60, '#D63A1E', '위험요소 드럼통', 34, '#FFFFFF', 8, step=3, delay=.9, anim='rise', ls=-.03, rd='t'),
     S(0, 1030, 1320, 50, 'rgba(9,14,29,.86)', step=3, anim='none', rd=0), T(24, 1036, 1290, 38, '출처: ' + HB + ' · SOP 101 (지휘형태) · 105 (방면) · 용어 정리(주요요소)　·　그림: 교육용 가상 장면, 축척 아님', 24, SUB, 500, step=3, anim='none', ls=-.05, rk=99),
     S(1320, 0, 600, 1080, '#0D1428', step=3, anim='none', rd=0), S(1320, 0, 5, 1080, OR, step=3, anim='none', rd=0), T(1352, 34, 540, 40, '%s　·　지표 ①-3' % C[0], 28, ORL, 700, step=3, anim='none', rk=-9, rdx=9), T(1352, 76, 540, 64, IT[0][2][0], 46, INK, 800, step=3, anim='none', lh=64 / 46, rk=-8), T(1352, 144, 540, 60, pts(10, 1), 30, ORL, 700, step=3, anim='none', rk=-7), S(1352, 210, 536, 2, 'rgba(255,255,255,.22)', step=3, anim='none', rd=0), T(1352, 222, 536, 40, '평가표 세부지표', 28, '#7ADCE6', 800, step=3, anim='none', rk=-6)]
  + sum([[S(1352, 272 + i * 212, 536, 198, PAN, radius=12, stroke='rgba(255,255,255,.2)', sw=1.5, step=i + 3, anim='rise', rd=0), S(1352, 272 + i * 212, 6, 198, OR, radius=3, step=i + 3, delay=.1, anim='wipe', rd=0), T(1376, 288 + i * 212, 504, 48, a, 30, ORL, 800, step=i + 3, delay=.1, ls=-.055, rk=i), T(1376, 346 + i * 212, 504, 110, b_, 30, INK, 600, step=i + 3, delay=.2, lh=1.5, ls=-.05, rk=i + .5)] for i, (a, b_) in enumerate(_c21)], [])
  + [S(1352, 922, 536, 124, 'rgba(240,134,58,.16)', radius=10, stroke='rgba(240,134,58,.55)', sw=1.5, step=5, delay=.4, anim='wipe', rd=0), T(1376, 934, 500, 104, B('핵심') + '　뒤쪽 C방면까지 봐야<br>%s가 보인다' % B('숨은 위험요소'), 34, INK, 700, step=5, delay=.5, lh=1.5, ls=-.03, rk=9)]
  + [S(24, 1010, 300, 46, 'rgba(9,14,29,.72)', '교육용 가상 장면', 24, SUB, step=2, exit=3, anim='none', weight=600, rd=0)],
  N('3분', 5, '''(처음) 위에서 본 공장이 전체 화면으로 나온다. "우리가 지금 도착한 공장을 바로 위에서 본 것입니다. 주도로가 아래쪽이고, 주출입구가 이쪽으로 나 있습니다."
(클릭 1) A, B, C, D가 차례로 뜬다. "주도로에 접하거나 주출입구가 있는 면이 A입니다. 거기서 시계 방향으로 B, C, D입니다."
(클릭 2) 드론 영상이 A에서 시작해 시계 방향으로 B, C, D를 돈다(약 20초). 방면마다 느려질 때 이름을 함께 소리 내어 부른다. 화면을 좌우로 끌면 돌려 볼 수 있다.
"A방면입니다. 주도로에 접하고 주출입구가 있는 면입니다. 불과 진압대가 여기서 보입니다." "B방면은 옆 공장 쪽입니다. 사이에 쌓인 물건을 봅니다."
"C방면입니다. 앞에서는 안 보이던 드럼통이 쌓여 있습니다. 가연물, 위험요소입니다. 바로 무전으로 알려야 합니다." "D방면은 빈터이고, 연기가 이쪽으로 흐릅니다."
(클릭 3) 다시 위에서 본 화면이다. 드럼통 자리가 켜진다. "모두가 같은 이름으로 같은 곳을 말하려고 방면을 정합니다."
(클릭 4) "주요요소는 여섯 가지입니다. 다음 장에서 하나씩 봅니다."
(클릭 5) "지휘형태는 고정, 이동, 전진 세 가지입니다. 크고 빨리 번질 수 있는 공장 화재면 처음부터 고정지휘를 합니다. 이동지휘는 현장을 돌아다니며, 전진지휘는 위험지역에 들어가 대원과 함께하는 형태입니다." 띠를 읽는다.''', '평가표 세부지표: 화재현장 주요요소 활용 상세 상황평가 / 방면지정(예시: A·B·C·D) / 지휘형태(고정, 이동, 전진). 드론 영상은 방면을 이해시키려는 설명 화면이다. 지휘대장이 도착하자마자 드론을 띄워야 한다는 뜻이 아니다. 드럼통은 놓치기 쉬운 위험요소의 예이며 평가표에 적힌 것은 아니다. 내용물은 확인 전이므로 단정하지 않는다.', HB + ' / ' + SOPB + ' SOP 101 p.8 · SOP 105 p.15~16 · 화재현장 주요요소 p.273'), '3분', C[0])
SIX = [('건물', '규모 · 구조 · 진입로', '규모 · 구조 · 샌드위치패널'), ('배치', '옆 건물과의 거리', '옆 건물 거리 · 번질 방향'), ('구조대상자', '몇 명, 어디에', '몇 명 · 어디 · 대피 가능'), ('화재', '위치 · 규모 · 단계', '위치 · 규모 · 위험한 경로'), ('자원', '와 있는 것 · 오는 것', '와 있는 것 · 소방용수'), ('대응활동', '효과가 있는가', '효과 · 더 필요한 것')]
_six = lambda r: flow([('uvf%d' % (i + 1), '<b>%d %s</b><br>%s' % (i + 1, SIX[i][0], SIX[i][2])) for i in r], 0, (), 28)
ex('ex-size', '①-3', '여섯 가지를 훑으면 빠뜨리지 않는다', 10, 1, 'meet', [I3[0]], [('현장을 본다', _six(range(3))), ('불과 대응을 본다', _six(range(3, 6)))], '본 것은 %s해야 상황평가가 끝난다' % B('상황실과 모든 출동대에 보고'), 'SOP 화재현장 주요요소 p.273 · 칸 안의 예는 강사 정리',
  N('2분', 3, '''앞 장의 여섯 가지를 오늘 현장에 맞춰 본다.
(클릭 1) 건물, 배치, 구조대상자. "샌드위치패널 공장입니다. 옆 공장과 가깝습니다. 안에 작업자 2명이 있습니다."
(클릭 2) 화재, 자원, 대응활동. "지금 하는 활동이 효과가 있는지도 상황평가입니다."
(클릭 3) 여섯 가지가 한 장으로 모인다. "속으로만 본 것은 평가관도, 출동대도 알 수 없습니다. 보고로 말해야 합니다."''', '칸 안의 짧은 예는 SOP 항목을 오늘 현장에 맞게 추린 강사 정리다.', SOPB + ' 화재현장 주요요소 p.273'), '2분', C[0])
SL[-1]['els'][1].update(src='media/command-s-uvlook-a.webp', px=50); SL[-1]['els'][2].update(x=420, w=222)      # 22쪽 왼쪽: 현장을 훑는 지휘대장(uv_take.py)
stage([(('현장을 본다', '불과 대응을 본다')[r // 3], [('command-s-uve%d-a.webp' % (i + 1), SIX[i][0], SIX[i][1], 0) for i in range(r, r + 3)], r + 1) for r in (0, 3)], 3)

# --- 2단계
def ph2():
    o = stcov(1, [bgv('command-v-ph2-b', '진압대가 셔터 앞에서 물을 쏘고 구조대가 낮은 자세로 들어간다. 지휘대장은 밖에서 무전기를 들고 지켜본다.')], [('np2l-a', '상황평가에 따른 전략 결정', 3, 0), ('nr2l-a', '전술 우선순위 관리 및 대응', 10, 1), ('nz1l-b', '소방활동구역 통제 및<br>시민보호 조치', 3, 0)], '배점 16점 · 행동지표 3개')
    for x, y, w, t, c, d in ((790, 706, 230, '진압대 : 엄호 방수', 'rgba(12,18,38,.88)', 1.), (1330, 700, 210, '구조대 : 진입', 'rgba(12,18,38,.88)', 1.4), (1668, 752, 180, '지휘대장', '#B4530A', 1.8)): o += [S(x, y, w, 46, c, t, 26, INK, radius=8, weight=750, anim='fade', delay=d, rd='t')]
    return o + [S(650, 796, 900, 60, 'rgba(12,18,38,.90)', radius=10, stroke=OR, sw=2, anim='fade', delay=4.6, rd=0), T(660, 796, 880, 60, '건물이 버티고, 안에 <b style="color:%s">작업자 2명</b>이 있다 → 들어간다' % ORL, 31, INK, 750, 'center', valign='middle', anim='fade', delay=4.7)]
slide('ph2', ph2(), N('30초', 0, '''"건물이 아직 버티고 있습니다. 안에 두 사람이 있습니다. 들어가는 판단을 합니다."
왼쪽 카드가 위에서부터 차례로 켜진다. "먼저 전략을 정하고, 무엇부터 할지 순서를 세우고, 구역을 통제합니다. 가운데가 10점, 주요행동지표입니다."
장면을 짚으며: "진압대가 물로 막아 주는 동안 구조대가 들어갑니다. 지휘대장은 따라 들어가지 않고 밖에서 전체를 봅니다."'''), '30초', PH[1], 'zoom')
scene('sc-strat', 'atk', 0, IT[0][3][0], C[0], [('창밖으로 나온 불길', 1180 / 1920, 232 / 1080, -90, -150), ('셔터로 진입', 940 / 1920, 600 / 1080, -85, 105), ('지휘대장', 212 / 1920, 312 / 1080, 0, -90, 1), ('통제선', 1190 / 1920, 660 / 1080, 60, 130)], ['벽과 지붕이 버틴다', '구할 사람이 있다', '그래서 공격전략'], N('1분 30초', 2, '''불길은 보이지만 벽과 지붕은 멀쩡하다. 구조대가 셔터로 들어간다. 지휘대장이 서 있는 자리에서 본 모습이다.
묻기: "들어가겠습니까, 밖에서 막겠습니까?" 손을 들게 한 뒤 까닭을 한 사람에게 묻는다.
(클릭 1) 이름표를 본다.
(클릭 2) "세 가지가 갖춰졌습니다. 건물이 버티고, 구할 사람이 있고, 들어갈 길이 있습니다. 그래서 공격전략입니다."''', VIR, HB), '1분 30초', p=3, inds=I4, on=(0,), ask='들어가겠습니까, 밖에서 막겠습니까?', live=1, video=I(0, 0, VW, 1080, 'command-v-strat-c.webp', vsrc='media/command-v-strat-c.mp4', loop=True, anim='none', alt='지휘대장 어깨너머로 본 공장. 창밖으로 불길이 나오지만 벽과 지붕은 곧다. 구조대가 셔터로 들어간다.'), extra=[S(400, 872, 1026, 104, 'rgba(9,14,29,.92)', radius=14, stroke=OR, sw=2.5, step=2, delay=.5, anim='rise', rd=0), T(410, 872, 1006, 104, '버티는 건물 + 구할 사람 + 들어갈 길 → <b style="color:%s">공격전략</b>' % ORL, 40, INK, 800, 'center', valign='middle', step=2, delay=.55, anim='rise', ls=-.03)])
def matrix(x, y, w, h, st, k=1):
    o = []; lw = 210 * k; hh = 50 * k; cw = (w - lw) / 3; rh = (h - hh) / 3; V_ = [['공격', '공격', '공격'], ['공격', '공격', '방어'], ['공격 *', '방어', '방어']]
    o += [T(x + lw + j * cw, y, cw, hh, '성공 가능성 ' + t, 26 * k, SUB, 700, 'center', step=st, lh=hh / 26 / k) for j, t in enumerate(('높음', '중간', '낮음'))]
    for i, t in enumerate(('낮음', '중간', '높음')):
        o += [T(x, y + hh + i * rh, lw, rh, '대원 위험 ' + t, 26 * k, SUB, 700, step=st, lh=rh / 26 / k)]
        for j in range(3): d = V_[i][j]; o += [S(x + lw + j * cw + 4, y + hh + i * rh + 4, cw - 8, rh - 8, '#2F5F9E' if '방어' in d else '#C8500F', d, 34 * k, radius=8, step=st, delay=(i * 3 + j) * .07, anim='pop')]
    for e in o: e['rd'] = 0
    return o
matrix.wt = 1.2
ex('ex-strat', '①-4', IT[0][3][0], 3, 0, 'inteam', I4, [('전략은 셋 가운데 하나를 정해 모두에게 알린다', flow([('na1l', '공격 : 안으로'), ('na2l', '방어 : 밖에서'), ('na3l', '병행 : 둘을 동시에')], 0)), ('위험과 성공 가능성을 견준다 (* 인명구조 가능성이 명확할 때만)', matrix)], '전략을 정하거나 바꾸면 %s' % B('즉시 무전으로 전파한다'), HB + ' · SOP 106 · 위험성 평가 대응지침 p.274',
  N('3분', 3, '''(클릭 1) "공격은 초기나 성장기에 안으로 들어가는 것, 방어는 들어갈 수 없을 때 번지는 것을 막는 것입니다. 병행은 둘을 동시에 씁니다. 여러 건물이 타는 공장지대에서 A건물은 공격, 옆 건물은 방어하는 경우입니다."
(클릭 2) "소방청 지침의 표입니다. 세로는 대원이 다칠 위험, 가로는 작전이 성공할 가능성입니다. 세로에서 위험을 고르고, 가로에서 가능성을 고릅니다. 두 줄이 만나는 칸이 답입니다. 별표가 붙은 칸은 인명구조 가능성이 명확히 확인된 경우에만 공격입니다."
(칸을 누르면 까닭과 예가 나온다. 안 누르고 넘겨도 된다. 예는 이해를 도우려고 든 상황이며 해설서 · SOP 문장이 아니다.)
"위험이 중간이고 성공 가능성도 중간이면 공격하되, 위험이 커지면 바로 방어로 바꿉니다."
(클릭 3) 띠를 함께 읽는다.''', '표의 어느 칸이든 지속적인 위험성 평가가 조건이다. 현장지휘론은 같은 구역에서 공격과 방어를 함께 쓰지 않는다고 설명한다(p.304).', HB + ' / ' + SOPB + ' SOP 106 p.17 · 위험성 평가 대응지침 p.274'), '3분', C[0])
SL[-1]['els'][1].update(src='media/command-s-np2t-b.webp', px=50)
stage([('전략은 셋 가운데 하나를 정해 모두에게 알린다', [('command-s-na1p-b.webp', '공격', '안으로 들어가 끈다', 0), ('command-s-na2p-b.webp', '방어', '밖에서 번짐을 막는다', 0), ('command-s-na3p-b.webp', '병행', '둘을 동시에', 0)])], 3)
_A, _D = '#C8500F', '#2F5F9E'      # 누르면 까닭이 나오는 표(engine.js 의 pickgrid). 답 · 별표는 지침 표 그대로, 까닭 · 예는 강사 정리
SL[-1]['els'] += [dict(e, step=2, exit=3, rdx=3) for e in [S(660, 244, 6, 40, OR, anim='wipe', rd=0), T(682, 238, 1140, 52, '대원 위험과 성공 가능성을 견준다', 38, INK, 800, anim='rise', lh=52 / 38, rk=300)]] + [dict(id='pg25', type='widget', kind='pickgrid', x=660, y=308, w=1164, h=656, step=2, exit=3, rdx=3, anim='rise', dur=.5, alt='대원 위험과 성공 가능성으로 공격 · 방어를 고르는 표', cols=['가능성 높음', '가능성 중간', '가능성 낮음'], rows=[['위험 낮음', '들어간다'], ['위험 중간', '따져 본다'], ['위험 높음', '밖이 기본']], note='* 인명구조 가능성이 명확할 때만', exl='예',
  hint='왼쪽에서 위험을, 위에서 성공 가능성을 고릅니다. 두 줄이 만나는 칸이 답입니다.\n칸을 누르면 까닭이 나옵니다.', cells=[
  ['공격', '위험은 작고 잘될 것 같으니 들어간다', '방 한 칸에서 막 시작된 불', _A], ['공격', '위험이 작으니 들어가서 해 본다', '연기는 적은데 불난 곳을 아직 찾는 중', _A], ['공격', '잘될지 몰라도 다칠 위험이 작으니 해 볼 만하다', '많이 탔지만 무너질 걱정이 없는 작은 창고', _A],
  ['공격', '조심해야 하지만 잘될 것 같으니 들어간다', '연기는 짙지만 불난 방을 알고 물도 충분함', _A], ['공격', '들어가되, 위험이 커지면 바로 방어로 바꾼다', '불이 옆방으로 번지기 시작함', _A], ['방어', '얻을 것이 적은데 대원을 위험하게 하지 않는다', '안쪽 불까지 물이 닿지 않음', _D],
  ['공격 *', '구할 수 있는 사람이 확실할 때만 들어간다', '창가에 사람이 보이고 데리고 나올 길이 있음', _A], ['방어', '위험이 크면 밖에서 막는 것이 먼저다', '불길이 거세고 안에 사람이 있는지 확실하지 않음', _D], ['방어', '들어가면 대원만 다칠 수 있다', '건물이 무너질 것 같음', _D]])]
scene('sc-prio', 'in', 0, IT[1][0][0], C[1], [('작업자 2명', 1190 / 1920, 368 / 1080, 40, -110, 1), ('무너진 상자', 1090 / 1920, 770 / 1080, 90, 70), ('구조대', 858 / 1920, 386 / 1080, -40, -110), ('방수로 불을 막아 준다', 250 / 1920, 355 / 1080, 50, -170)], ['대원안전을 먼저 본다', '그다음 두 사람을 구한다', '불 끄기는 구조를 돕는다'], N('2분', 2, '''약 16초 영상이다. 먼저 위에서 전체를 한눈에 본다. 오른쪽은 진압대가 불을 막고, 왼쪽은 구조대가 작업자에게 간다. 이어서 셔터로 들어가는 모습, 안에서 불을 막고 구조하는 모습이 나온다. 마지막 장면에서 움직임이 되풀이되고 질문이 나온다. 질문이 나온 뒤에 첫 클릭을 한다(먼저 누르면 이름표가 앞 장면 위에 뜬다).
마지막은 공장 안에서 셔터 쪽을 본 모습이다. 무너진 상자가 두 사람의 길을 막았고, 구조대가 그 앞까지 들어왔다.
묻기: "지금 이 상황, 전략은 무엇으로 설정합니까?" 답과 까닭을 한 사람에게 듣고 넘긴다.
(클릭 1) 작업자 두 명과 구조대의 위치를 짚는다.
(클릭 2) "공격전략입니다. 불이 크게 번지기 전에 안으로 들어가 찾고, 구하고, 불을 막는 것입니다. 순서는 대원안전, 인명구조, 그다음이 불 끄기입니다. 지금 진압대의 방수도 구조대가 드나들 길을 지키고 있습니다."''', VIR, HB + ' / ' + SOPB + ' SOP 106 p.17'), '2분', p=10, star=1, inds=['지휘활동 5단계 프로세스에 따른 대응활동', '전술 우선순위에 따른 대응활동계획 수립'], ask='지금 이 상황, 전략은 무엇으로 설정합니까?', live=1, askd=16.4, video=I(0, 0, VW, 1080, 'command-v-prio-g.webp', vsrc='media/command-v-prio-g.mp4', loop=False, loopAt=15.567, anim='none', alt='위에서 본 지붕 없는 공장. 오른쪽 선반이 타고, 진압대가 방수하는 동안 구조대가 왼쪽 안쪽의 작업자 2명에게 간다. 이어서 대원들이 셔터로 뛰어 들어와 자리를 잡는다. 공장 안. 진압대가 불타는 선반에 물을 쏘아 막는 동안 구조대가 무너진 상자 뒤의 작업자 두 명에게 손을 내민다.'), extra=[S(150, 900, 1156, 104, 'rgba(9,14,29,.92)', radius=14, stroke=OR, sw=2.5, step=2, delay=.5, anim='rise', rd=0), T(170, 900, 1116, 104, '<b style="color:%s">공격전략</b> : 안으로 들어가 찾고, 구하고, 불을 막는다' % ORL, 42, INK, 800, 'center', valign='middle', step=2, delay=.55, anim='rise', ls=-.03)])
ex('ex-prio', '②-1', IT[1][0][0], 10, 1, 'rescuers', ['지휘활동 5단계 프로세스에 따른 대응활동', '전술 우선순위에 따른 대응활동계획 수립'], [('지휘활동 5단계 : 끝나면 다시 처음으로', flow(['상황평가', '전략설정', '대응활동<br>계획', '의사전달<br>및 통제', '성과평가'], 1, (4,), 32)), ('전술 우선순위', flow([('nr1l', '1 대원안전'), ('nr2l', '2 인명구조'), ('nr3l', '3 재산보호'), ('nr4l', '4 사고안정화'), ('nr5l', '5 환경보호')], 1, (0, 1), 27)), ('오늘 현장에 넣어 보면', flow(['비상탈출로<br>확보', '작업자 2명<br>구조', '옆 공장<br>지키기', '불길 잡기', '오염수<br>확인'], 1, (0, 1), 32))], '성과평가에서 멈추지 않고 %s로 돌아간다' % B('다시 상황평가'), HB + ' · 현장지휘론 p.84 (5단계) · SOP 106 · 셋째 줄은 강사 정리',
  N('3분', 4, '''(클릭 1) "다섯 단계입니다. 마지막 성과평가가 끝나면 다시 상황평가로 갑니다. 한 바퀴로 끝나지 않습니다."
(클릭 2) "우선순위는 대원안전, 인명구조, 재산보호, 사고안정화, 환경보호입니다. 대원안전이 맨 앞입니다."
(클릭 3) "오늘 현장에 넣어 보면 이렇습니다. 나올 길을 먼저 만들고, 두 사람을 구하고, 옆 공장을 지킵니다."
(클릭 4) 띠를 함께 읽는다.''', '세부지표의 괄호 안 순서: 상황평가-전략설정-대응활동계획-의사전달 및 통제-성과평가 / 대원안전-인명구조-재산보호-사고안정화-환경보호. 셋째 줄은 오늘 현장에 맞춘 예다.', HB + ' / ' + ICS + ' p.84 / ' + SOPB + ' SOP 106 p.17'), '3분', C[1])
SL[-1]['els'][1].update(src='media/command-s-nr2t-a.webp', px=50)
stage([], 4)
def six5(k, end, title, L, last, subs=None):      # 다섯 칸 + 마지막 글 칸(27쪽). subs = 다음 클릭에 켜지는 둘째 줄
    on = dict(step=k, exit=end, rdx=end); add = [S(660, 244, 6, 40, OR, anim='wipe', rd=0, **on), T(682, 238, 1140, 52, title, 38, INK, 800, anim='rise', lh=52 / 38, rk=300, **on)]; w, h = 372, 308
    for i, (im, a, hot) in enumerate(L):
        x, y = 660 + i % 3 * 396, 320 + i // 3 * 332; d = .15 + i * .28
        add += [I(x, y, w, h, 'command-s-%s-a.webp' % im, mask='round', radius=12, delay=d, anim='zoom', dur=.5, **on), S(x, y + h - 60, w, 60, 'rgba(9,14,29,.88)', radius=12, delay=d + .1, anim='fade', rd=0, **on), S(x, y, w, h, 'rgba(0,0,0,0)', radius=12, stroke=OR if hot else 'rgba(255,255,255,.24)', sw=3 if hot else 1.5, delay=d, anim='fade', rd=0, **on), T(x + 12, y + h - 58, w - 24, 56, a, 34, INK, 800, delay=d + .12, anim='fade', align='center', lh=56 / 34, ls=-.04, rk=301 + i, **on), S(x + 14, y + 14, 52, 52, '#0B1121', str(i + 1), 30, INK, 26, shape='ellipse', delay=d + .1, anim='pop', ls=0, rd=0, **on)]
        if subs: add += [S(x, y + h - 118, w, 58, 'rgba(200,80,15,.95)', subs[i], 31, '#FFFFFF', 0, step=k + 1, exit=end, rdx=end, delay=i * .22, anim='left', ls=-.04, weight=800, rk=301.5 + i)]
    x, y = 660 + 2 * 396, 652; add += [S(x, y, w, h, 'rgba(240,134,58,.14)', radius=12, stroke='rgba(240,134,58,.6)', sw=2, delay=1.6, anim='rise', rd=0, **on), T(x + 20, y + 62, w - 40, 190, last, 36, INK, 800, delay=1.7, align='center', lh=1.45, ls=-.03, rk=307, **on)]
    SL[-1]['els'] += add
six5(1, 2, '지휘활동 5단계 : 끝나면 다시 처음으로', [('uvlook', '상황평가', 0), ('np2l', '전략설정', 0), ('np3l', '대응활동계획', 0), ('np4l', '의사전달 및 통제', 0), ('np5l', '성과평가', 1)], '<b style="color:#FFB98A;font-size:64px">↻</b><br>다시<br>%s' % B('상황평가'))
six5(2, 4, '전술 우선순위', [('nr1l', '대원안전', 1), ('nr2l', '인명구조', 1), ('nr3l', '재산보호', 0), ('nr4l', '사고안정화', 0), ('nr5l', '환경보호', 0)], '%s이<br>맨 앞이다' % B('대원안전'), ['비상탈출로 확보', '작업자 2명 구조', '옆 공장 지키기', '불길 잡기', '오염수 확인'])
scene('sc-zone', 'rit', 0, IT[3][2][0], C[3], [('현장안전점검관', 228 / 1920, 348 / 1080, 20, -140, 1), ('경찰 : 제2통제선', 592 / 1920, 392 / 1080, 70, -140, 1), ('시민은 선 밖', 1195 / 1920, 468 / 1080, -20, -120)], ['낙하물 · 붕괴를 생각한 거리', '시민은 밖으로'], N('1분 30초', 3, '''장을 열면 위에서 본 현장에 제1통제선, 위험구역, 제2통제선이 놓이고, 그 사이에 현장지휘소, 자원대기소, 현장응급의료소, 임시영안소, 언론브리핑 장소가 차례로 나온다. 경찰과 시민 자리까지 나오면 그 화면에서 기다린다(약 6초 반).
(클릭 1) 질문이 나온다. "통제선은 어디에 치고, 누구를 밖으로 보냅니까?" 한 사람에게 듣는다. 화면의 선과 자리를 짚게 한다. "현장지휘소는 제1통제선과 제2통제선 사이에 둡니다. 나머지 시설도 제2통제선 안에서 맡은 반이 출입을 관리합니다. 현장지휘소와 언론브리핑은 상황조사반, 자원대기소는 자원지원반, 현장응급의료소와 임시영안소는 구급지휘반입니다. 현장응급의료소장은 관할 보건소장이 맡습니다."
(클릭 2) 땅으로 내려와 대원이 시민을 선 밖으로 데려간다. 현장안전점검관과 경찰이 함께 막고 있다. "선을 치고 지키는 사람까지 있어야 통제입니다. 제1통제선은 우리가, 제2통제선은 경찰이 맡습니다. 경찰이 오면 제2통제선을 넘기고 같이 지킵니다."
(클릭 3) "떨어지는 것과 무너지는 것을 생각해서 거리를 잡습니다. 시민은 선 밖으로 보냅니다." 거리 기준은 다음 장에서 본다.''', VIR, HB + ' / ' + SOPB + ' SOP 104 p.14 · SOP 205 p.47 / 2026년 인천광역시 긴급구조대응계획 p.62 (현장응급의료소장) · p.72 (통제선 · 지정 임무구역) / 현장지휘론(중앙소방학교) p.75 · p.286 (현장지휘소 위치) / 긴급구조대응활동 및 현장지휘에 관한 규칙(행정안전부령, 시행 2026. 7. 1.) 제17조제2항(제1통제선은 통제단장, 제2통제선은 경찰관서장이 설치), 국가법령정보센터 2027. 1. 2. 확인'), '1분 30초', p=3, inds=I13, ask='통제선은 어디에 치고, 누구를 밖으로 보냅니까?', live=1, askd=10, video=I(0, 0, VW, 1080, 'command-v-zone-p-d.webp', vsrc='media/command-v-zone-d.mp4', loop=True, loopAt=6.5, anim='none', alt='위에서 본 불난 공장. 공장 둘레에 제1통제선이 놓이고 안쪽이 위험구역으로 표시된다. 바깥에 제2통제선이 놓이고 두 선 사이에 현장지휘소와 현장안전점검관, 제2통제선을 맡은 경찰이 있다. 선 밖에 시민이 있다.'), extra=[S(150, 900, 1156, 104, 'rgba(9,14,29,.92)', radius=14, stroke=OR, sw=2.5, step=2, delay=.5, anim='rise', rd=0), T(170, 900, 1116, 104, '선은 <b style="color:%s">무너져도 닿지 않게</b>, 시민은 <b style="color:%s">선 밖으로</b>' % (ORL, ORL), 42, INK, 800, 'center', valign='middle', step=2, delay=.55, anim='rise', ls=-.03)])
def zone_steps():      # 29쪽 차례(2027-01-02 사용자 요청): 위에서 본 화면에서 멈춤 → 클릭 1 질문 → 클릭 2 땅에서 본 장면 · 이름표 → 클릭 3 정리
    E = SL[-1]['els']
    for e in E:
        s = e.get('step') or 0
        if '누구를 밖으로 보냅니까' in (e.get('html') or ''): e.update(step=1, exit=2, delay=0, y=124)      # 지붕 위: 통제선과 시민 자리를 가리지 않게
        elif s: e['step'] = s + 1; e['delay'] = (e.get('delay') or 0) + (3. if s == 1 else 0)
    k = 1 + [i for i, e in enumerate(E) if e.get('vsrc')][0]; E.insert(k, I(0, 0, VW, 1080, 'command-v-zone-g-d.webp', vsrc='media/command-v-zone-g-d.mp4', loop=False, loopAt=3.4, step=2, anim='fade', dur=.3, alt='땅에서 본 모습. 형광연두 헬멧을 쓴 현장안전점검관과 교통경찰이 파이어라인 안쪽에서 손을 들어 막고, 다른 대원이 시민 세 명을 선 밖으로 데려간다.'))
zone_steps()
ex('ex-zone', '④-3', IT[3][2][0], 3, 0, 'line', I13, [('구역을 나눈다　<span style="color:#7ADCE6;font-size:28px">맡는 반 : 안전관리</span>', flow(['위험구역<br><span style="font-size:27px;font-weight:600">진입 명령을 받은 대원만</span>', '제1통제선 ~ 제2통제선<br><span style="font-size:27px;font-weight:600">현장지휘소 자리</span>', '제2통제선 밖<br><span style="font-size:27px;font-weight:600">시민 · 취재</span>'], 1, (0,), 34)), ('어디까지 막나', flow([('nfalll', '떨어지는 것 : 건물 높이만큼'), ('ncolll', '붕괴 우려 : 높이의 1.5배 이상')], 0, (1,))), ('시민에게 알린다', flow(['재난 문자', '대피 안내', '교통 통제'], 0, (0,), 34))], '선은 %s까지 생각해서 친다' % B('무너졌을 때'), HB + ' · SOP 104 (지휘소 자리) · SOP 205 (안전구역 · 철수 거리)',
  N('2분', 4, '''(클릭 1) "안쪽부터 위험구역, 제1통제선, 제2통제선입니다. 현장지휘소는 두 통제선 사이에 둡니다."
(클릭 2) "낙하물은 건물 높이만큼을 안전구역으로 봅니다. 붕괴가 걱정되면 높이의 1.5배 이상 밖으로 대원을 물립니다."
(클릭 3) "주민에게 알리는 것도 평가표에 있습니다. 재난 문자를 요청합니다."
(클릭 4) 띠를 함께 읽는다.''', 'SOP 205는 외부 위험반경을 발화층 높이의 1/2로 하되 상황을 고려해 건물 높이만큼 안전구역을 설정한다고 적는다. 대피 안내 · 교통 통제는 「주민 안전 조치」의 예로 든 강사 정리다.', HB + ' / ' + SOPB + ' SOP 104 p.14 · SOP 205 p.47'), '2분', C[3])

SL[-1]['els'][1].update(src='media/command-s-nz1t-b.webp', px=50)
stage([], 4)
def big(k, title, im, h):      # 큰 그림 한 장(29쪽)
    on = dict(step=k, exit=k + 1, rdx=k + 1); return on, [S(660, 244, 6, 40, OR, anim='wipe', rd=0, **on), T(682, 238, 1140, 52, title, 38, INK, 800, anim='rise', lh=52 / 38, rk=300, **on), I(660, 308, 1164, h, im, mask='round', radius=12, anim='zoom', dur=.5, **on), S(660, 308, 1164, h, 'rgba(0,0,0,0)', radius=12, stroke='rgba(255,255,255,.24)', sw=1.5, rd=0, anim='fade', **on)]
on, E_ = big(1, '구역을 나눈다　<span style="color:#7ADCE6;font-size:30px">맡는 반 : 안전관리</span>', 'command-s-nzone-b.webp', 655); zx, zy = lambda v: round(660 + v * .60625, 1), lambda v: round(308 + v * .60625, 1); zb = lambda a, b, c, d, fill, st_, **k: S(zx(a), zy(b), round((c - a) * .60625, 1), round((d - b) * .60625, 1), fill, radius=10, stroke=st_, sw=5, rd=0, **dict(on, **k))      # 자리 = uv_ex.py 가 재어 준 값
E_ += [zb(351, 14, 1571, 816, 'rgba(255,196,60,.10)', '#FFC43C', delay=.9, anim='zoom'), zb(607, 139, 1314, 642, 'rgba(226,62,40,.26)', '#FF5A3C', delay=.4, anim='zoom')]
E_ += [S(zx(960) - 170, zy(390) - 52, 340, 104, 'rgba(178,38,20,.95)', '위험구역<br><span style="font-size:27px;font-weight:600">진입 명령을 받은 대원만</span>', 36, '#FFFFFF', 10, delay=.6, ls=-.04, rk=301, **on), S(zx(1290) - 150, zy(728) - 32, 300, 64, '#2F6FC0', '현장지휘소 자리', 34, '#FFFFFF', 8, delay=1.6, ls=-.03, rk=304, anim='pop', **on), S(zx(1314) - 236, zy(642) - 66, 226, 54, 'rgba(9,14,29,.9)', '제1통제선', 30, '#FF9A85', 8, delay=.8, ls=-.03, rk=302, **on), S(zx(351) + 10, zy(816) - 66, 226, 54, 'rgba(9,14,29,.9)', '제2통제선', 30, '#FFD36B', 8, delay=1.2, ls=-.03, rk=303, **on), S(676, zy(960) - 40, 340, 80, 'rgba(9,14,29,.92)', '제2통제선 밖 : 시민 · 취재', 29, INK, 8, delay=2, ls=-.05, rk=305, **on)]
SL[-1]['els'] += E_
on, E_ = big(2, '어디까지 막나', 'command-s-nside-a.webp', 640); sx, sy = lambda v: round(660 + v * .7275, 1), lambda v: round(308 + v * .7275, 1); g, yt, y0, x1, x2 = 840, 338, 615, 562.9, 424.4
E_ += [S(sx(x2), sy(yt), round((g - x2) * .7275, 1), round((y0 - yt) * .7275, 1), 'rgba(226,62,40,.24)', delay=1.5, anim='wipe', rd=0, **on), S(sx(x1), sy(yt), round((g - x1) * .7275, 1), round((y0 - yt) * .7275, 1), 'rgba(240,134,58,.34)', delay=.8, anim='wipe', rd=0, **on),
       S(sx(g) - 3, sy(yt), 6, round((y0 - yt) * .7275, 1), '#FFFFFF', delay=.3, anim='wipe', rd=0, **on), S(sx(g), sy(yt) - 1, round(320 * .7275, 1), 2, 'rgba(255,255,255,.7)', delay=.3, anim='wipe', rd=0, **on), S(sx(g) + 14, sy(476) - 32, 190, 64, 'rgba(9,14,29,.92)', '건물 높이', 34, INK, 8, delay=.4, ls=-.03, rk=301, **on),
       S(sx(x1), sy(y0) + 6, round((g - x1) * .7275, 1), 10, '#F0863A', delay=.8, anim='wipe', rd=0, **on), S(sx(x1) - 3, sy(y0) - 16, 6, 54, '#F0863A', delay=.8, rd=0, **on), S(sx(x1) + 6, sy(y0) + 28, 440, 62, 'rgba(200,80,15,.96)', '떨어지는 것 : 건물 높이만큼', 33, '#FFFFFF', 8, delay=1, ls=-.04, rk=302, **on),
       S(sx(x2), sy(y0) + 112, round((g - x2) * .7275, 1), 10, '#FF5A3C', delay=1.5, anim='wipe', rd=0, **on), S(sx(x2) - 3, sy(y0) - 16, 6, 160, '#FF5A3C', delay=1.5, rd=0, **on), S(sx(x2) - 20, sy(y0) + 134, 520, 56, 'rgba(178,38,20,.96)', '붕괴 우려 : 높이의 1.5배 이상', 33, '#FFFFFF', 8, delay=1.7, ls=-.04, rk=303, **on)]
SL[-1]['els'] += E_
stage([], 0); _q = SL[-1]['els']; _n = len(_q); stage([('', []), ('', []), ('시민에게 알린다', [('command-s-ns1p-a.webp', '재난 문자', '', 1), ('command-s-ns2p-b.webp', '대피 안내', '', 0), ('command-s-ns3p-b.webp', '교통 통제', '', 0)])], 0); SL[-1]['els'] = [e for i, e in enumerate(_q) if i < _n or e.get('step') == 3]
scene('sc-safe', 'rit', 62, '들어가기 전에 나올 길부터', C[3], [('RIT(신속동료구조팀)', .665, .72, -60, -190, 1), ('탈출용 사다리', .285, .48, 60, -200), ('지휘대장', .79, .60, 0, -170)], ['RIT는 다른 일을 안 한다', '무전을 들으며 기다린다', '사다리는 미리 놓는다'], N('1분 30초', 2, '''같은 장면을 이번에는 대원의 안전으로 본다. 들어가기 전에 준비한 것이 있다.
(클릭 1) RIT와 사다리를 짚는다.
(클릭 2) "RIT로 지정하면 동료구조 말고 다른 임무를 주지 않습니다. 지휘부에서 무전을 들으며 기다립니다. 사다리는 탈출이 예상되는 곳에 미리 놓습니다."''', VIR, SOPB + ' 안전지침 9 p.264~265'), '1분 30초', p=10, star=1, inds=I12, on=(1,))

# --- 3단계
slide('ph3', stcov(2, [bgv('command-v-st-bg3-a', '지붕이 무너져 내리는 공장 앞으로 대원들이 뛰어나오고 지휘대장이 손을 들어 부른다.')], [('st-risk-a', '위험성 평가 및 조치', 7, 0), ('st-safe-a', '인명구조 적절성 및<br>대원 안전관리', 10, 1)], '배점 17점 · 행동지표 2개'), N('30초', 0, '"상황이 바뀝니다. 불이 지붕을 뚫었습니다."\n왼쪽 칸을 위에서부터 짚는다. "위험을 먼저 보고, 사람을 먼저 빼냅니다. 아래가 10점, 주요행동지표입니다." 아래 띠에서 지휘차가 옮겨 온 자리가 이 단계의 점수다.'), '30초', PH[2], 'zoom')
# 33쪽(2027-01-03 사용자 승인 「드론으로 돌리면서 위험성 평가, 열화상으로 열과 붕괴 징조, 긴급탈출」): 드론 한 바퀴 → 열화상 → 질문 → 탈출. 영상 도구 risk33_*.py
def rv(n, at, v_='b', **k): return I(0, 0, VW, 1080, 'command-v-risk-%s-%s.webp' % (n, v_), vsrc='media/command-v-risk-%s-%s.mp4' % (n, v_), loop=False, loopAt=at, anim='none', **k)
def chip(t, hot, **k): return [S(52, 52, 74 + nl_w(re.sub(r'<[^>]+>', '', t), 36), 66, 'rgba(9,14,29,.90)', radius=9, anim='fade', rd=0, **k), S(72, 76, 18, 18, hot, shape='ellipse', radius=9, anim='fade', rd=0, **k), T(104, 52, 20 + nl_w(re.sub(r'<[^>]+>', '', t), 36), 66, t, 34, INK, 750, anim='fade', lh=66 / 34, ls=-.03, rk=1, **k)]
scene('sc-risk', 'crit', 0, IT[3][0][0], C[3], [], [], N('1분 30초', 4, '''조종 대원이 드론을 띄운다. 드론이 눈높이에서 잠깐 멈췄다가 공장 위로 올라가고, 지휘대장 옆 모니터가 켜진다(약 6초). "지휘대장은 한 자리에 서 있습니다. 그래서 눈을 하나 더 띄웁니다."
불에서 먼 왼쪽 창 두 곳을 짚는다. "사다리차와 복식사다리를 미리 대 두었습니다. 안에 있는 대원이 나올 길입니다."
(클릭 1) 모니터 속으로 들어가 드론 영상이 된다. A방면에서 출발해 B, C, D방면을 돌아 불난 쪽 지붕 앞에서 멈춘다(약 11초). "한 면만 보고 판단하지 않습니다. 전체를 먼저 봅니다." 멈추면 묻기: "처음과 무엇이 달라졌습니까?"
(클릭 2) 같은 자리에서 열화상으로 바뀐다. 오른쪽에 드론이 보내온 정보가 하나씩 쌓인다. "열이 지붕 한가운데로 몰렸고, 그 자리의 지붕이 처졌고, 앞벽은 밖으로 밀려나고 있습니다."
"열화상은 겉면의 온도만 보여 줍니다. 색만으로 무너진다고 말하지 않습니다. 열과 모양의 변화를 함께 봅니다."
(클릭 3) "지금 무엇을 지시하겠습니까?" 15초 동안 하나를 고르고 이유를 말하게 한다.
(클릭 4) 지휘대장이 팔을 들어 부르고, 대원과 구조대가 작업자를 부축해 빠져나온다. "붕괴, 폭발, 급격한 연소확대의 징후가 보이면 현장지휘관은 즉시 긴급탈출을 지시해야 합니다. 진입 금지도 함께 지시합니다."
[주의] 드론과 열화상은 위험을 찾는 수단의 예시이고, 판단은 지휘대장이 한다. 드론이 없으면 네 방면에 사람을 보내 같은 것을 확인한다. 얻는 것과 감수할 것은 이 장면의 예시이며 평가표 문구가 아니다.''', VIR, HB + ' / ' + SOPB + ' 안전지침 9 p.265'), '1분 30초', p=7, inds=I11, ask='처음과 무엇이 달라졌습니까?', askd=12.4, video=rv('launch', 6, 'a', exit=1, alt='조종 대원이 드론을 띄우고, 지휘대장이 모니터로 드론 영상을 본다. 왼쪽 창에는 사다리차와 복식사다리가 닿아 있다'), live=1)
def risk_go(): return lab(253, 622, 170, -96, '지휘대장', 1, delay=.6, step=4)
def pickc(x, c, k, t, im, g, l, d):      # 판단 카드: 그림 + 얻는 것 · 감수할 것
    q = dict(step=3, exit=4); R = 200 + d * 100; return [S(x, 604, 560, 420, '#14203C', radius=12, stroke=c, sw=3, anim='rise', delay=d, rd=0, **q), S(x + 20, 620, 62, 62, c, k, 38, '#FFFFFF', 10, anim='rise', delay=d, rk=R, **q), T(x + 98, 622, 446, 58, t, 38, INK, 800, anim='rise', delay=d, lh=58 / 38, ls=-.04, rk=R + 1, **q), I(x + 20, 694, 520, 176, im, step=3, exit=4, anim='fade', delay=d + .2, radius=8, mask='round', rd=0)] + [e for m, (h, cc, v) in enumerate((('얻는 것', '#7ADCE6', g), ('감수할 것', '#FF9A8A', l))) for e in (S(x + 20 + m * 264, 882, 256, 126, 'rgba(255,255,255,.07)', radius=10, anim='fade', delay=d + .5 + m * .3, rd=0, **q), T(x + 36 + m * 264, 888, 232, 36, h, 26, cc, 750, anim='fade', delay=d + .5 + m * .3, rk=R + 2 + m * 2, **q), T(x + 36 + m * 264, 926, 232, 76, v, 29, INK, 750, anim='fade', delay=d + .6 + m * .3, lh=1.3, ls=-.05, rk=R + 3 + m * 2, **q))]
def risk():
    E = SL[-1]['els']; E[:] = [e for e in E if e.get('html') != '이 장면에서 볼 것']; A = [e for e in E if e.get('exit') == 1 and e.get('fs') == 48]
    for e in A: E.remove(e); e.update(step=1, exit=2)
    g = '<span style="color:%s">›</span>' % ORL
    o = chip('밖에서 전체를 본다 %s 드론 이륙' % g, '#FF5A3C', exit=1) + lab(325, 600, 0, -96, '드론 조종 대원', 0, delay=.5, exit=1) + lab(830, 520, -40, -150, '지휘대장', 1, delay=.9, exit=1)
    o += lab(300, 392, -40, -150, '비상탈출로 › 사다리차', 0, delay=6.4, exit=1) + lab(530, 365, 190, -128, '비상탈출로 › 복식사다리', 0, delay=6.9, exit=1)
    o += [rv('orbit', 13.5, step=1, exit=2, alt='드론이 불난 공장을 한 바퀴 돌아 처진 지붕 앞에서 멈춘다')] + chip('드론 영상 %s 전체 한 바퀴' % g, '#FF5A3C', step=1, exit=2, delay=1.) + A
    o += [rv('heat', 3, step=2, exit=4, alt='같은 자리의 열화상. 열이 지붕 한가운데와 창에 몰려 있다')] + chip('드론 영상 %s 열화상' % g, '#FFC23C', step=2, exit=3)
    L = (((1172, 510), (30, 176), '열이 몰린 곳', 2.0, 'hot'), ((1060, 445), (-290, -190), '지붕이 처졌다', 2.8, 'sag'), ((868, 768), (-40, 110), '앞벽이 밀려난다', 3.6, 'wall'))
    for (x, y), (dx, dy), s, d, n in L: o += lab(x, y, dx, dy, s, 1, delay=d, step=2, exit=3)
    x = VW + 32; o2 = [T(x, 420, 404, 40, '드론이 보내온 정보', 27, OR, 800, step=2, delay=1.6, anim='fade', rk=40)]
    o2 += [T(x, 420, 404, 40, '판단까지 가는 순서', 27, OR, 800, exit=2, delay=.3, anim='fade', rd=0)]      # 드론 정보가 쌓이기 전: 지금 어느 단계인지
    for m, s in enumerate(('드론을 띄운다', '한 바퀴 돌며 본다', '열화상으로 확인한다', '지휘대장이 판단한다')):
        y = 468 + m * 92; o2 += [S(x, y, 404, 80, 'rgba(255,255,255,.07)', radius=9, exit=2, delay=.4 + m * .12, anim='left', rd=0), T(x + 84, y, 314, 80, s, 31, SUB, 700, exit=2, delay=.45 + m * .12, anim='left', lh=80 / 31, ls=-.04, rd=0), S(x + 16, y + 14, 52, 52, 'rgba(255,255,255,.14)', str(m + 1), 29, INK, 8, exit=2, delay=.45 + m * .12, anim='left', weight=800, rd=0)]
        if m < 2: q = dict(exit=1, delay=1.) if m == 0 else dict(step=1, exit=2, delay=.9); o2 += [S(x, y, 404, 80, '#3A2A2B', radius=9, stroke=OR, sw=2, anim='fade', rd=0, **q), S(x + 16, y + 14, 52, 52, '#C8500F', str(m + 1), 29, '#FFFFFF', 8, anim='fade', weight=800, rd=0, **q), T(x + 84, y, 314, 80, s, 31, INK, 750, anim='fade', lh=80 / 31, ls=-.04, rd=0, **q)]
    for m, (_, _, s, d, n) in enumerate(L): y = 468 + m * 110; q = dict(step=2, delay=d + .3); o2 += [S(x, y, 404, 100, 'rgba(255,255,255,.09)', radius=9, anim='left', rd=0, **q), I(x + 6, y + 6, 132, 88, 'command-s-risk33-%s-a.webp' % n, radius=6, mask='round', anim='left', rd=0, **q), T(x + 152, y, 250, 100, s, 31, INK, 750, anim='left', lh=100 / 31, ls=-.04, rk=41 + m, **q)]
    o2 += [S(x + 190, 800, 24, 24, OR, shape='triangle', rot=180, step=3, anim='fade', rd=0), T(x, 832, 404, 40, '지휘대장의 판단', 27, OR, 800, step=3, delay=.3, anim='fade', rk=50), S(x, 878, 404, 160, 'rgba(210,89,27,.16)', radius=10, stroke=OR, sw=2, dash=1, step=3, exit=4, delay=.3, anim='fade', rd=0), T(x, 924, 404, 66, '무엇을 지시할까?', 34, ORL, 750, 'center', step=3, exit=4, delay=.4, anim='fade', rk=51)]
    o2 += [S(x, 878, 404, 160, '#C8500F', radius=10, step=4, anim='pop', rd=0), T(x + 14, 890, 376, 68, '긴급탈출', 44, '#FFFFFF', 800, 'center', step=4, delay=.15, anim='rise', lh=68 / 44, rk=52), T(x + 14, 962, 376, 60, '진입 금지', 38, '#FFFFFF', 750, 'center', step=4, delay=.35, anim='rise', lh=60 / 38, rk=53)]
    o += [S(0, 508, VW, 572, 'rgba(8,13,28,.88)', step=3, exit=4, anim='fade', rd=0), S(0, 508, VW, 5, OR, step=3, exit=4, anim='wipe', rd=0), T(48, 528, 1000, 62, '지금 무엇을 지시하겠습니까?', 44, INK, 800, step=3, exit=4, delay=.2, anim='rise', lh=62 / 44, ls=-.04, rk=99)]
    o += pickc(48, '#2F86D6', 'A', '안에서 계속 진압한다', 'command-s-na1l-b.webp', '불길을<br>가까이서 막음', '대원 · 작업자가<br>갇힐 위험', .5) + pickc(628, OR, 'B', '모두 바로 내보낸다', 'command-s-risk33-out-a.webp', '대원 · 작업자의<br>안전', '불이 더<br>번질 수 있음', 1.1)
    o += [dict(type='widget', kind='countdown', x=1220, y=640, w=200, h=200, sec=15, unit='초', look='dark', step=3, exit=4, anim='fade', delay=1.6), T(1206, 856, 232, 130, '하나를 고르고<br>이유를 말한다', 30, INK, 700, 'center', step=3, exit=4, delay=1.8, anim='fade', lh=1.42, ls=-.04, rk=120)]
    o += [rv('go', 8.93, step=4, alt='지휘대장이 팔을 들어 부르고 대원과 구조대가 작업자를 부축해 공장에서 빠져나온다')] + chip('지휘대장 지시 %s 긴급탈출 · 진입 금지' % g, '#FF5A3C', step=4) + risk_go()
    i = next(k for k, e in enumerate(E) if e['x'] >= VW); c = [e for e in E[:i] if (e.get('html') or '').startswith('교육용 가상')]; [E.remove(e) for e in c]; i -= len(c); E[i:i] = o + c; E += o2

risk()
def gauge(x, y, w, h, st):
    a, b_ = x + w * .42, x + w * .66; yy = y + h * .30; o = [S(x, yy, a - x - 4, 60, '#23877F', '진입 판단', 30, radius=6, step=st, anim='wipe'), S(a, yy, b_ - a - 4, 60, '#C8500F', '진입 제한 · 대피 고려', 28, step=st, delay=.25, anim='wipe', ls=-.04), S(b_, yy, x + w - b_, 60, '#A62B36', '즉시 중단 · 외부로 전환', 28, radius=6, step=st, delay=.5, anim='wipe', ls=-.04)]
    return o + [T(a - 110, yy - 56, 220, 52, '350℃', 40, ORL, 800, 'center', step=st, delay=.3), T(b_ - 110, yy - 56, 220, 52, '500℃', 40, '#FF9C9F', 800, 'center', step=st, delay=.55), T(x, yy + 66, w, 40, '열화상카메라 등으로 잰 내부 온도', 26, SUB, 600, step=st)]
ex('ex-risk', '④-1', IT[3][0][0], 7, 0, 'roof', I11, [('샌드위치패널 공장은 온도가 말해 준다', gauge), ('무너지기 전에 나타나는 것', flow(['폭음 · 균열음', '떨어지는 소리', '건물 진동', '패널 이음새<br>벌어짐 · 연기'], 0, (), 32)), ('진입 금지 명령권', flow([('cmd', '명령 없이는 안 들어간다'), ('inteam', '진입 명령은 무전으로'), ('order', '위험하면 금지한다')], 0, (2,)))], '위험성 평가는 안과 밖을 %s 본다' % B('끝날 때까지'), HB + ' · SOP 240 (온도) · 205 (징후) · 102 (진입 명령)',
  N('2분 30초', 4, '''(클릭 1) "공장 · 창고 화재 절차에 온도 기준이 있습니다. 350도 이상이면 진입을 제한하고 대피를 고려합니다. 500도 이상이면 즉시 진입을 중단하고 외부에서 번지는 것을 막는 전술로 바꿉니다."
(클릭 2) "소리와 진동을 놓치지 않습니다. 패널 이음새가 벌어지거나 틈에서 연기가 나오는지도 봅니다."
(클릭 3) "현장지휘관의 명령 없이는 안으로 들어가지 않습니다. 들어가기로 정하면 무전으로 명령합니다."
(클릭 4) 띠를 함께 읽는다.''', '온도는 진입 여부를 종합 판단하는 요소의 하나다. 350℃ 아래라고 안전하다는 뜻이 아니다.', HB + ' / ' + SOPB + ' SOP 240 p.104 · SOP 205 p.47 · SOP 102 p.11'), '2분 30초', C[3])
scene('sc-escape', 'col', 45, '탈출 직후, 한쪽이 무너졌다', C[3], [('무너진 앞면', .66, .52, 30, -190, 1), ('마지막까지 나온 대원', .55, .80, -330, -40), ('지휘대장', .60, .87, 90, 90)], ['모두 나온 뒤에 무너졌다', '높이의 1.5배 밖으로', '펌프차는 끝까지 급수'], N('2분', 2, '''작업자 두 명을 부축해 나온 직후 앞면 한쪽이 무너진다. 영상이 끝날 때까지 말하지 않고 본다.
(클릭 1) 무너진 곳과 대원들의 위치를 짚는다.
(클릭 2) "조금만 늦었어도 안에 있었습니다. 건물 높이의 1.5배 이상 밖으로 물러납니다. 대원이 안에 있는 동안 펌프차가 자리를 지킨 것도 봐 두십시오."''', VIR + ' 펌프차를 늦게 물린 것은 급수를 끊지 않으려는 강사 판단이다.', SOPB + ' SOP 205 p.47'), '2분', p=10, star=1, inds=I12, on=(0, 2))
scene('sc-check', 'chk', 45, '나왔으면 바로 센다', C[3], [('단위지휘관 1', .455, .66, -20, -210), ('단위지휘관 2', .30, .60, -60, -190), ('지휘대장', .635, .62, 40, -230, 1), ('구조한 작업자', .66, .85, -300, 60)], ['단위지휘관이 센다', '지휘대장이 받는다', '다 있으면 상황실로'], N('1분', 2, '''단위지휘관별로 인원을 확인하고 지휘대장에게 보고한다.
(클릭 1) 이름표를 본다.
(클릭 2) "세는 사람은 단위지휘관이고, 받는 사람은 지휘대장입니다."''', VIR, SOPB + ' SOP 109 p.23'), '1분', p=10, star=1, inds=I12, on=(2,))
ex('ex-safe', '④-2', IT[3][1][0], 10, 1, 'out', I12, [('들어가기 전', flow([('workers', '구조대상자 정보 전파'), ('ladder', '비상탈출로 확보'), ('rit', 'RIT 지정')], 1)), ('긴급탈출', flow(['대원<br>「긴급탈출」 3회', '지휘관<br>모두에게 전파', '무전 중단<br>탈출 교신만', '1.5배 밖으로<br>철수'], 1, (1,), 32)), ('나온 뒤', flow([('roll', '단위지휘관별 점검'), ('report', '지휘대장에게 보고'), ('ladtruck', '전략 다시 세우기')], 1, (0,)))], '들어갈 때 %s 나온 뒤에 센다' % B('나올 길을 만들고,'), HB + ' · SOP 109 · 205 · 안전지침 9 (RIT)',
  N('3분', 4, '''(클릭 1) "들어가기 전에 세 가지입니다. 어디에 몇 명이 있는지 모두가 알고, 나올 길이 있고, RIT가 있습니다."
(클릭 2) "안에서 위험을 느낀 대원은 '긴급탈출'을 세 번 보냅니다. 누구나 선언할 수 있습니다. 이때는 모든 출동대가 일반 무전을 멈춥니다."
(클릭 3) "나온 뒤에는 단위지휘관별로 이상 유무를 점검하고 신속하게 보고합니다. 그리고 상황평가를 다시 해 전략을 새로 세웁니다."
(클릭 4) 띠를 함께 읽는다. 잠시 쉰다.''', '현장지휘론은 지휘관이 「긴급탈출」을 5회 전파하고, 2분 안에 2차 전파, 5분 안에 인원점검을 하도록 적고 있다(p.313~314). SOP에는 지휘관의 전파 횟수와 시간이 없다.', HB + ' / ' + SOPB + ' SOP 109 p.23~24 · SOP 205 p.47 · 안전지침 9 p.264~265 / ' + ICS + ' p.313~314'), '3분', C[3])
CUR[0] = ''
slide('break', [I(0, 0, 1920, 1080, still('mtg'), kb='zoom-in', kbSpeed=.4, kbAmt=.3), S(0, 0, 1920, 1080, 'rgba(9,14,29,.62)', anim='none'), T(160, 300, 900, 130, '쉬는 시간 10분', 96, INK, 800, anim='rise'), T(166, 446, 900, 60, '돌아오면 방어전략부터 시작합니다', 40, ORL, 700), dict(id='brk', type='widget', kind='countdown', sec=599, mmss=1, look='dark', unit='남음', x=1300, y=300, w=420, h=420, anim='fade')],
  N('10분', 0, '장을 열면 10분 시계가 저절로 돈다. 돌아와서 "지금까지 별표 다섯 가운데 셋을 봤습니다. 무엇이었습니까?"라고 묻고 시작한다. 답: 최초 상황평가, 전술 우선순위, 인명구조와 대원 안전.'), '10분', '쉬는 시간')

# --- 4단계
slide('ph4', stcov(3, [I(0, 0, 1920, 1080, 'command-cover-c.webp', vsrc='media/command-v-cover-c.mp4', loop=True, anim='none', alt='대원이 모두 밖으로 나온 공장을 여러 방면에서 물로 막고, 지휘대장이 드론 영상을 보며 지휘한다.')], [('na2l-a', '전략 전환', 3, 0), ('np3l-a', '출동대 임무 지시<br>및 조정', 5, 0), ('st-water4-a', '소방력 배치 및<br>급수체계 운영', 10, 1), ('st-more4-a', '필요자원 판단<br>및 요청', 5, 0)], '배점 20점 · 행동지표 3개 + 전략 전환(①-4, 2단계에서 센 3점)'), N('30초', 0, '"이제 안에는 아무도 없습니다. 밖에서 막습니다."\n왼쪽 네 칸을 차례로 짚는다. "전략을 바꾸고, 임무를 다시 주고, 물을 대고, 모자란 것을 부릅니다. 전략 전환 3점은 앞의 2단계 점수에 이미 들어 있습니다." 아래 띠에서 지휘차가 옮겨 온 자리가 이 단계의 점수다.'), '30초', PH[3], 'zoom')
scene('sc-shift', 'def', 40, '공격에서 방어로', C[0], [('세 방면에서 방수', .53, .40, -240, -110, 1), ('번지는 옆 공장', .70, .40, 60, -190), ('무너진 쪽은 비워 둔다', .46, .68, -330, 70)], ['내부 대원은 모두 밖', '목표는 번지는 것 막기', '모두에게 전파했다'], N('1분 30초', 2, '''특수차가 세 방면에서 물을 쏜다. 연기가 바람을 타고 한쪽으로 흐른다.
묻기: "이제 무엇을 지키겠습니까?" "이 공장"이라는 답이 나오면 까닭을 되묻는다.
(클릭 1) 방수 방면과 옆 공장을 짚는다.
(클릭 2) "전략이 바뀌면 목표가 바뀝니다. 이 공장을 살리는 것이 아니라 옆 공장으로 번지지 않게 하는 것입니다."''', VIR, HB), '1분 30초', p=3, inds=I4, on=(1,), ask='이제 무엇을 지키겠습니까?')
ex('ex-shift', '①-4', '상황이 바뀌면 전략을 바꾼다', 3, 0, 'fall', I4, [('바꿔야 할 신호 다섯', flow([('roof', '화세 확대'), ('fall', '붕괴 징후'), ('window', '연소 형태 급변'), '급수 제약', ('leave', '대원 위험 요인')], 0, (1,), 27)), ('오늘 현장에서는', flow(['지붕이 뚫림', '두 사람 구조 완료', '한쪽 붕괴', '방어전략 선언'], 1, (3,), 32)), ('바꾼 다음의 우선순위', flow(['위험지역<br>설정', '저지선<br>구축', '인명검색', '연소확대<br>방지'], 1, (0,), 34))], '전환할 때는 %s가 먼저다' % B('대원 안전과 상황 전파'), '현장지휘론 p.304~305 · SOP 106 (전략 전파) · 둘째 줄은 강사 정리',
  N('2분 30초', 4, '''(클릭 1) "신호는 다섯입니다. 화세 확대, 붕괴 징후, 연소 형태의 급격한 변화, 급수 제약, 대원이 위험해질 요인. 하나라도 보이면 방어를 생각합니다."
(클릭 2) "오늘은 셋이 겹쳤습니다. 불이 커졌고, 무너질 조짐이 있었고, 대원이 위험했습니다."
(클릭 3) "방어로 바꾸면 우선순위도 바뀝니다. 위험지역을 정하고, 저지선을 만들고, 인명검색, 연소확대 방지 순서입니다."
(클릭 4) 띠를 함께 읽는다.''', '', HB + ' / ' + ICS + ' p.304~305 / ' + SOPB + ' SOP 106 p.17'), '2분 30초', C[0])
ORB = dict(orbit=[round(i / 24 * 7.5, 3) for i in range(25)], orbitPack='media/command-orbit-b.bin')
scene('sc-orbit', 'orb', 50, '끌어서 네 방면을 돌아본다', C[1], [], ['A방면　고가사다리차', 'B방면　소형 · 굴절사다리차', 'C방면　무인방수탑차', 'D방면　비워 둔다'], N('2분', 1, '''드론이 현장을 한 바퀴 돈다. A방면에서 시작해 시계 방향으로 B, C, D를 지난다.
영상이 끝나면 화면을 좌우로 끌어 원하는 방면에서 멈춘다. "A방면에서는 무엇이 보입니까? C방면으로 가 봅시다."
(클릭) 방면별 특수차를 정리한다. "샌드위치패널 공장의 외부 진압은 가능한 한 건물 3면을 확보합니다. D방면은 연기가 흐르는 쪽이라 비웠습니다."
"드론은 뒤이어 도착한 생활안전대가 띄웁니다. 지휘관이 한 바퀴 걸어서 보던 것을 하늘에서 봅니다."''', 'D방면을 비운 것은 바람 방향과 붕괴 위험을 고려한 이 교안의 상황 설정(강사 정리)이다. 차량 배치는 예시다.', SOPB + ' SOP 240 p.105 (3면 확보 · 화재장소, 위험시설, 인접건물 순 관창 추가 배치)'), '2분', video=vid(0, 0, VW, 1080, 'orb', 50, **ORB), extra=[S(24, 24, 560, 60, 'rgba(9,14,29,.86)', '화면을 좌우로 끌면 방면이 바뀐다', 30, INK, 10, rd=0)])
ex('ex-assign', '②-2', IT[1][1][0], 5, 0, 'ladtruck', I6, [('RECEO : 임무를 주는 순서', flow(['생명보호', '외부확대<br>방지', '내부확대<br>방지', '화재진압', '점검 · 조사'], 1, (1,), 32)), ('구체적으로 : 목표 · 내용 · 위치', flow([('nextfire', '목표 : 옆 공장 지키기'), ('ladtruck', '내용 : 높은 곳에서 방수'), ('hot', '위치 : A방면')], 0)), ('주고 나서 다시 본다', flow(['지휘대<br>임무지시', '특수차<br>부서공간', '선착대<br>활동 효과'], 0, (1,), 34))], '"방수해"가 아니라 %s까지 말한다' % B('어디서 무엇을 위해'), HB + ' · SOP 103 (임무부여) · 현장지휘론 p.91~92 (RECEO)',
  N('2분', 4, '''(클릭 1) "RECEO입니다. 생명보호, 외부확대방지, 내부확대방지, 화재진압, 점검·조사. 두 사람을 구한 지금은 외부확대방지가 앞에 옵니다."
(클릭 2) "임무는 목표, 내용, 위치를 구체적으로 줍니다."
(클릭 3) "주고 끝이 아닙니다. 특수차가 들어갈 자리가 있는지, 선착대 활동이 효과가 있는지 보고 다시 조정합니다."
(클릭 4) 띠를 함께 읽는다.''', '', HB + ' / ' + SOPB + ' SOP 103 p.13 (3.2) / ' + ICS + ' p.91~92'), '2분', C[1])
# --- 긴급구조현장지휘대 7개 반(2026-12-29 사용자 요청: 지휘대 역할 강조)
PLAN = '2026년 인천광역시 긴급구조대응계획'
SQ = [('board', '현장지휘', '건물배치도 · 평면도 수집', '전략 · 전술 수립, 지휘 보좌'), ('drone', '상황조사', '현장 상황파악', '상황판 · 진압작전도 작성'), ('line', '안전관리', '위험요인 파악, 통제선 설치', '투입 전 안전장비 확인'), ('medical', '구급지휘', '사상자 현황 파악', '병원 수용능력 파악'), ('staging', '자원지원', '자원대기소 선정 · 운영', '배치 · 교대 · 대기조 관리'), ('cmd', '통신지원', '무전기 확보', '무전지휘 지원'), ('tank', '급수관리', '인근 소화전 파악', '물탱크차 순환급수 관리')]
def squad():
    o = []
    for i, c in enumerate([None] + SQ):
        x, y, w, h = 96 + i % 4 * 436, 226 + i // 4 * 340, 420, 324; d = i * .1
        if not c:
            o += [S(x, y, w, h, 'rgba(240,134,58,.22)', radius=12, stroke=OR, sw=2.5, anim='rise', rd=0), T(x + 28, y + 30, 360, 44, '나', 32, ORL, 800), T(x + 28, y + 76, 370, 70, '지휘대장', 54, INK, 800), T(x + 28, y + 168, 370, 130, '판단하고 맡긴다<br>보고받고 다시 판단한다', 34, INK, 700, lh=1.45, ls=-.04)]; continue
        im, n, a, b = c
        o += [S(x, y, w, h, 'rgba(13,20,39,.95)', radius=12, stroke='rgba(255,255,255,.22)', sw=1.5, delay=d, anim='rise', rd=0), I(x, y, w, 176, crop(im), mask='round', radius=12, delay=d, anim='fade'), S(x, y + 112, w, 64, 'rgba(9,14,29,.86)', delay=d, rd=0), T(x + 22, y + 112, 380, 64, n, 40, INK, 800, delay=d, lh=1.6, ls=-.03)]
        for j, (k, s) in enumerate((('처음', a), ('계속', b))): o += [T(x + 22, y + 194 + j * 60, 64, 44, k, 27, OR if j else '#7ADCE6', 800, step=j, delay=0 if j else d, lh=44 / 27), T(x + 90, y + 194 + j * 60, 324, 44, s, 29, INK, 650, step=j, delay=(i - 1) * .06 if j else d, lh=44 / 29, ls=-.06)]
    for n, e in enumerate(e for e in o if e.get('html')): e['rk'] = -9 + n * .1
    return o
slide('squad', back(still('mtg'), .9) + head(C[1] + '　·　지표 ②-2 지휘대 임무지시', '지휘대장은 혼자 지휘하지 않는다', '긴급구조현장지휘대 · 7개 반') + squad() + band('누가 할 일인지 정해서 %s' % B('그 반에 맡긴다'), 2) + src(PLAN + ' p.20~21 · 재난안전법 시행령 제65조　·　그림: 교육용 가상 장면'),
  N('2분 30초', 2, '''"지휘대장 옆에는 지휘대가 있습니다. 여러분이 다 하려고 하면 놓칩니다."
현장지휘, 상황조사, 안전관리, 구급지휘, 자원지원, 통신지원, 급수관리. 이름을 읽고 도착하자마자 하는 일을 하나씩 짚는다.
(클릭 1) "현장이 자리를 잡으면 계속 맡을 일입니다. 급수관리는 물탱크차 순환급수가 끊기지 않게 지키는 반으로, 인천 계획에서 더한 것입니다."
묻기: "여러분 서에서는 이 일곱 가지를 누가 맡고 있습니까?" 한 사람에게 답을 듣는다.
(클릭 2) 띠를 함께 읽는다.''', '시행령 제65조의 구성은 현장지휘 · 자원지원 · 통신지원 · 안전관리 · 상황조사 · 구급지휘 여섯이고, 급수관리는 인천 계획에서 더한 반이다. 계획의 반별 임무표는 본부 지휘대 기준이며 소방서 지휘대도 같은 7개 반을 기본 구조로 한다(p.21). 화면에는 반마다 두 가지만 추렸다. 새 연도 계획이 나오면 다시 대조한다.', PLAN + ' p.20~21 / 재난 및 안전관리 기본법 시행령 제65조(시행 2026. 11. 12., 2026. 12. 29. 확인)'), '2분 30초', C[1])
WHO = [('board', '건물 평면도가 없다', '현장지휘'), ('entry', '대원들이 곧 안으로 들어간다', '안전관리'), ('workers', '작업자 2명을 구조해 나왔다', '구급지휘'), ('order', '무전기가 모자란다', '통신지원'), ('ladtruck', '방수포 물이 약해진다', '급수관리'), ('out', '진압대가 지쳐 교대해야 한다', '자원지원'), ('meeting', '회의에 쓸 상황판이 필요하다', '상황조사'), ('convoy', '본부 지휘대가 도착했다', '지휘권은 그대로')]
def whoq():
    o = []
    for i, (im, q, a) in enumerate(WHO):
        x, y, w, h = 96 + i % 2 * 872, 226 + i // 2 * 170, 856, 154; st = i // 2 + 1; d = i * .08; last = i == 7
        o += [S(x, y, w, h, 'rgba(13,20,39,.95)', radius=12, stroke='rgba(255,255,255,.22)', sw=1.5, delay=d, anim='rise', rd=0), I(x, y, 190, h, crop(im), mask='round', radius=12, delay=d, anim='fade'), S(x + 206, y, 380, h, 'rgba(0,0,0,0)', q, 34, INK, align='left', delay=d, ls=-.05), S(x + 594, y + 26, 240, h - 52, 'rgba(240,134,58,.26)' if last else 'rgba(46,196,190,.18)', a, 32 if last else 38, '#FFD9BF' if last else '#8FF0EA', 10, stroke=OR if last else TEAL, sw=2, step=st, delay=i % 2 * .35, anim='zoom', weight=800, ls=-.05)]
    for n, e in enumerate(e for e in o if e.get('html')): e['rk'] = -9 + n * .1
    return o
slide('squadq', back(still('def'), .9) + head(C[1] + '　·　지표 ②-2 지휘대 임무지시', '이 일은 누구에게 맡기겠습니까?', '오늘 현장에서') + whoq() + band('맡기고, 보고받고, %s' % B('다시 판단한다'), 5) + src(PLAN + ' p.20~23 · 상황은 강사가 만든 예　·　그림: 교육용 가상 장면'),
  N('2분 30초', 5, '''한 줄에 두 상황씩 읽고, 어느 반인지 답을 들은 뒤 클릭해 확인한다.
(클릭 1) 평면도 → 현장지휘. 진입 직전 → 안전관리: 장비를 확인하고 통제선을 친다.
(클릭 2) 구조한 작업자 → 구급지휘. 무전기 부족 → 통신지원.
(클릭 3) 물이 약해진다 → 급수관리. 교대 → 자원지원.
(클릭 4) 상황판 → 상황조사. 마지막은 함정이다. "본부 지휘대가 와도 현장지휘권은 원칙적으로 소방서 지휘대장에게 있습니다. 본부 지휘대는 조정하고 지원합니다."
(클릭 5) 띠를 함께 읽는다.''', '본부장이 현장 지휘권을 선언하면 본부가 지휘를 총괄한다(계획 p.23). 소방서장이 현장에서 직접 지휘권을 행사하면 소방서장이 지휘대장이 된다(p.21). 대응 2단계에서는 본부 지휘대가 1~2개조 범위에서 함께 대응한다(p.23).', PLAN + ' p.20~23'), '2분 30초', C[1])
scene('sc-deploy', 'area', 28, IT[1][2][0], C[1], [('위험구역', .75, .60, 60, 100, 1), ('직전대기', .463, .585, 40, 110), ('대기 1단계', .09, .20, 60, -100), ('자원대기소(대기 2단계)', .26, .22, 160, -120), ('임시의료소', .26, .80, -20, 130), ('현장지휘소', .545, .72, 50, 130)], ['차를 다 넣지 않는다', '세 겹으로 나눠 세운다'], N('2분', 2, '''하늘에서 본 전체 배치다.
(클릭 1) 위험구역부터 바깥쪽으로 이름을 읽는다. 위험구역 → 직전대기 → 대기 1단계 → 자원대기소.
(클릭 2) "온 차가 모두 들어가면 정작 필요한 차가 못 들어갑니다. 임시의료소는 구급차가 바로 나갈 수 있는 길가에 둡니다."''', VIR, HB), '2분', p=10, star=1, inds=['우선대응구역 소방력 배치', '소방력 배치 3단계', '대기단계 운영(1·2단계)', '1선 펌프, 중요탱크 지정', '소방용수 점령(2개소 이상)'])
ex('ex-deploy', '②-3', IT[1][2][0], 10, 1, 'staging', I7, [('소방력 배치 3단계　<span style="color:#7ADCE6;font-size:28px">맡는 반 : 자원지원</span>', flow([('hot', '위험구역'), ('ready', '직전대기'), ('staging', '자원대기소')], 1, (0,))), ('대기단계', flow(['1단계 : 떨어진 인접 장소<br><span style="font-size:27px;font-weight:600">출동대명 · 인원 · 위치 보고</span>', '2단계 : 자원대기소<br><span style="font-size:27px;font-weight:600">자원대기소장에게 보고</span>'], 1, (), 34)), ('물길 : 1선 펌프의 물이 끊기지 않게 한다　<span style="color:#7ADCE6;font-size:28px">맡는 반 : 급수관리</span>', flow(['소화전 2개소<br><span style="font-size:27px;font-weight:600">700~800 ℓ/분씩</span>', '중요탱크<br><span style="font-size:27px;font-weight:600">급수 맡은 물탱크차</span>', '1선 펌프<br><span style="font-size:27px;font-weight:600">관창 연결 펌프차</span>', '방수포 1대<br><span style="font-size:27px;font-weight:600">1,800 ℓ/분</span>'], 1, (1,), 34))], '%s와 중요탱크를 정하고 용수는 2개소 이상' % B('1선 펌프'), HB + ' · SOP p.12~13, 37 · 현장지휘론 p.290~295',
  N('3분 30초', 4, '''(클릭 1) "먼저 위험구역을 채우고, 그다음 직전대기, 나머지는 자원대기소입니다. 직전대기는 진입지점 가까운 안전한 곳에서 바로 들어갈 준비를 하고 기다립니다."
(클릭 2) "1단계에서는 출동대 이름, 인원, 위치를 현장지휘관에게 보고합니다. 통제단이 가동되거나 1단계가 길어지면 자원대기소를 엽니다. 그때부터는 자원대기소장에게 보고합니다."
(클릭 3) "중요탱크는 위험구역 1선 펌프의 물을 맡는 물탱크차입니다. 가까운 소화전을 점령하고 1선 펌프에 물을 이어 줍니다. 방수포 한 대가 분당 1,800리터입니다. 소화전 하나는 700에서 800리터입니다. 특수차 네 대가 함께 쏘면 7,200리터입니다. 소화전 9개에서 10개 분량입니다. 그래서 용수를 두 곳 이상 잡고 물탱크차를 돌립니다."
(클릭 4) "통상 선착대 펌프차가 1선 펌프차가 됩니다." 띠를 함께 읽는다.''', '방수량은 교재의 대략값이며 압력과 관창에 따라 다르다. 「중요탱크」는 SOP에 낱말이 없어 강사가 풀어 쓴 말이다. 같은 내용의 근거: 선착대 물탱크차는 도착 즉시 펌프차에 급수 연결하고 소화전을 점령한다(SOP 200 화재대응 공통, p.37), 1선 펌프차마다 물탱크차를 배정한다(현장지휘론 p.294). 소화전이 멀거나 없으면 물탱크차 순환보수로 바꾼다. 우선대응구역(발화층, 직상층)은 층이 있는 건물의 기준이고, 오늘 공장은 불이 번질 쪽을 우선으로 본다(강사 정리).', HB + ' / ' + SOPB + ' SOP 103 p.12~13 · p.37 (급수) / ' + ICS + ' p.290~295'), '3분 30초', C[1])
ex('ex-request', '②-4', IT[1][3][0], 5, 0, 'tank', I8, [('모자란 것을 먼저 센다', flow([('tank', '소방용수'), ('ladtruck', '특수차 · 교대 인력'), ('nextfire', '번질 옆 건물')], 0)), ('대응단계(인천 기준) : 현장지휘관이 판단해 발령한다', flow(['1단계 : 1개 소방서<br><span style="font-size:26px;font-weight:600">급격한 연소 확대<br>인명피해 (우려 포함)</span>', '2단계 : 2~4개 소방서<br><span style="font-size:26px;font-weight:600">인접구역 연소 확대<br>다수 인명피해 (우려 포함)</span>', '3단계 : 5개 이상<br><span style="font-size:26px;font-weight:600">광범위 피해 확대<br>대규모 인명피해 (우려 포함)</span>'], 0, (1,), 32, wt=1.12)), ('함께 부를 곳', flow(['경찰<br>교통 · 통제', '전기 · 가스<br>차단', '지자체<br>굴삭기 등', '통제단<br>가동 건의'], 0, (3,), 30))], '모자랄 것 같으면 %s 부른다' % B('모자라기 전에'), HB + ' · SOP 103 · 인천 긴급구조대응계획(2026) p.17',
  N('2분 30초', 4, '''(클릭 1) "앞 장에서 본 대로 물이 모자랍니다. 특수차와 교대 인력도 필요합니다."
(클릭 2) "대응단계는 현장지휘관이 발령합니다. 상황실장에게는 발령권이 없고 권고할 수 있습니다. 인천 기준으로 1단계는 소방서 한 곳, 2단계는 두 곳에서 네 곳, 3단계는 다섯 곳 이상의 힘을 모읍니다. 오늘 공장은 옆 공장으로 번지고 관할 소방서 힘만으로 모자라니 2단계를 판단할 상황입니다. 2단계가 되면 본부 지휘대가 와서 함께 조정하고 지원합니다."
(클릭 3) "유관기관도 불러야 활용할 수 있습니다. 샌드위치패널 화재는 굴삭기로 벽과 지붕을 걷어 내는 일이 많습니다. 규모가 커지면 통제단 가동을 건의합니다."
(클릭 4) 띠를 함께 읽는다.''', '발령기준은 2026년 인천광역시 긴급구조대응계획의 예시 기준이며, 실제 발령은 화재 규모와 특성을 보고 현장지휘관이 판단한다. 대응단계와 통제단 가동은 반드시 함께 가지 않는다(같은 계획 p.16). 새 연도 계획이 나오면 기준을 다시 대조한다. 오늘 상황을 2단계로 본 것과 유관기관 역할은 강사 정리다.', HB + ' / ' + SOPB + ' SOP 103 p.12 · SOP 240 p.105 (굴삭기) / 2026년 인천광역시 긴급구조대응계획 p.16~17'), '2분 30초', C[1])

# --- 5단계
slide('ph5', stcov(4, [bgv('command-v-st-bg5-a', '지휘대장이 무전기를 들고 지시한다. 뒤에 대원 두 명이 듣고 있다.')], [('np4l-b', '효율적 의사 소통 및 무전통제', 7, 0)], '배점 7점 · 행동지표 1개'), N('30초', 0, '"지금까지 한 모든 지시가 무전으로 나갔습니다. 이제 그 무전만 따로 봅니다." 아래 띠에서 지휘차가 옮겨 온 자리가 이 단계의 점수다.'), '30초', PH[4], 'zoom')
ex('ex-radio', '③-1', IT[2][0][0], 7, 0, 'cmd', I10, [('네 박자 : 복창이 있어야 전달된 것이다', flow(['호출', '응답', '송신', '복창'], 1, (3,), 42)), ('급한 순서', flow([('leave', '1 대원 안전'), ('workers', '2 구조대상자'), ('roof', '3 현장 주요요소'), ('board', '4 전략 · 계획')], 1, (0,), 28)), ('무전망을 나눈다', flow([('order', '지휘망'), ('entry', '작전망'), ('staging', '지원망')], 0))], '짧게 말하고 %s, 급한 보고는 먼저 받는다' % B('되받아 확인하고'), HB + ' · SOP 107 (무선 통신)',
  N('2분', 4, '''(클릭 1) "부르고, 대답을 듣고, 보내고, 되받습니다. 중요한 내용일수록 복명복창합니다."
(클릭 2) "무선 통신에도 우선순위가 있습니다. 대원 안전이 첫째입니다. 위험지역 대원의 긴급 보고가 오면 다른 무전을 멈춥니다."
(클릭 3) "현장이 커지면 무전망을 나눕니다. 지휘망, 작전망, 지원망입니다. 단위지휘관과 지휘대장은 지휘망으로 이야기합니다."
(클릭 4) 띠를 함께 읽는다. "그런데 무전이 안 되면 어떻게 합니까? 다음 장입니다."''', '', HB + ' / ' + SOPB + ' SOP 107 p.19~20'), '2분', C[2])
ex('ex-dead', '③-1', '무전이 안 될 때', 7, 0, 'cmd', I10[2:3], [('다른 길로 바로 잇는다', flow(['대면 · 수신호<br><span style="font-size:27px;font-weight:600">가까우면 직접</span>', '휴대전화<br><span style="font-size:27px;font-weight:600">멀면 전화로</span>', '상황실 중계<br><span style="font-size:27px;font-weight:600">필요하면 요청</span>'], 0, (), 34)), ('위험구역 대원이 대답하지 않으면', flow([('inside', '3회 불러도 응답 없음'), ('leave', '긴급탈출 상황으로 본다'), ('rit', 'RIT 투입')], 1, (1,))), ('지휘대장이 미리 해 둘 것　<span style="color:#7ADCE6;font-size:28px">맡는 반 : 통신지원</span>', flow(['통신지원요원<br>지정', '무선채널<br>따로 쓰기', '대원 혼자 판단해<br>움직이지 않게'], 0, (), 32))], '세 번 불러 대답이 없으면 %s으로 본다' % B('긴급탈출 상황'), HB + ' · SOP 107 · 109 · p.212',
  N('1분 30초', 4, '''(클릭 1) "무전이 안 되면 기다리지 않습니다. 가까우면 직접 가서 말하고, 멀면 휴대전화를 씁니다. 상황실에 중계를 부탁할 수도 있습니다."
(클릭 2) "위험구역에 들어간 출동대가 세 번 불러도 대답이 없으면 긴급탈출 상황으로 봅니다. 신속동료구조팀을 바로 넣습니다."
(클릭 3) "무전이 끊긴 대원이 혼자 판단해 움직이는 것이 가장 위험합니다. 그래서 통신을 맡을 사람과 채널을 미리 정해 둡니다."
(클릭 4) 띠를 함께 읽는다. "이제 직접 말해 보겠습니다."''', 'SOP에는 「무전 불능시 조치」라는 항목이 따로 없다. 흩어진 규정을 강사가 한 장으로 모은 것이다: 의사소통 수단(107의 1.2), 교신 불가 때 임의 판단 방지(107의 2.4), 3회 무응답(109의 1.1), 구출팀 투입(109의 1.5.2), 상황실의 무전 중계(p.212의 3.1.3).', HB + ' / ' + SOPB + ' SOP 107 p.19~20 · SOP 109 p.23 · 상황실 무선통신절차 p.212'), '1분 30초', C[2])
PR = [('지휘권 선언', ['도착', '이양받음', '지휘소 위치']), ('긴급탈출 지시', ['긴급탈출', '붕괴 징후', '전원 밖으로']), ('전략 변경', ['방어전략', '세 방면', '옆 공장']), ('초진 뒤 지시', ['초진', '2차 인명검색', '잔불정리 · 배연'])]
slide('practice', back(still('hand'), .87) + head(C[2], '짝과 함께, 무전으로 말해 본다', '2인 1조 · 5분') + sum([[S(96, 226 + i * 166, 1150, 150, 'rgba(13,20,39,.93)', radius=10, stroke='rgba(255,255,255,.2)', sw=1.5, delay=i * .12, anim='rise', rd=0), S(120, 270 + i * 166, 62, 62, OR, str(i + 1), 36, '#0B1121', 31, shape='ellipse', delay=i * .12, ls=0, rd=0), T(206, 226 + i * 166, 270, 150, a, 38, INK, 800, lh=150 / 38, delay=i * .12, ls=-.05)] + [S(474 + j * 254, 258 + i * 166, 242, 86, 'rgba(255,255,255,.12)', w_, 30, radius=8, delay=i * .12 + j * .08, ls=-.05) for j, w_ in enumerate(W_)] for i, (a, W_) in enumerate(PR)], [])
  + [S(1280, 226, 544, 648, 'rgba(13,20,39,.93)', radius=10, stroke='rgba(255,255,255,.2)', sw=1.5, rd=0), dict(id='prac', type='widget', kind='countdown', sec=300, mmss=1, look='dark', unit='남음', x=1422, y=244, w=260, h=260, at=1, anim='fade'), T(1310, 520, 484, 46, '짝의 말에서 듣는다', 32, ORL, 800, 'center')] + [T(1340, 578 + i * 68, 460, 60, '<b style="color:%s">✓</b>&nbsp; %s' % (TEAL, t), 34, INK, 700, lh=60 / 34) for i, t in enumerate(['먼저 불렀는가', '응답을 기다렸는가', '짧고 분명한가', '복창을 확인했는가'])] + band('외운 문장이 아니라 낱말을 넣은 %s로 한다' % B('내 말'), 1),
  N('5분', 1, '''두 사람씩 짝을 짓는다. 한 사람은 지휘대장, 한 사람은 출동대다.
"상황 넷을 차례로 합니다. 문장을 외우지 말고 화면의 낱말을 넣어 내 말로 하십시오."
(클릭) 5분 시계가 돈다. 2분 30초가 지나면 "역할을 바꾸십시오"라고 알린다.
돌아다니며 네 가지를 듣는다: 호출했는가, 응답을 기다렸는가, 짧고 분명한가, 복창을 확인했는가.
끝나면 한 조만 앞에서 해 보게 하고 잘된 점 하나를 짚어 준다.''', '정해진 모범 문장은 없다. 점수를 매기지 않는 연습이다. 4번은 다음 단계의 내용을 미리 말해 보는 것이다.', HB + ' — 무선교신원칙 및 절차'), '5분', C[2])

# --- 6단계
slide('ph6', stcov(5, [bgv('command-v-st-bg6-a', '불이 꺼진 공장을 지휘대장과 대원이 열화상카메라로 살피고, 두 대원이 잔불에 물을 쏜다.')], [('st-done-a', '대응조직 구축 및<br>진행상황 관리', 10, 1), ('one-b', '평가 전반에 관한 사항<br>(질의응답)', 10, 0)], '배점 20점 · 행동지표 1개 + 질의응답'), N('30초', 0, '"불길이 잡혔습니다. 여기서 서두르면 다시 위험해집니다."\n"위는 주요행동지표, 아래는 평가관의 질문에 답하는 자리입니다." 아래 띠에서 지휘차가 옮겨 온 자리가 이 단계의 점수다.'), '30초', PH[5], 'zoom')
scene('sc-under', 'cho', 45, '초진 : 보고하고 바로 지시한다', C[1], [('불길이 잡힌 구역', .60, .40, 90, -180, 1), ('무너진 구역은 밖에서', .62, .62, 60, 170), ('방수를 줄이지 않고 지켜본다', .29, .50, -40, -210)], ['상황실에 초진 보고', '2차 인명검색', '잔불정리', '배연'], N('1분 30초', 2, '''불길이 잡히고 연기가 옅어졌다.
묻기: "불길이 잡혔다. 끝난 것입니까?" 답을 듣고 넘긴다.
(클릭 1) 불길이 잡힌 구역과 무너진 구역을 나눠 짚는다.
(클릭 2) "방면이나 구역별로 초진 보고가 들어오면 상황실에 보고합니다. 그리고 세 가지를 지시합니다. 2차 인명검색, 잔불정리, 배연입니다."
"무너진 구역에는 들어가지 않습니다. 현장안전점검관이 추가 붕괴 위험을 먼저 확인합니다. 무너진 곳은 밖에서 드론과 열화상으로 찾습니다."''', '초진 뒤 지시하는 세 가지의 묶음과 순서는 강사 정리다. ' + VIR, HB + ' / ' + SOPB + ' SOP 202 p.43 (잔불정리 · 인명검색 병행)'), '1분 30초', p=10, star=1, inds=['단위지휘관 지정 및 운영', '임시의료소 운영', '초진 및 완진절차', '지속적 진행상황관리'], on=(2, 3), ask='불길이 잡혔다. 끝난 것입니까?')
# 완진 : 지휘대장이 보는 열화상 화면(예시). 카메라 자리에서 선을 뽑아 오른쪽 위에 크게
THERM = [S(884, 470, 74, 3, OR, step=2, delay=.1, anim='wipe', rd=0), S(954, 142, 482, 452, '#0D1428', radius=12, stroke=OR, sw=2, step=2, delay=.3, anim='rise', rd=0), I(964, 152, 462, 346, 'command-s-therm-a.webp', mask='round', radius=6, step=2, delay=.4, anim='fade', rd=0),
         T(972, 506, 446, 40, '열화상 화면 (예시)', 28, ORL, 700, step=2, delay=.5), T(972, 544, 446, 44, '유난히 뜨거운 곳이 없는가', 32, INK, 800, step=2, delay=.6)]
scene('sc-final', 'wan', 40, '완진 : 직접 보고 확인한다', C[1], [('지휘대장', .473, .165, 30, -88, 1), ('화재조사관', .258, .18, -20, -104)], ['완진 건의를 받는다', '열화상으로 확인한다', '특이사항이 있는지'], N('1분 30초', 2, '''지휘대장과 화재조사관이 열화상카메라를 들고 확인하러 간다.
(클릭 1) 두 사람의 역할을 짚는다. 지휘대장은 열화상카메라로 훑어보고, 화재조사관은 확인할 곳을 짚어 준다.
(클릭 2) "단위지휘관이 2차 인명검색, 잔불정리, 배연을 마치고 특이사항이 없다고 완진을 건의합니다. 지휘대장은 듣기만 하지 않고 직접 가서 봅니다."
"화면에 유난히 뜨거운 곳이 없는지 봅니다. 무너진 쪽으로는 들어가지 않습니다."''', '지휘대장과 화재조사관이 함께 확인하는 방식은 강사 정리다. 열화상 화면은 설명용 예시이며 실제 장비의 화면이 아니다. ' + VIR, HB), '1분 30초', p=10, star=1, inds=['단위지휘관 지정 및 운영', '임시의료소 운영', '초진 및 완진절차', '지속적 진행상황관리'], on=(2, 3), extra=THERM)
scene('sc-meet', 'mtg', 20, '완진 전 단위지휘관 회의', C[1], [('단위지휘관', .22, .44, -10, -150), ('지휘대장', .565, .46, 0, -170, 1), ('전술상황판', .47, .43, -170, 330), ('드론 화면', .73, .55, -10, 210)], ['방면별로 하나씩 묻는다', '모두 이상 없으면', '상황실에 완진 보고'], N('1분 30초', 2, '''지휘차 옆, 전술상황판과 드론 화면 앞에 단위지휘관이 모였다.
(클릭 1) 누가 모였는지 짚는다.
(클릭 2) "방면별로 하나씩 묻습니다. 검색은 끝났는가, 잔불은 없는가, 다친 대원은 없는가. 모두 이상이 없으면 상황실에 완진을 보고합니다."''', '이 회의는 통제단장의 「상황판단회의」와 다른 것으로, 이 교안에서 붙인 이름이다(강사 정리). ' + VIR, HB), '1분 30초', p=10, star=1, inds=['단위지휘관 지정 및 운영', '임시의료소 운영', '초진 및 완진절차', '지속적 진행상황관리'], on=(0, 2, 3))
ex('ex-org', '②-5', IT[1][4][0], 10, 1, 'board', I9, [('단위지휘관과 임시의료소　<span style="color:#7ADCE6;font-size:28px">맡는 반 : 구급지휘</span>', flow([('drone', '지리 : 방면 · 구역'), ('entry', '기능 : 배연 · 자원 · 응급'), ('medical', '다수 환자 : 임시의료소')], 0)), ('초진', flow(['초진 보고<br>(상황실로)', '2차<br>인명검색', '잔불정리', '배연', '특이사항<br>확인'], 1, (0,), 32)), ('완진', flow(['완진 건의', '지휘대장<br>현장 확인', '단위지휘관<br>회의', '완진 보고<br>(상황실로)'], 1, (3,), 32))], '초진은 끝이 아니라 %s이다' % B('확인의 시작'), HB + ' · SOP 105 · 202 · 현장지휘론 p.71 · 단계 순서는 강사 정리',
  N('3분', 4, '''(클릭 1) "단위지휘관은 두 가지로 정합니다. 방면이나 구역 같은 지리, 배연 · 자원 · 응급 같은 기능입니다. 다친 사람이 많으면 임시의료소를 엽니다."
"단위지휘관을 세운 뒤에는 개별 출동대가 아니라 단위지휘관에게 보고를 받습니다. 달성한 목표, 재난상황, 대응활동, 안전 우려, 필요한 자원입니다."
(클릭 2) "초진은 상황실 보고로 시작합니다. 그리고 2차 인명검색, 잔불정리, 배연을 지시하고 특이사항을 확인합니다."
(클릭 3) "완진 건의가 오면 직접 확인하고, 단위지휘관 회의를 거쳐 상황실에 보고합니다."
(클릭 4) "잔불을 정리하면서 화장실, 발코니, 무너진 물건 아래도 다시 찾습니다. 재발화 감시도 남깁니다."''', '초진 → 완진의 단계 순서는 이 교안에서 정리한 것이다. 평가표에는 「초진 및 완진절차」라고만 적혀 있다. 우리 본부의 절차가 따로 있으면 그것을 따른다.', HB + ' / ' + SOPB + ' SOP 105 p.15~16 · SOP 202 p.43 / ' + ICS + ' p.71'), '3분', C[1])
QA = [('왜 그 전략을 골랐습니까?', '위험과 성공 가능성으로 답한다', 'inteam'), ('왜 그때 바꿨습니까?', '전환 신호를 대며 답한다', 'roof'), ('무엇을 먼저 했습니까?', '전술 우선순위로 답한다', 'out'), ('대원은 어떻게 지켰습니까?', 'RIT · 탈출로 · 인원 점검으로 답한다', 'rit')]
slide('ex-qa', back(still('wan'), .87) + head('%s　·　지표 ⑤-1' % C[4], '질의응답 : 내가 한 판단의 까닭을 말한다', pts(10), 1250) + sum([[S(96 + i % 2 * 879, 236 + i // 2 * 326, 849, 306, 'rgba(13,20,39,.93)', radius=12, stroke='rgba(255,255,255,.2)', sw=1.5, step=i, anim='rise', rd=0), I(96 + i % 2 * 879, 236 + i // 2 * 326, 270, 306, crop(im), mask='round', radius=12, step=i, anim='fade'), T(392 + i % 2 * 879, 270 + i // 2 * 326, 540, 110, q, 42, INK, 800, step=i, lh=1.3), S(392 + i % 2 * 879, 396 + i // 2 * 326, 520, 2, 'rgba(255,255,255,.22)', step=i, rd=0), T(392 + i % 2 * 879, 414 + i // 2 * 326, 540, 100, a, 34, ORL, 700, step=i, lh=1.38, ls=-.04)] for i, (q, a, im) in enumerate(QA)], []) + band('세부지표 : 지휘통제절차 등 평가 전반 질의 %s %s' % (B('→'), B('SOP 100~113')), 4) + src(HB + ' · 질문 넷은 강사가 만든 예'),
  N('2분 30초', 4, '''훈련이 끝나면 평가관이 묻는다. 5분, 10점이다.
클릭할 때마다 질문이 하나씩 나온다. 한 사람을 지목해 답하게 한다.
질문 1 전략을 고른 까닭 (클릭) 질문 2 바꾼 까닭 (클릭) 질문 3 먼저 한 일 (클릭) 질문 4 대원 안전.
(클릭) "질문은 외울 수 없습니다. 지휘통제절차 SOP 100부터 113까지를 알고, 내가 한 판단의 까닭을 말할 수 있으면 됩니다."''', '실제 평가에 나오는 질문이 아니다. 답하는 연습을 위해 강사가 만든 예다.', MAN + ' — 질의응답은 훈련 중 확인하지 못한 역량에 대한 추가 평가 / ' + HB), '2분 30초', C[4])

# ===== 정리 =====
CUR[0] = ''
CH = [('go', '출동'), ('hand', '지휘권 인수'), ('atk', '공격전략'), ('crit', '붕괴 조짐'), ('col', '탈출'), ('def', '방어전략'), ('cho', '초진'), ('mtg', '완진')]
slide('flow', back(still('def'), .88) + head('정리', '한 현장이 여덟 장면으로 이어졌다') + sum([[I(96 + i % 4 * 438, 236 + i // 4 * 330, 414, 233, still(c), mask='round', radius=12, step=i // 4, delay=i % 4 * .16, anim='zoom'), S(96 + i % 4 * 438, 469 + i // 4 * 330, 414, 72, '#C8500F' if c in ('crit', 'col') else '#1B2B4E', '%d　%s' % (i + 1, t), 34, radius=8, step=i // 4, delay=i % 4 * .16)] for i, (c, t) in enumerate(CH)], []) + band('바뀐 것은 상황이고, 지킨 것은 %s다' % B('대원안전 다음 인명구조'), 2),
  N('2분', 2, '''그림만 보고 순서를 떠올리게 한다. "첫 장면에서 지휘대장이 한 일은 무엇이었습니까?"
출동 → 지휘권 인수 → 공격전략 → 붕괴 조짐. (클릭) 탈출 → 방어전략 → 초진 → 완진.
(클릭) "가장 중요한 순간은 네 번째와 다섯 번째 사이입니다. 거기서 전략이 바뀌었습니다."''', VIR), '2분', '정리')
QZ = [('총점 85점. 주요행동지표 하나에서 평가관 과반수가 최저점을 주었다. 합격인가?', '불합격', '70점 이상이어도<br>조건 2에 걸린다'), ('샌드위치패널 공장의 내부 온도가 500℃를 넘었다. 무엇을 하는가?', '즉시 진입 중단', '밖에서 번지는 것을<br>막는 전술로 바꾼다'), ('긴급탈출로 모두 나왔다. 지휘대장이 가장 먼저 받아야 할 보고는?', '인원 이상 유무', '단위지휘관별로<br>점검해 보고한다')]
slide('quiz', back(still('chk'), .88) + head('정리', '세 문제로 스스로 확인한다', '확인 문제') + sum([[S(96, 232 + i * 222, 1728, 204, 'rgba(13,20,39,.94)', radius=12, stroke='rgba(255,255,255,.2)', sw=1.5, delay=i * .15, anim='rise', rd=0), S(124, 300 + i * 222, 68, 68, OR, str(i + 1), 40, '#0B1121', 34, shape='ellipse', delay=i * .15, ls=0, rd=0), T(222, 270 + i * 222, 800, 130, q, 38, INK, 700, delay=i * .15, lh=1.42, ls=-.035), S(1060, 248 + i * 222, 748, 172, 'rgba(46,196,190,.16)', radius=10, stroke=TEAL, sw=2, step=i + 1, anim='wipe', rd=0), T(1084, 248 + i * 222, 340, 172, a, 42, '#8FF0EA', 800, step=i + 1, lh=172 / 42, ls=-.05), T(1430, 282 + i * 222, 370, 110, w_, 30, SUB, 600, step=i + 1, lh=1.45, ls=-.04)] for i, (q, a, w_) in enumerate(QZ)], []) + band('답하지 못한 문제가 %s이다' % B('오늘 더 볼 곳'), 4),
  N('4분', 4, '''손을 들거나 짝과 이야기하게 한 뒤 답을 연다.
(클릭) 문제 1 — 불합격. 별표 지표 하나라도 과반수 최저점이면 총점과 상관없다.
(클릭) 문제 2 — 즉시 진입 중단, 외부 연소확대 방지 전술로 전환. 덧붙여 묻기: "350도에서는?" (진입 제한, 대피 고려)
(클릭) 문제 3 — 단위지휘관별 인원 이상 유무.
(클릭) 많이 틀린 문제는 그 장으로 돌아가 한 번 더 본다.''', '이해를 확인하는 문제이며 실제 평가의 문제가 아니다.', MAN + ' — 합격기준 / ' + SOPB + ' SOP 240 p.104 · SOP 109 p.23'), '4분', '정리')
# 마지막 장: 배경 = 불을 끈 공장 앞에서 쉬는 대원들(2027-01-02 사용자 요청 「쉬는 대원들 그림은 교안 끝부분에」). 세 가지는 왼쪽에 모아 오른쪽 대원들을 가리지 않는다
def keeps(items, y=214, h=212, g=14):
    o = []
    for i, (im, a, b_, c) in enumerate(items):
        q = y + i * (h + g); o += [S(96, q, 880, h, 'rgba(13,20,39,.9)', radius=12, stroke='rgba(255,255,255,.2)', sw=1.5, anim='rise', delay=i * .15, rd=0), I(96, q, 272, h, crop(im), mask='round', radius=12, anim='fade', delay=i * .15 + .1), S(392, q + 21, 50, 50, OR, str(i + 1), 30, '#0B1121', 25, shape='ellipse', delay=i * .15 + .15, ls=0), T(458, q + 16, 500, 60, a, 42, INK, 800, delay=i * .15 + .2), T(392, q + 80, 570, 84, b_, 29, SUB, 600, delay=i * .15 + .25, lh=1.36), T(392, q + h - 47, 570, 38, c, 27, ORL, 700, delay=i * .15 + .3)]
    return o
slide('keep3', [I(0, 0, 1920, 1080, 'command-rest-e.webp', alt='불을 끈 공장 앞. 창과 처마에 그을음이 남았고, 펌프차 옆에서 대원 네 명이 헬멧과 공기호흡기를 내려놓고 물을 마시며 쉰다. 얼굴과 방화복 군데군데 그을음이 묻었다. 구조대원 두 명은 수관을 감고, 지휘대장이 지휘차 옆에서 살핀다.',
    fx=[dict(t='smoke', x=x, y=y, r=r, a=.26, s=.5, d=d) for x, y, r, d in ((81.8, 17.5, 2.6, 0), (87.6, 17, 2.8, 1.4), (94.3, 16, 2.6, .7))] + bc(65.8, 37.3, 0) + bc(68.2, 40.2, .62) + bc(56.8, 80.3, .31) + bc(58.8, 82, .93)), sh_, I(0, 0, 1920, 250, 'firstin-shade-top.png', fit='fill')] + head('정리', '오늘 가져갈 세 가지') + keeps([('order', '말로 보여 준다', '속으로 한 판단은 보이지 않는다<br>말해야 평가된다', '호출 · 응답 · 송신 · 복창'), ('fall', '바꿀 때를 안다', '신호가 보이면 망설이지 않고<br>전략을 바꾸고 전파한다', '공격에서 방어로'), ('roll', '모두 데리고 나온다', '나올 길을 만들고 들여보내고<br>나오면 센다', 'RIT · 긴급탈출 · 인원 점검')])
  + [dict(e, y=e['y'] - 12, w=812 if e['type'] == 'shape' else e['w'] if e['w'] < 200 else 676, **({} if e['type'] == 'shape' or e['w'] < 200 else dict(fs=31, lh=82 / 31, ls=-.035, x=220))) for e in band('70점 이상, 그리고 별표 다섯에 %s' % B('과반수 최저점 없이'), 1)] + src(MAN + ' (합격기준) · 그림: 교육용 가상 장면'),
  N('3분', 1, '''"세 가지만 가져가십시오."
하나, 말로 보여 준다. 둘, 바꿀 때를 안다. 셋, 모두 데리고 나온다.
(클릭) 합격 조건을 다시 읽는다.
질문을 받고 마친다.''', '', MAN + ' — 합격기준'), '3분', '정리')
for k_ in range(1, 6):      # 2~6단계 표지도 15쪽 지도에서 그 단계 그림 속으로 들어가며 연다. 지나온 단계에는 「완료」(2027-01-02 사용자 요청)
    s_ = next(s for s in SL if s['id'] == 'ph%d' % (k_ + 1)); s_['els'] = dive(k_, s_['els']); s_['tr'] = 'fade'
