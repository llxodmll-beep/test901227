"""다수사상자 교안 V2 — 4단계: 25장 확인 식에 점 그림(레퍼런스 047 「점 그림 — 전체 인원을 함께」).
같은 47명을 ① 분류 색으로, ② 이송 · 미이송으로 두 번 나눠 보이고, 틀린 경우(미이송 20)는 빠진 2명을 빨간 점선으로.
V2 파일을 그 자리에서 고친다. 이미 적용했으면(요소 pr-d 가 있으면) 아무것도 하지 않는다."""
import json, sys
P = 'taestep/decks/다수사상자 현장, 지휘관은 무엇을 세는가 V2.json'
d = json.load(open(P))
s = next(x for x in d['slides'] if x['id'] == 'practice')
if any(e['id'].startswith('pr-d') for e in s['els']): sys.exit('이미 적용됨')
E = {e['id']: e for e in s['els']}
# 합계 상자: 총 47명 + 중상 · 경상 · 사망 한 줄(원래 ① 줄을 옮김)
E['x0405'].update(html='총 <span data-count="47">47</span><span style="font-size:40px">명</span>', fs=92, h=130, y=344, valign='middle')
E['x0406'].update(type='text', x=1218, y=464, w=574, h=50, html='중상 17 · 경상 27 · 사망 3', fs=30, color='#FFFFFF', weight=700, align='center', step=2, anim='fade', delay=0.4)
# ② 상자를 키워 점 줄을 담고, 아래 상자들은 내린다
E['x0407'].update(y=620, h=150); E['x0408'].update(y=624, h=72, fs=40); E['x0409'].update(y=636, rd=0)  # 세로 읽기에서 순서가 밀려 나옴 — 바로 위 줄의 = 47 로 충분
for k in ('pr-w0', 'x0410'): E[k]['y'] = 790
for k in ('pr-w0', 'pr-w1', 'pr-w2', 'pr-w3'): E[k]['exit'] = 5  # 보고 상자에 가려지므로 그 클릭에 뺀다(세로 읽기 순서)
for k, dy in (('pr-w1', 804), ('pr-w2', 807), ('pr-w3', 892), ('x0411', 802), ('x0412', 846), ('pr-unk', 802)): E[k]['y'] = dy
X0, SP, R = 160, 33, 22
def xs():
    # 사망 3 · 긴급 6 · 응급 11 · 비응급 27, 묶음 사이 14px
    out, x = [], X0
    for g, n in enumerate((3, 6, 11, 27)):
        for i in range(n): out.append((g, x)); x += SP
        x += 14
    return out
COL = ['#ADB5BD', '#F03E3E', '#FAB005', '#37B24D']
dots = []
lab = dict(type='text', x=X0, y=548, w=1100, h=34, fs=24, color='#9FB0C8', weight=500, align='left', lh=1.3, rd=0)
dots.append(dict(lab, id='pr-dl1', y=532, html='① 분류로 나눈 47명 — 점 하나가 한 사람', step=2, anim='fade', delay=0.2))
for i, (g, x) in enumerate(xs()):
    dots.append(dict(id=f'pr-d{i}', type='shape', shape='ellipse', x=x, y=570, w=R, h=R, fill=COL[g], html='', radius=0, step=2, anim='pop', delay=0.25 + i * 0.012, rd=0))
# ② 같은 47명을 이송(꽉 찬 점) · 미이송(빈 점)으로 — 같은 가로 자리
for i in range(47):
    x = X0 + i * SP + (14 if i >= 25 else 0)
    e = dict(id=f'pr-e{i}', type='shape', shape='ellipse', x=x, y=706, w=R, h=R, html='', radius=0, step=3, anim='pop', delay=0.3 + i * 0.012, rd=0)
    e.update(fill='#DCE4F0') if i < 25 else e.update(fill='rgba(0,0,0,0)', stroke='#DCE4F0', sw=2)
    dots.append(e)
dots.append(dict(lab, id='pr-el', x=X0, y=734, w=1600, h=30, html='꽉 찬 점 = 이송 25 · 빈 점 = 미이송 22', fs=24, step=3, anim='fade', delay=0.9))
# 틀린 경우: 미이송 20 → 마지막 두 빈 점이 빨간 점선 — 빠진 2명
for j, i in enumerate((45, 46)):
    x = X0 + i * SP + 14
    dots.append(dict(id=f'pr-m{j}', type='shape', shape='ellipse', x=x - 5, y=701, w=R + 10, h=R + 10, fill='rgba(240,62,62,0.18)', stroke='#FF6B6B', sw=3, dash=True, html='', radius=0, step=4, exit=5, anim='pop', delay=0.4 + j * 0.1, rd=0))
# 점 줄은 합계 상자 다음, ② 상자 위에 그려지게 순서를 맞춘다
els = s['els']; i2 = els.index(E['x0409']) + 1
s['els'] = els[:i2] + dots + els[i2:]
s['notes'] = s['notes'].replace('[보완 2026-12-23]', """[점 그림 — 레퍼런스 047 「점 그림 — 전체 인원까지 함께」] (클릭 2) "점 하나가 한 사람입니다. 47명을 분류 색으로 나눴습니다." (클릭 3) "같은 47명을 이번에는 실려 갔는지로 나눕니다. 꽉 찬 점이 이송 25, 빈 점이 미이송 22. 사람은 그대로, 나누는 칼만 다릅니다 — 그래서 두 합이 같아야 합니다." (클릭 4) "미이송을 20으로 셌다면 — 빨간 점선 두 명이 어디에도 없습니다. 자차로 간 사람인지, 임시영안소에 남은 사망자인지 찾아야 합니다."
[구분] 점 그림의 순서 · 자리는 설명용(실제 누가 이송됐는지와 짝지은 것 아님). 이송 · 미이송 점은 같은 줄 자리로 맞춤.
[보완 V2 · 2026-12-30] 점 그림 두 줄 추가(분류 47 · 이송/미이송 47), 틀린 경우에 빠진 2명 표시. ① 줄 글은 합계 상자 아래로 옮김.
[보완 2026-12-23]""")
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('ok', len(dots))
