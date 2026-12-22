# 공기호흡기 교안 V3(최종본) — 장별 다듬기: AI 느낌을 덜고 고급 자료처럼 (2026-12-22~, 사용자 지시 「1장부터」)
# 사용: python3 tools/scba-deck/v3_polish.py 1   (장 번호 여러 개 가능). 해당 장 함수만 고친다.
import json, sys
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분) V3.json'
AMBER = '#E8A45C'; MUTED = '#9AA7BA'; SOFT = '#C9D3E3'

def el(s, i): return next(e for e in s['els'] if e['id'] == i)

def p1(s):
    """표지: 꼬리표 한 줄 · 제목 두 줄(밑줄 강조) · 한 줄 설명 · 한 줄 정보 · 기관과 강사."""
    s['els'] = [e for e in s['els'] if e['id'] not in ('s0003', 's0006', 's0008', 's0009')]
    k = el(s, 's0001'); k.update(y=214, h=36, html='소방안전관리자반 · 인명구조기구 실습', color=MUTED, weight=600, ls=0.14, fs=24, anim='rise', delay=0)
    t = el(s, 's0004'); t.update(y=278, h=280, fs=104, lh=1.14, ls=-0.04, weight=800, color='#FFFFFF', anim='mask', delay=0.2,
                                 html='공기호흡기,<br><u>내 손으로</u> 써 봅니다', emph='under')
    d = el(s, 's0005'); d.update(y=594, h=56, fs=34, lh=1.45, color=SOFT, weight=500, html='직접 착용하고, 짝과 함께 안전을 확인합니다', anim='rise', delay=0.9)
    m = el(s, 's0007'); m.update(y=674, h=44, w=820, fs=26, color=MUTED, weight=500, ls=0.02, html='교육생 약 80명　·　120분　·　2인 1조 착용 실습', anim='rise', delay=1.05)
    ln = el(s, 's0010'); ln.update(y=866, delay=1.2)
    el(s, 's0011').update(delay=1.25); el(s, 's0012').update(delay=1.3)
    s['notes'] = s['notes'].replace("1급 · 2급반은 표지 맨 위 「소방안전관리자반」 글을 「소방안전관리자 1급반」처럼 고쳐 씀",
                                    "1급 · 2급반은 표지 맨 위 꼬리표의 「소방안전관리자반」을 「소방안전관리자 1급반」처럼 고쳐 씀") + \
        '\n[V3 다듬기 1장] 꼬리표 두 줄 → 한 줄, 시간 내역 · 「대상/시간」 견출 틀 빼고 한 줄 정보로, 제목 빈 줄 없앰, 강조는 「내 손으로」 아래 호박색 밑줄이 그어짐(2026-12-22)'

FIX = {1: p1}
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
for n in map(int, sys.argv[1:]): FIX[n](d['slides'][n - 1])
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
print('ok', sys.argv[1:])
