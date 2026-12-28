#!/usr/bin/env python3
# 레퍼런스 043 · 설문 문항 쓰기 — 2026-12-28 (UI · UX 레퍼런스 교안 16회차 · 갈래 U2 3편, 사용자 지정)
# 원문 읽음(2026-12-28): 닐슨 노먼 그룹 「Writing Good Survey Questions」 「Rating Scales in UX Research」 「Open-Ended vs. Closed Questions」 「28 Tips for Creating Great Qualitative Surveys」 「Keep Online Surveys Short」.
# 초록만: Alliger 외(1997, 교육 평가 기준 메타분석 34편) · Saris 외(2010, 동의형과 내용형 비교) · Revilla 외(2014, 동의형 5칸). 검색 요약: 퓨리서치 설문 안내 · 유고브 실험.
# 우리 자료: 교안 「2027년도 드론교육훈련 운영계획(안)」 6 · 7 · 19쪽(설문 점수 · 주관식 의견). 그 교안은 고치지 않는다.
# 겹침 대조: 칸 배치 · 부품은 027, 동의 받기는 042, 강의 중 퀴즈는 038, 그래프 고르기는 007 · 013.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("043", "레퍼런스 043 · 설문 문항 쓰기 — 점수가 높아도 고칠 점이 드러나게 묻는 법",
         "쓰임 먼저 · 한 번에 하나 · 이끄는 말 빼기 · 정도를 묻기 · 보기와 점수 칸 · 쓸모 묻기 · 글로 받기 · 차례와 수 · 이름 안 받기 · 결과 읽기", "레퍼런스 043 · 설문 문항 쓰기",
         name="화면 만들기 — 교육 설문 문항 쓰기 (043)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; DK = "#13264A"; AMB = "#FFB37A"; BLU = "#8FA3C2"
SRC = "[출처] 원문 읽음(2026-12-28): 닐슨 노먼 그룹 설문 글 5건. 초록만: Alliger 외(1997) · Saris 외(2010) · Revilla 외(2014). 검색 요약: 퓨리서치 · 유고브. 우리 자료: 「2027년도 드론교육훈련 운영계획(안)」 교안 6 · 7 · 19쪽."
SCOPE = "[확인 범위] 연구는 모두 외국 것이다. 견본 문항은 새로 썼고 우리 교육생에게 시험하지 않았다. 지금 쓰는 설문지 원본은 받지 못해, 점수와 주관식 의견이 정리된 교안만 보았다."
_PN = [0]


def panel(p, when, avoid, say):
    # 휴대폰 세로 「읽기 보기」가 되풀이되는 꼬리표를 빼지 않게 폭 없는 글자를 장마다 다르게 붙인다
    _PN[0] += 1; z = "\u200b" * _PN[0]; x = 1000
    return [D.card(p, x, 240, 810, 630, step=1, anim="rise", dur=0.5),
            D.tag(p, x + 24, 262, 170, "언제 쓰나" + z, fill=NAVY, step=1, anim="fade", delay=0.1),
            T(p, x + 24, 312, 762, 124, when, fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=0.15),
            D.tag(p, x + 24, 446, 150, "피할 때" + z, fill=RED, step=1, anim="fade", delay=0.2),
            T(p, x + 24, 496, 762, 124, avoid, fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=0.25),
            D.tag(p, x + 24, 630, 290, "Claude 에게 시킬 말" + z, fill=ORG, step=2, anim="fade"),
            D.code(p, x + 24, 680, 762, 172, say, fs=24, step=2, anim="rise", dur=0.5, delay=0.1)]


def mock(p, label):
    return [D.card(p, 110, 240, 860, 630, anim="fade", dur=0.4), T(p, 136, 256, 800, 40, label, fs=24, color=MUT, weight=700, anim="fade")]


def cap(p, x, y, w, txt, ok=None, **kw):
    c = NAVY if ok is None else (GRN if ok else RED); pre = "" if ok is None else ("○ " if ok else "× ")
    o = dict(anim="fade"); o.update(kw)
    return T(p, x, y, w, 40, pre + txt, fs=24, color=c, weight=800, align="center", lh=1.2, **o)


def phone(p, x, y, w, h, **kw):
    """휴대폰 틀 — 테두리 + 흰 화면"""
    o = dict(anim="fade"); o.update(kw)
    return [S(p, x, y, w, h, NAVY, radius=34, **o), S(p, x + 10, y + 10, w - 20, h - 20, WHITE, radius=26, **o)]


def hand(p, x, y, **kw):
    o = dict(anim="pop", dur=0.35); o.update(kw)
    return [S(p, x - 34, y - 34, 68, 68, "#FFD9BF", shape="ellipse", radius=0, **o), S(p, x - 16, y - 16, 32, 32, ORG, shape="ellipse", radius=0, **o)]


def arr(p, x, y, w, left=False, **kw):
    """미는 방향 — 가운데가 y 인 화살 블록"""
    o = dict(anim="fade", rd=0); o.update(kw)
    if left: o["rot"] = 180
    return S(p, x, y - 20, w, 40, ORG, shape="arrow", radius=0, **o)


def row(p, x, y, w, t, h=64, fill=WHITE, c=INK, st=LINE, **kw):
    o = dict(anim="fade", rd=0); o.update(kw)
    return [T(p, x, y, w, h, t, fs=25, color=c, weight=700, valign="middle", fill=fill, radius=8, pad=16, lh=1.0, **o)] if st is None else [S(p, x, y, w, h, fill, radius=8, stroke=st, sw=2, **o), T(p, x + 16, y, w - 24, h, t, fs=25, color=c, weight=700, valign="middle", lh=1.0, **o)]


def btn(p, x, y, w, t, f=NAVY, c=WHITE, h=56, fs=25, **kw):
    o = dict(anim="fade", rd=0); o.update(kw)
    return T(p, x, y, w, h, t, fs=fs, color=c, weight=800, align="center", valign="middle", fill=f, radius=10, pad=0, lh=1.0, **o)



def last(els):
    """휴대폰 세로 읽기 보기에서 맨 끝에 오게(rk = 읽는 차례)"""
    for e in els: e["rk"] = 99
    return els


def later(els):
    for e in els: e["rk"] = 50
    return els


def ck(p, x, y, on=True, c=GRN, **kw):
    """네모 표시 칸"""
    o = dict(rd=0, anim="fade"); o.update(kw)
    return [S(p, x, y, 40, 40, c if on else WHITE, radius=8, stroke=c if on else GRY, sw=3, **o)] + ([T(p, x, y, 40, 40, "✓", fs=28, color=WHITE, weight=900, align="center", valign="middle", lh=1.0, **o)] if on else [])


def tx(p, x, y, w, h, t, fs=26, c=INK, wt=700, **kw):
    o = dict(rd=0, anim="fade", valign="middle", lh=1.4); o.update(kw)
    return T(p, x, y, w, h, t, fs=fs, color=c, weight=wt, **o)


def fr(p, x, y, w, h, main=False, fill=WHITE, **kw):
    o = dict(rd=0, anim="fade"); o.update(kw)
    return S(p, x, y, w, h, fill, radius=14, stroke=NAVY if main else GRY2, sw=3 if main else 2, **o)


def qa(p, x, y, w, h, t, ok=None, fs=30, **kw):
    """문항 칸 — 나쁜 예 붉은 테, 바른 예 초록 테"""
    c = GRY2 if ok is None else (GRN if ok else RED); o = dict(rd=0, anim="fade"); o.update(kw)
    return [S(p, x, y, w, h, WHITE, radius=14, stroke=c, sw=3, **o), T(p, x + 24, y + 6, w - 48, h - 12, t, fs=fs, color=INK, weight=800, valign="middle", lh=1.4, **o)]


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 900, 44, "레퍼런스 · 화면 만들기 · 043 · 2026. 12. 28.", fs=26, color=AMB, weight=700, anim="fade"),
           T(p, 110, 214, 900, 270, "설문 문항<br>쓰기", fs=108, color=WHITE, weight=900, lh=1.2, anim="rise", dur=0.7),
           T(p, 110, 560, 860, 130, "점수가 높아도 고칠 점이 드러나게<br>교육 설문의 묻는 말을 고칩니다", fs=32, color="#C9D3E6", weight=500, lh=1.5, anim="fade", delay=0.3),
           T(p, 110, 966, 1000, 44, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=26, color="#C9D3E6", weight=600, anim="fade")]
    for k, (a, b, c, h) in enumerate([("이렇게 물으면", "교육에 만족하십니까?", "#F1A39A", 200), ("돌아오는 답", "매우 만족", "#C9D3E6", 150), ("이렇게 물으면", "가장 모자랐던 시간은?", "#7FD1A8", 200)]):
        y = 236 + [0, 220, 390][k]
        els += [S(p, 1080, y, 730, h, DK, radius=16, stroke="#2B4272", sw=2, rd=0, anim="rise", delay=0.3 + k * 0.12), S(p, 1080, y + 28, 8, h - 56, c, shape="rect", radius=0, rd=0, anim="fade", delay=0.4 + k * 0.12),
                T(p, 1116, y + 20, 660, 40, a, fs=26, color=c, weight=800, valign="middle", lh=1.0, rd=0, anim="fade", delay=0.4 + k * 0.12), T(p, 1116, y + 66, 660, h - 86, b, fs=46, color=WHITE, weight=900, valign="middle", lh=1.1, rd=0, anim="fade", delay=0.4 + k * 0.12)]
    return D.slide("cover", els, D.dark_bg(), "[말할 내용] 만족하느냐고 물으면 만족한다고 답한다. 무엇이 모자랐느냐고 물어야 다음 기수가 바뀐다.\n[함께 볼 것] 칸 배치와 오류 표시는 027, 개인정보 동의는 042, 강의 중에 묻는 퀴즈는 038.\n[우리 판단] 표지의 문항은 새로 쓴 예다.\n" + SRC)


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 아홉 가지") + [D.H1(p, "쓰임을 정하고, 묻는 말을 고치고, 결과를 읽습니다")]
    G = [("묻기 전에", NAVY, ["무엇을 바꿀지 먼저 정한다", "중요한 것을 앞에, 짧게", "이름 대신 답만 받는다"]), ("묻는 말", ORG, ["한 문항에 하나만", "이끄는 말을 뺀다", "정도를 묻고, 보기는 고르게"]), ("답을 받아서", GRN, ["쓸모와 모자람을 묻는다", "글 문항은 한두 개", "점수와 함께 사람 수를 본다"])]
    for k, (t, c, li) in enumerate(G):
        x = 110 + k * 573; dl = round(k * 0.1, 2)
        els += [D.card(p, x, 244, 553, 620, step=k + 1, anim="rise", dur=0.45), S(p, x, 244, 553, 12, c, shape="rect", radius=0, rd=0, step=k + 1, anim="fade"), T(p, x + 28, 284, 497, 76, t, fs=46, color=c, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", rk=k * 5 + 1)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 392 + j * 150, 497, 126, s, fs=32, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=16, lh=1.35, step=k + 1, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 5 + 2 + j))
    els += last(D.band(p, "좋은 문항은 답을 보고 바로 할 일이 생기는 문항입니다", 4))
    return D.slide("summary", els, D.light_bg(n), "[말할 내용] 아홉 가지를 다 하려 하지 말고, 가운데 셋부터 지금 설문지에 대 본다.\n[클릭] 1 묻기 전에, 2 묻는 말, 3 답을 받아서, 4 결론 띠.\n[우리 판단] 아홉으로 묶은 것과 결론 띠.\n" + SRC)


@D.add
def why(n, N):
    p = "wy"; els = D.chrome(n, N, "우리 설문에서 본 것") + [D.H1(p, "점수는 만점에 가까웠고, 고칠 점은 글에서 나왔습니다")]
    els += [D.card(p, 110, 244, 800, 510, anim="fade"), T(p, 140, 262, 740, 50, "2026년 드론 실무교육 종합만족도 (100점)", fs=29, color=MUT, weight=800, valign="middle", lh=1.0, anim="fade")]
    for k, (a, v) in enumerate([("1기", 95.74), ("2기", 99.75), ("3기", 99.83)]):
        y = 344 + k * 132; w = round(v * 4.9)
        els += [T(p, 140, y, 80, 84, a, fs=32, color=INK, weight=800, valign="middle", lh=1.0, anim="fade", rd=0), S(p, 230, y, 490, 84, PALE, radius=8, rd=0, anim="fade"), S(p, 230, y, w, 84, BLU if k == 0 else NAVY, radius=8, rd=0, anim="wipe", dur=0.6, delay=round(0.1 + k * 0.12, 2)), T(p, 736, y, 160, 84, f"{v}", fs=42, color=NAVY, weight=900, valign="middle", lh=1.0, anim="fade", rd=0)]
    els += [D.card(p, 930, 244, 880, 510, step=1, anim="rise", dur=0.45), T(p, 960, 262, 820, 50, "같은 설문의 글 문항에서 나온 말", fs=29, color=ORG, weight=800, valign="middle", lh=1.0, step=1, anim="fade")]
    for k, (a, b) in enumerate([("기간", "3일은 짧다 (세 기수 모두)"), ("장비", "드론 · 배터리가 모자란다"), ("실습", "직접 조작하는 시간을 늘려 달라"), ("시설", "휴식 공간 · 난방이 불편하다")]):
        y = 334 + k * 102; els += [T(p, 960, y, 130, 84, a, rd=0, fs=30, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=10, pad=0, lh=1.0, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 1106, y, 674, 84, b, fs=32, color=INK, weight=700, valign="middle", fill=SOFT, radius=10, pad=20, lh=1.2, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += [T(p, 110, 776, 1700, 90, "2기와 3기의 차이는 <b>0.08점</b> — 이 점수로는 무엇을 고칠지 알 수 없습니다", fs=34, color=RED, weight=800, align="center", valign="middle", fill=PINK, radius=14, pad=0, lh=1.2, step=2, anim="rise", dur=0.4)]
    els += last(D.band(p, "만점에 가까운 설문일수록, 점수 문항보다 묻는 말을 고칩니다", 3))
    return D.slide("why", els, D.light_bg(n), "[말할 내용] 점수가 높은 것은 좋은 일이다. 다만 이 점수로는 다음 기수에 무엇을 할지 정할 수 없었고, 정한 것은 글 의견이었다.\n[클릭] 1 글 의견, 2 점수 차이, 3 결론 띠.\n"
        "[사실 — 우리 자료] 「2027년도 드론교육훈련 운영계획(안)」 교안 6 · 19쪽: 종합만족도 95.74 · 99.75 · 99.83점, 응답 16/16 · 16/16 · 13/14명. 7 · 19쪽: 주관식 의견(기간 3일은 짧음 — 세 기수, 장비 대수 1기, 실제 조작시간 3기, 휴식 공간과 난방 1 · 3기).\n[검산] 99.83 − 99.75 = 0.08.\n"
        "[우리 판단] 점수가 만점 가까이 몰리면 더 좋아졌는지 가려내기 어렵다는 해석. 1기의 교육과정 93.25점처럼 낮은 항목이 있을 때는 점수도 단서가 됐다.\n[주의] 가로 막대는 0점부터 그렸다(원래 교안의 그래프는 90점부터다).\n" + SCOPE)


@D.add
def purpose(n, N):
    p = "pu"; els = D.chrome(n, N, "묻기 전에 — 쓰임") + [D.H1(p, "답을 보고 할 일이 없으면, 그 문항은 뺍니다")]
    els += [T(p, 110, 240, 620, 54, "묻는 말", fs=28, color=MUT, weight=800, valign="middle", lh=1.0, rd=0, anim="fade"), T(p, 750, 240, 480, 54, "이런 답이 많으면", fs=28, color=MUT, weight=800, valign="middle", lh=1.0, rd=0, anim="fade"), T(p, 1250, 240, 560, 54, "이렇게 바꾼다", fs=28, color=MUT, weight=800, valign="middle", lh=1.0, rd=0, anim="fade")]
    for k, (a, b, c, ok) in enumerate([("가장 모자랐던 시간은?", "야간 비행 실습", "이론 1시간을 실습으로", 1), ("혼자 하기 어려운 것은?", "열화상 화면 읽기", "예시 영상과 연습 추가", 1), ("한 조가 몇 명이면 좋았나?", "지금보다 적게", "조를 나누고 보조교관 요청", 1), ("강의실 분위기는 어땠나?", "좋았다", "할 일이 없다 → 뺀다", 0)]):
        y = 304 + k * 140; o = dict(step=1 if ok else 2, anim="rise" if ok else "fade", dur=0.4, delay=round(k * 0.1, 2) if ok else 0)
        els += [T(p, 110, y, 620, 122, a, fs=34, color=NAVY if ok else MUT, weight=900, valign="middle", fill=WHITE, radius=14, pad=26, lh=1.2, rk=k * 3 + 1, **o), T(p, 750, y, 480, 122, b, fs=32, color=INK if ok else MUT, weight=700, valign="middle", fill=PALE, radius=14, pad=24, lh=1.2, rk=k * 3 + 2, **o), T(p, 1250, y, 560, 122, c, fs=32, color=GRN if ok else RED, weight=800, valign="middle", fill=MINT if ok else PINK, radius=14, pad=24, lh=1.2, rk=k * 3 + 3, **o)]
    els += last(D.band(p, "문항을 쓰기 전에 셋째 칸부터 채워 봅니다", 3))
    return D.slide("purpose", els, D.light_bg(n), "[말할 내용] 지금 설문지의 문항을 왼쪽에 옮겨 적고 셋째 칸을 채워 본다. 안 채워지면 뺄 문항이다.\n[클릭] 1 쓸모 있는 문항 셋, 2 뺄 문항, 3 결론 띠.\n[Claude 에게 시킬 말] ‘이 설문의 문항마다 어떤 답이 나오면 무엇을 바꿀지 표로 적어 줘. 바꿀 것이 없는 문항은 빼자고 해 줘.’\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 답이 꼭 필요한 것만 묻고, 다른 데서 알 수 있는 것은 묻지 않는다. 무엇을 보고할지를 먼저 정한다.\n[우리 판단] 세 칸 표와 예시 답은 새로 쓴 것이고 우리 설문의 결과가 아니다. 규정이나 상급기관이 정한 필수 문항은 빼지 않는다.\n" + SRC)


@D.add
def order(n, N):
    p = "od"; els = D.chrome(n, N, "묻기 전에 — 차례와 수") + [D.H1(p, "꼭 알아야 할 것을 앞에 두고, 한 장에서 끝냅니다")]
    els += [S(p, 150, 452, 1620, 10, GRY2, shape="rect", radius=5, rd=0, anim="fade")]
    for k, (a, b, c, d) in enumerate([("1 ~ 2", "쓸모", "혼자 할 수 있는 것<br>현장에 쓸 것", ORG), ("3 ~ 5", "모자람", "시간 · 난이도<br>장비", ORG), ("6", "전체", "점수 하나<br>지난 기수와 견주기", NAVY), ("7 ~ 8", "글", "한 시간 더<br>하나 빼기", NAVY)]):
        x = 110 + k * 430; o = dict(step=1, delay=round(k * 0.1, 2))
        els += [T(p, x + 125, 396, 160, 120, a, rd=0, fs=36, color=WHITE, weight=900, align="center", valign="middle", fill=d, radius=60, pad=0, lh=1.0, anim="pop", dur=0.4, **o), T(p, x, 276, 410, 90, b, fs=50, color=d, weight=900, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 3 + 1, **o), T(p, x, 546, 410, 140, c, fs=33, color=INK, weight=700, align="center", valign="middle", fill=WHITE, radius=16, pad=0, lh=1.45, anim="rise", dur=0.4, rk=k * 3 + 2, **o)]
    for k, (a, b) in enumerate([("여덟 문항 안팎", "3분이면 끝난다고 앞에 적기"), ("나중에 둘 것", "소속 · 계급은 맨 끝, 꼭 필요할 때만"), ("꼭 답하기", "모든 칸을 필수로 걸지 않기")]): els += [T(p, 110 + k * 573, 716, 553, 150, f"<b>{a}</b><br>{b}", fs=30, color=NAVY, weight=600, align="center", valign="middle", fill=PALE, radius=14, pad=10, lh=1.5, step=2, anim="rise", dur=0.4, delay=round(k * 0.08, 2), rk=20 + k)]
    els += last(D.band(p, "문항이 늘수록 끝까지 답하는 사람이 줄어듭니다", 3))
    return D.slide("order", els, D.light_bg(n), "[말할 내용] 교육이 끝나면 모두 집에 가고 싶다. 앞의 다섯 문항만 받아도 쓸 수 있게 차례를 잡는다.\n[클릭] 1 네 묶음, 2 지킬 것 셋, 3 결론 띠.\n[Claude 에게 시킬 말] ‘이 설문을 여덟 문항으로 줄여 줘. 쓸모와 모자람을 앞에, 소속 · 계급은 맨 끝에 두고, 뺀 문항과 까닭을 표로 보여 줘.’\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 중요한 문항을 앞에 둔다. 문항이 늘 때마다 답하는 비율이 떨어지고 결과의 믿음도 준다고 하며, 스무 문항은 아주 열심인 사람이 아니면 많다고 한다. 답할 수 없는 문항을 필수로 걸면 아무거나 찍거나 그만둔다.\n[우리 판단] 여덟 문항 · 3분 · 묶음의 차례. 전체 점수를 뒤에 둔 것은 앞에서 하나하나 떠올린 뒤 매기게 하려는 뜻인데, 앞 문항의 영향을 받을 수 있으므로 기수마다 자리를 바꾸지 않는다.\n" + SRC)


@D.add
def anon(n, N):
    p = "an"; els = D.chrome(n, N, "묻기 전에 — 이름") + [D.H1(p, "이름을 안 받아도, 소속과 계급으로 드러납니다")]
    els += mock(p, "견본 — 열여섯 명 가운데 한 사람 (가상)") + [cap(p, 136, 306, 808, "둘만 물어도 한 사람이 남는다", False)]
    for k in range(16):
        r, c = divmod(k, 8); hot = 1 if k == 10 else 0; x = 176 + c * 94; y = 360 + r * 104
        els += [S(p, x + 16, y, 38, 38, RED if hot else GRY, shape="ellipse", radius=0, rd=0, anim="fade"), S(p, x + 2, y + 42, 66, 44, RED if hot else GRY, radius=20, rd=0, anim="fade")]
    els += [tx(p, 136, 574, 808, 60, "소방위 + ○○소방서 = 한 명", 32, RED, 900, align="center", fill=PINK, radius=10, pad=0), cap(p, 136, 652, 808, "꼭 필요한 것 하나만, 넓게", True, step=1)]
    for k, t in enumerate(["드론 자격 있음", "드론 자격 없음"]): els += [fr(p, 136 + k * 410, 700, 398, 66, step=1), tx(p, 136 + k * 410, 700, 398, 66, t, 28, NAVY, 800, align="center", step=1)]
    els += [tx(p, 136, 780, 808, 66, "“누가 썼는지 찾지 않습니다”를 첫 줄에", 28, GRN, 800, align="center", fill=MINT, radius=10, pad=0, step=1)]
    els += panel(p, "한 기수가 스무 명 안팎인 교육. 나눠 볼 까닭이 있을 때만 배경을 하나 묻는다.",
                 "이름 · 연락처를 습관처럼 받기. 강사가 앞에서 걷기. ‘익명’이라 쓰고 소속과 계급을 함께 받기.",
                 "이 설문에서 누구인지 드러날 수 있는 칸을 찾아 줘. 열여섯 명일 때 둘을 합치면 한 명이 되는지도 봐 줘.")
    els += D.band(p, "솔직한 답은 ‘나인 줄 모른다’는 믿음에서 나옵니다", 3)
    return D.slide("anon", els, D.light_bg(n), "[말할 내용] 우리 기수는 열여섯 명이다. 계급과 소속만 받아도 누가 썼는지 알게 된다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 인적 사항을 습관처럼 묻지 말고, 물음에 답하는 데 필요한지부터 본다. 남 보기 좋은 쪽으로 답하는 버릇이 있다.\n[사실 — 개인정보 보호법] 이름이 없어도 다른 정보와 쉽게 합쳐 알아볼 수 있으면 개인정보다(법 제2조 제1호 나목, 시행 2026-09-11 판 원문 확인). 필요한 최소한만 모은다(제16조 — 042 에서 원문 확인).\n"
        "[우리 판단] 열여섯 명 그림, 자격 있음 · 없음 예, 결론 띠. 설문 도구가 접속 기록이나 계정을 남기는지는 담당자에게 확인한 뒤에 ‘익명’이라고 쓴다.\n" + SRC)


@D.add
def one(n, N):
    p = "on"; els = D.chrome(n, N, "묻는 말 1 — 하나씩") + [D.H1(p, "한 문항에는 한 가지만 묻습니다")]
    els += mock(p, "견본 — 둘을 묶은 문항 풀기 (가상)") + [cap(p, 136, 306, 808, "둘 가운데 무엇에 답했는지 모른다", False)]
    els += qa(p, 136, 354, 808, 110, "강사의 설명과 교재는 적절했습니까?", False, 34) + [cap(p, 136, 494, 808, "나누면 고칠 곳이 보인다", True, step=1)]
    for k, (a, v, t) in enumerate([("설명은 알아듣기 쉬웠습니까?", 4, "그대로"), ("교재만 보고 다시 할 수 있습니까?", 2, "교재를 고친다")]):
        y = 542 + k * 154; o = dict(step=1, delay=round(k * 0.12, 2)); els += [fr(p, 136, y, 808, 138, True, **o), tx(p, 160, y + 8, 760, 56, a, 30, INK, 800, **o)]
        els += [S(p, 160 + j * 52, y + 80, 38, 38, (GRN if v > 3 else RED) if j < v else GRY2, shape="ellipse", radius=0, rd=0, anim="fade", **o) for j in range(5)] + [tx(p, 440, y + 70, 480, 58, "→ " + t, 28, GRN if v > 3 else RED, 800, **o)]
    els += panel(p, "모든 문항. ‘와 · 과 · 및 · 그리고’가 보이면 둘을 묻고 있지 않은지 본다.",
                 "문항 수를 줄이려고 묶기. ‘강사 · 교재 · 시설’을 한 줄에 넣기. 까닭까지 한 문항에 묻기.",
                 "이 설문에서 두 가지를 한꺼번에 묻는 문항을 찾아 둘로 나눠 줘. 둘 다 필요하지 않으면 하나만 남겨 줘.")
    els += D.band(p, "‘및’이 들어간 문항부터 찾아봅니다", 3)
    return D.slide("one", els, D.light_bg(n), "[말할 내용] ‘설명과 교재’에 3점을 받으면 강사에게 말해야 하나, 교재를 고쳐야 하나.\n[클릭] 1 나눈 문항 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n[제3자 의견 — 닐슨 노먼 그룹 원문] 한 번에 두 가지를 묻는 문항은 늘 피하고 둘로 나눈다. 답하는 사람은 둘 중 하나만 골라 생각하거나 둘을 섞어 답하게 된다.\n[검색 요약 — 퓨리서치] 한 번에 한 가지만 묻는 것이 중요하다고 한다.\n[우리 판단] ‘및’을 찾는 요령, 견본의 점수(가상).\n" + SRC)


@D.add
def lead(n, N):
    p = "ld"; els = D.chrome(n, N, "묻는 말 2 — 이끄는 말") + [D.H1(p, "바라는 답을 문항에 써 놓지 않습니다")]
    els += [T(p, 110, 240, 780, 50, "× 답을 이끄는 말", fs=32, color=RED, weight=900, align="center", valign="middle", lh=1.0, anim="fade"), T(p, 970, 240, 840, 50, "○ 어느 쪽 답도 편하게", fs=32, color=GRN, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade")]
    for k, (a, b) in enumerate([("<b>정성껏 준비한</b> 교육에 만족하셨습니까?", "교육은 어땠습니까?"), ("실습이 <b>유익</b>했습니까?", "실습에서 얻은 것은 얼마나 됩니까?"), ("<b>만점을 목표로</b> 하고 있습니다. 몇 점입니까?", "몇 점을 주시겠습니까?"), ("교육 기간이 <b>짧지 않았습니까</b>?", "교육 기간은 짧았습니까, 알맞았습니까, 길었습니까?")]):
        y = 304 + k * 142; dl = round(k * 0.08, 2)
        els += [T(p, 110, y, 780, 124, a, fs=31, color=INK, weight=600, valign="middle", fill=PINK, radius=14, pad=26, lh=1.35, anim="fade", rk=k * 3 + 1), S(p, 902, y + 42, 56, 40, ORG, shape="arrow", radius=0, rd=0, step=1, anim="fade", delay=dl), T(p, 970, y, 840, 124, b, fs=32, color=NAVY, weight=800, valign="middle", fill=MINT, radius=14, pad=26, lh=1.35, step=1, anim="rise", dur=0.4, delay=dl, rk=k * 3 + 2)]
    els += last(D.band(p, "나쁘게 답해도 미안하지 않은 문항이 좋은 문항입니다", 2))
    return D.slide("lead", els, D.light_bg(n), "[말할 내용] 굵은 글씨만 지워도 문항이 달라진다. 넷째는 불만을 이끄는 말이라 이것도 고쳐야 한다.\n[클릭] 1 바꾼 문항, 2 결론 띠.\n[Claude 에게 시킬 말] ‘이 문항들에서 칭찬이나 불만을 이끄는 말을 찾아 표시하고, 어느 쪽 답도 편한 말로 바꿔 줘.’\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 별 다섯을 목표로 한다는 말을 앞에 붙이면 높은 점수를 부탁하는 셈이라고 한다. 만족이라는 낱말도 답을 살짝 만족 쪽으로 기울인다고 한다. ‘유익했습니까’처럼 묻기보다 ‘어땠습니까’로 묻는 예를 든다.\n[검색 요약 — 유고브] 한쪽 말만 넣은 문항에 반대쪽 말을 함께 넣자 결과가 몇 퍼센트포인트 달라진 실험이 있다.\n[우리 판단] 문항 네 쌍과 결론 띠.\n" + SRC)


@D.add
def degree(n, N):
    p = "dg"; els = D.chrome(n, N, "묻는 말 3 — 정도") + [D.H1(p, "‘동의합니까’보다 그 일의 정도를 바로 묻습니다")]
    els += mock(p, "견본 — 같은 내용을 두 가지로 (가상)") + [cap(p, 136, 306, 808, "문장에 동의하는지", False)] + qa(p, 136, 350, 808, 78, "비행 실습 시간은 충분했다", False, 31)
    for k, t in enumerate(["전혀<br>아니다", "아니다", "보통", "그렇다", "매우<br>그렇다"]): els.append(T(p, 136 + k * 164, 444, 152, 84, t, rd=0, fs=25, color=INK, weight=700, align="center", valign="middle", fill=PALE, radius=10, pad=0, lh=1.25, anim="fade"))
    els += [cap(p, 136, 556, 808, "시간이 어땠는지", True, step=1)] + qa(p, 136, 600, 808, 78, "비행 실습 시간은 어땠습니까?", True, 31, step=1)
    for k, t in enumerate(["많이<br>모자랐다", "조금<br>모자랐다", "알맞았다", "조금<br>길었다", "많이<br>길었다"]): els.append(T(p, 136 + k * 164, 694, 152, 84, t, rd=0, fs=25, color=WHITE if k == 2 else NAVY, weight=800, align="center", valign="middle", fill=GRN if k == 2 else MINT, radius=10, pad=0, lh=1.25, step=1, anim="fade", delay=round(k * 0.06, 2)))
    els += [tx(p, 136, 792, 808, 60, "모자란지 긴지, 어느 쪽으로 고칠지가 바로 나온다", 28, GRN, 800, align="center", step=1)]
    els += panel(p, "시간 · 난이도 · 양처럼 모자라거나 넘칠 수 있는 것. 가운데가 가장 좋은 답이 된다.",
                 "모든 문항을 ‘그렇다 ~ 아니다’로 맞추기. 읽지 않고 한 줄로 내려 찍기 쉽다.",
                 "‘그렇다 ~ 아니다’ 문항을 그 내용의 정도를 고르는 문항으로 바꿔 줘. 보기는 말로 다섯 칸, 가운데가 알맞음으로.")
    els += D.band(p, "‘매우 그렇다’ 대신 ‘조금 모자랐다’를 받습니다", 3)
    return D.slide("degree", els, D.light_bg(n), "[말할 내용] ‘충분했다 — 그렇다’로는 1시간을 늘려야 할지 모른다. ‘조금 모자랐다’는 안다.\n[클릭] 1 바꾼 문항 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 연구 — Saris 외(2010) 초록] 대표 표본 설문에서 사람들을 무작위로 나눠 견줬더니, 동의하는지 묻는 문항의 답은 내용에 맞는 보기를 준 문항보다 품질이 훨씬 낮았다. 그런 문항에는 내용과 상관없이 동의하는 쪽으로 기우는 버릇이 끼어든다고 한다.\n[제3자 의견 — 닐슨 노먼 그룹 원문] 동의를 묻는 방식은 동의 쪽 · 남 보기 좋은 쪽으로 기울기 쉽다.\n[우리 판단] 실습 시간의 예와 가운데가 가장 좋은 답이라는 설명. 가운데가 가장 좋은 문항은 100점으로 바꿔 평균 내지 않는다.\n" + SRC)


@D.add
def scale(n, N):
    p = "sc"; els = D.chrome(n, N, "묻는 말 4 — 보기") + [D.H1(p, "보기는 양쪽을 같게, 칸마다 말을 붙입니다")]
    els += mock(p, "견본 — 점수 칸 (가상)") + [cap(p, 136, 306, 808, "좋은 쪽만 셋", False)]
    for k, (t, c) in enumerate([("최고", MINT), ("매우 좋음", MINT), ("좋음", MINT), ("나쁨", PINK), ("매우 나쁨", PINK)]): els.append(T(p, 136 + k * 164, 354, 152, 84, t, rd=0, fs=26, color=INK, weight=700, align="center", valign="middle", fill=c, radius=10, pad=0, lh=1.2, anim="fade"))
    els += [tx(p, 136, 446, 808, 46, "가운데가 이미 ‘좋음’이다", 26, RED, 700, align="center"), cap(p, 136, 510, 808, "둘 · 가운데 · 둘, 그리고 빠져나갈 칸", True, step=1)]
    for k, (t, c) in enumerate([("매우 나쁨", PINK), ("나쁨", PINK), ("보통", PALE), ("좋음", MINT), ("매우 좋음", MINT)]): els.append(T(p, 136 + k * 164, 558, 152, 84, t, rd=0, fs=26, color=INK, weight=700, align="center", valign="middle", fill=c, radius=10, pad=0, lh=1.2, step=1, anim="fade", delay=round(k * 0.06, 2)))
    els += [fr(p, 136, 666, 398, 76, step=1), tx(p, 136, 666, 398, 76, "안 해 봐서 모른다", 28, NAVY, 800, align="center", step=1), fr(p, 546, 666, 398, 76, step=1), tx(p, 546, 666, 398, 76, "해당 없음", 28, NAVY, 800, align="center", step=1), tx(p, 136, 762, 808, 84, "두 칸을 합치지 않는다 — 뜻이 다르다", 28, GRN, 800, align="center", fill=MINT, radius=10, pad=0, step=1)]
    els += panel(p, "점수로 묻는 모든 문항. 칸마다 말을 붙이고, 설문 안에서는 칸 수와 방향을 같게.",
                 "0 ~ 10점을 습관처럼 쓰기. 안 해 본 것에도 점수를 매기게 하기. 중간에 좋은 쪽 방향을 뒤집기.",
                 "점수 문항을 다섯 칸으로 맞추고 칸마다 말을 붙여 줘. 안 해 본 사람이 고를 칸을 따로 두고, 평균에서는 빼 줘.")
    els += D.band(p, "안 해 본 사람의 ‘보통’은 보통이 아닙니다", 3)
    return D.slide("scale", els, D.light_bg(n), "[말할 내용] 열화상 실습을 못 해 본 사람이 ‘보통’을 찍으면 평균만 흐려진다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 좋은 쪽과 나쁜 쪽 보기의 수를 같게 한다. 고를 답이 없는 사람을 위해 빠져나갈 보기를 두되, ‘모른다’와 ‘해당 없음’을 한 칸에 합치지 않는다. 말로 붙인 칸이 이해하기 쉽다는 연구를 든다.\n"
        "[제3자 연구 — Revilla 외(2014) 초록] 동의하는지 묻는 문항이라면 7칸 · 11칸보다 5칸의 자료 품질이 나았다. 다른 종류의 문항은 칸 수에 대한 결론이 연구마다 다를 수 있다(7칸 이상이 낫다는 연구도 있다고 알려져 있으나 원문을 열지 못했다).\n[우리 판단] 우리 설문은 다섯 칸으로 맞춘다는 것, 결론 띠.\n" + SRC)


@D.add
def useful(n, N):
    p = "us"; els = D.chrome(n, N, "답을 받아서 1 — 쓸모") + [D.H1(p, "좋았는지보다, 현장에서 쓸 수 있는지를 묻습니다")]
    els += mock(p, "견본 — 끝난 날과 한 달 뒤 (가상)") + [cap(p, 136, 306, 390, "끝난 날")] + [cap(p, 556, 306, 390, "한 달 뒤", step=1)]
    els += [fr(p, 136, 354, 390, 380, True), tx(p, 158, 366, 346, 110, "출동 현장에서 혼자<br>할 수 있는 것은?", 28, NAVY, 900)]
    for k, (t, on) in enumerate([("기체 띄우고 내리기", 1), ("열화상 화면 읽기", 0), ("지휘관에게 보고하기", 1)]): els += ck(p, 160, 494 + k * 74, on) + [tx(p, 214, 484 + k * 74, 300, 60, t, 26)]
    els += [fr(p, 556, 354, 390, 380, True, step=1), tx(p, 578, 366, 346, 110, "지난 30일 동안<br>드론을 몇 번 썼나?", 28, NAVY, 900, step=1)]
    for k, (t, on) in enumerate([("쓴 적 없다", 1), ("1 ~ 2번", 0), ("3번 이상", 0)]): els += [S(p, 580, 494 + k * 74, 40, 40, ORG if on else WHITE, shape="ellipse", radius=0, stroke=ORG if on else GRY, sw=4, rd=0, step=1, anim="fade"), tx(p, 636, 484 + k * 74, 290, 60, t, 26, step=1)]
    els += [tx(p, 136, 756, 808, 90, "없다면 → ‘무엇이 막았나’ 한 문항만 더", 30, ORG, 900, align="center", fill=SOFT, radius=12, pad=0, step=1)]
    els += panel(p, "실무 과정 · 지휘 과정처럼 현장에서 써야 하는 교육. 한 달 뒤에는 두세 문항이면 된다.",
                 "‘앞으로 활용하시겠습니까?’처럼 앞날을 묻기. 만족도 하나로 교육 효과까지 말하기.",
                 "교육 목표마다 ‘혼자 할 수 있는가’를 고르는 문항을 만들고, 한 달 뒤 보낼 세 문항짜리 짧은 설문도 써 줘.")
    els += D.band(p, "‘쓰겠다’는 답보다 ‘써 봤다’는 답을 모읍니다", 3)
    return D.slide("useful", els, D.light_bg(n), "[말할 내용] 재미있던 교육과 써먹는 교육은 다를 수 있다. 한 달 뒤 세 문항이 끝난 날 스무 문항보다 많이 알려 줄 때가 있다.\n[클릭] 1 한 달 뒤 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 연구 — Alliger 외(1997) 초록] 연구 34편을 모아 보니, 쓸모를 묻는 반응이 좋았는지를 묻는 반응보다 배움이나 현장 수행과 더 관련 있었다. 관련이 있다는 뜻이지, 쓸모 있다고 답하면 반드시 잘한다는 뜻은 아니다.\n[제3자 의견 — 닐슨 노먼 그룹 원문] 앞으로 할 일을 묻지 말고, 지난 7일처럼 가까운 기간에 한 일을 대략 몇 번인지 묻는다.\n"
        "[우리 판단] 한 달 · 30일 · 세 문항, 견본. ‘스무 문항보다 많이’는 말로 하는 비유이지 잰 것이 아니다. 스스로 할 수 있다는 답과 실제 실력은 다르므로 실기 평가를 대신하지 못한다.\n" + SRC)


@D.add
def openq(n, N):
    p = "op"; els = D.chrome(n, N, "답을 받아서 2 — 글 문항") + [D.H1(p, "‘기타 의견’ 대신 답하기 쉬운 것을 하나 묻습니다")]
    els += mock(p, "견본 — 글로 받는 문항 (가상)") + [cap(p, 136, 306, 808, "무엇을 쓸지 막막하다", False), fr(p, 136, 352, 808, 130), tx(p, 160, 362, 760, 46, "기타 의견을 자유롭게 적어 주십시오.", 27), tx(p, 160, 416, 760, 52, "없음", 30, GRY, 700)]
    els += [cap(p, 136, 502, 808, "하나를 고르게 하고, 까닭을 듣는다", True, step=1)]
    for k, (a, b) in enumerate([("한 시간을 더 준다면 어디에 쓰겠습니까?", "열화상으로 사람 찾는 연습이요"), ("하나를 뺀다면 무엇을 빼겠습니까?", "첫날 법규는 미리 보고 와도 됩니다")]):
        y = 550 + k * 150; o = dict(step=1, delay=round(k * 0.12, 2)); els += [fr(p, 136, y, 808, 136, True, **o), tx(p, 160, y + 8, 760, 54, a, 29, NAVY, 900, **o), tx(p, 160, y + 66, 760, 56, "“" + b + "”", 27, GRN, 700, **o)]
    els += panel(p, "점수가 만점에 가까운 설문. 글 문항은 한두 개만, 쓰지 않아도 넘어갈 수 있게.",
                 "점수마다 까닭을 쓰게 하기. ‘건의 사항’ 한 줄로 끝내기. 받은 글을 읽지 않고 묶어 두기.",
                 "‘기타 의견’을 답하기 쉬운 물음 두 개로 바꿔 줘. 받은 글은 같은 뜻끼리 묶어 몇 명인지 세고, 원래 말도 하나씩 남겨 줘.")
    els += D.band(p, "만점을 준 사람도 ‘하나만 고른다면’에는 답할 수 있습니다", 3)
    return D.slide("openq", els, D.light_bg(n), "[말할 내용] ‘기타 의견’에는 ‘없음’이 돌아온다. 하나를 고르라고 하면 생각하게 된다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 글로 받는 문항은 생각지 못한 것을 알려 주지만, 많으면 끝까지 답하는 비율이 낮아진다. 고르는 문항을 중심으로 두고 글 문항은 조금 섞으며, 맨 끝에 넓게 묻는 문항 하나를 선택으로 두라고 한다. 글은 묶어서 세면 큰 흐름이 보인다.\n"
        "[우리 판단] ‘한 시간을 더 준다면’ · ‘하나를 뺀다면’ 두 물음과 답(가상). 넓게 묻는 문항을 아예 없애라는 뜻이 아니다 — 하고 싶은 말이 있는 사람을 위해 맨 끝에 한 칸은 남겨도 된다.\n" + SRC)


@D.add
def report(n, N):
    p = "rp"; els = D.chrome(n, N, "답을 받아서 3 — 읽기") + [D.H1(p, "평균 옆에 몇 명이 어떻게 답했는지 씁니다")]
    els += mock(p, "견본 — 결과보고 한 줄 (가상 · 16명)") + [cap(p, 136, 306, 808, "평균만", False), fr(p, 136, 352, 808, 96), tx(p, 160, 352, 760, 96, "실습 시간 만족도 88.8점", 36, INK, 900, align="center")]
    els += [cap(p, 136, 468, 808, "사람 수와 말까지", True, step=1), fr(p, 136, 514, 808, 332, True, step=1), tx(p, 160, 524, 760, 50, "실습 시간 (16명 가운데 16명 답)", 27, NAVY, 900, step=1)]
    x = 160
    for k, (t, m, c, f) in enumerate([("모자랐다", 9, RED, WHITE), ("알맞았다", 6, GRN, WHITE), ("길었다", 1, GRY, INK)]):
        w = round(760 * m / 16); els += [T(p, x, 588, w - 4, 76, f"{m}명" if m > 1 else "1", rd=0, fs=30, color=f, weight=900, align="center", valign="middle", fill=c, radius=8, pad=0, lh=1.0, step=1, anim="wipe", dur=0.5, delay=round(k * 0.15, 2))]
        if m > 1: els.append(tx(p, x, 668, w, 40, t, 25, c, 800, align="center", step=1))
        else: els.append(tx(p, x - 70, 668, 118, 40, t, 25, MUT, 800, align="right", step=1))
        x += w
    els += [tx(p, 160, 716, 760, 54, "“배터리를 기다리다 끝났다” (4명)", 28, INK, 700, step=1), tx(p, 160, 776, 760, 58, "→ 2027년 2기부터 배터리 순번표", 28, GRN, 900, step=1)]
    els += panel(p, "모든 결과보고. 답한 사람 수, 나뉜 모양, 대표하는 말, 바꿀 것을 한 묶음으로.",
                 "소수점 둘째 자리의 차이를 ‘향상’이라 쓰기. 몇 명이 답했는지 빼기. 낮은 답을 지우기.",
                 "설문 결과를 문항마다 사람 수, 대표 의견, 바꿀 것 세 줄로 정리해 줘. 차이가 한두 명이면 그렇다고 적어 줘.")
    els += D.band(p, "열여섯 명 설문에서는 한 사람이 점수를 움직입니다", 3)
    return D.slide("report", els, D.light_bg(n), "[말할 내용] 학교장님이 물을 것은 ‘몇 점인가’보다 ‘그래서 무엇을 바꾸나’다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[셈 — 가정] 다섯 칸 점수를 100점으로 바꾸고(5점 = 100점, 4점 = 80점) 열여섯 명이 답했다면, 한 사람이 한 칸 낮게 줄 때 그 문항은 20 ÷ 16 = 1.25점 내려간다. 우리 설문의 실제 환산 방법은 확인하지 않았다.\n[검산] 9 + 6 + 1 = 16.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 글 의견은 묶어서 세고, 결과를 쓸 때는 그림과 핵심 요약을 앞에 둔다. 답한 사람들의 뜻이지 모두의 뜻이 아닐 수 있다.\n[우리 판단] 네 가지를 한 묶음으로 쓰는 틀과 견본 숫자(가상).\n[함께 볼 것] 그래프 고르기는 007 · 013.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 설문에 옮기는 법") + [D.H1(p, "드론 실무교육 설문, 여덟 문항 초안입니다")]
    Q = [("혼자 할 수 있는 것을 모두 고르십시오", "띄우기 · 열화상 읽기 · 보고하기 …", ORG), ("현장에서 가장 먼저 쓸 것은 무엇입니까?", "하나 고르기 + 아직 모르겠다", ORG), ("직접 조종한 시간은 어땠습니까?", "많이 모자람 ~ 많이 길었음", ORG), ("내용은 얼마나 어려웠습니까?", "너무 쉬움 ~ 너무 어려움", ORG), ("장비를 기다린 시간은 어땠습니까?", "거의 없음 ~ 실습에 지장", ORG), ("교육 전체를 평가해 주십시오", "매우 나쁨 ~ 매우 좋음 (기수 견주기)", NAVY), ("한 시간을 더 준다면 어디에 쓰겠습니까?", "글 · 선택", NAVY), ("하나를 뺀다면 무엇을 빼겠습니까?", "글 · 선택", NAVY)]
    for k, (q, a, c) in enumerate(Q):
        r = k % 4; x = 110 + (k // 4) * 860; y = 244 + r * 130; o = dict(step=1 + k // 4, delay=round(r * 0.08, 2))
        els += [S(p, x, y, 840, 116, WHITE, radius=14, stroke=GRY2, sw=2, rd=0, anim="rise", dur=0.4, **o), T(p, x + 18, y + 27, 62, 62, str(k + 1), rd=0, fs=32, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=31, pad=0, lh=1.0, anim="fade", **o), T(p, x + 98, y + 10, 726, 52, q, fs=31, color=NAVY, weight=900, valign="middle", lh=1.0, anim="fade", rk=k * 2 + 1, **o), T(p, x + 98, y + 64, 726, 42, a, fs=26, color=MUT, weight=700, valign="middle", lh=1.0, anim="fade", rk=k * 2 + 2, **o)]
    els += [T(p, 110, 772, 1700, 94, "한 달 뒤 한 번 더 — ‘지난 30일 동안 몇 번 썼나’ · ‘무엇이 막았나’", fs=32, color=ORG, weight=800, align="center", valign="middle", fill=SOFT, radius=14, pad=0, lh=1.2, step=3, anim="rise", dur=0.4, rk=30)]
    els += last(D.band(p, "6번은 해마다 그대로 — 견주려면 묻는 말을 바꾸지 않습니다", 4))
    return D.slide("ours", els, D.light_bg(n), "[말할 내용] 그대로 복사해 쓰되, 1번의 보기는 과정의 학습목표로 바꾼다.\n[클릭] 1 문항 1~4, 2 문항 5~8, 3 한 달 뒤, 4 결론 띠.\n"
        "[그대로 쓰는 문항]\n1. 현장에서 혼자 할 수 있는 것을 모두 고르십시오. (기체 띄우고 내리기 / 열화상 화면 읽기 / 영상 보며 지휘관에게 보고하기 / 비행 전 점검 / 아직 없음)\n2. 현장에서 가장 먼저 쓸 것은 무엇입니까? (위 보기 + 아직 모르겠다)\n3. 직접 조종한 시간은 어땠습니까? (많이 모자랐다 / 조금 모자랐다 / 알맞았다 / 조금 길었다 / 많이 길었다)\n4. 내용은 얼마나 어려웠습니까? (너무 쉬웠다 / 조금 쉬웠다 / 알맞았다 / 조금 어려웠다 / 너무 어려웠다)\n5. 장비를 기다린 시간은 어땠습니까? (거의 없었다 / 조금 있었다 / 길었다 / 실습에 지장이 있었다)\n6. 교육 전체를 평가해 주십시오. (매우 나쁨 / 나쁨 / 보통 / 좋음 / 매우 좋음)\n7. (선택) 한 시간을 더 준다면 어디에 쓰겠습니까?\n8. (선택) 하나를 뺀다면 무엇을 빼겠습니까?\n"
        "[우리 판단] 여덟 문항은 앞의 기준과 2026년 주관식 의견(기간 · 장비 · 실습)을 바탕으로 새로 쓴 초안이다. 시험해 보지 않았으므로 직원 두세 명에게 먼저 답하게 하고 헷갈리는 말을 고친다.\n[확인 필요] 학교 교육 설문은 교육과정 40 · 시설환경 20 · 교수역량 40 으로 점수를 낸다(운영계획 교안 19쪽). 이 여덟 문항은 그 설문을 대신하지 않는다 — 학교 공통 설문은 그대로 두고 팀이 따로 묻는 보조 설문으로 쓰는 것을 권한다. 함께 돌리면 문항이 늘어나니 담당 부서와 맞춘다.\n" + SCOPE)


@D.add
def donts(n, N):
    p = "dt"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "답을 받아도 쓸 수 없게 만드는 여섯 가지입니다")]
    xs = [("‘및’으로 묶은 문항", "무엇이 문제인지 모른다", "둘로 나누기"), ("‘유익했습니까’", "좋은 답을 부탁한다", "‘어땠습니까’로"), ("모두 ‘그렇다 ~ 아니다’", "한 줄로 내려 찍는다", "정도를 고르게"), ("안 해 본 것도 점수", "평균이 흐려진다", "‘안 해 봄’ 칸 두기"), ("‘활용하시겠습니까’", "앞일은 모른다", "한 달 뒤 몇 번 썼나"), ("평균만 보고하기", "바꿀 것이 안 보인다", "사람 수와 바꿀 것")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=28, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "설문을 돌리기 전에, 두 사람에게 먼저 답하게 해 봅니다", 3))
    return D.slide("donts", els, D.light_bg(n), "[말할 내용] 지금 설문지를 옆에 놓고 여섯 가지가 몇 개나 있는지 세어 본다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[Claude 에게 시킬 말 — 한 번에 점검] ‘이 설문지를 점검해 줘. 둘을 묶은 문항, 답을 이끄는 말, 모두 그렇다 ~ 아니다인 문항, 안 해 본 사람이 고를 칸이 없는 문항, 앞일을 묻는 문항을 찾아 고친 문장과 까닭을 표로 줘. 학교가 정한 공통 문항은 고치지 말고 표시만 해 줘.’\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 설문은 대상이 되는 사람에게 미리 답하게 해 보고 고친다(한 번에 한 명씩 네 차례쯤 권한다).\n[우리 판단] 여섯 가지를 고른 것과 ‘두 사람’. 실제 응답 자료를 AI 에 넣을 때는 이름과 소속을 지운다.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문을 읽은 것과 요약만 본 것을 나눕니다")]
    rows = [("원문 읽음", "닐슨 노먼 그룹 5건 — 좋은 문항 열 가지 · 점수 칸 · 글 문항과 고르는 문항<br>글로 받는 설문 요령 · 설문은 짧게", NAVY), ("초록만", "교육 반응과 배움 · 현장 수행 34편(1997) / 동의형과 내용형 비교(2010)<br>동의형은 5칸(2014) — 원문이 열리지 않거나 유료", "#7C8AA3"),
            ("우리 자료", "「2027년도 드론교육훈련 운영계획(안)」 교안의 설문 점수와 주관식 의견<br>지금 쓰는 설문지 원본은 보지 못함", NAVY), ("우리가 정한 것", "여덟 문항 초안 · 다섯 칸 · 한 달 뒤 · 견본 숫자와 답 (시험하지 않음)<br>외국 자료가 바탕이라 우리말 문항은 먼저 답하게 해 보고 쓰기", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158; els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 390, y + 14, 1400, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 28. — 설문지 원본을 받으면 14쪽을 다시 맞춥니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[출처 주소] nngroup.com/articles/ survey-best-practices · rating-scales · open-ended-questions · qualitative-surveys · keep-online-surveys-short.\n[초록] doi.org/10.1111/j.1744-6570.1997.tb00911.x · doi.org/10.18148/srm/2010.v4i1.2682 · doi.org/10.1177/0049124113509605.\n[검색 요약] 퓨리서치 Writing Survey Questions · 유고브 articles/45308.\n[다음에 볼 것] 설문지 원본을 받아 고치기 전과 후를 견주기, 온라인 설문의 휴대폰 화면.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
