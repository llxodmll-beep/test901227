#!/usr/bin/env python3
# 레퍼런스 045 · 붙이는 안내지와 안내판 — 2026-12-28 (UI · UX 레퍼런스 교안 18회차 · 갈래 U8 화면 글쓰기, 사용자 지정)
# 원문 읽음(2026-12-28): 산업안전보건법 시행규칙 제39조 · 제40조 · 별표 6~9(시행 2026-12-08), 장애인등편의법 시행규칙 별표 1(일부), 국가유산 주변 시설물 등에 대한 공공디자인 지침 별표 2, 닐슨 노먼 그룹 「QR-Code Usability Guidelines」.
# 초록만: Wijayasiri 외(2021), Wogalter 외(1992), O'Neill(1991), Xie 외(2007), Nocon 외(2010). 검색 요약: 미국 접근성 기준(ADA) 표 703.5.5.
# 겹침 대조: 포스터 스타일 006 · 015, 현수막 문구 006 18쪽, 그림의 대체 글 032, QR 옆에 하는 일 030 11쪽, 일정표 044.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("045", "레퍼런스 045 · 붙이는 안내지와 안내판 — 서서 보는 종이의 크기 · 자리 · 문구",
         "덜 붙이기 · 한 장에 할 일 하나 · 거리와 글자 크기 · 금지/경고/지시/안내 · 붙이는 자리 · 갈림길 · 화살표 · QR · 붙인 날과 뗄 날 · 드론교육장에 옮기기", "레퍼런스 045 · 붙이는 안내지와 안내판",
         name="화면 만들기 — 붙이는 안내지와 안내판 (045)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; DK = "#13264A"; AMB = "#FFB37A"; BLU = "#8FA3C2"
SR, SY, SB, SG = "#C4281C", "#F2B705", "#1F5FA8", "#1B7A4B"   # 안전표지의 빨강 · 노랑 · 파랑 · 녹색(화면용 어림 — 표지 색도 기준값이 아니다)
SRC = "[출처] 원문 읽음(2026-12-28): 산업안전보건법 시행규칙 제39 · 40조와 별표 6~9 · 장애인등편의법 시행규칙 별표 1 · 국가유산 공공디자인 지침 별표 2 · 닐슨 노먼 그룹 QR 안내. 초록만: Wijayasiri(2021) · Wogalter(1992) · O'Neill(1991) · Xie(2007) · Nocon(2010). 검색 요약: 미국 접근성 기준 표 703.5.5."
SCOPE = "[확인 범위] 연구는 모두 외국 것이고 병원 · 대학 · 역에서 했다. 우리 교육장에서 시험하지 않았다. 견본의 장소 · 날짜 · 문구는 가상이다."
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


def cell(p, x, y, w, h, t, f=WHITE, c=INK, fs=26, wt=800, **kw):
    o = dict(rd=0, anim="fade"); o.update(kw)
    return T(p, x, y, w, h, t, fs=fs, color=c, weight=wt, align="center", valign="middle", fill=f, radius=8, pad=2, lh=1.2, **o)


def paper(p, x, y, w, h, st=GRY, **kw):
    o = dict(rd=0, anim="fade"); o.update(kw)
    return S(p, x, y, w, h, WHITE, radius=4, stroke=st, sw=3, **o)


def ban(p, x, y, d, **kw):
    """금지 모양 — 빨간 고리와 빗금"""
    o = dict(rd=0, anim="fade"); o.update(kw); b = round(d * 0.1)
    return [S(p, x, y, d, d, WHITE, shape="ellipse", radius=0, stroke=SR, sw=b, **o), S(p, x + round(d * 0.1), y + round(d / 2 - b / 2), round(d * 0.8), b, SR, shape="rect", radius=0, rot=45, **o)]


def warn(p, x, y, d, **kw):
    o = dict(rd=0, anim="fade"); o.update(kw)
    return [T(p, x - 20, y - 20, d + 40, d + 30, "▲", fs=round(d * 1.12), color=SY, weight=900, align="center", valign="middle", lh=1.0, pad=0, **o), T(p, x, y + round(d * 0.2), d, round(d * 0.7), "!", fs=round(d * 0.5), color=INK, weight=900, align="center", valign="middle", lh=1.0, pad=0, **o)]


@D.add
def cover(n, N):
    p = "cv"
    return D.slide("cover", [T(p, 110, 150, 900, 44, "레퍼런스 · 화면 만들기 · 045 · 2026. 12. 28.", fs=26, color=AMB, weight=700, anim="fade"),
        T(p, 110, 214, 900, 270, "붙이는 안내지와<br>안내판", fs=104, color=WHITE, weight=900, lh=1.2, anim="rise", dur=0.7),
        T(p, 110, 560, 860, 130, "걸어가며 몇 초 보는 종이는<br>크기 · 자리 · 문구가 달라야 합니다", fs=32, color="#C9D3E6", weight=500, lh=1.5, anim="fade", delay=0.3),
        T(p, 110, 966, 1000, 44, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=26, color="#C9D3E6", weight=600, anim="fade"),
        S(p, 1180, 170, 560, 740, WHITE, radius=6, rd=0, anim="rise", dur=0.6), S(p, 1180, 170, 560, 150, ORG, shape="rect", radius=0, rd=0, anim="fade"),
        T(p, 1200, 180, 520, 130, "드론 교육장", fs=56, color=WHITE, weight=900, align="center", valign="middle", lh=1.0, rd=0, anim="fade"),
        S(p, 1300, 380, 320, 200, NAVY, shape="arrow", radius=0, rd=0, anim="wipe", dur=0.6, delay=0.3),
        T(p, 1200, 620, 520, 130, "오른쪽 문", fs=84, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, rd=0, anim="fade"),
        T(p, 1200, 780, 520, 70, "견본(가상)", fs=28, color=MUT, weight=700, align="center", valign="middle", lh=1.0, rd=0, anim="fade")],
        D.dark_bg(), "[말할 내용] 화면은 앉아서 읽지만 벽의 종이는 서서, 걸으며 본다. 문서를 그대로 뽑아 붙이면 안 읽힌다.\n[함께 볼 것] 포스터 스타일은 006 · 015, QR 옆에 하는 일을 쓰는 법은 030, 일정표는 044.\n" + SRC)


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 아홉 가지") + [D.H1(p, "덜 붙이고, 크게 쓰고, 할 일이 생기는 곳에 붙입니다")]
    G = [("문구", NAVY, ["벽의 종이부터 줄이기", "한 장에 할 일 하나", "금지 · 경고 · 지시 · 안내 나누기"]), ("크기와 자리", ORG, ["읽는 거리로 글자 크기 정하기", "할 일이 생기는 곳에", "정면에, 가리지 않게"]), ("길과 관리", GRN, ["갈림길마다 방향 하나", "QR 은 거리의 10분의 1", "붙인 날 · 뗄 날 · 담당"])]
    for k, (t, c, li) in enumerate(G):
        x = 110 + k * 573
        els += [D.card(p, x, 244, 553, 620, step=k + 1, anim="rise", dur=0.45), S(p, x, 244, 553, 12, c, shape="rect", radius=0, rd=0, step=k + 1, anim="fade"), T(p, x + 28, 284, 497, 76, t, fs=46, color=c, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", rk=k * 5 + 1)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 392 + j * 150, 497, 126, s, fs=32, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=16, lh=1.35, step=k + 1, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 5 + 2 + j))
    els += last(D.band(p, "서서 3초 안에 할 일이 읽히지 않으면 다시 만듭니다", 4))
    return D.slide("summary", els, D.light_bg(n), "[말할 내용] 처음 하나만 기억한다면 ‘덜 붙이기’다.\n[클릭] 1 문구, 2 크기와 자리, 3 길과 관리, 4 결론 띠.\n[우리 판단] 아홉으로 묶은 것과 ‘3초’는 우리가 정한 점검 기준이다. 연구 숫자가 아니다.\n" + SRC)


@D.add
def less(n, N):
    p = "le"; els = D.chrome(n, N, "덜 붙이기") + [D.H1(p, "벽에 붙인 종이는 생각보다 잘 읽히지 않습니다")]
    for k, (v, t, c) in enumerate([(23, "붙어 있던 포스터를<br>3개 이상 떠올린 사람", NAVY), (34, "쓸모 있는 주제를<br>하나도 못 찾은 사람", RED)]):
        y = 244 + k * 262; o = dict(step=k + 1)
        els += [D.card(p, 110, y, 1040, 246, anim="rise", dur=0.45, **o), T(p, 134, y + 22, 320, 130, f"{v}%", fs=112, color=c, weight=900, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 3 + 1, **o), T(p, 480, y + 26, 640, 122, t, fs=36, color=INK, weight=800, valign="middle", lh=1.4, anim="fade", rk=k * 3 + 2, **o),
                S(p, 146, y + 176, 968, 36, GRY2, radius=8, rd=0, anim="fade", **o), S(p, 146, y + 176, round(9.68 * v), 36, c, radius=8, rd=0, anim="wipe", dur=0.6, **o)]
    els += [T(p, 110, 772, 1040, 92, "외국 병원 병동의 직원 68명 · 보호자 32명 조사(2021)", fs=28, color=MUT, weight=700, align="center", valign="middle", fill=PALE, radius=14, pad=0, lh=1.2, step=2, anim="fade", rk=8),
            D.card(p, 1180, 244, 630, 620, step=3, anim="rise", dur=0.45), T(p, 1208, 262, 574, 64, "붙이기 전에 뗄 것", fs=38, color=ORG, weight=900, valign="middle", lh=1.0, step=3, anim="fade", rk=10)]
    for j, s in enumerate(["날짜가 지난 것", "같은 말을 두 번 붙인 것", "아무도 담당하지 않는 것", "바래거나 찢어진 것"]): els += ck(p, 1208, 366 + j * 122, True, ORG, step=3) + [T(p, 1270, 344 + j * 122, 510, 84, s, fs=33, color=INK, weight=800, valign="middle", lh=1.2, step=3, anim="fade", delay=round(j * 0.08, 2), rk=11 + j)]
    els += last(D.band(p, "한 장을 붙이려면 먼저 한 장을 뗍니다", 4))
    return D.slide("less", els, D.light_bg(n), "[말할 내용] 붙이는 쪽은 ‘알렸다’고 생각하지만, 보는 쪽은 벽지로 본다.\n[클릭] 1 23%, 2 34%, 3 뗄 것, 4 결론 띠.\n[Claude 에게 시킬 말] ‘우리 교육장 벽을 찍은 사진이야. 붙어 있는 종이를 모두 적고, 날짜가 지난 것 · 겹치는 것 · 담당이 없는 것을 표시해서 뗄 순서를 정해 줘.’\n"
        "[초록 — Wijayasiri 외 2021] 노인 병동 세 곳에서 100명(직원 68명, 환자 가족 32명)에게 물었다. 3개 이상 떠올린 사람이 23%, 지금 붙은 것 가운데 쓸모 있는 주제를 하나도 못 찾은 사람이 34%. 연구자들은 대부분 벽의 정보를 읽지 않는다고 결론지었다. 학술대회 초록이고 한 병원의 결과다.\n"
        "[우리 판단] 뗄 것 네 가지, ‘한 장 붙이면 한 장 떼기’.\n" + SRC)


@D.add
def one(n, N):
    p = "on"; els = D.chrome(n, N, "한 장에 할 일 하나") + [D.H1(p, "제목은 ‘안내’가 아니라 지금 할 일로 씁니다")]
    els += mock(p, "견본 — 배터리 충전 자리 (가상)") + [cap(p, 136, 306, 390, "문서를 그대로 뽑은 것", False), paper(p, 150, 356, 362, 490), T(p, 166, 372, 330, 50, "배터리 관련 안내", rd=0, fs=28, color=INK, weight=800, align="center", valign="middle", lh=1.0, anim="fade")]
    for j in range(13): els.append(S(p, 176, 444 + j * 29, 310 if j % 4 != 3 else 190, 12, GRY2, radius=4, rd=0, anim="fade"))
    els += [cap(p, 556, 306, 390, "할 일 하나", True, step=1), paper(p, 570, 356, 362, 490, GRN, step=1), T(p, 584, 376, 334, 180, "배터리는<br>여기서만<br>충전", rd=0, fs=46, color=NAVY, weight=900, align="center", valign="middle", lh=1.25, step=1, anim="fade"),
            T(p, 584, 582, 334, 120, "부풀었으면<br><b>충전 멈추고 교관 호출</b>", rd=0, fs=28, color=INK, weight=700, align="center", valign="middle", fill=SY, radius=8, pad=4, lh=1.35, step=1, anim="fade"), T(p, 584, 728, 334, 100, "담당 ○○○ · 내선 ○○○○<br>붙인 날 ○. ○.", rd=0, fs=24, color=MUT, weight=700, align="center", valign="middle", lh=1.4, step=1, anim="fade")]
    els += panel(p, "벽 · 문 · 장비에 붙이는 모든 종이. 할 일이 둘이면 두 장으로 나눠 각각의 자리에 붙인다.",
                 "‘안내’ · ‘유의사항’ · ‘협조 요청’이라는 제목. 까닭과 근거를 앞에 길게 쓰기.",
                 "이 안내문을 벽에 붙일 한 장으로 줄여 줘. 큰 글씨 한 줄은 할 일, 그 아래 한 줄은 예외, 맨 아래는 담당과 날짜만.")
    els += D.band(p, "나머지 내용은 책상 위 문서나 QR 너머로 보냅니다", 3)
    return D.slide("one", els, D.light_bg(n), "[말할 내용] 왼쪽도 틀린 말은 하나도 없다. 다만 서서 읽을 사람이 없다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n[우리 자료] 운영계획 교안 24쪽: 배터리는 지정 구역에서 충전, 이상 배터리는 격리, 소화기구 비치.\n"
        "[우리 판단] 한 장에 할 일 하나, 세 단(할 일 · 예외 · 담당)과 견본 문구. 부푼 배터리를 어떻게 다룰지는 우리 안전수칙과 제조사 설명서로 확정해 바꿔 넣는다(확인 필요).\n[함께 볼 것] 단추와 확인 창의 문구는 033.\n" + SCOPE)


@D.add
def size(n, N):
    p = "sz"; els = D.chrome(n, N, "읽는 거리와 글자 크기") + [D.H1(p, "글자 크기는 종이가 아니라 읽는 거리로 정합니다")]
    els.append(D.card(p, 110, 240, 1130, 630, anim="fade")); els.append(T(p, 136, 252, 1070, 50, "글자의 실제 높이 — 이보다 크게 (미국 기준 · 영어 글자)", fs=30, color=NAVY, weight=900, valign="middle", lh=1.0, anim="fade", rk=1))
    for k, (d, mm, w) in enumerate([("1.8 m", 16, "문 앞"), ("3 m", 28, "방 안"), ("5 m", 49, "복도"), ("10 m", 102, "긴 복도 끝")]):
        x = 150 + k * 272; h = round(mm * 3.6); o = dict(step=1, delay=round(k * 0.1, 2))
        els += [S(p, x + 56, 740 - h, 140, h, ORG if k == 2 else BLU, radius=6, shape="rect", rd=0, anim="wipe", dur=0.5, **o), T(p, x, 740 - h - 66, 252, 60, f"{mm} mm", fs=42, color=ORG if k == 2 else NAVY, weight=900, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 3 + 3, **o),
                T(p, x, 750, 252, 56, d, fs=38, color=INK, weight=900, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 3 + 2, **o), T(p, x, 806, 252, 46, w, fs=28, color=MUT, weight=700, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 3 + 4, **o)]
    els += [D.card(p, 1270, 240, 540, 630, step=2, anim="rise", dur=0.45), T(p, 1294, 256, 492, 56, "A4 세로, 한 줄에 드는 글자", fs=32, color=ORG, weight=900, valign="middle", lh=1.0, step=2, anim="fade", rk=20)]
    for k, (a, b) in enumerate([("3 m", "약 6자"), ("5 m", "약 3자")]): els += [T(p, 1294, 332 + k * 116, 180, 100, a, fs=36, color=NAVY, weight=900, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.0, step=2, anim="fade", rk=21 + k * 2), T(p, 1490, 332 + k * 116, 296, 100, b, fs=46, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, step=2, anim="fade", rk=22 + k * 2)]
    els += [T(p, 1294, 580, 492, 270, "복도에서 읽힐 안내는 A4에 안 들어갑니다.<br><b>A3로 키우거나, 말을 줄이거나, 여러 장을 이어 붙입니다.</b>", fs=30, color=INK, weight=600, valign="middle", lh=1.5, fill=SOFT, radius=14, pad=22, step=2, anim="fade", rk=26)]
    els += last(D.band(p, "인쇄한 뒤 자로 재고, 그 거리에 서서 읽어 봅니다", 3))
    return D.slide("size", els, D.light_bg(n), "[말할 내용] 포인트 숫자는 글꼴마다 실제 높이가 다르다. 뽑아서 자로 재는 것이 가장 확실하다.\n[클릭] 1 거리별 높이, 2 A4 한 줄, 3 결론 띠.\n[Claude 에게 시킬 말] ‘5m 떨어진 복도에서 읽힐 안내야. 글자 실제 높이가 49mm 이상 되게 문구를 줄이고, A4 몇 장이나 A3가 필요한지 알려 줘.’\n"
        "[검색 요약 — 미국 접근성 기준 표 703.5.5] 글자 밑이 바닥에서 1,015~1,780mm 높이에 있을 때: 거리 1,830mm 미만은 높이 16mm 이상, 그보다 멀면 305mm 마다 3.2mm 를 더한다. 원문 사이트는 열지 못하고 검색 결과에서 읽었다.\n"
        "[계산] 3m: 16 + (3000−1830)÷305×3.2 = 28.3 / 5m: 16 + 10.4×3.2 = 49.3 / 10m: 16 + 26.8×3.2 = 101.7mm. A4 세로에서 양쪽 10mm 를 빼면 190mm: 190÷28.3 = 6.7자, 190÷49.3 = 3.9자(글자 너비 = 높이로 어림).\n"
        "[주의] 이 기준은 영어 대문자 I 의 높이다. 한글은 획이 많아 더 커야 할 수 있다(확인 필요). 우리나라 건물의 의무 기준이 아니다.\n[사실 — 국가유산 공공디자인 지침 별표 2] 바깥 길찾기 안내판의 최소 글자 크기는 제목 150포인트 · 본문 110포인트다.\n" + SRC)


@D.add
def kinds(n, N):
    p = "kd"; els = D.chrome(n, N, "금지 · 경고 · 지시 · 안내") + [D.H1(p, "네 가지는 색과 모양이 정해져 있으니 그대로 씁니다")]
    K = [("금지", "하지 마세요", "조종구역 출입 금지", "12.5 cm", SR), ("경고", "위험이 있습니다", "머리 위 비행", "모양별로 다름", "#8A6500"), ("지시", "이렇게 하세요", "안전모 쓰고 입장", "12.5 cm", SB), ("안내", "여기 있습니다", "비상구 · 응급구호", "11.2 cm", SG)]
    for k, (t, m, ex, cm, c) in enumerate(K):
        x = 110 + k * 430; o = dict(step=k + 1)
        els += [D.card(p, x, 240, 410, 530, anim="rise", dur=0.45, **o), T(p, x + 20, 460, 370, 66, t, fs=48, color=c, weight=900, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 5 + 1, **o), T(p, x + 20, 530, 370, 54, m, fs=32, color=INK, weight=800, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 5 + 2, **o), T(p, x + 20, 602, 370, 66, ex, fs=29, color=NAVY, weight=700, align="center", valign="middle", fill=PALE, radius=10, pad=0, lh=1.0, anim="fade", rk=k * 5 + 3, **o), T(p, x + 20, 684, 370, 66, ("5 m 에서 " + cm + " 이상") if k != 1 else "모양별 12.5 · 17 cm 이상", fs=27, color=MUT, weight=800, align="center", valign="middle", lh=1.2, anim="fade", rk=k * 5 + 4, **o)]
        if k == 0: els += ban(p, x + 115, 264, 180, **o)
        elif k == 1: els += warn(p, x + 115, 264, 180, **o)
        elif k == 2: els.append(T(p, x + 115, 264, 180, 180, "✓", fs=96, color=WHITE, weight=900, align="center", valign="middle", fill=SB, radius=90, pad=0, lh=1.0, rd=0, anim="fade", **o))
        else: els += [S(p, x + 115, 264, 180, 180, SG, shape="rect", radius=0, rd=0, anim="fade", **o), S(p, x + 145, 304, 120, 100, WHITE, shape="arrow", radius=0, rd=0, anim="fade", **o)]
    els += [T(p, 110, 786, 1700, 82, "그림은 직접 지어내지 말고 법령 · 국가표준의 그림을 쓰고, 아래에 글을 함께 적습니다", fs=31, color=NAVY, weight=800, align="center", valign="middle", fill=SOFT, radius=14, pad=0, lh=1.2, step=4, anim="fade", rk=30)]
    els += last(D.band(p, "빨강 · 노랑 · 파랑 · 녹색은 꾸밈이 아니라 뜻입니다", 5))
    return D.slide("kinds", els, D.light_bg(n), "[말할 내용] 안내지 제목을 예쁘게 하려고 빨강을 쓰면, 정말 금지할 때 쓸 색이 없어진다.\n[클릭] 1 금지, 2 경고, 3 지시, 4 안내 + 그림, 5 결론 띠.\n[Claude 에게 시킬 말] ‘이 교육장 안내 문구를 금지 · 경고 · 지시 · 안내로 나누고, 산업안전보건법 시행규칙 별표 6에 맞는 표지가 있으면 번호를 적어 줘. 없으면 글로만 써 줘.’\n"
        "[사실 — 산업안전보건법 시행규칙, 시행 2026-12-08] 별표 7 · 8: 금지는 흰 바탕에 빨간 모형, 경고는 노란 바탕에 검은 모형(화학물질 경고는 다름), 지시는 파란 바탕에 흰 그림, 안내는 녹색과 흰색. 별표 9: 표지 크기는 알아봐야 하는 거리 L 에 비례 — 금지 · 지시 지름 0.025L 이상, 안내 0.0224L 이상, 경고는 모형에 따라 0.034L 또는 0.025L 이상. 제40조: 그림은 표지 전체 규격의 30% 이상. 별표 6 비고: 28종은 국가표준 KS S ISO 7010 표지로 바꿔 쓸 수 있다.\n"
        "[계산] L = 5m: 0.025×500 = 12.5cm, 0.0224×500 = 11.2cm, 0.034×500 = 17cm.\n[확인 필요] 소방학교 교육장이 이 규칙의 표지 설치 의무 대상인지는 확인하지 않았다. 크기와 색의 참고 기준으로 쓴다.\n[우리 판단] 화면의 도형은 뜻을 보이려고 그린 것이고 정식 표지 그림이 아니다. 문구는 가상이다.\n" + SRC)


@D.add
def place(n, N):
    p = "pl"; els = D.chrome(n, N, "붙이는 자리 — 할 일이 생기는 곳") + [D.H1(p, "주의는 빈 벽이 아니라 그 일을 하는 자리에 둡니다")]
    els += mock(p, "견본 — 배터리 충전대 (가상)")
    els += [S(p, 136, 700, 808, 14, GRY, shape="rect", radius=0, rd=0, anim="fade"), S(p, 560, 530, 330, 170, "#5F7AA6", radius=10, rd=0, anim="fade"), T(p, 560, 600, 330, 90, "충전대", rd=0, fs=32, color=WHITE, weight=800, align="center", valign="middle", lh=1.0, anim="fade"),
            paper(p, 156, 326, 260, 330, SR), T(p, 166, 346, 240, 290, "충전 전<br>배터리<br>확인", rd=0, fs=46, color=INK, weight=900, align="center", valign="middle", lh=1.3, anim="fade"), cap(p, 140, 726, 300, "맞은편 벽에 크게", False),
            paper(p, 610, 440, 230, 130, GRN, step=1), T(p, 614, 444, 222, 122, "꽂기 전<br>부풀었나 확인", rd=0, fs=31, color=NAVY, weight=900, align="center", valign="middle", lh=1.3, step=1, anim="fade"), cap(p, 540, 726, 370, "꽂는 손 바로 앞에 작게", True, step=1),
            T(p, 136, 784, 808, 70, "문 → 손잡이 옆 · 장비 → 스위치 옆 · 계단 → 첫 칸 앞", rd=0, fs=29, color=NAVY, weight=800, align="center", valign="middle", fill=SOFT, radius=10, pad=0, lh=1.0, step=1, anim="fade")]
    els += panel(p, "장비 · 문 · 스위치처럼 손이 가는 곳이 있을 때. 순서가 있는 일은 순서지 안에 주의를 끼워 넣는다.",
                 "눈에 잘 띄는 빈 벽이라고 붙이기. 입구 한곳에 모든 주의를 모아 붙이기.",
                 "이 주의 문구마다 사람이 그 행동을 하기 바로 앞의 자리를 적어 줘. 한 자리에 두 장이 넘으면 합치거나 빼 줘.")
    els += D.band(p, "붙일 곳은 ‘보이는 곳’이 아니라 ‘하기 바로 앞’입니다", 3)
    return D.slide("place", els, D.light_bg(n), "[말할 내용] 충전하는 사람은 벽이 아니라 단자를 본다.\n[클릭] 1 바른 자리 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[초록 — Wogalter 외 1992] 화학 실험 과제에서 보호구를 쓰라는 주의를, 작업 설명 안에 넣은 쪽이 가까이에 더 크게 붙인 표지보다 뚜렷하게 더 지켜졌다. 두 번째 실험에서도 자리의 효과가 같았고, 그림을 더한 효과는 뚜렷하지 않았다.\n"
        "[초록 — Nocon 외 2010] 계단을 쓰자는 문구를 고르는 자리에 붙인 연구 25건을 모아 보니, 에스컬레이터 옆에서는 32개 결과 가운데 28개가 늘었고 승강기 옆에서는 10개 가운데 3개만 늘었다. 자리에 붙였다고 늘 통하는 것은 아니다.\n"
        "[우리 판단] 문 · 장비 · 계단의 자리와 견본. 첫 연구는 표지와 작업 설명서를 견준 것이고, 우리 견본처럼 장비에 붙인 종이를 시험한 것은 아니다.\n" + SRC)


@D.add
def view(n, N):
    p = "vw"; els = D.chrome(n, N, "보이는 방향과 높이") + [D.H1(p, "걸어오는 사람의 정면에, 가리는 것 없이 붙입니다")]
    # 위에서 본 복도
    els += [D.card(p, 110, 240, 1080, 630, anim="fade"), T(p, 136, 252, 700, 46, "위에서 본 복도 (가상)", fs=28, color=MUT, weight=700, valign="middle", lh=1.0, rd=0, anim="fade"),
            S(p, 150, 330, 820, 12, GRY, shape="rect", radius=0, rd=0, anim="fade"), S(p, 150, 600, 820, 12, GRY, shape="rect", radius=0, rd=0, anim="fade"), S(p, 1130, 330, 12, 282, GRY, shape="rect", radius=0, rd=0, anim="fade"),
            S(p, 190, 440, 64, 64, NAVY, shape="ellipse", radius=0, rd=0, anim="fade"), S(p, 270, 454, 130, 36, BLU, shape="arrow", radius=0, rd=0, anim="fade"),
            S(p, 560, 344, 180, 18, SR, shape="rect", radius=0, rd=0, step=1, anim="fade"), T(p, 470, 376, 360, 90, "옆 벽 — 비스듬해서<br>짧은 거리에서만 읽힘", fs=28, color=RED, weight=800, align="center", valign="middle", lh=1.35, step=1, anim="fade", rk=2),
            S(p, 1106, 400, 24, 140, GRN, shape="rect", radius=0, rd=0, step=2, anim="fade"), T(p, 850, 420, 246, 100, "정면 벽 —<br>멀리서부터 읽힘", fs=28, color=GRN, weight=800, align="right", valign="middle", lh=1.35, step=2, anim="fade", rk=3),
            T(p, 150, 640, 1000, 96, "정면 벽이 없으면 <b>벽에서 튀어나온 판</b>이나 <b>천장 걸이</b>로 정면을 만듭니다", fs=30, color=INK, weight=600, align="center", valign="middle", fill=SOFT, radius=12, pad=10, lh=1.3, step=2, anim="fade", rk=4),
            T(p, 150, 754, 1000, 92, "튀어나온 것은 바닥에서 0.6~2.1 m 높이면 벽에서 10 cm 이내", fs=30, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.2, step=2, anim="fade", rk=5)]
    els += [D.card(p, 1220, 240, 590, 630, step=3, anim="rise", dur=0.45), T(p, 1246, 256, 538, 60, "붙인 뒤 서서 볼 것", fs=36, color=ORG, weight=900, valign="middle", lh=1.0, step=3, anim="fade", rk=10)]
    for j, s in enumerate(["문을 열면 가려지나", "사람이 서 있으면 가려지나", "불빛이 비쳐 하얗게 뜨나", "앉은 사람 · 키 작은 사람도 보이나", "떨어지거나 흔들리나"]): els += ck(p, 1246, 354 + j * 100, False, step=3) + [T(p, 1304, 334 + j * 100, 490, 80, s, fs=29, color=INK, weight=800, valign="middle", lh=1.25, step=3, anim="fade", delay=round(j * 0.06, 2), rk=11 + j)]
    els += last(D.band(p, "붙이는 사람 자리가 아니라, 걸어오는 사람 자리에서 봅니다", 4))
    return D.slide("view", els, D.light_bg(n), "[말할 내용] 붙이는 사람은 늘 정면 1m 앞에 있다. 볼 사람은 10m 밖에서 옆으로 지나간다.\n[클릭] 1 옆 벽, 2 정면과 튀어나온 판, 3 점검 다섯, 4 결론 띠.\n[Claude 에게 시킬 말] ‘이 복도 평면도에서 입구부터 교육장까지 걸어갈 때 정면으로 보이는 벽을 표시하고, 안내지를 붙일 자리를 세 곳만 골라 줘.’\n"
        "[초록 — Xie 외 2007] 표지를 읽을 수 있는 거리는 보는 각도에 따라 달라진다는 것을 모형과 실험으로 보였다. 비상구 표지 연구다. 초록에는 각도별 숫자가 없다.\n"
        "[사실 — 장애인등편의법 시행규칙 별표 1 제7호] 통로 바닥에서 0.6~2.1m 높이의 벽에서 튀어나온 물체는 0.1m 이하로 할 수 있고, 통로 위쪽은 2.1m 이상을 비워야 한다. 같은 별표는 문 옆 점자표지판을 1.5m 높이에 붙이도록 정한다(점자표지판 규정이며 일반 안내지 규정은 아니다).\n"
        "[사실 — 산업안전보건법 시행규칙 제39조] 안전보건표지는 쉽게 알아볼 수 있는 곳에, 흔들리거나 쉽게 파손되지 않게 붙인다.\n[우리 판단] 점검 다섯 가지. 복도 그림은 가상이고 비율이 정확하지 않다. 비상구 · 소화기 · 유도등을 가리지 않는다.\n" + SRC)


@D.add
def junction(n, N):
    p = "jn"; els = D.chrome(n, N, "길 안내 — 갈림길마다") + [D.H1(p, "방향을 정해야 하는 갈림길마다 화살표를 붙입니다")]
    els += mock(p, "견본 — 정문에서 교육장까지 (가상)")
    ro = dict(shape="rect", radius=0, rd=0, anim="fade")
    els += [S(p, 170, 740, 420, 50, GRY2, **ro), S(p, 540, 440, 50, 350, GRY2, **ro), S(p, 540, 440, 350, 50, GRY2, **ro), S(p, 540, 330, 50, 120, GRY2, **ro), S(p, 580, 740, 330, 50, GRY2, **ro),
            T(p, 136, 670, 130, 56, "정문", rd=0, fs=29, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, anim="fade"), T(p, 800, 356, 150, 70, "교육장", rd=0, fs=31, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=8, pad=0, lh=1.0, anim="fade")]
    for k, (x, y, t, rx, ry) in enumerate([(565, 765, "왼쪽으로", 300, 800), (565, 465, "오른쪽으로", 310, 440), (845, 465, "여기입니다", 740, 510)]):
        dl = round(k * 0.15, 2); els += [T(p, x - 32, y - 32, 64, 64, str(k + 1), rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=32, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl), T(p, rx, ry, 210, 50, t, rd=0, fs=29, color=ORG, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=dl)]
    x = 1000
    els += [D.card(p, x, 240, 810, 630, step=2, anim="rise", dur=0.45), T(p, x + 28, 256, 754, 56, "표지를 붙이자 — 대학 건물 실험(1991)", fs=31, color=NAVY, weight=900, valign="middle", lh=1.0, step=2, anim="fade", rk=10)]
    for k, (v, t) in enumerate([("−50%", "잘못 돈 횟수"), ("−62%", "되돌아간 횟수"), ("+13%", "걷는 빠르기")]): els += [T(p, x + 28, 330 + k * 112, 300, 98, v, fs=62, color=ORG if k < 2 else NAVY, weight=900, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.0, step=2, anim="fade", delay=round(k * 0.08, 2), rk=11 + k * 2), T(p, x + 356, 330 + k * 112, 430, 98, t, fs=36, color=INK, weight=800, valign="middle", lh=1.2, step=2, anim="fade", delay=round(k * 0.08, 2), rk=12 + k * 2)]
    els += [D.tag(p, x + 28, 682, 290, "Claude 에게 시킬 말\u200b\u200b\u200b\u200b\u200b\u200b\u200b", fill=ORG, step=3, anim="fade", rk=20), D.code(p, x + 28, 726, 754, 128, "정문부터 교육장까지 방향을 정해야 하는 곳을 모두 적고, 곳마다 붙일 한 줄과 화살표 방향을 정해 줘.", fs=24, step=3, anim="rise", dur=0.5, rk=21)]
    els += last(D.band(p, "길을 모르는 사람과 함께 걸으며, 멈춘 곳에 붙입니다", 4))
    return D.slide("junction", els, D.light_bg(n), "[말할 내용] 약도는 외워야 하지만 화살표는 외울 것이 없다. 곧장 가는 긴 길에는 중간에 ‘맞게 가고 있음’을 한 번 더 붙인다.\n[클릭] 1 갈림길 셋, 2 실험 결과, 3 시킬 말, 4 결론 띠.\n[언제 쓰나 · 피할 때] 처음 오는 교육생이 있을 때. 갈림길이 아닌 곳에 방향을 늘어놓지 않는다.\n"
        "[초록 — O'Neill 1991] 대학 건물 다섯 곳에서 표지 없음 · 글 표지 · 그림 표지를 견줬다. 표지를 더하자 걷는 빠르기 13% 늘고, 잘못 돈 것 50%, 되돌아간 것 62% 줄었다. 다만 복잡한 건물은 표지가 있어도 표지 없는 단순한 건물보다 낫지 않았다.\n"
        "[함께 본 것 — Tzeng · Huang 2009 초록] 병원에서 24명이 길을 찾을 때, 갈림길에서 가장 많이 한 행동은 ‘멈춤’이고 주로 방향 표지를 봤다.\n[우리 판단] 견본 약도(가상, 우리 학교 배치가 아님)와 ‘멈춘 곳에 붙이기’. 입구 약도와 갈림길 화살표를 직접 견준 실험은 찾지 못했다.\n" + SRC)


@D.add
def arrow(n, N):
    p = "aw"; els = D.chrome(n, N, "화살표와 글") + [D.H1(p, "화살표만으로는 모자라니 가는 곳을 글로 함께 씁니다")]
    els += mock(p, "견본 — 갈림길에 붙이는 한 장 (가상)")
    els += [cap(p, 136, 306, 808, "무엇이 어느 쪽인지 다시 봐야 한다", False), paper(p, 200, 350, 680, 176), T(p, 216, 362, 648, 152, "교육장 · 강의실 · 화장실 → ← 충전실", rd=0, fs=36, color=INK, weight=700, align="center", valign="middle", lh=1.3, anim="fade"),
            cap(p, 136, 544, 808, "한 줄에 한 곳, 화살표는 가는 쪽 끝에", True, step=1), paper(p, 200, 588, 680, 266, GRN, step=1)]
    for k, (t, left) in enumerate([("드론 교육장", False), ("화장실", False), ("충전실", True)]):
        y = 598 + k * 82; els += [T(p, 310 if left else 226, y, 540 if left else 480, 78, t, rd=0, fs=44, color=NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade"), S(p, 222 if left else 760, y + 14, 76 if left else 96, 50, ORG, shape="arrow", radius=0, rd=0, step=1, anim="fade", **({"rot": 180} if left else {}))]
    els += panel(p, "방향이 둘 이상 갈리는 곳. 자주 가는 곳을 위에 두고, 한 장에 네 줄을 넘기지 않는다.",
                 "글 없이 화살표만 붙이기. 아래로 향한 화살표(‘뒤로’인지 ‘아래층’인지 모름). 장마다 이름을 다르게 쓰기.",
                 "이 갈림길에 붙일 한 장을 만들어 줘. 한 줄에 한 곳, 이름은 교육 안내문과 똑같이, 화살표는 가는 방향 끝에 둬 줘.")
    els += D.band(p, "안내문에 적은 이름과 문에 붙은 이름이 같아야 합니다", 3)
    return D.slide("arrow", els, D.light_bg(n), "[말할 내용] 안내문에는 ‘제1실습장’, 문에는 ‘드론 교육장’이면 도착하고도 못 들어온다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[초록 — O'Neill 1991] 그림 표지는 걷는 빠르기를 가장 높였고, 글 표지는 잘못 돌기와 되돌아가기를 줄이는 데 가장 효과가 있었다. 둘을 함께 쓴 경우를 시험했다는 말은 초록에 없다.\n[우리 판단] 그래서 화살표와 글을 함께 쓴다. 네 줄, 자주 가는 곳 먼저, 아래 화살표 피하기도 우리 기준이다.\n"
        "[사실 — 국가유산 공공디자인 지침 별표 2] 안내 글에서 방향은 보는 사람의 관점에 따라 정하고, 동서남북은 되도록 적지 않는다(국가유산 안내판 기준).\n" + SRC)


@D.add
def qr(n, N):
    p = "qr"; els = D.chrome(n, N, "QR 안내지") + [D.H1(p, "QR 은 찍는 거리의 10분의 1보다 크게 넣습니다")]
    els += mock(p, "QR 한 변의 길이")
    for k, (d, s, w, px) in enumerate([("20 cm", "2 cm", "책상 위", 60), ("50 cm", "5 cm", "벽 앞", 110), ("1 m", "10 cm", "줄 서서", 170), ("2 m", "20 cm", "자리에서", 250)]):
        x = 136 + [0, 150, 320, 540][k]; W = [140, 160, 210, 268][k]; o = dict(step=1, delay=round(k * 0.08, 2)); cx = x + (W - px) // 2; y = 620 - px; q = round(px * 0.28)
        els.append(S(p, cx, y, px, px, WHITE, radius=2, shape="rect", stroke=INK, sw=3, rd=0, anim="fade", **o))
        for a, b in [(0, 0), (px - q, 0), (0, px - q)]: els.append(S(p, cx + a, y + b, q, q, INK, radius=0, shape="rect", rd=0, anim="fade", **o))
        for a, b in [(.42, .1), (.55, .3), (.4, .45), (.6, .55), (.8, .45), (.45, .75), (.72, .78), (.12, .45)]: els.append(S(p, round(cx + a * px), round(y + b * px), round(px * .11), round(px * .11), INK, radius=0, shape="rect", rd=0, anim="fade", **o))
        els += [T(p, x, 636, W, 56, s, fs=36, color=ORG, weight=900, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 3 + 2, **o), T(p, x, 692, W, 48, d, fs=29, color=INK, weight=800, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 3 + 1, **o), T(p, x, 738, W, 44, w, fs=26, color=MUT, weight=700, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 3 + 3, **o)]
    els.append(T(p, 136, 792, 808, 64, "아무리 가까워도 2 cm 보다 작게 넣지 않습니다", rd=0, fs=29, color=NAVY, weight=800, align="center", valign="middle", fill=SOFT, radius=10, pad=0, lh=1.0, step=1, anim="fade", rk=15))
    els += [D.card(p, 1000, 240, 810, 630, step=2, anim="rise", dur=0.5), T(p, 1028, 256, 754, 56, "QR 옆에 꼭 넣을 것", fs=34, color=NAVY, weight=900, valign="middle", lh=1.0, step=2, anim="fade", rk=20)]
    for j, (a, b) in enumerate([("하는 일", "찍으면 교육 설문이 열립니다"), ("짧은 주소", "사진기가 안 될 때 직접 치기"), ("찍을 시간", "15초는 서 있을 수 있는 곳에"), ("뗄 날", "주소가 끝나면 종이도 떼기")]): els += [T(p, 1028, 326 + j * 86, 200, 72, a, fs=30, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=10, pad=0, lh=1.0, step=2, anim="fade", delay=round(j * 0.07, 2), rk=21 + j * 2), T(p, 1248, 326 + j * 86, 540, 72, b, fs=30, color=INK, weight=700, valign="middle", lh=1.2, step=2, anim="fade", delay=round(j * 0.07, 2), rk=22 + j * 2)]
    els += [D.tag(p, 1028, 682, 290, "Claude 에게 시킬 말\u200b\u200b\u200b\u200b\u200b\u200b\u200b\u200b\u200b", fill=ORG, step=3, anim="fade", rk=35), D.code(p, 1028, 726, 754, 128, "1m 앞에서 찍을 QR 안내지를 A4 한 장으로 만들어 줘. QR 은 10cm 이상, 하는 일과 짧은 주소를 함께 넣어 줘.", fs=24, step=3, anim="rise", dur=0.5, rk=36)]
    els += last(D.band(p, "붙이기 전에 그 거리에 서서 휴대폰으로 찍어 봅니다", 4))
    return D.slide("qr", els, D.light_bg(n), "[말할 내용] 강의실 뒤에서 찍게 하려면 A4 한 장으로는 모자란다. 책상마다 작은 것을 놓는 편이 낫다.\n[클릭] 1 거리와 크기, 2 옆에 넣을 것, 3 시킬 말, 4 결론 띠.\n[언제 쓰나 · 피할 때] 더 긴 내용이나 설문으로 이어 줄 때. 지나가며 보는 자리, 위급할 때 볼 내용에는 쓰지 않는다.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 거리 10cm 마다 한 변을 1cm 씩 키운다는 어림 규칙. 가장 작아도 2×2cm. 찍는 데 적어도 15초는 걸린다고 보고, 그보다 짧게 볼 곳에는 짧은 주소를 쓴다. QR 이 무엇을 하는지 옆에 알리고, 밝은 바탕에 어두운 색으로 찍는다. 나중에 찍는 사람을 생각해 연결된 내용을 최신으로 둔다.\n"
        "[우리 판단] 자리 이름과 네 가지로 묶은 것. 그림의 QR 은 모양만 흉내 낸 것이라 찍히지 않고, 크기 비율도 실제와 다르다.\n[함께 볼 것] 030 11쪽(QR 옆에 하는 일).\n" + SRC)


@D.add
def date_(n, N):
    p = "dt"; els = D.chrome(n, N, "붙인 날 · 뗄 날 · 담당") + [D.H1(p, "붙일 때 뗄 날과 담당까지 함께 적습니다")]
    els += mock(p, "견본 — 안내지 맨 아래 한 줄 (가상)")
    els += [paper(p, 180, 316, 720, 330, NAVY), T(p, 200, 340, 680, 190, "실내훈련장<br><span style=\"color:#C4281C\">교육 중 통행 금지</span>", rd=0, fs=56, color=NAVY, weight=900, align="center", valign="middle", lh=1.3, anim="fade"), S(p, 200, 548, 680, 3, GRY, shape="rect", radius=0, rd=0, anim="fade"),
            T(p, 200, 560, 680, 74, "붙인 날 11. 8. · <b>뗄 날 11. 12.</b> · 지휘역량팀 내선 ○○○○", rd=0, fs=26, color=INK, weight=700, align="center", valign="middle", lh=1.2, fill=SOFT, radius=8, pad=0, step=1, anim="wipe", dur=0.5)]
    els += [T(p, 136, 672, 808, 50, "붙인 자리를 한 장에 적어 두기", rd=0, fs=30, color=ORG, weight=900, valign="middle", lh=1.0, step=1, anim="fade")]
    for k, (a, b, c) in enumerate([("정문 유리문", "11. 12.", "뗌"), ("2층 복도 끝", "11. 12.", "안 뗌")]):
        y = 730 + k * 64
        for x, w, t, cc in [(136, 400, a, INK), (544, 200, b, INK), (752, 192, c, GRN if k == 0 else RED)]: els.append(T(p, x, y, w, 58, t, rd=0, fs=27, color=cc, weight=800, align="center", valign="middle", fill=PALE, radius=8, pad=0, lh=1.0, step=1, anim="fade"))
    els += panel(p, "모든 종이에. 늘 붙여 둘 것은 뗄 날 대신 ‘다음에 확인할 날’을 적는다.",
                 "‘당분간’ · ‘추후 안내 시까지’라고 쓰기. 담당을 부서 이름만 적기. 풀이나 넓은 테이프로 벽을 상하게 하기.",
                 "안내지 다섯 장의 맨 아래에 붙인 날, 뗄 날, 담당과 내선을 넣고, 붙인 자리와 뗄 날을 표 한 장으로 정리해 줘.")
    els += D.band(p, "교육 끝나는 날 할 일에 ‘안내지 떼기’를 넣습니다", 3)
    return D.slide("date", els, D.light_bg(n), "[말할 내용] 지난 기수 안내지가 남아 있으면 이번 기수 안내지도 의심받는다.\n[클릭] 1 맨 아래 줄과 표 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n[우리 판단] 이 장은 모두 우리 판단이다. 날짜를 적으면 더 잘 떼게 된다는 연구는 찾지 못했다. 지난 종이가 쌓인다는 관찰은 병원 조사 초록(3쪽)에 나온다.\n"
        "[주의] 공개된 자리에 붙이는 종이에는 개인 휴대전화 번호를 적지 않고 내선을 적는다. 견본의 날짜 · 장소는 가상이다.\n" + SCOPE)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 드론교육장에 옮기는 법") + [D.H1(p, "교육 한 기수에 붙일 것은 여섯 자리면 됩니다")]
    X = [("정문 · 갈림길", "안내", SG, "드론 교육장 →", "5 m 에서 읽히게"), ("교육장 문", "지시", SB, "신호 있을 때만 입장", "손잡이 옆"), ("조종구역 선", "금지", SR, "비행 중 넘지 않기", "바닥 선과 같은 자리"), ("조종자 앞", "지시", SB, "위험하면 누구든 “중지”", "조종 자리 정면"), ("충전대", "경고", "#8A6500", "부풀면 꽂지 않기", "꽂는 손 앞"), ("나가는 문", "안내", SG, "설문 QR · 장비 반납", "서서 찍는 곳, 5 cm 이상")]
    for k, (w, kd, c, t, a) in enumerate(X):
        r, cc = divmod(k, 3); x = 110 + cc * 573; y = 244 + r * 268; o = dict(step=1 + r, delay=round(cc * 0.1, 2))
        els += [D.card(p, x, y, 553, 250, anim="rise", dur=0.45, **o), T(p, x + 22, y + 18, 360, 52, f"{k+1}. {w}", fs=32, color=NAVY, weight=900, valign="middle", lh=1.0, anim="fade", rk=k * 4 + 1, **o), T(p, x + 411, y + 20, 120, 48, kd, fs=27, color=INK if False else WHITE, weight=900, align="center", valign="middle", fill=c, radius=8, pad=0, lh=1.0, anim="fade", rk=k * 4 + 2, **o),
                T(p, x + 22, y + 84, 509, 84, t, fs=37, color=INK, weight=900, align="center", valign="middle", fill=PALE, radius=10, pad=0, lh=1.2, anim="fade", rk=k * 4 + 3, **o), T(p, x + 22, y + 180, 509, 54, a, fs=28, color=MUT, weight=700, align="center", valign="middle", lh=1.2, anim="fade", rk=k * 4 + 4, **o)]
    els += [T(p, 110, 784, 1700, 84, "나머지 주의사항은 첫 시간 안전교육에서 말로 하고, 책상 위 한 장으로 줍니다", fs=31, color=NAVY, weight=800, align="center", valign="middle", fill=SOFT, radius=14, pad=0, lh=1.2, step=3, anim="fade", rk=40)]
    els += last(D.band(p, "여섯 자리를 걸어 보며, 처음 온 사람 눈으로 읽어 봅니다", 4))
    return D.slide("ours", els, D.light_bg(n), "[말할 내용] 여섯 장이면 붙이는 데도 떼는 데도 오래 걸리지 않는다.\n[클릭] 1 위 세 자리, 2 아래 세 자리, 3 나머지, 4 결론 띠.\n"
        "[Claude 에게 시킬 말 — 한 번에] ‘드론 실무교육 안내지 여섯 장을 A4로 만들어 줘. 자리는 정문 · 교육장 문 · 조종구역 선 · 조종자 앞 · 충전대 · 나가는 문. 장마다 할 일 한 줄, 종류에 맞는 색, 맨 아래에 붙인 날 · 뗄 날 · 담당 칸을 넣어 줘.’\n"
        "[우리 자료] 운영계획 교안 11쪽(위험을 보면 누구든 중지 요청), 24쪽(지정 구역 충전 · 이상 배터리 격리 · 통제선 · 대기구역 분리).\n[우리 판단] 여섯 자리와 문구. 우리 교육장 실제 배치를 보고 정한 것이 아니다. 붙이기 전에 안전관리관과 문구 · 자리를 확인한다(확인 필요).\n"
        "[확인 필요] 정식 안전표지를 달아야 하는 자리가 있는지, 있다면 어떤 표지인지는 학교 안전 담당에게 확인한다.\n" + SRC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "안내지를 벽지로 만드는 여섯 가지입니다")]
    xs = [("공문을 그대로 붙이기", "서서 읽을 사람이 없다", "할 일 한 줄로"), ("A4 에 빼곡히", "조금만 떨어져도 안 읽힌다", "거리로 글자 크기 정하기"), ("모두 빨간 글씨로", "정말 금지할 것이 묻힌다", "빨강은 금지에만"), ("빈 벽에 모아 붙이기", "할 때는 이미 지나쳤다", "하기 바로 앞에"), ("QR 만 덩그러니", "무엇이 열리는지 모른다", "하는 일 + 짧은 주소"), ("지난 안내 그대로 두기", "새 안내도 안 믿는다", "뗄 날과 담당")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=28, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "오늘 할 일 — 교육장 벽을 한 바퀴 돌며 지난 종이부터 뗍니다", 3))
    return D.slide("donts", els, D.light_bg(n), "[말할 내용] 지금 우리 교육장 문에 몇 장이 붙어 있는지 세어 본다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n[Claude 에게 시킬 말 — 점검] ‘이 안내지 사진을 점검해 줘. 할 일이 한 줄로 보이는지, 어느 거리까지 읽힐지, 색이 뜻과 맞는지, 담당과 뗄 날이 있는지 표로 알려 줘.’\n[우리 판단] 여섯 가지를 고른 것. 근거는 앞의 각 장에 있다.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문을 읽은 것과 우리가 정한 것을 나눕니다")]
    rows = [("원문 읽음", "산업안전보건법 시행규칙 제39 · 40조, 별표 6~9 · 장애인등편의법 시행규칙 별표 1<br>국가유산 공공디자인 지침 별표 2 · 닐슨 노먼 그룹 QR 안내", NAVY), ("연구 초록만", "병원 포스터 100명(2021) · 주의 문구의 자리(1992) · 대학 건물 길 찾기(1991)<br>표지를 보는 각도(2007) · 계단 이용 문구 25건 모음(2010)", NAVY),
            ("검색 요약", "거리별 글자 높이 — 미국 접근성 기준 표 703.5.5<br>영어 글자 기준이고 우리나라 의무 기준이 아님", "#7C8AA3"), ("우리가 정한 것", "여섯 자리와 문구 · 점검 다섯 가지 · 뗄 날 적기 · 견본의 장소와 날짜(모두 가상)<br>우리 교육장의 표지 설치 의무는 확인 필요", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158; els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 390, y + 14, 1400, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 28. — 한글 안내지의 글자 크기는 붙여 보고 맞춥니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[출처 주소] law.go.kr/법령/산업안전보건법 시행규칙 · law.go.kr/법령/장애인ㆍ노인ㆍ임산부 등의 편의증진 보장에 관한 법률 시행규칙 · 국가유산 주변 시설물 등에 대한 공공디자인 지침(국가유산청 예규, 시행 2024-05-17) · nngroup.com/articles/qr-code-guidelines.\n"
        "[초록] doi.org/10.1093/ageing/afab116.10 · doi.org/10.1177/154193129203601324 · doi.org/10.1177/0013916591235002 · doi.org/10.1177/1042391507064025 · doi.org/10.1177/1403494810375865 · doi.org/10.3130/jaabe.8.453.\n[검색 요약] access-board.gov/ada/chapter/ch07 표 703.5.5.\n[다음에 볼 것] 여섯 자리 안내지를 실제 A4 문서로 만들기, 한글 글자의 읽는 거리 기준 찾기.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
