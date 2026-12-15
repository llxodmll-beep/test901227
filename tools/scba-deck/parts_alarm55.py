"""공기호흡기 교안: 11장 부품 지도를 교재(1급 제2권 138쪽) 장비 사진으로 바꾸고, 경보 압력을 교재 기준 55 bar 로 통일 (2026-12-15)."""
import json, math, time, sys
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분).json'
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
S = {s['id']: s for s in d['slides']}
def el(s, i): return next(e for e in S[s]['els'] if e['id'] == i)

# ---------- 11장 부품 지도 ----------
p = S['parts']
if not any(e['id'] == 'pk-kit' for e in p['els']):
    keep = [e for e in p['els'] if e['id'] in ('s0216', 's0217', 's0218', 's0219', 's0220')]
    C = {1: '#5CD3FF', 2: '#FFA94D', 3: '#FF7B7B', 4: '#C3E86A'}
    el('parts', 's0219')['html'] = ('<span style="color:#FFA94D;font-weight:700">기억 포인트</span>　'
        '<span style="color:#5CD3FF;font-weight:700">면체</span> · <span style="color:#FFA94D;font-weight:700">용기</span> · '
        '<span style="color:#FF7B7B;font-weight:700">압력계와 경보기</span> · <span style="color:#C3E86A;font-weight:700">등지게</span>')
    KX, KY, KS = 495, 285, 0.68               # 장비 사진 자리(교재 그림 좌표 → 화면)
    def at(x, y): return (KX + (x - 219) * KS, KY + (y - 151) * KS)
    els = [{'id': 'pk-kit', 'type': 'image', 'x': KX, 'y': KY, 'w': round(1360 * KS), 'h': round(894 * KS),
            'src': 'media/scba-parts-kit-b.png', 'fit': 'contain', 'radius': 0, 'anim': 'zoom'}]
    n = [0]
    def nid(): n[0] += 1; return f'pk{n[0]:02d}'
    def text(x, y, w, h, html, fs, col, wt, step, align='left'):
        return {'id': nid(), 'type': 'text', 'x': x, 'y': y, 'w': w, 'h': h, 'html': html, 'fs': fs, 'color': col,
                'weight': wt, 'align': align, 'lh': 1.4, 'step': step, 'anim': 'fade'}
    def shape(x, y, w, h, fill, step, anim, **k):
        e = {'id': nid(), 'type': 'shape', 'x': round(x, 1), 'y': round(y, 1), 'w': round(w, 1), 'h': h, 'shape': k.pop('shape', 'rect'),
             'fill': fill, 'html': '', 'fs': 28, 'color': '#FFFFFF', 'radius': k.pop('radius', 0), 'step': step, 'anim': anim}
        e.update(k); return e
    def dot(cx, cy, step):
        c = C[step]
        return [shape(cx - 15, cy - 15, 30, 30, 'rgba(8,18,34,0.55)', step, 'pop', shape='ellipse', radius=16, stroke=c, sw=4,
                      idle='ripple', idleC='255,255,255', idleA=0.35, idleP=2.6),
                shape(cx - 5, cy - 5, 10, 10, c, step, 'pop', shape='ellipse', radius=16)]
    def lead(x1, y1, x2, y2, step):
        L = math.hypot(x2 - x1, y2 - y1); a = math.degrees(math.atan2(y2 - y1, x2 - x1)); mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        return [shape(mx - L / 2, my - 5, L, 10, 'rgba(8,18,34,0.75)', step, 'fade', rot=round(a, 2)),
                shape(mx - L / 2, my - 2, L, 4, C[step], step, 'fade', rot=round(a, 2))]
    def callout(num, name, desc, lx, ly, uw, tx, ty, step, side='L', dh=40, align='left'):
        c = C[step]; out = []
        sh = -30 if align == 'right' else (30 if side == 'R' and lx < 1400 else 0)
        out.append(text(lx + sh, ly, uw, 48, f'<span style="color:{c};font-weight:700">{num}</span> {name}', 32, '#FFFFFF', 700, step, align))
        out.append(shape(lx, ly + 51, uw, 3, c, step, 'wipe', op=0.85))
        out.append(text(lx + sh, ly + 60, uw + 40 if align == 'left' else uw, dh, desc, 24, '#C9D3E3', 400, step, align))
        ex = lx + uw if side == 'L' else lx
        out += lead(ex, ly + 52.5, tx, ty, step) + dot(tx, ty, step)
        return out
    # 클릭 1 · 면체 계통 — ② 대기호흡장치(교재 사진), ① 면체, ④ 양압조정기, ⑩ 보조마스크
    els.append({'id': 'pk-stby', 'type': 'image', 'x': 110, 'y': 246, 'w': 270, 'h': 150, 'src': 'media/scba-parts-standby-b.jpg',
                'radius': 14, 'step': 1, 'anim': 'zoom', 'stroke': 'rgba(92,211,255,0.55)', 'sw': 2})
    els.append(text(398, 252, 300, 48, f'<span style="color:{C[1]};font-weight:700">②</span> 대기호흡장치', 32, '#FFFFFF', 700, 1))
    els.append(shape(398, 303, 260, 3, C[1], 1, 'wipe', op=0.85))
    els.append(text(398, 312, 330, 80, '대기호흡 ↔ 양압호흡 전환<br>(용기 공기 대신 바깥 공기)', 24, '#C9D3E3', 400, 1))
    els += lead(398, 304.5, 310, 350, 1) + dot(310, 350, 1)
    els += callout('①', '면체', '얼굴(안면)을 보호', 110, 640, 360, *at(360, 780), 1)
    els += callout('④', '양압조정기', '면체 안 압력을 바깥보다<br>높게 유지', 110, 790, 360, *at(384, 975), 1, dh=74)
    els.append({'id': 'pk-aux', 'type': 'image', 'x': 1446, 'y': 238, 'w': 130, 'h': 155, 'src': 'media/scba-parts-aux-b.png',
                'fit': 'contain', 'radius': 0, 'step': 1, 'anim': 'zoom'})
    els.append(text(1592, 248, 228, 48, f'<span style="color:{C[1]};font-weight:700">⑩</span> 보조마스크', 32, '#FFFFFF', 700, 1))
    els.append(shape(1592, 299, 218, 3, C[1], 1, 'wipe', op=0.85))
    els.append(text(1592, 308, 228, 80, '반면형 · 음압형<br>디맨드 밸브 마스크', 24, '#C9D3E3', 400, 1))
    # 클릭 2 · 용기 계통 — ⑨ 공기용기, ⑦ 점멸장치, ③ 용기밸브
    els += callout('⑨', '공기용기', '고압 공기 충전 용기 — 산소 아님', 1450, 525, 360, *at(1190, 520), 2, side='R')
    els += callout('⑦', '점멸장치', '밸브 열면 켜지고, 잔압 빠지면 꺼짐', 680, 918, 400, *at(1100, 885), 2, align='right')
    els += callout('③', '용기밸브', '열고 닫음 · 과열 · 과충전 안전장치', 1240, 918, 400, *at(1240, 880), 2, side='R')
    # 클릭 3 · 압력 · 경보 — ⑥ 경보기, ⑤ 압력계
    els += callout('⑥', '경보기', '압력이 약 55 bar 이하면 경보음', 1450, 640, 360, *at(1086, 764), 3, side='R')
    els += callout('⑤', '압력계', '용기 안 압력(남은 공기, bar)', 1450, 755, 360, *at(1496, 810), 3, side='R')
    # 클릭 4 · 등지게 — ⑧
    els += callout('⑧', '등지게', '용기를 등에 짊어짐 · 끈으로 고정', 1450, 410, 360, *at(1335, 212), 4, side='R')
    p['els'] = keep + els
    p['bg'] = {'src': 'media/scba-parts-bg-b.jpg', 'tone': 'none', 'dim': 0, 'motion': 'zoom-in', 'speed': 0.4, 'amt': 0.3,
               'fx': [{'t': 'dust', 'n': 10, 'c': 'white', 'a': 0.15}]}
    nt = p['notes']
    nt = nt.replace('(클릭 3 · 빨강 압력 · 경보) "압력계로 남은 공기를 보고, 압력이 낮아지면 경보기가 울립니다. 교재는 약 55 bar, 형식승인 기준은 7.5 MPa(약 75 bar) 안팎입니다. 건물에 둔 제품의 값은 그 제품 설명서로 확인합니다."',
                    '(클릭 3 · 빨강 압력 · 경보) "압력계로 남은 공기를 보고, 압력이 약 55 bar 아래로 떨어지면 경보기가 울립니다. 건물에 둔 제품의 값은 그 제품 설명서로 한 번 더 확인합니다."')
    nt = nt.replace('(클릭 4 · 연두 등지게) "등지게로 용기를 등에 짊어집니다."', '(클릭 4 · 연두 등지게) "등지게로 용기를 등에 짊어지고 어깨끈 · 허리벨트로 고정합니다."')
    nt = nt.replace(' / 경보 7.5±0.5 MPa: 「공기호흡기의 형식승인 및 제품검사의 기술기준」(소방청고시 제2024-12호, 2024. 4. 19. 개정) 제4조 제9항', '')
    nt = nt.replace('[구분] 네 덩어리 묶음은 강사 정리 · 경보 압력은 교재(약 55 bar)와 형식승인 기준(약 75 bar)이 다름 → 실습 장비 설명서 값을 함께 말함',
                    '[구분] 네 덩어리 묶음은 강사 정리 · 경보 압력은 교재 기준 약 55 bar 로 통일(2026-12-15 사용자 결정). 형식승인 고시(소방청고시 제2024-12호 제4조 제9항 제1호)는 7.5 ± 0.5 MPa(약 75 bar) — 질문이 나오면 "제품마다 다르니 설명서 값을 본다"로 답함')
    import re
    nt = re.sub(r'\[그림\][^\n]*', '[그림] 장비 사진 · 대기호흡장치 사진 · 보조마스크: 한국소방안전원 「1급 소방안전관리자」 제2권(2026) 138쪽 그림(교재가 밝힌 원출처: 중앙소방학교 「화재대응능력 2급」 2025년)에서 번호 글씨를 지우고 오려 냄(2026-12-15). 번호 위치는 교재 그림과 같음', nt)
    p['notes'] = nt

# ---------- 경보 압력 75 → 55 ----------
e = el('spec', 's0294'); e['html'] = '<span data-count="55">55</span>'
el('spec', 's0296')['html'] = '교재 기준<br>(1급 제2권 137쪽)'
S['spec']['notes'] = (S['spec']['notes']
    .replace('"공기가 7.5 메가파스칼, 약 75 bar 까지 줄면 경보가 울립니다."', '"공기가 약 55 bar 까지 줄면 경보가 울립니다. 제품마다 조금씩 다르니 설명서 값도 봅니다."')
    .replace('제4조 제9항 제1호((7.5 ± 0.5) MPa · 잔여 200 L 이상, 2024. 4. 19. 개정)', '제4조 제9항 제1호(잔여 200 L 이상, 2024. 4. 19. 개정) / 경보 압력 약 55 bar: 한국소방안전원 「1급 소방안전관리자」 제2권(2026) 137쪽')
    .replace('[참고] 교재마다 경보 압력이 75 bar · 55 bar 로 다르게 적혀 있으나 현행 형식승인 고시는 7.5 ± 0.5 MPa(약 75 bar) — 실습 장비 사용설명서 값도 함께 확인',
             '[참고] 경보 압력은 교재 기준 약 55 bar 로 통일(2026-12-15 사용자 결정 — 자격시험 교재 기준). 형식승인 고시는 (7.5 ± 0.5) MPa(약 75 bar)라 제품에 따라 더 높게 울릴 수 있음 — 실습 장비 사용설명서 값 확인'))
el('alarm', 's0364')['html'] = '<span data-count="55">55</span>'
S['alarm']['notes'] = S['alarm']['notes'].replace('제4조 제9항 제1호 / 중앙소방학교', '제4조 제9항 제1호(잔여 200 L) / 경보 약 55 bar: 1급 소방안전관리자 제2권 137쪽 / 중앙소방학교')
for w in ('wggA', 'wggB', 'wggC'): el('q3', w)['red'] = 55
el('q3', 'wggC')['value'] = 50
S['q3']['notes'] = S['q3']['notes'].replace('C 70 bar — 경보 압력(7.5 ± 0.5 MPa) 아래. 쓰면 안 되고 즉시 충전.', 'C 50 bar — 경보 압력(교재 약 55 bar) 아래. 쓰면 안 되고 즉시 충전.')
S['q3']['notes'] = S['q3']['notes'].replace('70 bar', '50 bar')
el('nums', 'nm1n1')['html'] = el('nums', 'nm1n1')['html'].replace('data-count="75">75<', 'data-count="55">55<')
el('nums', 'nm1l1')['html'] = '경보 압력 · 교재 기준'
S['nums']['notes'] = S['nums']['notes'].replace('경보는 75 bar 안팎에서 울리고', '경보는 약 55 bar 에서 울리고')
el('closing', 's0767')['html'] = el('closing', 's0767')['html'].replace('경보 75 bar', '경보 55 bar')
d['modified'] = time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime())
out = json.dumps(d, ensure_ascii=False, indent=1)
open(P, 'w', encoding='utf-8').write(out + ('\n' if raw.endswith('\n') else ''))
left = [ (s['id'], m) for s in d['slides'] for m in [json.dumps(s, ensure_ascii=False)] if '75 bar' in m or '"75"' in m or '7.5 ±' in m ]
print('left 75 mentions:', [(i, m.count('75')) for i, m in left])

# ---------- 55 로 바꾼 뒤 말 맞춤 (기준 출처 · '안팎' → '이하') ----------
d = json.loads(open(P, encoding='utf-8').read()); S = {s['id']: s for s in d['slides']}
el('spec', 's0309')['html'] = '숫자 네 개가 <span style="color:#E8590C;font-weight:700">성능 기준</span>입니다'
el('spec', 'hdbadge')['html'] = '고시 · 교재'
el('spec', 's0295')['html'] = 'bar 이하에서 울림'
el('alarm', 's0365')['html'] = 'bar 아래로 내려가면 경보'
el('nums', 'nm1n1')['html'] = el('nums', 'nm1n1')['html'].replace('> bar 안팎<', '> bar 이하<')
el('nums', 'nm1s1')['html'] = '교재 제2권 137쪽'
S['nums']['notes'] = S['nums']['notes'].replace('[구분] 270 bar 는 교재 기준(착용 시 확인) — 나머지는 법령 · 고시 기준.',
    '[구분] 270 bar · 경보 55 bar 는 교재 기준(경보 55 bar 는 2026-12-15 사용자 결정으로 통일, 고시는 7.5 ± 0.5 MPa) — 나머지는 법령 · 고시 기준.')
S['nums']['notes'] = S['nums']['notes'].replace('「화재대응능력 2급」 136쪽 ⑮ /', '「화재대응능력 2급」 136쪽 ⑮ / 한국소방안전원 「1급 소방안전관리자」 제2권(2026) 137쪽(경보 약 55 bar) /')
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
print('wording ok')
