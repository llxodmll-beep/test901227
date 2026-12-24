#!/usr/bin/env python3
# 레퍼런스 004 · 이어지는 메뉴 — 2026-12-25 (사용자 요청: 장을 넘겨도 한 장처럼 메뉴가 자연스럽게 넘어가는 레퍼런스)
# 갈래 B(슬라이드 모션 · 효과). 시연 장의 훈련 내용 · 숫자는 모두 시연용 예시다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("004", "레퍼런스 004 · 이어지는 메뉴 — 한 장처럼 넘어가는 장 넘김",
         "장이 바뀌어도 메뉴는 그 자리에 · 움직이는 것은 표시 하나 · 내용만 갈아 끼우기", "레퍼런스 004 · 이어지는 메뉴")
T, S, L = D.T, D.S, D.L
GRY2 = "#D5DCE8"; TINT = "#FDEBDD"
SRCNOTE = "[확인 범위] GitHub 저장소 원문(README · 소스)은 직접 읽음. 누리집 안내서 · 지원 문서는 검색 요약(원문 미열람). 시연 장의 훈련 내용은 예시."
MORPHNOTE = "[만드는 법] 앞 장을 복제(Ctrl+Shift+D) → 표시(밑줄 · 옅은 바탕)만 옮기고 내용 글을 바꿈 → 이 장의 장 넘김 = 모핑, 「장 넘김의 빠르기 변화」 = 천천히 출발 · 멈추기."


def E(id_, **kw):
    return dict(id=id_, **kw)


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 004 · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1700, 250, "장이 바뀌어도<br>메뉴는 그 자리에 있습니다", fs=96, color=WHITE, weight=900, lh=1.16, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 490, 1500, 100, "여러 장을 한 장처럼 — 같은 것은 같은 자리에 두고<br>‘지금 어디’ 표시 하나만 움직이기", fs=32, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    tabs = ["개요", "준비", "진행", "정리"]
    els.append(S(p, 110, 690, 1040, 96, "#12294C", radius=48, stroke="#2D4672", sw=2, anim="fade", delay=0.8))
    els.append(S(p, 642, 702, 248, 72, ORG, radius=36, anim="path", path="M 246 738 L 506 738 L 766 738", dur=3.2, delay=1.6, ease="inout"))
    for k, t in enumerate(tabs):
        els.append(T(p, 122 + k * 260, 702, 248, 72, t, fs=32, color=WHITE, weight=800, align="center", valign="middle", lh=1.0, anim="fade", delay=0.9 + k * 0.08))
    els.append(T(p, 110, 960, 1400, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(),
        "[표지] 메뉴 줄 위에서 주황 표시가 개요 → 준비 → 진행으로 미끄러진다(경로 효과 + 빠르기 변화 inout). 이 교안이 다루는 것 그대로.\n[이 교안] 갈래 B(슬라이드 모션 · 효과). 사용자 요청(2026-12-25): 장을 넘길 때 한 장에서 메뉴가 자연스럽게 넘어가는 느낌의 레퍼런스.\n" + SRCNOTE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "오늘 찾은 것 · 한 장 요약") + [D.H1(p, "같은 것은 그 자리에, 움직이는 것은 하나만")]
    items = [("1", "같은 것은 같은 자리", "메뉴 · 제목 줄 · 진행 표시는<br>장이 바뀌어도 <b>한 치도 움직이지<br>않는다.</b> 그래야 한 장처럼 보인다."),
             ("2", "표시 하나만 움직인다", "‘지금 어디’를 알리는 밑줄 · 바탕<br><b>하나만</b> 다음 칸으로 미끄러진다.<br>눈은 움직이는 것을 따라간다."),
             ("3", "내용만 갈아 끼운다", "새 내용은 표시가 움직이기 시작한<br>뒤 <b>조금 늦게</b> 조용히 나타난다.<br>날아오거나 돌지 않는다.")]
    for k, (no, t, d) in enumerate(items):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 600, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 290, 120, 130, no, fs=110, color=ORG if k == 1 else NAVY, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 450, 480, 60, t, fs=40, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 540, 480, 280, d, fs=30, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "장 넘김 효과를 고르는 일이 아니라, 무엇을 안 움직일지 정하는 일입니다", 4)
    return D.slide("summary", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 카드, 4 결론 띠.\n[출처] ① · ② reveal.js 의 Auto-Animate(이웃한 두 장에서 짝이 맞는 요소를 찾아 이어 움직임 — 소스 autoanimate.js 확인) · PowerPoint 「모핑」 · Keynote 「매직 무브」 계열의 같은 원리 ③ reveal.js 소스: 짝이 없는 새 요소는 전체 길이의 0.8배 동안, 0.2배 늦게 서서히 나타난다(기본값).\n"
        "[우리 판단] ‘표시 하나만 움직인다’는 원리에서 끌어낸 우리 기준.\n" + SRCNOTE)


@D.add
def principle(n, N):
    p = "pr"; els = D.chrome(n, N, "원리 — 프로그램은 어떻게 ‘같은 것’을 알아보나") + [D.H1(p, "두 장에서 짝이 맞는 것만 이어 움직이고, 나머지는 서서히 바뀝니다")]
    els.append(T(p, 110, 236, 1700, 44, "reveal.js 가 짝을 찾는 차례 (소스에서 확인)", fs=28, color=NAVY, weight=800, anim="fade"))
    order = [("1", "이름표", "data-id 가 같은 것", ORG), ("2", "글", "글 내용이 같은 제목 · 문단", NAVY), ("3", "그림 · 영상", "파일 주소가 같은 것", NAVY), ("4", "코드", "같은 코드 줄", NAVY)]
    for k, (no, t, d, c) in enumerate(order):
        x = 110 + k * 432
        els += [D.card(p, x, 292, 404, 170, step=1, anim="rise", dur=0.5, delay=k * 0.1, stroke=c if k == 0 else LINE, sw=3 if k == 0 else 2),
                T(p, x + 24, 312, 60, 60, no, fs=30, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=30, pad=0, lh=1.0, step=1, anim="fade", delay=0.1 + k * 0.1),
                T(p, x + 100, 314, 290, 56, t, fs=34, color=c if k == 0 else NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=0.15 + k * 0.1),
                T(p, x + 24, 392, 370, 50, d, fs=26, color=INK, weight=600, lh=1.3, step=1, anim="fade", delay=0.2 + k * 0.1)]
    els.append(T(p, 110, 494, 1700, 44, "움직이는 방법 — FLIP : 끝 모습을 먼저 놓고, 앞 장 자리에서 출발시킨다", fs=28, color=NAVY, weight=800, step=2, anim="fade"))
    flip = [("F", "First", "앞 장에서의 자리 · 크기를 잰다"), ("L", "Last", "이 장에서의 자리 · 크기를 잰다"), ("I", "Invert", "이 장의 요소를 앞 장 자리로 되돌려 놓는다"), ("P", "Play", "제자리로 돌아오게 풀어 준다")]
    for k, (a, en, d) in enumerate(flip):
        x = 110 + k * 432
        els += [S(p, x, 550, 404, 190, PALE, radius=16, step=2, anim="rise", dur=0.5, delay=k * 0.12),
                T(p, x + 24, 566, 80, 84, a, fs=64, color=ORG, weight=900, font="mono", lh=1.0, step=2, anim="fade", delay=0.1 + k * 0.12),
                T(p, x + 110, 578, 270, 56, en, fs=30, color=NAVY, weight=800, font="mono", valign="middle", lh=1.2, step=2, anim="fade", delay=0.1 + k * 0.12),
                T(p, x + 24, 656, 370, 76, d, fs=24, color=INK, weight=600, lh=1.35, step=2, anim="fade", delay=0.2 + k * 0.12)]
        if k < 3: els.append(T(p, x + 396, 610, 44, 60, "›", fs=44, color=MUT, weight=800, align="center", valign="middle", lh=1.0, step=2, anim="fade", delay=0.2 + k * 0.12))
    els.append(T(p, 110, 766, 1700, 100, "TAESTEP 의 「모핑」도 같은 방식이다 — 짝은 <b>요소의 id</b> 로 찾는다. 장을 복제하면 id 가 그대로라 저절로 짝이 된다.<br>이어 주는 것은 자리 · 크기 · 기울기 · 색 · 글자 크기. 글 내용만 넘기는 순간 새 장의 것으로 바뀐다.", fs=26, color=INK, weight=500, lh=1.5, step=3, anim="fade"))
    els += D.band(p, "그래서 ‘복제한 뒤 옮긴다’가 만드는 법의 전부입니다", 4, y=892)
    return D.slide("principle", els, D.light_bg(n),
        "[말할 내용] 프로그램이 마법을 부리는 것이 아니라, 앞 장과 이 장에서 ‘같은 것’을 짝지어 자리만 이어 준다.\n[클릭] 1 짝 찾는 차례, 2 FLIP, 3 TAESTEP 에서는, 4 결론 띠.\n"
        "[출처] ① hakimel/reveal.js 의 js/controllers/autoanimate.js 원문 확인(2026-12-25): getAutoAnimatableElements 가 [data-id] → 글 요소(같은 글) → 그림 · 영상(같은 src) → 코드 순서로 짝을 찾고, 주석에 ‘FLIP animation’ 이라고 적혀 있다. 짝이 없는 요소는 기본으로 서서히 나타난다(autoAnimateUnmatched). ② FLIP(First · Last · Invert · Play) 네 낱말 풀이는 널리 알려진 설명을 옮긴 것 — 이번에 원 글을 확인하지는 않았다. ③ daniel-style/magic-slide README 확인: ‘FLIP 방식 실행기로 이웃한 장의 같은 요소를 이어 움직인다’.\n"
        "[TAESTEP] engine.js 의 morph(a, b) — 같은 id 요소의 자리 · 크기 · 기울기를 이어 준다(색 · 글자 크기도 이어 준다(2026-12-25~). 글 내용은 이어 주지 않음).\n" + SRCNOTE)


TABS = ["개요", "준비", "진행", "정리"]
TAB_BODY = [("훈련은 90분, 세 구역으로 나눕니다", [("대상", "현장 지휘 과정 교육생 24명"), ("시간", "90분 — 준비 20 · 진행 55 · 정리 15"), ("장소", "가상 재난 훈련장")]),
            ("시작 전 20분, 세 가지를 맞춥니다", [("역할", "지휘 · 통신 · 안전 담당을 정한다"), ("장비", "무전기 · 상황판 · 기록지 확인"), ("상황", "첫 상황 카드를 미리 읽지 않는다")]),
            ("55분 동안 상황이 세 번 바뀝니다", [("1차", "도착 — 상황 판단과 첫 보고"), ("2차", "확대 — 추가 요청과 구역 나누기"), ("3차", "전환 — 지휘권 넘기기")]),
            ("마지막 15분은 말로 되짚습니다", [("잘된 것", "근거와 함께 한 가지씩"), ("바꿀 것", "다음에 다르게 할 한 가지"), ("기록", "기록지는 그 자리에서 걷는다")])]


def tab_slide(i):
    def fn(n, N):
        p = "ta%d" % i
        els = D.chrome(n, N, "시연 A — 위쪽 메뉴 줄 (%d / 4)" % (i + 1))
        els.append(E("na-h", type="text", x=110, y=116, w=1700, h=90, html="위쪽 메뉴 줄 — 밑줄 하나가 옆 칸으로 미끄러집니다", fs=54, color=NAVY, weight=800, lh=1.2))
        els.append(E("na-bar", type="shape", x=110, y=240, w=1700, h=92, shape="round", fill=WHITE, radius=18, stroke=LINE, sw=2, html=""))
        els.append(E("na-pill", type="shape", x=122 + i * 420, y=250, w=400, h=72, shape="round", fill=TINT, radius=14, html=""))
        els.append(E("na-line", type="shape", x=162 + i * 420, y=318, w=320, h=8, shape="rect", fill=ORG, radius=4, html=""))
        for k, t in enumerate(TABS):
            on = k == i
            els.append(E("na-t%d" % k, type="text", x=122 + k * 420, y=250, w=400, h=72, html=("%d · " % (k + 1)) + t, fs=32, color=NAVY if on else MUT, weight=800 if on else 600, align="center", valign="middle", lh=1.0))
        els.append(E("na-card", type="shape", x=110, y=364, w=1700, h=500, shape="round", fill=WHITE, radius=18, stroke=LINE, sw=2, html=""))
        els.append(E("na-prog0", type="shape", x=150, y=830, w=1620, h=8, shape="rect", fill=GRY2, radius=4, html=""))
        els.append(E("na-prog", type="shape", x=150, y=830, w=round(1620 * (i + 1) / 4), h=8, shape="rect", fill=NAVY, radius=4, html=""))
        head, rows = TAB_BODY[i]
        els.append(T(p, 150, 392, 300, 150, "%02d" % (i + 1), fs=130, color=ORG, weight=900, lh=1.0, anim="fade", dur=0.5, delay=0.2))
        els.append(T(p, 400, 404, 1370, 120, head, fs=46, color=NAVY, weight=800, valign="middle", lh=1.25, anim="rise", dur=0.5, delay=0.25))
        for k, (a, b) in enumerate(rows):
            y = 556 + k * 86
            els += [T(p, 400, y, 220, 66, a, fs=28, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=12, pad=0, lh=1.0, anim="rise", dur=0.45, delay=0.35 + k * 0.1),
                    T(p, 650, y, 1120, 66, b, fs=32, color=INK, weight=600, valign="middle", lh=1.25, anim="rise", dur=0.45, delay=0.4 + k * 0.1)]
        tips = ["움직인 것: 밑줄 · 옅은 바탕 · 아래 진행 막대. 메뉴 글과 흰 칸은 그대로.",
                "새 내용은 밑줄이 출발한 뒤 0.2~0.4초 늦게 나타납니다.",
                "메뉴 글은 색 · 굵기만 바뀝니다. 자리는 같습니다.",
                "마지막 칸 — 진행 막대가 끝까지 찼습니다."]
        els += D.band(p, tips[i], 1, y=896)
        notes = ("[시연 A · %d/4] 이 장부터 4장이 한 묶음이다. 메뉴 줄(흰 띠) · 메뉴 글 4개 · 흰 내용 칸은 네 장 모두 같은 id · 같은 자리. 옅은 주황 바탕(na-pill) · 주황 밑줄(na-line) · 남색 진행 막대(na-prog)만 자리 · 길이가 다르다.\n" % (i + 1)
                 + "[클릭] 1 아래 설명 띠 → 다음 장.\n" + MORPHNOTE + "\n[내용] 훈련 시간 · 인원은 시연용 예시(실제 과정 아님).\n" + SRCNOTE)
        return D.slide("tab%d" % i, els, D.light_bg(3), notes, trEase="inout", trLate=True)
    return fn

for _i in range(4): D.add(tab_slide(_i))


SECS = [("01", "상황 판단", "도착 후 첫 3분에 볼 것", ["불 · 연기의 위치와 번지는 방향", "사람이 남아 있는지", "들어갈 길과 물을 댈 곳"]),
        ("02", "첫 보고", "무전 한 번에 담을 것", ["어디에 · 무엇이 · 얼마나", "지금 하고 있는 일", "더 필요한 것"]),
        ("03", "구역 나누기", "현장을 나눠 맡기는 법", ["앞 · 뒤 · 옥상 · 내부로 나눈다", "구역마다 책임자 한 명", "구역끼리의 통신 약속"]),
        ("04", "지휘권 넘기기", "넘길 때 말할 다섯 가지", ["지금 상황 · 배치 · 한 일", "남은 위험", "넘긴 시각을 기록한다"])]


def agenda_slide(sid, sel, done, kicker, band, notes):
    def fn(n, N):
        p = sid; els = D.chrome(n, N, kicker)
        els.append(E("nb-h", type="text", x=110, y=116, w=1700, h=90, html="목차 카드가 그대로 커져서 구역 표지가 됩니다", fs=54, color=NAVY, weight=800, lh=1.2))
        small = 0
        for k, (no, t, sub, pts) in enumerate(SECS):
            if sel is None:
                x, y, w, h = 110 + k * 432, 330, 404, 400
                nx, ny, tx, ty = x + 36, y + 36, x + 36, y + 150
            elif k == sel:
                x, y, w, h = 110, 250, 1190, 610
                nx, ny, tx, ty = x + 50, y + 44, x + 50, y + 158
            else:
                x, y, w, h = 1340, 250 + small * 208, 470, 194; small += 1
                nx, ny, tx, ty = x + 28, y + 24, x + 28, y + 110
            hot = k == sel
            els.append(E("nb-c%d" % k, type="shape", x=x, y=y, w=w, h=h, shape="round", fill=WHITE, radius=18, stroke=ORG if hot else LINE, sw=4 if hot else 2, html=""))
            els.append(E("nb-n%d" % k, type="text", x=nx, y=ny, w=160, h=90, html=no, fs=76, color=ORG if hot or (sel is None and k not in done) else GRY2 if k in done else NAVY, weight=900, lh=1.0))
            els.append(E("nb-t%d" % k, type="text", x=tx, y=ty, w=380, h=60, html=t, fs=40, color=NAVY if k not in done or hot else MUT, weight=800, lh=1.2))
            if k in done and not hot:
                els.append(D.tag(p, x + w - 150, y + 28, 122, "마침", fill=MUT, anim="fade", delay=0.5))
            if sel is None:
                els.append(T(p, x + 36, y + 226, 340, 90, sub, fs=28, color=INK if k not in done else MUT, weight=500, lh=1.4, anim="fade", delay=0.3 + k * 0.06))
            elif hot:
                els.append(T(p, x + 50, y + 232, 1000, 50, sub, fs=32, color=MUT, weight=600, lh=1.3, anim="fade", delay=0.45))
                for j, pt in enumerate(pts):
                    yy = y + 310 + j * 92
                    els += [S(p, x + 50, yy, 1090, 76, PALE, radius=12, anim="rise", dur=0.45, delay=0.55 + j * 0.1),
                            T(p, x + 78, yy, 1040, 76, pt, fs=32, color=INK, weight=600, valign="middle", lh=1.25, anim="fade", delay=0.6 + j * 0.1)]
        els += D.band(p, band, 1, y=896)
        return D.slide(sid, els, D.light_bg(1), notes + "\n" + SRCNOTE, trEase="inout", trLate=True)
    return fn

D.add(agenda_slide("ag0", None, [], "시연 B — 목차 → 구역 표지 (1 / 4)", "네 칸짜리 목차입니다. 다음 장에서 01 칸이 커집니다",
    "[시연 B · 1/4] 목차 장. 카드 네 장(nb-c0~3) · 번호(nb-n0~3) · 제목(nb-t0~3)의 id 를 다음 장들과 똑같이 둔다.\n[클릭] 1 설명 띠 → 다음 장.\n[내용] 구역 이름과 항목은 시연용 예시(교안 내용이 아님)."))
D.add(agenda_slide("ag1", 0, [], "시연 B — 목차 → 구역 표지 (2 / 4)", "01 칸이 커져 구역 표지가 됐고, 나머지 세 칸은 옆으로 물러났습니다",
    "[시연 B · 2/4] 01 카드가 큰 칸으로 커지고 나머지는 오른쪽 작은 칸으로 줄었다. 번호 · 제목 글은 크기를 그대로 두고 자리만 옮겼다(글자 크기가 다르면 넘어가는 동안 글이 일그러진다).\n" + MORPHNOTE + "\n[출처] daniel-style/magic-slide README 확인: 좋은 쓰임으로 ‘목차 항목이 구역 머리로 커지기 · 카드가 격자에서 상세 장으로 옮겨 가기 · 전체 → 세부’를 든다."))
D.add(agenda_slide("ag2", 1, [0], "시연 B — 목차 → 구역 표지 (3 / 4)", "01 은 ‘마침’ 꼬리표를 달고 내려가고, 02 가 올라와 커집니다",
    "[시연 B · 3/4] 구역이 바뀔 때마다 같은 틀을 쓴다. 끝난 구역은 번호를 회색으로, ‘마침’ 꼬리표를 붙인다 — 청중이 전체 가운데 어디인지 계속 안다.\n" + MORPHNOTE))
D.add(agenda_slide("ag3", None, [0, 1], "시연 B — 목차 → 구역 표지 (4 / 4)", "다시 목차로 — 끝난 두 칸은 흐려지고 남은 두 칸이 보입니다",
    "[시연 B · 4/4] 구역을 마칠 때 목차로 돌아오면 ‘얼마나 왔나’가 한눈에 보인다. 카드가 제자리로 돌아가는 움직임이 ‘되돌아왔다’는 뜻을 대신 말해 준다.\n" + MORPHNOTE))


SIDE = ["접수", "출동", "현장 도착", "활동", "복귀"]
SIDE_BODY = [("출동", "지령을 받고 차고를 나서기까지", ["주소 · 재난 종류를 다시 읽어 확인", "가는 길과 물 댈 곳을 정한다", "무전으로 출동을 알린다"]),
             ("현장 도착", "차에서 내리기 전에 볼 것", ["차를 세울 자리 — 뒤 차가 들어올 길", "눈에 보이는 상황을 한 문장으로", "첫 보고를 한다"])]


def side_slide(i):
    cur = i + 1
    def fn(n, N):
        p = "sd%d" % i; els = D.chrome(n, N, "시연 C — 왼쪽 세로 메뉴 (%d / 2)" % (i + 1))
        els.append(E("nc-h", type="text", x=110, y=116, w=1700, h=90, html="왼쪽 세로 메뉴 — 표시가 한 칸 내려가고 오른쪽만 바뀝니다", fs=54, color=NAVY, weight=800, lh=1.2))
        els.append(E("nc-side", type="shape", x=110, y=240, w=400, h=620, shape="round", fill=NAVY, radius=18, html=""))
        els.append(E("nc-mark", type="shape", x=126, y=268 + cur * 112, w=368, h=88, shape="round", fill="#1D3B6B", radius=14, html=""))
        els.append(E("nc-tick", type="shape", x=126, y=280 + cur * 112, w=8, h=64, shape="rect", fill=ORG, radius=4, html=""))
        for k, t in enumerate(SIDE):
            els.append(E("nc-t%d" % k, type="text", x=160, y=268 + k * 112, w=320, h=88, html=("✓ " if k < cur else "") + t, fs=32, color=WHITE if k == cur else "#8FA0BC", weight=800 if k == cur else 600, valign="middle", lh=1.0))
        els.append(E("nc-card", type="shape", x=550, y=240, w=1260, h=620, shape="round", fill=WHITE, radius=18, stroke=LINE, sw=2, html=""))
        head, sub, pts = SIDE_BODY[i]
        els += [T(p, 600, 276, 400, 44, "%d / 5 단계" % (cur + 1), fs=26, color=ORG, weight=800, anim="fade", delay=0.25),
                T(p, 600, 326, 1160, 80, head, fs=60, color=NAVY, weight=900, lh=1.15, anim="rise", dur=0.5, delay=0.3),
                T(p, 600, 416, 1160, 50, sub, fs=30, color=MUT, weight=600, lh=1.3, anim="fade", delay=0.4)]
        for j, pt in enumerate(pts):
            yy = 500 + j * 108
            els += [S(p, 600, yy, 1160, 88, PALE, radius=12, anim="rise", dur=0.45, delay=0.5 + j * 0.1),
                    T(p, 624, yy + 14, 60, 60, str(j + 1), fs=28, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=30, pad=0, lh=1.0, anim="fade", delay=0.55 + j * 0.1),
                    T(p, 708, yy, 1030, 88, pt, fs=32, color=INK, weight=600, valign="middle", lh=1.25, anim="fade", delay=0.6 + j * 0.1)]
        els += D.band(p, ["단계가 다섯 개쯤이면 세로 메뉴가 낫습니다 — 다음 장에서 표시가 한 칸 내려갑니다", "지나온 단계에는 ✓ — 표시(밝은 칸 · 주황 선)만 내려왔습니다"][i], 1, y=896)
        return D.slide("side%d" % i, els, D.light_bg(2),
            "[시연 C · %d/2] 남색 세로 메뉴(nc-side) · 메뉴 글 5개 · 흰 내용 칸(nc-card)은 그대로, 밝은 칸(nc-mark)과 주황 선(nc-tick)만 한 칸(112) 내려간다.\n" % (i + 1) + MORPHNOTE
            + "\n[언제] 단계가 5개 안팎이거나 이름이 길면 위쪽 줄보다 세로 메뉴가 읽기 쉽다(우리 판단). 내용 칸이 좁아지므로 글은 줄인다.\n[내용] 단계와 항목은 시연용 예시.\n" + SRCNOTE, trEase="inout", trLate=True)
    return fn

for _i in range(2): D.add(side_slide(_i))


@D.add
def rules(n, N):
    p = "rl"; els = D.chrome(n, N, "지킬 것 · 하지 말 것", dark=True) + [D.H1(p, "한 장처럼 보이게 하는 네 가지, 깨뜨리는 네 가지", color=WHITE)]
    good = ["메뉴 · 제목 줄의 자리 · 크기를 모든 장에서 똑같이", "움직이는 것은 ‘지금 어디’ 표시 하나", "0.6~0.9초, 천천히 출발해 천천히 멈추게", "새 내용은 조금 늦게, 서서히 또는 살짝 떠오르게"]
    bad = ["장마다 메뉴가 몇 칸씩 어긋난다", "메뉴 · 제목 · 내용이 한꺼번에 날아다닌다", "메뉴가 본문보다 크고 진하다", "메뉴 칸이 여섯 개를 넘는다"]
    els += [T(p, 110, 240, 820, 50, "지킬 것", fs=32, color="#FFB37A", weight=800, anim="fade"),
            T(p, 990, 240, 820, 50, "하지 말 것", fs=32, color="#F0A3A3", weight=800, anim="fade")]
    for k in range(4):
        y = 306 + k * 138
        els += [S(p, 110, y, 820, 118, "#12294C", radius=16, stroke="#2D4672", sw=2, step=k + 1, anim="rise", dur=0.5),
                T(p, 134, y + 29, 60, 60, "○", fs=34, color="#FFB37A", weight=900, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.1),
                T(p, 206, y, 700, 118, good[k], fs=30, color=WHITE, weight=600, valign="middle", lh=1.35, step=k + 1, anim="fade", delay=0.15),
                S(p, 990, y, 820, 118, "#2A1620", radius=16, stroke="#5A2B36", sw=2, step=k + 1, anim="rise", dur=0.5, delay=0.15),
                T(p, 1014, y + 29, 60, 60, "×", fs=38, color="#F0A3A3", weight=900, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.25),
                T(p, 1086, y, 700, 118, bad[k], fs=30, color="#E8D5D8", weight=600, valign="middle", lh=1.35, step=k + 1, anim="fade", delay=0.3)]
    els += D.band(p, "잘 만든 이어 넘김은 ‘넘겼다’는 느낌이 들지 않습니다", 5, y=880)
    return D.slide("rules", els, D.dark_bg(),
        "[클릭] 1~4 줄(왼쪽 지킬 것 · 오른쪽 하지 말 것), 5 결론 띠.\n[근거] 원리는 reveal.js Auto-Animate · PowerPoint 모핑(마이크로소프트 지원 문서 — 검색 요약: 두 장에 같은 물체가 있어야 이어 움직인다). 길이 0.6~0.9초 · 가속은 002 회차 기준. ‘표시 하나’ · ‘메뉴 여섯 칸 이하’ · ‘메뉴가 본문보다 눈에 띄지 않게’는 우리 기준(출처 없음).\n"
        "[주의] 동작 줄이기(motion=0)로 발표하면 이어 움직임 없이 바로 바뀐다 — 그래도 메뉴가 같은 자리라 한 장처럼 읽힌다.\n" + SRCNOTE)


@D.add
def howto(n, N):
    p = "ht"; els = D.chrome(n, N, "TAESTEP 에서 — 만드는 법") + [D.H1(p, "다섯 단계로 만듭니다 — 복제하고, 표시만 옮깁니다")]
    steps = [("1", "틀 장 만들기", "메뉴 줄 · 표시 · 내용 칸을 놓는다"),
             ("2", "장 복제", "장을 고르고 Ctrl+Shift+D"),
             ("3", "표시만 옮기기", "밑줄 · 옅은 바탕을 다음 칸으로"),
             ("4", "내용 바꾸기", "내용 글은 새로 넣는다(조금 늦게)"),
             ("5", "장 넘김 = 모핑", "[모션] 탭 맨 위에서 고른다")]
    for k, (no, t, d) in enumerate(steps):
        x = 110 + k * 344
        els += [D.card(p, x, 240, 320, 250, step=1, anim="rise", dur=0.5, delay=k * 0.1),
                T(p, x + 24, 262, 64, 64, no, fs=30, color=WHITE, weight=900, align="center", valign="middle", fill=ORG if k in (2, 4) else NAVY, radius=32, pad=0, lh=1.0, step=1, anim="fade", delay=0.1 + k * 0.1),
                T(p, x + 24, 344, 280, 46, t, fs=30, color=NAVY, weight=800, lh=1.2, step=1, anim="fade", delay=0.15 + k * 0.1),
                T(p, x + 24, 400, 280, 80, d, fs=24, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=0.2 + k * 0.1)]
    els.append(T(p, 110, 520, 1700, 44, "Claude 에게 시킬 때", fs=28, color=NAVY, weight=800, step=2, anim="fade"))
    cmds = ["5~8장을 위쪽 메뉴 줄로 묶고, 밑줄만 옮겨 가게(모핑)",
            "목차 카드가 커져서 구역 표지가 되게, 끝난 칸은 ‘마침’",
            "왼쪽 세로 메뉴로 다섯 단계, 지나온 단계에 ✓",
            "장 넘김의 빠르기 변화는 천천히 출발 · 멈추기로"]
    for k, c in enumerate(cmds):
        r, col = divmod(k, 2)
        els.append(D.code(p, 110 + col * 870, 576 + r * 126, 830, 106, "“" + c + "”", fs=26, valign="middle", step=2, anim="rise", dur=0.5, delay=0.1 + k * 0.08))
    els.append(T(p, 110, 836, 1700, 40, "모핑은 자리 · 크기 · 색 · 글자 크기를 이어 준다. [모션] 탭 「새로 나오는 것은 조금 늦게」를 켜면 새 내용이 저절로 늦게 나온다.", fs=24, color=MUT, weight=600, step=3, anim="fade"))
    els += D.band(p, "기존 교안에 넣을 때는 구역 하나(3~5장)부터 — 교안 전체를 한 번에 바꾸지 않습니다", 4, y=892)
    return D.slide("howto", els, D.light_bg(n),
        "[클릭] 1 다섯 단계, 2 지시어 네 개, 3 주의, 4 결론 띠.\n[TAESTEP] 장의 tr: \"morph\" · trEase: \"inout\"(2026-12-25 넣은 「장 넘김의 빠르기 변화」). 편집 화면 [모션] 탭 → 「이 장으로 넘어올 때」 = 모핑, 그 아래 「장 넘김의 빠르기 변화」. [장 넘김 보기] 단추로 그 자리에서 확인.\n"
        "[효과 코드] T8 모핑 · T11 모핑 재배치 · A15 경로(표지의 미끄러지는 표시).\n" + SRCNOTE)


@D.add
def repos(n, N):
    p = "rp"; els = D.chrome(n, N, "찾아본 저장소 · 도구") + [D.H1(p, "같은 원리를 쓰는 곳 다섯 — 이름만 다릅니다")]
    items = [("hakimel / reveal.js", "Auto-Animate", "이웃한 두 장에서 짝을 찾아 이어 움직임. 짝 없는 것은 조금 늦게 서서히", "원문 확인"),
             ("daniel-style / magic-slide", "Magic Move 실행기", "목차 → 구역 머리, 격자 카드 → 상세 장, 전체 → 세부를 쓰임새로 듦", "원문 확인"),
             ("shikijs / magic-move", "코드 글자 이어 움직이기", "바뀐 글자만 움직이고 같은 글자는 제자리 — 같은 원리를 글자 단위로", "원문 확인"),
             ("PowerPoint", "모핑(Morph)", "두 장에 같은 물체가 있으면 자리 · 크기를 이어 줌", "검색 요약"),
             ("Slidev", "장 넘김 · 클릭 모션", "장 넘김은 설정 한 줄, 코드에는 매직 무브를 클릭에 묶어 씀", "검색 요약")]
    for k, (name, feat, learn, kind) in enumerate(items):
        y = 236 + k * 128
        els += [D.card(p, 110, y, 1700, 112, step=k + 1, anim="rise", dur=0.5),
                T(p, 140, y + 10, 560, 46, name, fs=28, color=NAVY, weight=800, font="mono", lh=1.2, step=k + 1, anim="fade", delay=0.1),
                T(p, 140, y + 58, 560, 44, feat, fs=24, color=ORG, weight=700, lh=1.3, step=k + 1, anim="fade", delay=0.15),
                T(p, 720, y, 860, 112, learn, fs=26, color=INK, weight=600, valign="middle", lh=1.35, step=k + 1, anim="fade", delay=0.2),
                D.tag(p, 1610, y + 36, 170, kind, fill=ORG if kind == "원문 확인" else NAVY, step=k + 1, anim="pop", dur=0.4, delay=0.3)]
    els += D.band(p, "도구를 바꾸지 않아도 됩니다 — TAESTEP 의 모핑이 같은 일을 합니다", 6, y=892)
    return D.slide("repos", els, D.light_bg(n),
        "[클릭] 1~5 줄, 6 결론 띠.\n[원문 확인(2026-12-25 · GitHub)] hakimel/reveal.js(별 약 72,818 — js/controllers/autoanimate.js: 짝 없는 요소는 전체 길이의 0.8배 동안 · 0.2배 늦게 서서히 나타나는 것이 기본) · daniel-style/magic-slide(별 약 170 — README) · shikijs/shiki-magic-move(README: 코드 블록을 이어 움직이는 낮은 수준 라이브러리, 보통 Slidev 같은 도구와 함께 씀. 지금은 @shikijs/magic-move 로 이름이 바뀜).\n"
        "[검색 요약] PowerPoint 모핑(마이크로소프트 지원 문서: 웹용 · 2019 · Microsoft 365 에서 만들 수 있다) · Slidev(장 넘김은 transition 설정, 매직 무브는 클릭에 묶임).\n"
        "[찾지 못한 것] ‘목차 메뉴를 모핑으로 강조하는 법’을 처음부터 끝까지 다룬 공식 문서는 찾지 못했다 — 이 교안의 시연 A · B · C 는 원리를 바탕으로 우리가 만든 본보기다.\n"
        "[엔진에 넣음 · 2026-12-25] 색 · 글자 크기까지 이어 변하는 모핑, 짝 없는 새 요소를 저절로 늦게 나타내기(장의 trLate — [모션] 탭 「새로 나오는 것은 조금 늦게」). 이 교안의 시연 장에 켜 두었다.\n" + SRCNOTE)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "읽은 것과 읽지 못한 것")]
    rows = [("원문 확인", "hakimel/reveal.js · js/controllers/autoanimate.js (GitHub)", ORG),
            ("원문 확인", "daniel-style/magic-slide · shikijs/shiki-magic-move README (GitHub)", ORG),
            ("검색 요약", "reveal.js Auto-Animate 안내서 · Slidev 안내서 (누리집은 이 환경에서 열리지 않음)", NAVY),
            ("검색 요약", "Microsoft 지원 문서 — Morph transition: Tips and tricks", NAVY),
            ("우리 기준", "표시 하나만 움직이기 · 메뉴 여섯 칸 이하 · 시연 A · B · C 의 구성", MUT),
            ("확인 못 함", "Keynote 매직 무브 공식 문서 · 실제 PowerPoint 에서의 동작", MUT)]
    for k, (kind, t, c) in enumerate(rows):
        y = 240 + k * 100
        els += [D.tag(p, 110, y + 18, 190, kind, fill=c, step=1, anim="fade", delay=k * 0.06),
                T(p, 330, y, 1480, 76, t, fs=27, color=INK, weight=600, valign="middle", lh=1.35, step=1, anim="fade", delay=0.05 + k * 0.06),
                S(p, 110, y + 86, 1700, 2, GRY2, shape="rect", radius=0, step=1, anim="fade", delay=k * 0.06)]
    els.append(T(p, 110, 846, 1700, 40, "시연 장의 훈련 시간 · 인원 · 단계 · 항목은 모두 본보기로 지어낸 것입니다. 실제 과정 · 지침이 아닙니다.", fs=24, color=ORG, weight=700, step=1, anim="fade", delay=0.5))
    els += D.band(p, "003(그래프와 도표)과 짝입니다 — 그래프의 ‘이어 움직이기’도 같은 원리입니다", 2, y=900)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소]\n- https://github.com/hakimel/reveal.js/blob/master/js/controllers/autoanimate.js\n- https://github.com/daniel-style/magic-slide\n- https://github.com/shikijs/shiki-magic-move\n- https://revealjs.com/auto-animate (검색 요약)\n- https://sli.dev/features/shiki-magic-move (검색 요약)\n- https://support.microsoft.com/en-us/office/bc7f48ff-f152-4ee8-9081-d3121788024f (검색 요약)\n" + SRCNOTE)


if __name__ == "__main__":
    D.save()
