# 공기호흡기 교안 — 엔진 기능 최대 활용 정리(2026-12-16)
# 빈 장 재배치 · 글자 키움 · 쓰지 않던 움직임(scramble · mask · turn · pin · 형광펜) · 장 넘김 통일
import json, sys
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분).json'
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
S = {s['id']: s for s in d['slides']}
def E(sid):
    return {e['id']: e for e in S[sid]['els']}
def put(e, **kw): e.update(kw)

# 1) 핵심 띠: 형광펜 칠하기
KEY = {'agenda': '명찰의 레인 번호(1~6) · 순번', 'why': '직원 교육(연 1회 이상)', 'target': '해당되는지 판단',
       'count': '출입구 바깥', 'sign': '보관함 앞 · 표지 · 사용방법 표지', 'spec': '‘나가라는 공기’',
       'pair': '이어서 직접 씁니다', 'safety': '참지 말고 손을 드십시오'}
for sid, ph in KEY.items():
    for e in S[sid]['els']:
        h = e.get('html') or ''
        if '>핵심</span>' in h:
            if '<mark>' not in h: h = h.replace(ph, f'<mark>{ph}</mark>', 1)
            assert '<mark>' in h, sid
            e['html'] = h; e['emph'] = 'mark'

# 2) 5장 why: 카드 키우고 아래 빈칸 메움
w = E('why')
for col, (c, bar, ref, tt, ln, body) in enumerate([('s0107','s0108','s0109','s0110','s0111','s0112'), ('s0113','s0114','s0115','s0116','s0117','s0118'), ('s0119','s0120','s0121','s0122','s0123','s0124')]):
    put(w[c], y=300, h=500, anim='turn'); put(w[bar], y=300)
    put(w[ref], y=346); put(w[tt], y=404, h=60, fs=40); put(w[ln], y=496)
    put(w[body], y=532, h=240, fs=38)
put(w['s0129'], y=832)

# 3) 12장 spec
w = E('spec')
for c, lab, num, unit, desc in [('s0287','s0288','s0289','s0290','s0291'), ('s0292','s0293','s0294','s0295','s0296'), ('s0297','s0298','s0299','s0300','s0301'), ('s0302','s0303','s0304','s0305','s0306')]:
    put(w[c], y=300, h=560); put(w[lab], y=340, fs=30, h=46)
    put(w[num], y=404, h=190, fs=150, anim='scramble'); put(w[unit], y=604, h=56, fs=36)
    put(w[desc], y=694, h=140)
put(w['s0311'], y=892)
S['spec']['tr'] = 'morph'

# 4) 15장 rules: 2×2 카드 키움 · 카드가 돌아 들어옴
w = E('rules')
for k, ids in enumerate([('s0336','s0337','s0338','s0339','s0340','s0341'), ('s0342','s0343','s0344','s0345','s0346','s0347'), ('s0348','s0349','s0350','s0351','s0352','s0353'), ('s0354','s0355','s0356','s0357','s0358','s0359')]):
    c, bar, no, tt, ds, src = ids; y0 = 290 if k < 2 else 630
    put(w[c], y=y0, h=320, anim='turn'); put(w[bar], y=y0, h=320, anim='turn')
    put(w[no], y=y0+28, h=80, fs=60, anim='scramble'); put(w[tt], y=y0+38, h=64, fs=40)
    put(w[ds], y=y0+124, h=120, fs=30, delay=.2); put(w[src], y=y0+262, h=40, delay=.3)
S['rules']['tr'] = 'morph'

# 5) 27장 q3: 압력계 키우고 핵심 띠 추가
w = E('q3')
for k, (g, lab, ans) in enumerate([('wggA','s0651','s0652'), ('wggB','s0682','s0683'), ('wggC','s0713','s0714')]):
    x = 200 + k*560
    put(w[g], x=x, y=270, w=400, h=400); put(w[lab], x=x, y=680, w=400, h=56, fs=34)
    put(w[ans], x=x, y=746, w=400, h=112, fs=28)
if 'q3key' not in w:
    k0 = dict(E('safety')['sfkey']); k0.pop('emph', None)
    k0.update(id='q3key', y=892, step=7, html='<span style="color:#FFA94D;font-weight:700">핵심</span>　'
              '<mark>270 bar 이상</mark>이면 사용 · 그보다 낮으면 충전 · 경보 영역(55 bar 이하)은 사용 금지', emph='mark')
    S['q3']['els'].append(k0)

# 6) 28장 ox: 줄 높이 · 글자 키움 · O/X 가 핀처럼 떨어짐
w = E('ox')
rows = [('s0719','s0720','s0721','s0722','s0723'), ('s0724','s0725','s0726','s0727','s0728'), ('s0729','s0730','s0731','s0732','s0733'), ('s0734','s0735','s0736','s0737','s0738'), ('s0739','s0740','s0741','s0742','s0743')]
for k, (bx, no, q, ox, ex) in enumerate(rows):
    y = 292 + k*128
    put(w[bx], y=y, h=116); put(w[no], y=y+12, h=92, fs=40); put(w[q], x=230, y=y+18, w=820, h=80, fs=34)
    put(w[ox], x=1056, y=y+14, w=88, h=88, fs=48, anim='pin'); put(w[ex], y=y+18, h=80)

# 7) 챕터 장: 큰 번호 글자 해독 · 부제 가림막에서 올라오기
for sid, (no, sub) in {'ch1': ('s0130','s0134'), 'ch2': ('s0211','s0215'), 'ch3': ('s0331','s0335'), 'ch4': ('s0417','s0421')}.items():
    w = E(sid); w[no]['anim'] = 'scramble'; w[sub]['anim'] = 'mask'

# 8) 11장 부품 점: 핀처럼 떨어짐
for e in S['parts']['els']:
    if e.get('type') == 'shape' and e.get('shape') == 'ellipse' and e.get('anim') == 'pop': e['anim'] = 'pin'

# 9) 장 넘김이 없던 장: morph 로 통일
for sid in ('agenda', 'target', 'check', 'layout', 'sources'):
    S[sid].setdefault('tr', 'morph')

out = json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else '')
open(P, 'w', encoding='utf-8').write(out); print('ok')
