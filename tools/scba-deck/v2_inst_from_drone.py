# 공기호흡기 교안 V2 — 2장 「교수요원 소개」를 드론 교안 최종본(어두운 판) 2장으로 교체 (2026-12-20 사용자 지시)
import json,copy
DR='taestep/decks/현장지휘관의 두 번째 눈 드론 활용 전략.json'
P='taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분) V2.json'
dr=json.load(open(DR,encoding='utf-8')); raw=open(P,encoding='utf-8').read(); d=json.loads(raw)
src=copy.deepcopy(dr['slides'][1]); assert src['id']=='qf83n8t8l'
i=[k for k,s in enumerate(d['slides']) if s['id']=='inst'][0]; old=d['slides'][i]
others={e['id'] for k,s in enumerate(d['slides']) if k!=i for e in s['els']}
clash=[e['id'] for e in src['els'] if e['id'] in others]; assert not clash, clash
drnotes=src['notes'].split('\n')
srcl=[l for l in drnotes if l.startswith('[출처]') or l.startswith('[사진]')]
notes='\n'.join([
 '[시간] 첫 질문 1분에 포함 · 소개는 20초 이내 · 클릭 3번',
 '"인천소방학교 지휘역량강화센터 소방위 김태의입니다."',
 '(클릭 1 · 수상) "올해 11월 9일 인천119대상을 받고 소방위로 특별승진했습니다."',
 '(클릭 2 · 경력) "2015년 구급대원으로 시작해 항공 · 구조, 구급 교관과 본부 정책, 현장지휘를 거쳐 지금은 지휘역량강화센터에서 지휘 · 드론 교육을 맡고 있습니다."',
 '(클릭 3 · 자격) "오늘 실습과 이어지는 화재대응능력 2급, 인명구조사 2급 자격도 갖고 있습니다. 오늘은 여러분 모두가 직접 착용하거나 확인자로 참여해 보시도록 돕겠습니다."',
 '[옮김] 드론 교안 최종본 「현장지휘관의 두 번째 눈 드론 활용 전략」 2장을 그대로 옮김(2026-12-20, 사용자 지시). 화면 글 · 사진 · 배치는 바꾸지 않음.',
]+srcl)
new=src; new['id']='inst'; new['notes']=notes
for k in ('section','tr'):
  if k in old: new[k]=old[k]
new.pop('transition',None); new['tr']=old.get('tr','fade')
d['slides'][i]=new
open(P,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else ''))
print('ok slide',i+1,len(new['els']))
