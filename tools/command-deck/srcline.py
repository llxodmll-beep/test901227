"""화면 아래 출처 줄을 같은 형식으로(2027-01-02 사용자 요청 「밑에 출처랑 페이지도 표시 잘해놔, 모든 교안에 동일하게」).
노트 [출처] 한 곳이 기준이다: 「문서 이름 (소제목) 쪽」으로 줄여 화면에 적고, 노트의 p.14 는 14쪽으로 바꾼다. 쪽 번호가 없는 문서(운영매뉴얼은 받은 원문에 쪽 번호가 없음)는 항목 이름을 적는다. 쪽수를 지어내지 않는다."""
import re
pg = lambda s: re.sub(r'p\.\s*(\d+(?:\s*~\s*\d+)?)', lambda m: m.group(1).replace(' ', '') + '쪽', s)
def short(item):
    item = re.sub(r'\([^()]*\)', '', item).strip(); item = re.sub(r'\s+', ' ', item)
    if item.startswith('사고특성 참고:'): item = item[8:].strip()
    if item.startswith('재난현장 표준작전절차'):
        out = []
        for q in re.split(r'\s*·\s*(?=SOP|안전지침|화재현장|위험성|상황실|p\.)', item[len('재난현장 표준작전절차'):].strip()):
            m = re.match(r'(.*?)\s*p\.\s*([\d~ ]+)$', q.strip()); out.append(('%s(%s쪽)' % (m.group(1), m.group(2).replace(' ', '')) if m.group(1) else m.group(2) + '쪽') if m else q)
        return '재난현장 표준작전절차 ' + ' · '.join(o if i == 0 else re.sub('^SOP ', '', o) for i, o in enumerate(out))
    if '긴급구조대응활동 및 현장지휘에 관한 규칙' in item: m = re.search(r'제\d+조(?:제\d+항)?', item); return '긴급구조대응활동 및 현장지휘에 관한 규칙' + (' ' + m.group(0) if m else '')
    if '재난 및 안전관리 기본법 시행령' in item: return '재난안전법 시행령 제65조'
    if '운영매뉴얼' in item: a, _, b = item.partition('—'); b = b.strip(); return '현장지휘관 자격인증제 운영매뉴얼' + (' 「%s」' % b.split(',')[0].split(' · ')[0].strip() if b and '질의응답은' not in b and '무선교신' not in b else '')
    if '긴급구조대응계획' in item: return re.sub(r'\s*·\s*', ' · ', pg(item.replace('인천광역시', '인천')))
    return pg(re.sub(r'\s*—.*', '', item))
def line(notes):
    m = re.search(r'\[출처\]\s*(.*?)(?=\n\[|\Z)', notes or '', re.S)
    return [short(x) for x in re.split(r'\s+/\s+', re.sub(r'\s+', ' ', m.group(1)).strip()) if x] if m else []
W_ = lambda s, fs=24: sum(fs * (.90 if ord(c) > 255 else .30 if c in ' ,.·()' else .56) for c in s)
def fit(L, w):      # 길면 해설서 → 법령 차례로 이름을 줄인다(빼지 않는다)
    s = ' · '.join(L)
    for a, b in (('현장지휘관 자격인증제 운영매뉴얼', '자격인증제 운영매뉴얼'), ('지휘대장 실기평가표 표준해설서', '실기평가표 표준해설서'), ('긴급구조대응활동 및 현장지휘에 관한 규칙', '긴급구조 현장지휘규칙'), ('재난현장 표준작전절차', '표준작전절차'), ('2026년 인천 긴급구조대응계획', '인천 긴급구조대응계획')):
        if W_(s) > w: s = s.replace(a, b)
    return re.sub(r'(?<![(\d~])(\d+(?:~\d+)?)쪽 · (?=\d+(?:~\d+)?쪽)', '\\1\u00a0·\u00a0', s)
def apply(S):
    from copy import deepcopy; miss = []; base = deepcopy(next(e for s in S for e in s['els'] if str(e.get('html') or '').startswith('출처: ')))
    for s in S:
        L = line(s.get('notes')); s['notes'] = pg(s.get('notes') or '')
        if not L: continue
        old = [e for e in s['els'] if str(e.get('html') or '').startswith('출처: ')]; tag = [e for e in s['els'] if (e.get('html') or e.get('text')) == '교육용 가상 장면']
        if old:
            for e in old:
                tail = [x.strip() for x in re.split(r'\s*[·　]\s*(?=그림:|질문 넷|칸 안|상황은|셋째 줄|둘째 줄|단계 순서|단계 나누기)', re.sub(r'<[^>]+>', '', e['html'])[4:]) if re.match('그림:|질문 넷|칸 안|상황은|셋째 줄|둘째 줄|단계 순서|단계 나누기', x.strip())]; tail = [re.sub(r' · 지표는.*', '', x).replace('강사 정리', '교육용 예시') for x in tail]; h = '출처: ' + fit(L + tail, e['w'] - 100); e['html'] = h
                if e['x'] < 120 and e['w'] < 1300: e['w'] = 1400
                if W_(h) > e['w']: e.update(y=1014, h=62, lh=1.26)      # 두 줄
        elif tag and s['id'] not in ('ask', 'cover'):
            e = tag[0]; b = next((x for x in s['els'] if x is not e and x.get('y', 0) >= 1025 and x.get('h', 99) <= 60 and x.get('x', 0) > 0 and x['x'] < 1456), None); k = 'html' if e.get('html') else 'text'; w = 1440 - e['x']; h = '교육용 가상 장면 · 출처: ' + fit(L, w - 330)
            e[k] = h; e['w'] = min(w, round(W_(h)) + 44)
            if W_(h) + 30 > w: e.update(y=1006, h=74, lh=1.3, w=1456 - e['x'])
            if b: b['x'] = e['x'] + e['w'] + 6
        else: e = deepcopy(base); e.update(id='src_' + s['id'].replace('-', ''), x=96, y=1038, w=1440, h=34, html='출처: ' + fit(L, 1300)); [e.pop(k, None) for k in ('step', 'exit', 'rdx')]; s['els'].append(e); miss.append((s['id'], '새로 넣음', e['html']))
    print('출처 줄 · 살펴볼 것', *miss, sep='\n  ')
