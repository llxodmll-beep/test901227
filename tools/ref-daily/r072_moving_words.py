#!/usr/bin/env python3
# 레퍼런스 072 · 글자 움직임 — 2026-12-31 (매일 레퍼런스 교안 · 갈래 B 슬라이드 모션 · 효과)
# 주의: 이미 올린 뒤에는 다시 돌리지 않는다(웹 편집기에서 고친 내용이 사라진다).
from lib import *

NAME = "움직임 — 뜻이 보이는 글자 (072)"
D = Deck("072", "레퍼런스 072 · 글자 움직임 — 뜻에 맞게, 말하는 만큼만",
         "같은 문장 여섯 가지 등장 · 뜻과 움직임 짝 · 말 마디대로 · 걸리는 시간 · 긴 글은 형광펜 · 낱말 키우기 · 낱말 바꾸기 · 지시문", NAME, name=NAME)
T, S = D.T, D.S
_band = D.band


def band(p, t, step):
    b = _band(p, t, step); b[1]["rk"] = 99; return b


D.band = band
SOFT = "#C9D3E3"; AMB = "#FFB37A"; RED = "#C0392B"; GRN = "#1E7A4C"
EX = "[보기 문장] 화면의 현장 문장은 효과를 보이려고 지은 것이다. 실제 사건이나 무전 기록이 아니다.\n"
SRC = ("[확인 범위] 초록만 읽음(OpenAlex): Mahar 외 2009, Schotter 외 2014, Abrams · Christ 2003, Lee 외 2006, Pink · Newton 2020, Lee · Park 2023. "
       "자막 속도 연구(2018, PMC6007935)는 본문을 받아 초록과 머리말을 읽었다. 모두 우리 교육생이나 한글 교안으로 한 실험이 아니다.")


@D.add
def cover(n, N):
    p = "cv"
    els = [D.I(p, 0, 0, 1920, 1080, "media/dronecenter-cover-d.jpg", radius=0, alt="어두운 밤바다와 멀리 보이는 도시 불빛"),
           T(p, 110, 150, 1200, 44, "레퍼런스 · 움직임 · 072 · 2026. 12. 31.", fs=26, color=AMB, weight=700, anim="fade", dur=0.5),
           T(p, 110, 230, 1600, 330, "뜻이 보이는<br>글자", fs=148, color=WHITE, weight=900, lh=1.12, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 600, 900, 120, "뜻에 맞게 움직이고<br>말하는 만큼만 보여 줍니다", fs=38, color=SOFT, weight=500, lh=1.5, anim="fade", delay=0.5),
           T(p, 110, 960, 760, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color=SOFT, weight=600, anim="fade", delay=0.8)]
    return D.slide("cover", els, {"fill": "#05080F"}, "[표지] 갈래 B(슬라이드 모션 · 효과). 표지는 멈춘 화면이다.\n[그림] 드론 교안에 쓰던 연출 그림이다.\n" + SRC, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "오늘 찾은 것 · 한 장 요약") + [D.H1(p, "글자는 세 가지를 지킬 때만 움직입니다")]
    it = [("뜻에 맞게", "멈춤", "drop", "경고는 떨어지고<br>기록은 찍힙니다", RED),
          ("말하는 만큼", "한 마디씩", "left", "말할 마디만 나오고<br>다음 말은 기다립니다", NAVY),
          ("읽기 전에 끝", "멈춘 글", "fade", "움직임이 끝난 뒤<br>읽을 시간을 줍니다", GRN)]
    for k, (a, b, an, d, c) in enumerate(it):
        x = 110 + k * 580; r = 10 + k * 5
        els += [D.card(p, x, 240, 540, 620, step=k + 1, anim="rise", dur=0.6, rk=r),
                S(p, x + 24, 264, 492, 280, c, radius=12, step=k + 1, anim="fade", delay=0.1, rk=r),
                T(p, x + 24, 264, 492, 280, b, fs=104, color=WHITE, weight=900, align="center", valign="middle", lh=1.1, step=k + 1, anim=an, dur=.7, delay=0.5, rk=r + 1),
                T(p, x + 36, 582, 480, 72, "%d. %s" % (k + 1, a), fs=46, color=NAVY, weight=900, lh=1.2, step=k + 1, anim="fade", delay=0.2, rk=r + 2),
                T(p, x + 36, 682, 480, 150, d, fs=39, color=INK, weight=500, lh=1.5, step=k + 1, anim="fade", delay=0.25, rk=r + 3)]
    els += D.band(p, "한 장에 움직이는 글자는 한 곳이면 충분합니다", 4)
    return D.slide("summary", els, D.light_bg(n), "[클릭] 1 뜻에 맞게, 2 말하는 만큼, 3 읽기 전에 끝, 4 결론 띠.\n[바탕] 연구 결과는 엇갈린다. 글을 조금씩 나타나게 한 강의가 그렇지 않은 강의보다 기억이 낮았다는 실험(Mahar 외 2009)이 있고, "
                   "말의 흐름대로 글을 차례로 보여 주는 데 이로움이 있다는 이론 글(Lee · Park 2023)이 있다. 그래서 ‘적게, 말에 맞춰’를 우리 기준으로 잡았다. ‘한 장에 한 곳’은 우리 판단이다.")


GAL = [("한 자씩 찍히기", "타자기", "type", "기록 · 시각"), ("가림막에서 올라오기", "가림막", "mask", "제목 · 선언"), ("흐림에서 선명하게", "흐림", "blur", "첫 문장 · 분위기"),
       ("글자마다 차례로", "글자마다", "chars", "짧은 구호"), ("한 자씩 돌아서 서기", "3D 글자", "flap", "바뀐 안내"), ("글자가 풀리듯", "글자 해독", "scramble", "확인 중 → 확정")]


@D.add
def gallery(n, N):
    p = "ga"; els = D.chrome(n, N, "같은 문장 · 여섯 가지 등장 · 시연") + [D.H1(p, "같은 문장도 나오는 모습에 따라 다르게 들립니다")]
    for k, (a, m, an, w) in enumerate(GAL):
        x = 110 + (k % 2) * 870; y = 232 + (k // 2) * 218; r = 10 + k * 4
        els += [S(p, x, y, 830, 200, NAVY, radius=14, rk=r),
                T(p, x + 30, y + 16, 480, 40, a, fs=26, color=AMB, weight=800, lh=1.3, rk=r + 1),
                T(p, x + 510, y + 16, 290, 40, w, fs=24, color=SOFT, weight=600, align="right", lh=1.3, rk=r + 2),
                T(p, x + 30, y + 66, 770, 116, "3층에 사람이 있습니다", fs=78, color=WHITE, weight=900, valign="middle", lh=1.2, step=k + 1, anim=an, rk=r + 3)]
    els += D.band(p, "한 교안에서는 이 가운데 두 가지만 골라 씁니다", 7)
    return D.slide("gallery", els, D.light_bg(n), "[클릭] 1~6 같은 문장이 여섯 가지로 나온다(타자기 · 가림막 · 흐림 · 글자마다 · 3D 글자 · 글자 해독). 7 결론 띠. 다시 보려면 앞 장으로 갔다가 온다.\n"
                   "[편집 화면 이름] 타자기(한 자씩 찍힘) · 가림막에서 올라오기 · 흐림에서 선명하게 · 글자마다 차례로 · 글자가 한 자씩 돌아서 서기(3D) · 글자 해독(암호가 풀리듯).\n"
                   + EX + "[근거] 디자이너 3명이 만든 움직이는 글자 24개를 66명이 보고 네 가지 감정을 꽤 고르게 알아봤다(Lee 외 2006, 초록 — 메신저 글자 실험). 오른쪽 위 ‘어디에 쓰나’는 우리 판단이다.")


@D.add
def pair(n, N):
    p = "pa"; els = D.chrome(n, N, "뜻과 움직임 짝 · 시연") + [D.H1(p, "움직임이 뜻과 같은 방향이어야 합니다")]
    it = [("경고", "즉시 멈춤", RED, dict(anim="drop", dur=.45, emph="shake"), "떨어진 뒤 한 번 흔들린다"),
          ("기록", "14:32 도착", NAVY, dict(anim="type"), "말하는 대로 한 자씩 찍힌다"),
          ("퍼짐", "연기 확산", "#4A5A75", dict(anim="track", dur=1.6, ls=.12), "글자 사이가 벌어진다"),
          ("확정", "구조 완료", GRN, dict(anim="zoom", dur=.6), "커지며 자리에 멈춘다")]
    for k, (a, b, c, kw, d) in enumerate(it):
        x = 110 + (k % 2) * 870; y = 232 + (k // 2) * 326; r = 10 + k * 4
        els += [S(p, x, y, 830, 306, c, radius=16, rk=r),
                T(p, x + 34, y + 22, 300, 46, a, fs=30, color=WHITE, weight=800, lh=1.3, rk=r + 1),
                T(p, x + 30, y + 74, 770, 150, b, fs=112, color=WHITE, weight=900, align="center", valign="middle", lh=1.1, step=k + 1, rk=r + 2, **kw),
                T(p, x + 34, y + 240, 762, 48, d, fs=29, color=WHITE, weight=600, align="center", lh=1.4, step=k + 1, anim="fade", delay=.9, rk=r + 3)]
    els += D.band(p, "경고를 부드럽게 띄우면 경고로 들리지 않습니다", 5)
    return D.slide("pair", els, D.light_bg(n), "[클릭] 1 경고(위에서 내려오기 + 흔들기), 2 기록(타자기), 3 퍼짐(자간 벌어지며 나타나기), 4 확정(커지며 나타나기), 5 결론 띠.\n" + EX
                   + "[사실] 이미 움직이고 있는 글자보다 막 움직이기 시작한 글자가 눈을 끈다(Abrams · Christ 2003, 초록). 그래서 흔들기는 계속하지 않고 처음 한 번이면 된다.\n[우리 판단] 네 가지 짝과 결론 띠는 연구 결과가 아니라 우리 제안이다.")


@D.add
def phrase(n, N):
    p = "ph"; els = D.chrome(n, N, "말 마디대로 · 시연") + [D.H1(p, "클릭 한 번에 말 한 마디만 나옵니다")]
    els += [S(p, 110, 232, 1700, 470, NAVY, radius=18, rk=10)]
    it = [("지하 1층", 150, 500), ("창고 화재", 680, 520), ("두 명 못 나옴", 1210, 580)]
    lab = ["어디서", "무슨 일", "누가"]
    for k, (t, x, w) in enumerate(it):
        els += [T(p, x, 290, w, 50, lab[k], fs=30, color=AMB, weight=800, lh=1.3, step=k + 1, anim="fade", rk=11 + k * 2),
                T(p, x, 350, w, 130, t, fs=88, color=WHITE, weight=900, valign="middle", lh=1.1, step=k + 1, anim="mask", dur=.6, rk=12 + k * 2)]
        if k: els += [S(p, x - 34, 300, 3, 170, "#4A5A75", shape="rect", radius=0, step=k + 1, anim="fade", rk=11 + k * 2)]
    els += [T(p, 150, 560, 1620, 90, "말 → 클릭 → 글자. 다음 마디는 말할 때까지 화면에 없습니다", fs=36, color=SOFT, weight=600, valign="middle", lh=1.4, step=4, anim="fade", rk=18)]
    for k, (a, b) in enumerate([("한 마디", "낱말 하나나 두 개"), ("한 장", "세 마디까지"), ("끝나면", "세 마디를 함께 두고 정리")]):
        els += [T(p, 110 + k * 580, 732, 540, 130, "<b>%s</b><br>%s" % (a, b), fs=31, color=INK, weight=500, align="center", valign="middle", fill=PALE, radius=14, pad=12, lh=1.45, step=4, anim="fade", delay=.15 * (k + 1), rk=19 + k)]
    els += D.band(p, "글자가 말을 앞지르면 교육생은 듣지 않고 먼저 읽습니다", 5)
    return D.slide("phrase", els, D.light_bg(n), "[클릭] 1 지하 1층, 2 창고 화재, 3 두 명 못 나옴, 4 쓰는 법, 5 결론 띠.\n" + EX
                   + "[근거] 움직이는 글의 이로움은 움직임 자체가 아니라, 내용의 흐름대로 글을 차례로 보여 강사와 함께 생각하게 하는 데서 온다는 이론 글이 있다(Lee · Park 2023, 초록). 실험으로 확인한 결과는 아니다.\n[우리 판단] 한 장 세 마디, 결론 띠의 말.")


@D.add
def timing(n, N):
    p = "tm"; els = D.chrome(n, N, "걸리는 시간 · 잰 값") + [D.H1(p, "마흔 자를 한 자씩 찍으면 2.6초를 기다립니다")]
    els += [D.card(p, 110, 232, 1060, 630, rk=10),
            T(p, 146, 254, 990, 44, "타자기 효과가 끝날 때까지", fs=28, color=MUT, weight=700, lh=1.3, rk=11)]
    for k, (t, v, c) in enumerate([("10자", 0.7, NAVY), ("20자", 1.3, NAVY), ("40자", 2.6, ORG)]):
        y = 330 + k * 172; w = round(620 * v / 2.6)
        els += [T(p, 146, y, 150, 110, t, fs=46, color=INK, weight=800, valign="middle", lh=1.2, rk=12 + k * 2),
                S(p, 300, y + 10, w, 90, c, radius=8, step=k + 1, anim="wipe", dur=v, ease="linear", rk=12 + k * 2),
                T(p, 300 + w + 20, y, 200, 110, "%.1f초" % v, fs=52, color=c, weight=900, valign="middle", lh=1.2, step=k + 1, anim="fade", delay=v, rk=13 + k * 2)]
    for k, (a, b, c) in enumerate([("나오는 시간", "1초 안에 끝낸다", NAVY), ("멈춘 시간", "소리 내어 한 번<br>읽을 만큼 둔다", GRN), ("사라지는 시간", "0.3초, 또는<br>그대로 남긴다", MUT)]):
        y = 232 + k * 216
        els += [S(p, 1210, y, 600, 198, c, radius=14, step=4, anim="fade", delay=.15 * k, rk=20 + k * 2),
                T(p, 1246, y + 18, 530, 44, a, fs=28, color=WHITE, weight=700, lh=1.3, step=4, anim="fade", delay=.15 * k + .1, rk=20 + k * 2),
                T(p, 1246, y + 64, 540, 122, b, fs=40, color=WHITE, weight=900, valign="middle", lh=1.3, step=4, anim="fade", delay=.15 * k + .15, rk=21 + k * 2)]
    els += D.band(p, "타자기는 열다섯 자까지, 더 길면 줄째로 나오게 합니다", 5)
    return D.slide("timing", els, D.light_bg(n), "[클릭] 1 10자, 2 20자, 3 40자 — 막대가 실제 걸리는 시간만큼 길어진다. 4 세 구간, 5 결론 띠.\n"
                   "[잰 값] TAESTEP 타자기는 글자마다 0.062초 간격이다(띄어쓰기는 세지 않는다). 마지막 글자가 다 나올 때까지 10자 0.7초, 20자 1.3초, 40자 2.6초.\n"
                   "[참고] 영화 자막을 1초에 12 · 16 · 20자로 바꿔 74명에게 보인 실험에서 대부분 빠른 자막도 읽었다(2018). 영어 · 폴란드어 · 스페인어를 쓰는 사람의 실험이라 한글 글자 수에 그대로 쓰지 않는다.\n[우리 판단] 1초 안, 소리 내어 한 번, 0.3초, 열다섯 자.")


LONG = ["현장에 도착하면 건물을 한 바퀴 돌며", "연기의 색과 나오는 곳을 확인합니다.", "들어가기 전에 <mark>나올 길 두 곳</mark>을 정하고", "그 길을 대원 모두에게 알립니다."]


@D.add
def longtext(n, N):
    p = "lt"; els = D.chrome(n, N, "긴 글 · 나란히 보기 · 시연") + [D.H1(p, "긴 글은 세워 두고 형광펜만 움직입니다")]
    plain = [s.replace("<mark>", "").replace("</mark>", "") for s in LONG]
    for k, (t, c, d) in enumerate([("한 자씩 찍기", RED, "약 4초 동안 읽지 못하고 기다립니다"), ("형광펜만 긋기", GRN, "글은 이미 있고, 볼 곳만 짚어 줍니다")]):
        x = 110 + k * 870; r = 10 + k * 5
        els += [D.card(p, x, 232, 830, 520, stroke=c, sw=4, rk=r),
                D.tag(p, x + 30, 256, 230, t, fill=c, rk=r + 1),
                T(p, x + 36, 330, 770, 390, "<br>".join(LONG if k else plain), fs=42, color=INK, weight=600, valign="middle", lh=1.75, rk=r + 2,
                  **(dict(emph="mark", emphAt=2, dur=.4, anim="fade") if k else dict(step=1, anim="type"))),
                T(p, x, 776, 830, 60, d, fs=33, color=c, weight=800, align="center", lh=1.4, step=k + 1, anim="fade", delay=.4, rk=r + 3)]
    els += D.band(p, "두 줄이 넘으면 글자는 움직이지 않습니다", 3)
    return D.slide("longtext", els, D.light_bg(n), "[클릭] 1 왼쪽 글이 한 자씩 찍힌다(끝까지 기다려 본다). 2 오른쪽 형광펜, 3 결론 띠.\n[잰 값] 왼쪽 글은 띄어쓰기를 빼고 60자, 다 찍히는 데 3.8초다.\n" + EX
                   + "[근거] 한 번 지나간 낱말을 다시 볼 수 없게 하면 글을 이해하는 정도가 떨어졌다(Schotter 외 2014, 초록). 글이 처음부터 서 있으면 앞줄로 돌아가 다시 읽을 수 있다. 타자기 효과를 직접 견준 실험은 아니다.\n[우리 판단] 두 줄 기준.")


WORD = "연기의 색"


@D.add
def grow1(n, N):
    p = "g1"; els = D.chrome(n, N, "낱말 키우기 1 · 시연") + [D.H1(p, "문장 속 낱말 하나를 고릅니다")]
    els += [dict(id="gbox", type="shape", x=110, y=250, w=1700, h=440, shape="round", fill=NAVY, radius=18, html="", rk=10),
            T(p, 170, 400, 760, 130, "가장 먼저 볼 것은", fs=76, color=WHITE, weight=800, align="right", valign="middle", lh=1.2, rk=11),
            dict(id="gword", type="text", x=960, y=400, w=420, h=130, html=WORD, fs=76, color=AMB, weight=900, align="left", valign="middle", lh=1.2, rk=12),
            T(p, 1246, 400, 300, 130, "입니다", fs=76, color=WHITE, weight=800, valign="middle", lh=1.2, rk=13),
            T(p, 110, 730, 1700, 100, "다음 장으로 넘기면 색이 다른 낱말만 자라서 제목이 됩니다", fs=36, color=INK, weight=600, align="center", valign="middle", lh=1.4, step=1, anim="fade", rk=14)]
    els += D.band(p, "낱말은 사라지지 않고 다음 장의 제목으로 이어집니다", 2)
    return D.slide("grow1", els, D.light_bg(n), "[클릭] 1 안내, 2 결론 띠, 그다음 넘기면 낱말이 커진다.\n" + EX + "[만드는 법] 두 장에 같은 낱말 요소를 두고(복제하면 이름표가 같다) 다음 장의 넘김을 ‘모핑’으로 한다. 크기 · 색 · 자리가 이어진다.")


@D.add
def grow2(n, N):
    p = "g2"; els = D.chrome(n, N, "낱말 키우기 2 · 시연", dark=True)
    els += [dict(id="gbox", type="shape", x=0, y=0, w=1920, h=1080, shape="rect", fill=NAVY, radius=0, html="", rk=1),
            dict(id="gword", type="text", x=110, y=130, w=1500, h=260, html=WORD, fs=210, color=AMB, weight=900, align="left", valign="middle", lh=1.1, rk=5)]
    els.insert(0, els.pop(-2))
    for k, (a, b) in enumerate([("어디서", "나오는 곳을 본다"), ("무슨 색", "검은지 흰지 본다"), ("얼마나", "세기와 양을 본다")]):
        x = 110 + k * 580
        els += [S(p, x, 470, 540, 330, "#15294A", radius=16, stroke="#33507C", sw=2, step=k + 1, anim="rise", dur=.6, rk=10 + k * 3),
                T(p, x + 36, 510, 470, 100, a, fs=68, color=WHITE, weight=900, lh=1.2, step=k + 1, anim="fade", delay=.1, rk=11 + k * 3),
                T(p, x + 36, 660, 470, 80, b, fs=36, color=SOFT, weight=600, lh=1.4, step=k + 1, anim="fade", delay=.2, rk=12 + k * 3)]
    els += D.band(p, "방금 읽은 낱말이 그대로 커져서 무엇을 배우는 장인지 압니다", 4)
    return D.slide("grow2", els, D.dark_bg(), "[클릭] 1~3 세 가지, 4 결론 띠.\n" + EX + "[밝힘] 연기 읽기의 세 가지는 화면 구성을 보이려는 보기다. 실제 교안에 쓸 때는 교재 기준으로 바꾼다.\n[다른 데 쓰기] 차례의 낱말 → 그 장의 제목, 질문의 낱말 → 답.")


@D.add
def swap(n, N):
    p = "sw"; els = D.chrome(n, N, "낱말만 바꾸기 · 시연") + [D.H1(p, "문장은 그대로 두고 한 낱말만 바꿉니다")]
    els += [S(p, 110, 232, 1700, 400, NAVY, radius=18, rk=10),
            T(p, 170, 350, 640, 160, "지휘관은 먼저", fs=92, color=WHITE, weight=800, valign="middle", lh=1.1, rk=11)]
    it = [("듣는다", "보고를 끝까지"), ("정한다", "할 일 하나를"), ("알린다", "모두에게 짧게")]
    for k, (a, b) in enumerate(it):
        kw = dict(step=k + 1, exit=k + 2, exitAnim="none") if k < 2 else dict(step=k + 1)
        els += [T(p, 800, 320, 980, 220, a, fs=190, color=AMB, weight=900, valign="middle", lh=1.1, anim="mask", dur=.55, rk=12 + k * 2, **kw),
                T(p, 110 + k * 580, 672, 540, 180, "<span style=\"color:%s;font-weight:900;font-size:1.5em\">%s</span><br>%s" % (ORG, a, b), fs=33, color=INK, weight=600, align="center", valign="middle", fill=PALE, radius=14, pad=12, lh=1.45, step=k + 1, anim="fade", delay=.3, rk=13 + k * 2)]
    els += D.band(p, "바뀐 낱말만 움직이니 무엇이 달라졌는지 바로 보입니다", 4)
    return D.slide("swap", els, D.light_bg(n), "[클릭] 1 듣는다, 2 정한다, 3 알린다, 4 결론 띠. 지나간 낱말은 아래 칸에 남는다.\n" + EX + "[만드는 법] 같은 자리에 낱말 셋을 겹쳐 놓고, 앞 낱말의 ‘사라지는 클릭’을 다음 낱말의 ‘나오는 클릭’과 같게 한다. 사라짐은 ‘바로 사라지기’.\n[우리 판단] 결론 띠. 막 움직이기 시작한 것이 눈을 끈다는 연구(Abrams · Christ 2003)를 응용했다.")


@D.add
def prompts(n, N):
    p = "pr"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "어느 글자를, 언제, 왜 움직일지 적습니다")]
    it = [("말 마디대로", "○장 문장을 말하는 마디로 셋까지 나눠\n클릭마다 하나씩 나오게 해 줘.\n가림막에서 올라오기, 0.6초."),
          ("긴 글 살리기", "○장 글은 처음부터 다 보이게 하고\n클릭하면 ‘○○’에만 형광펜을 그어 줘.\n글자 움직임은 모두 빼 줘."),
          ("낱말 키우기", "○장의 ‘○○’ 낱말이 다음 장 제목으로\n이어지며 커지게 해 줘. 모핑으로.\n나머지 글은 그대로 둬."),
          ("영상 편집 도구에", "Three short Korean phrases, one at a time.\nEach rises in 0.6s, then holds still.\nNo bounce, no spin, plain background.")]
    for k, (a, b) in enumerate(it):
        x = 110 + (k % 2) * 870; y = 232 + (k // 2) * 324
        els += [D.tag(p, x, y, 330, a, fill=ORG if k == 0 else NAVY, step=k + 1, anim="fade", rk=10 + k * 2),
                D.code(p, x, y + 58, 830, 230, b.replace("\n", "<br>"), fs=31 if k == 3 else 38, step=k + 1, anim="rise", delay=.1, rk=11 + k * 2)]
    els += D.band(p, "움직일 글자 · 나오는 순서 · 멈추는 때, 세 가지를 적습니다", 5)
    return D.slide("prompts", els, D.light_bg(n), "[클릭] 1~4 지시문, 5 결론 띠.\n[밝힘] 1~3번은 Claude 에게 TAESTEP 교안을 맡길 때 쓰는 말이고, 이 교안 5 · 7 · 8장이 그 결과의 보기다. 4번은 시험하지 않았다. AI 영상은 한글을 틀리게 그리기 쉬우므로 글자는 영상에 넣지 말고 교안이나 편집 도구에서 얹는다.")


@D.add
def dont(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "이럴 때는 움직이지 않는 편이 낫습니다")]
    it = [("모든 줄에 효과", "볼 곳이 사라지고 진행이 늦어진다", "핵심 한 곳만"),
          ("계속 흔들리는 글자", "읽는 동안 눈이 자꾸 끌려간다", "한 번 흔들고 멈추기"),
          ("장마다 다른 효과", "내용보다 다음 효과를 기다린다", "교안 하나에 두 가지"),
          ("숫자 · 법 조문 해독 효과", "잠깐 틀린 글자가 보여 잘못 옮겨 적는다", "처음부터 맞는 글자로")]
    for k, (a, b, c) in enumerate(it):
        y = 236 + k * 156; r = 10 + k * 4
        els += [D.card(p, 110, y, 1700, 140, step=k + 1, anim="rise", dur=.5, rk=r),
                T(p, 146, y, 490, 140, a, fs=35, color=RED, weight=900, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=.1, rk=r + 1),
                T(p, 650, y, 640, 140, b, fs=30, color=INK, weight=600, valign="middle", lh=1.45, step=k + 1, anim="fade", delay=.15, rk=r + 2),
                T(p, 1320, y, 470, 140, "→ " + c, fs=30, color=GRN, weight=800, valign="middle", lh=1.45, step=k + 1, anim="fade", delay=.25, rk=r + 3)]
    els += D.band(p, "효과를 빼도 뜻이 통하면 빼는 것이 맞습니다", 5)
    return D.slide("dont", els, D.light_bg(n), "[클릭] 1~4 하나씩, 5 결론 띠.\n[근거] 글을 조금씩 나타나게 한 강의 녹화를 본 학생이 움직임 없는 강의를 본 학생보다 시험 성적이 낮았다(Mahar 외 2009, 초록). 꾸밈용 움직이는 그림을 함께 보인 내용은 멈춘 그림 때보다 덜 떠올렸다(Pink · Newton 2020, 초록 — 글자가 아니라 그림 실험).\n[우리 판단] 네 가지 항목과 ‘두 가지’라는 수.")


@D.add
def howto(n, N):
    p = "hw"; els = D.chrome(n, N, "TAESTEP 에 넣는 법") + [D.H1(p, "글 상자를 누르고 두 곳만 고르면 됩니다")]
    it = [("글 상자 누르기", "편집 화면에서 움직일 글을 한 번 누른다"), ("‘등장 효과’ 고르기", "타자기 · 가림막에서 올라오기 · 흐림에서 선명하게"),
          ("‘등장 시점’ 고르기", "클릭 1이면 첫 번째에, 클릭 2면 두 번째에 나온다"), ("▶ 처음부터 재생", "소리 내어 읽으며 속도를 맞춘다")]
    for k, (a, b) in enumerate(it):
        y = 236 + k * 156; r = 10 + k * 3
        els += [S(p, 110, y, 140, 140, ORG if k == 1 else NAVY, html=str(k + 1), fs=68, radius=14, step=k + 1, anim="fade", rk=r),
                D.card(p, 270, y, 1540, 140, step=k + 1, anim="rise", dur=.5, rk=r),
                T(p, 310, y, 560, 140, a, fs=40, color=NAVY, weight=900, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=.1, rk=r + 1),
                T(p, 890, y, 890, 140, b, fs=32, color=INK, weight=600, valign="middle", lh=1.45, step=k + 1, anim="fade", delay=.15, rk=r + 2)]
    els += D.band(p, "입으로 읽어 보고 글자가 늦으면 효과를 뺍니다", 5)
    return D.slide("howto", els, D.light_bg(n), "[클릭] 1~4 차례, 5 결론 띠.\n[찾는 곳] 오른쪽 모션 칸의 ‘고른 요소의 모션’ 아래에 등장 시점 · 등장 효과 · 속도 · 지연이 있다. 형광펜은 글 고치기에서 낱말에 형광펜을 칠한 뒤 ‘강조’를 ‘형광펜 칠하기’로, ‘강조 시점’을 원하는 클릭으로 한다. 낱말 바꾸기는 ‘사라지기’와 ‘사라지는 효과’를 쓴다.\n[어려우면] 11장 지시문을 Claude 에게 그대로 준다.")


@D.add
def sources(n, N):
    p = "so"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "연구는 엇갈리고, 기준은 우리가 정했습니다")]
    it = [("움직임이 손해였던 실험", "Mahar 외 2009 · Pink, Newton 2020", "초록", RED),
          ("다시 읽지 못하면 이해가 준다", "Schotter 외 2014 · 낱말을 가린 실험", "초록", RED),
          ("차례로 보이는 이로움", "Lee, Park 2023 · 실험이 아닌 이론 글", "초록", GRN),
          ("움직임으로 감정이 전해진다", "Lee 외 2006 · 66명, 움직이는 글자 24개", "초록", GRN),
          ("막 움직인 글자가 눈을 끈다", "Abrams, Christ 2003 · 실험 세 가지", "초록", NAVY),
          ("자막 읽는 속도", "Szarkowska, Gerber-Morón 2018 · 74명", "본문 일부", NAVY)]
    for k, (a, b, c, col) in enumerate(it):
        y = 226 + k * 92; r = 10 + k * 4
        els += [S(p, 110, y, 10, 76, col, shape="rect", radius=0, rk=r),
                T(p, 146, y, 620, 76, a, fs=32, color=NAVY, weight=800, valign="middle", lh=1.25, rk=r + 1),
                T(p, 780, y, 800, 76, b, fs=29, color=INK, weight=600, valign="middle", lh=1.3, rk=r + 2),
                T(p, 1600, y, 210, 76, c, fs=27, color=MUT, weight=700, align="right", valign="middle", lh=1.3, rk=r + 3)]
    els += [T(p, 110, 794, 1700, 84, "한 장에 한 곳 · 열다섯 자 · 두 줄 · 세 마디는 연구에서 나온 수가 아니라 우리 판단입니다", fs=30, color=INK, weight=700, align="center", valign="middle", fill=PALE, radius=12, lh=1.4, step=1, anim="fade", rk=60)]
    els += D.band(p, "수업에서 써 보고, 말보다 늦은 효과부터 뺍니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[클릭] 1 우리 판단, 2 결론 띠.\n" + SRC + "\n[출처]\n· Mahar, Yaylacicegi, Janicki (2009) The dark side of custom animation — doi.org/10.1504/ijil.2009.026645\n· Pink, Newton (2020) Decorative animations impair recall — doi.org/10.1152/advan.00102.2019\n"
                   "· Schotter, Tran, Rayner (2014) Don’t believe what you read (only once) — doi.org/10.1177/0956797614531148\n· Lee, Park (2023) What drives the learning benefits of moving text? — doi.org/10.1057/s41599-023-01646-6\n"
                   "· Lee, Jun, Forlizzi, Hudson (2006) Using kinetic typography to convey emotion — doi.org/10.1145/1142405.1142414\n· Abrams, Christ (2003) Motion onset captures attention — doi.org/10.1111/1467-9280.01458\n· Szarkowska, Gerber-Morón (2018) 자막 속도 연구 — pmc.ncbi.nlm.nih.gov/articles/PMC6007935\n"
                   "[확인 필요] Mahar 외 2009 의 참가자 수와 시험 방식은 본문을 보지 못해 모른다. 글자를 한 자씩 찍는 효과만 따로 본 한글 실험은 찾지 못했다.")


if __name__ == "__main__":
    D.save()
    fp = os.path.join(ROOT, "taestep", "decks", D.id + ".json")  # 강조색을 주황으로(글자 해독이 남색 바탕에서 잘 보이게)
    d = json.load(open(fp, encoding="utf-8")); d["accent"] = ORG
    json.dump(d, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
