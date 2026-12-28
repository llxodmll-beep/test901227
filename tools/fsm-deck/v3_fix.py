"""V3 5장 · 30장만 그 자리에서 고친다(2026-12-28 사용자 지시). 저장소 맨 위에서 한 번 실행.
5장: 30일 막대와 2년 막대가 모두 훈련한 날(왼쪽 끝)에서 시작하게 위아래로 나눔. 30장: 휴대폰 세로 읽기 글에서 번호와 항목이 짝이 맞게(큰 화면 모습은 그대로)."""
import json, re, datetime
N = '소방안전관리자 - 소방교육훈련과 소방계획서 (60분) V3'; P = f'taestep/decks/{N}.json'
d = json.load(open(P, encoding='utf-8')); now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
s = d['slides'][4]; E = {e['id']: e for e in s['els']}
E['b30'].update(h=33); E['b30l'].update(h=180); E['b2y'].update(x=120, y=837, w=1680, h=33); E['b2l'].update(h=147)
a = '한 줄의 시간선에 같은 비율(30일 : 730일)로 그림. 회색 막대 전체가 2년, 주황이 30일.'; assert s['notes'].count(a) == 1
s['notes'] = s['notes'].replace(a, '같은 비율(30일 : 730일)의 막대로 그림. 위 주황이 30일, 아래 회색이 2년이고 둘 다 훈련 · 교육을 한 날(왼쪽 끝)에서 시작함(회색이 30일 뒤에서 시작하던 것을 바로잡음).')
s = d['slides'][29]; E = {e['id']: e for e in s['els']}
Q = 'cv1 cc1 bn1 t1 bn2 t2 cv2 cc2 bn3 t3 bn4 t4 bn6 t6 bn13 t13 cv3 cc3 bn5 t5 cv4 cc4 bn8 t8 bn9 t9 cv5 cc5 bn7 t7 bn10 t10 bn11 t11 bn12 t12 bn14 t14 bn15 t15 src'
for k, i in enumerate(Q.split(), 1): E[i]['rk'] = k
for i in ('t7', 't10', 't11'): E[i]['w'] = 490  # 두 단이 표처럼 한 줄로 묶이지 않게(글 자리는 그대로)
for i, e in E.items():
    m = re.fullmatch(r'<b>(\d+)</b>', e['html']) if i.startswith('bn') else None
    if m: e['html'] = f'<b>{m[1]}<span style="font-size:0">호</span></b>'  # 큰 화면에는 숫자만, 세로 읽기에는 「4호」
s['notes'] += '\n[화면] 2026-12-28 휴대폰을 세로로 들었을 때 번호와 항목이 어긋나 읽히던 것을 바로잡음(「4호」처럼 읽힘). 큰 화면은 그대로.'
d['modified'] = now; json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
p = 'taestep/decks/index.json'; raw = open(p, encoding='utf-8').read(); x = json.loads(raw)
next(i for i in x['items'] if i['id'] == N)['modified'] = now; open(p, 'w', encoding='utf-8').write(json.dumps(x, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
