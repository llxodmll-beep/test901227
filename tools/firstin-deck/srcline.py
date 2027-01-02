"""화면 아래 출처 줄: 지휘대장 교안(tools/command-deck/srcline.py)과 같은 형식(2027-01-02 사용자 요청 「출처랑 페이지 표시, 모든 교안에 동일하게」).
노트 [출처] 한 곳이 기준이다. 쪽수는 노트에 있는 것만 적고, 쪽 번호가 없는 문서는 항목 이름을 적는다."""
import re
from copy import deepcopy
P_ = r'p\.\s*(\d+(?:\s*~\s*\d+)?)'
pg = lambda s: re.sub(P_, lambda m: m.group(1).replace(' ', '') + '쪽', s)
W_ = lambda s, fs=24: sum(fs * (.90 if ord(c) > 255 else .30 if c in ' ,.·()' else .56) for c in s)
def line(n):
    m = re.search(r'\[출처\]\s*(.*?)(?=\n\[|\Z)', n or '', re.S)
    if not m: return []
    out = []; sop = []; t = re.sub(r'\s+', ' ', m.group(1)); D = r'(?=현장지휘론|현장지휘관 자격|재난현장 표준|선착대장 실기)'
    for x in [y.strip() for a in re.split(r'\s+/\s+', t) for y in re.split(r'\s·\s' + D, a) if y.strip()]:
        if x.startswith('선착대장 실기평가표'): out.append('선착대장 실기평가표 표준해설서')
        elif x.startswith('현장지휘관 자격인증제'): b = x.partition('—')[2].strip(); b = re.split(r'[,(]| · ', b)[0].strip(); out.append('현장지휘관 자격인증제 운영매뉴얼' + (' 「%s」' % b if b and '평가관 3명' not in b and '가상환경' not in b else ''))
        elif x.startswith('현장지휘론'): out.append('현장지휘론 ' + ' · '.join(p.replace(' ', '') for p in re.findall(P_, x)) + '쪽')
        elif '표준작전절차' in x or 'SSG' in x or '같은 책' in x:
            for q in re.split(r'\s·\s(?=\d{3}\s*p|현장안전관리|신속동료)', x):
                k = re.search(r'SOP (\d+)|^(\d{3}) p', q); p = re.search(P_, q); nm = (k.group(1) or k.group(2)) if k else '안전지침 9' if 'SSG 9' in q else '현장안전관리 표준지침' if '현장안전관리' in q else re.sub(r'\(.*', '', q).strip()
                if p: sop.append('%s(%s쪽)' % (nm, p.group(1).replace(' ', '')))
        elif '긴급구조대응활동' in x: k = re.search(r'제\d+조(?: · 제\d+조)*', x); out.append('긴급구조대응활동 및 현장지휘에 관한 규칙' + (' ' + k.group(0) if k else ''))
        elif '긴급구조대응계획' in x: out.append(pg(x.replace('인천광역시', '인천')))
        elif '공통교재' in x: out.append('중앙소방학교 공통교재 화재진압 ' + ' · '.join(p.replace(' ', '') for p in re.findall(P_, x)) + '쪽')
        elif x.startswith('교육 목표는'): pass
        else: out.append(pg(re.sub(r'\s*\([^()]*\)', '', x)))
    if sop: out.append('재난현장 표준작전절차 ' + ('SOP ' if sop[0][0].isdigit() else '') + ' · '.join(dict.fromkeys(sop)))
    return list(dict.fromkeys(out))
def fit(L, w):
    s = ' · '.join(L)
    for a, b in (('현장지휘관 자격인증제 운영매뉴얼', '자격인증제 운영매뉴얼'), ('선착대장 실기평가표 표준해설서', '실기평가표 표준해설서'), ('긴급구조대응활동 및 현장지휘에 관한 규칙', '긴급구조 현장지휘규칙'), ('재난현장 표준작전절차', '표준작전절차'), ('2026년 인천 긴급구조대응계획', '인천 긴급구조대응계획')):
        if W_(s) > w: s = s.replace(a, b)
    return s
def apply(S):
    base = deepcopy(next(e for s in S for e in s['els'] if str(e.get('html') or '').startswith('출처: '))); miss = []; strip = deepcopy(next(e for s in S for e in s['els'] if e.get('x') == 24 and '교육용 가상 장면' in str(e.get('text') or e.get('html') or '')))
    for s in S:
        L = line(s.get('notes')); s['notes'] = pg(s.get('notes') or '')
        if not L: continue
        T = [(e, k) for e in s['els'] for k in ('html', 'text') if re.search('^출처: |교육용 가상 장면|^교육용 가정', str(e.get(k) or '')) and e.get('y', 0) > 980]
        if T:
            e, k = T[0]; raw = re.sub(r'<[^>]+>', '', e[k]); w = 1440 - e['x'] if e['x'] < 60 else max(e['w'], 1400)
            if raw.startswith('출처: '): g = re.search(r'그림: .*', raw); h = '출처: ' + fit(L + ([g.group(0)] if g else []), w - 90)
            else: h = raw + ' · 출처: ' + fit(L, w - W_(raw) - 120)
            two = W_(h) + 30 > w; e[k] = h; e['w'] = w if two or e['x'] >= 60 else round(W_(h)) + 44
            e['rk'] = 950
            if two: e.update(y=min(e['y'], 1006), h=72, lh=1.28)
            if two: miss.append((s['id'], '두 줄', h))
        elif s['id'] not in ('opening', 'cover'): e = deepcopy(base); e.update(id='src_' + s['id'].replace('-', ''), x=96, y=1036, w=1700, h=34, fs=24, html='출처: ' + fit(L, 1500)); e.update(x=96, y=1042, w=760) if re.match(r'div\d', s['id']) else None; [e.pop(k, None) for k in ('step', 'exit', 'rdx')]
        else: continue
        if not T:
            if s['id'] in ('ask', 'scenario'): h = '출처: ' + fit(L, 1300); e = deepcopy(strip); e.update(id='src_' + s['id'], w=round(W_(h)) + 44); e['text' if e.get('text') else 'html'] = h; [e.pop(k, None) for k in ('step', 'exit', 'rdx')]
            s['els'].append(e); miss.append((s['id'], '새로', e.get('html') or e.get('text')))
    print('출처 줄', *miss, sep='\n  ')
