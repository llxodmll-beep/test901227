#!/usr/bin/env python3
# 레퍼런스 047 · 위험과 확률 보여 주기 — 2026-12-28 (매일 레퍼런스 교안 · 갈래 D 숫자)
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
import random
from lib import *

NAME = "그래프 — 위험과 확률 보여 주기 (047)"
D = Deck("047", "레퍼런스 047 · 위험과 확률 보여 주기 — 몇 배 대신 100명 중 몇 명",
         "배수와 실제 인원 · 점 100개 · 분모 맞추기 · 1명 중 표현 · 모아 놓기 · 말과 숫자 함께 · 적은 인원의 흔들림", NAME, name=NAME)
T, S = D.T, D.S
_band = D.band


def band(p, t, step):
    """결론 띠 — 휴대폰 세로 읽기 보기에서 맨 끝에 오게(rk)"""
    b = _band(p, t, step); b[1]["rk"] = 99; return b


D.band = band
DK = "#12294C"; DL = "#2D4672"; SOFT = "#C9D3E3"; AMB = "#FFB37A"; RED = "#C0392B"; OFF = "#C3CCDB"; OFFD = "#33496F"
SRC = ("[확인 범위] Garcia-Retamero 외(2010) · Pighin 외(2011) · van der Bles 외(2020)는 Crossref 초록을 읽었다. Price 외(2022)는 초록과 앞부분만 원문. "
       "Hullman 외(2015)는 초록, Akl 외(2011)는 코크란 누리집의 요약문과 초록을 읽었다. 생존율은 질병관리청 「2025 급성심장정지조사 통계」 표 59(79쪽) 원문과 대조했다. Budescu 외(2014)는 검색 요약이다.")


def dots(p, x, y, cols, rows, gap, size, on, off=OFF, keep=False, order=None, **kw):
    """점 배열. keep=True 면 id 를 d0~ 로 고정(다음 장과 모핑). on = 켜진 점 수(앞에서부터), order = 자리 순서"""
    out = []
    for k in range(cols * rows):
        pos = order[k] if order else k
        e = dict(type="shape", shape="ellipse", x=x + pos % cols * gap, y=y + pos // cols * gap, w=size, h=size, fill=ORG if k < on else off, html="", id="d%d" % k if keep else D.nid(p))
        e.update(kw); out.append(e)
    return out


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 900, 44, "레퍼런스 · 그래프 · 047 · 2026. 12. 28.", fs=26, color=AMB, weight=700, anim="fade", dur=0.5),
           T(p, 110, 216, 940, 270, "위험과 확률<br>보여 주기", fs=108, color=WHITE, weight=900, lh=1.14, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 520, 860, 170, "“2.5배”는 크게 들리고,<br>“100명 중 6명에서 15명”은 눈에 보입니다", fs=36, color=SOFT, weight=500, lh=1.5, anim="fade", delay=0.5),
           T(p, 110, 960, 860, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color=SOFT, weight=600, anim="fade", delay=0.8)]
    els += dots(p, 1080, 180, 10, 10, 74, 54, 15, OFFD, keep=True)
    return D.slide("cover", els, {"fill": "#0B1B33"}, "[표지] 갈래 D(숫자 · 그래프). 오른쪽 점은 100명, 주황은 15명이다. 이 점들이 뒤의 시연 장에서 그대로 움직인다.\n" + SRC, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "오늘 찾은 것 · 한 장 요약") + [D.H1(p, "같은 숫자도 적는 법에 따라 다르게 들립니다")]
    it = [("몇 배", "100명 중 몇 명", "배수만 쓰면 효과가 커 보인다.<br>실제 인원을 <b>나란히</b> 적는다."),
          ("분모가 제각각", "분모를 하나로", "10명 중, 200명 중을 섞지 않고<br>모두 <b>100명</b>으로 맞춘다."),
          ("글자만", "점 100개", "전체 인원까지 함께 보인다.<br>해당하는 점은 <b>모아 놓는다</b>.")]
    for k, (a, b, d) in enumerate(it):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 590, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 296, 460, 50, "<s>" + a + "</s>", fs=32, color=MUT, weight=700, lh=1.2, step=k + 1, anim="fade", delay=0.1),
                T(p, x + 40, 356, 460, 60, "↓", fs=40, color=MUT, weight=700, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 436, 480, 80, b, fs=52, color=ORG if k == 0 else NAVY, weight=900, lh=1.2, step=k + 1, anim="fade", delay=0.3),
                T(p, x + 40, 570, 480, 200, d, fs=30, color=INK, weight=500, lh=1.6, step=k + 1, anim="fade", delay=0.35)]
    els += D.band(p, "숫자를 바꾸는 것이 아니라, 듣는 사람이 그릴 수 있게 적습니다", 4)
    return D.slide("summary", els, D.light_bg(n), "[클릭] 1 · 2 · 3 카드(위 = 흔한 표기, 아래 = 바꾼 표기), 4 결론 띠.\n[바탕] 첫째 = 코크란 검토(요약문), 둘째 · 셋째 = Garcia-Retamero 외 2010 · Pighin 외 2011(초록), 모아 놓기 = Price 외 2022(초록).\n" + SRC)


@D.add
def faces(n, N):
    p = "fc"; els = D.chrome(n, N, "기법 ① 배수 옆에 실제 인원") + [D.H1(p, "“2.5배” 옆에는 “100명 중 9명 더”를 적습니다")]
    els += [D.card(p, 110, 240, 820, 420, step=1, anim="rise", dur=0.5),
            T(p, 150, 272, 740, 44, "배수로 적으면", fs=28, color=MUT, weight=800, lh=1.2, step=1, anim="fade"),
            T(p, 150, 340, 740, 170, "2.5배", fs=140, color=NAVY, weight=900, lh=1.15, step=1, anim="zoom", dur=0.5, delay=0.1),
            T(p, 150, 550, 740, 80, "몇 명이 더 사는지는 알 수 없다", fs=30, color=INK, weight=600, lh=1.4, step=1, anim="fade", delay=0.3),
            D.card(p, 990, 240, 820, 420, step=2, anim="rise", dur=0.5, stroke=ORG, sw=3),
            T(p, 1030, 272, 740, 44, "100명으로 적으면", fs=28, color=ORG, weight=800, lh=1.2, step=2, anim="fade"),
            T(p, 1030, 340, 740, 170, "6명 → 15명", fs=112, color=ORG, weight=900, lh=1.4, step=2, anim="fade", delay=0.1),
            T(p, 1030, 550, 740, 80, "9명이 더 살았고, 85명은 살지 못했다", fs=30, color=INK, weight=600, lh=1.4, step=2, anim="fade", delay=0.3),
            T(p, 110, 684, 1700, 90, "일반인이 심폐소생술을 한 환자의 생존율 15.0%, 하지 않은 환자 6.1% (2025년 급성심장정지조사)", fs=27, color=MUT, weight=600, lh=1.5, step=2, anim="fade", delay=0.4),
            T(p, 110, 760, 1700, 110, "배수로 적으면 효과가 <b>더 크게 느껴지고 더 설득된다.</b> 그렇다고 더 잘 이해하는 것은 아니었다.<br>그래서 하나만 고르지 않고 둘을 함께 적는다.", fs=30, color=INK, weight=500, lh=1.6, step=3, anim="fade")]
    els += D.band(p, "배수는 관심을 끌고, 인원은 판단하게 합니다", 4)
    return D.slide("faces", els, D.light_bg(n),
        "[클릭] 1 배수, 2 인원, 3 연구 결과, 4 결론 띠.\n[출처 · 원문 표 확인] 질병관리청 「2025 급성심장정지조사 통계」 표 17(14쪽) · 표 59(79쪽), 2026. 12. 3. 발표: 일반인 심폐소생술 시행 15.0%, 미시행 6.1%, 약 2.5배. 화면의 6명 · 15명 · 9명은 반올림(6.1 → 6, 15.0 − 6.1 = 8.9 → 9).\n[원문 표] 시행 9,103명 중 1,366명 생존(1,366 ÷ 9,103 = 15.0%), 미시행 215명 생존(6.1%). 일반인 = 근무 중인 구급대원 · 의료인이 아닌 사람.\n[조심] 시행 여부를 알 수 없는 ‘미상’이 따로 있다(생존 702명, 4.9%). 6.1%는 ‘안 한 것이 확인된 환자’의 값이지 나머지 모두의 값이 아니다. 전체 생존율 9.5%와도 섞어 쓰지 않는다.\n"
        "[조심] 두 집단을 견준 조사 결과다. 심폐소생술을 받은 환자는 목격된 경우가 많은 등 조건이 다를 수 있어, 9명이 모두 심폐소생술 때문이라고 말하지 않는다(우리 판단).\n"
        "[출처 · 요약문 확인] Akl 외(2011), 코크란 검토 CD006776: 상대적인 감소율은 실제 감소폭과 견줘 이해도 차이는 거의 없고(SMD 0.02), 더 크게 느껴지고 더 설득력이 있었다(SMD 0.66). 근거 수준은 중간, 실제 행동을 잰 연구는 없었다. 저자들은 상대 수치만 따로 보고하지 말라고 권한다.\n" + SRC)


@D.add
def array(n, N):
    p = "ar"; els = D.chrome(n, N, "기법 ② 점 100개 (아이콘 배열)", dark=True) + [D.H1(p, "점 100개를 놓으면 나머지 사람까지 보입니다", color=WHITE)]
    G = dots(p, 160, 236, 10, 10, 64, 48, 6, OFFD, keep=True)
    els += G
    els += [dict(id="ov%d" % k, type="shape", shape="ellipse", x=160 + k % 10 * 64, y=236 + k // 10 * 64, w=48, h=48, fill="#FFD166", html="", step=1, anim="pop", dur=0.35, delay=(k - 6) * 0.12) for k in range(6, 15)]
    rows = [(0, ORG, "6명", "심폐소생술이 없었을 때 산 사람"), (1, "#FFD166", "+9명", "일반인이 심폐소생술을<br>했을 때와의 차이"), (2, "#8FA3C4", "85명", "그래도 살지 못한 사람")]
    for k, (st, c, a, b) in enumerate(rows):
        y = 236 + k * 214
        els += [S(p, 900, y, 910, 196, DK, radius=16, stroke=DL, sw=2, step=st, anim="rise", dur=0.45),
                T(p, 940, y, 330, 196, a, fs=84, color=c, weight=900, valign="middle", lh=1.1, step=st, anim="fade", delay=0.1),
                T(p, 1290, y, 490, 196, b, fs=32, color=WHITE, weight=600, valign="middle", lh=1.45, step=st, anim="fade", delay=0.15)]
    els += D.band(p, "숫자만 줄 때보다 점을 함께 보일 때 더 정확하게 판단했습니다", 3)
    return D.slide("array", els, D.dark_bg(),
        "[말할 내용] 점 하나가 한 사람이다. 먼저 주황 6명을 센다. 클릭하면 노란 점 9개가 하나씩 켜진다. 마지막에 꺼진 점 85개를 가리킨다 — 숨기지 않는다.\n[클릭] 1 노란 점 9개, 2 나머지 85명, 3 결론 띠.\n[코드] 원 도형 100개, 나중에 켜질 점은 같은 자리에 겹친 점을 step 1 · pop · delay 0.12초씩.\n"
        "[출처 · 초록 전문] Garcia-Retamero · Galesic · Gigerenzer(2010), Medical Decision Making: 숫자로만 주면 사람들은 분자에 너무 주목하고 분모를 덜 본다. 점 그림을 더하면 분모에 눈이 가고 치료 효과를 더 정확히 판단했다. 젊은 사람과 나이 든 사람에게 똑같이 도움이 됐다.\n[조심] 의료 정보 연구다. 소방 교육에서 잰 것은 아니다. 생존 숫자 출처는 앞 장과 같고 반올림했다.\n" + SRC)


@D.add
def denom(n, N):
    p = "dn"; els = D.chrome(n, N, "기법 ③ 분모 맞추기 (가상 숫자)") + [D.H1(p, "어느 쪽이 더 위험합니까?")]
    for k, (x, nm, t) in enumerate([(110, "가", "10명 중 1명"), (990, "나", "200명 중 14명")]):
        els += [D.card(p, x, 240, 820, 430, anim="rise", dur=0.5, delay=k * 0.12),
                T(p, x + 36, 266, 70, 70, nm, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=35, pad=0, lh=1.0),
                T(p, x + 130, 262, 660, 80, t, fs=54, color=NAVY, weight=900, valign="middle", lh=1.2)]
    els += dots(p, 243, 420, 5, 2, 116, 90, 1) + dots(p, 1036, 372, 25, 8, 30, 22, 14)
    for x, a, c in [(110, "100명 중 10명", ORG), (990, "100명 중 7명", NAVY)]:
        els.append(T(p, x, 690, 820, 100, a, fs=60, color=c, weight=900, align="center", valign="middle", lh=1.2, step=1, anim="rise", dur=0.5))
    els.append(T(p, 110, 800, 1700, 80, "1과 14를 견주면 ‘나’가 커 보인다. 분모를 맞추면 <b>‘가’가 더 위험하다.</b>", fs=32, color=INK, weight=600, align="center", valign="middle", lh=1.4, step=2, anim="fade"))
    els += D.band(p, "한 장 안에서는 분모를 하나로 — 100명, 드문 일은 1,000명", 3)
    return D.slide("denom", els, D.light_bg(n),
        "[말할 내용] 5초쯤 두고 손을 들게 한 뒤 클릭한다.\n[클릭] 1 100명으로 맞춘 값, 2 풀이, 3 결론 띠.\n[계산] 1 ÷ 10 = 10%, 14 ÷ 200 = 7%. 숫자는 지어낸 견본이다.\n[출처 · 초록 전문] 분자만 보고 분모를 놓치는 버릇(분모 무시) = Garcia-Retamero 외(2010).\n[우리 판단] ‘100명, 드문 일은 1,000명’은 우리 기준(출처 없음). 1,000명을 쓰면 그 장은 전부 1,000명으로 쓴다.\n" + SRC)


@D.add
def oneinx(n, N):
    p = "ox"; els = D.chrome(n, N, "기법 ④ ‘○명 중 1명’ 조심하기 (가상 숫자)") + [D.H1(p, "같은 확률인데 “200명 중 1명”이 더 무섭습니다")]
    for k, (x, t, d, c) in enumerate([(110, "200명 중 1명", "더 크고 무섭게 느껴진다", RED), (990, "1,000명 중 5명", "덜 무섭게 느껴진다", NAVY)]):
        els += [D.card(p, x, 240, 820, 250, step=k + 1, anim="rise", dur=0.5),
                T(p, x + 40, 272, 740, 100, t, fs=68, color=c, weight=900, lh=1.3, step=k + 1, anim="fade", delay=0.1),
                T(p, x + 40, 392, 740, 60, d, fs=30, color=INK, weight=600, lh=1.4, step=k + 1, anim="fade", delay=0.2)]
    els.append(T(p, 110, 516, 1700, 60, "둘 다 0.5% — 점으로 그리면 200개 가운데 하나", fs=32, color=NAVY, weight=800, align="center", valign="middle", lh=1.3, step=3, anim="fade"))
    els += dots(p, 122, 606, 50, 4, 34, 24, 1, step=3, anim="fade", dur=0.5)
    els.append(T(p, 110, 760, 1700, 110, "실험 7건에서 되풀이된 결과다. <b>점 그림을 함께 보이면 이 차이가 사라졌다.</b><br>겁을 주려고 ‘○명 중 1명’을 고르지 않는다.", fs=30, color=INK, weight=500, align="center", lh=1.6, step=3, anim="fade", delay=0.3))
    els += D.band(p, "적는 법으로 겁주지 않고, 점으로 있는 그대로 보여 줍니다", 4)
    return D.slide("oneinx", els, D.light_bg(n),
        "[클릭] 1 왼쪽, 2 오른쪽, 3 점 200개와 결과, 4 결론 띠.\n[계산] 1 ÷ 200 = 5 ÷ 1,000 = 0.5%.\n[출처 · 초록 전문] Pighin 외(2011), Medical Decision Making 「The 1-in-X Effect」: 실험 7건. ‘200명 중 1명’ 꼴이 ‘1,000명 중 5명’ 꼴보다 더 크고 불안하게 느껴졌고, 말로 풀어 줘도 줄지 않았지만 점 그림을 함께 주면 사라졌다. 보기 숫자도 초록에 나온 것이다.\n"
        "[검색 요약] 두 표기를 나란히 놓고 견주면 이 버릇이 나타나지 않는다는 뒤 연구(Sirota 외 2018)도 있다 — 하나만 보여 줄 때 조심하면 된다.\n[우리 판단] ‘겁주려고 고르지 않는다’는 우리 권고.\n" + SRC)


random.seed(20261228)
SC = list(range(100)); random.shuffle(SC)


@D.add
def scatter(n, N):
    p = "sc"; els = D.chrome(n, N, "시연 1 / 2 · 흩어 놓은 점 (가상 숫자)", dark=True) + [D.H1(p, "3초 안에, 주황 점은 몇 개입니까?", color=WHITE)]
    els += dots(p, 160, 236, 10, 10, 64, 48, 15, OFFD, keep=True, order=SC)
    els += [T(p, 900, 260, 910, 200, "세지 말고 느낌으로<br>숫자 하나를 적습니다", fs=52, color=WHITE, weight=800, lh=1.4),
            dict(id="cd", type="widget", kind="countdown", x=900, y=520, w=230, h=230, sec=3, unit="초", look="dark", step=1, anim="fade"),
            T(p, 1170, 520, 640, 230, "흩어진 점은 실제보다<br>많아 보이기 쉽다", fs=36, color=AMB, weight=700, valign="middle", lh=1.5, step=2, anim="fade")]
    els += D.band(p, "다음 장에서 같은 점들이 제자리로 모입니다", 3)
    return D.slide("scatter", els, D.dark_bg(),
        "[말할 내용] 적은 숫자를 몇 사람에게 물어본 뒤 넘긴다. 답은 다음 장에 있다.\n[클릭] 1 초시계 3초, 2 힌트, 3 결론 띠.\n[출처 · 초록 원문] Price 외(2022), Judgment and Decision Making 17(2): 무작위로 흩은 점은 더 큰 손해 확률로 받아들여져, 숫자나 모아 놓은 점보다 위험을 덜 택하게 했다.\n[조심] 우리 교육생도 많게 적을지는 해 봐야 안다. 적게 적어도 ‘짐작이 서로 다르다’는 것을 보여 주면 된다.\n" + SRC, trLate=True)


@D.add
def group(n, N):
    p = "gr"; els = D.chrome(n, N, "시연 2 / 2 · 모아 놓은 점 (가상 숫자)", dark=True) + [D.H1(p, "모아 놓으면 세지 않아도 15개입니다", color=WHITE)]
    els += dots(p, 160, 236, 10, 10, 64, 48, 15, OFFD, keep=True)
    for k, (a, b) in enumerate([("왼쪽 위부터 채운다", "한 줄이 10개 — 한 줄 반이면 15개"), ("색은 둘만 쓴다", "해당하는 점 하나, 나머지는 회색"), ("견줄 때는 같은 판으로", "점 100개 두 판을 나란히, 크기도 같게")]):
        y = 236 + k * 214
        els += [S(p, 900, y, 910, 196, DK, radius=16, stroke=DL, sw=2, step=k + 1, anim="rise", dur=0.45),
                T(p, 940, y + 34, 830, 60, a, fs=40, color=AMB, weight=800, lh=1.3, step=k + 1, anim="fade", delay=0.1),
                T(p, 940, y + 106, 830, 60, b, fs=30, color=WHITE, weight=500, lh=1.4, step=k + 1, anim="fade", delay=0.15)]
    els += D.band(p, "흩어 놓지 않습니다 — 위험이 실제보다 커 보입니다", 4)
    return D.slide("group", els, D.dark_bg(),
        "[말할 내용] 앞 장의 점이 그대로 움직여 모인다. 적은 숫자와 15를 견줘 본다.\n[클릭] 1 · 2 · 3 규칙, 4 결론 띠.\n[코드] 앞 장과 점의 id(d0~d99)가 같고 장 넘김이 모핑이라 자리만 옮겨 간다.\n[출처] 흩은 점이 더 커 보임 = Price 외(2022, 초록 원문 · 실험 3 숫자는 요약). 같은 연구에서 점 그림이 결정 성적 자체를 올리지는 않았다 — 만능은 아니다.\n[우리 판단] 세 규칙은 우리가 정리한 것.\n" + SRC, trLate=True)


@D.add
def words(n, N):
    p = "wd"; els = D.chrome(n, N, "기법 ⑤ 말 옆에 숫자") + [D.H1(p, "“가능성이 높다”는 사람마다 다른 숫자로 들립니다")]
    X0, W = 520, 1240
    for v in range(0, 101, 25):
        x = X0 + round(W * v / 100)
        els += [S(p, x - 1, 290, 2, 380, LINE, shape="rect", radius=0), T(p, x - 60, 240, 120, 44, "%d%%" % v, fs=26, color=MUT, weight=700, align="center", lh=1.3, rd=0)]
    for k, (t, a, b, c) in enumerate([("매우 높다", 90, 100, ORG), ("높다", 66, 100, "#F08C4A"), ("낮다", 0, 33, "#6F8FC2"), ("매우 낮다", 0, 10, SKY)]):
        y = 306 + k * 92; x = X0 + round(W * a / 100); w = round(W * (b - a) / 100); right = a > 50
        els += [T(p, 110, y, 390, 70, "가능성이 " + t, fs=34, color=NAVY, weight=800, valign="middle", lh=1.2, rk=10 + k * 2),
                S(p, x, y, w, 70, c, radius=8, step=1, anim="wipe", dur=0.6, delay=k * 0.15),
                T(p, x - 250 if right else x + w + 20, y, 230, 70, "%d~%d%%" % (a, b), fs=32, color=INK, weight=800, valign="middle", align="right" if right else "left", lh=1.2, step=1, anim="fade", delay=0.4 + k * 0.15, rk=11 + k * 2)]
    els += [T(p, 110, 690, 1700, 50, "기후 보고서(IPCC)가 정해 둔 뜻이다. 그런데 24개 나라 사람들은 대체로 50%에 가깝게 읽었다.", fs=30, color=INK, weight=600, lh=1.4, step=2, anim="fade", rk=30),
            T(p, 110, 760, 1700, 100, "말과 숫자를 함께 적자, 끝쪽 말(매우 높다 · 매우 낮다)을 뜻대로 읽은 비율이 <b>약 두 배</b>가 됐다.", fs=30, color=INK, weight=600, lh=1.5, step=3, anim="fade", rk=31)]
    els += D.band(p, "“비 올 가능성이 높음(100번 중 70번)”처럼 괄호 하나를 더합니다", 4)
    return D.slide("words", els, D.light_bg(n),
        "[말할 내용] 먼저 ‘가능성이 높다’를 들으면 몇 %가 떠오르는지 한 사람씩 말하게 한 뒤 클릭한다.\n[클릭] 1 정해 둔 범위, 2 사람들이 읽은 결과, 3 함께 적었을 때, 4 결론 띠.\n[출처 · 검색 요약] Budescu 외(2014), Nature Climate Change: 24개국 · 17개 언어 · 25개 표본. IPCC 의 말을 뜻보다 50%에 가깝게 읽었고, 말과 숫자를 함께 주면 끝쪽 말에서 뜻대로 읽은 비율이 거의 두 배가 됐다.\n"
        "[우리 판단] 우리말 이름(매우 높다 · 높다 · 낮다 · 매우 낮다)은 very likely · likely · unlikely · very unlikely 를 우리가 옮긴 것. 날씨 문장의 70번은 견본이다.\n" + SRC)


@D.add
def wobble(n, N):
    p = "wb"; els = D.chrome(n, N, "기법 ⑥ 적은 인원의 흔들림 (모의 뽑기)") + [D.H1(p, "20명 중 몇 명은 회차마다 저절로 흔들립니다")]
    random.seed(20261228); tot = []
    for r in range(5):
        y = 246 + r * 104; hits = [random.random() < 0.15 for _ in range(20)]; tot.append(sum(hits)); st = r + 1 if r < 2 else 3; base = 0 if r < 3 else (r - 2) * 0.5
        els.append(T(p, 110, y, 170, 84, "%d회차" % (r + 1), fs=30, color=NAVY, weight=800, valign="middle", lh=1.2, step=st, anim="fade", delay=base, rk=10 + r * 2))
        for k, h in enumerate(hits):
            els.append(S(p, 290 + k * 50, y + 22, 40, 40, ORG if h else OFF, shape="ellipse", step=st, anim="pop", dur=0.25, delay=base + k * (0.08 if r < 2 else 0.03)))
        els.append(T(p, 1310, y, 150, 84, "%d명" % tot[-1], fs=44, color=ORG, weight=900, valign="middle", align="right", lh=1.2, step=st, anim="fade", delay=base + (1.7 if r < 2 else 0.7), rk=11 + r * 2))
    print("모의 뽑기", tot)
    els += [D.card(p, 1500, 246, 310, 500, step=4, anim="rise", dur=0.5),
            T(p, 1526, 276, 260, 90, "다섯 회 모두<br>확률은 15%", fs=28, color=MUT, weight=700, lh=1.5, step=4, anim="fade", delay=0.1, rk=30),
            T(p, 1526, 396, 260, 90, "1~5명", fs=66, color=NAVY, weight=900, lh=1.2, step=4, anim="fade", delay=0.2, rk=31),
            T(p, 1526, 510, 260, 200, "열 번 중 아홉 번은<br>이 사이에서<br>나온다", fs=28, color=INK, weight=600, lh=1.55, step=4, anim="fade", delay=0.25, rk=32),
            T(p, 110, 780, 1700, 90, "6명에서 2명으로 줄었다고 “교육이 나빠졌다”고 쓰지 않는다. 여러 회차를 묶어 말한다.", fs=32, color=INK, weight=700, valign="middle", lh=1.4, step=5, anim="fade", rk=33)]
    els += D.band(p, "적은 인원의 숫자는 비율 대신 “20명 중 3명”으로 적습니다", 6)
    return D.slide("wobble", els, D.light_bg(n),
        "[말할 내용] 한 회차가 한 줄이다. 점이 하나씩 켜지는 동안 몇 명일지 맞혀 보게 한다.\n[클릭] 1 · 2 한 줄씩, 3 나머지 세 줄, 4 범위, 5 쓰는 법, 6 결론 띠.\n[계산] 확률 15%로 20명을 컴퓨터가 무작위로 뽑은 다섯 번(seed 20261228, 한 번 정한 뒤 바꾸지 않음) = " + " · ".join("%d명" % t for t in tot) + ". 이항분포로 1~5명이 나올 확률은 89.4%.\n"
        "[출처 · 초록 확인] 하나씩 차례로 보여 주는 방식은 Hullman 외(2015, PLOS ONE)의 ‘가상 결과 그림(HOPs)’에서 가져왔다: 둘 이상의 값을 견주는 판단에서 오차 막대보다 정확했고, 값 하나를 볼 때는 비슷했다. 이 장은 그 방식을 응용한 것이지 같은 실험이 아니다.\n"
        "[초록] van der Bles 외(2020): 불확실한 범위를 숫자로 밝혀도 신뢰는 조금만 줄었고, 주로 말로만 밝혔을 때 줄었다.\n[우리 판단] 쓰는 법과 결론 띠.\n" + SRC)


@D.add
def phrases(n, N):
    p = "ph"; els = D.chrome(n, N, "바로 쓰는 지시어") + [D.H1(p, "Claude 에게는 이렇게 시킵니다")]
    cm = [("바꾸기", "이 장의 ‘몇 배’ 옆에 100명 중 몇 명에서 몇 명인지도 적어 줘. 반올림했으면 노트에 원래 값을"), ("점 그림", "점 100개로 그려 줘. 해당하는 점은 왼쪽 위부터 모으고 클릭하면 하나씩 켜지게"),
          ("분모", "이 표에서 분모가 다른 비율을 찾아 모두 100명 기준으로 맞춰 줘. 계산도 보여 주고"), ("말 고치기", "‘가능성이 높다’ 같은 말을 찾아 숫자를 붙여 줘. 근거가 없으면 확인 필요로"),
          ("보고서", "인원이 30명보다 적은 비율은 퍼센트 대신 ‘몇 명 중 몇 명’으로 적어 줘"), ("근거", "이 비율의 조사 이름 · 기간 · 대상을 아래에 한 줄로 적어 줘")]
    for k, (a, c) in enumerate(cm):
        r, q = divmod(k, 2); x = 110 + q * 870; y = 244 + r * 212
        els += [D.tag(p, x, y, 200, a, fill=ORG if k == 1 else NAVY, step=r + 1, anim="fade", delay=q * 0.1),
                D.code(p, x, y + 52, 830, 136, "“" + c + "”", fs=25, valign="middle", step=r + 1, anim="rise", dur=0.5, delay=0.05 + q * 0.1)]
    els += D.band(p, "“그래프 그려 줘”보다 “100명 기준으로”가 먼저입니다", 4)
    return D.slide("phrases", els, D.light_bg(n), "[클릭] 1 · 2 · 3 줄(두 칸씩), 4 결론 띠.\n[우리 판단] 지시어와 ‘30명보다 적으면’은 우리 기준이다(출처 없음). 심폐소생술 교안은 담당 규칙(고치기 전에 질문)을 먼저 따른다.\n" + SRC)


@D.add
def donts(n, N):
    p = "dt"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "숫자를 오해하게 만드는 다섯 가지")]
    bad = [("배수만 크게 쓴다", "바로 옆에 100명 중 몇 명을 적는다"), ("분모를 섞어 쓴다", "한 장에는 100명이나 1,000명 하나만"), ("나쁜 결과를 뺀다", "살지 못한 85명도 점으로 남긴다"),
           ("견줬을 뿐인데 원인이라 쓴다", "“했을 때와 안 했을 때의 차이”라고 쓴다"), ("20명의 결과를 %로 쓴다", "“20명 중 3명”이라고 쓴다")]
    for k, (a, b) in enumerate(bad):
        y = 240 + k * 128
        els += [D.card(p, 110, y, 780, 110, step=k + 1, anim="rise", dur=0.5),
                T(p, 134, y + 25, 60, 60, "×", fs=38, color=RED, weight=900, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.1),
                T(p, 206, y, 660, 110, a, fs=31, color=INK, weight=600, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=0.15, rk=10 + k * 2),
                T(p, 896, y + 25, 60, 60, "›", fs=44, color=MUT, weight=800, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.2),
                D.card(p, 960, y, 850, 110, step=k + 1, anim="rise", dur=0.5, delay=0.15, stroke=ORG, sw=3),
                T(p, 990, y, 800, 110, b, fs=30, color=NAVY, weight=700, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=0.3, rk=11 + k * 2)]
    els += D.band(p, "결재권자가 “그래서 몇 명이냐”고 묻기 전에 적어 둡니다", 6)
    return D.slide("donts", els, D.light_bg(n), "[클릭] 1~5 줄, 6 결론 띠.\n[근거] 첫째~둘째 줄은 앞 장의 연구. 셋째~다섯째 줄과 결론 띠는 우리 판단.\n" + SRC)


@D.add
def howto(n, N):
    p = "ht"; els = D.chrome(n, N, "TAESTEP 에 넣는 법", dark=True) + [D.H1(p, "점 그림 장은 복제해서 숫자만 바꿉니다", color=WHITE)]
    st = [("1", "이 교안 4장을 복제", "편집 화면에서 장을 고르고 Ctrl+C, 내 교안에서 Ctrl+V"), ("2", "켤 점의 수를 맞춘다", "왼쪽 위부터 세어 색을 바꾼다. 합은 100"), ("3", "더해지는 점은 클릭으로", "겹친 점을 고르고 [모션] 탭에서 1번 클릭 · 튀어나오기"),
          ("4", "두 장을 이어 움직인다", "장을 복제해 점 자리만 옮기고 장 넘김을 모핑으로"), ("5", "출처 한 줄을 적는다", "조사 이름 · 기간 · 대상, 반올림했으면 원래 값")]
    for k, (a, t, d) in enumerate(st):
        y = 240 + k * 128
        els += [S(p, 110, y, 1700, 112, DK, radius=16, stroke=DL, sw=2, step=k + 1, anim="rise", dur=0.45),
                T(p, 140, y + 21, 70, 70, a, fs=36, color=NAVY, weight=900, align="center", valign="middle", fill=AMB, radius=35, pad=0, lh=1.0, step=k + 1, anim="fade", delay=0.1, rd=0),
                T(p, 250, y, 560, 112, t, fs=36, color=WHITE, weight=800, valign="middle", lh=1.25, step=k + 1, anim="fade", delay=0.1, rk=10 + k * 2),
                T(p, 830, y, 950, 112, d, fs=28, color=SOFT, weight=500, valign="middle", lh=1.4, step=k + 1, anim="fade", delay=0.15, rk=11 + k * 2)]
    els += D.band(p, "점을 하나하나 고치기 번거로우면 Claude 에게 숫자만 불러 줍니다", 6)
    return D.slide("howto", els, D.dark_bg(), "[클릭] 1~5 순서, 6 결론 띠.\n[코드] 점 = shape ellipse 48×48, 간격 64, 10 × 10. 더해지는 점 = 같은 자리에 겹친 점 step 1 · anim pop · delay 0.12초씩. 이어 움직이기 = 두 장의 점 id 같게 + tr morph.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "논문은 대부분 초록까지만 읽었습니다")]
    rows = [("초록 확인", "점 그림과 분모 — Garcia-Retamero 외(2010) · ‘○명 중 1명’ — Pighin 외(2011) · 하나씩 보여 주기 — Hullman 외(2015)", NAVY),
            ("초록 · 앞부분", "흩은 점과 모은 점 — Price 외(2022) · 범위 밝히기 — van der Bles 외(2020, 초록만)", NAVY),
            ("요약문 확인", "배수와 인원 — 코크란 검토(2011)", NAVY),
            ("원문 표 확인", "생존율 15.0% · 6.1% — 질병관리청 「2025 급성심장정지조사 통계」 표 59", NAVY),
            ("검색 요약", "말과 숫자 — Budescu 외(2014)", MUT),
            ("직접 계산", "20명 다섯 회 모의 뽑기 · 1~5명이 나올 확률 89.4%", MUT),
            ("확인 못 함", "소방 교육생에게서의 효과", MUT)]
    for k, (kind, t, c) in enumerate(rows):
        y = 232 + k * 92
        els += [D.tag(p, 110, y + 20, 200, kind, fill=c, step=1, anim="fade", delay=k * 0.06, rk=10 + k * 2),
                T(p, 340, y, 1470, 80, t, fs=27, color=INK, weight=600, valign="middle", lh=1.35, step=1, anim="fade", delay=0.05 + k * 0.06, rk=11 + k * 2),
                S(p, 110, y + 85, 1700, 2, LINE, shape="rect", radius=0, step=1, anim="fade", delay=k * 0.06)]
    els += D.band(p, "교안에 넣을 숫자는 조사 원문 표에서 한 번 더 맞춥니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소]\n- https://doi.org/10.1177/0272989X10369000\n- https://doi.org/10.1177/0272989X11403490\n- https://doi.org/10.1017/S1930297500009153\n- https://doi.org/10.1073/pnas.1913678117\n- https://www.cochrane.org/evidence/CD006776_using-different-statistical-formats-presenting-health-information\n- https://doi.org/10.1038/nclimate2194\n- https://doi.org/10.1371/journal.pone.0142444\n"
        "- https://www.kdca.go.kr/bbs/kdca/41/313670/artclView.do (질병관리청 보도자료 · 발표 자료)\n- https://www.kdca.go.kr/injury/biz/injury/recsroom/statsSmMain.do (통계집: 국가손상정보포털 → 자료실 → 통계집)\n" + SRC)


if __name__ == "__main__":
    D.save()
