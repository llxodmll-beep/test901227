#!/usr/bin/env python3
# 레퍼런스 068 · 쓴 것을 잃지 않기 — 2026-12-30 (UI · UX 레퍼런스 교안 23회차 · 갈래 U3 상태 보여 주기 3편: 저장 · 판 · 함께 쓰는 문서)
# 원문 읽음(2026-12-30): 닐슨 노먼 그룹 「User Control and Freedom」 · 「Confirmation Dialogs」.
# 초록만: Wunder 외(2025), Seo 외(2026), Bergman 외(2014 · 2019 · 2010), JasonSmith(2006 학위논문), Kuttal 외(2014).
# 검색 요약: Primer · Grafana 디자인 안내(저장), 한글 자동 저장 설정(블로그 글 — 한컴 공식 자료 아님).
# 겹침 대조: 024(저장했습니다 토스트 · 되돌리기 스낵바), 030의 9장(지우기 단추), 033의 6장(물을까 말까), 040의 13장(파일 이름 짓기). 되풀이하지 않고 쪽 번호로 잇는다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("068", "레퍼런스 068 · 쓴 것을 잃지 않기 — 저장 표시, 앞 판 남기기, 최신본은 한 곳에",
         "저장 상태 네 가지 · 닫기 전 붙잡기 · 꺼져도 되살리기 · 앞 판 남기기 · 되돌리기와 앞 판 고르기 · 바뀐 곳 보이기 · 공용 폴더 · 누가 고치는지 · 따로 한 벌", "레퍼런스 068 · 쓴 것을 잃지 않기",
         name="화면 만들기 — 쓴 것을 잃지 않기: 저장 표시 · 앞 판 · 최신본 (068)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; AMB = "#FFB37A"; BLU2 = "#7F95B8"; SLT = "#5B6B86"
SRC = "[출처] 원문: 닐슨 노먼 그룹 「스스로 되돌아갈 수 있게」 · 「확인 창」. 초록만: Wunder 외(2025) · Seo 외(2026) · Bergman 외(2010 · 2014 · 2019) · JasonSmith(2006) · Kuttal 외(2014). 검색 요약: Primer · Grafana 디자인 안내 · 한글 자동 저장 · 단축키를 다룬 블로그 · 카페 글."
SCOPE = "[확인 범위] 연구는 개인 기기 · 직장과 대학의 공유 파일 · 글과 그림 편집기에서 잰 것이다. 한글 문서나 우리 기관 공용 폴더에서 잰 것이 아니다. 견본의 파일 · 사람 · 시각은 모두 가상이다."
_PN = [0]


def panel(p, when, avoid, say):
    # 휴대폰 세로 「읽기 보기」가 되풀이되는 꼬리표를 빼지 않게 폭 없는 글자를 장마다 다르게 붙인다
    _PN[0] += 1; z = "\u200b" * _PN[0]; x = 1000
    els = [D.card(p, x, 240, 810, 630, step=1, anim="rise", dur=0.5),
            D.tag(p, x + 24, 262, 170, "언제 쓰나" + z, fill=NAVY, step=1, anim="fade", delay=0.1),
            T(p, x + 24, 312, 762, 124, when, fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=0.15),
            D.tag(p, x + 24, 446, 150, "피할 때" + z, fill=RED, step=1, anim="fade", delay=0.2),
            T(p, x + 24, 496, 762, 124, avoid, fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=0.25),
            D.tag(p, x + 24, 630, 290, "Claude 에게 시킬 말" + z, fill=ORG, step=2, anim="fade"),
            D.code(p, x + 24, 680, 762, 172, say, fs=24, step=2, anim="rise", dur=0.5, delay=0.1)]
    for k, e in enumerate(els): e["rk"] = 30 + k  # 휴대폰 읽기 보기: 견본 다음에
    return els


def mock(p, label):
    return [D.card(p, 110, 240, 860, 630, anim="fade", dur=0.4), T(p, 136, 256, 800, 40, label, fs=24, color=MUT, weight=700, anim="fade")]

def last(els):
    """휴대폰 세로 읽기 보기에서 맨 끝에 오게(rk = 읽는 차례)"""
    for e in els: e["rk"] = 99
    return els


def tx(p, x, y, w, h, t, fs=26, c=INK, wt=700, **kw):
    o = dict(rd=0, anim="fade", valign="middle", lh=1.4); o.update(kw)
    return T(p, x, y, w, h, t, fs=fs, color=c, weight=wt, **o)


def rt(p, x, y, w, h, t, rk, f=None, c=INK, fs=30, wt=800, al="left", **kw):
    """견본 안의 글 — 휴대폰 읽기 보기에도 나온다(rk = 차례)"""
    o = dict(anim="fade", valign="middle", lh=1.3); o.update(kw)
    if f: o.update(fill=f, radius=10, pad=16 if al == "left" else 4)
    return T(p, x, y, w, h, t, fs=fs, color=c, weight=wt, align=al, rk=rk, **o)


def table(p, x, y, cw, rh, rows, hl=None, fs=28, **kw):
    """견본 표 — 첫 줄 · 첫 열은 머리. hl = 돋보일 열 번호. 칸이 (글, 바탕, 글자색)이면 그 색으로"""
    o = dict(rd=0, anim="fade"); o.update(kw); els = []; yy = y
    for r, row in enumerate(rows):
        h = rh[r] if isinstance(rh, list) else rh; xx = x
        for c, v in enumerate(row):
            t, f, k = v if isinstance(v, tuple) else (v, None, None)
            if f is None: f, k0 = (NAVY, WHITE) if r == 0 and c else (PALE, NAVY) if c == 0 else (SOFT, NAVY) if c == hl else (WHITE, INK); k = k or k0
            els.append(T(p, xx, yy, cw[c] - 6, h - 6, t, fs=fs, color=k, weight=900 if r == 0 or c == 0 else 700, align="center", valign="middle", fill=f, radius=6, pad=4, lh=1.2, **o)); xx += cw[c]
        yy += h
    return els


def msg(p, x, y, w, h, t, ok=None, fs=30, **kw):
    """주고받은 글 한 덩이 — 나쁜 예 붉은 테, 바른 예 초록 테"""
    c = GRY2 if ok is None else (GRN if ok else RED); f = WHITE if ok is None else (MINT if ok else PINK); o = dict(anim="fade"); o.update(kw)
    return [S(p, x, y, w, h, f, radius=16, stroke=c, sw=3, rd=0, **{k: v for k, v in o.items() if k != "rk"}), T(p, x + 22, y + 8, w - 44, h - 16, t, fs=fs, color=INK, weight=600, valign="middle", lh=1.45, **o)]


def hd(p, y, t, c, **kw):
    o = dict(anim="fade"); o.update(kw)
    return T(p, 136, y, 808, 48, t, fs=30, color=c, weight=900, valign="middle", lh=1.0, **o)


def bar(p, y, name, val, w, c, h=84, **kw):
    """막대 한 줄 — 이름 · 막대 · 값. 막대 길이는 0에서 시작하는 실제 비율"""
    o = dict(anim="fade"); o.update(kw)
    return [T(p, 136, y, 250, h, name, fs=28, color=NAVY, weight=800, valign="middle", lh=1.25, **o), S(p, 396, y + 12, w, h - 24, c, shape="rect", radius=4, rd=0, **dict(o, anim="wipe", dur=0.6)),
            T(p, 396 + w + 16, y, 170, h, val, fs=36, color=c if c == ORG else MUT, weight=900, valign="middle", lh=1.0, **o)]


def row(p, y, a, b, c, h=74, wa=250, f=PALE, rk=1, fs=30, **kw):
    """이름 칸 + 내용 칸 한 줄"""
    o = dict(anim="fade"); o.update(kw)
    return [T(p, 136, y, wa, h, a, fs=fs, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=12, pad=0, lh=1.15, rk=rk, **o), T(p, 146 + wa, y, 798 - wa, h, b, fs=fs, color=INK, weight=700, valign="middle", fill=f, radius=12, pad=16, lh=1.3, rk=rk + 1, **o)]


@D.add
def cover(n, N):
    p = "cv"; els = [T(p, 110, 150, 900, 44, "레퍼런스 · 화면 만들기 · 068 · 2026. 12. 30.", fs=26, color=AMB, weight=700, anim="fade"),
        T(p, 110, 214, 900, 270, "쓴 것을<br>잃지 않기", fs=104, color=WHITE, weight=900, lh=1.2, anim="rise", dur=0.7),
        T(p, 110, 560, 860, 130, "저장됐는지 보여 주고, 앞 판을 남기고,<br>최신본은 한 곳에만 둡니다", fs=32, color="#C9D3E6", weight=500, lh=1.5, anim="fade", delay=0.3),
        T(p, 110, 966, 1000, 44, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=26, color="#C9D3E6", weight=600, anim="fade")]
    F = ["운영계획.hwpx", "운영계획_최종.hwpx", "운영계획_진짜최종.hwpx", "운영계획_최종_수정(2).hwpx"]
    for k, t in enumerate(F):
        els.append(T(p, 1070, 210 + k * 96, 740, 80, t, fs=36, color="#C9D3E6", weight=600, valign="middle", fill="#1A2C4A", radius=12, pad=26, lh=1.0, rd=0, anim="fade", delay=round(0.2 + k * 0.12, 2)))
    els += [T(p, 1070, 628, 740, 64, "어느 것이 맞습니까?", fs=40, color=AMB, weight=900, valign="middle", lh=1.0, rd=0, anim="fade", delay=0.7),
            T(p, 1070, 724, 740, 96, "2027-01-04 드론교육 운영계획 v3.hwpx", fs=35, color=NAVY, weight=800, valign="middle", fill=WHITE, radius=12, pad=26, lh=1.0, rd=0, anim="rise", dur=0.5, delay=0.9), T(p, 1070, 838, 740, 44, "견본(가상)", fs=24, color="#C9D3E6", weight=700, align="right", valign="middle", lh=1.0, rd=0, anim="fade")]
    return D.slide("cover", els, D.dark_bg(), "[말할 내용] 저장을 안 눌러 날린 적, 옛날 파일로 보고한 적이 있는지 손을 들게 한다.\n[함께 볼 것] 파일 이름 짓는 법은 040의 13쪽, 지우기 전에 물을지 말지는 033의 6쪽, 지운 직후의 [되돌리기]는 024의 4쪽.\n" + SRC + "\n" + SCOPE)


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 아홉 가지") + [D.H1(p, "조심하라고 하지 말고, 잃어도 되찾게 만듭니다")]
    G = [("쓰는 동안", NAVY, ["저장됐는지 늘 보이기", "닫기 전에 붙잡기", "꺼져도 되살리기"]), ("고칠 때", ORG, ["앞 판 남기기", "작으면 되돌리기, 크면 앞 판", "바뀐 곳 보여 주기"]), ("함께 쓸 때", GRN, ["최신본은 한 곳에만", "누가 고치는지 적기", "다른 곳에 한 벌 더"])]
    for k, (t, c, li) in enumerate(G):
        x = 110 + k * 573
        els += [D.card(p, x, 244, 553, 620, step=k + 1, anim="rise", dur=0.45), S(p, x, 244, 553, 12, c, shape="rect", radius=0, rd=0, step=k + 1, anim="fade"), T(p, x + 28, 284, 497, 76, t, fs=46, color=c, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", rk=k * 5 + 1)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 392 + j * 150, 497, 126, s, fs=34, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=16, lh=1.35, step=k + 1, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 5 + 2 + j))
    els += last(D.band(p, "실수는 막을 수 없지만, 실수로 잃는 것은 줄일 수 있습니다", 4))
    return D.slide("summary", els, D.light_bg(n), "[말할 내용] 하나만 기억한다면 ‘앞 판 남기기’다.\n[클릭] 1 쓰는 동안, 2 고칠 때, 3 함께 쓸 때, 4 결론 띠.\n[우리 판단] 아홉으로 묶은 것, 제목, 결론 띠.\n" + SRC)


@D.add
def loss(n, N):
    p = "ls"; els = D.chrome(n, N, "얼마나 자주 잃나") + [D.H1(p, "거의 절반이 자료를 잃어 본 적이 있습니다")]
    els += [D.card(p, 110, 244, 840, 630, anim="fade", dur=0.4), T(p, 140, 260, 780, 48, "독일 · 영국 · 미국 1,423명 설문 (2025)", fs=28, color=MUT, weight=700, valign="middle", lh=1.0, anim="fade", rk=1)]
    for k in range(100):
        r, c = divmod(k, 20); els.append(S(p, 142 + c * 39, 330 + r * 50, 30, 38, ORG if k < 46 else GRY2, shape="rect", radius=6, rd=0, anim="fade", delay=round((k % 20) * 0.01, 2)))
    els += [T(p, 140, 604, 300, 130, "46%", fs=110, color=ORG, weight=900, valign="middle", lh=1.0, anim="fade", rk=2), T(p, 460, 604, 460, 130, "한 번 이상<br>자료를 잃음", fs=40, color=NAVY, weight=800, valign="middle", lh=1.3, anim="fade", rk=3), T(p, 140, 762, 780, 90, "칸 하나가 1명, 100명으로 바꿔 그림", fs=27, color=MUT, weight=700, valign="middle", lh=1.3, anim="fade", rk=4)]
    for k, (a, b, c, f) in enumerate([("42%", "잃은 사람 가운데", "따로 둔 한 벌로 되찾음", NAVY), ("그중 절반 넘게", "되찾은 사람 가운데", "그 한 벌이 옛것이거나 빠진 것이 있었음", RED), ("잃어 본 뒤에야", "따로 두기 시작한 가장 큰 까닭", "먼저 겪은 사고", SLT)]):
        y = 244 + k * 212; o = dict(step=k + 1)
        els += [D.card(p, 970, y, 840, 196, anim="rise", dur=0.45, **o), S(p, 970, y, 12, 196, f, shape="rect", radius=0, rd=0, anim="fade", **o), T(p, 1010, y + 16, 780, 40, b, fs=27, color=MUT, weight=700, valign="middle", lh=1.0, anim="fade", rk=10 + k * 3, **o), T(p, 1010, y + 58, 780, 66, a, fs=52, color=f, weight=900, valign="middle", lh=1.0, anim="fade", rk=11 + k * 3, **o), T(p, 1010, y + 130, 780, 52, c, fs=33, color=NAVY, weight=700, valign="middle", lh=1.0, anim="fade", rk=12 + k * 3, **o)]
    els += last(D.band(p, "겪고 나서 만들면 늦습니다. 오늘 한 가지만 켜 둡니다", 4))
    return D.slide("loss", els, D.light_bg(n), "[말할 내용] 숫자를 띄우기 전에 잃어 본 사람이 몇인지 손을 들게 하고 견준다.\n[클릭] 처음 46%, 1 되찾은 비율, 2 그 한 벌의 상태, 3 언제 시작했나, 4 결론 띠.\n"
        "[사실 · 초록] Wunder 외(2025) — 나이와 성별이 거의 대표가 되게 뽑은 세 나라 1,423명. 656명(46%)이 자료를 잃은 적이 있었다. 656명 가운데 42%가 따로 둔 한 벌로 되찾았고, 그렇게 되찾은 사람의 절반 넘게는 그 한 벌이 오래됐거나 모자랐다. 86%는 기기 하나라도 따로 두고 있었고, 그렇게 한 가장 중요한 계기는 앞서 잃어 본 경험이었다.\n"
        "[읽는 법] 개인이 쓰는 기기의 설문이다. 스스로 떠올려 답한 것이며 직장 문서가 아니다. 우리나라는 들어 있지 않다.\n[우리 판단] 결론 띠.\n" + SRC)


@D.add
def states(n, N):
    p = "st"; els = D.chrome(n, N, "저장 상태 네 가지") + [D.H1(p, "저장됐는지는 묻기 전에 늘 보여 줍니다")] + mock(p, "견본(가상) — 문서 이름 바로 옆에 붙는 작은 글")
    R = [("고치는 중", "아직 저장 안 됨", ORG, "저장 단추가 눌린다"), ("저장하는 중", "저장하고 있음", SLT, "다시 눌리지 않는다"), ("저장됨", "14:20에 저장됨", GRN, "시각이 남는다"), ("저장 못 함", "저장하지 못함 · 다시 하기", RED, "사라지지 않는다")]
    for k, (a, b, c, d) in enumerate(R):
        y = 312 + k * 136; o = dict(step=0 if k < 3 else 1, delay=round(k * 0.1, 2) if k < 3 else 0, anim="fade")
        els += [S(p, 136, y, 808, 122, WHITE, radius=14, stroke=c, sw=3, rd=0, **o), S(p, 160, y + 24, 22, 22, c, shape="ellipse", radius=0, rd=0, **o), T(p, 198, y + 10, 720, 52, "운영계획 v3 &nbsp;<b>" + b + "</b>", fs=32, color=INK, weight=600, valign="middle", lh=1.0, rk=k * 3 + 1, **o), T(p, 198, y + 66, 720, 44, a + " — " + d, fs=27, color=MUT, weight=700, valign="middle", lh=1.0, rk=k * 3 + 2, **o)]
    els += panel(p, "오래 쓰는 화면, 여럿이 고치는 화면. 저장이 저절로 되더라도 보여 줍니다", "실패했는데도 ‘저장됨’을 그대로 둘 때. 한 화면에 저절로 저장되는 칸과 눌러야 저장되는 칸을 섞을 때", "이 화면의 문서 이름 옆에 저장 상태를 넣어 줘. 고치는 중, 저장하는 중, 저장된 시각, 저장 못 함 네 가지로. 실패하면 다시 하기 단추를 두고 없애지 마")
    els += last(D.band(p, "‘저장됨’만 적지 말고 ‘14:20에 저장됨’으로 적습니다", 3))
    return D.slide("states", els, D.light_bg(n), "[말할 내용] 저장 단추를 불안해서 세 번 누르는 까닭은 화면이 답을 안 해 주기 때문이다.\n[클릭] 처음 세 상태, 1 저장 못 함과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[검색 요약] Primer(깃허브의 디자인 안내) — 저절로 저장되는 칸과 눌러야 저장되는 칸을 한 양식에 섞지 않는다. Grafana 디자인 안내 — 자동 저장은 영향이 작은 곳에만 쓰고, 저장됐음을 알려 준다. 두 원문은 열지 못했다.\n"
        "[우리 판단] 네 상태로 나눈 것과 문구, 시각을 붙이는 것, 결론 띠. 시각이 있으면 더 믿는지 잰 연구는 찾지 못했다.\n[함께 볼 것] 잠깐 떴다 사라지는 ‘저장했습니다’는 024의 6쪽. 이 장은 사라지지 않는 표시다.\n" + SRC)


@D.add
def leave(n, N):
    p = "lv"; els = D.chrome(n, N, "닫기 전에 붙잡기") + [D.H1(p, "저장하지 않고 닫을 때만 한 번 붙잡습니다")] + mock(p, "견본(가상) — 닫기를 눌렀을 때")
    def dlg(y, h, t, b, c, **kw):
        o = dict(anim="fade"); o.update(kw); rk = o.pop("rk")
        e = [S(p, 176, y, 728, h, WHITE, radius=16, stroke=c, sw=3, rd=0, **o), T(p, 204, y + 12, 672, h - 104, t, fs=30, color=INK, weight=600, valign="middle", lh=1.45, rk=rk, **o)]
        w = (672 - 12 * (len(b) - 1)) // len(b)
        for k, (s, f, k2) in enumerate(b): e.append(T(p, 204 + k * (w + 12), y + h - 82, w, 62, s, fs=28, color=k2, weight=800, align="center", valign="middle", fill=f, radius=10, pad=0, lh=1.0, rk=rk + 1 + k, **o))
        return e
    els += [hd(p, 306, "× 무엇을 잃는지 모른다", RED, rk=1)] + dlg(362, 182, "정말 나가시겠습니까?", [("예", GRY2, INK), ("아니요", GRY2, INK)], RED, rk=2)
    els += [hd(p, 566, "○ 잃는 것과 할 일을 말한다", GRN, step=1, rk=6)] + dlg(622, 228, "<b>14:20 뒤에 고친 내용이 저장되지 않았습니다.</b><br>운영계획 v3 — 표 1개, 글 6줄", [("저장하고 닫기", ORG, WHITE), ("계속 쓰기", GRY2, INK), ("버리고 닫기", WHITE, RED)], GRN, step=1, rk=7)
    els += panel(p, "저장 안 된 내용이 있을 때만. 고친 것이 없으면 묻지 않고 닫습니다", "닫을 때마다 물을 때. 몇 번이면 읽지 않고 ‘예’를 누릅니다", "저장 안 된 채 닫거나 새로 고칠 때만 묻는 창을 만들어 줘. 언제부터 저장이 안 됐는지, 무엇을 고쳤는지 적고, 단추에는 예 · 아니요 대신 할 일을 써 줘")
    els += last(D.band(p, "가장 좋은 것은 묻지 않고 임시로 담아 두는 것입니다", 3))
    return D.slide("leave", els, D.light_bg(n), "[말할 내용] ‘예’를 누르면 저장된다는 뜻인지 나간다는 뜻인지 물어본다.\n[클릭] 처음 나쁜 창, 1 고친 창과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] 닐슨 노먼 그룹(확인 창) — 사람이 만든 것을 없애는 일처럼 결과가 큰 때에만 묻는다. 날마다 하는 일에 물으면 주의를 기울이지 않게 된다. ‘정말 하시겠습니까’ 대신 무슨 일이 생기는지 구체적으로 적는다. 되돌리기도 함께 두라고 한다.\n"
        "[사실 — 원문] 닐슨 노먼 그룹(되돌아갈 수 있게) — 쓰던 글을 취소할 때 지울지 임시로 둘지 고르게 하는 화면을 좋은 예로 든다.\n"
        "[우리 판단] 견본 문구와 결론 띠. 휴대폰에서 단추 셋은 세로로 쌓는다.\n[함께 볼 것] 물을지 말지 고르는 표는 033의 6쪽.\n" + SRC)


@D.add
def revive(n, N):
    p = "rv"; els = D.chrome(n, N, "꺼져도 되살리기") + [D.H1(p, "갑자기 꺼져도 다시 열면 그대로 있게 합니다")] + mock(p, "견본(가상) — 저장 전에 새로 고친 뒤")
    for k, (a, b, c) in enumerate([("14:20", "저장", GRN), ("14:20~14:52", "명단 38명 넣음", ORG), ("14:52", "창이 꺼짐", RED)]):
        x = 136 + k * 273; els += [T(p, x, 312, 261, 60, a, fs=30, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=12, pad=0, lh=1.0, anim="fade", delay=round(k * 0.12, 2), rk=k * 2 + 1), T(p, x, 380, 261, 64, b, fs=30, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.0, anim="fade", delay=round(k * 0.12, 2), rk=k * 2 + 2)]
    o = dict(step=1, anim="fade")
    els += [T(p, 136, 468, 808, 46, "다시 열면", fs=30, color=GRN, weight=900, valign="middle", lh=1.0, rk=8, **o), S(p, 136, 522, 808, 326, WHITE, radius=16, stroke=GRN, sw=3, rd=0, **o), T(p, 166, 538, 748, 60, "저장하지 않은 내용이 남아 있습니다", fs=36, color=NAVY, weight=900, valign="middle", lh=1.0, rk=9, **o),
            T(p, 166, 604, 748, 108, "14:51까지 쓴 것 · 명단 38명<br>이 컴퓨터에만 있습니다. 아직 저장된 것이 아닙니다.", fs=29, color=INK, weight=600, valign="middle", lh=1.5, rk=10, **o)]
    for k, (t, f, c) in enumerate([("되살리기", ORG, WHITE), ("견주어 보기", GRY2, INK), ("버리기", WHITE, RED)]): els.append(T(p, 166 + k * 253, 742, 241, 76, t, fs=31, color=c, weight=800, align="center", valign="middle", fill=f, radius=12, pad=0, lh=1.0, rk=11 + k, **o))
    els += panel(p, "한 번에 많이 넣는 화면. 명단 올리기, 긴 글쓰기, 신청서", "그 사이 다른 사람이 저장했는데 묻지 않고 덮을 때. 여럿이 쓰는 컴퓨터에 개인정보를 남길 때", "이 화면에 저장 전 임시 보관을 넣어 줘. 다시 열면 언제까지 쓴 것인지 보여 주고 되살릴지 묻게 해 줘. 그 사이 다른 저장이 있으면 견주어 보게 해 줘")
    els += last(D.band(p, "임시로 담은 것은 저장이 아닙니다. 되살린 뒤 꼭 저장합니다", 3))
    return D.slide("revive", els, D.light_bg(n), "[말할 내용] 32분 동안 넣은 명단이 사라졌다고 생각해 보게 한다.\n[클릭] 처음 시간 줄, 1 다시 열었을 때와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[우리 자료] ICTC BOARD 는 2026. 12. 30.부터 저장 전에 넣은 명단 · 일정을 그 기기에 암호화해 담아 두고, 다시 열면 되살린다. 그 사이 다른 저장이 있으면 묻는다. 올리기 전의 도면 · 사진은 담지 않는다.\n"
        "[사실 — 원문] 닐슨 노먼 그룹(되돌아갈 수 있게) — 뒤로 갔다가 시간 초과 안내가 뜨며 쓴 것을 잃는 양식을 나쁜 예로 든다.\n[우리 판단] 견본과 결론 띠. 임시 보관은 그 기기 그 브라우저에만 남으므로 다른 기기에서는 안 보인다.\n" + SRC)


@D.add
def versions(n, N):
    p = "vs"; els = D.chrome(n, N, "앞 판 남기기") + [D.H1(p, "덮어쓰지 않고, 앞 판을 때로 묶어 남깁니다")] + mock(p, "견본(가상) — 운영계획의 판 목록")
    G = [("오늘", [("v5", "14:20 · 예산 표 고침", True)]), ("어제", [("v4", "17:40 · 팀장님 말씀 반영", False), ("v3", "10:05 · 일정 바꿈", False)]), ("지난주", [("v2", "12. 23. · 안전관리 더함", False), ("v1", "12. 21. · 처음 씀", False)])]
    y = 306; rk = 1; k = 0
    for g, li in G:
        els.append(T(p, 136, y, 808, 40, g, fs=27, color=MUT, weight=800, valign="middle", lh=1.0, anim="fade", rk=rk)); rk += 1; y += 44
        for v, t, now in li:
            o = dict(anim="fade", delay=round(k * 0.07, 2)); k += 1
            els += [T(p, 136, y, 92, 68, v, fs=32, color=WHITE, weight=900, align="center", valign="middle", fill=ORG if now else SLT, radius=12, pad=0, lh=1.0, rk=rk, **o), T(p, 238, y, 706, 68, t + (" &nbsp;<b>지금 판</b>" if now else ""), fs=30, color=INK, weight=700, valign="middle", fill=SOFT if now else PALE, radius=12, pad=16, lh=1.0, rk=rk + 1, **o)]; rk += 2; y += 76
        y += 6
    els += panel(p, "결재 전에 여러 번 고치는 문서. 판마다 무엇을 고쳤는지 한 줄을 붙입니다", "글자 하나 고칠 때마다 판을 올릴 때. 남에게 준 때와 크게 바뀐 때만 올립니다", "이 문서를 덮어쓰지 말고 새 판으로 저장해 줘. 판마다 날짜와 고친 까닭 한 줄을 적고, 오늘 · 어제 · 지난주로 묶어 보여 줘. 지금 판에는 표시를 해 줘")
    els += last(D.band(p, "‘왜 고쳤는지’ 한 줄이 있어야 앞 판을 찾을 수 있습니다", 3))
    return D.slide("versions", els, D.light_bg(n), "[말할 내용] ‘지난번 표가 더 나았는데’라는 말을 들었을 때 몇 분 만에 꺼낼 수 있는지 묻는다.\n[클릭] 처음 판 목록, 1 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] JasonSmith(2006, 뉴질랜드 캔터베리대 학위논문) — 웹 방문 기록 목록 네 가지를 견주니, 때가 아닌 기준으로 나눈 것이 가장 느렸고 사람들은 때로 묶은 목록을 가장 좋아했다. 문서 판 목록을 직접 잰 것은 아니다.\n"
        "[사실 · 초록] Kuttal 외(2014) — 프로그램을 배우지 않은 사람이 쓰는 도구에 판 기록을 저절로 남기게 했더니, 만들고 잘못을 찾는 데 도움이 된다는 증거가 나왔다.\n"
        "[우리 판단] 판을 올리는 때, 한 줄 설명, 결론 띠. 우리 문서는 이미 ‘○○ v2’로 새 판을 만들고 앞 판을 그대로 둔다.\n" + SRC)


@D.add
def which(n, N):
    p = "wh"; els = D.chrome(n, N, "되돌리기와 앞 판") + [D.H1(p, "작은 실수는 되돌리고, 큰 실수는 앞 판을 엽니다")] + mock(p, "실수를 바로잡을 때 더 나았던 길 (2006년 실험)")
    els += table(p, 136, 306, [208, 300, 300], [66, 132, 132], [["", "글", "그림"], ["작은<br>실수", "그냥 고쳐 쓰기", "되돌리기"], ["복잡한<br>실수", ("앞 판을 보고<br>돌아가기", MINT, GRN), ("앞 판을 보고<br>돌아가기", MINT, GRN)]], fs=31, rd=1)
    for k, e in enumerate(els[-9:]): e["rk"] = k + 1
    for k, (a, b, c) in enumerate([("Ctrl + Z", "방금 한 것 하나 물리기", NAVY), ("Ctrl + Y", "한글에서는 줄이 지워질 수 있음", RED), ("앞 판 열기", "한참 전으로 돌아가기", GRN)]): els += row(p, 660 + k * 66, a, b, c, h=58, rk=20 + k * 2, step=1, delay=round(k * 0.08, 2))
    els += panel(p, "표를 통째로 바꿨거나, 여러 사람이 고친 뒤에 틀린 것을 알았을 때", "앞 판으로 돌아가며 지금 판을 버릴 때. 지금 것도 먼저 한 판으로 남깁니다", "이 문서의 v4와 v5를 견주어, v4의 예산 표만 v5로 옮겨 줘. 나머지는 v5 그대로 두고 새 판 v6으로 저장해 줘. 바뀐 곳은 목록으로 보여 줘")
    els += last(D.band(p, "되돌리기는 창을 닫으면 대개 사라집니다. 앞 판은 남습니다", 3))
    return D.slide("which", els, D.light_bg(n), "[말할 내용] Ctrl + Z 를 서른 번 누른 적이 있다면 그때는 앞 판을 여는 편이 빨랐다.\n[클릭] 처음 표, 1 쓰는 법과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] JasonSmith(2006) — 글 편집기에서 작고 단순한 잘못은 되돌리기보다 그대로 고쳐 쓰는 쪽이 나았다. 그림 편집기에서는 단순한 잘못에 되돌리기가 가장 빨랐다. 복잡한 잘못은 둘 다 앞 판들을 눈으로 보며 고르는 화면이 나았다. 초록에 몇 초인지는 없다.\n"
        "[사실 — 원문] 닐슨 노먼 그룹 — 여러 번 이어 되돌리기와 다시 하기를 함께 두고, 글쇠뿐 아니라 눈에 보이는 단추로도 둔다.\n"
        "[확인 필요] 한글 · 엑셀이 창을 닫은 뒤에도 되돌리기를 남기는지는 판마다 다를 수 있어 ‘대개’라고 적었다. Ctrl + Y 는 마이크로소프트 안내에서는 다시 하기인데, 한글 단축키를 정리한 카페 글에는 한 줄 지우기로 나온다. 한컴 공식 안내는 찾지 못했으니 빈 문서에서 먼저 눌러 본다.\n[우리 판단] 결론 띠와 시킬 말.\n" + SRC)


@D.add
def diff(n, N):
    p = "df"; els = D.chrome(n, N, "바뀐 곳 보여 주기") + [D.H1(p, "고친 문서는 바뀐 곳만 따로 보여 줍니다")] + mock(p, "견본(가상) — v4에서 v5로 바뀐 세 곳")
    els += table(p, 136, 306, [170, 319, 319], [62, 100, 100, 100], [["", "앞 판 v4", "지금 판 v5"], ["교육 날", ("1. 20.(수)", PINK, RED), ("1. 27.(수)", MINT, GRN)], ["인원", ("20명", PINK, RED), ("16명", MINT, GRN)], ["장소", ("없음", PINK, RED), ("드론교육장", MINT, GRN)]], fs=32, rd=1)
    for k, e in enumerate(els[-12:]): e["rk"] = k + 1
    o = dict(step=1, anim="fade")
    els += [T(p, 136, 686, 808, 44, "보낼 때 붙이는 말", fs=29, color=NAVY, weight=900, valign="middle", lh=1.0, rk=20, **o)] + msg(p, 136, 734, 808, 118, "v5입니다. <b>세 곳만 바뀌었습니다</b> — 날짜, 인원, 장소. 나머지는 보신 그대로입니다.", True, 30, step=1, rk=21)
    els += panel(p, "이미 한 번 본 사람에게 다시 보일 때. 결재를 다시 올릴 때", "‘일부 수정했습니다’만 적을 때. 받은 사람이 처음부터 다시 읽습니다", "두 판을 견주어 바뀐 곳만 표로 만들어 줘. 앞 판과 지금 판을 나란히 놓고, 날짜 · 숫자 · 이름을 맨 위에 둬 줘. 띄어쓰기만 고친 것은 개수로만 알려 줘")
    els += last(D.band(p, "‘어디가 바뀌었나’부터 적어 처음부터 다시 읽지 않게 합니다", 3))
    return D.slide("diff", els, D.light_bg(n), "[말할 내용] 같은 보고서를 세 번째 받았을 때 처음부터 읽었는지 물어본다.\n[클릭] 처음 견준 표, 1 붙이는 말과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[확인 필요] 바뀐 곳을 따로 보여 주면 읽는 시간이 얼마나 주는지 잰 연구는 이번에 찾지 못했다.\n[우리 자료] DOC MASTER 의 판 비교는 글만 견준다. 서식과 그림이 바뀐 것은 나오지 않는다.\n"
        "[우리 판단] 이 장 전체. 날짜는 2027년 달력과 맞췄다(1. 20. 수, 1. 27. 수).\n[함께 볼 것] 바뀐 일정을 알리는 법은 044의 12쪽.\n" + SRC)


@D.add
def shared(n, N):
    p = "sh"; els = D.chrome(n, N, "공용 폴더") + [D.H1(p, "공용 폴더의 파일은 내 폴더보다 더 못 찾습니다")] + mock(p, "내가 함께 쓰는 파일을 못 찾은 비율 — 275명 · 860개")
    u = 19
    for k, (a, v, c) in enumerate([("공용 폴더에<br>모아 둔 것", 22, ORG), ("받아서 내가<br>넣어 둔 것", 13, BLU2)]): els += bar(p, 318 + k * 126, a, "%d%%" % v, v * u, c, h=108, delay=round(k * 0.1, 2), rk=k * 2 + 1)
    els += [T(p, 136, 584, 808, 50, "남이 만든 폴더라 어디 있는지 모르기 때문으로 봄", fs=28, color=MUT, weight=700, align="center", valign="middle", lh=1.0, anim="fade", rk=6)]
    for k, (a, b) in enumerate([("얕게", "세 번 안에 닿게"), ("맨 위에", "‘먼저 볼 것’ 한 장"), ("보낼 때", "파일 말고 자리를")]):
        x = 136 + k * 273; o = dict(step=1, delay=round(k * 0.08, 2), anim="fade")
        els += [T(p, x, 660, 261, 62, a, fs=32, color=WHITE, weight=900, align="center", valign="middle", fill=GRN, radius=12, pad=0, lh=1.0, rk=10 + k * 2, **o), T(p, x, 730, 261, 118, b, fs=31, color=GRN, weight=900, align="center", valign="middle", fill=MINT, radius=12, pad=10, lh=1.3, rk=11 + k * 2, **o)]
    els += panel(p, "여럿이 같은 파일을 고치는 일. 폴더는 쓰는 사람들이 함께 정합니다", "한 사람이 만든 복잡한 폴더에 모두 넣으라고 할 때. 같은 파일을 메일로도 보낼 때는 최신본이 둘이 됩니다", "이 폴더 목록을 세 단계 안으로 다시 짜 줘. 업무 이름으로 나누고, 맨 위에 ‘먼저 볼 것’ 한 장을 써 줘. 지금 판이 어느 것인지와 앞 판 두는 곳을 적어 줘")
    els += last(D.band(p, "최신본은 한 곳에만 두고, 그 자리를 알려 줍니다", 3))
    return D.slide("shared", els, D.light_bg(n), "[말할 내용] ‘공용 폴더에 있어요’라는 답을 듣고 못 찾은 적이 있는지 묻는다.\n[클릭] 처음 두 막대, 1 할 것 셋과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Bergman 외(2014) — 275명에게 자기가 함께 쓰는 파일 860개를 찾게 했다. 공용 저장소에 둔 것은 22%, 나눠 받아 스스로 넣어 둔 것은 13%를 못 찾았다. 스스로 만든 폴더에서는 남이 만든 폴더보다 못 찾는 비율이 5분의 1도 안 됐다. 막대는 0에서 시작한다.\n"
        "[사실 · 초록] Bergman 외(2019, 289명 · 1,557개) — 파일이 많을수록, 판이 여럿일수록, 함께 쓰는 사람이 많을수록, 폴더가 깊을수록, 연 지 오래될수록 찾기 어려웠다.\n"
        "[사실 · 초록] Bergman 외(2010, 296명) — 혼자 쓰는 파일은 평균 2.86단계에서 꺼냈고 94%를 찾았다.\n"
        "[읽는 법] 그렇다고 공용 폴더를 없애자는 말이 아니다. 나눠 가지면 최신본이 여럿이 된다. ‘세 번 안에’는 2.86단계를 보고 우리가 정한 눈금이다.\n[우리 판단] 할 것 셋과 결론 띠.\n" + SRC)


@D.add
def owner(n, N):
    p = "ow"; els = D.chrome(n, N, "누가 고치는지") + [D.H1(p, "함께 쓰는 파일에는 주인과 상태를 적습니다")] + mock(p, "견본(가상) — 공용 폴더 맨 위에 두는 표")
    els += table(p, 136, 306, [300, 168, 340], [62, 92, 92, 92], [["문서", "주인", "지금 상태"], ["운영계획 v5", "○○○", ("고치는 중 · 오늘 17시", SOFT, ORG)], ["안전관리 v2", "○○○", ("봐 주세요", MINT, GRN)], ["예산표 v3", "○○○", ("끝남 · 고치지 않음", PALE, SLT)]], fs=29, rd=1)
    for k, e in enumerate(els[-12:]): e["rk"] = k + 1
    els += [T(p, 136, 662, 808, 44, "함께 쓸 때 자꾸 어긋나는 네 가지 (33명 면담, 2026)", fs=27, color=MUT, weight=800, valign="middle", lh=1.0, step=1, anim="fade", rk=20)]
    for k, t in enumerate(["어디 두고<br>누구 것인지", "어느 판이<br>맞는지", "이름만 보고<br>알 수 없음", "끝났는지<br>모름"]): els.append(T(p, 136 + k * 204, 714, 196, 134, t, fs=29, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=12, pad=6, lh=1.35, step=1, anim="fade", delay=round(k * 0.08, 2), rk=21 + k))
    els += panel(p, "둘 넘게 같은 문서를 고칠 때. 고치기 전에 상태부터 바꿉니다", "누가 몇 분 일했는지까지 보이게 할 때. 감시로 느낍니다", "공용 폴더 맨 위에 둘 상태 표를 만들어 줘. 문서, 주인, 지금 상태, 언제까지 네 칸으로. 상태는 고치는 중 · 봐 주세요 · 끝남 세 가지만 써 줘")
    els += last(D.band(p, "주인은 한 사람입니다. 모두의 파일은 아무도 안 고칩니다", 3))
    return D.slide("owner", els, D.light_bg(n), "[말할 내용] 같은 문서를 둘이 따로 고쳐서 합치느라 애먹은 일을 떠올리게 한다.\n[클릭] 처음 상태 표, 1 어긋나는 네 가지와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Seo 외(2026, 서울대 등) — 33명 면담에서 함께 파일을 쓸 때 되풀이되는 어긋남 넷을 찾았다. 자리와 주인이 뚜렷하지 않음, 판 관리가 번거로움, 파일 정보를 알아볼 수 없음, 상태 표시가 없음. 이어 12명에게 도움 화면을 보이니 주인이 분명해지고 진행이 보여 좋다고 했지만, 감시받는 느낌과 눈치를 걱정했다.\n"
        "[우리 판단] 표의 칸과 상태 셋, 결론 띠(‘아무도 안 고칩니다’는 말버릇이지 잰 결과가 아니다). 공개된 곳에 두는 표에는 이름 대신 맡은 일을 적는다.\n" + SRC)


@D.add
def spare(n, N):
    p = "sp"; els = D.chrome(n, N, "다른 곳에 한 벌") + [D.H1(p, "따로 둔 한 벌은 열어 봐야 믿을 수 있습니다")] + mock(p, "견본(가상) — 드론교육 자료를 두는 곳")
    for k, (a, b, c, f) in enumerate([("지금 쓰는 곳", "업무 컴퓨터", "오늘 14:20", NAVY), ("다른 곳", "공용 폴더", "오늘 14:20", GRN), ("떨어진 곳", "외장 저장장치", "석 달 전", RED)]):
        x = 136 + k * 273; o = dict(anim="fade", delay=round(k * 0.12, 2))
        els += [T(p, x, 312, 261, 60, a, fs=29, color=WHITE, weight=900, align="center", valign="middle", fill=f, radius=12, pad=0, lh=1.0, rk=k * 3 + 1, **o), T(p, x, 380, 261, 88, b, fs=31, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.2, rk=k * 3 + 2, **o), T(p, x, 476, 261, 70, c, fs=34, color=f, weight=900, align="center", valign="middle", lh=1.0, rk=k * 3 + 3, **o)]
    els += [T(p, 136, 562, 808, 50, "세 번째는 있어도 없는 것과 비슷합니다", fs=30, color=RED, weight=800, align="center", valign="middle", lh=1.0, anim="fade", rk=12)]
    for k, (a, b) in enumerate([("한 달에 한 번", "날짜를 보고 새로 담기"), ("아무거나 하나", "실제로 열어 보기"), ("큰일 앞두고", "교육 · 평가 전날 한 번 더")]): els += row(p, 632 + k * 74, a, b, GRN, h=66, f=MINT, rk=14 + k * 2, step=1, delay=round(k * 0.08, 2))
    els += panel(p, "다시 만들 수 없는 것. 교육 사진, 명단, 결재 끝난 문서", "개인정보가 든 파일을 잠그지 않은 휴대 저장장치에 담을 때. 우리 기관의 보안 규정을 먼저 봅니다", "이 폴더에서 다시 만들 수 없는 파일을 골라 목록으로 만들어 줘. 마지막으로 고친 날과 크기를 적고, 개인정보가 든 것은 따로 표시해 줘")
    els += last(D.band(p, "가지고 있는 것보다 ‘언제 것인지’가 더 중요합니다", 3))
    return D.slide("spare", els, D.light_bg(n), "[말할 내용] 따로 둔 한 벌이 있는 사람에게 그것이 며칠 것인지 물어본다.\n[클릭] 처음 세 곳, 1 할 일 셋과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Wunder 외(2025) — 따로 둔 한 벌로 되찾은 사람 가운데 절반 넘게는 그것이 오래됐거나 모자랐다. 그런 사람과 한 벌이 없던 사람이 특히 큰 스트레스를 겪었다.\n"
        "[우리 판단] 세 곳, 한 달, 할 일 셋, 결론 띠. 우리 기관의 보관 · 휴대 저장장치 규정은 확인하지 않았다. 확인할 곳은 정보보안 담당 부서다.\n[주의] 저절로 맞춰지는 폴더(동기화)는 한쪽에서 지우면 다른 쪽도 지워질 수 있어 따로 둔 한 벌로 세지 않는다.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "우리가 쓰는 세 곳에서 오늘 할 일입니다")]
    M = [("한글 문서", NAVY, ["환경 설정에서 자동 저장 켜기", "고칠 때는 새 판 v2, v3", "보낼 때 바뀐 곳 세 줄"], "메뉴 이름은 판마다 다름 — 확인 필요"), ("TAESTEP", ORG, ["문서는 판으로 쌓인다", "센터 명단은 임시로 담아 둔다", "그래도 끝에는 [저장]"], "임시로 담은 것은 그 기기에만 있음"), ("단톡방 파일", GRN, ["파일 말고 자리를 보낸다", "이름에 날짜와 v를 넣는다", "최신본은 한 사람만 올린다"], "결재 · 개인정보 파일은 올리지 않음")]
    for k, (t, c, li, foot) in enumerate(M):
        x = 110 + k * 573; o = dict(step=k + 1)
        els += [D.card(p, x, 244, 553, 630, anim="rise", dur=0.45, **o), T(p, x, 244, 553, 84, t, fs=40, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=16, pad=0, lh=1.0, anim="fade", rk=k * 6 + 1, **o)]
        for j, s in enumerate(li): els.append(T(p, x + 24, 352 + j * 134, 505, 118, s, fs=33, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=14, lh=1.3, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 6 + 2 + j, **o))
        els.append(T(p, x + 24, 764, 505, 92, foot, fs=27, color=c, weight=700, align="center", valign="middle", lh=1.35, anim="fade", rk=k * 6 + 5, **o))
    els += last(D.band(p, "하나만 한다면 — 다음 문서부터 덮어쓰지 말고 v2로 저장합니다", 4))
    return D.slide("ours", els, D.light_bg(n), "[말할 내용] 세 칸 가운데 자기가 가장 많이 잃는 곳 하나만 고르게 한다.\n[클릭] 1 한글 문서, 2 TAESTEP, 3 단톡방 파일, 4 결론 띠.\n"
        "[우리 자료] DOC MASTER 는 문서를 덮어쓰지 않고 판으로 쌓는다. ICTC BOARD 는 저장 전에 넣은 명단 · 일정을 그 기기에 임시로 담는다. INDOOR MAP 은 기록이 열 개 쌓일 때마다 백업을 알린다. 다른 화면도 모두 임시로 담는 것은 아니다.\n"
        "[검색 요약 · 확인 필요] 한글의 자동 저장은 [도구 → 환경 설정]에 있다는 글과 [파일 → 환경 설정]에 있다는 글이 엇갈렸다. 모두 블로그 글이고 한컴 공식 안내는 찾지 못했다. 쓰는 컴퓨터에서 직접 확인한다.\n"
        "[Claude 에게 시킬 말] ‘내가 쓰는 한글 화면을 찍어 보낼게. 자동 저장 설정이 어디 있는지 누를 곳을 차례로 알려 줘.’\n[우리 판단] 세 칸의 할 일과 결론 띠. 업무망에서는 자리(주소)를 보내도 밖에서 안 열릴 수 있다.\n" + SRC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "쓴 것을 잃게 만드는 여섯 가지입니다")]
    xs = [("‘최종’ 파일이 셋", "어느 것이 맞는지 모른다", "날짜와 v로"), ("같은 이름에 덮어쓰기", "앞의 것을 못 꺼낸다", "새 판으로 저장"), ("실패했는데 ‘저장됨’", "믿고 닫았다가 잃는다", "못 했다고 보여 주기"), ("닫을 때마다 묻기", "안 읽고 ‘예’를 누른다", "고친 것이 있을 때만"), ("둘이 따로 고치기", "합치다가 빠뜨린다", "주인 한 사람 정하기"), ("한 곳에만 두기", "고장 나면 끝이다", "다른 곳에 한 벌 더")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=30, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "오늘 할 일 — 바탕 화면에서 ‘최종’이 붙은 파일을 찾아 이름을 고칩니다", 3))
    return D.slide("donts", els, D.light_bg(n), "[말할 내용] 자기 바탕 화면에 ‘최종’이 몇 개 있는지 세어 보게 한다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[Claude 에게 시킬 말 — 점검] ‘이 파일 목록을 봐 줘. 같은 문서의 판끼리 묶고, 어느 것이 지금 판으로 보이는지와 그 까닭을 적어 줘. 지우지는 말고 새 이름만 제안해 줘.’\n"
        "[우리 판단] 여섯 가지와 까닭 모두. 닫을 때마다 묻기는 5쪽의 닐슨 노먼 그룹 안내와, 한 곳에만 두기는 3쪽의 설문과 이어진다.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문을 읽은 것과 우리가 정한 것을 나눕니다")]
    rows = [("원문 읽음", "닐슨 노먼 그룹 「스스로 되돌아갈 수 있게」 — 되돌리기를 눈에 보이게<br>닐슨 노먼 그룹 「확인 창」 — 결과가 큰 때에만, 구체적으로", NAVY), ("연구 초록만", "자료를 잃은 경험(2025, 1,423명) · 함께 쓰는 파일(2026, 33명)<br>파일 찾기(2010 · 2014 · 2019) · 앞 판과 되돌리기(2006) · 판 기록(2014)", "#33527F"),
            ("검색 요약", "Primer · Grafana 디자인 안내 — 저장 방식을 한 양식에 섞지 않기<br>한글 자동 저장 메뉴 — 블로그 글끼리 엇갈림, 한컴 공식 안내는 못 찾음", "#7C8AA3"), ("우리가 정한 것", "저장 상태 네 가지, 판 올리는 때, 상태 표, 세 곳에 두기, 견본 문구<br>견본의 파일 · 사람 · 시각은 모두 가상", GRN)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158; els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 390, y + 14, 1400, 114, d, fs=28, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 30. — 한글 문서와 공공기관에서 잰 연구는 찾지 못했습니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[원문 주소] nngroup.com/articles/user-control-and-freedom · nngroup.com/articles/confirmation-dialog.\n"
        "[초록 주소] doi.org/10.1145/3706598.3714202 · doi.org/10.1145/3772318.3791744 · doi.org/10.1002/asi.23147 · doi.org/10.1108/ajim-05-2019-0120 · doi.org/10.1002/asi.21415 · hdl.handle.net/10092/1095 · doi.org/10.1145/2560016.\n"
        "[검색 요약 주소] primer.style/ui-patterns/saving · grafana.com/developers/saga/patterns/save.\n[다음에 볼 것] 쓰시는 한글의 환경 설정 화면을 받으면 누를 곳을 표시한 사용법 한 장(067의 틀)으로 만들기.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
