#!/usr/bin/env python3
# 레퍼런스 037 · 반복 행정과 법령 검토 — 2026-12-28 (사용자 요청: 두온교육 강의 자료 분석을 레퍼런스 교안으로)
# 강의 문장 · 요청문은 옮기지 않고 배운 틀만 우리말로 다시 썼다. 예시 · 요청문 · 날짜는 우리가 새로 만든 것.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("037", "레퍼런스 037 · 반복 행정과 법령 검토 — 자료를 주고, 근거를 받고, 사람이 대조하기",
         "공문 · 회의록 · 명단 · 법령 검토를 AI에게 맡기는 틀과 바로 쓰는 요청문", "레퍼런스 037 · 반복 행정과 법령 검토",
         name="AI 요청문 — 반복 행정과 법령 검토 (037)")
T, S = D.T, D.S
GRY2 = "#D5DCE8"; TINT = "#FDEBDD"; RED = "#C0392B"; DK = "#12294C"; SOFT = "#C9D3E3"; AMB = "#FFB37A"
SRC = ("[바탕] 인천소방학교 AI 행정 효율화 과정(2026. 12. 1., 두온교육) 강의 사이트를 읽고 배운 틀을 우리말로 다시 썼다. 강의 문장 · 요청문은 옮기지 않았고, 예시 · 날짜 · 명단 · 요청문은 이 교안에서 새로 지은 것(가상)이다. "
       "법령은 국가법령정보센터 원문으로 2026. 12. 28. 확인.")


def f(st, dl=0): return dict(step=st, anim="fade", delay=dl)
def r(st, dl=0): return dict(step=st, anim="rise", dur=0.5, delay=dl)
def seq(els, skip=()):
    """휴대폰 세로 「읽기 보기」의 글 차례 = 여기 적은 차례. skip 에 든 글은 읽기에서 뺀다."""
    for k, e in enumerate(els):
        if e.get("y", 0) >= 190: e["rk"] = k + 1
        if e.get("html") in skip: e["rd"] = 0
    return els


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 170, 860, 44, "레퍼런스 · 037 · 2026. 12. 28.", fs=26, color=AMB, weight=700, anim="fade", dur=0.5),
           T(p, 110, 236, 880, 260, "반복 행정과<br>법령 검토", fs=108, color=WHITE, weight=900, lh=1.14, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 530, 860, 110, "자료를 주고, 근거를 받고,<br>마지막은 사람이 대조합니다", fs=36, color=SOFT, weight=500, lh=1.5, anim="fade", delay=0.5),
           D.I(p, 1010, 0, 910, 1080, "media/iso/act-eval-desk.jpg", radius=0, anim="fade", dur=1.0, px=70, py=50, alt="책상에서 문서를 쓰는 소방공무원 두 사람"),
           T(p, 110, 960, 860, 40, "인천소방학교 지휘역량강화센터 · 업무 참고", fs=24, color=SOFT, weight=600, anim="fade", delay=0.8)]
    return D.slide("cover", els, {"fill": "#0B1B33"}, "[표지] 공문 · 회의록 · 명단 · 법령 검토를 AI에게 맡기는 방법을 우리 업무에 맞춰 정리했다.\n" + SRC, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약") + [D.H1(p, "주고, 받고, 대조합니다 — 세 걸음이 전부입니다")]
    it = [("자료를 준다", "외워서 답하게 하지 않는다.<br>과정 정보 · 메모 · 조문을<br><b>붙여 넣고</b> 시킨다."), ("근거를 받는다", "답마다 <b>조 · 항과 원문 문장</b>.<br>자료에 없으면<br>없다고 적게 한다."), ("사람이 대조한다", "날짜 · 숫자 · 조문은<br><b>담당자가 직접</b> 다시 본다.<br>결정과 책임도 사람이 진다.")]
    els.append(S(p, 380, 330, 1160, 4, LINE, shape="rect", radius=0))
    for k, (t, d) in enumerate(it):
        x = 110 + k * 580; hot = k == 2
        els += [S(p, x + 210, 272, 120, 120, ORG if hot else WHITE, str(k + 1), fs=56, color=WHITE if hot else NAVY, shape="ellipse", stroke=ORG if hot else NAVY, sw=4, weight=900, **r(k + 1)),
                T(p, x, 430, 540, 64, t, fs=46, color=ORG if hot else NAVY, weight=800, align="center", lh=1.2, **f(k + 1, .1)),
                T(p, x, 530, 540, 230, d, fs=32, color=INK, weight=500, align="center", lh=1.6, **f(k + 1, .2))]
    els += D.band(p, "그럴듯한 답이 아니라, 확인할 수 있는 답을 받는 것이 목표입니다", 4)
    return D.slide("summary", els, D.light_bg(n), "[클릭] 1 · 2 · 3 걸음, 4 결론 띠.\n[바탕] 강의의 큰 줄기(자료 제공 · 근거 확보 · 담당자 확인)를 우리말로 풀었다.\n" + SRC)


@D.add
def split(n, N):
    p = "sp"; els = D.chrome(n, N, "무엇을 맡기나") + [D.H1(p, "정리는 AI, 계산은 엑셀, 결정은 사람에게 둡니다")]
    cols = [("AI", "모양을 바꾸는 일", ["안내문 · 공문 초안", "메모를 회의록으로", "뒤섞인 명단을 한 표로", "빠진 내용 찾기"], NAVY),
            ("엑셀", "세고 더하는 일", ["인원 · 합계", "평균 · 집행률", "수료 여부 판정", "수식은 AI에게 물어보기"], MUT),
            ("사람", "책임지는 일", ["날짜 · 조문 대조", "내부 규정 확인", "처분 · 결재 판단", "보내기 직전 마지막 확인"], ORG)]
    for k, (a, b, l, c) in enumerate(cols):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 600, **r(k + 1)), S(p, x, 250, 540, 120, c, a, fs=54, radius=18, weight=900, **f(k + 1, .1)),
                T(p, x + 40, 400, 460, 60, b, fs=36, color=c if k != 1 else INK, weight=800, lh=1.3, **f(k + 1, .15))]
        for j, t in enumerate(l): els.append(T(p, x + 40, 486 + j * 82, 460, 60, "· " + t, fs=31, color=INK, weight=500, valign="middle", lh=1.3, **f(k + 1, .2 + j * .06)))
    els += D.band(p, "AI가 직접 센 합계와 평균은 그대로 보고서에 옮기지 않습니다", 4)
    return D.slide("split", els, D.light_bg(n), "[클릭] 1 AI, 2 엑셀, 3 사람, 4 결론 띠.\n[우리 판단] 세 칸으로 나눈 것은 우리 정리. 강의도 정리는 챗GPT, 계산은 엑셀로 나눠 가르쳤다.\n" + SRC)


@D.add
def five(n, N):
    p = "fv"; els = D.chrome(n, N, "요청문 다섯 요소") + [D.H1(p, "한 줄 지시에 다섯 가지를 채웁니다")]
    els.append(T(p, 110, 236, 1700, 76, "“교육 안내문 써 줘”", fs=40, color=MUT, weight=700, valign="middle", fill=PALE, radius=12, pad=28, lh=1.2))
    rows = [("역할", "소방학교에서 드론 교육을 운영하는 담당자로서"), ("자료", "아래 붙인 과정 정보만 보고"), ("할 일", "각 소방서에 보낼 안내문을 써 줘"), ("형식", "제목 한 줄과 개조식 항목, 한글 문서 반 쪽"), ("조건", "자료에 없는 것은 지어내지 말고 ‘확인 필요’")]
    for k, (a, b) in enumerate(rows):
        y = 336 + k * 108; hot = k == 4
        els += [S(p, 110, y, 240, 92, ORG if hot else NAVY, a, fs=36, radius=12, weight=800, **r(k + 1)),
                T(p, 370, y, 1440, 92, b, fs=36, color=ORG if hot else INK, weight=800 if hot else 600, valign="middle", fill=TINT if hot else WHITE, stroke=ORG if hot else LINE, sw=2, radius=12, pad=28, lh=1.25, **f(k + 1, .12))]
    els += D.band(p, "하나만 더한다면 다섯째 — 모르면 ‘확인 필요’라고 적게 하세요", 6)
    return D.slide("five", els, D.light_bg(n), "[클릭] 1~5 요소, 6 결론 띠.\n[말할 내용] 다섯 줄을 이어 읽으면 그대로 요청문이 된다.\n[바탕] 다섯 요소는 강의에서, 드론 교육 예문은 우리가 쓴 것.\n" + SRC)


@D.add
def before(n, N):
    p = "bf"; els = D.chrome(n, N, "같은 일, 다른 결과 (가상 예시)") + [D.H1(p, "자료를 안 주면, 빈칸을 상상으로 메웁니다")]
    L = [("과정", "드론 교육", 0), ("일시", "4월 중 3일간", 1), ("장소", "본관 대강당", 1), ("인원", "선착순 50명", 1), ("문의", "032-000-0000", 1)]
    R = [("과정", "소방드론 실무 1기", 0), ("일시", "2027. 3. 15.(월) ~ 3. 19.(금)", 0), ("장소", "확인 필요", 2), ("인원", "20명", 0), ("문의", "확인 필요", 2)]
    for x, head, rows, c, st in [(110, "한 줄로 시켰을 때", L, RED, 1), (990, "자료와 조건을 줬을 때", R, ORG, 2)]:
        els += [T(p, x, 240, 820, 56, head, fs=36, color=c, weight=800, lh=1.2, **f(st)), D.card(p, x, 310, 820, 460, **r(st, .1))]
        for j, (a, b, bad) in enumerate(rows):
            y = 330 + j * 84
            els += [T(p, x + 36, y, 130, 72, a, fs=30, color=MUT, weight=700, valign="middle", lh=1.2, **f(st, .15)),
                    T(p, x + 180, y + 5, 604, 62, b, fs=32, color=RED if bad == 1 else ORG if bad == 2 else INK, weight=800 if bad else 600, valign="middle", fill="#FBE9E7" if bad == 1 else TINT if bad == 2 else None, radius=8, pad=16, lh=1.2, **f(st, .2 + j * .06))]
    els += [T(p, 110, 794, 820, 60, "빨간 칸 넷은 지어낸 값", fs=30, color=RED, weight=700, lh=1.4, **f(1, .5)), T(p, 990, 794, 820, 60, "주황 칸 둘은 내가 채울 자리", fs=30, color=ORG, weight=700, lh=1.4, **f(2, .5))]
    els += D.band(p, "‘확인 필요’가 남은 초안이, 매끈하게 채워진 초안보다 안전합니다", 3)
    return D.slide("before", seq(els, ()), D.light_bg(n), "[클릭] 1 한 줄로 시킨 결과, 2 자료를 준 결과, 3 결론 띠.\n[가상] 두 결과는 차이를 보이려고 우리가 만든 견본이다. AI에서 실제로 받은 답이 아니다.\n" + SRC)


@D.add
def minutes(n, N):
    p = "mn"; els = D.chrome(n, N, "회의 메모를 회의록으로 (가상 예시)") + [D.H1(p, "정해지지 않은 담당과 기한은 ‘미정’으로 남깁니다")]
    els += [T(p, 110, 236, 560, 50, "받아 적은 메모", fs=32, color=MUT, weight=800, lh=1.2),
            T(p, 110, 300, 560, 480, "1기 드론 과정 3월 15일 시작<br><br>실습장 바닥 표시 지워짐<br>시설 담당이 2월 말까지 다시 칠하기로<br><br>외부 강사 한 분은 아직 답 없음<br>다시 연락해 보기로<br><br>간식은 안 하기로", fs=31, color=INK, weight=500, lh=1.55, fill="#FFF9E8", radius=12, pad=30),
            T(p, 690, 480, 70, 80, "›", fs=70, color=ORG, weight=900, align="center", valign="middle", lh=1.0, **f(1))]
    heads = [("주요 논의", 1), ("결정사항", 2), ("후속조치", 3)]
    body = ["실습장 바닥 표시가 지워짐<br>외부 강사 1명 회신 없음", "바닥 표시 다시 칠함<br>간식 제공하지 않음", None]
    for k, (h, st) in enumerate(heads):
        y = [236, 396, 556][k]
        els.append(S(p, 780, y, 210, 140 if k < 2 else 224, NAVY if k < 2 else ORG, h, fs=32, radius=12, weight=800, **r(st)))
        if body[k]: els.append(T(p, 1006, y, 804, 140, body[k], fs=31, color=INK, weight=600, valign="middle", fill=WHITE, stroke=LINE, sw=2, radius=12, pad=26, lh=1.5, **f(st, .12)))
    els.append(D.S(p, 1006, 556, 804, 224, WHITE, stroke=ORG, sw=3, radius=12, **r(3, .1)))
    for i, row in enumerate([("할 일", "담당", "기한"), ("바닥 표시", "시설 담당", "2월 말"), ("강사 재연락", "미정", "미정")]):
        for j, t in enumerate(row):
            m = t == "미정"
            els.append(T(p, 1032 + j * 262, 566 + i * 69, 240, 64, t, fs=30, color=MUT if i == 0 else ORG if m else INK, weight=800 if m or i == 0 else 600, valign="middle", lh=1.2, **f(3, .2)))
    els.append(T(p, 110, 800, 1700, 60, "다음에도 쓰려면 — 바뀌는 곳만 <b>[대괄호]</b>로 비운 양식으로 바꿔 달라고 하고 저장합니다.", fs=31, color=INK, weight=600, lh=1.5, **f(4)))
    els += D.band(p, "회의에 없던 결정을 만들지 않는 것이 회의록의 첫째 조건입니다", 5)
    return D.slide("minutes", seq(els, ("›",)), D.light_bg(n), "[클릭] 1 주요 논의, 2 결정사항, 3 후속조치 표, 4 양식으로 남기기, 5 결론 띠.\n[말할 내용] 강사에게 다시 연락하기로는 했지만 누가 언제까지 할지는 메모에 없다. AI가 짐작으로 채우지 않게 ‘미정’으로 두고, 담당자가 회의 뒤에 정한다.\n[가상] 메모는 지어낸 것. 세 칸(주요 논의 / 결정사항 / 후속조치)은 우리 회의록 기준.\n" + SRC)


@D.add
def roster(n, N):
    p = "rs"; els = D.chrome(n, N, "뒤섞인 명단을 한 표로 (가상 예시)") + [D.H1(p, "표를 받으면 줄 수 · 세 줄 · 합계를 봅니다")]
    raw = ["김하나, 동부, 소방교, 82점", "서부 / 이두리 / 소방장 / 91", "박세찬(남부·소방사) 58점"]
    els.append(T(p, 110, 236, 700, 50, "보내온 모양이 제각각", fs=32, color=MUT, weight=800, lh=1.2))
    for k, t in enumerate(raw): els.append(T(p, 110, 300 + k * 96, 700, 80, t, fs=31, color=INK, weight=500, valign="middle", fill="#FFF9E8", radius=10, pad=24, lh=1.2))
    els += [T(p, 826, 390, 70, 80, "›", fs=70, color=ORG, weight=900, align="center", valign="middle", lh=1.0, **f(1)),
            dict(id=D.nid(p), type="table", x=910, y=236, w=900, h=344, rows=[["이름", "소속", "계급", "점수"], ["김하나", "동부", "소방교", "82"], ["이두리", "서부", "소방장", "91"], ["박세찬", "남부", "소방사", "58"]], head=True, fs=30, **r(1, .1))]
    for k, (a, b, c) in enumerate([("줄 수", "받은 줄과<br>나온 줄이 같은가", "빠짐 · 겹침"), ("세 줄", "처음 · 가운데 · 끝을<br>원래 자료와 견주기", "뒤바뀜"), ("합계", "인원과 평균을<br>엑셀 수식으로", "계산 틀림")]):
        x = 110 + k * 580
        els += [D.card(p, x, 624, 540, 236, **r(2 + k)), T(p, x + 32, 648, 200, 60, a, fs=42, color=ORG, weight=900, lh=1.2, **f(2 + k, .1)),
                T(p, x + 270, 656, 240, 50, c, fs=26, color=MUT, weight=700, align="right", lh=1.3, **f(2 + k, .1)), T(p, x + 32, 730, 480, 110, b, fs=32, color=INK, weight=600, lh=1.45, **f(2 + k, .15))]
    els += D.band(p, "모양이 이상한 줄은 고치지 말고 따로 알려 달라고 합니다", 5)
    return D.slide("roster", els, D.light_bg(n), "[클릭] 1 정리된 표, 2 줄 수, 3 세 줄, 4 합계, 5 결론 띠.\n[가상] 이름 · 점수는 지어낸 것. 실제 교육생 명단은 외부 AI에 넣지 않는다 — 수식만 받아 엑셀에서 계산한다.\n[바탕] 검산 세 가지는 강의에서 배운 것.\n" + SRC)


QA = [("동부", 2, 90), ("서부", 8, 70), ("남부", 10, 80)]
def bars(p, st=None):
    e = []
    for k, (a, m, v) in enumerate(QA):
        x = 150 + k * 250; h = round(v * 4)
        e += [dict(id="b%d" % k, type="shape", x=x, y=770 - h, w=180, h=h, shape="rect", radius=0, fill="#AAB4C8", html=""),
              dict(id="bv%d" % k, type="text", x=x, y=770 - h - 66, w=180, h=60, html="%d점" % v, fs=40, color=NAVY, weight=900, align="center", lh=1.2),
              dict(id="bn%d" % k, type="text", x=x - 20, y=782, w=220, h=50, html="%s · %d명" % (a, m), fs=30, color=INK, weight=700, align="center", lh=1.3)]
    return e + [dict(id="bl", type="shape", x=110, y=770, w=760, h=3, shape="rect", fill=LINE, radius=0, html="")]

@D.add
def quiz(n, N):
    p = "qz"; els = D.chrome(n, N, "생각해 보기 · 전체 평균 (가상 예시)") + [D.H1(p, "세 소방서의 전체 평균은 몇 점일까요?")] + bars(p)
    for k, (a, b) in enumerate([("가", "80점 — 세 평균을 더해 3으로"), ("나", "77점 — 모두의 점수를 더해 20으로")]):
        els += [T(p, 960, 270 + k * 170, 110, 140, a, fs=56, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=14, pad=0, lh=1.0, **r(1, k * .12)),
                T(p, 1086, 270 + k * 170, 724, 140, b, fs=35, color=INK, weight=700, valign="middle", fill=WHITE, stroke=LINE, sw=2, radius=14, pad=30, lh=1.3, **f(1, .1 + k * .12))]
    els += [dict(id="cd", type="widget", kind="countdown", x=960, y=630, w=215, h=215, sec=15, unit="초", step=2, anim="fade"), T(p, 1210, 660, 600, 150, "하나를 고르고<br>까닭을 한 줄로 적습니다", fs=36, color=INK, weight=600, valign="middle", lh=1.5, **f(2, .1))]
    return D.slide("quiz", seq(els, ()), D.light_bg(n), "[클릭] 1 보기, 2 초시계 15초. 답은 다음 장.\n[가상] 숫자는 셈이 쉬운 값으로 지어냈다.\n" + SRC)

@D.add
def average(n, N):
    p = "av"; els = D.chrome(n, N, "평균의 함정 (가상 예시)") + [D.H1(p, "답은 77점 — 평균끼리 다시 평균 내지 않습니다")] + bars(p)
    els += [T(p, 960, 240, 850, 150, "평균끼리 평균<br><b>(90 + 70 + 80) ÷ 3 = 80</b>", fs=36, color=RED, weight=600, valign="middle", fill="#FBE9E7", radius=14, pad=30, lh=1.5, **r(1)),
            T(p, 960, 410, 850, 210, "모두의 점수로 평균<br>(180 + 560 + 800) ÷ 20<br><b>= 1,540 ÷ 20 = 77</b>", fs=36, color=ORG, weight=600, valign="middle", fill=TINT, radius=14, pad=30, lh=1.5, **r(2)),
            T(p, 960, 646, 850, 50, "요약표의 ‘합계’ 줄에는 따로 넣습니다", fs=31, color=NAVY, weight=800, lh=1.3, **f(3)),
            D.code(p, 960, 706, 850, 140, "인원  =SUM(B2:B4)<br>평균  =AVERAGE(명단!F2:F21)", fs=33, valign="middle", **r(3, .1))]
    els += D.band(p, "소방서 줄의 수식을 합계 줄까지 끌어 내리지 않습니다", 4)
    return D.slide("average", els, D.light_bg(n), "[클릭] 1 틀린 셈, 2 맞는 셈, 3 합계 줄 수식, 4 결론 띠.\n[계산] 90×2 = 180, 70×8 = 560, 80×10 = 800, 합 1,540 ÷ 20명 = 77.\n[왜] 소방서별 수식을 합계 줄까지 끌면 ‘합계’라는 소속을 찾게 되어 인원은 0, 평균은 #DIV/0! 이 된다. 강의 실습 엑셀을 살펴보다 찾은 점이며 강의에는 이 안내가 없다. 엑셀에서 직접 돌려 보지는 않았다.\n[칸] 명단 시트 F열 = 점수, 2~21행 = 20명, 요약 시트 2~4행 = 소방서 셋인 경우. 내 파일의 행 번호에 맞춰 바꾼다.\n" + SRC)


@D.add
def law3(n, N):
    p = "lw"; els = D.chrome(n, N, "법령 읽기", dark=True) + [D.H1(p, "답 옆에 원문 문장이 있어야 대조할 수 있습니다", color=WHITE)]
    els += [T(p, 110, 236, 1000, 50, "소방공무원 교육훈련규정 제16조제3항 · 원문", fs=30, color=AMB, weight=800, lh=1.2),
            T(p, 110, 300, 1000, 300, "③ 교육훈련기관의 장은 교육훈련을 받은 사람의 교육훈련성적을 교육훈련 수료 또는 졸업 후 10일 이내에 그 소속 소방기관장등에게 통보해야 한다.", fs=38, color=INK, weight=600, lh=1.7, valign="middle", fill=WHITE, radius=16, pad=44)]
    q = [("누가", "교육훈련기관의 장"), ("언제까지", "수료 또는 졸업 후 10일 이내"), ("누구에게", "그 소속 소방기관장등"), ("세기", "통보해야 한다 — 의무")]
    for k, (a, b) in enumerate(q):
        y = 236 + k * 94; hot = k == 1
        els.append(T(p, 1150, y, 660, 80, "<span style='color:%s'>%s</span>　%s" % ("#FFFFFF" if hot else AMB, a, b), fs=30, color=WHITE, weight=700, valign="middle", fill="#B4480B" if hot else DK, stroke=ORG if hot else "#2D4672", sw=2, radius=12, pad=24, lh=1.2, **r(1, k * .1)))
    for k, (a, b) in enumerate([("원문", "시행일을 확인하고<br>조문을 붙여 넣는다"), ("근거", "조 · 항과 문장을<br>그대로 받는다"), ("대조", "그 조 · 항을 직접<br>찾아 견준다")]):
        x = 110 + k * 580
        els += [S(p, x, 650, 540, 210, DK, stroke="#2D4672", sw=2, radius=16, **r(2, k * .12)), T(p, x + 32, 690, 150, 130, a, fs=44, color=AMB, weight=900, valign="middle", lh=1.2, **f(2, .1 + k * .12)),
                T(p, x + 190, 690, 330, 130, b, fs=30, color=WHITE, weight=600, valign="middle", lh=1.5, **f(2, .15 + k * .12))]
    els += D.band(p, "“원문에 없으면 없다고 답해 줘” — 이 한 줄이 추측을 줄여 줍니다", 3)
    return D.slide("law3", els, D.dark_bg(), "[클릭] 1 원문에서 읽을 네 가지, 2 원문 · 근거 · 대조, 3 결론 띠.\n[출처 · 원문 확인] 소방공무원 교육훈련규정(시행 2026. 7. 1., 대통령령 제36432호) 제16조제3항. https://www.law.go.kr/법령/소방공무원 교육훈련규정/제16조\n[우리 정리] 누가 · 언제까지 · 누구에게 · 세기로 나눈 것.\n" + SRC, tr="fade")


@D.add
def review(n, N):
    p = "rv"; els = D.chrome(n, N, "사례 검토표 (가상 사례)") + [D.H1(p, "규정에 없는 것은 ‘더 확인할 것’에 적습니다")]
    rows = [("사실", "3. 19.(금) 수료한 과정의 성적을 4. 2.(금)에 통보함", NAVY), ("관련 조문", "제16조제3항 “수료 또는 졸업 후 10일 이내에 … 통보해야 한다”", NAVY),
            ("판단", "기한은 3. 29.(월). 4일 넘긴 것으로 보임", NAVY), ("더 확인할 것", "늦었을 때의 처리 방법 · 학교 내부 규정 · 늦은 까닭", ORG)]
    for k, (a, b, c) in enumerate(rows):
        y = 244 + k * 154; hot = k == 3
        els += [S(p, 110, y, 330, 134, c, a, fs=38, radius=14, weight=800, **r(k + 1)),
                T(p, 460, y, 1350, 134, b, fs=36, color=INK, weight=700 if hot else 600, valign="middle", fill=TINT if hot else WHITE, stroke=ORG if hot else LINE, sw=3 if hot else 2, radius=14, pad=36, lh=1.4, **f(k + 1, .12))]
    els += D.band(p, "넷째 칸이 비어 있으면, 추측이 ‘판단’에 섞였는지 의심합니다", 5)
    return D.slide("review", els, D.light_bg(n), "[클릭] 1~4 칸, 5 결론 띠.\n[가상] 날짜는 지어낸 것. 첫날을 빼고 3. 20.부터 세면 열째 날이 3. 29.(월), 4. 2.은 14일째.\n[조심] 이 규정은 늦게 통보했을 때 어떻게 하는지를 정하고 있지 않다. 그래서 ‘판단’에 적지 않는다.\n[바탕] 네 칸은 강의에서 배운 틀.\n[출처 · 원문 확인] 소방공무원 교육훈련규정 제16조제3항.\n" + SRC)


@D.add
def dates(n, N):
    p = "dt"; els = D.chrome(n, N, "날짜 세기 (가상 날짜)") + [D.H1(p, "첫날은 빼고, 달력에서 한 칸씩 셉니다")]
    def line(y, title, days, c0, hot, st, note):
        e = [T(p, 110, y, 1700, 50, title, fs=33, color=NAVY, weight=800, lh=1.3, **f(st))]
        for k, (d, m) in enumerate(days):
            x = 110 + k * 155; on = k == hot; s0 = k == c0
            e += [T(p, x, y + 64, 145, 86, d, fs=30, color=WHITE if on or s0 else INK, weight=800, align="center", valign="middle", fill=ORG if on else NAVY if s0 else WHITE, stroke=None if on or s0 else LINE, sw=0 if on or s0 else 2, radius=10, pad=0, lh=1.2, **r(st, k * .05)),
                  T(p, x, y + 154, 145, 44, m, fs=26, color=ORG if on else MUT, weight=800 if on else 600, align="center", lh=1.3, **f(st, .1 + k * .05))]
        return e + [T(p, 110, y + 206, 1700, 50, note, fs=30, color=INK, weight=600, lh=1.4, **f(st, .7))]
    els += line(236, "‘수료 후 10일 이내’ — 3. 19.(금) 수료", [("3. 19.", "수료")] + [("3. %d." % (19 + i), str(i)) for i in range(1, 11)], 0, 10, 1, "열째 날인 <b>3. 29.(월)</b>까지 통보합니다.")
    els += line(520, "‘개시 10일 전까지’ — 3. 15.(월) 개시", [("3. %d." % (15 - i), str(i)) for i in range(10, 0, -1)] + [("3. 15.", "개시")], 10, 0, 2, "거꾸로 세면 열째 날은 3. 5.(금) — 하루 여유를 둬 <b>3. 4.(목)까지</b> 받기를 권합니다.")
    els.append(T(p, 110, 800, 1700, 64, "기한의 끝날이 토요일이나 공휴일이면 그다음 날까지가 원칙입니다. 다른 규정이 있으면 그것을 먼저 봅니다.", fs=29, color=MUT, weight=600, valign="middle", lh=1.4, **f(3)))
    els += D.band(p, "AI에게는 계산 과정을 보여 달라고 하고, 달력으로 다시 셉니다", 4)
    return D.slide("dates", seq(els, [str(i) for i in range(1, 11)] + ["3. %d." % i for i in range(5, 30)] + ["수료", "개시"]), D.light_bg(n), "[클릭] 1 수료 후 10일, 2 개시 10일 전, 3 끝날이 쉬는 날일 때, 4 결론 띠.\n[출처 · 원문 확인] 행정기본법 제6조제1항(특별한 규정이 없으면 민법을 준용), 민법 제157조(첫날을 넣지 않음), 제159조(끝날이 끝나야 만료), 제161조(끝날이 토요일 · 공휴일이면 그 다음 날).\n"
        "[우리 판단] ‘10일 전까지’는 온전한 열흘을 두어야 한다고 보면 3. 4., 날짜 차이로 보면 3. 5.로 갈릴 수 있어 이른 날을 권한다. 유권해석을 확인한 것은 아니다. 늦은 명단을 받을지는 규정만으로 정해지지 않으므로 담당자가 확인한다.\n[근거] 소방공무원 교육훈련규정 제15조제3항(개시 10일 전까지), 제16조제3항(10일 이내).\n" + SRC)


@D.add
def verbs(n, N):
    p = "vb"; els = D.chrome(n, N, "조문의 말끝과 주어") + [D.H1(p, "‘해야 한다’와 ‘할 수 있다’는 전혀 다른 말입니다")]
    rows = [("제16조제3항", "교육훈련기관의 장", "성적을 10일 이내에 통보", "해야 한다", 0), ("제19조제1항", "소방기관장등", "수료 못 한 사람을 한 차례만 다시 교육", "할 수 있다", 1),
            ("제18조제1항", "교육훈련기관의 장", "일곱 가지 경우에 퇴교처분", "할 수 있다", 1), ("제23조제2호", "징계 끝난 지 2년이 안 된 사람", "교수요원으로 임용", "될 수 없다", 2)]
    for x, w, t in [(110, 230, "조문"), (360, 430, "누가"), (810, 640, "무엇을"), (1470, 340, "말끝")]: els.append(T(p, x, 236, w, 44, t, fs=27, color=MUT, weight=800, lh=1.3))
    for k, (a, b, c, d, m) in enumerate(rows):
        y = 290 + k * 144; col = [NAVY, ORG, RED][m]
        els += [D.card(p, 110, y, 1700, 126, **r(k + 1)), T(p, 134, y, 210, 126, a, fs=29, color=MUT, weight=700, valign="middle", lh=1.3, **f(k + 1, .1)), T(p, 360, y, 430, 126, b, fs=33, color=NAVY, weight=800, valign="middle", lh=1.3, **f(k + 1, .1)),
                T(p, 810, y, 640, 126, c, fs=32, color=INK, weight=600, valign="middle", lh=1.35, **f(k + 1, .15)), T(p, 1486, y + 23, 300, 80, d, fs=34, color=WHITE, weight=800, align="center", valign="middle", fill=col if m != 1 else "#B4480B", radius=12, pad=0, lh=1.2, **f(k + 1, .25))]
    els += D.band(p, "재교육을 정하는 쪽은 학교가 아니라 그 사람의 소속 소방기관장등입니다", 5)
    return D.slide("verbs", els, D.light_bg(n), "[클릭] 1~4 조문, 5 결론 띠.\n[출처 · 원문 확인] 소방공무원 교육훈련규정 제16조제3항 · 제18조제1항 · 제19조제1항 · 제23조제2호(시행 2026. 7. 1.). 화면은 줄여 쓴 것이니 인용할 때는 원문을 쓴다. 제23조제2호 원문: ‘징계처분을 받고 그 처분기간이 끝난 날부터 2년이 지나지 않은 사람’.\n"
        "[덧붙임] ‘소방기관장등’은 제15조제1항에서 소방기관의 장 · 임용권자 · 임용제청권자를 묶어 부르는 말. 경력이 길어 자격기준(제22조)을 채워도 제23조에 걸리면 임용될 수 없다.\n[조심] 수료 기준 60점(제17조제1항)에는 예외가 있다 — 평가를 생략하고 참여도 등으로 수료를 정할 수 있다.\n" + SRC)


@D.add
def layers(n, N):
    p = "ly"; els = D.chrome(n, N, "한 층 더 찾기 · 성적 통보") + [D.H1(p, "규정 하나로 끝내지 않고 아래층까지 내려갑니다")]
    L = [("대통령령", "소방공무원 교육훈련규정 제16조제3항", "수료 후 <b>10일 이내</b>에 통보해야 한다", NAVY), ("소방청 예규", "소방공무원 교육훈련성적 평정규정 제11조제6항", "전문교육 결과에는 <b>교육시간</b>도 밝혀야 한다", ORG),
         ("학교 내부", "학사 · 교육 운영 규정", "우리 학교의 양식과 절차 — <b>확인 필요</b>", MUT)]
    for k, (a, b, c, col) in enumerate(L):
        x = 110 + k * 90; y = 250 + k * 200; w = 1700 - k * 90
        els += [D.card(p, x, y, w, 176, stroke=ORG if k == 1 else LINE, sw=3 if k == 1 else 2, **r(k + 1)), S(p, x, y, 260, 176, col, a, fs=36, radius=18, weight=800, **f(k + 1, .1)),
                T(p, x + 296, y + 22, w - 330, 48, b, fs=28, color=MUT, weight=700, lh=1.3, **f(k + 1, .15)), T(p, x + 296, y + 78, w - 330, 76, c, fs=38, color=INK, weight=600, valign="middle", lh=1.3, **f(k + 1, .2))]
    els += D.band(p, "10일만 지키고 교육시간을 빠뜨리면, 반만 맞힌 공문입니다", 4)
    return D.slide("layers", els, D.light_bg(n), "[클릭] 1 대통령령, 2 예규, 3 학교 내부, 4 결론 띠.\n[출처 · 원문 확인] 소방공무원 교육훈련성적 평정규정(소방청예규 제117호, 시행 2026. 1. 1.) 제11조제6항: ‘소방공무원 교육훈련기관의 장은 교육대상자 소속기관의 장에게 전문교육 결과를 통보할 때 교육시간을 명시하여야 한다.’ https://www.law.go.kr/LSW/admRulInfoP.do?admRulSeq=2100000271400\n"
        "[확인 필요] 우리 학교 내부 규정은 읽지 못했다. 사용하는 통보 양식에 교육시간 칸이 있는지 직접 본다.\n[덧붙임] 이 예규는 강의에 나오지 않는 내용으로, 분석하면서 새로 찾은 것이다.\n" + SRC)


def prompts(sid, kicker, title, items, band):
    @D.add
    def _(n, N):
        p = sid; els = D.chrome(n, N, kicker) + [D.H1(p, title)]
        for k, (a, c) in enumerate(items):
            x = 110 + (k % 2) * 870; y = 240 + (k // 2) * 326
            els += [D.tag(p, x, y, 250, a, fill=ORG if k == 0 else NAVY, **f(k + 1)), D.code(p, x, y + 52, 830, 256, c, fs=27, valign="middle", **r(k + 1, .05))]
        els += D.band(p, band, len(items) + 1)
        return D.slide(sid, els, D.light_bg(n), "[클릭] 1~%d 요청문, %d 결론 띠.\n[복사해 쓰기]\n" % (len(items), len(items) + 1) + "\n\n".join("■ " + a + "\n" + c.replace("<br>", "\n") for a, c in items) + "\n\n[지시어] 모두 우리가 새로 쓴 것이다. AI에 넣어 결과를 시험해 보지는 않았다.\n" + SRC)

prompts("pr1", "바로 쓰는 요청문 · 문서", "대괄호만 바꿔서 붙여 넣습니다", [
    ("공문 초안", "아래 자료로 [받는 곳]에 보낼 공문 본문을 써 줘.<br>항목은 1. 가. 1) 차례, 날짜는 2027. 3. 15.(월)처럼.<br>자료에 없는 근거와 문서 번호는 [확인 필요]로.<br>[자료]"),
    ("회의록", "메모를 안건마다 주요 논의, 결정사항, 후속조치로 나눠 줘.<br>후속조치는 할 일, 담당, 기한 표로.<br>의견과 결정을 섞지 말고, 안 정해진 것은 ‘미정’.<br>[메모]"),
    ("명단 정리", "아래 줄들을 [열 이름] 표 하나로 모아 줘.<br>처음 줄 수와 표의 줄 수를 세어 알려 줘.<br>헷갈리는 줄은 고치지 말고 따로 적어 줘.<br>[가명으로 바꾼 명단]"),
    ("거꾸로 묻기", "이 공문을 처음 받는 담당자라고 생각하고 읽어 줘.<br>다시 전화해서 물어볼 만한 것 세 가지만 적어 줘.<br>본문은 고치지 마.<br>[공문]")], "고쳐 달라고 할 때마다 날짜와 숫자가 그대로인지 다시 봅니다")
prompts("pr2", "바로 쓰는 요청문 · 법령", "근거와 ‘모르는 것’을 함께 달라고 합니다", [
    ("조문에서 답 찾기", "붙인 조문 안에서만 답해 줘.<br>답마다 조, 항과 그 문장을 그대로 옮겨 줘.<br>없으면 ‘붙인 조문에 없음’이라고 해.<br>질문: [질문]　조문: [시행일과 원문]"),
    ("사례 검토표", "사실, 관련 조문, 판단, 더 확인할 것으로 표를 만들어 줘.<br>날짜를 셌으면 센 과정을 보여 줘.<br>조문에 없는 것은 판단이 아니라 더 확인할 것에.<br>[사례]　[조문]"),
    ("인용 검사", "이 글에 나온 조문을 하나씩 원문과 견줘 줘.<br>실제로 있는지, 숫자와 기한이 같은지,<br>해야 한다와 할 수 있다가 바뀌지 않았는지.<br>[글]　[조문 원문]"),
    ("바뀐 조문", "[법령]의 옛 조문과 지금 조문을 나란히 놓고<br>달라진 낱말만 짚어 줘. 시행일을 함께 적어 줘.<br>우리 업무에서 바꿀 일은 추측이라고 표시해 줘.<br>[두 조문]")], "법령 도구를 연결했더라도 링크를 열어 원문을 한 번 봅니다")


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 업무에 옮기기", dark=True) + [D.H1(p, "가장 먼저, 드론 지정요건 검토표부터 만듭니다", color=WHITE)]
    rows = [("드론 지정요건 검토", "법정 요건 · 기관 회신 · 우리 판단 · 더 확인할 것", "국토부 고시와 공단 안내를 섞지 않기"), ("회의록", "주요 논의 · 결정사항 · 후속조치", "학교장님 말씀과 의견을 따로 적기"),
            ("교육생 추천 · 성적 통보", "기한과 교육시간을 점검 항목으로", "10일 전 명단 · 10일 이내 통보"), ("이수 현황", "수식만 받아 엑셀에서 계산", "실명은 넣지 않기")]
    for x, w, t in [(150, 520, "업무"), (690, 620, "쓰는 틀"), (1330, 460, "조심할 것")]: els.append(T(p, x, 232, w, 44, t, fs=27, color=SOFT, weight=700, lh=1.3))
    for k, (a, b, c) in enumerate(rows):
        y = 284 + k * 146; hot = k == 0
        els += [S(p, 110, y, 1700, 128, "#3A2412" if hot else DK, stroke=ORG if hot else "#2D4672", sw=3 if hot else 2, radius=16, **r(k + 1)), T(p, 150, y, 520, 128, a, fs=36, color=AMB if hot else WHITE, weight=800, valign="middle", lh=1.3, **f(k + 1, .1)),
                T(p, 690, y, 620, 128, b, fs=31, color=WHITE, weight=600, valign="middle", lh=1.4, **f(k + 1, .15)), T(p, 1330, y, 460, 128, c, fs=28, color=SOFT, weight=600, valign="middle", lh=1.4, **f(k + 1, .2))]
    els += D.band(p, "한 번 잘 나온 요청문은 업무 이름과 날짜를 붙여 저장합니다", 5)
    return D.slide("ours", els, D.dark_bg(), "[클릭] 1~4 업무, 5 결론 띠.\n[우리 판단] 순서와 쓰는 틀은 지휘역량팀 업무에 맞춘 제안이다.\n[조심] 질의회신 원문에는 담당자 이름이 있을 수 있으니 지우고 넣는다. 비공개 검토 자료는 외부 AI에 넣지 않는다.\n" + SRC, tr="fade")


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "이 다섯 가지는 편해도 하지 않습니다")]
    bad = [("실명 · 연락처 · 인사 자료를 넣는다", "‘홍길동’ · ‘○○소방서’로 바꾼다"), ("비공개 문서를 통째로 올린다", "기관 보안 지침부터 본다"), ("조문 번호를 외워서 답하게 한다", "원문을 붙이고 시행일을 적는다"),
           ("날짜 계산을 그대로 옮긴다", "달력으로 다시 센다"), ("한 대화에서 여러 일을 시킨다", "일이 바뀌면 새 대화를 연다")]
    for k, (a, b) in enumerate(bad):
        y = 240 + k * 128
        els += [D.card(p, 110, y, 780, 110, **r(k + 1)), T(p, 134, y + 25, 60, 60, "×", fs=38, color=RED, weight=900, align="center", valign="middle", lh=1.0, **f(k + 1, .1)), T(p, 206, y, 670, 110, a, fs=32, color=INK, weight=600, valign="middle", lh=1.3, **f(k + 1, .15)),
                T(p, 896, y + 25, 60, 60, "›", fs=44, color=MUT, weight=800, align="center", valign="middle", lh=1.0, **f(k + 1, .2)), D.card(p, 960, y, 850, 110, stroke=ORG, sw=3, **r(k + 1, .15)), T(p, 994, y, 790, 110, b, fs=33, color=NAVY, weight=700, valign="middle", lh=1.3, **f(k + 1, .3))]
    els += D.band(p, "입력한 글은 AI 회사 서버로 갑니다 — 보내도 되는 글인지 먼저 봅니다", 6)
    return D.slide("donts", seq(els, ("×", "›")), D.light_bg(n), "[클릭] 1~5 줄, 6 결론 띠.\n[바탕] 입력 금지와 한 대화 한 주제는 강의에서도 강조한 것. 나머지 표현은 우리가 정리했다.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "법령은 원문을, 강의는 틀만 가져왔습니다")]
    rows = [("원문 확인", "소방공무원 교육훈련규정 제15~19조 · 제22조 · 제23조 (시행 2026. 7. 1.)", NAVY), ("원문 확인", "소방공무원 교육훈련성적 평정규정 제11조제6항 (소방청예규 제117호)", NAVY), ("원문 확인", "행정기본법 제6조 · 민법 제157조 · 제159조 · 제161조", NAVY),
            ("강의 참고", "인천소방학교 AI 행정 효율화 과정 · 두온교육 (2026. 12. 1.)", MUT), ("우리 기준", "가상 사례 · 요청문 8개 · 업무 순서 · ‘3. 4.까지’ 권고", MUT), ("확인 못 함", "학교 내부 규정 · 요청문을 실제 AI에 넣은 결과 · 엑셀 실행", MUT)]
    for k, (kind, t, c) in enumerate(rows):
        y = 240 + k * 98
        els += [D.tag(p, 110, y + 20, 190, kind, fill=c, **f(1, k * .06)), T(p, 330, y, 1480, 82, t, fs=30, color=INK, weight=600, valign="middle", lh=1.35, **f(1, .05 + k * .06)), S(p, 110, y + 88, 1700, 2, GRY2, shape="rect", radius=0, **f(1, k * .06))]
    els += D.band(p, "법령은 바뀝니다 — 쓰기 전에 시행일부터 다시 확인합니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[출처 주소]\n- https://www.law.go.kr/법령/소방공무원 교육훈련규정\n- https://www.law.go.kr/LSW/admRulInfoP.do?admRulSeq=2100000271400\n- https://www.law.go.kr/법령/행정기본법/제6조\n- https://www.law.go.kr/법령/민법/제157조\n- https://duonedu.net/edu/26/12/01-fire/ (강의 사이트 · 교육생 입장 화면이 있음)\n[조심] 강의 자료 자체를 밖으로 나눠 줄 때는 강사에게 먼저 묻는다.\n" + SRC)


if __name__ == "__main__":
    D.save(audience="반복 행정 · 법령 검토 업무(본인 · 팀 참고)")
