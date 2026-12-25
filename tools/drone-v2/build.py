#!/usr/bin/env python3
"""드론 교안 V2 판을 만든다 (2026-12-25 사용자 요청 — 원본은 그대로 두고 복사본을 업그레이드).

어두운 판 `taestep/decks/현장지휘관의 두 번째 눈 드론 활용 전략.json` 을 읽어
`… 드론 활용 전략 V2.json` 을 새로 쓴다. 원본은 고치지 않는다.
다시 돌리면 V2 를 원본에서 새로 만들므로, 앱에서 V2 를 직접 고친 내용은 사라진다 — 돌리기 전에 묻는다.

하는 일
 1. 뜻 없는 영어 꼬리표를 우리말로 (장 머리표 · 영상 표시 · 작은 딱지)
 2. 제목을 단정형 한 문장으로 (줄표 줄이기)
 3. 모션 정리 — 3D 로 돌아 들어오는 효과를 떠오르기 · 나타나기로, 튀어나오기는 작은 표식에만
 4. 뜻이 있는 움직임 더하기 — 숫자 세기, 11장 순서선을 따라가는 점
 5. 꽉 찬 주황 결론 띠를 표준 띠로, 예전 꼬리말 지우기
"""
import json, re, copy, os, sys, datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = os.path.join(ROOT, 'taestep/decks/현장지휘관의 두 번째 눈 드론 활용 전략.json')
NAME = '현장지휘관의 두 번째 눈 드론 활용 전략 V2'
DST = os.path.join(ROOT, 'taestep/decks', NAME + '.json')
INDEX = os.path.join(ROOT, 'taestep/decks/index.json')
O = '#FF7625'

def plain(e):
    t = re.sub(r'<[^>]+>', ' ', e.get('html') or '')
    t = t.replace('&nbsp;', ' ').replace('&amp;', '&')
    return re.sub(r'\s+', ' ', t).strip()

EDIT = re.compile(r'(<div data-edit="1"[^>]*>)(.*)(</div>\s*</div>\s*)$', re.S)

def set_text(e, html):
    """요소의 글을 바꾼다 (굳힌 dpv 요소는 안쪽 글만)."""
    if e['type'] == 'dpv':
        m = EDIT.search(e['html'])
        if not m: raise SystemExit('dpv 글 자리를 못 찾음: ' + e['id'])
        e['html'] = e['html'][:m.start(2)] + html + e['html'][m.end(2):]
    else:
        e['html'] = html

def tighten(e):
    """영어 대문자용 넓은 자간을 우리말에 맞게 좁힌다."""
    if e['type'] == 'dpv':
        e['html'] = re.sub(r'letter-spacing:\s*[\d.]+px', 'letter-spacing:1px', e['html'], count=1)
    elif e.get('ls', 0) and e['ls'] > 0.06:
        e['ls'] = 0.04

# ── 1. 장 머리표 ─────────────────────────────────────────────
C1, C2, C3, C4 = '1장 개념과 법규', '2장 인천 소방 드론', '3장 소방드론의 활용', '4장 안전관리'
HEAD = {  # 장 id → 머리표
 'law1def': C1 + ' · 법적 개념', 'law2sys': C1 + ' · 법령 체계', 'law3sec': C1 + ' · 영상 보안',
 'vqxuawygz': C1 + ' · 기체 분류', '210qjpfqk': C1 + ' · 조종 자격', 'apvdbm42c': C1 + ' · 인천지역 공역',
 'xgy2m5ww7': C1 + ' · 드론 원스톱 민원서비스', '0mto0zime': C1 + ' · 비행승인',
 'nx3pre9mm': C1 + ' · 사례 2022. 9. 21. 인천공항 관제권', 'penalty917': C1 + ' · 2026 항공안전법 개정',
 'z15pnj2k2': C1 + ' · 참고 1 · 비행 관련 용어', '0134y7oy0': C1 + ' · 참고 2 · 띄우기 전 3질문',
 'onestop4': C1 + ' · 드론원스톱 민원서비스', 'rules2026': C1 + ' · 제도 변화 · 2026. 12. 16. 확인',
 'hxau7besq': C1 + ' · 3인 운용 체계',
 '8rwyl3lct': C2 + ' · 보유 현황', 'ah5h2tasp': C2 + ' · 3종 · 중형급 · 2017년 출시',
 'um0lgjbsd': C2 + ' · 2종 · 중형급 · 2020년 출시', 'r6tk0efht': C2 + ' · M300 임무장비',
 'yrd5do58a': C2 + ' · 3종 · 중형급 · 2022년 출시', 'avde6a5hs': C2 + ' · 4종 · 소형급 · 2025년 출시',
 '7m6uszjew': C2 + ' · 소형 기체', 'ffc4fv50x': C2 + ' · 기종 비교', 'hasxv62qy': C2 + ' · 영상 전송',
 '6xems1dat': C3 + ' · 지휘전술', '4gn9o26i8': C3 + ' · 지휘 순환', 'rwbkem1oj': C3 + ' · 구조와 전달',
 'ea6nez2cb': C3 + ' · 가시광과 열화상', 'er750dm6t': C3 + ' · 영상 4 · 방어선',
 'chtae44': C3 + ' · 실제 사례 · 2026. 12. 21. 충남 금산', 'xhr6dw5eb': C3 + ' · 영상 5 · 방수 조정',
 'k98775091': C3 + ' · 조명', 'ucddayq3q': C3 + ' · 영상 6 · 투하와 방송',
 '2nz2pvoy8': C3 + ' · 영상 7 · 열화상 수색', 'vizd5bzzz': C3 + ' · 영상 8 · 열화상 수색',
 '75zgn2xws': C3 + ' · 내부 연소', 'dmn68itty': C3 + ' · 붕괴 위험', 'gdhe58mv7': C3 + ' · 영상 9 · 열화상 방수',
 'g2u85rm9h': C4 + ' · 이착륙 장소', '29gxsp1k8': C4 + ' · 이착륙 장소',
 'wc512j2a5': C4 + ' · 사고 사례 1 / 6', 'o8hd3escm': C4 + ' · 사고 사례 2 / 6',
 'yjtke0gr0': C4 + ' · 사고 사례 3 / 6', 'aqx7jtips': C4 + ' · 사고 사례 4 / 6',
 'mik4huaph': C4 + ' · 영상 10 · 사고 사례 5 / 6', 'rujsjn44d': C4 + ' · 영상 11 · 사고 사례 6 / 6',
 'pd8xc76vd': C4 + ' · 산불 현장 · 이유', 'eh4f1w1do': C4 + ' · 산불 현장 · 기준', 'o4kf5lloh': C4 + ' · 재발 방지',
 'dronenews': '정리 · 드론의 지금', 'ev6fkg811': '정리 · 핵심', 'geihysaqp': '영상 12 · 맺음 영상',
}
HEAD_RE = re.compile(r'^(●\s*REC|CH\.0\d|DEBRIEF //)')

# 그 밖의 영어 꼬리표 — 화면의 글(태그 뺀 것)이 왼쪽과 같으면 오른쪽으로
WORDS = {
 'DRONE / FIELD COMMAND': '소방 드론 · 현장지휘',
 'SPEAKER // INTRODUCTION': '교수요원 소개', 'INSTRUCTOR PROFILE': '교수요원', 'FIELD · COMMAND · DRONE': '현장 · 지휘 · 드론',
 'CAREER PATH': '경력', '2026 · ACHIEVEMENTS': '2026년 주요 실적',
 'BRIEFING // 01': '도입', 'BRIEFING // 02': '도입', 'BRIEFING // 03': '도입', 'REVEAL // 03': '도입',
 'THESIS //': '도입', 'FLIGHT PLAN //': '도입',
 'DRONE VIEW': '드론 시점', 'MISSION': '영상에서 볼 것', 'DEBRIEF': '영상 정리', 'REC · VIDEO 03': '영상 3',
 'TAKE-OFF': '이륙', 'LANDING': '착륙', 'WP 01': '1장', 'WP 02': '2장', 'WP 03': '3장', 'WP 04': '4장',
 'FLIGHT PLAN': '오늘의 순서', 'WP 01 / 04': '1 / 4', 'WP 02 / 04': '2 / 4', 'WP 03 / 04': '3 / 4', 'WP 04 / 04': '4 / 4',
 'CHAPTER 01 // CONCEPT & LAW': '제1장', 'CHAPTER 02 // FLEET STATUS': '제2장',
 'CHAPTER 03 // TACTICAL USE': '제3장', 'CHAPTER 04 // SAFETY': '제4장',
 'CH.01 // LEGAL DEFINITION': C1 + ' · 법적 개념', 'CH.04 // LANDING ZONE': C4 + ' · 이착륙 장소',
 'DOC 01': '서류 1', 'DOC 02': '서류 2', 'DOC 03': '서류 3',
 'STEP 01': '1단계', 'STEP 02': '2단계', 'STEP 03': '3단계', 'STEP 04': '4단계', 'STEP 05': '5단계',
 'THERMAL': '열화상', 'VISIBLE': '가시광', 'VISIBLE — 가시광': '가시광', 'THERMAL — 열화상': '열화상',
 'LESSON': '교훈', 'CERTIFICATIONS · 전문자격 16개': '전문자격 16개', 'IMPACT — 항공기 운항 영향': '항공기 운항 영향',
 'PROCEDURE — 띄우기 전후 3단계': '띄우기 전후 3단계', 'LANDING ✓': '착륙 ✓', '3D MAPPING': '3D 지도', 'OVERVIEW': '전경', 'END OF BRIEFING': '교육을 마치며',
}
KICK2 = {'s3-kicker2', 'in4-kicker2', 'el7lbl2', 't8-k2', 's10-k2', 'f11-k2'}  # '도입' 뒤에 붙는 우리말 꼬리

# ── 2. 제목 (화면의 글이 왼쪽과 같은 제목 요소만) ─────────────────
TITLES = {
 '드론 의 법적 개념': "드론은 법으로 ‘무인비행장치’다",
 '드론 관련 법령 체계': '드론 한 대에 세 기관의 규정이 겹친다',
 '소방 드론 = 무인멀티콥터': "소방 드론은 서류에서 ‘무인멀티콥터’다",
 "같은 '승인'이 아니다 — 네 가지를 구분하라": "같은 ‘승인’이 아니다, 네 가지로 구분한다",
 'M200 — 물 위를 지키는 눈': 'M200, 물 위를 지키는 눈',
 'M300 — 지휘본부의 표준 정찰기': 'M300, 지휘본부의 표준 정찰기',
 'M30T — 꺼내자마자 뜬다': 'M30T, 꺼내자마자 뜬다',
 'M4T — 작아도 AI로 본다': 'M4T, 작아도 AI로 본다',
 'Mini 4 · Avata2 — 사람이 못 들어가는 곳까지': 'Mini 4 · Avata2, 사람이 못 들어가는 곳까지',
 '한눈에 보는 기종별 최대비행시간': '기종마다 떠 있는 시간이 다르다',
 '드론 영상 전송 시스템': '드론 영상은 지휘차와 상황실까지 간다',
 '현장지휘관 지휘전술': '지휘 방식은 세 가지, 드론은 고정지휘를 돕는다',
 '지휘활동의 5단계 프로세스': '지휘활동은 5단계로 계속 돈다',
 '직관적인 화재상황 파악 — 가시광 · 열화상 카메라': '가시광과 열화상, 두 화면으로 화재를 읽는다',
 '소방력 배치 및 연소확대 차단 (방어선 구축)': '위에서 보면 방어선이 보인다',
 '차가 못 가는 7부 능선 — 드론이 먼저 올라갔다': '차가 못 가는 7부 능선, 드론이 먼저 올라갔다',
 '방수지점 조정': '드론 화면을 보며 방수지점을 조정한다',
 '조명 지원 — 스포트라이트 ON': '밤 현장은 드론 조명으로 밝힌다',
 '투하장치 및 스피커 활용': '구명장비를 떨어뜨리고, 방송으로 알린다',
 '열화상 카메라 활용 — 실종자 수색': '열화상으로 밤의 수색 구역을 읽는다',
 '열화상 카메라 활용 — 실종자 수색 (산악)': '열화상으로 수풀 속 실종자를 찾는다',
 '열화상 카메라 활용 — 내부 연소 판별': '열화상으로 내부 연소를 판별한다',
 '열화상 카메라 활용 — 붕괴 위험도 판별': '열화상으로 붕괴 위험을 판별한다',
 '열화상 카메라 활용 — 연소확대 방수지점 조정': '열화상으로 방수지점을 옮긴다',
 '이착륙 장소 선정 5가지 기준': '이착륙 장소는 다섯 가지로 고른다',
 '사고 사례 — 무인비행장치 인명피해 사고': '사고 사례 1, 프로펠러에 사람이 다쳤다',
 '사고 사례 — 무인비행장치(헬기) 사고사례': '사고 사례 2, 방제 헬기에 조종자가 숨졌다',
 '사고 사례 — 축제 현장 드론 추락 사고사례': '사고 사례 3, 축제장 드론이 아이들 위로 떨어졌다',
 '사고 사례 — 화재현장 드론 파손': '사고 사례 4, 밤의 가는 철선에 드론이 걸렸다',
 '왜 위험한가 — 산불 진화의 80%는 헬기': '산불 진화의 80%는 헬기가 맡는다',
 '산불현장 드론 운용 통제 — 선택이 아닌 필수': '산불현장의 드론 통제는 선택이 아니라 필수다',
 '헬기 ↔ 드론 충돌 방지 — 재발방지 대책': '헬기가 뜨면 소방 드론은 날지 않는다',
 '핵심 정리 — 내일 현장에서, 지휘관이 할 4가지': '내일 현장에서 지휘관이 할 4가지',
}
TITLES_BY_ID = {  # 같은 제목이 두 장에 있어 id 로 가른다
 ('mik4huaph', 'h5ttl'): None, ('rujsjn44d', 'ga9tttl'): '사고 사례 6, 헬기가 들어올 때 드론이 떠 있었다',
}

# ── 5. 꽉 찬 주황 띠 → 표준 띠 (장 id: (띠 요소들, 흰 글, 주황 글)) ─────
BANDS = {
 'dmn68itty': (('ibdmnkb', 'ibdmnk'), '고온 구조체는 붕괴 경고 — ', '철수선을 먼저 긋는다'),
 'gdhe58mv7': (('vbgdhkb', 'vbgdhk'), '연기 너머 고온부로 — ', '물줄기를 옮긴다'),
 '29gxsp1k8': (('s51kb', 's51k'), '지휘관은 드론 부서위치를 — ', '차량 부서처럼 지정한다'),
 'mik4huaph': (('h5kb', 'h5k'), '고도 분리가 없으면 그대로 충돌 — ', '헬기가 뜨면, 드론은 내려온다'),
 'rujsjn44d': (('h6kb', 'h6k'), '헬기 투입 정보 확인 즉시 — ', '드론은 철수 · 착륙'),
 'eh4f1w1do': (('n9kb', 'n9k'), '모든 산불현장 — ', '통합지휘본부의 사전 승인 없이는 드론 운용 불가'),
}

# ── 4. 숫자 세기 (요소 id) ───────────────────────────────────
COUNT = {'d29-an', 'd29-g0c', 'd29-g1c', 'd29-cn', 'w8k2', 'tf4kyf8cf', '1ioppoij8', 'oc9qr3pnz',
         'd30-n0', 'd30-n2', 'd31-n0', 'd31-n2', 'd33-n0', 'd33-n2', 'd34-n0', 'd34-n2', 'c20n0'}
NUM = re.compile(r'(?<![\d.])(\d[\d,]*)(?![\d.])')

def add_count(html):
    parts = re.split(r'(<[^>]+>)', html); done = False
    for i, p in enumerate(parts):
        if done or p.startswith('<'): continue
        m = NUM.search(p)
        if m:
            parts[i] = p[:m.start()] + '<span data-count="%s">%s</span>' % (m.group(1), m.group(1)) + p[m.end():]; done = True
    return ''.join(parts), done

FIT = {}
if os.path.exists(os.path.join(os.path.dirname(__file__), 'fit20.json')) and '--nofit' not in sys.argv:
    FIT = json.load(open(os.path.join(os.path.dirname(__file__), 'fit20.json'), encoding='utf-8'))

def main():
    d = json.load(open(SRC, encoding='utf-8'))
    d = copy.deepcopy(d)
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
    d['id'] = NAME; d['title'] = '현장지휘관의 두 번째 눈, 드론 활용 전략 V2'
    d['folder'] = ''; d.pop('guestFrom', None); d['created'] = now; d['modified'] = now
    log = {'head': 0, 'word': 0, 'title': 0, 'motion': 0, 'pop': 0, 'count': 0, 'band': 0, 'footer': 0, 'en': 0}
    left = []
    for n, s in enumerate(d['slides'], 1):
        sid = s['id']
        # 예전 꼬리말 · 겹친 띠 지우기
        keep = []
        for e in s['els']:
            if e.get('kind') == 'footer': log['footer'] += 1; continue
            if sid == '8rwyl3lct' and e['id'] == 'u3kb': continue          # 29장: 글 없이 남은 주황 띠
            if e['id'] in ('centerEn', 'bp2v8u1p'): log['en'] += 1; continue  # 기관 영문 꼬리표
            keep.append(e)
        s['els'] = keep
        for e in s['els']:
            if e['id'] in ('centerName', '4dey35sm') and e['y'] == 40 and e['x'] == 1400: e['y'] = 51
            t = plain(e) if e['type'] in ('text', 'dpv') or e.get('html') else ''
            # 장 머리표
            if e['type'] in ('text', 'dpv') and e['y'] < 100 and e['x'] < 900 and sid in HEAD and HEAD_RE.match(t):
                set_text(e, HEAD[sid]); tighten(e); log['head'] += 1; continue
            if t in WORDS and not (t in ('LANDING',) and False):
                set_text(e, WORDS[t]); tighten(e); log['word'] += 1
                if WORDS[t] == '도입': e['w'] = 60
                continue
            if e['id'] in KICK2: e['x'] = 212
            if re.fullmatch(r'UPDATE\s+([\d. ]+)', t):
                set_text(e, re.sub(r'UPDATE\s+', '', t).strip() + ' 갱신'); tighten(e); log['word'] += 1; continue
            if t.startswith('NEXT — '): set_text(e, (e['html'] if e['type'] != 'dpv' else EDIT.search(e['html']).group(2)).replace('NEXT', '다음')); tighten(e)
            # 제목
            if (sid, e['id']) in TITLES_BY_ID and TITLES_BY_ID[(sid, e['id'])]:
                set_text(e, TITLES_BY_ID[(sid, e['id'])]); log['title'] += 1
            elif t in TITLES and 90 <= e['y'] <= 120:
                set_text(e, TITLES[t]); log['title'] += 1
            # 숫자 세기
            if e['id'] in COUNT:
                if e['type'] == 'dpv':
                    m = EDIT.search(e['html']); h, ok = add_count(m.group(2))
                    if ok: e['html'] = e['html'][:m.start(2)] + h + e['html'][m.end(2):]
                else:
                    e['html'], ok = add_count(e['html'])
                log['count'] += bool(ok)
        if sid == 'mik4huaph':
            for e in s['els']:
                if plain(e) == '사고 사례 — 헬기 충돌 위험': set_text(e, '사고 사례 5, 헬기가 드론 바로 아래를 지나갔다'); log['title'] += 1
        if sid == 'law2sys':   # 제목으로 올라간 말을 부제에서 뺀다
            for e in s['els']:
                if e['type'] == 'dpv' and '세 기관 규정이 겹친다' in e['html']:
                    e['html'] = re.sub(r'\s*—\s*드론 한 번 띄우면 세 기관 규정이 겹친다', '', e['html'])
                elif e['type'] == 'text' and '세 기관 규정이 겹친다' in e.get('html', ''):
                    e['html'] = re.sub(r'\s*—\s*드론 한 번 띄우면 세 기관 규정이 겹친다', '', e['html'])
        # 꽉 찬 주황 띠 → 표준 띠
        if sid in BANDS:
            ids, a, b = BANDS[sid]; old = [e for e in s['els'] if e['id'] in ids]
            if old:
                y = min(e['y'] for e in old); h = max(e['h'] for e in old); st = max(e.get('step') or 0 for e in old)
                yy = round(y + (h - 74) / 2); at = min(s['els'].index(e) for e in old)
                s['els'] = [e for e in s['els'] if e['id'] not in ids]
                s['els'][at:at] = [
                    {"id": "v2-band", "type": "shape", "shape": "rect", "x": 110, "y": yy, "w": 1700, "h": 74, "fill": "rgba(255,118,37,0.14)", "stroke": "rgba(255,118,37,0.55)", "sw": 1, "step": st, "anim": "wipe", "dur": 0.6},
                    {"id": "v2-bt", "type": "text", "x": 142, "y": yy, "w": 1660, "h": 74, "html": '%s<span style="color:%s">%s</span>' % (a, O, b), "fs": 28, "color": "#FFFFFF", "weight": 800, "align": "left", "lh": 2.65, "step": st, "anim": "rise", "dur": 0.6, "delay": 0.15}]
                log['band'] += 1
        # 모션 정리
        for e in s['els']:
            a = e.get('anim')
            if a in ('swing', 'swingr', 'fold'):
                txt = e['type'] == 'text' or (e['type'] == 'dpv' and e.get('kind') == 'text')
                e['anim'] = 'rise' if txt else 'fade'
                if e.get('dur', 0) > 0.6: e['dur'] = 0.6
                log['motion'] += 1
            elif a == 'pop' and (e['w'] > 64 or e['h'] > 64):
                e['anim'] = 'rise' if e['type'] in ('text', 'shape') and plain(e) else 'fade'; log['pop'] += 1
        # 11장: 순서선을 따라가는 점 (클릭마다 다음 장 자리로)
        if sid == '2burpmu8n':
            legs = ["M 170 800 C 176 610 250 436 376 430 L 470 430", "M 470 430 L 800 430", "M 800 430 L 1130 430",
                    "M 1130 430 L 1460 430", "M 1460 430 L 1520 430 C 1668 436 1762 610 1770 800"]
            at = [k for k, e in enumerate(s['els']) if e['id'] == 'centerSeal'][0]
            new = []
            for k, p in enumerate(legs, 1):
                x, y = [float(v) for v in p.split()[-2:]]
                el = {"id": "v2-fly%d" % k, "type": "shape", "shape": "ellipse", "x": round(x - 11), "y": round(y - 11), "w": 22, "h": 22,
                      "fill": "#FFFFFF", "stroke": O, "sw": 5, "step": k, "anim": "path", "path": p, "dur": 1.1 if k in (1, 5) else 0.8, "ease": "inout"}
                if k < 5: el.update(exit=k + 1, exitAnim='none')
                new.append(el)
            s['els'][at:at] = new
        # 44장: 진입 경로를 따라 올라가는 점 (그림 좌표 ×0.9 + 그림 자리)
        if sid == 'chtae44':
            at = [k for k, e in enumerate(s['els']) if e['id'] == 'centerSeal'][0]
            s['els'][at:at] = [{"id": "v2-route", "type": "shape", "shape": "ellipse", "x": 529, "y": 567, "w": 22, "h": 22, "fill": "#FFFFFF", "stroke": O, "sw": 5,
                                "step": 3, "anim": "path", "path": "M 326 877 C 380 830 407 776 443 722 C 470 682 506 632 540 578", "dur": 2.4, "delay": 0.3, "ease": "inout"}]
        # 52장: 43~49장과 같은 '지휘관 요청' 3줄
        if sid == 'gdhe58mv7':
            s['els'] = [e for e in s['els'] if e['id'] != 'vbgdhpt']
            for e in s['els']:
                if e['id'] == 'vbgdhp': e.update(y=432, h=478, fill='#111824', stroke=O, sw=2)
                if e['id'] == 'vbgdhpl': e.update(y=450, h=28, html='지휘관 요청', fs=20, color=O)
                if e['id'] in ('vbgdhm0d', 'vbgdhm1d'): e.update(fs=20, h=30)
            pg = lambda x: '<span style="color:#9AA7B8;font-weight:600">%s</span>' % x
            rows = [('나란히', '가시광과 열화상을 한 화면에 받는다 ' + pg('(42p)')),
                    ('고온부', '연기 너머 가장 뜨거운 곳을 짚어 달라고 한다'),
                    ('조정 지시', '화면을 보며 무전으로 물줄기를 옮긴다 ' + pg('(45p)'))]
            at = [k for k, e in enumerate(s['els']) if e['id'] == 'centerSeal'][0]; new = []
            for k, (a, b) in enumerate(rows):
                y = 486 + 138 * k; dl = 0.12 * k
                new += [{"id": "v2-l%d" % k, "type": "shape", "shape": "rect", "x": 1404, "y": y, "w": 382, "h": 1, "fill": "rgba(255,255,255,0.12)", "step": 1, "anim": "fade", "dur": 0.5, "delay": dl},
                        {"id": "v2-a%d" % k, "type": "text", "x": 1404, "y": y + 14, "w": 382, "h": 30, "html": a, "fs": 20, "color": O, "weight": 800, "align": "left", "lh": 1.4, "step": 1, "anim": "fade", "dur": 0.5, "delay": dl},
                        {"id": "v2-b%d" % k, "type": "text", "x": 1404, "y": y + 48, "w": 386, "h": 84, "html": b, "fs": 23, "color": "#FFFFFF", "weight": 800, "align": "left", "lh": 1.35, "step": 1, "anim": "rise", "dur": 0.5, "delay": dl + 0.05}]
            s['els'][at:at] = new
            s['notes'] = (s.get('notes') or '') + "\n[V2 — 지휘관 요청] 클릭① 나란히: 가시광(연기)과 열화상(고온부)을 한 화면에 받는다(42p) / 고온부: 연기 너머 가장 뜨거운 곳을 짚어 달라고 한다 / 조정 지시: 화면을 보며 무전으로 물줄기를 옮긴다(45p). 이전 판 '지휘 포인트' 한 문장을 세 줄로 나눈 것 — 새 사실은 넣지 않았다."
        # 20보다 작은 글 가운데, 키워도 제 칸 안에 들어가는 것만 20으로 (fit20.json — tools/drone-v2/fit.js 로 잰 것)
        for e in s['els']:
            if e['id'] in FIT.get(sid, ()):
                if e['type'] == 'text' and 0 < e.get('fs', 0) < 20: e['fs'] = 20; log['fs20'] = log.get('fs20', 0) + 1
                elif e['type'] == 'dpv':
                    e['html'] = re.sub(r'font-size:\s*[\d.]+px', 'font-size:20px', e['html'], count=1); log['fs20'] = log.get('fs20', 0) + 1
        # 남은 영어 꼬리표 점검용
        for e in s['els']:
            t = plain(e) if e.get('html') else ''
            if re.match(r"^[A-Z][A-Z0-9 /·.\-&]{4,}", t): left.append((n, e['id'], t[:50]))
    json.dump(d, open(DST, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    ix = json.load(open(INDEX, encoding='utf-8'))
    ix['items'] = [x for x in ix['items'] if x['id'] != NAME]
    ix['items'].append({"id": NAME, "title": d['title'], "subtitle": "어두운 판 복사본 · 우리말 머리표 · 차분한 모션", "audience": "현장지휘관(소방령)",
                        "minutes": 0, "slides": len(d['slides']), "theme": d['theme'], "modified": now, "folder": ""})
    json.dump(ix, open(INDEX, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(log); print('남은 영어 머리글:', left)

if __name__ == '__main__':
    main()
