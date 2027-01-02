# -*- coding: utf-8 -*-
"""「실기평가표 해설 (선착대장)」 TAESTEP 교안을 만든다.

    python3 tools/firstin-deck/gen.py

다시 돌리면 교안 파일을 새로 쓴다 — 웹 편집기에서 고친 내용이 사라지므로 돌리기 전에 사용자에게 묻는다.
근거: 선착대장 실기평가표 해설집 · 현장지휘관 자격인증 운영매뉴얼(2026. 12. 30. 시행) · 현장지휘론(중앙소방학교).
"""
import json, math, os, datetime, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HERE = os.path.dirname(os.path.abspath(__file__))
NAME = '실기평가표 해설 (선착대장)'
MOVE = True   # 미니어처 조각이 움직이는 장면(출동 · 도착)
OUT = os.path.join(ROOT, 'taestep', 'decks', NAME + '.json')

BG, INK, SUB, MUTE, LINE = '#F3F5F9', '#12233D', '#44546B', '#8791A3', '#D5DBE5'
OR, ORL, TEAL, RED, BLU, GRN, CARD = '#E8590C', '#FFF0E4', '#0B7A86', '#D9342B', '#1F5FBF', '#2B8A3E', '#FFFFFF'

import dia as DIA

_n = [0]


def _id(p='e'):
    _n[0] += 1
    return '%s%04d' % (p, _n[0])


def T(x, y, w, h, html, fs=28, color=INK, weight=600, align='left', **k):
    e = {'id': _id('t'), 'type': 'text', 'x': x, 'y': y, 'w': w, 'h': h, 'html': html, 'fs': fs, 'color': color,
         'weight': weight, 'align': align, 'lh': k.pop('lh', 1.35), 'anim': k.pop('anim', 'rise')}
    e.update(k)
    return e


def S(x, y, w, h, fill, html='', fs=28, color='#FFFFFF', shape='round', radius=14, **k):
    e = {'id': _id('s'), 'type': 'shape', 'x': x, 'y': y, 'w': w, 'h': h, 'shape': shape, 'fill': fill, 'html': html,
         'fs': fs, 'color': color, 'radius': radius, 'weight': k.pop('weight', 800), 'align': k.pop('align', 'center'),
         'anim': k.pop('anim', 'rise')}
    e.update(k)
    return e


def W(shot, **k):
    e = {'id': _id('w'), 'type': 'widget', 'kind': 'firstin3d', 'shot': shot, 'x': 0, 'y': 0, 'w': 1920, 'h': 1080, 'anim': 'none'}
    e.update(k)
    return e


def slide(sid, els, notes, time='', section='', bg=None, tr=None):
    s = {'id': sid, 'layout': 'free', 'bare': True, 'bg': bg or {'fill': BG, 'off': True}, 'els': els, 'notes': notes}
    if time: s['time'] = time
    if section: s['section'] = section
    if not tr and (sid.startswith(('sc-', 'ex-')) or sid == 'scenario'): tr = 'fade'   # 3부: 같은 카메라의 그림이 끊기지 않고 겹쳐 넘어가게
    if tr: s['tr'] = tr
    return s


def orbit_bg():
    """구분 장 오른쪽에 천천히 도는 3D 현장 + 왼쪽 글 자리 가림막."""
    return [W('orbit', cx=1520, cy=600)]


def head(kicker, title, right=''):
    els = [T(96, 52, 1100, 44, kicker, 30, OR, 800, ls=0.03, anim='fade'),
           T(96, 98, 1500, 80, title, 54, INK, 800, lh=1.2, ls=-0.02, anim='flap'),
           S(96, 186, 72, 6, OR, shape='rect', radius=0, anim='wipe', delay=0.15)]
    if right:
        els.append(T(1224, 66, 600, 60, right, 32, SUB, 700, 'right', anim='fade'))
    return els


def lhead(kicker, title, name, city=False):
    """왼쪽 글 + 오른쪽 전면 현장 그림 장의 머리(제목은 왼쪽 780 폭 안에서 줄바꿈)"""
    return (bleed(name, (56, 32, 840, 1016)) if city else [plate(name, kb='zoom-in')]) + [
            T(96, 52, 780, 44, kicker, 30, OR, 800, ls=0.03, anim='fade'),
            T(96, 98, 780, 130, title, 46, INK, 800, lh=1.25, ls=-0.02, anim='flap'),
            S(96, 186, 72, 6, OR, shape='rect', radius=0, anim='wipe', delay=0.15)]


def ftag(x, y, text, col=None, w=None, **k):
    """전면 그림 위 꼬리표 — x · y = 그림 속 가리킬 곳(%)"""
    k.pop('anim', None)
    return tagat(19.2 * x, 10.8 * y, text, col or TEAL, clamp=False, **k)


def lband(html, step, y, h=110):
    return S(96, y, 760, h, INK, html, 28, '#FFFFFF', radius=14, step=step, lh=1.4, anim='wipe')


def band(html, step, y=930):
    return S(96, y, 1728, 84, INK, html, 38, '#FFFFFF', radius=14, step=step, anim='wipe')


# 「—」 대신 쓰는 이음 표시(2026-12-27 사용자 요청): 주황 알약 속 화살표 · 느낌표
ARW = '⟶'      # 만든 뒤 arrows() 가 그림 화살표(s-arrow-a.svg)로 바꾼다 — 앞뒤를 띄우고 글과 따로 놓는다(2026-12-27 사용자 요청 「화살표 좀 더 퀄리티 높은 걸로」)
def arrows(els):
    from PIL import ImageFont
    out = []
    for e in els:
        if ' — ' in str(e.get('html')) and '출처' not in e['html']: e = dict(e, html=e['html'].replace(' — ', ' <span style="color:#FFA45C;font-weight:900">›</span> '))      # 이름표 · 제목에 남은 줄표도 같은 뜻의 주황 꺾쇠로(2026-12-27 — 쪽마다 「—」를 고쳐 달라고 하셔서 한 번에)
        if e.get('type') != 'text' or ARW not in str(e.get('html')): out.append(e); continue
        F = ImageFont.truetype(os.path.join(HERE, '../../.claude/skills/bookforge/assets/fonts/Pretendard-ExtraBold.ttf'), e['fs']); a, b = [q.strip() for q in e['html'].split(ARW)]
        w = round(F.getlength(re.sub(r'<[^>]+>', '', a)) * .99) + 6; aw, ah = round(e['fs'] * 2.05), round(e['fs'] * 1.104); st = e.get('step'); k = dict(step=st) if st else {}
        if e.get('align') == 'center': wb = F.getlength(re.sub(r'<[^>]+>', '', b)) * .99 + 12; x0 = e['x'] + (e['w'] - w - aw - 30 - wb) / 2; e = dict(e, x=round(x0, 1), w=round(w + aw + 30 + wb + 24, 1), align='left')      # 가운데 글: 화살표까지 한 덩어리로 가운데에
        out += [dict(e, html=a, w=w + 12), dict(id=e['id'] + 'a', type='image', x=e['x'] + w + 8, y=e['y'] + (e['h'] - ah) / 2, w=aw, h=ah, src='media/firstin-s-arrow-a.svg', fit='fill', radius=0, anim='left', delay=round(e.get('delay', 0) + .35, 2), rd=0, **k), dict(e, html=b, x=e['x'] + w + aw + 30, w=e['w'] - w - aw - 30, id=e['id'] + 'b', delay=round(e.get('delay', 0) + .5, 2))]
    return out
def iso(name, x, y, w, h, **k): return dict(img('s-key-say.webp', x, y, w, h, **k), src='media/iso/' + name)
def tidy(e, x0, y0, r0, x1, y1, r1, hold, fly, out=False, delay=0):
    """흩어져 떠다니다가 제자리로(engine tidyRun). out = 들어가며 사라진다"""
    cx, cy = e['x'] + e['w'] / 2, e['y'] + e['h'] / 2
    e.update(anim='path', path='M %.0f %.0f L %.0f %.0f' % (cx + x1, cy + y1, cx + .5, cy), tidy=' '.join('%g' % v for v in (x0, y0, r0, x1, y1, r1, hold, fly)) + (' out' if out else ''), delay=delay, dur=hold + fly); return e


def src(html, y=1026):
    return T(96, y, 1728, 36, html, 24, MUTE, 500, anim='fade')


# ───────────────────────── 평가표 자료 ─────────────────────────
GROUPS = [(1, '출동중 상황관리', 7), (2, '지휘권 확립', 20), (3, '대응활동', 49), (4, '의사소통, 지휘권 이양', 14), (5, '질의응답', 10)]
CIRC = '①②③④⑤'
GCOL = ['#5C7CA8', '#0B7A86', '#E8590C', '#7A5AC2', '#55627A']

IND = [
    dict(g=1, n=1, name='출동중 정보수집 및 전파', pt=7, star=0, shot='enroute',
         sub=['상황실, 지령서 등 정보수집', '구조대상자 및 위험요인 등 중요정보 전파']      # 세부지표는 표준해설서의 문구 그대로 쓴다(2026-12-28 검사 대비 — 줄이거나 바꾸지 않는다)
         ,
         cards=[('단계마다 모을 정보가 다르다', '출동지령: 재난유형 · 규모 · 인명피해<br>출동 중: 신고자 추가정보 · 날씨 · 시간대 · 대상물 정보'),
                ('대상물 정보는 미리 본다', '119현장지원시스템 등으로 건물 정보를 확인하고, 모자란 것은 상황실에 다시 묻는다.'),
                ('중요정보는 모두에게', '구조대상자 · 위험요인은 함께 출동하는 대 전체가 알도록 무전으로 전파한다.')],
         band='도착하기 전에, 지휘는 이미 시작된다', src='현장지휘론 p.273~274 (선착대장이 출동단계별로 수집할 정보)',
         say='"사이렌이 울리는 순간부터 평가는 시작됩니다. 출동 중에 무엇을 묻고, 누구에게 알리는지를 봅니다."'),
    dict(g=2, n=1, name='지휘권 선언', pt=5, star=0, shot='declare',
         sub=['도착 즉시 지휘권 선언'],
         cards=[('도착 즉시', '현장에 닿는 순간 도착 보고와 함께 지휘권을 선언한다. 늦어지면 지휘 공백이 생긴다.'),
                ('1차 보고 가운데 지휘권 선언 네 가지', '출동대 명칭 · 지휘권 장악 · 지휘관 신원 · 지휘소 위치를 함께 알린다.'),
                ('지휘 위치를 잡는다', '지휘권 확립 = 적절한 지휘 위치 + 지휘 선언.')],
         band='지휘권 선언 = "지금부터 내가 지휘한다"를 모두가 듣게 하는 것', src='현장지휘론 p.80 (1차 보고 내용) · p.198 (지휘권 확립) · p.272 (선착대장의 역할)',
         say='"차에서 내리면서 가장 먼저 할 말입니다. 누가 지휘하는지 모두가 알아야 다음 지시가 먹힙니다."'),
    dict(g=2, n=2, name='최초 상황평가 및 보고', pt=10, star=1, shot='sizeup',
         sub=['화재현장주요요소 활용 상황평가', '방면지정(예시: A·B·C·D)', '지휘형태(고정, 이동, 전진)'],
         cards=[('화재현장 주요요소 8가지로 본다', '건물 · 용도 · 배치 · 구조대상자 · 화재 · 자원 · 대응활동 · 날씨'),
                ('방면을 지정한다', 'A · B · C · D — 모든 출동대가 같은 이름으로 위치를 말하게 한다.'),
                ('지휘형태를 알린다 — 고정지휘 우선', '고정 · 이동 · 전진(임무병행) 가운데 정한다. 규모가 크고 복잡하면 처음부터 고정지휘. 전진지휘로 3~4분 안에 해결되지 않으면 고정지휘로 바꾼다.')],
         band='주요요소로 보고, 방면으로 말하고, 지휘형태를 알린다', src='현장지휘론 p.278~281 (지휘형태) · p.286~287 (지휘소 위치) · p.299~301 (화재현장 주요요소) · SOP 101 (지휘형태 선택)',
         say='"주요행동지표입니다. 본 것을 순서 있게 말하는지 봅니다. 주요요소 8가지를 다 외우라는 것이 아니라, 빠뜨리지 않는 틀로 쓰라는 것입니다."'),
    dict(g=2, n=3, name='상황평가에 따른 전략 결정', pt=5, star=0, shot='strategy',
         sub=['전략 결정(공격, 방어, 병행)', '상황변화에 따른 전략, 전술의 적절한 전환'],
         cards=[('전략을 정하고 선언한다', '공격 · 방어 · 병행 가운데 정해 모든 출동대에 알린다. 병행은 공격과 방어를 동시에 쓰는 전략이다.'),
                ('공격 → 방어, 전환 신호 5가지', '화세 확대 · 붕괴 징후 · 연소 형태 급변 · 급수 제약 · 대원 위험 요인'),
                ('전환할 때 먼저 할 일', '대원 안전 확보와 상황 전파가 최우선. 내부 대원은 밖으로 철수, 낙오가 없게 관리한다.')],
         band='전략은 한 번 정하고 끝이 아니다⟶상황이 바뀌면 바꾼다', src='현장지휘론 p.303~304 (전략 선정 · 공격전략에서 방어전략으로 변경) · SOP 106 (병행전략)',
         say='"공격인지 방어인지 말로 선언해야 점수가 됩니다. 그리고 바꿀 줄 아는지를 봅니다."'),
    dict(g=3, n=1, name='전술 우선순위 관리 및 대응', pt=10, star=1, shot='priority',
         sub=['전술 우선순위에 따른 대응<br>(대원안전 – 인명구조 – 재산보호 – 사고안정화 – 환경보호)'],
         cards=[('우선순위 5가지', '대원안전 → 인명구조 → 재산보호 → 사고안정화 → 환경보호'),
                ('자원이 모자랄 때의 기준', '무엇을 먼저 할지 이 순서로 정한다. 대원안전은 언제나 맨 앞이다.'),
                ('관리한다 = 계속 확인한다', '대응이 우선순위대로 가고 있는지 보고, 어긋나면 조정한다.')],
         band='순서가 곧 판단이다⟶대원안전, 인명구조, 그다음이 불', src='순서 = 평가표 표준해설서 · 현장지휘론 p.305 (전술적 우선순위 — 나눈 방식이 평가표와 다름)',
         say='"주요행동지표입니다. 불부터 끄라고 지시하면 순서가 틀린 것입니다. 대원안전과 인명구조를 먼저 말하는지 봅니다."'),
    dict(g=3, n=2, name='소방력 배치 및 급수체계 운영', pt=7, star=0, shot='deploy',
         sub=['우선대응구역(발화층, 직상층) 소방력 배치', '소방력 배치 3단계<br>(위험구역 – 직전대기 – 자원대기소)', '대기단계 운영(1·2단계)',
              '1선 펌프, 중요탱크 지정', '소방용수 점령 및 급수체계 확립'],
         cards=[('우선대응구역 → 3단계 배치', '발화층 · 직상층에 먼저. 그다음 위험구역 – 직전대기 – 자원대기소로 나눠 세운다.'),
                ('대기단계', '1단계: 현장 100여 m 앞에서 출동대 명칭 · 인원 · 도착 위치를 보고하고 대기<br>2단계: 자원대기소장에게 보고하고 대기'),
                ('물길을 잇는다', '1선 펌프 · 중요탱크 지정, 소방용수 점령.<br>방수량: 40 mm 약 300 ℓ/분 · 65 mm 약 600 ℓ/분 / 소화전 약 700~800 ℓ/분')],
         band='온 차가 다 들어가지 않는다⟶구역을 나누고 물길을 잇는다', src='현장지휘론 p.275~277 (임무대기) · p.290~293 (3단계 배치 · 차량 배치) · p.294~295 (소방용수) · SOP 103 (대기단계)',
         say='"세부지표가 다섯 개로 가장 많은 지표입니다. 차를 어디에 세우고, 누가 기다리고, 물이 어디서 오는지를 말로 정리합니다."'),
    dict(g=3, n=3, name='출동대 임무 지시 및 진행상황 관리', pt=10, star=1, shot='assign',
         sub=['RECEO 기준 구체적 임무지시(조정)<br>(생명보호 – 외부확대방지 – 내부확대방지 – 화재진압 – 점검·조사)', '출동대 대응활동 유효성 평가 및 조정'],
         cards=[('RECEO — 임무를 주는 순서', '생명보호 → 외부확대방지 → 내부확대방지 → 화재진압 → 점검 · 조사'),
                ('임무에는 네 가지를 담는다', '목표 · 위치 · 수행 임무 · 단위지휘관(지정했다면)'),
                ('시키고 끝이 아니다', '지시한 임무가 효과가 있는지 평가하고, 없으면 조정한다.')],
         band='누가 · 어디서 · 무엇을⟶그리고 되고 있는지 확인한다', src='현장지휘론 p.43 (RECEO) · p.275~277 (임무 부여)',
         say='"주요행동지표입니다. 지시만 하고 결과를 묻지 않으면 절반만 한 것입니다."'),
    dict(g=3, n=4, name='추가 자원(소방력 · 유관기관) 요청', pt=5, star=0, shot='request',
         sub=['추가소방력·유관기관 지원요청 및 활용', '필요 시 대응단계 발령 및 통제단 가동 건의'],
         cards=[('모자라면 일찍 요청한다', '추가 소방력 판단은 선착대장의 역할이다. 요청한 자원이 도착하기까지 시간이 걸린다.'),
                ('유관기관도 자원이다', '현장에 필요한 유관기관을 상황실을 통해 요청한다.'),
                ('단계 발령은 건의한다', '필요하면 대응단계 발령과 통제단 가동을 건의한다. 대응단계는 차례대로가 아니라 알맞은 단계를 바로 요청한다.<br>인천 기준: 1단계 소방서 1개 · 2단계 2~4개 · 3단계 5개 이상')],
         band='요청은 빠를수록 좋다⟶판단의 근거를 붙여 말한다', src='현장지휘론 p.272 (추가 소방력 판단 · 대응단계 요청) · 인천 긴급구조대응계획(2026) p.17 (발령기준)',
         say='"무엇이 모자란지, 왜 필요한지를 붙여 요청하는지 봅니다."'),
    dict(g=3, n=5, name='위험성 평가 및 조치', pt=7, star=0, shot='risk',
         sub=['지속적인 위험성 평가(내부, 외부) 및 대응', '진입 금지 명령권 확행'],
         cards=[('내부와 외부를 함께 본다', '내부: 급격한 연소 확대 · 붕괴 징후<br>외부: 낙하물 · 전기 · 가스'),
                ('상황이 바뀔 때마다, 이 기준으로 다시 본다', '구조 가능한 구조대상자가 있으면 상당한 위험을, 보호할 재산이 있으면 약간의 위험을 감수한다.<br>생존 가능성이 희박하거나 보호할 가치가 없으면 감수하지 않는다.'),
                ('진입 금지 명령권', '지휘관의 진입 명령 없이는 내부 진입 금지. 진입 명령은 무전으로 한다.')],
         band='위험은 찾는 사람에게만 보인다⟶보이면 막는다', src='현장지휘론 p.302 (위험을 감수하는 기준) · SOP 102 (진입 금지 명령권) · 내부 · 외부 다섯 가지는 강사 정리',
         say='"위험을 말로 짚고, 금지 명령까지 내리는지를 봅니다."'),
    dict(g=3, n=6, name='인명구조 적절성 및 대원 안전관리', pt=10, star=1, shot='safety',
         sub=['구조대상자 정보 공유 및 전파', '대원 비상탈출로 확보 및 RIT 운영', '대원 안전 및 긴급탈출절차 준수'],
         cards=[('구조대상자 정보는 모든 출동대가 안다', '위치 · 인원 · 상태를 공유하고 전파한다.'),
                ('들어가기 전에 나올 길부터', '비상탈출로를 확보하고 신속동료구조팀(RIT)을 둔다.'),
                ('긴급탈출 절차', '"긴급탈출" — 고립된 대원은 3회 송신, 지휘관은 5회 전파.<br>사이렌 5초 취명 다섯 번, 3초 간격.<br>1차 전파 뒤 2분 안에 2차 전파, 2차 뒤 5분 안에 인원점검.')],
         band='구조도, 탈출도⟶미리 정해 둔 절차대로', src='SOP 109 (대원 3회) · 현장지휘론 p.313~314 (지휘관 5회 · 사이렌 · 2분 · 5분)',
         say='"마지막 주요행동지표입니다. 돌발 상황이 여기서 자주 주어집니다. 긴급탈출 절차를 숫자까지 말할 수 있어야 합니다."'),
    dict(g=4, n=1, name='효율적 의사 소통 및 무전통제', pt=7, star=0, shot='radio',
         sub=['무선교신원칙(간결, 명확 등) 및 절차 준수<br>(호출 – 응답 – 송신 – 복창)', '무전 통제 및 불능시 조치', '우선순위보고 조치'],
         cards=[('간결 · 명확, 그리고 네 박자', '호출 → 응답 → 송신 → 복창. 복창이 있어야 전달된 것이다.'),
                ('무전을 통제한다', '불필요한 교신을 막고, 무전이 안 되면 대면 · 휴대전화 · 상황실 중계로 잇는다.'),
                ('우선순위보고는 끼어들 수 있다', '위험지역 대원의 긴급 보고는 일반 무전보다 먼저.<br>지휘선을 건너 지휘관에게 직접 보고한다.')],
         band='짧게 말하고, 되받아 확인하고, 급한 보고는 먼저 받는다', src='현장지휘론 p.81 · p.310~312 (무선통신) · p.313 (우선순위보고) · SOP 107 · p.212 (불능 시)',
         say='"지금까지의 모든 지표가 무전으로 드러납니다. 평가관은 무전 음성으로 행동을 관찰합니다."'),
    dict(g=4, n=2, name='지휘권 이양', pt=7, star=0, shot='handover',
         sub=['지휘권 이양 절차 준수<br>(구조대상자, 화재상황, 대응 활동 및 추가 소방력 현황, 위험요소 등)'],
         cards=[('이양의 3원칙', '가능한 대면으로, 인수인계 브리핑을 하고,<br>적절한 시점에 모든 구성원에게 알린다.'),
                ('브리핑에 담을 네 가지', '구조대상자 · 화재상황 · 대응활동 및 추가 소방력 현황 · 위험요소'),
                ('공백이 없게', '상급 지휘관이 도착하는 즉시 이양을 준비한다. 인수하지 않은 상급 지휘관은 지휘에 개입하지 않는다.')],
         band='넘겨줄 때까지가 선착대장의 지휘다', src='현장지휘론 p.199~200 (이양의 3원칙 · 지휘권 공백 방지) · p.201~203 (이양 5단계)',
         say='"잘 지휘하고도 넘겨줄 때 빠뜨리면 점수를 잃습니다. 네 가지를 순서대로 말합니다."'),
    dict(g=5, n=1, name='평가 전반에 관한 사항', pt=10, star=0, shot='qa',
         sub=['지휘통제절차 등 평가 전반 질의'],
         cards=[('무엇을 묻는가', '지휘통제절차 등 평가 전반에 관한 사항.'),
                ('왜 묻는가', '가상(VR) 현장지휘에서 확인하지 못한 역량을 질문으로 다시 평가한다(5분).'),
                ('어떻게 답하는가(강사 의견)', '결론 먼저, 내가 그렇게 판단한 근거를 절차 용어로 짧게.')],
         band='확인되지 않은 역량을 보여 주는 5분 · 10점', src='현장지휘관 자격인증제 운영매뉴얼(2026. 12. 30. 시행) — 선착대장 자격인증 평가방법',
         say='"질의응답은 덤이 아니라 10점짜리 지표입니다. 현장지휘 때 빠뜨린 것을 여기서 다시 묻습니다."'),
]
assert sum(i['pt'] for i in IND) == 100 and len(IND) == 13 and sum(i['star'] for i in IND) == 4
for g, _, pt in GROUPS:
    assert sum(i['pt'] for i in IND if i['g'] == g) == pt
# 클릭마다 오른쪽 판에 뜨는 핵심 단어(2026-12-25 사용자 요청 "무전 예시는 빼고 제일 중요한 단어들만" — 문장을 외우지 않고 단어를 넣어 자기 말로 하게)
#   (밝혀 줄 세부지표 번호, 묶음 이름, 단어들)
KEY = dict(
    enroute=[(0, '정보수집', ['신고 내용', '구조대상자 여부', '건물 정보']), (1, '중요정보 전파', ['3층 화재', '4층 구조대상자', '좁은 진입로'])],
    declare=[(0, '도착 보고 + 선언', ['현장 도착', '지휘권 선언', '지휘관 신원', '지휘소 위치'])],
    sizeup=[(0, '상황평가', ['3층 화염 · 연기', '4층 구조대상자', '연소 확대 우려']), (1, '방면 지정', ['A방면 = 주출입구', '시계 방향 B · C · D']), (2, '지휘형태', ['고정지휘', '지휘 위치'])],
    strategy=[(0, '전략 결정', ['공격전략', '진입 위치', '진입 인원']), (None, '올바른 진입', ['문 옆 · 낮은 자세', '위쪽 연기에 방수', '가라앉으면 진입']), (None, '백드래프트', ['산소가 모자란 방', '공기가 빨려 든다', '폭발 · 대원 부상']), (None, '동료 구조', ['긴급탈출 3회', 'RIT 투입', '엄호 방수']), (1, '전략 전환', ['방어 전환', '대원 철수', '상황 전파'])],
    priority=[(0, '① 대원안전', ['2인 1조', '안전장비 확인', '진입 인원']), (0, '② 인명구조', ['구조 최우선', '4층 검색']), (0, '③ 재산보호 → 안정화', ['화점 진압', '잔불 정리'])],
    deploy=[(0, '우선대응구역', ['발화층 3층', '직상층 4층']), (1, '배치 3단계', ['위험구역', '직전대기', '자원대기소']), (2, '대기 1단계', ['출동대 명칭', '도착 위치', '임무 대기']),
            (3, '차량 임무', ['1선 펌프', '중요탱크']), (4, '급수체계', ['소화전 점령', '소화전 → 중요탱크', '중요탱크 → 1선 펌프']), (4, '물을 쓰는 곳', ['1선 펌프 → 관창', '2인 1조로 관창 잡기', '문 앞에서 진입 대기'])],
    assign=[(0, '임무 지시', ['누가', '어디서 — D방면', '무엇을 — 연소확대 방지']), (1, '유효성 평가', ['효과 확인', '임무 조정'])],
    request=[(0, '추가 자원', ['추가 구조대 · 구급대', '사다리차', '전기 · 가스 차단']), (1, '건의', ['대응단계 발령', '통제단 가동'])],
    risk=[(0, '계속 살핀다', ['옥상 확인', '구조대상자 추가 발견']), (0, '외부 · 내부 위험', ['낙하물', '급격한 연소 확대']), (0, '돌발 — 위험이 겹친다', ['위험한 위치', '번질 방향', '의료소 안전']), (0, '선택과 이유', ['무엇이 먼저인가', '무엇을 감수하는가']), (1, '명령', ['진입 금지', '금지 위치', '복창 확인'])],
    safety=[(0, '정보 공유', ['구조대상자 2명', '4층 창가 · 옥상']), (1, '나올 길 확보', ['비상탈출로', '복식사다리', 'RIT 대기']), (2, '긴급탈출', ['대원 3회 · 지휘관 5회', '사이렌 5초', '인원점검'])],
    radio=[(0, '교신 네 박자', ['호출', '응답', '송신', '복창']), (1, '무전 통제', ['지휘관 중심', '불능 시 조치']), (2, '긴급 보고', ['우선순위보고', '위치 · 인원'])],
    handover=[(0, '이양 준비', ['지휘팀장 도착', '대면']), (0, '브리핑 네 가지', ['구조대상자', '화재상황', '대응활동 · 소방력', '위험요소']), (0, '모두에게 알림', ['지휘권 인수', '전 대원 전파'])],
    qa=[(0, '답하는 순서(강사 의견)', ['결론 먼저', '판단 근거', '절차 용어'])])
# 클릭마다 판 가운데에 뜨는 그림(2026-12-28 — 21쪽에만 그림이 있고 나머지 장면 쪽은 가운데가 비어 있던 것을 통일). 해설 쪽 큰 그림(s-dx-…)을 함께 쓴다
KPIC = {'enroute': ['say-iba', 'fire-ia'], 'declare': ['say-iba'], 'sizeup': ['size-jba', 'sideA-ia', 'do-iba'], 'strategy': ['act-ia', 'enter-d', 'bdraft-e', 'rescue-e', 'def-ia'], 'priority': ['crew-ha', 'resc-ia', 'act-ia'],
        'deploy': ['cut-ia', 'door-ib', 'near-ia', 'pump-iba', 'hyd-ga', 'pcrew-jba'], 'assign': ['do-wa', 'adj-wa'], 'request': ['amb-jba', 'ctl-la'], 'risk': ['two-jba', 'fall-ja', 'ev-ia', '', 'do-iba'],
        'risk-a': ['ev-ia', 'do-iba'], 'risk-b': ['', '', 'vic-ia', 'do-iba'], 'safety': ['vic-jba', 'rit-kba', 'all-ha'], 'radio': ['sayh-ha', 'dead-wn', 'urgent-wa'], 'handover': ['pass-wn', 'mon-iba', 'all-ha'], 'qa': ['']}
CLICKS = dict(enroute=2, declare=1, sizeup=3, strategy=5, priority=3, deploy=6, assign=2, request=2, risk=5, safety=3, radio=3, handover=3, qa=1)
for i in IND:
    i['keys'] = KEY[i['shot']]
    assert len(i['keys']) == CLICKS[i['shot']], i['name']


def code(i):
    return '%s-%d' % (CIRC[i['g'] - 1], i['n'])


# ───────────────────────── 오른쪽 실기평가표 판(지금 지표 하나만 — 2026-12-25 사용자 요청) ─────────────────────────
NAVY = 'rgba(11,17,33,.90)'
PXL, PWD = 1456, 440


def panel(i):
    X, Wd = PXL, PWD
    L, tw = X + 28, Wd - 52
    out = [S(X, 24, Wd, 1032, NAVY, shape='round', radius=14, stroke='rgba(255,255,255,.16)', sw=2, anim='none'),
           T(L, 42, tw, 36, '%s %s' % (CIRC[i['g'] - 1], GROUPS[i['g'] - 1][1]), 26, '#C3CEE2', 700, ls=-0.03, anim='none')]
    nm = i['name']
    nl = lines_(nm, 39, tw, -.03, 'ExtraBold')
    out.append(T(L, 82, tw, nl * 52 + 6, nm, 39, '#FFFFFF', 800, lh=1.32, ls=-0.03, anim='none'))
    y = 82 + nl * 52 + 12
    if i['star']:
        out.append(S(L, y, 232, 46, OR, '★ 주요행동지표', 28, '#FFFFFF', radius=8, anim='none'))
    out.append(T(L + (248 if i['star'] else 0), y - 1, 130, 50, '<b style="font-size:42px">%d</b>점' % i['pt'], 28, '#FFB98A', 700, lh=1.1, anim='none'))
    y += 66
    out.append(S(L, y, tw, 2, 'rgba(255,255,255,.20)', shape='rect', radius=0, anim='none'))
    y += 16
    out.append(T(L, y, tw, 34, '세부지표', 27, '#7ADCE6', 800, anim='none'))
    y += 42
    nk = max(len(q[2]) for q in i['keys']); y00 = y      # 자리가 되는 만큼 크게(30 → 27)
    for sf in (31, 30, 29, 28, 27, 26):
        subs = []; y = y00; lh_ = round(sf * 1.36)
        for sb in i['sub']:
            tx = sb.replace('<br>', ' ')
            if tx.endswith('(대원안전 – 인명구조 – 재산보호 – 사고안정화 – 환경보호)') and i['shot'] == 'priority': tx = '전술 우선순위에 따른 대응<br>(대원안전 – 인명구조 –<br>재산보호 – 사고안정화 –<br>환경보호)'      # 잡아 둔 네 줄에 맞춰 끊는다(강조 칸 아래가 한 줄 비던 것)
            n = lines_(tx, sf, tw - 20)
            if tx == '화재현장주요요소 활용 상황평가': n, tx = 1, '<span style="white-space:nowrap">%s</span>' % tx      # 한 줄에 꼭 맞는다 — 두 줄로 어림해 아래가 비었다
            subs.append((y, n * lh_ + 4, tx)); y += n * lh_ + 15
        if y + 10 + 52 + nk * 74 < 1046: break
    for k, (si, lab, ws) in enumerate(i['keys']):                 # 지금 말하는 세부지표를 밝힌다
        kw = dict(step=k + 1) if i['shot'] != 'qa' else {}
        if k + 1 < len(i['keys']): kw['exit'] = k + 2
        if si is None: continue      # 만약의 장면(28쪽 클릭 2 · 3)은 세부지표가 아니므로 밝히지 않는다
        sy, sh, _ = subs[si]
        out.append(S(X + 12, sy - 6, Wd - 24, sh + 10, 'rgba(232,89,12,.30)', shape='round', radius=8, anim='wipe', dur=.5, **kw))
    for sy, sh, tx in subs:
        out.append(S(L, sy + round(sf * .5), 10, 10, '#FF9A4D', shape='ellipse', radius=5, anim='none'))
        out.append(T(L + 20, sy, tw - 18, sh, tx, sf, '#F4F6FB', 650, lh=1.36, ls=-0.04, anim='none'))
    ky = max(y + 10, 1036 - 52 - nk * 74)
    py, ph = y + 6, min(ky - y - 26, 262)
    for k, (si, lab, ws) in enumerate(i['keys']):
        kw = dict(step=k + 1) if i['shot'] != 'qa' else {}
        if k + 1 < len(i['keys']): kw['exit'] = k + 2
        h = 64
        if i['shot'] == 'radio':      # 클릭 1 은 낱말이 넷이라 그림 자리가 없고, 둘뿐인 클릭 2 · 3 은 낱말을 아래로 내려 그림 자리를 만든다(2027-01-02)
            ky = max(y + 10, 1036 - 52 - len(ws) * 74); ph = min(ky - y - 26, 262)
        pic = (KPIC.get(i['shot']) or [''] * 9)[k:k + 1]
        if ph >= 120 and pic and pic[0]:
            q = dict(kw, exit=3) if i['shot'] == 'enroute' and k == 1 else kw
            late_ = 6.3 if pic[0] == 'bdraft-e' else 0      # 백드래프트는 터진 뒤에 결과를 보인다
            out += [dict(img('s-dx-%s.webp' % pic[0], L, py + (ky - y - 26 - ph) / 2, tw, ph, fit='cover', anim='zoom', dur=.55, delay=.1 + late_, rd=0, **q), radius=10), S(L, py + (ky - y - 26 - ph) / 2, tw, ph, 'rgba(0,0,0,0)', shape='round', radius=10, stroke='rgba(255,255,255,.24)', sw=2, anim='fade', delay=.35 + late_, rd=0, **q)]
        out.append(T(L, ky, tw, 36, '핵심 단어　<span style="color:#FFFFFF">%s</span>' % lab, 27, '#FF9A4D', 800, ls=-0.03, anim='fade', **kw))
        for j, w in enumerate(ws):
            yy = ky + 50 + j * (h + 10)
            d = 6.6 if w.startswith('폭발') else round(.25 + .22 * j, 2)
            out.append(S(L, yy, tw, h, 'rgba(255,255,255,.11)', shape='round', radius=8, anim='left', delay=d, dur=.5, **kw))
            out.append(S(L, yy, 7, h, '#FF9A4D', shape='rect', radius=0, anim='left', delay=d, dur=.5, **kw))
            out.append(T(L + 24, yy + (h - 50) / 2, tw - 30, 50, w, min(36, int((tw - 34) / uw(w) / .9)), '#FFFFFF', 800, lh=1.4, ls=-0.03, anim='left', delay=d, dur=.5, **kw))
    return out


PX0, PSC, PY0 = -205, .8, 0
WMODE = False
WSC, WTX, WTY = .683, -79, 87      # 넓은 구도 판(-w) ↔ 예전 그림: 건물 기준으로 잰 배율 · 옮김(1920 기준)
WK, WX, WY = .981, -237.5, 51.6          # 넓은 구도 판을 장면 장에 놓는 배율 · 자리


def cam(wide):
    """장면의 카메라: 넓은 구도(주변 동네가 보임 — 2026-12-25 사용자 요청 '배경이 늘어난 걸로') ↔ 예전 구도. 좌표는 늘 예전 그림 기준으로 쓴다."""
    global PX0, PSC, PY0, WMODE
    WMODE = wide
    PX0, PSC, PY0 = (WX + WK * WTX, WK * WSC, WY + WK * WTY) if wide else (-205, .8, 0)


def wq(x, y):
    """넓은 구도 판에서 잰 자리(1920×1080 px) → 예전 그림 기준 px"""
    return ((x - WTX) / WSC, (y - WTY) / WSC)


def wtag(x, y, *a, **k):
    q = wq(x, y)
    return ptag(q[0] / 19.2, q[1] / 10.8, *a, **k)



def pp(x, y):
    """그림 속 자리(1920×1080 기준 %) → 장면 장 좌표"""
    return PX0 + x * 19.2 * PSC, PY0 + y * 10.8 * PSC


# 주택가 배경을 입힌 판(tools/firstin-deck/cut/fill_bg.py · 2026-12-25 사용자 요청 "확대된 화면도 배경이 있는 화면을 기준으로"): 예전 그림 좌표로 (x, y, 너비, 높이)
NBOX, NWBOX = (0, -5, 2660, 1360), (290, -205, 3130, 1765)
NSET = ('after', 'cmd', 'cmd0', 'entry', 'street', 'arrive', 'deploy', 'deploy2', 'assign', 'request', 'rescue', 'handover', 'cutz2')


def splate(name, step=0, kb=None):
    if name in NSET:
        e = plate(name + ('-nw' if WMODE else '-n'), kb=kb, anim='fade' if step else 'none')
        bx = NWBOX if WMODE else NBOX
        e.update(x=round(PX0 + bx[0] * PSC, 1), y=round(PY0 + bx[1] * PSC, 1), w=round(bx[2] * PSC, 1), h=round(bx[3] * PSC, 1), fit='fill', dur=1.2)
    else:
        e = plate(name, kb=kb, anim='fade' if step else 'none')
        e.update(x=PX0, y=0, w=int((2660 if name == 'road2' else 1920) * PSC), h=int((1350 if name.startswith('road2') else 1080) * PSC), fit='fill', dur=1.2)
    if not kb: e.pop('kb'); e.pop('kbSpeed'); e.pop('kbAmt')
    if step: e['step'] = step
    return e


def shade(kind, x, y, w, h, **k):
    """옅어지는 어둠 · 밝은 자리(도형 채움은 그라데이션을 받지 않아 그림으로 놓는다)"""
    return {'id': _id('i'), 'type': 'image', 'x': round(x), 'y': round(y), 'w': round(w), 'h': round(h), 'src': 'media/firstin-shade-%s.png' % kind, 'fit': 'fill', 'px': 50, 'py': 50, 'zoom': 1, 'mask': 'none', 'radius': 0, 'anim': k.pop('anim', 'none'), **k}


def bleed(name, box):
    """전면 장: 현장 그림이 화면 전체에 보이고, 글이 놓이는 왼쪽만 어두워진다(2026-12-25 — 전에는 흰 받침이 그림을 가렸다)"""
    if name == 'after':   # 진압 뒤: 조각을 붙인 판은 펌프차 꼬리가 잘려 있어(2026-12-25 사용자 지적) 한 장으로 그린 그림을 그대로 쓴다
        e = plate('after'); e['src'] = 'media/firstin-g-after-f.jpg'; bx = (0, 0, 1920, 1080)
    else: e = plate(name + '-n', kb='zoom-in'); bx = NBOX
    e.update(x=bx[0], y=bx[1], w=bx[2], h=bx[3], fit='fill'); e.pop('kb'); e.pop('kbSpeed'); e.pop('kbAmt')
    x1 = box[0] + box[2]
    return [e, shade('left', 0, 0, round(x1 * 1.42), 1080)]


def HL(t):
    """핵심 낱말 강조(형광펜은 흰 글씨와 대비가 2.5 뿐이라 다른 장과 같은 주황 글씨로 바꿨다 — 2026-12-26 시인성)"""
    return '<span style="color:#FF9A4D">%s</span>' % t


def uw(t):
    """글 너비(한글 한 글자 = 1)"""
    t = re.sub(r'<[^>]+>', '', t)
    return sum(.3 if c in ' ·,.' else (1 if ord(c) > 0x2E7F or c in '—→★←' else .6) for c in t)


_FNT = {}
def tw_(t, fs, ls=-.04, wt='Bold'):
    """글 너비(px) — 실제 글꼴로 잰다"""
    from PIL import ImageFont
    f = _FNT.setdefault(wt, ImageFont.truetype(os.path.join(ROOT, '.claude/skills/bookforge/assets/fonts/Pretendard-%s.ttf' % wt), 100)); t = re.sub(r'<[^>]+>', '', t)
    return f.getlength(t) * fs / 100 + ls * fs * len(t)


def lines_(t, fs, w, ls=-.04, wt='Bold'):
    """낱말 단위로 줄을 바꿨을 때의 줄 수"""
    n = 0
    for part in re.split(r'<br>', t):
        cur = ''; n += 1
        for q in part.split(' '):
            if cur and tw_(cur + ' ' + q, fs, ls, wt) > w: n += 1; cur = q
            else: cur = (cur + ' ' + q).strip()
    return n


def tagat(X, Y, text, col, w=None, fs=30, side=None, **k):
    """꼬리표(2026-12-25 새로): 대상 위에 고리 점이 퍼지고, 가는 선이 올라가 짙은 남색 판의 글이 닦이듯 나온다. 판 왼쪽 색 = 뜻(청록 안내 · 주황 핵심 · 빨강 위험)."""
    w = round(uw(text) * fs * .9 + 54)
    d = k.pop('delay', 0)
    rgb = '%d,%d,%d' % tuple(int(col[q:q + 2], 16) for q in (1, 3, 5))
    if side == 'b':      # 대상 아래로 뺀 꼬리표(위가 막혔을 때)
        x0 = max(24, X - w / 2)
        return [S(X - 8, Y - 8, 16, 16, col, shape='ellipse', radius=8, stroke='#FFFFFF', sw=3, anim='pop', delay=d, idle='ripple', idleC=rgb, idleP=2.4, **k),
                S(X - 1.5, Y + 8, 3, 36, '#FFFFFF', shape='rect', radius=0, anim='fade', delay=round(d + .15, 2), **k),
                S(x0, Y + 42, w, 58, 'rgba(11,17,33,.94)', shape='round', radius=6, anim='wipe', dur=.45, delay=round(d + .25, 2), **k),
                S(x0, Y + 42, 8, 58, col, shape='rect', radius=0, anim='fade', delay=round(d + .25, 2), **k),
                T(x0 + 12, Y + 50, w - 16, 44, text, fs, '#FFFFFF', 800, 'center', lh=1.4, ls=-0.02, anim='mask', dur=.6, delay=round(d + .4, 2), **k)]
    if side:      # 대상이 가리지 않게 옆으로 뺀 꼬리표
        k.pop('clamp', None)
        x0 = X - 52 - w if side == 'l' else X + 52
        return [S(X - 8, Y - 8, 16, 16, col, shape='ellipse', radius=8, stroke='#FFFFFF', sw=3, anim='pop', delay=d, idle='ripple', idleC=rgb, idleP=2.4, **k),
                S(X - 52 if side == 'l' else X + 8, Y - 1.5, 44, 3, '#FFFFFF', shape='rect', radius=0, anim='fade', delay=round(d + .15, 2), **k),
                S(x0, Y - 29, w, 58, 'rgba(11,17,33,.94)', shape='round', radius=6, anim='wipe', dur=.45, delay=round(d + .25, 2), **k),
                S(x0, Y - 29, 8, 58, col, shape='rect', radius=0, anim='fade', delay=round(d + .25, 2), **k),
                T(x0 + 12, Y - 21, w - 16, 44, text, fs, '#FFFFFF', 800, 'center', lh=1.4, ls=-0.02, anim='mask', dur=.6, delay=round(d + .4, 2), **k)]
    x0 = X - w / 2
    if X < 1440: x0 = min(max(x0, 24), PXL - 16 - w) if k.pop('clamp', True) else x0
    k.pop('clamp', None)
    return [S(X - 8, Y - 8, 16, 16, col, shape='ellipse', radius=8, stroke='#FFFFFF', sw=3, anim='pop', delay=d, idle='ripple', idleC=rgb, idleP=2.4, **k),
            S(X - 1.5, Y - 44, 3, 36, '#FFFFFF', shape='rect', radius=0, anim='fade', delay=round(d + .15, 2), **k),
            S(x0, Y - 100, w, 58, 'rgba(11,17,33,.94)', shape='round', radius=6, anim='wipe', dur=.45, delay=round(d + .25, 2), **k),
            S(x0, Y - 100, 8, 58, col, shape='rect', radius=0, anim='fade', delay=round(d + .25, 2), **k),
            T(x0 + 12, Y - 92, w - 16, 44, text, fs, '#FFFFFF', 800, 'center', lh=1.4, ls=-0.02, anim='mask', dur=.6, delay=round(d + .4, 2), **k)]


_tagat = tagat


def tagat(*a, **k):
    """그림 속 표시 — 휴대폰 세로 읽기 글에서는 문장과 섞지 않고 맨 아래 작은 칸으로 모은다(rd: 't')"""
    r = _tagat(*a, **k)
    for e in r:
        if e['type'] == 'text': e['rd'] = 't'
    return r


def pin(X, Y, kind, text, col=TEAL, side='r', h=96, **k):
    """지도 핀(2026-12-26 사용자 요청 — 모션 레퍼런스 A17): 위에서 떨어져 꽂히고 파문이 퍼진 뒤 이름이 나온다. X · Y = 핀 끝(화면 px), kind = 핀 안 그림(fire · person · flag · n1~n3)"""
    fs = 30; w = round(uw(text) * fs * .9 + 54); d = k.pop('delay', 0); W = round(h * 100 / 124); cy = Y - h * .6; x0 = X + W / 2 + 10 if side == 'r' else X - W / 2 - 10 - w
    return [S(x0, cy - 29, w, 58, 'rgba(11,17,33,.94)', shape='round', radius=6, anim='wipe', dur=.4, delay=round(d + .6, 2), **k), S(x0, cy - 29, 8, 58, col, shape='rect', radius=0, anim='fade', delay=round(d + .6, 2), **k),
            T(x0 + 12, cy - 21, w - 16, 44, text, fs, '#FFFFFF', 800, 'center', lh=1.4, ls=-0.02, anim='mask', dur=.5, delay=round(d + .7, 2), rd='t', **k),
            img('s-pin-%s.svg' % kind, X - W / 2, Y - h, W, h, anim='pin', pinC=col, dur=1.0, delay=d, sfx='tick', sfxVol=.4, **k)]


def opin(x, y, *a, **k):
    """예전 그림 px 자리에 지도 핀"""
    return pin(PX0 + x * PSC, PY0 + y * PSC, *a, **k)


def ptag(x, y, text, col=TEAL, w=None, **k):
    """그림 속 대상 위에 다는 꼬리표(고리 점이 x · y 를 가리킨다)"""
    return tagat(*pp(x, y), text, col, w, **k)


def pdot(x, y, ch, col=INK, **k):
    cx, cy = pp(x, y)
    return [S(cx - 34, cy - 34, 68, 68, col, ch, 38, '#FFFFFF', shape='ellipse', radius=34, stroke='#FFFFFF', sw=4, anim='pop', idle='ripple', idleC='255,255,255', idleP=2.6, **k)]


PSHOT = ('enroute', 'declare', 'sizeup', 'strategy', 'priority', 'deploy', 'assign', 'request', 'risk', 'safety', 'radio', 'handover', 'qa')


# ── 움직이는 조각(시안): 그림에서 오려 낸 차량 · 대원을 빈 거리 그림 위에서 길 따라 움직인다 ──
SPR = {'pump': (411, 319), 'tank': (391, 277), 'pump-b': (419, 278), 'tank-b': (428, 230), 'c1': (97, 175), 'c2': (100, 168), 'cmdr': (96, 207), 'cmdr2': (135, 264), 'van': (345, 221), 'flame': (248, 166), 'flame2': (248, 166), 'victim': (114, 104), 'ff3': (124, 166), 'ffs3': (124, 166), 'ff4': (124, 166), 'ff40': (124, 166), 'rs': (124, 166), 'rs0': (124, 166), 'cm': (124, 166), 'cm0': (124, 166), 'en': (146, 168), 'en0': (146, 168), 're': (118, 168), 're0': (118, 168), 'team': (239, 163), 'pump-c': (410, 323), 'tank-c': (386, 283), 'amb2': (290, 225), 'ladder': (110, 350), 'roofman': (80, 113), 'drone': (360, 175), 'pilot': (103, 260), 'rb0': (124, 166), 'en12': (146, 186.8), 're12': (118, 186.9), 'en12s': (146, 186.8), 're12s': (118, 186.9)}


SDUSK = ('en12', 'en12s', 're12', 're12s', 'ff4', 'ff40', 'rs', 'rs0', 'cm', 'cm0', 'en', 'en0', 're', 're0', 'team', 'cmdr', 'cmdr2', 'ff3', 'ffs3', 'ff4', 'pilot', 'rb0')   # 바깥에 서면 저녁 색 조각(-d), 불 켜진 단면 방 안(ff*, 작은 크기)이면 원래 색


SLAMP = {'pump-c': [(82, 98), (138, 122)], 'tank-c': [(72, 93), (122, 110)], 'amb2': [(96, 70), (213, 50)], 'pump-b': [(101, 45), (146, 74)], 'tank-b': [(90, 27), (143, 52)], 'van': [(142, 27), (177, 45)]}      # 경광등 양 끝(조각 그림 px)


def spr(name, cx, cy, frm=None, **k):
    """조각 하나. cx · cy = 그림(1920×1080) 안에서 멈출 자리(가운데), frm = 출발 자리 — 있으면 길 따라 움직인다."""
    sc = k.pop('sc', 1)
    w, h = SPR[name][0] * sc, SPR[name][1] * sc
    sx, sy = PX0 + cx * PSC, PY0 + cy * PSC
    e = {'id': _id('i'), 'type': 'image', 'x': round(sx - w * PSC / 2, 1), 'y': round(sy - h * PSC / 2, 1), 'w': round(w * PSC, 1), 'h': round(h * PSC, 1),
         'src': 'media/firstin-s-%s%s.png' % (name, '-d' if name in SDUSK and not (name.startswith(('ff', 'rs', 'en', 're', 'team')) and sc < 1.05 and k.get('inside')) else ''), 'fit': 'contain', 'px': 50, 'py': 50, 'zoom': 1, 'mask': 'none', 'radius': 0, 'anim': 'none'}
    if frm:
        pts = frm if isinstance(frm, list) else [frm]
        e.update(anim='path', path='M ' + ' L '.join('%.1f %.1f' % (PX0 + a * PSC, PY0 + b * PSC) for a, b in pts + [(cx, cy)]))
    if name in SLAMP:      # 달리는 차: 둘레에 여백(150px)을 둔 조각(-dl) 위에 번쩍이는 경광등을 얹어 차와 함께 움직이게 한다
        pw, ph = SPR[name][0] + 300, SPR[name][1] + 300
        e.update(x=round(sx - pw * sc * PSC / 2, 1), y=round(sy - ph * sc * PSC / 2, 1), w=round(pw * sc * PSC, 1), h=round(ph * sc * PSC, 1), src='media/firstin-s-%s-dl.png' % name)
        i = {'pump-c': 0, 'tank-c': 1, 'pump-b': 0, 'tank-b': 1, 'van': 2, 'amb2': 2}[name]; e['fx'] = []
        for a, (lx, ly) in enumerate(SLAMP[name]):
            for r, c, al in ((290, 'red', .8), (84, 'red', 1), (32, 'white', 1)):
                e['fx'].append({'t': 'beacon', 'x': round((lx + 150) / pw * 100, 1), 'y': round((ly + 150) / ph * 100, 1), 'r': round(r / pw * 100, 1), 'c': c, 'a': al, 's': 1, 'd': round(i * .31 + a * .62, 2)})
    k.pop('inside', None)
    e.update(k)
    return e


SIDE = {'en': 80, 're': 82}; STEP12 = {'en': 62, 're': 57}      # 12컷 걷기(cut/r8_gait.py): 디딘 발이 실제로 지나간 폭 — 걸리는 시간은 예전 그대로 두고 발놀림만 맞춘다
#    # 옆에서 본 걷기 컷(사용자 PC 가 그린 그림 4컷): 한 걸음 너비(px)


def walker(name, to, frm, **k):
    """걸어서 가는 사람. ff4 = 진압대원 · rs = 구조대원(빨간 헬멧) · cm = 현장지휘관(뒤에서 비스듬히 본 걷기 컷, 오른쪽을 봄),
    en = 관창을 든 진압대원 · re = 구조대원(옆에서 본 걷기 컷, 왼쪽을 봄). 한 걸음 너비에 맞춰 걸리는 시간을 정해 발이 미끄러지지 않게 한다."""
    pts = (frm if isinstance(frm, list) else [frm]) + [to]
    dist = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))
    side = name in SIDE
    sc = k.get('sc', 1) * ((1.13 if name == 'cm' else 1) * 175 / 150. if not side else 1.04)
    k['sc'] = sc
    wt = k.pop('walkT', .27)
    stride = (SIDE[name] if side else 41.8) * sc
    k.setdefault('dur', round(max(.8, dist / stride * wt), 2))
    fl = k.pop('flip', False)
    if side:      # 무릎 · 발목이 굽는 12컷 띠. 띠 그림은 위 여백이 있어 발 자리가 같게 올려 놓는다
        up = 9.4 * sc; mv = lambda a: (a[0], a[1] - up)
        e = spr(name + '12', to[0], to[1] - up, frm=[mv(a) for a in frm] if isinstance(frm, list) else mv(frm), ease='linear', walk=True, sheet=12, walkT=round(wt * STEP12[name] / SIDE[name], 3), fit='fill', flip=fl, **k); e['src'] = e['src'].replace('.png', '.webp'); return e
    return spr(name, to[0], to[1], frm=frm, ease='linear', walk=True, sheet=4 if side else 8, walkT=wt, fit='fill', flip=fl if side else not fl, **k)


def crew(x, y, name='ff40', right=False, **k):
    """서 있는 대원(걷기 컷과 같은 사람)"""
    side = name in ('en0', 're0')
    k['sc'] = k.get('sc', 1) * (1.04 if side else (1.13 if name == 'cm0' else 1) * 175 / 150.)
    if side:
        e = spr(name[:2] + '12s', x, y - 9.4 * k['sc'], flip=right, **k); e['src'] = e['src'].replace('.png', '.webp'); return e
    return spr(name, x, y, flip=not right, **k)


ATKBOX = (1427, 721, 240, 247)      # 1선 펌프 → 관창 호스 그림 자리(cut/r84_hose.py 가 알려 준 값)
STBY = (1985, 985)   # 후착 펌프차가 대기하는 자리(그림 오른쪽 끝)


STRIP = {'en12-d': (265 / 339, 34 / 118), 're12-d': (213 / 337, 30 / 118), 'rerun12': (261 / 349, 44 / 118), 'carry8': (680 / 394, .0), 'aid12': (260 / 268, .0)}      # 가로 ÷ 세로, 한 걸음 ÷ 키
def strip(name, h, frm, to, **k):
    """화면 좌표로 걷는 띠를 놓는다. h = 띠 그림 높이(px), frm · to = 발이 닿는 자리(여러 점이면 목록)"""
    ar, st = STRIP[name]; w = h * ar; pts = (frm if isinstance(frm, list) else [frm]) + [to]; dy = h * .488
    d = sum(math.dist(a, b) for a, b in zip(pts, pts[1:])); wt = k.pop('walkT', .22); k.setdefault('dur', round(d / (st * h * 1.06) * wt, 2) if st else 3)
    return dict(img('s-%s.webp' % name, to[0] - w / 2, to[1] - h * .988, w, h, anim='path'), path='M ' + ' L '.join('%.1f %.1f' % (a, b - dy) for a, b in pts), ease='linear', walk=True, sheet=8 if name == 'carry8' else 12, walkT=wt, **k)


def ring(x, y, rgb, r=46, **k):
    """그림 속 자리(px)에서 퍼지는 고리 — 무전 · 주목"""
    cx, cy = PX0 + x * PSC, PY0 + y * PSC
    return S(cx - r, cy - r, 2 * r, 2 * r, 'rgba(%s,.0)' % rgb, shape='ellipse', radius=r, stroke='rgb(%s)' % rgb, sw=4, anim='fade', idle='ripple', idleC=rgb, idleP=2.0, **k)


def sig(frm, to, col, **k):
    """무전 신호 점 — frm 에서 to 로 날아간다(그림 px)"""
    e = S(PX0 + to[0] * PSC - 13, PY0 + to[1] * PSC - 13, 26, 26, col, shape='ellipse', radius=13, stroke='#FFFFFF', sw=3)
    e.update(anim='path', path='M %.1f %.1f L %.1f %.1f' % (PX0 + frm[0] * PSC, PY0 + frm[1] * PSC, PX0 + to[0] * PSC, PY0 + to[1] * PSC), ease='out')
    e.update(k)
    return e


TEALC, ORC, REDC = '22,160,170', '232,89,12', '200,69,44'
CM = (1205, 935)   # 진입 그림에서 현장지휘관이 서는 자리(출입구 앞 도로, 호스 왼쪽)


def chief(x, y, right=True, **k):
    """건물을 바라보며 무전하는 현장지휘관(뒷모습). right = 건물이 오른쪽 위에 있을 때"""
    return spr('cmdr2', x, y, sc=.8, flip=right, **k)


def rear(x, y, right=True, name='ffs3', **k):
    """건물을 바라보고 선 대원(뒷모습). name = rb0 이면 빨간 헬멧(구조대원)"""
    return crew(x, y, name, right=right, **k)


def cmdr_at(side='l', **k):
    return [chief(CM[0], CM[1], **k)] + otag(CM[0] + (34 if side == 'r' else -34), CM[1] - (58 if side == 'r' else 78), '현장지휘관', TEAL, side=side, **k)      # 옆으로 — 위에 달면 문 앞 대원 머리를 가린다


def img(src_, x, y, w, h, **k):
    return {'id': _id('i'), 'type': 'image', 'x': round(x, 1), 'y': round(y, 1), 'w': round(w, 1), 'h': round(h, 1), 'src': 'media/firstin-' + src_, 'fit': k.pop('fit', 'fill'),
            'px': k.pop('px', 50), 'py': k.pop('py', 50), 'zoom': 1, 'mask': 'none', 'radius': k.pop('radius', 0), 'anim': k.pop('anim', 'fade'), **k}


def front(name, **k):
    """길 앞쪽의 나무 · 주차 차 · 집 — 달리는 차보다 앞에 놓아 차가 나무를 밟지 않게 한다(cut/r15_front.py)"""
    w = name == 'entry'; return oimg('s-front-%s.webp' % (name + '-w' * w), 1180, 555, 1600 if w else 1280, 670, **k)      # 진입 판은 붉은 지붕 집 전체까지 넓힌 판(cut/r32_frontw.py)


def oimg(src_, x, y, w, h, **k):
    """예전 그림 좌표(px)의 상자에 그림을 놓는다"""
    return img(src_, PX0 + x * PSC, PY0 + y * PSC, w * PSC, h * PSC, **k)


def bimg(name, box, dx=0, dy=0, **k):
    """넓은 바탕(2500×1410) px 네모에 그대로 놓는 조각 → 어느 구도에서든 같은 자리"""
    x0, y0, x1, y1 = box; g = 2097.2 / 2500; return oimg('s-%s.png' % name, ((x0 + dx) * g + 194.3) / .67, ((y0 + dy) * g - 137.4) / .67, (x1 - x0) * g / .67, (y1 - y0) * g / .67, **k)


def sup(n, **k):
    """물탱크차 → 1선 펌프 급수 수관(2026-12-27 새 판, cut/r47_supply.py). n = 펌프차가 선 모습: e 진입 · d 배치 · a 임무부여 · r 요청/지휘/구조"""
    return oimg('s-sup7-%s.webp' % n, 1610, 640, 450, 290, **k)


def hyd(**k):
    """소화전 → 중요탱크 뒤쪽 수관 + 도착 장면과 같은 물탱크차(2026-12-28, cut/r56_tank.py). 수관 끝은 차 밑으로 들어간다. 경광등 빛은 차 지붕 등 자리에"""
    t = bimg('keytank3', (1190, 500, 1530, 760), **k); t['fx'] = [{'t': 'beacon', 'x': x, 'y': y, 'r': r, 'c': c, 'a': a, 's': 1, 'd': d} for x, y, d in ((26.2, 39.2, .16), (35.9, 43.1, .78)) for r, c, a in ((44, 'red', .55), (12, 'red', .9), (4.4, 'white', 1))]
    return [oimg('s-sup6-h.webp', 2060, 420, 240, 260, **k), t]


def late(drive=None, key=True, lad=False, hose='e', **k):
    """후착대 — 소화전 옆 옆길에 한 줄로 대기하는 후착 펌프차 + 후착 물탱크차(2026-12-26 사용자 요청 33 · 37쪽 "누적된 상황"). 33쪽 클릭 3에 들어와 뒤 장면까지 그대로 서 있다(cut/r27_stage.py).
    drive = 들어오는 클릭 번호. 큰길은 비워 사다리차 자리로 둔다"""
    B = (1955.2, 45.3, 550.9, 450.7); o = [oimg('s-late-road.png', *B, **dict(k, anim='none'))]; key = key and not drive
    for n, dl, L in (('tank', 1.1, 2.6), ('pump', 0, 2.9)):
        e = oimg('s-late-%s-f.png' % n, *B, **k)
        if drive:      # 옆길 한가운데로 멀리서 작게 들어와 자리에서 제 크기가 된다(2026-12-27 사용자 지적 — 담장 · 집을 밟고 오던 것)
            q = dict(pump=(1622, 447), tank=(1482, 349))[n]; G = 1.25205; mx = lambda bx, by: (e['x'] + (bx - 1330) * G * PSC, e['y'] + (by - 200) * G * PSC); sc_ = lambda y: .52 + .48 * min(1, max(0, (y - 92) / 238)); C = lambda p: mx(p[0] - sc_(p[1]) * (q[0] - 1550), p[1] - sc_(p[1]) * (q[1] - 380))
            RD = [(1180, 90), (1225, 117), (1265, 143), (1300, 163), (1335, 185), (1375, 209), (1412, 238), (1440, 268), (1460, 300), (1482, 349 if n == 'tank' else 334)] + ([(1515, 362), (1552, 391), (1588, 420), (1622, 447)] if n == 'pump' else []); R_ = [C(p) for p in RD]
            e.update(anim='path', path='M ' + ' L '.join('%.1f %.1f' % p for p in R_), pathNear='.52,%.1f,%.1f,1' % (C((1180, 92))[1], C((1489, 330))[1]), step=drive, dur=L + 1.2, delay=dl, ease='out')
        o.append(e)
    if drive: o[-1].update(sfx='siren', sfxVol=.3, sfxDur=3.4)
    o.append(oimg('s-late-fg3.png', 1955.2 - 200 * 1.25205, 45.3 - 140 * 1.25205, 640 * 1.25205, 500 * 1.25205, **dict(k, anim='none')))
    if key: o += hyd(**k) + [sup(hose, **k)]
    if lad: o += [bimg('aerial-e', (1240, 430, 1790, 800), 170, 20, **k), front('entry', **dict(k, anim='none'))]      # 37쪽에 온 사다리차(앞쪽 나무 · 집은 차 위로 다시)
    # 중요탱크 · 급수 호스도 뒤 장면까지 그대로
    return o


LATEP = (2350, 330)      # 후착 펌프차 운전석(무전 받는 자리)


AMBL = [((262, 142, 0), (383, 168, 1), (470, 136, 0), (598, 92, 1)), 740, 579]   # 구급차 조각(740×579) 속 붉은 경광등 자리: 앞 왼쪽 · 앞 오른쪽 · 옆 가운데 · 옆 뒤(2026-12-27 사용자 요청으로 등 자리에 맞춤)


def ambul(x=285, y=880, **k):
    """임시의료소 옆 구급차(등 자리마다 경광등이 번갈아 켜진다) — 예전 그림 px"""
    L, aw, ah = AMBL; b = lambda lx, ly, r, c, a, q: {'t': 'beacon', 'x': round(lx / aw * 100, 1), 'y': round(ly / ah * 100, 1), 'r': r, 'c': c, 'a': a, 's': 1, 'd': round(.62 + .62 * q, 2)}
    return dict(oimg('s-amb3-dl.png', x, y, 370, 289.5, **k), fx=[b(330, 155, 58, 'red', .6, 0), b(500, 125, 58, 'red', .6, 1)] + [b(lx, ly, r, c, a, q) for lx, ly, q in L for r, c, a in ((15, 'red', 1), (5, 'white', 1))])


def lens(src_, x, y, w, h, cap, to=None, col='#FF9A4D', **k):
    """돋보기 화면: 대상(to = 화면 좌표)에서 자라 나와 크게 보여 준다"""
    d = k.pop('delay', 0)
    o = []
    if to:
        cx, cy = x + w / 2, y + h / 2
        ex = x + w if to[0] > x + w else (x if to[0] < x else to[0]); ey = min(max(to[1], y + 30), y + h - 30) if ex != to[0] else (y + h if to[1] > y + h else y)
        L, a = math.hypot(to[0] - ex, to[1] - ey), math.degrees(math.atan2(to[1] - ey, to[0] - ex))
        o += [S((ex + to[0]) / 2 - L / 2, (ey + to[1]) / 2 - 2, L, 4, '#FFFFFF', shape='rect', radius=2, rot=round(a, 1), anim='fade', delay=round(d + .2, 2), **k),
              S(to[0] - 26, to[1] - 26, 52, 52, 'rgba(255,255,255,.0)', shape='ellipse', radius=26, stroke='#FFFFFF', sw=4, anim='pop', delay=d, **k)]
    ao = [round(to[0]), round(to[1])] if to else None
    kz = dict(k, anim='zoom', dur=.7, delay=round(d + .1, 2))
    if ao: kz['ao'] = ao
    return o + [S(x - 6, y - 6, w + 12, h + 62, '#0F1830', shape='round', radius=12, stroke='#FFFFFF', sw=3, **kz), img(src_, x, y, w, h, fit='cover', radius=7, **dict(kz, px=k.get('px', 50))),
                S(x + 8, y + h + 12, 8, 34, col, shape='rect', radius=0, **kz), T(x + 24, y + h + 6, w - 30, 46, cap, min(30, int((w - 34) / uw(cap) / .92)), '#FFFFFF', 800, lh=1.4, ls=-0.03, **kz)]


def spot(tag, **k):
    """드론 조명(38쪽 뒤로 이어짐): 비춘 자리는 밝은 그림이 드러나고, 드론은 옥상 높이에 떠 있다"""
    return [oimg('s-lit-%s.webp' % tag, 900, 640, 1000, 435, **k), oimg('s-hover.webp', 756.25, 0, 300, 187.5, **k), oimg('s-cone-gnd.webp', 731.25, 0, 1137.5, 1075, **k)]      # 빛기둥 · 제자리에 뜬 드론(cut/r9_drone.py)


def monitor(x, y, w=170, live=False, **k):
    """드론 영상송출장비(모니터 + 받침대) — 화면에 360도 영상이 나온다. x · y = 받침대 발 가운데(예전 그림 px)"""
    h = w * 400 / 324.0
    return oimg('s-monl.webp' if live else 's-mon-d.webp', x - w / 2, y - h, w, h, **k)


# ── 단면 확대 그림(cutz) 안의 자리: 원래 그림 px → 확대 그림 px (tools/firstin-deck/cut/cutz.py 와 같은 값) ──
ZX, ZY, ZZ = 689, 153, 1.8
ZSC, ZFH = 1.0, 48                                  # 안에 있는 대원의 크기 · 발에서 가운데까지(원래 그림 px)
UP = [(1540, 596), (1486, 478), (1540, 470), (1486, 356)]   # 계단: 2층 바닥 → 3층 → (되돌아) → 4층


def zz(x, y):
    return ((x - ZX) * ZZ, (y - ZY) * ZZ)


def zfeet(pts):
    return [zz(x, y - ZFH) for x, y in pts]


def ztag(x, y, *a, **k):
    q = zz(x, y)
    return ptag(q[0] / 19.2, q[1] / 10.8, *a, **k)


def zteam(name='team', at=(1400, 474), h=150, d=False, **k):
    """방수조(관창수 + 보조) — 사용자 PC 가 그린 진압대원 2명. at = 관창수 발(원래 그림 px), h = 키(확대 그림 px)"""
    x, y = zz(*at); w = h * 656 / 448 * 1.10; H_ = h * 1.10
    return img('s-team%s.png' % ('-d' if d else ''), PX0 + (x - w * .30) * PSC, (y - H_ * .985) * PSC, w * PSC, H_ * PSC, **{'dur': .5, **k})


def zjet(at=(1400, 474), h=150, to=1212, **k):
    """관창에서 불로 뻗는 굵은 물줄기 + 수증기(움직이는 그림)"""
    x, y = zz(*at); w = h * 656 / 448 * 1.10; H_ = h * 1.10
    nx, ny = x - w * .30 + w * .01, y - H_ * .985 + H_ * .462
    L = nx - zz(to, 0)[0]; W_ = L / (470 - 128) * 480; Hj = W_ * 330 / 480 * 1.12
    return img('s-waterb.webp', PX0 + (nx - W_ * 470 / 480) * PSC, (ny - Hj * 150 / 330) * PSC, W_ * PSC, Hj * PSC, **{'dur': .4, **k})


def along(p, d, slope):
    """길 방향으로 d 만큼(그림 x 기준) 떨어진 자리"""
    return (p[0] + d, p[1] + d * slope)


FILL = {k: (.683, -79, 87) for k in ('street', 'cmd', 'entry')}   # 주택가로 채운 판(-w-f) ↔ 예전 그림(세 판이 같은 자리)
WIDE = FILL     # 동네 전체 판(-w2) ↔ 예전 그림: (배율, x, y) — 건물 기준으로 잰 값
OPEN_T = 4.2   # 전경에서 당겨 들어오는 데 걸리는 시간(초)


def opening(els, name):
    """장면 열기(2026-12-25 사용자 요청 '배경 넓히기 · 돋보기'): 넓힌 그림으로 주변 전경을 먼저 보여 주고, 지표의 자리로 당겨 들어간 뒤 원래 장면이 이어진다.
    els 의 클릭 0 요소는 그만큼 늦게 나온다."""
    sc, tx, ty = WIDE[name]
    k = PSC / sc
    x0, y0 = PX0 - k * tx, -k * ty
    w = {'id': _id('i'), 'type': 'image', 'x': round(x0, 1), 'y': round(y0, 1), 'w': round(1920 * k, 1), 'h': round(1080 * k, 1), 'src': 'media/firstin-g-%s-w-f.jpg' % name,
         'fit': 'fill', 'px': 50, 'py': 50, 'zoom': 1, 'mask': 'none', 'radius': 0, 'anim': 'pull', 'dur': OPEN_T, 'ease': 'inout',
         'pull': [round(0 - x0, 1), round(0 - y0, 1), round(1 / k, 4)]}      # 처음엔 화면을 꽉 채운 동네 전경(빈 띠가 보이지 않게)
    for e in els:
        if not e.get('step'):
            if e.get('anim', 'none') == 'none': e['anim'] = 'fade'; e.setdefault('dur', .9)
            e['delay'] = round(e.get('delay', 0) + OPEN_T - .3, 2)
    return [w] + els


WSHOTS = ('sizeup', 'deploy', 'assign', 'request')   # 넓은 구도 판이 있는 장면


def plates_move(shot, n):
    cam(shot in WSHOTS or shot[:4] == 'risk')
    if shot[:4] == 'risk':      # 38장: 옥상 전체 · 드론 · 구조대상자가 화면 안에 들어오게 카메라를 위로(2026-12-25 사용자 요청)
        global PX0, PSC, PY0
        PX0, PSC, PY0 = -296, .74, 111
    try:
        e, o = _opened(shot, _plates_move(shot, n)), []
        for q in e:      # 넓은 장면마다 임시의료소 옆 구급차가 화면 왼쪽 끝에 걸쳐 보이게(2026-12-26 사용자 요청) — 배경 그림이 바뀌는 클릭에도 그 위에 다시 놓는다
            o.append(q)
            if WMODE and re.search(r'firstin-g-\w+-nw', str(q.get('src', ''))): o.append(ambul(338, 880, **{k: q[k] for k in ('step', 'exit', 'delay', 'dur', 'anim') if k in q}))
        return o
    finally:
        cam(False)


def _opened(shot, e):
    # 묶음(지휘권 확립 · 대응활동 · 의사소통)의 첫 장면에서만 전경 → 당겨 들어가기를 쓴다(매 장면마다 쓰면 어지럽다)
    o = dict(declare='street', priority='entry', radio='cmd').get(shot)
    return opening(e, o) if (e and o) else e


def otag(x, y, *a, **k):
    """예전 그림 px 자리에 꼬리표"""
    return ptag(x / 19.2, y / 10.8, *a, **k)


def dilemma(n):
    """39쪽 돌발 딜레마(2026-12-26 사용자 요청 "낙하물 있을때 옆에 전기차 열폭주 … 딜레마 상황"): n = 전기차가 터지는 클릭, n+1 = 두 갈래 선택(30초), n+2 = 명령과 함께 판단 예시.
    그림은 cut/r20_ev.py. 선택지의 근거는 현장지휘론 p.302(대원 위험도 판단) — 판단 예시는 강사용 예시이지 정답이 아니다"""
    q = dict(step=n + 1, exit=n + 2); e = [oimg('s-evfire.webp', 678.75, 387.8, 294, 325.9, step=n, anim='fade', dur=.35, sfx='drum', sfxVol=.6)] + [dict(z, rd=0) if z['type'] == 'text' else z for z in otag(790, 640, '전기차 열폭주', RED_, side='l', step=n, delay=.5, exit=n + 1)]      # 휴대폰 세로 읽기: 확대 그림 이름표에 같은 말이 있어 뺌(2026-12-28)
    e += [dict(z, rdx=n + 1) if z['type'] == 'text' else z for z in lens('s-lens-ev.webp', 960, 40, 470, 395, 'B방면 골목 — 전기차 열폭주', col='#FF5A4A', step=n, delay=.5, exit=n + 2)]      # 세로 읽기: 다음 클릭의 질문 앞에 되풀이되지 않게
    e += [S(0, 500, 1456, 580, 'rgba(8,13,28,.86)', shape='rect', radius=0, anim='fade', dur=.5, **q), S(0, 500, 1456, 5, OR, shape='rect', radius=0, anim='wipe', dur=.7, **q),
          T(48, 522, 1180, 56, '지금 할 수 있는 방수는 <span style="color:#FF9A4D">하나</span>, 어디부터?', 42, '#FFFFFF', 800, lh=1.25, ls=-0.04, anim='mask', delay=.2, **q)]
    # 2026-12-27 사용자 요청: 글을 줄이고 미니어처로 — 위 = 고르면 벌어지는 장면, 아래 = 얻는 것 · 감수할 것(그림 + 낱말). 바탕 · 작은 그림은 cut/r43_choice.py
    for j, (k, t, col, up, dn) in enumerate((('A', '구조를 계속한다', '#E8590C', '구조대상자<br>2명 구조', '의료소 ·<br>건물 위협'), ('B', '전기차를 먼저 막는다', '#2F86D6', '의료소 ·<br>B방면 보호', '구조 지연<br>3층 불 확대'))):
        x, d = 48 + j * 592, round(.6 + .5 * j, 2); c = dict(q, delay=d); lo = k.lower(); w_ = lambda dl, **r: dict(step=q['step'], exit=q['exit'], delay=round(d + dl, 2), **r); g = len(e)
        e += [S(x, 602, 572, 420, '#14203C', shape='round', radius=12, stroke=col, sw=3, anim='rise', dur=.6, **c), S(x + 20, 616, 66, 66, col, k, 40, '#FFFFFF', shape='round', radius=10, anim='rise', dur=.6, **c), T(x + 104, 622, 450, 54, t, 38, '#FFFFFF', 800, lh=1.4, ls=-0.04, anim='rise', dur=.6, **c)]
        e[g].update(idle='trace', idleC={'A': '255,154,77', 'B': '92,184,238'}[k], idleP=6, idleAt=round(3.0 * j, 1), idleA=1)      # 테두리에 빛이 돈다(A 와 B 가 3초씩 엇갈려)
        if k == 'A': e.append(img('s-ch-bg-a.webp', x + 20, 694, 532, 180, anim='fade', **w_(.2))); e.append(dict(img('s-aid12-n.webp', x + 211.7, 691.5, 148.6, 184, anim='fade', **w_(.45)), walk='always', sheet=12, walkT=1.1))
        else:      # 2026-12-27 사용자 요청 「질식소화덮개 · 이동식 소화수조 이미지도 중간에」: 물 → 덮개 → 수조 세 칸이 각각 움직인다(cut/r50_evops.py)
            for m, cp_ in enumerate(('① 방수', '② 질식소화덮개', '③ 이동식 수조')):
                X_ = x + 20 + m * 180; e += [img('s-ch-ev%d.webp' % (m + 4), X_, 694, 172, 180, anim='fade', **w_(.3 + m * .35)), S(X_, 834, 172, 40, 'rgba(8,13,28,.88)', shape='round', radius=9, anim='fade', **w_(.4 + m * .35)), T(X_ + 2, 837, 168, 34, cp_, 24, '#FFFFFF', 800, 'center', lh=1.35, ls=-0.07, anim='fade', **w_(.45 + m * .35))]
        for m, (hd, hc, tx) in enumerate((('얻는 것', '#7ADCE6', up), ('감수할 것', '#FF9A8A', dn))):
            X_ = x + 20 + m * 272
            e += [S(X_, 886, 260, 122, 'rgba(255,255,255,.07)', shape='round', radius=10, anim='fade', **w_(.7 + m * .3)), img('s-ch-%s%d.webp' % (lo, m + 1 + (m == 1)), X_ + 8, 894, 106, 106, anim='pop', **w_(.8 + m * .3)),
                  T(X_ + 124, 892, 134, 32, hd, 24, hc, 800, lh=1.3, anim='fade', **w_(.85 + m * .3)), T(X_ + 124, 924, 136, 78, tx, 27, '#FFFFFF', 800, lh=1.36, ls=-0.05, anim='fade', **w_(.9 + m * .3))]
        for q_ in e[g:]: q_['link'] = 'slide:sc-risk-%s' % lo
        if k == 'B':      # 세로 읽기: 제목 → ① ② ③ → 얻는 것 → 감수할 것 차례로(칸이 여섯이라 그대로 두면 ③ 이 얻는 것 뒤로 간다, 2026-12-28)
            for i_, q_ in enumerate([z for z in e[g:] if z['type'] == 'text' or z.get('html') == 'B']): q_['rk'] = 800 + i_
    e += [dict(T(900, 532, 526, 44, '상자를 누르면 결과가 펼쳐진다', 28, '#FFD2A8', 700, 'right', lh=1.4, ls=-0.03, anim='fade', delay=1.9, **q), rk=900), dict(id='dil-cd', type='widget', kind='countdown', x=1236, y=640, w=196, h=196, sec=30, unit='초', look='dark', step=q['step'], exit=q['exit'], anim='fade', delay=1.6), dict(T(1226, 850, 216, 130, '하나를 고르고<br>이유를 말한다', 29, '#FFFFFF', 800, 'center', lh=1.42, ls=-0.04, anim='fade', delay=1.8, **q), rk=850)]
    z = dict(step=n + 2); X = 24
    e += [S(X, 40, 900, 74, 'rgba(8,13,28,.92)', shape='round', radius=10, anim='wipe', dur=.6, delay=1.4, **z), S(X, 40, 150, 74, OR, '판단 예시', 28, '#FFFFFF', shape='round', radius=10, anim='fade', delay=1.5, **z),
          T(X + 170, 56, 720, 44, '구조는 계속 · 의료소는 옮기고 · 물은 더 부른다', 32, '#FFFFFF', 800, lh=1.35, ls=-0.04, anim='mask', delay=1.8, **z)]
    return e


def scar(k='b', **q):
    """낙하물이 떨어진 뒤 B방면 벽에 남는 자국(2026-12-27 사용자 요청, cut/r46_scar.py). 40쪽부터 그 뒤 장면에 계속 남는다"""
    return oimg('s-scar-%s.webp' % k, 1023.7, 290.7, 102.7, 305.4, **{'anim': 'none', 'rd': 0, **q})


def choice(k):
    """39쪽 갈림길의 결과 장(숨긴 장, 상자를 누르면 온다 · 2026-12-26 사용자 요청): 장이 열리면 고른 대로 상황이 흘러가고, 클릭 1 = 얻은 것 · 치른 값, 클릭 2 = 보완 명령. 다 보면 39쪽 판단 예시로 돌아간다"""
    ev = lambda **q: oimg('s-evfire.webp', 678.75, 387.8, 294, 325.9, **q); C38 = (1262, 885); A = k == 'A'; CV_X, CV_Y, CV_W, CV_H = 691, 532.4, 269.5, 220.5      # 덮인 전기차 = 렌더 그림판(1100×900) × 172/702
    e = [splate('entry'), scar()] + late(lad=True) + [oimg('s-lit-roof.webp', 1000, 0, 600, 240)] + spot('entry')[:1] + [oimg('s-lz4-d.png', 790, 902, 440, 184.6), chief(*C38), monitor(1400, 972)]
    if A:      # 구조는 끝나 가지만 전기차 불이 커져 의료소 쪽으로 번진다
        e += [oimg('s-roofman2.png', 1202, 62, 102, 142, exit=1), ev(exit=2), oimg('s-evfire.webp', 610, 318, 412, 457, anim='fade', dur=2.2, delay=1.6, exit=2), oimg('s-evfire.webp', 678.75, 387.8, 294, 325.9, step=2, anim='fade', dur=1.0), oimg('s-flamev.webp', 740, 600, 170, 210, anim='fade', dur=1.8, delay=3.0, exit=2)]
        # 2026-12-27 사용자 요청: 어깨동무 부축은 주 출입구에서 나오고, 그 타이밍에 4층 창가 구조대상자는 사라진다(그림 조각 cut/r42_out.py · 발 자리와 키는 배경 원근에 맞춤)
        sx, sy = 2316.2 / 2500, 1306.1 / 1410; pc = lambda n, x0, y0, x1, y1, **q: img(n, -81.4 + x0 * sx, -40.7 + y0 * sy, (x1 - x0) * sx, (y1 - y0) * sy, anim='fade', **q)
        hh = lambda y: 95 + (y - 680) * .427; FT = [(722, 668), (712, 692), (672, 716), (598, 745), (505, 782)]; hh_ = hh; hh = lambda y: hh_(y) * 1.037; CP = [(x, y - .448 * hh(y)) for x, y in FT]; hE = hh(782)
        ad = dict(img('s-aid12-n.webp', 505 - hE * 336 / 416 / 2, CP[-1][1] - hE / 2, hE * 336 / 416, hE, anim='path', exit=2), path='M ' + ' L '.join('%.1f %.1f' % q for q in CP), pathNear='%.3f,%.1f,%.1f,1' % (hh(668) / hE, CP[0][1], CP[-1][1]), ease='linear', walk=True, sheet=12, gait=1, walkT=1.0, delay=1.8, dur=6.0)
        i_ = next(i for i, z in enumerate(e) if 'cmdr' in str(z.get('src'))); e[i_:i_] = [pc('s-win4-empty-a.webp', 732, 364, 816, 454, delay=.7, dur=.9), pc('s-door-out-a.webp', 790, 620, 930, 860, delay=.1, dur=.8), ad]
        e += otag(1372, 690, '주 출입구로 구조', TEAL, side='r', delay=2.6, exit=2) + otag(850, 620, '전기차 불이 의료소 쪽으로', RED_, delay=3.6, exit=2)
        e += [outjet(1090, 860, (850, 640), step=2, delay=.9), outteam(1090, 860, step=2, delay=.4, dur=.3, anim='fade'), zone(836, 668, 150, 92, '217,52,43', step=2, delay=.2)] + otag(690, 905, '의료소 옮김', TEAL, step=2, delay=1.4) + otag(1000, 700, '추가 방수', OR, side='r', step=2, delay=1.8)
    else:      # 전기차 불은 잡히지만 3층 불이 4층으로 올라간다
        e += [oimg('s-roofman2.png', 1202, 62, 102, 142), ev(exit=1), oimg('s-smokev.webp', 690, 330, 240, 320, anim='fade', dur=1.6, delay=2.6, exit=1), oimg('s-covered3.webp', CV_X, CV_Y, CV_W, CV_H, step=1, exit=2, anim='fade', dur=.8, delay=3.0), oimg('s-pooled2.webp', CV_X, CV_Y, CV_W, CV_H, step=2, anim='fade', dur=.3)]      # 수조도 메인 화면의 전기차에 내려앉는다(cut/r62_pooled.py)
        e += [outjet(1090, 860, (850, 640), delay=.9, dur=.5, anim='fade', exit=1), outteam(1090, 860, delay=.3, dur=.3, anim='fade'), oimg('s-flamev.webp', 1178, 205, 150, 180, anim='fade', dur=2.0, delay=3.0, exit=4), oimg('s-flamev.webp', 1150, 300, 220, 250, anim='fade', dur=2.0, delay=2.0, exit=4)]
        e += otag(850, 560, '먼저 배터리 냉각', TEAL, side='l', delay=3.2, exit=1) + otag(1330, 300, '3층 불이 4층으로', RED_, side='r', delay=4.0, exit=1) + otag(1330, 300, '3층 불이 4층으로', RED_, side='r', step=3, delay=.3, exit=4)
        tv = pp(840 / 19.2, 640 / 10.8); e += lens('s-lens-cover2.webp', 790, 40, 610, 512, '질식소화덮개 — 주변으로 번지는 것을 막는다', to=tv, col='#5CB8EE', step=1, delay=.2, exit=2) + lens('s-lens-pool2.webp', 790, 40, 610, 512, '이동식 소화수조 — 온도가 내려간 뒤 담가 식힌다', to=tv, col='#5CB8EE', step=2, delay=.2, exit=3)
        e += otag(1330, 300, '4층 — 사다리차로 구조', OR, side='r', step=4, delay=.5) + otag(1330, 440, '3층 — 두 번째 방수', TEAL, side='r', step=4, delay=1.1)
        e += [img('s-order-lad-a.svg', 650, 190, 700, 300, rot=180, step=4, delay=.8, anim='wipe', dur=1.1, rd=0), img('s-order-wat-a.svg', 520, 465, 160, 180, step=4, delay=1.5, anim='wipe', dur=.7, rd=0)]      # 명령이 향하는 곳(cut/r71_order.py, 7회차)
    col = '#E8590C' if A else '#2F86D6'
    e += [S(24, 40, 760, 78, 'rgba(8,13,28,.94)', shape='round', radius=10, anim='wipe', dur=.6), S(24, 40, 78, 78, col, k, 44, '#FFFFFF', shape='round', radius=10, anim='fade'), T(124, 56, 640, 48, '구조를 계속했다' if A else '전기차를 먼저 막았다', 38, '#FFFFFF', 800, lh=1.3, ls=-0.04, anim='mask', delay=.3)]
    b = dict(anim='fade', delay=.8); y = 130      # 아래쪽은 도구 막대가 올라와 가린다 → 제목 밑에 둔다
    e += [dict(S(24, y, 240, 60, 'rgba(8,13,28,.94)', ('B' if A else 'A') + '를 골랐다면?', 28, '#FFFFFF', shape='round', radius=8, stroke='#2F86D6' if A else '#E8590C', sw=3, **b), link='slide:sc-risk-' + ('b' if A else 'a')), dict(S(276, y, 270, 60, '#F8F8F6', '판단 예시 보기', 28, '#17181A', shape='round', radius=8, **b), link='slide:sc-risk@end')]
    return e


def zone(x, y, rx, ry, rgb, **k):
    """점선 구역(위험구역 · 직전대기 · 자원대기소)"""
    cx, cy = PX0 + x * PSC, PY0 + y * PSC; a, b = rx * PSC, ry * PSC
    return S(cx - a, cy - b, 2 * a, 2 * b, 'rgba(%s,.16)' % rgb, shape='ellipse', radius=round(b), stroke='rgb(%s)' % rgb, sw=5, dash=1, anim='pop', **k)


def outteam(x, y, h=160, **k):
    """바깥에서 물을 뿌리는 방수조 2명. x · y = 관창수 발(예전 그림 px)"""
    w, H_ = h * 1.61, h * 1.10
    return oimg('s-team-d.png', x - w * .30, y - H_ * .985, w, H_, **k)


def outjet(x, y, to, h=160, **k):
    """바깥 방수조의 관창에서 to 로 뻗는 굵은 물줄기"""
    w, H_ = h * 1.61, h * 1.10
    nx, ny = x - w * .29, y - H_ * .523
    dx, dy = nx - to[0], ny - to[1]; L = math.hypot(dx, dy); a = math.atan2(dy, dx)
    W_ = L / .7125; Hj = W_ * .6875 * 1.05
    ox, oy = (470 / 480 - .5) * W_, (150 / 330 - .5) * Hj
    cx, cy = nx - (ox * math.cos(a) - oy * math.sin(a)), ny - (ox * math.sin(a) + oy * math.cos(a))
    return oimg('s-waterb.webp', cx - W_ / 2, cy - Hj / 2, W_, Hj, rot=round(math.degrees(a), 1), **k)


def zfire(w=230, **k):
    """단면 안에서 불이 옆으로 번진다(전략 전환 신호): 움직이는 불꽃 셋 + 검은 연기"""
    o = []
    for q, (px_, kw_, up) in enumerate(((1296, 1.25, 1.5), (1352, 1.05, 1.25))):      # 바닥에 붙은 넓은 불이 옆 · 위로 번진다
        x, y = zz(px_, 455); a = w * kw_; y += 66 - q * 5
        kk = dict(k, delay=round(k.get('delay', 0) + .7 * q, 2))
        o += [img('s-smokev.webp', PX0 + (x + a * .05) * PSC, (y - a * .95) * PSC, a * .78 * PSC, a * .87 * PSC, **kk), img('s-roomfire.webp', PX0 + (x - a / 2) * PSC, (y - a * .589 * up) * PSC, a * PSC, a * .589 * up * PSC, fit='fill', **kk)]
    return o


def glowat(x, y, rx, ry, **k):
    """눈이 가야 할 자리를 따뜻하게 밝힌다(화면 px)"""
    return shade('glow2', x - rx * 1.15, y - ry * 1.2, 2.3 * rx, 2.4 * ry, **{'anim': 'fade', 'dur': 1.0, **k})


RED_ = '#D9342B'


def _plates_move(shot, n):
    if shot == 'enroute':
        # 드론이 뒤따르며 찍은 출동(2026-12-26 사용자 요청): 펌프차 · 물탱크차 · 구급차가 함께 달리고 가는 길이 주황 띠로 보인다(town/town.py loop) → 클릭 2 = 펌프차 운전실 시점(좁은 길) → 마지막 클릭 = 네거리를 돌아 불난 빌라 앞에 섬(town.py arr)
        FX0 = -232
        e = [img('v-follow-e.jpg', FX0, 0, 1920, 1080, vsrc='media/firstin-v-follow-e.mp4', anim='none', sfx='siren', sfxVol=.5, sfxDur=8),
             img('v-povgo-g.webp', -205, 0, 1920, 1080, vsrc='media/firstin-v-povgo-g.mp4', step=2, anim='fade', dur=.6, sfx='siren', sfxVol=.4, sfxDur=6),
             dict(img('v-follow-arr-e.jpg', FX0, 0, 1920, 1080, vsrc='media/firstin-v-follow-arr-e.mp4', loop=False, step=n, anim='fade', dur=.5, sfx='siren', sfxVol=.5, sfxDur=11), loopAt=13.3)]
        e.append(S(1456, 0, 464, 1080, '#14161D', shape='rect', radius=0, anim='none'))      # 평가표 판 뒤
        e += [S(60, 64, 210, 70, NAVY, '출동중', 32, '#FFFFFF', radius=8, rd='t', exit=2, delay=.6, anim='wipe'), S(60, 64, 10, 70, TEAL, shape='rect', radius=0, exit=2, delay=.6, anim='fade')]
        e += [S(60, 916, 330, 60, NAVY, '주황 띠 = 가는 길', 28, '#FFFFFF', radius=8, rd='t', exit=2, delay=1.4, anim='wipe'), S(60, 916, 10, 60, OR, shape='rect', radius=0, exit=2, delay=1.4, anim='fade')]
        e += [S(60, 64, 700, 70, NAVY, '펌프차 운전실　4층 빌라 · 3층 화재', 32, '#FFFFFF', radius=8, rd='t', step=2, exit=n, anim='wipe'), S(60, 64, 10, 70, RED_, shape='rect', radius=0, step=2, exit=n, anim='fade')]
        (wx, wy), (vx, vy) = ARRQ(-3.4, -4.8, 7.7), ARRQ(-3.0, -4.66, 10.7)
        # 표시 자리(2026-12-27 사용자 요청): 「3층 화재」 = 불이 난 창 바로 옆, 「4층 구조대상자」 = 구조대상자와 검은 연기 사이. 검은 연기를 한 겹 더 피운다
        # (2026-12-28) 두 표시는 이제 영상 안에 함께 그린다(town/arr_post.py) — 여기 만든 것은 다음 장(22쪽)의 정지 그림 위에만 쓰고 이 장에서는 뺀다. 숫자 = 영상 마지막 장에서 잰 창의 자리
        e += tagat(FX0 + 361.9, 389.1, '3층 화재', RED_, side='r', step=n, delay=12.4) + tagat(FX0 + 349.8, 296.1, '4층 구조대상자', OR, side='r', step=n, delay=13)
        e += [img('s-vicwin-a.webp', 1484, 446, 388, 256, fit='cover', radius=10, step=n, anim='zoom', dur=.6, delay=12.9), S(1484, 662, 388, 40, 'rgba(10,17,38,.9)', '4층 구조대상자 1명', 26, '#FFFFFF', shape='rect', radius=0, step=n, anim='fade', delay=13.2, rd=0), S(1484, 446, 388, 256, 'rgba(0,0,0,0)', shape='round', radius=10, stroke=OR, sw=4, step=n, anim='fade', delay=13)]
        return e
    if shot == 'declare':
        P, Tk, sl = (1212, 853), (1730, 760), -.24
        e = [splate('street')]
        e += [spr('tank-c', *Tk, frm=along(Tk, 900, sl), delay=1.4, dur=4.4, ease='out'),
              spr('pump-c', *P, frm=along(P, 1150, sl), delay=.4, dur=4.4, ease='out', sfx='siren', sfxVol=.45, sfxDur=8),
              ambul(anim='path', path='M 1840 538 L 764 812 L 600 854 C 450 892 300 787 171 819.8', delay=3.4, dur=6.4, ease='out'), front('street')]      # 구급차는 마지막에 건너편 차로로 들어와 펌프차를 다 비켜 지난 뒤 제자리로 붙어 의료소 자리에 선다(2026-12-27 사용자 요청)
        # 클릭 1: 하차 — 진압대원 · 지휘관이 걸어 나오고, A · B방면 모서리 길가에 임시의료소와 구급차가 자리 잡는다
        e += [rear(1140, 1015, step=1, delay=.4, anim='fade', dur=.7), rear(1222, 1000, step=1, delay=.9, anim='fade', dur=.7), chief(1475, 905, False, step=1, delay=.4, anim='fade', dur=.7)]
        e += [oimg('s-tent3-dl.png', 617, 728, 394.8, 394.8, step=1, delay=3.0, anim='fade', dur=.8)]      # 바퀴 · 발판이 온전한 구급차와 3D 천막(cut/r16_med.py)
        e += otag(1475, 815, '현장지휘관', step=1, delay=2.8, exit=2) + otag(690, 836, '임시의료소 · 구급차', '#5C7CA8', step=1, delay=4.3, exit=2)
        e += [splate('cmd', 2)] + ptag(69.7, 71, '지휘권 선언', OR, step=2, delay=.8)
        return e
    FIRE4, FIRE3, DOOR, CMD = (64.8, 25), (64.8, 38), (70.5, 62), (69.7, 71)
    if shot == 'sizeup':
        # 현장지휘관이 차에서 걸어 나와 건물이 다 보이는 자리에 선다
        e = [splate('cmd0'), chief(1235, 900, delay=.6, anim='fade', dur=.8)] + otag(1235, 795, '현장지휘관', delay=1.4, exit=1)
        e += opin(1150, 462, 'fire', '3층 화염 · 연기', RED_, side='l', step=1, exit=2) + opin(1156, 312, 'person', '4층 구조대상자 1명', OR, side='l', step=1, exit=2, delay=.7)
        # 클릭 2(방면 지정)는 화면 전체 360도 영상(town.py orb → post.py)으로 — 맨 위에 얹으려고 장을 다 만든 뒤 ORB25 에서 넣는다
        cx, cy = PX0 + 1235 * PSC, PY0 + 980 * PSC      # 현장지휘관 발밑
        e += [S(cx - 110, cy - 34, 220, 68, 'rgba(22,160,170,.26)', shape='ellipse', radius=34, stroke='#2FB4C2', sw=5, anim='pop', step=3)]
        e += opin(1235, 772, 'flag', '고정지휘 위치', TEAL, side='l', step=3, delay=.3)
        return e
    if shot == 'strategy':
        # 클릭 1: 진입조 2명이 차에서 출입구로 걸어간다 → 호스를 편 그림 → 건물 안(단면)으로 들어가 계단으로 3층까지 올라가 물을 뿌린다.
        # 클릭 2 ~ 4: 만약의 장면 — 올바른 진입 → 확인 없이 열어 백드래프트 → RIT 구조(2026-12-29 사용자 요청 「그 사이에 넣고 끝나면 다시 방어전략으로」, 부록 2의 영상을 함께 쓴다)
        # 클릭 5: 불이 커지고(전환 신호), 진입조가 계단으로 물러난다(방어 전환 = 대원 철수 먼저).
        w1 = walker('en', (1385, 775), (1650, 915), step=1, delay=.1, sc=.9); w2 = walker('en', (1440, 790), (1715, 925), step=1, delay=.5, sc=.9)
        t = max(w1['dur'] + .1, w2['dur'] + .5)
        ent = splate('entry', 1); ent['delay'] = round(t, 2)
        cz = splate('cutz2', 1); cz['delay'] = round(t + 1.6, 2)
        A1, A2 = (1396, 472), (1440, 474)
        kw = dict(sc=ZSC, inside=True, walkT=.34)
        f1 = walker('en', zz(A1[0], A1[1] - ZFH), zfeet(UP[:2]), step=1, delay=round(t + 2.8, 2), exit=2, exitAnim='none', **kw)
        f2 = walker('en', zz(A2[0], A2[1] - ZFH), zfeet(UP[:2]), step=1, delay=round(t + 3.8, 2), exit=2, exitAnim='none', **kw)
        tj = round(max(t + 2.8 + f1['dur'], t + 3.8 + f2['dur']) + .1, 2)
        cz2 = splate('cutz2', 1); cz2.update(delay=tj, dur=.4)          # 걸어온 두 사람이 자리를 잡으면 방수 자세로 바뀐다
        back = lambda a: [zz(a[0], a[1] - ZFH)] + zfeet([UP[1]])
        b1 = walker('en', zfeet([UP[0]])[0], back(A1), step=5, delay=1.8, flip=True, **kw)
        b2 = walker('en', zz(1513, 537 - ZFH), back(A2), step=5, delay=1.2, flip=True, **kw)
        return ([splate('cmd')] + ptag(*CMD, '현장지휘관', exit=1) + [w1, w2, ent, chief(CM[0], CM[1], step=1, delay=round(t, 2)), cz]
                + [f1, f2, cz2, zteam(step=1, delay=tj, exit=2), zjet(step=1, delay=round(tj + .6, 2), exit=2)]
                + ztag(1400, 372, '공격전략 — 3층 진입', OR, step=1, delay=round(t + 2.4, 2), exit=2) + ztag(1132, 452, '발화점 — 거실 전기히터', RED_, side='l', step=1, delay=round(t + 3.4, 2), exit=2)
                + whatif() + [splate('cutz2', 5)] + zfire(step=5) + [b1, b2]
                + ztag(1462, 380, '전환 신호 — 화세 확대', RED_, step=5, delay=.4) + ztag(1500, 510, '대원 철수 먼저', TEAL, side='r', step=5, delay=1.6))
    if shot == 'priority':
        # 클릭 1: 출입구(대원안전). 클릭 2: 건물로 당겨 들어가며 정면 벽이 걷힌다(단면) — 구조대원 2명이 계단으로 4층까지 올라가 구조대상자에게 간다.
        # 클릭 3: 진압대원 2명이 3층 불 난 방으로 들어가 불에 방수한다.
        kw = dict(sc=ZSC, inside=True, walkT=.34)
        r1 = walker('re', zz(1310, 347 - ZFH), zfeet(UP), step=2, delay=1.6, **kw)
        r2 = walker('re', zz(1356, 349 - ZFH), zfeet(UP), step=2, delay=2.8, **kw)
        f1 = walker('en', zz(1396, 472 - ZFH), zfeet(UP[:2]), step=3, delay=.2, **kw); f2 = walker('en', zz(1440, 474 - ZFH), zfeet(UP[:2]), step=3, delay=1.1, **kw)
        tj = round(f2['dur'] + 1.2, 2); cz2 = splate('cutz2', 3); cz2.update(delay=tj, dur=.4); st4 = dict(sc=ZSC, inside=True, step=3, anim='fade', dur=.3, delay=tj)
        gx, gy = pp(*[v / d for v, d in zip(zz(1285, 312), (19.2, 10.8))])
        return ([splate('entry'), splate('cutz2', 2)] + cmdr_at(exit=2) + [ring(1360, 700, TEALC, step=1, exit=2)] + ptag(*DOOR, '① 대원안전 — 2인 1조', TEAL, step=1, exit=2)
                + [glowat(gx, gy, 230, 96, step=2, delay=2.0), r1, r2]
                + [f1, f2, cz2, glowat(gx, gy, 230, 96, step=3, delay=tj), crew(*zz(1310, 347 - ZFH), name='re0', **st4), crew(*zz(1356, 349 - ZFH), name='re0', **st4), zteam(step=3, delay=tj), zjet(step=3, delay=round(tj + .6, 2))]
                + ztag(1380, 262, '② 인명구조 — 4층', OR, step=2, delay=1.2)
                + ztag(1440, 382, '③ 화점 진압 — 3층', RED_, step=3, delay=.3))      # ② 표시는 나중에 겹쳐 오는 단면 그림보다 위에 있어야 끝까지 보인다
    if shot == 'deploy':
        # 클릭 3: 후착대가 소화전 옆 옆길에 들어와 대기 1단계로 선다(자원대기소 = 대기 2단계는 한 블록 떨어진 아래쪽 길 — 36쪽 설명과 맞춤, 2026-12-28). 클릭 5: 1선 펌프의 펌프실 문이 열리고, 소화전 · 물탱크차의 호스가 보수구에 물린다 + 돋보기
        LP, RB, GB, BB = (2395, 560), '200,69,44', '47,180,194', '74,134,232'
        AX, AY, AW, AH = ATKBOX
        LQ = late(drive=3); LQ5 = late(step=5, key=False, anim='none')
        d2 = splate('deploy2', 5)
        return ([splate('deploy')] + [LQ[0], zone(2290, 330, 250, 150, GB, step=3, delay=2.6, exit=4)] + LQ[1:] + [zone(2286, 1244, 185, 84, BB, step=2, delay=.7, exit=4)] + otag(1311, 802, '현장지휘관', side='l', exit=1) + ptag(63.4, 39, '발화층(3층)', RED_, side='l', step=1, exit=2) + ptag(62.6, 27.5, '직상층(4층)', OR, side='l', step=1, delay=.3, exit=2)
                + [zone(1350, 720, 330, 130, '217,52,43', step=2, exit=4), zone(1085, 1000, 210, 78, '240,134,58', step=2, delay=.35, exit=4)]
                + [strip('en12-d', 116, [(-150, 990), (215, 902)], (387, 811), step=2, delay=.2, dur=2.9, walkT=.2, flip=True, vanish=True, exit=4), strip('en12-d', 116, [(-70, 990), (290, 908)], (455, 819), step=2, delay=.2, dur=2.9, walkT=.2, flip=True, vanish=True, exit=4)]      # 길 왼쪽에서 의료소 앞을 돌아 걸어와 선다
                + [rear(1040, 940, step=2, delay=3.0, dur=.3, anim='fade', exit=4), rear(1130, 948, step=2, delay=3.0, dur=.3, anim='fade', exit=4)]
                + opin(1210, 690, 'n1', '위험구역', RED_, side='l', step=2, exit=4) + opin(1085, 850, 'n2', '직전대기', OR, side='l', step=2, delay=2.4, exit=4)
                + opin(2286, 1225, 'n3b', '자원대기소', '#2F6FD0', side='l', step=2, delay=1.2, exit=4) + otag(2165, 190, '후착(3착 이후) 펌프차 · 물탱크차 — 대기 1단계', TEAL, side='l', step=3, delay=3.4, exit=4)
                + otag(1660, 690, '1선 펌프', OR, step=4, exit=5) + otag(1985, 535, '중요탱크', OR, step=4, delay=.4, exit=5)
                + [d2] + LQ5 + [ring(2252, 470, REDC, r=58, step=5, delay=.5), *hyd(step=5, delay=.9, anim='fade', dur=.9), sig((2244, 460), (2140, 616), '#2FB4C2', step=5, delay=1.5, dur=1.0), ring(2150, 612, TEALC, r=52, step=5, delay=2.4)]
                + lens('s-lens-tank2.webp', 34, 96, 440, 400, '① 소화전 → 중요탱크', step=5, delay=1.7, exit=6)
                + [sup('d', step=5, delay=3.6, anim='fade', dur=.9), sig((2009, 666), (1677, 850), '#2FB4C2', step=5, delay=4.2, dur=1.1)]
                + otag(2262, 425, '소화전', RED_, step=5, delay=.6) + otag(1975, 535, '중요탱크', OR, step=5, delay=.9) + otag(1560, 690, '1선 펌프', OR, step=5, delay=3.6)
                + lens('s-lens-pump-b.webp', 34, 560, 440, 400, '② 중요탱크 → 1선 펌프', to=pp(1655 / 19.2, 868 / 10.8), step=5, delay=4.6, exit=6)
                # 클릭 6: 물의 마지막 자리 — 1선 펌프에서 호스를 늘여 대원 2명이 관창을 잡고 문 앞에서 진입 대기(2026-12-26 사용자 요청)
                + [oimg('s-atkcrew.webp', 1284, 650, 222, 160, step=6, anim='fade', dur=.6), oimg('s-atk-c.webp', AX, AY, AW, AH, step=6, delay=.5, anim='fade', dur=.8), sig((1655, 884), (1450, 750), '#2FB4C2', step=6, delay=1.0, dur=1.2, exitAnim='fade')]
                + lens('s-lens-atk-b.webp', 34, 96, 470, 438, '③ 1선 펌프 → 관창(진입 대기)', to=pp(1326 / 19.2, 722 / 10.8), step=6, delay=2.1))
    if shot == 'assign':
        # 현장지휘관이 대원 2명에게 손으로 가리키며 지시한다. 클릭 1: 무전이 후착 펌프차로 → 후착 진압대원 2명이 D방면(인접 건물 쪽)에서 방수한다. 클릭 2: 결과 보고가 돌아온다
        C2 = (1136, 885); LP = (2395, 560); TM = (2085, 772)      # 후착 펌프차는 뒤로, 방수조는 두 펌프차 사이 빈 도로에(차 · 서 있는 대원과 겹치던 것을 2026-12-25 고침). 방수하는 동안 서 있는 대원은 두지 않는다
        return ([splate('assign'), front('assign')] + late(hose='e') + [strip('en12-d', 108, (1330, 508), (1152, 630), step=1, delay=.85, dur=1.9, walkT=.2, vanish=True), strip('en12-d', 108, (1282, 530), (1066, 652), step=1, delay=.85, dur=1.9, walkT=.2, vanish=True)] + otag(1104, 780, '현장지휘관')
                + [ring(C2[0], C2[1], TEALC, step=1, exit=2), sig(C2, LATEP, '#2FB4C2', step=1, dur=1.0, exit=2, exitAnim='fade'),
                   outjet(*TM, (1690, 430), step=1, delay=3.4), outteam(*TM, step=1, delay=2.75, dur=.3)]
                + otag(1700, 390, 'D방면 — 연소확대 방지', OR, step=1, delay=3.8)
                + [sig((1960, 660), C2, OR, step=2, dur=1.1), ring(C2[0], C2[1], ORC, step=2, delay=1.1)]
                + ptag(62.6, 27.5, '직상층 확인으로 조정', TEAL, side='l', step=2, delay=1.2))
    if shot == 'request':
        # 클릭 1: 현장지휘관의 무전이 119종합상황실(왼쪽 위 미니어처)로 간다. 클릭 2: 한 번 더(대응단계 건의) → 요청한 구급차 · 사다리차가 도착한 그림으로 넘어간다
        RX, RY, RW, RH = 30, 34, 340, 199      # 건물(구조대상자 창)을 가리지 않는 크기
        room = ((RX + RW / 2 - PX0) / PSC, (RY + RH - 62 - PY0) / PSC)
        arr = splate('request', 2); arr.update(delay=2.4)
        box = [S(RX - 6, RY - 6, RW + 12, RH + 62, '#0F1830', shape='round', radius=12, stroke='#FFFFFF', sw=3, anim='fade'), img('g-control2.jpg', RX, RY, RW, RH, fit='cover', radius=7),
               S(RX + 8, RY + RH + 12, 8, 34, '#2FB4C2', shape='rect', radius=0, anim='fade'), T(RX + 26, RY + RH + 8, RW - 30, 44, '119종합상황실', 30, '#FFFFFF', 800, lh=1.4, rd='t', anim='fade')]
        fr = (CM[0], CM[1] - 70)
        aer = bimg('aerial-e', (1240, 430, 1790, 800), 170, 20, step=2, sfx='siren', sfxVol=.3, sfxDur=4)      # 사다리차는 가까운 차로로 들어와 물탱크차 뒤에 선다(급수 호스를 밟지 않게)
        aer.update(anim='path', path='M %.1f %.1f L %.1f %.1f' % (aer['x'] + aer['w'] / 2 + 620, aer['y'] + aer['h'] / 2 - 150, aer['x'] + aer['w'] / 2, aer['y'] + aer['h'] / 2), dur=3.4, delay=2.0, ease='out')
        return ([splate('entry')] + cmdr_at('r', exit=2) + [sup('e'), arr] + late(key=False) + late()[4:6] + [aer, front('entry', step=2, anim='none')] + [sup('r', step=2, delay=2.6, anim='fade', dur=.8)] + box
                + [ring(*fr, TEALC, step=1, exit=2), sig(fr, room, '#2FB4C2', step=1, dur=1.3, exit=2, exitAnim='fade'), sig(fr, room, '#2FB4C2', step=1, dur=1.3, delay=.35, exit=2, exitAnim='fade'), ring(room[0], room[1], TEALC, r=60, step=1, delay=1.3, exit=2)]
                + [sig(fr, room, '#FF6A3D', step=2, dur=1.3), sig(fr, room, '#FF6A3D', step=2, dur=1.3, delay=.35), ring(room[0], room[1], REDC, r=60, step=2, delay=1.3)]
                + otag(1030, 850, '구급차 추가 도착', TEAL, step=2, delay=3.6) + otag(2230, 520, '사다리차 도착', OR, side='l', step=2, delay=5.4))
    if shot == 'risk':
        # 클릭 1: 드론이 이착륙장에서 떠올라 건물을 한 바퀴 돌고(약 8초), 옥상 높이에 멈춰 조명으로 옥상을 비춘다 → 지휘관 앞 화면에 옥상의 구조대상자가 보인다
        # 클릭 2: 조명이 건물 앞을 비추고 외장재 · 유리가 떨어져 부서진다. 클릭 3: 진입 금지 구역, 그 자리의 대원이 물러난다
        LT = 12.0
        orb = oimg('s-orbit6.webp', 731.25, 0, 1137.5, 1075, step=1, delay=.4, dur=.3, exit=2)
        man = oimg('s-roofman2.png', 1202, 62, 102, 142, step=1, delay=LT, anim='fade', exit=2)      # 드론이 다 돌기 전에 넘겨도 클릭 2부터는 바로 보이게 한 번 더 놓는다
        G1, G2 = (1085, 812), (1145, 818); C38 = (1262, 885)
        cx, cy = 1050, 800
        away = []      # 진입 금지 구역의 대원 2명은 화면 밖으로 물러난다(빈 구역이 뜻을 보여 준다)
        return ([splate('entry'), scar('a', step=2, delay=.62, anim='fade', dur=.15), scar('b', step=3, delay=1.5, anim='fade', dur=.15)] + late(lad=True) + spot('entry', step=2, dur=.6)[:1] + [oimg('s-lz4-d.png', 790, 902, 440, 184.6), oimg('s-lit-roof.webp', 1000, 0, 600, 240, step=1, delay=LT - .4, dur=.8), man, oimg('s-roofman2.png', 1202, 62, 102, 142, step=2, anim='fade', dur=.4)]
                + [chief(*C38)] + otag(C38[0] + 34, C38[1] - 72, '현장지휘관', side='r', exit=1)
                + [rear(*G1, step=0, exit=5), rear(*G2, step=0, exit=5)]
                + otag(1128, 1040, '드론 조종자', TEAL, side='r', step=1, delay=1.7, exit=2) + otag(1251, 78, '옥상 구조대상자 1명', OR, step=1, delay=LT + .8, exit=2)
                + [orb, oimg('s-hover.webp', 756.25, 0, 300, 187.5, step=1, delay=13.25, dur=.3, exit=2), oimg('s-cone-roof.webp', 731.25, 0, 1137.5, 1075, step=1, delay=LT - .4, dur=.7, exit=2)] + spot('entry', step=2, dur=.4)[1:]
                + [monitor(1400, 972, step=1, delay=.3, dur=.3)] + lens('s-view360-c.webp', 886, 34, 552, 371, '드론 영상 — 360도 · 옥상층', to=pp(1478 / 19.2, 768 / 10.8), step=1, delay=.3, exit=2)
                + [oimg('s-debris.webp', 850, 368, 420, 560, step=2, delay=.5, dur=.1)] + otag(1010, 560, '낙하물 — 외장재 · 유리', RED_, side='l', step=2, delay=.2, exit=3)
                + ptag(66.6, 41, '연소 확대 징후', OR, side='r', step=2, delay=1.6, exit=3)
                + [oimg('s-debris.webp', 862, 366, 420, 560, step=3, delay=1.4, dur=.1)] + dilemma(3)
                + [zone(cx, cy + 45, 190, 84, '217,52,43', step=5), zone(836, 668, 150, 92, '217,52,43', step=5, delay=.5), ring(C38[0], C38[1] - 70, REDC, step=5)] + away
                + otag(cx, 800, '진입 금지', RED_, step=5, delay=.4) + otag(716, 668, '진입 금지', RED_, side='l', step=5, delay=.9))
    if shot in ('risk-a', 'risk-b'): return choice(shot[-1].upper())
    if shot == 'radio':
        C0 = (1327, 850); RT = ((808 - PX0) / PSC, (500 - PY0) / PSC)

        def say(x, y, k, t, col, n):      # 무전 한 마디: 앞 칸 = 네 박자 가운데 무엇인지, 뒤 = 실제 말
            d = round(.5 + 1.7 * n, 2); q = dict(step=1, exit=2); w = round(tw_(t, 29, -.03) + 132); x = min(x, 1444 - w)
            return [S(x, y, w, 60, 'rgba(11,17,33,.93)', shape='round', radius=8, stroke=col, sw=2, anim='pop', dur=.4, delay=d, **q), S(x, y, 84, 60, col, shape='round', radius=8, anim='pop', dur=.4, delay=d, **q),
                    T(x, y + 12, 84, 36, k, 26, '#FFFFFF', 800, 'center', ls=-0.02, anim='fade', delay=round(d + .1, 2), **q), T(x + 98, y + 9, w - 100, 42, t, 29, '#FFFFFF', 700, 'left', ls=-0.03, anim='mask', dur=.6, delay=round(d + .2, 2), **q)]
        # 클릭 1: 문 앞 인도에 선 진압대원 2인 1조(관창 — r6_radiocrew.py)와 네 박자(호출 → 응답 → 송신 → 복창)를 주고받는다. 클릭 3: 4층에서 우선순위보고(빨강)가 날아온다
        return ([splate('cmd'), scar()] + late(lad=True, hose='r') + spot('cmd') + [monitor(1108, 975, live=True)] + ptag(*CMD, '현장지휘관', exit=1)
                + [img('s-radiocrew.webp', 744, 504, 240, 148, step=1, anim='fade', dur=.5)]
                + [sig(a, b, c, step=1, dur=.7, delay=round(.1 + 1.7 * n, 2), exit=2, exitAnim='fade') for n, (a, b, c) in enumerate(((C0, RT, '#2FB4C2'), (RT, C0, OR)) * 2)]
                + [S(PX0 + q_[0] * PSC - 14, PY0 + q_[1] * PSC - 14, 28, 28, c_, shape='ellipse', radius=14, stroke='#FFFFFF', sw=3, step=1, exit=2, anim='pop', dur=.4, delay=6.1) for q_, c_ in ((C0, '#2FB4C2'), (RT, OR))]      # 주고받기가 끝나면 점 색 = 그 사람 말풍선 색(신호가 도착한 색으로 남아 거꾸로 보이던 것, 2027-01-02)
                + say(938, 742, '호출', '진압1조, 여기 현장지휘관', TEAL, 0) + say(938, 812, '송신', '3층 잔불 정리, 2인 1조로 진입하라', TEAL, 2) + say(250, 470, '응답', '여기 진압1조', OR, 1) + say(250, 540, '복창', '3층 잔불 정리, 2인 1조 진입', OR, 3)
                + [ring(C0[0], C0[1], TEALC, r=70, step=2, exit=3)] + tagat(908, 752, '무전 통제 — 지휘관 중심', TEAL, side='r', step=2, exit=3)
                + [ring(1255, 325, REDC, step=3), sig((1255, 325), C0, '#FF5A4A', step=3, dur=1.1, delay=.4), ring(C0[0], C0[1], REDC, r=60, step=3, delay=1.5)]
                + ptag(62.6, 27.5, '우선순위보고', RED_, side='l', step=3))
    def watch(x, y, h=200, **k):
        """드론 화면을 보고 선 현장지휘관(2026-12-26 사용자 요청 41쪽): 모니터 오른쪽 앞에서 왼쪽 위 화면을 올려다본다. x · y = 발 가운데(예전 그림 px)"""
        w = h * 324 / 635; return dict(oimg('s-cmdr-hd2-d.webp', x - w / 2, y - h, w, h, **k), idle='breathe')
    if shot == 'safety':
        # 클릭 1: 건물 안(단면) — 4층 구조대원과 구조대상자(밝게), 3층 진압조. 클릭 2: 밖으로 — 복식사다리를 걸어 비상탈출로를 하나 더 만들고, 구조대원 2명(RIT)이 그 앞에 대기.
        # 클릭 3: 다시 안 — 긴급탈출: 안의 대원 4명이 계단으로 내려온 뒤, 밖의 집결지 그림으로 넘어간다.
        R1, R2, A1, A2 = (1310, 347), (1356, 349), (1396, 472), (1440, 474)
        c1 = splate('cutz2', 1); c1['exit'] = 2
        st = dict(step=1, anim='fade', delay=1.0, exit=2); sti = dict(st, sc=ZSC, inside=True)
        gx, gy = pp(*[v / d for v, d in zip(zz(1285, 312), (19.2, 10.8))])
        inside = [glowat(gx, gy, 260, 112, step=1, delay=1.0, exit=2), crew(*zz(R1[0], R1[1] - ZFH), name='re0', **sti), crew(*zz(R2[0], R2[1] - ZFH), name='re0', **sti), zteam(**st), zjet(**dict(st, delay=1.6))]
        # RIT 2명: 접은 복식사다리를 메고 천막 뒤로 뛰어와 → 세우고 → 줄을 당겨 뽑아 올리고 → 지휘관 옆에서 임무대기. 한 그림으로 이어진다(2026-12-26 사용자 요청, cut/r22_ladder.py)
        rr = [img('s-rit-ladder.webp', 540, 290, 480, 520, fit='fill', step=2, exit=3, anim='none')]
        rr += [oimg('s-tent3-dl.png', 617, 728, 394.8, 394.8, step=2, exit=3, anim='fade', dur=.35), oimg('s-amb3-dl.png', 285, 880, 370, 289.5, step=2, exit=3, anim='fade', dur=.35)]
        dn4 = lambda a: [zz(a[0], a[1] - ZFH)] + zfeet([UP[3], UP[2], UP[1]])
        dn3 = lambda a: [zz(a[0], a[1] - ZFH)] + zfeet([UP[1]])
        end = zfeet([UP[0]])[0]; kw = dict(sc=ZSC, inside=True, walkT=.30, flip=True, step=3)
        e1 = walker('re', end, dn4(R1), delay=1.2, **kw); e2 = walker('re', end, dn4(R2), delay=2.0, **kw)
        e3 = walker('en', end, dn3(A1), delay=1.0, **kw); e4 = walker('en', end, dn3(A2), delay=.3, **kw)
        T3 = round(max(e1['dur'] + 1.2, e2['dur'] + 2.0) + .4, 2)
        out3 = splate('rescue', 3); out3['delay'] = T3
        o2 = dict(step=2, exit=3)
        cx, cy = pp(79, 90)
        return ([splate('entry'), scar()] + late(lad=True) + spot('entry') + [oimg('s-roofman2.png', 1202, 62, 102, 142), monitor(1085, 1012, live=True, exit=1), watch(1196, 1076, exit=1), c1] + inside + ztag(1380, 262, '4층 구조대상자', OR, step=1, delay=1.4, exit=2)
                + [splate('entry', 2), scar(step=2, exit=3)] + late(step=2, lad=True, anim='none') + spot('entry', **o2) + rr + [oimg('s-roofman2.png', 1202, 62, 102, 142, **o2), monitor(1085, 1012, live=True, **o2), watch(1196, 1076, **o2)]
                + otag(1232, 985, '현장지휘관 — 드론 화면 확인', OR, side='r', exit=1)
                + otag(1478, 560, '비상탈출로', TEAL, side='r', step=2, delay=8.0, exit=3) + otag(1252, 766, 'RIT — 구조대원 2명', RED_, side='l', step=2, delay=11.2, exit=3)
                + [dict(e, rd='t') if e.get('type') == 'text' else e for e in lens('s-lens-ladder.jpg', 1150, 36, 280, 330, '복식사다리', to=pp(1487 / 19.2, 470 / 10.8), step=2, delay=8.4, exit=3)]      # 핵심 단어에도 같은 말이 있어 휴대폰 세로 읽기에서 두 번 나오지 않게(2026-12-28)
                + [dict(splate('cutz2', 3), src='media/firstin-g-cutz2-n-h-c3.jpg')] + zfire(230, step=3, delay=.6) + [e1, e2, e3, e4] + ztag(1500, 510, '긴급탈출 — 계단으로 철수', RED_, side='r', step=3, delay=.8)
                + [out3, scar(step=3, delay=T3, anim='fade', dur=1.2)] + late(step=3, lad=True, hose='r', delay=T3, anim='fade', dur=.6) + spot('resc2', step=3, delay=T3, dur=1.0) + [S(cx - 130, cy - 44, 260, 88, 'rgba(47,180,194,.24)', shape='ellipse', radius=44, stroke='#2FB4C2', sw=5, anim='pop', step=3, delay=round(T3 + .6, 2))]
                + [strip(n_, 136, (990 + i_ * 14, 736), t_, step=3, delay=round(T3 + .25 + i_ * .12, 2), walkT=.24) for i_, (n_, t_) in enumerate((('en12-d', (944, 786)), ('en12-d', (1000, 806)), ('re12-d', (1050, 788)), ('re12-d', (1102, 804))))]      # 빠져나온 4명이 원 안에 모인다
                # 구조대원 2명이 구조대상자(민간)를 들것에 태워 들고 나와 → 구급대원에게 들것째 인계 → 임시의료소로(2026-12-27 사용자 요청, cut/r51_litter.py · 구급대원 걸음은 cut/r63_medwalk.py — 앞에 기다리는 시간 LEAD = T3 가 들어 있다)
                + [img('s-litter-b.webp', 440, 480, 520, 360, fit='fill', step=3, anim='none')]
                + ptag(79, 77.5, '집결 · 인원점검', TEAL, step=3, delay=round(T3 + 4.6, 2)) + tagat(772, 518, '구조대 — 들것 구조', RED_, step=3, delay=round(T3 + 1.2, 2)) + tagat(642, 592, '들것째 구급대에 인계', OR, side='l', step=3, delay=round(T3 + 4.0, 2)) + tagat(470, 800, '임시의료소로 이송', '#2FB4C2', side='b', step=3, delay=round(T3 + 6.4, 2))
                + [S(40, 32, 760, 74, 'rgba(11,17,33,.94)', shape='round', radius=8, step=3, anim='wipe', dur=.6, delay=round(T3 + .2, 2)), S(40, 32, 10, 74, OR, shape='rect', radius=0, step=3, anim='fade', delay=round(T3 + .2, 2)), T(72, 44, 716, 52, '그 뒤 — 불을 끄고 2명 구조(옥상은 사다리차)', 34, '#FFFFFF', 800, lh=1.45, ls=-0.03, step=3, anim='mask', delay=round(T3 + .4, 2))])      # 긴급탈출 뒤 결과가 말없이 바뀌던 것(2026-12-28)
    if shot == 'handover':
        # 배경 · 펌프차 · 급수 수관은 처음부터 끝까지 그대로 둔다(2026-12-28 사용자 지적 「수관이 끊어져 보인다」 — 중간에 배경을 바꾸면 펌프차가 옮겨 가 물탱크차 수관이 이을 곳을 잃었다). 지휘차가 펌프차 앞에 서고, 지휘팀장이 내려 선착대장과 마주 선다.
        V = (1326, 972); man = lambda n, x, y, w, **k: dict(img('s-meet-%s.webp' % n, x, y, w, 162, fit='fill', **k), idle='breathe', rd=0)      # 사람 키 150
        e = [splate('entry'), scar()] + late(lad=True) + spot('entry') + [monitor(1019, 1037, 150, live=True), spr('van', *V, frm=along(V, 900, -.2), step=1, dur=3.4, ease='out', sfx='siren', sfxVol=.3, sfxDur=3.8), front('entry', step=1)]
        e += [watch(1119, 1088, 186, exit=2), man('r-c', 739, 738, 77.5, step=1, delay=3.7, dur=.8, anim='fade'), man('l-a', 648, 724, 105.7, step=2, dur=.5, anim='fade')]
        e += tagat(872, 690, '지휘팀장 도착', RED_, step=1, exit=2, delay=3.6)
        e += tagat(728, 735, '대면 인수인계', OR, step=2, exit=3)
        e += tagat(728, 735, '지휘권 인수 — 상급지휘관', RED_, step=3)
        return e
    if shot == 'qa':
        # 평가실(사용자 PC 가 그린 그림): 왼쪽 칸 = 선착대장 혼자, 오른쪽 칸 = 평가관 3명 — 벽으로 나뉘어 서로 얼굴을 보지 않는다
        w = 1452; h = w * 941 / 1672; y = 130
        return ([S(0, 0, 1920, 1080, '#CDD1FD', shape='rect', radius=0, anim='none'), img('g-evalroom3.jpg', 0, y, w, h, anim='fade', dur=1.0)]
                + tagat(300, y + 255, '선착대장 — 혼자', OR, delay=.7) + tagat(1040, y + 262, '평가관 3명 — 다른 칸', TEAL, delay=1.2)
                + [S(330, y + h + 14, 800, 60, NAVY, '서로 얼굴을 보지 않고, 목소리로 묻고 답한다', 30, '#FFFFFF', radius=8, anim='wipe', delay=1.8)])
    return None


MVNOTE = dict(
    enroute='장이 열리면 뒤에서 따라가며 내려다본 출동 행렬(펌프차 · 물탱크차 · 구급차)이 주택가를 계속 달린다 — 이름표가 차를 따라다니고 주황 띠가 가는 길이다(약 6초마다 이어서 되풀이). 클릭 2에 펌프차 운전실에서 본 좁은 출동길로 바뀐다 — 화물차 · 탑차 · 택시 · 승합차 등 서로 다른 주차 차량 여덟 대가 스쳐 지나가고, 멀리 집 너머로 연기가 보인다. 클릭 3에 다시 뒤에서 내려다본 시점으로 네거리를 돌아 불난 빌라 앞에 세 대가 차례로 선다(약 12초). 멈추면 3층 화재 · 4층 구조대상자 꼬리표가 붙는다 — 그때까지 말없이 화면을 보게 한다. 구급차는 소화전(빨간 기둥) 앞을 비우고 뒤에 선다.',
    declare='장이 열리면 펌프차 → 물탱크차 → 구급차 순서로 빌라 앞에 들어와 선다(약 8초). 구급차는 마지막에 건너편 차로로 들어와 펌프차를 비켜 지난 뒤 A방면과 B방면 모서리 길가에 선다. 누르지 않아도 저절로 이어진다 — 약 13초 뒤 진압대원과 현장지휘관이 내려 불이 난 건물을 바라보고 서고, 구급차 옆에 임시의료소가 자리 잡는다(평가표에는 없는 배경 요소). 다시 10초 뒤 지휘권 선언 그림으로 넘어간다. 먼저 넘기려면 누르면 된다. 다음 장으로는 저절로 넘어가지 않는다.',
    sizeup='장이 열리면 현장지휘관이 건물이 다 보이는 자리에 서서 건물을 바라본다. 클릭 2에 화면 전체가 드론 360도 영상으로 바뀐다(약 19초): A방면(주출입구) 앞에서 시작해 시계 방향으로 B · C · D 를 돌고 A 로 돌아온다. 방면마다 느려지므로 그때 방면 이름을 함께 소리 내어 부르게 한다. A 로 돌아와 멈추면 4층 창에 고리가 둘리고 왼쪽에 「4층 구조대상자 1명」 확대 창이 열린다. 오른쪽 위 나침반 = 위에서 본 건물과 드론 자리. B방면 골목의 전기차는 상황평가에서 놓치기 쉬운 것을 보여 주려고 넣은 배경 요소이며 평가표 세부지표에 적혀 있는 것은 아니다. 클릭 3에 지휘형태로 돌아온다. 드론 영상은 방면을 이해시키려는 설명 화면이다 — 선착대장이 도착 즉시 드론을 띄워야 한다는 뜻이 아니다.',
    strategy='클릭 1에 진압대원 2명이 출입구로 걸어간 뒤 건물 안(단면)으로 넘어가 계단으로 3층까지 올라가 방수한다(약 15초). 단면의 네 집은 서로 다른 가정이다: 1층 주방 · 식탁, 2층 아이 방, 3층 거실(불이 난 집), 4층 1인 가구 침실(구조대상자). 발화점은 3층 거실의 전기히터로 잡았다(교육용 가정 — 실제 원인은 화재조사로 밝힌다). 클릭 2 · 3은 「만약」의 장면(부록 2와 같은 영상)이다. 클릭 4에 불이 커지고 진입조가 계단으로 물러난다. 단면은 설명용 가상 구조다.',
    priority='클릭 2에 정면 벽이 걷혀 안이 보이고, 구조대원 2명(빨간 헬멧)이 계단으로 4층까지 올라가 구조대상자에게 간다. 클릭 3에 진압대원 2명이 3층 불 난 방으로 들어가 불에 방수한다. 단면은 설명용 가상 구조다.',
    deploy='클릭 2에 점선 원 세 개(위험구역 · 직전대기 · 자원대기소 — 한 블록 떨어진 아래쪽 길). 클릭 3에 후착 펌프차와 후착 물탱크차가 소화전 옆 옆길로 들어와 한 줄로 대기한다(대기 1단계, 청록 원). 자원대기소는 대기 2단계 자리라 따로 남아 있다 — 큰길은 뒤에 올 사다리차 자리로 비워 둔다. 이 두 대는 뒤 장면까지 계속 그 자리에 서 있다. 클릭 5에 1선 펌프의 펌프실 문이 열리고 조작 대원이 서며, 물길이 차례로 이어진다: ① 소화전 → 중요탱크(물탱크차), ② 중요탱크 → 1선 펌프. 왼쪽 돋보기 두 개가 위에서부터 그 순서로 연결 자리를 크게 보여 준다(하늘색 = 물이 흐르는 표시). 클릭 6에 1선 펌프에서 호스를 늘여(수관 연장) 대원 2명이 관창을 잡고 문 앞에서 진입을 기다린다 — ③ 1선 펌프 → 관창. "소화전의 물이 물탱크차, 펌프차를 거쳐 대원의 손끝까지 온다"고 한 줄로 짚는다.\n[확인 필요] 보수구 · 흡수구의 위치와 결합구 크기는 차량마다 다르다 — 우리 차량 기준으로 설명한다.',
    assign='클릭 1에 무전 점이 후착 펌프차로 날아가고 후착 진압대원 2명이 인접 건물 쪽(D방면)에 방수해 연소 확대를 막는다. 클릭 2에 결과 보고 점이 돌아온다.',
    request='왼쪽 위 = 119종합상황실 미니어처(무전을 받는 곳). 클릭 1 · 2에 현장지휘관의 무전 점이 상황실로 간다. 클릭 2 끝에 요청한 구급차가 도착하고, 사다리차가 오른쪽에서 들어와 물탱크차 뒤 가까운 차로에 선다(약 5초) — 급수 호스를 밟지 않는 자리다. 앞 장면의 물탱크차 · 급수 호스 · 후착대는 그대로 있다.',
    risk='클릭 1에 드론이 이착륙장에서 떠올라 건물을 한 바퀴 돌고(약 8초) 옥상 높이에 멈춰 조명으로 옥상을 비춘다. 현장지휘관 옆 영상송출장비(모니터 + 받침대)와 오른쪽 큰 화면에 드론 영상이 같은 순서로 나온다: A → B → C → D방면 → 옥상층(구조대상자 1명 — 시나리오의 둘째 구조대상자). 이 모니터는 이어지는 장면에도 켜져 있다. [주의] 영상은 우리 현장 그림의 벽면으로 만든 가상 영상이며, 그림에 없는 C · D방면은 A · B방면 벽을 응용한 모습이다. 클릭 2에 조명이 건물 앞을 비추고 외장재 · 유리가 떨어져 부서진다. 낙하물이 떨어지는 채로 클릭 3에 B방면 골목의 전기차가 열폭주한다(차 밑에서 뿜는 불줄기 · 잿빛 흰 연기, 오른쪽 위 확대 화면). 바로 앞이 임시의료소다. 클릭 4에 딜레마 — 할 수 있는 방수는 하나(가상 조건)인데 구조를 계속할지, 전기차를 먼저 막을지. 30초 동안 하나를 고르고 이유를 말하게 한다. 클릭 5에 두 곳 모두 진입 금지 구역이 쳐지고 그 자리의 대원이 화면 밖으로 물러난다. [딜레마 진행] 정답을 맞히는 문제가 아니라 근거를 말하는 연습이다. 화면의 「판단 예시」는 강사용 예시이며 공식 정답이 아니다. 근거: 현장지휘론 p.302 — 구조 가능한 구조대상자가 있으면 상당한 정도의 위험을 감수한다 · 구조 가능한 희생자는 모든 사고현장 작전에서 항상 1순위 · 아무리 많은 재산도 소방대원의 생명보다 가치 있는 것은 없다. 이어 묻기: 의료소는 누가 어디로 옮기나 / 방수할 차가 더 오면 어디에 쓰나 / 상황이 바뀌면 언제 결정을 바꾸나. [확인 필요] 전기차 화재의 방수 방법 · 안전거리 같은 수치는 소방청 전기자동차 화재대응 가이드 최신판으로 확인한 뒤 말한다(화면에는 넣지 않았다). 다음 장면부터 전기차는 불이 꺼진 뒤의 그을린 모습이다. 조명은 이어지는 대원안전 · 무전 · 인계 장면까지 켜져 있다. (도는 동안의 하늘색 삼각형 빛은 드론이 지금 어디를 찍는지 보여 주는 표시다 — 실제 장비가 레이저를 쏘는 모습이 아니다.) 드론은 위험요인을 찾는 수단의 예시이며 평가표 세부지표에 드론이 적혀 있는 것은 아니다.',
    **{'risk-a': '41쪽에서 A 상자를 누르면 오는 장(숨긴 장이라 차례로 넘길 때는 나오지 않는다). 4층 창가의 구조대상자가 사라지고(집 안에서 구조된 것) 구조대원 두 명이 어깨동무로 부축해 주 출입구로 내려온다. 그동안 전기차 불이 의료소 쪽으로 커진다. 클릭 1 = 얻은 것 · 치른 값, 클릭 2 = 그래서 덧붙일 명령. 한 번 더 넘기거나 [판단 예시 보기]를 누르면 41쪽 마지막 화면으로 돌아간다. 이 전개는 교육용 가정이며, 현실의 결과를 예측한 것이 아니다 — 정답을 가리는 것이 아니라 이유와 보완 명령을 말하게 하는 장이다.',
       'risk-b': '41쪽에서 B 상자를 누르면 오는 장(숨긴 장). 방수조가 전기차에 물을 뿌려 불길이 줄어드는 동안 3층 불이 4층 창으로 올라간다. 클릭 1 = 질식소화덮개를 씌우는 확대 화면, 클릭 2 = 이동식 소화수조를 세우고 물을 채우는 확대 화면, 클릭 3 = 얻은 것 · 치른 값, 클릭 4 = 덧붙일 명령. 한 번 더 넘기면 41쪽 마지막 화면으로 돌아간다. [근거] 순서와 장비 생김새는 2024 계양구 긴급구조종합훈련 드론 영상(드론 교안 9쪽 영상 24~31초)을 따랐다 — 회색 덮개를 씌운 채 대원들이 검은 팔각 수조를 들어 차 둘레로 내려놓는다. 물 → 덮개 → 수조로 이어지는 흐름은 YTN 2024-08-08 소방 훈련 보도(https://www.ytn.co.kr/_ln/0103_202408082322041845)와도 같다. 실물 수조 옆면은 흰 새매와 「인천소방」이고, 그림은 새매와 빨간 「119」로 그렸다. [확인 필요] 물 높이 · 필요 인원, 좁은 골목에서 수조를 놓을 수 있는지는 소방청 · 국립소방연구원 대응 지침 원문으로 확인하지 못했다. 덮개와 수조는 배터리 반응을 바로 끝내지 못할 수 있어 화면에 「진화」라고 쓰지 않았다. 이 전개는 교육용 가정이다. 전기차 배터리 화재는 물로 한 번에 꺼지지 않을 수 있어 화면에는 「억제」라고 적었다.'},
    radio='클릭 1에 현장지휘관과 문 앞 진압대원 2명이 호출 → 응답 → 송신 → 복창을 차례로 주고받는다(약 6초, 말은 교육용 예시). 클릭 3에 4층에서 우선순위보고(빨강 점)가 날아온다. 오른쪽 판 그림 = 건물 안에서 무전으로 긴급 보고하는 구조대원.',
    safety='클릭 1에 건물 안(단면) — 4층 구조대원과 구조대상자(밝은 곳), 3층 진압조. 클릭 2에 밖에서 복식사다리를 3층 창에 걸어 비상탈출로를 하나 더 만들고, 구조대원 2명(RIT)이 그 앞에 대기한다. 클릭 3에 다시 안 — 대원 4명이 계단으로 내려온 뒤(긴급탈출) 밖의 집결지 그림으로 넘어간다. 이어서 구조대원 2명이 구조대상자(민간)를 들것에 태워 주출입구로 들고 나오고, 마중 나온 구급대원 2명이 들것째 넘겨받아 임시의료소로 옮긴다 — 구조대상자를 다시 옮겨 싣지 않는다. 단면은 설명용 가상 구조다.\n긴급탈출 숫자(현장지휘론): "긴급탈출" 5회 반복, 사이렌 5초 취명 다섯 번 · 3초 간격(지속 반복), 1차 전파 뒤 2분 안에 2차 전파, 2차 뒤 5분 안에 인원점검.',
    handover='클릭 1에 지휘차가 달려 들어온 뒤 인수인계 그림으로 넘어간다. 두 사람 모두 지휘관이라 파란 헬멧이다. 팔을 뻗어 설명하는 왼쪽이 현장지휘관, 지휘차 앞에서 마주 보고 듣는 오른쪽이 지휘권을 받는 상급지휘관(지휘팀장)이다.',
    qa='왼쪽 칸 = 선착대장 혼자(무전기), 오른쪽 칸 = 평가관 3명. 벽으로 나뉘어 서로 얼굴을 보지 않는다(상호 블라인드). 평가실의 실제 모습은 운영기관마다 다를 수 있다.')


def scene_slide(i):
    n = len(i['keys'])
    els = plates_move(i['shot'], n + (1 if i['shot'] == 'enroute' else 0))
    els.append(S(24, 1026, 560, 40, 'rgba(11,17,33,.66)', '교육용 가정 · 실제 결과를 예측한 것이 아님' if i['shot'].startswith('risk-') else '교육용 가상 장면 · 지표마다 나눠 보여 줌 · 축척 아님', 24, '#D6DDEA', radius=6, weight=600, anim='none'))
    if i['shot'] == 'declare': els.append(S(600, 1026, 560, 40, 'rgba(11,17,33,.66)', '임시의료소는 배경(선착대장 평가 지표 아님)', 24, '#FFC9A6', radius=6, weight=600, step=2, anim='fade', delay=.4))      # 임시의료소 운영은 지휘대장 평가표의 지표(2026-12-28 검사 대비)
    els += panel(i)
    walk = ' '.join('(클릭 %d) %s — %s.' % (k + 1, lab, ' · '.join(ws)) for k, (si, lab, ws) in enumerate(i['keys'])) if i['shot'] != 'qa' else '(클릭 없음) %s — %s.' % (i['keys'][0][1], ' · '.join(i['keys'][0][2]))
    nclk = 0 if i['shot'] == 'qa' else n + (1 if i['shot'] in ('enroute', 'declare') else 0)
    notes = ('[시간] 약 %s분 · 클릭 %d번\n%s\n오른쪽 판 = 지금 다루는 지표 하나만(이름 · 배점 · 세부지표), 클릭마다 해당 세부지표가 밝아지고 아래에 핵심 단어가 뜬다. 핵심 단어는 외울 문장이 아니라 자기 말 속에 넣어야 할 낱말이다 — 교육생이 이 단어들을 넣어 직접 말해 보게 한다.\n[핵심 단어] %s\n[움직임] %s\n'
             '[주의] 핵심 단어는 해설집의 세부지표와 현장지휘론에서 강사가 고른 것이며 평가표에 적힌 문구가 아니다. 차량 편성 · 상황은 가상이고 장면은 축척이 아니다.\n[그림] 사용자 제공 미니어처 그림(firstin-g-*.jpg)과 거기서 오려 낸 조각. 불 · 연기는 모션 레퍼런스의 AI 영상에서 옮겼다.\n[출처] 선착대장 실기평가표 해설집 · %s'
             % ('3' if n >= 3 else '2', nclk, i['say'], walk, MVNOTE[i['shot']], i['src']))
    if not nclk: notes = notes.replace('클릭 0번', '클릭 없음(누르면 다음 장으로 넘어간다)').replace('클릭마다 해당 세부지표가 밝아지고 아래에 핵심 단어가 뜬다', '세부지표와 핵심 단어가 장을 열 때 함께 뜬다')
    return slide('sc-' + i['shot'], els, notes, '%d분' % (3 if n >= 3 else 2), '%s %s' % (CIRC[i['g'] - 1], GROUPS[i['g'] - 1][1]), bg={'fill': '#3A3753', 'off': True})


# 해설 장 그림: (그림, 가운데 x%, y%, 당기는 배율, 이름표) — 그 지표에서 눈이 가야 할 대상
FOCUS = dict(enroute=('enroute3', 40, 58, 1.12, '21쪽 마지막 도착 화면이 그대로 이어진다'), declare=('cmd', 71, 71, 1.35, '도착 직후의 현장지휘관'),
             sizeup=('cmd', 67, 40, 1.35, '3층 화염 · 4층 구조대상자'), strategy=('entry', 76, 66, 1.4, '출입구로 진입하는 대원'),
             priority=('entry', 65, 34, 1.5, '4층은 구조대원이 구조대상자에게, 3층은 진압대원이 방수 — 한 건물에서 순서가 보인다'), deploy=('entry', 80, 74, 1.25, '소화전 → 중요탱크 → 1선 펌프로 이어진 물길'),
             assign=('entry', 76, 66, 1.45, 'D방면에서 연소확대를 막는 방수조'), request=('cmd', 73, 70, 1.3, '요청으로 도착한 사다리차와 뒤따르는 차'),
             risk=('entry', 67, 40, 1.3, '불난 창 · 떨어진 외장재 · 골목의 전기차 불 — 안팎의 위험이 한눈에'), safety=('entry', 73, 62, 1.6, '집결 · 인원점검과 들것 인계'),
             radio=('cmd', 71, 71, 1.45, '무전하는 현장지휘관'), handover=('handover', 71.2, 78, 1.0, '대면 인수인계'), qa=('qa', 26, 50, 1.0, '평가실 — 선착대장이 있는 칸'))


# 화면을 채우는 그림(2026-12-28 「다음 페이지들도 이어서 업그레이드」): 클릭마다 한 묶음을 크게 보여 주고, 마지막 클릭에 세 줄 요약으로 모은다. 글 · 순서는 요약과 같다
# 장 → 묶음 셋: (칸 수, [(그림, 이름, 색)], 오른쪽 위 한마디, 번호)   그림 = cut/r59_thumb.py big(-ba) · wide(-ga · -ha)
# None = 큰 그림이 없는 줄(되풀이 · 막대) — 그 클릭에 앞의 줄까지 요약으로 모인다. 칸 수가 (2, 3) 이면 첫 줄 두 칸 · 둘째 줄 세 칸
_R, _B, _P, _T, _O = '#C93A2B', '#2F6FD0', '#7A5AC2', '#0B7A75', '#D9540F'
STAGE = {'strategy': [
    (3, [('act-ba', '공격', _R), ('def-ba', '방어', _B), ('both-ba', '병행', _P)], '병행 = 공격 + 방어를 동시에', None),
    (3, [('ball-ga', '화세 확대', None), ('crack-ga', '붕괴 징후', None), ('hot-ga', '연소 형태 급변', None), ('hyd-ga', '급수 제약', None), ('down-ga', '대원 위험 요인', None), ('def-ga', '방어로 전환', _B)], '', _R),
    (2, [('crew-ha', '대원 안전 확보', _O), ('sayh-ha', '상황 전파', _O), ('out-ha', '내부 대원 밖으로 철수', None), ('all-ha', '낙오 없게 관리', None)], '앞의 둘이 최우선', _O)],
 'sizeup': [
    (4, [('bld2-sa', '건물', None), ('use-sa', '용도', None), ('lay2-sa', '배치', None), ('vic-sb', '구조대상자', None), ('fire-sb', '화재', None), ('res2-sa', '자원', None), ('act-sa', '대응활동', None), ('sky2-sa', '날씨', None)], '', None),
    (2, [('sideA-ia', 'A 도로 쪽', _O), ('sideB-ia', 'B 왼쪽', _B), ('sideC-ia', 'C 뒷면', _P), ('sideD-ia', 'D 오른쪽', _T)], '모든 출동대가 같은 이름으로', None),
    (3, [('pin-ka', '고정', _O), ('run-ka', '이동', None), ('go-ka', '전진(임무병행)', None)], '3~4분 안에 해결 안 되면 고정', None)],
 'priority': [((2, 3), [('crew-ha', '대원안전', _O), ('resc-ia', '인명구조', _O), ('def-ja', '재산보호', None), ('burn-ja', '사고안정화', None), ('env-ja', '환경보호', None)], '', _O), None, None],
 'deploy': [(2, [('cut-ia', '발화층 · 직상층 먼저', _T), ('door-ib', '위험구역', None), ('near-ia', '직전대기', None), ('stage-ia', '자원대기소', None)], '', None), (0, [], '', None, dict(fn='standby')), None],
 'assign': [((2, 3), [('resc-ia', '생명보호', None), ('def-ia', '외부확대방지', None), ('go-ja', '내부확대방지', None), ('act-ja', '화재진압', None), ('burn-ja', '점검 · 조사', None)], '', 'RECEO'),
    (2, [('fire-ia', '목표', None), ('face-ib', '위치', None), ('act-ia', '수행 임무', None), ('lead-ia', '단위지휘관(지정 시)', None)], '', _B), None],
 'risk': [((2, 3), [('ball-ia', '내부 › 급격한 연소 확대', _R), ('crack-ia', '내부 › 붕괴 징후', _R), ('fall-ja', '외부 › 낙하물', _B), ('pole2-ja', '외부 › 전기', _B), ('gas2-ja', '외부 › 가스', _B)], '이해를 돕는 예(강사 정리)', None), None, None],
 'enroute': [      # 아래 여섯 쪽 = 2026-12-28 사용자 요청 「22, 25, 40, 44, 47, 52페이지도 이어서 보완해줘」(그림: cut/r72_six.py)
    ((3, 4), [('fire-jba', '재난유형', _T), ('size-jba', '규모', _T), ('vic-jba', '인명피해', _T), ('ctl-la', '신고자 추가정보', None), ('sky2-la', '날씨', None), ('dusk-lb', '시간대', None), ('tab-ln', '대상물 정보', None)], '', None, dict(rows=[('출동<br>지령', _T), ('출동<br>중', _O)])),
    (3, [('tab-kbn', '119현장지원<br>시스템 등', None), ('size-kba', '건물 정보 확인', _B), ('ctl-kba', '모자란 것은 상황실에', None)], '상황실에 다시 묻는다', _B, dict(link='>>')),
    ((2, 3), [('vic-jba', '구조대상자', _O), ('fire-jba', '위험요인', _O), ('pump-jba', '진압대', None), ('resq-jba', '구조대', None), ('amb-jba', '구급대', None)], '함께 출동하는 대 전체에 무전으로', None, dict(rows=[('중요<br>정보', _O), ('함께<br>출동', '#33415F')]))],
 'declare': [
    (3, [('arr-kba', '현장 도착', None), ('say-kba', '도착 보고 + 지휘권 선언', _T), ('gap-kba', '늦어지면 지휘 공백', _R)], '', None, dict(link='> ')),
    (2, [('pump-iba', '출동대 명칭', None), ('do-iba', '지휘권 장악', None), ('who-iba', '지휘관 신원', None), ('pin-ic', '지휘소 위치', None)], '네 가지를 함께 알린다', _B),
    (3, [('pin-kba', '적절한 지휘 위치', None), ('say-kba', '지휘 선언', None), ('do-kba', '지휘권 확립', _O)], '', None, dict(link='+='))],
 'request': [
    (3, [('lead-kba', '추가 소방력 판단', _T), ('say-kba', '일찍 요청', None), ('come-kba', '자원 도착', _O)], '도착까지 시간이 걸린다', _T, dict(link='>>')),
    (3, [('do-kba', '선착대장', None), ('ctl-kba', '상황실', _B), ('pol-kba', '현장에 필요한 유관기관', None)], '상황실을 통해 요청한다', _B, dict(link='>>')),
    (3, [('say-kba', '선착대장이 건의', None), ('gather-kca', '대응단계 발령', _O), ('icp-kca', '통제단 가동', _O)], '인천 기준 소방서 수 : 1단계 1 · 2단계 2~4 · 3단계 5 이상', None, dict(link='> '))],
 'safety': [
    ((3, 3), [('vic-jba', '위치', _T), ('two-jba', '인원', _T), ('carry-jba', '상태', _T), ('pcrew-jba', '진압대원', None), ('presc-jba', '구조대원', None), ('pems-jba', '구급대원', None)], '모든 출동대에 공유 · 전파', None, dict(rows=[('공유<br>정보', _T), ('받는<br>사람', '#33415F')])),
    (3, [('lad-kba', '비상탈출로 확보', _B), ('rit-kba', '신속동료구조팀(RIT)', _B), ('go-ka', '그다음 진입', None)], '', _B, dict(link='>>')),
    (0, [], '', None, dict(fn='escape'))],
 'radio': [
    (2, [('say-iba', '호출', None), ('pcrew-iba', '응답', None), ('say-iba', '송신', None), ('pcrew-iba', '복창', _O)], '복창이 있어야 전달된 것이다', _O, dict(link='>')),
    (2, [('stop-mn', '불필요한 교신은 막는다', _R), ('dead-mn', '불능 시 › 대면 · 전화 · 상황실', _B)], '', None),
    (0, [], '', None, dict(fn='urgent'))],
 'qa': [None, (3, [('exam-kba', '가상(VR) 현장지휘', None), ('ask-kba', '확인하지 못한 역량', None), ('judge-kba', '질문으로 다시 평가', _O)], '5분', _O, dict(link='>>', mark=1)), None],
 'handover': [((1, 2), [('pass-wn', '가능한 대면으로', _T), ('mon-iba', '인수인계 브리핑', None), ('all-ha', '적절한 시점에 모든 구성원에게 알림', None)], '', None, dict(hs=(1.45, 1))), (2, [('vic-ia', '구조대상자', None), ('fire-ia', '화재상황', None), ('res-ia', '대응활동 및 추가 소방력 현황', None), ('ev-ia', '위험요소', None)], '', _B), None]}


def stage(shot, k, head_, X=706, Y=232, W=1118, H=768):
    n, its, note, num, *ex = STAGE[shot][k]; op = ex[0] if ex else {}; q = dict(step=k + 1, exit=k + 2, rd=0); ng = dict(nogrow=1, **q)
    e = [S(X, Y, W, H, CARD, shape='round', radius=16, stroke=LINE, sw=2, anim='fade', dur=.35, **q), S(X, Y, 10, H, [TEAL, BLU, OR][k], shape='rect', radius=0, anim='fade', dur=.35, **q),
         T(X + 40, Y + 16, 700 if note else 1040, 58, head_, 42, INK, 800, lh=1.36, ls=-0.03, anim='fade', delay=.1, **ng)]
    if note: e.append(T(X + W - (28 + (704 if len(note) > 36 else 640 if len(note) > 26 else 512)), Y + 24, 704 if len(note) > 36 else 640 if len(note) > 26 else 512, 46, note, 31, '#FFC9A6', 700, 'right', lh=1.4, ls=-0.03, anim='fade', delay=.5, **ng))
    if op.get('fn'): return e + {'escape': big_escape, 'urgent': big_urgent, 'standby': big_standby}[op['fn']](X, Y, W, H, q, ng)
    m = len(its); grid = list(n) if isinstance(n, tuple) else [n] * ((m + n - 1) // n); gap = 16; st = .16 if m > 6 else .28; link = op.get('link', ''); gx = 64 if link else 16; rl = 116 if op.get('rows') else 0
    hs = op.get('hs') or [1] * len(grid); HS = [(H - 88 - 20 - gap * (len(grid) - 1)) * v / sum(hs) for v in hs]; Yr = [Y + 88 + sum(HS[:r]) + gap * r for r in range(len(grid))]; lb = 62 if len(grid) == 1 else 54; j = 0
    for r, c_ in enumerate(grid):
        h = HS[r]
        w = (W - 28 - 18 - rl - gx * (c_ - 1)) / c_; row = its[j:j + c_]; fs = 40 if len(grid) == 1 else 34; lb = 62 if len(grid) == 1 else 54; pad = 50 if ex else 0; big = lambda v: max(DIA.tw(t, v) for _, t, _ in row if '<br>' not in t or len(row) == 1) > w - pad
        while ex and fs > 31 and big(fs): fs -= 1      # 한 줄에 들어가게(31 아래로는 내리지 않고 두 줄로)
        two = bool(ex) and (big(fs) or any('<br>' in t for _, t, _ in row))
        if rl: d = round(.2 + st * j, 2); y = round(Yr[r], 1); e.append(S(X + 28, y, rl - 16, round(h, 1), op['rows'][r][1], op['rows'][r][0], 34, '#FFFFFF', shape='round', radius=12, lh=1.25, ls=-0.03, anim='left', delay=d, dur=.4, **ng))
        for u in range(c_):
            p, t, c = its[j]; x, y, d = round(X + 28 + rl + u * (w + gx), 1), round(Yr[r], 1), round(.25 + st * j, 2); last = num == _R and c == _B; d += .35 if last else 0
            if two:      # 이름이 길면 같은 줄의 이름표를 모두 두 줄 높이로
                lb = 96; ws = t.split(' '); t = t if '<br>' in t or DIA.tw(t, 34) <= w - pad else min((' '.join(ws[:i]) + '<br>' + ' '.join(ws[i:]) for i in range(1, len(ws))), key=lambda v: DIA.tw(v, 34)); fs = 34
            e += [dict(img('s-dx-%s.webp' % p, x, y, round(w, 1), round(h - lb + 12, 1), fit='cover', anim='zoom', delay=d, dur=.6, **q), radius=12),
                  S(x, round(y + h - lb, 1), round(w, 1), lb, c or 'rgb(24,33,58)', t, fs, '#FFFFFF', shape='round', radius=12, lh=1.22 if two else 1.3, ls=-0.03, anim='rise', delay=round(d + .12, 2), dur=.45, **ng),
                  S(x, y, round(w, 1), round(h, 1), 'rgba(0,0,0,0)', shape='round', radius=12, stroke=c or 'rgba(255,255,255,.22)', sw=4 if c else 2, anim='fade', delay=round(d + .2, 2), **q)]
            if op.get('mark') and u == 1: e.append(T(x, round(y + h * .5 - 190, 1), round(w, 1), 260, '?', 200, '#FFFFFF', 800, 'center', lh=1.3, anim='pop', delay=round(d + .35, 2), **ng))
            if num and not last:
                rc = num == 'RECEO'; e.append(S(x + 12, y + 12, 58 if rc else 52, 58 if rc else 52, _O if rc else num if c or num in (_R, _B) else '#33415F', num[j] if rc else str(j + 1), 38 if rc else 32, '#FFFFFF', shape='round' if rc else 'ellipse', radius=10 if rc else 26, lh=1.2, anim='pop', delay=round(d + .3, 2), **ng))
            if u < c_ - 1 and link[u:u + 1].strip():      # 칸 사이의 순서 · 더하기 · 같음
                cy = round(y + (h - lb) / 2, 1); lk = link[u]
                e.append(img('s-arrow-a.svg', round(x + w + 2, 1), cy - 16, 60, 32, anim='left', delay=round(d + .3, 2), **q) if lk == '>' else T(round(x + w - 8, 1), cy - 46, 80, 92, lk, 68, '#FFFFFF', 800, 'center', lh=1.3, anim='pop', delay=round(d + .3, 2), **ng))
            j += 1
    return e


def big_escape(X, Y, W, H, q, ng):      # 43쪽 긴급탈출 절차 — 고립된 대원 3회 송신(SOP 109) / 지휘관 5회 전파 · 5초/3초 · 2분 · 5분 안에(현장지휘론 p.313~314)
    L, R_ = X + 40, X + W - 32; e = [S(L, Y + 96, 432, 200, _R, '', 30, '#FFFFFF', shape='round', radius=14, anim='zoom', delay=.2, dur=.5, **ng),
        T(L, Y + 98, 432, 74, '"긴급탈출"', 50, '#FFFFFF', 800, 'center', lh=1.36, ls=-0.03, anim='fade', delay=.35, **ng)]
    for r, (t, m) in enumerate((('고립 대원 3회', 3), ('지휘관 5회', 5))):
        yy = Y + 176 + r * 56; e.append(T(L + 22, yy, 210, 46, t, 32, '#FFFFFF', 800, lh=1.4, ls=-0.03, anim='fade', delay=round(.45 + r * .6, 2), **ng))
        for i in range(m): dd = round(.6 + r * .6 + i * .22, 2); e += [S(L + 232 + i * 38, yy + 5, 34, 34, '#F7F9FC', shape='ellipse', radius=17, anim='pop', delay=dd, **q), T(L + 222 + i * 38, yy + 5, 54, 34, str(i + 1), 24, 'rgb(170,28,22)', 800, 'center', lh=1.4, anim='pop', delay=dd, **ng)]
    x = L + 456; w = R_ - x; e += [S(x, Y + 96, w, 200, 'rgba(255,255,255,.06)', shape='round', radius=14, stroke=LINE, sw=2, anim='fade', delay=.6, **q), T(x + 28, Y + 108, 500, 60, '사이렌 5초 취명 × 5, 3초 간격', 36, '#FFFFFF', 800, lh=1.5, ls=-0.03, anim='fade', delay=.7, **ng)]
    u = (w - 56) / 37.0; xx = x + 28; d = .9      # 5초 다섯 번 + 3초 간격 네 번 = 37초(현장지휘론 p.313, 2026-12-28 사용자 결정)
    for i in range(5):
        e += [S(round(xx, 1), Y + 188, round(u * 5, 1), 76, _O, '', 30, '#FFFFFF', shape='round', radius=8, anim='wipe', delay=round(d, 2), dur=.5, **q), T(round(xx - 10, 1), Y + 203, round(u * 5 + 20, 1), 46, '5초', 32, '#FFFFFF', 800, 'center', lh=1.4, ls=-0.03, anim='fade', delay=round(d + .15, 2), **ng)]; xx += u * 5; d += .5
        if i < 4: e.append(T(round(xx - 8, 1), Y + 204, round(u * 3 + 16, 1), 44, '3초', 24, '#FFC9A6', 800, 'center', lh=1.5, anim='fade', delay=round(d, 2), **ng)); xx += u * 3; d += .3
    py, ph, pw = Y + 470, 272, 312; x0, x2 = L + pw / 2, R_ - pw / 2; x1 = (x0 + x2) / 2; ly = Y + 420      # 세 단계를 같은 크기 · 같은 간격으로, 점은 칸 한가운데(2026-12-28 사용자 요청 — 2차 전파와 인원점검 사이가 비어 보이던 것)
    e += [S(x0, ly - 5, round(x1 - x0, 1), 10, _O, shape='rect', radius=0, anim='wipe', delay=1.6, dur=.7, **q), S(round(x1, 1), ly - 5, round(x2 - x1, 1), 10, '#8FC2FF', shape='rect', radius=0, anim='wipe', delay=2.3, dur=1.2, **q),
          T(x0, Y + 330, round(x1 - x0, 1), 70, '2분 안에', 46, '#FFB98A', 800, 'center', lh=1.4, ls=-0.03, anim='fade', delay=1.9, **ng), T(round(x1, 1), Y + 330, round(x2 - x1, 1), 70, '5분 안에', 46, '#8FC2FF', 800, 'center', lh=1.4, ls=-0.03, anim='fade', delay=2.7, **ng)]
    for i, (nx, bx, p, t, c, dd) in enumerate(((x0, L, 'sayh-ha', '1차 전파', _O, 1.5), (x1, x1 - pw / 2, 'out-ha', '2차 전파', _O, 2.3), (x2, R_ - pw, 'all-ha', '인원점검', _B, 3.4))):
        e += [S(round(nx - 19, 1), ly - 19, 38, 38, '#F7F9FC', shape='ellipse', radius=19, stroke=c, sw=8, anim='pop', delay=dd, **q),
            dict(img('s-dx-%s.webp' % p, round(bx, 1), py, pw, ph - 50, fit='cover', px=4 if i == 1 else 50, py=50, anim='zoom', delay=dd + .1, dur=.5, **q), radius=12), S(round(bx, 1), py + ph - 62, pw, 62, c, t, 40, '#FFFFFF', shape='round', radius=12, lh=1.3, ls=-0.03, anim='rise', delay=dd + .2, dur=.45, **ng)]
    return e


def big_standby(X, Y, W, H, q, ng):      # 35쪽 대기단계(2026-12-29 사용자 요청) — 위: 어디서 · 무엇을 하는가 / 아래: 차가 실제로 멈춰 서는 자리. 현장지휘론 p.275~277 · SOP 103(개정판 p.12~13)
    e = []; x1, w1, w2, w3, g = X + 28, 340, 412, 240, 40; x2 = x1 + w1 + g; x3 = x2 + w2 + g; py = Y + 92
    def card(x, w, h, p, t, c, d, act, ay, ah, fs, **k):
        e.extend([dict(img('s-dx-%s.webp' % p, x, py, w, h - 50, fit='cover', anim='zoom', delay=d, dur=.6, **k, **q), radius=12), S(x, py + h - 62, w, 62, c, t, fs, '#FFFFFF', shape='round', radius=12, lh=1.3, ls=-0.04, anim='rise', delay=round(d + .12, 2), dur=.45, **ng),
                  S(x, py, w, h, 'rgba(0,0,0,0)', shape='round', radius=12, stroke=c, sw=4, anim='fade', delay=round(d + .2, 2), **q), S(x, ay, w, ah, 'rgba(255,255,255,.07)', act, 35, '#FFFFFF', shape='round', radius=12, lh=1.32, ls=-0.03, anim='fade', delay=round(d + .4, 2), **ng)])
    ry = Y + 690; e += [S(x1, ry, w1 + g + w2 + 14, 48, '#39435C', shape='round', radius=8, anim='wipe', delay=.3, dur=.7, **q)] + [S(x1 + 26 + i * 84, ry + 22, 44, 4, 'rgba(255,255,255,.6)', shape='rect', radius=0, anim='fade', delay=.7, **q) for i in range(9)]
    card(x3, w3, 440, 'fire-jba', '현장', _R, .2, '지시를 받고<br>들어간다', Y + 548, 190, 36)
    card(x2, w2, 340, 'wait1-a', '1단계 · 현장 100여 m 앞', _T, .8, '명칭 · 인원 · 도착 위치<br>보고하고 대기', Y + 446, 110, 38)
    card(x1, w1, 340, 'wait2-a', '2단계 · 자원대기소', _B, 3.6, '자원대기소장에게<br>보고하고 대기', Y + 446, 110, 38)
    def run(n, x, w, h, r, d, u): e.append(img(n, x, ry + 34 - h, w, h, fit='contain', anim='path', path='M %.1f %.1f L %.1f %.1f' % (x + w / 2 - r, ry + 34 - h / 2, x + w / 2, ry + 34 - h / 2), ease='out', dur=u, delay=d, **q))
    run('s-side-pump-a.webp', x2 + 4, 204, 105, 400, 1.2, 2.4); run('s-side-tank-a.webp', x1 + 60, 220, 93, 240, 4.0, 1.8)
    a, b = x2 + 222, x3 - 12; e += [S(a, ry - 24, b - a, 5, '#FFB98A', shape='rect', radius=0, anim='wipe', delay=3.0, dur=.5, **q), S(a, ry - 38, 5, 33, '#FFB98A', shape='rect', radius=0, anim='fade', delay=3.0, **q), S(b - 5, ry - 38, 5, 33, '#FFB98A', shape='rect', radius=0, anim='fade', delay=3.4, **q),
        T(a - 10, ry - 86, b - a + 20, 54, '100여 m', 38, '#FFC9A6', 800, 'center', lh=1.4, ls=-0.03, anim='fade', delay=3.2, **ng)]
    return e


def big_urgent(X, Y, W, H, q, ng):      # 47쪽 우선순위보고 — 긴급 보고는 지휘선을 건너 지휘관에게 바로 닿고, 일반 무전은 뒤에 온다(현장지휘론 p.313)
    e = []; pw = 292; y, h = Y + 88, H - 108; a, b = X + 28, X + W - 18 - pw; L, R_ = a + pw + 26, b - 26; w = R_ - L
    for x, p, t, c, d in ((a, 'pcrew-kba', '위험지역 대원', None, .2), (b, 'say-kba', '지휘관', _O, .4)):
        e += [dict(img('s-dx-%s.webp' % p, x, y, pw, h - 50, fit='cover', anim='zoom', delay=d, dur=.6, **q), radius=12), S(x, y + h - 62, pw, 62, c or 'rgb(24,33,58)', t, 40, '#FFFFFF', shape='round', radius=12, lh=1.3, ls=-0.03, anim='rise', delay=d + .1, dur=.45, **ng), S(x, y, pw, h, 'rgba(0,0,0,0)', shape='round', radius=12, stroke=c or 'rgba(255,255,255,.22)', sw=4 if c else 2, anim='fade', delay=d + .2, **q)]
    for yy, c, t, sub, col, d, du, ex in ((Y + 292, _O, '긴급 보고', '지휘선을 건너 직접', '#FFB98A', .8, .8, 1), (Y + 592, '#7F8DAA', '일반 무전', '긴급 보고 다음', '#C3CDE0', 1.7, 2.6, 0)):
        e += [T(L, yy - 104, w, 76, t, 50 if ex else 42, '#FFFFFF' if ex else '#C3CDE0', 800, 'center', lh=1.4, ls=-0.03, anim='fade', delay=d, **ng), S(L, yy - (7 if ex else 4), w - 16, 14 if ex else 8, c, shape='round', radius=6, anim='wipe', delay=d + .15, dur=du * .8, **q),
              S(R_ - 40, yy - 23, 52, 46, c, shape='triangle', rot=90, radius=0, anim='fade', delay=round(d + du * .8, 2), **q), T(L, yy + 26, w, 54, sub, 34, col, 700, 'center', lh=1.45, ls=-0.03, anim='fade', delay=d + .3, **ng)]
    e.append(img('s-signal-big-a.svg', L - 32, Y + 242, 500, 400, fit='fill', anim='fade', delay=2.6, dur=.4, **q))      # 6초마다 되풀이: 일반이 기다리고 긴급이 먼저 닿는다
    return e


def explain_slide(i):
    """해설 장 — 왼쪽은 그 지표의 현장 그림이 화면 끝까지 꽉 차고 오른쪽으로 갈수록 어두워진다. 카드는 어두운 쪽에서 하나씩 열린다."""
    g = GROUPS[i['g'] - 1]
    fplate, fcx, fcy, fz, flab = FOCUS[i['shot']]
    wide = fplate in ('cmd', 'entry', 'handover')      # 넓은 판을 덜 당겨 주변 건물 · 길까지 보여 준다(2026-12-25 사용자 요청). 배율 = 그림 1배 기준
    pic = plate(fplate + '-n' if wide else fplate, kb='zoom-in', anim='fade')
    if i['shot'] in ('sizeup', 'priority', 'risk'): pic['fx'] = [f for f in pic['fx'] if 'smoke' not in f.get('src', '')]   # 창가의 구조대상자가 움직이는 연기에 가리지 않게(그림 속 연기는 그대로)
    pw, ph = 1000, 1080
    iw, ih = (2660, 1360) if wide else (2660, 1350) if fplate == 'enroute3' else (1920, 1080)
    hv = 1.0; wv = (pw / float(ph)) / (iw / float(ih)); ax, ay = (.42, .45) if wide else (.5, .5)      # 볼 대상을 어두워지는 오른쪽 · 글이 놓이는 아래쪽에서 조금 비켜 둔다
    if wide: fcx, fcy, fz = fcx * 1920 / iw, (fcy * 10.8 + 5) / ih * 100, fz * ih / 1080.0

    def _p(c, v, a=.5):   # 그림의 c(0~1) 지점이 가운데에 오게 하는 object-position
        q = v / fz
        return max(0, min(100, round((c - a * q) / (1 - q) * 100, 1))) if q < 1 else 50
    pic.update(x=0, y=0, w=pw, h=ph, px=_p(fcx / 100.0, wv, ax), py=_p(fcy / 100.0, hv, ay), zoom=fz, kbAmt=.25)
    if i['shot'] in ('priority', 'deploy', 'assign', 'request', 'risk', 'safety', 'radio'):      # 바로 앞 장의 그 장면(2026-12-28): 같은 그림 두 장이 되풀이되어 지표와 이어지지 않던 것. 앞 장을 바꾸면 cut/r58_exscene.mjs · .py 로 다시 뽑는다
        pic = dict(img('g-ex-%s.jpg' % i['shot'], 0, 0, pw, ph, fit='cover', kb='zoom-in', anim='fade'), kbAmt=.12, kbSpeed=.55)
    els = [S(0, 0, 1920, 1080, '#0B1121', shape='rect', radius=0, anim='none'), pic,
           shade('right', 420, 0, 584, 1080),
           shade('top', 0, 0, 1002, 300),
           shade('bottom', 0, 560, 1002, 520)]
    right = ('<span style="color:%s;font-weight:800">★ 주요행동지표</span>　' % OR if i['star'] else '') + '배점 <b style="color:%s;font-size:44px">%d</b>점' % (INK, i['pt'])
    els += head('%s %s　·　지표 %s' % (CIRC[i['g'] - 1], g[1], code(i)), i['name'], right)
    # 왼쪽 아래: 평가표 세부지표(현장 그림 위에 얹는다)
    subs = [x.replace('<br>', ' ').replace(' – ', '\u00a0– ') for x in i['sub']]      # 줄 첫머리에 「–」가 홀로 오지 않게
    SW = 580
    sf = 31 if len(subs) <= 3 else 29; lh_ = round(sf * 1.38)
    lines = [lines_(x, sf, SW - 28, -.02) for x in subs]
    sh = sum(lines) * lh_ + (len(subs) - 1) * 12
    yy = 884 - sh
    if yy < 640: els.append(shade('bottom', 0, yy - 260, 1002, 1080 - yy + 260))      # 세부지표가 많은 장(35쪽): 어두운 면을 글 높이까지 올린다(2026-12-27 사용자 요청)
    els.append(S(56, yy - 64, 262, 48, TEAL, '평가표 세부지표', 29, '#FFFFFF', radius=6, anim='wipe', delay=.4))
    for q, (x, n) in enumerate(zip(subs, lines)):
        els.append(S(58, yy + round(sf * .5), 12, 12, OR, shape='ellipse', radius=6, anim='pop', delay=round(.6 + .15 * q, 2)))
        els.append(T(84, yy, SW - 28, n * lh_ + 4, x, sf, INK, 700, lh=1.38, ls=-0.02, anim='mask', delay=round(.6 + .15 * q, 2)))
        yy += n * lh_ + 12
    # 오른쪽: 핵심 세 가지
    CX, CW = 706, 1118
    y = 232
    big_ = i['shot'] in STAGE
    for k, (h, b) in enumerate(i['cards']):
        kw = dict(step=k + 1)
        if big_:      # 큰 그림으로 한 묶음씩 → 큰 그림이 없는 줄이나 마지막 클릭에 세 줄 요약으로 모인다. 휴대폰 세로 읽기의 글은 화면 밖 글이 맡는다
            G = STAGE[i['shot']]; at = next((q + 1 for q in range(k, 3) if G[q] is None), 4)      # 이 줄이 요약에 나타나는 클릭
            if G[k]: els += stage(i['shot'], k, h)
            nb = next((q for q in range(k + 1, 3) if G[q]), None) if not G[k] else None      # 뒤에 큰 그림이 또 나오면 그동안 비켰다가 요약 때 다시 나온다
            for at, ex, soft in ([(at, None, bool(G[k]))] if nb is None else [(k + 1, nb + 1, False), (next((q + 1 for q in range(nb, 3) if G[q] is None), 4), None, True)]):
                lag = .28 if at > 1 and at < 5 and any(G[:min(at - 1, 3)]) else 0      # 앞의 큰 그림이 빠진 다음에 나온다 — 두 제목이 겹쳐 보이지 않게(2026-12-28)
                xk = dict(exit=ex) if ex else {}; z = dict(step=at, anim='rise', delay=round(lag + (.12 * k if soft else .15), 2), dur=.45, **xk)
                els += [S(CX, y, CW, 204, CARD, shape='round', radius=12, stroke=LINE, sw=2, **z), S(CX, y, 10, 204, [TEAL, BLU, OR][k], shape='rect', radius=0, **z), T(CX + 40, y + 13, 1000, 54, h, 37, INK, 800, ls=-0.02, nogrow=1, rd=0, **z)]
                els += [dict(e, rd=0, kd=1, step=at, **xk, **(dict(anim='fade', delay=round(lag + .15 + .12 * k, 2)) if soft and not e.pop('mv', 0) else dict(delay=round((e.get('delay') or 0) + lag, 2)))) for e in DIA.draw(i['shot'], k, T, S, img, CX, y)]
            els += [T(2000, y + 13, 1000, 54, h, 37, INK, 800, anim='none', nogrow=1, rk=10 + 2 * k, **kw), T(2000, y + 80, 1000, 90, b, 32, SUB, 600, anim='none', nogrow=1, rk=11 + 2 * k, **kw)]
            y += 228; continue
        els.append(S(CX, y, CW, 204, CARD, shape='round', radius=12, stroke=LINE, sw=2, **kw))
        els.append(S(CX, y, 10, 204, [TEAL, BLU, OR][k], shape='rect', radius=0, **kw))
        els.append(T(CX + 40, y + 13, 1000, 54, h, 37, INK, 800, ls=-0.02, nogrow=1, rk=10 + 2 * k, **kw))
        els += [dict(e, rd=0, kd=1) for e in DIA.draw(i['shot'], k, T, S, img, CX, y)] + [T(2000, y + 80, 1000, 90, b, 32, SUB, 600, anim='none', nogrow=1, rk=11 + 2 * k, **kw)]      # 글 상자 → 도식(dia.py, 2026-12-28). 화면 밖의 글 = 휴대폰 세로 읽기에서 도식 대신 읽는 원래 문장
        y += 228
    els.append(S(96, 916, 1728, 84, OR, ('★ ' if i['star'] else '') + i['band'], 38, '#FFFFFF', radius=12, step=4, anim='wipe', dur=.7, delay=.6 if big_ and STAGE[i['shot']][2] else 0, rk=60))
    els.append(dict(src('출처: ' + i['src'] + '　·　그림: 교육용 가상 장면(축척 아님)', 1012), rk=950))
    extra = ''
    if i['shot'] == 'sizeup':
        extra = '\n[확인 필요] 방면을 "주출입구가 있는 면 = A, 시계 방향"으로 부르는 것은 현장지휘론의 분대 명명 방식(주출입구 면부터 시계 방향)에 맞춘 설명이다. 해설집에는 "방면 지정(A·B·C·D)"만 있다 — 우리 본부의 방면 지정 기준을 확인해 맞춘다.'
    if i['shot'] == 'request':
        extra = '\n[확인 필요] 유관기관의 예(전기 · 가스 차단 등)와 대응단계 발령 기준은 해설집에 없다 — 강의 때 우리 본부 기준으로 설명한다.'
    if i['shot'] == 'radio':
        extra = '\n[확인 필요] "무전 불능 시 조치"의 구체적 방법은 해설집에 없다 — 우리 본부 표준작전절차로 설명한다.'
    if i['shot'] == 'qa':
        extra = '\n"어떻게 답하는가" 칸은 강사 의견이다(문서의 기준이 아님).'
    notes = ('[시간] 약 %s분 · 클릭 4번\n왼쪽 = 앞 장의 현장(미니어처 그림, 천천히 다가옴 — %s). 왼쪽 아래는 평가표 해설집의 세부지표 그대로다. (클릭 1~3) 현장지휘론에서 뽑은 핵심 세 가지가 하나씩 열린다. (클릭 4) 아래 띠로 한 줄 정리.\n%s%s\n[화면] 배경 현장은 교육용 가상 장면이고 축척이 아니다.\n[출처] 선착대장 실기평가표 해설집 · %s'
             % ('2' if i['pt'] == 5 or i['shot'] == 'risk' else '3', flab, i['say'], extra, i['src']))
    if big_:
        bs = [str(q + 1) for q in range(3) if STAGE[i['shot']][q]]; al = len(bs) == 3
        notes = notes.replace('(클릭 1~3) 현장지휘론에서 뽑은 핵심 세 가지가 하나씩 열린다. (클릭 4) 아래 띠로 한 줄 정리.', '(클릭 1~3) 현장지휘론에서 뽑은 핵심 세 가지를 하나씩 연다. 큰 그림이 나오는 클릭: %s — 그림을 짚으며 이름을 소리 내어 읽게 한다. (클릭 4) %s아래 띠로 한 줄 정리.' % (' · '.join(bs), '세 가지가 한 화면에 모이고 ' if al else ''))
    return slide('ex-' + i['shot'], els, notes, '2분' if i['pt'] == 5 or i['shot'] == 'risk' else '3분', '%s %s' % (CIRC[i['g'] - 1], g[1]))


def scorebar(x, y, w, h, cur=None, step=0, labels=True):
    """100점 띠 — 항목별 배점 비율."""
    els = []
    xx = x
    for k, (g, name, pt) in enumerate(GROUPS):
        ww = round(w * pt / 100)
        on = cur is None or cur == g
        kw = {'step': step} if step else {}
        els.append(S(xx, y, ww - 6, h, GCOL[k] if on else '#CBD3DE', ('<span data-count="%d">%d</span>' % (pt, pt)) if on and ww >= 76 else ('%d' % pt if ww >= 76 else ''), 34 if h >= 70 else (26 if ww >= 76 else 24), '#FFFFFF', shape='round', radius=10, anim='wipe', delay=0.08 * k, **kw))
        if ww < 76:   # 좁은 칸은 숫자가 두 줄로 꺾여서 글을 따로 얹는다
            els.append(T(xx - 23, y + (h - 34) / 2, ww + 40, 36, '%d' % pt, 26, '#FFFFFF', 800, 'center', anim='fade', delay=0.08 * k + .2, **kw))
        if labels:
            els.append(T(xx - 30, y + h + 12, ww + 54, 72, name.replace(', ', ' ·<br>') if ww < 300 else name, 24, INK if on else MUTE, 800 if on else 600, 'center', lh=1.25, ls=-0.03, anim='fade', delay=0.08 * k, **kw))
        xx += ww
    return els


FIRE, SMK = (64.8, 41.5), (74.5, 22)
GFX = {'front': [('glow', 64.9, 32, 5.5, 'fire', .55), ('smoke', 73, 12, 9, None, .5)],
       'enroute': [('smoke', 74, 11, 5, None, .4)],
       'cmd': [('glow', FIRE[0], FIRE[1], 5.5, 'fire', .55), ('smoke', SMK[0], SMK[1], 10, None, .5)],
       'entry': [('glow', FIRE[0], FIRE[1], 5.5, 'fire', .55), ('smoke', SMK[0], SMK[1], 10, None, .5)],
       'cut': [('glow', FIRE[0], FIRE[1], 5.5, 'fire', .55), ('smoke', SMK[0], SMK[1], 10, None, .5)],
       'cutz': [('glow', 46.8, 52.2, 6, 'fire', .5), ('smoke', 64, 8, 9, None, .45)],
       'deploy': [('glow', FIRE[0], FIRE[1], 5.5, 'fire', .55), ('smoke', SMK[0], SMK[1], 10, None, .5)],
       'assign': [('glow', FIRE[0], FIRE[1], 5.5, 'fire', .55), ('smoke', SMK[0], SMK[1], 10, None, .5)],
       'request': [('glow', FIRE[0], FIRE[1], 5.5, 'fire', .55), ('smoke', SMK[0], SMK[1], 10, None, .5)],
       'rescue': [('smoke', 66, 36, 4, None, .3)],
       'cutz2': [('glow', 51.2, 48.7, 7, 'fire', .5), ('smoke', 64.8, 24.5, 9, None, .4)],
       'handover': [('glow', FIRE[0], FIRE[1], 5.5, 'fire', .55), ('smoke', SMK[0], SMK[1], 10, None, .5)],
       'after': [('smoke', 65.5, 33, 3, None, .3)],
       'qa': [],
       'cmd0': [('glow', FIRE[0], FIRE[1], 5.5, 'fire', .55), ('smoke', SMK[0], SMK[1], 10, None, .5)],
       'enroute2': [('smoke', 3, 14, 5, None, .4)],
       'road2': [], 'enroute3': [],
       'road': [('smoke', 74, 11, 5, None, .4)],
       'street': [('glow', FIRE[0], 40.5, 5, 'fire', .55), ('smoke', 69, 29, 6, None, .45)],
       'arrive': [('glow', FIRE[0], 40.5, 5, 'fire', .55), ('smoke', 69, 29, 6, None, .45)]}
# 소방차 경광등(2026-12-25 사용자 요청 "소방차 조명 사이렌 취명"): 예전 그림 좌표 %로 (램프 가운데 x, y, 크기). 두 등이 번갈아 번쩍이고 둘레 길 · 차에 붉은 빛이 번진다
_P = [(80.1, 65.2, 1)]
LAMPS = {'front': [(40, 62.3, 1), (78.1, 60.9, 1)], 'enroute2': [(47.6, 56.3, 1.8), (74.9, 43, 1.7)], 'enroute3': [(25.1, 48.6, 1.1), (45.8, 37, 1.1)], 'cmd': _P, 'cmd0': _P, 'entry': _P, 'rescue': _P,
         'request': _P + [(60, 75.4, .9)], 'deploy': [(80, 69.1, 1), (99.6, 51.4, 1.1)], 'assign': _P, 'cutz2': [(80.2, 95.2, 1.8)],
         'handover': [(56.6, 71.2, .95), (89.1, 57.8, .9)], 'arrive': [(54, 74.9, 1), (81.4, 65.5, 1)], 'after': [(54.1, 74.8, 1), (81.6, 65, 1)]}


def lampfx(x, y, k, i=0):
    d = i * .31; o = []
    for a, (dx, dy) in enumerate(((-.95, -.85), (.95, 1.0))):
        for r, c, al in ((17, 'red', .8), (4.6, 'red', 1), (1.7, 'white', 1)):
            o.append(('beacon', x + (dx * k if r < 9 else 0), y + (dy * k if r < 9 else 0), r * k, c, al, d + a * .62))
    return o


def ARRQ(x, y, z, W=1920, H=1080):
    """도착 영상(town.py arr, 초당 30장)의 마지막 장에서 동네 좌표(m)가 놓이는 화면 자리 — 카메라 값은 그 장의 arr_0374.json 그대로"""
    import numpy as np
    v = np.array([x, y, z]) - np.array([21.578, -46.0, 20.0]); q = v @ np.array([[.974, -.079, .212], [.226, .342, -.912], [0, .936, .351]]); F_ = 30 / 36 * W
    return W / 2 - q[0] / q[2] * F_, H / 2 + q[1] / q[2] * F_


def plate(name, kb='zoom-in', anim='fade'):
    """생성 그림(사용자가 준 미니어처 그림체) 한 장 — 천천히 움직이고, 그림 속 불 · 연기 · 경광등 자리에 살아 있는 효과를 얹는다."""
    fx = []
    # 넓힌 배경(전면 장용, 이름 끝 -wr — 2026-12-25 사용자 요청 "배경이 늘어난 걸로"): 건물이 0.5715배로 작아지고 주변 동네가 보인다. 불 · 연기 자리는 예전 그림의 자리를 옮겨 쓴다
    wr = name.endswith('-wr') or name.endswith('-w'); base = name[:-3] if name.endswith('-wr') else (name[:-2] if wr else name)
    K, OX, OY = (.5715, 383.7, 170.3) if name.endswith('-wr') else (WSC, WTX, WTY)
    if name.endswith('-w-f'):   # 바탕까지 주택가로 채운 판(2026-12-25 사용자 요청 "파란 바탕을 주택가로") — 건물 기준으로 잰 (배율, x, y)
        wr, base = True, name[:-4]; K, OX, OY = FILL[base]
    tw = (lambda x, y: (round((K * x * 19.2 + OX) / 19.2, 2), round((K * y * 10.8 + OY) / 10.8, 2))) if wr else (lambda x, y: (x, y))
    if name.endswith('-n') or name.endswith('-nw'):
        bx = NWBOX if name.endswith('-nw') else NBOX; wr, base, K = True, name.rsplit('-', 1)[0], 1920 / bx[2]
        tw = lambda x, y: (round((x * 19.2 - bx[0]) / bx[2] * 100, 2), round((y * 10.8 - bx[1]) / bx[3] * 100, 2))
    G = [(t,) + tw(x, y) + (round(r * (K if wr else 1), 2), c, a) for (t, x, y, r, c, a) in GFX[base]]
    for k, (t, x, y, r, c, a) in enumerate(G):
        f = {'t': t, 'x': x, 'y': y, 'r': r, 'a': a, 's': .6, 'd': round(k * .23, 2)}
        if c: f['c'] = c
        fx.append(f)
    LFX = [{'t': t, 'x': tw(x, y)[0], 'y': tw(x, y)[1], 'r': round(r * (K if wr else 1), 2), 'c': c, 'a': a, 's': 1, 'd': round(d, 2)} for i, l in enumerate(LAMPS.get(base, [])) for (t, x, y, r, c, a, d) in lampfx(*l, i)]
    # 모션 레퍼런스 47장처럼 불꽃이 실제로 움직이게: 창의 불 자리에 움직이는 불꽃 그림을 얹는다(자리 = 밑동 가운데, 너비 %)
    FLAME = {'cmd': (64.3, 44.8, 7.4), 'cmd0': (64.3, 44.8, 7.4), 'entry': (64.3, 44.8, 7.4), 'deploy': (64.3, 44.8, 7.4), 'deploy2': (64.3, 44.8, 7.4), 'assign': (64.3, 44.8, 7.4), 'request': (64.3, 44.8, 7.4),
             'handover': (64.3, 44.8, 7.4), 'street': (64.3, 43.6, 6.6), 'arrive': (64.3, 43.6, 6.6), 'cutz2': (50.9, 51.6, 9.6)}
    if base in FLAME:
        fq = tw(FLAME[base][0], FLAME[base][1]) + (round(FLAME[base][2] * (K if wr else 1), 2),)
        fr = fq[2]   # 검은 연기(AI 영상의 연기): 창 위에서 오른쪽 위로 굵게 피어오른다 — 불꽃보다 먼저 그려 불꽃이 앞에 온다
        fx.append({'t': 'flame', 'x': round(fq[0] + fr * .80, 1), 'y': round(fq[1] - fr * .50, 1), 'r': round(fr * 1.9, 1), 'a': .92 if base != 'cutz2' else .62, 'src': 'media/firstin-s-smokev.webp'})
        fx.append({'t': 'flame', 'x': fq[0], 'y': round(fq[1] + fr * .06, 1), 'r': round(fr * 1.06, 1), 'a': 1, 'src': 'media/firstin-s-flamev.webp'})
    # 모션 레퍼런스 44장 「불 · 연기 · 불티」 조합: 불빛 일렁임을 두 겹으로, 불티, 연기를 두 겹(느리게 · 엇박자)으로
    for t, x, y, r, c, al in G:
        if t == 'glow' and c == 'fire':
            fx.append({'t': 'glow', 'x': x + r * .22, 'y': y - r * .12, 'r': round(r * .62, 1), 'c': 'fire', 'a': round(al * .85, 2), 's': 1.25, 'd': .45})
            fx.append({'t': 'embers', 'x': x + r * .3, 'y': y - r * .9, 'r': round(r * 1.7, 1), 'c': 'fire', 'n': 14, 'a': .75, 's': .7})
        if t == 'smoke':
            fx.append({'t': 'smoke', 'x': x + r * .35, 'y': y - r * .7, 'r': round(r * .8, 1), 'a': round(al * .8, 2), 's': .42, 'd': 1.6})
    fx += LFX
    return {'id': _id('i'), 'type': 'image', 'x': 0, 'y': 0, 'w': 1920, 'h': 1080, 'src': 'media/firstin-g-%s.jpg' % name.replace('arrive-n', 'arrive2-n'), 'fit': 'cover', 'px': 50, 'py': 50, 'zoom': 1,
            'mask': 'none', 'radius': 0, 'anim': anim, 'kb': kb, 'kbSpeed': .55, 'kbAmt': .45, 'fx': fx}


GFX['deploy2'], LAMPS['deploy2'] = GFX['deploy'], LAMPS['deploy']


DIVP = ['enroute2', 'cmd', 'entry', 'handover', 'qa']


IVER = dict(hand='n', assess='n', claim='d', tactic='n', rescue='n', order='e', ask='e', info='n', water='p', risk='n', radio='n', plan='n')      # 지표 아이콘 칸의 판(= cut/r69_tiles.py 의 VER)


def ind_icon(i):
    """지표 하나를 나타내는 아이콘 칸(17쪽과 같은 것 — 아이콘 50종)"""
    z = dict(enroute='info', declare='claim', sizeup='assess', strategy='plan', priority='tactic', deploy='water', assign='order', request='more', risk='risk', safety='rescue', radio='radio', handover='hand', qa='ask')[i['shot']]
    return 's-ind-%s-%s.webp' % (z, IVER.get(z, 'c'))


def divider(g):
    _, name, pt = GROUPS[g - 1]
    inds = [i for i in IND if i['g'] == g]
    els = (bleed(DIVP[g - 1], (56, 76, 720, 956)) if DIVP[g - 1] in NSET else [img('g-evalroom3.jpg' if g == 5 else 'g-enroute-f-g.jpg', 0, 0, 1920, 1080, fit='cover', kb='zoom-in', kbSpeed=.55, kbAmt=.45), shade('left', 0, 0, 1160, 1080)]) + [
           T(96, 110, 200, 130, CIRC[g - 1], 110, GCOL[g - 1], 800, lh=1.1, anim='zoom'),
           T(226, 150, 600, 44, '평가항목 %d / 5' % g, 32, SUB, 700, ls=0.06, anim='fade'),
           T(96, 250, 700, 100, name, 68, INK, 800, lh=1.2, ls=-0.03),
           T(96, 356, 700, 54, '배점 <b style="color:%s">%d점</b>　·　지표 <b style="color:%s">%d개</b>%s' % (OR, pt, OR, len(inds), '　·　★ <b style="color:%s">%d개</b>' % (OR, sum(i['star'] for i in inds)) if sum(i['star'] for i in inds) else ''), 32, INK, 700, delay=0.15)]
    # 지표 칸이 가운데 자리(436~880)를 고르게 채운다 + 17쪽과 같은 아이콘 칸(2026-12-28 — 지표가 한두 개인 표지는 아래가 비어 있었다)
    n = len(inds); H0, gp = 444, 10; h = min((H0 - gp * (n - 1)) / n, {1: 308 + 42 * len(inds[0]['sub']), 2: 188, 3: 134}.get(n, 70)); y = 436; PW = 720
    for m, i in enumerate(inds):
        ic, d = ind_icon(i), round(.1 + .08 * m, 2); st = '<span style="color:%s">★</span> ' % OR if i['star'] else ''; plain = ('★ ' if i['star'] else '') + i['name']
        sub = '' if n > 3 else ' · '.join(dict.fromkeys(k[1] for k in i['keys'] if k[0] is not None))
        els.append(S(96, y, PW, h, 'rgba(255,255,255,.92)', shape='round', radius=12, stroke=LINE, sw=2, anim='left', delay=d))
        els.append(S(96, y, 8, h, GCOL[g - 1], shape='rect', radius=0, anim='fade', delay=d + .1))
        if n == 1:      # 한 개뿐이면 그림을 크게, 세부지표까지
            els.append(img(ic, 126, y + 24, 540, 192.5, fit='contain', anim='zoom', dur=.6, delay=d + .15, rd=0))
            els.append(T(660, y + 84, 136, 70, '<b style="font-size:56px">%d</b>점' % i['pt'], 34, OR, 800, 'right', lh=1.2, anim='left', delay=d + .1, rd=0))
            els.append(T(128, y + 230, PW - 60, 48, st + i['name'], 34, INK, 800, lh=1.35, ls=-0.03, anim='left', delay=d + .1))
            q = [z.replace('<br>', ' ') for z in i['sub']]
            for v, z in enumerate(q): els.append(T(128, y + 282 + 42 * v, PW - 56, 38, '· ' + z, 28, SUB, 600, lh=1.35, ls=-0.03, anim='left', delay=round(d + .2 + .08 * v, 2)))
        else:
            ih = {2: 92, 3: 88}.get(n, 54); iw = ih * 690 / 246; tx = 96 + 22 + iw + 20; aw = 96 + PW - 96 - tx
            els.append(img(ic, 118, y + (h - ih) / 2, iw, ih, fit='contain', anim='zoom', dur=.5, delay=d + .15, rd=0))
            sz = min(32 if n <= 3 else 29, int(aw / tw_(plain, 100, -.03) * 100)); two = n <= 3 and sz < 28
            if two: sz = 30
            hh = (sz * 1.3) * (2 if two else 1); tt = hh + (40 if sub else 0); y1 = y + (h - tt) / 2
            els.append(T(tx, y1, aw + 6, hh + 2, st + i['name'], sz, INK, 800, lh=1.3, ls=-0.03, anim='left', delay=d))
            if sub: els.append(T(tx, y1 + hh + 6, aw + 80, 34, sub, min(25, max(24, int((aw + 70) / tw_(sub, 100, -.03) * 100))), SUB, 600, lh=1.35, ls=-0.03, anim='left', delay=d + .1))
            els.append(T(96 + PW - 112, y + (h - 46) / 2 - (10 if sub else 0), 92, 46, '%d점' % i['pt'], 32, OR if i['star'] else SUB, 800, 'right', anim='left', delay=d))
        y += h + gp
    # 아래 100점 길: 펌프차가 앞 항목 자리에서 이번 항목 자리로 옮겨 간다(53쪽 되감기와 같은 길)
    els += scorebar(96, 948, PW, 50, cur=g, labels=False)
    pts = [q[2] for q in GROUPS]; mid = lambda k: 96 + PW * (sum(pts[:k]) + pts[k] / 2) / 100
    a_, b_ = (mid(g - 2) if g > 1 else 56), max(mid(g - 1), 130)
    els.append(dict(img('s-side-pump-a.webp', b_ - 50, 896, 100, 51.4, anim='path', dur=1.8, delay=.6, ease='inout', rd=0), path='M %.1f 922 L %.1f 922' % (a_, b_)))
    els.append(T(96, 1006, 500, 40, '100점 가운데 이 항목의 자리', 28, SUB, 600, anim='fade'))
    notes = '[시간] 1분 · 클릭 없음\n"%s번째 평가항목, %s입니다. %d점, 지표 %d개입니다."\n아래 띠는 100점에서 이 항목이 차지하는 크기이고, 펌프차가 앞 항목 자리에서 이번 항목 자리로 옮겨 온다. 칸의 그림은 17쪽과 같은 아이콘이다.\n[그림] 배경은 사용자가 만든 생성 그림(미니어처 그림체)이다. 그림 속 불 · 연기 · 경광등 자리에 움직이는 효과를 얹었고 그림이 천천히 움직인다.\n[출처] 현장지휘관 자격인증 운영매뉴얼(2026. 12. 30. 시행) — 선착대장 자격인증 평가세부지표' % (g, name, pt, len(inds))
    return slide('div%d' % g, els, notes, '1분', '%s %s' % (CIRC[g - 1], name), tr='zoom')


# ───────────────────────── 장 만들기 ─────────────────────────
SL = []

# 표지 (시네마틱 표지 — 무음 영상이 한 번 돌고 표지에서 멈춘다)
SL.append(slide('cover', [
    dict(plate('front', anim='none'), id='coverbg'),
    dict(shade('left', 0, 0, 860, 1080), id='covershade'),      # 글 뒤만 어둡게(사람 조각보다 밑)
    # (흐린 지휘관을 밝히던 빛은 지휘관 조각을 새로 세우며 뺐다)
    # 구조대원 2명이 차례로 뛰어 들어와(약 4초) 첫째는 지휘관에게 보고 → 돌아서 건물을 살핌 → 불난 곳을 가리킴, 둘째는 뒤 빈자리에서 건물을 살핀다(2026-12-26 사용자 요청 「2명으로 겹쳐 보여」 — 서로 지나치지 않고 한 동작으로 잇는다, cut/r19_in.py)
    img('s-rescue-in2.webp', 0, 626, 1360, 430, fit='fill', anim='none'),
    img('s-retalk3.webp', 890, 626, 470, 430, fit='fill', anim='fade', dur=.02, delay=5.85),
    # 표지 글(2026-12-27 사용자가 고른 「왼쪽 정렬」 시안): 센터 로고 + 한글 · 영어 이름을 같은 폭(482)으로 — 자간은 Pretendard 로 재서 맞춘 값
    {'id': 'logo', 'type': 'image', 'x': 96, 'y': 62, 'w': 122, 'h': 124, 'src': 'media/mbrief/icc-patch.png', 'fit': 'contain', 'px': 50, 'py': 50, 'zoom': 1, 'mask': 'none', 'radius': 0, 'anim': 'fade'},
    T(238, 62, 620, 76, '지휘역량강화센터', 63, '#FFFFFF', 800, lh=1.15, ls=0.1052, anim='fade', delay=.15),
    T(242, 143, 620, 36, 'INCIDENT COMMAND TRAINING CENTER', 25, '#D5DBEE', 600, lh=1.3, ls=0.0052, anim='fade', delay=.3),
    T(96, 276, 760, 50, '선착대장 자격인증 교육', 38, '#FFA45C', 700, lh=1.2, anim='fade', delay=.45),
    T(90, 330, 800, 350, '실기평가표<br>해설', 152, '#FFFFFF', 900, lh=1.105, ls=-0.045, anim='rise', delay=.55),
    T(410, 520, 480, 60, '출동부터 지휘권 이양까지', 38, '#FFFFFF', 700, lh=1.2, anim='fade', delay=1.0),
    S(412, 594, 384, 3, 'rgba(255,255,255,.6)', shape='rect', radius=0, anim='wipe', delay=1.0),
    T(410, 606, 480, 50, '지표 <b style="color:#FFA45C">13</b>개를 현장 순서대로', 32, '#FFFFFF', 600, lh=1.2, anim='fade', delay=1.15),
    S(96, 926, 6, 74, OR, shape='rect', radius=0, anim='wipe', delay=2.8),      # 뛰어 들어오는 구조대원이 지나간 뒤에 나온다
    T(122, 918, 520, 44, '교수요원 &nbsp;<b style="color:#FFFFFF;font-weight:800;font-size:40px;letter-spacing:.06em">김태의</b>', 30, '#D5DBEE', 600, lh=1.1, anim='fade', delay=2.85),
    T(122, 968, 620, 38, '대상 선착대장(소방위)　·　120분　·　2027. 2.', 27, '#D5DBEE', 500, lh=1.2, anim='fade', delay=3.0),
    dict(img('s-cmdr-listen3.webp', 1181, 718, 282, 350, fit='fill', anim='fade', dur=.5, delay=.1), id='covercmdr'),      # 보고를 듣고 건물을 가리키는 지휘관(고화질 뒷모습, cut/r16_cmdr.py · r17_talk.py)
    # 들것 운반(2026-12-26 사용자 요청 · 미니어처 레퍼런스): 구급대원 2명이 오른쪽에서 걸어 들어와 선다. 환자 발이 가는 쪽(평지 이송). 띠 = cut/r7_carry.py
    dict(img('s-carry8.webp', 1368, 716, 546, 316, fit='fill', anim='path'), path='M 2231.0 874.0 L 1641.0 874.0', ease='linear', walk=True, sheet=8, walkT=.55, delay=.8, dur=4.8),
], '[시간] 1분 · 클릭 없음\n장이 열리면 구급대원 2명이 들것으로 환자를 옮기며 오른쪽에서 걸어 들어와 멈춘다(약 6초). 구조대원 2명은 왼쪽에서 차례로 뛰어 들어온다(투입 직전).\n표지 그림(사용자가 만든 생성 그림 · 미니어처 그림체)이 천천히 다가오고, 3층 불빛 · 연기 · 경광등이 움직인다: 펌프차와 물탱크차가 화재가 난 4층 빌라 앞에 막 도착한 장면 — 오늘 교육 전체가 이 한 현장을 따라간다.\n"오늘은 실기평가표 13개 지표를, 출동하는 순간부터 지휘권을 넘겨줄 때까지 현장 순서대로 따라가 보겠습니다."\n[출처] 장면은 교육용 가상 장면이다(코드로 그린 3D 모형, 축척 아님). 차량 색 · 대원 복장은 「소방 그림 — 차량 · 복장 · 헬멧 네 방향 도감」 교안 기준.', '1분', '도입', bg={'fill': '#E8EDF3', 'off': True}))

# 첫 질문
SL.append(slide('ask', bleed('cmd', (56, 32, 884, 1016)) + head('도입', '평가관은 무엇을 보는가') + [
    # 글은 핵심어만, 설명은 말로(2026-12-27 사용자 요청)
    # 판단의 바탕이 되는 기준 셋(2026-12-27 사용자 요청 — 그전의 「혼자 지휘 · 화면 관찰 · 무전 청취」를 바꿈)
    *[e for k, (x, w, t) in enumerate(((96, 270, '표준작전절차(SOP)'), (378, 302, '긴급구조현장지휘규칙'), (692, 204, '무전교신 원칙'))) for e in (S(x, 210, w, 70, CARD, radius=12, stroke=LINE, sw=2, anim='rise', delay=.15 * k), T(x, 222, w, 46, t, 29, INK, 700, 'center', lh=1.55, ls=-.01, anim='rise', delay=.15 * k + .05))],
    # 그림 속의 나
    *tagat(1338, 800, '선착대장', TEAL, clamp=False, delay=.6),
    # 평가관 세 명 — 평가실 그림(49쪽)의 그 세 사람, 모니터에는 오른쪽 현장이 실제로 움직인다(2026-12-27 사용자 요청 "극대화해서", cut/r25_judges.py)
    dict(img('v-judges2.jpg', 96, 304, 800, 280, fit='cover', vsrc='media/firstin-v-judges2.mp4', anim='fade', delay=.5), px=50, py=0),
    img('s-judges-low.jpg', 96, 584, 800, 272, fit='fill', anim='fade', delay=.5, exit=1),
    S(96, 304, 800, 552, 'transparent', shape='rect', radius=0, stroke='#5B78A8', sw=2, anim='fade', delay=.6, exit=1),
    S(96, 304, 800, 280, 'transparent', shape='rect', radius=0, stroke='#5B78A8', sw=2, anim='fade', step=1),
    img('s-radio3.svg', 884, 722, 470, 170, fit='fill', anim='fade', delay=2.2, exit=1),      # 지휘관 무전 → 평가관
    S(1016, 872, 168, 50, 'rgba(11,17,33,.94)', '무전 음성', 28, '#7FE3E8', radius=8, stroke='#7FE3E8', sw=2, anim='pop', delay=2.5, exit=1, rd='t'),
    *[S(96 + cx - 78, 577, 156, 46, '#1D3560', '평가관 %d' % (k + 1), 28, '#FFFFFF', radius=24, stroke='#8FB4F0', sw=2, anim='pop', delay=1.2 + .25 * k, idle='ripple', idleC='143,180,240', idleP=3, idleAt=k, rd='t')
      for k, cx in enumerate((131, 402, 674))],
    # 핵심: 13 지표 = 말 + 행동, 아래는 평가 순서 다섯 칸(글 대신 그림)
    S(96, 648, 800, 366, ORL, shape='round', radius=16, stroke=OR, sw=3, step=1, anim='rise'),
    S(122, 672, 112, 52, OR, '핵심', 30, '#FFFFFF', radius=26, step=1, anim='pop', delay=.2),
    T(116, 722, 230, 140, '<span data-count="13">13</span>', 132, OR, 900, lh=1.05, ls=-.04, step=1, anim='rise', delay=.2),
    T(122, 854, 220, 56, '지표', 42, INK, 800, lh=1.2, step=1, anim='rise', delay=.3),
    *[e for k, (n, t) in enumerate((('say', '무전 지시'), ('do', '현장 지휘'))) for e in (
        S(352 + 268 * k, 672, 250, 238, CARD, shape='round', radius=14, stroke=LINE, sw=2, step=1, anim='rise', delay=.4 + .2 * k),
        img('s-key-%s.webp' % n, 356 + 268 * k, 676, 242, 194, fit='contain', step=1, anim='rise', delay=.45 + .2 * k),
        S(352 + 268 * k, 852, 250, 58, OR, t, 38, '#FFFFFF', radius=14, step=1, anim='rise', delay=.5 + .2 * k))],
    S(170, 948, 628, 4, OR, shape='rect', radius=0, step=1, anim='wipe', delay=1.2),
    *[e for k, t in enumerate(('출동', '지휘', '대응', '소통', '질의')) for e in (
        S(159 + 157 * k, 938, 24, 24, OR, shape='ellipse', radius=12, stroke='#FFFFFF', sw=3, step=1, anim='pop', delay=1.3 + .18 * k),
        T(101 + 157 * k, 964, 140, 42, t, 30, INK, 800, 'center', lh=1.3, step=1, anim='fade', delay=1.35 + .18 * k))],
], '[시간] 1분 · 클릭 1번\n"가상 화재 현장에 혼자 도착했다고 생각해 보십시오. 평가관은 무엇을 볼까요?" 화면 오른쪽 그림 = 불이 난 빌라 앞에 혼자 선 선착대장(나), 왼쪽 그림 = 다른 방에서 화면을 보고 무전을 들으며 기록하는 평가관 세 명(51쪽 평가실과 같은 그림, 모니터에는 오른쪽 현장이 그대로 움직인다: 빌라 전체 · 불난 창 · 지휘관). 점선 = 내 무전이 평가관에게 들어가는 길. (말로) 지금부터 20분, 평가관 세 명이 화면으로 보고 무전으로 듣는다.\n위쪽 세 칸 = 지휘관이 따라야 할 기준: 표준작전절차(지휘통제절차 SOP 100~113) · 긴급구조현장지휘규칙 · 무전교신 원칙(간결 · 명확, 호출 → 응답 → 송신 → 복창). "느낌으로 지휘하는 것이 아니라 이 기준대로 하는지를 봅니다."\n(클릭) 핵심 — 불을 얼마나 빨리 껐는지, 지시를 얼마나 많이 했는지가 아니다. 평가표에 정해진 지표 13개를 무전 지시와 현장 지휘로 보여 주었는지를 본다.\n이어서 다섯 칸이 켜진다 = 평가 순서: 출동중 상황관리 → 지휘권 확립 → 대응활동 → 의사소통, 지휘권 이양 → 질의응답. 오늘은 13개를 이 현장 순서대로 본다.\n"그래서 오늘은 평가표를 외우는 것이 아니라, 평가표가 현장의 어느 순간에 해당하는지를 눈으로 봅니다."\n[출처] 현장지휘관 자격인증 운영매뉴얼(2026. 12. 30. 시행) — 선착대장 자격인증 평가방법(가상 현장지휘 20분, 실기평가관 3명 이상, VR화면 · 무전음성으로 행동 관찰), 지휘통제절차 SOP 100~113 · 평가표의 「무선교신원칙」도 같은 자료. 긴급구조현장지휘규칙 = 「긴급구조대응활동 및 현장지휘에 관한 규칙」(행정안전부령)의 법제처 약칭, 2026-12-27 국가법령정보센터 확인. [확인 필요] 이 규칙은 현장지휘론이 표준현장지휘체계의 근거로 드는 법령이고, 평가표에 이름이 직접 적혀 있지는 않다.', '1분', '도입'))

# 진행 순서
AG = [('1부', '평가 방법', '어떻게 평가받는가', '12분'), ('2부', '평가 세부지표', '5항목 · 100점 · 13지표 · ★4', '11분'),
      ('3부', '표준 해설 ① ②', '출동중 상황관리 · 지휘권 확립', '22분'), ('', '쉬는 시간', '', '10분'),
      ('3부', '표준 해설 ③ ④ ⑤', '대응활동 · 의사소통, 지휘권 이양 · 질의응답', '52분'), ('', '정리', '', '7분')]
def floor_slide():
    """4쪽(2026-12-28 사용자 요청 「매끄럽게 컨트롤이 안돼 · 더 대단하다 느낄 정도로」): 영상을 갈아 끼우던 것을 실시간 입체 평면도(살아 있는 장치 floor3d · taestep/ts/floor3d.js)로 바꿈.
    클릭하면 카메라가 지금 자리에서 이어서 날아간다. 방 이름표는 장치가 방을 따라다니게 그리고, 아래 글판만 장의 요소다. 그물 · 빛 그림은 저장소 밖에서 만든다(시설 치수는 저장소에 두지 않는다)"""
    TL_, BL_ = '#2EC4BE', '#5EA0FF'; OG = '#FF7A29'
    R_ = ((3, '지휘관실 A', '평가자', OG), (6, '통제석', '퍼실리테이터 · 무전요원', BL_), (8, '평가관실', '평가관 3명', TL_))
    SIT = [[280, 2, 330, 376], [620, 2, 313, 376], [960, 2, 327, 376]]; BLK = [[280, 510, 330, 376], [960, 510, 327, 376], [620, 510, 313, 376], [280, 510, 330, 376]]      # 의자는 입체 모형 — 인물 조각에는 의자가 없다(2026-12-29)
    rooms = [dict(k=str(no), no=no, n=n, who=who, c=c, h=h, lift=lf, fw=.16 if lf else .12, spr=sp) for (no, n, who, c), h, lf, sp in zip(R_, (1.68, .885, .885), (0, .285, .285), ([[2, 2, 268, 919]], BLK, SIT))]
    POSE = [dict(az=-38, el=43, d=50, x=-1.4, y=1.6), dict(r=0, az=-30, el=31, d=12.2, x=.1, y=-.35, z=.6), dict(r=1, az=-54, el=44, d=11, x=.1, y=-.4, z=.0), dict(r=2, az=-27, el=39, d=13.2, x=.15, y=-.55, z=.25), dict(az=-34, el=46, d=54, x=-.6, y=.6)]
    e = [dict(id='floor3d', type='widget', kind='floor3d', x=0, y=0, w=1920, h=1080, anim='none', data='media/firstin-floor3d-c', ppl='media/firstin-floor3d-ppl-b.webp', men='media/firstin-floor3d-men-d', shade=[1304, 2], screen='media/firstin-v-floor-screens-b.mp4', stills=['media/firstin-floor3d-still-d%d.jpg' % i for i in range(5)], rooms=rooms, pose=POSE, fov=26, bg='#0B1121',
              alt='훈련센터 2층 입체 평면도. 지휘관실 A에서 평가자가 큰 화면을 보며 무전으로 지휘하고, 통제석에서 퍼실리테이터 · 무전요원 4명이 응답하고, 평가관실에서 평가관 3명이 평가표를 적는다. 세 곳이 무전 신호로 이어져 있다.')]
    e += [T(90, 56, 900, 80, '실기평가,', 60, '#FFFFFF', 800, lh=1.2, ls=-.02, anim='rise', delay=.2, exit=1, rk=1), T(90, 134, 900, 66, '이 층이 함께 움직인다', 46, '#FFA45C', 800, lh=1.25, ls=-.02, anim='rise', delay=.4, exit=1, rk=2)]
    num = lambda x, y, d_, no, c, fs, **k: [S(x, y, d_, d_, c, shape='ellipse', radius=d_ // 2, rd=0, **k), T(x - 20, y + d_ / 2 - fs * .75, d_ + 40, fs * 1.5, str(no), fs, '#0B1121', 800, 'center', lh=1.5, rd=0, **k)]
    SAY = ('화면을 보고 무전으로 지휘한다', '출동대 역할로 응답하고 상황을 준다', '보고 들으며 평가표에 점수를 매긴다'); Q = ('"현장지휘관 도착, 지휘권 선언"', '"펌프차, 방수 개시"', '13개 지표 · 100점')
    for k, (no, n, who, c) in enumerate(R_, 1):
        x = dict(step=k, exit=k + 1); d = 1.15; nw = len(n.replace(' ', '')) * 41 + n.count(' ') * 12
        e += [S(90, 838, 1010, 186, 'rgba(11,17,33,.93)', shape='round', radius=14, stroke='rgba(255,255,255,.16)', sw=2, anim='rise', delay=d, **x), S(90, 838, 10, 186, c, shape='rect', radius=0, anim='rise', delay=d, **x),
              *num(128, 862, 56, no, c, 36, anim='rise', delay=d, **x), T(206, 858, nw + 20, 64, n, 44, '#FFFFFF', 800, lh=1.4, ls=-.02, anim='rise', delay=d, **x),
              T(226 + nw, 865, 860 - nw, 54, who, 34, c, 800, lh=1.5, ls=-.02, anim='rise', delay=d, **x), T(128, 940, 940, 62, SAY[k - 1], 40, '#E2E8F4', 700, lh=1.45, ls=-.02, anim='rise', delay=d + .1, **x),
              S(1124, 946, 70 + 28.5 * len(Q[k - 1]), 78, c, Q[k - 1], 34, '#0B1121', shape='round', radius=12, anim='pop', delay=d + .7, **x)]
    e += [S(90, 930, 1740, 100, 'rgba(11,17,33,.94)', shape='round', radius=12, stroke='#FF7A29', sw=3, step=4, anim='wipe', delay=1.9), S(90, 930, 160, 100, OR, '핵심', 42, '#FFFFFF', shape='round', radius=12, step=4, anim='wipe', delay=1.9, rk=8),
          T(290, 944, 1500, 72, '말하면 움직이고, 보여 준 만큼 평가된다', 46, '#FFFFFF', 800, lh=1.5, ls=-.02, step=4, anim='fade', delay=2.2, rk=9)]
    return slide('floor', e, '[시간] 2분 · 클릭 4번\n장이 열리면 훈련센터 2층 평면도가 그려지고 벽이 솟는다(약 5초, 저절로). 도중에 눌러도 끊기지 않고 이어서 들어간다. 화면을 끌면 돌아간다(다음 클릭 때 제자리로 돌아옴). "여러분이 평가받을 곳입니다. 세 곳이 동시에 움직입니다."\n(클릭 1) 3번 지휘관실 A = 평가자. 큰 화면으로 현장을 보고 무전기로 지휘한다. 앞 테이블에 탁상 마이크 · 상황판 · 보드마카가 있다.\n(클릭 2) 6번 통제석 = 퍼실리테이터 · 무전요원. 출동대 역할로 응답하고 상황을 부여한다. "여러분이 말하지 않으면 펌프차도 움직이지 않습니다."\n(클릭 3) 8번 평가관실 = 평가관 3명. 같은 화면을 보고 무전을 들으며 평가표에 점수를 매긴다. "평가관에게는 여러분의 표정이 아니라 말과 행동만 보입니다."\n(클릭 4) 세 곳이 무전으로 이어진다 → 핵심: 말하면 움직이고, 말해야 점수가 된다.\n[확인 필요] 방 번호(3 · 6 · 8)와 자리, 퍼실리테이터 · 무전요원 인원(그림은 4명 — 2026-12-28 사용자 확인), 책상 위 소품 배치는 운영 때 실제와 맞는지 확인한다. 무전 문구는 설명을 위한 예시다.\n[출처] 평가관 3명 이상 · VR 화면과 무전 음성으로 관찰 · 지표 13개 100점 = 현장지휘관 자격인증 운영매뉴얼(2026. 12. 30. 시행). 평면도 = 훈련센터 2층 배치(2026-12-27 사용자 결정으로 공개).', '2분', '도입', bg={'fill': '#0B1121', 'off': True}, tr='fade')


# ── 학습목표 · 무전 말하기 연습 · 확인 문제(2026-12-28 검사 대비 · 사용자 승인으로 새로 넣은 세 장) ──
def goals_slide():
    e = head('도입', '이 교육이 끝나면 세 가지를 할 수 있다', '학습목표')
    G_ = (('g-evalroom3.jpg', '설명한다', '실기평가의 진행 방식과<br>합격 조건 두 가지', '1부', '#5C8FD6'), ('s-dx-size-kba.webp', '연결한다', '지표 13개를 출동부터<br>이양까지 현장 순서에', '2부 · 3부', OR), ('s-dx-say-iba.webp', '말한다', '핵심 단어를 넣어<br>무전으로 지시하고 보고', '3부', TEAL))
    for k, (p, v, t, w, c) in enumerate(G_):
        x = 96 + 584 * k; d = round(.3 + .3 * k, 2); kw = dict(anim='rise', delay=d)
        e += [S(x, 236, 560, 620, CARD, shape='round', radius=16, stroke=LINE, sw=2, **kw), dict(img(p, x + 14, 250, 532, 270, fit='cover', anim='zoom', delay=d + .1, dur=.6, rd=0), radius=10), S(x, 236, 10, 620, c, shape='rect', radius=0, **kw),
              S(x + 34, 544, 64, 64, c, str(k + 1), 38, '#FFFFFF', shape='ellipse', radius=32, anim='pop', delay=d + .3), T(x + 118, 540, 420, 76, v, 54, '#FFFFFF', 800, lh=1.35, ls=-0.03, rk=10 + 3 * k, **kw),
              T(x + 34, 634, 500, 110, t, 36, SUB, 700, lh=1.45, ls=-0.03, rk=11 + 3 * k, **kw), S(x + 34, 776, 30 + 34 * len(w.replace(' ', '')), 50, 'rgba(255,255,255,.14)', w, 28, '#FFFFFF', shape='round', radius=25, anim='fade', delay=d + .4, rd=0)]
    return slide('goals', e + [band('끝나기 전에 무전 말하기 연습 · 확인 문제로 스스로 확인한다', 1)], '', '', '도입')


def practice_slide():
    e = head('④ 의사소통, 지휘권 이양', '짝과 함께, 무전으로 말해 본다', '2인 1조 · 4분')
    # 두 역할과 네 박자
    e += [S(96, 226, 1240, 300, CARD, shape='round', radius=16, stroke=LINE, sw=2, anim='rise')]
    for x, ic, ix, iw, a, b, c in ((120, 'cmdr', 141, 228, '선착대장', '부르고 지시한다', OR), (1040, 'crew', 1025, 300, '출동대', '응답하고 복창한다', TEAL)):      # 그림: cut/r82_prac.py
        e += [img('s-prac-%s-a.webp' % ic, ix, 234, iw, 187.5, fit='contain', anim='zoom', delay=.3, rd=0), S(x, 420, 270, 50, c, a, 32, '#FFFFFF', shape='round', radius=10, anim='rise', delay=.4), T(x - 20, 474, 310, 44, b, 28, SUB, 700, 'center', lh=1.4, ls=-0.03, anim='fade', delay=.5)]
    for k, (t, c, rt) in enumerate((('호출', OR, 1), ('응답', TEAL, 0), ('송신', OR, 1), ('복창', TEAL, 0))):
        y = 244 + 66 * k; d = round(.6 + .3 * k, 2)
        e += [S(420, y, 590, 54, 'rgba(255,255,255,.08)', shape='round', radius=27, anim='fade', delay=d), S(560, y, 310, 54, c, '%d  %s' % (k + 1, t), 32, '#FFFFFF', shape='round', radius=27, anim='left' if rt else 'right', delay=d + .1),
              dict(img('s-arrow-a.svg', 912 if rt else 448, y + 8, 70, 38, anim='fade', delay=d + .3, rd=0), **({} if rt else {'flip': True}))]
    # 상황 셋: 문장이 아니라 넣을 낱말만
    for k, (a, w) in enumerate((('도착 보고와 지휘권 선언', ('현장 도착', '지휘권 선언', '지휘소 위치')), ('임무 지시', ('누가', 'D방면', '연소확대 방지')), ('우선순위보고 받기', ('4층', '구조대상자 발견', '추가 인원 필요')))):
        y = 546 + 122 * k; d = round(1.2 + .25 * k, 2)
        e += [S(96, y, 1240, 110, CARD, shape='round', radius=14, stroke=LINE, sw=2, anim='rise', delay=d), S(96, y, 10, 110, OR, shape='rect', radius=0, anim='rise', delay=d), S(126, y + 27, 56, 56, OR, str(k + 1), 34, '#FFFFFF', shape='ellipse', radius=28, anim='pop', delay=d + .2), T(202, y + 28, 380, 54, a, 35, '#FFFFFF', 800, lh=1.5, ls=-0.03, anim='rise', delay=d)]
        ws = [max(132, round(uw(t) * 31 + 64)) for t in w]; x = 1316 - sum(ws) - 14 * 2
        for t, ww in zip(w, ws): e.append(S(x, y + 27, ww, 56, 'rgba(255,255,255,.14)', t, 30, '#FFE1CC', shape='round', radius=28, anim='pop', delay=d + .3)); x += ww + 14
    # 오른쪽: 4분 시계와 들을 것 네 가지
    e += [S(1364, 226, 460, 684, CARD, shape='round', radius=16, stroke=LINE, sw=2, anim='rise', delay=.2), T(1364, 244, 460, 46, '2분 뒤 역할을 바꾼다', 31, '#FFB98A', 800, 'center', lh=1.4, ls=-0.03, anim='fade', delay=.4),
          {'id': 'prac-clock', 'type': 'widget', 'kind': 'countdown', 'sec': 240, 'mmss': 1, 'look': 'dark', 'unit': '남음', 'x': 1464, 'y': 298, 'w': 260, 'h': 260, 'at': 1, 'anim': 'fade'}, T(1396, 578, 400, 44, '짝의 말에서 듣는다', 29, '#7ADCE6', 800, lh=1.4, anim='fade', delay=.6)]
    for k, t in enumerate(('먼저 불렀는가', '응답을 기다렸는가', '짧고 분명한가', '복창을 확인했는가')): e += [S(1396, 632 + 66 * k, 44, 44, TEAL, '✓', 28, '#FFFFFF', shape='ellipse', radius=22, anim='pop', delay=round(.7 + .12 * k, 2), rd=0), T(1456, 630 + 66 * k, 350, 48, t, 32, '#FFFFFF', 700, lh=1.45, ls=-0.03, anim='left', delay=round(.7 + .12 * k, 2))]
    e += [S(96, 930, 1728, 84, OR, '외운 문장이 아니라, 낱말을 넣은 내 말로', 38, '#FFFFFF', radius=14, anim='wipe', delay=2.0), S(0, 0, 8, 8, 'rgba(0,0,0,0)', shape='rect', radius=0, anim='none', step=1)]
    return slide('practice', e, '', '', '④ 의사소통, 지휘권 이양')


def quiz_slide():
    e = head('정리', '세 문제로 스스로 확인한다', '확인 문제')
    Q_ = (('총점 82점. 주요행동지표 하나에서<br>평가관 과반수가 최저점을 주었다. 합격인가?', '불합격', '70점 이상이어도<br>조건 2에 걸린다', '#C93A2B'),
          ('전술 우선순위의 빈칸은?<br>대원안전 – <b style="color:#FFB98A">(　　　)</b> – 재산보호 – 사고안정화 – 환경보호', '인명구조', '대원안전 다음,<br>재산보호보다 먼저', OR),
          ('"긴급탈출"을 고립된 대원은 몇 번 송신하고,<br>지휘관은 몇 번 전파하는가?', '3회 · 5회', '대원 3회(SOP)<br>지휘관 5회(현장지휘론)', '#1F6FBF'))
    for k, (q, a, b, c) in enumerate(Q_):
        y = 226 + 232 * k; d = round(.2 + .2 * k, 2); st = dict(step=k + 1)
        e += [S(96, y, 1728, 214, CARD, shape='round', radius=16, stroke=LINE, sw=2, anim='rise', delay=d), S(130, y + 67, 80, 80, '#24406F', str(k + 1), 46, '#FFFFFF', shape='ellipse', radius=40, anim='pop', delay=d + .2), T(246, y + 48, 900, 120, q, 38, '#FFFFFF', 700, lh=1.5, ls=-0.035, nogrow=1, rk=10 + 5 * k, anim='rise', delay=d),
              S(1190, y + 14, 616, 186, 'rgba(255,255,255,.06)', '?', 90, '#8FA0BF', shape='round', radius=12, stroke='rgba(255,255,255,.22)', sw=2, anim='fade', delay=d + .3, exit=k + 1, rd=0),
              S(1190, y + 14, 616, 186, c, shape='round', radius=12, anim='fold', **st), T(1200, y + 28, 596, 76, a, 54, '#FFFFFF', 800, 'center', lh=1.35, ls=-0.03, rk=11 + 5 * k, anim='pop', delay=.25, **st), T(1200, y + 106, 596, 84, b, 28, '#FFFFFF', 600, 'center', lh=1.4, ls=-0.03, rk=12 + 5 * k, anim='fade', delay=.45, **st)]
    return slide('quiz', e + [band('답하지 못한 문제가 오늘 더 볼 곳이다', 4)], '', '', '정리')


SL.append(floor_slide())
SL.append(goals_slide())
els = [img('g-enroute-f-g.jpg', 0, 0, 1920, 1080, fit='cover', kb='zoom-in', kbSpeed=.5, kbAmt=.4), S(0, 0, 1920, 1080, 'rgba(9,14,29,.80)', shape='rect', radius=0, anim='none')] + head('도입', '오늘의 진행 순서', '120분 · 강의와 연습')
# 이야기판: 부마다 실제 장면 그림이 한 장씩 넘어오며 펼쳐지고, 아래 띠가 120분을 길이로 보여 준다(2026-12-25 사용자 요청 "레퍼런스 중 제격인 것으로")
AGP = [('g-evalroom3.jpg', 14, 60, 1.0), ('g-evalroom3.jpg', 92, 40, 1.15), ('g-street-w-f.jpg', 62, 70, 1.3), ('g-after-f.jpg', 92, 96, 1.5), ('g-cutz2-n.jpg', 38, 30, 1.25), ('g-handover2.jpg', 84, 92, 1.5)]
AGT = [('평가 방법', '어떻게<br>평가받는가'), ('세부지표', '5항목 · 100점<br>13지표 · ★ 4'), ('표준 해설 ① ②', '출동중 상황관리<br>지휘권 확립'), ('쉬는 시간', '물 한 잔,<br>질문 받기'), ('표준 해설 ③ ④ ⑤', '대응활동 · 소통과<br>이양 · 질의응답'), ('확인 · 정리', '확인 문제 셋<br>가져갈 셋')]
AGC = ['#5C8FD6', '#5C8FD6', OR, '#6B7690', OR, '#2FA4B0']
for k, (p, a, b, m) in enumerate(AG):
    x, d, w = 96 + k * 290, round(.25 + .32 * k, 2), 278
    f, px, py, z = AGP[k]
    kw = dict(anim='swing', ao=[x, 470], dur=.9, delay=d)
    els.append(S(x, 236, w, 470, 'rgba(10,16,32,.82)', shape='round', radius=12, stroke='rgba(255,255,255,.24)', sw=2, **kw))
    e = img(f, x + 2, 238, w - 4, 250, fit='cover', px=px, py=py, radius=10, **kw); e['zoom'] = z; els.append(e)
    els.append(S(x, 482, w, 7, AGC[k], shape='rect', radius=0, **kw))
    els.append(S(x + 14, 250, 92 if p else 0, 46, 'rgba(9,14,29,.88)', p, 26, '#FFFFFF', radius=6, **kw) if p else T(x, 236, 10, 10, '', 24, anim='none'))
    els.append(T(x + 18, 506, w - 28, 44, AGT[k][0], 29, '#FFFFFF', 800, ls=-0.05, **kw))
    els.append(T(x + 18, 552, w - 28, 76, AGT[k][1], 25, '#C9D3E6', 600, lh=1.42, ls=-0.03, **kw))
    els.append(T(x + 18, 634, w - 34, 60, '<span data-count="%s">%s</span><span style="font-size:27px">분</span>' % (m[:-1], m[:-1]), 48, '#FF9A4D', 800, 'right', lh=1.15, **kw))
# 시간 띠: 카드마다 색 띠가 실제 길이의 칸으로 이어진다(2026-12-30 사용자 요청 「더 퀄리티 있는 레퍼런스를 찾아서」). 지휘대장 교안 6쪽과 같은 timebar.py
import timebar
els += timebar.bar(S, T, lambda x, y, w, h, f, **k: img(f[8:], x, y, w, h, **k), 'firstin-ag', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../taestep/media'), [('도입', 6, '#5C7CA8', None, 0), ('1부', 12, '#5C8FD6', 0, 0), ('2부', 11, '#5C8FD6', 1, 0), ('3부 ① ②', 22, OR, 2, 1), ('쉼', 10, '#6B7690', 3, 0), ('3부 ③ ④ ⑤', 52, OR, 4, 1), ('정리', 7, '#2FA4B0', 5, 0)])
els.append(T(96, 932, 1728, 56, '3부가 본론' + ARW + HL('한 화재 현장') + '을 출동부터 지휘권 이양까지 끝까지 따라갑니다', 36, '#FFFFFF', 800, 'center', ls=-0.02, anim='chars', delay=4.6))
SL.append(slide('agenda', els, '[시간] 1분 · 클릭 없음(장이 열리면 그림 카드 여섯 장이 차례로 넘어오고, 아래 띠가 120분을 길이로 채운다 — 약 6초)\n도입 5분 + 1부 12분 + 2부 13분 + 3부 앞 26분 + 쉬는 시간 10분 + 3부 뒤 50분 + 정리 4분 = 120분.\n쉬는 시간 10분은 교육 운영에 맞춰 넣은 가정이다 — 필요 없으면 이 줄과 쉬는 시간 장을 빼고 3부 시간을 늘린다.\n"3부가 오늘의 본론입니다. 한 현장을 처음부터 끝까지 따라갑니다."', '1분', '도입'))

# ── 1부 평가 방법 ──
SEC1 = '1부 평가 방법'


def ptitle(no, y, a, b, fs):
    """부 표지 제목(2026-12-26 사용자 지적 "5페이지 슬라이드 제목이 글씨 효과 별로야"): 예전에는 글줄이 가림막에서 밀려 올라와 글자가 반 토막으로 보였다. 이제 글자를 자르지 않고 한 줄씩 또렷해진다"""
    h = round(fs * 1.24)
    return [T(96, y, 120, 60, no, 44, OR, 800, anim='fade', dur=.5), S(196, y + 28, 300, 4, OR, shape='rect', radius=0, anim='wipe', dur=.9, delay=.2),
            T(96, y + 76, 860, h, a, fs, INK, 800, lh=1.18, ls=-0.03, anim='blur', dur=.9, delay=.35), T(96, y + 76 + h, 860, h, b, fs, INK, 800, lh=1.18, ls=-0.03, anim='blur', dur=.9, delay=.8)]


def p1list():
    r_ = []
    for k, t in enumerate(('선착대장이란', '인증 3단계', '실기평가 30분', '평가 방식', '합격기준')):
        y, d = 600 + k * 66, round(1.35 + .14 * k, 2)
        r_ += [T(96, y, 60, 50, str(k + 1), 34, OR, 800, lh=1.4, anim='rise', dur=.6, delay=d), T(156, y, 640, 50, t, 34, INK, 700, lh=1.4, ls=-0.02, anim='rise', dur=.6, delay=d)]
        if k < 4: r_.append(S(96, y + 57, 560, 2, 'rgba(255,255,255,.2)', shape='rect', radius=0, anim='wipe', dur=.6, delay=d))
    return r_


SL.append(slide('p1', bleed('arrive', (56, 296, 900, 482)) + [*ptitle('1부', 240, '선착대장 자격인증,', '어떻게 ' + HL('평가받는가'), 88)] + p1list(),
                '[시간] 1분 · 클릭 없음\n"먼저 평가가 어떻게 진행되는지 짧게 봅니다."', '1분', SEC1, tr='zoom'))

els = lhead('1부 평가 방법', '선착대장은 가장 먼저 도착한 지휘관이다', 'arrive', city=True)
els += ftag(76.8, 74.8, '선착대장', w=190, delay=.6) + ftag(59, 74, '가장 먼저 도착한 출동대', '#3A4A63', w=330, delay=.8)
els += [S(96, 262, 760, 170, CARD, shape='round', radius=14, stroke=LINE, sw=2, anim='rise'), S(96, 262, 10, 170, TEAL, shape='rect', radius=0, anim='rise'),
        T(130, 276, 300, 40, '누구인가', 24, TEAL, 800, anim='rise'),
        T(130, 322, 300, 90, '선착대장', 64, OR, 800, lh=1.2, ls=-0.04, anim='chars', delay=.4),
        T(400, 312, 436, 100, '119안전센터 · 구조대 · 지역대의<br>출동대를 지휘하는 ' + HL('팀장') + '', 27, INK, 700, lh=1.5, ls=-0.02, anim='mask', delay=0.9)]
for k, (a, b) in enumerate([('평가의 초점', '신속한 상황대처 · 초기현장 장악 및 보고'), ('평가의 목적', '팀장, 단일 출동대의 장으로서 직무수행능력을 높인다'), ('평가 방식', '')]):
    y = 446 + k * 142
    key = k == 2   # 마지막 칸(실기평가만)이 이 장의 핵심
    els += [S(96, y, 760, 130, ORL if key else CARD, shape='round', radius=14, stroke=OR if key else LINE, sw=3 if key else 2, step=k + 1, anim='rise'),
            S(96, y, 10, 130, OR if key else TEAL, shape='rect', radius=0, step=k + 1, anim='rise'),
            T(130, y + 14, 700, 40, a, 24, OR if key else TEAL, 800, step=k + 1, anim='rise'),
            *([T(130, y + 54, 706, 66, b, 29, INK, 700, lh=1.3, ls=-0.02, step=k + 1, anim='rise', delay=.1)] if b else [])]
els.append(lband('지휘팀이 오기 전 몇 분,<br>그 시간을 지휘하는 사람을 평가한다', 4, 886))
SL.append(slide('who', els, '[시간] 2분 · 클릭 4번\n오른쪽 그림 = 가장 먼저 도착한 출동대와 선착대장(미니어처 그림). "선착대장 자격인증의 대상은 소방위, 출동대를 지휘하는 팀장입니다." (클릭) 평가의 초점 — 신속한 상황대처, 초기현장 장악 및 보고. (클릭) 목적. (클릭) 면접 없이 실기평가만. (클릭) 띠.\n[출처] 현장지휘관 자격인증 운영매뉴얼(2026. 12. 30. 시행) — 평가과정 설계 ➊ 선착대장, 선착대장 자격인증 과정(교육대상 소방위).\n[확인 필요] 근거로 삼은 운영매뉴얼은 2026. 12. 30. 시행된 일곱 번째 개정판이다.', '2분', SEC1))

els = head('1부 평가 방법', '인증은 3단계, 마지막이 실기평가다')
ST = [('1단계', '사이버교육', '나라배움터(중앙소방학교)', '60점 이상', '각 과목 40점 이상,<br>전 과목 평균 60점 이상'),
      ('2단계', '집합교육', '35시간 이상', '60점 이상', '교육 수료 기준'),
      ('3단계', '실기평가', '가상재난(VR) 현장지휘', '70점 이상', '과정평가형으로<br>운영 가능')]
SC = ['#4F7DC0', '#168C98', OR]
# 입체 영상(2026-12-26 사용자 요청 「좀 더 자연스럽게 · 패치 생성 · 동기부여」): 지휘관이 무릎 · 팔을 움직여 21단(단계마다 7단)을 오르고, 정상에서 돌아서 경례하면 현장지휘관 패치가 날아와 붙는다.
# 2026-12-26 2차(사용자 결정 「7쪽 시험판으로 바꿔줘」): 사용자가 준 지휘관 미니어처 8자세(iso/fig-cmdr-*.webp)가 달리기 → 도약 → 착지 → 일어서기 → 가리키기. 계단 배경 = town/climb_bg.py(블렌더) · 합성 = town/run_comp.py · 글 시각 = town/run.json
# 1차 판을 만든 도구: town/climb.py(블렌더) → town/post.py climb. 글(단계 · 합격 기준 · 자격인증)은 영상 위 요소라 고칠 수 있다. 자리 · 시각은 climb.json 에서
CJ = json.load(open(os.path.join(HERE, 'town/climb.json'))); VX, VY, VW, VH = 96, 190, 1728, 450; cq = lambda p: (VX + p[0] * VW, VY + p[1] * VH)
RJ = json.load(open(os.path.join(HERE, 'town/run.json'))); TON = RJ['card']
els.insert(0, img('v-run2.jpg', 0, 0, 1920, 640, vsrc='media/firstin-v-run2.mp4', loop=False, anim='none'))   # 제목 아래에 깐다(배경까지 함께 담은 영상)
for k in range(3):
    tx, ty = cq(CJ['front'][k * 7 + 4]); by = cq(CJ['base'][k * 7 + 4])[1]
    els.append(T(tx - 120, (ty + by) / 2 - (25 if k else 17), 240, 50 if k else 40, '%d단계' % (k + 1), 40 if k else 30, '#FFFFFF', 800, 'center', ls=-0.02, anim='fade', delay=.6))
    fx0, fy0 = cq(CJ['front'][k * 7 + 5]); dl = RJ['pill'][k]
    els += [S(fx0 - 214, fy0 - 134, 214, 58, '#F7F9FC', ST[k][3], 32, INK, radius=8, anim='pop', delay=dl, emph='pulse'), S(fx0 - 214, fy0 - 134, 9, 58, SC[k], shape='rect', radius=0, anim='pop', delay=dl)]
els.append(S(1612, 174, 212, 62, OR, '자격인증', 34, '#FFFFFF', radius=8, anim='pop', delay=RJ['badge'], idle='ripple', idleC='255,154,77', idleP=2.4))
# 2026-12-27 사용자 요청 「핵심 위주로 · 글보다 눈으로」: 그림 + 이름 + 핵심어 하나. 점수는 계단 위 꼬리표가 말하므로 카드에서 뺐다. 자세한 기준은 노트
# 그림 = cut/r40_steps.py(2026-12-27 사용자 요청: 온라인 수강 · 강의실에 앉은 소방관 · 평가실에서 평가받는 기동복 응시자)
PC7 = [('cyber', 272, 214, '나라배움터'), ('class', 272, 214, '35시간 이상'), ('exam', 272, 214, 'VR 현장지휘')]
for k, (a, b, c, d_, e) in enumerate(ST):
    x = 96 + k * 592; last = k == 2; pn, pw, ph, key = PC7[k]; kw = dict(anim='rise', delay=TON[k])
    els.append(S(x, 656, 544, 244, ORL if last else CARD, shape='round', radius=16, stroke=OR if last else LINE, sw=3 if last else 2, **kw))
    els.append(dict(img('s-st-%s-a.webp' % pn, x + 15, 656 + (244 - ph) / 2, pw, ph, fit='cover', anim='zoom', delay=TON[k] + .2), radius=10))
    els.append(T(x + 306, 682, 236, 40, a, 26, OR if last else TEAL, 800, **kw))
    els.append(T(x + 306, 722, 244, 64, b, 42, INK, 800, lh=1.25, ls=-0.03, **kw))
    els.append(S(x + 306, 802, 226, 60, OR if last else 'rgba(255,255,255,.12)', key, 30, '#FFFFFF', radius=30, anim='pop', delay=TON[k] + .35))
    if k < 2: els.append(T(x + 546, 742, 44, 70, '→', 40, OR, 800, 'center', anim='left', delay=TON[k + 1] - .3))
els.append(band('오늘의 목표' + ARW + '3단계 실기평가 70점 이상이어야 한다', 1))
SL.append(slide('stage3', els, '[시간] 2분 · 클릭 1번\n장에 들어오면 저절로 시작한다(약 12초): 현장지휘관이 21단(단계마다 7단)을 달려 오르고, 단계가 바뀔 때마다 뛰어넘는다. 디딘 단에 색이 들어오고, 한 단계가 끝날 때마다 합격 기준(60 · 60 · 70점)이 선다. 정상에 착지해 일어나 앞을 가리키면, 「현장지휘관 Ⅰ」 패치가 날아와 붙으며 「자격인증」 표시가 뜬다(패치 = 사용자가 준 사진의 글자 · 등급은 그대로, 재질 · 비율은 새로 다듬은 그림). 패치가 붙는 순간에는 말을 멈추고 보게 한다 — "오늘 교육이 끝나면 여러분이 받을 표시입니다"처럼 단정하지 말고 "여러분이 향하는 자리"로 말한다. 지휘관이 달리는 동안은 보게 두고, 멈춘 뒤 단계 설명을 한다.\n1단계 사이버교육(나라배움터 — 중앙소방학교): 각 과목 40점 이상, 전 과목 평균 60점 이상 → 2단계 집합교육 35시간 이상 — 60점 이상 → 3단계 실기평가(가상재난 VR 현장지휘, 과정평가형으로 운영 가능) — 70점 이상. (클릭) 띠.\n[출처] 현장지휘관 자격인증 운영매뉴얼(2026. 12. 30. 시행) — 선착대장 자격인증 과정(평가절차: 사이버교육 → 집합교육 → 실기평가, 교육시간 35시간 이상), 사이버교육 합격기준(각 과목 40점 이상, 전 과목 평균 60점 이상).', '2분', SEC1))

els = head('1부 평가 방법', '실기평가는 한 사람에 약 30분이다')
TL = [('5분', '평가 안내', '가상환경 추첨', 5, '#5C7CA8'), ('20분', '가상(VR) 현장지휘', '상황관리 · 대응활동 · 인명구조 및 대원 안전', 20, OR), ('5분', '질의응답', '확인하지 못한 역량을 추가 평가', 5, '#55627A')]
bx = 96
els.append(S(96, 440, 1728, 124, 'rgba(255,255,255,.07)', shape='rect', radius=0, stroke='rgba(255,255,255,.22)', sw=2, anim='wipe', dur=.9))      # 첫 화면: 30분 전체 길이(빈 자) — 클릭마다 5 · 20 · 5분이 채워진다
for x in (384, 1536): els.append(S(x - 1, 440, 2, 124, 'rgba(255,255,255,.22)', shape='rect', radius=0, anim='fade', delay=.7))
els.append(T(96, 440, 1728, 124, '약 30분', 60, INK, 800, 'center', lh=1.1, valign='middle', anim='fade', delay=.5, exit=1, rd=0))
els.append(img('g-room-one.webp', 96, 214, 274, 134, fit='cover', radius=12, anim='zoom', step=1, delay=.3))   # 평가 안내: 선착대장이 있는 칸
els.append(img('g-room-three.webp', 1550, 214, 274, 134, fit='cover', radius=12, anim='zoom', step=3, delay=.3))   # 질의응답: 평가관 3명이 있는 칸
els.append(dict({k: v for k, v in plate('entry', kb='zoom-in', anim='zoom').items() if k != 'fx'}, src='media/firstin-g-alone-a.webp', x=384, y=214, w=1124, h=186, px=50, py=50, zoom=1, radius=16, step=2, delay=0.3))      # 지휘관이 가운데 선 장면(cut/r73_alone.py, 9회차)
els.append(S(436, 318, 446, 72, 'rgba(10,17,38,.94)', shape='round', radius=10, step=2, anim='wipe', dur=.6, delay=.6))
els.append(S(436, 318, 8, 72, OR, shape='rect', radius=0, step=2, anim='fade', delay=.6))
els.append(T(466, 318, 404, 72, '혼자 지휘하는 <span style="color:#FFA45C">20분</span>', 36, '#FFFFFF', 800, lh=1.2, ls=-0.02, step=2, anim='mask', delay=.8, valign='middle', rk=4))
for k, (m, a, b, n, col) in enumerate(TL):
    w = 1728 * n / 30
    els.append(S(bx, 414, w + (26 if k < 2 else 0), 150, col, '', 60, shape='block', depth=26, step=k + 1, anim='wipe', dur=.9))
    els.append(T(bx, 440, w - (26 if k == 2 else 0), 124, '<span data-count="%d">%d</span>분' % (n, n), 60, '#FFFFFF', 800, 'center', lh=1.1, valign='middle', step=k + 1, anim='fade', delay=.3, **({'rd': 0} if k == 1 else {'rk': (2, 0, 7)[k]})))
    els.append(T(bx, 356 if k != 1 else 572, w, 40, a, 26, INK if k != 1 else OR, 800, 'center', step=k + 1, anim='fade', delay=.4, rk=(1, 5, 6)[k]))
    bx += w
for t, x in ((0, 96), (5, 384), (25, 1536), (30, 1824)):
    els.append(T(x - 60, 572, 120, 36, '%d분' % t, 24, MUTE, 700, 'center', anim='fade'))
for k, (m, a, b, n, col) in enumerate(TL):
    kw = {'step': k + 1, 'rk': 8}
    if k < 2: kw['exit'] = k + 2
    els.append(T(96, 624, 1728, 50, '<b style="color:%s">%s</b>　%s' % (OR if k == 1 else INK, a, b), 30, SUB, 600, 'center', **kw))
els.append(S(96, 690, 1728, 180, CARD, shape='round', radius=16, stroke=LINE, sw=2, step=4))
els.append(T(136, 714, 1650, 46, '평가표로 보면', 30, TEAL, 800, step=4, rk=9))
els.append(T(136, 776, 1650, 70, '가상 현장지휘 20분 = 평가항목 ①~④ <b style="color:%s">90점</b>　·　질의응답 5분 = 평가항목 ⑤ <b style="color:%s">10점</b>' % (OR, OR), 44, INK, 700, step=4, rk=10))
els.append(band('20분 안에 지표 12개를 보여 줘야 한다' + ARW + '순서를 몸에 익힌다', 5))
SL.append(slide('time30', els, '[시간] 2분 · 클릭 5번\n위쪽 입체 띠: 30분을 길이로 나눈 띠(5 · 20 · 5)가 클릭마다 자란다. 양 끝 5분 구간 위 그림 = 평가실(왼쪽: 선착대장이 있는 칸, 오른쪽: 질의응답을 하는 평가관 3명). 20분 구간 위 그림 = 가상 현장지휘 장면(미니어처 그림 — 가운데 파란 헬멧이 무전으로 지휘하는 선착대장).\n(클릭) 평가 안내 5분 — 가상환경을 추첨한다. (클릭) 가상(VR) 현장지휘 20분. (클릭) 질의응답 5분. (클릭) 평가표와 잇기: ①~④ 항목 90점(7+20+49+14)은 현장지휘에서, ⑤ 질의응답 10점. (클릭) 띠.\n"20분에 지표 12개입니다. 하나에 2분이 채 안 됩니다."\n[출처] 현장지휘관 자격인증 운영매뉴얼(2026. 12. 30. 시행) — 선착대장 자격인증 평가방법: 평가안내 5분 → 현장지휘 20분 → 질의응답 5분. 「약 30분」은 세 시간을 더한 값이다.', '2분', SEC1))

els = lhead('1부 평가 방법', '가상 재난 현장에서, 무전으로 평가받는다', 'cmd', city=True)
# 2026-12-27 사용자 요청: 글을 줄이고 미니어처로(추첨 = 운영매뉴얼 예시 다섯 곳 · 관찰 = 지휘관의 화면 · 무전이 칸막이 너머 평가관에게 · 돌발 = 전기차 화재), 「평가관」 칸은 3쪽과 겹쳐 뺌, 핵심 = 큰 무전기. 그림 = town/how3d.py
M9 = os.path.join(HERE, '../../taestep/media/'); CY = [236, 450, 704]; CH9 = [204, 244, 166]; from PIL import Image as _I
for k, (a, key) in enumerate((('가상환경 추첨', '5곳 중 1곳'), ('관찰 방식', '화면 + 무전'), ('돌발 상황', '지휘 중 갑자기'))):
    y, hot = CY[k], k == 2; kw = dict(step=k + 1, anim='rise')
    els += [S(96, y, 760, CH9[k], ORL if hot else CARD, shape='round', radius=14, stroke=OR if hot else LINE, sw=3 if hot else 2, **kw), S(96, y, 10, CH9[k], OR if hot else INK, shape='rect', radius=0, **kw),
            S(120, y + 12, 42, 42, OR if hot else INK, '%d' % (k + 1), 26, '#FFFFFF', shape='ellipse', radius=21, step=k + 1, anim='pop', delay=.15),
            T(176, y + 10, 300, 46, a, 31, OR if hot else INK, 800, **kw), S((620, 118, 372)[k], y + (11, 66, 11)[k], 218, 44, OR if hot else TEAL, key, 27, '#FFFFFF', radius=22, step=k + 1, anim='pop', delay=.3)]
PL9 = [('sing', '노래방', 116, 105), ('gosi', '고시원', 85, 105), ('site', '공사장', 79, 105), ('villa', '빌라', 103, 105), ('apt', '아파트', 66, 105)]
for k, (n, lab, w, h) in enumerate(PL9):
    cx, by = 186 + k * 146, CY[0] + 170; won = n == 'villa'
    if won: els.append(S(cx - 68, CY[0] + 60, 136, 140, 'rgba(232,89,12,.30)', shape='round', radius=12, stroke=OR, sw=5, step=1, anim='pop', delay=2.3))
    els += [img('s-how-%s.webp' % n, cx - w / 2, by - h + 2, w, h, step=1, anim='pop', delay=.4 + .1 * k), T(cx - 70, by - 2, 140, 32, lab, 24, OR if won else SUB, 800, 'center', step=1, anim='fade', delay=.5 + .1 * k)]
for q, k in enumerate((0, 1, 2, 3, 4, 0, 1, 2)):      # 추첨: 테두리가 한 칸씩 돌다가 빌라에서 멈춘다
    els.append(tidy(S(118 + k * 146, CY[0] + 60, 136, 140, 'rgba(255,255,255,.10)', shape='round', radius=12, stroke='#FFFFFF', sw=4, step=1), 0, 0, 0, 0, 0, 0, .10, .08, True, delay=round(1.0 + .02 * q * q + .05 * q, 2)))
y = CY[1]
RM9 = _I.open(M9 + 'firstin-s-how-room-a.webp'); RW9 = 236 * RM9.width / RM9.height; RX9 = 848 - RW9      # 기동복 평가자(화면을 보며 무전)와 평가관실이 한 장에(2026-12-27 사용자 요청 — 방화복 지휘관 · 오려 낸 평가관실을 바꿈). 그림 = cut/r44_evalcard.py
els += [img('s-how-room-a.webp', RX9, y + 4, RW9, 236, step=2, anim='left', delay=.4), T(118, y + 124, 226, 76, '얼굴은<br>안 보인다', 28, INK, 800, lh=1.3, step=2, anim='fade', delay=.9),
        S(RX9 + RW9 * .27 - 66, y + 201, 132, 36, 'rgba(10,17,38,.92)', '평가자', 25, '#FFFFFF', radius=18, step=2, anim='pop', delay=.9), S(RX9 + RW9 * .74 - 80, y + 201, 160, 36, 'rgba(10,17,38,.92)', '평가관 3명', 25, '#FFFFFF', radius=18, step=2, anim='pop', delay=1.1)]
y = CY[2]
els += [iso('fig-cmdr-point-l.webp', 132, y + 54, 106, 109.3, step=3, anim='rise', delay=.3), T(262, y + 76, 200, 80, '절차대로<br>지휘한다', 25, SUB, 800, step=3, anim='fade', delay=.4), T(520, y + 60, 70, 90, '!', 78, OR, 800, 'center', lh=1.1, step=3, anim='pop', delay=.9),
        img('s-evcard-a.webp', 646, y + 2, 188, 161.7, step=3, anim='fade', delay=1.1)]      # 차 · 불길 · 연기를 한 장으로(cut/r41_evcard.py)
TAGS = [ftag(66, 18, '추첨된 가상 재난환경', '#3A4A63', w=310, step=1, delay=2.4), ftag(69.7, 72.5, '무전으로 말한다', w=250, step=2, delay=.3), ftag(65.2, 42, '돌발 위기 상황', OR, w=240, side='l', step=3, delay=.3)]
for t in TAGS: els += t
els.append(lband('말 없는 판단은 안 보인다<br>말과 행동으로 보여야 한다', 4, 886, h=110))
els += [img('s-radio-b.webp', 700, 877, 40, 119, step=4, anim='rise', delay=.3), img('s-wave-b.svg', 756, 896, 49, 58, step=4, anim='fade', delay=.8)]      # 세워서 살짝만 기울인 무전기(2026-12-28 사용자 요청), 핵심 띠 안에
SL.append(slide('how', els, '[시간] 3분 · 클릭 4번\n(클릭) 가상환경 5개 가운데 1개를 추첨한 뒤 시작한다 — 매뉴얼 예시는 노래방 · 고시원 · 공사장 · 빌라 · 아파트. 오늘 교안은 빌라로 진행한다. (클릭) 평가관은 VR 화면과 무전 음성으로 행동을 관찰한다. 음성 인터뷰는 서로 얼굴을 보지 않는다(상호 블라인드). (클릭) 절차대로 지휘하는 중에 위기 상황이 갑자기 주어진다(그림의 전기차 화재는 교안의 예). (클릭) 띠 · 무전기.\n[참고] 실기평가관은 3명 이상이고 운영기관 밖의 평가관이 1명 이상 들어간다(3쪽).\n"머릿속으로만 판단하면 평가관은 알 수 없습니다. 오늘 3부에서 장면마다 말해야 할 핵심 단어를 함께 보는 이유입니다."\n[출처] 현장지휘관 자격인증 운영매뉴얼(2026. 12. 30. 시행) — 제5장 인증평가 공통사항(가상재난 시뮬레이션 평가방법, 평가관 구성). 가상환경 다섯 가지는 매뉴얼의 예시다.', '3분', SEC1))

els = lhead('1부 평가 방법', '합격은 두 조건을 모두 채워야 한다', 'after', city=True)
# 임시의료소 · 구급차 — 3쪽과 같은 자리(2026-12-27 사용자 요청). 어두운 받침 아래에 두어 글 상자가 덮어도 글이 잘 읽힌다
assert 'shade-left' in els[1]['src']; _sh = dict(els[1], src='media/firstin-shade-left2.png'); els[1].update(step=3, anim='fade', dur=.6)      # 처음엔 왼쪽 아래(의료소 · 구급차)가 밝고, 글 상자가 내려오면 어두워진다
els[1:1] = [_sh, img('s-tent4-dl.png', 404, 712, 316, 316, anim='fade'), img('s-amb4-dl.png', 36, 768, 380, 257.5, anim='fade')]      # 2026-12-27 사용자 요청: 구급차 = 왼쪽 나무와 대문 사이, 의료소 = 나무와 전봇대 사이, 둘 다 인도 턱에 나란히(cut/r35_curb.py)
els[1:4] = [els[2], els[3], els[1]]
del els[4]      # 글 상자가 짧아져 의료소 · 구급차를 가리지 않으므로 끝까지 밝게 둔다
# 2026-12-27 사용자 요청 「글씨가 너무 많아 — 핵심 용어, 단어 위주로 · 밸런스」: 낱말과 숫자만 남기고 설명은 노트로
# 2026-12-27 사용자 요청 「밸런스 · 상자 및 글」: 두 조건 상자를 같은 높이 · 같은 두 줄로, 사이 16, 왼쪽 124 · 252 · 오른쪽 828 세 줄에 맞춘다
_ng = lambda e, **k: dict(e, nogrow=1, **k); _m = lambda x, cy, w, html, fs, col, al, step, **k: _ng(T(x, round(cy - fs * .65, 1), w, round(fs * 1.3), html, fs, col, 800, al, lh=1.3, step=step, **k))
GX, GW = 124, 704
for n, (y_, col_, bg_, ln_, head_, lab_) in enumerate(((212, TEAL, CARD, LINE, '<span data-count="70">70</span>점 이상', '총점'), (404, OR, ORL, OR, '최저점 없음', '주요행동지표'))):
    k_ = n + 1; els += [S(96, y_, 760, 176, bg_, shape='round', radius=16, stroke=ln_, sw=2 + n, step=k_), _ng(S(124, y_ + 34, 108, 44, col_, '조건 %d' % k_, 26, '#FFFFFF', shape='round', radius=10, step=k_)), _m(252, y_ + 56, 380, head_, 64, INK, 'left', k_, ls=-0.04), _m(600, y_ + 56, 228, lab_, 30, SUB, 'right', k_, ls=-0.03)]
GY = 212 + 108      # 70점 합격선 게이지(0~100)
els += [S(GX, GY, GW, 18, '#DCE2EA', shape='round', radius=9, step=1, anim='fade'), S(GX, GY, GW * .7, 18, '#8FA6C6', shape='round', radius=9, step=1, anim='wipe', delay=.35, dur=1.3), S(GX + GW * .7, GY, GW * .3, 18, TEAL, shape='round', radius=9, step=1, anim='wipe', delay=1.7, dur=.6),
        S(GX + GW * .7 - 3, GY - 8, 6, 34, OR, shape='rect', radius=0, step=1, anim='pop', delay=1.6), _m(GX, GY + 42, 80, '0', 25, MUTE, 'left', 1, anim='fade', delay=.3), _m(GX + GW * .7 - 60, GY + 42, 120, '70', 27, OR, 'center', 1, anim='fade', delay=1.6), _m(GX + GW - 80, GY + 42, 80, '100', 25, MUTE, 'right', 1, anim='fade', delay=.3)]
for n in range(4): d_ = round(.5 + .15 * n + (.5 if n == 3 else 0), 2); els += [S(124 + n * 58, 510, 48, 48, ('#C93A2B' if n == 3 else 'rgba(255,255,255,.16)'), shape='round', radius=10, step=2, anim='pop', delay=d_), dict(_m(114 + n * 58, 533, 68, '✕' if n == 3 else '★', 28, '#FFFFFF' if n == 3 else '#FFB98A', 'center', 2, anim='pop', delay=d_), rd=0)]      # 글자를 칸 한가운데에
els += [_m(366, 534, 332, '하나라도 과반수 최저점', 30, INK, 'center', 2, ls=-0.05, delay=1.4), _ng(S(708, 510, 120, 48, '#C93A2B', '불합격', 30, '#FFFFFF', shape='round', radius=10, step=2, anim='pop', delay=1.7))]
for n, (a_, b_) in enumerate((('10', '일 이내 결과 통보'), ('30', '일 이내 이의신청'), ('2', '회 연속 불합격 › 응시 제한'), ('2', '년마다 보수교육'))):      # 이의신청(통보일부터 30일 이내)을 더해 네 칸(2026-12-28)
    x_, y_ = 96 + n % 2 * 384, 592 + n // 2 * 66; els += [S(x_, y_, 376, 58, CARD, shape='round', radius=14, stroke=LINE, sw=2, step=3, delay=round(.12 * n, 2)), dict(_m(x_ + 4, y_ + 23, 368, '<b style="font-size:38px;color:#FFB98A">%s</b>%s' % (a_, b_), 27, INK, 'center', 3, ls=-0.05, delay=round(.1 + .12 * n, 2)), rk=700 + n * 10)]
els.append(dict(lband('70점 이상이어도<br>주요행동지표 하나로 불합격', 4, 734), rk=800))
SL.append(slide('pass', els, '[시간] 2분 · 클릭 4번\n(클릭) 조건 1 — 100점 만점에 70점 이상 득점해야 한다. 아래 게이지가 0에서 70까지 차오르고 합격선(주황)이 서며, 70~100 구간(청록)이 합격 구간이다. (클릭) 조건 2 — 주요행동지표 4개 가운데 어느 하나라도 평가관 과반수가 최저점을 주면 불합격이다(별 넷 가운데 하나가 ✕ 로 바뀌는 그림이 그 뜻이다). (클릭) 함께 알아 둘 것 셋 — 결과는 평가 기간이 끝나고 10일 이내 개별 통보, 2회 연속 불합격(미응시 포함)이면 바로 다음 회차 응시 불가(질병 등 정당한 사유 제외), 인증을 받은 다음 해부터 2년마다 보수교육. (클릭) 띠 — 총점이 70점을 넘어도 주요행동지표 하나에서 떨어질 수 있다.\n"그래서 2부에서 주요행동지표 4개가 무엇인지부터 봅니다."\n[출처] 현장지휘관 자격인증 운영매뉴얼(2026. 12. 30. 시행) — 선착대장 합격기준, 합격자 관리, 응시제한.\n[확인 필요] 매뉴얼은 "평가지표별 점수제(1~10점까지 정수로 채점)"라고 하는데, 배점이 5점 · 7점인 지표를 어떻게 환산하는지와 \'최저점\'이 몇 점을 뜻하는지는 매뉴얼에 없다 — 운영기관에 확인한 뒤 설명한다(화면에는 넣지 않았다).', '2분', SEC1))

# ── 2부 세부지표 ──
SEC2 = '2부 평가 세부지표'
N4P = [('5', '개', '평가항목', INK), ('100', '점', '만점', INK), ('13', '개', '지표', INK), ('4', '개', '★ 주요행동지표', OR)]      # 10회차: 1 · 3부 표지와 같은 모양 + 숫자 넷을 크게(제목이 「숫자 넷」인데 작은 글씨 한 줄뿐이던 것)
P2 = []
for k, (n, u, t, c) in enumerate(N4P):
    x, y, d = 96 + k % 2 * 372, 590 + k // 2 * 176, round(.5 + .35 * k, 2)
    P2 += [S(x, y, 356, 160, 'rgba(24,33,60,.92)', shape='round', radius=14, stroke=c if k == 3 else LINE, sw=2, anim='rise', delay=d), S(x, y, 8, 160, c if k == 3 else '#8FB4F0', shape='rect', radius=0, anim='rise', delay=d),
           T(x + 32, y + 12, 310, 92, '<span data-count="%s">%s</span><span style="font-size:38px">%s</span>' % (n, n, u), 80, c, 800, lh=1.15, ls=-0.03, anim='rise', delay=d, rk=600 + k * 20), T(x + 32, y + 104, 316, 44, t, 30, INK, 700, lh=1.3, anim='rise', delay=d, rk=610 + k * 20)]
SL.append(slide('p2', bleed('cmd', (56, 200, 900, 760)) + [*ptitle('2부', 250, '실기평가표,', HL('숫자 넷') + '으로 읽는다', 76), *P2],
                '[시간] 1분 · 클릭 없음\n"이제 평가표 자체를 봅니다. 숫자 네 개만 기억하면 됩니다."\n숫자 넷(5 · 100 · 13 · 4)은 저절로 차례로 나온다. 하나씩 짚으며 읽고, 다음 장에서 표로 잇는다.', '1분', SEC2, tr='zoom'))

els = head('2부 평가 세부지표', '5 · 100 · 13 · 4 — 평가표의 뼈대', '칸이 밝을수록 배점이 크다')
N4 = [('5', '개', '평가항목', INK), ('100', '점', '만점 · 합격선 70점', INK), ('13', '개', '행동지표', INK), ('4', '개', '★ 주요행동지표', OR)]
for k, (n, u, a, col) in enumerate(N4):
    x = 96 + k * 438
    star = k == 3
    els.append(S(x, 236, 414, 150, ORL if star else CARD, shape='round', radius=14, stroke=OR if star else LINE, sw=3 if star else 2, step=k + 1, anim='rise'))
    els.append(T(x + 24, 246, 300, 130, '<span data-count="%s">%s</span><span style="font-size:34px">%s</span>' % (n, n, u), 92, col, 800, lh=1.3, step=k + 1, anim='rise'))
    els.append(T(x + 196, 282, 204, 70, a.replace(' · ', '<br>'), 26, col if star else SUB, 800, 'right', lh=1.3, ls=-0.03, step=k + 1, anim='rise'))
# 배점 색 격자(히트맵): 줄 = 평가항목 5개, 칸 = 지표 13개, 색 = 배점(5 · 7 · 10), 주황 테두리 = 주요행동지표
HEAT = {5: ('#34486E', '#FFFFFF'), 7: ('#6F97D8', '#0B1121'), 10: ('#D5E4FF', '#0B1121')}
GY, RH, CW = 420, 86, 180
# 2026-12-27 사용자 요청 「정리 안 된 머릿속이 정리되는 느낌」: 들어오면 13칸이 지휘관 머리 둘레에 흩어져 떠다니다가(약 2초) 하나씩 제자리로 맞춰지고, 다 맞는 순간 색이 켜진다
els.append(tidy(iso('fig-cmdr-b.png', 868, 470, 184, 420), 0, 0, 0, 0, 0, 0, 2.0, .7, True))
for q, (qx, qy, qa) in enumerate(((800, 400, -14), (1060, 380, 12), (930, 330, 4))): els.append(tidy(T(qx, qy, 80, 110, '?', 84, OR, 800, 'center', lh=1.2), 0, 10, qa, 0, -14, -qa, 1.7 + .1 * q, .5, True, delay=.15 * q))
for gi, (g, gname, gpt) in enumerate(GROUPS):
    y = GY + gi * RH
    els.append(T(96, y + 16, 330, 44, '%s %s' % (CIRC[gi], gname), 26, INK, 800, ls=-0.03, step=1, anim='fade', delay=.1 * gi))
    row = [i for i in IND if i['g'] == g]
    for n, i in enumerate(row):
        x = 440 + n * (CW + 8)
        q = IND.index(i); ang = q * 2.39996; rr_ = 250 + 34 * (q % 5); tx, ty = 960 + 2.5 * rr_ * math.cos(ang) * (.62 + .38 * (q % 3) / 2), 585 + rr_ * math.sin(ang) * .92; hx, hy = x + CW / 2, y + (RH - 12) / 2      # 흩어진 자리(머리 둘레)
        els.append(tidy(S(x, y, CW, RH - 12, '#3A4A63', '%d' % i['pt'], 32, '#AEBBD0', shape='round', radius=10, stroke='#5B6C88', sw=2), tx - hx + 46 * math.cos(q), ty - hy + 40, (-1) ** q * (24 + 7 * (q % 4)), tx - hx, ty - hy, (-1) ** (q + 1) * (12 + 5 * (q % 5)), round(1.9 + .07 * q, 2), .75))
        els.append(S(x, y, CW, RH - 12, HEAT[i['pt']][0], '%d' % i['pt'], 32, HEAT[i['pt']][1], shape='round', radius=10, anim='pop', delay=round(3.75 + .03 * q, 2), dur=.4))
        if i['star']:
            els.append(S(x - 4, y - 4, CW + 8, RH - 4, 'rgba(0,0,0,0)', shape='round', radius=13, stroke=OR, sw=6, step=4, anim='pop', delay=.12 * n))
            els.append(T(x + 10, y + 6, 40, 36, '★', 26, '#C2410C', 800, step=4, anim='pop', delay=.12 * n))
    els.append(T(1576, y + 14, 120, 48, '<span data-count="%d">%d</span>점' % (gpt, gpt), 30, INK, 800, 'right', step=2, anim='fade', delay=.1 * gi + .3))
    els.append(T(1700, y + 18, 124, 44, '지표 %d개' % len(row), 25, SUB, 700, 'right', step=3, anim='rise', delay=.1 * gi))
for k, (pt, lab) in enumerate(((5, '5점'), (7, '7점'), (10, '10점'))):
    els.append(S(440 + k * 150, 856, 36, 36, HEAT[pt][0], shape='round', radius=8, step=2, anim='fade', delay=.6))
    els.append(T(484 + k * 150, 856, 100, 36, lab, 24, SUB, 700, step=2, anim='fade', delay=.6))
els.append(S(896, 858, 36, 32, 'rgba(0,0,0,0)', shape='round', radius=8, stroke=OR, sw=5, step=4, anim='fade'))
els.append(T(944, 856, 400, 36, '주황 테두리 ★ = 주요행동지표', 24, OR, 800, step=4, anim='fade'))
els.append(band('5개 항목 안에 13개 지표, 그 가운데 4개는 합격 조건이다', 5))
# 2027-01-02 사용자 요청: 행동지표가 나온 뒤(클릭 3) 칸을 누르면 그 지표의 이름 · 배점 · 세부지표(표준해설서 문구 그대로)가 펼쳐진다. 위 세 줄 = 칸 아래에, 아래 두 줄 = 칸 위에
PK = []
for gi, (g, gname, gpt) in enumerate(GROUPS):
    y = GY + gi * RH
    for n, i in enumerate([i for i in IND if i['g'] == g]):
        PK.append(dict(b=[440 + n * (CW + 8), y, CW, RH - 12], no='%s-%d' % (CIRC[gi], n + 1), t=i['name'], tag='%d점' % i['pt'], L=[v.replace('<br>', ' ') for v in i['sub']], p=[440, y + RH if gi < 3 else y - 12, 1384], **({'hot': 1} if i['star'] else {}), **({'up': 1} if gi > 2 else {})))
assert len(PK) == 13 and all(k['L'] for k in PK)
els.append(dict(T(644, GY + 12, 700, 50, '칸을 누르면 <b style="color:%s">세부지표</b>가 나온다' % OR, 28, SUB, 700, step=3, anim='fade', delay=.5), exit=4, rd=0))
els.append(dict(id='pk14', type='widget', kind='pickcard', x=0, y=0, w=1920, h=1080, step=3, anim='none', alt='행동지표 13개. 누르면 세부지표가 펼쳐진다', head='평가표 세부지표', cells=PK))
SL.append(slide('four', els, '[시간] 2분 · 클릭 5번\n아래 색 격자: 줄 = 평가항목, 칸 = 지표, 칸의 색 = 배점(5 · 7 · 10점, 밝을수록 큼).\n장에 들어오면 저절로 시작한다(약 4초): 지휘관 머리 둘레에 흩어져 떠다니던 13칸이 하나씩 제자리를 찾고, 다 맞는 순간 색이 켜진다 — "어지럽던 머릿속이 이렇게 정리됩니다." 멈출 때까지 보게 둔다.\n(클릭) 평가항목 5개 — 다섯 줄의 이름. (클릭) 100점 만점 — 줄 끝에 항목 점수(7 · 20 · 49 · 14 · 10). (클릭) 행동지표 13개 — 줄마다 지표 수(1 · 3 · 6 · 2 · 1). (클릭) 주요행동지표 4개 — 주황 테두리. (클릭) 띠.\n[출처] 현장지휘관 자격인증 운영매뉴얼(2026. 12. 30. 시행) — 선착대장 자격인증 평가세부지표(5개 평가항목 13개 행동지표, 주요행동지표 4개).', '2분', SEC2))

els = head('2부 평가 세부지표', '100점 가운데 49점이 대응활동이다')
U, BD, BASE = 10, 22, 872; INK_D = '#14233F'
GS = ['출동중', '지휘권', '대응활동', '소통 · 이양', '질의응답']
GL = ['#8FA6C6', '#7CC3C9', '#F2C7A2', '#B9A8DC', '#9AA3B5']
GSTEP = [2, 2, 3, 4, 4]   # 탑이 쌓이는 클릭 = 오른쪽 카드와 같은 클릭
els.append(T(96, 222, 1000, 40, '탑 하나 = 평가항목, 한 층 = 지표 하나(높이 = 배점) · <b style="color:%s">주황 ★ = 주요행동지표</b>' % OR, 25, SUB, 600, step=1, anim='fade'))
for gi, (g, gname, gpt) in enumerate(GROUPS):
    x, cum, st = 110 + gi * 204, 0, GSTEP[gi]
    d0 = .35 if gi in (1, 4) else 0
    els.append(S(x, BASE, 172, 4, '#B9C2D0', shape='rect', radius=0, step=1, anim='wipe', delay=.08 * gi))
    for n, i in enumerate([i for i in IND if i['g'] == g]):
        h = i['pt'] * U
        kw = dict(step=st, anim='drop', delay=round(d0 + .16 * n, 2), dur=.55)
        els.append(S(x, BASE - cum - h - BD, 172 + BD, h + BD, OR if i['star'] else GL[gi], '', 28, shape='block', depth=BD, **kw))
        els.append(T(x, BASE - cum - h, 172, h, ('★ ' if i['star'] else '') + '%d' % i['pt'], 28, '#FFFFFF' if i['star'] else INK_D, 800, 'center', lh=1.2, valign='middle', **kw))      # 숫자는 앞면 한가운데
        if n: els.append(S(x, BASE - cum - 1, 172, 3, 'rgba(20,35,63,.45)', shape='rect', radius=0, **dict(kw, anim='fade')))      # 층 사이 금(같은 색 층도 나뉘어 보이게)
        cum += h
    nl = len([i for i in IND if i['g'] == g])
    els.append(T(x + 16, BASE - cum - BD - 62, 140, 48, '<span data-count="%d">%d</span>점' % (gpt, gpt), 28, '#FFFFFF', 800, 'center', lh=1.7, step=st, anim='pop', delay=round(d0 + .16 * nl + .1, 2)))
    els.insert(len(els) - 1, S(x + 16, BASE - cum - BD - 62, 140, 48, INK, shape='round', radius=24, step=st, anim='pop', delay=round(d0 + .16 * nl + .1, 2)))
    els.append(T(x - 14, BASE + 6, 200, 36, '%s %s' % (CIRC[gi], GS[gi]), 24, INK, 800, 'center', step=1, anim='fade', delay=.08 * gi))
for st, tot, ex in ((2, 27, 3), (3, 76, 4), (4, 100, None)):   # 누적 점수(오른쪽 카드와 같은 클릭)
    kw = dict(step=st, anim='fade'); 
    if ex: kw['exit'] = ex
    els.append(T(700, 268, 420, 60, '누적 <b style="color:%s;font-size:52px"><span data-count="%d">%d</span></b>점' % (OR, tot, tot), 30, INK, 800, 'right', lh=1.1, **kw))
B3 = [('도착 전 · 도착 직후', '27', '① 출동중 상황관리 7<br>② 지휘권 확립 20', False), ('현장 대응', '49', '③ 대응활동 — 지표 6개<br>주요행동지표 3개가 여기에', True), ('소통 · 마무리', '24', '④ 의사소통, 지휘권 이양 14<br>⑤ 질의응답 10', False)]
for k, (a, n, b, hot) in enumerate(B3):
    y = 250 + k * 212
    els += [S(1180, y, 644, 196, ORL if hot else CARD, shape='round', radius=16, stroke=OR if hot else LINE, sw=3 if hot else 2, step=k + 2),
            T(1212, y + 20, 380, 40, a, 27, OR if hot else TEAL, 800, step=k + 2),
            T(1560, y + 14, 234, 90, '<span data-count="%s">%s</span><span style="font-size:32px">점</span>' % (n, n), 72, OR if hot else INK, 800, 'right', lh=1.1, step=k + 2),
            T(1212, y + 104, 590, 80, b, 26, SUB, 600, lh=1.35, ls=-0.02, step=k + 2)]
els += [
        band('도착해서 선언하고 보고한 뒤' + ARW + '대응활동 49점이 가장 크다', 5)]
for e in els:      # 자리와 이름은 처음부터 보인다 — 첫 화면이 비지 않고, 첫 클릭에 바로 탑이 쌓인다
    for k in ('step', 'exit'):
        if e.get(k): e[k] -= 1
        if e.get(k) == 0: del e[k]
SL.append(slide('bar100', els, '[시간] 2분 · 클릭 4번\n왼쪽 입체 탑: 평가항목 5개가 탑, 지표 13개가 층이다. 층의 높이가 배점이고 주황 ★ 층이 주요행동지표 4개다(층 안 숫자 = 배점). 탑은 오른쪽 카드와 같은 클릭에 아래 층부터 쌓이고, 위쪽 「누적」 숫자가 27 → 76 → 100 으로 올라간다.\n장에 들어오면 탑 다섯 자리와 이름이 먼저 보인다. (클릭) 도착 전후 27점. (클릭) 대응활동 49점 — 지표 6개, 주요행동지표 4개 중 3개. (클릭) 소통 · 마무리 24점. (클릭) 띠.\n계산: 7+20=27, 14+10=24, 27+49+24=100.\n[출처] 현장지휘관 자격인증 운영매뉴얼(2026. 12. 30. 시행) — 선착대장 자격인증 평가세부지표.', '2분', SEC2))

els = head('2부 평가 세부지표', '13개 지표를 한 장으로 본다', '왼쪽에서 오른쪽 = 현장 순서')
WHEN = ['출동', '도착', '대응', '소통 · 이양', '평가 뒤']
CWD = 336
els.append(S(96, 262, 1728, 6, '#C5CDD9', shape='rect', radius=0, anim='wipe', dur=1.6))
# 2026-12-27 사용자 요청: 두 줄이어도 정리돼 보이게 = 핵심어 한 줄(굵게) + 받침 한 줄(옅게). 움직임 = 펌프차가 현장 순서 줄을 달리고, 지나간 자리마다 기둥이 펼쳐진다(레퍼런스의 경로 이동 A · 차례로 펼치기)
TWO = {'출동중 정보수집 및 전파': ('정보수집 · 전파', '출동하는 동안'), '지휘권 선언': ('지휘권 선언', '도착 즉시'), '최초 상황평가 및 보고': ('최초 상황평가', '그리고 보고'), '상황평가에 따른 전략 결정': ('전략 결정', '상황평가에 따라'),
       '전술 우선순위 관리 및 대응': ('전술 우선순위', '관리 및 대응'), '소방력 배치 및 급수체계 운영': ('소방력 배치', '급수체계 운영'), '출동대 임무 지시 및 진행상황 관리': ('출동대 임무 지시', '진행상황 관리'), '추가 자원(소방력 · 유관기관) 요청': ('추가 자원 요청', '소방력 · 유관기관'),
       '위험성 평가 및 조치': ('위험성 평가', '그리고 조치'), '인명구조 적절성 및 대원 안전관리': ('인명구조 적절성', '대원 안전관리'), '효율적 의사 소통 및 무전통제': ('효율적 의사소통', '무전통제'), '지휘권 이양': ('지휘권 이양', '절차에 맞게'), '평가 전반에 관한 사항': ('평가 전반', '질의에 답한다')}
for gi, (g, gname, gpt) in enumerate(GROUPS):
    x = 96 + gi * (CWD + 12)
    d0 = round(.35 + .6 * gi, 2)
    els.append(S(x + CWD / 2 - 13, 252, 26, 26, GCOL[gi], shape='ellipse', radius=13, anim='pop', delay=d0))
    els.append(T(x, 208, CWD, 34, WHEN[gi], 24, SUB, 800, 'center', anim='fade', delay=d0 + .3))
    els.append(S(x, 292, CWD, 84, GCOL[gi], shape='round', radius=12, anim='fold', delay=d0))
    els.append(T(x + 16, 300, CWD - 110, 68, '%s %s' % (CIRC[gi], gname.replace(', ', ',<br>')), 26 if len(gname) > 8 else 28, '#FFFFFF', 800, lh=1.25 if len(gname) > 8 else 2.3, ls=-0.03, anim='fade', delay=d0 + .15))
    els.append(T(x + CWD - 106, 308, 92, 52, '%d점' % gpt, 30, '#FFFFFF', 800, 'right', lh=1.6, anim='fade', delay=d0 + .15))
    for n, i in enumerate([i for i in IND if i['g'] == g]):
        y = 388 + n * 88
        dd = round(d0 + .18 + .09 * n, 2); k1, k2 = TWO[i['name']]
        els.append(S(x, y, CWD, 78, CARD, shape='round', radius=10, stroke=LINE, sw=2, anim='fold', delay=dd))
        els.append(S(x, y, 8, 78, GCOL[gi], shape='rect', radius=0, anim='fade', delay=dd + .1))
        if i['star']:
            els.append(S(x, y, CWD, 78, ORL, shape='round', radius=10, stroke=OR, sw=4, step=1, anim='pop', delay=.25 * ([j for j in IND if j['star']].index(i))))
        els.append(T(x + 24, y + 5, CWD - 108, 38, k1 + (' <span style="color:%s">★</span>' % OR if i['star'] else ''), 27, INK, 800, lh=1.35, ls=-0.03, anim='fade', delay=dd + .1))
        els.append(T(x + 24, y + 41, CWD - 108, 32, k2, 24, SUB, 600, lh=1.3, ls=-0.03, anim='fade', delay=dd + .16))
        els.append(S(x + CWD - 76, y + 17, 64, 44, OR if i['star'] else '#E3E8EF', shape='round', radius=22, anim='pop', delay=dd + .1))
        els.append(T(x + CWD - 86, y + 21, 84, 36, '%d' % i['pt'], 26, '#FFFFFF' if i['star'] else INK, 800, 'center', lh=1.4, anim='fade', delay=dd + .12))
els.append(dict(img('s-side-pump-a.webp', 1708, 205, 114, 59, anim='path', delay=.1), path='M -80 234.5 L 1765 234.5', dur=3.4, ease='inout'))      # 옆모습 차가 길을 따라 달려와 선다(2026-12-28 사용자 요청 「진짜 운행하듯이」)
# 짧은 기둥 아래 빈자리: 17쪽과 같은 아이콘 칸(아이콘 50종)을 바닥선에 맞춰 세운다(2026-12-28)
for gi, nm in ((0, 'info'), (1, 'assess'), (3, 'radio'), (4, 'ask')): els.append(img('s-ind-%s-%s.webp' % (nm, IVER.get(nm, 'c')), 96 + gi * (CWD + 12), 902 - 121, CWD, 120, fit='contain', anim='rise', delay=round(1.5 + .6 * gi * .8, 2), rd=0))
els.append(band('별표 넷: 최초 상황평가 및 보고 · 전술 우선순위 · 임무 지시와 진행 관리 · 인명구조와 대원 안전', 2))
SL.append(slide('table13', els, '[시간] 3분 · 클릭 2번\n평가표 전체를 현장 순서로 펼친 그림이다. 왼쪽에서 오른쪽으로 ① 출동 → ② 도착 → ③ 대응(지표 6개) → ④ 소통 · 이양 → ⑤ 질의응답, 칸 오른쪽 동그라미 = 배점. 위 줄의 낱말(출동 · 도착 · 대응 · 소통 · 이양 · 평가 뒤)은 순서를 읽기 쉽게 붙인 말이다. (클릭) 주요행동지표 4개가 주황으로 바뀐다. (클릭) 띠.\n"3부에서는 이 순서 그대로 내려갑니다."\n[출처] 현장지휘관 자격인증 운영매뉴얼(2026. 12. 30. 시행) — 선착대장 자격인증 평가세부지표 · 선착대장 실기평가표 해설집.', '3분', SEC2))

els = lhead('2부 평가 세부지표', '주요행동지표 4개는 합격 조건이다', 'cmd', city=True)
ST4 = [i for i in IND if i['star']]
# 2026-12-27 사용자 요청 「왼쪽 설명이 그림 어디인지 한눈에」: 짝마다 같은 색 · 같은 번호, 그 색 글에서 그림 속 자리로 선이 이어진다. 띠가 나온 뒤 네 짝을 차례로 한 번 더 짚는다
WHY = ['본 것을 틀에 맞춰 말하는가', '무엇을 먼저 할지 아는가', '지시하고, 되는지 확인하는가', '사람을 구하고, 대원을 지키는가']
C15 = ['#5CC8E6', '#FF9A4D', '#B79CF2', '#6FD69A']; P15 = [(1338, 783), (1252, 454), (1680, 734), (1267, 292)]
TG4 = [ftag(69.7, 72.5, '1  본 것을 말한다', C15[0], w=270, step=1, delay=.9), ftag(65.2, 42, '2  무엇을 먼저', C15[1], w=240, side='l', step=2, delay=.9),
       ftag(87.5, 68, '3  지시하고 확인', C15[2], w=260, step=3, delay=.9), ftag(66, 27, '4  구하고 지킨다', C15[3], w=260, side='l', step=4, delay=.9)]
LN15 = lambda k, **q: img('s-link15-%d%s.svg' % (k + 1, 'b' if k == 2 else ''), 0, 0, 1920, 1080, **q)
for k, i in enumerate(ST4):
    y = 262 + k * 156; c = C15[k]
    els.append(S(96, y, 760, 146, CARD, shape='round', radius=14, stroke=LINE, sw=2, step=k + 1, anim='rise'))
    els.append(S(96, y, 10, 146, c, shape='rect', radius=0, step=k + 1, anim='rise'))
    els.append(T(130, y + 12, 560, 40, '<span style="color:%s">★</span> %s %s' % (OR, CIRC[i['g'] - 1], GROUPS[i['g'] - 1][1]), 25, SUB, 700, step=k + 1, anim='rise'))
    els.append(T(686, y + 6, 150, 50, '<span data-count="10">10</span><span style="font-size:26px">점</span>', 40, OR, 800, 'right', step=k + 1, anim='rise'))
    els.append(T(130, y + 50, 706, 48, i['name'], 33, INK, 800, lh=1.25, ls=-0.03, step=k + 1, anim='rise'))
    els.append(S(130, y + 100, 40, 40, c, shape='ellipse', radius=20, step=k + 1, anim='pop', delay=.5)); els.append(T(120, y + 100, 60, 40, '%d' % (k + 1), 26, '#0B1121', 800, 'center', lh=1.54, step=k + 1, anim='fade', delay=.6, rd=0))
    els.append(T(180, y + 100, 656, 40, WHY[k], 26, c, 800, step=k + 1, anim='rise', delay=.1))
    els.append(LN15(k, step=k + 1, exit=k + 2, anim='wipe', delay=.7))
    els += TG4[k]
for k in range(4):      # 마지막: 네 짝을 차례로 짚는다
    d = round(.9 + 1.7 * k, 2); y = 262 + k * 156; px, py = P15[k]
    els += [tidy(LN15(k, step=5), 0, 0, 0, 0, 0, 0, 1.3, .3, True, delay=d), tidy(S(96, y, 760, 146, 'rgba(0,0,0,0)', shape='round', radius=14, stroke=C15[k], sw=5, step=5), 0, 0, 0, 0, 0, 0, 1.3, .3, True, delay=d), tidy(S(px - 34, py - 34, 68, 68, 'rgba(0,0,0,0)', shape='ellipse', radius=34, stroke=C15[k], sw=6, step=5), 0, 0, 0, 0, 0, 0, 1.3, .3, True, delay=d)]
els.append(lband('4개 × 10점 = 40점<br>' + '하나라도 과반수 최저점이면 불합격', 5, 890))
_ln = [e for e in els if 'link15' in str(e.get('src'))]; els = [e for e in els if e not in _ln]; _q = next(k for k, e in enumerate(els) if e['type'] != 'image'); els[_q:_q] = _ln
SL.append(slide('star4', els, '[시간] 3분 · 클릭 5번\n(클릭) ② 최초 상황평가 및 보고. (클릭) ③ 전술 우선순위 관리 및 대응. (클릭) ③ 출동대 임무 지시 및 진행상황 관리. (클릭) ③ 인명구조 적절성 및 대원 안전관리. (클릭) 띠.\n왼쪽 글과 그림이 같은 번호 · 같은 색으로 짝을 이룬다(1 하늘 = 지휘관, 2 주황 = 불, 3 보라 = 대원 · 차량, 4 초록 = 구조대상자). 띠가 나온 뒤 네 짝이 차례로 한 번씩 다시 켜진다(약 8초) — 그동안 하나씩 짚는다.\n카드 아래 색 글 한 줄은 지표의 뜻을 강사가 풀어 쓴 말이다(문서의 표현이 아님).\n[출처] 현장지휘관 자격인증 운영매뉴얼(2026. 12. 30. 시행) — 선착대장 자격인증 평가세부지표(주요행동지표 4개) · 합격기준.', '3분', SEC2))

def tierlines(lst):
    """지표 이름이 중간에서 끊기거나 가운뎃점이 줄 끝에 홀로 남지 않게 줄을 나눈다"""
    nm = [('<span style="color:%s">★</span>' % OR if i['star'] else '') + i['name'] for i in lst]
    cut = {5: (2, 4) if lst[0]['pt'] == 10 else (3,), 3: ()}[len(nm)]
    rows, a = [], 0
    for b in cut + (len(nm),): rows.append('　·　'.join(nm[a:b])); a = b
    return '<br>'.join(rows)


# 2026-12-27 사용자 요청 「계속 반복되는 느낌 — 더 효율적으로 · 시인성 좋게」: 표 세 줄 → 100점짜리 막대 하나. 칸 너비 = 점수, 합격선 70점이 어디쯤인지 한눈에
els = head('2부 평가 세부지표', '10점 지표 다섯 개가 점수의 절반이다')
X0, W0 = 96, 1728; TIER = [(10, OR, 0, 50), (7, TEAL, 50, 35), (5, '#5C7CA8', 85, 15)]
els += [S(X0, 284, W0, 92, '#E6EAF1', shape='round', radius=14, anim='none'), T(X0, 296, W0, 68, '실기평가 100점', 42, '#33415C', 800, 'center', lh=1.6, exit=1)]
IND7 = dict(zip([i['name'] for i in IND if i['pt'] == 7], ('info', 'water', 'risk', 'radio', 'hand'))); IND10 = dict(zip([i['name'] for i in IND if i['pt'] == 10], ('assess', 'tactic', 'order', 'rescue', 'ask'))); IND5 = dict(zip([i['name'] for i in IND if i['pt'] == 5], ('claim', 'plan', 'more')))      # 지표 열세 개를 한 기준의 칸으로, 그림은 아이콘 50종만(2026-12-28 사용자 결정) = cut/r69_tiles.py
for k, (pt, col, a0, n_) in enumerate(TIER):
    lst = [i for i in IND if i['pt'] == pt]; x = X0 + W0 * a0 / 100; w = W0 * n_ / 100 - (0 if k == 2 else 6); st = k + 1; rows = len(lst); h = (490 - 10 * (rows - 1)) / rows
    els.append(S(x, 284, w, 92, col, shape='round', radius=14, step=st, anim='wipe', dur=.9))
    if k == 1: els += [T(x + 10, 296, X0 + W0 * .7 - x - 20, 68, '7점 × 5개 =', 40, '#FFFFFF', 800, 'center', lh=1.7, ls=-0.02, step=st, anim='fade', delay=.4), T(X0 + W0 * .7 + 10, 296, x + w - X0 - W0 * .7 - 20, 68, '35점', 42, '#FFFFFF', 800, 'center', lh=1.6, step=st, anim='fade', delay=.4)]
    else: els.append(T(x + (20 if k < 2 else 8), 296, w - (40 if k < 2 else 16), 68, '%s<b>%d</b>점' % ('%d점 × %d개 = ' % (pt, rows) if k < 2 else '%d × %d = ' % (pt, rows), n_), 42 if k < 2 else 34, '#FFFFFF', 800, 'center', lh=1.6 if k < 2 else 1.86, ls=-0.02, step=st, anim='fade', delay=.4))
    for q, i in enumerate(lst):
        y = 400 + q * (h + 10); d = round(.55 + .12 * q, 2)
        els.append(S(x, y, w, h, CARD, shape='round', radius=12, stroke=LINE, sw=2, step=st, anim='fold', delay=d)); els.append(S(x, y, 8, h, col, shape='rect', radius=0, step=st, anim='fade', delay=d + .1))
        if k < 2: els.append(T(x + 28, y, w - (270 if k == 0 else 44), h, i['name'] + (' <span style="color:%s">★</span>' % OR if i['star'] else ''), 33 if k == 0 else 29, INK, 800, lh=h / (33 if k == 0 else 29), ls=-0.03, step=st, anim='fade', delay=d + .12))
        else: els.append(T(x + 22, y + 9, w - 26, 68, '<br>'.join(TWO[i['name']]), 27, INK, 800, nogrow=1, lh=1.22, ls=-0.03, step=st, anim='fade', delay=d + .12))
        els.append(img('s-ind-%s-%s.webp' % ((lambda z: (z, IVER.get(z, 'c')))((IND10, IND7, IND5)[k][i['name']])), *((x + w - 236, y + 4, 230, 82) if k < 2 else (x + 18, y + h - 76, 231, 70)), fit='contain', step=st, anim='pop', delay=round(d + .25, 2)))
xp = X0 + W0 * .7
els += [S(xp - 3, 262, 6, 126, RED_, shape='rect', radius=0, step=2, anim='drop', delay=1.3), S(xp - 100, 212, 200, 50, RED_, '합격선 70점', 28, '#FFFFFF', radius=25, step=2, anim='pop', delay=1.5)]
els.append(band('10점 다섯 개를 모두 받아도 50점' + ARW + '7점 지표까지 챙겨야 70점이 된다', 4))
SL.append(slide('tier', els, '[시간] 2분 · 클릭 4번\n긴 막대 하나가 100점이다. 칸의 너비가 곧 점수다.\n(클릭) 10점 지표 5개 = 50점(별표 = 주요행동지표 4개 + 질의응답). (클릭) 7점 지표 5개 = 35점, 막대 위에 합격선 70점이 선다. (클릭) 5점 지표 3개 = 15점. (클릭) 띠.\n계산: 50+35+15=100, 10점 지표를 모두 받아도 50점이라 합격선까지 20점이 더 필요하다.\n\"배점이 큰 것부터 확실히 하고, 7점 지표를 놓치지 마십시오.\"\n[출처] 현장지휘관 자격인증 운영매뉴얼(2026. 12. 30. 시행) — 선착대장 자격인증 평가세부지표(배점은 평가표 그대로, 묶음은 교안에서 정리한 것) · 합격기준 70점.', '2분', SEC2))

# ── 3부 ──
SEC3 = '3부 표준 해설'
SL.append(slide('p3', bleed('entry', (56, 266, 900, 500)) + [*ptitle('3부', 300, '실기평가표 표준 해설', '한 현장을 ' + HL('끝까지'), 76),
                       T(96, 630, 860, 160, '화면 왼쪽은 가상 화재 현장, 오른쪽은 실기평가표.<br>지표마다 멈추고 → 핵심 단어 → 해설 순서로 갑니다.', 32, SUB, 600, lh=1.5, delay=0.3)],
                '[시간] 1분 · 클릭 없음\n"이제 본론입니다. 한 현장을 출동부터 지휘권 이양까지 따라갑니다."', '1분', SEC3, tr='zoom'))

# 오늘의 현장
# 지휘관 표시(2026-12-28): 물탱크차 앞머리를 가리지 않게 글 판을 위로 올린다. 자리 = cut/r60_front.py 로 옮긴 지휘관 헬멧
CMDTAG = tagat(954, 662, '현장지휘관(나)', TEAL)
for _i, _e in enumerate(CMDTAG):
    if _i: _e['y'] -= 84
    if _i == 1: _e['h'] += 84
els = [splate('arrive'), ambul(519, 835)] + tagat(388, 694, '구급차', OR) + ptag(59, 70, '펌프차', OR) + ptag(86, 57, '물탱크차', OR) + CMDTAG + ptag(64.8, 38, '3층 발화', '#C8452C', side='l') + ptag(64.8, 25, '4층 구조대상자', INK) + [
       S(40, 32, 900, 74, NAVY, shape='round', radius=8, anim='wipe'), S(40, 32, 10, 74, OR, shape='rect', radius=0, anim='fade'),
       T(72, 42, 860, 56, '오늘의 현장 — 4층 빌라, 3층에서 불이 났다', 38, '#FFFFFF', 800, ls=-0.03, anim='mask', delay=.3),
       S(PXL, 24, PWD, 1032, NAVY, shape='round', radius=14, stroke='rgba(255,255,255,.16)', sw=2, anim='none'),
       T(PXL + 28, 46, 380, 44, '가상 시나리오', 30, '#7ADCE6', 800, anim='none')]
SCN = [('건물', '빌라(다세대주택) 4층<br>3층에서 발화'), ('구조대상자', '4층 창가 1명<br>옥상 1명(드론으로 발견)'), ('선착대', '펌프차 1 · 물탱크차 1 · 구급차 1'), ('뒤이어 도착', '지휘권 선언 직후 구조대(드론)<br>그다음 펌프 · 탱크 · 지휘팀'), ('나', '선착대장 = 현장지휘관<br>가장 먼저 도착한 출동대의 장')]
y = 112
for k, (a, b) in enumerate(SCN):
    els.append(T(PXL + 28, y, 380, 36, a, 24, '#FF9A4D', 800, anim='fade', delay=round(.4 + 0.2 * k, 2)))
    els.append(T(PXL + 28, y + 38, 396, 84, b, 33 if '구급차 1' in b or '출동대의 장' in b else 28, '#FFFFFF', 700, lh=1.36, ls=-0.03, **({'nogrow': 1} if '구급차 1' in b or '출동대의 장' in b else {}), anim='mask', delay=round(.4 + 0.2 * k, 2)))
    y += 138 if '<br>' in b else 98
els.append(T(PXL + 28, 762, 400, 34, '긴급구조대응활동 규칙 제2 · 9조', 24, '#B8C4DA', 600, ls=-0.03, nogrow=1, anim='fade', delay=1.4))
els.append(S(PXL + 16, 808, PWD - 32, 236, 'rgba(232,89,12,.26)', shape='round', radius=10, anim='fade'))
els.append(T(PXL + 36, 822, PWD - 64, 210, '<b style="color:#FFB98A">보는 법</b><br>파란 헬멧 = 현장지휘관(나)<br>도로 쪽 정면 = A방면<br>차량 편성은 설명을 위한<br><b>가상 예시</b>입니다', 26, '#FFFFFF', 600, lh=1.5, ls=-0.03, anim='fade'))
SL.append(slide('scenario', els, '[시간] 2분 · 클릭 없음\n"오늘 따라갈 현장입니다. 운영매뉴얼의 가상환경 예시 다섯 가지 가운데 빌라를 골랐습니다."\n4층 빌라의 3층에서 불이 났고 구조대상자는 2명이다 — 4층 창가 1명(도착 때 보임), 옥상 1명(도착 때는 안 보이고 위험성 평가 장면에서 드론으로 찾는다 — 2026-12-25 사용자 결정으로 시나리오에 넣음). 선착대는 펌프차 · 물탱크차 · 구급차(2026-12-27 사용자 결정 — 구급차를 후착대에서 선착대로 옮김). 임시의료소는 아직 없다(도착 뒤 장면부터 나온다).\n선착대장 = 규칙 원문: 「긴급구조대응활동 및 현장지휘에 관한 규칙」 제2조제4호다목은 "통제단장의 사전명령에 따라 현장지휘를 하는 소방관서 선착대의 장"을 현장지휘관의 하나로 정하고, 제9조제4항제5호는 선착대를 "재난현장에 가장 먼저 도착한 긴급구조관련기관의 출동대"로 정한다(2026. 7. 1. 시행본, 국가법령정보센터 2026-12-28 확인). 소방청훈령 「현장지휘관 자격인증제 운영규정」 제2조제1호도 이 정의를 따른다. 오늘 시나리오에서 나는 가장 먼저 도착한 펌프차에 탄 장이다.\n[주의] 차량 · 인원 편성은 모두 설명을 위한 가상 예시다. 실제 평가의 가상환경은 추첨으로 정해지며 이 장면과 다르다. 장면은 축척이 아니다.\n[출처] 가상환경 예시(빌라) — 현장지휘관 자격인증 운영매뉴얼(2026. 12. 30. 시행). 차량 색 · 대원 복장 — 「소방 그림 — 차량 · 복장 · 헬멧 네 방향 도감」 교안.', '2분', SEC3, bg={'fill': '#D0D0E2', 'off': True}))

DOOR = lambda n: 'v-door%d-%s' % (12 if n in ('l3', 'c4', 'l4') else 13, n)      # 문 개방 영상의 판: 13판 = 처음 거실 불까지 계산한 불(cut/r92_door11.py)


def whatif():
    """28쪽 클릭 2 ~ 4(2026-12-29 사용자 요청, 클릭 4 RIT 구조는 2026-12-30 사용자 지적 「RIT 진입해서 구조하는 파트는 빠져있네」): 공격전략과 방어전략 사이의 「만약」 — 올바른 진입(약 11초) → 백드래프트(약 9초). 영상은 부록 2와 같은 것(cut/r88_door7.py — 2026-12-30 사용자가 준 구도로 새로 만듦)"""
    e = [S(0, 0, 1920, 1080, '#3A3753', shape='rect', radius=0, anim='fade', dur=.5, step=2, exit=5)]
    for k, n, long in ((2, 2, 10.8), (3, 3, 8.6), (4, 4, 9.2)):
        for a, x in (('c', dict(loop=False, dur=.6)), ('l', dict(dur=.35, delay=long))): e.append(img(DOOR('%s%d' % (a, n)) + '.webp', 0, 0, 1456, 1080, vsrc='media/firstin-%s.mp4' % DOOR('%s%d' % (a, n)), anim='fade', step=k, exit=k + 1, **x))
    for k, c, t, L in ((2, TEAL, '만약 — 닫힌 방의 문을 연다면?', [(1.1, '① 조금만 연다'), (1.9, '② 위쪽 뜨거운 연기에 쏜다'), (3.2, '③ 닫고 다시 본다'), (7.4, '④ 가라앉으면 낮게 들어간다')]),
                       (3, RED_, '만약 — 확인 없이 활짝 열면?', [(1.9, '① 찬 공기가 바닥으로 빨려 든다'), (3.6, '② 뜨거운 가스와 섞인다'), (4.5, '③ 안쪽 불씨에 불이 붙는다'), (5.7, '④ 문 밖으로 터진다')]),
                       (4, OR, '만약 — 대원이 쓰러지면?', [(.3, '① "긴급탈출" 3회'), (1.1, '② 다른 교신은 멈춘다'), (1.9, '③ RIT 투입'), (6.6, '④ 끌어내 구급대에 넘긴다')])):
        x = dict(step=k, exit=k + 1); w = round(uw(t) * 36 * .9 + 60)
        e += [S(24, 936, w, 72, 'rgba(8,13,28,.94)', shape='round', radius=8, anim='wipe', dur=.5, delay=.3, **x), S(24, 936, 8, 72, c, shape='rect', radius=0, anim='fade', delay=.3, **x), T(46, 946, w - 30, 54, t, 36, '#FFFFFF', 800, lh=1.45, ls=-0.03, anim='mask', dur=.5, delay=.45, **x)]
        for j, (d, s) in enumerate(L):
            w = round(uw(s) * 30 * .9 + 56); y = 24 + j * 60
            e += [S(1432 - w, y, w, 52, 'rgba(8,13,28,.94)', shape='round', radius=6, anim='wipe', dur=.4, delay=d, **x), S(1432 - w, y, 8, 52, c, shape='rect', radius=0, anim='fade', delay=d, **x), T(1432 - w + 12, y + 5, w - 16, 42, s, 30, '#FFFFFF', 800, 'center', lh=1.4, ls=-0.02, anim='mask', dur=.5, delay=round(d + .12, 2), **x)]
            if k == 3 and j == 2: e[-3].update(sfx='boom', sfxVol=.75, sfxDur=4.4)      # 폭발음: 1.1초 뒤(영상 5.6초)에 터진다
    for k, t in ((2, '가정: 창이 닫힌 방 · 문 여는 방법은 한 예'), (3, '가정: 창이 닫혀 산소가 모자란 방'), (4, '가정: 백드래프트로 대원이 쓰러진 뒤')): e.append(S(600, 1026, 560, 40, 'rgba(11,17,33,.66)', t, 24, '#FFC9A6', radius=6, weight=600, step=k, exit=k + 1, anim='fade', delay=.4))
    return e


def door_slide():
    """27쪽 바로 뒤(2026-12-26 사용자 요청 「들어갈때 구체적 지시 예로 도어엔트리 … 하지 않을때 폭발 · 대원부상 → RIT」): 입체로 지은 현관문 단면 영상 네 토막(cut/r30_door.py · town/door3d.py)"""
    LONG = {1: 3.9, 2: 10.8, 3: 8.6, 4: 9.2}
    v = lambda n, **k: img(DOOR(n) + '.webp', 0, 0, 1456, 1080, vsrc='media/firstin-%s.mp4' % DOOR(n), **k)
    e = [v('l0', anim='none', exit=2)]
    for k in (1, 2, 3, 4):
        x = dict(step=k) if k == 4 else dict(step=k, exit=k + 1)
        e += [v('c%d' % k, loop=False, anim='fade', dur=.7 if k == 3 else .35, **x), v('l%d' % k, anim='fade', dur=.35, delay=LONG[k], **x)]
    # 왼쪽 아래: 현장지휘관의 말(예시)
    say = {0: ('지휘관이 이렇게만 말하면?', '"3층 진입해!"', '#FF9A8A'), 1: ('지시 예 1 — 문 열기 전', '"문 옆으로 붙어. 자세 낮추고,<br>호스에 물 찼는지 먼저 확인."', '#7ADCE6'), 2: ('지시 예 2 — 문 열 때', '"조금만 열고 위쪽에 쏴. 바로 닫고<br>확인. 가라앉으면 들어간다."', '#7ADCE6'),
           3: ('만약 — 절차를 건너뛰면', '"그냥 열고 들어가!"', '#FF9A8A'), 4: ('현장지휘관의 다음 명령', '"긴급탈출 확인. RIT 투입.<br>구급대는 출입구 앞으로."', '#FFB067')}
    for k, (h, t, c) in say.items():
        x = dict(anim='none', exit=1) if k == 0 else dict(step=k) if k == 4 else dict(step=k, exit=k + 1); a = {} if k == 0 else dict(anim='fade', dur=.4)
        e += [S(24, 852, 610, 164, 'rgba(8,13,28,.92)', shape='round', radius=10, **{**a, **x}), S(24, 852, 8, 164, c, shape='rect', radius=0, **{**a, **x}), T(54, 864, 560, 38, h, 26, c, 800, ls=-0.02, **{**a, **x}), T(54, 906, 566, 100, t, 33, '#FFFFFF', 800, lh=1.36, ls=-0.03, **{**a, **x})]
    # 오른쪽 위: 장면과 함께 차례로 나오는 순서
    seq_ = {1: [(1.6, '문 정면을 비운다'), (3.0, '호스에 물을 채운다')], 2: [(1.1, '① 조금만 연다'), (1.9, '② 위쪽 뜨거운 연기에 쏜다'), (3.2, '③ 닫고 다시 본다'), (7.4, '④ 가라앉으면 낮게 들어간다')],
            3: [(.2, '① 산소는 모자라고 가스는 가득'), (1.0, '② 확인 없이 활짝 연다'), (1.9, '③ 찬 공기가 바닥으로 빨려 든다'), (3.6, '④ 뜨거운 가스와 섞인다'), (4.5, '⑤ 안쪽 불씨에 불이 붙는다'), (5.7, '⑥ 문 밖으로 터진다')], 4: [(.3, '"긴급탈출" 3회'), (1.1, '다른 교신은 멈춘다'), (1.9, 'RIT 투입'), (6.6, '끌어내 구급대에 넘긴다')]}
    for k, L in seq_.items():
        x = dict(step=k) if k == 4 else dict(step=k, exit=k + 1); c = RED_ if k == 3 else OR if k == 4 else TEAL
        for j, (d, t) in enumerate(L):
            w = round(uw(t) * 30 * .9 + 56); y = 24 + j * (56 if k == 3 else 60)
            e += [S(1432 - w, y, w, 52, 'rgba(8,13,28,.94)', shape='round', radius=6, anim='wipe', dur=.4, delay=d, **x), S(1432 - w, y, 8, 52, c, shape='rect', radius=0, anim='fade', delay=d, **x), T(1432 - w + 12, y + 5, w - 16, 42, t, 30, '#FFFFFF', 800, 'center', lh=1.4, ls=-0.02, anim='mask', dur=.5, delay=round(d + .12, 2), **x)]
            if k == 3 and j == 4: e[-3].update(sfx='boom', sfxVol=.75, sfxDur=4.4)      # 폭발음: 1.1초 뒤(영상 5.6초)에 터진다
    e.append(S(24, 1026, 700, 40, 'rgba(11,17,33,.66)', '그림: 교육용 가상 장면 · 축척 아님 · 가정: 창이 닫혀 산소가 모자란 방', 24, '#D6DDEA', radius=6, weight=600, anim='none'))
    # 오른쪽 판
    X, L_, tw = PXL, PXL + 28, PWD - 52
    e += [S(X, 24, PWD, 1032, NAVY, shape='round', radius=14, stroke='rgba(255,255,255,.16)', sw=2, anim='none'), T(L_, 42, tw, 36, '② 지휘권 확립 · 진입 지시의 예', 26, '#C3CEE2', 700, ls=-0.03, anim='none'),
          T(L_, 82, tw, 160, '문을 여는 방법까지<br>지시한다', 42, '#FFFFFF', 800, lh=1.3, ls=-0.03, anim='none'), S(L_, 206, tw, 2, 'rgba(255,255,255,.20)', shape='rect', radius=0, anim='none')]
    CD = [('문 열기 전', '문 옆에 선다 · 낮은 자세<br>수관 연장 · 충수', '#7ADCE6'), ('문 열 때', '조금 열기 → 방수 → 닫기<br>반복한 뒤 진입', '#7ADCE6'), ('건너뛰면', '백드래프트 · 화세 확대<br>대원 부상', '#FF8A7A'), ('사고가 나면', '"긴급탈출" 3회 → RIT<br>구급대 전진배치', '#FFB067')]
    for k, (h, t, c) in enumerate(CD, 1):
        y = 226 + (k - 1) * 168
        if k < 4: e.append(S(X + 12, y - 4, PWD - 24, 156, 'rgba(232,89,12,.26)' if k != 3 else 'rgba(224,49,49,.30)', shape='round', radius=8, anim='wipe', dur=.5, step=k, exit=k + 1))
        else: e.append(S(X + 12, y - 4, PWD - 24, 156, 'rgba(232,89,12,.26)', shape='round', radius=8, anim='wipe', dur=.5, step=k))
        e += [S(L_, y + 8, 6, 132, c, shape='rect', radius=0, anim='fade', step=k), T(L_ + 22, y + 4, tw - 22, 42, h, 29, c, 800, ls=-0.02, anim='fade', step=k), T(L_ + 22, y + 48, tw - 22, 92, t, 31, '#FFFFFF', 700, lh=1.42, ls=-0.04, anim='rise', step=k)]
        if k == 3: e[-1]['delay'] = 6.0      # 터진 뒤에 결과를 말한다
    e.append(S(X + 16, 918, PWD - 32, 118, OR, '"들어가"로 끝내지 말고<br>여는 순서까지 말한다', 32, '#FFFFFF', radius=10, step=4, delay=8.2, anim='wipe', dur=.7))
    return slide('sc-door', e, """[시간] 약 3분 · 클릭 4번
"앞 장에서 공격전략, 진입 위치, 진입 인원을 정했습니다. 그런데 '3층 진입해' 한마디면 충분할까요? 대원은 지금 닫힌 현관문 앞에 서 있습니다."
(클릭 1) 문 열기 전 — 문 정면을 비우고 옆에 붙어 선다. 호스를 펴고 물을 채운 뒤 낮은 자세로 준비한다.
(클릭 2) 문 열 때 — 조금 열고, 위쪽 뜨거운 연기에 쏘고, 바로 닫고 다시 본다. 두 번 되풀이한 뒤 가라앉으면 낮은 자세로 들어간다(약 11초).
(클릭 3) 만약 건너뛰면 — 백드래프트가 일어나는 순서를 하나씩 짚는다(약 9초, 5.6초에 폭발음).
 ① 창과 문이 닫힌 방은 산소가 떨어져 불꽃이 잦아들지만, 방은 여전히 뜨겁고 타지 않은 가연성 가스가 낮게까지 차 있다. "불꽃이 작다고 안전한 방이 아닙니다."
 ② 확인 없이 문을 활짝 연다. ③ 뜨거운 가스는 위로 나가고, 무거운 찬 공기는 바닥을 타고 안쪽 벽까지 흘러든다. ④ 두 층이 만나는 곳에서 섞여 불붙기 좋은 상태가 된다. ⑤ 남아 있던 불씨에 붙고, ⑥ 불길이 문 쪽으로 번지며 밖으로 터져 나온다.
 "공기가 들어가고 나서 터지기까지 틈이 있습니다. 문을 열었는데 조용하다고 바로 들어가면 안 되는 까닭입니다. 무엇이 빠졌습니까?" 하고 먼저 물어본다.
(클릭 4) 사고가 나면 — 대원이 "긴급탈출"을 3회 송신하고, 다른 교신은 멈춘다. RIT(신속동료구조팀) 2명이 쓰러진 대원을 계단 쪽으로 끌어내고, 남은 대원은 물로 엄호한다. 구급대는 출입구 가까이에서 넘겨받는다(약 9초).
클릭 3 · 4 는 「만약」의 장면이다. 이 장을 넘기면 원래 상황(절차를 지켜 진입한 상태)으로 돌아온다.
[핵심 단어] 문 옆 · 낮은 자세 · 충수 · 조금 열고 닫기 · 긴급탈출 · RIT
[주의] 이 장은 평가표에 있는 지표가 아니라 「진입 지시」를 구체적으로 하는 예시다. 지휘관의 말은 교육용 예문이다.
[소리] 폭발음은 직접 합성한 것이다. 강의실이 조용하면 크게 들릴 수 있으니 클릭 3 전에 소리 크기를 맞춘다(M = 소리 끄기).
[가정] 이 장의 방은 창이 닫혀 산소가 모자란 방이다. 다른 장의 3층은 창으로 불꽃이 나와 공기가 통하는 상태라 조건이 다르다 — "만약 창이 닫혀 있었다면"으로 설명한다.
[근거 구분] 원문을 읽고 확인한 것: 정의 · 조건 · 성급한 진입 금지(현장지휘론 p.166~167), 산소 고갈 → 찬 공기의 중력흐름 → 섞임 → 점화원에 착화 → 화구 분출의 순서(박지웅 외, 한국안전학회지 30(6), 2015, p.18~25). 검색 요약으로만 본 것: 문틈 연기가 들락날락한다 · 창이 그을린다 등 징후(미국 NIST 등) — 화면에 글로 쓰지 않았다. 장면의 초 단위 시간은 설명을 위한 것이며 실제 시간이 아니다.
[확인 필요] 조금 열기 → 방수 → 닫기 → 반복(도어 엔트리)의 정확한 순서 · 여는 폭 · 방수 시간은 가진 자료(현장지휘론 · 운영매뉴얼 · 해설집)에 나오지 않는다. 화면에는 숫자를 넣지 않았다. 학교에서 쓰는 화재진압 교재 · 표준작전절차와 순서를 맞춰 본 뒤 쓴다.
[그림] 입체로 새로 지은 현관문 단면 + 진압대원 · 구조대원 미니어처 + 불 · 연기 합성 영상. 발화점(전기히터)은 교육용 가정, 장면은 축척이 아니다.
[출처] 박지웅 · 오창보 · 한용식 · 도규형, 한국안전학회지 30(6), 2015, p.18~25 https://koreascience.kr/article/JAKO201506050646973.pdf · 현장지휘론 p.166~167(백드래프트 — 문을 열 때 새 공기가 들어가 폭발 · 성급한 진입 금지 · 수관 연장과 충수 · 진입 지점 측면에서 준비 · 낮은 자세) · p.314(긴급교신 3회 · 교신 중단 · 신속동료구조팀 투입 · 구급대 출입구 인근 전진배치)""", '3분', '%s %s' % (CIRC[1], GROUPS[1][1]), bg={'fill': '#3A3753', 'off': True})


HID = []      # 숨긴 장은 맨 뒤에 둔다(쪽 번호가 밀리지 않게)
for g, _, _ in GROUPS:
    if g == 3:
        SL.append(slide('break', [T(96, 360, 1728, 150, '쉬는 시간', 120, INK, 800, 'center', lh=1.2),
                                  T(96, 540, 1728, 60, '10분 뒤, ③ 대응활동 49점부터 이어 갑니다', 36, SUB, 600, 'center', delay=0.2),
                                  {'id': 'brk-clock', 'type': 'widget', 'kind': 'countdown', 'sec': 600, 'mmss': 1, 'look': 'dark', 'unit': '남음', 'x': 840, 'y': 650, 'w': 240, 'h': 240, 'anim': 'fade'}],
                        '[시간] 10분\n쉬는 시간 10분은 가정이다. 필요 없으면 이 장을 숨기거나 지운다. 화면의 시계는 10분 카운트다운이다.', '10분', '쉬는 시간'))
    SL.append(divider(g))
    for i in IND:
        if i['g'] == g:
            SL.append(scene_slide(i))
            if i['shot'] == 'risk':      # 갈림길의 결과 장 둘(넘길 때는 건너뛰고, 상자를 누르면 온다)
                for c_, kk in (('a', [(0, '얻은 것 · 치른 값', ['구조대상자 구조', '의료소 위협'])], ), ('b', [(0, '질식소화덮개', ['주변 확산 방지', '배터리 불은 못 끈다']), (0, '이동식 소화수조', ['온도 하강 확인', '침수 냉각', '재발화 대비']), (0, '얻은 것 · 치른 값', ['의료소 · 골목 안전', '구조 지연 · 연소 확대'])])):
                    j_ = dict(i, shot='risk-' + c_, keys=kk + [(1, '보완 명령', ['의료소 옮김', '추가 소방력 요청', '금지 위치 전파'] if c_ == 'a' else ['사다리차 구조', '두 번째 방수', '우선순위 바꿈'])]); q_ = scene_slide(j_); q_.update(hidden=True, of='sc-risk', then='slide:sc-risk@end'); q_.pop('time', None); HID.append(q_)
            SL.append(explain_slide(i))
            if i['shot'] == 'radio': SL.append(practice_slide())

for q_ in []:      # (예전 시간 맞춤 — 이제 notes.py 가 장마다 시간을 정한다) 문 개방 장(3분)이 들어온 만큼 해설 장 셋을 3분 → 2분(합계 120분 유지)
    if q_['id'] in ('ex-sizeup', 'ex-priority', 'ex-safety'): assert q_['time'] == '3분'; q_['time'] = '2분'; q_['notes'] = re.sub(r'(\[시간\] 약? ?)3분', r'\g<1>2분', q_['notes'], count=1)

# ── 정리 ──
SECE = '정리'
# 51쪽(2026-12-26 사용자 요청 「퀄리티 더 · 레퍼런스 분석해서」): 표 대신 다섯 장면을 되감는다. 클릭마다 그 장면 + 오른쪽 판의 지표 + 아래 100점 길을 달리는 펌프차 + 쌓이는 점수 → 마지막 클릭에 다섯 장면이 한 장 요약으로 모인다
# 레퍼런스: 022(장면의 줄거리 · 칸이 모여 요약 화면) · 003(말할 숫자 하나는 크게) · 004(같은 것은 같은 자리) · 023-10(막대 하나가 지금 어디쯤) · 002(0.1초씩 차례로)
FLOW = [('출동 중', [0]), ('도착', [1, 2, 3]), ('대응', [4, 5, 6, 7, 8, 9]), ('소통 · 이양', [10, 11]), ('질의응답', [12])]
FNM = ['정보수집 · 전파', '지휘권 선언', '최초 상황평가 및 보고', '전략 결정', '전술 우선순위 관리 및 대응', '소방력 배치 · 급수체계', '임무 지시 · 진행상황 관리', '추가 자원 요청', '위험성 평가 및 조치', '인명구조 · 대원 안전관리', '의사소통 · 무전통제', '지휘권 이양', '평가 전반 질의']
WMODE = False
def recap():
    PXR, PSR, PYR = PX0, PSC, PY0
    L, tw = PXL + 28, PWD - 56
    e = [img('v-follow-e.jpg', -232, -172, 1920, 1080, vsrc='media/firstin-v-follow-e.mp4', anim='none', exit=2), S(0, 906, 1456, 174, '#0B1121', shape='rect', radius=0, anim='none', exit=2)]      # 위로 올려 맨 뒤 구급차가 아래 막대에 가리지 않는다
    for k, nm in ((2, 'cmd'), (3, 'entry'), (4, 'handover')):
        q = splate(nm, k); q.update(dur=.9); e.append(q)
        if nm == 'handover': q['src'] = 'media/firstin-g-handover2-n-i-c7.jpg'; q['fx'] = [f for f in q['fx'] if f['t'] not in ('flame', 'embers') and f.get('c') != 'fire']      # 불은 꺼졌다
    h5 = 1456 * 941 / 1672; e += [S(0, 0, 1920, 1080, '#CDD1FD', shape='rect', radius=0, anim='fade', dur=.9, step=5), img('g-evalroom3.jpg', 0, 24, 1456, h5, step=5, anim='fade', dur=.9)]
    e.append(S(1456, 0, 464, 1080, '#14161D', shape='rect', radius=0, anim='none'))
    # 오른쪽 판
    e += [S(PXL, 24, PWD, 1032, NAVY, shape='round', radius=14, stroke='rgba(255,255,255,.16)', sw=2, anim='none'), T(L, 42, tw, 36, '정리', 26, '#FFA45C', 800, anim='none'), T(L, 78, tw, 56, '평가의 흐름', 40, '#FFFFFF', 800, ls=-0.03, lh=1.3, anim='none'), S(L, 146, tw, 2, 'rgba(255,255,255,.20)', shape='rect', radius=0, anim='none')]
    # 아래 100점 길
    X0, U_, RY_ = 50, 13.6, 944
    e += [S(24, 838, 1412, 176, 'rgba(11,17,33,.88)', shape='round', radius=14, anim='none')]
    x = X0; tot = 0; xs = [X0 + 8]
    for k, (a, idx) in enumerate(FLOW):
        c = dict(step=k + 1); ex = dict(exit=k + 2) if k < 4 else {}; pt = sum(IND[j]['pt'] for j in idx); w = pt * U_
        e.append(S(x, RY_, w - 4, 50, 'rgba(255,255,255,.13)', '', 24, shape='round', radius=6, anim='none'))
        e.append(S(x, RY_, w - 4, 50, GCOL[k], '출동' if k == 0 else a, 25, '#FFFFFF', shape='round', radius=6, anim='wipe', dur=1.5, delay=.15, ls=-0.05, **c)); x += w; xs.append(x)
        tw_, th_ = 148, 76; cx, px_ = max(x - 90, X0 + 85), max(xs[-2] - 90, X0 + 85) if k else -120
        e.append(dict(img('s-side-pump-a.webp', cx - tw_ / 2, RY_ - th_ + 3, tw_, th_, anim='path', dur=1.6, ease='inout', **c, **ex), path='M %.1f %.1f L %.1f %.1f' % (px_, RY_ - th_ / 2 + 3, cx, RY_ - th_ / 2 + 3), exitAnim='none', fx=[{'t': 'beacon', 'x': 83.5, 'y': 14.5, 'r': 24, 'c': 'red', 'a': .75, 's': 1, 'd': .7}, {'t': 'beacon', 'x': 83.5, 'y': 14.5, 'r': 5, 'c': 'white', 'a': .9, 's': 1, 'd': .7}]))
        # 판: 단계 이름 · 지표 · 쌓인 점수
        e += [S(L, 164, tw, 64, GCOL[k], '', 30, shape='round', radius=8, anim='wipe', dur=.5, **c, **ex), T(L + 20, 176, tw - 130, 44, '%s %s' % (CIRC[k], a), 32, '#FFFFFF', 800, lh=1.25, ls=-0.03, anim='fade', delay=.15, **c, **ex), T(L + tw - 110, 176, 92, 44, '%d점' % pt, 30, '#FFFFFF', 800, 'right', lh=1.3, anim='fade', delay=.15, **c, **ex)]
        y = 244
        for m, j in enumerate(idx):
            st = IND[j]['star']; d = round(.35 + .1 * m, 2)
            e += [S(L, y, tw, 90, ORL if st else 'rgba(255,255,255,.07)', shape='round', radius=8, stroke=OR if st else 'rgba(255,255,255,.14)', sw=2, anim='rise', dur=.5, delay=d, **c, **ex),
                  T(L + 18, y, tw - 92, 90, ('★ ' if st else '') + FNM[j], 26, '#FFFFFF', 700, lh=1.35, ls=-0.03, valign='middle', anim='rise', dur=.5, delay=d, **c, **ex), T(L + tw - 72, y + 25, 56, 44, str(IND[j]['pt']), 30, '#FFB98A' if st else '#C9D3E6', 800, 'right', lh=1.3, anim='rise', dur=.5, delay=d, **c, **ex)]
            y += 100
        tot += pt
        e.append(T(L, 896, tw, 130, '<b style="font-size:90px">%d</b> <span style="font-size:34px;color:#A9B7D0">/ 100점</span>' % tot, 34, '#FFFFFF', 800, 'right', lh=1.15, ls=-0.03, anim='mask', dur=.5, delay=.6, **c, **ex))
    e += [S(L, 868, tw, 2, 'rgba(255,255,255,.20)', shape='rect', radius=0, anim='none'), T(L, 170, tw, 190, '지표 13개가<br>한 줄로 이어진다', 42, '#FFFFFF', 800, lh=1.35, ls=-0.03, anim='none', exit=1), T(L, 304, tw, 90, '아래 길이 100점.<br>펌프차가 나아간 만큼 쌓인다', 27, '#C9D3E6', 600, lh=1.45, ls=-0.02, anim='none', exit=1), T(L, 884, 200, 34, '쌓인 점수', 24, '#A9B7D0', 700, anim='none'), T(L, 896, tw, 130, '<b style="font-size:90px">0</b> <span style="font-size:34px;color:#A9B7D0">/ 100점</span>', 34, '#FFFFFF', 800, 'right', lh=1.15, ls=-0.03, anim='none', exit=1),
          S(24, 1026, 420, 40, 'rgba(11,17,33,.66)', '그림: 교육용 가상 장면 · 축척 아님', 24, '#D6DDEA', radius=6, weight=600, anim='none')]
    # 마지막 클릭: 다섯 장면이 한 장으로 모인다
    c = dict(step=6); e += [S(0, 0, 1920, 1080, '#0B1121', shape='rect', radius=0, anim='fade', dur=.6, **c), T(96, 46, 1100, 40, '정리', 28, '#FFA45C', 800, anim='fade', delay=.3, **c), T(96, 84, 1700, 76, '평가의 흐름 — 지표 13개가 한 줄로 이어진다', 48, INK, 800, lh=1.3, ls=-0.03, anim='fade', delay=.3, **c)]
    PIC = [('g-enroute-f-g.jpg', 86, 82, 1.7), ('g-cmd-w-f-i-c6.jpg', 73, 72, 2.1), ('g-entry-w-f-i-c6.jpg', 72, 66, 2.0), ('g-handover2-n-i-c7.jpg', 56, 72, 2.4), ('g-evalroom3.jpg', 50, 42, 1.0)]; x = 96; CW5 = [252, 330, 584, 310, 252]      # 대응(6개)을 넓혀 칸마다 아이콘이 들어가게
    for k, (a, idx) in enumerate(FLOW):
        w = CW5[k] - (14 if k < 4 else 0); d = round(.45 + .12 * k, 2); pt = sum(IND[j]['pt'] for j in idx); n, qx, qy, z = PIC[k]
        g = img(n, x, 186, w, 190, fit='cover', px=qx, py=qy, radius=10, anim='zoom', dur=.7, delay=d, **c); g['zoom'] = z; e.append(g)
        e += [S(x, 384, w, 58, GCOL[k], shape='round', radius=8, anim='wipe', dur=.5, delay=d, **c), T(x + 18, 394, w - 100, 40, a, 29, '#FFFFFF', 800, lh=1.3, ls=-0.03, anim='fade', delay=d + .1, **c), T(x + w - 104, 394, 88, 40, '%d점' % pt, 28, '#FFFFFF', 800, 'right', lh=1.35, anim='fade', delay=d + .1, **c)]
        # 칸 다섯 줄이 모두 같은 바닥선(902)에서 끝나고, 지표마다 17쪽과 같은 아이콘을 단다(2026-12-28 — 짧은 기둥 아래가 비어 있던 것)
        y = 454; n5 = len(idx); h = (448 - 10 * (n5 - 1)) / n5
        for m, j in enumerate(idx):
            st = IND[j]['star']; dd = round(d + .25 + .06 * m, 2); nm = ('★ ' if st else '') + FNM[j]
            e.append(S(x, y, w, h, ORL if st else CARD, shape='round', radius=8, stroke=OR if st else LINE, sw=3 if st else 2, anim='rise', dur=.5, delay=dd, **c))
            if n5 == 6: e += [T(x + 16, y, w - 190, h, nm, 28, INK, 700, lh=1.3, ls=-0.035, valign='middle', anim='rise', dur=.5, delay=dd, **c), img(ind_icon(IND[j]), x + w - 164, y + (h - 55) / 2, 154, 55, fit='contain', anim='fade', delay=dd + .15, rd=0, **c)]
            else:
                iw = min(w - 28, {3: 196, 2: 268, 1: 210}[n5]); ih = iw * 246 / 690; e.append(img(ind_icon(IND[j]), x + 14, y + 14, iw, ih, fit='contain', anim='fade', delay=dd + .15, rd=0, **c)); y1 = y + 14 + ih + (8 if n5 == 3 else 14)
                if n5 == 3: e.append(T(x + 14, y1, w - 22, 38, nm, 26, INK, 700, lh=1.35, ls=-0.04, anim='rise', dur=.5, delay=dd, **c))
                else:
                    e.append(T(x + 14, y1, w - 24, 44, nm, 29 if n5 == 2 else 28, INK, 800, lh=1.35, ls=-0.035, anim='rise', dur=.5, delay=dd, **c))
                    if n5 == 1:
                        q = [z.replace('<br>', ' ') for z in IND[j]['sub']]; yy = y1 + 58; sf = 28 if len(q) == 1 else 26
                        for v, z in enumerate(q): hh = lines_(z, sf, w - 34, -.03) * sf * 1.45 + 4; e += [S(x + 14, yy + 4, 4, hh - 10, GCOL[k], shape='rect', radius=0, anim='fade', delay=dd + .2, **c), T(x + 28, yy, w - 34, hh, z, sf, SUB, 600, lh=1.45, ls=-0.03, anim='fade', delay=dd + .2, **c)]; yy += hh + 16
            y += h + 10
        x += CW5[k]
    q = band('평가표는 외우는 표가 아니라, 현장에서 일어나는 순서다', 6); q['delay'] = 1.7; q['y'] = 932; return e + [q]
SL.append(slide('flow', recap(), '[시간] 2분 · 클릭 6번\n(클릭) 출동 중 7점 → (클릭) 도착 20점(누적 27) → (클릭) 대응 49점(누적 76) → (클릭) 소통 · 이양 14점(누적 90) → (클릭) 질의응답 10점(100). (클릭) 다섯 장면이 한 장으로 모이고 띠가 나온다.\n"오늘 본 현장을 처음부터 되감아 봅니다. 아래 길이 100점이고, 펌프차가 나아간 만큼이 여러분이 지나온 점수입니다. 주황 칸 넷이 주요행동지표입니다."\n[그림] 앞 장들의 현장 그림 · 드론 추적 영상, 펌프차 옆모습은 3D 모형(town/truck_side.py). 길의 길이 = 배점 비율이며 시간 비율이 아니다.\n[출처] 선착대장 실기평가표 해설집의 지표 순서와 배점.', '2분', SECE))

# 52쪽(2026-12-26 사용자 요청 「52페이지도 51페이지처럼」): 세 가지를 글 카드 대신 장면으로 — ① 무전이 평가관 칸으로 날아가 기록됨 ② 현장에 별표 넷이 하나씩 켜짐 ③ 펌프차가 일곱 순서를 지나감 → 세 장면이 한 장으로 모이고 합격선 70점
K3 = [('말로<br>보여 준다', '평가관은 화면과 무전으로 관찰한다. 판단은 무전으로 말한다.'),
      ('별표 넷을<br>확실히', '최초 상황평가 및 보고<br>전술 우선순위<br>임무 지시와 진행 관리<br>인명구조와 대원 안전'),
      ('순서를<br>익힌다', '출동 → 선언 →<br>평가 · 보고 → 전략 →<br>대응 → 소통 → 이양<br>현장지휘는 20분이다.')]
def keep3():
    L, tw = PXL + 28, PWD - 56; COLS = [GCOL[1], OR, GCOL[0]]; h5 = 1456 * 941 / 1672; Y5 = 70
    sf = lambda x, y: ((x - PX0) / PSC, (y - PY0) / PSC)
    e = [S(0, 0, 1920, 1080, '#CDD1FD', shape='rect', radius=0, anim='none', exit=2), img('g-evalroom3.jpg', 0, Y5, 1456, h5, anim='none', exit=2)]
    # ① 말해야 점수다: 무전 말풍선 → 신호가 벽 너머 평가관 셋에게 → 기록 표시
    k1 = dict(step=1, exit=2); RD = (322, Y5 + 338)
    e += [S(60, 40, 640, 92, 'rgba(11,17,33,.94)', shape='round', radius=12, stroke=TEAL, sw=3, anim='pop', dur=.45, delay=.3, **k1), T(84, 64, 600, 44, '"3층 화염, 4층 창가에 구조대상자"', 32, '#FFFFFF', 800, lh=1.4, ls=-0.03, anim='mask', dur=.9, delay=.5, **k1), S(RD[0] - 2, 130, 4, RD[1] - 172, TEAL, shape='rect', radius=0, anim='fade', delay=.35, **k1), ring(*sf(*RD), TEALC, r=44, delay=.3, **k1)]
    for m, (x, xc) in enumerate(((782, 842), (1030, 1024), (1232, 1202))):
        to = (x, Y5 + 370); e += [dict(sig(sf(*RD), sf(*to), '#2FB4C2', dur=1.1, delay=round(1.3 + .25 * m, 2), **k1), exitAnim='fade'), S(xc - 34, Y5 + 184, 68, 68, OR, '✓', 42, '#FFFFFF', shape='ellipse', radius=34, stroke='#FFFFFF', sw=3, anim='pop', dur=.45, delay=round(2.5 + .3 * m, 2), **k1)]
    e.append(S(330, 930, 800, 64, NAVY, '평가관은 화면과 무전으로 관찰한다', 32, '#FFFFFF', radius=8, anim='wipe', delay=3.4, **k1))
    # ② 별표 넷
    k2 = dict(step=2, exit=3); q = splate('cmd', 2); q.update(dur=.9, exit=3); e.append(q)
    for m, (x, y, tx, sd, cl) in enumerate(((872, 622, '★ 최초 상황평가 및 보고', 'l', TEALC), (798, 352, '★ 전술 우선순위', 'l', REDC), (1160, 640, '★ 임무 지시 · 진행상황 관리', None, TEALC), (798, 246, '★ 인명구조 · 대원 안전', 'l', REDC))):
        e += tagat(x, y, tx, OR, fs=30, side=sd, delay=round(.7 + .75 * m, 2), **k2) + [ring(*sf(x, y), '232,89,12', r=40, delay=round(.7 + .75 * m, 2), **k2)]
    e.append(S(330, 930, 800, 64, NAVY, '4개 × 10점 = 40점 — 합격 조건 2', 32, '#FFFFFF', radius=8, anim='wipe', delay=4.0, **k2))
    # ③ 순서: 펌프차가 일곱 자리를 지나가며 불이 켜진다
    k3 = dict(step=3, exit=4); e += [img('v-follow-e.jpg', -232, -172, 1920, 1080, vsrc='media/firstin-v-follow-e.mp4', step=3, anim='fade', dur=.8), S(0, 906, 1456, 174, '#0B1121', shape='rect', radius=0, step=3, anim='fade', dur=.8), S(0, 800, 1456, 280, 'rgba(11,17,33,.92)', shape='rect', radius=0, anim='fade', **k3), S(60, 936, 1340, 10, 'rgba(255,255,255,.22)', shape='round', radius=5, anim='fade', **k3), S(60, 936, 1340, 10, OR, shape='round', radius=5, anim='wipe', dur=5.6, delay=.8, ease='linear', **k3)]
    for m, a in enumerate(('출동', '선언', '평가 · 보고', '전략', '대응', '소통', '이양')):
        x = 120 + 203 * m; d = round(.8 + 5.6 * (x - 60) / 1340, 2); e += [S(x - 17, 924, 34, 34, '#2A3654', shape='ellipse', radius=17, stroke='rgba(255,255,255,.4)', sw=3, anim='fade', **k3), S(x - 17, 924, 34, 34, OR, shape='ellipse', radius=17, stroke='#FFFFFF', sw=3, anim='pop', dur=.4, delay=d, **k3), T(x - 100, 962, 200, 44, a, 30, '#FFFFFF', 800, 'center', lh=1.35, ls=-0.03, anim='rise', dur=.45, delay=d, **k3)]
    e.append(dict(img('s-side-pump-a.webp', 1338 - 94, 936 - 93, 188, 97, anim='path', dur=5.4, delay=.6, ease='linear', **k3), path='M -120 891.5 L 1338 891.5', fx=[{'t': 'beacon', 'x': 83.5, 'y': 14.5, 'r': 24, 'c': 'red', 'a': .75, 's': 1, 'd': .7}, {'t': 'beacon', 'x': 83.5, 'y': 14.5, 'r': 5, 'c': 'white', 'a': .9, 's': 1, 'd': .7}]))
    # 오른쪽 판(51쪽과 같은 자리)
    e += [S(1456, 0, 464, 1080, '#14161D', shape='rect', radius=0, anim='none'), S(PXL, 24, PWD, 1032, NAVY, shape='round', radius=14, stroke='rgba(255,255,255,.16)', sw=2, anim='none'), T(L, 42, tw, 36, '정리', 26, '#FFA45C', 800, anim='none'), T(L, 78, tw, 56, '오늘 가져갈 세 가지', 38, '#FFFFFF', 800, ls=-0.04, lh=1.3, anim='none'), S(L, 146, tw, 2, 'rgba(255,255,255,.20)', shape='rect', radius=0, anim='none'),
          T(L, 190, tw, 260, '교안을 덮어도<br>이 셋만 남으면<br>됩니다', 46, '#FFFFFF', 800, lh=1.4, ls=-0.03, anim='none', exit=1)]
    for k, (a, b) in enumerate(K3):
        c = dict(step=k + 1, exit=k + 2) if k < 2 else dict(step=3); e += [T(L, 176, tw, 190, str(k + 1), 170, ('#4FC3CF', '#FF8A3D', '#8FB4E8')[k], 800, lh=1.0, ls=-0.04, anim='mask', dur=.6, **c), T(L, 384, tw, 170, a, 62, '#FFFFFF', 800, lh=1.25, ls=-0.04, anim='mask', dur=.6, delay=.15, **c), S(L, 564, 72, 6, COLS[k], shape='rect', radius=0, anim='wipe', delay=.3, **c), T(L, 596, tw, 260, b, 30, '#D6DDEA', 600, lh=1.55, ls=-0.025, anim='rise', delay=.4, **c)]
    for k in range(3): e += [S(L + k * 132, 1000, 120, 10, 'rgba(255,255,255,.16)', shape='round', radius=5, anim='none'), S(L + k * 132, 1000, 120, 10, COLS[k], shape='round', radius=5, anim='wipe', dur=.6, step=k + 1)]
    # 마지막 클릭: 세 장면이 한 장으로 + 합격선
    c = dict(step=4); e += [S(0, 0, 1920, 1080, '#0B1121', shape='rect', radius=0, anim='fade', dur=.6, **c), T(96, 46, 1100, 40, '정리', 28, '#FFA45C', 800, anim='fade', delay=.3, **c), T(96, 84, 1700, 76, '오늘 가져갈 세 가지', 48, INK, 800, lh=1.3, ls=-0.03, anim='fade', delay=.3, **c)]
    for k, (n, qx, qy, z) in enumerate((('g-evalroom3.jpg', 6, 36, 1.7), ('g-keep-fire-a.webp', 50, 50, 1.0), ('g-enroute-f-g.jpg', 96, 78, 1.6))):
        x = 96 + 584 * k; d = round(.45 + .15 * k, 2); g = img(n, x, 186, 560, 300, fit='cover', px=qx, py=qy, radius=12, anim='zoom', dur=.7, delay=d, **c); g['zoom'] = z
        e += [g, S(x, 498, 560, 112, CARD, shape='round', radius=12, stroke=COLS[k], sw=3, anim='rise', dur=.5, delay=d + .15, **c), S(x + 24, 522, 64, 64, COLS[k], str(k + 1), 38, '#FFFFFF', shape='ellipse', radius=32, anim='pop', dur=.4, delay=d + .3, **c), T(x + 112, 498, 430, 112, K3[k][0].replace('<br>', ' '), 44, '#FFFFFF', 800, lh=1.3, ls=-0.03, valign='middle', anim='rise', dur=.5, delay=d + .25, **c)]
    B0, BW, BY = 96, 1728, 760; m7 = B0 + BW * .7
    e += [T(96, 652, 700, 48, '합격선', 34, INK, 800, lh=1.35, anim='fade', delay=1.2, **c), S(B0, BY, BW, 56, 'rgba(255,255,255,.12)', shape='round', radius=10, anim='fade', delay=1.2, **c), S(B0, BY, BW * .7, 56, GCOL[0], shape='round', radius=10, anim='wipe', dur=1.2, delay=1.4, **c), S(m7, BY, BW * .3, 56, TEAL, '합격 구간', 28, '#FFFFFF', shape='round', radius=10, anim='wipe', dur=.6, delay=2.5, **c), S(m7 - 4, BY - 26, 8, 108, '#FF8A3D', shape='rect', radius=0, anim='drop', dur=.4, delay=2.4, **c),
          T(m7 - 200, BY - 92, 400, 60, '70점', 48, '#FF8A3D', 800, 'center', lh=1.25, anim='pop', dur=.4, delay=2.5, **c), T(96, 826, 100, 36, '0', 26, SUB, 700, anim='fade', delay=1.3, **c), T(1724, 826, 100, 36, '100', 26, SUB, 700, 'right', anim='fade', delay=1.3, **c)]
    q = band('70점 이상, 그리고 주요행동지표에 과반수 최저점 없이', 4); q['delay'] = 3.0; q['y'] = 924; return e + [q]
SL.append(quiz_slide())
els = keep3()
SL.append(slide('keep3', els, '[시간] 2분 · 클릭 4번\n(클릭) 말해야 점수다 — 무전이 평가관 칸으로 날아가 기록된다. (클릭) 별표 넷을 먼저 — 현장에서 하나씩 켜진다. (클릭) 순서를 익힌다 — 펌프차가 일곱 자리를 지나간다(약 6초). (클릭) 세 장면이 한 장으로 모이고 합격선 70점과 띠.\n무전 말풍선은 교육용 예시 문장이다.\n질문을 받고 마친다.\n[출처] 현장지휘관 자격인증 운영매뉴얼(2026. 12. 30. 시행) — 평가방법 · 합격기준.', '2분', SECE))
# 부록(2026-12-28 검사 대비 · 사용자 승인): 겹치는 장과 평가표 밖의 장은 지우지 않고 맨 뒤에 숨겨 둔다. 쪽수에 넣지 않는다(play.js 의 apx)
APX = [next(q for q in SL if q['id'] == 'bar100'), door_slide()]; SL.remove(APX[0]); [q.update(hidden=True, apx=True, section='부록') for q in APX]
SL += APX + HID
for _q in SL:      # 1 · 2부는 화면에도 근거를 적는다
    if _q['id'] in ('who', 'stage3', 'time30', 'how', 'pass', 'four', 'table13', 'star4', 'tier', 'bar100'): _q['els'].append(dict(src('출처: 현장지휘관 자격인증제 운영매뉴얼(2026. 12. 30. 시행)' + (' · 선착대장 실기평가표 표준해설서' if _q['id'] == 'table13' else ''), 1028), w=1300 if _q['id'] == 'table13' else 860, rk=950))

# ───────────────────────── 저장 ─────────────────────────
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
deck = {'app': 'taestep', 'v': 1, 'id': NAME, 'title': '실기평가표 해설 (선착대장)', 'subtitle': '선착대장 자격인증 — 출동부터 지휘권 이양까지 13개 지표',
        'audience': '선착대장(소방위)', 'minutes': 120, 'theme': 'paper', 'transition': 'fade', 'fxLite': True, 'stagger': 0, 'accent': OR,
        'org': '인천소방학교 지휘역량강화센터', 'footer': '실기평가표 해설', 'folder': 'I.C.T.C 교육안', 'created': '2026-12-24T00:00:00.000Z', 'modified': now,
        'slides': SL}
# ── 이론 · 해설 장을 어두운 현장 그림 바탕으로(2026-12-25 사용자 요청 "바탕 그림도 보이게 · 레퍼런스의 더 효과적인 모션") ──
TXC = {INK: '#FFFFFF', SUB: '#D3DCEC', MUTE: '#A9B7D0', TEAL: '#7ADCE6', OR: '#FF9A4D', RED: '#FF7A6B', BLU: '#8FB4F0', '#7A5AC2': '#BBA2F2', '#55627A': '#B4BFD3', '#5C7CA8': '#8FB4F0'}
LIGHT = ('#E9EDF3', '#E3E8EF', '#CBD3DE', '#DCE2EA', '#C5CDD9', '#B9C2D0', LINE)
BGP = dict(stage3='street-w-f', time30='cmd-w-f', four='entry-w-f', bar100='street-w-f', table13='cmd-w-f', tier='entry-w-f')
BGP.update(goals='street-w-f', practice='cmd-w-f', quiz='entry-w-f'); BGP['break'] = 'entry-w-f'      # 쉬는 시간은 불이 나 있는 3부 중간이라 불이 꺼진 그림(after)을 쓰지 않는다


def recol(h):
    for a, b in TXC.items(): h = h.replace('color:' + a, 'color:' + b)
    return h


def noir(sl):
    for e in sl['els']:
        if 'html' in e: e['html'] = recol(e['html'])
        if e['type'] == 'text': e['color'] = TXC.get(e['color'], e['color'])
        if e['type'] != 'shape': continue
        f = e['fill']; big = e['w'] >= 600 and e['h'] >= 60
        if f in (CARD,) or f.startswith('rgba(255,255,255,.9'): e['fill'] = 'rgba(12,19,38,.66)'; e['color'] = TXC.get(e['color'], e['color'])
        elif f == ORL: e['fill'] = 'rgba(122,48,10,.72)'
        elif f == INK: e['fill'] = OR if big else '#24406F'
        elif f in LIGHT: e['fill'] = 'rgba(255,255,255,.17)'; e['color'] = TXC.get(e['color'], e['color'])
        if e.get('stroke') == LINE: e['stroke'] = 'rgba(255,255,255,.24)'
    if sl['id'] in BGP:
        n = BGP[sl['id']]
        sl['els'][:0] = [img('g-%s.jpg' % n, 0, 0, 1920, 1080, fit='cover', kb='zoom-in', kbSpeed=.5, kbAmt=.4, anim='none'), S(0, 0, 1920, 1080, 'rgba(9,14,29,%s)' % ('.60' if sl['id'] == 'break' else '.80'), shape='rect', radius=0, anim='none')]
    sl['bg'] = {'fill': '#0B1121', 'off': True}
    unfold(sl)


def unfold(sl):
    """글 상자가 열리는 순서(모션 레퍼런스의 닦아 내기 + 가림막 글자 + 초점 맞추기): 색 막대가 서고 → 판이 왼쪽에서 펼쳐지고 → 제목이 가림막 아래에서 올라오고 → 본문의 초점이 맞는다. 핵심 상자는 테두리를 따라 빛이 한 바퀴 돈다."""
    els = sl['els']
    box = lambda e: (e['x'], e['y'], e['x'] + e['w'], e['y'] + e['h'])
    cards = [e for e in els if e['type'] == 'shape' and e.get('shape') == 'round' and e.get('step', 0) >= 1 and e['w'] >= 300 and e['h'] >= 90 and str(e['fill']).startswith('rgba(')]
    for c in cards:
        x0, y0, x1, y1 = box(c)
        if any(o is not c and o['x'] <= x0 and o['y'] <= y0 and box(o)[2] >= x1 and box(o)[3] >= y1 and o['w'] * o['h'] > c['w'] * c['h'] for o in cards): continue
        d0 = c.get('delay', 0) or 0
        c.update(anim='wipe', dur=.55, delay=round(d0 + .1, 2)); c.pop('ao', None)
        if c['fill'].startswith('rgba(122'): c.update(idle='trace', idleC='255,154,77', idleP=4)
        tx = []
        for e in els:
            if e is c or e.get('step', 0) != c['step'] or e.get('kd'): continue      # kd = 도식(dia.py): 그림과 이름이 함께 나오게 정한 때를 지킨다
            cx, cy = e['x'] + e['w'] / 2, e['y'] + e['h'] / 2
            if not (x0 - 2 <= cx <= x1 + 2 and y0 - 2 <= cy <= y1 + 2): continue
            e.pop('ao', None)
            if e['type'] == 'text': tx.append(e)
            elif e['type'] == 'shape' and e['w'] <= 12 and e['h'] > 60: e.update(anim='rise', dur=.35, delay=d0)
        tx.sort(key=lambda e: (e['y'], e['x']))
        for q, e in enumerate(tx):
            if e['anim'] == 'chars' : continue
            e.update(anim='mask' if (q < 2 and e['fs'] >= 25) or 'data-count' in e['html'] else 'blur', dur=.6, delay=round(d0 + .3 + .14 * q, 2))
    for e in els:   # 장 제목은 글자를 자르지 않고 통째로 또렷해진다(예전 mask 는 글자가 반 토막으로 보였다 — 2026-12-26 사용자 지적)
        if e['type'] == 'text' and e['fs'] >= 46 and not e.get('step') and e['anim'] in ('rise', 'flap') and e['y'] < 460: e.update(anim='blur', dur=.8)
        e.pop('kd', None)


for _s in SL:
    if _s['id'] == 'cover' or _s['id'].startswith('sc-') or _s['id'] == 'scenario': continue
    noir(_s)
# 6쪽 평가 방식(2026-12-26 사용자 요청 "ㅡ 이표기 말고 다른 더 효과적인 … 기호"): 줄표 대신 ✓ 채운 칸 / ✕ 빈 칸 + 그어지는 취소선. 어두운 바탕 꾸밈(noir)이 다시 칠하지 않게 뒤에 넣는다
def way6():
    k = dict(step=3); y, h = 788, 60
    return [S(130, y, 326, h, '#CC4A06', shape='round', radius=30, anim='wipe', dur=.5, delay=.45, **k),
            img('s-way-ok.svg', 137, y + 7, 46, 46, anim='pop', dur=.5, delay=.75, **k),
            T(196, y + 6, 296, 50, '실기평가만 본다', 36, '#FFFFFF', 800, lh=1.36, ls=-0.03, anim='fade', dur=.4, delay=.75, **k),
            S(472, y, 280, h, 'rgba(11,17,33,.55)', shape='round', radius=30, stroke='rgba(255,255,255,.38)', sw=2, anim='fade', dur=.4, delay=1.25, **k),
            img('s-way-no.svg', 479, y + 7, 46, 46, anim='pop', dur=.5, delay=1.4, **k),
            T(540, y + 8, 226, 48, '<span style="color:#C3CCDB">면접평가</span>\u00a0 없음', 34, '#FFFFFF', 800, lh=1.36, ls=-0.03, anim='fade', dur=.4, delay=1.4, **k),
            S(536, y + 30, 124, 3, '#FF9A4D', shape='rect', radius=0, anim='wipe', dur=.5, delay=1.95, **k)]


for _s in SL:
    if _s['id'] == 'who':
        i6 = next(i for i, e6 in enumerate(_s["els"]) if e6.get("step") == 4); _s["els"][i6:i6] = way6()
# 해 질 녘(2026-12-25 사용자 결정): 현장 그림을 저녁 판으로 바꾼다. -e = 3차 보완 판(전기차 · 임시의료소까지 심은 것, cut/r3_bake.py), 없으면 -d(cut/dusk.py). 평가실 · 상황실은 실내라 그대로
REN = {'request-nw': 'request2-nw', 'handover': 'handover2', 'handover-n': 'handover2-n', 'qa': 'evalroom3'}
for _s in SL:
    for _e in _s['els']:
        m = re.match(r'media/firstin-g-(.+)\.(jpg|png)$', str(_e.get('src', '')))
        if not m or m.group(1).endswith(('-d', '-e', '-h', '-i')): continue
        n = REN.get(m.group(1), m.group(1))
        for sf in (('',) if n in ('evalroom2', 'evalroom3', 'control2') else ('-i', '-h', '-e', '-d', '')):
            q = 'media/firstin-g-%s%s.%s' % (n, sf, m.group(2))
            if os.path.exists(os.path.join(ROOT, 'taestep', q)): break
        else: print('그림 없음', _s['id'], n)
        _e['src'] = q
# 4차 보완(2026-12-26 사용자 요청): 그림에 그려져 있던 멈춘 불 · 연기를 지운 판(-c, cut/r4_clean.py)으로 바꾸고, 창에 딱 맞춘 움직이는 불 + 두껍고 긴 연기(cut/r4_fx.py)만 남긴다
def fire_c(e):
    m = re.match(r'media/firstin-g-(.+)\.jpg$', str(e.get('src', '')))
    if not m or not os.path.exists(os.path.join(ROOT, 'taestep/media/firstin-g-%s-c.jpg' % m.group(1))): return
    n = m.group(1); e['src'] = 'media/firstin-g-%s-c.jpg' % n; fx = [f for f in e.get('fx') or [] if f['t'] not in ('flame', 'smoke')]
    if n == 'cutz2-n-h': q = lambda x, y: (x / 26.60, y / 13.60); w = lambda v: v / 26.60; fire, plume = None, None
    if n == 'front-d': q = lambda x, y: (x / 19.2, y / 10.8); w = lambda v: v / 19.2; fire, plume = (1250, 386, 180), (1500, 335, 520)
    elif n == 'cutz2-n-h': pass
    else:
        fire, plume = (1245, 494, 170), (1455, 450, 470)
        if '-n-' in n: q = lambda x, y: ((x - NBOX[0]) / NBOX[2] * 100, (y - NBOX[1]) / NBOX[3] * 100); w = lambda v: v / NBOX[2] * 100
        elif '-nw-' in n: q = lambda x, y: ((x - NWBOX[0]) / NWBOX[2] * 100, (y - NWBOX[1]) / NWBOX[3] * 100); w = lambda v: v / NWBOX[2] * 100
        elif '-w-f-' in n: q = lambda x, y: ((x * .683 - 79) / 19.2, (y * .683 + 87) / 10.8); w = lambda v: v * .683 / 19.2
        else: q = lambda x, y: (x / 19.2, y / 10.8); w = lambda v: v / 19.2
    add = []; F = lambda src, x, y, v, a=1: {'t': 'flame', 'x': round(q(x, y)[0], 2), 'y': round(q(x, y)[1], 2), 'r': round(w(v), 2), 'a': a, 'src': 'media/firstin-s-%s.webp' % src}
    if 'rescue' in n: e['fx'] = [f for f in fx if f['t'] != 'embers' and not (f['t'] == 'glow' and f.get('c') == 'fire')]; return      # 불을 끈 뒤의 장면
    if fire:
        if not any(f['t'] == 'glow' and f.get('c') == 'fire' for f in fx): add += [{'t': 'glow', 'x': round(q(fire[0], 0)[0], 2), 'y': round(q(0, fire[1] - 55)[1], 2), 'r': round(w(150), 2), 'c': 'fire', 'a': .55, 's': 1.1, 'd': 0}]
        add += [F('plume', *plume, .96), F('winfire2f' if n == 'front-d' else 'winfire2', *fire)]
    else: add += [F('smokev', 975, 598, 166, .85), F('smokev', 1110, 586, 152, .75), F('roomfire', 935, 618, 330)]
    if fire:
        for f in fx:      # 불티는 연기를 따라 오른다(4층 구조대상자 얼굴 위로 지나가던 것)
            if f['t'] == 'embers': f['x'] = round(q(fire[0] + (150 if n == 'front-d' else 130), 0)[0], 2)
    e['fx'] = add[:1] + fx + add[1:]


for _s in SL:
    for _e in _s['els']: fire_c(_e)
# 잘라 확대한 그림(해설 장 · 7장 · 15장): 불 · 연기 · 경광등 자리는 원래 그림 % 라서, 화면에 보이는 자리로 옮긴다(엉뚱한 곳에 불꽃이 떠 있던 것)
for _s in SL:
    for _e in _s['els']:
        if not (_e.get('fx') and _e.get('fit') == 'cover' and '/firstin-g-' in _e.get('src', '')): continue
        W, H, z, qx, qy = _e['w'], _e['h'], _e.get('zoom', 1), _e['px'] / 100, _e['py'] / 100
        gw, gh = (3130, 1765) if '-nw-' in _e['src'] else (2660, 1360) if re.search(r'-n(-[dehic])*\.jpg$', _e['src']) else (2660, 1350) if 'enroute3' in _e['src'] else (1920, 1080)
        sc = max(W / gw, H / gh); iw, ih = gw * sc, gh * sc
        if z == 1 and abs(iw - W) < 1 and abs(ih - H) < 1: continue
        out = []
        for f in _e['fx']:
            x = ((W - iw) * qx + f['x'] / 100 * iw - qx * W) * z + qx * W; y = ((H - ih) * qy + f['y'] / 100 * ih - qy * H) * z + qy * H; r = f['r'] / 100 * iw * z
            if x + r < 0 or x - r > W or y + r < 0 or y - r > H * 1.05: continue
            g = dict(f, x=round(x / W * 100, 1), y=round(y / H * 100, 1), r=round(r / W * 100, 1))
            if -20 <= g['x'] <= 120 and -20 <= g['y'] <= 120 and (g['r'] <= 120): out.append(g)
        _e['fx'] = out
# 동네 전체에서 다가가는 첫 장면(22 · 26 · 43장): 그림 바깥이 하얗게 비치지 않게 저녁 색을 깔아 둔다
for _s in SL:
    if _s['id'].startswith('sc-') and any(str(_e.get('src', '')).endswith(('-w-f-e.jpg', '-w-f-h.jpg', '-w-f-i.jpg', '-w-f-h-c.jpg', '-w-f-i-c.jpg')) for _e in _s['els']): _s['els'].insert(0, S(0, 0, 1920, 1080, '#3A3753', shape='rect', radius=0, anim='none'))
# 단면 장면은 건물 아래쪽을 다시 그린 판으로(2026-12-26 사용자 지적: 건물과 차 사이에 잘린 대원)
for _s in SL:
    for _e in _s['els']:
        if str(_e.get('src', '')).endswith('-c.jpg') and os.path.exists(os.path.join(ROOT, 'taestep', _e['src'][:-6] + '-c2.jpg')): _e['src'] = _e['src'][:-6] + '-c2.jpg'      # 그을음을 넣고 창턱을 맞춘 판(cut/r5_fire.py)
        if _e.get('src') == 'media/firstin-g-rescue-n-i-c2.jpg': _e['src'] = 'media/firstin-g-rescue-n-i-c5.jpg'      # 탄 창문을 제대로 그린 판(cut/r6_fix.py)
        if _e.get('src') == 'media/firstin-g-front-d-c2.jpg': _e['src'] = 'media/firstin-g-front-d-c3.jpg'      # 그려진 지휘관을 지운 판(cut/r7_cover.py)
# 41쪽에서 구조가 끝났으므로 그 뒤 장에는 창가 · 옥상 · 모니터 속 구조대상자가 없다(2026-12-26 사용자 요청, cut/r11_empty.py · r3_view360.py empty)
for _s in SL:
    if _s['id'] in ('div4', 'sc-radio', 'ex-radio', 'sc-handover', 'ex-handover'):
        for _e in _s['els']:
            _x = str(_e.get('src', ''))
            if _x.startswith('media/firstin-g-') and _x.endswith('-i-c2.jpg'): _e['src'] = _x.replace('-c2.jpg', '-c5.jpg'); _e['fx'] = [f for f in _e.get('fx') or [] if f['t'] not in ('flame', 'embers') and f.get('c') != 'fire']      # 불도 꺼졌다(cut/r12_out.py)
            if _x in ('media/firstin-s-lit-cmd.webp', 'media/firstin-s-lit-entry.webp', 'media/firstin-s-lit-hand.webp'): _e['src'] = _x.replace('.webp', '2.webp')
            if _x == 'media/firstin-s-cone-gnd.webp': _e['src'] = 'media/firstin-s-cone-out.webp'
            if _x == 'media/firstin-s-monl.webp': _e['src'] = 'media/firstin-s-monl3.webp'
for _s in SL:
    for _e in _s['els']:
        if _s['id'] == 'sc-safety' and _e.get('src') == 'media/firstin-s-cone-gnd.webp' and _e.get('step') == 3: _e['src'] = 'media/firstin-s-cone-out.webp'
for _s in SL:      # 43~47쪽 노트도 불 꺼진 그림에 맞춘다
    if _s['id'] in ('div4', 'sc-radio', 'sc-handover'):
        _s['notes'] = _s['notes'].replace('그림 속 불 · 연기 · 경광등 자리에', '불은 43쪽에서 꺼졌으므로 3층 창과 벽에 그을음만 남아 있다. 경광등 자리에').replace(' 불 · 연기는 모션 레퍼런스의 AI 영상에서 옮겼다.', ' 불은 43쪽에서 꺼졌으므로 3층 창과 벽에 그을음만 남아 있다.')
# 길 · 인도를 바로잡은 새 그림(2026-12-26 사용자 요청, cut/r13_road.py · r14_legs.py)
import os as _os
for _s in SL:
    for _e in _s['els']:
        _x = str(_e.get('src', ''))
        if _x.startswith('media/firstin-s-lit-') and _os.path.exists('taestep/' + _x.replace('.webp', '-r.webp')): _e['src'] = _x.replace('.webp', '-r.webp')
        if _x.startswith('media/firstin-g-'):
            for _a, _b in (('-c2.jpg', '-c8.jpg'), ('-c2.jpg', '-c6.jpg'), ('-c3.jpg', '-c7.jpg'), ('-c5.jpg', '-c7.jpg')):
                if _x.endswith(_a) and _os.path.exists('taestep/' + _x.replace(_a, _b)): _e['src'] = _x.replace(_a, _b); break
# 맨 앞 오프닝(2026-12-25 사용자 지시 「첫 스타트로 넣어줘」): 센터 오프닝 영상(장비 홀로그램 없는 판 · 음악 있음). 영상 위 투명한 판 = 화면을 눌러도 다음 장으로 넘어가게
SL.insert(0, slide('opening', [
    {'id': 'opvid', 'type': 'embed', 'x': 0, 'y': 0, 'w': 1920, 'h': 1080, 'url': 'media/mbrief/opening-icc-action-j.mp4', 'poster': 'media/mbrief/poster-icc-action-j.jpg', 'autoplay': False, 'playStep': 1, 'controls': False, 'radius': 0, 'anim': 'none'},
    dict(S(0, 0, 1920, 1080, 'rgba(0,0,0,0)', shape='rect', radius=0, anim='none'), id='opcover'),
    dict(S(0, 0, 8, 8, 'rgba(0,0,0,0)', shape='rect', radius=0, anim='none', step=1), id='opgo')],
    '[시간] 11.5초 · 클릭 1번(120분에는 넣지 않음)\n지휘역량강화센터 오프닝 영상 — 처음에는 완성된 마지막 장면(지휘관 · 센터 로고)이 멈춘 화면으로 떠 있고, (클릭) 하면 음악과 함께 처음부터 재생되어 같은 장면에서 멈춘다. 한 번 더 다음으로 넘기면 표지가 나온다. 발표 전에 컴퓨터 · 강의실 스피커 소리 크기를 확인한다. 소리 크기는 발표 막대의 [소리]로 조절한다. 다시 보려면 이전(←)을 누른 뒤 다시 다음을 누른다.\n[출처] 영상 = 교육용 연출 장면(코덱스로 그린 미니어처 그림 + 계산으로 만든 불길 · 효과음, 음악은 공개 악기 음원 MuseScore General SoundFont(MIT)로 연주). 영문 이름 표기는 공식 명칭인지 확인 필요.', section='도입', bg={'fill': '#0B0B0C', 'off': True}))
# 결론 띠(2026-12-26 사용자 요청 「맨아래 주황색 박스 · 전체 페이지」): 모션 · 효과 레퍼런스 61장 「결론 띠 레시피」 + 17장 형광펜 + 테두리 빛(trace)을 합친 자막 판 — 핵심 낱말 하나만 칠한다
KEYW = {'ask': '현장 순서대로', 'who': '그 시간을 지휘하는 사람', 'stage3': '70점', 'time30': '지표 12개', 'practice': '내 말로', 'how': '말과 행동으로', 'pass': '주요행동지표 하나', 'four': '4개는 합격 조건', 'bar100': '대응활동 49점', 'table13': '별표 넷', 'star4': '하나라도', 'tier': '50점',
        'ex-enroute': '이미 시작', 'ex-declare': '내가 지휘한다', 'ex-sizeup': '방면으로', 'ex-strategy': '상황이 바뀌면 바꾼다', 'ex-priority': '순서가 곧 판단', 'ex-deploy': '구역을 나누고', 'ex-assign': '누가 · 어디서 · 무엇을', 'ex-request': '빠를수록', 'ex-risk': '보이면 막는다',
        'ex-safety': '미리 정해 둔 절차', 'ex-radio': '되받아 확인', 'ex-handover': '넘겨줄 때까지', 'ex-qa': '확인되지 않은 역량', 'flow': '현장에서 일어나는 순서', 'goals': '무전 말하기 연습 · 확인 문제', 'quiz': '오늘 더 볼 곳', 'keep3': '과반수 최저점 없이'}
for _s in SL:
    hit = [e for e in _s['els'] if e['type'] == 'shape' and e['y'] >= (720 if _s['id'] == 'pass' else 880) and e['w'] >= 700 and e['h'] in (84, 110) and str(e.get('fill', '')).upper() == OR.upper() and e.get('html')]
    if not hit: continue
    e = hit[-1]; i = _s['els'].index(e); h = e['html']; k = KEYW.get(_s['id'])
    if not k or k not in h: print('결론 띠 핵심 낱말 확인', _s['id'], h); k = None
    star = h.startswith('★ '); h = h[2:] if star else h
    if k: h = h.replace(k, '<span style="color:#FFA45C">%s</span>' % k, 1)
    x, y, w, hh, st = e['x'], e['y'], e['w'], e['h'], e.get('step', 0); lab = '★ 핵심' if star else '핵심'; lw = 164 if star else 132
    c = dict(step=st)
    _s['els'][i:i + 1] = [
        S(x, y, w, hh, 'rgba(10,17,38,.95)', shape='round', radius=10, stroke='rgba(255,164,92,.42)', sw=1.5, anim='wipe', dur=.6, idle='trace', idleC='255,164,92', idleA=.55, idleP=6, **c),
        S(x, y, lw, hh, OR, lab, 32, '#FFFFFF', shape='round', radius=10, anim='left', dur=.4, **c),
        T(x + lw + 28, y, w - lw - 52, hh, h, e['fs'] + (2 if hh == 84 else 0), '#FFFFFF', 800, lh=1.36, anim='mask', dur=.6, delay=.25, **c)]
    _s['els'][i + 2]['valign'] = 'middle'
# 옥상 구조대상자가 보이는 판(-g)을 쓴다 — 2026-12-29 사용자 결정(22 · 26쪽 그림에 나오게). 사람 없는 판은 -h · orbit-l · orbit-j · dx-size-c
# 25쪽 클릭 2 = 화면 전체로 드론 360도 회전(2026-12-26 사용자 요청): A 앞에서 시작해 시계 방향으로 B · C · D 를 돌고 A 로 돌아온다. 방면 글자 · 자막 · 나침반은 영상에 들어 있다
for _s in SL:
    if _s['id'] != 'sc-sizeup': continue
    # 끌면 건물이 도는 영상(orbit = 10도마다의 영상 시각, orbpath.py 의 비행 길에서 계산)
    import importlib.util as _iu; _sp = _iu.spec_from_file_location('orbpath', 'tools/firstin-deck/town/orbpath.py'); _op = _iu.module_from_spec(_sp); _sp.loader.exec_module(_op)
    def _inv(g, lo=0, hi=_op.TOTAL):
        for _ in range(40): lo, hi = ((lo + hi) / 2, hi) if _op.deg((lo + hi) / 2) < g else (lo, (lo + hi) / 2)
        return round(lo, 3)
    ORBT = [_inv(10 * q) for q in range(37)]
    _s['els'] += [img('v-orbit-g.jpg', 0, 0, 1920, 1080, vsrc='media/firstin-v-orbit-g.mp4', orbit=ORBT, orbitPack='media/firstin-orbit-g.bin', orbitFine='media/firstin-orbit-i.bin', orbitSmoke='media/firstin-s-orbitend-a.webp', loop=False, step=2, exit=3, anim='zoom', dur=.7), S(60, 56, 660, 78, 'rgba(10,17,38,.92)', '방면 지정 — 드론으로 한 바퀴', 36, '#FFFFFF', radius=10, rd='t', step=2, exit=3, anim='wipe', delay=.5), S(60, 56, 10, 78, OR, shape='rect', radius=0, step=2, exit=3, anim='fade', delay=.5)]
ids = [s['id'] for s in SL]
assert len(ids) == len(set(ids)), 'dup slide id'
# 깨진 뒷모습 조각과 등판 「119」만 있던 상황실 그림을 고친 판으로(2026-12-26 사용자 요청, tools/iso-ref/clean.py · evalback.py) — 판 비율 · 발 자리가 같아 주소만 바꾼다
FIXED = {'media/firstin-g-enroute3-d.jpg': 'media/firstin-g-enroute3-e.jpg', 'media/firstin-s-ffs3-d.png': 'media/iso/s-back-ff-cd.png', 'media/firstin-s-rb0-d.png': 'media/iso/s-back-rit-cd.png', 'media/firstin-s-cmdr2-d.png': 'media/firstin-s-cmdr-hd2-d.webp',
         'media/firstin-s-tank-c-dl.png': 'media/firstin-s-tank-e-dl.png', 'media/firstin-s-pump-c-dl.png': 'media/firstin-s-pump-e-dl.png', 'media/firstin-s-lz2-d.png': 'media/iso/s-lz-ed.png', 'media/firstin-g-control2.jpg': 'media/firstin-g-control3.jpg',
         'media/firstin-s-lz4-d.png': 'media/firstin-s-lz5-d.png', 'media/firstin-s-monl.webp': 'media/firstin-s-monl-d.webp', 'media/firstin-s-monl3.webp': 'media/firstin-s-monl3-d.webp'}
for _s in deck['slides']:
    for _e in _s['els']:
        if _e.get('src') in FIXED: _e['src'] = FIXED[_e['src']]
# 구급차 · 임시의료소를 새로 심은 그림 + 움직이는 고화질 지휘관(2026-12-26 사용자 요청 23 · 24쪽, cut/r16_med.py · r17_act.py)
CMDXY = (1368.0, 992.3, 197.7)      # 지휘관 그림의 바닥 가운데 x · y, 너비(-n- 그림 px)
def act_box(e):
    """선 지휘관 조각 → 무전하다 손으로 가리키는 움직이는 조각(같은 키 · 같은 발 자리)"""
    k = e['h'] / 635; e.update(src='media/firstin-s-cmdr-act2-d.webp', x=round(e['x'] - 65 * k, 1), y=round(e['y'] - 60 * k, 1), w=round(560 * k, 1), h=round(695 * k, 1), fit='fill')
for _i, _s in enumerate(deck['slides']):
    for _e in _s['els']:
        _m = re.match(r'media/firstin-g-(.+)-(c6|c7|c8)\.jpg$', str(_e.get('src', '')))
        if _m:
            _n = 'media/firstin-g-%s-%s.jpg' % (_m.group(1), {'c6': 'c9', 'c7': 'c10', 'c8': 'c9'}[_m.group(2)])
            if os.path.exists(os.path.join(ROOT, 'taestep', _n)): _e['src'] = _n
        if '/firstin-g-cmd-' in str(_e.get('src', '')):
            _f = '-w-f-' in _e['src']; _k = .683 * 1672 / 1920; gx, gy, gr = (CMDXY[0] * _k - 79 * 1672 / 1920, (CMDXY[1] - 5) * _k + 87 * 1672 / 1920, CMDXY[2] * _k) if _f else CMDXY; gw, gh = (1672, 941) if _f else (2660, 1360)
            x, y, r_ = gx / gw, gy / gh, gr / gw; W, H, z = _e['w'], _e['h'], _e.get('zoom') or 1
            if _e.get('fit') == 'cover': sc = max(W / gw, H / gh); iw, ih, qx, qy = gw * sc, gh * sc, _e['px'] / 100, _e['py'] / 100; x, y, r_ = (((W - iw) * qx + x * iw - qx * W) * z + qx * W) / W, (((H - ih) * qy + y * ih - qy * H) * z + qy * H) / H, r_ * iw * z / W
            if 0 < x < 1.05 and .1 < y < 1.2: _e['fx'] = (_e.get('fx') or []) + [{'t': 'flame', 'x': round(x * 100, 2), 'y': round(y * 100, 2), 'r': round(r_ * 100, 2), 'a': 1, 'src': 'media/firstin-s-cmdr-act2-d.webp'}]
        if _e.get('src') == 'media/firstin-s-cmdr-hd2-d.webp' and _s['id'] in ('sc-sizeup', 'div3', 'ex-request'): act_box(_e)      # 쪽 번호가 아니라 장 이름으로(장을 끼워 넣어도 밀리지 않게)
# 39쪽 돌발 뒤: 41쪽부터 B방면 골목의 전기차는 그을린 모습(cut/r20_ev.py burnt)
for _i, _s in enumerate(deck['slides']):
    if _i > next(j for j, q in enumerate(deck['slides']) if q['id'] == 'sc-risk'):
        for _e in _s['els']:
            _m = re.match(r'media/firstin-g-((?:entry|rescue|handover2|cmd)-n-i|cmd-w-f-i|cutz2-n-h)-(c6|c7|c9|c10)\.jpg$', str(_e.get('src', '')))
            _n = _m and 'media/firstin-g-%s-%s.jpg' % (_m.group(1), {'c9': 'c11', 'c6': 'c11', 'c10': 'c12', 'c7': 'c12'}[_m.group(2)])
            if _n and _s['id'] not in ('flow', 'keep3') and os.path.exists(os.path.join(ROOT, 'taestep', _n)): _e['src'] = _n
# 인계 장면의 지휘차를 앞으로 당긴 판(2026-12-27 사용자 요청, cut/r48_van.py)
for _s in deck['slides']:
    for _e in _s['els']:
        if 's-lit-hand2' in str(_e.get('src', '')): _e['src'] = 'media/firstin-s-lit-hand-v.webp'
        for _a, _b in (('c12', 'c13'), ('c10', 'c14')):
            if str(_e.get('src', '')).startswith('media/firstin-g-handover2-n-i-%s' % _a): _e['src'] = 'media/firstin-g-handover2-n-i-%sh.jpg' % _b
# 단면 속 네 집(2026-12-26 사용자 요청): c6 → c16, c11 → c17, c12 → c15(cut/r26_rooms.py)
for _s in deck['slides']:
    for _e in _s['els']:
        _m = re.match(r'(media/firstin-g-cutz2-n-h-)(c6|c11|c12)\.jpg$', str(_e.get('src', '')))
        if _m: _e['src'] = _m.group(1) + {'c6': 'c16', 'c11': 'c17', 'c12': 'c15'}[_m.group(2)] + '.jpg'
        if _e.get('src') == 'media/firstin-g-request2-nw-h-c9.jpg': _e['src'] = 'media/firstin-g-request3-nw-h-c9.jpg'      # 사다리차는 따로 달려 들어온다(cut/r28_keep.py)
# 20 → 21쪽(2026-12-26 사용자 요청 「뭔가 자연스럽지 않게 넘어가」): 도착한 마지막 화면이 그대로 이어져 해설 자리로 옮겨 간다 — 같은 id 의 그림 · 오른쪽 판 · 제목 · 표시가 이어 움직인다(장 넘김 morph).
# 배경 firstin-g-arrend-c.jpg = 도착 영상(firstin-v-follow-arr*.mp4)의 마지막 장. 영상을 바꾸면 다시 뽑고(ffmpeg -sseof -0.05 -i 영상 -frames:v 1 -q:v 3), 카드 뒤에 비치는 「물탱크차」 표시는 이름표 없는 원래 장면으로 덮는다
_A, _B = [next(q for q in deck['slides'] if q['id'] == n) for n in ('sc-enroute', 'ex-enroute')]
_z, _dx, _dy, _d20 = 1.06, -200, -64.8, -232
_arr = next(e for e in _A['els'] if 'follow-arr' in str(e.get('src'))); _arr['id'] = 'enr-pic'
_side = next(e for e in _A['els'] if e['type'] == 'shape' and e['x'] == 1456 and e['w'] == 464); _side['id'] = 'enr-side'
_ttl = lambda q: next(e for e in q['els'] if e['type'] == 'text' and '출동중 정보수집' in re.sub('<[^>]+>', ' ', str(e.get('html', ''))))
_ttl(_A)['id'] = _ttl(_B)['id'] = 'enr-title'
_tags = [e for e in _A['els'] if e.get('step') == _arr['step'] and (e.get('delay') or 0) >= 12 and e['x'] < 1400]; assert len(_tags) == 10, len(_tags); _A['els'] = [e for e in _A['els'] if not any(e is z for z in _tags)]; _w = [e for e in _A['els'] if e.get('step') == _arr['step'] and e['x'] == 1484 and e['y'] in (446, 662)]; assert len(_w) == 3; _A['els'] = [e for e in _A['els'] if not any(e is z for z in _w)] + _w      # 창 확대 그림은 오른쪽 판 위에
_new = [dict(_arr, src='media/firstin-v-arrloop-a.jpg', vsrc='media/firstin-v-arrloop-a.mp4', loop=True, x=_dx, y=_dy, w=round(1920 * _z, 1), h=round(1080 * _z, 1), anim='none', fx=[{'t': 'beacon', 'x': x, 'y': y, 'r': r_, 'c': c, 'a': a_, 's': 1, 'd': d} for x, y, d in ((15.5, 57.5, .62), (35.0, 61.0, .7), (72.2, 69.3, .66)) for r_, c, a_ in ((7, 'red', .8), (1.6, 'white', .9))])]
for k in ('step', 'loopAt', 'dur', 'delay', 'sfx', 'sfxVol', 'sfxDur'): _new[0].pop(k, None)
_tagn = []
for q, e in enumerate(_tags):
    e['id'] = 'enr-tag%d' % q; t = q % 5; ax_, ay_ = _tags[q - t]['x'] + 8, _tags[q - t]['y'] + 8      # 표시는 가리키는 점을 따라 옮긴다
    ln = 134 if q >= 5 else 48; mx, my = (ln if t >= 2 else 0), 0; e['w'] += ln if t == 1 else 0      # 점은 늘 그 창에, 글 판은 영상 안의 표시와 같은 거리에
    f = {k: v for k, v in e.items() if k not in ('step', 'delay', 'dur')}; f.update(anim='none', x=round(e['x'] + (ax_ - _d20) * _z + _dx - ax_ + mx, 1), y=round(e['y'] + ay_ * _z + _dy - ay_ + my, 1)); _tagn.append(f)
_old = _B['els']; _k = next(i for i, e in enumerate(_old) if e['type'] == 'image'); _sh = [e for e in _old if 'firstin-shade' in str(e.get('src'))]
for e in _sh: e.update(anim='fade', dur=.7, delay=.42 if 'right' in e['src'] else .1)
_rest = [e for i, e in enumerate(_old) if i > _k and e not in _sh]
_B['els'] = _old[:_k] + _new + _sh + [dict(_side, x=990, w=930, fill='#0B1121')] + _tagn + _rest; _B['tr'] = 'fade'      # 모핑은 큰 그림이 늘어나는 동안 불 · 경광등까지 다시 그려 심하게 끊겼다(2026-12-27 사용자 요청) — 겹치기로
# 휴대폰 세로 「읽기 보기」(play.js RD): 오른쪽 글 판이 있는 장은 그림 쪽만 크게(pv), 눈금 · 탑 안 숫자처럼 글로 읽으면 뜻이 없는 것은 뺀다(rd: 0)
deck['portrait'] = 'read'
_RD0 = dict(time30=lambda e: e['y'] == 572 and e['w'] == 120, bar100=lambda e: e['x'] < 1130 and 260 < e['y'] < 900 and e['w'] <= 200, agenda=lambda e: 700 < e['y'] < 900,
            stage3=lambda e: 200 < e['y'] < 650, **{'pass': lambda e: e.get('html') in ('0', '70', '100')}, four=lambda e: 415 < e['y'] < 900 and 430 < e['x'] < 1570 and e['w'] < 300, flow=lambda e: e['x'] < 1470 and e['y'] == 944, keep3=lambda e: e['y'] == 826 and e['w'] == 100)
for _s in SL:
    if any(e['type'] == 'text' and e['x'] >= 1470 and e['w'] < 400 and e['y'] < 90 for e in _s['els']) and _s['id'].startswith(('sc-', 'keep3', 'scenario', 'flow')): _s['pv'] = 1468
    _x = dict(flow=6, keep3=4).get(_s['id'])      # 이 클릭부터는 요약 판이 화면을 덮는다
    if _x: _s['pvx'] = _x
    for e in _s['els']:
        if e['type'] not in ('text', 'shape'): continue
        if _s['id'] in ('time30', 'bar100', 'tier') and e['type'] == 'text' and re.search('　·　|배점\\) · ', e['html']): e['rdh'] = re.sub('　·　|(?<=배점\\)) · |(?<=탑 하나 = 평가항목,) ', '<br>', e['html'])      # 휴대폰 세로 읽기 글에서만 항목마다 한 줄(발표 화면은 그대로)
        if _x and (e.get('step') or 0) < _x: e['rdx'] = _x
        if _s['id'] == 'how' and e['type'] == 'text' and e['x'] == 130: e['x'] = 126; e['w'] += 4      # 세로 읽기 글에서 번호가 설명이 아니라 제목에 붙게
        if _s['id'] == 'tier' and 240 < e['y'] < 1000: e['rk'] = e.get('step') or 0
        if _s['id'] == 'four' and 200 < e['y'] < 400: e['rk'] = -1
        if _s['id'] == 'keep3' and e.get('step') == 4 and e['y'] >= 640: e['rk'] = e['y'] + (300 if e['y'] < 800 and e['w'] == 518 else 0) - (60 if e['y'] > 900 else 0) + (200 if e['y'] > 900 else 0)
        if _s['id'] == 'sc-radio' and e.get('step') == 1 and e['x'] < 1470: e['rk'] = (1 if e['x'] > 700 else 2) + (2 if e['y'] in (max(q['y'] for q in _s['els'] if q['type'] == 'text' and q.get('step') == 1 and (q['x'] > 700) == (e['x'] > 700) and q['x'] < 1470),) else 0)
        if _s['id'] in _RD0 and _RD0[_s['id']](e) or _s['id'].startswith('div') and e['y'] >= 895: e['rd'] = 0
# 미니어처 움직임(2026-12-26 사용자 요청 「움직임을 좀 더 고급화」): 걷는 띠는 24컷(들것 20컷) + 발놀림을 나아간 거리에 묶고(gait), 차는 잔진동 · 정지 반동(car), 서 있는 사람은 숨쉬기(breathe)
_FINE = {'en12.webp': 24, 'en12-d.webp': 24, 're12.webp': 24, 're12-d.webp': 24, 'rerun12.webp': 24, 'aid12.webp': 24, 'carry8.webp': 20}
_LIVE = ('re12s', 'en12s', 'cmdr-hd2-d', 'cmdr2', 'roofman2', 'team', 'ffs', 'rb0', 'ff40', 'rs0', 'cm0', 'radiocrew')
WHEELS = {'side-pump-a.webp': [[.2706, .852, .07], [.7942, .852, .0725]], 'side-tank-a.webp': [[.1915, .838, .0645], [.3351, .838, .0645], [.8383, .838, .0645]], 'side-amb-a.webp': [[.1855, .857, .0755], [.811, .857, .0755]]}      # 바퀴 가운데(가로 · 세로 비율)와 반지름(폭의 비율)
_n = 0
for _s in SL:
    for e in _s['els']:
        _f = str(e.get('src', '')).split('firstin-s-')[-1] if e['type'] == 'image' else ''
        if _f in _FINE and e.get('sheet'): e.update(src=re.sub(r'(12|8)(?=(-d)?\.webp)', str(_FINE[_f]), e['src']), sheet=_FINE[_f], ease='walk', gait=1)
        if e.get('path') and (_f.endswith('-dl.png') or _f.startswith('side-')): e['car'] = 1
        if e.get('path') and _f in WHEELS: e['wheels'] = WHEELS[_f]
        if _f and (e.get('sheet') or _f.startswith(_LIVE)) and not e.get('idle') and not e.get('vanish'): _n += 1; e.update(idle='breathe', idleP=round(3.3 + _n * .37 % 1.3, 2), idleAt=round(_n * .77 % 2.1, 2))
# 공기용기는 은색(2026-12-26 사용자 지적 「공기용기가 검정은 없어」): 등에 멘 용기가 검정이던 조각을 은색 판으로(cut/r21_silver.py · r21_run.py). 원래 그림은 그대로 둔다
_SILVER = {'%s.webp' % n: '%s-v.webp' % n for n in ('en24', 'en24-d', 're24', 're24-d', 'rerun24', 'rescue-in2', 'retalk3', 'atkcrew')}
_SILVER.update({'en12s.webp': 'en24s-v.webp', 'en12s-d.webp': 'en24s-d-v.webp', 're12s.webp': 're24s-v.webp', 're12s-d.webp': 're24s-d-v.webp', 'team.png': 'team2.png', 'team-d.png': 'team-d2.png', 'lens-atk-b.webp': 'lens-atk-v.webp', 'lens-ladder.jpg': 'lens-ladder3.jpg'})
# 구조대원 헬멧 = 소방 레퍼런스 150쪽(2026-12-26 사용자 요청, cut/r23_helmet.py)
_SILVER.update({k: v.replace('-v.webp', '-h.webp') for k, v in _SILVER.items() if k.startswith(('re', 'rescue'))}); _SILVER['aid24.webp'] = 'aid24-h.webp'; _SILVER['en24-d.webp'] = 'en24-d-w.webp'      # 팔 사이 흰 틈을 메운 판(cut/r33_gap.py)
for _s in deck['slides']:
    for e in _s['els']:
        _f = str(e.get('src', '')).split('media/firstin-s-')[-1]
        if _f in _SILVER: e['src'] = 'media/firstin-s-' + _SILVER[_f]
# 시인성(2026-12-26 사용자 요청 「교안이니까 시인성 좋게」): ① 흰 글을 얹은 주황 · 파랑 판을 한 단계 진하게(대비 3.6 · 4.3 → 4.6 · 5.3) ② 개념 장의 작은 글(34 이하)을 제 자리 안에서 줄 수가 늘지 않는 만큼 키운다(최대 1.25배)
_DEEP = {'#E8590C': '#CC4A06', '#5C7CA8': '#4F6D98'}
def grow(sl):
    vis = lambda a, b: (a.get('step') or 0) < (b.get('exit') or 99) and (b.get('step') or 0) < (a.get('exit') or 99)
    tx = [e for e in sl['els'] if e['type'] in ('text', 'shape') and re.sub('<[^>]+>', '', str(e.get('html') or '')).strip() and e.get('fs')]
    def box(e, fs):
        L, ls = e.get('lh', 1.35), e.get('ls', 0) or 0; W = e['w'] - (16 if e['type'] == 'shape' else 0); n = lines_(e['html'], fs, W, ls, 'ExtraBold')
        w = min(W, max(tw_(q, fs, ls, 'ExtraBold') for q in re.split('<br>', e['html']))); h = n * fs * L; x = e['x'] + (0 if e.get('align', 'left') == 'left' else e['w'] - w if e['align'] == 'right' else (e['w'] - w) / 2)
        y = e['y'] + (e['h'] - h) / 2 if e['type'] == 'shape' else e['y']; return n, (x, y, x + w, y + h)
    hit = lambda a, b: a[0] < b[2] - 1 and b[0] < a[2] - 1 and a[1] < b[3] - 3 and b[1] < a[3] - 3
    for e in sorted(tx, key=lambda e: e['fs']):
        if e.pop('nogrow', 0) or e['fs'] > 34 or 'font-size' in e['html'] or 'data-count' in e['html']: continue
        n0, b0 = box(e, e['fs'])
        # 글이 놓인 판(가장 작은 도형) 밖으로 나가지 않게
        pn = [q for q in sl['els'] if q['type'] == 'shape' and q is not e and q['w'] > 60 and q['h'] >= 30 and q['x'] <= e['x'] + 6 and q['y'] <= b0[1] + 6 and q['x'] + q['w'] >= b0[2] - 6 and q['y'] + q['h'] >= b0[3] - 6 and vis(e, q)]
        pn = min(pn, key=lambda q: q['w'] * q['h']) if pn else None
        for fs in range(min(38, int(e['fs'] * 1.25)), int(e['fs']), -1):
            n, b = box(e, fs)
            if n > n0 or b[2] - b[0] > e['w'] - (14 if e['type'] == 'shape' else 0) or (e['type'] == 'shape' and b[3] - b[1] > e['h'] - 6): continue
            if pn and (b[3] > pn['y'] + pn['h'] - 8 or b[2] > pn['x'] + pn['w'] - 8): continue
            if any(q is not e and vis(e, q) and hit(b, box(q, q['fs'])[1]) and not hit(b0, box(q, q['fs'])[1]) for q in tx): continue
            if e['type'] == 'text' and b[3] - b[1] > e['h']: e['h'] = round(b[3] - b[1] + 2)
            e['fs'] = fs; break
def tidy(sl):
    for e in sl['els']:
        if sl['id'] == 'tier':      # 그림을 좁히고 글 칸을 넓힌다
            if e['type'] == 'image' and e['x'] == 1250: e.update(x=1430, w=394)
            if e['w'] == 1130: e['w'] = 1312
            if e['type'] == 'text' and e['w'] == 870: e.update(w=1060, ls=-.03, lh=1.32)
        if sl['id'] == 'table13' and e['type'] == 'text' and e['w'] == 232:
            e['w'] = 230; e['ls'] = -.045; e['lh'] = 1.2; f = next(q for q in (30, 29, 28, 27, 26, 25, 24) if lines_(e['html'], q, 230, -.045, 'Bold') <= (1 if q > 28 else 2)); n = lines_(e['html'], f, 230, -.045, 'Bold')
            e['y'] = round(e['y'] - 6 + (78 - n * f * 1.2) / 2, 1); e['h'] = round(n * f * 1.2 + 2); e['fs'] = f; e['nogrow'] = 1
        if sl['id'] == 'how' and e['type'] == 'text' and e['x'] == 130: e.update(w=720, y=e['y'] - 5, lh=1.3, ls=-.03)
        if e['type'] == 'text' and '쌓인 점수' in e['html']: e['nogrow'] = 1
        if sl['id'] == 'pass':
            if e['type'] == 'text' and e['x'] == 540: e['fs'] = 28; e['nogrow'] = 1; e['y'] -= 4
            if e['type'] == 'text' and e.get('lh') in (1.45, 1.5): e['lh'] = 1.36
            if e['type'] == 'text' and e['y'] == 732: e.update(y=742, h=128, lh=1.34, fs=31, nogrow=1)
            if e.get('fs') == 24: e['fs'] = 26; e['nogrow'] = 1
for _s in deck['slides']:
    if not _s['id'].startswith(('sc-', 'ex-', 'div', 'cover', 'break')): tidy(_s); grow(_s)
    for e in _s['els']:
        if e['type'] == 'shape' and e.get('fill') in _DEEP and e['h'] >= 24 and e['w'] >= 24: e['fill'] = _DEEP[e['fill']]
# 구조대원 공기용기의 뚫린 곳을 메운 조각(-f, tools/iso-ref/piecefix6.py)이 있으면 그것을 쓴다
for _s in deck['slides']:
    for _e in _s['els']:
        _f = re.sub(r'\.webp$', '-f.webp', str(_e.get('src', '')))
        if re.match(r'media/firstin-s-(re24-d-h|re24-h|re24s-h|rescue-in2-h|retalk3-h|rit-ladder)\.webp$', str(_e.get('src', ''))) and os.path.exists(os.path.join(ROOT, 'taestep', _f)): _e['src'] = _f
# 연기 속(건물 안)으로 들어가는 구조대원은 면체를 쓴다(2026-12-27 사용자 지시, cut/r37_mask.py)
for _s in deck['slides']:
    if _s['id'] in ('sc-priority', 'sc-safety'):
        for _e in _s['els']:
            if re.match(r'media/firstin-s-re24s?-h-f\.webp$', str(_e.get('src', ''))): _e['src'] = _e['src'].replace('-f.webp', '-f-m.webp')
# 그림 설명 글(alt · 화면 읽기 프로그램용): alt.json 의 장 이름(sid) · 그림 파일 · 클릭(· 같은 그림이 겹치면 순번)으로 짝을 맞춘다.
# 그림이 새 판(이름 끝만 바뀜)이면 넣되 알리고, 짝이 없으면 넣지 않고 알린다. 글은 alt.json 에서 고친다.
def _alts():
    fam = lambda f: re.sub(r'(-[a-z]{1,2}(\d+[a-z]?)?|\d+)+$', '', f.rsplit('.', 1)[0])
    key = lambda e: (os.path.basename(str(e.get('src', ''))), int(e.get('step') or 0)); n = 0
    R = json.load(open(os.path.join(HERE, 'alt.json'), encoding='utf-8')); own = {(r['장'], r['그림'], r['클릭']) for r in R}
    for r in R:
        im = [e for s in deck['slides'] if s['id'] == r['장'] for e in s['els'] if e['type'] == 'image']; k = r.get('순번', 0)
        c = [e for e in im if key(e) == (r['그림'], r['클릭'])]
        if len(c) <= k:
            c = [e for e in im if key(e)[1] == r['클릭'] and (r['장'], *key(e)) not in own and fam(key(e)[0]) == fam(r['그림'])]
            c.sort(key=lambda e: -len(os.path.commonprefix([key(e)[0], r['그림']])))      # 이름이 가장 비슷한 것부터
            if len(c) <= k: print('그림 설명 — 짝이 없어 넣지 않음:', r['장'], r['그림'], '클릭', r['클릭']); continue
            print('그림 설명 — 그림이 바뀜, 글이 맞는지 확인:', r['장'], r['그림'], '→', key(c[k])[0])
        c[k]['alt'] = r['설명']; n += 1
    print('그림 설명', n, '건')
_alts()
# 레퍼런스 헬멧으로 바꾼 판이 있으면 그것을 쓴다(cut/r36_helmets.py · 2026-12-27) — 배경(…h.jpg) · 불빛 조각(…-rh.webp) · 뒷모습 대원
def _helm(m):
    f = m.group(1); h = f.replace('.', 'h.'); return 'media/' + ('iso/s-crew-back-cd-h.png' if f == 'iso/s-back-ff-cd.png' else h if re.match(r'firstin-(g-|s-lit-)', f) and os.path.exists(os.path.join(ROOT, 'taestep/media', h)) else f)
_J = re.sub(r'media/((?:iso/)?[\w\-.]+\.(?:jpg|png|webp))', _helm, json.dumps(SL, ensure_ascii=False)); SL[:] = json.loads(_J); deck['slides'] = SL
next(q for q in SL if q['id'] == 'sc-declare')['autoSteps'] = [13, 10]      # 23쪽: 누르지 않아도 다음 효과가 저절로(play.js armStep)
for _q in SL: _q['els'] = arrows(_q['els'])
for _q in SL:      # 화살표로 나눈 핵심 띠: 세로 읽기에서 「핵심 · 앞 · 뒤」가 맨 끝에 이어지게
    _b = [e for e in _q['els'] if any(a['id'] == e['id'] + 'a' for a in _q['els'])]
    for e in _b:
        for z in _q['els']:
            if z['id'] == e['id'] + 'b': z['rk'] = 901
            elif z['y'] == e['y'] and z.get('step') == e.get('step') and z['x'] <= e['x']: z['rk'] = 900
    if _q['id'].startswith('ex-'):      # 해설 장: 왼쪽 「평가표 세부지표」를 설명 사이가 아니라 먼저 읽는다
        for z in _q['els']:
            if z.get('step') == 4 and (z.get('rk') or 0) < 900: z['rk'] = 900      # 핵심 띠는 맨 끝에
            if z['type'] in ('text', 'shape') and z['x'] < 700 and 480 < z['y'] < 890 and not z.get('step'): z.setdefault('rk', -1)
    if _q['id'] == 'stage3':
        for z in _q['els']:
            if '자격인증' == z.get('html', z.get('text', '')): z['rk'] = 800
# 지휘관 헬멧은 어느 쪽에서나 청록(18쪽 「보는 법」과 같게 · 2026-12-28, cut/r52_teal.py), 51쪽 평가실 바깥은 밤 배경색(cut/r53_evalnight.py) — 모든 처리가 끝난 뒤 주소만 바꾼다
TEAL = {'media/firstin-g-deploy-nw-h-c9h.jpg': 'media/firstin-g-deploy-nw-h-c9k.jpg', 'media/firstin-g-deploy2-nw-h-c9h.jpg': 'media/firstin-g-deploy2-nw-h-c9k.jpg', 'media/firstin-s-cmdr-act2-d.webp': 'media/firstin-s-cmdr-act3-d.webp', 'media/firstin-s-cmdr-hd2-d.webp': 'media/firstin-s-cmdr-hd3-d.webp', 'media/firstin-s-cmdr-listen3.webp': 'media/firstin-s-cmdr-listen4.webp', 'media/firstin-s-lens-atk-v.webp': 'media/firstin-s-lens-atk-w.webp',
        # 지휘팀장(상급지휘관)도 지휘관이라 청록 (2026-12-28 사용자 승인, cut/r54_chief.py)
        'media/firstin-g-handover2-n-i-c13h.jpg': 'media/firstin-g-handover2-n-i-c13t.jpg',
        'media/firstin-g-handover2-n-i-c14h.jpg': 'media/firstin-g-handover2-n-i-c14t.jpg',
        'media/firstin-g-handover2-i-c9h.jpg': 'media/firstin-g-handover2-i-c9t.jpg',
        'media/firstin-s-lit-hand-v.webp': 'media/firstin-s-lit-hand-w.webp',
        # 39쪽 상황실 · 43쪽 복식사다리 작은 그림의 흰 바탕을 밤 배경색으로 (2026-12-28, cut/r58_exscene.py)
        'media/firstin-g-control3.jpg': 'media/firstin-g-control3-nt.jpg', 'media/firstin-s-lens-ladder3.jpg': 'media/firstin-s-lens-ladder3-nt.jpg'}
for _q in deck['slides']:
    for z in _q['els']:
        z.update({q: TEAL[z[q]] for q in ('src', 'poster') if z.get(q) in TEAL})
        for f in z.get('fx') or []:
            if f.get('src') in TEAL: f['src'] = TEAL[f['src']]
        if _q['id'] in ('ex-qa', 'sc-qa', 'keep3', 'flow', 'agenda', 'time30', 'div5', 'goals') and z.get('src') == 'media/firstin-g-evalroom3.jpg': z['src'] = 'media/firstin-g-evalroom3-nt%s.jpg' % ('' if _q['id'] == 'ex-qa' else '2')
        if _q['id'] in ('sc-qa', 'keep3', 'flow') and z.get('fill') == '#CDD1FD': z['fill'] = '#0B1121'   # 50 · 52 · 53쪽 평가실 바깥도 밤 배경 (2026-12-28 사용자 요청)
# 가볍게 다시 구운 판(cut/r57_light.py · 2026-12-28 「렉 걸리지 않게」): …-l.webp 가 있으면 그것을 쓴다. 옥상 드론 360도 화면은 영상으로
def _light(o):
    if isinstance(o, dict):
        if str(o.get('src', '')) == 'media/firstin-s-view360-c.webp': o.update(src='media/firstin-v-view360-e.webp', vsrc='media/firstin-v-view360-e.mp4', loop=False)
        elif str(o.get('src', '')).endswith('.webp') and os.path.exists(os.path.join(ROOT, 'taestep', o['src'][:-5] + '-l.webp')): o['src'] = o['src'][:-5] + '-l.webp'
        for v in o.values(): _light(v)
    elif isinstance(o, list):
        for v in o: _light(v)
_light(deck['slides'])
for _q in deck['slides']:      # 9쪽: 전체 폭 영상 뒤에서 배경 확대 · 가려진 불이 계속 돌아 영상 장면의 3분의 1이 버려졌다(2026-12-31 사용자 「9페이지 렉걸리는 현상」) — 배경은 멈춘 그림으로
    if _q['id'] == 'stage3': [[_q['els'][0].pop(k, None) for k in ('kb', 'kbSpeed', 'kbAmt', 'fx')]]
import sys; sys.path.insert(0, os.path.join(ROOT, 'tools', 'cmdr-blue')); import blue as _blue; _blue.apply(deck['slides'])      # 지휘관 헬멧은 어느 쪽에서나 파랑(2026-12-28 사용자 지시 「위에 색상으로 통일」) — 위의 청록 이름도 여기서 파란 판으로 바뀐다
for _a, _b in json.load(open(os.path.join(ROOT, 'tools', 'firstin-deck', 'cut', 'lite.json'))).items(): deck['slides'] = json.loads(json.dumps(deck['slides'], ensure_ascii=False).replace('"media/%s"' % _a, '"media/%s"' % _b))      # 같은 그림의 가벼운 판(2026-12-28 사용자 요청 「41쪽 첫 장면 용량도 줄여줘」, cut/r56_lite.py)
_H5 = set(json.load(open(os.path.join(ROOT, 'tools', 'firstin-deck', 'cut', 'helm5', 'list.json')))); deck['slides'] = json.loads(re.sub(r'media/(firstin-[\w\-]+)(\.\w+)', lambda m: 'media/' + ({'firstin-s-dx-down-ga': 'firstin-s-dx-down-gb', 'firstin-s-dx-down-ta': 'firstin-s-dx-down-tb'}.get(m.group(1), m.group(1)) + m.group(2) if m.group(1) not in _H5 else m.group(1) + '-h5.webp'), json.dumps(deck['slides'], ensure_ascii=False)))      # 진압대원 헬멧을 실물 기준으로 바꾼 판(cut/helm5) · 29쪽 쓰러진 대원은 새 구조 장면
# 48쪽에서 마주 보게 바뀐 인수인계를 5 · 45 · 49 · 53쪽에도(5회차 2026-12-28, 그림은 cut/r66_meetall.py). 옛 판에는 상급지휘관이 등을 보이고, 뒤에 와 있어야 할 사다리차 · 후착대가 없었다
_bk = lambda x, y, r, d=0: dict(t='beacon', x=x, y=y, r=r, c='red', a=.7, s=1, d=d)
for _s in deck['slides']:
    for _e in _s['els']:
        _q = str(_e.get('src') or '')
        if 'firstin-g-handover2-' in _q:
            if _s['id'] == 'div4': _e['src'] = 'media/firstin-g-handover2-n-i-c13t-w.webp'
            elif _s['id'] == 'agenda': _e.update(src='media/firstin-g-meet-ag-b.webp', px=50, py=50, zoom=1); _e.pop('fx', None)
            elif _s['id'] == 'ex-handover': _e.update(src='media/firstin-g-ex-handover-b.webp', px=50, py=50, zoom=1, kbAmt=.12, fx=[_bk(50.8, 29.5, 15), _bk(50.8, 29.5, 5, .31)])
            elif _s['id'] == 'flow' and _e['w'] > 1000: _e.update(src='media/firstin-g-meet-b.webp', x=0, y=0, w=1920, h=1080, fx=[dict(_f, x=round((_f['x'] * 21.28 - 205) / 19.2, 1), y=round((_f['y'] * 10.88 - 4) / 10.8, 1)) for _f in _e.get('fx', []) if _f['t'] == 'smoke'] + [_bk(44.5, 66, 8), _bk(53.8, 52, 8, .31)])
            elif _s['id'] == 'flow': _e.update(src='media/firstin-g-meet-th-b.webp', px=50, py=50, zoom=1)
        if _s['id'] == 'ex-handover' and 's-dx-pair-s' in _q: _e['src'] = 'media/firstin-s-dx-pair-sc.webp'
        if _s['id'] in ('ex-assign', 'ex-priority') and _q.endswith(('dx-face-ta.webp', 'dx-crew-sa.webp')): _e['src'] = _q.replace('-ta.webp', '-tb.webp').replace('-sa.webp', '-sb.webp')      # 이름표 · 칸에 가려지거나 잘리던 것(cut/r87_labelroom.py)
        if _s['id'] == 'ex-deploy' and _q.endswith(('dx-door-ta.webp', 'dx-near-ta.webp')): _e['src'] = _q.replace('-ta.webp', '-tb.webp')      # ① · ② 표시를 넣은 판(cut/r72_zonepin.py, 8회차)
# 급수 수관은 밝은 조명 판보다 위에(2026-12-28 사용자 지적 「48쪽 수관이 끊어져 보인다」): 조명 판에 든 펌프차 그림이 수관 끝(흡수구 이음쇠)을 덮고 있었다. 수관 그림은 대원 · 나무 뒤로 지나가게 이미 파여 있다
for _s in deck['slides']:
    _e, _i = _s['els'], 0
    while _i < len(_e):
        _m = re.search(r's-sup7-([er])(-k)?\.webp', _e[_i].get('src') or ''); _i += 1
        if not _m: continue
        _j = [j for j in range(_i, min(len(_e), _i + 7)) if re.search(r's-lit-(?!roof)', _e[j].get('src') or '')]
        if not _j: continue
        _o, _l = _e[_i - 1], _e[_j[-1]]; _n = dict(_o, src=_o['src'].replace('sup7-' + _m[1], 'sup7-%sl' % _m[1]), id=_o['id'] + 'l', rd=0)      # 조명을 받아 밝아진 수관
        if _l.get('step') == _o.get('step'): _e.insert(_j[-1] + 1, _n); _e.pop(_i - 1); _i -= 1
        else:      # 조명이 나중에 켜지는 장: 켜질 때 밝은 수관이 함께 나타난다
            for _q in ('step', 'exit', 'delay', 'dur', 'anim'):
                _n.pop(_q, None)
                if _q in _l: _n[_q] = _l[_q]
            _e.insert(_j[-1] + 1, _n)
# 글씨를 대신하는 작은 그림은 「소방 그림 — 아이콘 50종」으로(2026-12-28 사용자 결정). 한 쪽의 그림이 모두 50종으로 대신되는 쪽만 바꾼다(그림체를 섞지 않는다) — 칸은 cut/r70_ictile.py
I50 = {'ex-enroute': '17s 47s 19s', 'ex-declare': '1s 15s 1t 21t 25t 18t 18s 21s 25s', 'ex-request': '25s 19s 25s', 'ex-radio': '25t 26t 25t 26t 24s', 'ex-qa': '16s 30s 19s 30s'}
for _q in deck['slides']:
    if _q['id'] in I50:
        _e = [e for e in _q['els'] if 's-dx-' in (e.get('src') or '') and not e.get('exit')]; _n = I50[_q['id']].split(); assert len(_e) == len(_n), (_q['id'], len(_e)); _w = {}
        for e, n in zip(_e, _n): assert re.search('-%sa(-u5)?[.]' % n[-1], e['src']), (_q['id'], e['src'], n); _o_ = e['src']; e['src'] = _w[_o_] = 'media/firstin-s-i50-%02d-%s%s.webp' % (int(n[:-1]), n[-1], 'b' if n[:-1] == '25' else 'a' if n[:-1] in ('1', '21') else 'n')
        for e in _q['els']:
            if e.get('exit') and re.search(r's-dx-.*-[st]a(-u5)?[.]', e.get('src') or ''): e['src'] = _w[e['src']]      # 큰 그림이 나오는 동안 비켰다 돌아오는 줄(52쪽)도 같은 아이콘으로
        if _q['id'] in ('ex-radio', 'ex-enroute'):
            for e in _q['els']:
                for a, n in (('s-radio-b.', 15), ('s-side-pump-a.', 1), ('s-side-tank-a.', 2), ('s-side-amb-a.', 6)):
                    if a in (e.get('src') or ''): e.update(src='media/tongje-n-radio-d.png' if n == 15 else 'media/iso/i50-%02d-a.webp' % n, fit='contain')
for _s in deck['slides']:      # 36쪽: 펌프실이 열리고 호스가 방수구에 물린 판(2026-12-29 사용자 요청, cut/r83_assign.py) · 37쪽 왼쪽 그림도 같은 장면으로
    for _e in _s['els']:
        for _a, _b in (('g-assign-nw-h-c9h-u', 'g-assign-nw-h-c10h-u'), ('g-ex-assign', 'g-ex-assign-b')):
            if re.search(_a + r'(-k)?[.]', _e.get('src') or '') and os.path.exists(os.path.join(ROOT, 'taestep/media/firstin-%s-k.webp' % _b)): _e['src'] = 'media/firstin-%s-k.webp' % _b
for _s in deck['slides']:      # 헬멧 앞 새매 = 공식 도안(2026-12-28 사용자 요청, cut/r74_emblem.py)
    for _e in _s['els']:
        if re.search(r's-key-(say|do)-u[.]', _e.get('src') or ''): _e['src'] = re.sub(r'(s-key-(?:say|do))-u[.]', r'\1-v.', _e['src'])
for _s in deck['slides']:
    if _s['id'] == 'pass': [e.update(rk=800) for e in _s['els'] if e.get('step') == 4]      # 휴대폰 세로 읽기: 핵심 띠는 맨 끝에
# 불 · 규모 · 구조대상자 칸: 확대해 흐렸던 정지 그림 → 고화질로 다시 그린 움직이는 장면(2026-12-28 사용자 요청 「AI 영상 효과처럼 움직이는 불꽃 연기」 · 「인명피해 화질 개선」, town/dxfire.py)
for _s in deck['slides']:
    for _e in _s['els']:
        _m = re.search(r'firstin-s-dx-(fire|size|vic)-(?:ia|jba)[.]webp', _e.get('src') or '')
        if _m and _e['type'] == 'image' and _e['w'] >= 200: _v = _m[1] + "-b"; _e.update(src='media/firstin-v-dx-%s.jpg' % _v, vsrc='media/firstin-v-dx-%s.mp4' % _v, fit='cover', **({'py': 100} if _m[1] == 'fire' and _e['w'] / _e['h'] > 1.55 else {}))      # fire-b = 2026-12-29 town/winfire3d.py, vic-b · size-b = 얼굴 겹침 없는 반복(town/vicloop.py). 넓은 칸은 창턱이 보이게 아래쪽을 보인다
# 오른쪽 판 그림에서 사람이 잘리던 두 칸은 보이는 자리를 옮긴다(2026-12-28 37쪽 지적 뒤 같은 문제를 찾아 고침): 39쪽 상황실 요원 머리, 33쪽 구조대상자
for _s in deck['slides']:
    for _e in _s['els']:
        if _e['type'] == 'image' and _e.get('x') == 1484 and _e.get('w') == 388:
            if 's-dx-ctl-la' in _e['src']: _e.update(px=50, py=12)
            if 'v-dx-size-' in _e['src']: _e.update(px=50, py=0)      # 26쪽: 옥상 구조대상자의 머리가 잘리지 않게(2026-12-29)
            if 's-dx-resc-ia' in _e['src']: _e.update(px=0, py=50)
for _s in deck['slides']:      # 불 난 창: 짙은 연기가 창 위쪽에서 뿜어 오르는 판(2026-12-30 사용자 요청, town/winfire*.py HEAVY=1). 이름표가 붙는 칸 · 세로로 긴 칸(22 · 35 · 37 · 49쪽, 「나머지 불도 맞추기」)은 물러난 구도(FAR=1)
    for _e in _s['els']:
        if 'v-dx-fire-b' in (_e.get('src') or ''):
            _v = 'smoke-a' if _s['id'] == 'sc-enroute' else 'smoke-far-a'; _e.update(src='media/firstin-v-dx-%s.jpg' % _v, vsrc='media/firstin-v-dx-%s.mp4' % _v, px=50 if _v == 'smoke-a' else 46, py=50 if _v == 'smoke-a' else 100)
        if 's-dx-fire-ta' in (_e.get('src') or ''): _e.update(src='media/firstin-s-dx-smoke-ta.webp')      # 큰 칸이 작은 칸으로 줄어들 때도 같은 불(37 · 49쪽)
# 번호 동그라미: 글자를 도형 한가운데에(2026-12-28 사용자 요청). 도형 안 글은 안쪽 여백 때문에 오른쪽으로 밀렸다 → 글을 따로 떼어 글꼴에서 잰 글자의 실제 한가운데를 동그라미 한가운데에 맞춘다
def center_marks(S_):
    from PIL import ImageFont
    f = ImageFont.truetype(os.path.join(ROOT, '.claude/skills/bookforge/assets/fonts/Pretendard-ExtraBold.ttf'), 1000); as_, de_ = f.getmetrics(); mark = re.compile(r'[0-9A-Z✓]{1,2}'); n = 0
    def at(t, fs, cx, cy):      # 글 칸의 자리: 줄 높이 1.2, 가운데 맞춤
        l, t0, r_, b = f.getbbox(t, anchor='ls') if t != '✓' else (0, -700, f.getlength(t), 0); adv = f.getlength(t); w = 160; h = fs * 1.2; base = h / 2 + (as_ - de_) / 2 * fs / 1000      # 글 칸 위에서 글줄까지
        return dict(x=round(cx - w / 2 - ((l + r_) / 2 - adv / 2) * fs / 1000, 1), y=round(cy - base - (t0 + b) / 2 * fs / 1000, 1), w=w, h=round(h, 1), lh=1.2, align='center', ls=0)
    for s in S_:
        new = []; small = [e for e in s['els'] if e['type'] == 'shape' and e.get('shape') in ('ellipse', 'round') and abs(e['w'] - e['h']) < 3 and 30 <= e['w'] <= 90]
        for e in s['els']:
            t = re.sub('<[^>]+>', '', e.get('html') or '').strip(); new.append(e)
            if not mark.fullmatch(t): continue
            if e in small:
                q = {k: v for k, v in e.items() if k in ('fs', 'color', 'weight', 'anim', 'delay', 'dur', 'step', 'exit', 'rd', 'rk')}; q.update(id=e['id'] + 'n', type='text', html=t, weight=800, nogrow=1, **at(t, e['fs'], e['x'] + e['w'] / 2, e['y'] + e['h'] / 2)); e['html'] = ''; new.append(q); n += 1
            elif e['type'] == 'text' and e.get('align') == 'center':
                g = [o for o in small if o.get('step') == e.get('step') and abs(o['x'] + o['w'] / 2 - e['x'] - e['w'] / 2) < 12 and abs(o['y'] + o['h'] / 2 - e['y'] - e['h'] / 2) < 16]
                if g: e.update(at(t, e['fs'], g[-1]['x'] + g[-1]['w'] / 2, g[-1]['y'] + g[-1]['h'] / 2)); n += 1
        s['els'] = new
    print('가운데 맞춘 번호', n)
center_marks(deck['slides'])
for _s in deck['slides']:      # 새 장 셋은 만든 순서 = 읽는 순서(휴대폰 세로 읽기 · 결론 띠는 맨 끝)
    if _s['id'] in ('goals', 'practice', 'quiz'):
        for _i, _e in enumerate(_s['els']): _e['rk'] = _i + 1
import fine as FINE; FINE.polish(deck['slides'])      # 마감 다듬기는 fine.py 한 곳에서(2026-12-29)
# 12쪽 왼쪽 판은 passcard.py 한 곳에서(2026-12-30 사용자 요청 — 지휘대장 10쪽과 같은 모양). 의료소 · 구급차는 「평가 뒤」 판이 나올 때 물러난다
import passcard
for _s in deck['slides']:
    if _s['id'] == 'pass':
        for _e in _s['els']:
            if 'tent4' in str(_e.get('src')) or 'amb4' in str(_e.get('src')): _e['exit'] = 4
        _i = next(i for i, e in enumerate(_s['els']) if e['y'] >= 200 and e.get('step')); _src = [e for e in _s['els'] if '출처' in str(e.get('html'))]
        _s['els'] = _s['els'][:_i] + passcard.build(4, '70점 이상이어도 <span style="color:#FFA45C">주요행동지표 하나</span>로 불합격') + _src
for _a, _b in json.load(open(os.path.join(ROOT, 'tools', 'firstin-deck', 'cut', 'lite.json'))).items():      # 지휘관 헬멧 새 판(-u5)은 뒤에서 넣은 그림에도 맨 끝에 한 번 더(2026-12-30 — 빠지면 일곱 곳이 옛 헬멧으로 되돌아간다)
    if '-u5.' in _b: deck['slides'] = json.loads(json.dumps(deck['slides'], ensure_ascii=False).replace('"media/%s"' % _a, '"media/%s"' % _b))
import simfire; deck['slides'] = simfire.apply(deck['slides'], ROOT)      # 불 · 연기는 simfire.py 한 곳에서(2026-12-30)
import notes as NOTES; NOTES.apply(deck['slides'])      # 노트 · 시간은 notes.py 한 곳에서(2026-12-28)
for _a, _b in json.load(open(os.path.join(ROOT, 'tools', 'firstin-deck', 'cut', 'helm_black.json'))).items(): deck['slides'] = json.loads(json.dumps(deck['slides'], ensure_ascii=False).replace('"media/%s"' % _a, '"media/%s"' % _b))      # 비스듬한 뒷모습 헬멧은 완전한 검정(-b8), 맨손은 검은 장갑(-gl) — 미니어처 레퍼런스와 같게(2026-12-31 사용자 요청, tools/iso-ref/helm_black.py · gloves_deck.py)
for _a, _b in json.load(open(os.path.join(ROOT, 'tools', 'firstin-deck', 'cut', 'logo_incheon.json'))).items(): deck['slides'] = json.loads(json.dumps(deck['slides'], ensure_ascii=False).replace('"media/%s"' % _a, '"media/%s"' % _b))      # 차량 앞문 인천소방 로고(2027-01-01 사용자 승인, tools/iso-ref/logo_incheon.py)
sys.path.insert(0, os.path.join(ROOT, 'tools', 'ktu')); import ktu; ktu.apply(deck['slides'])      # 로고 + KTU 서명(2027-01-02)
import under; under.apply(deck['slides'])      # 다 덮인 밑장은 내린다(2026-12-31)
import srcline; srcline.apply(deck['slides'])      # 화면 아래 출처: 문서 이름과 쪽수, 지휘대장과 같은 형식(2027-01-02)
json.dump(deck, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
tot = 0
for s in deck['slides']:
    t = s.get('time', '')
    tot += sum(float(a) * b for a, b in [(m[1], 1) for m in re.finditer(r'(\d+)분', t)] + [(m[1], 1 / 60) for m in re.finditer(r'(\d+)초', t)])
small = [(s['id'], e['fs']) for s in SL for e in s['els'] if e.get('fs') and e['fs'] < 24]
print(len(SL), '장 · 시간 합', round(tot, 2), '분 · 24 미만 글자', small)

# 목록
IDX = os.path.join(ROOT, 'taestep', 'decks', 'index.json')
ix = json.load(open(IDX, encoding='utf-8'))
item = {'id': NAME, 'title': deck['title'], 'subtitle': deck['subtitle'], 'audience': deck['audience'], 'minutes': 120, 'slides': len(SL), 'theme': 'paper', 'modified': now, 'folder': deck['folder']}
ix['items'] = [x for x in ix['items'] if x.get('id') != NAME] + [item]
json.dump(ix, open(IDX, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
