"""공기호흡기 교안 — 대상: 선임된 소방안전관리자 → 소방안전관리자반(자격 취득 강습교육) 교육생 (2026-12-14 사용자 지시)
'우리 건물' 전제를 '선임되면 · 떠올린 건물'로 바꾼다. 글의 꾸밈(색 span)은 그대로 둔다. 다시 돌려도 결과가 같다."""
import json, datetime
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분).json'
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
S = {s['id']: s for s in d['slides']}
def el(sid, eid): return next(e for e in S[sid]['els'] if e['id'] == eid)
def rep(o, k, a, b):
    if b in o[k] and a not in o[k]: return
    assert a in o[k], (k, a); o[k] = o[k].replace(a, b)
H = 'html'
rep(el('cover', 's0001'), H, '소방안전관리자 교육', '소방안전관리자반')
rep(el('cover', 's0007'), H, '소방안전관리자 약 80명', '소방안전관리자반 교육생 약 80명')
d['audience'] = '소방안전관리자반(자격 취득 강습교육) 교육생 약 80명'
rep(el('ask', 's0085'), H, '우리 건물<br>', '건물마다 있는<br>')
rep(el('ask', 's0086'), H, '건물에 있는 우리</span>입니다.', '그 건물의 소방안전관리자</span>입니다.')
n = S['ask']
rep(n, 'notes', '"우리 건물에 공기호흡기가 있는 분, 손 들어 보십시오.', '"호텔 · 지하상가 · 병원에서 공기호흡기 보관함을 본 적 있는 분, 손 들어 보십시오.')
rep(n, 'notes', '소방대가 아니라 건물에 있는 여러분입니다. 오늘은', '소방대가 아니라 그 건물의 소방안전관리자와 직원입니다. 여러분이 자격을 따고 선임되면 바로 그 자리입니다. 오늘은')
rep(el('why', 's0127'), H, '관리</span>하는 사람이', '관리</span>할 사람이')
rep(el('why', 's0129'), H, '오늘 배운 순서를 우리 직원 교육', '선임되면 오늘 배운 순서를 직원 교육')
rep(S['why'], 'notes', '(클릭) "화재예방법 제24조 제5항은', '(클릭) "여러분이 선임되면 맡게 될 일입니다. 화재예방법 제24조 제5항은')
rep(S['why'], 'notes', '오늘 배운 것을 우리 직원에게 그대로 전해 주시면 됩니다.', '선임되시면 오늘 배운 것을 직원에게 그대로 전해 주시면 됩니다.')
rep(el('ch1', 's0132'), H, '1부 · 우리 건물', '1부 · 비치 대상 건물')
rep(el('ch1', 's0133'), H, '우리 건물은<br>', '어떤 건물이<br>')
rep(S['ch1'], 'notes', '"먼저 우리 건물이 공기호흡기를 둬야 하는 건물인지 보겠습니다."', '"먼저 어떤 건물이 공기호흡기를 둬야 하는지 보겠습니다. 선임되면 맡은 건물이 대상인지부터 확인하게 됩니다."')
rep(el('target', 's0157'), H, '내 건물 용도가 해당되면 손을 들어 주십시오', '아는 건물 하나를 떠올려 해당되는지 판단해 보십시오')
rep(S['target'], 'notes', '(클릭) "내 건물이 해당되는 분, 손 들어 보십시오." — 해당 용도를 두세 명에게 묻습니다.', '(클릭) "직장이나 자주 가는 건물을 하나 떠올려 보십시오. 해당되는 분, 손 들어 보십시오." — 두세 명에게 떠올린 건물의 용도를 묻습니다.')
rep(el('sign', 's0210'), H, '돌아가서 보관함 앞 · 표지 · 사용방법 표지를 사진으로 찍어 두십시오.', '선임되면 보관함 앞 · 표지 · 사용방법 표지부터 확인하십시오.')
rep(S['sign'], 'notes', '"돌아가시면 보관함 앞에 물건이 쌓여 있지 않은지, 표지가 떨어지지 않았는지 보십시오."', '"선임되어 건물을 맡으면 보관함 앞에 물건이 쌓여 있지 않은지, 표지가 떨어지지 않았는지 먼저 보십시오."')
rep(S['parts'], 'notes', '우리 건물 제품의 값은 설명서로 확인하십시오.', '건물에 둔 제품의 값은 그 제품 설명서로 확인합니다.')
rep(S['time'], 'notes', '[참고] 우리 건물 제품의', '[참고] 건물에 둔 제품의')
rep(el('q12', 's0760'), H, '우리 건물로 <span style="color:#E8590C;font-weight:700">돌아가서</span> 할 일', '선임되면 <span style="color:#E8590C;font-weight:700">먼저</span> 할 일')
rep(el('q12', 's0749'), H, '활동지 1 · 2번은 건물마다 답이 다릅니다', '활동지 1번은 떠올린 건물마다 답이 다릅니다')
rep(el('q12', 's0752'), H, '우리 건물은 대상인가?', '떠올린 건물은 대상인가?')
rep(S['q12'], 'notes', '1번 — 손 든 분 가운데 한 분에게 용도 · 층수 · 비치 수량을 묻습니다.', '1번 — 손 든 분 가운데 한 분에게 떠올린 건물의 용도 · 층수 · 비치 수량을 묻습니다.')
rep(el('closing', 's0765'), H, '오늘 순서 그대로, 우리 직원 교육', '선임되면 오늘 순서 그대로, 직원 교육')
c = S['closing']
rep(c, 'notes', '여러분 건물에 꺼낼 줄 아는 사람이 한 명 더 생긴 겁니다."', '앞으로 여러분이 맡을 건물에 꺼낼 줄 아는 사람이 한 명 더 생긴 겁니다."')
rep(c, 'notes', '"돌아가시면 보관함 앞,', '"선임되어 건물을 맡으시면 보관함 앞,')
for s in d['slides']:
    s['notes'] = s.get('notes', '') if '[대상]' in s.get('notes', '') or s['id'] != 'cover' else s['notes'] + '\n[대상] 소방안전관리자반(자격 취득 강습교육) 교육생 — 아직 선임 전인 사람이 대부분이라 \'우리 건물\' 대신 \'선임되면 · 떠올린 건물\'로 말함(2026-12-14). 1급 · 2급반은 표지 맨 위 「소방안전관리자반」 글을 「소방안전관리자 1급반」처럼 고쳐 씀. 실습은 합격 여부와 관계없음(체험 · 숙달).'
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec='seconds'); d['modified'] = now
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
I = 'taestep/decks/index.json'; ir = open(I, encoding='utf-8').read(); ix = json.loads(ir)
for it in ix['items']:
    if it.get('id') == d['id']:
        it['modified'] = now
        if 'audience' in it: it['audience'] = d['audience']
open(I, 'w', encoding='utf-8').write(json.dumps(ix, ensure_ascii=False, indent=1) + ('\n' if ir.endswith('\n') else ''))
print('ok')
