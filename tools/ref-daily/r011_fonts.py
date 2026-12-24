#!/usr/bin/env python3
# 레퍼런스 011 · 한글 글꼴 짝짓기 — 2026-12-25 (사용자 요청: design.duonhub.kr/fonts.html 의 폰트 페어링 74 를 기본으로, 그 이상의 레퍼런스)
# 갈래 C(화면 디자인). 견본 문장 · 숫자는 글꼴을 견주려고 넣은 예시다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
import json, os
from lib import *

TITLE = "레퍼런스 011 · 한글 글꼴 짝짓기 — 교안에 바로 쓰는 조합 24"
D = Deck("011", TITLE, "제목 글꼴 + 본문 글꼴 24가지를 실제 글꼴로 · 굵기 · 크기 · 자간 · 숫자까지", "레퍼런스 011 · 한글 글꼴 짝짓기")
T, S, L = D.T, D.S, D.L
SRCNOTE = ("[확인 범위] 기준 자료(design.duonhub.kr/fonts.html 「폰트 페어링 74」)는 원문을 직접 읽음(2026-12-25). "
           "글꼴의 라이선스 · 굵기는 Google Fonts 저장소(github.com/google/fonts)의 METADATA 원문으로 확인. "
           "어울리는 곳 · 크기 · 자간 수치는 우리 판단(강의 화면 기준)이고 연구 결과가 아니다. 견본 문장 · 숫자는 예시.")
HEAD = "경보가 울리면 즉시 탈출합니다"
BODY = "잔압 55 bar 에서 경보가 울립니다. 남은 공기로<br>밖까지 나갈 수 있는지 먼저 계산합니다."
FONTS = ["Noto Sans KR", "IBM Plex Sans KR", "Gothic A1", "Black Han Sans", "Do Hyeon", "Gasoek One", "Gugi", "Jua", "Gowun Dodum",
         "Bagel Fat One", "Sunflower", "Bebas Neue", "Barlow Condensed", "Oswald", "Nanum Pen Script", "Gaegu", "Hi Melody", "Gamja Flower",
         "Noto Serif KR", "Gowun Batang", "Hahmlet", "Nanum Myeongjo", "Nanum Gothic"]


def E(id_, **kw):
    return dict(id=id_, **kw)


def F(font):
    """글꼴 이름 → 요소의 font 값 (Pretendard 는 기본이라 비움)"""
    return {} if font in ("Pretendard", "") else {"font": font}


def pair(p, x, y, no, name, hf, hw, bf, bw, use, step, head=HEAD, body=BODY, hfs=50, delay=0.0, label=None):
    """조합 카드 한 장: 번호 · 이름 · 글꼴 이름 / 제목 견본 / 본문 견본 / 쓰는 곳"""
    lab = label or (("%s — 굵기 %d · %d" % (hf, hw, bw)) if hf == bf else ("%s + %s" % (hf, bf)))
    a = dict(step=step, anim="fade", delay=delay + 0.12)
    return [D.card(p, x, y, 838, 306, step=step, anim="rise", dur=0.55, delay=delay),
            T(p, x + 28, y + 22, 64, 40, no, fs=24, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=20, pad=0, lh=1.0, **a),
            T(p, x + 106, y + 22, 280, 40, name, fs=26, color=NAVY, weight=800, valign="middle", lh=1.0, **a),
            T(p, x + 360, y + 22, 450, 40, lab, fs=24, color=MUT, weight=600, align="right", valign="middle", lh=1.0, **a),
            T(p, x + 28, y + 76, 782, 76, head, fs=hfs, color=NAVY, weight=hw, valign="middle", lh=1.15, **dict(a, **F(hf))),
            T(p, x + 28, y + 158, 782, 88, body, fs=28, color=INK, weight=bw, lh=1.5, **dict(a, **F(bf))),
            T(p, x + 28, y + 254, 782, 36, "쓰는 곳 · " + use, fs=24, color=MUT, weight=600, lh=1.3, **a)]


GRID = [(110, 236), (972, 236), (110, 564), (972, 564)]


def group(sid, kicker, h1, band, rows, note, **kw):
    @D.add
    def f(n, N):
        p = sid; els = D.chrome(n, N, kicker) + [D.H1(p, h1, fs=50)]
        for k, r in enumerate(rows):
            x, y = GRID[k]
            els += pair(p, x, y, step=1 + k // 2, delay=(k % 2) * 0.15, **dict(r, **kw))
        els += D.band(p, band, 3)
        return D.slide(sid, els, D.light_bg(n), "[클릭] 1 위 두 조합, 2 아래 두 조합, 3 결론 띠.\n" + note + "\n" + SRCNOTE, tr="fade")
    return f


# ---------------------------------------------------------------- 1. 표지
@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 130, 1500, 44, "레퍼런스 · 011 · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 196, 1700, 250, "같은 말도 글꼴이 바뀌면<br>다르게 들립니다", fs=96, color=WHITE, weight=400, font="Black Han Sans", ls=0.01, lh=1.16, anim="blur", dur=0.8, delay=0.15)  # 05번 조합(2026-12-25 사용자 지시),
           T(p, 110, 470, 1600, 56, "한글 교안에 바로 쓰는 제목 + 본문 조합 24가지 — 실제 글꼴로 견주기", fs=32, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    show = [("Pretendard", 900, "차분하게"), ("Black Han Sans", 400, "힘 있게"), ("Jua", 400, "부드럽게"), ("Nanum Pen Script", 400, "사람 목소리로")]
    for k, (f, w, t) in enumerate(show):
        x = 110 + k * 432
        els += [S(p, x, 610, 404, 250, "#12294C", radius=18, stroke=ORG if k == 1 else "#2D4672", sw=2, anim="rise", dur=0.6, delay=0.9 + k * 0.35),
                T(p, x + 20, 634, 364, 120, "즉시<br>탈출합니다", fs=60 if k == 3 else 50, color=WHITE, weight=w, align="center", valign="middle", lh=1.12, anim="fade", delay=1.05 + k * 0.35, **F(f)),
                T(p, x + 20, 770, 364, 36, t, fs=26, color="#FFB37A", weight=800, align="center", lh=1.2, anim="fade", delay=1.1 + k * 0.35),
                T(p, x + 20, 808, 364, 36, f, fs=24, color="#C9D3E3", weight=500, align="center", lh=1.2, anim="fade", delay=1.1 + k * 0.35)]
    els.append(T(p, 110, 960, 1400, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(),
        "[표지] 같은 낱말 「즉시 탈출합니다」를 네 가지 글꼴로 차례로 보여 준다 — 이 교안이 다루는 것 그대로.\n"
        "[이 교안] 갈래 C(화면 디자인). 사용자 요청(2026-12-25): design.duonhub.kr/fonts.html(폰트 페어링 74)을 기본으로, 그 이상의 레퍼런스.\n"
        "[앞선 교안과의 관계] 같은 자료로 만든 「레퍼런스 008 · 글꼴 조합」(조합 12 · 견본은 그림)이 먼저 있다. 이 교안은 조합을 24로 늘리고 견본을 실제 글꼴로 띄우며, 008 이 ‘엔진에 없다’고 적어 둔 「글 요소마다 글꼴 고르기」를 엔진에 넣었다.\n"
        "[그 이상으로 더한 것] ① 한글 조합 24(기준 자료는 한글 1개) ② 강의 화면 기준(멀리서 읽히는 크기 · 굵기) ③ 짝만이 아니라 굵기 · 크기 · 자간 · 숫자 체계 ④ 같은 장을 글꼴만 바꿔 견주는 시연 ⑤ TAESTEP 에서 바로 고르게 편집 화면의 글꼴 목록을 늘림.\n" + SRCNOTE, tr="fade")


# ---------------------------------------------------------------- 2. 한 장 요약
@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "오늘 찾은 것 · 한 장 요약") + [D.H1(p, "글꼴은 둘까지, 차이는 굵기와 크기로 만듭니다")]
    items = [("1", "본문은 고딕 하나", "본문은 <b>평범한 고딕</b> 하나로<br>끝까지 간다. 멀리서도 읽히고<br>어느 주제에도 튀지 않는다.", {}),
             ("2", "제목에만 성격을", "성격 있는 글꼴은 <b>제목 · 숫자 ·<br>한 줄</b>에만 쓴다. 한 교안에<br>글꼴은 둘, 많아도 셋.", {"font": "Black Han Sans"}),
             ("3", "나머지는 굵기 · 크기", "위계는 글꼴이 아니라 <b>굵기 세<br>단계 · 크기 다섯 단계</b>로 만든다.<br>가장 작은 글씨는 24.", {})]
    for k, (no, t, d, ff) in enumerate(items):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 600, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 290, 120, 130, no, fs=110, color=ORG if k == 1 else NAVY, weight=400, font="Bebas Neue", lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 450, 480, 60, t, fs=40, color=NAVY, weight=400 if ff else 800, lh=1.2, step=k + 1, anim="fade", delay=0.2, **ff),
                T(p, x + 40, 540, 480, 280, d, fs=30, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "글꼴을 고르는 일은, 무엇을 평범하게 둘지 정하는 일입니다", 4)
    return D.slide("summary", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 카드, 4 결론 띠. 카드의 큰 숫자는 Bebas Neue(숫자 글꼴), 2번 카드 제목은 Black Han Sans — 말하는 내용을 그대로 보여 준 것.\n"
        "[출처] 기준 자료의 노트에서 읽은 원칙: 05번 「단일 폰트를 굵기 변화로만 운용」, 07번 「대형 헤드라인 전용」, 15번 「포인트 용도로만 아껴 쓰기」.\n"
        "[우리 판단] ‘글꼴은 둘까지’ · ‘가장 작은 글씨 24’는 우리 교안 기준(저장소 작업 규칙).\n" + SRCNOTE)


# ---------------------------------------------------------------- 3. 기준 자료 뜯어보기
@D.add
def baseline(n, N):
    p = "bl"; els = D.chrome(n, N, "기준 자료 — 폰트 페어링 74 (디자인스킨 허브)") + [D.H1(p, "기준 자료 74가지 가운데 한글 조합은 하나입니다", fs=50)]
    parts = [("코어", 20, NAVY, "제품 성격별 기본"), ("다국어", 8, ORG, "한글은 23번 하나"), ("업종 특화", 29, "#33507F", "법률 · 의료 · 게임 …"), ("모바일 타입 시스템", 17, "#5B76A3", "굵기 · 크기까지")]
    x = 110; tot = 74; W = 1700 - 3 * 12
    for k, (t, c, col, d) in enumerate(parts):
        w = round(W * c / tot)
        els += [S(p, x, 250, w, 150, col, shape="block", depth=14, radius=6, step=1, anim="rise", dur=0.5, delay=k * 0.12),
                T(p, x + 16, 262, w - 24, 76, '<span data-count="%d">%d</span>' % (c, c), fs=64, color=WHITE, weight=400, font="Bebas Neue", lh=1.0, step=1, anim="fade", delay=0.15 + k * 0.12),
                T(p, x + 16, 340, w - 24, 44, t, fs=26, color=WHITE, weight=800, lh=1.2, step=1, anim="fade", delay=0.2 + k * 0.12),
                T(p, x, 418, w, 40, d, fs=24, color=ORG if k == 1 else MUT, weight=800 if k == 1 else 600, lh=1.2, step=1, anim="fade", delay=0.3 + k * 0.12)]
        x += w + 12
    els.append(T(p, 110, 486, 1700, 44, "그대로 가져오는 원칙 네 가지 (기준 자료의 노트에서)", fs=28, color=NAVY, weight=800, step=2, anim="fade"))
    rules = [("대비로 짝짓는다", "01 · 세리프 제목 + 산스 본문의<br>강한 대비"), ("하나를 굵기로만", "05 · 단일 폰트를 굵기 변화로만<br>운용"), ("장식은 제목 전용", "07 · 15 · 헤드라인 전용,<br>포인트로만 아껴 쓰기"), ("숫자 · 코드는 따로", "09 · 코드는 고정폭,<br>화면 글은 산스")]
    for k, (t, d) in enumerate(rules):
        x = 110 + k * 432
        els += [S(p, x, 544, 404, 190, PALE, radius=16, step=2, anim="rise", dur=0.5, delay=k * 0.1),
                T(p, x + 24, 562, 360, 50, t, fs=32, color=NAVY, weight=800, lh=1.2, step=2, anim="fade", delay=0.1 + k * 0.1),
                T(p, x + 24, 624, 360, 100, d, fs=26, color=INK, weight=500, lh=1.45, step=2, anim="fade", delay=0.15 + k * 0.1)]
    els.append(T(p, 110, 760, 1700, 110, "모자란 것 — 웹 · 앱 제품용이라 <b>강의 화면</b>(멀리서 보는 큰 글씨) 기준이 없고, 미리보기 문장이 영문이다.<br>그래서 이 교안은 원칙만 가져오고 <b>한글 글꼴 · 강의 화면 · 우리 교안 문장</b>으로 다시 짰다.", fs=28, color=INK, weight=500, lh=1.55, step=3, anim="fade"))
    els += D.band(p, "원칙은 그대로, 글꼴과 기준은 한글 강의 화면에 맞게 새로 골랐습니다", 4, y=892)
    return D.slide("baseline", els, D.light_bg(n),
        "[클릭] 1 구성 막대(20 · 8 · 29 · 17 = 74), 2 가져오는 원칙, 3 모자란 것, 4 결론 띠.\n"
        "[사실 — 원문 확인] 코어 1~20 · 다국어 21~28 · 도메인 특화 29~57 · 모바일 타입 시스템 58~74. 다국어 8개 = 베트남어 · 일본어 · 한국어 · 중국어 번체 · 간체 · 아랍어 · 태국어 · 히브리어. 한국어는 23번 「한국어 모던」(Noto Sans KR + Noto Sans KR) 하나. 미리보기 문장은 영문(다국어 묶음만 그 언어).\n"
        "[사실 — 원문 확인] 그 페이지는 「UI UX Pro Max 데이터 가이드」를 재구성한 것이라고 적혀 있다. 20번 · 39번은 Fontshare 글꼴이라 Google 대안으로 미리보기된다고 적혀 있다.\n"
        "[우리 판단] ‘강의 화면 기준이 없다’는 평가는 우리 판단이다(그 자료의 목적이 웹 · 앱 제품용).\n" + SRCNOTE)


# ---------------------------------------------------------------- 4. 한글 글꼴 네 갈래
@D.add
def families(n, N):
    p = "fm"; els = D.chrome(n, N, "한글 글꼴 지도") + [D.H1(p, "한글 글꼴은 네 갈래, 본문에 쓰는 것은 고딕뿐입니다", fs=50)]
    cols = [("고딕", "Noto Sans KR", 700, "획 굵기가 고르다", "본문 · 제목 모두", "Pretendard · Noto Sans KR ·<br>IBM Plex Sans KR · Gothic A1", NAVY),
            ("굵은 제목 글꼴", "Black Han Sans", 400, "두껍고 꽉 찬 모양", "제목 · 표지에만", "Black Han Sans · Do Hyeon ·<br>Gasoek One · Jua", ORG),
            ("손글씨", "Nanum Pen Script", 400, "사람 손맛", "한 장에 한 줄만", "Nanum Pen Script · Gaegu ·<br>Hi Melody · Gamja Flower", "#33507F"),
            ("바탕(명조)", "Noto Serif KR", 700, "삐침이 있는 붓 모양", "격식 · 인용에만", "Noto Serif KR · Gowun Batang ·<br>Hahmlet · Nanum Myeongjo", "#5B76A3")]
    for k, (t, f, w, look, use, names, c) in enumerate(cols):
        x = 110 + k * 432
        els += [D.card(p, x, 240, 404, 630, step=k + 1, anim="rise", dur=0.55),
                S(p, x, 240, 404, 10, c, shape="rect", radius=0, step=k + 1, anim="wipe", dur=0.5, delay=0.1),
                T(p, x + 24, 270, 356, 44, t, fs=30, color=c, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 24, 324, 356, 190, "소방<br>안전", fs=96 if k == 2 else 82, color=NAVY, weight=w, valign="middle", lh=1.1, step=k + 1, anim="fade", delay=0.2, **F(f)),
                T(p, x + 24, 528, 356, 40, look, fs=26, color=INK, weight=600, lh=1.3, step=k + 1, anim="fade", delay=0.25),
                T(p, x + 24, 580, 356, 56, use, fs=32, color=WHITE, weight=800, align="center", valign="middle", fill=c, radius=12, pad=0, lh=1.0, step=k + 1, anim="fade", delay=0.3),
                T(p, x + 24, 660, 356, 190, names, fs=24, color=MUT, weight=600, lh=1.5, step=k + 1, anim="fade", delay=0.35)]
    els += D.band(p, "본문은 고딕 — 나머지 셋은 제목이나 한 줄에만 씁니다", 5, y=892)
    return D.slide("families", els, D.light_bg(n),
        "[클릭] 1 고딕, 2 굵은 제목 글꼴, 3 손글씨, 4 바탕, 5 결론 띠. 카드의 큰 글씨 「소방 안전」은 그 갈래의 실제 글꼴이다.\n"
        "[사실] 여기 나온 글꼴은 모두 Google Fonts 에 있고 라이선스가 SIL OFL 이다(저장소 METADATA 확인 2026-12-25). Pretendard 는 TAESTEP 에 들어 있는 기본 글꼴(OFL).\n"
        "[우리 판단] 네 갈래로 나눈 것과 ‘어디에 쓰나’는 강의 화면 기준의 우리 분류다. 바탕(명조)은 사용자 취향에 따라 우리 교안의 기본으로 쓰지 않는다.\n" + SRCNOTE)


# ---------------------------------------------------------------- 5~10. 조합 24
group("pairA", "조합 01~04 · 차분하게", "보고 · 계획 설명은 고딕 하나를 굵기로만 나눕니다",
      "글꼴이 하나면 어긋날 일이 없습니다 — 기본은 01번입니다",
      [dict(no="01", name="지금 기본", hf="Pretendard", hw=800, bf="Pretendard", bw=500, use="모든 교안의 기본 · 업무보고 · 계획 설명"),
       dict(no="02", name="묵직한 고딕", hf="Noto Sans KR", hw=900, bf="Noto Sans KR", bw=400, use="제목을 더 무겁게 — 방침 · 결과 보고"),
       dict(no="03", name="또렷한 고딕", hf="IBM Plex Sans KR", hw=700, bf="IBM Plex Sans KR", bw=400, use="장비 제원 · 수치 · 영문이 섞인 장"),
       dict(no="04", name="단정한 고딕", hf="Gothic A1", hw=800, bf="Gothic A1", bw=400, use="글이 많은 장 · 규정 · 절차 설명")],
      "[말할 내용] 네 조합 모두 글꼴은 하나, 제목과 본문의 차이는 굵기뿐이다. 01번이 지금 TAESTEP 의 기본이다.\n[사실] 02번은 기준 자료의 23번(Noto Sans KR 하나를 굵기로 운용)과 같다. 굵기: Noto Sans KR 100~900(가변), IBM Plex Sans KR 100~700, Gothic A1 100~900 — Google Fonts METADATA 확인.\n[우리 판단] 이름(묵직한 · 또렷한 · 단정한)과 쓰는 곳은 우리 판단.")

group("pairB", "조합 05~08 · 힘 있게", "훈련 · 현장 주제는 제목에만 굵은 글꼴을 씁니다",
      "굵은 제목 글꼴은 굵기가 하나뿐입니다 — 본문에는 쓰지 않습니다",
      [dict(no="05", name="강한 제목", hf="Black Han Sans", hw=400, bf="Pretendard", bw=500, use="훈련 교안 표지 · 부 표지 · 경고 장"),
       dict(no="06", name="각진 제목", hf="Do Hyeon", hw=400, bf="Noto Sans KR", bw=400, use="현장지휘 · 전술 — 표어 · 구호"),
       dict(no="07", name="꽉 찬 제목", hf="Gasoek One", hw=400, bf="IBM Plex Sans KR", bw=400, use="표지의 짧은 낱말(10자 안쪽)", hfs=44),
       dict(no="08", name="기계 느낌 제목", hf="Gugi", hw=400, bf="Gothic A1", bw=400, use="드론 · 장비 · 기술 주제의 표지")],
      "[말할 내용] 제목만 굵은 글꼴로 바꾸고 본문은 01~04의 고딕 그대로 둔다. 07번 Gasoek One 은 글자 폭이 넓어 견본을 44로 줄였다 — 긴 제목에는 맞지 않는다.\n[사실] Black Han Sans · Do Hyeon · Gasoek One · Gugi 는 굵기가 400 하나뿐이다(METADATA 확인). TAESTEP 은 이런 글꼴에 ‘가짜 굵게’를 만들지 않는다.\n[우리 판단] 쓰는 곳은 우리 판단.")

group("pairC", "조합 09~12 · 부드럽게", "안내 · 시민 교육은 둥근 글꼴로 문턱을 낮춥니다",
      "둥근 글꼴은 가볍게 들립니다 — 사고 · 인명 피해를 다루는 장에는 쓰지 않습니다",
      [dict(no="09", name="둥근 제목", hf="Jua", hw=400, bf="Gowun Dodum", bw=400, use="교육생 안내 · 일정 · 준비물",
            head="실습복과 물을 준비해 주세요", body="교육은 09시 정각에 시작합니다. 10분 전까지<br>강의실에 들어와 자리를 확인해 주세요."),
       dict(no="10", name="통통한 제목", hf="Bagel Fat One", hw=400, bf="Pretendard", bw=500, use="어린이 · 시민 안전교육 표지",
            head="불이 나면 먼저 대피해요", body="연기가 보이면 몸을 낮추고 벽을 따라 나갑니다.<br>밖으로 나온 뒤에 119 에 신고합니다."),
       dict(no="11", name="가벼운 제목", hf="Sunflower", hw=700, bf="Noto Sans KR", bw=400, use="쉬는 시간 · 퀴즈 · 생각해 보기",
            head="잠깐, 여기서 문제 하나", body="가슴압박은 1분에 몇 번 해야 할까요?<br>옆 사람과 30초 동안 이야기해 보세요."),
       dict(no="12", name="부드러운 고딕", hf="Gowun Dodum", hw=400, bf="Gowun Dodum", bw=400, use="감사 인사 · 마무리 · 안내문",
            head="오늘 교육에 함께해 주셔서 고맙습니다", body="배운 순서를 한 번만 더 떠올려 보세요.<br>그 한 번이 실제 상황에서 손을 움직입니다.", hfs=44)],
      "[말할 내용] 같은 안내라도 둥근 글꼴은 말투를 부드럽게 한다. 12번 고운돋움은 굵기가 하나라 제목과 본문을 크기로만 나눈다.\n[사실] Jua · Bagel Fat One · Gowun Dodum 은 굵기 400 하나, Sunflower 는 300 · 500 · 700(METADATA 확인). 견본의 시간 · 문제는 예시 문장이다.\n[우리 판단] ‘가볍게 들린다 → 사고 · 인명 피해 장에는 쓰지 않는다’는 우리 판단.")


@D.add
def pairD(n, N):
    p = "pairD"; els = D.chrome(n, N, "조합 13~16 · 숫자와 짝") + [D.H1(p, "핵심 숫자는 숫자 글꼴로 키우고, 한글은 고딕으로 받칩니다", fs=50)]
    rows = [("13", "길쭉한 숫자", "Bebas Neue", 400, "Pretendard", 500, "핵심 숫자 한 개 — 압력 · 시간 · 인원", 150),
            ("14", "좁은 숫자", "Barlow Condensed", 700, "Noto Sans KR", 400, "숫자가 여러 개 나란히 놓이는 장", 140),
            ("15", "굵은 숫자", "Oswald", 600, "IBM Plex Sans KR", 400, "통계 · 실적 — 숫자와 단위를 함께", 130),
            ("16", "고정폭 숫자", "mono", 600, "Pretendard", 500, "표 · 세로로 견주는 숫자 · 시각", 112)]
    for k, (no, name, nf, nw, bf, bw, use, nfs) in enumerate(rows):
        x, y = GRID[k]; st = 1 + k // 2; a = dict(step=st, anim="fade", delay=(k % 2) * 0.15 + 0.12)
        lab = ("JetBrains Mono" if nf == "mono" else nf) + " + " + bf
        els += [D.card(p, x, y, 838, 306, step=st, anim="rise", dur=0.55, delay=(k % 2) * 0.15),
                T(p, x + 28, y + 22, 64, 40, no, fs=24, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=20, pad=0, lh=1.0, **a),
                T(p, x + 106, y + 22, 280, 40, name, fs=26, color=NAVY, weight=800, valign="middle", lh=1.0, **a),
                T(p, x + 360, y + 22, 450, 40, lab, fs=24, color=MUT, weight=600, align="right", valign="middle", lh=1.0, **a),
                T(p, x + 28, y + 74, 330, 170, '55<span style="font-size:%dpx"> bar</span>' % round(nfs * 0.42), fs=nfs, color=ORG, weight=nw, valign="middle", lh=1.0, **dict(a, font=nf)),
                T(p, x + 372, y + 86, 440, 50, "경보가 울리는 잔압", fs=36, color=NAVY, weight=800 if bf == "Pretendard" else 700, lh=1.2, **dict(a, **F(bf))),
                T(p, x + 372, y + 146, 440, 90, "이 소리가 나면 하던 일을<br>멈추고 밖으로 나갑니다.", fs=28, color=INK, weight=bw, lh=1.5, **dict(a, **F(bf))),
                T(p, x + 28, y + 254, 782, 36, "쓰는 곳 · " + use, fs=24, color=MUT, weight=600, lh=1.3, **a)]
    els += D.band(p, "숫자 글꼴에는 한글이 없습니다 — 숫자와 단위에만 씁니다", 3)
    return D.slide("pairD", els, D.light_bg(n),
        "[클릭] 1 위 두 조합, 2 아래 두 조합, 3 결론 띠.\n[말할 내용] 숫자는 한글보다 작아 보여서, 숫자만 전용 글꼴로 바꾸고 3~4배 키운다. 단위(bar)는 숫자의 40% 크기.\n"
        "[사실] Bebas Neue · Barlow Condensed · Oswald 는 라틴 글꼴이라 한글이 들어 있지 않다(METADATA 의 subsets 에 korean 없음) — 한글을 치면 기본 글꼴로 보인다. 16번은 TAESTEP 의 「고정폭」(JetBrains Mono). 기준 자료의 07번(Bebas Neue) · 49번(Barlow Condensed) · 09번(JetBrains Mono)에 나온 글꼴이다.\n"
        "[견본] 55 bar 는 공기호흡기 교안의 경보 압력(교재 값)을 견본으로 쓴 것.\n[우리 판단] 크기 비율 · 쓰는 곳은 우리 판단.\n" + SRCNOTE, tr="fade")


group("pairE", "조합 17~20 · 사람 목소리로", "손글씨는 한 장에 한 줄, 사람의 말에만 씁니다",
      "손글씨는 작으면 읽기 어렵습니다 — 40 이상으로 크게, 한 줄만",
      [dict(no="17", name="펜 글씨", hf="Nanum Pen Script", hw=400, bf="Pretendard", bw=500, use="현장의 말 · 선임의 한마디", hfs=62),
       dict(no="18", name="또박또박 손글씨", hf="Gaegu", hw=700, bf="Noto Sans KR", bw=400, use="메모 · 체크 표시 · 칠판 느낌", hfs=52),
       dict(no="19", name="가는 손글씨", hf="Hi Melody", hw=400, bf="Gowun Dodum", bw=400, use="소감 · 편지 · 감사 인사", hfs=56),
       dict(no="20", name="둥근 손글씨", hf="Gamja Flower", hw=400, bf="Pretendard", bw=500, use="어린이 교육 · 말풍선", hfs=56)],
      "[말할 내용] 손글씨는 누군가의 말을 옮길 때만 쓴다. 설명 · 절차 · 숫자는 손글씨로 쓰지 않는다.\n[사실] Nanum Pen Script · Hi Melody · Gamja Flower 는 굵기 400 하나, Gaegu 는 300 · 400 · 700(METADATA 확인). 견본의 말은 예시다.\n[우리 판단] ‘40 이상 · 한 줄만’은 강의 화면에서의 우리 기준.",
      head="“면체부터 다시 확인해!”", body="선임이 현장에서 가장 자주 하는 말입니다.<br>확인은 출동 전이 아니라 진입 직전에 한 번 더.")

group("pairF", "조합 21~24 · 격식 있게", "바탕(명조)은 격식 · 인용에만 — 우리 교안의 기본으로는 쓰지 않습니다",
      "옛 느낌이 강합니다 — 기념식 · 표창 · 인용문처럼 격식이 필요한 장에만",
      [dict(no="21", name="굵은 바탕", hf="Noto Serif KR", hw=700, bf="Pretendard", bw=500, use="인용문 · 기념식 표지"),
       dict(no="22", name="고운 바탕", hf="Gowun Batang", hw=700, bf="Gowun Dodum", bw=400, use="추모 · 헌사 · 편지"),
       dict(no="23", name="현대 바탕", hf="Hahmlet", hw=800, bf="Noto Sans KR", bw=400, use="연혁 · 역사 · 기록물 소개"),
       dict(no="24", name="나눔 짝", hf="Nanum Myeongjo", hw=800, bf="Nanum Gothic", bw=400, use="표창 · 수료식 · 의전 자료")],
      "[말할 내용] 알고는 두되 기본으로 쓰지 않는다. 필요한 장(기념식 · 표창 · 인용)에서만 제목 한 줄에 쓴다.\n[사실] 21번은 기준 자료 01번(세리프 제목 + 산스 본문)의 한글 판이다. Noto Serif KR 은 굵은 것(700)이 TAESTEP 에 들어 있다. Hahmlet 100~900, Gowun Batang 400 · 700, Nanum Myeongjo 400 · 700 · 800(METADATA 확인).\n[사용자 취향] 명조 · 궁서처럼 옛 느낌 나는 글꼴은 교안 기본으로 쓰지 않는다(저장소 작업 규칙).",
      head="한 사람의 준비가 모두를 지킵니다", body="오늘 익힌 순서는 내일의 현장에서 쓰입니다.<br>수료를 축하드립니다.")


# ---------------------------------------------------------------- 11~13. 시연 — 같은 장, 글꼴만 바꾸기
MODES = [("차분하게", "조합 01", "Pretendard", 900, "Pretendard", 800, "Pretendard", 500, "차분하게 — 보고 · 계획 설명에 맞습니다", "보고 · 계획 설명"),
         ("힘 있게", "조합 05 + 13", "Black Han Sans", 400, "Bebas Neue", 400, "Pretendard", 500, "힘 있게 — 훈련 · 현장 교안에 맞습니다", "훈련 · 현장 교안"),
         ("부드럽게", "조합 09", "Jua", 400, "Jua", 400, "Gowun Dodum", 400, "부드럽게 — 같은 경고가 가볍게 들립니다. 위험을 알리는 장에는 맞지 않습니다", "안내 · 시민 교육")]


def demo(cur):
    @D.add
    def f(n, N):
        mode, combo, hf, hw, nf, nw, bf, bw, band, fit = MODES[cur]
        els = D.chrome(n, N, "시연 — 같은 장, 글꼴만 바꾸기 (%d / 3)" % (cur + 1))
        els.append(E("dm-h1", type="text", x=110, y=116, w=1700, h=90, html="내용은 그대로, 글꼴만 바꾸면 장의 말투가 달라집니다", fs=50, color=NAVY, weight=800, lh=1.2))
        els.append(E("dm-stage", type="shape", x=110, y=236, w=1190, h=630, shape="round", fill="#0B1B33", radius=20, html=""))
        els.append(E("dm-k", type="text", x=170, y=280, w=800, h=40, html="공기호흡기 · 경보", fs=26, color="#FFB37A", weight=700, lh=1.2, **F(bf)))
        els.append(E("dm-t", type="text", x=170, y=330, w=1080, h=200, html="경보가 울리면<br>즉시 탈출합니다", fs=80, color=WHITE, weight=hw, lh=1.18, valign="middle", **F(hf)))
        els.append(E("dm-n", type="text", x=170, y=556, w=420, h=250, html='55<span style="font-size:70px"> bar</span>', fs=190, color="#FF8A3D", weight=nw, lh=1.0, valign="middle", **F(nf)))
        els.append(E("dm-b", type="text", x=640, y=590, w=620, h=190, html="잔압이 여기까지 내려오면 경보가<br>울립니다. 하던 일을 멈추고 왔던<br>길로 나갑니다.", fs=32, color="#DDE5F2", weight=bw, lh=1.55, valign="middle", **F(bf)))
        els.append(E("dm-hi", type="shape", x=1330, y=236 + cur * 104, w=480, h=88, shape="round", fill=ORG, radius=14, html=""))
        for k, m in enumerate(MODES):
            els.append(E("dm-c%d" % k, type="text", x=1354, y=236 + k * 104, w=250, h=88, html=m[0], fs=34, color=WHITE if k == cur else NAVY, weight=800, valign="middle", lh=1.0))
            els.append(E("dm-d%d" % k, type="text", x=1590, y=236 + k * 104, w=200, h=88, html=m[1], fs=24, color=WHITE if k == cur else MUT, weight=700, align="right", valign="middle", lh=1.0))
            if k != cur: els.append(E("dm-o%d" % k, type="shape", x=1330, y=236 + k * 104, w=480, h=88, shape="round", fill="rgba(0,0,0,0)", stroke=LINE, sw=2, radius=14, html=""))
        info = "제목 · <b>%s</b><br>숫자 · <b>%s</b><br>본문 · <b>%s</b><br><br>어울리는 곳<br><b>%s</b>" % (hf, nf, bf, fit)
        els.append(E("dm-info", type="text", x=1330, y=566, w=480, h=300, html=info, fs=26, color=INK, weight=500, lh=1.5, fill=PALE, radius=14, pad=24))
        els += D.band("dm%d" % cur, band, 1)
        return D.slide("demo%d" % (cur + 1), els, D.light_bg(4),
            "[시연 %d/3 · %s] 앞 장과 글 · 자리 · 크기 · 색이 모두 같고 글꼴만 다르다. 오른쪽 주황 표시만 다음 칸으로 미끄러진다(모핑).\n"
            "[말할 내용] 세 장을 천천히 넘기며 묻는다 — ‘어느 장이 가장 급하게 들립니까?’ 내용은 한 글자도 바뀌지 않았다.\n"
            "[클릭] 1 결론 띠.\n[견본] 55 bar 는 공기호흡기 교안의 경보 압력(교재 값)을 견본으로 쓴 것.\n[우리 판단] 어울리는 곳은 우리 판단.\n" % (cur + 1, mode) + SRCNOTE,
            tr="morph" if cur else "fade", trEase="inout")
    return f


for _k in range(3): demo(_k)


# ---------------------------------------------------------------- 14. 굵기
@D.add
def weights(n, N):
    p = "wt"; els = D.chrome(n, N, "체계 ① 굵기") + [D.H1(p, "글꼴을 늘리기 전에 굵기를 세 단계로 나눕니다", fs=50)]
    for k, (lab, ws, c) in enumerate([("굵기 하나 — 전부 500", (500, 500, 500, 500), MUT), ("굵기 세 단계 — 900 · 700 · 400", (900, 700, 400, 400), ORG)]):
        x = 110 + k * 862; st = k + 1; a = dict(step=st, anim="fade", delay=0.15, font="Noto Sans KR")
        els += [T(p, x, 236, 838, 44, lab, fs=28, color=c, weight=800, lh=1.2, step=st, anim="fade"),
                D.card(p, x, 290, 838, 570, step=st, anim="rise", dur=0.55, stroke=c if k else LINE, sw=3 if k else 2),
                T(p, x + 44, 330, 750, 96, "현장 도착 3분", fs=76, color=NAVY, weight=ws[0], lh=1.15, **a),
                T(p, x + 44, 440, 750, 56, "선착대장이 먼저 하는 세 가지", fs=38, color=NAVY if k == 0 else ORG, weight=ws[1], lh=1.3, **a),
                T(p, x + 44, 520, 750, 250, "<ul><li>상황을 한 문장으로 무전 보고한다</li><li>진입 여부를 정하고 구역을 나눈다</li><li>추가 출동이 필요한지 판단한다</li></ul>", fs=34, color=INK, weight=ws[2], lh=1.75, **a),
                T(p, x + 44, 794, 750, 40, "견본 문장 — 시연용 예시", fs=24, color=INK if k == 0 else MUT, weight=ws[3], lh=1.3, **a)]
    els += D.band(p, "제목 800~900 · 소제목 700 · 본문 400~500 — 이 세 단계면 충분합니다", 3)
    return D.slide("weights", els, D.light_bg(n),
        "[클릭] 1 왼쪽(굵기 하나), 2 오른쪽(세 단계), 3 결론 띠. 두 판은 글 · 크기 · 자리가 같고 굵기(와 소제목 · 보조 글의 색)만 다르다. 글꼴은 Noto Sans KR.\n"
        "[말할 내용] 왼쪽은 어디부터 읽을지 눈이 헤맨다. 오른쪽은 제목 → 소제목 → 본문 차례가 저절로 보인다.\n"
        "[출처] 기준 자료 05번 노트 「단일 폰트를 굵기 변화로만 운용」.\n[우리 판단] 800~900 · 700 · 400~500 의 숫자는 우리 교안 기준. 견본의 ‘현장 도착 3분 · 세 가지’는 시연용 예시이고 교리가 아니다.\n" + SRCNOTE)


# ---------------------------------------------------------------- 15. 크기
@D.add
def sizes(n, N):
    p = "sz"; els = D.chrome(n, N, "체계 ② 크기") + [D.H1(p, "크기는 다섯 단계면 충분하고, 가장 작은 글씨는 24입니다", fs=50)]
    rows = [(96, "표지 제목", 900, 122), (54, "장 제목", 800, 80), (40, "핵심 문장 · 숫자 설명", 800, 64), (30, "본문 · 항목", 500, 52), (24, "출처 · 꼬리표 — 가장 작은 글씨", 600, 44)]
    y = 236
    for k, (fs, role, w, h) in enumerate(rows):
        hot = fs == 24
        els += [T(p, 110, y, 150, h, str(fs), fs=44, color=ORG if hot else NAVY, weight=600, font="mono", valign="middle", lh=1.0, step=1, anim="fade", delay=k * 0.12),
                S(p, 270, y + h - 4, 1540, 2, LINE, shape="rect", radius=0, step=1, anim="wipe", dur=0.5, delay=k * 0.12),
                T(p, 290, y, 930, h, "결과를 바꿉니다", fs=fs, color=NAVY, weight=w, valign="middle", lh=1.0, step=1, anim="rise", dur=0.5, delay=0.05 + k * 0.12),
                T(p, 1230, y, 580, h, role, fs=26, color=ORG if hot else MUT, weight=800 if hot else 600, align="right", valign="middle", lh=1.2, step=1, anim="fade", delay=0.1 + k * 0.12)]
        y += h + 12
    els += [S(p, 110, 672, 838, 196, PALE, radius=16, step=2, anim="rise", dur=0.5),
            T(p, 140, 690, 780, 160, "<b>왜 24인가</b><br>휴대폰을 가로로 눕힌 화면에서 24는 약 9px 로<br>보인다. 그보다 작으면 읽기 어렵다.", fs=28, color=INK, weight=500, lh=1.5, step=2, anim="fade", delay=0.1),
            S(p, 972, 672, 838, 196, PALE, radius=16, step=2, anim="rise", dur=0.5, delay=0.12),
            T(p, 1002, 690, 780, 160, "<b>단계 사이는 넉넉히</b><br>30 과 32 처럼 비슷한 크기를 섞으면 실수로<br>보인다. 한 단계는 눈에 띄게 차이 나게.", fs=28, color=INK, weight=500, lh=1.5, step=2, anim="fade", delay=0.22)]
    els += D.band(p, "작은 글씨로 채우고 싶어지면, 그 내용은 말로 하거나 다음 장으로 넘깁니다", 3)
    return D.slide("sizes", els, D.light_bg(n),
        "[클릭] 1 크기 다섯 단계(왼쪽 숫자 = 1920×1080 기준 글자 크기), 2 까닭 두 가지, 3 결론 띠.\n"
        "[우리 기준] 24 이상 · 휴대폰 가로 화면에서 약 9px 은 저장소 작업 규칙(기기별 시인성 점검)의 값이다. 96 · 54 · 40 · 30 · 24 는 레퍼런스 교안들이 쓰는 크기를 정리한 것이고, 기준 자료의 「모바일 타입 시스템」(58~74 — 굵기 · 크기 스케일까지 지정)과 같은 생각이다.\n"
        "[우리 판단] ‘단계 사이는 넉넉히’는 우리 판단.\n" + SRCNOTE)


# ---------------------------------------------------------------- 16. 자간 · 줄 간격
@D.add
def spacing(n, N):
    p = "sp"; els = D.chrome(n, N, "체계 ③ 자간 · 줄 간격") + [D.H1(p, "큰 제목은 자간을 조금 좁히고, 본문은 줄 사이를 넉넉히 둡니다", fs=48)]
    for k, (lab, ls, lh, c) in enumerate([("그대로 — 자간 0 · 줄 간격 1.2", 0, 1.2, MUT), ("다듬은 것 — 자간 −0.03 · 줄 간격 1.6", -0.03, 1.6, ORG)]):
        x = 110 + k * 862; st = k + 1
        els += [T(p, x, 236, 838, 44, lab, fs=28, color=c, weight=800, lh=1.2, step=st, anim="fade"),
                D.card(p, x, 290, 838, 570, step=st, anim="rise", dur=0.55, stroke=c if k else LINE, sw=3 if k else 2),
                T(p, x + 44, 330, 760, 190, "초기 대응이 피해<br>규모를 정합니다", fs=76, color=NAVY, weight=800, lh=1.2, step=st, anim="fade", delay=0.15, **({"ls": ls} if ls else {})),
                S(p, x + 44, 540, 750, 2, LINE, shape="rect", radius=0, step=st, anim="wipe", dur=0.5, delay=0.2),
                T(p, x + 44, 566, 750, 280, "처음 도착한 대가 상황을 어떻게 읽느냐에 따라<br>뒤따르는 모든 판단이 달라집니다. 그래서 첫 보고는<br>짧고 분명해야 합니다. 본 것, 하는 일, 필요한 것 —<br>이 세 가지만 말합니다.", fs=30, color=INK, weight=500, lh=lh, step=st, anim="fade", delay=0.25)]
    els += D.band(p, "글자가 클수록 사이가 벌어져 보입니다 — 제목만 좁히고 본문 자간은 건드리지 않습니다", 3)
    return D.slide("spacing", els, D.light_bg(n),
        "[클릭] 1 왼쪽(그대로), 2 오른쪽(다듬은 것), 3 결론 띠. 두 판은 글꼴(Pretendard) · 크기 · 글이 같고 제목 자간과 본문 줄 간격만 다르다.\n"
        "[TAESTEP] 자간 = 글상자의 ls(-0.03 = 글자 크기의 3%만큼 좁힘), 줄 간격 = lh. 편집 화면에서는 글상자의 줄 간격 칸.\n"
        "[우리 판단] −0.03 · 1.6 은 우리 교안 기준이다(조판에서 흔히 쓰는 방법이지만 이 숫자를 뒷받침하는 연구를 확인한 것은 아님). 견본 문장은 시연용 예시.\n" + SRCNOTE)


# ---------------------------------------------------------------- 17. 숫자 줄 맞추기
@D.add
def digits(n, N):
    p = "dg"; els = D.chrome(n, N, "체계 ④ 숫자") + [D.H1(p, "세로로 견줄 숫자는 폭이 같은 숫자로 줄을 맞춥니다", fs=50)]
    nums = ["1,111", "8,888", "1,718", "9,090"]
    for k, (lab, f, c, d) in enumerate([("폭이 제각각인 숫자 — Gowun Dodum", "Gowun Dodum", MUT, "1 이 좁아 자릿수가 어긋나 보인다"), ("폭이 같은 숫자 — 고정폭(JetBrains Mono)", "mono", ORG, "천 · 백 · 십 · 일 자리가 위아래로 선다")]):
        x = 110 + k * 862; st = k + 1
        els += [T(p, x, 236, 838, 44, lab, fs=28, color=c, weight=800, lh=1.2, step=st, anim="fade"),
                D.card(p, x, 290, 838, 570, step=st, anim="rise", dur=0.55, stroke=c if k else LINE, sw=3 if k else 2)]
        for j, v in enumerate(nums):
            els += [T(p, x + 60, 316 + j * 110, 300, 100, ["1분기", "2분기", "3분기", "4분기"][j], fs=32, color=MUT, weight=600, valign="middle", lh=1.0, step=st, anim="fade", delay=0.1 + j * 0.08),
                    T(p, x + 330, 316 + j * 110, 440, 100, v, fs=84, color=NAVY, weight=400 if f != "mono" else 600, align="right", valign="middle", lh=1.0, step=st, anim="fade", delay=0.15 + j * 0.08, font=f)]
            if j < 3: els.append(S(p, x + 60, 416 + j * 110, 718, 2, LINE, shape="rect", radius=0, step=st, anim="fade", delay=0.1 + j * 0.08))
        els.append(T(p, x + 60, 770, 718, 60, d, fs=28, color=c, weight=700, valign="middle", lh=1.3, step=st, anim="fade", delay=0.5))
    els += D.band(p, "표 · 시각 · 금액처럼 위아래로 견주는 숫자는 「고정폭」 글꼴로 바꿉니다", 3)
    return D.slide("digits", els, D.light_bg(n),
        "[클릭] 1 왼쪽, 2 오른쪽, 3 결론 띠. 숫자는 글꼴을 견주려고 고른 것이고 실제 통계가 아니다(1 과 8 · 9 · 0 의 폭 차이가 잘 보이는 숫자).\n"
        "[말할 내용] 글꼴에 따라 숫자 1 이 다른 숫자보다 좁다. 한 줄에서는 보기 좋지만 세로로 놓으면 자리가 어긋난다.\n"
        "[TAESTEP] 편집 화면에서 글상자를 고르고 글꼴 = 「고정폭(숫자 · 영문)」.\n[출처] 기준 자료 09 · 42번(코드 · 데이터에는 고정폭 글꼴).\n[우리 판단] 견본으로 Gowun Dodum 을 고른 것은 화면에서 숫자 폭 차이가 보였기 때문이다.\n" + SRCNOTE)


# ---------------------------------------------------------------- 18. 하지 말 것
@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "글꼴 때문에 어설퍼 보이는 네 가지", fs=50)]
    cards = [("한 장에 글꼴 셋 이상", [("현장 도착 3분", "Black Han Sans", 400, 40), ("선착대장이 먼저 하는 일", "Nanum Pen Script", 400, 38), ("상황을 한 문장으로 보고한다", "Noto Serif KR", 700, 28)], "→ 제목 하나 + 본문 하나로"),
             ("손글씨로 본문 쓰기", [("처음 도착한 대가 상황을 어떻게 읽느냐에 따라<br>뒤따르는 모든 판단이 달라집니다. 그래서 첫<br>보고는 짧고 분명해야 합니다.", "Gamja Flower", 400, 28)], "→ 손글씨는 한 줄만, 40 이상"),
             ("가는 굵기로 작은 글씨", [("진입 여부를 정하고 구역을 나눈다. 추가 출동이<br>필요한지 판단한다. 안전 담당을 정한다.", "Noto Sans KR", 300, 24), ("멀리서는 획이 사라집니다", "Noto Sans KR", 300, 24)], "→ 본문은 400 이상, 28 이상"),
             ("제목 글꼴로 긴 글", [("처음 도착한 대가 상황을 어떻게 읽느냐에 따라<br>뒤따르는 모든 판단이 달라집니다. 그래서 첫<br>보고는 짧고 분명해야 합니다.", "Black Han Sans", 400, 28)], "→ 굵은 제목 글꼴은 15자 안쪽")]
    for k, (t, lines, fix) in enumerate(cards):
        x, y = GRID[k]; st = k + 1
        els += [D.card(p, x, y, 838, 306, step=st, anim="rise", dur=0.55),
                T(p, x + 28, y + 22, 44, 44, "✕", fs=28, color=WHITE, weight=900, align="center", valign="middle", fill="#C0392B", radius=22, pad=0, lh=1.0, step=st, anim="pop", delay=0.15),
                T(p, x + 88, y + 22, 720, 44, t, fs=30, color=NAVY, weight=800, valign="middle", lh=1.0, step=st, anim="fade", delay=0.15)]
        yy = y + 80
        for (txt, f, w, fs) in lines:
            lh = 1.5 if "<br>" in txt else 1.25; h = round(fs * lh * (txt.count("<br>") + 1)) + 4
            els.append(T(p, x + 28, yy, 782, h, txt, fs=fs, color=INK, weight=w, lh=lh, valign="middle", step=st, anim="fade", delay=0.2, font=f)); yy += h + 4
        els.append(T(p, x + 28, y + 252, 782, 38, fix, fs=26, color=ORG, weight=800, lh=1.3, step=st, anim="fade", delay=0.3))
    els += D.band(p, "어설퍼 보이는 까닭은 글꼴이 나빠서가 아니라, 제자리가 아닌 데 썼기 때문입니다", 5)
    return D.slide("donts", els, D.light_bg(n),
        "[클릭] 1~4 나쁜 예(카드 안의 글이 그 잘못을 그대로 보여 준다), 5 결론 띠.\n"
        "[주의] 3번 카드의 24 · 굵기 300 글씨는 ‘읽기 어렵다’를 보이려고 일부러 넣은 것이다(우리 기준의 가장 작은 크기 24는 지켰다).\n"
        "[출처] 기준 자료 07번 「대형 헤드라인 전용」, 15번 「포인트 용도로만 아껴 쓰기 — 본문은 다른 글꼴」.\n[우리 판단] 15자 · 40 이상 · 400 이상 같은 숫자는 강의 화면에서의 우리 기준. 견본 문장은 시연용 예시.\n" + SRCNOTE)


# ---------------------------------------------------------------- 19. 상황별 고르기
@D.add
def choose(n, N):
    p = "ch"; els = D.chrome(n, N, "고르는 법") + [D.H1(p, "누가 보는 자료인지 정하면 조합은 따라 나옵니다", fs=50)]
    rows = [("학교장 보고 · 업무보고", "01 · 03", "추진 실적과 향후 계획", "Pretendard", 800, "고딕 하나, 굵기로만", NAVY),
            ("훈련 · 현장지휘 교안", "05 + 13", "경보가 울리면 즉시 탈출", "Black Han Sans", 400, "굵은 제목 + 숫자 글꼴", ORG),
            ("교육생 · 시민 안내", "09 · 12", "실습복과 물을 준비해 주세요", "Jua", 400, "둥근 제목 + 부드러운 고딕", "#33507F"),
            ("기념식 · 표창 · 인용", "21 · 24", "한 사람의 준비가 모두를 지킵니다", "Noto Serif KR", 700, "바탕 제목 — 그 장에서만", "#5B76A3")]
    for k, (who, no, sample, f, w, why, c) in enumerate(rows):
        y = 236 + k * 160; st = k + 1; a = dict(step=st, anim="fade", delay=0.15)
        els += [S(p, 110, y, 470, 140, c, radius=16, step=st, anim="rise", dur=0.5),
                T(p, 134, y, 430, 140, who, fs=34, color=WHITE, weight=800, valign="middle", lh=1.25, **a),
                L(p, 592, y + 70, 64, 0, stroke=c, sw=5, step=st, anim="wipe", dur=0.4, delay=0.2),
                D.card(p, 668, y, 1142, 140, step=st, anim="rise", dur=0.5, delay=0.1),
                T(p, 692, y + 18, 200, 104, no, fs=44, color=c, weight=400, font="Bebas Neue", valign="middle", lh=1.0, **a),
                T(p, 900, y + 14, 890, 70, sample, fs=42, color=NAVY, weight=w, valign="middle", lh=1.1, **dict(a, **F(f))),
                T(p, 900, y + 88, 890, 40, why, fs=26, color=MUT, weight=600, lh=1.2, **a)]
    els += D.band(p, "정하기 어려우면 01번 — 틀리지 않는 선택입니다", 5, y=892)
    return D.slide("choose", els, D.light_bg(n),
        "[클릭] 1~4 상황 → 조합(번호는 이 교안의 조합 번호, 가운데 글은 그 조합의 제목 글꼴), 5 결론 띠.\n"
        "[말할 내용] 글꼴을 먼저 고르지 않는다. 보는 사람과 말투를 먼저 정한다.\n[우리 판단] 이 짝은 우리 판단이다. 기준 자료가 ‘적합한 제품’을 조합마다 적어 둔 방식을 우리 업무(보고 · 교안 · 안내 · 의전)로 바꾼 것.\n" + SRCNOTE)


# ---------------------------------------------------------------- 20. TAESTEP 에 넣는 법
@D.add
def howto(n, N):
    p = "hw"; els = D.chrome(n, N, "TAESTEP 에 넣는 법") + [D.H1(p, "편집 화면에서 고르거나, Claude 에게 조합 번호로 말합니다", fs=50)]
    els += [D.card(p, 110, 236, 760, 632, step=1, anim="rise", dur=0.55),
            T(p, 146, 262, 690, 50, "① 편집 화면에서 직접", fs=34, color=NAVY, weight=800, lh=1.2, step=1, anim="fade", delay=0.1)]
    steps = ["교안을 열고 [편집]으로 들어간다", "바꿀 글상자를 한 번 누른다", "오른쪽 칸의 <b>「글꼴」</b> 목록을 연다", "고딕 · 굵은 제목 · 둥근 제목 · 손글씨 ·<br>바탕 · 숫자 가운데 고른다", "[저장]을 누른다"]
    y = 330
    for k, s in enumerate(steps):
        h = 96 if "<br>" in s else 64
        els += [T(p, 146, y + 6, 52, 52, str(k + 1), fs=28, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=26, pad=0, lh=1.0, step=1, anim="fade", delay=0.15 + k * 0.08),
                T(p, 218, y, 620, h, s, fs=28, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=0.15 + k * 0.08)]
        y += h + 18
    els.append(T(p, 146, 790, 690, 60, "글꼴 목록은 2026. 12. 25. 판부터 늘어났다(23종 추가).", fs=24, color=MUT, weight=600, valign="middle", lh=1.3, step=1, anim="fade", delay=0.6))
    els += [D.card(p, 894, 236, 916, 632, step=2, anim="rise", dur=0.55),
            T(p, 930, 262, 840, 50, "② Claude 에게 말로", fs=34, color=NAVY, weight=800, lh=1.2, step=2, anim="fade", delay=0.1)]
    says = ["레퍼런스 011 의 05번 조합으로 표지 다시 잡아 줘", "3장 제목 글꼴을 Black Han Sans 로 바꿔 줘", "이 교안의 핵심 숫자는 Bebas Neue 로 키워 줘", "안내 장만 09번(주아 + 고운돋움)으로 바꿔 줘", "한 교안에 글꼴이 둘을 넘는지 점검해 줘"]
    for k, s in enumerate(says):
        els.append(D.code(p, 930, 330 + k * 92, 844, 76, s, fs=26, valign="middle", step=2, anim="fade", delay=0.15 + k * 0.08))
    els.append(T(p, 930, 800, 844, 50, "번호로 말하면 제목 · 본문 · 굵기까지 한 번에 정해진다.", fs=24, color=MUT, weight=600, valign="middle", lh=1.3, step=2, anim="fade", delay=0.6))
    els += D.band(p, "조합 번호 하나면 됩니다 — “05번으로”", 3)
    return D.slide("howto", els, D.light_bg(n),
        "[클릭] 1 편집 화면에서, 2 Claude 에게 말로, 3 결론 띠.\n"
        "[사실] 이 교안과 함께 TAESTEP 을 고쳤다(2026-12-25): 글상자의 글꼴 값에 Google Fonts 이름을 쓸 수 있고, 편집 화면 오른쪽 칸의 「글꼴」 목록에 23종(고딕 4 · 부드러운 고딕 2 · 굵은 제목 4 · 둥근 제목 2 · 손글씨 4 · 바탕 4 · 숫자 3)이 더해졌다. 그전에는 기본 · 고정폭 두 가지였다.\n"
        "[확인 범위] 편집 화면의 목록은 코드로 넣고 문법을 확인했다. 관리자 비밀번호가 필요한 화면이라 실제 편집 화면에서 눌러 보지는 못했다 — 처음 쓸 때 안 보이면 알려 달라.\n" + SRCNOTE)


# ---------------------------------------------------------------- 21. 알아 둘 것
@D.add
def caveats(n, N):
    p = "cv2"; els = D.chrome(n, N, "쓰기 전에 알아 둘 세 가지") + [D.H1(p, "웹 글꼴은 인터넷이 있어야 보이고, 파일로는 따라가지 않습니다", fs=50)]
    items = [("인터넷", "발표할 때 인터넷이 필요하다", "01번을 뺀 글꼴은 발표하는 순간<br>Google Fonts 에서 받아 온다.<br>인터넷이 없으면 <b>기본 글꼴로<br>바뀌어</b> 보인다(글은 그대로).", "강의장 인터넷을 모르면 01번"),
             ("파일", "PPT · 한글 문서에는 안 따라간다", "PPT 로 내보내면 기본 글꼴로<br>저장된다. 한글 문서는 여는 PC 에<br><b>깔려 있는 글꼴만</b> 그대로 보인다.", "문서에 쓰려면 PC 에 설치부터"),
             ("라이선스", "24조합의 글꼴은 모두 무료 공개", "이 교안의 글꼴은 전부 <b>SIL OFL</b><br>— 업무 · 교육 자료에 쓸 수 있다.<br>다른 글꼴을 내려받아 쓸 때는<br>그 글꼴의 조건을 따로 확인한다.", "확인일 2026. 12. 25.")]
    for k, (tag, t, d, foot) in enumerate(items):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 600, step=k + 1, anim="rise", dur=0.6),
                D.tag(p, x + 36, 282, 170, tag, fill=ORG if k == 0 else NAVY, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 36, 344, 476, 60, t, fs=34, color=NAVY, weight=800, lh=1.3, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 36, 430, 476, 310, d, fs=30, color=INK, weight=500, lh=1.6, step=k + 1, anim="fade", delay=0.25),
                S(p, x + 36, 760, 468, 2, LINE, shape="rect", radius=0, step=k + 1, anim="fade", delay=0.3),
                T(p, x + 36, 774, 476, 50, foot, fs=26, color=ORG, weight=800, valign="middle", lh=1.2, step=k + 1, anim="fade", delay=0.3)]
    els += D.band(p, "중요한 발표 전에는 그 강의장에서 한 번 열어 글꼴이 나오는지 확인합니다", 4)
    return D.slide("caveats", els, D.light_bg(n),
        "[클릭] 1 인터넷, 2 파일, 3 라이선스, 4 결론 띠.\n"
        "[사실] TAESTEP 은 Pretendard(기본) · JetBrains Mono(고정폭) · 굵은 Noto Serif KR 만 앱에 들어 있고, 나머지는 Google Fonts 에서 받는다(engine.js). PPT 내보내기는 글꼴을 Pretendard 로 적는다(pptx.js). \n"
        "[사실] 라이선스: 이 교안에 쓴 Google Fonts 글꼴 23종은 github.com/google/fonts 의 METADATA 에 license: OFL 로 적혀 있다(2026-12-25 확인). Pretendard 는 저장소 LICENSE 가 SIL OFL.\n"
        "[확인 필요] 학교 강의장 · 업무망에서 fonts.googleapis.com · fonts.gstatic.com 이 열리는지는 확인하지 못했다. 한 번 열어 본 기기는 받아 둔 글꼴을 다시 쓸 수 있지만 보장되지는 않는다.\n"
        "[일반 사실] 한글(HWP · HWPX) 문서는 글꼴을 파일에 담지 않는 것이 기본이라, 여는 PC 에 그 글꼴이 없으면 다른 글꼴로 바뀌어 보인다.\n" + SRCNOTE)


# ---------------------------------------------------------------- 22. 출처
@D.add
def sources(n, N):
    p = "src"; els = D.chrome(n, N, "출처 · 확인 범위", dark=True) + [D.H1(p, "원문으로 확인한 것과 우리 판단을 나눠 적습니다", fs=50, color=WHITE)]
    rows = [("기준 자료", "디자인스킨 허브 「폰트 페어링 74」 — design.duonhub.kr/fonts.html<br>74조합의 이름 · 글꼴 · 노트 · 묶음 구성(20 · 8 · 29 · 17)", "원문 확인"),
            ("글꼴 정보", "Google Fonts 저장소 — github.com/google/fonts 의 METADATA<br>글꼴 23종의 라이선스(OFL) · 굵기 · 한글 지원 여부", "원문 확인"),
            ("Pretendard", "github.com/orioncactus/pretendard 의 LICENSE — SIL OFL", "원문 확인"),
            ("우리 판단", "조합 24의 이름 · 쓰는 곳 · 크기 다섯 단계 · 굵기 세 단계 ·<br>자간 −0.03 · 줄 간격 1.6 · ‘글꼴은 둘까지’", "연구 아님"),
            ("확인 못 한 것", "강의장 · 업무망에서 웹 글꼴이 열리는지 · 실제 휴대폰 · 아이폰 화면 ·<br>편집 화면의 글꼴 목록을 실제로 눌러 보는 것", "확인 필요")]
    for k, (t, d, st) in enumerate(rows):
        y = 236 + k * 128; hot = k >= 3
        els += [S(p, 110, y, 1700, 112, "#12294C", radius=14, stroke="#2D4672", sw=2, anim="rise", dur=0.5, delay=k * 0.1),
                T(p, 140, y, 260, 112, t, fs=30, color="#FFB37A" if hot else WHITE, weight=800, valign="middle", lh=1.2, anim="fade", delay=0.1 + k * 0.1),
                T(p, 410, y, 1130, 112, d, fs=26, color="#DDE5F2", weight=500, valign="middle", lh=1.4, anim="fade", delay=0.1 + k * 0.1),
                T(p, 1560, y + 34, 220, 44, st, fs=24, color=WHITE, weight=800, align="center", valign="middle", fill=ORG if hot else "#33507F", radius=22, pad=0, lh=1.0, anim="fade", delay=0.15 + k * 0.1)]
    els += D.band(p, "견본 문장과 숫자는 글꼴을 견주려고 넣은 예시입니다 — 교안에 옮길 때는 내용을 따로 확인합니다", 1, y=892)
    return D.slide("sources", els, D.dark_bg(),
        "[클릭] 1 결론 띠.\n[기록] docs/reference-deck-log.md 011 회차. 생성기 tools/ref-daily/r011_fonts.py.\n"
        "[기준 자료에 없는데 더한 것] 한글 조합 24 · 강의 화면 기준 · 굵기 · 크기 · 자간 · 숫자 체계 · 같은 장 글꼴 바꾸기 시연 · 하지 말 것 · 상황별 고르기 · TAESTEP 편집 화면의 글꼴 목록.\n"
        "[기준 자료에 있는데 뺀 것] 영문 전용 조합 대부분 · 다른 언어 조합 · Tailwind / CSS 설치 코드(웹 개발용).\n" + SRCNOTE, tr="fade")


if __name__ == "__main__":
    D.save()
    path = os.path.join(ROOT, "taestep", "decks", TITLE + ".json")
    d = json.load(open(path, encoding="utf-8")); d["fonts"] = FONTS
    json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("fonts", len(FONTS))
