#!/usr/bin/env python3
# 레퍼런스 080 · AI 그림에서 한 곳만 고치기 — 2027-01-02 (매일 레퍼런스 교안 · 갈래 F AI 그림)
# 주의: 이미 올린 뒤에는 다시 돌리지 않는다(웹 편집기에서 고친 내용이 사라진다). 견본 그림은 r080_pics.py.
from lib import *

NAME = "AI 요청문 — AI 그림에서 한 곳만 고치기 (080)"
D = Deck("080", "레퍼런스 080 · AI 그림에서 한 곳만 고치기 — 바꿀 곳 하나, 지킬 것 여럿, 원본에 합치기",
         "통째로 다시 그리기 ↔ 한 곳만 · 네 조각 요청문 · 자리 가리키기 · 원본에 합치기 · 바뀐 곳 찾기 · 달라진 자리 지도 · 요청문 네 개", NAME, name=NAME)
T, S = D.T, D.S
_band = D.band


def band(p, t, step):
    b = _band(p, t, step); b[1]["rk"] = 99; return b


D.band = band
_img = D.I


def img(*a, **k):
    if "pos" in k: k["px"], k["py"] = [int(v.strip("%")) for v in k.pop("pos").split()]
    return _img(*a, **k)


D.I = img
SOFT = "#C9D3E3"; AMB = "#FFB37A"; RED = "#C0392B"; GRN = "#1E7A4C"
R = "media/ref080/"; I = "media/iso/"
MADE = ("[견본 밝힘] 전 · 후 그림은 우리 교안에서 실제로 고쳐 쓴 그림이다. 헬멧 색처럼 작은 곳은 AI 에 한 번 시킨 결과가 아니라 그 자리만 따로 고쳐 원본에 합친 것이라, AI 도구가 늘 이만큼 해 준다는 뜻이 아니다.\n")
GUIDE = "OpenAI 그림 요청문 안내서(검색 요약 — 원문은 접속이 막혀 못 읽음)"


@D.add
def cover(n, N):
    p = "cv"
    els = [D.I(p, 0, 0, 1920, 1080, "media/tongje-q3-d.jpg", radius=0, alt="파란 헬멧을 쓴 지휘관이 현장 도면을 보는 모습"),
           T(p, 110, 150, 860, 44, "레퍼런스 · AI 요청문 · 080 · 2027. 1. 2.", fs=26, color=AMB, weight=700, anim="fade", dur=0.5),
           T(p, 110, 230, 860, 330, "AI 그림에서<br>한 곳만 고치기", fs=112, color=WHITE, weight=900, lh=1.18, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 560, 760, 120, "바꿀 곳은 하나만,<br>지킬 것은 모두 적습니다", fs=38, color=SOFT, weight=500, lh=1.5, anim="fade", delay=0.5),
           T(p, 110, 960, 760, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color=SOFT, weight=600, anim="fade", delay=0.8)]
    return D.slide("cover", els, {"fill": "#05080F"}, "[표지] 갈래 F(AI 그림). 멈춘 화면이다. 표지 그림 자체가 견본이다 — 지휘관 헬멧만 빨강에서 파랑으로 고친 판이다(3장).\n" + MADE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "오늘 찾은 것 · 한 장 요약") + [D.H1(p, "한 곳만 고칠 때는 세 가지를 지킵니다")]
    it = [("바꿀 곳은 하나", "한 번에 한 가지만<br>시킵니다", I + "act2-assign-u.jpg", "22% 12%", NAVY), ("지킬 것은 모두", "그대로 둘 것을<br>이름으로 적습니다", "media/tongje-q3-d.jpg", "75% 60%", NAVY),
          ("원본과 겹쳐 보기", "엉뚱하게 바뀐 곳을<br>찾습니다", R + "map-fire.jpg", "50% 30%", ORG)]
    for k, (a, d, src, pos, c) in enumerate(it):
        x = 110 + k * 580; r = 10 + k * 5
        els += [D.card(p, x, 240, 540, 620, step=k + 1, anim="rise", dur=.6, rk=r),
                D.I(p, x + 30, 270, 480, 290, src, pos=pos, alt=a, step=k + 1, anim="fade", delay=.15, rk=r + 1),
                T(p, x + 30, 590, 480, 72, "%d. %s" % (k + 1, a), fs=46, color=c, weight=900, lh=1.2, step=k + 1, anim="fade", delay=.2, rk=r + 2),
                T(p, x + 30, 686, 480, 150, d, fs=38, color=INK, weight=500, lh=1.5, step=k + 1, anim="fade", delay=.25, rk=r + 3)]
    els += D.band(p, "잘 나온 그림은 다시 그리지 말고, 틀린 한 곳만 고칩니다", 4)
    return D.slide("summary", els, D.light_bg(n), "[클릭] 1 바꿀 곳은 하나, 2 지킬 것은 모두, 3 원본과 겹쳐 보기, 4 결론 띠. 셋째 그림에서 주황으로 칠한 곳이 달라진 자리다(10장).\n"
                   "[근거] 지킬 것을 밝혀 적고 한 번에 조금씩 고치기 = " + GUIDE + ". 구글 안내서도 바꿀 것 하나를 대고 나머지를 그대로 두라고 쓰는 본을 보인다(검색 요약).\n" + MADE)


@D.add
def redraw(n, N):
    p = "rd"; els = D.chrome(n, N, "왜 필요한가 · 나란히 보기") + [D.H1(p, "통째로 다시 그리면 잘된 곳까지 바뀝니다")]
    cols = [("처음 그림", "media/tongje-q3-a.jpg", None, "지휘관 헬멧이 빨강", NAVY), ("다시 그린 그림", "media/tongje-q3-b.jpg", "map-redraw.jpg", "화면의 38%가 달라짐", RED), ("헬멧만 고친 그림", "media/tongje-q3-d.jpg", "map-spot.jpg", "화면의 0.4%만 달라짐", GRN)]
    for k, (a, src, mp, d, c) in enumerate(cols):
        x = 110 + k * 580; r = 10 + k * 5; st = dict(step=k) if k else {}
        els += [D.tag(p, x, 226, 260, a, fill=c, rk=r, **st), D.I(p, x, 280, 540, 270, src, pos="50% 62%", alt=a, rk=r + 1, **(dict(st, anim="fade") if k else {}))]
        if mp:
            els += [D.I(p, x, 566, 540, 230, R + mp, pos="50% 62%", alt="달라진 자리를 주황으로 칠한 지도", anim="wipe", dur=.8, delay=.6, rk=r + 2, **st)]
        else:
            els += [T(p, x, 566, 540, 230, "오른쪽 지도에서<br><b>주황 = 달라진 자리</b>", fs=36, color=INK, weight=500, align="center", valign="middle", fill=PALE, radius=14, pad=0, lh=1.5, rk=r + 2)]
        els += [T(p, x, 808, 540, 64, d, fs=36, color=c, weight=900, align="center", valign="middle", lh=1.2, rk=r + 3, **(dict(st, anim="fade", delay=.9) if k else {}))]
    els += D.band(p, "헬멧 색 하나 때문에 그림 전체를 걸지 않습니다", 3)
    return D.slide("redraw", els, D.light_bg(n), "[클릭] 1 다시 그린 그림과 달라진 자리, 2 헬멧만 고친 그림과 달라진 자리, 3 결론 띠.\n"
                   "[볼 것] 다시 그린 그림은 대원 크기 · 불길 · 차량 · 오른쪽 대원의 등판까지 달라졌고, 정작 헬멧은 그대로 빨강이다. 장면은 같아 보여도 다른 그림이다.\n"
                   "[숫자] 두 그림의 같은 자리 색을 직접 견준 값이다(빨강 · 초록 · 파랑 가운데 가장 큰 차이가 255 가운데 30 을 넘으면 ‘달라짐’). 기준을 바꾸면 숫자도 바뀐다. 헬멧 지도는 잘 보이게 주황을 조금 넓게 칠했다. 계산 도구는 tools/ref-daily/r080_pics.py.\n"
                   "[근거] 2025년 시험(GIE-Bench, 초록)에서 GPT-Image-1 은 시킨 일을 가장 잘 따랐지만 상관없는 곳까지 지나치게 고치는 일이 잦았다. 지금 쓰는 판의 값은 아니다.\n" + MADE)


@D.add
def four(n, N):
    p = "fo"; els = D.chrome(n, N, "요청문 뼈대 · 시연") + [D.H1(p, "요청문은 네 조각으로 씁니다")]
    els += [D.I(p, 110, 236, 700, 524, I + "act2-assign.jpg", alt="고치기 전: 지휘관 헬멧이 초록", rk=10, exit=2, exitAnim="fade"),
            D.I(p, 110, 236, 700, 524, I + "act2-assign-u.jpg", alt="고친 뒤: 지휘관 헬멧이 파랑", step=2, anim="fade", dur=.8, rk=11),
            S(p, 218, 290, 164, 150, "none", shape="penO", stroke=ORG, sw=9, step=1, exit=2, exitAnim="fade", anim="none", rd=0),
            T(p, 110, 776, 700, 90, "“헬멧 파란색으로”만 쓰면<br>누구의 헬멧인지 모릅니다", fs=32, color=RED, weight=800, align="center", lh=1.4, rk=12)]
    it = [("자리", "왼쪽에서 손을 뻗은 지휘관의 헬멧", 1), ("바꿀 것", "초록을 파랑으로 바꿔 줘", 2), ("지킬 것", "노란 띠 · 자세 · 옷 · 다른 두 명 · 바닥 · 빛", 3), ("막을 것", "글자와 새 물건은 넣지 마", 4)]
    for k, (a, b, s) in enumerate(it):
        y = 236 + k * 160; c = ORG if k == 2 else NAVY
        els += [D.card(p, 850, y, 960, 144, step=s, anim="rise", dur=.5, rk=20 + k * 3, **(dict(stroke=ORG, sw=4) if k == 2 else {})),
                S(p, 874, y + 32, 190, 80, c, html=a, fs=38, radius=10, step=s, anim="fade", delay=.15, rk=21 + k * 3),
                T(p, 1092, y + 12, 694, 120, b, fs=38, color=INK, weight=700, valign="middle", lh=1.35, step=s, anim="fade", delay=.25, rk=22 + k * 3)]
    els += D.band(p, "가장 자주 빠지는 조각은 ‘지킬 것’입니다", 5)
    return D.slide("four", els, D.light_bg(n), "[클릭] 1 자리(동그라미), 2 바꿀 것(그림이 바뀜), 3 지킬 것, 4 막을 것, 5 결론 띠.\n[말할 것] 사람이 여럿이면 ‘왼쪽 · 손을 뻗은’처럼 그림에서 보이는 특징으로 한 명을 짚는다.\n"
                   "[근거] 바꿔도 되는 것과 그대로 둘 것을 둘 다 밝혀 적기 = " + GUIDE + ". 네 조각으로 나눈 것과 ‘가장 자주 빠진다’는 말은 우리 판단이다.\n" + MADE)


@D.add
def point(n, N):
    p = "pt"; els = D.chrome(n, N, "자리 가리키기 · 세 가지") + [D.H1(p, "말로 안 되면 그림 위에 표시해서 보여 줍니다")]
    it = [("말로 짚기", "“왼쪽, 손을 뻗은 사람의<br>헬멧”", "한 명만 눈에 띌 때", None), ("동그라미 치기", "표시한 그림을 올리고<br>“동그라미 안만”", "비슷한 것이 여럿일 때", "o"), ("색으로 칠하기", "도구의 선택 붓으로<br>고칠 자리를 칠하기", "모양대로 좁게 고칠 때", "m")]
    for k, (a, d, w, mk) in enumerate(it):
        x = 110 + k * 580; r = 10 + k * 5; s = k + 1
        els += [D.card(p, x, 236, 540, 634, step=s, anim="rise", dur=.5, rk=r), D.I(p, x + 30, 262, 480, 300, I + "act2-assign.jpg", pos="50% 22%", alt=a, step=s, anim="fade", delay=.1, rk=r + 1)]
        # 그림 480 × 359 로 줄여 놓은 것 가운데 위 13 을 잘라 보임 → 헬멧 중심(396, 242)/1480 → (x+30+128, 262+78-13)
        if mk == "o": els += [S(p, x + 30 + 74, 262 + 14, 110, 104, "none", shape="penO", stroke=ORG, sw=8, step=s, anim="none", delay=.6, rd=0)]
        if mk == "m": els += [S(p, x + 30 + 99, 262 + 41, 62, 50, "rgba(232,89,12,.78)", shape="ellipse", step=s, anim="zoom", dur=.5, delay=.6, rd=0)]
        els += [T(p, x + 30, 580, 480, 60, "%d. %s" % (k + 1, a), fs=42, color=NAVY, weight=900, lh=1.25, step=s, anim="fade", delay=.2, rk=r + 2),
                T(p, x + 30, 648, 480, 110, d, fs=35, color=INK, weight=500, lh=1.45, step=s, anim="fade", delay=.25, rk=r + 3),
                T(p, x + 30, 780, 480, 64, w, fs=32, color=WHITE, weight=800, align="center", valign="middle", fill=MUT, radius=10, pad=0, lh=1.2, step=s, anim="fade", delay=.3, rk=r + 4)]
    els += D.band(p, "표시를 했으면 ‘표시는 지우고’도 함께 적습니다", 4)
    return D.slide("point", els, D.light_bg(n), "[클릭] 1 말로 짚기, 2 동그라미 치기, 3 색으로 칠하기, 4 결론 띠.\n[말할 것] 동그라미를 친 그림을 올리면 그 동그라미가 결과에 남을 수 있다. 그래서 ‘표시는 지우고’를 적는다(우리 판단).\n"
                   "[확인 필요] 선택 붓이 있는지, 이름과 자리가 무엇인지는 도구와 판마다 다르다. 쓰기 전에 그 도구의 도움말을 본다.\n[그림] 세 칸 모두 같은 그림에 표시만 얹은 것이다.")


@D.add
def merge(n, N):
    p = "mg"; els = D.chrome(n, N, "원본에 합치기 · 시연") + [D.H1(p, "고친 조각만 원본에 붙이면 나머지가 안 바뀝니다", fs=52)]
    els += [D.tag(p, 110, 232, 200, "1. 원본"), D.I(p, 110, 286, 560, 420, I + "act2-assign.jpg", alt="원본", rk=11),
            T(p, 680, 440, 70, 100, "+", fs=84, color=MUT, weight=800, align="center", valign="middle", lh=1, step=1, anim="fade", rd=0),
            D.tag(p, 760, 232, 340, "2. 고친 조각만 오리기", step=1, anim="fade", rk=12), D.I(p, 760, 346, 350, 300, R + "piece.jpg", alt="고친 그림에서 오린 헬멧 조각", stroke=ORG, step=1, anim="zoom", dur=.6, rk=13),
            T(p, 1122, 440, 110, 100, "=", fs=84, color=MUT, weight=800, align="center", valign="middle", lh=1, step=2, anim="fade", rd=0),
            D.tag(p, 1250, 232, 280, "3. 합친 그림", fill=GRN, step=2, anim="fade", rk=14), D.I(p, 1250, 286, 560, 420, I + "act2-assign-u.jpg", alt="합친 그림", step=2, anim="fade", delay=.2, rk=15)]
    els += [D.card(p, 110, 730, 1700, 142, step=3, anim="rise", dur=.5, stroke=ORG, sw=3, rk=20),
            T(p, 150, 730, 1620, 142, "칠한 자리는 AI에게 <b>울타리가 아니라 힌트</b>입니다.<br>밖이 그대로인지는 합쳐야 보장됩니다.", fs=37, color=INK, weight=600, align="center", valign="middle", lh=1.45, step=3, anim="fade", delay=.2, rk=21)]
    els += D.band(p, "꼭 그대로여야 하는 그림은 마지막에 원본과 합칩니다", 4)
    return D.slide("merge", els, D.light_bg(n), "[클릭] 1 조각 오리기, 2 합친 그림, 3 까닭, 4 결론 띠.\n[하는 법] Claude 에게 두 그림을 주고 ‘헬멧 자리만 고친 그림에서 오려 원본에 붙여 줘, 경계는 부드럽게’라고 하면 된다(12장 요청문 3).\n"
                   "[근거] 화소까지 똑같아야 하는 자리가 있으면 요청문에만 기대지 말고 승인한 수정본을 원본에 합치라고 안내한다 = " + GUIDE + ". 칠한 자리를 힌트로만 쓴다는 말은 개발자 게시판의 사용자 글에서 왔다(검색 요약, 공식 설명은 확인하지 못함).\n"
                   "[연구] 2026년 연구(ConserveEdit, 초록 · 심사 전 논문)는 1,053번 고쳐 보니 그냥 시키면 나머지 화면도 달라졌고, 원본에 합치면 밖은 그대로였다. 다만 합치는 것만으로는 모자랐다 — 자동으로 잡은 자리 바로 옆의 얼굴이나 글자가 48%의 차례에서 바뀌었다. 한 가지 도구(Qwen-Image-Edit)로 한 시험이다.\n" + MADE)


@D.add
def chain(n, N):
    p = "ch"; els = D.chrome(n, N, "여러 곳을 고칠 때 · 나란히 보기") + [D.H1(p, "고친 그림을 또 고치면 어긋남이 쌓입니다")]
    for g, (t, c, d) in enumerate([("고친 그림을 이어서 고치기", RED, [0, 1, 2, 3]), ("원본으로 돌아가 하나씩 고치기", GRN, [0, 0, 0, 0])]):
        y = 232 + g * 322; r = 10 + g * 20; s = g + 1
        els += [D.card(p, 110, y, 1700, 306, stroke=c, sw=4, rk=r), D.tag(p, 140, y + 20, 480, t, fill=c, rk=r + 1)]
        for k, nm in enumerate(["원본", "헬멧", "장갑", "간판"]):
            x = 140 + k * 420
            els += [S(p, x, y + 82, 340, 120, NAVY if k == 0 else MUT, html=nm if k == 0 else nm + " 고침", fs=38, radius=12, step=s, anim="fade", delay=.35 * k, rd=0)]
            if k and g == 0: els += [D.L(p, x - 74, y + 142, 66, 0, step=s, anim="wipe", dur=.3, delay=.35 * k - .15, rd=0)]
            for j in range(3):
                if k: els += [S(p, x + j * 116, y + 222, 108, 24, ORG if j < d[k] else LINE, shape="rect", radius=4, step=s, anim="wipe", dur=.3, delay=.35 * k + .1 * j, rd=0)]
            if k == 0: els += [T(p, x, y + 208, 340, 52, "어긋난 정도 →", fs=30, color=MUT, weight=700, align="center", valign="middle", lh=1.2, rd=0)]
        els += [T(p, 700, y + 14, 1080, 56, ["앞에서 생긴 잘못까지 다음 그림에 넘어갑니다", "고친 조각 셋을 원본 하나에 모읍니다"][g], fs=34, color=c, weight=800, align="right", valign="middle", lh=1.2, step=s, anim="fade", delay=1.2, rk=r + 2)]
    els += D.band(p, "세 곳을 고칠 때도 출발점은 늘 원본입니다", 3)
    return D.slide("chain", els, D.light_bg(n), "[클릭] 1 이어서 고치기, 2 원본에서 하나씩, 3 결론 띠.\n[밝힘] 주황 막대는 쌓이는 모습을 설명하는 그림이고 잰 값이 아니다. 둘째 방법은 조각을 원본에 합칠 때(6장) 이 그림처럼 된다.\n"
                   "[근거] 여러 번 이어 고치면 뜻하지 않은 변화가 쌓여 그림이 점점 달라진다는 것은 2026년 논문 세 편(TailSteer · ReCAST · ConserveEdit, 모두 심사 전 · 초록)이 함께 적은 문제다. 반복해서 고치면 지키려던 것도 바뀔 수 있으니 조건을 다시 적고 결과마다 살피라는 안내 = " + GUIDE + ".")


@D.add
def spot(n, N):
    p = "sp"; els = D.chrome(n, N, "바뀐 곳 찾기 · 해 보기") + [D.H1(p, "세 곳이 바뀌었습니다. 찾아보세요")]
    a = 1012 / 704; h = 636; w = round(h * a); x0 = 110; k0 = w / 1012
    els += [D.I(p, x0, 236, w, h, I + "c-hose-b.jpg", alt="고치기 전", rk=10), D.I(p, x0, 236, w, h, I + "c-hose-c.jpg", alt="고친 뒤", step=1, anim="fade", dur=.05, rk=11)]
    for bx, by, bw, bh in [(63, 10, 70, 73), (131, 94, 79, 83), (813, 233, 91, 94)]:
        els += [S(p, round(x0 + bx * k0 - 22), round(236 + by * k0 - 14), round(bw * k0 + 44), round(bh * k0 + 34), "none", shape="penO", stroke=SKY, sw=9, step=2, anim="none", rd=0)]
    X = x0 + w + 40; W = 1810 - X
    for k, (t, d, s, c) in enumerate([("고치기 전", "먼저 10초 동안 봅니다", 0, NAVY), ("고친 뒤", "한 장씩 번갈아 보면<br>놓치기 쉽습니다", 1, MUT), ("답: 대원 세 명의 헬멧", "노란 띠가 생겼습니다", 2, SKY)]):
        y = 236 + k * 218; kw = dict(step=s, anim="rise", dur=.5) if s else {}; kf = dict(step=s, anim="fade", delay=.2) if s else {}
        els += [D.card(p, X, y, W, 200, rk=20 + k * 3, **kw), T(p, X + 30, y + 20, W - 60, 62, t, fs=42, color=c, weight=900, lh=1.3, rk=21 + k * 3, **kf), T(p, X + 30, y + 86, W - 60, 100, d, fs=34, color=INK, weight=500, lh=1.4, rk=22 + k * 3, **kf)]
    els += D.band(p, "눈으로 훑기만 해서는 바뀐 곳을 놓칩니다", 3)
    return D.slide("spot", els, D.light_bg(n), "[클릭] 1 고친 뒤 그림으로 바뀜, 2 답(동그라미 셋), 3 결론 띠. 왼쪽 글쇠로 되돌아가 다시 보여 줘도 좋다.\n"
                   "[답] 현관 앞 두 명과 펌프차 옆 한 명의 검은 헬멧에 노란 띠가 생겼다.\n[근거] 그림이 깜빡이며 바뀌면 사람은 바뀐 곳을 놀랄 만큼 못 찾는다(Ro 외 2001, 초록). 10초라는 시간은 진행을 위해 정한 값이다.\n" + MADE)


@D.add
def check(n, N):
    p = "ck"; els = D.chrome(n, N, "달라진 자리 지도 · 견본") + [D.H1(p, "달라진 자리만 색으로 칠하면 한눈에 보입니다")]
    for k, (a, src, d, c) in enumerate([("고치기 전", R + "fire-a.jpg", "창에 불과 연기", NAVY), ("고친 뒤", R + "fire-b.jpg", "불과 연기를 지움", NAVY), ("달라진 자리", R + "map-fire.jpg", "주황이 그 창에만 있음", ORG)]):
        x = 110 + k * 580; r = 10 + k * 4; kw = dict(step=k, anim="fade") if k else {}
        els += [D.tag(p, x, 232, 240, a, fill=c, rk=r, **kw), D.I(p, x, 286, 540, 418, src, alt=a, rk=r + 1, **(dict(step=k, anim="wipe" if k == 2 else "fade", dur=.8) if k else {})),
                T(p, x, 716, 540, 54, d, fs=34, color=c, weight=800, align="center", valign="middle", lh=1.2, rk=r + 2, **kw)]
    els += [T(p, 110, 788, 1700, 84, "Claude에게: “두 그림에서 달라진 자리만 주황으로 칠해서 보여 줘”", fs=36, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.2, step=3, anim="rise", dur=.5, rk=30)]
    els += D.band(p, "엉뚱한 곳에 주황이 있으면 그 그림은 쓰지 않습니다", 4)
    return D.slide("check", els, D.light_bg(n), "[클릭] 1 고친 뒤, 2 달라진 자리, 3 Claude 에게 시킬 말, 4 결론 띠.\n[조건] 두 그림의 크기와 구도가 같아야 한다. AI 도구가 크기를 바꿔 주었으면 먼저 원본 크기로 맞춘다. 크기가 조금만 어긋나도 온 화면이 주황이 된다.\n"
                   "[숫자] 이 그림은 전체의 약 0.4%가 달라졌다(3장과 같은 기준). 아주 옅은 차이는 지도에 안 나올 수 있어, 얼굴 · 손 · 글자는 크게 키워 한 번 더 본다.\n" + MADE)


@D.add
def choose(n, N):
    p = "co"; els = D.chrome(n, N, "고칠까, 다시 그릴까") + [D.H1(p, "작은 곳은 고치고, 구도는 다시 그립니다")]
    for g, (t, c, L, src, pos) in enumerate([("한 곳만 고치기", GRN, ["헬멧 · 옷 · 장비의 색", "없어야 할 물건 지우기", "간판의 글자 한 줄"], "media/tongje-q3-d.jpg", "58% 52%"),
                                        ("처음부터 다시 그리기", NAVY, ["보는 방향 · 사람 자세", "낮과 밤, 비와 눈", "세 번 고쳐도 안 될 때"], "media/tongje-q3-b.jpg", "58% 52%")]):
        x = 110 + g * 870; s = g + 1; r = 10 + g * 10
        els += [D.card(p, x, 236, 830, 634, stroke=c, sw=4, step=s, anim="rise", dur=.5, rk=r), D.I(p, x + 30, 266, 770, 230, src, pos=pos, alt=t, step=s, anim="fade", delay=.1, rk=r + 1),
                T(p, x + 30, 512, 770, 74, t, fs=46, color=c, weight=900, valign="middle", lh=1.2, step=s, anim="fade", delay=.15, rk=r + 2)]
        for k, v in enumerate(L):
            els += [T(p, x + 30, 598 + k * 86, 770, 74, v, fs=38, color=INK, weight=700, valign="middle", fill=PALE, radius=10, pad=18, lh=1.2, step=s, anim="fade", delay=.25 + k * .12, rk=r + 3 + k)]
    els += D.band(p, "세 번 고쳐도 안 되면 요청문을 새로 씁니다", 3)
    return D.slide("choose", els, D.light_bg(n), "[클릭] 1 한 곳만 고치기, 2 처음부터 다시 그리기, 3 결론 띠.\n[우리 판단] 나누는 기준과 ‘세 번’은 연구에서 나온 수가 아니라 그림을 고쳐 온 경험으로 정한 것이다. 빛과 날씨는 그림 전체에 걸려 있어 한 곳만 고치면 그림자가 안 맞는다.\n"
                   "[참고] 다시 그릴 때 그림체를 맞추는 법은 「AI 요청문 — 같은 그림체로 여러 장 그리기 (026)」에 있다.")


PR = [("1. 색 바꾸기", "첨부한 그림에서 [왼쪽 지휘관의 헬멧]만<br>[파란색]으로 바꿔 줘.<br>띠 · 자세 · 옷 · 배경 · 빛 · 구도는 그대로.<br>글자와 새 물건은 넣지 마."),
      ("2. 물건 지우기", "첨부한 그림에서 [바닥의 호스]만 지우고<br>그 자리는 주변 [아스팔트]로 이어 줘.<br>사람 · 차량 · 그림자는 그대로.<br>크기와 구도도 바꾸지 마."),
      ("3. 원본에 합치기 (Claude)", "원본과 고친 그림을 첨부했어.<br>고친 그림에서 [헬멧] 자리만 오려<br>원본에 붙이고 경계는 부드럽게.<br>나머지는 원본 그대로 둬."),
      ("4. 확인하기 (Claude)", "두 그림의 달라진 자리를 주황으로<br>칠해서 보여 주고, [헬멧] 밖에서<br>달라진 곳을 모두 적어 줘.<br>얼굴 · 손 · 글자는 키워서 봐 줘.")]


@D.add
def prompts(n, N):
    p = "pr"; els = D.chrome(n, N, "바로 쓰는 요청문 네 개") + [D.H1(p, "대괄호 안만 바꿔서 그대로 씁니다")]
    for k, (a, t) in enumerate(PR):
        x = 110 + (k % 2) * 860; y = 226 + (k // 2) * 334; s = k + 1; r = 10 + k * 3
        els += [T(p, x, y, 840, 50, a, fs=34, color=NAVY, weight=900, valign="middle", lh=1.2, step=s, anim="fade", rk=r), D.code(p, x, y + 56, 840, 256, t, fs=31, step=s, anim="rise", dur=.5, rk=r + 1, valign="middle")]
    els += D.band(p, "고치기 1 · 2번, 합치기 3번, 확인 4번 차례로 씁니다", 5)
    return D.slide("prompts", els, D.light_bg(n), "[클릭] 1~4 요청문, 5 결론 띠. 글은 마우스로 긁어 복사한다.\n[쓰는 곳] 1 · 2번은 그림을 그려 주는 도구(ChatGPT 등)에, 3 · 4번은 Claude 에 쓴다. 바탕 그림을 꼭 함께 올린다.\n"
                   "[확인 필요] 이번 회차에서는 그림 도구로 돌려 보지 않았다(돈이 드는 생성을 하지 않음). 3 · 4번의 결과 모양은 6장 · 10장 견본과 같다.\n[복장] 소방 기동복이나 헬멧을 고칠 때는 우리 기준 그림을 함께 올린다.")


@D.add
def dont(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "이 세 가지는 그림을 망치거나 오해를 부릅니다")]
    it = [("한꺼번에 여러 곳", "“헬멧은 파랑, 간판 지우고,<br>하늘은 밤으로, 사람도 한 명 더”", "하나씩 나눠 시킵니다"), ("“더 멋지게”를 덧붙이기", "“헬멧만 파랑으로.<br>전체적으로 더 멋지게”", "그 말을 지웁니다"), ("실제 현장 사진 고치기", "사고 사진의 물건을 지우거나<br>없던 것을 넣기", "설명용 그림에만 합니다")]
    for k, (a, b, c) in enumerate(it):
        y = 236 + k * 214; s = k + 1; r = 10 + k * 5
        els += [D.card(p, 110, y, 1700, 196, step=s, anim="rise", dur=.5, rk=r), S(p, 140, y + 50, 96, 96, "none", shape="penX", stroke=RED, sw=10, step=s, anim="none", delay=.3, rd=0),
                T(p, 264, y + 20, 440, 156, a, fs=39, color=RED, weight=900, valign="middle", lh=1.3, step=s, anim="fade", delay=.15, rk=r + 1),
                T(p, 720, y + 20, 600, 156, b, fs=34, color=INK, weight=500, valign="middle", lh=1.45, step=s, anim="fade", delay=.2, rk=r + 2),
                T(p, 1340, y + 44, 440, 108, c, fs=34, color=WHITE, weight=800, align="center", valign="middle", fill=GRN, radius=12, pad=8, lh=1.25, step=s, anim="fade", delay=.5, rk=r + 3)]
    els += D.band(p, "고친 그림을 실제 사진처럼 보여 주지 않습니다", 4)
    return D.slide("dont", els, D.light_bg(n), "[클릭] 1 한꺼번에 여러 곳, 2 더 멋지게, 3 실제 현장 사진, 4 결론 띠.\n[말할 것] ‘더 멋지게’는 그림 전체를 다시 그리라는 말로 읽힐 수 있다. 사고 사진은 기록이라 고치면 사실이 바뀐다. 교육에 쓸 설명 그림이면 ‘연출 그림’이라고 적는다.\n"
                   "[근거] 한 요청에 몰아넣지 말고 조금씩 고치기 = " + GUIDE + ". 나머지는 우리 판단이다.")


@D.add
def taestep(n, N):
    p = "ts"; els = D.chrome(n, N, "TAESTEP 에 넣는 법 · 직접 밀어 보기") + [D.H1(p, "전 · 후는 겹쳐 놓고 밀어서 보여 줍니다")]
    els += [dict(id=D.nid(p), type="widget", kind="compare", x=110, y=236, w=954, h=636, a="media/tongje-q3-a.jpg", b="media/tongje-q3-d.jpg", la="고치기 전", lb="고친 뒤", pos=50, posAt={"1": 88, "2": 30}, radius=14, rk=10)]
    it = ["같은 크기 그림 두 장을 준비", "Claude에게 “사진 비교 밀기로<br>겹쳐 줘”", "새 그림은 <b>새 이름</b>으로 올리기", "발표할 때 가운데 손잡이를 밀기"]
    for k, t in enumerate(it):
        y = 236 + k * 161
        els += [D.card(p, 1100, y, 710, 146, rk=20 + k * 2), S(p, 1124, y + 35, 76, 76, ORG if k == 2 else NAVY, html=str(k + 1), fs=40, shape="ellipse", rd=0), T(p, 1222, y + 10, 570, 126, t, fs=36, color=INK, weight=700, valign="middle", lh=1.35, rk=21 + k * 2)]
    els += D.band(p, "같은 이름으로 덮으면 예전 그림이 한동안 보입니다", 3)
    return D.slide("taestep", els, D.light_bg(n), "[클릭] 1 손잡이가 오른쪽으로(고치기 전), 2 왼쪽으로(고친 뒤), 3 결론 띠. 손잡이는 마우스나 손가락으로 직접 밀 수도 있다.\n"
                   "[넣는 법] 편집 화면에는 이 장치를 넣는 단추가 없어 Claude 에게 시킨다. 두 그림의 구도가 같아야 한다.\n[이름] 같은 이름으로 덮어쓰면 브라우저가 예전 그림을 붙들고 있어 안 바뀐 것처럼 보인다. 끝에 -b, -c 를 붙인 새 이름으로 올린다.\n" + MADE)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "안내서는 검색 요약, 논문은 초록까지 확인했습니다", fs=50)]
    rows = [("검색 요약", "OpenAI 그림 요청문 안내서 · 구글 Gemini 그림 요청문 글", "지킬 것 적기 · 조금씩 고치기 · 원본에 합치기"), ("초록만", "GIE-Bench (2025, 심사 전)", "시킨 일은 잘하나 딴 곳도 고침"),
            ("초록만", "ConserveEdit · TailSteer · ReCAST (2026, 심사 전)", "이어 고치면 어긋남이 쌓임"), ("초록만", "Ro 외 (2001) 심리학 실험", "바뀐 곳을 잘 못 찾음"), ("우리가 잰 것", "전 · 후 그림 세 쌍의 달라진 면적", "38% · 0.4% · 0.4%")]
    for k, (a, b, c) in enumerate(rows):
        y = 232 + k * 129; cc = GRN if k == 4 else MUT
        els += [D.card(p, 110, y, 1700, 117, rk=10 + k * 4), S(p, 134, y + 26, 220, 64, cc, html=a, fs=30, radius=10, rk=11 + k * 4), T(p, 380, y + 8, 800, 100, b, fs=32, color=NAVY, weight=800, valign="middle", lh=1.3, rk=12 + k * 4), T(p, 1200, y + 8, 590, 100, c, fs=30, color=INK, weight=500, valign="middle", lh=1.3, rk=13 + k * 4)]
    els += D.band(p, "도구는 자주 바뀌니 쓰기 전에 그 도구의 안내서를 봅니다", 1)
    return D.slide("sources", els, D.light_bg(n), "[클릭] 1 결론 띠.\n[출처]\n· OpenAI, Image prompting guide — developers.openai.com/api/docs/guides/image-prompting (검색 요약)\n· Google, How to prompt Gemini 2.5 Flash Image Generation — developers.googleblog.com (검색 요약)\n"
                   "· Qian 외, GIE-Bench, arXiv 2505.11493 (초록)\n· Jiang 외, ConserveEdit, arXiv 2611.22724 (초록)\n· Li 외, TailSteer, arXiv 2611.06741 (초록)\n· Kim 외, ReCAST, arXiv 2612.14085 (초록)\n· Ro · Russell · Lavie, Changing Faces, Psychological Science 2001, doi 10.1111/1467-9280.00317 (초록)\n"
                   "[확인하지 못한 것] 안내서 원문, 논문 본문, 지금 판의 그림 도구가 실제로 얼마나 지키는지. 한국어 요청문으로 견준 연구는 찾지 못했다.\n[그림] 새로 생성한 그림은 없다. 달라진 자리 지도 세 장은 있던 그림으로 계산했다.")


D.save()
