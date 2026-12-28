#!/usr/bin/env python3
# 레퍼런스 038 · 강의 화면 퀴즈와 손들기 — 2026-12-28 (UI · UX 레퍼런스 교안 12회차 · 갈래 U10 강의 화면, 사용자 지정)
# 원문 읽음(2026-12-28): Vickrey 외(2015) 옆 사람과 이야기하기 수업 문헌 검토(PMC4353089) · Perez 외(2010) 결과 막대를 먼저 보여 주면(PMC2879379) ·
#   Lasry(2007) 카드와 응답 단말 견주기(arXiv physics/0702186) · Smith 외(2011) 이야기 + 강사 설명(PMC3046888) · Caldwell(2007) 응답 단말 요령(PMC1810212).
# 초록만: Stowell · Nelson(2007) · Rodriguez(2005). 검색 요약: 텍사스대 엘패소 ABCD 카드 안내 · 하버드 Mazur 강연 자료(누리집이 열리지 않음).
# 겹침 대조: 029(기억에 남는 원리) · 034(사례를 멈추고 까닭 묻기)는 다시 다루지 않는다. 여기는 ‘답을 모으고 보여 주는 화면’만.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("038", "레퍼런스 038 · 강의 화면 퀴즈와 손들기 — 먼저 고르게 하고, 결과는 나중에 보여 주기",
         "문제 장의 짜임 · 생각할 시간 · 다시 고르기 · 결과를 보여 주는 때 · 손들기와 카드와 휴대폰 고르기 · 틀려도 괜찮게 묻기", "레퍼런스 038 · 강의 화면 퀴즈와 손들기",
         name="화면 만들기 — 강의 중 퀴즈와 손들기 (038)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; BLU = "#8FA3C2"; DK = "#13264A"; AMB = "#FFB37A"
SRC = "[출처] 원문 읽음(2026-12-28): Vickrey 외(2015) CBE—Life Sciences Education 문헌 검토 · Perez 외(2010) 같은 학술지 · Lasry(2007) arXiv physics/0702186 · Smith 외(2011) CBE—Life Sciences Education · Caldwell(2007) 같은 학술지. 초록만 읽음: Stowell · Nelson(2007) Teaching of Psychology · Rodriguez(2005) Educational Measurement. 검색 요약: 텍사스대 엘패소 ABCD 카드 안내."
SCOPE = "[확인 범위] 연구는 거의 미국 · 캐나다 대학의 과학 수업이다. 소방 교육에서 잰 것이 아니다. 견본의 인원 · 결과는 모두 가상이고, 「시킬 말」과 진행 순서는 새로 쓴 것(우리 판단)이다."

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


def num(p, x, y, n, c=ORG, **kw):
    o = dict(anim="pop", dur=0.35, rd=0); o.update(kw)
    return T(p, x, y, 48, 48, str(n), fs=26, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=24, pad=0, lh=1.0, **o)


OPT = [("가", "하던 일을 마저 끝내고 나온다"), ("나", "바로 알리고 밖으로 나온다"), ("다", "압력계를 다시 보고 계속한다")]


def opts(p, x, y, w, h, gap, fs, dark=True, hit=None, **kw):
    """보기 셋 — hit = 정답으로 밝힐 칸"""
    els = []
    for k, (a, b) in enumerate(OPT):
        o = dict(anim="rise", dur=0.45, delay=round(k * 0.1, 2)); o.update(kw); f = dict(o, anim="fade"); on = hit == k; yy = y + k * (h + gap)
        els += [S(p, x, yy, w, h, (GRN if on else DK) if dark else WHITE, radius=16, stroke="#7FD1A8" if on else ("#2D4672" if dark else LINE), sw=3 if on else 2, **o),
                T(p, x + 20, yy + (h - 64) / 2, 64, 64, a, rd=0, fs=32, color=NAVY if dark else WHITE, weight=900, align="center", valign="middle", fill=AMB if dark else NAVY, radius=32, pad=0, lh=1.0, **f),
                T(p, x + 108, yy, w - 124, h, b, fs=fs, color=WHITE if dark else INK, weight=700, valign="middle", lh=1.2, **f)]
    return els


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1000, 44, "레퍼런스 · 화면 만들기 · 038 · 2026. 12. 28.", fs=26, color=AMB, weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 880, 270, "강의 중 퀴즈와<br>손들기", fs=104, color=WHITE, weight=900, lh=1.2, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 560, 860, 150, "먼저 고르게 하고, 결과는 나중에 보여 주기<br>문제 장 · 생각할 시간 · 다시 고르기 · 답 모으기의 기준", fs=30, color="#C9D3E3", weight=500, lh=1.6, anim="fade", delay=0.5)]
    els += opts(p, 1060, 250, 740, 130, 24, 34, delay=0.4)
    for k, v in enumerate([8, 12, 4]):
        x = 1060 + k * 250
        els += [S(p, x, 860 - v * 12, 240, v * 12, ORG if k == 1 else "#3A5078", radius=8, anim="wipe", dir="up", dur=0.6, delay=round(0.7 + k * 0.1, 2)), T(p, x, 868, 240, 44, f"{OPT[k][0]} {v}명", rd=0, fs=26, color="#C9D3E3", weight=700, align="center", lh=1.2, anim="fade", delay=0.8)]
    els += [T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9)]
    return D.slide("cover", els, D.dark_bg(),
        "[표지] UI · UX 레퍼런스 12회차. 갈래 U10 「강의 화면」 — 처음 다룬다(2026-12-28 사용자 지정).\n[말할 내용] 강의 중에 “아시는 분?” 하고 물으면 늘 같은 한두 명만 답한다. 모두가 한 번씩 고르게 만드는 화면과 진행을 다룬다.\n[앞 회차와 다른 점] 기억에 남는 슬라이드의 원리는 029, 사고 사례를 멈추고 까닭 묻기는 034 에 있다.\n[가상] 그림 속 문제의 인원.\n" + SRC + "\n" + SCOPE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 문제 하나를 다섯 걸음으로") + [D.H1(p, "묻고, 고르고, 이야기하고, 다시 고르고, 풀어 줍니다")]
    st = [("묻는다", "문제 하나<br>보기 셋", "30초"), ("혼자 고른다", "말하지 않고<br>하나를 정한다", "30초"), ("이야기한다", "옆 사람에게<br>까닭을 말한다", "1~2분"), ("다시 고른다", "바꿔도 된다<br>한꺼번에 든다", "15초"), ("풀어 준다", "결과를 보이고<br>까닭을 설명한다", "1~2분")]
    for k, (t, d, m) in enumerate(st):
        x = 110 + k * 344; dl = round(k * 0.1, 2); hot = k in (1,)
        els += [D.card(p, x, 260, 324, 410, step=1, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=3) if hot else {})), num(p, x + 24, 284, k + 1, c=ORG if hot else NAVY, step=1, delay=dl),
                T(p, x + 24, 356, 290, 60, t, fs=40, color=ORG if hot else NAVY, weight=900, lh=1.2, step=1, anim="fade", delay=dl), T(p, x + 24, 436, 290, 100, d, fs=30, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=dl),
                T(p, x + 24, 584, 276, 60, m, fs=30, color=NAVY, weight=900, align="center", valign="middle", fill=PALE, radius=10, pad=0, lh=1.0, step=1, anim="fade", delay=dl)]
    els += [T(p, 110, 700, 1700, 160, "<b>모두 더해 4분 안팎.</b> 시간이 없으면 3 · 4를 빼고 1분 반에 끝낸다. 그래도 <b>2(혼자 고르기)는 빼지 않는다.</b>", fs=32, color=INK, weight=600, valign="middle", lh=1.5, fill=SOFT, radius=14, pad=30, step=2, anim="fade")]
    els += D.band(p, "한 명이 답하면 한 명이 배우고, 모두 고르면 모두가 생각합니다", 3)
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 다섯 걸음을 손가락으로 센다. 뒤의 4~6쪽에서 이 걸음을 실제로 해 본다.\n[클릭] 1 다섯 걸음, 2 줄여 쓰는 법, 3 결론 띠.\n"
        "[사실 — Vickrey 외(2015) 문헌 검토 원문] 대학 과학 수업에서 널리 쓰는 ‘옆 사람과 이야기하기’ 수업(Peer Instruction)의 순서가 문제 → 혼자 생각 → 고르기 → 이야기 → 다시 고르기 → 설명이다. 혼자 고르는 걸음을 빼지 말라고 권한다. 다만 이 걸음이 성적을 올린다고 잰 것은 아니고, 이야기의 질과 학생의 느낌을 본 연구라고 밝힌다.\n"
        "[우리 판단] 시간은 우리가 정한 값이다(걸음을 더하면 짧게 3분 15초, 길게 5분 15초 — 4분 안팎). 줄인 판 1분 반도 우리 판단. 참고: 앞의 문헌 검토에는 대학 강사들이 고르는 시간으로 평균 100~153초를 주었다는 관찰이 있다. 결론 띠는 원리를 짧게 옮긴 우리 말이다.\n" + SRC + "\n" + SCOPE)


@D.add
def anatomy(n, N):
    p = "an"; els = D.chrome(n, N, "문제 장의 짜임") + [D.H1(p, "문제 장에는 문제 · 보기 셋 · 할 일만 남깁니다")]
    els += mock(p, "견본 — 같은 문제, 화면만 바꿈")
    els += [cap(p, 136, 306, 390, "읽다가 시간이 간다", False), S(p, 136, 356, 390, 490, WHITE, radius=14, stroke=GRY, sw=2, anim="fade"),
            T(p, 154, 370, 354, 460, "<b>[문제 3] 공기호흡기 경보에 대한 설명으로 옳지 않은 것을 모두 고르시오.</b><br>① 경보가 울리면 압력을 확인한다<br>② 경보는 압력과 관계없이 울린다<br>③ 경보가 울리면 알린다<br>④ 경보 후에도 계속할 수 있다<br>⑤ ①, ③이 옳다", rd=0, fs=24, color=INK, weight=500, lh=1.5, anim="fade")]
    els += [cap(p, 556, 306, 390, "바로 고를 수 있다", True, step=1), S(p, 556, 356, 390, 490, NAVY, radius=14, step=1, anim="fade"), T(p, 576, 372, 350, 90, "경보가 울렸다.<br>무엇을 하나?", rd=0, fs=31, color=WHITE, weight=900, lh=1.35, step=1, anim="fade")]
    for k, t in enumerate(["마저 끝낸다", "바로 나온다", "계속한다"]):
        els += [S(p, 576, 478 + k * 84, 350, 72, DK, radius=12, stroke="#2D4672", sw=2, step=1, anim="fade"), T(p, 590, 490 + k * 84, 48, 48, "가나다"[k], rd=0, fs=26, color=NAVY, weight=900, align="center", valign="middle", fill=AMB, radius=24, pad=0, lh=1.0, step=1, anim="fade"), T(p, 654, 478 + k * 84, 260, 72, t, rd=0, fs=28, color=WHITE, weight=700, valign="middle", lh=1.0, step=1, anim="fade")]
    els.append(T(p, 576, 750, 350, 72, "말하지 말고 하나를 고르세요", rd=0, fs=25, color=AMB, weight=800, align="center", valign="middle", lh=1.2, step=1, anim="fade"))
    els += panel(p, "사람들이 자주 헷갈리는 것 하나. 틀린 보기는 실제로 나온 오답에서 가져온다.",
                 "‘옳지 않은 것을 모두’처럼 꼬아 묻기. 누가 봐도 아닌 보기 넣기. 외운 숫자만 묻기.",
                 "이 내용에서 교육생이 가장 많이 헷갈릴 곳 하나로 문제를 만들어 줘. 보기는 셋, 틀린 보기는 실제로 할 법한 행동으로.")
    els += D.band(p, "좋은 문제는 틀린 보기가 그럴듯합니다", 3)
    return D.slide("anatomy", els, D.light_bg(n),
        "[말할 내용] 왼쪽을 5초만 보여 주고 무엇을 묻는지 말해 보게 한다. 읽는 데 시간을 다 쓴다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — Caldwell(2007) 원문] 보기는 다섯 개 이하로 줄여 읽기 쉽게, 틀린 보기는 그럴듯하게, 학생이 실제로 잘못 아는 것을 보기에 넣는다. ‘모르겠다’ 보기를 두면 찍기를 줄인다. 계산 · 암기보다 뜻을 묻는 문제가 낫다. 좋은 강의 문제는 좋은 시험 문제와 다르다.\n"
        "[사실 — Rodriguez(2005) 초록] 객관식 시험 문제 80년 연구를 모아, 보기 셋이면 넷 · 다섯에 견줘 점수의 질을 해치지 않는다고 보았다. 시험 문제 연구이지 강의 퀴즈 연구는 아니다.\n"
        "[우리 판단] 견본 두 개와 ‘할 일 한 줄’. 경보가 울리면 바로 알리고 나온다는 답은 우리 공기호흡기 교안(V4)을 따랐다. 현장에서는 소속의 절차와 교재가 먼저다.\n" + SRC)


@D.add
def demo1(n, N):
    p = "da"; els = D.chrome(n, N, "해 보기 1 / 3 — 혼자 고르기(가상 문제)", dark=True) + [D.H1(p, "공기호흡기 경보가 울렸습니다. 무엇을 합니까?", color=WHITE)]
    els += opts(p, 700, 240, 1110, 190, 24, 46)
    els += [T(p, 110, 240, 550, 60, "말하지 않고, 하나만", fs=40, color=AMB, weight=900, lh=1.2, step=1, anim="fade"), dict(id="cd", type="widget", kind="countdown", x=205, y=330, w=360, h=360, sec=30, unit="초", look="dark", step=1, anim="fade"),
            T(p, 110, 730, 550, 130, "까닭을 한 줄 적으면<br>더 좋습니다", fs=32, color="#C9D3E3", weight=600, align="center", lh=1.5, step=1, anim="fade")]
    els += D.band(p, "이 30초 동안 강사도 말하지 않습니다", 2)
    return D.slide("demo1", els, D.dark_bg(),
        "[말할 내용] 문제를 한 번 소리 내어 읽고, 초시계를 돌린 뒤 입을 다문다. 설명을 더하면 생각이 끊긴다. 다 고른 것 같으면 기다리지 않고 넘어가도 된다.\n[클릭] 1 초시계 30초(누르는 순간 시작), 2 결론 띠.\n[언제 쓰나] 모두가 한 번은 스스로 정해야 하는 내용. [피할 때] 답이 뻔해 모두 맞힐 문제에 30초를 쓰기.\n[Claude 에게 시킬 말] 이 장에 보기 셋과 30초 초시계를 넣어 줘. 정답은 표시하지 말고, 할 일은 ‘말하지 않고, 하나만’으로 적어 줘.\n[넣는 법] widget countdown · sec 30.\n"
        "[제3자 연구 — Vickrey 외(2015)에 실린 Nielsen 외(2014)] 혼자 고른 뒤 이야기한 쪽이, 바로 이야기한 쪽보다 까닭을 대며 말한 시간이 길었다(가운뎃값 90% 늘어남). 학생들도 남에게 끌려가지 않으려면 혼자 생각할 시간이 필요하다고 답했다.\n[우리 판단] 30초는 우리가 정한 값이다. 문제가 길면 늘린다.\n" + SRC, tr="fade")


@D.add
def demo2(n, N):
    p = "db"; els = D.chrome(n, N, "해 보기 2 / 3 — 이야기하고 다시 고르기", dark=True) + [D.H1(p, "옆 사람에게 왜 그것을 골랐는지 말해 주세요", color=WHITE)]
    els += opts(p, 700, 240, 1110, 130, 18, 38)
    els += [dict(id="cd2", type="widget", kind="countdown", x=205, y=250, w=360, h=360, sec=60, unit="초", look="dark", step=1, anim="fade")]
    els += [T(p, 110, 640, 550, 220, "답이 다르면 더 좋습니다.<br>답보다 <b>까닭</b>을 말합니다.", fs=34, color=WHITE, weight=600, align="center", valign="middle", lh=1.6, step=1, anim="fade"),
            S(p, 700, 690, 1110, 170, "#22344F", radius=16, stroke=AMB, sw=3, step=2, anim="rise", dur=0.45), T(p, 730, 690, 1050, 170, "<b>이제 다시 고릅니다. 바꿔도 됩니다.</b><br>하나, 둘, 셋 하면 한꺼번에 듭니다.", fs=36, color=WHITE, weight=600, valign="middle", lh=1.5, step=2, anim="fade")]
    els += D.band(p, "첫 결과는 강사만 알고 있습니다 — 아직 보여 주지 않습니다", 3)
    return D.slide("demo2", els, D.dark_bg(),
        "[말할 내용] 강사는 돌아다니며 듣는다. 답을 고쳐 주지 않는다. 귀에 들어온 틀린 까닭을 적어 두었다가 풀이 때 쓴다.\n[클릭] 1 초시계 60초, 2 다시 고르기, 3 결론 띠.\n[언제 쓰나] 첫 답이 여러 갈래로 나뉘었을 때. [피할 때] 거의 다 맞혔을 때 — 바로 풀이로 간다.\n[Claude 에게 시킬 말] 앞 장을 복제해 ‘옆 사람에게 까닭을 말해 주세요’로 바꾸고 60초 초시계를 넣어 줘. 다음 클릭에 ‘다시 고릅니다’가 나오게.\n"
        "[사실 — Lasry(2007) 원문의 진행 그림] 이야기 시간은 2~3분, 다음에 다시 고른다. 화면의 60초는 짧은 강의에 맞춘 우리 값이다.\n[우리 판단] ‘하나, 둘, 셋’은 남의 손을 보고 따라 드는 것을 줄이려는 진행 요령이다.\n" + SRC, tr="fade")


@D.add
def demo3(n, N):
    p = "dc"; els = D.chrome(n, N, "해 보기 3 / 3 — 결과와 풀이(24명 · 가상)", dark=True) + [D.H1(p, "답은 ‘나’ — 바로 알리고 밖으로 나옵니다", color=WHITE)]
    V = [(8, 3), (12, 20), (4, 1)]
    els += [T(p, 200, 232, 560, 40, "처음 고른 답", fs=26, color="#C9D3E3", weight=700, lh=1.2, anim="fade", rk=1), T(p, 980, 232, 600, 40, "이야기한 뒤", fs=26, color=AMB, weight=800, lh=1.2, step=1, anim="fade", rk=5)]
    for k, (a, b) in enumerate(V):
        y = 284 + k * 116; on = k == 1
        els += [T(p, 110, y + 16, 64, 64, OPT[k][0], rd=0, fs=32, color=NAVY, weight=900, align="center", valign="middle", fill=AMB, radius=32, pad=0, lh=1.0, anim="fade"),
                S(p, 200, y + 14, a * 30, 68, "#5C7299", radius=8, anim="wipe", dur=0.6, delay=round(k * 0.1, 2)), T(p, 214 + a * 30, y + 14, 200, 68, f"{OPT[k][0]} {a}명", fs=34, color=WHITE, weight=800, valign="middle", lh=1.0, anim="fade", delay=0.3, rk=2 + k),
                S(p, 980, y + 14, b * 30, 68, GRN if on else "#5C7299", radius=8, step=1, anim="wipe", dur=0.7, delay=round(k * 0.1, 2)), T(p, 994 + b * 30, y + 14, 200, 68, f"{OPT[k][0]} {b}명\u200b", fs=34, color="#9BE3BF" if on else WHITE, weight=900 if on else 800, valign="middle", lh=1.0, step=1, anim="fade", delay=0.4, rk=6 + k)]
    els += [S(p, 110, 650, 1700, 210, DK, radius=16, stroke="#2D4672", sw=2, step=2, anim="rise", dur=0.45, rk=20), T(p, 140, 650, 1640, 210, "<b>가를 고른 까닭부터 받습니다.</b> “남은 공기가 있으니 끝낼 수 있다고 생각했다.”<br>나오는 길에도 공기를 씁니다. 그래서 경보는 ‘그만하고 나오라’는 신호입니다.", fs=33, color=WHITE, weight=500, valign="middle", lh=1.6, step=2, anim="fade", rk=21)]
    els += last(D.band(p, "맞힌 사람을 칭찬하기 전에, 틀린 까닭부터 풀어 줍니다", 3))
    return D.slide("demo3", els, D.dark_bg(),
        "[말할 내용] 두 막대를 나란히 보여 주고 ‘여러분끼리 이야기해서 바뀌었다’고 알려 준다. 가를 고른 사람을 지목하지 않는다 — ‘이렇게 생각할 수도 있다’고 강사가 대신 말한다.\n[클릭] 1 이야기한 뒤 결과, 2 풀이, 3 결론 띠.\n[계산] 8 + 12 + 4 = 24명, 3 + 20 + 1 = 24명. 맞힌 비율 50% → 83%. 모두 가상.\n[Claude 에게 시킬 말] 처음과 나중 결과를 가로 막대 두 벌로 나란히 놓아 줘. 정답만 색을 주고, 풀이는 틀린 까닭부터 적어 줘.\n"
        "[사실 — Vickrey 외(2015) 원문] 두 번의 결과는 이야기가 끝난 뒤 견주어 보여 주는 것이 가장 좋아 보인다고 정리한다(연구가 더 필요하다고 덧붙인다). 처음과 나중의 차이를 그대로 실력이 는 것으로 읽으면 부풀려질 수 있다고도 적었다.\n[우리 판단] 풀이 문장. 공기 사용과 탈출 시점의 정확한 기준은 소속 절차와 교재를 따른다.\n" + SRC, tr="fade")


@D.add
def when(n, N):
    p = "wh"; els = D.chrome(n, N, "결과를 보여 주는 때") + [D.H1(p, "결과를 먼저 보이면 많은 쪽으로 쏠리기 쉽습니다")]
    els += [D.card(p, 110, 240, 860, 630, anim="fade", dur=0.4), T(p, 140, 260, 800, 84, "많이 고른 답으로 바꾼 사람<br><span style=\"font-size:24px;color:#5B677C;font-weight:600\">결과를 안 보여 준 반을 100 으로 놓으면</span>", fs=32, color=NAVY, weight=900, lh=1.35, anim="fade")]
    for k, (t, v, c) in enumerate([("안 보여 준 반", 100, BLU), ("먼저 보여 준 반", 130, ORG)]):
        y = 390 + k * 150; o = dict(step=1) if k else {}
        els += [T(p, 140, y, 400, 44, t, fs=29, color=INK, weight=800, lh=1.2, anim="fade", rk=5 + k, **o), S(p, 140, y + 52, v * 5, 66, c, radius=8, anim="wipe", dur=0.7, **o), T(p, 154 + v * 5, y + 52, 160, 66, str(v), fs=42, color=c if k else MUT, weight=900, valign="middle", lh=1.0, anim="fade", rk=5 + k, **o)]
    els += [T(p, 140, 706, 800, 140, "미국 대학 생물 수업 8개 반 · 629명 (2010)<br>둘 중 하나 고르기에서는 38%, 넷 중 하나는 28% 더", fs=27, color=INK, weight=600, valign="middle", lh=1.55, fill=PALE, radius=12, pad=22, step=1, anim="fade", rk=8)]
    els += later(panel(p, "답이 여러 갈래로 팽팽하면 먼저 보여 주어 이야깃거리로 써도 된다.",
                 "한쪽으로 쏠린 결과를 이야기 전에 띄우기. 손을 든 채로 서로 둘러보게 하기.",
                 "투표 결과는 두 번째 고르기가 끝난 뒤 클릭에만 나오게 해 줘. 첫 결과는 발표자 노트에 적을 칸으로."))
    els += last(D.band(p, "많은 답이 맞는 답처럼 보입니다", 3))
    return D.slide("when", els, D.light_bg(n),
        "[말할 내용] 손들기가 어려운 까닭이 여기 있다. 손은 드는 순간 결과가 보인다. 그래서 ‘하나 둘 셋’ 하고 한꺼번에 들거나 카드를 쓴다.\n[클릭] 1 결과 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 연구 — Perez 외(2010) 원문] 처음 고른 뒤 막대그래프를 보면, 덜 고른 답에서 가장 많이 고른 답으로 바꾸는 일이 30% 더 많았다. 둘 중 하나 고르기는 38%, 넷 중 하나는 28%. 답이 고르게 나뉘었을 때는 그래프가 좋은 이야깃거리가 될 수 있다고 적었다.\n"
        "[맞서는 연구] Brooks · Koretsky(2011, 화학 · 128명 — Vickrey 외에 실린 요약)에서는 이런 쏠림이 보이지 않았다. 다만 결과를 본 쪽은 많은 답과 같으면 틀렸어도 더 자신 있어 했다. 그러니 ‘반드시 그렇다’고 말하지 않는다.\n"
        "[읽는 법] 100 과 130 은 ‘30% 더’를 그림으로 옮긴 것이지 사람 수가 아니다. 반 8개 · 629명은 Vickrey 외의 설명에서 가져왔다.\n" + SRC)


@D.add
def branch(n, N):
    p = "br"; els = D.chrome(n, N, "맞힌 비율에 따라 다음 할 일") + [D.H1(p, "반쯤 맞혔을 때가 이야기시킬 때입니다")]
    x0, w = 110, 1700; seg = [(0, 35, RED, "적게 맞힘"), (35, 70, ORG, "반쯤 맞힘"), (70, 100, GRN, "거의 맞힘")]
    for k, (a, b, c, t) in enumerate(seg):
        els += [S(p, x0 + w * a / 100, 290, w * (b - a) / 100 - (6 if k < 2 else 0), 90, c, radius=8, anim="wipe", dur=0.5, delay=round(k * 0.15, 2)), T(p, x0 + w * a / 100, 290, w * (b - a) / 100, 90, t, rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", lh=1.0, anim="fade", delay=round(0.2 + k * 0.15, 2))]
    for v in (0, 35, 70, 100):
        els.append(T(p, max(110, min(1670, x0 + w * v / 100 - 70)), 240, 140, 44, f"{v}%", rd=0, fs=30, color=NAVY, weight=900, align="left" if v == 0 else "right" if v == 100 else "center", lh=1.2, anim="fade"))
    C = [("35%가 안 되면", "다시 설명한다", "힌트를 하나 주고<br>한 번 더 묻는다", "24명이면 8명까지", RED), ("35~70%면", "이야기시킨다", "옆 사람과 1~2분<br>그리고 다시 고른다", "24명이면 9~16명", ORG), ("70%를 넘으면", "짧게 풀고 넘어간다", "틀린 까닭 하나만<br>짚어 준다", "24명이면 17명부터", GRN)]
    for k, (a, t, d, m, c) in enumerate(C):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 420, 553, 450, step=1, anim="rise", dur=0.5, delay=dl, stroke=c, sw=3), T(p, x + 28, 444, 500, 44, a, fs=30, color=c, weight=900, lh=1.2, step=1, anim="fade", delay=dl), T(p, x + 28, 500, 510, 66, t, fs=44, color=NAVY, weight=900, lh=1.2, step=1, anim="fade", delay=dl),
                T(p, x + 28, 590, 500, 110, d, fs=32, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=dl), T(p, x + 28, 756, 497, 80, m, fs=32, color=c, weight=900, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.0, step=2, anim="fade", delay=dl)]
    els += D.band(p, "정확히 세지 않아도 됩니다 — 적다 · 반쯤 · 많다만 보면 됩니다", 3)
    return D.slide("branch", els, D.light_bg(n),
        "[말할 내용] 손들기나 카드로는 눈대중이면 된다. 셋 가운데 어디인지만 정하고 바로 움직인다.\n[클릭] 1 세 갈래, 2 24명 반에 맞춘 수, 3 결론 띠.\n[언제 쓰나] 첫 답을 모은 직후. [피할 때] 비율이 나왔는데도 준비한 순서대로 그냥 넘어가기.\n[Claude 에게 시킬 말] 이 문제 뒤에 세 갈래 장을 만들어 줘. 적게 맞혔을 때 보여 줄 힌트, 반쯤일 때 이야기할 거리, 거의 맞혔을 때 한 줄 풀이.\n"
        "[사실 — Vickrey 외(2015) 원문] Crouch · Mazur(2001)의 10년 자료를 들어, 이야기는 35~70% 가 맞혔을 때 시키고, 35% 아래면 다시 설명하거나 힌트를 주고, 70% 위면 풀이로 가라고 정리한다. 가장 크게 나아진 것은 50% 안팎일 때였다. 35% 아래에서도 이야기가 도움이 된다는 연구가 있고, 기준은 더 연구가 필요하다고 적었다.\n"
        "[다른 기준] 하버드 Mazur 강연 자료(검색 요약)는 30~70%, Lasry(2007)는 35~80% 로 적는다 — 딱 떨어지는 선이 아니다.\n[계산] 24명 × 35% = 8.4명, × 70% = 16.8명.\n" + SRC)


@D.add
def ways(n, N):
    p = "wy"; els = D.chrome(n, N, "답 모으는 세 방법") + [D.H1(p, "평소에는 카드, 솔직한 답이 필요하면 휴대폰입니다")]
    H = ["준비", "남의 답이 보이나", "숫자가 남나", "이럴 때"]
    W = [("손들기", "준비물 없음", "남의 답이 다 보인다", "눈대중으로 센다", "가볍게 분위기를 볼 때", NAVY), ("가 · 나 · 다 카드", "한 번 만들어 계속", "옆 사람 답만 보인다", "눈대중으로 센다", "모두의 답을 볼 때", ORG), ("휴대폰 투표", "인터넷 · 주소 안내", "남의 답이 안 보인다", "정확히 남는다", "솔직한 답이 필요할 때", NAVY)]
    for j, t in enumerate(H): els += [T(p, 110, 384 + j * 122, 260, 104, t, fs=28, color=MUT, weight=800, valign="middle", lh=1.2, anim="fade", rd=0)]
    for k, r in enumerate(W):
        x = 390 + k * 480; c = r[5]; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 240, 460, 630, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=4) if c == ORG else {})), T(p, x, 240, 460, 104, r[0] + "\u200b", fs=38, color=WHITE, weight=900, align="center", valign="middle", lh=1.1, fill=c, radius=18, pad=0, anim="fade", delay=dl, rk=k * 10 + 1)]
        for j in range(4):
            els += [T(p, x + 20, 384 + j * 122, 420, 104, r[j + 1] + "\u200b" * (k + 1), fs=31 if j < 3 else 30, color=NAVY if j < 3 else c, weight=700 if j < 3 else 900, align="center", valign="middle", lh=1.25, step=1, anim="fade", delay=round(dl + j * 0.05, 2), rk=k * 10 + 2 + j, **(dict(fill=SOFT if c == ORG else PALE, radius=12, pad=0) if j == 3 else {}))]
    els += last(D.band(p, "TAESTEP 에는 휴대폰 투표가 없습니다 — 카드부터 시작합니다", 2))
    return D.slide("ways", els, D.light_bg(n),
        "[말할 내용] 셋 가운데 하나만 고르라면 카드다. 배터리도 인터넷도 필요 없고, 손들기보다 모두가 참여한다.\n[클릭] 1 네 가지 견주기, 2 결론 띠.\n[언제 쓰나 · 피할 때] 표의 마지막 줄. 휴대폰은 통신이 약한 훈련장이나 장갑을 낀 실습에서는 피한다.\n[Claude 에게 시킬 말] 이 문제를 카드로 답 받는 장으로 만들어 줘. 보기 색을 카드 색과 같게 하고, ‘하나 둘 셋’ 하는 클릭을 넣어 줘.\n"
        "[제3자 연구 — Stowell · Nelson(2007) 초록] 같은 30분 심리학 강의를 듣게 했더니 참여는 응답 단말 > 카드 > 손들기 순이었고(앞의 둘은 손들기보다 뚜렷이 높음), 단말을 쓴 쪽이 더 솔직하게 답하는 경향이었다. 실험실에서 흉내 낸 수업이다.\n[사실 — Caldwell(2007) 원문] 손들기 같은 방법은 남이 보여 솔직한 답이 어렵고, 수를 정확히 세기 어렵다.\n"
        "[우리 판단] ‘평소에는 카드’라는 추천과 표의 풀이. 휴대폰 투표 서비스는 견주어 보지 않았고, 쓰려면 개인정보와 보안 지침을 먼저 확인해야 한다.\n[TAESTEP] 2026-12-28 지금 교육생 휴대폰과 잇는 기능은 없다. 필요하면 따로 정할 일로 남긴다.\n" + SRC)


@D.add
def cards(n, N):
    p = "cd"; els = D.chrome(n, N, "가 · 나 · 다 카드") + [D.H1(p, "종이 카드로도 배운 양은 비슷했습니다")]
    els += [D.card(p, 110, 240, 860, 630, anim="fade", dur=0.4), T(p, 140, 258, 800, 46, "대학 물리 한 학기 — 카드 반과 응답 단말 반", fs=30, color=NAVY, weight=900, lh=1.2, anim="fade")]
    for g, (t, a, b, mx, f) in enumerate([("개념 이해가 는 정도(1이 최고)", 0.52, 0.486, 1, "{:.2f}"), ("기말 시험(100점)", 71.6, 69.8, 100, "{:.1f}")]):
        y = 330 + g * 230
        els += [T(p, 140, y, 700, 42, t, fs=27, color=MUT, weight=700, lh=1.2, anim="fade", rk=4 + g * 10)]
        for j, (nm, v, c) in enumerate([("종이 카드", a, ORG), ("응답 단말", b, BLU)]):
            yy = y + 50 + j * 74
            els += [T(p, 140, yy, 150, 58, nm + "\u200b" * g, fs=27, color=INK, weight=800, valign="middle", lh=1.0, anim="fade", rk=5 + g * 10 + j), S(p, 300, yy, 480, 58, PALE, radius=6, anim="fade"), S(p, 300, yy, round(480 * v / mx), 58, c, radius=6, anim="wipe", dur=0.7, delay=0.1 * j), T(p, 796, yy, 150, 58, f.format(v), fs=36, color=NAVY, weight=900, valign="middle", lh=1.0, anim="fade", rk=5 + g * 10 + j)]
    els += [T(p, 140, 790, 800, 60, "두 반의 차이는 우연으로도 나올 만한 크기", fs=27, color=INK, weight=700, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=18, anim="fade", rk=30)]
    els += [D.card(p, 1000, 240, 810, 630, step=1, anim="rise", dur=0.5, rk=50), T(p, 1028, 258, 760, 46, "A4 한 장으로 만드는 카드", fs=30, color=NAVY, weight=900, lh=1.2, step=1, anim="fade", rk=51)]
    for k, (t, c) in enumerate([("가", "#1F4E9C"), ("나", ORG), ("다", GRN)]):
        els.append(T(p, 1028 + k * 254, 326, 240, 220, t, rd=0, fs=130, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=16, pad=0, lh=1.0, step=1, anim="pop", dur=0.4, delay=round(k * 0.1, 2)))
    for k, t in enumerate(["색과 글자를 함께 쓴다 — 색만으로는 못 가리는 사람이 있다", "가슴 앞에 든다 — 옆 사람 답이 덜 보인다", "하나, 둘, 셋에 한꺼번에 든다"]):
        els += [num(p, 1028, 580 + k * 94, k + 1, c=NAVY, step=2, delay=round(k * 0.08, 2)), T(p, 1092, 570 + k * 94, 700, 74, t, fs=28, color=INK, weight=700, valign="middle", lh=1.3, step=2, anim="fade", delay=round(k * 0.08, 2), rk=52 + k)]
    els += last(D.band(p, "기계가 아니라 묻는 방식이 가르칩니다", 3))
    return D.slide("cards", els, D.light_bg(n),
        "[말할 내용] A4 에 가 · 나 · 다를 하나씩 크게 뽑아 묶어 둔다. 기수마다 다시 쓴다.\n[클릭] 1 카드 그림, 2 쓰는 법 셋, 3 결론 띠.\n[Claude 에게 시킬 말] 가 · 나 · 다를 한 장에 하나씩, 남색 · 주황 · 초록 바탕에 흰 글자로 A4 가득 채운 인쇄용 카드를 만들어 줘.\n"
        "[제3자 연구 — Lasry(2007) 원문] 캐나다 2년제 대학 물리 수업 두 반(같은 강사, 41명 · 42명 · 끝까지 잰 사람 35명 · 34명). 개념 검사에서 는 정도: 카드 0.520 · 단말 0.486(p=0.745), 기말 시험: 카드 71.6 · 단말 69.8(p=0.630). 둘 다 뜻있는 차이가 아니다. 그러면서도 글쓴이는 단말이 강사를 바꾸고 자료가 남아 쓸 만하다고 권한다.\n"
        "[한계] 한 학교 두 반의 작은 연구다. Vickrey 외(2015)는 다른 연구도 함께 보고 카드로도 효과 있게 할 수 있다고 정리하지만, 단말 쪽 성적이 더 높았던 연구(Brady 외 2013)도 하나 싣고 있다.\n[검색 요약 — 텍사스대 엘패소 안내] 카드를 목 아래에 들면 남이 보기 어렵고, 색으로 뽑아야 한다.\n[우리 판단] 세 색과 한꺼번에 들기, 결론 띠(Lasry 의 결론을 우리말로 짧게 옮김).\n" + SRC)


@D.add
def safe(n, N):
    p = "sf"; els = D.chrome(n, N, "틀려도 괜찮게 묻기") + [D.H1(p, "한 사람을 지목하지 않고, 모두 고르게 합니다")]
    R = [("“아시는 분 손 들어 보세요”", "“모두 하나씩 고릅니다”", "아는 사람만 답하고 끝난다"), ("“김○○ 님, 답이 뭐죠?”", "“가를 고른 까닭이 뭘까요?”", "틀리면 그 사람이 드러난다"),
         ("“이거 틀리면 안 됩니다”", "“헷갈리라고 낸 문제입니다”", "겁이 나면 남의 답을 본다"), ("“틀렸습니다. 다음”", "“그렇게 생각할 만합니다. 그런데”", "왜 틀렸는지 모른 채 넘어간다")]
    els += [T(p, 140, 238, 600, 40, "이렇게 물으면", rd=0, fs=26, color=RED, weight=800, lh=1.2, anim="fade"), T(p, 850, 238, 600, 40, "이렇게 바꾼다", rd=0, fs=26, color=GRN, weight=800, lh=1.2, step=1, anim="fade")]
    for k, (a, b, w_) in enumerate(R):
        y = 286 + k * 148; dl = round(k * 0.08, 2)
        els += [S(p, 110, y, 640, 134, PINK, radius=16, anim="rise", dur=0.45, delay=dl), T(p, 136, y + 14, 600, 54, "× " + a, fs=31, color=RED, weight=900, lh=1.2, anim="fade", delay=dl, rk=k * 10 + 1), T(p, 136, y + 76, 600, 44, w_, fs=26, color=INK, weight=600, lh=1.2, anim="fade", delay=dl, rk=k * 10 + 2),
                T(p, 754, y, 66, 134, "→", rd=0, fs=38, color=GRN, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=dl), S(p, 824, y, 986, 134, MINT, radius=16, step=1, anim="rise", dur=0.45, delay=dl), T(p, 856, y, 930, 134, "○ " + b, fs=38, color=GRN, weight=900, valign="middle", lh=1.2, step=1, anim="fade", delay=dl, rk=k * 10 + 3)]
    els += last(D.band(p, "계급이 섞인 반일수록 이름을 부르지 않습니다", 2))
    return D.slide("safe", els, D.light_bg(n),
        "[말할 내용] 왼쪽 네 말은 누구나 해 본 말이다. 탓하지 말고 바꿔 말하는 연습을 해 본다.\n[클릭] 1 바꾼 말 넷, 2 결론 띠.\n[언제 쓰나] 계급 · 경력이 섞인 반, 첫 시간. [피할 때] 점수에 넣는 평가 — 그때는 평가 기준을 미리 알린다.\n[Claude 에게 시킬 말] 이 노트의 질문을 모두 골라, 한 사람을 지목하는 말을 ‘모두 고르기’ 말로 바꿔 줘.\n"
        "[사실 — Caldwell(2007) 원문] 학생들은 이름이 드러나지 않는 점을 좋아했고, 틀렸어도 혼자가 아니라는 것을 보고 안심했다. 점수를 크게 걸지 않아야 까닭에 마음을 쓴다는 권고도 싣고 있다.\n[우리 판단] 바꿔 말하기 네 쌍과 ‘계급이 섞인 반’ 이야기는 우리 생각이다. 소방 교육에서 잰 연구를 찾지 못했다.\n" + SRC)


@D.add
def explain(n, N):
    p = "ex"; els = D.chrome(n, N, "마지막 걸음 — 풀이") + [D.H1(p, "이야기만도, 설명만도 아니고 둘 다 합니다")]
    G = [("이야기만", ["옆 사람과 이야기", "답만 알려 줌"], BLU), ("설명만", ["혼자 고르기", "강사가 설명"], BLU), ("둘 다", ["옆 사람과 이야기", "강사가 설명"], ORG)]
    for k, (t, li, c) in enumerate(G):
        x = 110 + k * 573; dl = round(k * 0.12, 2); hot = c == ORG; o = dict(step=1) if hot else {}
        els += [D.card(p, x, 240, 553, 400, anim="rise", dur=0.5, delay=0 if hot else dl, **(dict(stroke=ORG, sw=4, step=1) if hot else {})), T(p, x + 28, 262, 500, 66, t, fs=44, color=ORG if hot else NAVY, weight=900, lh=1.2, anim="fade", **o)]
        for j, s in enumerate(li):
            els += [T(p, x + 28, 352 + j * 84, 497, 70, s + "\u200b" * k, fs=31, color=WHITE if hot else INK, weight=800, align="center", valign="middle", fill=ORG if hot else PALE, radius=12, pad=0, lh=1.0, anim="fade", **o)]
        els += [T(p, x + 28, 544, 497, 70, "가장 많이 나아짐" if hot else "이보다 덜 나아짐" + "\u200b" * k, fs=32, color=ORG if hot else MUT, weight=900, align="center", valign="middle", lh=1.2, step=1, anim="fade")]
    els += [T(p, 110, 664, 1700, 206, "<b>풀이는 세 문장이면 됩니다.</b><br>① 답은 무엇이다  ② 많이 고른 틀린 답은 왜 아니다  ③ 현장에서는 이렇게 한다", fs=33, color=INK, weight=600, valign="middle", lh=1.65, fill=SOFT, radius=14, pad=30, step=2, anim="fade")]
    els += D.band(p, "답만 알려 주고 넘어가면 절반만 한 것입니다", 3)
    return D.slide("explain", els, D.light_bg(n),
        "[말할 내용] 시간이 모자라면 문제 수를 줄이지, 풀이를 줄이지 않는다.\n[클릭] 1 셋 가운데 가장 나은 것, 2 풀이 세 문장, 3 결론 띠.\n[언제 쓰나] 문제마다 빠짐없이. [피할 때] 많이 틀렸는데 ‘답은 나’라고만 하고 넘기기.\n[Claude 에게 시킬 말] 이 문제의 풀이를 세 문장으로 써 줘. 답, 많이 고른 틀린 답이 아닌 까닭, 현장에서 할 일 차례로.\n"
        "[제3자 연구 — Smith 외(2011) 원문] 미국 대학 유전학 수업 두 개(전공 150명 · 비전공 62명 — 인원은 Vickrey 외의 설명). 비슷한 문제를 짝지어, 앞 문제를 이야기만 · 설명만 · 둘 다로 다룬 뒤 뒤 문제를 혼자 풀게 했다. 둘 다 한 쪽이 두 수업, 잘하는 · 보통 · 어려워하는 학생 모두에서 가장 많이 나아졌다. 다만 둘 다 한 쪽은 쓴 시간도 더 길었다.\n[우리 판단] 풀이 세 문장. ‘절반만 한 것’은 비유이지 잰 값이 아니다.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 강의에 넣는 법") + [D.H1(p, "50분 강의에 문제는 세 번이면 충분합니다")]
    els += [S(p, 110, 330, 1700, 56, GRY2, radius=8, anim="wipe", dur=0.7)]
    M = [(3, 2, "열기", "오늘 주제에서<br>가장 헷갈리는 것", "맛보기 · 답은 뒤에"), (20, 4, "가운데", "방금 배운 것을<br>처음 쓰는 상황", "다섯 걸음 모두"), (43, 4, "닫기", "맨 처음 문제를<br>다시 한 번", "처음과 견주기")]
    for v in (0, 10, 20, 30, 40, 50): els.append(T(p, min(1690, max(110, 110 + 34 * v - 60)), 404, 120, 40, f"{v}분", rd=0, fs=25, color=MUT, weight=700, align="left" if v == 0 else "right" if v == 50 else "center", lh=1.2, anim="fade"))
    for k, (m, d, t, q, w_) in enumerate(M):
        x = 110 + k * 573; dl = round(k * 0.12, 2); cx = 110 + 34 * m
        els += [S(p, cx, 318, 34 * d, 80, ORG, radius=8, step=1, anim="pop", dur=0.4, delay=dl), T(p, cx - 60, 254, 34 * d + 120, 50, t, rd=0, fs=30, color=ORG, weight=900, align="center", lh=1.2, step=1, anim="fade", delay=dl),
                D.card(p, x, 456, 553, 220, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 28, 474, 500, 44, f"{t} · {d}분", rk=k * 10 + 1, fs=28, color=ORG, weight=900, lh=1.2, step=1, anim="fade", delay=dl), T(p, x + 28, 522, 500, 92, q, rk=k * 10 + 2, fs=32, color=NAVY, weight=800, lh=1.4, step=1, anim="fade", delay=dl), T(p, x + 28, 620, 500, 44, w_, rk=k * 10 + 3, fs=26, color=MUT, weight=700, lh=1.2, step=1, anim="fade", delay=dl)]
    for k, (t, d, c) in enumerate([("TAESTEP 에 이미 있는 것", "초시계 · 클릭마다 나오기 · 막대 그림 · 발표자 노트. 이 교안 4~6쪽을 복제해 글만 바꾸면 된다.", NAVY), ("아직 없는 것", "교육생 휴대폰 투표와 결과 자동 집계. 지금은 카드로 받고 눈대중으로 나눈다.", "#7C8AA3")]):
        x = 110 + k * 860
        els += [D.card(p, x, 696, 840, 176, step=2, anim="rise", dur=0.45, delay=k * 0.1), T(p, x + 28, 710, 780, 44, t, rk=50 + k * 2, fs=28, color=c, weight=900, lh=1.2, step=2, anim="fade", delay=k * 0.1), T(p, x + 28, 758, 790, 100, d, rk=51 + k * 2, fs=27, color=INK, weight=600, lh=1.45, step=2, anim="fade", delay=k * 0.1)]
    els += last(D.band(p, "문제를 하나 넣으면, 설명할 것을 하나 뺍니다", 3))
    return D.slide("ours", els, D.light_bg(n),
        "[말할 내용] 문제 세 번에 10분이 든다. 그만큼 설명을 덜어 낸다. 처음 문제를 끝에 다시 물으면 교육생 스스로 달라진 것을 안다.\n[클릭] 1 세 자리, 2 TAESTEP 에 있는 것 · 없는 것, 3 결론 띠.\n[계산] 2 + 4 + 4 = 10분.\n[Claude 에게 시킬 말] 이 교안에서 문제를 넣을 자리 셋을 골라 줘. 처음 · 가운데 · 끝, 끝은 처음과 같은 문제로. 대신 뺄 장도 함께 골라 줘.\n"
        "[사실 — Caldwell(2007) 원문] 대학 50분 수업에서 보통 두 개에서 다섯 개를 쓴다.\n[우리 판단] 세 번 · 자리 · 시간은 우리 제안이다. 실습 위주 시간에는 더 줄인다. 심폐소생술 · 드론 교안에 실제로 넣는 것은 사용자가 고른 뒤에만 한다.\n[확인한 것] 초시계는 TAESTEP 의 widget countdown(2026-12-28 코드 확인).\n" + SCOPE)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "퀴즈를 넣고도 아무도 생각하지 않는 여섯 경우")]
    xs = [("묻자마자 답하기", "생각할 틈이 없다", "초시계를 돌리고 기다리기"), ("너무 쉬운 문제", "모두 맞히면 이야깃거리가 없다", "반쯤 틀릴 문제로 바꾸기"), ("결과부터 띄우기", "많은 쪽으로 따라간다", "두 번째 고르기 뒤에 보이기"),
          ("답만 말하고 넘기기", "틀린 까닭이 남는다", "틀린 답부터 풀어 주기"), ("순위표와 효과음", "빨리 누르기 놀이가 된다", "개인 순위는 띄우지 않기"), ("퀴즈로 시간 채우기", "설명할 시간이 사라진다", "50분에 세 번까지")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1), T(p, x + 24, y + 108, 505, 70, why_, fs=29, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=28, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl)]
    els += D.band(p, "조용한 30초를 견디는 것이 강사의 일입니다", 3)
    return D.slide("donts", els, D.light_bg(n),
        "[말할 내용] 여섯 가운데 가장 흔한 것은 첫째다. 조용한 것이 어색해서 강사가 먼저 답해 버린다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[사실 — Vickrey 외(2015) 원문] 쉬운 문제에서는 이야기한 뒤에도 크게 나아지지 않았고, 어려운 문제에서 더 나아졌다. 자료가 적어 기준은 더 연구가 필요하다고 적었다.\n[우리는 쓰지 않음] 실시간 순위표 · 빨리 누르면 높은 점수 · 축하 효과 — 계급이 섞인 직무 교육에는 맞지 않는다고 본다(우리 판단, 견준 연구를 찾은 것은 아니다).\n[우리 판단] 까닭 문장과 결론 띠.\n" + SRC)


@D.add
def says(n, N):
    p = "sy"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "‘퀴즈 넣어 줘’보다 헷갈리는 곳을 알려 줍니다")]
    cs = [("문제 만들기", "이 교안에서 교육생이 가장 많이 헷갈릴 곳 셋을 골라 문제로 만들어 줘. 보기는 셋, 틀린 보기는 실제로 할 법한 행동으로. 교안에 없는 내용은 넣지 마."),
          ("장 만들기", "문제마다 세 장으로 나눠 줘. 고르기 30초, 옆 사람과 60초, 결과와 풀이. 정답은 셋째 장에만 나오게."),
          ("갈래 준비", "맞힌 사람이 35%가 안 될 때 줄 힌트와 70%가 넘을 때 할 한 줄 풀이를 발표자 노트에 적어 줘."),
          ("점검", "문제 가운데 부정으로 묻는 것, 답이 둘일 수 있는 것, 외운 숫자만 묻는 것을 찾아 고쳐 줘. 답의 근거가 교안 몇 쪽인지도 적어 줘.")]
    for k, (t, c) in enumerate(cs):
        y = 244 + k * 162
        els += [D.tag(p, 110, y + 6, 200, t, fill=ORG if k == 3 else NAVY, step=k + 1, anim="fade"), D.code(p, 330, y, 1480, 146, c, fs=27, step=k + 1, anim="rise", dur=0.45, delay=0.05)]
    els += D.band(p, "정답과 풀이는 강사가 교재로 한 번 더 확인합니다", 5)
    return D.slide("says", els, D.light_bg(n),
        "[말할 내용] AI 가 만든 문제는 답이 둘이거나 근거가 없는 일이 있다. 넷째 지시문을 꼭 이어서 넣는다.\n[클릭] 1~4 지시문, 5 결론 띠.\n[우리 판단] 문장은 모두 새로 쓴 것이고 실제로 넣어 결과를 견줘 보지는 않았다.\n[함께 볼 것] 기억에 남는 슬라이드 029, 사고 사례로 수업하기 034, 화면 문구 033.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "연구는 대학 수업의 것이고, 견본은 우리가 그렸습니다")]
    rows = [("원문 읽음", "Vickrey 외(2015) 문헌 검토 · Perez 외(2010) 결과 막대 실험 · Smith 외(2011) 이야기와 설명<br>Lasry(2007) 카드와 단말 · Caldwell(2007) 강의 문제 요령", NAVY),
            ("일부만 읽음", "초록만 — Stowell · Nelson(2007) 손들기 견주기 · Rodriguez(2005) 보기 셋<br>검색 요약 — 텍사스대 엘패소 카드 안내 · 하버드 Mazur 강연 자료", "#7C8AA3"),
            ("조심할 점", "미국 · 캐나다 대학 과학 수업이 대부분 — 성인 직무 교육에서 잰 것이 아님<br>결과를 먼저 보여도 쏠리지 않은 연구도 있음(화학 · 128명, 2011)", "#7C8AA3"),
            ("우리 판단", "다섯 걸음의 시간 · 50분에 세 번 · 카드 추천 · 바꿔 말하기 · 지시문 · 풀이 세 문장<br>견본의 24명과 고른 결과는 가상", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158
        els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)),
                T(p, 390, y + 14, 1400, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 28. — 우리 교육생에게 시험한 결과는 아닙니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소 — 원문] pmc.ncbi.nlm.nih.gov/articles/PMC4353089(Vickrey) · PMC2879379(Perez) · PMC3046888(Smith) · PMC1810212(Caldwell) / arxiv.org/abs/physics/0702186(Lasry).\n[초록] doi.org/10.1080/00986280701700391(Stowell · Nelson) · doi.org/10.1111/j.1745-3992.2005.00006.x(Rodriguez).\n[검색 요약] utep.edu ABCD 카드 안내 · mazur.harvard.edu 강연 자료 — 이 작업 환경에서 누리집이 열리지 않아 원문을 보지 못했다.\n"
        "[엔진에 없는 기능(제안)] 교육생 휴대폰으로 답 받기 · 결과 자동 집계. 만들지 않았다.\n[다음에 볼 것] 찾기와 거르기(U11).\n" + SCOPE)


if __name__ == "__main__":
    D.save()
