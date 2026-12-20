# 공기호흡기 교안 — NFTC 302 표 2.1.1.1 단서 반영 (2026-12-20, 원문 확인)
import json,sys
p=sys.argv[1]; raw=open(p,encoding='utf-8').read(); d=json.loads(raw)
S={s['id']:s for s in d['slides']}
def el(sid,eid): return [e for e in S[sid]['els'] if e['id']==eid][0]
e=el('sources','s0784'); assert '확인 필요' in e['html']; e['html']='표 2.1.1.1 · 2026. 12. 20. 원문 확인'
e=el('count','s0176'); assert e['html']=='층마다'
e['html']='층마다<br><span style="opacity:.82">일부는 직원 상주 인근 사무실 가능</span>'; e['fs']=25; e['h']=84; e['y']=627
n=S['count']['notes']
add='"다만, 층마다 둘 공기호흡기 중 일부는 직원이 상주하는 가까운 사무실에 둘 수 있습니다." — NFTC 302 표 2.1.1.1 단서'
src='[출처] 「인명구조기구의 화재안전기술기준(NFTC 302)」(국립소방연구원공고 제2026-12호, 2026. 3. 1. 시행) 표 2.1.1.1 단서 — 2026. 12. 20. 원문 확인'
assert add not in n
k='"영화상영관 · 대규모점포 · 지하역사 · 지하상가는 층마다 2개 이상입니다."'
assert k in n; n=n.replace(k,k+'\n'+add); S['count']['notes']=n+'\n'+src
n=S['target']['notes']; t='[참고] 병원은 인공소생기를 두지 않을 수 있음(NFTC 302 표 2.1.1.1 단서 — 2026. 12. 20. 원문 확인)'
assert t not in n; S['target']['notes']=n+'\n'+t
open(p,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else ''))
print('ok',p)
