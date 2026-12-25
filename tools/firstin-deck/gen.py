# -*- coding: utf-8 -*-
"""「실기평가표 해설 (선착대장)」 TAESTEP 교안을 만든다.

    python3 tools/firstin-deck/gen.py

다시 돌리면 교안 파일을 새로 쓴다 — 웹 편집기에서 고친 내용이 사라지므로 돌리기 전에 사용자에게 묻는다.
근거: 선착대장 실기평가표 해설집 · 현장지휘관 자격인증 운영매뉴얼(개정안) · 현장지휘론(중앙소방학교).
"""
import json, math, os, datetime, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NAME = '실기평가표 해설 (선착대장)'
MOVE = True   # 미니어처 조각이 움직이는 장면(출동 · 도착)
OUT = os.path.join(ROOT, 'taestep', 'decks', NAME + '.json')

BG, INK, SUB, MUTE, LINE = '#F3F5F9', '#12233D', '#44546B', '#8791A3', '#D5DBE5'
OR, ORL, TEAL, RED, BLU, GRN, CARD = '#E8590C', '#FFF0E4', '#0B7A86', '#D9342B', '#1F5FBF', '#2B8A3E', '#FFFFFF'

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
    els = [T(96, 56, 1100, 40, kicker, 26, OR, 800, ls=0.04, anim='fade'),
           T(96, 98, 1500, 80, title, 54, INK, 800, lh=1.2, ls=-0.02, anim='flap'),
           S(96, 186, 72, 6, OR, shape='rect', radius=0, anim='wipe', delay=0.15)]
    if right:
        els.append(T(1324, 70, 500, 50, right, 28, SUB, 700, 'right', anim='fade'))
    return els


def lhead(kicker, title, name, city=False):
    """왼쪽 글 + 오른쪽 전면 현장 그림 장의 머리(제목은 왼쪽 780 폭 안에서 줄바꿈)"""
    return (bleed(name, (56, 32, 840, 1016)) if city else [plate(name, kb='zoom-in')]) + [
            T(96, 56, 780, 40, kicker, 26, OR, 800, ls=0.04, anim='fade'),
            T(96, 98, 780, 130, title, 46, INK, 800, lh=1.25, ls=-0.02, anim='flap'),
            S(96, 232, 72, 6, OR, shape='rect', radius=0, anim='wipe', delay=0.15)]


def ftag(x, y, text, col=None, w=260, **k):
    """전면 그림 위 꼬리표 — x · y = 그림 속 가리킬 곳(%)"""
    col = col or TEAL
    X, Y = 19.2 * x, 10.8 * y
    k.setdefault('anim', 'pop')
    return [S(X - w / 2, Y - 96, w, 50, col, text, 26, '#FFFFFF', radius=10, **k), S(X - 3, Y - 46, 6, 22, col, shape='rect', radius=0, **dict(k, anim='fade'))]


def lband(html, step, y, h=110):
    return S(96, y, 760, h, INK, html, 28, '#FFFFFF', radius=14, step=step, lh=1.4, anim='wipe')


def band(html, step, y=930):
    return S(96, y, 1728, 84, INK, html, 32, '#FFFFFF', radius=14, step=step, anim='wipe')


def src(html, y=1026):
    return T(96, y, 1728, 36, html, 24, MUTE, 500, anim='fade')


# ───────────────────────── 평가표 자료 ─────────────────────────
GROUPS = [(1, '출동중 상황관리', 7), (2, '지휘권 확립', 20), (3, '대응활동', 49), (4, '의사소통, 지휘권 이양', 14), (5, '질의응답', 10)]
CIRC = '①②③④⑤'
GCOL = ['#5C7CA8', '#0B7A86', '#E8590C', '#7A5AC2', '#55627A']

IND = [
    dict(g=1, n=1, name='출동중 정보수집 및 전파', pt=7, star=0, shot='enroute',
         sub=['정보수집(상황실, 지령서 등)', '구조대상자 및 위험요인 등 중요정보 전파'],
         caps=[('무전 예시', '"상황실, 펌프차 출동 중. 신고 내용, 구조대상자 여부, 건물 정보 추가 확인 바람."'),
               ('무전 예시', '"출동 각 대, 펌프차. 4층 빌라 3층 화재, 4층에 구조대상자 있음. 진입로 좁음 — 도착 순서대로 진입 바람."')],
         cards=[('단계마다 모을 정보가 다르다', '출동지령: 재난유형 · 규모 · 인명피해<br>출동 중: 신고자 추가정보 · 날씨 · 시간대 · 대상물 정보'),
                ('대상물 정보는 미리 본다', '119현장지원시스템 등으로 건물 정보를 확인하고, 모자란 것은 상황실에 다시 묻는다.'),
                ('중요정보는 모두에게', '구조대상자 · 위험요인은 함께 출동하는 대 전체가 알도록 무전으로 전파한다.')],
         band='도착하기 전에, 지휘는 이미 시작된다', src='현장지휘론 p.273~274 (선착대장이 출동단계별로 수집할 정보)',
         say='"사이렌이 울리는 순간부터 평가는 시작됩니다. 출동 중에 무엇을 묻고, 누구에게 알리는지를 봅니다."'),
    dict(g=2, n=1, name='지휘권 선언', pt=5, star=0, shot='declare',
         sub=['도착 즉시 지휘권 선언'],
         caps=[('무전 예시', '"상황실, 펌프차 현장 도착. 선착대장이 지휘권을 선언함. 지금부터 현장지휘는 선착대장이 맡음."')],
         cards=[('도착 즉시', '현장에 닿는 순간 도착 보고와 함께 지휘권을 선언한다. 늦어지면 지휘 공백이 생긴다.'),
                ('최초 상황보고와 한 묶음', '출동대 명칭 · 지휘권 장악 · 지휘관 신원 · 지휘소 위치를 함께 알린다.'),
                ('지휘 위치를 잡는다', '지휘권 확립 = 적절한 지휘 위치 + 지휘 선언.')],
         band='지휘권 선언 = "지금부터 내가 지휘한다"를 모두가 듣게 하는 것', src='현장지휘론 p.80 (1차 보고 내용) · p.197 (지휘권 확립) · p.272 (선착대장의 역할)',
         say='"차에서 내리면서 가장 먼저 할 말입니다. 누가 지휘하는지 모두가 알아야 다음 지시가 먹힙니다."'),
    dict(g=2, n=2, name='최초 상황평가 및 보고', pt=10, star=1, shot='sizeup',
         sub=['화재현장 주요요소 활용 상황평가', '방면 지정(A · B · C · D)', '지휘형태(고정, 이동, 전진)'],
         caps=[('무전 예시', '"상황실, 현장지휘. 4층 빌라 3층에서 화염 · 연기 분출, 4층 창가에 구조대상자 1명 확인. 인접 건물 연소 확대 우려."'),
               ('무전 예시', '"주출입구가 있는 도로 쪽을 A방면, 시계 방향으로 B · C · D방면으로 지정함."'),
               ('무전 예시', '"지휘형태는 고정지휘. 지휘 위치는 A · D방면이 함께 보이는 모서리."')],
         cards=[('화재현장 주요요소 8가지로 본다', '건물 · 용도 · 배치 · 구조대상자 · 화재 · 자원 · 대응활동 · 날씨'),
                ('방면을 지정한다', 'A · B · C · D — 모든 대가 같은 이름으로 위치를 말하게 한다.'),
                ('지휘형태를 알린다 — 고정지휘 우선', '고정 · 이동 · 전진(임무병행). 전진지휘로 3~4분 안에 해결되지 않으면 고정지휘로 바꾼다.')],
         band='주요요소로 보고, 방면으로 말하고, 지휘형태를 알린다', src='현장지휘론 p.278~281 (지휘형태) · p.286~287 (지휘소 위치) · p.299~301 (화재현장 주요요소)',
         say='"주요행동지표입니다. 본 것을 순서 있게 말하는지 봅니다. 주요요소 8가지를 다 외우라는 것이 아니라, 빠뜨리지 않는 틀로 쓰라는 것입니다."'),
    dict(g=2, n=3, name='상황평가에 따른 전략 결정', pt=5, star=0, shot='strategy',
         sub=['전략 결정(공격, 방어, 병행)', '상황변화에 따른 전환'],
         caps=[('무전 예시', '"전략은 공격. 펌프차 대원 2명, A방면 출입구로 3층 진입 — 인명검색과 화재 진압."'),
               ('판단 기준', '화세 확대 · 붕괴 징후 · 급수 제약 · 대원 위험이 보이면 방어전략으로 전환 — 대원 안전 확보와 상황 전파가 먼저.')],
         cards=[('전략을 정하고 선언한다', '공격 · 방어 · 병행 가운데 하나. 모든 대가 지금의 전략을 알아야 한다.'),
                ('공격 → 방어, 전환 신호 5가지', '화세 확대 · 붕괴 징후 · 연소 형태 급변 · 급수 제약 · 대원 위험 요인'),
                ('전환할 때 먼저 할 일', '대원 안전 확보와 상황 전파가 최우선. 내부 대원은 밖으로 철수, 낙오가 없게 관리한다.')],
         band='전략은 한 번 정하고 끝이 아니다 — 상황이 바뀌면 바꾼다', src='현장지휘론 p.303~304 (전략 선정 · 공격전략에서 방어전략으로 변경)',
         say='"공격인지 방어인지 말로 선언해야 점수가 됩니다. 그리고 바꿀 줄 아는지를 봅니다."'),
    dict(g=3, n=1, name='전술 우선순위 관리 및 대응', pt=10, star=1, shot='priority',
         sub=['전술 우선순위<br>(대원안전 – 인명구조 – 재산보호 – 사고안정화 – 환경보호)'],
         caps=[('무전 예시', '"진입은 2인 1조. 공기호흡기와 개인안전장비 확인 후 진입, 진입 인원 보고 바람."'),
               ('무전 예시', '"4층 구조대상자 구조가 최우선. 진입조는 3층 화점을 통제하면서 4층을 검색 바람."'),
               ('행동', '구조 뒤 3층 화점 진압 → 잔화 정리. 순서는 대원안전 → 인명구조 → 재산보호 → 사고안정화 → 환경보호.')],
         cards=[('우선순위 5가지', '대원안전 → 인명구조 → 재산보호 → 사고안정화 → 환경보호'),
                ('자원이 모자랄 때의 기준', '무엇을 먼저 할지 이 순서로 정한다. 대원안전은 언제나 맨 앞이다.'),
                ('관리한다 = 계속 확인한다', '대응이 우선순위대로 가고 있는지 보고, 어긋나면 조정한다.')],
         band='순서가 곧 판단이다 — 대원안전, 인명구조, 그다음이 불', src='현장지휘론 p.305~306 (전술 우선순위)',
         say='"주요행동지표입니다. 불부터 끄라고 지시하면 순서가 틀린 것입니다. 대원안전과 인명구조를 먼저 말하는지 봅니다."'),
    dict(g=3, n=2, name='소방력 배치 및 급수체계 운영', pt=7, star=0, shot='deploy',
         sub=['우선대응구역(발화층, 직상층) 배치', '소방력 배치 3단계<br>(위험구역 – 직전대기 – 자원대기소)', '대기단계(1 · 2단계) 지정',
              '1선 펌프, 중요 탱크 지정', '소방용수 점령 및 급수체계'],
         caps=[('행동', '소방력은 발화층(3층)과 직상층(4층)에 먼저 배치한다.'),
               ('행동', '① 위험구역 — 활동 중인 대 / ② 직전대기 — 다음 투입 대기 / ③ 자원대기소 — 추가로 도착하는 자원.'),
               ('무전 예시', '"현장지휘, 후착 펌프차. 현장 100 m 앞 도착, 임무 대기." — 대기 1단계.'),
               ('무전 예시', '"펌프차를 1선 펌프, 물탱크차를 중요 탱크로 지정함. 탱크는 1선 펌프에 급수 바람."'),
               ('무전 예시', '"펌프차 운전원, B방면 소화전 점령해 급수 확보 바람." — 물길: 소화전 · 중요 탱크 → 1선 펌프.')],
         cards=[('우선대응구역 → 3단계 배치', '발화층 · 직상층에 먼저. 그다음 위험구역 – 직전대기 – 자원대기소로 나눠 세운다.'),
                ('대기단계', '1단계: 현장 100여 m 앞에서 대 명칭 · 도착 위치를 보고하고 대기<br>2단계: 자원대기소에서 대기'),
                ('물길을 잇는다', '1선 펌프 · 중요 탱크 지정, 소방용수 점령.<br>방수량: 40 mm 약 300 ℓ/분 · 65 mm 약 600 ℓ/분 / 소화전 약 700~800 ℓ/분')],
         band='먼저 온 차가 다 들어가지 않는다 — 구역을 나누고 물길을 잇는다', src='현장지휘론 p.275~277 (임무대기) · p.290~293 (3단계 배치 · 차량 배치) · p.294~295 (소방용수)',
         say='"세부지표가 다섯 개로 가장 많은 지표입니다. 차를 어디에 세우고, 누가 기다리고, 물이 어디서 오는지를 말로 정리합니다."'),
    dict(g=3, n=3, name='출동대 임무 지시 및 진행상황 관리', pt=10, star=1, shot='assign',
         sub=['RECEO 기준 임무지시<br>(생명보호 – 외부확대방지 – 내부확대방지 – 화재진압 – 점검 · 조사)', '유효성 평가 및 조정'],
         caps=[('무전 예시', '"후착 펌프차, 현장지휘. D방면에 부서해 인접 건물 연소 확대 방지 바람." — 목표 · 위치 · 임무.'),
               ('무전 예시', '"후착 펌프차, D방면 방수 효과 보고 바람." → 효과 확인 뒤 1개 조를 직상층 확인으로 조정.')],
         cards=[('RECEO — 임무를 주는 순서', '생명보호 → 외부확대방지 → 내부확대방지 → 화재진압 → 점검 · 조사'),
                ('임무에는 네 가지를 담는다', '목표 · 위치 · 수행 임무 · 단위지휘관'),
                ('시키고 끝이 아니다', '지시한 임무가 효과가 있는지 평가하고, 없으면 조정한다.')],
         band='누가 · 어디서 · 무엇을 — 그리고 되고 있는지 확인한다', src='현장지휘론 p.44 · p.91 (RECEO) · p.275~277 (임무 부여)',
         say='"주요행동지표입니다. 지시만 하고 결과를 묻지 않으면 절반만 한 것입니다."'),
    dict(g=3, n=4, name='추가 자원(소방력 · 유관기관) 요청', pt=5, star=0, shot='request',
         sub=['추가 소방력 · 유관기관 요청', '필요 시 대응단계 발령 및 통제단 가동 건의'],
         caps=[('무전 예시', '"상황실, 현장지휘. 구조대상자 있음 — 구급대 · 구조대 · 사다리차 추가 요청. 전기 · 가스 차단 요청."'),
               ('무전 예시', '"연소 확대 우려, 현 소방력으로 부족함. 대응단계 발령과 통제단 가동을 건의함."')],
         cards=[('모자라면 일찍 요청한다', '추가 소방력 판단은 선착대장의 역할이다. 요청한 자원이 도착하기까지 시간이 걸린다.'),
                ('유관기관도 자원이다', '현장에 필요한 유관기관을 상황실을 통해 요청한다.'),
                ('단계 발령은 건의한다', '필요하면 대응단계 발령과 통제단 가동을 건의한다.')],
         band='요청은 빠를수록 좋다 — 판단의 근거를 붙여 말한다', src='현장지휘론 p.272 (선착대장의 역할 — 추가 소방력 판단)',
         say='"무엇이 모자란지, 왜 필요한지를 붙여 요청하는지 봅니다."'),
    dict(g=3, n=5, name='위험성 평가 및 조치', pt=7, star=0, shot='risk',
         sub=['지속적 위험성 평가(내부, 외부)', '진입 금지 명령권'],
         caps=[('행동', '드론을 띄워 건물을 한 바퀴 돌려 본다 — 지휘 위치에서 안 보이던 옥상에서 구조대상자 1명을 더 찾는다.'),
               ('행동', '외부 — 유리 · 외장재 낙하, 가스 배관 · 전선 / 내부 — 급격한 연소 확대 징후를 계속 살핀다.'),
               ('무전 예시', '"전 대원, 현장지휘. B방면과 A방면 출입구 왼쪽은 낙하물 위험 — 진입 금지. 복창 바람."')],
         cards=[('내부와 외부를 함께 본다', '내부: 급격한 연소 확대 · 붕괴 징후<br>외부: 낙하물 · 전기 · 가스'),
                ('한 번이 아니라 계속', '상황이 바뀔 때마다 다시 평가하고, 결과를 대원에게 알린다.'),
                ('진입 금지 명령권', '위험하다고 판단하면 진입을 금지한다. 지휘관의 권한이자 책임이다.')],
         band='위험은 찾는 사람에게만 보인다 — 보이면 막는다', src='현장지휘론 p.302 (위험도 판단)',
         say='"위험을 말로 짚고, 금지 명령까지 내리는지를 봅니다."'),
    dict(g=3, n=6, name='인명구조 적절성 및 대원 안전관리', pt=10, star=1, shot='safety',
         sub=['구조대상자 정보 공유 · 전파', '비상탈출로 확보 및 RIT 운영', '긴급탈출 절차'],
         caps=[('무전 예시', '"전 대, 현장지휘. 구조대상자 2명 — 4층 창가 1명, 옥상 1명. 4층은 진입조, 옥상은 사다리차로 구조."'),
               ('무전 예시', '"A방면 출입구를 비상탈출로로 확보. 2명은 신속동료구조팀(RIT)으로 출입구에 대기 바람."'),
               ('무전 예시', '"긴급탈출, 긴급탈출 …" (5회 반복) · 사이렌 5초 취명, 3초 간격 → 탈출 뒤 집결해 인원점검.')],
         cards=[('구조대상자 정보는 모든 대가 안다', '위치 · 인원 · 상태를 공유하고 전파한다.'),
                ('들어가기 전에 나올 길부터', '비상탈출로를 확보하고 신속동료구조팀(RIT)을 둔다.'),
                ('긴급탈출 절차', '"긴급탈출" 5회 반복 · 사이렌 5초 취명, 3초 간격.<br>1차 전파 뒤 2분 안에 2차 전파, 2차 뒤 5분 안에 인원점검.')],
         band='구조도, 탈출도 — 미리 정해 둔 절차대로', src='현장지휘론 p.313~314 (긴급탈출 절차)',
         say='"마지막 주요행동지표입니다. 돌발 상황이 여기서 자주 주어집니다. 긴급탈출 절차를 숫자까지 말할 수 있어야 합니다."'),
    dict(g=4, n=1, name='효율적 의사 소통 및 무전통제', pt=7, star=0, shot='radio',
         sub=['무선교신 원칙(간결, 명확) · 절차(호출 – 응답 – 송신 – 복창)', '무전 통제 및 불능 시 조치', '우선순위보고'],
         caps=[('무전 예시', '"진입조, 현장지휘." → "진입조." → "3층 화점 진압 후 4층 검색 바람." → "화점 진압 후 4층 검색, 수신."'),
               ('행동', '무전은 지휘관을 중심으로 통제한다. 불필요한 교신을 막고, 무전이 안 될 때의 전달 방법을 정해 둔다.'),
               ('무전 예시', '"현장지휘, 진입조 우선순위보고! 4층에서 구조대상자 1명 발견, 구조 중." — 다른 무전보다 먼저 받는다.')],
         cards=[('간결 · 명확, 그리고 네 박자', '호출 → 응답 → 송신 → 복창. 복창이 있어야 전달된 것이다.'),
                ('무전을 통제한다', '불필요한 교신을 막고, 무전 불능 시 조치를 정한다.'),
                ('우선순위보고는 끼어들 수 있다', '위험지역 대원의 긴급 보고는 일반 무전보다 먼저. 지휘선을 건너 지휘관에게 직접 보고한다.')],
         band='짧게 말하고, 되받아 확인하고, 급한 보고는 먼저 받는다', src='현장지휘론 p.81 · p.310~312 (무선통신) · p.313 (우선순위보고)',
         say='"지금까지의 모든 지표가 무전으로 드러납니다. 평가관은 무전 음성으로 행동을 관찰합니다."'),
    dict(g=4, n=2, name='지휘권 이양', pt=7, star=0, shot='handover',
         sub=['지휘권 이양 절차<br>(구조대상자, 화재상황, 대응 활동 및 추가 소방력 현황, 위험요소 등)'],
         caps=[('행동', '지휘팀장이 도착한다 — 선착대장은 도착 즉시 이양할 수 있게 준비한다.'),
               ('브리핑 예시', '"구조대상자 2명 — 4층 1명 구조 완료, 옥상 1명 사다리차로 구조 중 · 3층 진압 중 · 구급 · 구조 추가 요청 · B방면 낙하물 위험."'),
               ('무전 예시', '"전 대, 지휘팀장이 지휘권을 인수함. 지금부터 현장지휘는 지휘팀장." — 모든 대원에게 알린다.')],
         cards=[('이양의 3원칙', '가능한 대면으로 · 인수인계 브리핑을 하고 · 적절한 시점에 모든 구성원에게 알린다.'),
                ('브리핑에 담을 네 가지', '구조대상자 · 화재상황 · 대응활동 및 추가 소방력 현황 · 위험요소'),
                ('공백이 없게', '상급 지휘관이 도착하는 즉시 이양을 준비한다. 인수하지 않은 상급 지휘관은 지휘에 개입하지 않는다.')],
         band='넘겨줄 때까지가 선착대장의 지휘다', src='현장지휘론 p.199~200 (이양의 3원칙 · 지휘권 공백 방지) · p.201~203 (이양 5단계)',
         say='"잘 지휘하고도 넘겨줄 때 빠뜨리면 점수를 잃습니다. 네 가지를 순서대로 말합니다."'),
    dict(g=5, n=1, name='평가 전반에 관한 사항', pt=10, star=0, shot='qa',
         sub=['지휘통제절차 등 평가 전반에 관한 사항 질의'],
         caps=[],
         cards=[('무엇을 묻는가', '지휘통제절차 등 평가 전반에 관한 사항.'),
                ('왜 묻는가', '가상(VR) 현장지휘에서 확인하지 못한 역량을 질문으로 다시 평가한다(5분).'),
                ('어떻게 답하는가', '결론 먼저, 내가 그렇게 판단한 근거를 절차 용어로 짧게.')],
         band='하지 못한 것을 만회하는 마지막 5분 · 10점', src='현장지휘관 자격인증 운영매뉴얼(개정안) — 선착대장 자격인증 평가방법',
         say='"질의응답은 덤이 아니라 10점짜리 지표입니다. 현장지휘 때 빠뜨린 것을 여기서 다시 묻습니다."'),
]
assert sum(i['pt'] for i in IND) == 100 and len(IND) == 13 and sum(i['star'] for i in IND) == 4
for g, _, pt in GROUPS:
    assert sum(i['pt'] for i in IND if i['g'] == g) == pt
CLICKS = dict(enroute=2, declare=1, sizeup=3, strategy=2, priority=3, deploy=5, assign=2, request=2, risk=3, safety=3, radio=3, handover=3, qa=0)
for i in IND:
    assert len(i['caps']) == CLICKS[i['shot']], i['name']


def code(i):
    return '%s-%d' % (CIRC[i['g'] - 1], i['n'])


# ───────────────────────── 오른쪽 실기평가표 판 ─────────────────────────
def panel(cur):
    X, Wd = 1332, 556
    els = [S(X, 24, Wd, 1032, 'rgba(255,255,255,.97)', shape='round', radius=16, stroke=LINE, sw=2, anim='none'),
           T(X + 24, 40, 360, 40, '선착대장 실기평가표', 26, INK, 800, anim='none'),
           T(X + Wd - 184, 42, 160, 36, '100점 만점', 24, SUB, 600, 'right', anim='none')]
    y = 90
    ci = IND.index(cur)
    done = sum(i['pt'] for i in IND[:ci + 1])
    for g, gname, gpt in GROUPS:
        on = cur['g'] == g
        els.append(S(X + 12, y, Wd - 24, 40, '#E9EDF3' if not on else ORL, shape='round', radius=8, anim='none'))
        els.append(T(X + 24, y + 3, 400, 34, '%s %s' % (CIRC[g - 1], gname), 24, OR if on else INK, 800, anim='none'))
        els.append(T(X + Wd - 124, y + 3, 100, 34, '%d점' % gpt, 24, OR if on else SUB, 800, 'right', anim='none'))
        y += 44
        for k, i in enumerate(IND):
            if i['g'] != g: continue
            is_cur = i is cur
            past = k < ci
            col = '#FFFFFF' if is_cur else (INK if past else MUTE)
            if is_cur:
                els.append(S(X + 12, y, Wd - 24, 44, OR, shape='round', radius=8, anim='fade'))
            star = ('<span style="color:%s">★</span> ' % ('#FFE08A' if is_cur else OR)) if i['star'] else ''
            els.append(T(X + 28, y + 5, 446, 34, star + i['name'], 24, col, 800 if is_cur else (600 if past else 500), ls=-0.03, anim='none'))
            els.append(T(X + Wd - 96, y + 5, 72, 34, str(i['pt']), 24, col, 800 if is_cur else 600, 'right', anim='none'))
            y += 46
    y += 6
    els.append(T(X + 24, y, 300, 34, '<span style="color:%s">★</span> 주요행동지표 4개' % OR, 24, SUB, 600, anim='none'))
    els.append(T(X + Wd - 264, y, 240, 34, '여기까지 <b>%d점</b>' % done, 24, INK, 700, 'right', anim='none'))
    y += 44
    els.append(S(X + 24, y, Wd - 48, 14, '#E3E8EF', shape='round', radius=7, anim='none'))
    els.append(S(X + 24, y, max(14, round((Wd - 48) * done / 100)), 14, OR, shape='round', radius=7, anim='wipe'))
    return els


PX0, PSC, PY0 = -205, .8, 0
WMODE = False
WSC, WTX, WTY = .683, -79, 87      # 넓은 구도 판(-w) ↔ 예전 그림: 건물 기준으로 잰 배율 · 옮김(1920 기준)
WK, WX, WY = .9, -110, 45          # 넓은 구도 판을 장면 장에 놓는 배율 · 자리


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
NSET = ('after', 'cmd', 'cmd0', 'entry', 'street', 'arrive', 'deploy', 'assign', 'request', 'rescue', 'handover', 'cutz2')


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


def bleed(name, box):
    """전면 장: 주택가 배경 그림 + 글 뒤의 흰 받침(x, y, 너비, 높이)"""
    e = plate(name + '-n', kb='zoom-in'); bx = NBOX
    e.update(x=bx[0], y=bx[1], w=bx[2], h=bx[3], fit='fill'); e.pop('kb'); e.pop('kbSpeed'); e.pop('kbAmt')
    return [e, S(*box, 'rgba(255,255,255,.95)', shape='round', radius=16, stroke=LINE, sw=2, anim='fade')]


def ptag(x, y, text, col=TEAL, w=None, **k):
    """그림 속 대상 위에 다는 꼬리표(가운데 아래가 x · y 를 가리킨다)"""
    w = w or (len(text) * 27 + 40)
    cx, cy = pp(x, y)
    return [S(cx - w / 2, cy - 62, w, 46, col, text, 26, '#FFFFFF', radius=10, anim='pop', **k),
            S(cx - 3, cy - 16, 6, 16, col, shape='rect', radius=0, anim='fade', **k)]


def pdot(x, y, ch, col=INK, **k):
    cx, cy = pp(x, y)
    return [S(cx - 31, cy - 31, 62, 62, col, ch, 34, '#FFFFFF', shape='ellipse', radius=31, stroke='#FFFFFF', sw=4, anim='pop', **k)]


def plates(shot):
    """사용자가 만든 미니어처 그림으로 만드는 장면 — 같은 카메라의 그림을 겹쳐 넘겨 움직임을 만든다."""
    if shot == 'declare':
        return [splate('arrive'), splate('cmd', 1)] + ptag(69.7, 72, '현장지휘관', step=1) + ptag(55, 30, '지휘권 선언', OR, step=1, delay=.5)
    if shot == 'sizeup':
        e = [splate('cmd')] + ptag(69.7, 72, '현장지휘관')
        e += ptag(64.8, 37, '3층 화염 · 연기', '#C8452C', step=1, exit=2) + ptag(64.8, 25, '4층 구조대상자 1명', OR, step=1, exit=2, delay=.3)
        e += pdot(60.5, 68, 'A', step=2, exit=3) + pdot(49.5, 55, 'B', step=2, delay=.15, exit=3) + pdot(74, 20.5, 'C', step=2, delay=.3, exit=3) + pdot(83.4, 40, 'D', step=2, delay=.45, exit=3)
        cx, cy = pp(69.7, 88.5)
        e += [S(cx - 96, cy - 30, 192, 60, 'rgba(22,160,170,.22)', shape='ellipse', radius=30, stroke=TEAL, sw=4, anim='pop', step=3)]
        e += ptag(57, 80, '고정지휘 위치', TEAL, step=3, delay=.3)
        return e
    if shot == 'handover':
        e = [splate('entry'), splate('handover', 1)]
        e += ptag(92, 59, '지휘차 도착', TEAL, step=1, exit=2, delay=.6)
        e += ptag(80.3, 76, '대면 인수인계', OR, step=2, exit=3)
        e += ptag(80.3, 76, '지휘권 이양 알림', TEAL, step=3)
        return e
    if shot == 'qa':
        # 평가실(미니어처 레퍼런스의 XVR 실 그림 + 화면 두 개에 오늘의 빌라 화재 장면을 합성 — media/firstin-g-qa.jpg)
        return ([splate('qa', kb='zoom-in')] + ptag(51.8, 50, '나 — 선착대장', OR, delay=.5) + ptag(76, 53, '평가관', TEAL, delay=.8)
                + ptag(60, 20, '방금 지휘한 현장을 놓고 묻고 답한다', INK, delay=1.2))
    FIRE4, FIRE3, DOOR, CMD = (64.8, 25), (64.8, 38), (70.5, 62), (69.7, 72)
    if shot == 'enroute':
        return ([splate('enroute', kb='zoom-in')] + ptag(63, 66, '펌프차', step=1) + ptag(88, 45, '물탱크차', step=1, delay=.2)
                + ptag(74, 20, '현장 — 4층 빌라 3층 화재', '#C8452C', step=2))
    if shot == 'strategy':
        return ([splate('cmd'), splate('entry', 1)] + ptag(*CMD, '현장지휘관', exit=1) + ptag(*DOOR, '공격전략 — 3층 진입', OR, step=1, delay=.6, exit=2)
                + ptag(*FIRE3, '전환 신호 — 화세 확대 · 붕괴 징후', '#C8452C', step=2) + ptag(*DOOR, '방어 전환 = 대원 철수 먼저', INK, step=2, delay=.3))
    if shot == 'priority':
        return ([splate('entry')] + ptag(*DOOR, '① 대원안전 — 2인 1조', TEAL, step=1) + ptag(*FIRE4, '② 인명구조 — 4층', OR, step=2)
                + ptag(*FIRE3, '③ 화점 진압 — 3층', '#C8452C', step=3))
    if shot == 'deploy':
        cx, cy = pp(69, 76)
        return ([splate('entry')] + ptag(*FIRE3, '발화층(3층)', '#C8452C', step=1, exit=2) + ptag(*FIRE4, '직상층(4층)', OR, step=1, delay=.2, exit=2)
                + [S(cx - 330, cy - 120, 660, 240, 'rgba(200,69,44,.10)', shape='ellipse', radius=120, stroke='#C8452C', sw=4, dash=1, anim='pop', step=2, exit=4)]
                + ptag(60, 60, '① 위험구역', '#C8452C', step=2, exit=4) + ptag(78, 88, '② 직전대기', OR, step=2, delay=.2, exit=4)
                + ptag(90, 57, '③ 자원대기소', TEAL, step=2, delay=.4, exit=3) + ptag(89, 57, '후착 펌프차 — 대기 1단계', TEAL, step=3, exit=4)
                + ptag(87, 66, '1선 펌프', OR, step=4) + ptag(54, 60, '소화전 → 급수', TEAL, step=5))
    if shot == 'assign':
        return ([splate('entry')] + ptag(84, 40, 'D방면 — 연소 확대 방지', OR, step=1) + ptag(*FIRE4, '효과 확인 → 직상층 조정', TEAL, step=2))
    if shot == 'request':
        return ([splate('entry')] + ptag(89, 57, '구급 · 구조 추가 요청', TEAL, step=1) + ptag(54, 58, '전기 · 가스 차단', INK, step=1, delay=.3)
                + ptag(67, 22, '대응단계 발령 건의', '#C8452C', step=2))
    if shot == 'risk':
        cx, cy = pp(54, 74)
        return ([splate('entry')] + ptag(56, 42, '낙하물 — 유리 · 외장재', OR, step=1) + ptag(66, 36, '연소 확대 징후', '#C8452C', step=1, delay=.3, exit=2)
                + [S(cx - 150, cy - 70, 300, 140, 'rgba(200,69,44,.16)', shape='ellipse', radius=70, stroke='#C8452C', sw=4, dash=1, anim='pop', step=2)]
                + ptag(54, 68, '진입 금지', '#C8452C', step=2, delay=.3))
    if shot == 'safety':
        cx, cy = pp(79, 90)
        return ([splate('entry')] + ptag(*FIRE4, '구조대상자 1명', OR, step=1, exit=3) + ptag(*DOOR, '비상탈출로 · RIT 2명', TEAL, step=2, exit=3)
                + [S(cx - 130, cy - 44, 260, 88, 'rgba(22,160,170,.2)', shape='ellipse', radius=44, stroke=TEAL, sw=4, anim='pop', step=3)]
                + ptag(79, 84, '긴급탈출 → 집결 · 인원점검', '#C8452C', step=3, delay=.3))
    if shot == 'radio':
        return ([splate('cmd')] + ptag(*CMD, '현장지휘관') + ptag(70.5, 60, '지시 → 복창', TEAL, step=1, exit=2)
                + ptag(57, 82, '무전 통제 — 지휘관 중심', INK, step=2, exit=3) + ptag(*FIRE4, '우선순위보고 — 구조대상자 발견', '#C8452C', step=3))
    return [splate('cmd')]


PSHOT = ('enroute', 'declare', 'sizeup', 'strategy', 'priority', 'deploy', 'assign', 'request', 'risk', 'safety', 'radio', 'handover', 'qa')
EXPL = dict(enroute='enroute', declare='cmd', sizeup='cmd', strategy='entry', priority='entry', deploy='entry', assign='entry', request='entry', risk='entry', safety='entry', radio='cmd', handover='handover', qa='qa')



# ── 움직이는 조각(시안): 그림에서 오려 낸 차량 · 대원을 빈 거리 그림 위에서 길 따라 움직인다 ──
SPR = {'pump': (411, 319), 'tank': (391, 277), 'pump-b': (419, 278), 'tank-b': (428, 230), 'c1': (97, 175), 'c2': (100, 168), 'cmdr': (96, 207), 'cmdr2': (135, 264), 'van': (345, 221), 'flame': (248, 166), 'flame2': (248, 166), 'victim': (114, 104), 'ff3': (124, 166), 'ffs3': (124, 166), 'ff4': (124, 166), 'drone': (360, 175), 'pilot': (103, 260)}


SDUSK = ('cmdr', 'cmdr2', 'ff3', 'ffs3', 'ff4', 'pilot')   # 바깥에 서면 저녁 색 조각(-d), 불 켜진 단면 방 안(ff*, 작은 크기)이면 원래 색


SLAMP = {'pump-b': [(101, 45), (146, 74)], 'tank-b': [(90, 27), (143, 52)], 'van': [(142, 27), (177, 45)]}      # 경광등 양 끝(조각 그림 px)


def spr(name, cx, cy, frm=None, **k):
    """조각 하나. cx · cy = 그림(1920×1080) 안에서 멈출 자리(가운데), frm = 출발 자리 — 있으면 길 따라 움직인다."""
    sc = k.pop('sc', 1)
    w, h = SPR[name][0] * sc, SPR[name][1] * sc
    sx, sy = PX0 + cx * PSC, PY0 + cy * PSC
    e = {'id': _id('i'), 'type': 'image', 'x': round(sx - w * PSC / 2, 1), 'y': round(sy - h * PSC / 2, 1), 'w': round(w * PSC, 1), 'h': round(h * PSC, 1),
         'src': 'media/firstin-s-%s%s.png' % (name, '-d' if name in SDUSK and not (name.startswith('ff') and sc < 1) else ''), 'fit': 'contain', 'px': 50, 'py': 50, 'zoom': 1, 'mask': 'none', 'radius': 0, 'anim': 'none'}
    if frm:
        pts = frm if isinstance(frm, list) else [frm]
        e.update(anim='path', path='M ' + ' L '.join('%.1f %.1f' % (PX0 + a * PSC, PY0 + b * PSC) for a, b in pts + [(cx, cy)]))
    if name in SLAMP:      # 달리는 차: 둘레에 여백(150px)을 둔 조각(-dl) 위에 번쩍이는 경광등을 얹어 차와 함께 움직이게 한다
        pw, ph = SPR[name][0] + 300, SPR[name][1] + 300
        e.update(x=round(sx - pw * sc * PSC / 2, 1), y=round(sy - ph * sc * PSC / 2, 1), w=round(pw * sc * PSC, 1), h=round(ph * sc * PSC, 1), src='media/firstin-s-%s-dl.png' % name)
        i = {'pump-b': 0, 'tank-b': 1, 'van': 2}[name]; e['fx'] = []
        for a, (lx, ly) in enumerate(SLAMP[name]):
            for r, c, al in ((290, 'red', .8), (84, 'red', 1), (32, 'white', 1)):
                e['fx'].append({'t': 'beacon', 'x': round((lx + 150) / pw * 100, 1), 'y': round((ly + 150) / ph * 100, 1), 'r': round(r / pw * 100, 1), 'c': c, 'a': al, 's': 1, 'd': round(i * .31 + a * .62, 2)})
    e.update(k)
    return e


def walker(name, to, frm, **k):
    """걸어서 가는 사람 조각. 대원(c1 · c2)은 걷기 컷(firstin-s-ff3.png: 서 있는 컷 1 + 걷는 컷 8 — 무릎이 굽고 발을 들어 내딛는다)을 쓴다.
    한 걸음 너비에 맞춰 걸리는 시간을 정해 발이 미끄러지지 않게 한다."""
    pts = (frm if isinstance(frm, list) else [frm]) + [to]
    dist = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))
    if name in ('c1', 'c2', 'n1'):   # n1 = 레퍼런스 진압대원(관창을 든 자세, cut/walk_ref.py)
        wt = k.pop('walkT', .27); k.pop('walkHip', None); k.pop('walkAmp', None)
        sc = k.get('sc', 1) * (175 / 150.)          # 걷기 컷은 여백이 있어 사람 키가 컷의 0.9 — 예전 조각과 키를 맞춘다
        k['sc'] = sc
        stride = 41.8 * sc                           # 한 걸음(다리 길이 46 · 벌림 27도)
        k.setdefault('dur', round(max(.8, dist / stride * wt), 2))
        k['flip'] = not k.get('flip', False)         # 걷기 컷은 오른쪽을 본다(예전 조각은 왼쪽)
        return spr('ff4' if name == 'n1' else 'ff3', to[0], to[1], frm=frm, ease='linear', walk=True, sheet=8, walkT=wt, fit='fill', **k)
    wt = k.pop('walkT', .36)
    stride = SPR[name][1] * .42 * k.get('sc', 1)
    k.setdefault('dur', round(max(.8, dist / stride * wt), 2))
    return spr(name, to[0], to[1], frm=frm, ease='linear', walk=True, walkHip=k.pop('walkHip', 52), walkT=wt, walkAmp=k.pop('walkAmp', 1.3), **k)


def crew(x, y, right=False, **k):
    """서 있는 대원(걷기 컷과 같은 사람)"""
    k['sc'] = k.get('sc', 1) * (175 / 150.)
    return spr('ffs3', x, y, flip=not right, **k)


STBY = (1985, 985)   # 후착 펌프차가 대기하는 자리(그림 오른쪽 끝)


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
CM = (1255, 950)   # 진입 그림에서 현장지휘관이 서는 자리(출입구 앞 도로, 호스 왼쪽)


def cmdr_at(**k):
    return [spr('cmdr2', *CM, sc=.8, **k)] + ptag(CM[0] / 19.2, (CM[1] - 105) / 10.8, '현장지휘관', **k)


# ── 단면 확대 그림(cutz) 안의 자리: 원래 그림 px → 확대 그림 px (tools/firstin-deck/cut/cutz.py 와 같은 값) ──
ZX, ZY, ZZ = 689, 153, 1.8
ZSC, ZFH = .81, 39                                  # 안에 있는 대원의 크기 · 발에서 가운데까지(원래 그림 px)
UP = [(1540, 596), (1486, 478), (1540, 470), (1486, 356)]   # 계단: 2층 바닥 → 3층 → (되돌아) → 4층


def zz(x, y):
    return ((x - ZX) * ZZ, (y - ZY) * ZZ)


def zfeet(pts):
    return [zz(x, y - ZFH) for x, y in pts]


def ztag(x, y, *a, **k):
    q = zz(x, y)
    return ptag(q[0] / 19.2, q[1] / 10.8, *a, **k)


def zteam(**k):
    """단면 안의 방수조(관창수 + 보조) — 미니어처 레퍼런스의 진압대원(tools/firstin-deck/cut/nozzle.py)"""
    x, y = zz(1376, 474)                                  # 발이 닿는 3층 바닥(3층 불에서 떨어진 자리)
    n = 250                                               # 조각 한 변(확대 그림 px): 사람 키가 조각의 0.87
    return {'id': _id('i'), 'type': 'image', 'x': round(PX0 + (x - n * .46) * PSC, 1), 'y': round((y - n * .885) * PSC, 1), 'w': n * PSC, 'h': n * PSC, 'src': 'media/firstin-s-nozzle.png',
            'fit': 'contain', 'px': 50, 'py': 50, 'zoom': 1, 'mask': 'none', 'radius': 0, 'anim': 'fade', 'dur': .5, **k}


def zjet(**k):
    """관창에서 불로 뻗는 물줄기 + 수증기(움직이는 그림)"""
    x, y = zz(1376, 474); n = 250
    nx, ny = x - n * .46 + n * .108, y - n * .885 + n * .43   # 관창 끝
    w = nx - zz(1238, 0)[0]; W_ = w / (432 - 120) * 440; H_ = W_ * 260 / 440
    return {'id': _id('i'), 'type': 'image', 'x': round(PX0 + (nx - W_ * 432 / 440) * PSC, 1), 'y': round((ny - H_ * 118 / 260) * PSC, 1), 'w': round(W_ * PSC, 1), 'h': round(H_ * PSC, 1),
            'src': 'media/firstin-s-water.webp', 'fit': 'fill', 'px': 50, 'py': 50, 'zoom': 1, 'mask': 'none', 'radius': 0, 'anim': 'fade', 'dur': .4, **k}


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
         'pull': [round(0 - x0, 1), round(112 - y0, 1), round(.7 / k, 4)]}
    for e in els:
        if not e.get('step'):
            if e.get('anim', 'none') == 'none': e['anim'] = 'fade'; e.setdefault('dur', .9)
            e['delay'] = round(e.get('delay', 0) + OPEN_T - .3, 2)
    return [w] + els


WSHOTS = ('sizeup', 'deploy', 'assign', 'request')   # 넓은 구도 판이 있는 장면


def plates_move(shot, n):
    cam(shot in WSHOTS)
    try:
        return _opened(shot, _plates_move(shot, n))
    finally:
        cam(False)


def _opened(shot, e):
    # 묶음(지휘권 확립 · 대응활동 · 의사소통)의 첫 장면에서만 전경 → 당겨 들어가기를 쓴다(매 장면마다 쓰면 어지럽다)
    o = dict(declare='street', priority='entry', radio='cmd').get(shot)
    return opening(e, o) if (e and o) else e


def _plates_move(shot, n):
    if shot == 'enroute':
        P, Tk, sl = (790, 765), (1330, 604), -.27
        e = [splate('road2')]
        e += [spr('tank-b', *Tk, sc=1.15, frm=along(Tk, 900, sl), delay=1.5, dur=4.6, ease='out', exit=n, exitAnim='none'),
              spr('pump-b', *P, sc=1.15, frm=along(P, 1150, sl), delay=.5, dur=4.6, ease='out', exit=n, exitAnim='none', sfx='siren', sfxVol=.5, sfxDur=6)]
        # 마지막 클릭: 현장으로 다시 출발(길 따라 화면 밖으로)
        e += [spr('tank-b', *along(Tk, -1500, sl), sc=1.15, frm=Tk, step=n, delay=.7, dur=5.0, ease='in'),
              spr('pump-b', *along(P, -1000, sl), sc=1.15, frm=P, step=n, delay=0, dur=4.4, ease='in', sfx='siren', sfxVol=.5, sfxDur=6, sfxDir='out')]
        top = splate('road2'); top.update(w=int(1920 * PSC), src='media/firstin-g-road2-top.png'); top.pop('fx', None); e.append(top)   # 길 앞쪽 집 · 나무는 차보다 앞
        e += ptag(45.5, 54, '펌프차', step=1, exit=n) + ptag(71, 44, '물탱크차', step=1, delay=.2, exit=n)
        e += ptag(60, 25, '← 현장 — 4층 빌라 3층 화재', '#C8452C', w=430, step=2)[:1]
        return e
    if shot == 'declare':
        P, Tk, sl = (1140, 870), (1690, 770), -.2
        e = [splate('street')]
        e += [spr('tank-b', *Tk, frm=along(Tk, 900, sl), delay=1.4, dur=4.4, ease='out'),
              spr('pump-b', *P, frm=along(P, 1150, sl), delay=.4, dur=4.4, ease='out', sfx='siren', sfxVol=.45, sfxDur=5.4)]
        # 클릭 1: 하차 — 대원 · 지휘관이 걸어 나온다
        e += [walker('c1', (1188.5, 972.5), (1075, 950), step=1, delay=.2, flip=True),
              walker('c2', (1345, 941), (1090, 948), step=1, delay=.9, flip=True),
              walker('cmdr', (1475, 905), (1600, 880), step=1, delay=.4, walkHip=55)]
        e += ptag(76.8, 76.2, '현장지휘관', step=1, delay=2.8, exit=2)
        e += [splate('cmd', 2)] + ptag(69.7, 72, '현장지휘관', step=2, delay=.6) + ptag(55, 30, '지휘권 선언', OR, step=2, delay=1.0)
        return e
    FIRE4, FIRE3, DOOR, CMD = (64.8, 25), (64.8, 38), (70.5, 62), (69.7, 72)
    stby = []   # 후착 펌프차: 주택가 배경에서는 도로 위쪽(화면 밖)에 있어 배치 · 임무 지시 장면에서만 보인다
    if shot == 'sizeup':
        # 현장지휘관이 차에서 걸어 나와 건물이 다 보이는 자리에 선다
        e = [splate('cmd0'), walker('cmdr2', (1327.5, 918), (1530, 890), delay=.5, walkHip=55)] + ptag(69.7, 72, '현장지휘관', delay=3.2)
        e += ptag(64.8, 37, '3층 화염 · 연기', '#C8452C', step=1, exit=2) + ptag(64.8, 25, '4층 구조대상자 1명', OR, step=1, exit=2, delay=.3)
        e += pdot(60.5, 68, 'A', step=2, exit=3) + pdot(49.5, 55, 'B', step=2, delay=.15, exit=3) + pdot(74, 20.5, 'C', step=2, delay=.3, exit=3) + pdot(83.4, 40, 'D', step=2, delay=.45, exit=3)
        cx, cy = pp(69.7, 88.5)
        e += [S(cx - 96, cy - 30, 192, 60, 'rgba(22,160,170,.22)', shape='ellipse', radius=30, stroke=TEAL, sw=4, anim='pop', step=3)]
        e += ptag(57, 80, '고정지휘 위치', TEAL, step=3, delay=.3)
        return e
    if shot == 'strategy':
        # 클릭 1: 진입조 2명이 차에서 출입구로 걸어간다 → 호스를 편 그림 → 건물 안(단면)으로 들어가 계단으로 3층까지 올라가 물을 뿌린다.
        # 클릭 2: 불이 커지고(전환 신호), 진입조가 계단으로 물러난다(방어 전환 = 대원 철수 먼저).
        w1 = walker('n1', (1385, 775), (1650, 915), step=1, delay=.1); w2 = walker('n1', (1440, 790), (1715, 925), step=1, delay=.5)
        t = max(w1['dur'] + .1, w2['dur'] + .5)
        ent = splate('entry', 1); ent['delay'] = round(t, 2)
        cz = splate('cutz2', 1); cz['delay'] = round(t + 1.6, 2)
        A1, A2 = (1352, 472), (1386, 474)
        f1 = walker('n1', zz(A1[0], A1[1] - ZFH), zfeet(UP[:2]), sc=ZSC, step=1, delay=round(t + 2.8, 2), walkT=.3, exit=2, exitAnim='none')
        f2 = walker('n1', zz(A2[0], A2[1] - ZFH), zfeet(UP[:2]), sc=ZSC, step=1, delay=round(t + 3.9, 2), walkT=.3, exit=2, exitAnim='none')
        tj = round(max(t + 2.8 + f1['dur'], t + 3.9 + f2['dur']) + .1, 2)
        cz2 = splate('cutz2', 1); cz2.update(delay=tj, dur=.5)          # 걸어온 두 사람이 자리를 잡으면 방수 자세(레퍼런스 대원)로 바뀐다
        back = lambda a: [zz(a[0], a[1] - ZFH)] + zfeet([UP[1]])
        b1 = walker('n1', zfeet([UP[0]])[0], back(A1), sc=ZSC, step=2, delay=1.6, walkT=.28, flip=True)
        b2 = walker('n1', zz(1513, 537 - ZFH), back(A2), sc=ZSC, step=2, delay=1.0, walkT=.28, flip=True)
        return ([splate('cmd')] + ptag(*CMD, '현장지휘관', exit=1) + [w1, w2, ent, cz]
                + [f1, f2, cz2, zteam(step=1, delay=tj, exit=2), zjet(step=1, delay=round(tj + .6, 2), exit=2)]
                + ztag(1330, 560, '공격전략 — 3층 진입', OR, step=1, delay=round(t + 2.4, 2), exit=2)
                + [splate('cutz2', 2), spr('flame2', *zz(1232, 430), sc=1.15, step=2, anim='fade', dur=1.2), b1, b2]
                + ztag(1400, 405, '전환 신호 — 화세 확대 · 붕괴 징후', '#C8452C', step=2) + ztag(1330, 560, '방어 전환 = 대원 철수 먼저', INK, step=2, delay=1.0))
    if shot == 'priority':
        # 클릭 1: 출입구(대원안전). 클릭 2: 건물로 당겨 들어가며 정면 벽이 걷힌다(단면 확대 그림) — 구조조 2명이 계단으로 4층까지 올라가 구조대상자에게 간다.
        # 클릭 3: 진압조 1명이 3층 불 난 방으로 들어가 물을 뿌린다.
        r1 = walker('c1', zz(1330, 347 - ZFH), zfeet(UP), sc=ZSC, step=2, delay=1.6, walkT=.3)
        r2 = walker('c2', zz(1364, 349 - ZFH), zfeet(UP), sc=ZSC, step=2, delay=3.0, walkT=.3)
        f1 = walker('n1', zz(1352, 472 - ZFH), zfeet(UP[:2]), sc=ZSC, step=3, delay=.2, walkT=.3); f2 = walker('n1', zz(1386, 474 - ZFH), zfeet(UP[:2]), sc=ZSC, step=3, delay=1.1, walkT=.3)
        tj = round(f2['dur'] + 1.2, 2); cz2 = splate('cutz2', 3); cz2.update(delay=tj, dur=.5); st4 = dict(sc=ZSC, step=3, anim='fade', dur=.3, delay=tj)
        return ([splate('entry'), splate('cutz2', 2)] + cmdr_at(exit=2) + [ring(1360, 700, TEALC, step=1, exit=2)] + ptag(*DOOR, '① 대원안전 — 2인 1조', TEAL, step=1, exit=2)
                + [r1, r2]
                + ztag(1410, 298, '② 인명구조 — 4층', OR, step=2, delay=1.2)
                + [f1, f2, cz2, crew(*zz(1330, 347 - ZFH), **st4), crew(*zz(1364, 349 - ZFH), **st4), zteam(step=3, delay=tj), zjet(step=3, delay=round(tj + .6, 2))] + ztag(1330, 560, '③ 화점 진압 — 3층', '#C8452C', step=3, delay=.3))
    if shot == 'deploy':
        # 넓은 구도 그림: 펌프차(1선) 뒤에 물탱크차, 출입구 앞 진입조 2명, 도로의 현장지휘관, 길 건너 소화전. 클릭 3에 후착 펌프차가 들어와 대기한다
        cx, cy = PX0 + wq(1010, 640)[0] * PSC, PY0 + wq(1010, 640)[1] * PSC
        LP = wq(1470, 400)
        late = spr('pump-b', *LP, frm=along(LP, 620, -.375), step=3, dur=3.2, ease='out', sfx='siren', sfxVol=.3, sfxDur=3.6)
        return ([splate('deploy')] + wtag(840, 618, '현장지휘관', exit=2) + ptag(*FIRE3, '발화층(3층)', '#C8452C', step=1, exit=2) + ptag(*FIRE4, '직상층(4층)', OR, step=1, delay=.2, exit=2)
                + [S(cx - 290, cy - 105, 580, 210, 'rgba(200,69,44,.10)', shape='ellipse', radius=105, stroke='#C8452C', sw=4, dash=1, anim='pop', step=2, exit=4)]
                + wtag(760, 520, '① 위험구역', '#C8452C', step=2, exit=4) + wtag(1010, 800, '② 직전대기', OR, step=2, delay=.2, exit=3)
                + wtag(1420, 330, '③ 자원대기소', TEAL, step=2, delay=.4, exit=3) + [late] + wtag(1400, 330, '후착 펌프차 — 대기 1단계', TEAL, step=3, delay=3.0, exit=4)
                + wtag(1050, 560, '1선 펌프', OR, step=4) + wtag(1458, 372, '소화전 → 급수', TEAL, step=5) + wtag(1270, 445, '물탱크차 → 펌프차 급수', TEAL, step=5, delay=.3))
    if shot == 'assign':
        # 넓은 구도 그림: 현장지휘관이 대원 2명에게 손으로 가리키며 지시한다. 클릭 1: 무전이 후착 펌프차로, 후착 대원 2명이 D방면(건물 오른쪽 골목)으로. 클릭 2: 결과 보고가 돌아온다
        C2 = wq(700, 640); LP = wq(1470, 400)
        a1 = walker('c1', wq(1090, 500), wq(1400, 440), step=1, delay=1.2, exit=2, exitAnim='fade'); a2 = walker('c2', wq(1135, 480), wq(1440, 420), step=1, delay=1.7, exit=2, exitAnim='fade')
        return ([splate('assign'), spr('pump-b', *LP)] + wtag(700, 615, '현장지휘관') + wtag(800, 800, '대면 지시 — 목표 · 위치 · 임무', OR, delay=.4, exit=1)
                + [ring(C2[0], C2[1], TEALC, step=1, exit=2), sig(C2, LP, TEAL, step=1, dur=1.0, exit=2, exitAnim='fade'), a1, a2]
                + wtag(1120, 440, 'D방면 — 연소 확대 방지', OR, step=1, delay=1.0)
                + [sig(wq(1110, 470), C2, OR, step=2, dur=1.1), ring(1255, 325, TEALC, step=2, delay=1.0)]
                + ptag(*FIRE4, '효과 확인 → 직상층 조정', TEAL, step=2, delay=1.0))
    if shot == 'request':
        # 클릭 1: 현장지휘관의 무전이 상황실로 올라간다. 클릭 2: 한 번 더(대응단계 건의) → 요청한 구급차 · 사다리차가 도착한 그림으로 넘어간다
        up = (1105, 330)
        arr = splate('request', 2); arr.update(delay=2.4, sfx='siren', sfxVol=.3, sfxDur=4)
        return ([splate('entry')] + stby + cmdr_at(exit=2) + [ring(CM[0], CM[1] - 70, TEALC, step=1, exit=2), sig((CM[0], CM[1] - 70), up, TEAL, step=1, dur=1.3, exit=2, exitAnim='fade')]
                + ptag(up[0] / 19.2, up[1] / 10.8 - 1.5, '상황실', INK, step=1, delay=1.2)
                + ptag(89, 57, '구급 · 구조 추가 요청', TEAL, step=1, delay=1.4, exit=2) + ptag(54, 58, '전기 · 가스 차단', INK, step=1, delay=1.7, exit=2)
                + [sig((CM[0], CM[1] - 70), up, '#C8452C', step=2, dur=1.3), arr] + ptag(67, 22, '대응단계 발령 건의', '#C8452C', step=2, delay=1.2)
                + ptag(69.6, 76, '현장지휘관', step=2, delay=3.4) + ptag(52, 80, '구급차 도착', TEAL, step=2, delay=3.6) + ptag(113, 47, '사다리차 도착', TEAL, step=2, delay=3.9))
    if shot == 'risk':
        cx, cy = pp(54, 74)
        # 클릭 1: 드론 조종자가 드론을 띄워 건물을 한 바퀴 돈다(뒤로 돌 때는 작아지고 건물에 가린다) + 드론 화면(예시)
        PAD = (PX0 + 830 * PSC, 1012 * PSC)
        # 스포트라이트 드론이 떠올라 360도 돌며 삼각형 빛으로 벽을 훑어 촬영한다 — 한 번 재생되는 움직이는 그림(tools/firstin-deck/cut/orbit.py)
        drone = {'id': _id('i'), 'type': 'image', 'x': 380, 'y': 114, 'w': 910, 'h': 736, 'src': 'media/firstin-s-orbit.webp', 'fit': 'fill',
                 'px': 50, 'py': 50, 'zoom': 1, 'mask': 'none', 'radius': 0, 'step': 1, 'anim': 'fade', 'dur': .4, 'delay': .5, 'exit': 2}
        hov = {**drone, 'id': _id('i'), 'x': 432, 'y': 212, 'w': 170, 'h': 100, 'src': 'media/firstin-s-drone2.png', 'fit': 'contain', 'step': 2, 'delay': 0, 'idle': 'float'}; hov.pop('exit')
        VX, VY, VW, VH = 40, 502, 372, 282
        view = [S(VX, VY, VW, VH + 52, '#12233D', shape='round', radius=14, anim='rise', step=1, delay=5.5, exit=2),
                {'id': _id('i'), 'type': 'image', 'x': VX + 8, 'y': VY + 8, 'w': VW - 16, 'h': VH - 8, 'src': 'media/firstin-g-roof-r.jpg', 'fit': 'cover', 'px': 42, 'py': 30, 'zoom': 1,
                 'mask': 'none', 'radius': 8, 'anim': 'fade', 'step': 1, 'delay': 5.8, 'exit': 2, 'kb': 'in', 'kbSpeed': 14, 'kbAmt': 8},
                T(VX, VY + VH + 6, VW, 40, '드론 화면(예시) — 옥상에 1명', 24, '#FFFFFF', 700, 'center', anim='fade', step=1, delay=5.8, exit=2)]
        deb = []
        for j, (a, b_, w) in enumerate([((1085, 420), (1060, 812), 20), ((1120, 470), (1125, 826), 15), ((1050, 500), (1010, 838), 17), ((1100, 440), (1085, 846), 12)]):
            d = S(PX0 + b_[0] * PSC - w / 2, b_[1] * PSC - w / 2, w, w * .7, '#8E8A84', shape='rect', radius=2, stroke='#5E5A55', sw=1, rot=20 + 35 * j, step=2)
            d.update(anim='path', path='M %.1f %.1f L %.1f %.1f' % (PX0 + a[0] * PSC, a[1] * PSC, PX0 + b_[0] * PSC, b_[1] * PSC), ease='in', dur=.85, delay=.5 + .28 * j)
            deb.append(d)
        man = (1000, 800)
        return ([splate('entry')] + stby + cmdr_at() + [spr('pilot', 900, 985, sc=.6, anim='fade', step=1), drone, hov]
                + [S(PAD[0] - 34, PAD[1] - 12, 68, 24, 'rgba(18,35,61,.55)', shape='ellipse', radius=12, stroke='#FFFFFF', sw=2, anim='fade', step=1)]
                + [S(40, 438, 372, 50, INK, '드론 — 360도 촬영', 26, '#FFFFFF', radius=10, anim='pop', step=1, delay=3.2, exit=2)]
                + view + [crew(*man, exit=3, exitAnim='none'), walker('c1', (1165, 915), man, step=3, delay=.5, flip=True)] + ptag(46.9, 84.4, '드론 조종자', TEAL, step=1, exit=2)
                + deb + ptag(56, 42, '낙하물 — 유리 · 외장재', OR, step=2) + ptag(66, 36, '연소 확대 징후', '#C8452C', step=2, delay=.3, exit=3)
                + [S(cx - 150, cy - 70, 300, 140, 'rgba(200,69,44,.16)', shape='ellipse', radius=70, stroke='#C8452C', sw=4, dash=1, anim='pop', step=3), ring(CM[0], CM[1] - 70, REDC, step=3)]
                + ptag(54, 68, '진입 금지', '#C8452C', step=3, delay=.3))
    if shot == 'radio':
        C0 = (1327, 850)
        # 클릭 1: 지시(청록)가 가고 복창(주황)이 돌아온다. 클릭 3: 4층에서 우선순위보고(빨강)가 날아온다
        return ([splate('cmd')] + ptag(*CMD, '현장지휘관')
                + [sig(C0, (1360, 690), TEAL, step=1, dur=.9, exit=2, exitAnim='fade'), sig((1360, 690), C0, OR, step=1, dur=.9, delay=1.5, exit=2, exitAnim='fade')]
                + ptag(70.5, 60, '지시 → 복창', TEAL, step=1, exit=2)
                + [ring(C0[0], C0[1], TEALC, r=70, step=2, exit=3)] + ptag(57, 82, '무전 통제 — 지휘관 중심', INK, step=2, exit=3)
                + [ring(1255, 325, REDC, step=3), sig((1255, 325), C0, '#C8452C', step=3, dur=1.1, delay=.4), ring(C0[0], C0[1], REDC, r=60, step=3, delay=1.5)]
                + ptag(*FIRE4, '우선순위보고 — 구조대상자 발견', '#C8452C', step=3))
    if shot == 'safety':
        cx, cy = pp(79, 90)
        # 클릭 1: 건물 안(단면) — 4층 구조조와 구조대상자, 3층 진압조. 클릭 2: 밖으로 — 후착 대원 2명(RIT)이 출입구 옆에 대기.
        # 클릭 3: 다시 안 — 긴급탈출: 안의 대원 4명이 계단으로 내려온 뒤, 밖의 집결지 그림으로 넘어간다.
        R1, R2, A1 = (1330, 347), (1364, 349), (1352, 472)
        c1 = splate('cutz2', 1); c1['exit'] = 2
        st = dict(sc=ZSC, step=1, anim='fade', delay=1.0, exit=2)
        inside = [crew(*zz(R1[0], R1[1] - ZFH), **st), crew(*zz(R2[0], R2[1] - ZFH), **st), zteam(step=1, delay=1.0, exit=2), zjet(step=1, delay=1.6, exit=2)]
        r1 = walker('c1', (1215, 815), [(1800, 1020), (1420, 985)], step=2, delay=.6, exit=3, exitAnim='fade'); r2 = walker('c2', (1275, 800), [(1860, 1025), (1480, 990)], step=2, delay=1.0, exit=3, exitAnim='fade')
        dn4 = lambda a: [zz(a[0], a[1] - ZFH)] + zfeet([UP[3], UP[2], UP[1]])
        dn3 = lambda a: [zz(a[0], a[1] - ZFH)] + zfeet([UP[1]])
        end = zfeet([UP[0]])[0]
        e1 = walker('c1', end, dn4(R1), sc=ZSC, step=3, delay=1.2, walkT=.24, flip=True); e2 = walker('c2', end, dn4(R2), sc=ZSC, step=3, delay=1.9, walkT=.24, flip=True)
        e3 = walker('n1', end, dn3(A1), sc=ZSC, step=3, delay=.9, walkT=.24, flip=True)
        e4 = walker('n1', end, dn3((1386, 474)), sc=ZSC, step=3, delay=.3, walkT=.24, flip=True)
        T3 = round(max(e1['dur'] + 1.2, e2['dur'] + 1.9) + .5, 2)
        out3 = splate('rescue', 3); out3['delay'] = T3
        sb3 = spr('pump-b', *STBY, step=3, anim='fade', delay=T3)
        return ([splate('entry')] + stby + [c1] + inside + ztag(1330, 560, '구조대상자 2명(4층 · 옥상) — 모든 대가 안다', OR, step=1, delay=1.2, exit=2)
                + [splate('entry', 2), r1, r2] + ptag(65, 67, '비상탈출로 · RIT 2명', TEAL, step=2, delay=round(r2['dur'] + 1.1, 2), exit=3)
                + [splate('cutz2', 3), spr('flame2', *zz(1232, 432), sc=1.1, step=3, anim='fade', delay=.6), e1, e2, e3, e4] + ztag(1400, 405, '긴급탈출 — 계단으로 철수', '#C8452C', step=3, delay=.8)
                + [out3, S(cx - 130, cy - 44, 260, 88, 'rgba(22,160,170,.2)', shape='ellipse', radius=44, stroke=TEAL, sw=4, anim='pop', step=3, delay=round(T3 + .6, 2))]
                + ptag(79, 84, '집결 · 인원점검', '#C8452C', step=3, delay=round(T3 + .9, 2)) + ptag(73, 63, '4층 구조대상자 구조', OR, step=3, delay=round(T3 + 1.3, 2)))
    if shot == 'handover':
        V = (1330, 965)
        hv = splate('handover', 1); hv['delay'] = 3.6
        e = [splate('entry')] + stby + [spr('van', *V, frm=along(V, 900, -.2), step=1, dur=3.4, ease='out', sfx='siren', sfxVol=.3, sfxDur=3.8), hv]
        e += ptag(92, 59, '지휘차 도착', TEAL, step=1, exit=2, delay=4.4)
        e += ptag(80.3, 76, '대면 인수인계', OR, step=2, exit=3)
        e += ptag(80.3, 76, '지휘권 이양 알림', TEAL, step=3)
        return e
    return None


def scene_slide(i):
    mv = plates_move(i['shot'], len(i['caps']) + (1 if i['shot'] == 'enroute' else 0)) if MOVE else None
    MVNOTE = dict(sizeup='장이 열리면 현장지휘관이 차에서 걸어 나와 자리에 선다(약 3초).', strategy='클릭 1에 진입조 2명이 출입구로 걸어간 뒤 건물 안(단면)으로 넘어가 계단으로 3층까지 올라가 물을 뿌린다(약 15초). 클릭 2에 불이 커지고 진입조가 계단으로 물러난다. 단면은 설명용 가상 구조다.', priority='클릭 2에 건물로 당겨 들어가며 정면 벽이 걷혀 안(방 · 가구 · 계단 · 호스)이 크게 보이고, 구조조 2명이 계단으로 4층까지 올라가 구조대상자에게 간다(약 8초). 클릭 3에 진압조 2명(관창수 · 보조)이 3층 불 난 방으로 들어가 물을 뿌린다. 단면은 설명용으로 그린 가상 구조다.', assign='클릭 1에 무전 점이 후착 펌프차로 날아가고 후착 대원 2명이 D방면으로 이동한다. 클릭 2에 결과 보고 점이 돌아온다.', request='클릭 1 · 2에 무전 점이 상황실로 올라간다. 클릭 2 끝에 요청한 구급차 · 사다리차가 도착한 그림으로 넘어간다(약 3초 뒤).', deploy='그림에 펌프차(1선) · 물탱크차 · 진입조 2명 · 현장지휘관이 있다. 클릭 3에 후착 펌프차가 들어와 화면 오른쪽 끝에 대기한다.', risk='(드론의 삼각형 빛은 드론이 지금 어디를 찍는지 보여 주는 표시다 — 실제 장비가 레이저를 쏘는 모습이 아니다.) 클릭 1에 드론 조종자가 드론을 띄워 건물을 한 바퀴 돈다(약 14초 — 뒤로 돌 때는 작아지고 건물에 가린다). 왼쪽에 드론 화면(예시)이 뜬다. 드론 화면에 옥상의 구조대상자 1명이 보인다(시나리오의 둘째 구조대상자 — 이후 대원안전 · 인계 장면의 무전 예시가 2명으로 이어진다). 드론은 위험요인을 찾는 수단의 예시이며, 평가표 세부지표에 드론이 적혀 있는 것은 아니다. 클릭 2에 외장재 조각이 떨어지고, 클릭 3에 진입 금지 구역이 쳐지며 그 자리의 대원이 물러난다.', radio='클릭 1에 지시(청록 점)가 가고 복창(주황 점)이 돌아온다. 클릭 3에 4층에서 우선순위보고(빨강 점)가 날아온다.', safety='클릭 1에 건물 안(단면)이 보인다 — 4층 구조조와 구조대상자, 3층 진압조. 클릭 2에 밖으로 나와 후착 대원 2명(RIT)이 출입구 옆에 대기한다. 클릭 3에 다시 안 — 대원 4명이 계단으로 내려온 뒤(긴급탈출) 밖의 집결지 그림으로 넘어간다. 단면은 설명용 가상 구조다.', handover='클릭 1에 지휘차가 달려 들어온 뒤 인수인계 그림으로 넘어간다.')
    els = (mv or plates(i['shot'])) + [S(40, 1026, 420, 42, 'rgba(255,255,255,.92)', '그림: 교육용 가상 장면 · 축척 아님', 24, SUB, radius=8, weight=600, anim='none')] if i['shot'] in PSHOT else [W(i['shot'])]
    els.append(S(40, 28, 1262, 88, 'rgba(255,255,255,.95)', shape='round', radius=14, stroke=LINE, sw=2, anim='none'))
    els.append(S(58, 44, 104, 56, INK, code(i), 30, '#FFFFFF', radius=10, anim='none'))
    els.append(T(182, 46, 760, 56, i['name'], 38, INK, 800, lh=1.3, ls=-0.02, anim='none'))
    tag = ('<span style="color:%s">★ 주요행동지표</span> · ' % OR if i['star'] else '') + '<b>%d점</b>' % i['pt']
    els.append(T(902, 54, 380, 44, tag, 28, INK, 700, 'right', anim='none'))
    els += panel(i)
    # 아래 글 상자: 0 = 세부지표, 클릭마다 예시
    els.append(S(40, 868, 1262, 150, 'rgba(18,35,61,.95)', shape='round', radius=14, anim='none'))
    n = len(i['caps'])

    els.append(T(68, 884, 1206, 120, '<span style="color:#8FDCE6;font-weight:800">세부지표</span>　%s' % ' · '.join(s.replace('<br>', ' ') for s in i['sub']), 28, '#FFFFFF', 600, lh=1.42, anim='fade'))

    def bubble(label, text, step):
        """왼쪽 빈 하늘에 뜨는 말풍선 — 무전 · 브리핑은 주황(글자가 찍히듯), 행동 · 판단 기준은 청록"""
        radio = label in ('무전 예시', '브리핑 예시')
        col = OR if radio else TEAL
        BX, BY, BW = 40, 140, 372
        plain = text.replace('<br>', ' ')
        lines = max(2, math.ceil(len(plain) / 12.6))
        bh = 70 + lines * 37 + 22
        k = dict(step=step)
        if step < n: k['exit'] = step + 1
        out = [S(BX, BY, BW, bh, 'rgba(255,255,255,.97)', shape='round', radius=18, stroke=col, sw=3, anim='pop', **k),
               S(BX + 18, BY + 16, max(124, len(label) * 24 + 52), 40, col, label, 24, '#FFFFFF', radius=20, anim='pop', **k),
               T(BX + 22, BY + 68, BW - 50, lines * 37 + 8, text, 26, INK, 700, lh=1.42, ls=-0.02, anim='type' if radio else 'fade', dur=min(3.2, max(1.2, len(plain) * .035)) if radio else .5, delay=.25, **k)]
        if radio:   # 말하는 쪽을 가리키는 꼬리
            out.append(S(BX + BW - 6, BY + 60, 26, 26, 'rgba(255,255,255,.97)', shape='rect', radius=4, stroke=col, sw=3, rot=45, anim='pop', **k))
            out.append(S(BX + BW - 22, BY + 50, 20, 46, 'rgba(255,255,255,.97)', shape='rect', radius=0, anim='pop', **k))
        return out

    for k, (lab, tx) in enumerate(i['caps']):
        els += bubble(lab, tx, k + 1)
    walk = ' '.join('(클릭 %d) %s' % (k + 1, tx) for k, (lab, tx) in enumerate(i['caps']))
    if MOVE and i['shot'] == 'enroute': walk = '장이 열리면 펌프차 · 물탱크차가 도로를 달려 들어온다(약 6초, 클릭 없이). ' + walk + ' (클릭 3) 두 대가 현장 쪽으로 다시 달려 나간다.'
    if MOVE and i['shot'] == 'declare': walk = '장이 열리면 펌프차 · 물탱크차가 빌라 앞에 차례로 들어와 선다(약 6초, 클릭 없이). (클릭 1) 대원과 현장지휘관이 차에서 걸어 나오고 무전 예시가 나온다. (클릭 2) 지휘권 선언 그림으로 넘어간다. [그림] 차량 · 대원은 기존 미니어처 그림에서 오려 낸 조각, 빈 거리 배경은 그 그림에서 차량을 지워 만든 것.'
    nclk = n + (1 if MOVE and i['shot'] in ('enroute', 'declare') else 0)
    if MOVE and i['shot'] in MVNOTE: walk = '[움직임] ' + MVNOTE[i['shot']] + ' ' + walk
    notes = ('[시간] 약 %s분 · 클릭 %d번\n%s\n화면 왼쪽 = 가상 화재 현장(3D), 오른쪽 = 실기평가표(지금 지표가 주황색), 아래 = 세부지표(계속 보임), 왼쪽 위 말풍선 = 클릭마다 나오는 무전 · 행동 예시(무전은 글자가 찍히듯 나온다).\n%s\n'
             '[주의] 무전 · 브리핑 문구는 이해를 돕는 예시이며 표준 문구가 아니다. 차량 편성은 가상이다. 장면은 축척이 아니다.\n[출처] 선착대장 실기평가표 해설집 · %s'
             % ('3' if n >= 3 else '2', nclk if MOVE else n, i['say'], walk or '클릭 없음 — 질의응답 장면.', i['src']))
    if i['shot'] in PSHOT:
        notes = notes.replace('가상 화재 현장(3D)', '가상 화재 현장(사용자가 만든 미니어처 그림 — 같은 자리에서 그림이 겹쳐 넘어가며 움직인다)') + '\n[그림] 사용자 제공 생성 그림(firstin-g-*.jpg). 꼬리표 · 방면 글자는 화면에서 얹은 것이다.'
    return slide('sc-' + i['shot'], els, notes, '%d분' % (3 if n >= 3 and i['shot'] != 'risk' else 2), '%s %s' % (CIRC[i['g'] - 1], GROUPS[i['g'] - 1][1]), bg={'fill': '#D0D0E2' if i['shot'] in PSHOT else '#E8EDF3', 'off': True})


# 해설 장 그림: (그림, 가운데 x%, y%, 당기는 배율, 이름표) — 그 지표에서 눈이 가야 할 대상
FOCUS = dict(enroute=('enroute2', 66, 57, 1.7, '출동 중인 펌프차 · 물탱크차'), declare=('cmd', 72, 72, 2.2, '도착 직후의 현장지휘관'),
             sizeup=('cmd', 67, 36, 2.3, '3층 화염 · 4층 구조대상자'), strategy=('entry', 76, 66, 2.1, '출입구로 진입하는 대원'),
             priority=('entry', 65, 30, 2.6, '4층 창가의 구조대상자'), deploy=('entry', 84, 70, 2.0, '1선 펌프와 호스'),
             assign=('entry', 76, 66, 2.3, '임무를 받은 진입조'), request=('cmd', 72, 72, 2.2, '추가 자원을 요청하는 현장지휘관'),
             risk=('entry', 68, 34, 2.0, '연기 · 화염 — 위험 징후'), safety=('entry', 73, 64, 2.6, '출입구 = 비상탈출로'),
             radio=('cmd', 72, 72, 2.4, '무전하는 현장지휘관'), handover=('handover', 81, 86, 2.3, '대면 인수인계'), qa=('qa', 55, 42, 1.5, '평가실 — 질의응답'))


def explain_slide(i):
    """해설 장 — 앞 장의 3D 현장을 그대로 배경에 두고(해설 모드: 카메라가 물러나며 돌아 왼쪽에 자리 잡음),
    카드는 문처럼 돌아 들어온다. 클릭마다 카메라가 조금씩 돌고 당긴다."""
    g = GROUPS[i['g'] - 1]
    right = ('<span style="color:%s;font-weight:800">★ 주요행동지표</span>　' % OR if i['star'] else '') + '배점 <b style="color:%s;font-size:44px">%d</b>점' % (INK, i['pt'])
    els = []
    els += head('%s %s　·　지표 %s' % (CIRC[i['g'] - 1], g[1], code(i)), i['name'], right)
    # 왼쪽 위: 평가표 세부지표(현장 위에 뜬 판)
    subs = [x.replace('<br>', ' ') for x in i['sub']]
    lines = [max(1, math.ceil(len(x) / 20.0)) for x in subs]
    SX, SY, SW = 56, 216, 600
    sh = 74 + sum(lines) * 36 + (len(subs) - 1) * 14 + 22
    ao = [SX, SY]
    els.append(S(SX, SY, SW, sh, CARD, shape='round', radius=16, stroke=LINE, sw=2, anim='fold', ao=ao, dur=.9, delay=.5))
    els.append(T(SX + 28, SY + 20, 500, 38, '평가표 세부지표', 26, TEAL, 800, anim='fold', ao=ao, dur=.9, delay=.5))
    yy = SY + 72
    for x, n in zip(subs, lines):
        els.append(S(SX + 28, yy + 13, 12, 12, OR, shape='ellipse', radius=5, anim='fold', ao=ao, dur=.9, delay=.5))
        els.append(T(SX + 54, yy, SW - 80, n * 36 + 4, x, 26, INK, 700, lh=1.38, ls=-0.02, anim='fold', ao=ao, dur=.9, delay=.5))
        yy += n * 36 + 14
    # 왼쪽 아래: 이 지표의 현장 그림(액자)
    py0 = SY + sh + 22
    fplate, fcx, fcy, fz, flab = FOCUS[i['shot']]
    pic = plate(fplate, kb='zoom-in', anim='zoom')
    if i['shot'] in ('sizeup', 'priority', 'risk'): pic['fx'] = [f for f in pic['fx'] if 'smokea' not in f.get('src', '')]   # 창가의 구조대상자가 움직이는 연기에 가리지 않게(그림 속 연기는 그대로)
    pw, ph = SW, 894 - py0
    af = pw / float(ph)
    wv, hv = (af / (16 / 9.0), 1.0) if af < 16 / 9.0 else (1.0, (16 / 9.0) / af)

    def _p(c, v):   # 그림의 c(0~1) 지점이 액자 가운데에 오게 하는 object-position
        r = v / fz
        return max(0, min(100, round((c - .5 * r) / (1 - r) * 100, 1))) if r < 1 else 50
    pic.update(x=SX, y=py0, w=pw, h=ph, px=_p(fcx / 100.0, wv), py=_p(fcy / 100.0, hv), zoom=fz, radius=16, delay=.2, kbAmt=.25)
    if i['star']: els.append(S(SX - 3, py0 - 3, pw + 6, ph + 6, 'rgba(0,0,0,0)', shape='round', radius=18, stroke=OR, sw=6, anim='fade', delay=.6))
    els.append(S(SX + 14, py0 + ph - 60, len(flab) * 25 + 44, 46, 'rgba(18,35,61,.9)', flab, 24, '#FFFFFF', radius=10, anim='fade', delay=.9))
    els.insert(0, pic)
    # 오른쪽: 핵심 세 가지 — 왼쪽 모서리를 축으로 문처럼 돌아 들어온다
    CX, CW = 716, 1108
    y = 232
    for k, (h, b) in enumerate(i['cards']):
        ao = [CX, y + 102]
        kw = dict(step=k + 1, anim='swing', ao=ao, dur=.95)
        els.append(S(CX, y, CW, 204, CARD, shape='round', radius=16, stroke=LINE, sw=2, **kw))
        els.append(S(CX, y, 10, 204, [TEAL, BLU, OR][k], shape='rect', radius=0, **kw))
        els.append(T(CX + 40, y + 20, CW - 74, 54, h, 38, INK, 800, ls=-0.02, **kw))
        els.append(T(CX + 40, y + 84, CW - 70, 112, b, 30, SUB, 600, lh=1.4, ls=-0.02, **kw))
        y += 228
    els.append(S(96, 916, 1728, 84, OR if i['star'] else INK, ('★ ' if i['star'] else '') + i['band'], 32, '#FFFFFF', radius=14, step=4, anim='fold', ao=[96, 916], dur=.9))
    els.append(src('출처: ' + i['src'] + '　·　그림: 교육용 가상 장면(축척 아님)', 1012))
    extra = ''
    if i['shot'] == 'sizeup':
        extra = '\n[확인 필요] 방면을 "주출입구가 있는 면 = A, 시계 방향"으로 부르는 것은 현장지휘론의 분대 명명 방식(주출입구 면부터 시계 방향)에 맞춘 설명이다. 해설집에는 "방면 지정(A·B·C·D)"만 있다 — 우리 본부의 방면 지정 기준을 확인해 맞춘다.'
    if i['shot'] == 'request':
        extra = '\n[확인 필요] 유관기관의 예(전기 · 가스 차단 등)와 대응단계 발령 기준은 해설집에 없다 — 강의 때 우리 본부 기준으로 설명한다.'
    if i['shot'] == 'radio':
        extra = '\n[확인 필요] "무전 불능 시 조치"의 구체적 방법은 해설집에 없다 — 우리 본부 표준작전절차로 설명한다.'
    if i['shot'] == 'qa':
        extra = '\n"어떻게 답하는가" 칸은 강사 의견이다(문서의 기준이 아님).'
    notes = ('[시간] 약 %s분 · 클릭 4번\n왼쪽 아래 그림 = 앞 장의 현장(사용자 제공 미니어처 그림, 천천히 다가옴). 왼쪽 위는 평가표 해설집의 세부지표 그대로다. (클릭 1~3) 현장지휘론에서 뽑은 핵심 세 가지가 하나씩 돌아 들어온다. (클릭 4) 아래 띠로 한 줄 정리.\n%s%s\n[화면] 배경 현장은 교육용 가상 장면이고 축척이 아니다.\n[출처] 선착대장 실기평가표 해설집 · %s'
             % ('2' if i['pt'] == 5 else '3', i['say'], extra, i['src']))
    return slide('ex-' + i['shot'], els, notes, '2분' if i['pt'] == 5 else '3분', '%s %s' % (CIRC[i['g'] - 1], g[1]))


def scorebar(x, y, w, h, cur=None, step=0, labels=True):
    """100점 띠 — 항목별 배점 비율."""
    els = []
    xx = x
    for k, (g, name, pt) in enumerate(GROUPS):
        ww = round(w * pt / 100)
        on = cur is None or cur == g
        kw = {'step': step} if step else {}
        els.append(S(xx, y, ww - 6, h, GCOL[k] if on else '#CBD3DE', ('<span data-count="%d">%d</span>' % (pt, pt)) if on and ww >= 70 else ('%d' % pt if ww >= 70 else ''), 34 if h >= 70 else (26 if ww >= 70 else 24), '#FFFFFF', shape='round', radius=10, anim='wipe', delay=0.08 * k, **kw))
        if ww < 70:   # 좁은 칸은 숫자가 두 줄로 꺾여서 글을 따로 얹는다
            els.append(T(xx - 23, y + (h - 34) / 2, ww + 40, 36, '%d' % pt, 24, '#FFFFFF', 700, 'center', anim='fade', delay=0.08 * k + .2, **kw))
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
       'road2': [],
       'road': [('smoke', 74, 11, 5, None, .4)],
       'street': [('glow', FIRE[0], 40.5, 5, 'fire', .55), ('smoke', 69, 29, 6, None, .45)],
       'arrive': [('glow', FIRE[0], 40.5, 5, 'fire', .55), ('smoke', 69, 29, 6, None, .45)]}
# 소방차 경광등(2026-12-25 사용자 요청 "소방차 조명 사이렌 취명"): 예전 그림 좌표 %로 (램프 가운데 x, y, 크기). 두 등이 번갈아 번쩍이고 둘레 길 · 차에 붉은 빛이 번진다
_P = [(80.1, 65.2, 1)]
LAMPS = {'front': [(40, 62.3, 1), (78.1, 60.9, 1)], 'enroute2': [(47.6, 56.3, 1.8), (74.9, 43, 1.7)], 'cmd': _P, 'cmd0': _P, 'entry': _P, 'rescue': _P,
         'request': _P + [(60, 75.4, .9), (98.6, 46.6, 1)], 'deploy': [(80, 69.1, 1), (98.6, 50.6, .8)], 'assign': [(80.5, 65.7, 1)], 'cutz2': [(80.2, 95.2, 1.8)],
         'handover': [(56.6, 71.2, .95), (89.1, 57.8, .9)], 'arrive': [(54, 74.9, 1), (81.4, 65.5, 1)], 'after': [(54.1, 74.8, 1), (81.6, 65, 1)]}


def lampfx(x, y, k, i=0):
    d = i * .31; o = []
    for a, (dx, dy) in enumerate(((-.95, -.85), (.95, 1.0))):
        for r, c, al in ((17, 'red', .8), (4.6, 'red', 1), (1.7, 'white', 1)):
            o.append(('beacon', x + (dx * k if r < 9 else 0), y + (dy * k if r < 9 else 0), r * k, c, al, d + a * .62))
    return o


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
    FLAME = {'cmd': (64.3, 44.8, 7.4), 'cmd0': (64.3, 44.8, 7.4), 'entry': (64.3, 44.8, 7.4), 'deploy': (64.3, 44.8, 7.4), 'assign': (64.3, 44.8, 7.4), 'request': (64.3, 44.8, 7.4),
             'handover': (64.3, 44.8, 7.4), 'street': (64.3, 43.6, 6.6), 'arrive': (64.3, 43.6, 6.6), 'cutz2': (50.9, 51.6, 14)}
    if base in FLAME:
        fq = tw(FLAME[base][0], FLAME[base][1]) + (round(FLAME[base][2] * (K if wr else 1), 2),)
        fr = fq[2]   # 검은 연기(움직이는 그림): 창 위에서 오른쪽 위로 피어오른다 — 불꽃보다 먼저 그려 불꽃이 앞에 온다
        fx.append({'t': 'flame', 'x': round(fq[0] + fr * .33, 1), 'y': round(fq[1] - fr * .62, 1), 'r': round(fr * 1.65, 1), 'a': .78, 'src': 'media/firstin-s-smokea.webp'})
        fx.append({'t': 'flame', 'x': fq[0], 'y': fq[1], 'r': fq[2], 'a': .95, 'src': 'media/firstin-s-flamea.webp'})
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


DIVP = ['enroute2', 'cmd', 'entry', 'handover', 'after']


def divider(g):
    _, name, pt = GROUPS[g - 1]
    inds = [i for i in IND if i['g'] == g]
    els = (bleed(DIVP[g - 1], (56, 76, 720, 956)) if DIVP[g - 1] in NSET else [plate(DIVP[g - 1], kb='zoom-in'), S(56, 76, 720, 956, 'rgba(255,255,255,.95)', shape='round', radius=16, stroke=LINE, sw=2, anim='fade')]) + [
           T(96, 110, 200, 130, CIRC[g - 1], 110, GCOL[g - 1], 800, lh=1.1, anim='zoom'),
           T(226, 150, 600, 44, '평가항목 %d / 5' % g, 28, SUB, 700, ls=0.06, anim='fade'),
           T(96, 250, 700, 100, name, 68, INK, 800, lh=1.2, ls=-0.03),
           T(96, 356, 700, 54, '배점 <b style="color:%s">%d점</b>　·　지표 <b style="color:%s">%d개</b>%s' % (OR, pt, OR, len(inds), '　·　★ <b style="color:%s">%d개</b>' % (OR, sum(i['star'] for i in inds)) if sum(i['star'] for i in inds) else ''), 32, INK, 700, delay=0.15)]
    y = 440
    for i in inds:
        els.append(S(96, y, 640, 58, 'rgba(255,255,255,.92)', shape='round', radius=10, stroke=LINE, sw=2, anim='left', delay=0.1))
        els.append(T(120, y + 10, 500, 40, ('<span style="color:%s">★</span> ' % OR if i['star'] else '') + i['name'], 26, INK, 700, ls=-0.03, anim='left', delay=0.1))
        els.append(T(600, y + 9, 116, 40, '%d점' % i['pt'], 28, OR if i['star'] else SUB, 800, 'right', anim='left', delay=0.1))
        y += 66
    els += scorebar(96, 900, 640, 54, cur=g, labels=False)
    els.append(S(96, 964, 430, 44, 'rgba(255,255,255,.9)', '100점 가운데 이 항목의 자리', 24, SUB, radius=8, weight=600, anim='fade'))
    notes = '[시간] 1분 · 클릭 없음\n"%s번째 평가항목, %s입니다. %d점, 지표 %d개입니다."\n아래 띠는 100점에서 이 항목이 차지하는 크기다.\n[그림] 배경은 사용자가 만든 생성 그림(미니어처 그림체)이다. 그림 속 불 · 연기 · 경광등 자리에 움직이는 효과를 얹었고 그림이 천천히 움직인다.\n[출처] 현장지휘관 자격인증 운영매뉴얼(개정안) — 선착대장 자격인증 평가세부지표' % (g, name, pt, len(inds))
    return slide('div%d' % g, els, notes, '1분', '%s %s' % (CIRC[g - 1], name), tr='zoom')


# ───────────────────────── 이론 장의 입체 등장 ─────────────────────────
D3 = ('ask', 'who', 'stage3', 'time30', 'how', 'pass', 'four', 'bar100', 'star4', 'tier', 'keep3')


def depth3d(sl):
    """클릭으로 나오는 카드를 한 장의 판처럼 돌려 들인다 — 카드 안의 요소에 같은 회전축(ao)을 준다.
    넓은 줄 · 결론 띠 = 위에서 접혀 내려옴(fold), 왼쪽 카드 = 왼쪽 모서리를 축으로(swing), 오른쪽 카드 = 오른쪽 모서리를 축으로(swingr)."""
    els = sl['els']
    cards = [e for e in els if e['type'] == 'shape' and e.get('shape') != 'block' and e.get('step', 0) >= 1 and e['w'] >= 200 and e['h'] >= 80 and e.get('anim') != 'none']
    inside = lambda a, b: a is not b and a['x'] >= b['x'] - 2 and a['y'] >= b['y'] - 2 and a['x'] + a['w'] <= b['x'] + b['w'] + 2 and a['y'] + a['h'] <= b['y'] + b['h'] + 2
    outer = [c for c in cards if not any(inside(c, o) and (o['w'] * o['h'] > c['w'] * c['h']) for o in cards)]
    for c in outer:
        if c['w'] >= 1500:
            an, ao = 'fold', [c['x'], c['y']]
        elif c['x'] + c['w'] / 2 > 1000:
            an, ao = 'swingr', [c['x'] + c['w'], c['y'] + c['h'] / 2]
        else:
            an, ao = 'swing', [c['x'], c['y'] + c['h'] / 2]
        for e in els:
            if e['type'] == 'widget' or e.get('step', 0) != c.get('step', 0): continue
            cx, cy = e['x'] + e['w'] / 2, e['y'] + e['h'] / 2
            if e is c or (c['x'] - 2 <= cx <= c['x'] + c['w'] + 2 and c['y'] - 2 <= cy <= c['y'] + c['h'] + 2):
                e['anim'] = an; e['ao'] = ao; e['dur'] = .95; e.pop('delay', None)
    return sl


# ───────────────────────── 장 만들기 ─────────────────────────
SL = []

# 표지 (시네마틱 표지 — 무음 영상이 한 번 돌고 표지에서 멈춘다)
SL.append(slide('cover', [
    dict(plate('front', anim='none'), id='coverbg'),
    {'id': 'logo', 'type': 'image', 'x': 96, 'y': 70, 'w': 52, 'h': 56, 'src': '../assets/cpr-ifa-emblem.png', 'fit': 'contain', 'px': 50, 'py': 50, 'zoom': 1, 'mask': 'none', 'radius': 0, 'anim': 'fade'},
    T(162, 80, 600, 40, '인천소방학교 지휘역량강화센터', 26, '#FFFFFF', 700, anim='fade'),
    T(96, 300, 700, 44, '선착대장 자격인증 교육', 30, '#FF9A4D', 800, ls=0.04, anim='fade', delay=0.2),
    T(96, 352, 760, 250, '실기평가표<br>해설', 112, '#FFFFFF', 800, lh=1.12, ls=-0.03, delay=0.3),
    S(96, 618, 96, 8, OR, shape='rect', radius=0, anim='wipe', delay=0.6),
    T(96, 652, 720, 120, '출동부터 지휘권 이양까지,<br>13개 지표를 현장 순서대로', 36, '#E6E9F2', 700, lh=1.4, delay=0.7),
    T(96, 930, 700, 40, '대상 선착대장(소방위)　·　120분', 26, '#E6E9F2', 600, anim='fade', delay=0.9),
], '[시간] 1분 · 클릭 없음\n표지 그림(사용자가 만든 생성 그림 · 미니어처 그림체)이 천천히 다가오고, 3층 불빛 · 연기 · 경광등이 움직인다: 펌프차와 물탱크차가 화재가 난 4층 빌라 앞에 막 도착한 장면 — 오늘 교육 전체가 이 한 현장을 따라간다.\n"오늘은 실기평가표 13개 지표를, 출동하는 순간부터 지휘권을 넘겨줄 때까지 현장 순서대로 따라가 보겠습니다."\n[출처] 장면은 교육용 가상 장면이다(코드로 그린 3D 모형, 축척 아님). 차량 색 · 대원 복장은 「소방 레퍼런스」 교안 기준.', '1분', '도입', bg={'fill': '#E8EDF3', 'off': True}))

# 첫 질문
SL.append(slide('ask', bleed('cmd', (56, 32, 884, 1016)) + head('도입', '평가관은 20분 동안 무엇을 보는가') + [
    T(96, 236, 880, 130, '가상 화재 현장에 <b style="color:%s">혼자</b> 도착했습니다.<br>지금부터 20분, 평가관 세 명이 무전을 듣고 있습니다.' % OR, 34, INK, 700, lh=1.55, ls=-0.02),
    # 그림 속의 나
    S(1338 - 34, 800 - 34, 68, 68, 'rgba(22,160,170,.0)', shape='ellipse', radius=34, stroke=TEAL, sw=4, anim='fade', delay=.9, idle='ripple', idleC='22,160,170', idleP=2.2),
    S(1338 - 120, 690, 240, 50, TEAL, '혼자 도착한 나', 28, '#FFFFFF', radius=10, anim='pop', delay=.6),
    S(1338 - 3, 740, 6, 18, TEAL, shape='rect', radius=0, anim='fade', delay=.6),
    # 듣고 있는 평가관 세 명
    S(96, 404, 124, 124, INK, '평가관', 26, '#FFFFFF', shape='ellipse', radius=62, anim='pop', delay=.9, idle='ripple', idleC='18,35,61', idleP=2.6),
    S(244, 404, 124, 124, INK, '평가관', 26, '#FFFFFF', shape='ellipse', radius=62, anim='pop', delay=1.05, idle='ripple', idleC='18,35,61', idleP=2.6, idleAt=.5),
    S(392, 404, 124, 124, INK, '평가관', 26, '#FFFFFF', shape='ellipse', radius=62, anim='pop', delay=1.2, idle='ripple', idleC='18,35,61', idleP=2.6, idleAt=1),
    T(544, 420, 420, 100, '화면과 무전 음성으로<br>내 행동을 관찰합니다', 28, SUB, 700, lh=1.45, anim='fade', delay=1.3),
    T(96, 556, 400, 34, '흔히 하는 생각', 24, MUTE, 800, step=1, anim='fade'),
    S(96, 596, 388, 128, CARD, shape='round', radius=14, stroke=LINE, sw=2, step=1, anim='rise'),
    S(96, 596, 10, 128, '#9AA3B5', shape='rect', radius=0, step=1, anim='rise'),
    T(130, 610, 340, 100, '불을 얼마나<br>빨리 껐는가?', 30, SUB, 700, lh=1.4, step=1, anim='rise'),
    S(508, 596, 388, 128, CARD, shape='round', radius=14, stroke=LINE, sw=2, step=1, anim='rise', delay=.15),
    S(508, 596, 10, 128, '#9AA3B5', shape='rect', radius=0, step=1, anim='rise', delay=.15),
    T(542, 610, 340, 100, '지시를 얼마나<br>많이 했는가?', 30, SUB, 700, lh=1.4, step=1, anim='rise', delay=.15),
    S(424, 576, 52, 52, RED, '✕', 28, '#FFFFFF', shape='ellipse', radius=26, step=2, anim='pop'),
    S(836, 576, 52, 52, RED, '✕', 28, '#FFFFFF', shape='ellipse', radius=26, step=2, anim='pop', delay=.15),
    T(96, 740, 400, 34, '평가관이 보는 것', 24, OR, 800, step=2, anim='fade', delay=.35),
    S(96, 780, 800, 124, ORL, shape='round', radius=14, stroke=OR, sw=3, step=2, anim='rise', delay=.35),
    S(96, 780, 10, 124, OR, shape='rect', radius=0, step=2, anim='rise', delay=.35),
    T(126, 790, 190, 104, '<span data-count="13">13</span><span style="font-size:32px">가지</span>', 84, OR, 800, lh=1.2, step=2, anim='rise', delay=.35),
    T(330, 800, 550, 90, '정해진 지표를 <b>말과 행동</b>으로<br>보여 주었는가', 30, INK, 700, lh=1.4, ls=-0.02, step=2, anim='rise', delay=.35),
    S(96, 926, 800, 84, INK, '오늘은 그 13가지를 현장 순서대로 봅니다', 30, '#FFFFFF', radius=14, step=3),
], '[시간] 2분 · 클릭 3번\n"가상 화재 현장에 혼자 도착했다고 생각해 보십시오. 평가관은 무엇을 볼까요?" 화면 오른쪽 그림 = 불이 난 빌라 앞에 혼자 선 현장지휘관(나), 왼쪽 동그라미 셋 = 무전을 듣는 평가관. (클릭) 두 가지 흔한 생각. (클릭) 두 생각에 ✕ 가 붙고 답이 나온다 — 평가표에 정해진 13가지 지표. (클릭) 띠.\n"그래서 오늘은 평가표를 외우는 것이 아니라, 평가표가 현장의 어느 순간에 해당하는지를 눈으로 봅니다."\n[출처] 현장지휘관 자격인증 운영매뉴얼(개정안) — 선착대장 자격인증 평가방법(가상 현장지휘 20분, 실기평가관 3명 이상, VR화면 · 무전음성으로 행동 관찰)', '2분', '도입'))

# 진행 순서
AG = [('1부', '평가 방법', '어떻게 평가받는가', '12분'), ('2부', '평가 세부지표', '5항목 · 100점 · 13지표 · ★4', '13분'),
      ('3부', '표준 해설 ① ②', '출동중 상황관리 · 지휘권 확립', '24분'), ('', '쉬는 시간', '', '10분'),
      ('3부', '표준 해설 ③ ④ ⑤', '대응활동 · 의사소통, 지휘권 이양 · 질의응답', '52분'), ('', '핵심 정리', '', '4분')]
els = head('도입', '오늘의 진행 순서', '120분 · 강의')
y = 240
for k, (p, a, b, m) in enumerate(AG):
    rest = a == '쉬는 시간'
    els.append(S(96, y, 1728, 94, '#E9EDF3' if rest else CARD, shape='round', radius=14, stroke=LINE, sw=2, anim='rise', delay=0.07 * k))
    els.append(T(128, y + 24, 120, 46, p, 30, OR, 800, anim='rise', delay=0.07 * k))
    els.append(T(250, y + 22, 520, 50, a, 34, SUB if rest else INK, 800, anim='rise', delay=0.07 * k))
    els.append(T(790, y + 25, 800, 46, b, 30, SUB, 600, anim='rise', delay=0.07 * k))
    els.append(T(1600, y + 22, 190, 50, m, 34, INK, 800, 'right', anim='rise', delay=0.07 * k))
    y += 108
els.append(T(96, 906, 1728, 40, '3부는 가상 화재 현장(3D 장면)을 따라가며, 지표마다 멈춰서 설명합니다.', 28, SUB, 600, anim='fade', delay=0.6))
SL.append(slide('agenda', els, '[시간] 2분 · 클릭 없음\n도입 5분 + 1부 12분 + 2부 13분 + 3부 앞 24분 + 쉬는 시간 10분 + 3부 뒤 52분 + 정리 4분 = 120분.\n쉬는 시간 10분은 교육 운영에 맞춰 넣은 가정이다 — 필요 없으면 이 줄과 쉬는 시간 장을 빼고 3부 시간을 늘린다.\n"3부가 오늘의 본론입니다. 한 현장을 처음부터 끝까지 따라갑니다."', '2분', '도입'))

# ── 1부 평가 방법 ──
SEC1 = '1부 평가 방법'
SL.append(slide('p1', bleed('arrive', (56, 296, 900, 482)) + [T(96, 330, 400, 60, '1부', 44, OR, 800, anim='fade'), T(96, 400, 1600, 130, '선착대장 자격인증,<br>어떻게 평가받는가', 88, INK, 800, lh=1.18, ls=-0.03),
                       T(96, 650, 820, 110, '선착대장이란 · 인증 3단계 · 실기평가 30분<br>평가 방식 · 합격기준', 32, SUB, 600, lh=1.5, delay=0.3)],
                '[시간] 30초 · 클릭 없음\n"먼저 평가가 어떻게 진행되는지 짧게 봅니다."', '1분', SEC1, tr='zoom'))

els = lhead('1부 평가 방법', '선착대장은 가장 먼저 도착한 지휘관이다', 'arrive', city=True)
els += ftag(76.8, 74.8, '선착대장(소방위)', w=270, delay=.6) + ftag(59, 74, '가장 먼저 도착한 출동대', '#3A4A63', w=330, delay=.8)
els += [S(96, 262, 760, 170, CARD, shape='round', radius=14, stroke=LINE, sw=2, anim='rise'), S(96, 262, 10, 170, TEAL, shape='rect', radius=0, anim='rise'),
        T(130, 276, 300, 40, '누구인가', 24, TEAL, 800, anim='rise'),
        T(130, 316, 300, 100, '<b style="color:%s">소방위</b>' % OR, 76, INK, 800, lh=1.15, anim='rise'),
        T(400, 312, 436, 100, '119안전센터 · 구조대 · 지역대의<br>출동대를 지휘하는 <b>팀장</b>', 27, INK, 700, lh=1.5, ls=-0.02, anim='rise', delay=0.15)]
for k, (a, b) in enumerate([('평가의 초점', '신속한 상황대처 · 초기현장 장악 및 보고'), ('평가의 목적', '팀장, 단일 출동대의 장으로서 직무수행능력을 높인다'), ('평가 방식', '<b style="color:%s">실기평가만</b> 본다 — 면접평가 없음' % OR)]):
    y = 446 + k * 142
    key = k == 2   # 마지막 칸(실기평가만)이 이 장의 핵심
    els += [S(96, y, 760, 130, ORL if key else CARD, shape='round', radius=14, stroke=OR if key else LINE, sw=3 if key else 2, step=k + 1, anim='rise'),
            S(96, y, 10, 130, OR if key else TEAL, shape='rect', radius=0, step=k + 1, anim='rise'),
            T(130, y + 14, 700, 40, a, 24, OR if key else TEAL, 800, step=k + 1, anim='rise'),
            T(130, y + 54, 706, 66, b, 29, INK, 700, lh=1.3, ls=-0.02, step=k + 1, anim='rise', delay=.1)]
els.append(lband('지휘팀이 오기 전 몇 분 —<br>그 시간을 지휘하는 사람을 평가한다', 4, 886))
SL.append(slide('who', els, '[시간] 2분 · 클릭 4번\n오른쪽 그림 = 가장 먼저 도착한 출동대와 선착대장(미니어처 그림). "선착대장 자격인증의 대상은 소방위, 출동대를 지휘하는 팀장입니다." (클릭) 평가의 초점 — 신속한 상황대처, 초기현장 장악 및 보고. (클릭) 목적. (클릭) 면접 없이 실기평가만. (클릭) 띠.\n[출처] 현장지휘관 자격인증 운영매뉴얼(개정안) — 평가과정 설계 ➊ 선착대장, 선착대장 자격인증 과정(교육대상 소방위).\n[확인 필요] 근거로 삼은 운영매뉴얼은 개정안이다(시행일이 정해지지 않음). 확정본이 나오면 숫자 · 표현을 대조한다.', '2분', SEC1))

els = head('1부 평가 방법', '인증은 3단계, 마지막이 실기평가다')
ST = [('1단계', '사이버교육', '나라배움터(중앙소방학교)', '60점 이상', '각 과목 40점 이상 ·<br>전 과목 평균 60점 이상'),
      ('2단계', '집합교육', '35시간 이상', '60점 이상', '교육 수료 기준'),
      ('3단계', '실기평가', '가상재난(VR) 현장지휘', '70점 이상', '과정평가형으로<br>운영 가능')]
SH, SC = [120, 200, 280], ['#5C7CA8', TEAL, OR]
SCL = ['#7F99BD', '#3F9AA0', '#F08A4B']   # 디딤판(조금 밝게)
EMPTY = '#C3CBD8'                          # 아직 채워지지 않은 단
def _treads(k):
    """k단으로 오르는 디딤판: (앞면 왼쪽 x, 너비, 높이) — 아랫단(또는 바닥) 위에 놓인다."""
    bx = 96 + k * 592
    return [(bx - 96, 96, 41), (bx - 48, 48, 83)] if k == 0 else [(bx - 132, 132, 27), (bx - 66, 66, 54)]
# 한 사람이 처음부터 끝까지 걸어간다(2026-12-25 사용자 요청): 지휘관이 단 위를 걷는 속도에 맞춰 그 단이 왼쪽부터 색으로 차오르고(게이지),
# 다 차면 다음 단으로 디딤판을 딛고 오른다. 3단계 끝에 닿으면 가슴에 패치가 붙고 「자격인증」 표시가 뜬다. 클릭 없이 장에 들어오면 시작한다.
STRIDE, WT, D0 = 72, .36, .8
SPEED = STRIDE / WT
def _bez(p0, c1, c2, p3, n=24):
    return [tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, c1, c2, p3)) for t in [q / n for q in range(1, n + 1)]]
def _plen(pts):
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))
cur = None; dpath = ''; PL = 0.0; TON, TOFF = [], []
for k in range(3):
    bx = 96 + k * 592
    base = 626 - (SH[k - 1] if k else 0)
    cy = 626 - SH[k] - 10 - 125
    stops = [(tx + 15 + min(tw, 66) / 2, base - th - 10 - 125) for (tx, tw, th) in _treads(k)] + [(bx + 52, cy)]
    if cur is None:
        cur = (stops[0][0] - STRIDE * 2, 626 - 10 - 125); dpath = 'M %.1f %.1f' % cur
        nx = (stops[0][0] - STRIDE, cur[1]); dpath += ' L %.1f %.1f' % nx; PL += _plen([cur, nx]); cur = nx
    for (sx, sy) in stops:   # 한 칸: 발을 먼저 들어(위로) 앞으로 내딛는다
        c1, c2 = (cur[0] + 4, sy - 12), (cur[0] + (sx - cur[0]) * .55, sy - 16)
        dpath += ' C %.1f %.1f %.1f %.1f %.1f %.1f' % (c1 + c2 + (sx, sy)); PL += _plen([cur] + _bez(cur, c1, c2, (sx, sy))); cur = (sx, sy)
    TON.append(round(D0 + PL / SPEED, 2))
    end = (bx + 479, cy) if k == 2 else (bx + 592 - 132 + 15 + 33 - 26, cy)   # 마지막 단은 오른쪽 끝에 서고, 그 앞 단은 다음 디딤판 앞까지
    dpath += ' L %.1f %.1f' % end; PL += _plen([cur, end]); cur = end
    TOFF.append(round(D0 + PL / SPEED, 2))
TEND = TOFF[2]
for k in range(3):
    x = 96 + k * 592
    base = 626 - (SH[k - 1] if k else 0)
    for (tx, tw, th) in _treads(k):
        els.append(S(tx, base - th - 30, tw + 30, th + 30, EMPTY, shape='block', depth=30, anim='rise', dur=.7, delay=.1 * k))
        els.append(S(tx, base - th - 30, tw + 30, th + 30, SCL[k], shape='block', depth=30, anim='fade', dur=.5, delay=round(TON[k] - .9, 2)))
    els.append(S(x, 626 - SH[k] - 30, 574, SH[k] + 30, EMPTY, shape='block', depth=30, anim='rise', dur=.7, delay=.1 * k))
    els.append(S(x, 626 - SH[k] - 30, 574, SH[k] + 30, SC[k], shape='block', depth=30, anim='wipe', ease='linear', delay=TON[k], dur=round(TOFF[k] - TON[k], 2)))
    els.append(T(x, 626 - SH[k] + (SH[k] - 120) / 2, 544, 120, '<span style="font-size:96px;opacity:.95">%d</span><span style="font-size:34px">단계</span>' % (k + 1), 34, '#FFFFFF', 600, 'center', lh=1.25, anim='fade', delay=.1 * k + .3))
    els.append(S(x + (40 if k == 2 else 150), 626 - SH[k] - 96, 244, 54, INK, '<span data-count="%s">%s</span>점 이상' % (ST[k][3][:2], ST[k][3][:2]), 30, '#FFFFFF', radius=27, anim='pop', delay=TOFF[k], emph='pulse'))
els.append(dict(type='image', src='media/iso/fig-cmdr.png', x=cur[0] - 55, y=cur[1] - 125, w=110, h=250, fit='contain', anim='path', path=dpath, delay=D0, dur=round(PL / SPEED, 2), ease='linear', walk=True, walkHip=55, walkT=WT, walkAmp=1.9))
els.append(dict(type='image', src='media/firstin-patch-iic.png', x=1659, y=170, w=200, h=63, fit='contain', anim='pop', delay=round(TEND + .3, 2)))
els.append(S(1390, 96, 250, 56, OR, '자격인증', 30, '#FFFFFF', radius=28, anim='pop', delay=round(TEND + .8, 2), idle='ripple', idleC='232,89,12', idleP=2.4))
for k, (a, b, c, d_, e) in enumerate(ST):
    x = 96 + k * 592
    last = k == 2
    kw = dict(anim='rise', delay=TON[k])
    els.append(S(x, 650, 544, 250, ORL if last else CARD, shape='round', radius=16, stroke=OR if last else LINE, sw=3 if last else 2, **kw))
    els.append(T(x + 32, 668, 300, 40, a, 26, OR if last else TEAL, 800, **kw))
    els.append(T(x + 32, 706, 300, 60, b, 42, INK, 800, lh=1.2, **kw))
    els.append(T(x + 300, 676, 214, 70, d_, 40, OR if last else INK, 800, 'right', lh=1.2, ls=-0.02, **kw))
    els.append(T(x + 32, 768, 480, 40, c, 26, SUB, 700, **kw))
    els.append(T(x + 32, 808, 480, 80, e, 25, SUB, 600, lh=1.35, ls=-0.02, **kw))
els.append(band('오늘 교육은 3단계 — 실기평가 70점을 넘기 위한 해설이다', 1))
print('6장 걷는 시간', TON, TOFF)
SL.append(slide('stage3', els, '[시간] 2분 · 클릭 1번\n장에 들어오면 저절로 시작한다(약 12초): 정면을 보는 미니어처 현장지휘관 한 사람이 왼쪽에서 걸어 들어와 디딤판을 딛고 1 → 2 → 3단계를 끝까지 걸어 오른다. 지휘관이 단 위를 걷는 속도에 맞춰 그 단이 왼쪽부터 색으로 차오르고(게이지), 다 차면 합격 기준(60 · 60 · 70점)이 뜬다. 3단계 끝에 닿으면 가슴에 「현장지휘관 Ⅰ」 패치가 붙고 「자격인증」 표시가 뜬다(패치는 사용자가 준 사진을 보고 그린 그림). 지휘관이 걷는 동안 단계 설명을 이어서 말한다.\n1단계 사이버교육 — 60점 이상 → 2단계 집합교육 35시간 이상 — 60점 이상 → 3단계 실기평가 — 70점 이상. (클릭) 띠.\n[출처] 현장지휘관 자격인증 운영매뉴얼(개정안) — 선착대장 자격인증 과정(평가절차: 사이버교육 → 집합교육 → 실기평가, 교육시간 35시간 이상), 사이버교육 합격기준(각 과목 40점 이상, 전 과목 평균 60점 이상).', '2분', SEC1))

els = head('1부 평가 방법', '실기평가는 한 사람에 약 30분이다')
TL = [('5분', '평가 안내', '가상환경 추첨', 5, '#5C7CA8'), ('20분', '가상(VR) 현장지휘', '상황관리 · 대응활동 · 인명구조 및 대원 안전', 20, OR), ('5분', '질의응답', '확인하지 못한 역량을 추가 평가', 5, '#55627A')]
bx = 96
els.append(dict(plate('entry', kb='zoom-in', anim='zoom'), x=384, y=204, w=1124, h=196, px=100, py=80, zoom=1.15, radius=16, step=2, delay=0.3))
els.append(S(404, 238, 400, 128, 'rgba(18,35,61,.86)', shape='round', radius=12, step=2, anim='fade', delay=.6))
els.append(T(430, 252, 440, 100, '펌프차가 물을 보내고,<br>대원이 건물로 진입한다', 28, '#FFFFFF', 800, lh=1.45, ls=-0.02, step=2, anim='fade', delay=.7))
for k, (m, a, b, n, col) in enumerate(TL):
    w = 1728 * n / 30
    els.append(S(bx, 414, w + (26 if k < 2 else 0), 150, col, '<span style="font-size:60px"><span data-count="%d">%d</span>분</span>' % (n, n), 60, '#FFFFFF', shape='block', depth=26, step=k + 1, anim='wipe', dur=.9))
    els.append(T(bx, 356 if k != 1 else 572, w, 40, a, 26, INK if k != 1 else OR, 800, 'center', step=k + 1, anim='fade', delay=.4))
    bx += w
for t, x in ((0, 96), (5, 384), (25, 1536), (30, 1824)):
    els.append(T(x - 60, 572, 120, 36, '%d분' % t, 24, MUTE, 700, 'center', anim='fade'))
for k, (m, a, b, n, col) in enumerate(TL):
    kw = {'step': k + 1}
    if k < 2: kw['exit'] = k + 2
    els.append(T(96, 610, 1728, 50, '<b style="color:%s">%s</b>　%s' % (OR if k == 1 else INK, a, b), 30, SUB, 600, 'center', **kw))
els.append(S(96, 690, 1728, 180, CARD, shape='round', radius=16, stroke=LINE, sw=2, step=4))
els.append(T(136, 716, 1650, 44, '평가표로 보면', 28, TEAL, 800, step=4))
els.append(T(136, 770, 1650, 90, '가상 현장지휘 20분 = 평가항목 ①~④ <b style="color:%s">90점</b>　·　질의응답 5분 = 평가항목 ⑤ <b style="color:%s">10점</b>' % (OR, OR), 34, INK, 700, step=4))
els.append(band('20분 안에 12개 지표를 보여 줘야 한다 — 순서를 몸에 익혀야 하는 이유', 5))
SL.append(slide('time30', els, '[시간] 2분 · 클릭 5번\n위쪽 입체 띠: 30분을 길이로 나눈 띠(5 · 20 · 5)가 클릭마다 자란다. 20분 구간 위 그림 = 가상 현장지휘 장면(미니어처 그림 — 펌프차와 건물로 진입하는 대원이 함께 보인다).\n(클릭) 평가 안내 5분 — 가상환경을 추첨한다. (클릭) 가상(VR) 현장지휘 20분. (클릭) 질의응답 5분. (클릭) 평가표와 잇기: ①~④ 항목 90점(7+20+49+14)은 현장지휘에서, ⑤ 질의응답 10점. (클릭) 띠.\n"20분에 지표 12개입니다. 하나에 2분이 채 안 됩니다."\n[출처] 현장지휘관 자격인증 운영매뉴얼(개정안) — 선착대장 자격인증 평가방법: 평가안내 5분 → 현장지휘 20분 → 질의응답 5분. 「약 30분」은 세 시간을 더한 값이다.', '2분', SEC1))

els = lhead('1부 평가 방법', '가상 재난 현장에서, 무전으로 평가받는다', 'cmd', city=True)
HOW = [('가상환경 추첨', '5개 가상 재난환경 가운데 <b>1개를 추첨</b>한 뒤 시작<br>예시: 노래방 · 고시원 · 공사장 · 빌라 · 아파트'),
       ('관찰 방식', 'VR 화면과 <b>무전 음성</b>으로 행동을 관찰<br>음성 인터뷰 — 서로 얼굴을 보지 않는다(상호 블라인드)'),
       ('돌발 상황', '절차대로 지휘하는 중에 <b>위기 상황이 갑자기</b> 주어진다'),
       ('평가관', '실기평가관 <b>3명 이상</b> — 운영기관 밖의 평가관 1명 이상')]
TAGS = [ftag(66, 18, '추첨된 가상 재난환경', '#3A4A63', w=310, step=1, delay=.3), ftag(69.7, 72.5, '무전으로 말한다', w=250, step=2, delay=.3), ftag(65.2, 42, '돌발 위기 상황', OR, w=240, step=3, delay=.3), []]
for k, (a, b) in enumerate(HOW):
    y = 262 + k * 156
    key = k == 2   # 돌발 상황 = 주황
    els.append(S(96, y, 760, 146, ORL if key else CARD, shape='round', radius=14, stroke=OR if key else LINE, sw=3 if key else 2, step=k + 1, anim='rise'))
    els.append(S(96, y, 10, 146, OR if key else INK, shape='rect', radius=0, step=k + 1, anim='rise'))
    els.append(S(126, y + 14, 40, 40, OR if key else INK, shape='ellipse', radius=20, step=k + 1, anim='pop', delay=.15))
    els.append(T(126, y + 15, 40, 38, str(k + 1), 26, '#FFFFFF', 800, 'center', lh=1.4, step=k + 1, anim='pop', delay=.15))
    els.append(T(180, y + 12, 650, 44, a, 30, OR if key else INK, 800, step=k + 1, anim='rise'))
    els.append(T(130, y + 62, 706, 80, b, 24, SUB, 600, lh=1.4, ls=-0.03, step=k + 1, anim='rise', delay=.1))
    els += TAGS[k]
els.append(lband('말하지 않은 판단은 평가관에게 보이지 않는다<br>— 무전으로 말해야 점수다', 5, 890))
SL.append(slide('how', els, '[시간] 3분 · 클릭 5번\n(클릭) 가상환경 5개 중 1개 추첨. (클릭) VR 화면 · 무전 음성으로 관찰, 음성 인터뷰는 상호 블라인드. (클릭) 돌발 위기 상황 부여. (클릭) 실기평가관 3명 이상. (클릭) 띠.\n"머릿속으로만 판단하면 평가관은 알 수 없습니다. 오늘 3부에서 장면마다 무전 예시를 함께 보는 이유입니다."\n[출처] 현장지휘관 자격인증 운영매뉴얼(개정안) — 제5장 인증평가 공통사항(가상재난 시뮬레이션 평가방법, 평가관 구성). 가상환경 다섯 가지는 매뉴얼의 예시다.', '3분', SEC1))

els = lhead('1부 평가 방법', '합격은 두 조건을 모두 채워야 한다', 'after', city=True)
GX, GW, GY = 124, 712, 404   # 70점 합격선 게이지(0~100)
els += [S(96, 262, 760, 196, CARD, shape='round', radius=16, stroke=LINE, sw=2, step=1), T(124, 274, 300, 40, '조건 1', 26, TEAL, 800, step=1),
        T(124, 306, 420, 96, '<span data-count="70">70</span>점 이상', 72, INK, 800, lh=1.15, step=1), T(540, 316, 296, 80, '100점 만점에서<br>70점 이상 득점', 26, SUB, 600, 'right', lh=1.4, step=1),
        S(GX, GY, GW, 20, '#DCE2EA', shape='round', radius=10, step=1, anim='fade'),
        S(GX, GY, GW * .7, 20, '#8FA6C6', shape='round', radius=10, step=1, anim='wipe', delay=.35, dur=1.3),
        S(GX + GW * .7, GY, GW * .3, 20, TEAL, shape='round', radius=10, step=1, anim='wipe', delay=1.7, dur=.6),
        S(GX + GW * .7 - 3, GY - 10, 6, 32, OR, shape='rect', radius=0, step=1, anim='pop', delay=1.6),
        T(GX, GY + 24, 80, 30, '0', 24, MUTE, 700, step=1, anim='fade', delay=.3),
        T(GX + GW * .7 - 110, GY + 26, 220, 30, '합격선 70점', 24, OR, 800, 'center', step=1, anim='fade', delay=1.6),
        T(GX + GW - 80, GY + 24, 80, 30, '100', 24, MUTE, 700, 'right', step=1, anim='fade', delay=.3),
        S(96, 470, 760, 200, ORL, shape='round', radius=16, stroke=OR, sw=3, step=2), T(124, 480, 300, 40, '조건 2', 26, OR, 800, step=2),
        T(124, 516, 712, 60, '주요행동지표에 \'최저점\'이 없을 것', 40, INK, 800, lh=1.3, ls=-0.02, step=2),
        T(124, 580, 712, 84, '주요행동지표 4개 중 <b>어느 하나라도</b><br>평가관 <b>과반수</b>가 최저점을 주면 불합격', 27, SUB, 600, lh=1.45, ls=-0.02, step=2),
        S(96, 682, 760, 196, CARD, shape='round', radius=16, stroke=LINE, sw=2, step=3),
        T(124, 692, 700, 40, '함께 알아 둘 것', 26, TEAL, 800, step=3),
        T(124, 732, 716, 140, '결과는 평가 기간이 끝나고 <b>10일 이내</b> 개별 통보<br><b>2회 연속 불합격</b>(미응시 포함)이면 바로 다음 회차 응시 불가<br>인증을 받은 다음 해부터 <b>2년마다 보수교육</b>', 24, INK, 600, lh=1.5, ls=-0.03, step=3),
        lband('총점이 70점을 넘어도,<br>주요행동지표 하나에서 떨어질 수 있다', 4, 890)]
SL.append(slide('pass', els, '[시간] 2분 · 클릭 4번\n(클릭) 조건 1 — 100점 만점에 70점 이상. 아래 게이지가 0에서 70까지 차오르고 합격선(주황)이 서며, 70~100 구간(청록)이 합격 구간이다. (클릭) 조건 2 — 주요행동지표 중 어느 하나라도 평가관 과반수의 최저점 평정이 없을 것. (클릭) 결과 통보 10일 이내, 2회 연속 불합격 시 다음 회차 응시 불가(질병 등 정당한 사유 제외), 보수교육 2년마다. (클릭) 띠.\n"그래서 2부에서 주요행동지표 4개가 무엇인지부터 봅니다."\n[출처] 현장지휘관 자격인증 운영매뉴얼(개정안) — 선착대장 합격기준, 합격자 관리, 응시제한.\n[확인 필요] 매뉴얼은 "평가지표별 점수제(1~10점까지 정수로 채점)"라고 하는데, 배점이 5점 · 7점인 지표를 어떻게 환산하는지와 \'최저점\'이 몇 점을 뜻하는지는 매뉴얼에 없다 — 운영기관에 확인한 뒤 설명한다(화면에는 넣지 않았다).', '2분', SEC1))

# ── 2부 세부지표 ──
SEC2 = '2부 평가 세부지표'
SL.append(slide('p2', [plate('cmd-w-f', kb='zoom-in')] + [S(56, 772, 1060, 262, 'rgba(255,255,255,.95)', shape='round', radius=16, stroke=LINE, sw=2, anim='rise'),   # 주택가 그림 위라 글 뒤에 흰 받침
                       T(96, 796, 400, 50, '2부', 36, OR, 800, anim='fade'), T(96, 846, 1000, 84, '실기평가표, 숫자 넷으로 읽는다', 62, INK, 800, ls=-0.03),
                       T(96, 950, 1000, 50, '평가항목 5개 · 100점 만점 · 지표 13개 · 주요행동지표 4개', 32, SUB, 600, delay=0.3)],
                '[시간] 30초 · 클릭 없음\n"이제 평가표 자체를 봅니다. 숫자 네 개만 기억하면 됩니다."', '1분', SEC2, tr='zoom'))

els = head('2부 평가 세부지표', '5 · 100 · 13 · 4 — 평가표의 뼈대', '칸이 짙을수록 배점이 크다')
N4 = [('5', '개', '평가항목', INK), ('100', '점', '만점 · 합격선 70점', INK), ('13', '개', '행동지표', INK), ('4', '개', '★ 주요행동지표', OR)]
for k, (n, u, a, col) in enumerate(N4):
    x = 96 + k * 438
    star = k == 3
    els.append(S(x, 236, 414, 150, ORL if star else CARD, shape='round', radius=14, stroke=OR if star else LINE, sw=3 if star else 2, step=k + 1, anim='rise'))
    els.append(T(x + 24, 246, 190, 130, '<span data-count="%s">%s</span><span style="font-size:34px">%s</span>' % (n, n, u), 92, col, 800, lh=1.3, step=k + 1, anim='rise'))
    els.append(T(x + 196, 282, 204, 70, a.replace(' · ', '<br>'), 26, col if star else SUB, 800, 'right', lh=1.3, ls=-0.03, step=k + 1, anim='rise'))
# 배점 색 격자(히트맵): 줄 = 평가항목 5개, 칸 = 지표 13개, 색 = 배점(5 · 7 · 10), 주황 테두리 = 주요행동지표
HEAT = {5: ('#C9D6E8', INK), 7: ('#7F9BC4', '#FFFFFF'), 10: ('#2F4F82', '#FFFFFF')}
GY, RH, CW = 420, 86, 180
for gi, (g, gname, gpt) in enumerate(GROUPS):
    y = GY + gi * RH
    els.append(T(96, y + 16, 330, 44, '%s %s' % (CIRC[gi], gname), 26, INK, 800, ls=-0.03, step=1, anim='fade', delay=.1 * gi))
    row = [i for i in IND if i['g'] == g]
    for n, i in enumerate(row):
        x = 440 + n * (CW + 8)
        els.append(S(x, y, CW, RH - 12, '#E3E8EF', shape='round', radius=10, step=1, anim='fade', delay=.1 * gi))
        els.append(S(x, y, CW, RH - 12, HEAT[i['pt']][0], '%d' % i['pt'], 32, HEAT[i['pt']][1], shape='round', radius=10, step=2, anim='pop', delay=round(.1 * gi + .07 * n, 2), dur=.4))
        if i['star']:
            els.append(S(x - 4, y - 4, CW + 8, RH - 4, 'rgba(0,0,0,0)', shape='round', radius=13, stroke=OR, sw=6, step=4, anim='pop', delay=.12 * n))
            els.append(T(x + 10, y + 6, 40, 36, '★', 26, '#FFD9BF', 800, step=4, anim='pop', delay=.12 * n))
    els.append(T(1576, y + 14, 120, 48, '<span data-count="%d">%d</span>점' % (gpt, gpt), 30, INK, 800, 'right', step=2, anim='fade', delay=.1 * gi + .3))
    els.append(T(1700, y + 18, 124, 44, '지표 %d개' % len(row), 25, SUB, 700, 'right', step=3, anim='rise', delay=.1 * gi))
for k, (pt, lab) in enumerate(((5, '5점'), (7, '7점'), (10, '10점'))):
    els.append(S(440 + k * 150, 856, 36, 36, HEAT[pt][0], shape='round', radius=8, step=2, anim='fade', delay=.6))
    els.append(T(484 + k * 150, 856, 100, 36, lab, 24, SUB, 700, step=2, anim='fade', delay=.6))
els.append(S(896, 858, 36, 32, 'rgba(0,0,0,0)', shape='round', radius=8, stroke=OR, sw=5, step=4, anim='fade'))
els.append(T(944, 856, 400, 36, '주황 테두리 ★ = 주요행동지표', 24, OR, 800, step=4, anim='fade'))
els.append(band('5개 항목 안에 13개 지표, 그 가운데 4개가 합격을 가른다', 5))
SL.append(slide('four', els, '[시간] 2분 · 클릭 5번\n아래 색 격자: 줄 = 평가항목, 칸 = 지표, 칸의 색 = 배점(5 · 7 · 10점, 짙을수록 큼).\n(클릭) 평가항목 5개 — 다섯 줄과 빈 칸. (클릭) 100점 만점 — 칸마다 배점과 색, 줄 끝에 항목 점수(7 · 20 · 49 · 14 · 10). (클릭) 행동지표 13개 — 줄마다 지표 수(1 · 3 · 6 · 2 · 1). (클릭) 주요행동지표 4개 — 주황 테두리. (클릭) 띠.\n[출처] 현장지휘관 자격인증 운영매뉴얼(개정안) — 선착대장 자격인증 평가세부지표(5개 평가항목 13개 행동지표, 주요행동지표 4개).', '2분', SEC2))

els = head('2부 평가 세부지표', '100점의 절반이 대응활동이다')
U, BD, BASE = 10, 22, 872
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
        els.append(S(x, BASE - cum - h - BD, 172 + BD, h + BD, OR if i['star'] else GL[gi], ('★ ' if i['star'] else '') + '%d' % i['pt'], 28, '#FFFFFF' if i['star'] else INK, shape='block', depth=BD, step=st, anim='drop', delay=round(d0 + .16 * n, 2), dur=.55))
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
        band('도착해서 선언하고 보고한 뒤 — 대응활동 49점이 승부처', 5)]
SL.append(slide('bar100', els, '[시간] 2분 · 클릭 5번\n왼쪽 입체 탑: 평가항목 5개가 탑, 지표 13개가 층이다. 층의 높이가 배점이고 주황 ★ 층이 주요행동지표 4개다(층 안 숫자 = 배점). 탑은 오른쪽 카드와 같은 클릭에 아래 층부터 쌓이고, 위쪽 「누적」 숫자가 27 → 76 → 100 으로 올라간다.\n(클릭) 탑 다섯 자리와 이름. (클릭) 도착 전후 27점. (클릭) 대응활동 49점 — 지표 6개, 주요행동지표 4개 중 3개. (클릭) 소통 · 마무리 24점. (클릭) 띠.\n계산: 7+20=27, 14+10=24, 27+49+24=100.\n[출처] 현장지휘관 자격인증 운영매뉴얼(개정안) — 선착대장 자격인증 평가세부지표.', '2분', SEC2))

els = head('2부 평가 세부지표', '13개 지표를 한 장으로 본다', '왼쪽에서 오른쪽 = 현장 순서')
WHEN = ['출동', '도착', '대응', '소통 · 이양', '평가 뒤']
CWD = 336
els.append(S(96, 262, 1728, 6, '#C5CDD9', shape='rect', radius=0, anim='wipe', dur=1.6))
for gi, (g, gname, gpt) in enumerate(GROUPS):
    x = 96 + gi * (CWD + 12)
    d0 = round(.28 * gi, 2)
    els.append(S(x + CWD / 2 - 13, 252, 26, 26, GCOL[gi], shape='ellipse', radius=13, anim='pop', delay=d0))
    els.append(T(x, 212, CWD, 34, WHEN[gi], 24, SUB, 800, 'center', anim='fade', delay=d0))
    els.append(S(x, 292, CWD, 84, GCOL[gi], shape='round', radius=12, anim='rise', delay=d0))
    els.append(T(x + 16, 300, CWD - 110, 68, '%s %s' % (CIRC[gi], gname.replace(', ', ',<br>')), 26 if len(gname) > 8 else 28, '#FFFFFF', 800, lh=1.25 if len(gname) > 8 else 2.3, ls=-0.03, anim='rise', delay=d0))
    els.append(T(x + CWD - 106, 308, 92, 52, '%d점' % gpt, 30, '#FFFFFF', 800, 'right', lh=1.6, anim='rise', delay=d0))
    for n, i in enumerate([i for i in IND if i['g'] == g]):
        y = 388 + n * 88
        dd = round(d0 + .15 + .08 * n, 2)
        els.append(S(x, y, CWD, 78, CARD, shape='round', radius=10, stroke=LINE, sw=2, anim='rise', delay=dd))
        els.append(S(x, y, 8, 78, GCOL[gi], shape='rect', radius=0, anim='rise', delay=dd))
        if i['star']:
            els.append(S(x, y, CWD, 78, ORL, shape='round', radius=10, stroke=OR, sw=4, step=1, anim='pop', delay=.1 * n))
        els.append(T(x + 22, y + 6, CWD - 104, 66, ('<span style="color:%s">★</span> ' % OR if i['star'] else '') + i['name'], 24, INK, 800 if i['star'] else 700, lh=1.3, ls=-0.04, anim='rise', delay=dd))
        els.append(S(x + CWD - 76, y + 17, 64, 44, OR if i['star'] else '#E3E8EF', shape='round', radius=22, anim='rise', delay=dd))
        els.append(T(x + CWD - 86, y + 21, 84, 36, '%d' % i['pt'], 26, '#FFFFFF' if i['star'] else INK, 800, 'center', lh=1.4, anim='rise', delay=dd))
els.append(band('별표 넷: 최초 상황평가 및 보고 · 전술 우선순위 · 임무 지시와 진행 관리 · 인명구조와 대원 안전', 2))
SL.append(slide('table13', els, '[시간] 3분 · 클릭 2번\n평가표 전체를 현장 순서로 펼친 그림이다. 왼쪽에서 오른쪽으로 ① 출동 → ② 도착 → ③ 대응(지표 6개) → ④ 소통 · 이양 → ⑤ 질의응답, 칸 오른쪽 동그라미 = 배점. 위 줄의 낱말(출동 · 도착 · 대응 · 소통 · 이양 · 평가 뒤)은 순서를 읽기 쉽게 붙인 말이다. (클릭) 주요행동지표 4개가 주황으로 바뀐다. (클릭) 띠.\n"3부에서는 이 순서 그대로 내려갑니다."\n[출처] 현장지휘관 자격인증 운영매뉴얼(개정안) — 선착대장 자격인증 평가세부지표 · 선착대장 실기평가표 해설집.', '3분', SEC2))

els = lhead('2부 평가 세부지표', '주요행동지표 4개 — 여기서 합격이 갈린다', 'cmd', city=True)
ST4 = [i for i in IND if i['star']]
WHY = ['본 것을 틀에 맞춰 말하는가', '무엇을 먼저 할지 아는가', '지시하고, 되는지 확인하는가', '사람을 구하고, 대원을 지키는가']
TG4 = [ftag(69.7, 72.5, '① 본 것을 보고한다', w=290, step=1, delay=.3), ftag(65.2, 42, '② 무엇을 먼저 할지', OR, w=290, step=2, delay=.3),
       ftag(87.5, 68, '③ 지시하고 확인한다', '#3A4A63', w=300, step=3, delay=.3), ftag(66, 27, '④ 구하고, 지킨다', OR, w=270, step=4, delay=.3)]
for k, i in enumerate(ST4):
    y = 262 + k * 156
    els.append(S(96, y, 760, 146, CARD, shape='round', radius=14, stroke=LINE, sw=2, step=k + 1, anim='rise'))
    els.append(S(96, y, 10, 146, OR, shape='rect', radius=0, step=k + 1, anim='rise'))
    els.append(T(130, y + 12, 560, 40, '<span style="color:%s">★</span> %s %s' % (OR, CIRC[i['g'] - 1], GROUPS[i['g'] - 1][1]), 25, SUB, 700, step=k + 1, anim='rise'))
    els.append(T(686, y + 6, 150, 50, '<span data-count="10">10</span><span style="font-size:26px">점</span>', 40, OR, 800, 'right', step=k + 1, anim='rise'))
    els.append(T(130, y + 50, 706, 48, i['name'], 33, INK, 800, lh=1.25, ls=-0.03, step=k + 1, anim='rise'))
    els.append(T(130, y + 100, 706, 40, WHY[k], 26, TEAL, 700, step=k + 1, anim='rise', delay=.1))
    els += TG4[k]
els.append(lband('4개 × 10점 = 40점 — 그리고 하나라도<br>과반수 최저점이면 불합격', 5, 890))
SL.append(slide('star4', els, '[시간] 3분 · 클릭 5번\n(클릭) ② 최초 상황평가 및 보고. (클릭) ③ 전술 우선순위 관리 및 대응. (클릭) ③ 출동대 임무 지시 및 진행상황 관리. (클릭) ③ 인명구조 적절성 및 대원 안전관리. (클릭) 띠.\n카드 아래 청록색 한 줄은 지표의 뜻을 강사가 풀어 쓴 말이다(문서의 표현이 아님).\n[출처] 현장지휘관 자격인증 운영매뉴얼(개정안) — 선착대장 자격인증 평가세부지표(주요행동지표 4개) · 합격기준.', '3분', SEC2))

els = head('2부 평가 세부지표', '배점은 세 가지 — 10점 · 7점 · 5점')
TIER = [(10, OR), (7, TEAL), (5, '#5C7CA8')]
y = 250
els.append(dict(plate('entry', kb='zoom-in', anim='zoom'), x=1250, y=250, w=574, h=644, px=72, py=52, zoom=1.25, radius=16))
for k, (pt, col) in enumerate(TIER):
    lst = [i for i in IND if i['pt'] == pt]
    els.append(S(96, y, 1130, 200, CARD, shape='round', radius=16, stroke=LINE, sw=2, step=k + 1))
    els.append(S(96, y, 210, 200, col, '%d<span style="font-size:36px">점</span>' % pt, 84, '#FFFFFF', shape='round', radius=16, step=k + 1))
    els.append(T(334, y + 18, 500, 50, '%d개 지표 = <b style="color:%s">%d점</b>' % (len(lst), col, pt * len(lst)), 32, INK, 800, step=k + 1))
    els.append(T(334, y + 70, 870, 124, '　·　'.join(('<span style="color:%s">★</span>' % OR if i['star'] else '') + i['name'] for i in lst), 26, SUB, 600, lh=1.45, ls=-0.03, step=k + 1))
    y += 222
els.append(band('10점 지표 다섯 개가 50점 — 주요행동지표 넷과 질의응답', 4))
SL.append(slide('tier', els, '[시간] 2분 · 클릭 4번\n(클릭) 10점 지표 5개 = 50점(주요행동지표 4개 + 질의응답). (클릭) 7점 지표 5개 = 35점. (클릭) 5점 지표 3개 = 15점. (클릭) 띠.\n계산: 50+35+15=100.\n"배점이 큰 것부터 확실히 하십시오."\n[출처] 현장지휘관 자격인증 운영매뉴얼(개정안) — 선착대장 자격인증 평가세부지표(배점은 평가표 그대로, 묶음은 교안에서 정리한 것).', '2분', SEC2))

# ── 3부 ──
SEC3 = '3부 표준 해설'
SL.append(slide('p3', bleed('entry', (56, 266, 900, 500)) + [T(96, 300, 400, 60, '3부', 44, OR, 800, anim='fade'), T(96, 370, 860, 130, '실기 평가표 표준 해설<br>한 현장을 끝까지', 76, INK, 800, lh=1.18, ls=-0.03),
                       T(96, 630, 1700, 100, '화면 왼쪽은 가상 화재 현장, 오른쪽은 실기평가표.<br>지표마다 멈추고 → 무전 예시 → 해설 순서로 갑니다.', 32, SUB, 600, lh=1.5, delay=0.3)],
                '[시간] 30초 · 클릭 없음\n"이제 본론입니다. 한 현장을 출동부터 지휘권 이양까지 따라갑니다."', '1분', SEC3, tr='zoom'))

# 오늘의 현장
els = [splate('arrive')] + ptag(59, 70, '펌프차', OR) + ptag(86, 57, '물탱크차', OR) + ptag(77, 73.5, '현장지휘관(나)', TEAL) + ptag(64.8, 38, '3층 발화', '#C8452C') + ptag(64.8, 25, '4층 구조대상자', INK) + [
       S(40, 28, 1262, 88, 'rgba(255,255,255,.95)', shape='round', radius=14, stroke=LINE, sw=2, anim='none'),
       T(68, 44, 1200, 56, '오늘의 현장 — 4층 빌라, 3층에서 불이 났다', 40, INK, 800, ls=-0.02, anim='none'),
       S(1332, 24, 556, 1032, 'rgba(255,255,255,.97)', shape='round', radius=16, stroke=LINE, sw=2, anim='none'),
       T(1360, 44, 500, 44, '가상 시나리오', 28, TEAL, 800, anim='none')]
SCN = [('건물', '빌라(다세대주택) 4층<br>3층에서 발화'), ('구조대상자', '4층 창가 1명<br>옥상 1명(드론으로 뒤에 발견)'), ('선착대', '펌프차 1 · 물탱크차 1'), ('후착대', '펌프차 1(후착 펌프차)<br>이어서 구급 · 구조 · 지휘팀'), ('나', '선착대장 = 펌프차장')]
y = 104
for k, (a, b) in enumerate(SCN):
    els.append(T(1360, y, 500, 36, a, 24, OR, 800, anim='fade', delay=0.1 * k))
    els.append(T(1360, y + 38, 500, 84, b, 28, INK, 700, lh=1.36, anim='fade', delay=0.1 * k))
    y += 142 if '<br>' in b else 104
els.append(S(1356, 880, 508, 150, ORL, '차량 편성 · 무전 문구는<br>설명을 위한 <b>가상 예시</b>입니다', 26, INK, radius=12, weight=600, anim='fade'))
els.append(S(40, 868, 1262, 150, 'rgba(18,35,61,.95)', shape='round', radius=14, anim='none'))
els.append(T(68, 884, 1206, 120, '<span style="color:#8FDCE6;font-weight:800">보는 법</span>　사람 위 청록색 표식 = 현장지휘관(나). 주황 차량 = 펌프차 · 물탱크차. 건물 정면(도로 쪽)이 A방면입니다.', 28, '#FFFFFF', 600, lh=1.42, anim='fade'))
SL.append(slide('scenario', els, '[시간] 2분 · 클릭 없음\n"오늘 따라갈 현장입니다. 운영매뉴얼의 가상환경 예시 다섯 가지 가운데 빌라를 골랐습니다."\n4층 빌라의 3층에서 불이 났고 구조대상자는 2명이다 — 4층 창가 1명(도착 때 보임), 옥상 1명(도착 때는 안 보이고 위험성 평가 장면에서 드론으로 찾는다 — 2026-12-25 사용자 결정으로 시나리오에 넣음). 선착대는 펌프차와 물탱크차.\n[주의] 차량 · 인원 편성, 무전 문구는 모두 설명을 위한 가상 예시다. 실제 평가의 가상환경은 추첨으로 정해지며 이 장면과 다르다. 장면은 축척이 아니다.\n[출처] 가상환경 예시(빌라) — 현장지휘관 자격인증 운영매뉴얼(개정안). 차량 색 · 대원 복장 — 「소방 레퍼런스」 교안.', '2분', SEC3, bg={'fill': '#D0D0E2', 'off': True}))

for g, _, _ in GROUPS:
    if g == 3:
        SL.append(slide('break', [T(96, 360, 1728, 150, '쉬는 시간', 120, INK, 800, 'center', lh=1.2),
                                  T(96, 540, 1728, 60, '10분 뒤, ③ 대응활동 49점부터 이어 갑니다', 36, SUB, 600, 'center', delay=0.2),
                                  {'id': 'brk-clock', 'type': 'widget', 'kind': 'countdown', 'sec': 600, 'x': 870, 'y': 680, 'w': 180, 'h': 180, 'anim': 'fade'}],
                        '[시간] 10분\n쉬는 시간 10분은 가정이다. 필요 없으면 이 장을 숨기거나 지운다. 화면의 시계는 10분 카운트다운이다.', '10분', '쉬는 시간'))
    SL.append(divider(g))
    for i in IND:
        if i['g'] == g:
            SL.append(scene_slide(i))
            SL.append(explain_slide(i))

# ── 정리 ──
SECE = '정리'
els = head('정리', '20분의 흐름 — 지표 13개가 한 줄로 이어진다')
FLOW = [('출동 중', [0]), ('도착', [1, 2, 3]), ('대응', [4, 5, 6, 7, 8, 9]), ('소통 · 이양', [10, 11]), ('질의응답', [12])]
x = 96
for k, (a, idx) in enumerate(FLOW):
    ww = [250, 330, 520, 330, 250][k]
    els.append(S(x, 250, ww - 14, 64, GCOL[k], a, 30, '#FFFFFF', radius=10, step=k + 1, anim='wipe'))
    y = 330
    for j in idx:
        i = IND[j]
        els.append(S(x, y, ww - 14, 86, ORL if i['star'] else CARD, shape='round', radius=10, stroke=OR if i['star'] else LINE, sw=3 if i['star'] else 2, step=k + 1))
        nm = {'출동중 정보수집 및 전파': '정보수집 ·<br>전파', '지휘권 선언': '지휘권 선언', '최초 상황평가 및 보고': '★ 최초 상황평가<br>및 보고', '상황평가에 따른 전략 결정': '전략 결정',
              '전술 우선순위 관리 및 대응': '★ 전술 우선순위 관리 및 대응', '소방력 배치 및 급수체계 운영': '소방력 배치 · 급수체계', '출동대 임무 지시 및 진행상황 관리': '★ 임무 지시 · 진행상황 관리',
              '추가 자원(소방력 · 유관기관) 요청': '추가 자원 요청', '위험성 평가 및 조치': '위험성 평가 및 조치', '인명구조 적절성 및 대원 안전관리': '★ 인명구조 · 대원 안전관리',
              '효율적 의사 소통 및 무전통제': '의사소통 ·<br>무전통제', '지휘권 이양': '지휘권 이양', '평가 전반에 관한 사항': '평가 전반<br>질의'}[i['name']]
        els.append(T(x + 10, y + (8 if '<br>' in nm else 24), ww - 34, 76, nm, 25, INK, 700, 'center', lh=1.3, ls=-0.03, step=k + 1))
        y += 96
    x += ww
els.append(band('평가표는 외우는 표가 아니라, 현장에서 일어나는 순서다', 6))
SL.append(slide('flow', els, '[시간] 2분 · 클릭 6번\n(클릭) 출동 중 → (클릭) 도착 → (클릭) 대응 → (클릭) 소통 · 이양 → (클릭) 질의응답. (클릭) 띠.\n"오늘 본 13개 지표를 현장 순서로 다시 놓은 것입니다. 별표 넷은 주황 테두리입니다."\n[출처] 선착대장 실기평가표 해설집의 지표 순서.', '2분', SECE))

els = head('정리', '오늘 가져갈 세 가지')
K3 = [('말해야 점수다', '평가관은 무전 음성으로 관찰한다. 판단은 무전으로 말한다.'),
      ('별표 넷을 먼저', '최초 상황평가 및 보고 · 전술 우선순위 · 임무 지시와 진행 관리 · 인명구조와 대원 안전.'),
      ('순서를 익힌다', '출동 → 선언 → 평가 · 보고 → 전략 → 대응 → 소통 → 이양. 20분은 짧다.')]
y = 250
for k, (a, b) in enumerate(K3):
    els.append(S(96, y, 1728, 196, CARD, shape='round', radius=16, stroke=LINE, sw=2, step=k + 1))
    els.append(S(128, y + 48, 100, 100, INK, str(k + 1), 54, '#FFFFFF', shape='ellipse', radius=50, step=k + 1))
    els.append(T(264, y + 32, 1500, 60, a, 44, INK, 800, step=k + 1))
    els.append(T(264, y + 104, 1520, 70, b, 32, SUB, 600, lh=1.4, ls=-0.02, step=k + 1))
    y += 220
els.append(band('70점 이상, 그리고 주요행동지표에 최저점 없이', 4))
SL.append(slide('keep3', els, '[시간] 2분 · 클릭 4번\n(클릭) 말해야 점수다. (클릭) 별표 넷을 먼저. (클릭) 순서를 익힌다. (클릭) 띠 — 합격기준을 다시 한 번.\n질문을 받고 마친다.\n[출처] 현장지휘관 자격인증 운영매뉴얼(개정안) — 평가방법 · 합격기준.', '2분', SECE))

# ───────────────────────── 저장 ─────────────────────────
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
deck = {'app': 'taestep', 'v': 1, 'id': NAME, 'title': '실기평가표 해설', 'subtitle': '선착대장 자격인증 — 출동부터 지휘권 이양까지 13개 지표',
        'audience': '선착대장(소방위)', 'minutes': 120, 'theme': 'paper', 'transition': 'fade', 'stagger': 0, 'accent': OR,
        'org': '인천소방학교 지휘역량강화센터', 'footer': '실기평가표 해설', 'folder': 'I.C.T.C 교육안', 'created': '2026-12-24T00:00:00.000Z', 'modified': now,
        'slides': SL}
for _s in SL:
    if _s['id'] in D3: depth3d(_s)
# 해 질 녘(2026-12-25 사용자 결정 "현장 장면 전체를 해 질 녘으로"): 현장 그림을 저녁 판(-d, cut/dusk.py)으로 바꾼다. 낮 그림은 지우지 않았다 — 이 두 줄을 빼면 낮으로 돌아간다
for _s in SL:
    for _e in _s['els']:
        if str(_e.get('src', '')).startswith('media/firstin-g-') and '-d.' not in _e['src']: _e['src'] = re.sub(r'\.(jpg|png)$', r'-d.\1', _e['src'])
# 잘라 확대한 그림(해설 장 · 7장 · 15장): 불 · 연기 · 경광등 자리는 원래 그림 % 라서, 화면에 보이는 자리로 옮긴다(엉뚱한 곳에 불꽃이 떠 있던 것)
for _s in SL:
    for _e in _s['els']:
        if not (_e.get('fx') and _e.get('fit') == 'cover' and '/firstin-g-' in _e.get('src', '')): continue
        W, H, z, qx, qy = _e['w'], _e['h'], _e.get('zoom', 1), _e['px'] / 100, _e['py'] / 100
        sc = max(W / 1920, H / 1080); iw, ih = 1920 * sc, 1080 * sc
        if z == 1 and abs(iw - W) < 1 and abs(ih - H) < 1: continue
        out = []
        for f in _e['fx']:
            x = ((W - iw) * qx + f['x'] / 100 * iw - qx * W) * z + qx * W; y = ((H - ih) * qy + f['y'] / 100 * ih - qy * H) * z + qy * H; r = f['r'] / 100 * iw * z
            if x + r < 0 or x - r > W or y + r < 0 or y - r > H * 1.05: continue
            g = dict(f, x=round(x / W * 100, 1), y=round(y / H * 100, 1), r=round(r / W * 100, 1))
            if -20 <= g['x'] <= 120 and -20 <= g['y'] <= 120 and g['r'] <= 120: out.append(g)
        _e['fx'] = out
# 동네 전체에서 다가가는 첫 장면(22 · 26 · 43장): 그림 바깥이 하얗게 비치지 않게 저녁 색을 깔아 둔다
for _s in SL:
    if any(str(_e.get('src', '')).endswith('-w-f-d.jpg') for _e in _s['els']): _s['els'].insert(0, S(0, 0, 1920, 1080, '#3A3753', shape='rect', radius=0, anim='none'))
ids = [s['id'] for s in SL]
assert len(ids) == len(set(ids)), 'dup slide id'
json.dump(deck, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
tot = 0
for s in SL:
    t = s.get('time', '')
    tot += int(t.replace('분', '')) if t else 0
small = [(s['id'], e['fs']) for s in SL for e in s['els'] if e.get('fs') and e['fs'] < 24]
print(len(SL), '장 · 시간 합', tot, '분 · 24 미만 글자', small)

# 목록
IDX = os.path.join(ROOT, 'taestep', 'decks', 'index.json')
ix = json.load(open(IDX, encoding='utf-8'))
item = {'id': NAME, 'title': deck['title'], 'subtitle': deck['subtitle'], 'audience': deck['audience'], 'minutes': 120, 'slides': len(SL), 'theme': 'paper', 'modified': now, 'folder': deck['folder']}
ix['items'] = [x for x in ix['items'] if x.get('id') != NAME] + [item]
json.dump(ix, open(IDX, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
