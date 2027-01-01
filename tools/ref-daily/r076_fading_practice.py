#!/usr/bin/env python3
# 레퍼런스 076 · 시범에서 혼자 하기까지 — 2027-01-01 (매일 레퍼런스 교안 · 갈래 E 강의 설계)
# 주의: 이미 올린 뒤에는 다시 돌리지 않는다(웹 편집기에서 고친 내용이 사라진다).
from lib import *

NAME = "가르치는 법 — 시범에서 혼자 하기까지 (076)"
D = Deck("076", "레퍼런스 076 · 시범에서 혼자 하기까지 — 빈칸을 늘려 가며 손 떼기",
         "푼 보기 → 빈칸 → 혼자 · 까닭 묻기 · 네 단계 시범 · 교육생이 말하고 강사가 움직이기 · 틀린 보기 · 잘하는 사람은 다르게 · 지시문", NAME, name=NAME)
T, S = D.T, D.S
_band = D.band


def band(p, t, step):
    b = _band(p, t, step); b[1]["rk"] = 99; return b


D.band = band
SOFT = "#C9D3E3"; AMB = "#FFB37A"; RED = "#C0392B"; GRN = "#1E7A4C"; GHOST = "#FFF4EC"
CALC = ("[보기 계산] 공기호흡기 사용 시간 = (충전 압력 − 경보 압력 55 bar) × 용기 6.8 L ÷ 1분에 마시는 공기 40 L. 계산 연습을 보이려고 수를 골랐다. 실제 수업에는 쓰는 장비의 용기 크기 · 경보 압력과 교재의 소비량으로 바꾼다. "
        "40 L 는 보기로 잡은 값이고, 몸을 많이 쓰면 더 빨리 준다.\n")
SRC = ("[확인 범위] 연구는 모두 초록만 읽음(OpenAlex). 본문은 열리지 않아 참가자 · 과제의 자세한 내용은 모른다. 미국 교육부 안내서는 접속이 막혀 검색 요약만 봤다. 소방 교육생으로 한 실험은 찾지 못했다.")


@D.add
def cover(n, N):
    p = "cv"
    els = [D.I(p, 0, 0, 1920, 1080, "media/scba-training-v2-4.png", radius=0, alt="교관이 기록판을 들고 교육생에게 설명하는 모습"),
           T(p, 110, 150, 900, 44, "레퍼런스 · 가르치는 법 · 076 · 2027. 1. 1.", fs=26, color=AMB, weight=700, anim="fade", dur=0.5),
           T(p, 110, 230, 900, 330, "시범에서<br>혼자 하기까지", fs=124, color=WHITE, weight=900, lh=1.15, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 590, 760, 120, "다 보여 준 뒤 빈칸을 늘려 가며<br>강사의 손을 천천히 뗍니다", fs=38, color=SOFT, weight=500, lh=1.5, anim="fade", delay=0.5),
           T(p, 110, 960, 760, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color=SOFT, weight=600, anim="fade", delay=0.8)]
    return D.slide("cover", els, {"fill": "#05080F"}, "[표지] 갈래 E(강의 설계). 표지는 멈춘 화면이다.\n[그림] 공기호흡기 교안에 쓰던 연출 그림이다.\n" + SRC, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "오늘 찾은 것 · 한 장 요약") + [D.H1(p, "시범과 실습 사이에 ‘같이 채우기’를 넣습니다")]
    it = [("보여 주기", "끝까지 푼 보기를<br>말하며 보여 줍니다", 3, NAVY), ("같이 채우기", "한 곳씩 비우고<br>교육생이 채웁니다", 1, ORG), ("혼자 하기", "처음부터 끝까지<br>스스로 합니다", 0, GRN)]
    for k, (a, d, full, c) in enumerate(it):
        x = 110 + k * 580; r = 10 + k * 5
        els += [D.card(p, x, 240, 540, 620, step=k + 1, anim="rise", dur=0.6, rk=r)]
        for j in range(3):
            on = j < full
            els += [S(p, x + 40, 276 + j * 92, 460, 76, NAVY if on else GHOST, html="" if on else "?", fs=44, color=ORG, radius=10, step=k + 1, anim="wipe" if on else "fade", dur=.5, delay=.25 + j * .15, rd=0,
                      **({} if on else dict(stroke=ORG, sw=3)))]
        els += [T(p, x + 36, 582, 480, 72, "%d. %s" % (k + 1, a), fs=48, color=c, weight=900, lh=1.2, step=k + 1, anim="fade", delay=0.2, rk=r + 2),
                T(p, x + 36, 682, 480, 150, d, fs=39, color=INK, weight=500, lh=1.5, step=k + 1, anim="fade", delay=0.25, rk=r + 3)]
    els += D.band(p, "도움은 한 번에 빼지 않고 한 칸씩 뺍니다", 4)
    return D.slide("summary", els, D.light_bg(n), "[클릭] 1 보여 주기, 2 같이 채우기, 3 혼자 하기, 4 결론 띠. 남색 칸은 강사가 보여 준 곳, ‘?’ 칸은 교육생이 채울 곳이다.\n"
                   "[근거] 푼 보기를 조금씩 비워 가다 혼자 풀게 하는 방법이, 보기와 문제를 짝지어 주는 전통 방법보다 비슷한 문제를 푸는 데 나았다(Renkl 외 2002 — 현장 실험 1개 · 실험실 실험 2개, 초록).")


@D.add
def cliff(n, N):
    p = "cl"; els = D.chrome(n, N, "왜 필요한가 · 나란히 보기") + [D.H1(p, "시범 한 번 뒤 바로 시키면 절벽이 됩니다")]
    for g, (t, c, vals, d) in enumerate([("보여 주고 바로 시키기", RED, [100, 0], "막히면 어디서 막혔는지 모릅니다"), ("한 칸씩 손 떼기", GRN, [100, 67, 33, 0], "막힌 칸이 바로 드러납니다")]):
        x = 110 + g * 870; r = 10 + g * 20
        els += [D.card(p, x, 232, 830, 520, stroke=c, sw=4, rk=r), D.tag(p, x + 30, 256, 380, t, fill=c, rk=r + 1)]
        m = len(vals); w = 150 if m == 4 else 250; gap = (770 - m * w) / (m - 1) if m == 4 else 130; x0 = x + 30 if m == 4 else x + 100
        for k, v in enumerate(vals):
            h = round(340 * v / 100); xx = round(x0 + k * (w + gap)); top = 325
            if v < 100: els += [S(p, xx, top, w, 340 - h, ORG, html="교육생" if 340 - h > 90 else "", fs=32, radius=8, step=g + 1, anim="wipe", dur=.5, delay=.2 * k, rd=0)]
            if v: els += [S(p, xx, top + 340 - h, w, h, NAVY, html="강사" if h > 90 else "", fs=32, radius=8, step=g + 1, anim="wipe", dur=.5, delay=.2 * k, rd=0)]
            els += [T(p, xx - 20, 680, w + 40, 48, "%d번째" % (k + 1), fs=27, color=MUT, weight=700, align="center", lh=1.3, step=g + 1, anim="fade", delay=.2 * k, rd=0)]
        els += [T(p, x, 776, 830, 60, d, fs=34, color=c, weight=800, align="center", lh=1.4, step=g + 1, anim="fade", delay=.7, rk=r + 2)]
    els += D.band(p, "강사 몫이 줄어든 만큼만 교육생 몫이 늘어나게 합니다", 3)
    return D.slide("cliff", els, D.light_bg(n), "[클릭] 1 왼쪽(두 번 만에 전부 넘김), 2 오른쪽(네 번에 나눠 넘김), 3 결론 띠.\n[밝힘] 막대는 방법을 설명하는 그림이고 잰 값이 아니다. 남색은 강사가 해 주는 몫, 주황은 교육생이 하는 몫이다.")


ROWS = [("① 쓸 수 있는 압력", "충전 압력 − 55"), ("② 공기의 양", "① × 6.8"), ("③ 사용 시간", "② ÷ 40")]
COLS = [("보기", "255 bar", ["200 bar", "1,360 L", "34분"], 3), ("문제 1", "205 bar", ["150 bar", "1,020 L", "25.5분"], 2),
        ("문제 2", "295 bar", ["240 bar", "1,632 L", "40.8분"], 1), ("문제 3", "175 bar", ["120 bar", "816 L", "20.4분"], 0)]


@D.add
def fade(n, N):
    p = "fa"; els = D.chrome(n, N, "빈칸 늘리기 · 시연") + [D.H1(p, "같은 계산을 네 번, 빈칸만 하나씩 늘립니다")]
    els += [T(p, 110, 232, 360, 130, "공기호흡기<br>사용 시간 구하기", fs=32, color=NAVY, weight=900, valign="middle", lh=1.35, rk=10)]
    for j, (a, b) in enumerate(ROWS):
        els += [T(p, 110, 384 + j * 160, 350, 140, "<b>%s</b><br>%s" % (a, b), fs=32, color=INK, weight=500, valign="middle", lh=1.45, rk=11 + j)]
    for k, (a, pr, v, full) in enumerate(COLS):
        x = 480 + k * 336; r = 20 + k * 6
        els += [S(p, x, 232, 320, 130, NAVY if k == 0 else MUT, html="%s<br><b>%s</b>" % (a, pr), fs=36, radius=12, step=k + 1, anim="rise", dur=.5, rk=r)]
        for j in range(3):
            y = 384 + j * 160
            if j < full:
                els += [T(p, x, y, 320, 140, v[j], fs=52, color=NAVY, weight=900, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.1, step=k + 1, anim="fade", delay=.2 + j * .2, rk=r + 1 + j)]
            else:
                els += [S(p, x, y, 320, 140, GHOST, html="?", fs=64, color=ORG, radius=12, stroke=ORG, sw=3, step=k + 1, exit=5, exitAnim="fade", anim="fade", delay=.2 + j * .2, rd=0),
                        T(p, x, y, 320, 140, v[j], fs=52, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=12, pad=0, lh=1.1, step=5, anim="zoom", dur=.5, delay=.1 * k, rk=r + 1 + j)]
    els += D.band(p, "푸는 길은 같고, 혼자 메울 칸만 늘어납니다", 6)
    return D.slide("fade", els, D.light_bg(n), "[클릭] 1 다 푼 보기, 2 한 칸 빈 문제, 3 두 칸 빈 문제, 4 모두 빈 문제, 5 답 맞추기, 6 결론 띠. 실제 수업에서는 문제마다 답을 바로 맞춘 뒤 다음 칸으로 간다.\n" + CALC
                   + "[검산] 255−55=200, ×6.8=1,360, ÷40=34 / 205−55=150, 1,020, 25.5 / 295−55=240, 1,632, 40.8 / 175−55=120, 816, 20.4.\n[근거] Renkl 외 2002 · Atkinson 외 2003(초록). 이 방법이 잘 듣는 것은 방금 푼 것과 비슷한 문제다. 모습이 많이 다른 문제에는 빈칸 늘리기만으로 효과가 고르지 않았다.")


@D.add
def order(n, N):
    p = "od"; els = D.chrome(n, N, "어디부터 비우나 · 나란히 보기") + [D.H1(p, "비우는 순서보다 바로 답을 맞추는 일이 먼저입니다", fs=52)]
    for g, (t, back, d, s) in enumerate([("뒤에서부터 비우기", True, "마지막 줄만 먼저 맡긴다", "2002년 실험에서는 이쪽이 나았음"), ("앞에서부터 비우기", False, "첫 줄만 먼저 맡긴다", "2009년 실험에서는 이쪽이 나았음")]):
        x = 110 + g * 870; r = 10 + g * 10
        els += [D.card(p, x, 232, 830, 470, rk=r), D.tag(p, x + 30, 256, 320, t, fill=NAVY, rk=r + 1),
                T(p, x + 370, 250, 440, 50, d, fs=29, color=INK, weight=600, align="right", valign="middle", lh=1.3, rk=r + 2)]
        for k in range(4):
            for j in range(3):
                blank = (j >= 3 - k) if back else (j < k)
                els += [S(p, x + 40 + k * 192, 326 + j * 88, 172, 74, GHOST if blank else NAVY, html="?" if blank else "", fs=42, color=ORG, radius=8, step=g + 1, anim="fade", delay=.25 * k, rd=0, **(dict(stroke=ORG, sw=3) if blank else {}))]
        els += [T(p, x + 30, 606, 770, 76, s, fs=33, color=NAVY, weight=800, align="center", valign="middle", lh=1.3, step=g + 1, anim="fade", delay=.9, rk=r + 3)]
    els += [S(p, 110, 732, 1700, 130, GRN, radius=14, step=3, anim="rise", dur=.5, rk=40),
            T(p, 150, 732, 1620, 130, "칸 하나를 채울 때마다 바로 맞춘 쪽이, 다 풀고 한꺼번에 맞춘 쪽보다 나았습니다", fs=39, color=WHITE, weight=800, align="center", valign="middle", lh=1.35, step=3, anim="fade", delay=.2, rk=40)]
    els += D.band(p, "처음이면 마지막 칸부터 비우고, 답은 그 자리에서 맞춥니다", 4)
    return D.slide("order", els, D.light_bg(n), "[클릭] 1 뒤에서부터, 2 앞에서부터, 3 바로 맞추기, 4 결론 띠.\n[연구가 엇갈림] Renkl 외 2002 는 뒤에서부터 비우는 쪽이 낫다고 했고, 공대 1학년이 전기 회로를 배운 Moreno 외 2009 는 앞에서부터 비우거나 처음부터 다 풀게 한 쪽이 뒤에서부터 비운 쪽보다 비슷한 문제 점수가 높다고 했다. "
                   "같은 2009년 연구에서 단계마다 바로 알려 준 쪽이 한꺼번에 알려 준 쪽보다 나았다(모두 초록).\n[우리 판단] 결론 띠의 ‘마지막 칸부터’는 확정된 답이 아니다. 앞 단계를 이미 본 채로 마무리만 해 보게 되어 시작하기 쉽다고 보아 골랐다.")


@D.add
def why(n, N):
    p = "wy"; els = D.chrome(n, N, "까닭 묻기 · 시연") + [D.H1(p, "푼 줄마다 ‘왜?’를 하나씩 묻습니다")]
    it = [("255 − 55 = 200 bar", "왜 55를 뺄까요?", "경보가 울리기 전까지만 세니까"),
          ("200 × 6.8 = 1,360 L", "왜 6.8을 곱할까요?", "용기 크기만큼 들어 있으니까"),
          ("1,360 ÷ 40 = 34분", "왜 40으로 나눌까요?", "1분에 그만큼 마신다고 잡았으니까")]
    for k, (a, q, w) in enumerate(it):
        y = 236 + k * 212; r = 10 + k * 5
        els += [T(p, 110, y, 690, 190, a, fs=58, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=14, pad=0, lh=1.2, rk=r),
                D.L(p, 815, y + 65, 90, 0, step=k + 1, anim="wipe", dur=.4, rd=0),
                D.card(p, 920, y, 890, 190, step=k + 1, anim="rise", dur=.5, rk=r + 1),
                T(p, 960, y + 18, 820, 76, q, fs=46, color=ORG, weight=900, valign="middle", lh=1.2, step=k + 1, anim="fade", delay=.2, rk=r + 2),
                T(p, 960, y + 102, 820, 64, w, fs=36, color=INK, weight=600, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=1.6, rk=r + 3)]
    els += D.band(p, "까닭을 말할 수 있어야 숫자가 바뀌어도 풀 수 있습니다", 4)
    return D.slide("why", els, D.light_bg(n), "[클릭] 1~3 물음이 먼저 나오고 1.6초 뒤 답이 나온다. 더 기다리려면 답의 등장 시점을 다음 클릭으로 바꾼다. 4 결론 띠.\n" + CALC
                   + "[근거] 빈칸 늘리기에 ‘이 줄에 쓰인 원리가 무엇인가’를 묻는 물음을 더했더니, 실험 두 번에서 비슷한 문제와 모습이 다른 문제 모두 중간에서 큰 효과가 났고 공부 시간은 늘지 않았다(Atkinson 외 2003, 초록). 결론 띠는 이 결과를 우리 말로 옮긴 것이다.")


@D.add
def four(n, N):
    p = "fo"; els = D.chrome(n, N, "몸으로 하는 실습 · 네 단계 시범") + [D.H1(p, "말과 손을 하나씩 교육생에게 넘깁니다")]
    for x, w, t in [(700, 340, "말"), (1060, 340, "손")]:
        els += [T(p, x, 226, w, 48, t, fs=32, color=MUT, weight=800, align="center", valign="middle", lh=1.2, rd=0)]
    it = [("실제 속도로 한 번", None, 0, "전체 모습을 본다"), ("말하며 천천히", 0, 0, "나뉜 단계를 본다"), ("교육생이 말하기", 1, 0, "순서를 떠올린다"), ("교육생이 해 보기", 1, 1, "말하며 직접 한다")]
    for k, (a, m, h, d) in enumerate(it):
        y = 282 + k * 148; r = 10 + k * 6
        els += [T(p, 110, y, 570, 132, "%d. %s" % (k + 1, a), fs=42, color=NAVY, weight=900, valign="middle", lh=1.25, step=k + 1, anim="fade", rk=r)]
        for q, (x, v, lab) in enumerate([(700, m, "말"), (1060, h, "손")]):
            c = PALE if v is None else (ORG if v else NAVY)
            els += [S(p, x, y, 340, 132, c, html="없음" if v is None else ("교육생" if v else "강사"), fs=44, color=MUT if v is None else WHITE, radius=12, step=k + 1, anim="flip" if v else "fade", dur=.6, delay=.15 + .2 * q, rk=r + 1 + q)]
        els += [T(p, 1430, y, 380, 132, d, fs=33, color=INK, weight=600, valign="middle", lh=1.35, step=k + 1, anim="fade", delay=.5, rk=r + 4)]
    els += D.band(p, "세 번째, 교육생이 말하고 강사가 움직이는 단계를 빼먹지 않습니다", 5)
    return D.slide("four", els, D.light_bg(n), "[클릭] 1~4 네 단계, 5 결론 띠. 남색 = 강사, 주황 = 교육생.\n[이름] 페이턴의 네 단계(보여 주기 → 나눠 설명 → 이해 확인 → 해 보기). 네 단계 이름은 초록에서 확인했고, 각 단계에서 누가 말하고 누가 움직이는지는 널리 알려진 설명을 따랐다(본문은 확인하지 못함).\n"
                   "[근거] 보건 분야 교육 연구를 모은 분석에서 배운 직후 기술 점수가 더 높았다(표준화 차이 0.45, 95% 구간 0.15~0.75). 시간이 지난 뒤 차이 0.70 은 구간이 −0.09~1.49 라 확실하지 않다. 강사 한 명에 학생이 적을수록 효과가 컸고, 동료 학생이 가르칠 때는 분명하지 않았다(Giacomino 외 2020, 초록).\n"
                   "[엇갈림] 심폐소생술을 배운 의대 1학년 266명 연구에서는 기준이 달라지자 손 위치 하나만 나아졌다(Frangež 외 2017). 소아 심폐소생술을 배운 60명 연구에서는 영상으로 배운 쪽과 직후 차이가 없었고 석 달 뒤 둘 다 떨어졌다(Thabet 외 2026). 모두 초록.")


@D.add
def third(n, N):
    p = "th"; els = D.chrome(n, N, "세 번째 단계 해 보기 · 자동심장충격기 · 시연") + [D.H1(p, "교육생이 말한 것만 강사가 움직입니다")]
    els += [D.I(p, 110, 232, 400, 630, "media/cpr-poster-part2.jpg", radius=16, px=86, py=50, alt="교관이 교육생 앞에서 마네킹으로 시범을 보이는 모습", rd=0),
            T(p, 540, 226, 600, 48, "교육생이 말한다", fs=30, color=ORG, weight=800, valign="middle", lh=1.2, rd=0),
            T(p, 1180, 226, 630, 48, "강사의 손", fs=30, color=NAVY, weight=800, valign="middle", lh=1.2, rd=0)]
    it = [("“전원을 켜세요”", "켠다", NAVY), ("“패드 두 장을 붙이세요”", "붙인다", NAVY), ("“충격 단추를 누르세요”", "멈춘다<br>“무엇이 빠졌나요?”", RED), ("“모두 물러나세요!”", "둘레를 보고 누른다", GRN)]
    for k, (a, b, c) in enumerate(it):
        y = 282 + k * 148; r = 10 + k * 4
        els += [T(p, 540, y, 600, 132, a, fs=42, color=INK, weight=800, valign="middle", fill=GHOST, radius=22, pad=24, lh=1.25, step=k + 1, anim="left", dur=.5, rk=r),
                S(p, 1180, y, 630, 132, c, html=b, fs=40, radius=14, step=k + 1, anim="zoom", dur=.5, delay=1.0, rk=r + 1)]
    els += D.band(p, "틀린 말이 나오면 고쳐 주지 말고 손을 멈춥니다", 5)
    return D.slide("third", els, D.light_bg(n), "[클릭] 1 전원, 2 패드, 3 빠뜨린 말 → 강사가 멈추고 묻는다, 4 물러나기 → 확인하고 누른다, 5 결론 띠. 말이 나오고 1초 뒤 강사의 손이 움직인다.\n"
                   "[사실] 자동심장충격기는 전원 켜기 → 패드 붙이기 → 심장 리듬 분석 → 충격 순서이며, 분석할 때와 충격할 때 아무도 환자에게 닿지 않게 한다. 충격 뒤에는 바로 가슴압박을 다시 한다(우리 심폐소생술 교안에 적힌 2025 가이드라인 내용 · 질병관리청 안내 검색 요약과 같음).\n"
                   "[줄인 것] 화면에서는 기계가 하는 ‘분석’과 환자 확인 · 가슴압박을 뺐다. 실제 수업에서는 심폐소생술 교안의 순서를 그대로 쓴다.\n[우리 판단] 손을 멈추고 묻는 방법은 연구에서 가져온 것이 아니라 우리 제안이다. 실제 사람이나 충격이 나가는 장비로 연습하지 않는다.\n[그림] 심폐소생술 교안에 쓰던 연출 그림이다.")


@D.add
def wrong(n, N):
    p = "wr"; els = D.chrome(n, N, "틀린 보기 찾기 · 시연") + [D.H1(p, "틀린 보기는 까닭까지 말해야 공부가 됩니다")]
    els += [D.card(p, 110, 232, 830, 630, stroke=RED, sw=4, rk=10), D.tag(p, 140, 256, 270, "어디가 틀렸을까", fill=RED, rk=11),
            T(p, 430, 250, 480, 52, "충전 압력 205 bar", fs=32, color=MUT, weight=800, align="right", valign="middle", lh=1.2, rk=12),
            T(p, 160, 356, 730, 170, "205 × 6.8 = 1,394 L", fs=64, color=INK, weight=900, align="center", valign="middle", lh=1.2, rk=13),
            T(p, 160, 560, 730, 170, "1,394 ÷ 40 = 약 34.9분", fs=64, color=INK, weight=900, align="center", valign="middle", lh=1.2, rk=14),
            S(p, 196, 366, 196, 150, "none", shape="penO", stroke=RED, sw=7, step=1, rd=0),
            T(p, 150, 748, 750, 90, "경보 압력 55 bar를 빼지 않았습니다", fs=37, color=RED, weight=900, align="center", valign="middle", lh=1.3, step=1, anim="fade", delay=.7, rk=15)]
    els += [D.card(p, 980, 232, 830, 400, stroke=GRN, sw=4, step=2, anim="rise", dur=.5, rk=20), D.tag(p, 1010, 256, 200, "고친 풀이", fill=GRN, step=2, anim="fade", delay=.1, rk=21),
            T(p, 1010, 318, 770, 292, "205 − 55 = <b style=\"color:%s\">150</b> bar<br>150 × 6.8 = 1,020 L<br>1,020 ÷ 40 = <b style=\"color:%s\">25.5분</b>" % (GRN, GRN), fs=52, color=INK, weight=800, align="center", valign="middle", lh=1.6, step=2, anim="fade", delay=.2, rk=22),
            S(p, 980, 656, 830, 206, RED, radius=14, step=3, anim="rise", dur=.5, rk=23),
            T(p, 1020, 656, 750, 206, "<span style=\"font-size:1.9em\">약 9분</span><br>더 있을 수 있다고 믿게 됩니다", fs=40, color=WHITE, weight=900, align="center", valign="middle", lh=1.35, step=3, anim="fade", delay=.2, rk=24)]
    els += D.band(p, "맞는 풀이를 익힌 다음에, 틀린 곳과 까닭을 함께 묻습니다", 4)
    return D.slide("wrong", els, D.light_bg(n), "[클릭] 처음에는 틀린 풀이만 보인다 — 10초쯤 기다리며 찾게 한다. 1 틀린 곳, 2 고친 풀이, 3 왜 중요한가, 4 결론 띠.\n" + CALC
                   + "[검산] 205×6.8=1,394, ÷40=34.85 → 약 34.9분. 바른 값 25.5분과 차이 9.35분.\n[근거] 논문 42편(효과 177개)을 모은 분석에서 틀린 보기의 이로움은 작았다(g=0.136). 까닭을 스스로 설명하게 하거나 설명해 준 쪽이, 아무 설명도 없는 쪽보다 나았다(Alemdağ 외 2025, 초록).\n[우리 판단] ‘맞는 풀이를 익힌 다음에’ 순서는 우리 제안이다.")


@D.add
def expert(n, N):
    p = "ex"; els = D.chrome(n, N, "잘하는 사람은 다르게 · 연구 60개를 모은 값") + [D.H1(p, "처음에는 도움이 힘, 익숙해지면 짐이 됩니다")]
    els += [D.card(p, 110, 232, 1000, 630, rk=10), T(p, 146, 250, 930, 50, "도움을 많이 준 수업의 효과", fs=30, color=MUT, weight=800, valign="middle", lh=1.2, rk=11),
            S(p, 608, 320, 4, 400, MUT, shape="rect", radius=0, rd=0),
            T(p, 146, 736, 450, 100, "← 도움이 적은 편이<br>나았음", fs=30, color=MUT, weight=700, valign="middle", lh=1.35, rd=0), T(p, 626, 736, 450, 100, "도움이 많은 편이 →<br>나았음", fs=30, color=MUT, weight=700, align="right", valign="middle", lh=1.35, rd=0)]
    sc = 760  # 1.0 당 px
    w1, w2 = round(.505 * sc), round(.428 * sc)
    els += [S(p, 612, 340, w1, 150, NAVY, html="+0.505", fs=54, radius=8, step=1, anim="wipe", dur=.8, rk=13), T(p, 146, 340, 450, 150, "처음 배우는 사람", fs=42, color=NAVY, weight=900, align="right", valign="middle", lh=1.25, step=1, anim="fade", rk=12),
            S(p, 608 - w2, 550, w2, 150, ORG, html="−0.428", fs=54, radius=8, step=2, anim="wipe", dur=.8, rk=15), T(p, 626, 550, 460, 150, "이미 아는 사람", fs=42, color=ORG, weight=900, valign="middle", lh=1.25, step=2, anim="fade", rk=14)]
    els += [T(p, 1150, 232, 660, 60, "그래서 먼저 한 문제를 풀려 봅니다", fs=33, color=NAVY, weight=900, valign="middle", lh=1.3, step=3, anim="fade", rk=20)]
    for k, (a, b, c) in enumerate([("막히면", "푼 보기부터", NAVY), ("중간에 막히면", "그 칸만 빈칸으로", MUT), ("끝까지 풀면", "보기 없이 어려운 문제로", ORG)]):
        y = 306 + k * 190
        els += [S(p, 1150, y, 660, 174, c, radius=14, step=3, anim="rise", dur=.5, delay=.15 * k, rk=21 + k * 2),
                T(p, 1190, y + 16, 590, 52, a, fs=32, color=WHITE, weight=700, valign="middle", lh=1.2, step=3, anim="fade", delay=.15 * k + .1, rk=21 + k * 2),
                T(p, 1190, y + 70, 600, 88, b, fs=45, color=WHITE, weight=900, valign="middle", lh=1.2, step=3, anim="fade", delay=.15 * k + .15, rk=22 + k * 2)]
    els += D.band(p, "경력자에게 처음부터 다 보여 주면 오히려 덜 남을 수 있습니다", 4)
    return D.slide("expert", els, D.light_bg(n), "[클릭] 1 처음 배우는 사람, 2 이미 아는 사람, 3 나누는 법, 4 결론 띠.\n[사실] 실험 60개 · 5,924명 · 효과 176개를 모은 분석. 아는 것이 적은 사람은 도움이 많은 수업에서(d=0.505), 많이 아는 사람은 도움이 적은 수업에서(d=−0.428) 더 배웠다. 처음 배우는 사람을 돕는 효과가 더 컸다. "
                   "어린 학생과 인문 · 언어 분야는 근거가 덜 분명하다(Tetzlaff 외 2025, 초록).\n[읽는 법] d 는 두 수업의 점수 차이를 점수가 퍼진 정도로 나눈 값이다. 0 이면 차이가 없다.\n[우리 판단] 오른쪽 세 갈래. 경력이 길어도 처음 쓰는 장비라면 ‘처음 배우는 사람’으로 본다.")


@D.add
def prompts(n, N):
    p = "pr"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "무엇을, 몇 번에 나눠, 어디를 비울지 적습니다")]
    it = [("빈칸 늘리기", "‘○○’ 푸는 순서를 세 칸으로 나눠 줘.\n보기 1개와 문제 3개를 만들고\n빈칸을 1 · 2 · 3개로 늘려 줘."),
          ("까닭 묻기", "각 줄 옆에 ‘왜?’ 물음을 하나씩 달아 줘.\n답은 다음 클릭에 나오게 하고\n교재에 없는 까닭은 비워 둬."),
          ("네 단계 시범", "‘○○’ 실습을 네 단계 진행표로 짜 줘.\n단계마다 말하는 사람과 움직이는\n사람을 적고, 시간은 비워 둬."),
          ("틀린 보기", "교육생이 자주 틀리는 곳 하나만 틀린\n풀이를 만들어 줘. 틀린 곳과 까닭은\n강사 노트에만 적어 줘.")]
    for k, (a, b) in enumerate(it):
        x = 110 + (k % 2) * 870; y = 232 + (k // 2) * 324
        els += [D.tag(p, x, y, 330, a, fill=ORG if k == 0 else NAVY, step=k + 1, anim="fade", rk=10 + k * 2),
                D.code(p, x, y + 58, 830, 230, b.replace("\n", "<br>"), fs=36, step=k + 1, anim="rise", delay=.1, rk=11 + k * 2)]
    els += D.band(p, "숫자와 순서는 교재를 붙여 주고, 만든 답은 직접 풀어 봅니다", 5)
    return D.slide("prompts", els, D.light_bg(n), "[클릭] 1~4 지시문, 5 결론 띠.\n[밝힘] Claude 나 다른 AI 에 교안을 맡길 때 쓰는 말이다. 이 교안의 4 · 6 · 7 · 9장이 그 모양의 보기다. 다른 AI 에서 시험해 보지는 않았다.\n[주의] AI 는 계산과 장비 숫자를 틀릴 수 있다. 정답 칸은 강사가 직접 풀어 대조한다.")


@D.add
def dont(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "이렇게 하면 연습이 아니라 구경이 됩니다")]
    it = [("시범만 여러 번", "본 것과 할 수 있는 것을 헷갈린다", "두 번째부터 한 칸 비우기"),
          ("보기와 전혀 다른 첫 문제", "배운 길을 써 볼 곳이 없다", "숫자만 바꾼 문제부터"),
          ("답을 마지막에 한꺼번에", "틀린 채로 세 번을 더 한다", "칸마다 바로 맞추기"),
          ("끝까지 빈칸 몇 개만", "혼자 해 본 적 없이 끝난다", "마지막은 모두 빈칸")]
    for k, (a, b, c) in enumerate(it):
        y = 236 + k * 156; r = 10 + k * 4
        els += [D.card(p, 110, y, 1700, 140, step=k + 1, anim="rise", dur=.5, rk=r),
                T(p, 146, y, 490, 140, a, fs=37, color=RED, weight=900, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=.1, rk=r + 1),
                T(p, 650, y, 620, 140, b, fs=33, color=INK, weight=600, valign="middle", lh=1.4, step=k + 1, anim="fade", delay=.15, rk=r + 2),
                T(p, 1290, y, 500, 140, "→ " + c, fs=34, color=GRN, weight=800, valign="middle", lh=1.4, step=k + 1, anim="fade", delay=.25, rk=r + 3)]
    els += D.band(p, "수업이 끝나기 전에 보기 없이 한 번은 혼자 하게 합니다", 5)
    return D.slide("dont", els, D.light_bg(n), "[클릭] 1~4 하나씩, 5 결론 띠.\n[근거] 세 번째는 단계마다 바로 알려 준 쪽이 나았다는 실험(Moreno 외 2009, 초록)에 기댄다. 나머지 셋은 위 연구들을 바탕으로 한 우리 판단이다.\n"
                   "[인원이 많을 때] 네 단계 시범은 강사 한 명에 학생이 적을수록 효과가 컸다(Giacomino 외 2020, 초록). 한꺼번에 많이 가르칠 때는 둘씩 짝지어 한 명이 말하고 한 명이 움직이게 하되, 강사가 돌며 확인한다(우리 제안 — 동료끼리 가르칠 때의 효과는 분명하지 않았다).")


@D.add
def howto(n, N):
    p = "hw"; els = D.chrome(n, N, "TAESTEP 에 넣는 법") + [D.H1(p, "정답 위에 ‘?’ 칸을 덮고 같은 클릭에 바꿉니다")]
    it = [("정답 칸 만들기", "글 상자에 정답을 쓰고 바탕색을 칠한다"), ("복제해서 ‘?’로 바꾸기", "같은 자리에 겹쳐 놓고 글자만 ‘?’로 고친다"),
          ("‘?’ 칸이 사라질 때", "「모션」의 ‘사라지기’를 클릭 2로 고른다"), ("정답이 나올 때", "‘등장 시점’도 똑같이 클릭 2로 고른다")]
    for k, (a, b) in enumerate(it):
        y = 236 + k * 156; r = 10 + k * 3
        els += [S(p, 110, y, 140, 140, ORG if k > 1 else NAVY, html=str(k + 1), fs=68, radius=14, step=k + 1, anim="fade", rk=r),
                D.card(p, 270, y, 1060, 140, step=k + 1, anim="rise", dur=.5, rk=r),
                T(p, 306, y + 10, 1000, 62, a, fs=40, color=NAVY, weight=900, valign="middle", lh=1.2, step=k + 1, anim="fade", delay=.1, rk=r + 1),
                T(p, 306, y + 72, 1010, 58, b, fs=32, color=INK, weight=600, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=.15, rk=r + 2)]
    els += [D.card(p, 1370, 236, 440, 608, rk=40, rd=0), T(p, 1390, 256, 400, 50, "이렇게 바뀝니다", fs=30, color=MUT, weight=800, align="center", valign="middle", lh=1.2, rd=0),
            T(p, 1410, 330, 360, 90, "1,020 ÷ 40 =", fs=46, color=INK, weight=900, align="center", valign="middle", lh=1.2, rd=0),
            S(p, 1430, 450, 320, 200, GHOST, html="?", fs=110, color=ORG, radius=14, stroke=ORG, sw=3, exit=4, exitAnim="fade", rd=0),
            T(p, 1430, 450, 320, 200, "25.5분", fs=78, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=14, pad=0, lh=1.1, step=4, anim="zoom", dur=.5, delay=.5, rd=0),
            T(p, 1390, 690, 400, 120, "‘?’와 정답이<br>같은 클릭에 바뀜", fs=33, color=INK, weight=700, align="center", valign="middle", lh=1.45, step=4, anim="fade", delay=.9, rd=0)]
    els += D.band(p, "이 교안 4장을 복제해 숫자만 바꾸면 가장 빠릅니다", 5)
    return D.slide("howto", els, D.light_bg(n), "[클릭] 1~4 차례(4에서 오른쪽 ‘?’가 정답으로 바뀐다), 5 결론 띠.\n[찾는 곳] 편집 화면 오른쪽 위 「모션」 탭에서 고른 요소의 ‘등장 시점’ · ‘사라지기’를 고른다.\n[밝힘] 교육생이 화면의 칸에 직접 써 넣는 기능은 없다. 교육생은 활동지에 쓰고 화면은 답을 맞추는 데 쓴다.")


@D.add
def sources(n, N):
    p = "so"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "방향은 비슷하지만, 소방 실험은 찾지 못했습니다")]
    it = [("빈칸 늘리기가 나았다", "Renkl 외 2002 · 실험 3개", GRN), ("까닭 물음을 더하면 더 낫다", "Atkinson 외 2003 · 실험 2개", GRN),
          ("앞에서부터 비우기 · 바로 맞추기", "Moreno 외 2009 · 공대 1학년", RED), ("네 단계 시범", "Giacomino 외 2020 · 보건 분야 모음 분석", GRN),
          ("틀린 보기의 효과는 작다", "Alemdağ 외 2025 · 논문 42편", NAVY), ("처음과 경력자는 다르다", "Tetzlaff 외 2025 · 실험 60개", NAVY)]
    for k, (a, b, col) in enumerate(it):
        y = 226 + k * 92; r = 10 + k * 4
        els += [S(p, 110, y, 10, 76, col, shape="rect", radius=0, rd=0),
                T(p, 146, y, 690, 76, a, fs=34, color=NAVY, weight=800, valign="middle", lh=1.25, rk=r + 1),
                T(p, 850, y, 780, 76, b, fs=31, color=INK, weight=600, valign="middle", lh=1.3, rk=r + 2),
                T(p, 1650, y, 160, 76, "초록", fs=28, color=MUT, weight=700, align="right", valign="middle", lh=1.3, rk=r + 3)]
    els += [T(p, 110, 794, 1700, 84, "여섯 편 모두 요약문(초록)만 읽었고, 소방 교육생으로 한 실험은 찾지 못했습니다", fs=32, color=INK, weight=700, align="center", valign="middle", fill=PALE, radius=12, lh=1.4, step=1, anim="fade", rk=60)]
    els += D.band(p, "한 과목에서 먼저 써 보고, 혼자 해낸 사람 수를 세어 봅니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[클릭] 1 확인 범위, 2 결론 띠.\n" + SRC + "\n[출처]\n· Renkl, Atkinson, Maier, Staley (2002) From example study to problem solving — doi.org/10.1080/00220970209599510\n"
                   "· Atkinson, Renkl, Merrill (2003) Transitioning from studying examples to solving problems — doi.org/10.1037/0022-0663.95.4.774\n· Moreno, Reisslein, Özoğul (2009) Optimizing worked-example instruction — doi.org/10.1002/j.2168-9830.2009.tb01007.x\n"
                   "· Giacomino, Caliesch, Sattelmayer (2020) Peyton’s 4-step teaching approach — doi.org/10.7717/peerj.10129\n· Alemdağ, Eichelmann, Narciss (2025) Learning from erroneous examples — doi.org/10.3102/00346543251390901\n"
                   "· Tetzlaff, Simonsmeier, Peters, Brod (2025) Meta-analysis of the expertise reversal effect — doi.org/10.1016/j.learninstruc.2025.102142\n· Frangež 외 (2017) 심폐소생술 네 단계 교육 — doi.org/10.22514/sv131.042017.22\n· Thabet 외 (2026) 소아 심폐소생술 영상 · 네 단계 비교 — doi.org/10.1136/bmjpo-2025-003986\n"
                   "· 미국 교육부 IES 안내서(2007) 「푼 보기와 문제를 번갈아」 권고 — 접속이 막혀 검색 요약만 봄\n"
                   "[확인 필요] 공기호흡기 계산에 쓸 소비량 · 용기 크기 · 경보 압력은 쓰는 장비와 교재로 확인한다.")


if __name__ == "__main__":
    D.save()
