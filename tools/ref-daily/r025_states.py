#!/usr/bin/env python3
# 레퍼런스 025 · 빈 화면 · 기다림 · 실패 — 2026-12-25 (UI · UX 레퍼런스 교안 4회차 · 갈래 U3 상태 보여 주기 · 사용자 지시)
# 원문 읽음(2026-12-25): KRDS 스피너 · 긴급 공지 · 오류(기본 패턴) · 입력폼 / Apple HIG Loading · Progress indicators · Writing / Android Progress indicators.
# 검색 요약만: 닐슨 노먼 그룹 응답 시간 · IBM Carbon 빈 화면/불러오기 · GOV.UK 서비스 문제 쪽(누리집이 이 환경에서 열리지 않음).
# 009 · 012 · 019 가 「빈 화면 · 오류」를 한두 칸으로 다뤘다 → 여기서는 상태 가르기 · 시간 · 자리 · 문구만 깊게. 024(잠깐 뜨는 알림)와도 겹치지 않게.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("025", "레퍼런스 025 · 빈 화면 · 기다림 · 실패 — 내용이 없을 때 화면이 할 말",
         "비었는지 · 오는 중인지 · 실패했는지를 가르고, 기다림은 1초 · 10초로, 실패는 자리와 문구로 정하기", "레퍼런스 025 · 빈 화면 · 기다림 · 실패")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"
SRC = "[출처] 원문 읽음(2026-12-25): KRDS(krds.go.kr) 스피너 · 오류 · 입력폼 · 긴급 공지 / Apple Human Interface Guidelines 「Loading」 · 「Progress indicators」 · 「Writing」 / Android 개발자 문서 「Progress indicators」."
SUM = "[검색 요약 — 원문 못 읽음] 닐슨 노먼 그룹(응답 시간 0.1 · 1 · 10초), IBM Carbon(뼈대 화면 · 빈 화면), GOV.UK(서비스 문제 쪽). 누리집이 이 환경에서 열리지 않았다."
SCOPE = "[확인 범위] 견본 그림 · 예시 문구 · 「시킬 말」 · 우리 자료 풀이는 새로 만든 것(우리 판단). 실제 휴대전화에서 본 것이 아니다."


def bars(p, x, y, w, n, gap=34, h=14, c=GRY2, **kw):
    ws = [1.0, 0.86, 0.94, 0.62, 0.9, 0.7, 0.8]
    return [S(p, x, y + i * gap, round(w * ws[i % 7]), h, c, shape="rect", radius=7, **kw) for i in range(n)]


def panel(p, when, avoid, say):
    x = 1000
    return [D.card(p, x, 240, 810, 630, step=1, anim="rise", dur=0.5),
            D.tag(p, x + 24, 262, 170, "언제 쓰나", fill=NAVY, step=1, anim="fade", delay=0.1),
            T(p, x + 24, 312, 762, 124, when, fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=0.15),
            D.tag(p, x + 24, 446, 150, "피할 때", fill=RED, step=1, anim="fade", delay=0.2),
            T(p, x + 24, 496, 762, 124, avoid, fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=0.25),
            D.tag(p, x + 24, 630, 290, "Claude 에게 시킬 말", fill=ORG, step=2, anim="fade"),
            D.code(p, x + 24, 680, 762, 172, say, fs=24, step=2, anim="rise", dur=0.5, delay=0.1)]


def mock(p, label):
    return [D.card(p, 110, 240, 860, 630, anim="fade", dur=0.4),
            T(p, 136, 256, 800, 40, label, fs=24, color=MUT, weight=700, anim="fade")]


def tabbar(p, x, y, w, items, sel=0, h=84, badge=None, **kw):
    """아래 탭 막대 — 고른 칸은 채운 아이콘 + 위 표시 줄 + 굵은 이름"""
    o = dict(anim="fade"); o.update(kw)
    els = [S(p, x, y, w, h, WHITE, shape="rect", radius=0, **o), S(p, x, y, w, 2, GRY2, shape="rect", radius=0, **o)]
    cw = w / len(items)
    for k, t in enumerate(items):
        cx = round(x + k * cw); on = k == sel
        ix = round(cx + cw / 2 - 13)
        if on: els.append(S(p, round(cx + cw / 2 - 22), y, 44, 5, ORG, shape="rect", radius=2, **o))
        els.append(S(p, ix, y + 12, 26, 26, NAVY if on else WHITE, radius=7, stroke=NAVY if on else MUT, sw=3, **o))
        els.append(T(p, cx, y + 42, round(cw), 36, t, fs=24, color=NAVY if on else MUT, weight=900 if on else 500, align="center", lh=1.2, **o))
        if badge == k: els.append(S(p, ix + 18, y + 6, 16, 16, RED, shape="round", radius=8, **o))
    return els


def phone(p, x, y, h=506, w=360, title=None, back=False, tabs=None, sel=0, lines=5, close=False, badge=None, **kw):
    """휴대폰 견본 — 머리줄(뒤로 + 제목) · 본문 자리 · 아래 탭 막대"""
    o = dict(anim="fade"); o.update(kw)
    els = [S(p, x - 6, y - 6, w + 12, h + 12, NAVY, radius=34, **o), S(p, x, y, w, h, WHITE, radius=28, **o)]
    cy = y + 24
    if title:
        if back: els.append(T(p, x + 10, y + 16, 50, 56, "‹", fs=44, color=NAVY, weight=800, align="center", valign="middle", lh=1.0, **o))
        els.append(T(p, x + (62 if back else 22), y + 16, w - 130, 56, title, fs=28, color=NAVY, weight=900, valign="middle", lh=1.0, **o))
        if close: els.append(T(p, x + w - 64, y + 16, 50, 56, "×", fs=38, color=NAVY, weight=700, align="center", valign="middle", lh=1.0, **o))
        els.append(S(p, x, y + 76, w, 2, GRY2, shape="rect", radius=0, **o)); cy = y + 100
    els += bars(p, x + 22, cy, w - 44, lines, gap=36, h=14, **o)
    if tabs: els += tabbar(p, x, y + h - 96, w, tabs, sel=sel, badge=badge, **kw) + [S(p, x + w // 2 - 50, y + h - 12, 100, 5, GRY, shape="rect", radius=3, **o)]
    return els


def cap(p, x, y, w, txt, ok=None, **kw):
    """견본 위 설명 — ok True = 좋은 예, False = 나쁜 예"""
    c = NAVY if ok is None else ("#1E6B4A" if ok else RED); pre = "" if ok is None else ("○ " if ok else "× ")
    o = dict(anim="fade"); o.update(kw)
    return T(p, x, y, w, 40, pre + txt, fs=24, color=c, weight=800, align="center", lh=1.2, **o)


def num(p, x, y, n, txt, w=380, **kw):
    o = dict(step=1, anim="pop", dur=0.4); o.update(kw)
    return [T(p, x, y, 110, 56, n, fs=28, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=10, pad=0, lh=1.0, **o),
            T(p, x + 122, y, w, 56, txt, fs=25, color=NAVY, weight=800, valign="middle", lh=1.2, **o)]


def frame(p, x, y, w=360, h=506, title="교육 일정", **kw):
    return phone(p, x, y, h=h, w=w, title=title, lines=0, **kw)


def spinner(p, cx, cy, r=34, d=14, **kw):
    """스피너 견본 — 점 여덟 개(엔진에 도는 효과가 없어 정지 도형)"""
    import math
    o = dict(anim="fade"); o.update(kw)
    cs = ["#0B1B33", "#2B3B57", "#4B5B78", "#6E7D97", "#8E9BB1", "#A9B4C6", "#C3CCDA", "#D9E0EA"]
    return [S(p, round(cx + r * math.cos(-math.pi / 2 - k * math.pi / 4) - d / 2), round(cy + r * math.sin(-math.pi / 2 - k * math.pi / 4) - d / 2), d, d, cs[k], shape="ellipse", radius=0, **o) for k in range(8)]


def msg(p, x, y, w, head, sub, btn=None, mark="–", mc=MUT, **kw):
    """화면 가운데 안내 — 표시 · 무슨 상태 · 까닭/다음 · 단추"""
    o = dict(anim="fade"); o.update(kw)
    els = [T(p, x + w // 2 - 34, y, 68, 68, mark, fs=36, color=WHITE, weight=900, align="center", valign="middle", fill=mc, radius=34, pad=0, lh=1.0, **o),
           T(p, x, y + 86, w, 44, head, fs=27, color=NAVY, weight=900, align="center", lh=1.3, **o),
           T(p, x, y + 134, w, 76, sub, fs=24, color=INK, weight=500, align="center", lh=1.4, **o)]
    if btn: els.append(T(p, x + (w - 200) // 2, y + 226, 200, 60, btn, fs=25, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=10, pad=0, lh=1.0, **o))
    return els


def skel(p, x, y, w, n=3, **kw):
    """뼈대 화면 — 내용이 놓일 자리만. 스치는 빛(shine)은 엔진 효과"""
    o = dict(anim="fade"); o.update(kw); els = []
    for k in range(n):
        yy = y + k * 116
        els += [S(p, x, yy, 84, 84, GRY2, radius=12, idle="shine", **o), S(p, x + 100, yy + 8, w - 100, 24, GRY2, radius=8, idle="shine", **o),
                S(p, x + 100, yy + 50, round((w - 100) * 0.62), 24, GRY2, radius=8, idle="shine", **o)]
    return els


def filled(p, x, y, w, rows, **kw):
    o = dict(anim="fade"); o.update(kw); els = []
    for k, (d, t, s) in enumerate(rows):
        yy = y + k * 116
        els += [T(p, x, yy, 84, 84, d, fs=26, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=12, pad=0, lh=1.15, **o),
                T(p, x + 100, yy, w - 100, 40, t, fs=26, color=NAVY, weight=800, lh=1.3, **o), T(p, x + 100, yy + 42, w - 100, 40, s, fs=24, color=MUT, weight=500, lh=1.3, **o)]
    return els


ROWS = [("3일", "드론 실무", "오전 9시"), ("8일", "지휘훈련", "오후 1시"), ("15일", "심폐소생술", "오전 9시")]


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 025 · UI · UX · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1050, 380, "내용이 없을 때<br>화면이<br>할 말", fs=92, color=WHITE, weight=900, lh=1.2, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 650, 1050, 100, "빈 화면 · 불러오는 중 · 실패 화면 —<br>셋을 가르고, 다음 할 일까지 보여 주기", fs=30, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    els += frame(p, 1330, 210, w=380, h=640, anim="rise", dur=0.7, delay=0.6) + skel(p, 1356, 320, 328, 4, delay=1.0)
    els.append(T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 · 보고 · 화면 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(),
        "[표지] UI · UX 레퍼런스 4회차. 갈래 U3 「상태 보여 주기」. 사용자 지시(2026-12-25): 다음 회차는 빈 화면 · 불러오는 중 · 실패 화면.\n"
        "[앞 회차와 다른 점] 009 · 012 · 019 는 ‘빈 화면과 오류는 다음 할 일을 알려 준다’까지 다뤘고, 024 는 잠깐 뜨는 알림이었다. 여기서는 화면 자체에 내용이 없을 때를 다룬다.\n" + SRC + "\n" + SUM + "\n" + SCOPE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 내용이 없는 세 가지 까닭") + [D.H1(p, "비었는지, 오는 중인지, 실패했는지를 먼저 가릅니다")]
    cols = [("비었다", "0건", "정말로 없다", ["무엇이 없는지", "왜 비었는지", "채우는 단추 하나"], NAVY),
            ("오는 중이다", "1초 · 10초", "기다리면 나온다", ["1초 안이면 표시 없음", "넘으면 스피너 · 뼈대 화면", "10초쯤이면 얼마나 남았는지"], NAVY),
            ("실패했다", "다시 시도", "기다려도 안 나온다", ["무엇이 안 됐는지", "어떻게 하면 되는지", "쓰던 내용은 그대로"], ORG)]
    for k, (t, key, d, li, c) in enumerate(cols):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 240, 553, 630, step=1, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=3) if c == ORG else {})),
                D.tag(p, x + 28, 266, 200, t, fill=c, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 28, 326, 497, 90, key, fs=60, color=c, weight=900, lh=1.2, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 28, 424, 497, 50, d, fs=30, color=NAVY, weight=800, lh=1.3, step=1, anim="fade", delay=dl + 0.15)]
        for j, s in enumerate(li):
            els += [T(p, x + 28, 512 + j * 108, 52, 52, str(j + 1), fs=26, color=c, weight=900, align="center", valign="middle", fill=PALE, radius=26, pad=0, lh=1.0, step=2, anim="pop", dur=0.35, delay=round(dl + j * 0.06, 2)),
                    T(p, x + 96, 512 + j * 108, 430, 52, s, fs=28, color=INK, weight=700, valign="middle", lh=1.25, step=2, anim="fade", delay=round(dl + j * 0.06, 2))]
    els += D.band(p, "셋은 겉모습이 같습니다 — 빈 흰 화면으로 두면 사람은 무엇인지 알 수 없습니다", 3)
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 화면에 내용이 없는 까닭은 셋이다. 사람이 할 일이 저마다 다르다 — 채운다 / 기다린다 / 다시 한다.\n[클릭] 1 세 까닭, 2 보여 줄 것 셋씩, 3 결론 띠.\n"
        "[사실 — 원문] KRDS 스피너: 1초 안에 끝나면 쓰지 않는다(오히려 방해). Apple Writing: 빈 화면에는 다음 할 일을 분명히, 되도록 단추 · 링크로. KRDS 오류: 무엇이 어디서 났는지 분명히, 고칠 방법을 함께, 입력한 값은 유지.\n"
        "[검색 요약] 10초는 닐슨 노먼 그룹의 ‘주의를 붙들 수 있는 한계’.\n[우리 판단] 세 갈래로 묶고 항목을 셋씩 맞춘 것.\n" + SRC + "\n" + SUM)


@D.add
def confuse(n, N):
    p = "cf"; els = D.chrome(n, N, "가르기 — 가장 흔한 사고") + [D.H1(p, "‘불러오지 못함’을 ‘없음’으로 보여 주지 않습니다")]
    els += mock(p, "견본 — 인터넷이 끊긴 채 일정을 열었다")
    els.append(cap(p, 150, 300, 360, "없다고 말했다", ok=False)); els += frame(p, 150, 344) + msg(p, 170, 480, 320, "일정이 없습니다", "등록된 교육이<br>없습니다.")
    els.append(cap(p, 560, 300, 360, "못 불러왔다고 말했다", ok=True, step=1)); els += frame(p, 560, 344, step=1) + msg(p, 580, 450, 320, "불러오지 못했습니다", "인터넷 연결을<br>확인해 주세요.", "다시 시도", mark="!", mc=RED, step=1, delay=0.1)
    els += panel(p, "목록 · 명단 · 일정처럼 ‘0건’이 뜻을 갖는 모든 화면. 자료를 받는 데 성공했을 때만 ‘없습니다’라고 말한다.",
                 "오류가 나면 빈 목록을 그대로 두기. 아직 받는 중인데 ‘없습니다’를 먼저 띄웠다가 내용으로 바꾸기.",
                 "자료 받기에 실패하면 ‘없습니다’ 말고 ‘불러오지 못했습니다’ + [다시 시도]. 받는 중에는 둘 다 띄우지 말 것.")
    els += D.band(p, "‘없음’으로 잘못 읽으면 사람은 다시 등록합니다 — 일이 두 번 생깁니다", 3)
    return D.slide("confuse", els, D.light_bg(n),
        "[말할 내용] 교육이 있는데 ‘일정이 없습니다’가 나오면 그 말을 믿는다. 가장 비싼 거짓말이다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[우리 기준 — 저장소 CLAUDE.md] 「빈 화면 · 찾는 것이 없을 때 · 불러오지 못했을 때를 각각 따로 만들고 … 불러오기 실패를 ‘없습니다’로 보여 주지 않는다」(2026-12-17 사용자 지시).\n"
        "[사실 — 원문] KRDS 오류: 어떤 오류가 어디서 났는지 분명히 알 수 있어야 고칠 수 있다.\n[우리 판단] 견본 문구, ‘받는 중에 먼저 띄우지 않는다’, 결론 띠의 ‘다시 등록’ 예.\n" + SRC)


@D.add
def empties(n, N):
    p = "em"; els = D.chrome(n, N, "빈 화면 1 — 비어 있는 까닭 네 가지") + [D.H1(p, "비어 있는 까닭마다 다음 할 일이 다릅니다")]
    cs = [("처음이라 비었다", "아직 교안이 없습니다", "첫 교안을 만들어 보세요.", "새 교안 만들기", "+", NAVY),
          ("찾는 것이 없다", "찾는 교안이 없습니다", "‘구급차’를 제목에서<br>찾지 못했습니다.", "검색 지우기", "?", NAVY),
          ("다 끝냈다", "모두 저장했습니다", "저장 안 한 작업본이<br>없습니다.", None, "✓", GRN),
          ("볼 수 없다", "공유된 교안이 없습니다", "관리자가 공개하면<br>여기에 나타납니다.", None, "–", MUT)]
    for k, (why, h, s, b, mk, c) in enumerate(cs):
        x = 110 + k * 430; dl = round(k * 0.1, 2)
        els += [T(p, x, 236, 410, 48, why, fs=29, color=NAVY, weight=900, align="center", lh=1.3, step=1, anim="fade", delay=dl),
                D.card(p, x, 296, 410, 400, step=1, anim="rise", dur=0.5, delay=dl)] + msg(p, x + 20, 340, 370, h, s, b, mark=mk, mc=c, step=1, delay=round(dl + 0.1, 2))
    for k, (a, b) in enumerate([("채우는 단추", "만들기 · 추가 하나"), ("되돌리는 단추", "찾은 말을 그대로 보여 줌"), ("단추 없음", "할 일이 없는 것이 좋은 소식"), ("누가 하는지", "내가 못 하면 누가 하는지")]):
        x = 110 + k * 430; dl = round(k * 0.08, 2)
        els += [S(p, x, 716, 410, 154, PALE, radius=14, step=2, anim="rise", dur=0.45, delay=dl), T(p, x + 20, 734, 370, 50, a, fs=30, color=ORG, weight=900, align="center", lh=1.2, step=2, anim="fade", delay=dl),
                T(p, x + 14, 792, 382, 60, b, fs=25, color=INK, weight=600, align="center", lh=1.3, step=2, anim="fade", delay=dl)]
    els += D.band(p, "‘자료가 없습니다’ 한 가지로 네 경우를 때우지 않습니다", 3)
    return D.slide("empties", els, D.light_bg(n),
        "[말할 내용] 같은 0건이라도 처음 온 사람, 검색한 사람, 다 끝낸 사람, 권한이 없는 사람에게 할 말이 다르다.\n[클릭] 1 네 경우, 2 다음 할 일, 3 결론 띠.\n"
        "[사실 — Apple Writing 원문] 빈 화면(다 끝낸 할 일 목록, 빈 즐겨찾기 등)은 반기고 알려 줄 기회다. 다음에 무엇을 할지 분명히 이끌고 되도록 단추나 링크를 준다. 잠깐 있다 사라질 자리이므로 꼭 필요한 정보는 거기에 두지 않는다.\n"
        "[우리 것] 네 문구는 TAESTEP 교안 목록(taestep/ts/home.js)의 실제 안내를 바탕으로 줄인 것이다. ‘모두 저장했습니다’는 견본용으로 고쳐 쓴 제목이다.\n[우리 판단] 네 갈래로 나눈 것(다른 디자인 시스템도 처음 · 결과 없음 · 오류로 나누는 것을 검색 요약에서 확인).\n" + SRC + "\n" + SUM)


@D.add
def e_parts(n, N):
    p = "ep"; els = D.chrome(n, N, "빈 화면 2 — 구성") + [D.H1(p, "빈 화면은 상태 · 까닭 · 단추 하나로 끝냅니다")]
    els += mock(p, "견본 — 교육생 명단이 아직 없을 때")
    els += frame(p, 150, 300, h=550, title="교육생 명단") + msg(p, 170, 420, 320, "아직 명단이 없습니다", "엑셀 파일을 넣으면<br>여기에 나옵니다.", "명단 넣기", mark="+", mc=NAVY)
    for k, (t, d, yy) in enumerate([("상태", "무엇이 없는지 한 문장", 500), ("까닭 · 결과", "채우면 무엇이 보이는지", 586), ("단추 하나", "여기서 바로 할 수 있게", 664)]):
        els += [S(p, 520, yy + 22, 26, 4, ORG, shape="rect", radius=2, step=1, anim="wipe", dur=0.3, delay=round(k * 0.08, 2)),
                T(p, 560, yy - 4, 390, 38, t, fs=27, color=NAVY, weight=900, lh=1.2, step=1, anim="fade", delay=round(k * 0.08, 2)),
                T(p, 560, yy + 34, 390, 38, d, fs=24, color=INK, weight=500, lh=1.2, step=1, anim="fade", delay=round(k * 0.08, 2))]
    els += panel(p, "처음 여는 화면 · 새로 만든 폴더 · 아직 자료를 넣지 않은 표. 화면이 할 일을 처음으로 가르치는 자리다.",
                 "꼭 알아야 할 규정 · 주의를 빈 화면에만 적기(채워지면 사라진다). 단추 여러 개, 장식 그림만 크게 두기.",
                 "빈 화면은 ‘무엇이 없는지 + 넣으면 무엇이 나오는지 + 단추 하나’로. 중요한 주의는 여기에만 두지 말 것.")
    els += D.band(p, "빈 화면은 곧 사라집니다 — 남아야 할 말은 다른 자리에 적습니다", 3)
    return D.slide("eparts", els, D.light_bg(n),
        "[말할 내용] 빈 화면은 설명서가 아니라 첫걸음 안내다. 세 가지면 충분하다.\n[클릭] 1 구성 이름 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — Apple Writing 원문] 빈 상태는 대개 잠깐이므로 사라지면 안 되는 중요한 정보를 두지 않는다. 할 수 있는 행동을 알려 주고 되도록 단추 · 링크를 준다.\n"
        "[다른 의견 — 검색 요약] IBM Carbon 은 주 단추를 빈 자리 안에 넣지 말고, 채워졌을 때와 같은 자리에 두라고 한다(자리가 옮겨 다니지 않게). Apple 은 빈 화면에 단추를 주라고 한다. 우리는 원문을 읽은 Apple 쪽을 따르되, 평소 단추 자리에도 같은 단추를 그대로 둔다(우리 판단).\n[우리 판단] 세 부분 이름과 견본 문구.\n" + SRC + "\n" + SUM)


@D.add
def times(n, N):
    p = "tm"; els = D.chrome(n, N, "기다림 1 — 시간으로 고르기") + [D.H1(p, "1초 안이면 두고, 10초쯤이면 남은 양을 보여 줍니다")]
    zones = [(110, 380, "1초 안", "표시하지 않는다", "번쩍이는 표시가<br>오히려 방해된다", GRY, NAVY), (510, 780, "1초 ~ 10초", "스피너 · 뼈대 화면", "오고 있다는 것을 알린다<br>다른 일은 계속하게 둔다", NAVY, WHITE), (1310, 500, "10초쯤부터", "진행 막대 + 취소", "얼마나 왔는지 숫자로<br>그만둘 길도 준다", ORG, WHITE)]
    for k, (x, w, t, use, d, c, tc) in enumerate(zones):
        dl = round(k * 0.15, 2)
        els += [T(p, x, 262, w, 92, t, fs=40, color=tc, weight=900, align="center", valign="middle", fill=c, radius=12, pad=0, lh=1.0, step=1, anim="wipe", dur=0.6, delay=dl),
                D.card(p, x, 376, w, 494, step=2, anim="rise", dur=0.5, delay=dl),
                T(p, x + 16, 398, w - 32, 56, use, fs=33, color=NAVY, weight=900, align="center", lh=1.3, step=2, anim="fade", delay=dl),
                T(p, x + 16, 750, w - 32, 96, d, fs=26, color=INK, weight=600, align="center", lh=1.45, step=2, anim="fade", delay=dl)]
    els += [T(p, 150, 540, 300, 90, "저장했습니다", fs=27, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.0, step=2, anim="fade")]
    els += spinner(p, 700, 600, r=56, d=24, step=2) + [T(p, 590, 690, 220, 40, "스피너", fs=24, color=MUT, weight=700, align="center", lh=1.2, step=2, anim="fade")]
    els += skel(p, 880, 490, 360, 2, step=2) + [T(p, 880, 706, 360, 40, "뼈대 화면", fs=24, color=MUT, weight=700, align="center", lh=1.2, step=2, anim="fade")]
    els += [T(p, 1350, 492, 420, 60, "58%", fs=48, color=ORG, weight=900, align="center", lh=1.2, step=2, anim="fade"), S(p, 1350, 570, 420, 24, GRY2, radius=12, step=2, anim="fade"), S(p, 1350, 570, 244, 24, ORG, radius=12, step=2, anim="wipe", dur=1.4, delay=0.4),
            T(p, 1350, 608, 420, 44, "12개 가운데 7개 받음", fs=25, color=INK, weight=600, align="center", lh=1.3, step=2, anim="fade"), T(p, 1480, 668, 160, 54, "취소", fs=25, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=10, pad=0, lh=1.0, step=2, anim="fade")]
    els += D.band(p, "먼저 시간을 잽니다 — 몇 초인지 모르면 표시도 고를 수 없습니다", 3)
    return D.slide("times", els, D.light_bg(n),
        "[말할 내용] 기다림 표시는 취향이 아니라 시간으로 고른다.\n[클릭] 1 시간 눈금, 2 쓸 것, 3 결론 띠.\n"
        "[사실 — 원문] KRDS 스피너: 1초 안에 끝나는 일에는 쓰지 않는다. 피할 수 없는 기다림에만, 장식으로 쓰지 않는다. Apple Loading: 되도록 빨리 무언가 보여 주고(자리 표시 등), 받는 동안 다른 일을 하게 한다. 길이를 알면 양이 보이는 표시, 모르면 계속 도는 표시. Apple Progress: 멈춰도 해가 없으면 취소 단추를 준다.\n"
        "[검색 요약] 닐슨 노먼 그룹: 0.1초 = 바로 반응한 느낌, 1초 = 생각의 흐름이 이어지는 한계, 10초 = 주의를 붙들 수 있는 한계이며 더 길면 % 표시. 쓰임에 따라 달라지는 어림값이다. IBM Carbon 은 뼈대 화면을 1~3초 정도만 보이게 하고, 3초보다 길 것 같으면 스피너를 쓰라고 한다 — 시스템마다 경계가 다르다.\n"
        "[우리 판단] 세 구간으로 합친 것. 막대 길이는 시간 비례가 아니다. 58% 는 12개 가운데 7개(7 ÷ 12)의 예시.\n[한계] 스피너 견본은 정지 도형이다(엔진에 도는 효과가 없음).\n" + SRC + "\n" + SUM)


@D.add
def s_spin(n, N):
    p = "sp"; els = D.chrome(n, N, "기다림 2 — 스피너") + [D.H1(p, "스피너는 기다리는 그 자리에 하나만 둡니다")]
    els += mock(p, "견본 — [제출]을 누른 직후")
    form = lambda x, **k: [T(p, x + 22, 450, 316, 40, "이름", fs=24, color=MUT, weight=700, lh=1.2, **k), S(p, x + 22, 490, 316, 60, PALE, radius=10, **k), T(p, x + 22, 566, 316, 40, "연락처", fs=24, color=MUT, weight=700, lh=1.2, **k), S(p, x + 22, 606, 316, 60, PALE, radius=10, **k)]
    a = dict(anim="fade"); b = dict(anim="fade", step=1)
    els.append(cap(p, 150, 300, 360, "단추 안에 하나", ok=True)); els += frame(p, 150, 344, title="교육 신청") + form(150, **a)
    els += [T(p, 172, 724, 316, 76, "보내는 중", fs=26, color=WHITE, weight=800, align="center", valign="middle", fill="#5B6577", radius=12, pad=0, lh=1.0, **a)] + [dict(e, fill=c) for e, c in zip(spinner(p, 212, 762, r=17, d=8), ["#FFFFFF", "#E8ECF2", "#D0D7E2", "#B9C2D0", "#A3AEBF", "#8F9BAE", "#7F8B9F", "#717D91"])]
    els.append(cap(p, 560, 300, 360, "여기저기 돈다", ok=False, step=1)); els += frame(p, 560, 344, title="교육 신청", step=1) + form(560, **b)
    for cx, cy, r, d in [(862, 388, 20, 9), (870, 520, 16, 8), (740, 600, 48, 20), (870, 636, 16, 8)]: els += spinner(p, cx, cy, r=r, d=d, step=1, delay=0.1)
    els += [T(p, 582, 724, 316, 76, "제출", fs=26, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=12, pad=0, lh=1.0, **b)]
    els += panel(p, "얼마나 걸릴지 모르는 기다림. 화면 전체면 가운데 크게, 단추 · 검색 칸이면 그 안에 작게. 끝나면 바로 없앤다.",
                 "1초 안에 끝나는 일, 장식. 한 화면에 둘 이상(파일마다 보여 주는 첨부 목록은 예외). 멈춰 선 스피너.",
                 "제출을 누르면 단추 안에 작은 스피너 + ‘보내는 중’, 단추는 다시 못 누르게. 1초 안에 끝나면 띄우지 마.")
    els += D.band(p, "멈춘 스피너는 고장으로 읽힙니다 — 끝났으면 치우고, 실패했으면 바꿉니다", 3)
    return D.slide("spinner", els, D.light_bg(n),
        "[말할 내용] 스피너(빙글빙글 도는 표시)는 ‘지금 이것이 진행 중’이라는 손가락이다. 여러 개면 어디를 가리키는지 모른다.\n[클릭] 1 나쁜 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 스피너 원문] 전체 화면 · 큰 맥락이 바뀌면 큰 것을 가운데, 검색 칸 · 단추 같은 한 요소면 작은 것을 그 안에. 처리 중인 곳 가까이, 양식 제출은 단추 안에. 화면에 하나까지(작은 부품의 일부 · 파일 올리기 항목은 예외). 끝없이 도는 스피너는 멈추지 않는다. 대비 3:1 이상, 시작과 끝을 화면 읽기 프로그램에 알린다(aria-live=\"polite\").\n"
        "[사실 — Apple Progress 원문] 멈춘 표시는 멎은 것으로 읽힌다. 늘 같은 자리에. 끝나면 사라진다.\n"
        "[서로 다른 점] 글자: Apple 은 스피너에 글을 붙이지 않아도 되고 ‘불러오는 중’ 같은 뻔한 말을 피하라고 한다. KRDS 는 ‘로딩 중’ 예시를 보여 준다. 우리는 ‘보내는 중’처럼 무엇을 하는지 적는 쪽을 고른다(우리 판단).\n[우리 판단] 단추를 다시 못 누르게 하는 것.\n" + SRC)


@D.add
def s_skel(n, N):
    p = "sk"; els = D.chrome(n, N, "기다림 3 — 뼈대 화면(스켈레톤)") + [D.H1(p, "모양을 아는 화면은 자리부터 보여 줍니다")]
    els += mock(p, "견본 — 처음 여는 일정 목록")
    els.append(cap(p, 150, 300, 360, "받는 중 — 자리만")); els += frame(p, 150, 344) + skel(p, 172, 446, 316, 3)
    els.append(cap(p, 560, 300, 360, "받은 뒤 — 같은 자리", step=1)); els += frame(p, 560, 344, step=1) + filled(p, 582, 446, 316, ROWS, step=1, delay=0.1)
    els += panel(p, "목록 · 카드 · 표처럼 모양이 정해진 화면을 처음 열 때. 글과 그림이 놓일 자리를 옅은 칸으로 먼저 그린다.",
                 "단추 하나 · 저장처럼 작은 일(스피너). 진짜와 다른 모양의 뼈대. 뼈대와 스피너를 함께 쓰기.",
                 "처음 여는 목록은 뼈대 화면으로. 실제 줄과 높이 · 자리를 똑같이 맞춰 내용이 나와도 화면이 밀리지 않게.")
    els += D.band(p, "뼈대의 자리가 진짜와 같아야 합니다 — 다르면 내용이 뜰 때 화면이 튑니다", 3)
    return D.slide("skeleton", els, D.light_bg(n),
        "[말할 내용] 뼈대 화면(스켈레톤)은 내용이 놓일 자리를 옅은 칸으로 미리 그려 둔 것이다. 견본의 스치는 빛은 ‘오는 중’이라는 표시다.\n[클릭] 1 받은 뒤 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — Apple Loading 원문] 되도록 빨리 무언가 보여 준다 — 자리 표시용 글 · 그림 · 움직임을 두었다가 내용이 오면 바꾼다.\n"
        "[검색 요약] IBM Carbon: 뼈대는 처음 여는 화면에, 1~3초 정도만. 단추 같은 것은 뼈대로 만들지 않는다. GitLab: 뼈대와 스피너를 함께 쓰지 않는다.\n[원문에 없음] KRDS 스피너 항목에는 뼈대 화면 이야기가 없다.\n[우리 판단] 자리 · 높이를 똑같이 맞추라는 기준과 까닭.\n[우리 앱 기준] 앱 화면에는 빛 번짐 · 흐르는 그러데이션을 쓰지 않으므로, 앱에 넣는다면 스치는 빛 없이 옅은 칸만 둔다.\n" + SRC + "\n" + SUM)


@D.add
def s_bar(n, N):
    p = "pb"; els = D.chrome(n, N, "기다림 4 — 진행 막대") + [D.H1(p, "양을 알면 숫자로, 고른 속도로 보여 줍니다")]
    els += mock(p, "견본 — 파일 12개를 올리는 중")
    def bar(y, t, pct, c, note, ok, **k):
        o = dict(anim="fade"); o.update(k); w = 780
        return [T(p, 150, y, 560, 44, t, fs=27, color=NAVY, weight=800, lh=1.3, **o), T(p, 730, y, 200, 44, "%d%%" % pct, fs=32, color=c, weight=900, align="right", lh=1.2, **o),
                S(p, 150, y + 54, w, 26, GRY2, radius=13, **o), S(p, 150, y + 54, round(w * pct / 100), 26, c, radius=13, **dict(o, anim="wipe", dur=1.4)),
                T(p, 150, y + 94, w, 44, ("○ " if ok else "× ") + note, fs=25, color=GRN if ok else RED, weight=700, lh=1.3, **o)]
    els += bar(316, "12개 가운데 9개 올림", 75, NAVY, "센 만큼 움직인다 — 9 ÷ 12 = 75%", True) + bar(496, "올리는 중", 90, RED, "90%까지 5초, 나머지 10%에 5분", False, step=1)
    els += [T(p, 150, 676, 780, 44, "그만둘 길", fs=27, color=NAVY, weight=800, lh=1.3, step=1, anim="fade"),
            T(p, 150, 732, 180, 64, "취소", fs=26, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=10, pad=0, lh=1.0, step=1, anim="fade"), T(p, 350, 732, 590, 64, "잃는 것이 있으면 [일시 멈춤]도 함께", fs=25, color=INK, weight=600, valign="middle", lh=1.3, step=1, anim="fade")]
    els += panel(p, "개수 · 크기 · 단계를 셀 수 있는 일(파일 올리기 · 변환 · 내려받기). 길어도 얼마나 남았는지 알면 기다린다.",
                 "양을 모르는데 막대를 꾸며 채우기. 막판에 멈춰 서는 막대. 도는 표시와 막대를 중간에 바꿔 끼우기.",
                 "‘12개 가운데 9개’처럼 센 값으로 채워 줘. 모르면 막대를 쓰지 말고, 취소하면 무엇이 남는지도 알려 줘.")
    els += D.band(p, "막대가 거짓말하면 다음부터는 숫자도 믿지 않습니다", 3)
    return D.slide("bar", els, D.light_bg(n),
        "[말할 내용] 진행 막대는 약속이다. 셀 수 있을 때만 쓴다.\n[클릭] 1 나쁜 막대 + 그만둘 길 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — Apple Progress 원문] 되도록 양이 보이는 표시를 쓴다. 정확하고 고른 빠르기로 — 5초 만에 90%까지 가고 마지막 10%에 5분이 걸리면 속은 느낌을 준다. 모르던 양을 알게 되면 양이 보이는 표시로 바꾼다. 다만 둥근 스피너와 막대를 서로 바꿔 끼우지 않는다. 멈춰도 해가 없으면 취소, 멈추면 잃는 것이 있으면 일시 멈춤도, 취소로 진행이 사라지면 확인을 받는다. 설명은 정확하고 짧게.\n"
        "[사실 — Android 원문] 양을 아는 표시는 0.0~1.0 값으로, 모르면 값 없이 계속 움직이는 표시로.\n[우리 판단] 견본과 결론 띠.\n" + SRC)


@D.add
def s_fail(n, N):
    p = "fl"; els = D.chrome(n, N, "실패 1 — 구성") + [D.H1(p, "실패 화면은 무엇이 · 어떻게 · 남은 것을 말합니다")]
    els += mock(p, "견본 — 신청서를 보내다 연결이 끊겼다")
    els.append(cap(p, 150, 300, 360, "코드만 · 내용은 사라짐", ok=False)); els += frame(p, 150, 344, title="교육 신청") + msg(p, 170, 480, 320, "오류 (500)", "관리자에게<br>문의하세요.", mark="!", mc=MUT)
    els.append(cap(p, 560, 300, 360, "쓰던 것이 그대로", ok=True, step=1)); els += frame(p, 560, 344, title="교육 신청", step=1)
    els += [S(p, 578, 440, 324, 126, PINK, radius=12, step=1, anim="fade"), T(p, 594, 450, 300, 40, "보내지 못했습니다", fs=26, color=RED, weight=900, lh=1.3, step=1, anim="fade"), T(p, 594, 490, 300, 72, "인터넷 연결을 확인하고<br>다시 보내 주세요.", fs=24, color=INK, weight=500, lh=1.35, step=1, anim="fade"),
            T(p, 582, 584, 316, 58, "신청자 김OO", fs=24, color=INK, weight=600, valign="middle", fill=PALE, radius=10, pad=14, lh=1.0, step=1, anim="fade"), T(p, 582, 654, 316, 58, "드론 실무 3기", fs=24, color=INK, weight=600, valign="middle", fill=PALE, radius=10, pad=14, lh=1.0, step=1, anim="fade"),
            T(p, 582, 738, 316, 70, "다시 보내기", fs=26, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=12, pad=0, lh=1.0, step=1, anim="fade")]
    els += panel(p, "저장 · 전송 · 불러오기가 끝나지 못한 모든 때. 무엇이 안 됐는지, 어떻게 하면 되는지, 쓰던 것이 남았는지.",
                 "오류 번호만 던지기, 사람 탓(‘잘못 입력했습니다’), ‘앗!’ 같은 추임새, 실패했다고 쓴 내용 지우기.",
                 "실패하면 ‘무엇을 못 했는지 + 어떻게 하면 되는지 + [다시 보내기]’. 입력한 값은 지우지 말고 그대로 둬.")
    els += D.band(p, "실패보다 미운 것은 다시 쓰는 일입니다 — 쓰던 내용을 남깁니다", 3)
    return D.slide("fail", els, D.light_bg(n),
        "[말할 내용] 실패는 막을 수 없어도, 다시 쓰게 만드는 일은 막을 수 있다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 오류 원문] 오류는 알리는 데 그치지 않고 하려던 일을 마치게 이끌어야 한다. 빠르게 알아볼 크기 · 색 · 자리, 무엇이 어디서 났는지 분명히, 고칠 방법을 함께, 정중한 말. 오류가 난 곳으로 초점을 옮기고, 입력한 값은 유지한다.\n"
        "[사실 — Apple Writing 원문] 문제 가까이에 띄우고, 탓하지 않고, 고칠 방법을 분명히. ‘oops!’ · ‘uh-oh’ 같은 말은 대개 필요 없고 성의 없게 들린다.\n[우리 판단] ‘남은 것을 말한다’를 셋째 요소로 세운 것, 견본 문구.\n" + SRC)


@D.add
def where(n, N):
    p = "wh"; els = D.chrome(n, N, "실패 2 — 자리") + [D.H1(p, "실패한 만큼만 막습니다 — 한 칸이면 한 칸만")]
    cs = [("칸 하나", "그 칸 바로 아래", "연락처 형식"), ("구역 하나", "그 구역 안 + 다시 시도", "그래프만 못 받음"), ("화면 전체", "가운데 + 다시 시도", "목록을 못 받음"), ("서비스 전체", "맨 위 긴급 공지", "점검 · 장애")]
    for k, (t, d, ex) in enumerate(cs):
        x = 110 + k * 430; dl = round(k * 0.12, 2); o = dict(step=1, anim="fade", delay=round(dl + 0.1, 2))
        els += [D.card(p, x, 240, 410, 400, step=1, anim="rise", dur=0.5, delay=dl)]
        def ln(y, w=350, h=20): return S(p, x + 30, y, w, h, GRY2, radius=8, **o)
        if k == 0: els += [ln(280, 200), S(p, x + 30, 316, 350, 56, PALE, radius=10, **o), ln(400, 160), S(p, x + 30, 436, 350, 60, PINK, radius=10, stroke=RED, sw=3, **o), T(p, x + 30, 506, 350, 76, "숫자 11자리로<br>적어 주세요", fs=24, color=RED, weight=800, lh=1.35, **o)]
        if k == 1: els += [ln(276), ln(310, 260), S(p, x + 30, 350, 350, 180, PINK, radius=12, **o), T(p, x + 30, 374, 350, 44, "그래프를 못 받았습니다", fs=25, color=RED, weight=800, align="center", lh=1.3, **o), T(p, x + 115, 444, 180, 56, "다시 시도", fs=24, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=10, pad=0, lh=1.0, **o), ln(556), ln(590, 230)]
        if k == 2: els += msg(p, x + 20, 296, 370, "불러오지 못했습니다", "연결을 확인해 주세요.", "다시 시도", mark="!", mc=RED, **o)
        if k == 3: els += [T(p, x + 2, 262, 406, 96, "오늘 18~20시 점검으로<br>접수를 멈춥니다", fs=25, color=WHITE, weight=800, align="center", valign="middle", fill=RED, radius=0, pad=0, lh=1.35, **o)] + [ln(396 + j * 40, [350, 290, 330, 210, 300][j]) for j in range(5)]
        els += [T(p, x, 660, 410, 52, t, fs=33, color=ORG if k == 3 else NAVY, weight=900, align="center", lh=1.3, step=2, anim="fade", delay=dl), T(p, x, 714, 410, 44, d, fs=27, color=INK, weight=700, align="center", lh=1.3, step=2, anim="fade", delay=dl),
                T(p, x + 40, 778, 330, 56, ex, fs=25, color=MUT, weight=700, align="center", valign="middle", fill=PALE, radius=28, pad=0, lh=1.0, step=2, anim="fade", delay=dl)]
    els += D.band(p, "그래프 하나 못 받았다고 화면 전체를 오류로 덮지 않습니다", 3)
    return D.slide("where", els, D.light_bg(n),
        "[말할 내용] 실패의 크기와 알림의 크기를 맞춘다. 되는 것은 그대로 쓰게 둔다.\n[클릭] 1 네 자리, 2 이름과 예, 3 결론 띠.\n"
        "[사실 — 원문] KRDS 오류: 따로 모달을 쓰거나 오류가 난 자리에 바로 메시지를 준다(인라인 · 모달). KRDS 긴급 공지: 본문 맨 앞(메인 메뉴 아래)에 한 줄, 좁은 화면은 두 줄까지, 하나만, 링크 하나, 숨기기 단추를 두지 않고, 상황이 끝나면 내린다. 예고된 중단은 가운데 등급, 예고 없는 장애 · 재난은 높은 등급. Apple Writing: 문제 가까이에 띄운다.\n"
        "[검색 요약] GOV.UK 는 예고 없는 문제 쪽과 일부러 닫은 쪽(서비스 이용 불가)을 다른 쪽으로 나눈다.\n[우리 판단] 네 크기로 줄 세운 것. ‘구역 하나’는 원문에 이름이 없는 우리 정리다. 점검 시각은 예시. KRDS 기준으로 예고된 점검은 가운데 등급이라 실제 색은 다를 수 있다.\n" + SRC + "\n" + SUM)


@D.add
def words(n, N):
    p = "wd"; els = D.chrome(n, N, "실패 3 — 문구 고치기") + [D.H1(p, "탓하지 않고, 할 수 있는 일을 적습니다")]
    rows = [("자료 없음", "아직 등록한 교육이 없습니다. [교육 추가]"), ("로딩 중…", "명단 128명을 불러오고 있습니다"), ("오류가 발생했습니다", "저장하지 못했습니다. 쓴 내용은 남아 있습니다"), ("잘못된 입력입니다", "연락처를 숫자 11자리로 적어 주세요"), ("관리자에게 문의하세요", "10분 뒤 다시 시도해 주세요. 계속되면 [문의]")]
    els += [T(p, 110, 236, 560, 40, "× 상태만 던진 말", fs=25, color=RED, weight=800, lh=1.2, anim="fade"), T(p, 800, 236, 900, 40, "○ 다음 할 일이 있는 말", fs=25, color=GRN, weight=800, lh=1.2, step=1, anim="fade")]
    for k, (a, b) in enumerate(rows):
        y = 286 + k * 118; dl = round(k * 0.08, 2)
        els += [T(p, 110, y, 590, 102, a, fs=30, color=MUT, weight=700, valign="middle", fill=PALE, radius=12, pad=26, lh=1.2, anim="fade", delay=dl),
                L(p, 712, y + 51, 70, 0, stroke=ORG, sw=5, step=1, anim="wipe", dur=0.3, delay=dl),
                S(p, 800, y, 1010, 102, WHITE, radius=12, stroke=LINE, sw=2, step=1, anim="rise", dur=0.45, delay=dl), T(p, 826, y, 964, 102, b, fs=30, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=round(dl + 0.05, 2))]
    els += D.band(p, "다 쓴 뒤 읽어 봅니다 — 읽고 나서 무엇을 할지 모르면 다시 씁니다", 2)
    return D.slide("words", els, D.light_bg(n),
        "[말할 내용] 왼쪽 말은 틀린 말이 아니다. 읽고 나서 할 일이 없을 뿐이다.\n[클릭] 1 고친 말, 2 결론 띠.\n"
        "[사실 — Apple Writing 원문] ‘비밀번호가 너무 짧습니다’보다 ‘8자 이상으로 정하세요’가 도움이 된다. ‘우리’를 주어로 쓰지 말고 ‘내용을 불러올 수 없음’처럼 쓴다. ‘잘못된 이름’ 같은 기계적인 말을 피한다. 하지 말라는 말보다 하라는 말로.\n[사실 — KRDS 오류 원문] 정중한 문체로 안심시킨다.\n[사실 — Apple Progress 원문] ‘불러오는 중’처럼 뜻이 없는 설명은 피한다.\n"
        "[우리 판단] 다섯 쌍의 문구는 모두 새로 쓴 예시다(128명 · 11자리 · 10분은 예시 숫자). ‘10분 뒤’처럼 시간을 적으려면 실제로 지킬 수 있어야 한다.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "교안 목록은 가르기가 됐고, 기다림이 점검 거리입니다")]
    cols = [("TAESTEP 교안 목록", [("없음과 실패", "이미 따로 있음 — 실패는 [다시 시도], 검색은 [검색 지우기]"), ("비어 있는 까닭", "처음 · 검색 · 최근 · 게스트 등 경우마다 문구가 다름"), ("기다림", "1초를 넘을 때 무엇이 보이는지는 재 보지 않음 — 점검 거리")], ORG),
            ("새 화면을 만들 때", [("네 장을 함께 시킨다", "내용 있음 · 비었음 · 오는 중 · 실패"), ("시간을 잰다", "느린 인터넷에서 몇 초인지 보고 표시를 고른다"), ("입력 화면", "실패해도 쓴 내용이 남는지 꼭 눌러 본다")], NAVY),
            ("보고서 · 교안", [("빈 표", "‘해당 없음’과 ‘확인 필요’를 나눠 적는다"), ("못 구한 숫자", "0 이나 빈칸으로 두지 않고 까닭을 적는다"), ("발표 중 영상", "안 나올 때 대신 보일 그림 한 장을 준비한다")], NAVY)]
    for c, (head, items, col) in enumerate(cols):
        x = 110 + c * 573
        els += [D.card(p, x, 240, 553, 630, step=c + 1, anim="rise", dur=0.5), S(p, x, 240, 553, 76, col, radius=18, step=c + 1, anim="fade"), T(p, x + 24, 240, 505, 76, head, fs=30, color=WHITE, weight=900, valign="middle", lh=1.1, step=c + 1, anim="fade", delay=0.1)]
        for k, (t, d) in enumerate(items):
            y = 332 + k * 180
            els += [T(p, x + 24, y, 505, 46, t, fs=30, color=NAVY, weight=800, lh=1.2, step=c + 1, anim="fade", delay=round(0.15 + k * 0.08, 2)), T(p, x + 24, y + 50, 505, 122, d, fs=25, color=INK, weight=500, lh=1.4, step=c + 1, anim="fade", delay=round(0.2 + k * 0.08, 2))]
    els += D.band(p, "보고서의 빈칸도 같습니다 — ‘없음’인지 ‘모름’인지 읽는 사람은 모릅니다", 4)
    return D.slide("ours", els, D.light_bg(n),
        "[말할 내용] 화면만의 이야기가 아니다. 결재 문서의 빈칸도 ‘해당 없음’인지 ‘확인 못 함’인지 갈라 적어야 한다.\n[클릭] 1 TAESTEP, 2 새 화면, 3 보고서 · 교안, 4 결론 띠.\n"
        "[확인한 것 — 저장소 코드] taestep/ts/home.js 의 교안 목록 안내: 불러오지 못함(+ 다시 시도) / 찾는 교안 없음(+ 검색 지우기) / 저장 안 한 작업본 없음 / 연 교안 없음 / 게스트에게 공유된 교안 없음 / 게스트 폴더 비었음 / 교안 없음(+ 새 교안 만들기). 2026-12-25 읽음.\n"
        "[확인 필요] 다른 화면(드론 · 문서 · 센터 · 지도)의 같은 상태는 코드로 보지 않았다. 목록을 받는 동안의 화면과 걸리는 시간은 재지 않았다. 고치는 일은 「TAESTEP 화면 정기 개선」 몫이며 이 교안은 앱을 바꾸지 않는다.\n[우리 판단] 가운데 · 오른쪽 칸 전부.\n" + SCOPE)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "사람을 멈춰 세우는 여섯 가지는 넣지 않습니다")]
    xs = [("아무것도 없는 흰 화면", "고장인지 기다릴지 모른다", "상태를 한 문장으로"), ("실패를 ‘없음’으로", "있는 자료를 다시 만든다", "불러오지 못함 + 다시 시도"), ("끝나지 않는 스피너", "실패했는데 계속 기다린다", "안 되면 실패 화면으로"),
          ("꾸며 낸 진행률", "막판에 멈춰 믿음을 잃는다", "센 값으로만 채우기"), ("지워진 입력 내용", "처음부터 다시 써야 한다", "쓴 값은 그대로"), ("그림만 큰 빈 화면", "예쁘지만 할 일이 없다", "단추 하나를 먼저")]
    for k, (bad, why, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 445, 56, bad, fs=29, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1), T(p, x + 24, y + 100, 505, 84, why, fs=27, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15),
                T(p, x + 24, y + 212, 505, 60, "→ " + fix, fs=26, color=ORG, weight=800, valign="middle", lh=1.2, fill="#FFF3EA", radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl)]
    els += D.band(p, "여섯 가지 모두 ‘다음에 무엇을 할지’가 빠져 있습니다", 3)
    return D.slide("donts", els, D.light_bg(n),
        "[말할 내용] 앞 장들의 ‘피할 때’ 가운데 가장 흔한 여섯.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n[사실 — 원문] 다음 할 일을 알려 준다(Apple Writing) / 고른 빠르기의 정확한 진행(Apple Progress) / 입력값 유지(KRDS 오류).\n[우리 판단] 까닭 문장, ‘끝나지 않는 스피너는 실패 화면으로 바꾼다’(몇 초 뒤인지는 원문에 없어 적지 않음), 결론 띠.\n" + SRC)


@D.add
def says(n, N):
    p = "sy"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "화면 하나를 시킬 때 네 상태를 함께 시킵니다")]
    cs = [("새 화면", "이 화면을 네 상태로 만들어 줘: 내용 있음 · 비었음 · 불러오는 중 · 실패. 실패를 ‘없습니다’로 보여 주지 말고 [다시 시도]를 둬."),
          ("빈 화면", "처음 · 검색 결과 없음 · 다 끝냄 · 권한 없음을 따로. 무엇이 없는지 한 문장 + 까닭 한 줄 + 단추 하나(할 일이 없으면 단추 없이)."),
          ("기다림", "1초 안이면 표시 없음, 목록은 뼈대 화면, 단추는 단추 안 스피너 하나, 10초쯤 걸리면 센 값으로 채우는 막대 + 취소."),
          ("점검", "느린 인터넷과 끊긴 인터넷에서 이 화면을 열어 네 상태를 캡처해 보여 줘. 입력하던 내용이 남는지, 스피너가 멈추지 않는지도 봐 줘.")]
    for k, (t, c) in enumerate(cs):
        y = 244 + k * 162
        els += [D.tag(p, 110, y + 6, 200, t, fill=ORG if k == 3 else NAVY, step=k + 1, anim="fade"), D.code(p, 330, y, 1480, 146, c, fs=27, step=k + 1, anim="rise", dur=0.45, delay=0.05)]
    els += D.band(p, "말하지 않으면 ‘내용 있음’ 한 장만 옵니다 — 나머지 셋을 이름으로 부릅니다", 5)
    return D.slide("says", els, D.light_bg(n),
        "[말할 내용] 화면을 시키면 보통 자료가 꽉 찬 한 장만 나온다. 나머지 셋은 이름을 불러야 온다.\n[클릭] 1~4 지시문, 5 결론 띠.\n[우리 판단] 문장은 모두 새로 쓴 것이고 실제로 넣어 결과를 견줘 보지는 않았다. 숫자는 6장과 같다(1초 = KRDS 원문, 10초 = 검색 요약).\n[함께 볼 것] 024(잠깐 뜨는 알림) · 009(화면 상태 낱말) · 012(요청서).\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문을 읽은 것과 검색으로만 본 것을 나눕니다")]
    rows = [("원문 읽음", "KRDS 한국 디자인 시스템 — 스피너 · 오류 · 입력폼 · 긴급 공지 / Android 개발자 문서 「Progress indicators」<br>Apple Human Interface Guidelines 「Loading」 · 「Progress indicators」 · 「Writing」", NAVY),
            ("검색 요약", "닐슨 노먼 그룹 응답 시간(0.1 · 1 · 10초) · IBM Carbon 뼈대 화면 · 빈 화면 · GOV.UK 서비스 문제 쪽<br>누리집이 열리지 않아 원문을 읽지 못함 — ‘10초’는 이 요약에 기댄 숫자", "#7C8AA3"),
            ("원문에 없음", "스피너를 몇 초 뒤 실패로 바꿀지 · KRDS 의 빈 화면 · 뼈대 화면 기준<br>찾지 못해 화면에 숫자를 넣지 않음", "#7C8AA3"),
            ("우리 판단", "견본 그림 전부 · 예시 문구와 숫자 · 빈 까닭 네 갈래 · 실패 자리 네 크기 ·<br>13장 견주기 · 하지 말 것의 까닭 · 지시문", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158
        els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 190, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)),
                T(p, 350, y + 14, 1440, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 25. — 실제 휴대전화에서 본 것이 아닙니다. 쓰기 전에 기기에서 확인합니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소 — 원문] krds.go.kr/html/site/component/component_07_02(스피너) · component_04_02(긴급 공지) · global/global_07(오류) · global_08(입력폼) / developer.apple.com/design/human-interface-guidelines/loading · progress-indicators · writing / developer.android.com/develop/ui/compose/components/progress.\n"
        "[출처 주소 — 검색 요약] nngroup.com/articles/response-times-3-important-limits · carbondesignsystem.com/patterns/loading-pattern · /patterns/empty-states-pattern · design.gitlab.com/components/skeleton-loader · design-system.service.gov.uk/patterns/problem-with-the-service-pages.\n"
        "[다음에 볼 것] 단계 표시기(KRDS component_07_01 — U2 · U3), 첨부파일(KRDS global_09), 확인 창과 오류의 말(U8).\n" + SCOPE)


if __name__ == "__main__":
    D.save()
