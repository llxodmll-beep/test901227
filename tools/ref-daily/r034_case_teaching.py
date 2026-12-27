#!/usr/bin/env python3
# 레퍼런스 034 · 사고 사례로 가르치기 — 2026-12-27 (매일 레퍼런스 교안 · 갈래 G 사례 뜯어보기)
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("034", "레퍼런스 034 · 사고 사례로 가르치기 — 결말을 숨기고, 멈추고, 까닭을 묻기",
         "공공기관 사고 자료의 구성을 뜯어보고 우리 교안의 여섯 장면으로 옮기기", "레퍼런스 034 · 사고 사례로 가르치기")
T, S = D.T, D.S
GRY2 = "#D5DCE8"; TINT = "#FDEBDD"; RED = "#C0392B"; DK = "#12294C"; SOFT = "#C9D3E3"; AMB = "#FFB37A"
A = "media/firstin-g-street-n-h-c6.jpg"; B = "media/firstin-g-arrive2-n-h-c6h.jpg"
SRC = ("[확인 범위] 논문 두 편(Joung 외 2006 · Tannenbaum & Cerasoli 2013)은 Crossref 에 등록된 초록 전문만 읽었다(본문은 못 읽음). "
       "Ellis & Davidi 2005 · IChemE 사례 · NIOSH 보고서 · CSB 영상은 검색 요약이다. 시연 속 화재는 지어낸 가상 사례이고, 전술의 옳고 그름을 말하지 않는다.")


def scene(p, src, y=230, h=640, w=1130):
    return dict(id="pic", type="image", x=110, y=y, w=w, h=h, src=src, fit="cover", radius=16)


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 170, 900, 44, "레퍼런스 · 034 · 2026. 12. 27.", fs=26, color=AMB, weight=700, anim="fade", dur=0.5),
           T(p, 110, 236, 900, 260, "사고 사례로<br>가르치기", fs=108, color=WHITE, weight=900, lh=1.14, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 530, 860, 110, "결말을 먼저 말하면 구경이 되고,<br>멈추고 물으면 훈련이 됩니다", fs=36, color=SOFT, weight=500, lh=1.5, anim="fade", delay=0.5),
           D.I(p, 1010, 0, 910, 1080, "media/iso/act2-radio.jpg", radius=0, anim="fade", dur=1.0, px=52, py=50),
           T(p, 110, 960, 860, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color=SOFT, weight=600, anim="fade", delay=0.8)]
    return D.slide("cover", els, {"fill": "#0B1B33"},
        "[표지] 갈래 G(잘 만든 사례 뜯어보기). 사고 사례를 다루는 공공기관 자료와 연구를 뜯어보고, 우리 교안에서 쓰는 장면 순서로 옮겼다.\n" + SRC, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "오늘 찾은 것 · 한 장 요약") + [D.H1(p, "결말을 숨기고, 멈추고, 까닭을 묻습니다")]
    it = [("1", "결말을 숨긴다", "결과를 먼저 알면 앞선 판단이<br>전부 <b>뻔한 실수</b>로 보인다.<br>그때 알던 것만 보여 준다."),
          ("2", "멈추고 고르게 한다", "결정하는 순간에 화면을 멈추고<br><b>각자 하나를 고르게</b> 한다.<br>고른 뒤에 이어서 보여 준다."),
          ("3", "까닭을 묻는다", "누가 틀렸는지보다<br><b>무엇을 보고 그렇게 했는지</b>.<br>되짚는 대화까지가 수업이다.")]
    for k, (no, t, d) in enumerate(it):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 590, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 290, 120, 130, no, fs=110, color=ORG if k == 1 else NAVY, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 450, 480, 60, t, fs=40, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 540, 480, 240, d, fs=30, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "사례 수업의 주인공은 사고가 아니라, 멈춘 화면 앞의 교육생입니다", 4)
    return D.slide("summary", els, D.light_bg(n), "[클릭] 1 · 2 · 3 카드, 4 결론 띠.\n[바탕] 1 · 2 = IChemE 상호작용 사례 연구(검색 요약), 3 = 디브리핑 메타분석(초록)과 Fire Engineering 의 글(검색 요약). 셋으로 묶은 것은 우리 정리.\n" + SRC)


@D.add
def order(n, N):
    p = "od"; els = D.chrome(n, N, "기법 ① 순서 바꾸기") + [D.H1(p, "결말을 맨 앞에 두면, 생각할 거리가 사라집니다")]
    rows = [(270, "흔한 순서", MUT, ["결말", "잘못한 점", "그날의 상황", "교훈"], 0, 1), (560, "바꾼 순서", ORG, ["그날의 상황", "멈춤 · 선택", "결말", "되짚기"], 2, 2)]
    for y, name, c, seq, hot, st in rows:
        els.append(T(p, 110, y, 400, 44, name, fs=30, color=c, weight=800, step=st, anim="fade"))
        for k, t in enumerate(seq):
            x = 110 + k * 432; on = k == hot
            els.append(T(p, x, y + 60, 372, 120, t, fs=36, color=WHITE if on else NAVY, weight=800, align="center", valign="middle",
                         fill=(RED if st == 1 else ORG) if on else WHITE, stroke=LINE if not on else None, sw=0 if on else 2, radius=16, pad=0, lh=1.2, step=st, anim="rise", dur=0.45, delay=k * 0.14))
            if k < 3: els.append(T(p, x + 372, y + 85, 60, 70, "›", fs=50, color=MUT, weight=800, align="center", valign="middle", lh=1.0, step=st, anim="fade", delay=0.1 + k * 0.14))
    els += [T(p, 110, 466, 1700, 50, "“왜 저걸 몰랐지?” — 이미 답을 아는 눈으로 본다", fs=30, color=RED, weight=700, step=1, anim="fade", delay=0.7),
            T(p, 110, 756, 1700, 50, "“나라면 어떻게 했을까?” — 그 자리에 선 눈으로 본다", fs=30, color=ORG, weight=700, step=2, anim="fade", delay=0.7)]
    els += D.band(p, "결말을 뒤로 옮기는 것부터 시작합니다", 3)
    return D.slide("order", els, D.light_bg(n),
        "[클릭] 1 흔한 순서, 2 바꾼 순서, 3 결론 띠.\n[출처 · 검색 요약] 사후 확신 편향(hindsight bias): 결과를 알고 나면 무엇이 잘못됐는지 훤히 보이고, 한번 안 것을 모르는 상태로 되돌릴 수 없다. IChemE Hazards 26 논문은 그래서 결과를 처음에 밝히지 않는 사례를 만들었다고 한다.\n"
        "[우리 판단] 네 칸 순서와 따옴표 속 말은 우리가 만든 견본. \n" + SRC)


INFO = [("신고", "“3층에서 연기가 나요”"), ("눈에 보이는 것", "3층 창이 까맣게 그을림"), ("아직 모르는 것", "안에 사람이 있는지")]


def infos(p, st0):
    e = []
    for k, (a, b) in enumerate(INFO):
        y = 230 + k * 218; st = {} if st0 is None else dict(step=st0 + k, anim="rise", dur=0.5)
        e += [dict(id="ic%d" % k, type="shape", x=1280, y=y, w=530, h=204, shape="round", radius=16, fill=DK if k < 2 else "#3A2412", stroke="#2D4672" if k < 2 else ORG, sw=2, html="", **st),
              dict(id="ia%d" % k, type="text", x=1310, y=y + 28, w=470, h=44, html=a, fs=26, color=AMB, weight=800, lh=1.2, **st),
              dict(id="ib%d" % k, type="text", x=1310, y=y + 84, w=470, h=96, html=b, fs=34, color=WHITE, weight=700, lh=1.35, **st)]
    return e


@D.add
def demo1(n, N):
    p = "d1"; els = D.chrome(n, N, "시연 1 / 4 · 그때 알던 것만 (가상 사례)", dark=True) + [D.H1(p, "저녁 7시, 현장에 막 도착했습니다", color=WHITE)]
    els += [scene(p, A)] + infos(p, 1)
    els += D.band(p, "정보는 한 번에 하나씩 — ‘아직 모르는 것’도 한 칸을 줍니다", 4)
    return D.slide("demo1", els, D.dark_bg(),
        "[말할 내용] 제목을 읽고 잠시 그림만 보게 한다. 결말은 말하지 않는다. 그림 4층 창에는 손을 흔드는 사람이 처음부터 있다 — 알려 주지 않고 넘어간다. 먼저 찾은 교육생이 있으면 “어디서 보았습니까”라고 묻고 모두에게 말하게 한다.\n[클릭] 1 신고, 2 눈에 보이는 것, 3 아직 모르는 것, 4 결론 띠.\n[코드] 정보 칸마다 step 을 하나씩. 다음 장과 요소 id 를 같게 해 모핑으로 이어진다(004 회차).\n[가상] 시각 · 신고 내용은 지어낸 것이다. 그림은 「실기평가표 해설」의 배경.\n" + SRC, tr="fade")


@D.add
def demo2(n, N):
    p = "d2"; els = D.chrome(n, N, "시연 2 / 4 · 멈추고 고르기 (가상 사례)", dark=True) + [D.H1(p, "지금, 가장 먼저 무엇을 확인하겠습니까?", color=WHITE)]
    pic = scene(p, A, h=400, w=700); els.append(pic)
    for k, (a, b) in enumerate([("가", "안에 사람이 있는지"), ("나", "불이 어디로 번지는지"), ("다", "물을 댈 수 있는지")]):
        y = 230 + k * 140
        els += [S(p, 850, y, 960, 120, DK, radius=16, stroke="#2D4672", sw=2, step=1, anim="rise", dur=0.45, delay=k * 0.12),
                T(p, 876, y + 24, 72, 72, a, fs=34, color=NAVY, weight=900, align="center", valign="middle", fill=AMB, radius=36, pad=0, lh=1.0, step=1, anim="fade", delay=0.1 + k * 0.12),
                T(p, 980, y, 800, 120, b, fs=38, color=WHITE, weight=700, valign="middle", lh=1.2, step=1, anim="fade", delay=0.1 + k * 0.12)]
    els += [dict(id="cd", type="widget", kind="countdown", x=110, y=655, w=215, h=215, sec=20, unit="초", look="dark", step=2, anim="fade"),
            T(p, 360, 680, 1450, 170, "20초 동안 말하지 않고 <b>혼자 고른다.</b><br>종이에 가 · 나 · 다 중 하나와 까닭을 한 줄로 적는다.", fs=34, color=WHITE, weight=500, lh=1.6, valign="middle", step=2, anim="fade", delay=0.2)]
    els += D.band(p, "먼저 적게 하면, 목소리 큰 사람을 따라가지 않습니다", 3)
    return D.slide("demo2", els, D.dark_bg(),
        "[말할 내용] 보기를 띄우고 바로 초시계를 돌린다. 정답이 있는 문제가 아니라고 먼저 말해 준다.\n[클릭] 1 보기 셋, 2 초시계 20초와 적기, 3 결론 띠.\n[코드] widget countdown · sec 20. 클릭하는 순간 시작한다.\n"
        "[출처 · 검색 요약] IChemE 사례는 이야기의 정해진 지점마다 참가자가 결정하게 하고, 결과는 미리 알려 주지 않는다. Fire Engineering 은 결정 지점마다 질문을 주고 그 결정에 불이 어떻게 반응하는지 보여 주는 방법을 소개한다.\n"
        "[우리 판단] 20초 · 혼자 적기 · ‘목소리 큰 사람’은 우리 진행 요령(출처 없음). 세 보기는 토론용이며 실제 우선순위는 표준작전절차와 교재를 따른다.\n" + SRC)


@D.add
def demo3(n, N):
    p = "d3"; els = D.chrome(n, N, "시연 3 / 4 · 이어서 보여 주기 (가상 사례)", dark=True) + [D.H1(p, "다시 보십시오. 놓친 것이 있습니까?", color=WHITE)]
    els += [scene(p, B), S(p, 596, 316, 92, 92, "transparent", shape="ellipse", stroke="#FFD166", sw=6, step=1, anim="zoom", dur=0.6)]
    els += [S(p, 1280, 230, 530, 210, "#3A2412", radius=16, stroke=ORG, sw=3, step=1, anim="rise", dur=0.5),
            T(p, 1310, 256, 470, 44, "처음부터 그림에 있던 것", fs=26, color=AMB, weight=800, lh=1.2, step=1, anim="fade", delay=0.15),
            T(p, 1310, 310, 470, 110, "4층 창에 사람이<br>있습니다. 보셨습니까?", fs=36, color=WHITE, weight=800, lh=1.35, step=1, anim="fade", delay=0.2)]
    for k, t in enumerate(["내 선택을 바꿀 것인가", "누구에게 뭐라고 말할까", "왜 말하지 않았을까"]):
        els.append(T(p, 1280, 470 + k * 136, 530, 116, t, fs=30, color=WHITE, weight=700, valign="middle", fill=DK, radius=16, pad=28, lh=1.3, step=2, anim="rise", dur=0.45, delay=k * 0.12))
    els += D.band(p, "못 본 사람을 탓하지 않고, 어떻게 하면 다 함께 보는지를 묻습니다", 3)
    return D.slide("demo3", els, D.dark_bg(),
        "[말할 내용] 제목만 띄우고 10초쯤 찾게 한 뒤, 노란 동그라미로 창을 가리키고, 앞 장에서 본 사람은 손을 들게 한다. 보고도 말하지 않은 사람이 있으면 나무라지 말고 까닭을 묻는다. 답을 바꾼 사람과 안 바꾼 사람에게도 까닭을 묻는다.\n[클릭] 1 동그라미와 질문, 2 물을 것 셋, 3 결론 띠.\n[코드] 그림이 앞 장과 같은 id 라 모핑으로 이어지고, 소방차가 도착한 장면으로 바뀐다.\n[가상] 장면은 지어낸 것. 그림 속 사람은 「실기평가표 해설」 배경에 원래 그려져 있다. 그림을 바꾸면 동그라미 자리도 다시 맞춘다.\n" + SRC)


@D.add
def demo4(n, N):
    p = "d4"; els = D.chrome(n, N, "시연 4 / 4 · 되짚기 (가상 사례)", dark=True) + [D.H1(p, "그때 알던 것과 나중에 안 것을 나눠 적습니다", color=WHITE)]
    L = ["3층에서 연기가 난다", "3층 창에 그을음이 있다", "사람이 있는지는 모른다"]; R = ["4층 창에 사람이 있었다", "처음부터 보이는 자리였다", "본 사람도 말하지 않았다"]
    for x, name, c, items, st in [(110, "그때 알던 것", AMB, L, 1), (990, "나중에 안 것", "#8FC1F5", R, 2)]:
        els += [S(p, x, 240, 820, 450, DK, radius=18, stroke="#2D4672", sw=2, step=st, anim="rise", dur=0.5),
                T(p, x + 36, 268, 740, 50, name, fs=34, color=c, weight=800, lh=1.2, step=st, anim="fade", delay=0.15)]
        for k, t in enumerate(items):
            hot = st == 2 and k == 2
            els.append(T(p, x + 36, 346 + k * 108, 748, 88, t, fs=32, color=WHITE, weight=800 if hot else 500, valign="middle", fill="#1B3A68" if not hot else "#7A3413", radius=12, pad=24, lh=1.3, step=st, anim="fade", delay=0.25 + k * 0.12))
    els.append(T(p, 110, 720, 1700, 130, "왼쪽만으로 판단을 평가한다. 오른쪽은 <b>다음에 바꿀 절차</b>로 옮긴다.<br>이 사례라면 — 도착하면 창을 위에서 아래로 훑고, 본 것을 소리 내어 말한다.", fs=32, color=WHITE, weight=500, lh=1.6, step=3, anim="fade"))
    els += D.band(p, "교훈은 ‘조심하자’가 아니라 ‘다음엔 이렇게 하자’로 끝냅니다", 4)
    return D.slide("demo4", els, D.dark_bg(),
        "[말할 내용] 왼쪽에 없는 것을 가지고 그 사람을 나무라지 않는다. 그다음 오른쪽을 보고 ‘어떻게 하면 더 빨리 알 수 있었나’를 묻는다.\n[클릭] 1 그때 알던 것, 2 나중에 안 것, 3 쓰는 법, 4 결론 띠.\n"
        "[출처 · 검색 요약] Fire Engineering(Halton): 사고 뒤에 대원의 행동을 볼 때는, 그 순간에는 그 행동이 그들에게 이치에 맞았다는 가정에서 시작해야 한다.\n[우리 판단] 두 칸으로 나누는 표와 ‘창을 훑고 소리 내어 말한다’는 우리가 만든 견본 — 실제 절차는 표준작전절차를 따른다. ‘본 사람도 말하지 않았다’는 앞 장에서 나온 대답에 맞춰 바꿔 말한다.\n[가상] 내용은 모두 지어낸 것.\n" + SRC)


@D.add
def errors(n, N):
    p = "er"; els = D.chrome(n, N, "기법 ② 어떤 사례를 고르나") + [D.H1(p, "실패 사례가 조금 더 낫고, 성공도 되짚으면 배웁니다")]
    els += [D.card(p, 110, 250, 820, 480, stroke=ORG, sw=3, step=1, anim="rise", dur=0.5),
            T(p, 150, 280, 740, 44, "지휘 교육을 받던 소방관 실험 · 2006", fs=26, color=ORG, weight=800, lh=1.2, step=1, anim="fade", delay=0.1),
            T(p, 150, 336, 300, 130, "<span data-count>59</span>명", fs=96, color=NAVY, weight=900, lh=1.1, step=1, anim="fade", delay=0.15),
            T(p, 150, 490, 740, 210, "같은 사건을 두 갈래로 보여 줬다.<br>· 지휘 실수와 심한 결과가 담긴 사례<br>· 실수 없이 처리된 사례<br><b>실수 사례 쪽을 어느 정도 뒷받침</b>", fs=29, color=INK, weight=500, lh=1.6, step=1, anim="fade", delay=0.25),
            D.card(p, 990, 250, 820, 480, step=2, anim="rise", dur=0.5),
            T(p, 1030, 280, 740, 44, "길 찾기 훈련을 하던 군인 실험 · 2005", fs=26, color=MUT, weight=800, lh=1.2, step=2, anim="fade", delay=0.1),
            T(p, 1030, 336, 740, 130, "실패 + 성공", fs=80, color=NAVY, weight=900, lh=1.2, step=2, anim="fade", delay=0.15),
            T(p, 1030, 490, 740, 210, "매일 훈련 뒤 되짚는 내용을 달리했다.<br>· 실패만 되짚은 조<br>· 실패와 성공을 함께 되짚은 조<br><b>함께 되짚은 조가 더 나아졌다</b>", fs=29, color=INK, weight=500, lh=1.6, step=2, anim="fade", delay=0.25)]
    els.append(T(p, 110, 760, 1700, 100, "우리 교안: 이야기는 실패 사례로 열고, 되짚을 때 “잘한 판단 하나”를 꼭 함께 찾는다.", fs=32, color=INK, weight=700, lh=1.5, step=3, anim="fade"))
    els += D.band(p, "실패담만 쌓으면 겁이 남고, 잘한 까닭까지 찾으면 방법이 남습니다", 4)
    return D.slide("errors", els, D.light_bg(n),
        "[클릭] 1 소방관 실험, 2 군인 실험, 3 우리 교안에 옮기기, 4 결론 띠.\n[출처 · 초록 전문] Joung, Hesketh & Neal(2006), Applied Psychology 55(2): 현장지휘 교육을 받던 경력 소방관 59명. 실제 사건으로 만든 이야기를 실수 사례 · 무실수 사례로 나눠 견줬다. 결과는 ‘다른 사람의 성공보다 실수에서 배우는 것이 낫다는 가설에 어느 정도 근거가 있다(some support)’. 강한 결론이 아니다.\n"
        "[출처 · 검색 요약] Ellis & Davidi(2005), Journal of Applied Psychology 90(5): 군인의 연속 길 찾기 훈련. 실패와 성공을 모두 되짚은 쪽이 실패만 되짚은 쪽보다 나아졌다.\n[우리 판단] ‘실패로 열고 잘한 판단도 찾기’ · 결론 띠는 두 결과를 합친 우리 해석.\n[확인 못 함] 두 논문의 효과 크기.\n" + SRC)


@D.add
def debrief(n, N):
    p = "db"; els = D.chrome(n, N, "기법 ③ 되짚는 대화 (디브리핑)") + [D.H1(p, "되짚은 쪽은 평균 25%쯤 더 나아졌습니다")]
    els += [T(p, 110, 250, 700, 44, "되짚지 않은 쪽을 100 으로 놓으면", fs=28, color=MUT, weight=700, lh=1.3)]
    base = 760; u = 3.2
    els += [S(p, 110, base, 700, 3, LINE, shape="rect", radius=0),
            S(p, 190, base - round(100 * u), 210, round(100 * u), "#AAB4C8", shape="rect", radius=0, step=1, anim="rise", dur=0.7),
            T(p, 190, base - round(100 * u) - 70, 210, 60, "100", fs=44, color=NAVY, weight=900, align="center", lh=1.2, step=1, anim="fade", delay=0.4),
            S(p, 520, base - round(125 * u), 210, round(125 * u), ORG, shape="rect", radius=0, step=2, anim="rise", dur=0.8),
            T(p, 520, base - round(125 * u) - 70, 210, 60, "약 125", fs=44, color=ORG, weight=900, align="center", lh=1.2, step=2, anim="fade", delay=0.5),
            T(p, 150, base + 14, 290, 44, "되짚지 않음", fs=26, color=INK, weight=700, align="center", lh=1.3), T(p, 480, base + 14, 290, 44, "되짚음", fs=26, color=INK, weight=700, align="center", lh=1.3),
            T(p, 110, 830, 760, 40, "표본 46개 · 2,136명 · 효과 크기 0.67 (2013)", fs=24, color=MUT, weight=700, lh=1.3, step=2, anim="fade", delay=0.6)]
    els.append(T(p, 960, 250, 850, 44, "되짚을 때 묻는 네 가지", fs=28, color=NAVY, weight=800, step=3, anim="fade"))
    for k, (a, b) in enumerate([("무엇을 보았나", "사실부터 — 평가는 아직"), ("왜 그렇게 골랐나", "그때 알던 것만으로"), ("무엇이 잘됐나", "성공한 까닭도 하나"), ("다음엔 무엇을 하나", "행동 한 줄로 끝내기")]):
        y = 312 + k * 136
        els += [D.card(p, 960, y, 850, 118, step=3, anim="rise", dur=0.45, delay=k * 0.12),
                T(p, 984, y + 24, 70, 70, str(k + 1), fs=44, color=ORG if k == 3 else NAVY, weight=900, align="center", valign="middle", lh=1.0, step=3, anim="fade", delay=0.1 + k * 0.12),
                T(p, 1076, y, 360, 118, a, fs=32, color=NAVY, weight=800, valign="middle", lh=1.25, step=3, anim="fade", delay=0.1 + k * 0.12),
                T(p, 1440, y, 350, 118, b, fs=26, color=INK, weight=500, valign="middle", lh=1.35, step=3, anim="fade", delay=0.15 + k * 0.12)]
    els += D.band(p, "사례를 하나 줄이더라도, 되짚는 시간은 남깁니다", 4)
    return D.slide("debrief", els, D.light_bg(n),
        "[클릭] 1 되짚지 않음, 2 되짚음, 3 네 가지 질문, 4 결론 띠.\n[출처 · 초록 전문] Tannenbaum & Cerasoli(2013), Human Factors: 표본 46개(2,136명)를 모으니 디브리핑이 비교 집단보다 평균 약 25%(d = .67) 효과를 높였다. 결론에서는 ‘제대로 하면 약 20~25%’라고 적는다. 모의 · 실제 상황, 팀 · 개인에서 비슷했다.\n"
        "[조심] 사례 수업만 모은 연구가 아니라 여러 분야의 디브리핑을 모은 평균이다. 우리 교육에서 25% 오른다는 뜻이 아니다. 막대는 100 : 125 비율 그대로 그렸다.\n[우리 판단] 네 질문은 우리가 정리한 것. 결론 띠도 우리 권고.\n" + SRC)


@D.add
def dissect(n, N):
    p = "ds"; els = D.chrome(n, N, "사례 뜯어보기") + [D.H1(p, "공공기관 사고 자료 셋은 저마다 다른 뼈대를 씁니다")]
    cols = [("보고서형", "미국 NIOSH<br>소방관 순직 조사", ["요약", "영향을 준 요인", "그날의 경과", "권고"], "찾아보기 쉽다", "결말이 맨 앞 — 그대로 읽어 주지 않는다"),
            ("영상형", "미국 CSB<br>사고 재현 영상", ["평소 모습", "일이 벌어진 차례", "조사관의 설명", "막는 방법"], "순서가 눈에 보인다", "흘러가 버린다 — 중간에 멈춘다"),
            ("참여형", "영국 IChemE<br>상호작용 사례", ["상황 속으로", "멈춤 · 결정", "이어지는 장면", "진행자와 토론"], "스스로 고른다", "진행자 준비가 많이 든다")]
    for k, (kind, who, seq, good, bad) in enumerate(cols):
        x = 110 + k * 580; hot = k == 2; st = k + 1
        els += [D.card(p, x, 240, 540, 630, step=st, anim="rise", dur=0.5, **(dict(stroke=ORG, sw=3) if hot else {})),
                D.tag(p, x + 30, 266, 170, kind, fill=ORG if hot else NAVY, step=st, anim="fade", delay=0.1),
                T(p, x + 220, 256, 300, 80, who, fs=24, color=MUT, weight=700, lh=1.35, step=st, anim="fade", delay=0.1)]
        for j, t in enumerate(seq):
            on = hot and j == 1
            els.append(T(p, x + 30, 356 + j * 78, 480, 64, "%d · %s" % (j + 1, t), fs=28, color=WHITE if on else NAVY, weight=800 if on else 600, valign="middle", fill=ORG if on else PALE, radius=10, pad=20, lh=1.2, step=st, anim="fade", delay=0.2 + j * 0.1))
        els += [T(p, x + 30, 684, 480, 50, "장점 · " + good, fs=26, color=INK, weight=700, lh=1.35, step=st, anim="fade", delay=0.6),
                T(p, x + 30, 738, 480, 100, "주의 · " + bad, fs=26, color=RED, weight=600, lh=1.4, step=st, anim="fade", delay=0.65)]
    els += D.band(p, "재료는 보고서에서, 장면은 영상에서, 진행은 참여형에서 가져옵니다", 4)
    return D.slide("dissect", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 자료, 4 결론 띠.\n[출처 · 검색 요약] NIOSH 소방관 순직 조사(FFFIPP, 1998~): 보고서가 요약 · 영향을 준 요인으로 열리고 사고 경과 · 시간표, 따로 묶은 권고가 이어진다. 규제나 처벌과는 따로 하는 조사다. "
        "CSB(미국 화학사고조사위원회): 애니메이션으로 사고까지의 차례를 보여 주고 위원 · 조사관이 설명을 더한다. IChemE Safety Centre(2016~): 짧은 영상 묶음 35~40분 + 진행자 안내서, 정해진 지점에서 참가자가 결정한다.\n"
        "[확인 필요] CSB 영상의 네 칸(특히 ‘평소 모습’)은 소개 글을 보고 우리가 간추린 것 — 영상을 직접 보고 확인하지 못했다. 장점 · 주의는 우리 판단.\n" + SRC)


@D.add
def frame(n, N):
    p = "fr"; els = D.chrome(n, N, "TAESTEP 에 넣는 법", dark=True) + [D.H1(p, "사례 하나를 여섯 장, 15분으로 짭니다", color=WHITE)]
    fr = [("1분", "장면 열기", "큰 그림 한 장 · 시각과 장소", "전면 그림"), ("2분", "그때 알던 것", "정보를 한 클릭에 하나씩", "클릭 단계"), ("2분", "멈춤 · 선택", "보기 셋 · 혼자 적기", "초시계"),
          ("2분", "이어지는 장면", "놓친 것 하나 · 다시 고르기", "모핑"), ("6분", "되짚기", "알던 것 / 나중에 안 것", "두 칸 표"), ("2분", "다음 행동", "한 줄로 적고 끝내기", "결론 띠")]
    for k, (m, t, d, c) in enumerate(fr):
        r, q = divmod(k, 3); x = 110 + q * 580; y = 240 + r * 316; hot = k == 4
        els += [S(p, x, y, 540, 290, DK if not hot else "#3A2412", radius=18, stroke="#2D4672" if not hot else ORG, sw=2 if not hot else 3, step=r + 1, anim="rise", dur=0.5, delay=q * 0.12),
                T(p, x + 32, y + 26, 200, 70, m, fs=52, color=AMB, weight=900, lh=1.1, step=r + 1, anim="fade", delay=0.1 + q * 0.12),
                T(p, x + 270, y + 36, 240, 44, c, fs=24, color=SOFT, weight=700, align="right", lh=1.3, step=r + 1, anim="fade", delay=0.1 + q * 0.12),
                T(p, x + 32, y + 120, 480, 54, t, fs=38, color=WHITE, weight=800, lh=1.2, step=r + 1, anim="fade", delay=0.15 + q * 0.12),
                T(p, x + 32, y + 190, 480, 70, d, fs=28, color=SOFT, weight=500, lh=1.4, step=r + 1, anim="fade", delay=0.2 + q * 0.12)]
    els += D.band(p, "가장 긴 칸은 사고 장면이 아니라 되짚기 6분입니다", 3)
    return D.slide("frame", els, D.dark_bg(),
        "[클릭] 1 윗줄 셋, 2 아랫줄 셋, 3 결론 띠.\n[시간] 1 + 2 + 2 + 2 + 6 + 2 = 15분. 시간 배분은 우리 기준이며 출처가 없다 — 한 번 해 보고 고친다.\n[넣는 법] 이 교안의 4~7장(시연 네 장)을 복제해 그림과 글만 바꾸면 된다. 그림 · 정보 칸의 id 가 같아 모핑으로 이어진다. 초시계는 widget countdown.\n" + SRC)


@D.add
def phrases(n, N):
    p = "ph"; els = D.chrome(n, N, "바로 쓰는 지시어") + [D.H1(p, "Claude 에게는 이렇게 시킵니다")]
    cm = [("자료 정리", "이 사고 기사에서 ‘그때 알던 것’과 ‘나중에 밝혀진 것’을 두 칸으로 나눠 줘. 기사에 없는 것은 확인 필요로"),
          ("장면 짜기", "레퍼런스 034 의 여섯 장으로 만들어 줘. 결말은 다섯째 장 전에는 나오지 않게"),
          ("멈춤 만들기", "이 장에 보기 세 개와 20초 초시계를 넣어 줘. 정답 표시는 하지 말고"),
          ("되짚기", "누가 잘못했는지 말고, 무엇을 보고 그렇게 했는지 묻는 질문 네 개를 노트에"),
          ("가리기", "실명 · 부서 · 정확한 주소를 빼고, 뺀 것이 무엇인지 따로 알려 줘"),
          ("근거", "날짜 · 장소 · 피해 숫자는 두 군데에서 확인하고 노트에 출처를 적어 줘")]
    for k, (a, c) in enumerate(cm):
        r, q = divmod(k, 2); x = 110 + q * 870; y = 244 + r * 212
        els += [D.tag(p, x, y, 200, a, fill=ORG if k == 2 else NAVY, step=r + 1, anim="fade", delay=q * 0.1),
                D.code(p, x, y + 52, 830, 136, "“" + c + "”", fs=25, valign="middle", step=r + 1, anim="rise", dur=0.5, delay=0.05 + q * 0.1)]
    els += D.band(p, "사고 이름보다 ‘어디서 멈출지’를 먼저 정해서 시킵니다", 4)
    return D.slide("phrases", els, D.light_bg(n), "[클릭] 1 · 2 · 3 줄(두 칸씩), 4 결론 띠.\n[지시어] 우리가 쓴 것. 심폐소생술 · 드론 교안은 담당 규칙(고치기 전에 질문으로 묻기)을 먼저 따른다.\n" + SRC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "사례 수업을 망치는 다섯 가지")]
    bad = [("제목에 결말을 쓴다", "‘○○ 붕괴 사고’ 대신 ‘저녁 7시, 3층’"), ("사람을 심판한다", "그때 알던 것으로만 판단을 본다"), ("이름과 얼굴을 드러낸다", "실명 · 부서 · 얼굴을 빼고 유족을 생각한다"),
           ("참혹한 사진으로 붙든다", "도식이나 미니어처 그림으로 바꾼다"), ("추측을 사실처럼 말한다", "조사 중이면 ‘조사 중’이라고 적는다")]
    for k, (a, b) in enumerate(bad):
        y = 240 + k * 128
        els += [D.card(p, 110, y, 780, 110, step=k + 1, anim="rise", dur=0.5),
                T(p, 134, y + 25, 60, 60, "×", fs=38, color=RED, weight=900, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.1),
                T(p, 206, y, 660, 110, a, fs=31, color=INK, weight=600, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=0.15),
                T(p, 896, y + 25, 60, 60, "›", fs=44, color=MUT, weight=800, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.2),
                D.card(p, 960, y, 850, 110, step=k + 1, anim="rise", dur=0.5, delay=0.15, stroke=ORG, sw=3),
                T(p, 990, y, 800, 110, b, fs=30, color=NAVY, weight=700, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=0.3)]
    els += D.band(p, "교육장 안에 그 현장에 있던 사람이 앉아 있을 수 있습니다", 6)
    return D.slide("donts", els, D.light_bg(n), "[클릭] 1~5 줄, 6 결론 띠.\n[근거] 첫째 · 둘째 줄은 앞 장(사후 확신 편향 · Halton 의 글, 검색 요약)에서. 셋째 줄의 실명 빼기는 우리 저장소 규칙(심폐소생술 사례 장). 나머지는 우리 판단.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "논문 두 편은 초록까지, 나머지는 검색 요약입니다")]
    rows = [("초록 전문", "Joung · Hesketh · Neal(2006) — 소방관 59명, 실수 사례와 무실수 사례 견주기", NAVY),
            ("초록 전문", "Tannenbaum · Cerasoli(2013) — 디브리핑 메타분석, 표본 46개", NAVY),
            ("검색 요약", "Ellis · Davidi(2005) · IChemE Hazards 26 논문 · Fire Engineering 글 2편", MUT),
            ("검색 요약", "NIOSH 소방관 순직 조사 보고서 · CSB 안전 영상 소개", MUT),
            ("우리 기준", "시연 속 가상 화재 · 15분 배분 · 네 질문 · 두 칸 표 · 지시어", MUT),
            ("확인 못 함", "논문 본문 · CSB 영상의 실제 구성 · 우리 교육생에게서의 효과", MUT)]
    for k, (kind, t, c) in enumerate(rows):
        y = 240 + k * 96
        els += [D.tag(p, 110, y + 20, 190, kind, fill=c, step=1, anim="fade", delay=k * 0.06),
                T(p, 330, y, 1480, 80, t, fs=28, color=INK, weight=600, valign="middle", lh=1.35, step=1, anim="fade", delay=0.05 + k * 0.06),
                S(p, 110, y + 86, 1700, 2, GRY2, shape="rect", radius=0, step=1, anim="fade", delay=k * 0.06)]
    els.append(T(p, 110, 830, 1700, 44, "실제 사고로 수업을 만들 때는 조사 결과가 확정된 것부터 고릅니다.", fs=26, color=ORG, weight=700, lh=1.4, step=1, anim="fade", delay=0.5))
    els += D.band(p, "다음 회차 후보 — 질문 넣기(인출 연습), 이미지→영상으로 사례 장면 만들기", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소]\n- https://doi.org/10.1111/j.1464-0597.2006.00244.x (초록 — api.crossref.org)\n- https://doi.org/10.1177/0018720812448394 (초록 — api.crossref.org)\n- https://pubmed.ncbi.nlm.nih.gov/16162059/ (검색 요약)\n- https://www.icheme.org/media/11758/hazards-26-paper-21-improving-learning-through-interactive-case-studies.pdf (검색 요약)\n"
        "- https://www.fireengineering.com/firefighter-training/training-incident-commanders-for-decision-making/ (검색 요약)\n- https://fireengineering.com/?p=321055 (검색 요약)\n- https://www.cdc.gov/niosh/fire/reports/face201010.html (검색 요약)\n- https://www.csb.gov/csb-releases-safety-video-on-the-fatal-2020-explosion/ (검색 요약)\n" + SRC)


if __name__ == "__main__":
    D.save()
