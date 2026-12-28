#!/usr/bin/env python3
# 레퍼런스 042 · 신청서 앞과 뒤 — 2026-12-28 (UI · UX 레퍼런스 교안 15회차 · 갈래 U2, 사용자 지정)
# 원문 읽음(2026-12-28): 개인정보 보호법 제15 · 16 · 17 · 21 · 22조 · 제24조의2(시행 2026-09-11), 같은 법 시행령 제17조(시행 2026-11-10), 「개인정보 처리 방법에 관한 고시」 제4조(제2026-10호, 2026-08-20),
#   KRDS 신청(유의 사항/자격 확인 · 신청서 작성 · 확인·확정 · 완료 · 신청 결과 확인) · 파일 업로드, WCAG 2.2 해설 3.3.4 · 3.3.7, 닐슨 노먼 그룹 「Wizards」 「Cancel vs Close」.
# 겹침 대조: 칸 줄이기 · 배치 · 칸 이름 · 필수 표시 · 오류 표시 · 제출 단추는 027, 실패 화면은 025, 확인 창 문구는 033.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("042", "레퍼런스 042 · 신청서 앞과 뒤 — 동의 · 첨부 · 이어 쓰기 · 접수 확인",
         "개인정보 동의 · 자격과 준비물 먼저 · 첨부파일 · 이어 쓰기 · 내기 전 다시 보기 · 접수 확인 · 고치기와 취소", "레퍼런스 042 · 신청서 앞과 뒤",
         name="화면 만들기 — 신청서 앞과 뒤: 동의 · 첨부 · 접수 (042)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; DK = "#13264A"; AMB = "#FFB37A"
SRC = "[출처] 원문 읽음(2026-12-28): 개인정보 보호법(시행 2026. 9. 11.) · 시행령 제17조(시행 2026. 11. 10.) · 「개인정보 처리 방법에 관한 고시」 제4조(제2026-10호) · KRDS 신청 패턴 다섯 단계와 파일 업로드 · WCAG 2.2 해설 3.3.4 와 3.3.7 · 닐슨 노먼 그룹 2건."
SCOPE = "[확인 범위] 법 조문은 국가법령정보센터 자료로 읽었고, 우리 학교의 교육 신청이 어느 경우에 드는지는 따지지 않았다. 견본 화면은 새로 그렸고 내용은 가상이다."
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


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 900, 44, "레퍼런스 · 화면 만들기 · 042 · 2026. 12. 28.", fs=26, color=AMB, weight=700, anim="fade"),
           T(p, 110, 214, 940, 270, "신청서<br>앞과 뒤", fs=108, color=WHITE, weight=900, lh=1.2, anim="rise", dur=0.7),
           T(p, 110, 560, 900, 130, "동의 · 첨부 · 이어 쓰기 · 접수 확인<br>칸을 채우기 전과, 다 낸 다음에 할 일", fs=32, color="#C9D3E6", weight=500, lh=1.5, anim="fade", delay=0.3),
           T(p, 110, 966, 1000, 44, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=26, color="#C9D3E6", weight=600, anim="fade")]
    for k, (a, b, c) in enumerate([("쓰기 전", "동의 받기<br>자격 · 준비물 알리기", AMB), ("쓰는 중", "서류 붙이기<br>멈췄다 이어 쓰기", "#FFFFFF"), ("낸 뒤", "접수 확인<br>고치기 · 취소", "#7FD1A8")]):
        y = 236 + k * 200
        els += [S(p, 1080, y, 730, 178, DK, radius=16, stroke="#2B4272", sw=2, rd=0, anim="rise", delay=0.3 + k * 0.12), S(p, 1080, y + 28, 8, 122, c, shape="rect", radius=0, rd=0, anim="fade", delay=0.4 + k * 0.12),
                T(p, 1116, y, 210, 178, a, fs=40, color=c, weight=900, valign="middle", lh=1.1, rd=0, anim="fade", delay=0.4 + k * 0.12), T(p, 1350, y, 440, 178, b, fs=31, color=WHITE, weight=700, valign="middle", lh=1.5, rd=0, anim="fade", delay=0.4 + k * 0.12)]
    return D.slide("cover", els, D.dark_bg(), "[말할 내용] 027 이 칸을 채우는 화면을 다뤘다면, 이번은 그 앞과 뒤다. 전화가 오는 까닭은 대개 여기에 있다 — 무엇을 준비하나, 접수는 됐나, 바꿀 수 있나.\n[함께 볼 것] 칸 배치 · 칸 이름 · 오류 표시 · 제출 단추는 027.\n[우리 판단] ‘전화가 오는 까닭’은 우리 짐작이고 세어 본 것이 아니다.\n" + SRC)


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 여섯 가지") + [D.H1(p, "묻기 전에 알리고, 낸 뒤에도 알려 줍니다")]
    G = [("1", "동의 받기", "왜 · 무엇을 · 언제까지<br>거부해도 되는지", ORG), ("2", "자격 먼저", "안 되는 사람이<br>끝까지 쓰지 않게", ORG), ("3", "서류 붙이기", "종류 · 크기 · 개수를<br>고르기 전에", NAVY),
         ("4", "이어 쓰기", "멈춰도 쓴 것은<br>그대로", NAVY), ("5", "다시 보기", "못 고치는 것만<br>짧게 모아서", GRN), ("6", "접수 확인", "됐다는 말과<br>다음에 올 일", GRN)]
    for k, (a, t, d, c) in enumerate(G):
        r, q = divmod(k, 3); x = 110 + q * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1 + r, anim="rise", dur=0.45, delay=dl), T(p, x + 26, y + 28, 68, 68, a, rd=0, fs=36, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=34, pad=0, lh=1.0, step=1 + r, anim="pop", dur=0.35, delay=dl),
                T(p, x + 112, y + 28, 420, 68, t, fs=40, color=NAVY, weight=900, valign="middle", lh=1.0, step=1 + r, anim="fade", delay=dl, rk=k * 3 + 1), T(p, x + 28, y + 130, 500, 130, d, fs=33, color=INK, weight=600, lh=1.5, step=1 + r, anim="fade", delay=dl, rk=k * 3 + 2)]
    els += last(D.band(p, "칸 채우기는 027, 이 교안은 그 앞과 뒤입니다", 3))
    return D.slide("summary", els, D.light_bg(n), "[말할 내용] 1 · 2 는 쓰기 전, 3 · 4 는 쓰는 중, 5 · 6 은 낸 뒤다.\n[클릭] 1 앞의 셋, 2 뒤의 셋, 3 결론 띠.\n[사실] 자격 먼저 · 임시 저장 · 확인 단계 · 완료 화면은 KRDS 신청 패턴에 있는 단계다. 동의에서 알릴 네 가지는 개인정보 보호법 제15조제2항.\n[우리 판단] 여섯으로 묶은 것.\n" + SRC)


@D.add
def need(n, N):
    p = "nd"; els = D.chrome(n, N, "동의 받기 1 — 받아야 하나") + [D.H1(p, "동의서를 만들기 전에, 동의가 필요한지부터 봅니다")]
    G = [("동의 없이 되는 경우", "법령상 의무를 지키는 일<br>공공기관의 소관 업무에<br>꼭 필요한 정보", "항목과 법적 근거를 알린다", GRN, MINT, "제15조 ① 2 · 3호"), ("동의를 받는 경우", "그 밖의 정보<br>덧붙이는 안내 연락,<br>다른 곳에 넘기기 등", "네 가지를 알리고 따로 묻는다", ORG, SOFT, "제15조 ① 1호 · 제17조"), ("동의로도 안 되는 것", "주민등록번호<br>법령 등에 정한 때가<br>아니면 다룰 수 없다", "칸을 만들지 않는다", RED, PINK, "제24조의2")]
    for k, (t, d, a, c, f, law) in enumerate(G):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 244, 553, 510, step=1, anim="rise", dur=0.5, delay=dl), S(p, x, 244, 553, 10, c, shape="rect", radius=0, rd=0, step=1, anim="fade", delay=dl), T(p, x + 28, 276, 500, 64, t, fs=38, color=c, weight=900, valign="middle", lh=1.0, step=1, anim="fade", delay=dl, rk=k * 5 + 1),
                T(p, x + 28, 364, 500, 170, d, fs=32, color=INK, weight=600, lh=1.55, step=1, anim="fade", delay=dl, rk=k * 5 + 2), T(p, x + 28, 566, 497, 78, a, fs=29, color=c, weight=800, align="center", valign="middle", fill=f, radius=12, pad=0, lh=1.2, step=1, anim="fade", delay=dl, rk=k * 5 + 3), T(p, x + 28, 672, 497, 50, law, fs=25, color=MUT, weight=700, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=dl, rk=k * 5 + 4)]
    els += [T(p, 110, 778, 1700, 88, "우리 교육 신청이 어디에 드는지는 <b>개인정보 담당자에게 확인</b>합니다", fs=32, color=NAVY, weight=700, align="center", valign="middle", fill=PALE, radius=14, pad=0, lh=1.2, step=2, anim="rise", dur=0.4, rk=40)]
    els += last(D.band(p, "안 받아도 되는 동의까지 받으면, 진짜 고를 것이 묻힙니다", 3))
    return D.slide("need", els, D.light_bg(n), "[말할 내용] 동의서부터 만들지 말고 표를 먼저 본다. 가운데 칸에 드는 것만 동의서로 간다.\n[클릭] 1 세 경우, 2 담당자 확인, 3 결론 띠.\n"
        "[사실 — 개인정보 보호법 원문] 제15조제1항은 동의 말고도 수집할 수 있는 경우를 여섯 가지 더 둔다. 제3호는 ‘공공기관이 법령 등에서 정하는 소관 업무의 수행을 위하여 불가피한 경우’다. 제22조제3항은 동의 없이 처리하는 정보의 항목과 법적 근거를 동의 받는 것과 구분해 공개하거나 알리라고 한다. 제24조의2 는 법률 · 대통령령 등에서 구체적으로 정했거나, 급박한 생명 · 신체 · 재산의 이익에 명백히 필요하거나, 보호위원회가 고시로 정한 경우가 아니면 주민등록번호를 처리할 수 없다고 정한다.\n"
        "[화면에서 줄인 것] 첫째 칸은 일곱 가지 가운데 우리와 가까운 둘만 적었다(계약 · 급박한 생명 등은 뺐다).\n[확인 필요] 우리 학교의 교육 신청 · 명단 받기가 제3호에 드는지는 이 교안에서 판단하지 않았다. 기관의 개인정보 보호 담당자와 내부 관리계획으로 확인한다.\n[우리 판단] 결론 띠.\n" + SRC)


@D.add
def four(n, N):
    p = "fo"; els = D.chrome(n, N, "동의 받기 2 — 알릴 것") + [D.H1(p, "동의 칸 위에 네 가지를 먼저 보여 줍니다")]
    els += mock(p, "견본 — 교육 안내 문자 동의 (가상)")
    els += [fr(p, 136, 310, 808, 536, True)]
    for k, (a, b, hot) in enumerate([("왜", "다음 교육 일정을 문자로 알림", 0), ("무엇을", "이름 · 휴대전화 번호", 0), ("언제까지", "동의한 날부터 ○년", 1), ("거부하면", "신청은 그대로 되고,<br>문자만 받지 못합니다", 0)]):
        y = 326 + [0, 86, 172, 258][k]; h = 74 if k < 3 else 100; o = dict(step=1, delay=round(k * 0.08, 2))
        els += [tx(p, 160, y, 170, h, a, 28, ORG, 900, **o), tx(p, 340, y, 580, h, b, 34 if hot else 28, NAVY if hot else INK, 900 if hot else 700, **o)] + ([S(p, 160, y + h + 5, 760, 2, GRY2, shape="rect", radius=0, rd=0, step=1, anim="fade")] if k < 3 else [])
    els += [S(p, 136, 710, 808, 2, GRY2, shape="rect", radius=0, rd=0, step=1, anim="fade")]
    for k, t in enumerate(["동의합니다", "동의하지 않습니다"]): els += [S(p, 170 + k * 330, 758, 38, 38, WHITE, shape="ellipse", radius=0, stroke=NAVY, sw=3, rd=0, step=1, anim="fade"), tx(p, 222 + k * 330, 746, 280, 62, t, 28, NAVY, 800, step=1)]
    els += panel(p, "동의를 받는 모든 신청서 · 설문 · 종이 양식. 네 가지를 짧은 표로, 동의 칸 바로 위에.",
                 "긴 약관을 작은 창에 가두기. ‘기타 등등’처럼 끝이 없는 항목. 기간을 ‘목적 달성 시까지’로만 적기.",
                 "이 신청서의 동의 문구를 왜 · 무엇을 · 언제까지 · 거부하면 네 줄 표로 바꿔 줘. 자료에 없는 기간은 빈칸으로 남겨 줘.")
    els += D.band(p, "거부해도 된다는 말까지 있어야 동의입니다", 3)
    return D.slide("four", els, D.light_bg(n), "[말할 내용] 네 줄이면 된다. 읽는 데 10초가 안 걸리게.\n[클릭] 1 견본 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 법 제15조제2항 원문] 동의를 받을 때 알릴 것: 1 수집 · 이용 목적, 2 수집하려는 항목, 3 보유 및 이용 기간, 4 거부할 권리가 있다는 사실과 거부에 따른 불이익이 있으면 그 내용. 다른 곳에 넘길 때는 제17조제2항에 따라 받는 자도 알린다.\n"
        "[사실 — 시행령 제17조제1항] 자유로운 의사로 정할 수 있을 것, 구체적이고 명확할 것, 쉽게 읽고 이해할 수 있는 문구일 것, 동의 여부를 명확하게 표시할 방법을 줄 것.\n"
        "[사실 — 고시 제4조, 제2026-10호] 중요한 내용(보유 기간 · 민감정보 · 넘겨받는 자 등)은 글씨의 크기 · 색깔 · 굵기 · 밑줄 등으로 명확히 표시한다. 그래서 견본의 기간을 크게 했다.\n"
        "[주의] 인터넷 글에 자주 나오는 ‘9포인트 이상, 20퍼센트 이상 크게’는 지금 고시 본문에는 없다. 숫자 기준으로 가르치지 않는다.\n[확인 필요] 보유 기간은 기관이 정하는 값이라 견본에서 ○로 비웠다.\n[우리 판단] ‘피할 때’의 예와 결론 띠의 표현.\n" + SRC)


@D.add
def split(n, N):
    p = "sp"; els = D.chrome(n, N, "동의 받기 3 — 따로 묻기") + [D.H1(p, "꼭 필요한 것과 골라도 되는 것을 따로 묻습니다")]
    els += mock(p, "견본 — 같은 신청서의 동의 칸 (가상)")
    els += [cap(p, 136, 306, 390, "한 번에 다 묶기", False), fr(p, 136, 356, 390, 484)] + ck(p, 160, 390, True, RED) + [tx(p, 216, 376, 300, 70, "모두 동의합니다", 28, INK, 800)]
    for k, w in enumerate([330, 300, 340, 280, 320, 200]): els.append(S(p, 160, 480 + k * 32, w, 12, GRY2, radius=6, rd=0, anim="fade"))
    els += [tx(p, 160, 700, 342, 110, "미리 눌러 놓았고<br>무엇이 선택인지 모른다", 26, RED, 800, align="center", fill=PINK, radius=10, pad=0)]
    els += [cap(p, 556, 306, 390, "하나씩 묻기", True, step=1)]
    for k, (a, b, c, f) in enumerate([("필수", "교육 신청 처리", NAVY, WHITE), ("선택", "다음 교육 문자 안내", ORG, WHITE), ("선택", "사진 촬영 · 게시", ORG, WHITE)]):
        y = 356 + k * 130; o = dict(step=1, delay=round(k * 0.08, 2))
        els += [fr(p, 556, y, 390, 116, k == 0, **o), T(p, 574, y + 14, 80, 38, a, rd=0, fs=24, color=WHITE, weight=800, align="center", valign="middle", fill=c, radius=19, pad=0, lh=1.0, anim="fade", **o), tx(p, 574, y + 56, 300, 50, b, 26, INK, 700, **o)] + ck(p, 886, y + 38, False, **o)
    els += [tx(p, 556, 752, 390, 88, "선택은 비워도<br>신청됩니다", 27, GRN, 900, align="center", fill=MINT, radius=10, pad=0, step=1)]
    els += panel(p, "목적이 둘 이상일 때. 신청 처리 · 홍보 연락 · 사진 게시 · 다른 곳에 넘기기는 칸을 나눈다.",
                 "미리 눌러 둔 네모. 선택을 비웠다고 신청을 막기. ‘필수’라고 적고 까닭을 안 적기.",
                 "동의 칸을 목적마다 나누고 필수 · 선택을 붙여 줘. 모두 비워 둔 채 시작하고, 선택은 비워도 신청되게 해 줘.")
    els += D.band(p, "선택을 비워도 신청은 되어야 합니다", 3)
    return D.slide("split", els, D.light_bg(n), "[말할 내용] 왼쪽은 만드는 쪽이 편하고, 오른쪽은 나중에 문제가 없다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 법 제22조 원문] 각각의 동의 사항을 구분해 명확히 알리고 받는다. 제5항: 선택적으로 동의할 수 있는 사항에 동의하지 않는다는 이유로 재화 또는 서비스의 제공을 거부하면 안 된다. 제16조제3항도 같은 뜻이다.\n[사실 — 시행령 제17조제4항] 동의 여부를 선택할 수 있다는 사실을 명확히 알 수 있게 표시한다.\n"
        "[우리 판단] ‘미리 눌러 두지 않는다’는 조문에 그대로 적힌 말이 아니다. 자유로운 의사로 정하게 하라는 시행령 제17조제1항을 화면에 옮긴 것이다.\n[확인 필요] 신청 처리에 꼭 필요한 정보는 동의 대상이 아닐 수 있다(3쪽). 그러면 ‘필수’ 칸 자체를 두지 않고 알리기만 한다. 교육 사진의 게시 동의 양식은 기관 양식이 있으면 그것을 쓴다.\n" + SRC)


@D.add
def ready(n, N):
    p = "rd"; els = D.chrome(n, N, "자격 먼저") + [D.H1(p, "안 되는 사람에게는 첫 화면에서 말해 줍니다")]
    els += mock(p, "견본 — 신청서보다 먼저 나오는 화면 (가상)") + [fr(p, 136, 310, 808, 536, True), tx(p, 164, 322, 750, 62, "쓰기 전에 확인하세요", 34, NAVY, 900)]
    for k, (a, b) in enumerate([("신청할 수 있는 사람", "올해 드론 기초 과정을 마친 직원"), ("준비할 것", "수료증 사진 1장 · 부서장 확인"), ("걸리는 시간", "약 5분, 중간에 멈춰도 저장됩니다"), ("신청 뒤에는", "교육 전날까지 고치기 · 취소")]):
        y = 396 + k * 84; o = dict(step=1, delay=round(k * 0.08, 2))
        els += [S(p, 160, y, 760, 72, SOFT if k == 0 else PALE, radius=10, rd=0, anim="fade", **o), tx(p, 180, y, 240, 72, a, 25, ORG if k == 0 else MUT, 800, **o), tx(p, 424, y, 490, 72, b, 26, INK, 800, **o)]
    els += [btn(p, 160, 752, 370, "해당됩니다 · 시작", step=1, h=68, fs=28), btn(p, 550, 752, 370, "해당되지 않아요", PALE, NAVY, step=1, h=68, fs=28)]
    els += panel(p, "자격 · 서류 · 마감이 있는 신청. 나중에 못 고치는 신청이면 그것도 여기서 알린다.",
                 "다 쓰고 [제출]을 누른 뒤에 ‘대상이 아닙니다’. 신청한 뒤에야 필요한 안내까지 여기에 다 적기.",
                 "신청서 앞에 한 화면을 넣어 줘. 신청할 수 있는 사람 · 준비할 것 · 걸리는 시간 · 고칠 수 있는 때, 네 줄만.")
    els += D.band(p, "안 되는 까닭은 다 쓴 뒤가 아니라 쓰기 전에 말합니다", 3)
    return D.slide("ready", els, D.light_bg(n), "[말할 내용] 10분을 쓰고 나서 대상이 아니라는 말을 들으면 다시는 오지 않는다.\n[클릭] 1 네 줄과 단추 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 신청 「유의 사항/자격 확인」 원문] 유의 사항과 자격 확인을 신청서 작성의 가장 첫 단계로 둔다(권장). 많은 정보를 넣어야만 자격을 알 수 있으면, 중간이나 끝에서 멈출 수 있음을 분명히 알린다(필수). 쓰는 중이나 낸 뒤에 필요한 정보는 여기에 넣지 않는다(권장).\n"
        "[우리 판단] 네 줄 구성과 [해당되지 않아요] 단추. 그 단추는 막다른 길이 아니라 다른 과정이나 문의처로 이어 준다. 견본의 ‘신청 뒤에는’ 줄은 못 고치는 신청인지 미리 알리려고 넣었다.\n" + SRC)


@D.add
def attach(n, N):
    p = "at"; els = D.chrome(n, N, "서류 붙이기 1 — 고르기 전") + [D.H1(p, "무엇을 어떤 파일로 내는지 먼저 알려 줍니다")]
    els += mock(p, "견본 — 서류 올리기 (가상)")
    els += [cap(p, 136, 306, 808, "올려 봐야 안다", False), fr(p, 136, 352, 808, 86), tx(p, 164, 352, 300, 86, "첨부파일", 28), btn(p, 740, 366, 180, "파일 선택", PALE, NAVY)]
    els += [cap(p, 136, 456, 808, "보고 고른다", True, step=1), fr(p, 136, 502, 808, 344, True, step=1), tx(p, 164, 514, 500, 50, "기초 과정 수료증", 32, NAVY, 900, step=1), tx(p, 164, 566, 740, 44, "신청 자격을 확인하는 데 씁니다", 26, MUT, 600, step=1)]
    for k, t in enumerate(["사진 · PDF", "10MB까지", "1개"]): els.append(T(p, 164 + k * 196, 622, 182, 54, t, rd=0, fs=26, color=ORG, weight=800, align="center", valign="middle", fill=SOFT, radius=27, pad=0, lh=1.0, step=1, anim="fade", delay=round(0.1 + k * 0.06, 2)))
    els += [btn(p, 764, 621, 156, "파일 선택", PALE, NAVY, step=1), S(p, 164, 700, 756, 70, MINT, radius=10, rd=0, step=1, anim="fade", delay=0.3), tx(p, 186, 700, 520, 70, "수료증.jpg · 2.1MB", 27, GRN, 800, step=1, delay=0.3), tx(p, 790, 700, 110, 70, "지우기", 26, RED, 800, align="right", step=1, delay=0.3), tx(p, 164, 780, 756, 54, "올라간 뒤에도 [파일 선택]은 그대로 — 바꿀 수 있게", 25, MUT, 700, align="center", step=1, delay=0.3)]
    els += panel(p, "증명 서류가 꼭 있어야 할 때. 서류마다 칸을 따로 두고, 이름은 ‘첨부’가 아니라 서류 이름으로.",
                 "확인하면 되는 서류를 습관처럼 받기. 한 가지 형식만 받기. 휴대폰 사진을 막기.",
                 "첨부 칸마다 서류 이름, 쓰는 곳, 받는 형식 · 크기 · 개수를 적어 줘. 올린 파일은 이름과 크기를 보이고 지울 수 있게.")
    els += D.band(p, "붙임 칸을 만들기 전에, 정말 받아야 하는지부터 봅니다", 3)
    return D.slide("attach", els, D.light_bg(n), "[말할 내용] ‘첨부파일’이라고만 쓰면 무엇을 내라는지 묻는 전화가 온다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 「파일 업로드」 원문] 파일의 용도와 어떤 파일인지 이름으로 알린다. 형식 · 크기 · 개수 제한을 안내한다. 서로 관계없는 파일은 칸을 나눈다. 형식은 넉넉히 받는다(jpg · jpeg 등). 올린 뒤에도 파일 선택 단추를 쓸 수 있게 둔다. 쓰기 전에 첨부가 꼭 필요한지 확인한다.\n[사실 — KRDS 「신청서 작성」] 행정정보 공동이용으로 구비서류를 줄이라고 권한다.\n[우리 판단] 10MB · 1개는 견본의 값이다. 실제 한도는 쓰는 시스템에서 확인한다. 교육 이수 여부는 우리가 가진 수료 명단으로 볼 수 있으면 수료증을 받지 않는다.\n" + SRC)


@D.add
def attfail(n, N):
    p = "af"; els = D.chrome(n, N, "서류 붙이기 2 — 안 올라갈 때") + [D.H1(p, "안 되는 까닭 한 줄, 고치는 법 한 줄을 씁니다")]
    els += [T(p, 110, 240, 850, 50, "× 까닭을 모른다", fs=32, color=RED, weight=900, align="center", valign="middle", lh=1.0, anim="fade"), T(p, 960, 240, 850, 50, "○ 까닭과 다음 할 일", fs=32, color=GRN, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade")]
    R = [("업로드 실패", "14MB라 못 올립니다 (10MB까지)", "사진 크기를 ‘중간’으로 줄여 다시 고르기"), ("형식 오류", "hwp 파일은 받지 않습니다", "한글에서 PDF로 저장해 올리기"), ("잘못된 파일입니다", "비밀번호가 걸려 열 수 없습니다", "비밀번호를 풀고 다시 올리기"), ("알 수 없는 오류", "인터넷이 끊겼습니다", "쓴 내용은 그대로 — [다시 올리기]")]
    for k, (a, b, c) in enumerate(R):
        y = 306 + k * 142; dl = round(k * 0.08, 2)
        els += [T(p, 110, y, 560, 124, a, fs=34, color=RED, weight=800, align="center", valign="middle", fill=PINK, radius=14, pad=0, lh=1.0, anim="fade", rk=k * 4 + 1), S(p, 694, y + 42, 60, 40, ORG, shape="arrow", radius=0, rd=0, step=1, anim="fade", delay=dl), S(p, 780, y, 1030, 124, WHITE, radius=14, stroke=GRY2, sw=2, rd=0, step=1, anim="rise", dur=0.4, delay=dl),
                T(p, 812, y + 12, 970, 50, b, fs=33, color=NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade", delay=dl, rk=k * 4 + 2), T(p, 812, y + 66, 970, 48, c, fs=29, color=GRN, weight=700, valign="middle", lh=1.0, step=1, anim="fade", delay=dl, rk=k * 4 + 3)]
    els += last(D.band(p, "다른 칸에 쓴 것은 지우지 않습니다 — 그 파일만 다시", 2))
    return D.slide("attfail", els, D.light_bg(n), "[말할 내용] 왼쪽 네 가지는 모두 전화로 이어진다. 오른쪽은 혼자 고친다.\n[클릭] 1 바꾼 문구, 2 결론 띠.\n[Claude 에게 시킬 말] ‘파일이 안 올라가는 경우를 모두 적고, 까닭 한 줄과 고치는 법 한 줄로 써 줘. 쓴 내용은 남아 있다고 알려 줘.’\n"
        "[사실 — KRDS 「파일 업로드」 원문] 어떤 오류인지 알 수 있게 구체적으로 쓴다. 비밀번호로 보호된 파일도 오류의 예로 든다. 크기를 줄이는 법을 모르는 사람이 있으니 한도를 넉넉히 잡고, 사진은 자동으로 줄여 주는 방법도 생각한다.\n[우리 판단] 네 문구는 모두 새로 쓴 것이다. ‘중간’ 크기 고르기는 휴대폰 기종마다 이름이 다르다.\n[함께 볼 것] 실패 화면 전체는 025, 문구 고르기는 033.\n" + SRC)


@D.add
def resume(n, N):
    p = "rs"; els = D.chrome(n, N, "이어 쓰기") + [D.H1(p, "멈춰도 괜찮다고 알려 주고, 멈춘 곳에서 엽니다")]
    els += mock(p, "견본 — 출동으로 멈춘 신청서 (가상)")
    els += [cap(p, 136, 306, 390, "나갈 때"), fr(p, 136, 356, 390, 300, True), tx(p, 160, 372, 342, 110, "2단계까지<br>저장했습니다", 32, NAVY, 900, align="center"), tx(p, 160, 486, 342, 70, "1월 8일까지<br>보관합니다", 26, MUT, 700, align="center"), btn(p, 160, 578, 164, "나가기", PALE, NAVY), btn(p, 340, 578, 164, "계속 쓰기")]
    els += [cap(p, 556, 306, 390, "다시 왔을 때", step=1), fr(p, 556, 356, 390, 300, True, step=1), tx(p, 580, 372, 342, 60, "쓰던 신청서가 있습니다", 28, NAVY, 900, align="center", step=1), tx(p, 580, 436, 342, 110, "드론 실무 3기<br>오늘 09:40 · 2/3단계", 26, MUT, 700, align="center", step=1), btn(p, 580, 578, 200, "이어 쓰기", step=1), btn(p, 792, 578, 130, "지우기", PALE, RED, step=1)] + hand(p, 772, 634, step=1, delay=0.4, rd=0)
    for k, (t, c, f) in enumerate([("신청자 ✓", GRN, MINT), ("서류 ✓", GRN, MINT), ("확인", WHITE, ORG)]): els.append(T(p, 136 + k * 274, 690, 260, 66, t, rd=0, fs=28, color=c, weight=800, align="center", valign="middle", fill=f, radius=10, pad=0, lh=1.0, step=1, anim="fade", delay=round(0.2 + k * 0.08, 2)))
    els += [tx(p, 136, 774, 808, 70, "저장한 것과 낸 것은 다릅니다 — ‘아직 내지 않았습니다’", 28, RED, 800, align="center", fill=PINK, radius=10, pad=0, step=1)]
    els += panel(p, "단계가 여럿이거나 서류를 찾아와야 하는 신청. 교대 · 출동으로 끊기기 쉬운 사람이 쓸 때.",
                 "X 를 누르면 말없이 다 지워지기. 함께 쓰는 컴퓨터에 남겨 두기. 저장을 접수로 오해하게 두기.",
                 "단계마다 저절로 저장하고, 다시 오면 [이어 쓰기]와 [지우기]를 보여 줘. 아직 내지 않은 것이라고 꼭 적어 줘.")
    els += D.band(p, "한자리에서 다 쓴다고 생각하지 않습니다", 3)
    return D.slide("resume", els, D.light_bg(n), "[말할 내용] 우리 신청자는 쓰다가 출동한다. 돌아와서 처음부터 쓰게 하면 안 된다.\n[클릭] 1 다시 왔을 때 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 「신청서 작성」 원문] 여러 단계이거나 오래 걸리는 신청에 임시 저장을 둔다(권장). 한 번에 끝낸다고 가정하지 말라고 한다.\n[제3자 의견 — 닐슨 노먼 그룹 「Wizards」 원문] 중간에 나가도 저장하고 나중에 이어 하게 한다. 다만 아주 짧은 것에는 화면만 복잡해질 수 있다. 「Cancel vs Close」 는 X 가 닫기인지 버리기인지 헷갈리니 글로 쓰고, 버리기 전에 물으라고 한다.\n"
        "[주의] KRDS 파일 업로드는 신청서를 낼 때까지 파일을 서버에 올리거나 저장하지 말라고 한다. 임시 저장에 서류까지 넣으려면 그 사실과 지우는 때를 알려야 한다.\n[우리 판단] 보관 기한 표시, 공용 컴퓨터 주의, ‘아직 내지 않았습니다’. 임시로 둔 개인정보도 필요 없어지면 지체 없이 파기해야 한다(법 제21조).\n" + SRC)


@D.add
def review(n, N):
    p = "rv"; els = D.chrome(n, N, "내기 전 다시 보기") + [D.H1(p, "다 보여 주지 않고, 틀리면 곤란한 것만 모읍니다")]
    els += mock(p, "견본 — 내기 직전 화면 (가상)") + [fr(p, 136, 310, 808, 536, True), tx(p, 164, 322, 750, 60, "이대로 신청할까요?", 36, NAVY, 900)]
    for k, (a, b, hot) in enumerate([("과정", "드론 실무 3기", 0), ("날짜", "3월 8일(월) ~ 10일(수)", 0), ("수료증 이름", "김OO", 1), ("연락처", "010-○○○○-○○○○", 0)]):
        y = 392 + k * 76; o = dict(step=1, delay=round(k * 0.07, 2))
        els += [S(p, 160, y, 760, 66, SOFT if hot else PALE, radius=10, rd=0, anim="fade", **o), tx(p, 180, y, 190, 66, a, 25, MUT, 700, **o), tx(p, 376, y, 420, 66, b, 28, INK, 800, **o), tx(p, 800, y, 104, 66, "고치기", 25, ORG, 800, align="right", **o)]
    els += [tx(p, 160, 698, 760, 48, "수료증 이름은 발급한 뒤에 고칠 수 없습니다", 27, RED, 800, align="center", step=1), btn(p, 160, 760, 300, "돌아가기", PALE, NAVY, h=68, fs=28, step=1), btn(p, 480, 760, 440, "신청하기", h=68, fs=30, step=1)]
    els += panel(p, "낸 뒤에 못 고치거나 취소할 수 없는 신청. 결과를 가르는 값이 있을 때.",
                 "쓴 것을 전부 다시 늘어놓기. 언제든 고칠 수 있는 가벼운 신청에까지 넣기. [확인] 단추 하나만 두기.",
                 "내기 전 화면에 못 고치는 값과 결과를 가르는 값만 모아 줘. 줄마다 [고치기]를 두고, 못 고치는 것은 글로 알려 줘.")
    els += D.band(p, "못 고치는 것이 하나라도 있으면, 내기 전에 한 번 보여 줍니다", 3)
    return D.slide("review", els, D.light_bg(n), "[말할 내용] 수료증 이름이 틀리면 다시 만들어야 한다. 그 줄만은 꼭 보게 한다.\n[클릭] 1 모은 값과 단추 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 「확인·확정」 원문] 취소하거나 고칠 수 없는 신청이면 확인 단계를 꼭 넣는다(필수). 모든 값이 아니라 핵심만 추린다(권장) — 못 고치는 정보, 결과에 영향을 주는 정보. 못 고친다는 사실을 제목이나 설명에 쓴다(필수). 내기와 돌아가기 단추를 모두 둔다(필수).\n"
        "[사실 — WCAG 2.2 해설 3.3.4] 법적 약속 · 돈 · 자료가 걸린 제출은 되돌릴 수 있거나, 틀린 것을 확인해 고칠 기회가 있거나, 내기 전에 살펴보고 고칠 수 있거나 가운데 하나는 갖춘다. 3.3.7 은 같은 과정에서 이미 쓴 것을 다시 쓰게 하지 말라고 한다.\n[우리 판단] 수료증 이름을 예로 든 것. 우리 학교에서 발급 뒤 고칠 수 있는지는 확인하지 않은 가상 설정이다. 2027년 3월 8일은 월요일이다.\n" + SRC)


@D.add
def done(n, N):
    p = "dn"; els = D.chrome(n, N, "접수 확인") + [D.H1(p, "‘완료’ 한마디로 끝내지 않고, 다음에 올 일을 씁니다")]
    els += mock(p, "견본 — 낸 뒤 첫 화면 (가상)")
    els += [cap(p, 136, 306, 300, "됐나?", False), fr(p, 136, 356, 300, 490), tx(p, 156, 440, 260, 60, "완료", 40, INK, 900, align="center"), btn(p, 196, 530, 180, "확인", PALE, NAVY), tx(p, 156, 640, 260, 170, "무엇이<br>언제<br>어떻게 되나?", 27, RED, 700, align="center")]
    els += [cap(p, 466, 306, 478, "됐고, 다음은 이것", True, step=1), fr(p, 466, 356, 478, 490, True, step=1), tx(p, 490, 366, 430, 60, "신청을 받았습니다", 34, GRN, 900, step=1), tx(p, 490, 426, 430, 44, "접수번호 2027-0308-12", 26, INK, 800, step=1), S(p, 490, 480, 430, 2, GRY2, shape="rect", radius=0, rd=0, step=1, anim="fade")]
    for k, (a, b) in enumerate([("2월 20일", "뽑힌 분께 문자"), ("3월 7일까지", "고치기 · 취소"), ("3월 8일 09시", "교육 시작")]): els += [tx(p, 490, 494 + k * 66, 180, 56, a, 25, ORG, 800, step=1, delay=round(0.1 + k * 0.08, 2)), tx(p, 676, 494 + k * 66, 256, 56, b, 26, INK, 700, step=1, delay=round(0.1 + k * 0.08, 2))]
    els += [btn(p, 490, 704, 430, "신청 내역 보기", h=60, step=1), tx(p, 490, 774, 430, 60, "문의 ○○○-○○○○", 25, MUT, 700, align="center", step=1)]
    els += panel(p, "모든 신청의 마지막. 접수했다는 말, 다음 일정, 고치는 기한, 문의처.",
                 "말없이 첫 화면으로 돌아가기. ‘접수’를 ‘확정’처럼 쓰기. 담당자만 아는 말로 안내하기.",
                 "낸 뒤 화면에 받았다는 말, 접수번호, 다음에 올 일을 날짜로 셋, 고치거나 취소하는 기한과 문의처를 넣어 줘.")
    els += D.band(p, "받았다는 말과 뽑혔다는 말은 다릅니다", 3)
    return D.slide("done", els, D.light_bg(n), "[말할 내용] ‘접수됐나요’라는 전화는 이 화면이 없어서 온다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 「완료」 원문] 낸 뒤에는 반드시 완료 화면으로 가서 제대로 냈다는 것을 알게 한다. 말없이 첫 화면이나 내역으로 보내면 당황할 수 있다. 신청 결과를 볼 수 있는 링크를 둔다(권장). 확인 단계가 이미 있었으면 요약은 뺀다.\n[검색 요약] 영국 정부 · 보건 디자인 안내서도 완료 화면에 다음에 생길 일과, 필요할 때 접수번호를 두라고 한다. 원문은 이 작업 환경에서 열리지 않았다.\n[우리 판단] 날짜로 셋 쓰기, ‘받았다’와 ‘뽑혔다’ 가르기. 접수번호는 문의할 때 쓰일 때만 둔다.\n" + SRC)


@D.add
def status(n, N):
    p = "st"; els = D.chrome(n, N, "고치기와 취소") + [D.H1(p, "지금 어디까지 왔는지와, 할 수 있는 일을 함께 둡니다")]
    els += mock(p, "견본 — 신청 내역 (가상)") + [fr(p, 136, 310, 808, 330, True), tx(p, 164, 322, 560, 60, "드론 실무 3기", 34, NAVY, 900), T(p, 748, 330, 172, 48, "심사 중", rd=0, fs=26, color=WHITE, weight=800, align="center", valign="middle", fill=ORG, radius=24, pad=0, lh=1.0, anim="fade"), S(p, 226, 442, 628, 6, GRY2, shape="rect", radius=3, rd=0, anim="fade"), S(p, 226, 442, 209, 6, GRN, shape="rect", radius=3, rd=0, anim="fade")]
    for k, (a, b) in enumerate([("접수", "2월 3일"), ("심사", "2월 18일까지"), ("결과", "2월 20일"), ("교육", "3월 8일")]):
        x = 226 + k * 209; c = GRN if k == 0 else (ORG if k == 1 else WHITE)
        els += [S(p, x - 22, 423, 44, 44, c, shape="ellipse", radius=0, stroke=c if k < 2 else GRY, sw=4, rd=0, anim="fade"), tx(p, x - 100, 474, 200, 42, a, 27, ORG if k == 1 else INK, 900, align="center"), tx(p, x - 100, 514, 200, 38, b, 24, MUT, 600, align="center")]
    els += [btn(p, 160, 568, 370, "날짜 바꾸기", PALE, NAVY, step=1), btn(p, 550, 568, 370, "신청 취소", PALE, RED, step=1)]
    els += [fr(p, 136, 662, 808, 184, fill=PINK, step=1), tx(p, 164, 672, 750, 50, "신청을 취소할까요?", 30, RED, 900, step=1), tx(p, 164, 720, 750, 44, "대기자에게 차례가 넘어가 되돌릴 수 없습니다", 26, INK, 700, step=1), btn(p, 420, 776, 240, "그대로 두기", WHITE, NAVY, step=1), btn(p, 680, 776, 240, "취소하기", RED, step=1)]
    els += panel(p, "결과가 바로 나오지 않는 신청. 전체 단계와 지금 자리, 끝나는 날을 함께 보인다.",
                 "‘처리 중’만 띄우기. 취소를 전화로만 받기. 취소 창에 [취소] 단추 둘을 나란히 두기.",
                 "신청 내역에 전체 단계와 지금 단계, 날짜를 보여 줘. 취소는 바로 보이게 하고, 누르면 생길 일을 먼저 알려 줘.")
    els += D.band(p, "취소가 쉬워야 빈자리가 빨리 채워집니다", 3)
    return D.slide("status", els, D.light_bg(n), "[말할 내용] 못 오게 된 사람이 말을 안 하는 까닭은 말할 곳이 없어서일 때가 있다.\n[클릭] 1 고치기 · 취소 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 「신청 결과 확인」 원문] 처리 단계 전체와 지금 단계를 보여 준다(필수). 취소하려는 사람이 빨리 할 수 있게 취소 단추를 알아보기 쉽게 만든다. 화면 이름은 ‘신청 현황’ · ‘신청 내역’처럼 익숙한 말로 한다(권장).\n[우리 판단] 날짜 붙이기, 대기자 설정, 결론 띠. 취소가 쉬우면 빈자리가 빨리 찬다는 것은 잰 결과가 아니라 우리 생각이다.\n[함께 볼 것] 취소 창의 단추 이름은 033.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "시스템이 없어도 공문과 문자로 할 수 있습니다")]
    G = [("신청 받는 공문", "붙임 첫 장에 세 줄", ["신청 자격 · 준비할 것", "내는 곳 · 마감", "고치는 기한 · 문의처"], NAVY), ("명단 엑셀 양식", "받는 칸을 먼저 줄인다", ["주민등록번호 칸 없애기", "동의 문구가 필요한지 확인", "쓰고 나서 지울 날 적기"], ORG), ("접수 알림 문자", "받은 날 바로 보낸다", ["○○ 과정 접수했습니다", "선정 결과는 ○월 ○일", "못 오시면 ○일까지 회신"], GRN)]
    for k, (t, d, li, c) in enumerate(G):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 244, 553, 470, step=1, anim="rise", dur=0.5, delay=dl), S(p, x, 244, 553, 10, c, shape="rect", radius=0, rd=0, step=1, anim="fade", delay=dl), T(p, x + 28, 276, 500, 60, t, fs=39, color=c, weight=900, valign="middle", lh=1.0, step=1, anim="fade", delay=dl, rk=k * 6 + 1), T(p, x + 28, 346, 500, 56, d, fs=31, color=INK, weight=600, valign="middle", lh=1.2, step=1, anim="fade", delay=dl, rk=k * 6 + 2)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 424 + j * 92, 497, 76, s, fs=30, color=NAVY, weight=700, align="center", valign="middle", fill=PALE, radius=10, pad=0, lh=1.0, step=1, anim="fade", delay=round(dl + j * 0.06, 2), rk=k * 6 + 3 + j))
    els += [D.card(p, 110, 734, 1700, 136, step=2, anim="rise", dur=0.45, rk=30), T(p, 140, 746, 330, 112, "먼저 할 하나", fs=34, color=ORG, weight=900, valign="middle", lh=1.2, step=2, anim="fade", rk=31), T(p, 480, 746, 1300, 112, "접수한 날 문자 세 줄 보내기 — 새로 만들 것이 없습니다", fs=33, color=NAVY, weight=800, valign="middle", lh=1.3, step=2, anim="fade", rk=32)]
    els += last(D.band(p, "신청서보다 먼저 고칠 것은 신청 앞뒤의 안내입니다", 3))
    return D.slide("ours", els, D.light_bg(n), "[말할 내용] 화면을 새로 만들 일이 없어도 셋 다 다음 기수부터 쓸 수 있다.\n[클릭] 1 세 가지, 2 먼저 할 하나, 3 결론 띠.\n[사실 — 법 제16조 · 제21조 원문] 목적에 필요한 최소한만 모으고, 보유 기간이 지나거나 목적을 이뤄 필요 없어지면 지체 없이 파기한다(다른 법령에 따라 보존해야 하면 따로 보관).\n[확인 필요] 교육 명단의 보존 기간은 기관의 기록물 · 개인정보 기준을 따른다. 문자 발송 방법도 기관 기준이 먼저다.\n[우리 판단] 세 가지 구성과 문자 문구.\n[우리 앱] TAESTEP 에는 교육 신청을 받는 화면이 없다. 이 회차에서 앱은 고치지 않았다.\n" + SCOPE)


@D.add
def donts(n, N):
    p = "dt"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "다시 묻게 만드는 여섯 가지를 뺍니다")]
    xs = [("‘모두 동의’ 하나로 끝내기", "선택할 것이 안 보인다", "목적마다 칸 나누기"), ("미리 눌러 둔 동의", "고른 것이 아니게 된다", "모두 비운 채 시작"), ("낸 뒤에 ‘대상 아님’", "쓴 시간이 버려진다", "자격은 첫 화면에"), ("이름 없는 첨부 칸", "무엇을 낼지 모른다", "서류 이름으로 적기"), ("X 로 다 지우기", "쓴 것을 잃는다", "저장하고 닫기"), ("‘완료’만 띄우기", "됐는지 다시 묻는다", "다음에 올 일을 날짜로")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=28, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "다시 묻게 만들면, 그 답은 우리가 하게 됩니다", 3))
    return D.slide("donts", els, D.light_bg(n), "[말할 내용] 지금 쓰는 신청 양식을 옆에 놓고 하나씩 지워 본다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n[사실] 1 은 법 제22조제1항, 3 은 KRDS 유의 사항/자격 확인, 4 는 KRDS 파일 업로드, 6 은 KRDS 완료를 바탕으로 했다. 5 는 닐슨 노먼 그룹 「Cancel vs Close」.\n[우리 판단] 2 와 결론 띠. 여섯 가지를 고른 것.\n" + SRC)


@D.add
def says(n, N):
    p = "sy"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "양식만 주지 말고, 앞뒤 안내까지 함께 시킵니다")]
    cs = [("앞뒤 한 벌", "이 교육의 신청 안내 · 접수 문자 · 선정 문자 · 취소 안내를 한 벌로 써 줘. 날짜와 문의처가 자료에 없으면 빈칸으로 남겨 줘."), ("동의 문구", "이 명단 양식의 칸마다 쓰는 곳을 적고, 동의가 필요해 보이는 칸을 근거 조문과 함께 표로 만들어 줘. 판단이 갈리면 ‘담당자 확인’으로."),
          ("서류 칸", "받는 서류마다 이름 · 쓰는 곳 · 형식 · 크기를 적어 줘. 우리가 이미 가진 자료로 확인되는 서류는 빼자고 말해 줘."), ("점검", "신청하는 사람이 되어 처음부터 끝까지 읽어 줘. 전화로 물어볼 것 같은 곳을 다섯 군데 찾아 고쳐 줘.")]
    for k, (t, c) in enumerate(cs):
        y = 244 + k * 162; els += [D.tag(p, 110, y + 6, 200, t, fill=ORG if k == 0 else NAVY, step=k + 1, anim="fade"), D.code(p, 330, y, 1480, 146, c, fs=27, step=k + 1, anim="rise", dur=0.45, delay=0.05)]
    els += D.band(p, "신청하는 사람이 되어 읽어 보라고 시킵니다", 5)
    return D.slide("says", els, D.light_bg(n), "[말할 내용] 첫째와 넷째를 이어 쓰면 다음 기수 안내가 한 번에 나온다.\n[클릭] 1~4 지시문, 5 결론 띠.\n[우리 판단] 문장은 모두 새로 썼고 결과를 견줘 시험하지는 않았다. AI 가 적은 조문은 국가법령정보센터에서 다시 확인한다. 실제 명단(이름 · 연락처)은 넣지 말고 빈 양식만 준다.\n[함께 볼 것] 칸을 고치는 지시문은 027.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "법은 원문으로, 화면은 정부 기준으로 확인했습니다")]
    rows = [("법 원문", "개인정보 보호법 제15 · 16 · 17 · 21 · 22조, 제24조의2 (2026. 9. 11. 시행)<br>시행령 제17조 (2026. 11. 10. 시행) / 처리 방법 고시 제4조 (제2026-10호)", NAVY), ("화면 원문", "KRDS 신청 다섯 단계 · 파일 업로드 / WCAG 2.2 해설 3.3.4 · 3.3.7<br>닐슨 노먼 그룹 단계 나누기 · 취소와 닫기", NAVY),
            ("못 연 것", "영국 정부 · 보건 디자인 안내서는 검색 요약만 봄 (완료 화면)<br>개인정보 포털의 동의 안내서는 열리지 않아 쓰지 않음", "#7C8AA3"), ("우리가 정한 것", "견본 문구 · 날짜 · 크기, 미리 누르지 않기, 지시문<br>우리 교육 신청에 동의가 필요한지는 담당자 확인 필요", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158; els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 390, y + 14, 1400, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 28. — 법이 바뀌면 3 ~ 5쪽부터 다시 봅니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[출처 주소] law.go.kr/법령/개인정보 보호법 · 개인정보 보호법 시행령 · 행정규칙 「개인정보 처리 방법에 관한 고시」 / krds.go.kr/html/site/service/service_04_04 ~ 04_08.html · component/component_09_04.html / w3.org/WAI/WCAG22/Understanding/ error-prevention-legal-financial-data · redundant-entry / nngroup.com/articles/ wizards · cancel-vs-close.\n[다음에 볼 것] 설문 문항 쓰기.\n[법률 자문이 아님] 조문을 화면에 옮기는 법을 정리한 것이다.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
