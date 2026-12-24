#!/usr/bin/env python3
# 레퍼런스 005 · 디자인 스타일 사전 — 2026-12-25 (사용자 요청: design.duonhub.kr 의 레퍼런스를 내 것으로)
# 갈래 C(화면 디자인). 스타일 84종의 번호 · 이름 · 갈래는 원자료 그대로, 풀이 · 견본 그림 · 판정은 새로 만든 것(r005_data.py).
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from dlib import *
from r005_data import *

D = Deck("005", "레퍼런스 005 · 디자인 스타일 사전 — 84가지 가운데 쓸 것과 피할 것",
         "스타일 84종을 견본으로 보고 · 어울리는 곳과 피할 곳 · 우리 자료에서의 판정", "레퍼런스 005 · 디자인 스타일 사전")
T, S, L, I = D.T, D.S, D.L, D.I
IMG = lambda n: "%s/st-%02d.jpg" % (MEDIA, n)
BY = {r[0]: r for r in LIST}
VTXT = {"A": "기본", "B": "골라서", "C": "안 씀"}
VFILL = {"A": NAVY, "B": SKY, "C": "#E3E7EE"}
VINK = {"A": WHITE, "B": WHITE, "C": MUT}
CNT = {k: sum(1 for r in LIST if r[5] == k) for k in "ABC"}
KCNT = {k: sum(1 for r in LIST if KIND(r[0]) == k) for k in ("일반", "랜딩", "대시보드", "모바일")}
SHORT = {3: "글래스모피즘", 46: "디멘셔널 레이어링", 20: "히어로 중심", 28: "데이터 밀집 대시보드"}
NOTE = ("[확인 범위] 스타일 84종의 번호 · 영어 이름 · 갈래 · 어울리는 곳/피할 곳의 뜻은 원자료에서 확인. 우리말 풀이와 견본 그림은 새로 만든 것이고, "
        "「기본 · 골라서 · 안 씀」 판정은 우리 판단(이 저장소 CLAUDE.md 의 사용자 결정 — 강조색 하나 · 그림자는 떠 있는 것만 · 유리/빛 번짐/그라데이션 금지 — 에 맞춤).\n" + ORIGIN)

def vtag(p, x, y, v, w=120, **kw):
    return T(p, x, y, w, 40, VTXT[v], fs=24, color=VINK[v], weight=800, align="center", valign="middle", fill=VFILL[v], radius=20, pad=0, lh=1.0, **kw)

def scard(p, n, x, y, step, delay=0.0):
    """견본 카드 540×312 — 그림 + 번호 · 이름 + 판정 + 한 줄 풀이"""
    r = BY[n]; nm = SHORT.get(n, r[2]); kw = dict(step=step) if step else {}
    return [D.card(p, x, y, 540, 312, anim="rise", dur=0.55, delay=delay, **kw),
            I(p, x + 20, y + 20, 500, 170, IMG(n), radius=10, stroke="#C5CDDA", sw=1, anim="fade", dur=0.5, delay=delay + 0.1, **kw),
            T(p, x + 20, y + 200, 390, 42, "<span style='color:#7A8699'>%d</span>&nbsp; %s" % (n, nm), fs=28, color=NAVY, weight=800, lh=1.3, anim="fade", delay=delay + 0.15, **kw),
            vtag(p, x + 400, y + 201, r[5], anim="fade", delay=delay + 0.2, **kw),
            T(p, x + 20, y + 246, 500, 60, ONE[n], fs=24, color=INK, weight=500, lh=1.25, anim="fade", delay=delay + 0.2, **kw)]


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 005 · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1700, 250, "스타일은 84가지,<br>우리가 쓰는 것은 한 줌입니다", fs=96, color=WHITE, weight=900, lh=1.16, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 490, 1500, 100, "견본으로 보는 디자인 스타일 사전 —<br>어울리는 곳 · 피할 곳 · 우리 자료에서의 판정", fs=32, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    for k, m in enumerate((50, 12, 77, 30, 53, 70)):
        els.append(I(p, 110 + k * 286, 670, 270, 92, IMG(m), radius=10, anim="rise", dur=0.6, delay=0.8 + k * 0.08))
    for k, m in enumerate((10, 3, 41, 64, 45, 66)):
        els.append(I(p, 110 + k * 286, 778, 270, 92, IMG(m), radius=10, alpha=0.38, gray=1, anim="fade", dur=0.6, delay=1.3 + k * 0.06))
    els += [T(p, 110, 884, 1700, 40, "윗줄 = 우리가 쓰는 스타일 · 아랫줄(흐리게) = 쓰지 않는 스타일", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=1.6),
            T(p, 110, 960, 1500, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9)]
    return D.slide("cover", els, D.dark_bg(), "[표지] 윗줄 여섯 장 = 판정 「기본」 스타일, 아랫줄(회색 · 흐리게) = 「안 씀」 스타일. 이 교안의 결론을 표지가 먼저 보여 준다.\n" + NOTE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약") + [D.H1(p, "84가지를 다 알 필요는 없고, 고르는 기준만 있으면 됩니다")]
    cards = [("84", "가지 스타일", "일반 %d · 랜딩 %d<br>대시보드 %d · 모바일 %d<br>— 이 교안은 견본 42장과<br>전체 일람으로 봅니다" % (KCNT["일반"], KCNT["랜딩"], KCNT["대시보드"], KCNT["모바일"]), NAVY),
             (str(CNT["A"]), "가지가 우리 기본", "기본 %d · 골라서 %d · 안 씀 %d<br>— 교안 · 보고 · 앱 화면에<br>바로 쓰는 것은 다섯에 하나<br>꼴입니다(우리 판단)" % (CNT["A"], CNT["B"], CNT["C"]), ORG),
             ("3", "가지 질문으로 고른다", "<b>누가</b> 보나(결재권자 · 교육생)<br><b>어디서</b> 보나(강의실 · 휴대폰 · 인쇄)<br><b>믿음</b>이 걸렸나(보고 · 안전)", NAVY)]
    for k, (big, t, d, c) in enumerate(cards):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 600, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 284, 460, 150, "<span data-count='%s'>%s</span>" % (big, big), fs=130, color=c, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 450, 460, 56, t, fs=38, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 530, 470, 290, d, fs=30, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "스타일 이름은 Claude 에게 시킬 때 쓰는 ‘낱말’입니다 — 이름을 알면 결과가 달라집니다", 4)
    return D.slide("summary", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 카드, 4 결론 띠.\n[사실] 84종 = 일반 %d + 랜딩 %d + 대시보드 %d + 모바일 %d (원자료의 갈래 표시를 세어 확인).\n[우리 판단] 기본 %d · 골라서 %d · 안 씀 %d 는 이 교안이 매긴 판정을 센 것.\n" % (KCNT["일반"], KCNT["랜딩"], KCNT["대시보드"], KCNT["모바일"], CNT["A"], CNT["B"], CNT["C"]) + NOTE)


@D.add
def howto(n, N):
    p = "hw"; els = D.chrome(n, N, "읽는 법") + [D.H1(p, "카드 한 장에 견본 · 이름 · 풀이 · 판정이 들어 있습니다")]
    els += scard(p, 50, 110, 290, 0)
    marks = [("① 견본 그림", "그 스타일로 그린 작은 화면. 분위기를 눈으로 익히는 용도", 375),
             ("② 번호 · 이름", "번호는 원자료의 차례(1~84). 뒤쪽 일람표에서 같은 번호로 찾는다", 490),
             ("③ 한 줄 풀이", "무엇이 그 스타일을 만드는지 — 시킬 때 이 낱말을 쓴다", 555)]
    for k, (t, d, y) in enumerate(marks):
        els += [L(p, 670, y + 30, 90, 0, stroke=ORG, sw=4, arrow="none", step=k + 1, anim="wipe", dur=0.4),
                T(p, 780, y, 340, 60, t, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=k + 1, anim="fade", delay=0.1),
                T(p, 1130, y, 680, 60, d, fs=24, color=INK, weight=500, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=0.15)]
    els.append(T(p, 110, 652, 900, 44, "④ 판정 — 우리 자료(교안 · 보고 · 앱 화면) 기준", fs=28, color=NAVY, weight=800, step=4, anim="fade"))
    vs = [("A", "기본으로 쓴다", "따로 말이 없으면 이 가운데에서 고른다"), ("B", "골라서 쓴다", "대상 · 장소가 맞을 때만(어두운 방 · 표지 · 어린이)"), ("C", "쓰지 않는다", "대비 · 신뢰 · ‘AI 티’ 때문에 뺀 것")]
    for k, (v, t, d) in enumerate(vs):
        x = 110 + k * 580
        els += [D.card(p, x, 720, 540, 140, step=4, anim="rise", dur=0.5, delay=k * 0.1),
                vtag(p, x + 24, 742, v, step=4, anim="fade", delay=0.15 + k * 0.1),
                T(p, x + 160, 740, 360, 44, t, fs=30, color=NAVY, weight=800, lh=1.2, step=4, anim="fade", delay=0.15 + k * 0.1),
                T(p, x + 24, 796, 500, 44, d, fs=24, color=INK, weight=500, lh=1.3, step=4, anim="fade", delay=0.2 + k * 0.1)]
    els += D.band(p, "판정은 ‘좋고 나쁨’이 아니라 ‘우리 자료에 맞나’입니다 — 대상이 바뀌면 판정도 바뀝니다", 5)
    return D.slide("howto", els, D.light_bg(n), "[클릭] 1~3 카드의 세 칸, 4 판정 세 가지, 5 결론 띠.\n[우리 판단] 판정 기준은 이 교안에서 정한 것.\n" + NOTE)


def group_slide(g):
    key, kicker, title, nums, band = g
    def f(n, N):
        p = "g" + key.lower(); els = D.chrome(n, N, "견본 %s · %s" % (key, kicker)) + [D.H1(p, title)]
        for k, m in enumerate(nums):
            r, c = divmod(k, 3)
            els += scard(p, m, 110 + c * 580, 228 + r * 326, r + 1, c * 0.1)
        els += D.band(p, band, 3)
        names = " · ".join("%d %s(%s)" % (m, BY[m][2], VTXT[BY[m][5]]) for m in nums)
        return D.slide("grp-" + key, els, D.light_bg(n), "[클릭] 1 윗줄, 2 아랫줄, 3 결론 띠.\n[이 장의 스타일] " + names + "\n[말할 내용] 견본을 보며 ‘무엇이 이 스타일을 만드는가’를 한 줄 풀이로 짚는다. 판정 꼬리표는 우리 자료 기준.\n" + NOTE)
    return f
for g in GROUPS: D.add(group_slide(g))


@D.add
def motion(n, N):
    p = "mo"; els = D.chrome(n, N, "견본 H · 움직임으로 만드는 스타일") + [D.H1(p, "움직임도 스타일입니다 — 이 장은 발표 화면에서 실제로 움직입니다")]
    items = [(15, "화면 요소가 차례로 살아나는 것 자체가 디자인"), (16, "누르면 바로 답하는 작은 반응. 0.2초 안쪽"),
             (48, "글자가 움직이며 뜻을 전한다. 표지 한 문장에만"), (49, "배경과 앞 요소가 다른 속도로 움직여 깊이를 준다")]
    for k, (m, d) in enumerate(items):
        x = 110 + k * 433; r = BY[m]
        els += [D.card(p, x, 250, 400, 590, step=1, anim="rise", dur=0.55, delay=k * 0.1),
                S(p, x + 20, 270, 360, 230, "#0B1B33" if k in (2, 3) else PALE, radius=12, step=1, anim="fade", delay=k * 0.1),
                T(p, x + 20, 520, 240, 42, "<span style='color:#7A8699'>%d</span>&nbsp; %s" % (m, {49: "패럴랙스"}.get(m, r[2])), fs=26, color=NAVY, weight=800, lh=1.3, step=1, anim="fade", delay=0.2),
                vtag(p, x + 270, 521, r[5], w=110, step=1, anim="fade", delay=0.25),
                T(p, x + 20, 580, 360, 100, d, fs=24, color=INK, weight=500, lh=1.35, step=1, anim="fade", delay=0.25),
                T(p, x + 20, 700, 360, 120, "<b>어울리는 곳</b> " + r[3] + "<br><b>피할 곳</b> " + r[4], fs=24, color=MUT, weight=500, lh=1.4, step=1, anim="fade", delay=0.3)]
    x = 110  # 15 모션 드리븐 — 막대가 차례로 자람
    for i, h in enumerate((70, 120, 160, 100)):
        els.append(S(p, x + 60 + i * 70, 480 - h, 46, h, ORG if i == 2 else GRY, shape="rect", radius=6, step=1, anim="rise", dur=0.7, delay=0.5 + i * 0.25))
    x = 543  # 16 마이크로 인터랙션 — 단추가 답한다
    els.append(S(p, x + 90, 345, 220, 80, NAVY, html="저장", fs=30, color=WHITE, radius=12, step=1, anim="pop", dur=0.4, delay=0.6, emph="pulse", idle="ripple", idleC="232,89,12", idleP=2.4))
    x = 976  # 48 키네틱 타이포
    els.append(T(p, x + 20, 340, 360, 90, "지휘권 선언", fs=56, color=WHITE, weight=900, align="center", valign="middle", lh=1.1, step=1, anim="chars", dur=1.2, delay=0.6))
    x = 1409  # 49 패럴랙스 — 배경은 천천히, 앞 카드는 제자리
    els += [I(p, x + 20, 270, 360, 230, "media/drone2nd-dark-bg.jpg", radius=12, kb="pan-left", kbSpeed=2.2, kbAmt=1.6, step=1, anim="fade", delay=0.3),
            S(p, x + 110, 340, 180, 90, WHITE, html="앞 요소", fs=26, color=NAVY, radius=10, step=1, anim="rise", delay=0.7)]
    els += D.band(p, "움직임은 ‘신호’일 때만 — 한 장에 주인공 하나, 반응은 0.2초 안쪽(레퍼런스 002)", 2)
    return D.slide("grp-H", els, D.light_bg(n),
        "[클릭] 1 네 가지 시연, 2 결론 띠. 발표 화면에서만 움직인다(편집 화면 · 인쇄에서는 끝 모습).\n[시연] 15 = 막대가 차례로 자람(rise + 늦춤), 16 = 단추가 튀어나오고 테두리 물결(pop + idle ripple), 48 = 글자마다 등장(chars), 49 = 배경 그림만 천천히 옆으로(kb pan-left).\n"
        "[우리 판단] 0.2초 기준과 ‘주인공 하나’는 레퍼런스 002(모션 타이밍)의 결론을 가져온 것.\n" + NOTE)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 조합") + [D.H1(p, "자료마다 스타일 세 가지를 짝지어 두면 고민이 끝납니다")]
    cols = [("교안(강의 화면)", [(50, "격자에 맞춘 큰 숫자 · 제목"), (12, "그림자 없는 색 면"), (77, "표지와 숫자 한 개 장")]),
            ("학교장 보고", [(1, "여백과 정렬로 만든 위계"), (30, "큰 숫자 셋 + 추세 하나"), (33, "현재 ↔ 바뀐 뒤를 나란히")]),
            ("앱 화면(TAESTEP)", [(70, "먹색 바탕 + 강조색 하나"), (53, "크기가 다른 칸으로 정리"), (8, "대비 · 큰 글자 · 초점 표시")])]
    for k, (h, rows) in enumerate(cols):
        x = 110 + k * 580
        els += [D.card(p, x, 240, 540, 620, step=k + 1, anim="rise", dur=0.55),
                T(p, x + 30, 262, 480, 54, h, fs=36, color=ORG if k == 0 else NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.1)]
        for j, (m, why) in enumerate(rows):
            y = 340 + j * 170
            els += [I(p, x + 30, y, 230, 78, IMG(m), radius=8, stroke="#C5CDDA", sw=1, step=k + 1, anim="fade", delay=0.15 + j * 0.1),
                    T(p, x + 280, y - 4, 240, 44, BY[m][2], fs=26, color=NAVY, weight=800, lh=1.25, step=k + 1, anim="fade", delay=0.2 + j * 0.1),
                    T(p, x + 30, y + 90, 490, 40, why, fs=24, color=INK, weight=500, lh=1.3, step=k + 1, anim="fade", delay=0.25 + j * 0.1)]
    els += D.band(p, "한 자료에 스타일은 세 가지까지 — 늘어날수록 통일감이 줄어듭니다", 4)
    return D.slide("ours", els, D.light_bg(n),
        "[클릭] 1 교안, 2 보고, 3 앱 화면, 4 결론 띠.\n[우리 판단] 조합은 지금 TAESTEP 교안 · 업무보고 교안 · 앱 화면에서 실제로 쓰는 모양을 스타일 이름으로 옮긴 것(앱 화면의 먹색 #121314 + 주황 하나는 2026-12-24 사용자 결정).\n" + NOTE)


@D.add
def aitell(n, N):
    p = "ai"; els = D.chrome(n, N, "쓰지 않는 것") + [D.H1(p, "‘AI가 만든 티’는 네 가지 스타일에서 납니다")]
    bad = [(10, "번지는 그라데이션", "뜻 없이 색만 흐른다"), (3, "유리 질감 · 흐림", "글자 대비가 떨어진다"), (41, "네온 · 빛 번짐", "강조가 아니라 소음"), (64, "색 점이 섞인 배경", "어디에나 있어 식상하다")]
    for k, (m, t, d) in enumerate(bad):
        r, c = divmod(k, 2); x = 110 + c * 440; y = 250 + r * 300
        els += [I(p, x, y, 410, 139, IMG(m), radius=10, step=1, anim="fade", dur=0.5, delay=k * 0.1),
                D.tag(p, x + 270, y + 12, 128, "× 안 씀", fill=RED, step=1, anim="pop", dur=0.4, delay=0.3 + k * 0.1),
                T(p, x, y + 150, 410, 42, t, fs=28, color=NAVY, weight=800, lh=1.3, step=1, anim="fade", delay=0.2 + k * 0.1),
                T(p, x, y + 194, 410, 40, d, fs=24, color=INK, weight=500, lh=1.3, step=1, anim="fade", delay=0.25 + k * 0.1)]
    els += [D.card(p, 1010, 250, 800, 590, step=2, anim="rise", dur=0.6, stroke=NAVY, sw=3),
            T(p, 1050, 272, 700, 50, "대신 이렇게 합니다", fs=34, color=ORG, weight=800, lh=1.2, step=2, anim="fade", delay=0.1)]
    good = ["바탕은 <b>단색</b> — 그라데이션 · 빛 번짐 없이", "강조색은 <b>하나</b>, 뜻이 있는 곳에만", "그림자는 <b>떠 있는 것</b>(팝업 · 알림)에만", "모서리는 <b>8px 안팎</b>, 과하게 둥글리지 않기", "<b>이모지 · 장식 숫자 · 뜻 없는 영어 꼬리표</b> 없이", "글자 크기에 <b>위계</b> — 제목 · 본문 · 보조가 구분되게"]
    for j, g in enumerate(good):
        els += [S(p, 1050, 352 + j * 78, 12, 12, ORG, shape="ellipse", step=2, anim="fade", delay=0.2 + j * 0.08),
                T(p, 1080, 334 + j * 78, 700, 48, g, fs=28, color=INK, weight=500, valign="middle", lh=1.3, step=2, anim="fade", delay=0.2 + j * 0.08)]
    els += D.band(p, "꾸밈을 더해서가 아니라 덜어내서 고급스러워집니다", 3)
    return D.slide("aitell", els, D.light_bg(n),
        "[클릭] 1 쓰지 않는 네 가지, 2 대신 하는 여섯 가지, 3 결론 띠.\n[사실 — 사용자 지시] 오른쪽 여섯 가지는 이 저장소 CLAUDE.md 「TAESTEP 앱 화면의 꾸밈 기준 — AI 티 없애기」(2026-12-17 사용자 지시)와 「화면 정기 개선」 목록에서 옮긴 것.\n"
        "[제3자 자료] 원자료의 설계 원칙도 신뢰가 걸린 업종(금융 · 법률 · 의료 · 정부)의 금지 항목으로 ‘AI 보라/분홍 그라데이션’을 든다.\n" + NOTE)


def list_slide(page):
    rows = LIST[page * 12:(page + 1) * 12]
    bands = ["1~12번은 기본기와 질감 — 우리 기본은 1 · 8 · 12번입니다",
             "13~24번 — 16 · 17번은 스타일이라기보다 어디에나 깔리는 기본 태도입니다",
             "25~36번은 랜딩과 대시보드 — 보고에는 30 · 33번을 먼저 떠올립니다",
             "37~48번 — 유행하는 이름일수록 ‘안 씀’이 많습니다",
             "49~60번 — 50 · 53번이 교안과 현황판의 뼈대입니다",
             "61~72번 — 어두운 앱 화면은 70번(모던 다크)에서 출발합니다",
             "73~84번은 휴대폰 화면 갈래 — 74 · 77 · 82번을 기억합니다"]
    def f(n, N):
        p = "l%d" % page; a, b = rows[0][0], rows[-1][0]
        els = D.chrome(n, N, "전체 일람 %d / 7 · %d~%d번" % (page + 1, a, b)) + [D.H1(p, "번호로 찾는 스타일 84가지 — %d~%d번" % (a, b))]
        X = [(110, 60, "번호"), (180, 430, "이름"), (620, 370, "영어 이름"), (1000, 350, "어울리는 곳"), (1360, 330, "피할 곳"), (1700, 110, "판정")]
        els.append(S(p, 110, 228, 1700, 46, NAVY, shape="rect", radius=8, anim="fade", dur=0.3))
        for x, w, h in X:
            els.append(T(p, x + 12, 228, w - 12, 46, h, fs=24, color=WHITE, weight=800, valign="middle", lh=1.0, anim="fade", dur=0.3))
        for i, r in enumerate(rows):
            y = 278 + i * 48; dl = 0.1 + i * 0.03
            if i % 2 == 0: els.append(S(p, 110, y, 1700, 48, "#EEF2F8", shape="rect", radius=0, alpha=0.75, anim="fade", dur=0.3, delay=dl))
            hot = r[5] == "A"
            els += [T(p, 122, y, 60, 48, str(r[0]), fs=24, color=MUT, weight=700, valign="middle", font="mono", lh=1.0, anim="fade", dur=0.3, delay=dl),
                    T(p, 192, y, 420, 48, r[2], fs=24, color=ORG if hot else NAVY, weight=800 if hot else 700, valign="middle", lh=1.0, anim="fade", dur=0.3, delay=dl),
                    T(p, 632, y, 360, 48, r[1], fs=24, color=MUT, weight=500, valign="middle", lh=1.0, anim="fade", dur=0.3, delay=dl),
                    T(p, 1012, y, 340, 48, r[3], fs=24, color=INK, weight=500, valign="middle", lh=1.0, anim="fade", dur=0.3, delay=dl),
                    T(p, 1372, y, 320, 48, r[4], fs=24, color=INK, weight=500, valign="middle", lh=1.0, anim="fade", dur=0.3, delay=dl),
                    T(p, 1696, y + 5, 104, 38, VTXT[r[5]], fs=24, color=VINK[r[5]], weight=800, align="center", valign="middle", fill=VFILL[r[5]], radius=19, pad=0, lh=1.0, anim="fade", dur=0.3, delay=dl)]
        els += D.band(p, bands[page], 1)
        return D.slide("list-%d" % (page + 1), els, D.light_bg(n),
            "[클릭] 1 결론 띠. 주황 이름 = 판정 「기본」.\n[갈래] 1~19 · 38~67 일반, 20~27 랜딩, 28~37 대시보드, 68~84 모바일.\n" + NOTE)
    return f
for pg in range(7): D.add(list_slide(pg))


@D.add
def prompts(n, N):
    p = "pr"; els = D.chrome(n, N, "바로 쓰는 지시어") + [D.H1(p, "스타일 이름을 넣어 시키면 결과가 한 번에 좁혀집니다")]
    rows = [("교안", "스타일은 스위스 모더니즘 2.0 + 플랫으로. 격자에 맞추고, 그림자 · 그라데이션 없이, 강조색은 주황 하나."),
            ("보고", "이 장은 임원 대시보드식으로 — 큰 숫자 3개와 추세 하나만 남기고, 나머지는 붙임으로 보내 줘."),
            ("표지", "표지는 볼드 타이포로. 숫자 ‘119’를 화면 가득, 다른 장식 없이. 바탕은 먹색 단색."),
            ("금지", "오로라 · 유리 질감 · 네온 · 그라디언트 메시는 쓰지 마(레퍼런스 005 의 E 줄).")]
    for k, (t, c) in enumerate(rows):
        y = 246 + k * 156
        els += [D.tag(p, 110, y + 40, 130, t, fill=RED if t == "금지" else NAVY, step=k + 1, anim="pop", dur=0.4),
                D.code(p, 264, y, 1546, 132, c, fs=28, step=k + 1, anim="rise", dur=0.5, delay=0.1, valign="middle")]
    els += D.band(p, "‘깔끔하게’ 대신 스타일 이름 하나 + 하지 말 것 하나 — 두 마디면 됩니다", 5, y=880)
    return D.slide("prompts", els, D.light_bg(n),
        "[클릭] 1~4 지시문, 5 결론 띠. 그대로 복사해 Claude 에게 붙여 넣는다.\n[우리 판단] 지시문은 이 교안의 판정과 우리 조합 장에서 만든 것.\n" + NOTE)


@D.add
def source(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "이름과 갈래는 원자료, 풀이와 판정은 우리 것입니다")]
    rows = [("원자료", "nextlevelbuilder/ui-ux-pro-max-skill — 스타일 84종 목록(MIT License)", "번호 · 영어 이름 · 갈래 · 어울리는 곳/피할 곳의 뜻"),
            ("정리 참고", "디자인스킨 허브(design.duonhub.kr) 「디자인 처방전 161」의 스타일 용어 사전", "우리말 이름 · 묶음 방식을 참고(문장은 새로 씀)"),
            ("우리 규칙", "이 저장소 CLAUDE.md 의 사용자 결정(2026-12-17 · 12-24)", "‘AI 티’ 금지 · 강조색 하나 · 먹색 앱 화면"),
            ("새로 만든 것", "견본 그림 42장 · 한 줄 풀이 · 판정(기본 · 골라서 · 안 씀) · 우리 조합", "우리 판단 — 대상이 바뀌면 달라질 수 있음")]
    for k, (a, b, c) in enumerate(rows):
        y = 250 + k * 150
        els += [D.card(p, 110, y, 1700, 130, anim="rise", dur=0.5, delay=k * 0.1),
                D.tag(p, 134, y + 45, 170, a, fill=ORG if k == 3 else NAVY, anim="fade", delay=0.1 + k * 0.1),
                T(p, 330, y + 16, 1450, 50, b, fs=28, color=NAVY, weight=700, valign="middle", lh=1.25, anim="fade", delay=0.15 + k * 0.1),
                T(p, 330, y + 68, 1450, 46, c, fs=24, color=INK, weight=500, valign="middle", lh=1.25, anim="fade", delay=0.2 + k * 0.1)]
    els += D.band(p, "그 누리집은 직접 읽었고, 견본은 스타일의 특징을 우리가 다시 그린 것입니다", 1, y=880)
    return D.slide("source", els, D.light_bg(n),
        "[클릭] 1 결론 띠.\n[확인] design.duonhub.kr/uiux.html 과 그 자료 파일을 2026-12-25 직접 읽음(스타일 84종 · 처방 161 · 원칙 6). 원자료 GitHub 저장소 자체는 열지 않았고, 그 사이트가 밝힌 출처 표기(MIT License)를 따랐다.\n"
        "[한계] 견본 그림은 특징을 단순화한 것이라 실제 구현과 다를 수 있다. 판정은 소방 교육 · 보고 자료 기준의 우리 판단.\n" + NOTE)


if __name__ == "__main__":
    import sys
    if "--no-tiles" not in sys.argv: tiles([dict(out="taestep/media/dref/st-%02d.jpg" % k, w=TW, h=TH, bg=bg, html=h, css=c) for k, (bg, h, c) in P.items()])
    D.save()
