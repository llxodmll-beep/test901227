"""V5 업그레이드 1회차 — 상자를 도식으로(2026-12-30 사용자 승인 「응」).
V5 교안을 그 자리에서 고친다. 장 번호를 주면 그 장만: python3 tools/fsm-deck/v5_r1.py 13
웹에서 V5 를 고친 뒤에도 고친 장만 다시 쓰므로, 같은 장을 두 번 돌리지 않는다."""
import json, sys
P = "taestep/decks/소방안전관리자 - 소방교육훈련과 소방계획서 (60분) V5.json"
A, BG, T, D, G = '#E8A45C', '#17181A', '#F4F1EA', '#D6D2C9', '#B9B4AA'

def s13(s):
    """13장: 아래 네 상자(넣을 내용 → 설계 순서 → 검토 → 문서화)를 가로 한 줄의 걸음 도식으로."""
    drop = {f'{p}{i}' for p in 'cntld' for i in range(2, 6)}
    els = [e for e in s['els'] if e['id'] not in drop]
    i_src = next(i for i, e in enumerate(els) if e['id'] == 'src')
    steps = [
        (2, '계획에 넣을 내용', '① 종류 · 주기 · 대상<br>② 내용 · 방법<br>③ 시나리오<br>④ 기타 행정지원 계획'),
        (3, '설계 · 개발 순서', '사전기획(TF · 담당자)<br>→ 기획회의<br>→ 목표 수립(역량 · 임무 · 목표)<br>→ 교육과정 · 시나리오 개발'),
        (4, '시나리오 검토 5요소', '현실성 · 위험요인<br>실시 장소 · 기상조건<br>일정(주간 · 휴일)<br>시간(주간 · 야간)'),
        (5, '문서화', f'<b style="color:{T}">계획서</b> = 시나리오<br>+ 평가 체크리스트<br><b style="color:{T}">결과서</b> = 참가자 명단<br>+ 사진 + 개선조치계획서'),
    ]
    new = []
    cx = [330, 750, 1170, 1590]; ny = 636; nd = 60
    # 초점 칸(5 문서화) — 강사 노트가 「꼭 보십시오」라고 짚는 곳
    new.append(dict(id='f5', type='shape', shape='round', x=cx[3] - 200, y=550, w=400, h=384, fill='rgba(232,164,92,0.07)',
                    stroke=A, sw=2, radius=14, step=5, anim='fade', dur=0.5, html=''))
    for k, (n, name, body) in enumerate(steps):
        x = cx[k]; foc = n == 5
        if k:  # 앞 마디에서 이어지는 선
            x0 = cx[k - 1] + nd // 2 + 6
            new.append(dict(id=f'l{n}', type='shape', shape='rect', x=x0, y=ny + nd // 2 - 1, w=x - nd // 2 - 6 - x0, h=3,
                            fill=A if foc else 'rgba(236,233,226,0.55)', step=n, anim='wipe', dur=0.5, html=''))
        new.append(dict(id=f'n{n}', type='shape', shape='ellipse', x=x - nd // 2, y=ny, w=nd, h=nd,
                        fill=A if foc else BG, stroke=A if foc else '#ECE9E2', sw=3,
                        html=f'<span style="white-space:nowrap">{n}</span>', fs=28, color=BG if foc else T, weight=700, pad=0,
                        step=n, anim='pop', delay=0.15))
        new.append(dict(id=f't{n}', type='text', x=x - 200, y=566, w=400, h=56, html=name, fs=36, color=A if foc else T,
                        weight=700, align='center', lh=1.2, step=n, anim='fade', delay=0.1))
        new.append(dict(id=f'c{n}', type='shape', shape='rect', x=x - 150, y=718, w=300, h=2, fill='rgba(236,233,226,0.22)',
                        step=n, anim='fade', delay=0.3, html=''))
        new.append(dict(id=f'd{n}', type='text', x=x - 200, y=734, w=400, h=190, html=body, fs=27, color=D, weight=500,
                        align='center', lh=1.4, step=n, anim='rise', delay=0.35))
    # 1 수립 시기: 회색 큰 상자 → 아래 걸음과 같은 마디 + 밑줄
    for e in els:
        if e['id'] == 'b1':
            e.update(y=524, h=2, fill='rgba(236,233,226,0.22)', anim='wipe')
        elif e['id'] == 'b1n':
            e.update(type='shape', shape='ellipse', x=120, y=392, w=60, h=60, fill=BG, stroke='#ECE9E2', sw=3,
                     html='<span style="white-space:nowrap">1</span>', fs=28, color=T, weight=700, pad=0, anim='pop')
        elif e['id'] == 'b1t':
            e.update(x=200, y=388, w=270, h=68)
    s['els'] = els[:i_src] + new + els[i_src:]
    # 휴대폰 세로 읽기: 달 칸 · 마디 번호는 빼고, 1 → 2 → … → 5 차례로
    order = ['b1t', 'b1d'] + [f'{p}{n}' for n in range(2, 6) for p in 'td'] + ['src']
    for e in s['els']:
        if e['id'].startswith(('m', 'n')) and e['id'][1:2].isdigit() or e['id'] in ('b1n', 'mo10', 'mo11', 'f5'):
            e['rd'] = 0
        if e['id'] in order:
            e['rk'] = order.index(e['id']) + 1
    s['notes'] = s['notes'].rstrip() + '\n[화면] 2026-12-30 V5 — 아래 네 상자를 가로 한 줄 걸음 도식(2 → 3 → 4 → 5)으로. 강조색은 5 문서화 한 곳(노트의 「꼭 보십시오」). 문구 · 클릭 순서는 그대로.'

def s15(s):
    """15장: 「예」 회색 상자 네 개 → 가는 선 + 예. """
    out = []
    for e in s['els']:
        i = e['id'][-1:]
        if e['id'][:2] == 'eb':
            e.update(y=700, h=2, fill='rgba(236,233,226,0.22)', anim='wipe')
        elif e['id'][:2] == 'ek':
            e.update(x=e['x'] - 28, y=718)
        elif e['id'][:1] == 'e' and e['id'][1:].isdigit():
            e.update(x=e['x'] - 28, y=762, w=388)
        out.append(e)
    s['els'] = out
    s['notes'] = s['notes'].rstrip() + '\n[화면] 2026-12-30 V5 — 「예」 회색 상자를 가는 선으로. 주황은 「기능」 그대로.'

def s18(s):
    """18장: 카드 여섯 장의 회색 상자를 걷고, 위에 「훈련 시작 + n분」 시간 줄(실제 시각 위치)을 더함.
    카드 번호와 시각 차례가 다르다(3번 +6분 → 2번 +10분) — 시간 줄이 그 흐름을 보여 준다."""
    M = {0: 1, 1: 10, 2: 6, 3: 13, 4: 20, 5: 22}
    ST = {0: 1, 1: 2, 2: 3, 3: 4, 4: 5, 5: 5}
    X0, PX, AY = 260, 57.6, 262          # 0~25분 → x 260~1700, 양끝에 「훈련 시작」 · 「+25분」
    for e in s['els']:
        k, n = e['id'][:-1], e['id'][-1:]
        if not n.isdigit():
            continue
        row, col = int(n) // 3, int(n) % 3
        R = 326 + row * 314
        if k == 'c':
            e.update(y=R - 8, h=2, fill=A if n == '3' else 'rgba(236,233,226,0.30)', anim='wipe')
        elif k in ('h',):
            e.update(y=R + 6)
        elif k in ('hn', 'hm'):
            e.update(y=R + 6)
        elif k == 't':
            e.update(y=R + 86)
        elif k == 'd':
            e.update(y=R + 152, h=140)
    i_src = next(i for i, e in enumerate(s['els']) if e['id'] == 'src')
    new = [dict(id='ax', type='shape', shape='rect', x=X0, y=AY - 1, w=1440, h=3, fill='rgba(236,233,226,0.30)',
                step=1, anim='wipe', dur=0.6, html='', rd=0),
           dict(id='ax0', type='text', x=120, y=AY - 19, w=128, h=36, html='훈련 시작', fs=24, color=G, weight=600,
                align='left', step=1, anim='fade', rd=0, lh=1.5),
           dict(id='ax1', type='text', x=1712, y=AY - 19, w=88, h=36, html='+25분', fs=24, color=G, weight=600,
                align='right', step=1, anim='fade', rd=0, lh=1.5)]
    for n, m in M.items():
        x = X0 + PX * m; foc = n == 3
        new.append(dict(id=f'tp{n}', type='shape', shape='ellipse', x=round(x - 22), y=AY - 22, w=44, h=44,
                        fill=A if foc else BG, stroke=A if foc else '#ECE9E2', sw=2,
                        html=f'<span style="white-space:nowrap">{n + 1}</span>', fs=24, color=BG if foc else T, weight=700, pad=0,
                        step=ST[n], anim='pop', delay=0.05, rd=0))
    s['els'] = s['els'][:i_src] + new + s['els'][i_src:]
    order = [f'{p}{n}' for n in range(6) for p in ('hn', 'hm', 't', 'd')] + ['src']
    for e in s['els']:
        if e['id'] in order:
            e['rk'] = order.index(e['id']) + 1
    s['notes'] = s['notes'].rstrip() + '\n[화면] 2026-12-30 V5 — 카드의 회색 상자를 걷고(위 가는 선), 위에 「훈련 시작 → +25분」 시간 줄을 더함. 점 = 카드 번호, 자리 = 카드에 적힌 「+n분 이내」(3번 +6분이 2번 +10분보다 앞). 문구 · 클릭 순서 그대로, 강조는 4번 119 도착 한 곳.\n[강사 참고] 시간 줄을 가리키며: 「카드 번호 순서와 실제 시각 순서가 다릅니다. 폭발 · 심정지(3번)는 6분 안에 옵니다.」(교재 38~40쪽 카드의 시각을 줄에 놓은 것 — 강사 정리)'

FIX = {13: s13, 15: s15, 18: s18}
if __name__ == '__main__':
    d = json.load(open(P, encoding='utf-8'))
    for n in map(int, sys.argv[1:]):
        FIX[n](d['slides'][n - 1])
    raw = open(P, encoding='utf-8').read()
    ind = 1 if raw.startswith('{\n "') else None
    open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else ''))
    print('고침', sys.argv[1:])
