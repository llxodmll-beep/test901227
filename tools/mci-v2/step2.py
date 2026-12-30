"""다수사상자 교안 V2 — 2 · 3단계: 18장 사례(레퍼런스 034) · 33장 퀴즈(레퍼런스 038).
V2 파일을 그 자리에서 고친다(웹 편집 뒤에는 다시 돌리지 않는다)."""
import json
P = 'taestep/decks/다수사상자 현장, 지휘관은 무엇을 세는가 V2.json'
d = json.load(open(P))
S = {s['id']: s for s in d['slides']}
CARD = dict(type='shape', shape='round', fill='rgba(16,29,54,0.86)', stroke='#35507F', sw=2, radius=14, color='#FFFFFF', align='center', lh=1.35)
def sub(lab, val): return f'<span style="font-size:24px;color:#9FB0C8;font-weight:500">{lab}</span><br><span style="color:#FFFFFF;font-weight:700">{val}</span>'

# ── 18장 영종대교: 그때 알던 것 → 멈춤(보기 셋 · 20초) → 나중에 밝혀진 것 → 지휘관 팁
s = S['yeongjong']; keep = {e['id']: e for e in s['els']}
cap = keep['yj-cap']; cap['html'] = '재구성 그림 · 실제 당시는 짙은 안개, 영종대교는 현수교'
els = [keep['yj-fade'], cap, keep['yj-l']]
h = keep['yj-h']; h['html'] = '2부 입장별 임무 · 인천 실제 사례 · 그때 알던 것'; els.append(h)
t = keep['yj-t']; t.update(html='오전 9시 45분, 안개 낀 다리 위 — <span style="color:#FF8A3D">선착대</span>가 막 도착했습니다', fs=54); els.append(t)
then = [('언제', '2015. 2. 11. 오전 9시 45분'), ('어디서', '영종대교 서울 방향 상부도로'), ('날씨', '짙은 안개 · 시야 10m 안팎'), ('보이는 것', '엉킨 차량 · 끝이 안 보임')]
W = 418
for i, (a, b) in enumerate(then):
    els.append(dict(CARD, id=f'yj-n{i}', x=96 + i * (W + 18), y=690, w=W, h=96, html=sub(a, b), fs=28, anim='rise', delay=0.6 + i * 0.08))
els.append(dict(type='text', id='yj-q', x=96, y=806, w=1500, h=44, html='<span style="color:#FF8A3D;font-weight:800">멈춤</span>　지휘관이라면 <b>무엇부터</b> 셉니까? 하나만 고르십시오', fs=30, color='#FFFFFF', weight=600, align='left', lh=1.3, step=1, exit=2, anim='rise'))
ops = ['맨 앞 차부터 차례로', '구역을 나눠 구역마다', '구급차가 모인 곳부터']
OW = 489
for i, o in enumerate(ops):
    els.append(dict(CARD, id=f'yj-o{i}', x=96 + i * (OW + 18), y=858, w=OW, h=60, html=f'<span style="color:#FF8A3D;font-weight:800">{i+1}</span>　{o}', fs=28, weight=600, step=1, exit=2, anim='rise', delay=0.1 + i * 0.08))
els.append(dict(type='widget', id='yj-clock', kind='countdown', sec=20, x=1660, y=790, w=164, h=164, step=1, exit=2, anim='fade'))
els.append(dict(type='text', id='yj-r', x=96, y=806, w=1728, h=36, html='<span style="color:#FF8A3D;font-weight:800">나중에 밝혀진 것</span>　언론 보도 · 부상자 수는 집계 시점마다 다릅니다(63 · 65명)', fs=26, color='#C9D3E3', weight=500, align='left', lh=1.3, step=2, anim='fade'))
res = [('차량', '106대 연쇄 추돌'), ('사상자', '사망 2 · 부상 63~65'), ('이송', '16개 병원 분산')]
RW = 564
for i, (a, b) in enumerate(res):
    els.append(dict(CARD, id=f'yj-s{i}', x=96 + i * (RW + 18), y=846, w=RW, h=64, html=f'<span style="color:#9FB0C8;font-weight:500">{a}</span>　<b>{b}</b>', fs=28, step=2, anim='rise', delay=0.1 + i * 0.08))
tip = keep['yj-tip']; tip.update(step=3, html='<span style="font-weight:800">지휘관 팁</span>　한 곳에서 다 세지 못합니다 — 구역을 나눠 세고, 구역마다 기준 시각을 붙여 올립니다.')
for k in [k for k in tip if k.startswith('idle')]: tip.pop(k)
els += [tip, keep['pg-track'], keep['pg-bar']]
s['els'] = els
s['notes'] = """[시간] 2분 · 클릭 3번
[흐름 — 레퍼런스 034 「결말을 숨기고, 멈추고, 까닭을 묻는다」] 그때 알던 것 → 멈춤(혼자 고르기 20초) → 나중에 밝혀진 것 → 지휘관 팁. 결과(106대 · 사상자 수)는 클릭 2 전에는 말하지 않습니다.
(장이 열리면) "앞 장에서 '고속도로처럼 길게 퍼진 현장'을 말씀드렸습니다. 인천에서 실제로 있었습니다. 2015년 2월 11일 오전 9시 45분, 영종대교 서울 방향입니다. 짙은 안개로 시야가 10m 안팎이었습니다. 여러분이 선착대로 막 도착했습니다. 차량이 엉켜 있고 끝이 안 보입니다."
(클릭 1 — 보기 셋 · 20초 초시계) "말하지 말고 하나만 고르십시오. 20초 드리겠습니다." → 초시계가 끝나면 "셋 세면 손가락으로 1 · 2 · 3 — 하나, 둘, 셋." 갈린 쪽에서 한 명씩 "무엇을 보고 그것을 골랐습니까?" 정답을 먼저 말하지 않습니다.
(클릭 2 — 나중에 밝혀진 것) "차량 106대였습니다. 사망 2명, 부상자는 63명이라는 보도도 65명이라는 보도도 있습니다. 같은 사고인데 숫자가 다릅니다 — 언제 셌느냐가 다르기 때문입니다. 부상자는 16개 병원으로 나뉘어 갔습니다."
(클릭 3 — 지휘관 팁) "한 사람이 다리 끝에서 끝까지 걸어 다니며 셀 수 없습니다. 구역을 나눠 구역마다 세게 하고, 올라오는 숫자에는 '○시 ○분 기준'을 붙입니다. 3부에서 이 숫자를 어떻게 모으는지 봅니다."
[보기 풀이 — 강사 의견] 1번 맨 앞부터: 끝이 안 보이는 현장에서는 한 사람이 끝까지 가는 동안 숫자가 낡습니다. 3번 구급차 모인 곳부터: 이미 모인 사람만 셉니다 — 차 안 · 뒤쪽 구간이 빠집니다. 2번 구역마다: 매뉴얼 Ⅴ-3 운영 예시 '광범위 산발형'(p.56)과 같은 방향입니다. 1 · 3번을 고른 사람이 틀렸다고 하지 말고, 무엇을 보고 골랐는지를 묻습니다.
[구분] '그때 알던 것' 네 칸 중 '보이는 것(엉킨 차량 · 끝이 안 보임)'은 짙은 안개 보도를 바탕으로 한 강사 재구성 / 언제 · 어디서 · 날씨 · 결과 칸 = 언론 보도 / 지휘관 팁 = 강사 의견(매뉴얼 Ⅴ-3 p.56과 연결) / 그림 = 설명용 재구성 그림(화면 위 '재구성 그림' 표시)
[사례 출처] 보도: 사고 2015. 2. 11. 오전 9시 45분경 영종대교 서울 방향 상부도로, 짙은 안개(다리 위 가시거리 10m 안팎), 106대 추돌, 사망 2, 인천경찰청 당일 16시 집계 사망 2 · 중상 10 · 경상 53(총 65), 부상자 인천 · 경기 16개 병원 이송 — 원본 교안 18장 노트의 출처 줄을 그대로 이어받음
[보완 V2 · 2026-12-30] 레퍼런스 034 에 맞춰 결말(106대 · 사상자 · 이송)을 클릭 2 뒤로 옮기고, 클릭 1에 보기 셋 + 20초 초시계 멈춤을 넣음. 제목을 결말 없는 문장으로."""
# 원본 노트의 [사례 출처] 줄 원문을 살린다
src = json.load(open('taestep/decks/다수사상자 현장, 지휘관은 무엇을 세는가.json'))
on = next(x for x in src['slides'] if x['id'] == 'yeongjong')['notes']
line = next((l for l in on.split('\n') if l.startswith('[사례 출처]')), None)
if line: s['notes'] = s['notes'].replace(next(l for l in s['notes'].split('\n') if l.startswith('[사례 출처]')), line)

# ── 33장 퀴즈: 문제마다 보기 셋 · 10초 · 손가락 1 · 2 · 3 → 답(틀린 답부터)
s = S['quiz']; keep = {e['id']: e for e in s['els']}
els = [keep['x0590'], keep['x0591'], keep['x0592']]
els.append(dict(type='text', id='qz-how', x=128, y=206, w=1664, h=40, html='혼자 고르기 10초 → 셋 세면 손가락 <b>1 · 2 · 3</b> → 갈리면 옆 사람과 30초 → 다시 들기', fs=26, color='#9FB0C8', weight=500, align='left', lh=1.3, anim='fade', delay=0.3))
Q = [
 ('Q1', '긴급 3 · 응급 8 · 비응급 15<br>중상은 몇 명입니까?', ['11명', '3명', '26명'], 0, '1번 · 11명', '중상 = 긴급 + 응급 (3 + 8)<br>경상은 비응급 15명'),
 ('Q2', '보건소장이 도착했습니다.<br>임시의료소장은?', ['그대로 계속 지휘한다', '인계인수서로 넘기고 보고', '바로 현장에서 철수한다'], 1, '2번 · 넘기고 보고', '인계인수서를 넘긴 뒤 통제단장에게 보고<br>넘긴 뒤에도 소방은 역할을 계속(10 · 11장)'),
 ('Q3', '도착 직후 첫 무전,<br>첫마디는 무엇입니까?', ['보이는 사상자 수', '구급차 추가 요청', '“제가 지휘합니다”'], 2, '3번 · 지휘권 선언', 'C 지휘권 선언 → R 상황보고 → A 지원요청<br>(13장 여덟 글자 · 28장 첫 5분)'),
]
for qi, (lab, q, opts, ans, big, exp) in enumerate(Q):
    x = 128 + qi * 568; st = 1 + qi * 2; an = st + 1; ao = [x, 485] if qi < 2 else [x + 528, 485]; aa = 'swing' if qi < 2 else 'swingr'
    els.append(dict(type='shape', id=f'qz{qi}-c', shape='round', x=x, y=258, w=528, h=460, fill='#101D36', stroke='#4DABF7', sw=2, radius=22, html='', step=st, anim=aa, ao=ao, dur=0.8))
    els.append(dict(type='text', id=f'qz{qi}-l', x=x + 30, y=270, w=200, h=72, html=lab, fs=60, color='#4DABF7', weight=800, align='left', lh=1.15, font='mono', step=st, anim=aa, ao=ao, dur=0.8))
    els.append(dict(type='widget', id=f'qz{qi}-t', kind='countdown', sec=10, x=x + 400, y=272, w=104, h=104, step=st, exit=an, anim='fade', delay=0.4))
    els.append(dict(type='text', id=f'qz{qi}-q', x=x + 30, y=352, w=470, h=84, html=q, fs=28, color='#FFFFFF', weight=700, align='left', lh=1.4, step=st, anim=aa, ao=ao, dur=0.8))
    for oi, o in enumerate(opts):
        oy = 450 + oi * 86
        els.append(dict(type='shape', id=f'qz{qi}-o{oi}', shape='round', x=x + 24, y=oy, w=480, h=76, fill='#16294A', radius=12, html=f'<span style="color:#4DABF7;font-weight:800">{oi+1}</span>　{o}', fs=25 if '<br>' in o else 27, color='#FFFFFF', weight=600, align='left', lh=1.25, step=st, anim='rise', delay=0.5 + oi * 0.08))
        if oi == ans:
            els.append(dict(type='shape', id=f'qz{qi}-ok', shape='round', x=x + 20, y=oy - 4, w=488, h=84, fill='rgba(0,0,0,0)', stroke='#FF8A3D', sw=4, radius=14, html='', step=an, anim='fade'))
    els.append(dict(type='shape', id=f'qz{qi}-a', shape='round', x=x, y=738, w=528, h=200, fill='#FF8A3D', radius=22, html='', step=an, anim='flip'))
    els.append(dict(type='text', id=f'qz{qi}-ab', x=x + 20, y=752, w=488, h=72, html=big, fs=46, color='#0A1426', weight=800, align='center', lh=1.3, valign='middle', step=an, anim='flip'))
    els.append(dict(type='text', id=f'qz{qi}-ae', x=x + 20, y=832, w=488, h=96, html=exp, fs=24, color='#0A1426', weight=600, align='center', lh=1.45, step=an, anim='fade', delay=0.3))
els += [keep['pg-track'], keep['pg-bar']]
s['els'] = els
s['notes'] = """[시간] 4분 · 클릭 6번
[흐름 — 레퍼런스 038 「먼저 고르게 하고, 결과는 나중에」] 문제마다: 문제 · 보기 셋이 뜨고 10초 초시계(혼자 고르기, 말하지 않기) → "셋 세면 손가락으로 1 · 2 · 3 — 하나, 둘, 셋" → 손이 갈리면 옆 사람과 30초 까닭 말하기 → 다시 들기 → 답(홀수 클릭 = 문제, 짝수 클릭 = 답). 시간이 모자라면 옆 사람과 말하기를 빼고, 혼자 고르기는 빼지 않습니다.
[답을 풀 때 — 틀린 답부터]
Q1(학습목표 03): 2번 3명 = 긴급만 셌다 — 응급도 중상입니다. 3번 26명 = 모두 더했다 — 비응급 15는 경상입니다. 답을 열면: "보고하면 — ○시 ○분 기준, 중상 11 · 경상 15입니다." (근거 p.110 · 23장)
Q2(학습목표 01): 1번 계속 지휘 = 보건소장이 오면 현장응급의료소장에게 넘깁니다. 3번 철수 = 넘긴 뒤에도 소방은 분류 · 처치 · 이송 · 운영지원 역할을 계속합니다(10장). 답: 인계인수서를 써서 넘기고, 넘긴 뒤 통제단장에게 보고(11장 · p.48 · p.63 · p.109).
Q3(학습목표 02): 1번 보이는 사상자 수 = R(상황보고)로 두 번째입니다. 2번 지원요청 = A로 세 번째입니다. 첫마디는 C — "현장 구급대는 제가 지휘합니다"(14장 무전 문구 · 28장 첫 5분 · p.38).
[추가 문제 — 시간이 남으면] M-MASS에서 '거동 불가' 중 지연은 무엇으로 가려내나? → 호흡 유무(숨을 쉬면 긴급, 안 쉬면 지연) · p.97
[하지 말 것 — 레퍼런스 038] 묻자마자 답하기 · 결과(손 든 수)부터 말하기 · 답만 말하고 넘기기 · 틀린 사람 지목하기.
[출처] 「다수사상자 발생 재난 119구급대응 표준매뉴얼」(소방청, 2024) p.110(Q1), p.48 · p.63 · p.109(Q2), p.38(Q3), p.97(추가 문제)
[보완 V2 · 2026-12-30] 문제마다 보기 셋 · 10초 초시계 · 정답 보기에 주황 테두리. 정답 자리는 1 · 2 · 3번으로 나눔(한 번호로 몰리지 않게). Q2를 '임시의료소장이 될 수 있는 사람(네 부류 외우기)'에서 '보건소장 도착 때 할 일(인계 · 보고)'로 바꿈 — 학습목표 01(지휘권 인계)에 맞춤."""
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('ok')
