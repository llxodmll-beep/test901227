#!/usr/bin/env python3
# 레퍼런스 035 · 영상 목록형 화면 — 2026-12-27 (사용자 요청: 첨부한 design.md 를 레퍼런스로 · 갈래 C 화면 디자인)
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("035", "레퍼런스 035 · 영상 목록형 화면 — 썸네일이 주인공, UI는 투명하게",
         "영상 사이트 홈 화면 실측값을 교육 안내 · 자료실 · 대시보드에 옮기는 법", "레퍼런스 035 · 영상 목록형 화면")
T, S = D.T, D.S
IK = "#0F0F0F"; G2 = "#606060"; SF = "#F2F2F2"; RD = "#E1002D"; NV = "#1F2A44"; BD = "#D3D3D3"
SOFT = "#C9D3E3"; AMB = "#FFB37A"; DK = "#12294C"; RED = "#C0392B"
P1 = "media/drone-command-day.jpg"; P2 = "media/iso/act2-pump.jpg"; P3 = "media/iso/act2-rescue.jpg"
P4 = "media/drone-fire-wide.jpg"; P5 = "media/iso/act2-radio.jpg"; P6 = "media/drone-v5.jpg"
SRC = ("[원본] 사용자가 준 design.md — youtube.com 홈(피드) 화면을 라이트 모드 · 창 너비 1150px · 한국어 환경에서 2026-12-17 에 캡처하고 "
       "브라우저에서 글자 크기 · 색 · 모서리 · 간격을 잰 문서. 숫자는 그 문서 그대로 옮겼다(웹 검색으로 다시 재지 않음). "
       "원본의 로고 · 워드마크 · 아이콘 · 브랜드 색 조합은 옮기지 않았다 — 화면 견본은 직접 그렸고 그림은 TAESTEP 그림이다. "
       "같은 내용의 화면 레퍼런스(디자인 시스템 형식)가 claude.ai 아티팩트 「영상 목록형 화면 디자인 레퍼런스」로 따로 있다.")


def pill(p, x, y, w, t, fill, color, h=80, fs=28, **kw):
    """단추 · 칩 견본 — 2배 크기(높이 40 → 80)"""
    return T(p, x, y, w, h, t, fs=fs, color=color, weight=500, align="center", valign="middle", fill=fill, radius=h // 2, pad=0, lh=1.0, **kw)


def chip(p, x, y, w, t, on=False, h=64, fs=28, **kw):
    """필터 칩 견본 — 2배 크기(높이 32 → 64, 모서리 8 → 16)"""
    return T(p, x, y, w, h, t, fs=fs, color="#F1F1F1" if on else IK, weight=500, align="center", valign="middle", fill=IK if on else SF, radius=round(h / 4), pad=0, lh=1.0, **kw)


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 170, 860, 44, "레퍼런스 · 035 · 2026. 12. 27.", fs=26, color=AMB, weight=700, anim="fade", dur=0.5),
           T(p, 110, 236, 860, 260, "영상 목록형<br>화면", fs=108, color=WHITE, weight=900, lh=1.14, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 530, 820, 110, "썸네일이 주인공이고,<br>화면의 틀은 투명하게 둡니다", fs=36, color=SOFT, weight=500, lh=1.5, anim="fade", delay=0.5),
           T(p, 110, 960, 860, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color=SOFT, weight=600, anim="fade", delay=0.8)]
    # 오른쪽: 칩 한 줄 + 16:9 카드 3열 × 2줄(도형으로 그린 견본)
    x0 = 1010
    for k, (w, on) in enumerate([(92, 1), (110, 0), (140, 0), (110, 0), (150, 0)]):
        x = x0 + sum(v for v, _ in [(92, 1), (110, 0), (140, 0), (110, 0), (150, 0)][:k]) + k * 20
        els.append(S(p, x, 236, w, 48, WHITE if on else "#24365A", radius=12, anim="fade", delay=0.3 + k * 0.05))
    pics = [P1, P2, P3, P4, P5, P6]
    for k, src in enumerate(pics):
        r, q = divmod(k, 3); x = x0 + q * 284; y = 320 + r * 300
        els += [D.I(p, x, y, 256, 144, src, radius=14, anim="zoom", dur=0.8, delay=0.35 + k * 0.08),
                S(p, x, y + 164, 220, 18, "#C9D3E3", radius=9, anim="fade", delay=0.5 + k * 0.08),
                S(p, x, y + 194, 150, 18, "#3A4E74", radius=9, anim="fade", delay=0.5 + k * 0.08)]
    return D.slide("cover", els, {"fill": "#0B1B33"},
        "[표지] 갈래 C(화면 디자인). 사용자가 준 화면 실측 문서(design.md)를 교안으로 옮긴 회차 — 웹 검색으로 찾은 자료가 아니다.\n[그림] 오른쪽 카드 그림은 TAESTEP 그림(드론 · 미니어처). 칩 · 제목 줄은 도형.\n" + SRC, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 · 영상 사이트 홈 화면 실측(1150px · 2026-12-17)") + [D.H1(p, "색은 넷, 선 대신 면, 규격은 두 단계입니다")]
    it = [("1", "색은 3 + 1", "흰 바탕 · 거의 검정 글자 · 회색<br>보조 글자로 화면을 처리하고,<br>빨강 하나는 <b>지금 봐야 할 것</b>에만."),
          ("2", "선 대신 면", "테두리를 긋지 않고<br><b>5% 회색 면과 여백</b>으로 나눈다.<br>모서리는 모두 둥글게."),
          ("3", "규격은 두 단계", "높이는 <b>32px · 40px</b> 두 가지.<br>글자는 14 · 16 · 20px,<br>위계는 굵기와 색으로.")]
    for k, (no, t, d) in enumerate(it):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 590, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 290, 120, 130, no, fs=110, color=ORG if k == 1 else NAVY, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 450, 480, 60, t, fs=40, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 540, 480, 240, d, fs=30, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "썸네일이 주인공이고, 화면의 틀은 눈에 띄지 않게 둡니다", 4)
    return D.slide("summary", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 카드, 4 결론 띠.\n[말할 내용] 영상 목록 화면은 그림(썸네일)이 저마다 색이 많다. 그래서 틀은 흰색 · 먹색 · 회색으로 물러나 있고, 빨강은 알림 숫자 · 라이브 배지처럼 꼭 봐야 할 곳에만 있다.\n"
        "[원문] 「흰 배경 + 거의 검정(#0F0F0F) 글자 + 회색 보조 글자, 이 세 가지로 화면 95%를 처리함」 「테두리 선을 거의 쓰지 않고 5% 검정 반투명 배경과 둥근 모서리로 영역을 구분함」 「크기는 32px / 40px 두 단계로 통일」.\n" + SRC)


@D.add
def colors(n, N):
    p = "co"; els = D.chrome(n, N, "색 · 3 + 1") + [D.H1(p, "색은 넷이면 충분합니다 — 흰색 · 먹색 · 회색 + 빨강 하나")]
    sw = [("배경", "#FFFFFF", WHITE, "페이지 전체 바탕"), ("본문 글자", "#0F0F0F", IK, "제목 · 메뉴 · 단추 글자<br>순수 검정보다 덜 피로"),
          ("보조 글자", "#606060", G2, "채널명 · 조회수 · 날짜<br>교육자료: 교관 · 기수"), ("강조 하나", "#E1002D", RD, "알림 숫자 · 라이브 배지<br>교육자료: 긴급 · 필수")]
    for k, (name, hx, c, use) in enumerate(sw):
        x = 110 + k * 432
        els += [D.card(p, x, 240, 400, 420, step=1, anim="rise", dur=0.5, delay=k * 0.1),
                S(p, x + 24, 264, 352, 160, c, radius=12, stroke=LINE if c == WHITE else None, sw=2 if c == WHITE else 0, step=1, anim="fade", delay=0.1 + k * 0.1),
                T(p, x + 28, 444, 350, 48, name, fs=32, color=ORG if k == 3 else NAVY, weight=800, lh=1.2, step=1, anim="fade", delay=0.15 + k * 0.1),
                T(p, x + 28, 496, 350, 40, hx, fs=26, color=MUT, weight=700, font="mono", lh=1.3, step=1, anim="fade", delay=0.15 + k * 0.1),
                T(p, x + 28, 548, 350, 96, use, fs=25, color=INK, weight=500, lh=1.45, step=1, anim="fade", delay=0.2 + k * 0.1)]
    els += [T(p, 110, 690, 1700, 44, "화면 전체 넓이를 막대 하나로 놓으면 — 빨강이 차지하는 넓이는 1% 미만", fs=28, color=NAVY, weight=700, lh=1.3, step=2, anim="fade"),
            S(p, 110, 752, 1700, 64, PALE, radius=12, stroke=LINE, sw=2, step=2, anim="wipe", dur=0.8),
            S(p, 1790, 752, 14, 64, RD, radius=4, step=2, anim="fade", delay=0.8),
            T(p, 1430, 830, 380, 40, "빨강 ≈ 이만큼", fs=26, color=RD, weight=800, align="right", lh=1.3, step=2, anim="fade", delay=0.9)]
    els += D.band(p, "강조색이 하나뿐이라, 빨강이 보이면 바로 그곳을 봅니다", 3)
    return D.slide("colors", els, D.light_bg(n),
        "[클릭] 1 색 네 칸, 2 넓이 막대, 3 결론 띠.\n[원문] 배경 #FFFFFF, 본문 #0F0F0F, 보조 #606060, 강조 #E1002D(알림 숫자 · 라이브 배지 90% · 로고). 「화면에서 빨강이 차지하는 면적은 1% 미만」.\n"
        "[그림] 막대의 빨강 조각은 1700px 의 약 0.8%(14px) — ‘1% 미만’을 보이려고 그린 것이지 잰 비율이 아니다. 흰색 · 먹색 · 회색 사이의 비율은 원문에 없어 나누지 않았다.\n"
        "[대비 · 우리 계산] #606060 은 흰 바탕에서 약 6.3 : 1, #0F0F0F 는 약 19 : 1 — 둘 다 본문 글자 기준(4.5 : 1)을 넘는다.\n" + SRC)


@D.add
def priority(n, N):
    p = "pr"; els = D.chrome(n, N, "단추 · 명암으로 순서 매기기  (견본은 실제 크기의 2배)") + [D.H1(p, "가장 중요한 단추 하나만 진하게, 나머지는 옅은 회색 면입니다")]
    for x, st, head, btns, cap in [(110, 1, "원본 화면", [("자세히 알아보기", IK, "#F1F1F1", 300), ("시청", SF, IK, 150), ("+ 만들기", SF, IK, 190)], "주요 = 먹색 반전 · 보조 = 5% 회색 면 · 테두리 없음"),
                                   (990, 2, "교육자료로 바꾸면", [("수강 신청하기", NV, WHITE, 270), ("안내문 보기", SF, IK, 230), ("문의", SF, IK, 130)], "주요 단추만 기관 남색 #1F2A44 — 빨강은 쓰지 않음")]:
        els += [D.card(p, x, 240, 820, 420, step=st, anim="rise", dur=0.5),
                T(p, x + 40, 270, 740, 48, head, fs=32, color=ORG if st == 2 else NAVY, weight=800, lh=1.2, step=st, anim="fade", delay=0.1)]
        bx = x + 40
        for k, (t, f, c, w) in enumerate(btns):
            els.append(pill(p, bx, 370, w, t, f, c, step=st, anim="zoom", dur=0.45, delay=0.2 + k * 0.12)); bx += w + 24
        els.append(T(p, x + 40, 500, 740, 130, cap, fs=27, color=INK, weight=600, lh=1.5, step=st, anim="fade", delay=0.5))
    els += [T(p, 110, 700, 1700, 150, "규격 — 높이 <b>40px</b> · 좌우 여백 16px · 모서리 20px(높이의 절반 → 알약 모양) · 글자 14px 굵기 500<br>주요 단추는 <b>한 화면에 하나.</b> 둘이 진해지는 순간 순서가 사라집니다.", fs=29, color=INK, weight=500, lh=1.6, step=3, anim="fade")]
    els += D.band(p, "색이 아니라 명암으로 무엇을 먼저 누를지 알려 줍니다", 4)
    return D.slide("priority", els, D.light_bg(n),
        "[클릭] 1 원본, 2 교육자료 치환, 3 규격, 4 결론 띠.\n[원문] 주요 단추: 높이 40 · 좌우 16 · 모서리 20 · 14px/500 · 검정 면 + #F1F1F1 글자(‘자세히 알아보기’). 보조 단추: 5% 회색 면 + 검정 글자(‘시청’ · ‘+ 만들기’). 치환 예: 남색 #1F2A44 반전 단추 = ‘신청하기’.\n"
        "[견본] 화면에는 2배 크기(높이 80px)로 그렸다 — 실제 웹페이지에서는 40px.\n[우리 판단] ‘한 화면에 하나’ · 결론 띠.\n" + SRC)


@D.add
def surface(n, N):
    p = "sf"; els = D.chrome(n, N, "구역 나누기 · 선 대신 면") + [D.H1(p, "테두리를 긋지 말고, 옅은 면과 여백으로 나눕니다")]
    for x, st, bad in [(110, 1, True), (990, 2, False)]:
        els += [D.card(p, x, 240, 820, 600, step=st, anim="rise", dur=0.5, **({} if bad else dict(stroke=ORG, sw=3))),
                T(p, x + 40, 266, 740, 48, "선으로 나눈 화면" if bad else "면과 여백으로 나눈 화면", fs=32, color=RED if bad else ORG, weight=800, lh=1.2, step=st, anim="fade", delay=0.1)]
        cx = x + 40
        for k, (t, w) in enumerate([("전체", 104), ("드론", 104), ("XVR", 104), ("심폐소생술", 186)]):
            if bad: els += [S(p, cx, 340, w, 56, WHITE, radius=4, stroke="#7A8699", sw=2, step=st, anim="fade", delay=0.15 + k * 0.05),
                            T(p, cx, 340, w, 56, t, fs=26, color=IK, weight=500, align="center", valign="middle", pad=0, lh=1.0, step=st, anim="fade", delay=0.15 + k * 0.05)]
            else: els.append(chip(p, cx, 340, w, t, on=k == 0, h=56, fs=26, step=st, anim="fade", delay=0.15 + k * 0.05))
            cx += w + (12 if bad else 20)
        for k, src in enumerate([P1, P3]):
            tx = x + 40 + k * 380
            if bad:
                els += [S(p, tx, 428, 360, 330, WHITE, radius=0, stroke="#7A8699", sw=2, step=st, anim="fade", delay=0.3 + k * 0.1),
                        D.I(p, tx + 12, 440, 336, 189, src, radius=0, step=st, anim="fade", delay=0.35 + k * 0.1),
                        S(p, tx + 12, 641, 336, 2, "#7A8699", shape="rect", radius=0, step=st, anim="fade", delay=0.4),
                        S(p, tx + 12, 664, 280, 20, "#5A6478", radius=4, step=st, anim="fade", delay=0.45), S(p, tx + 12, 700, 200, 20, "#B0B8C6", radius=4, step=st, anim="fade", delay=0.45)]
            else:
                els += [D.I(p, tx, 436, 360, 203, src, radius=16, step=st, anim="zoom", dur=0.6, delay=0.35 + k * 0.1),
                        S(p, tx, 664, 290, 20, IK, radius=10, step=st, anim="fade", delay=0.45), S(p, tx, 700, 200, 20, "#C4C4C4", radius=10, step=st, anim="fade", delay=0.45)]
        els.append(T(p, x + 40, 770, 740, 50, "× 칸마다 선 — 눈이 쉴 곳이 없다" if bad else "○ 칩은 5% 회색 면, 카드 사이는 16px 여백", fs=27, color=RED if bad else NAVY, weight=700, lh=1.3, step=st, anim="fade", delay=0.6))
    els += D.band(p, "원본에서 테두리를 쓰는 곳은 검색창 하나뿐입니다", 3)
    return D.slide("surface", els, D.light_bg(n),
        "[클릭] 1 선으로 나눈 화면, 2 면과 여백으로 나눈 화면, 3 결론 띠.\n[원문] 「테두리 선을 거의 쓰지 않고, 5% 검정 반투명 배경과 둥근 모서리로 영역을 구분함」 「보조 행동(Secondary)은 5% 회색 면. 테두리 없음」. 테두리는 검색창 · 검색 단추(#D3D3D3)에만 잰 값이 있다.\n"
        "[견본] 왼쪽은 견주려고 일부러 선을 그은 화면(우리가 그림). 오른쪽 칩 높이는 2배보다 작게(56px) 줄여 그렸다.\n" + SRC)


@D.add
def typo(n, N):
    p = "ty"; els = D.chrome(n, N, "글자 · 크기보다 굵기  (견본은 실제 크기의 2배)") + [D.H1(p, "글자 크기는 조금만 키우고, 위계는 굵기와 색으로 만듭니다")]
    rows = [("구역 제목", "20px · 600", "추천 교육 영상", 40, 600, IK, None),
            ("카드 제목", "16px · 500", "드론 활용 현장지휘 — 화재 초기 상황 판단", 32, 500, IK, None),
            ("칩 · 단추", "14px · 500", "전체 · 드론 · XVR · 심폐소생술", 28, 500, IK, None),
            ("보조 정보", "14px · 400 · 회색", "교관 김OO · 조회 1.2천회 · 7일 전", 28, 400, G2, None),
            ("배지", "12px · 500 · 흰색", "18:26", 24, 500, WHITE, "#3D3D3D")]
    for k, (name, spec, smp, fs, w, c, fill) in enumerate(rows):
        y = 246 + k * 124; st = k + 1
        els += [D.card(p, 110, y, 1700, 108, step=st, anim="rise", dur=0.45),
                T(p, 140, y, 230, 108, name, fs=28, color=NAVY, weight=800, valign="middle", lh=1.2, step=st, anim="fade", delay=0.1),
                T(p, 380, y, 300, 108, spec, fs=26, color=MUT, weight=700, valign="middle", lh=1.2, step=st, anim="fade", delay=0.1)]
        if fill: els.append(T(p, 700, y + 30, 96, 48, smp, fs=fs, color=c, weight=w, align="center", valign="middle", fill=fill, radius=8, pad=0, lh=1.0, step=st, anim="fade", delay=0.2))
        else: els.append(T(p, 700, y, 1080, 108, smp, fs=fs, color=c, weight=w, valign="middle", lh=1.2, step=st, anim="fade", delay=0.2))
    els += D.band(p, "14 → 16 → 20, 크기는 조금씩 — 큰 글자를 남발하지 않습니다", 6)
    return D.slide("typo", els, D.light_bg(n),
        "[클릭] 1~5 단계 한 줄씩, 6 결론 띠.\n[원문] 구역 제목 20/28px · 600, 카드 제목 16/22px · 500(최대 2줄), 칩 · 단추 14/20px · 500, 메타 14/20px · 400 · #606060, 배지 12px · 500 · 흰색, 사이드 메뉴 라벨 10/16px · 400, 검색 입력 16/22px · 400. 글꼴은 Roboto · Arial(한글은 시스템 고딕) — 한글 자료에는 Pretendard 또는 Noto Sans KR 권장.\n"
        "[견본] 2배로 그렸다(20 → 40px). 배지 받침은 원문의 ‘검정 60%’를 흰 바탕 위에 놓은 색(#3D3D3D 근사).\n[조심] 10px 사이드 메뉴 라벨은 너무 작아 교육자료에는 12px 이상, 발표 화면은 우리 규칙대로 24 이상.\n" + SRC)


@D.add
def spacing(n, N):
    p = "sp"; els = D.chrome(n, N, "간격 · 높이 · 모서리  (견본은 실제 크기의 2배)") + [D.H1(p, "간격은 4의 배수, 높이는 32 · 40, 모서리는 넷입니다")]
    cols = [(110, "간격 — 4의 배수"), (690, "높이 — 두 단계(+ 머리줄)"), (1270, "모서리")]
    for k, (x, t) in enumerate(cols):
        els += [D.card(p, x, 240, 540, 620, step=k + 1, anim="rise", dur=0.5),
                T(p, x + 32, 264, 480, 48, t, fs=30, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.1)]
    for j, v in enumerate([4, 8, 12, 16, 24, 40]):
        y = 340 + j * 80; hot = v in (12, 16)
        els += [T(p, 142, y, 110, 56, "%dpx" % v, fs=28, color=ORG if hot else INK, weight=800, valign="middle", lh=1.0, step=1, anim="fade", delay=0.15 + j * 0.06),
                S(p, 262, y + 12, v * 2, 32, ORG if hot else "#9AA6BB", radius=4, step=1, anim="wipe", dur=0.4, delay=0.2 + j * 0.06)]
    els.append(T(p, 142, 820, 480, 36, "주황 = 가장 많이 쓰는 값", fs=24, color=ORG, weight=700, lh=1.3, step=1, anim="fade", delay=0.6))
    for j, (v, t) in enumerate([(32, "칩 · 위 아바타"), (40, "검색창 · 단추"), (56, "머리줄")]):
        y = [340, 444, 568][j]
        els += [S(p, 722, y, 150, v * 2, "#9AA6BB" if j == 2 else (ORG if j == 1 else NAVY), radius=8 if j == 2 else v, step=2, anim="rise", dur=0.4, delay=0.15 + j * 0.1),
                T(p, 896, y, 340, v * 2, "<b>%dpx</b><br>%s" % (v, t), fs=26, color=INK, weight=500, valign="middle", lh=1.35, step=2, anim="fade", delay=0.2 + j * 0.1)]
    els.append(T(p, 722, 800, 500, 40, "36px 카드 아바타는 원형", fs=24, color=MUT, weight=600, lh=1.3, step=2, anim="fade", delay=0.5))
    for j, (v, t) in enumerate([(4, "배지"), (8, "칩"), (12, "썸네일"), (20, "단추")]):
        r, q = divmod(j, 2); x = 1302 + q * 250; y = 330 + r * 250
        els += [S(p, x, y, 120, 120, ORG if v == 12 else NAVY, radius=v * 2, step=3, anim="zoom", dur=0.45, delay=0.15 + j * 0.08),
                T(p, x, y + 136, 230, 80, "<b>%dpx</b> %s" % (v, t), fs=26, color=ORG if v == 12 else INK, weight=500, lh=1.3, step=3, anim="fade", delay=0.2 + j * 0.08)]
    els += D.band(p, "쓰는 숫자를 줄이면 화면이 저절로 가지런해집니다", 4)
    return D.slide("spacing", els, D.light_bg(n),
        "[클릭] 1 간격, 2 높이, 3 모서리, 4 결론 띠.\n[원문] 간격 4 · 8 · 12 · 16 · 24 · 40, 가장 많이 쓰는 값 16px(좌우 여백 · 카드 사이) · 12px(썸네일과 글자 사이 · 칩 안쪽). 높이 32(칩 · 위 아바타) · 36(카드 아바타) · 40(검색창 · 단추 · 마이크) · 56(머리줄). 모서리 4(배지) · 8(칩) · 12(썸네일, 가장 눈에 띄는 기준값) · 20(단추, 높이의 절반) · 40/50%(검색창 끝 · 원형).\n"
        "[견본] 막대 · 상자 · 모서리를 모두 2배로 그렸다.\n" + SRC)


@D.add
def anatomy(n, N):
    p = "an"; els = D.chrome(n, N, "카드 해부도  (견본은 실제 크기의 약 1.6배)") + [D.H1(p, "카드는 그림 → 12px → 아바타 · 제목 두 줄 · 더보기 순입니다")]
    x, y, w = 230, 250, 525; th = 295
    els += [D.I(p, x, y, w, th, P1, radius=19, step=1, anim="zoom", dur=0.6),
            T(p, x + w - 98, y + th - 48, 86, 36, "18:26", fs=24, color=WHITE, weight=500, align="center", valign="middle", fill="rgba(0,0,0,0.6)", radius=6, pad=0, lh=1.0, step=1, anim="fade", delay=0.3),
            S(p, x + 58, y + th, 4, 19, ORG, shape="rect", radius=0, step=1, anim="fade", delay=0.4),
            S(p, x, y + th + 19, 58, 58, NV, shape="ellipse", radius=29, step=2, anim="zoom", dur=0.4),
            T(p, x, y + th + 19, 58, 58, "김", fs=24, color=WHITE, weight=700, align="center", valign="middle", lh=1.0, step=2, anim="fade", delay=0.1),
            T(p, x + 77, y + th + 15, 390, 76, "현장지휘관의 두 번째 눈 — 드론으로 화재 초기…", fs=26, color=IK, weight=500, lh=1.4, step=2, anim="fade", delay=0.15),
            T(p, x + 77, y + th + 96, 390, 72, "지휘역량팀<br>조회 1.2천회 · 7일 전", fs=24, color=G2, weight=400, lh=1.45, step=2, anim="fade", delay=0.2),
            T(p, x + w - 30, y + th + 19, 30, 58, "⋮", fs=34, color=IK, weight=800, align="center", valign="middle", lh=1.0, step=2, anim="fade", delay=0.25)]
    marks = [(1, x - 70, y + 20, 1), (2, x + w + 20, y + th - 50, 1), (3, x - 70, y + th - 18, 1), (4, x - 70, y + th + 38, 2), (5, x - 70, y + th + 92, 2), (6, x - 70, y + th + 152, 2), (7, x + w + 20, y + th + 28, 2)]
    for no, mx, my, st in marks:
        els.append(T(p, mx, my, 48, 48, str(no), fs=26, color=WHITE, weight=800, align="center", valign="middle", fill=ORG, radius=24, pad=0, lh=1.0, step=st, anim="zoom", dur=0.35, delay=0.1 * no))
    items = [("썸네일 16 : 9 · 모서리 12px", 1), ("길이 배지 — 검정 60% 받침 · 흰 글자 12px", 1), ("그림과 글 사이 12px", 1),
             ("아바타 36px 원형", 2), ("제목 16px · 최대 2줄, 넘치면 …", 2), ("채널 · 조회수 · 날짜 14px 회색", 2), ("⋮ 는 오른쪽 위 고정 · 제목은 24px 비움", 2)]
    for k, (t, st) in enumerate(items):
        yy = 246 + k * 88; hot = k == 4
        els += [T(p, 900, yy, 48, 48, str(k + 1), fs=26, color=WHITE, weight=800, align="center", valign="middle", fill=ORG, radius=24, pad=0, lh=1.0, step=st, anim="fade", delay=0.1 + k * 0.06),
                T(p, 970, yy - 10, 840, 68, t, fs=29, color=NAVY if hot else INK, weight=800 if hot else 600, valign="middle", lh=1.25, step=st, anim="fade", delay=0.12 + k * 0.06)]
    els += D.band(p, "제목을 두 줄에서 자르면, 카드 높이가 들쭉날쭉하지 않습니다", 3)
    return D.slide("anatomy", els, D.light_bg(n),
        "[클릭] 1 그림 쪽(①~③), 2 글 쪽(④~⑦), 3 결론 띠.\n[원문] 카드 구성(위 → 아래): 썸네일 → 12px → [아바타 36px | 제목 2줄 + 메타 1~2줄 | ⋮ 더보기]. 썸네일 328×184 · 모서리 12px, 시간 배지 높이 20 · 좌우 4px · 모서리 4 · 검정 60%, 더보기는 ‘글자 영역과 겹치지 않도록 제목 오른쪽 24px 비움’.\n"
        "[견본] 약 1.6배(카드 폭 525px). 글자는 발표 화면 최소 24 를 지키려고 메타를 24px 로 그렸다(1.6배면 22px). 그림은 TAESTEP 드론 그림, 제목 · 교관은 가상.\n" + SRC)


@D.add
def layout(n, N):
    p = "lo"; els = D.chrome(n, N, "홈 화면 배치 · 1150px 창 실측 (실제 크기로 그림)") + [D.H1(p, "머리줄 56 · 왼쪽 메뉴 72 · 카드 3열로 짭니다")]
    X, Y = 110, 236; W, H = 1150, 640
    els.append(S(p, X, Y, W, H, WHITE, radius=14, stroke=LINE, sw=2))
    # 머리줄 56
    els += [S(p, X + 16, Y + 16, 24, 24, IK, radius=4), S(p, X + 56, Y + 18, 90, 20, NV, radius=6),
            S(p, X + 330, Y + 8, 440, 40, WHITE, radius=20, stroke=BD, sw=1), S(p, X + 770, Y + 8, 64, 40, "#F8F8F8", radius=20, stroke=BD, sw=1),
            S(p, X + 850, Y + 8, 40, 40, SF, shape="ellipse", radius=20), S(p, X + 960, Y + 8, 96, 40, SF, radius=20), S(p, X + 1070, Y + 12, 32, 32, NV, shape="ellipse", radius=16)]
    # 왼쪽 메뉴 72
    for k in range(4):
        els += [S(p, X + 4, Y + 60 + k * 76, 64, 64, SF if k == 0 else WHITE, radius=10), S(p, X + 24, Y + 72 + k * 76, 24, 24, IK, radius=6), S(p, X + 22, Y + 104 + k * 76, 28, 8, "#9A9A9A", radius=4)]
    # 칩 줄 32 (콘텐츠 시작 96)
    cx = X + 96
    for k, w in enumerate([56, 64, 112, 104, 84, 64, 104]):
        els.append(S(p, cx, Y + 68, w, 32, IK if k == 0 else SF, radius=8)); cx += w + 12
    # 카드 328 × 3열 · 간격 16
    pics = [P1, P2, P3, P4, P5, P6]
    for k in range(6):
        r, q = divmod(k, 3); cx = X + 96 + q * 344; cy = Y + 124 + r * 268
        h = 184 if r == 0 else min(184, Y + H - 12 - cy)
        els.append(D.I(p, cx, cy, 328, h, pics[k], radius=12))
        if r == 0:
            els += [S(p, cx, cy + 196, 36, 36, NV, shape="ellipse", radius=18), S(p, cx + 48, cy + 198, 240, 14, IK, radius=7),
                    S(p, cx + 48, cy + 220, 180, 14, IK, radius=7), S(p, cx + 48, cy + 244, 120, 12, "#B5B5B5", radius=6)]
    # 실측 표시 — 주황 테두리
    outl = [(X, Y, W, 56), (X, Y + 56, 72, H - 56), (X + 96, Y + 68, 1040, 32), (X + 96, Y + 124, 328, 260)]
    for k, (ox, oy, ow, oh) in enumerate(outl):
        els.append(S(p, ox, oy, ow, oh, "transparent", radius=10, stroke=ORG, sw=4, step=k + 1, anim="fade", dur=0.4))
    spec = [("머리줄", "높이 56 · 좌우 여백 16"), ("왼쪽 메뉴", "폭 72 · 항목 높이 76"), ("칩 줄", "높이 32 · 콘텐츠는 왼쪽에서 96"), ("카드", "폭 328 × 3열 · 간격 16")]
    for k, (a, b) in enumerate(spec):
        y = 236 + k * 150
        els += [T(p, 1300, y, 48, 48, str(k + 1), fs=26, color=WHITE, weight=800, align="center", valign="middle", fill=ORG, radius=24, pad=0, lh=1.0, step=k + 1, anim="zoom", dur=0.35),
                T(p, 1366, y - 4, 444, 48, a, fs=30, color=NAVY, weight=800, lh=1.3, step=k + 1, anim="fade", delay=0.1),
                T(p, 1366, y + 48, 444, 80, b, fs=27, color=INK, weight=500, lh=1.4, step=k + 1, anim="fade", delay=0.15)]
    els.append(T(p, 1300, 836, 510, 40, "넓은 화면은 4~6열로 늘어남", fs=24, color=MUT, weight=600, lh=1.3, step=4, anim="fade", delay=0.3))
    els += D.band(p, "왼쪽 화면은 1920 발표 화면에서 원본과 같은 픽셀 크기입니다", 5)
    return D.slide("layout", els, D.light_bg(n),
        "[클릭] 1 머리줄, 2 왼쪽 메뉴, 3 칩 줄, 4 카드, 5 결론 띠.\n[원문] 1150px 창: 머리줄 56px(좌우 여백 16), 축소형 사이드 메뉴 폭 약 72px · 항목 높이 76px(아이콘 24 + 라벨 10), 콘텐츠 시작 왼쪽에서 96px, 칩 줄 32px(가로 스크롤), 카드 3열 · 폭 328 · 간격 16, 넓어지면 4~6열.\n"
        "[견본] 왼쪽 화면은 1:1 로 그렸다(1920 화면 기준) — 위 아래로는 둘째 줄 카드에서 잘랐다. 로고 자리는 남색 막대, 글자는 막대로 대신했다(원본 로고 · 아이콘 복제 없음). 카드 사이 세로 간격은 원문에 없어 우리가 정했다.\n" + SRC)


@D.add
def apply(n, N):
    p = "ap"; els = D.chrome(n, N, "교육자료에 옮기기 · 교육 영상 자료실 (예시 · 가상 내용, 약 1.5배)") + [D.H1(p, "자료실로 옮기면 — 남색 단추 하나, 빨강은 ‘필수’에만")]
    els += [D.card(p, 110, 236, 1700, 636, step=0),
            T(p, 150, 256, 1000, 56, "2027년 상반기 교육 영상 자료실", fs=34, color=IK, weight=700, valign="middle", lh=1.2, step=1, anim="fade"),
            T(p, 1260, 256, 220, 56, "시청 기록", fs=26, color=IK, weight=500, align="center", valign="middle", fill=SF, radius=28, pad=0, lh=1.0, step=1, anim="fade", delay=0.1),
            T(p, 1500, 256, 270, 56, "수강 신청하기", fs=26, color=WHITE, weight=600, align="center", valign="middle", fill=NV, radius=28, pad=0, lh=1.0, step=1, anim="zoom", dur=0.45, delay=0.2)]
    cx = 150
    for k, (t, w) in enumerate([("전체", 96), ("지휘", 96), ("드론", 96), ("XVR", 96), ("심폐소생술", 170), ("신규자 과정", 170)]):
        els.append(chip(p, cx, 330, w, t, on=k == 0, h=48, fs=24, step=1, anim="fade", delay=0.25 + k * 0.05)); cx += w + 16
    cards = [(P1, "18:26", "드론 활용 현장지휘 — 1차시 상황 판단과 첫 무전", "교관 김OO · 3기", True),
             (P5, "42:10", "XVR 지휘훈련 사전 안내와 역할 배정 — 무엇을 준비하나", "교관 이OO · 3기", True),
             (P3, "9:04", "구조 대상자 이송 — 두 사람이 함께 옮기는 순서", "교관 박OO · 공통", False)]
    for k, (src, tm, t, m, must) in enumerate(cards):
        x = 150 + k * 548; st = 2
        els += [D.I(p, x, 408, 500, 281, src, radius=18, step=st, anim="zoom", dur=0.6, delay=k * 0.12),
                T(p, x + 410, 641, 78, 36, tm, fs=24, color=WHITE, weight=500, align="center", valign="middle", fill="rgba(0,0,0,0.6)", radius=6, pad=0, lh=1.0, step=st, anim="fade", delay=0.3 + k * 0.12),
                T(p, x, 704, 500, 74, t, fs=26, color=IK, weight=500, lh=1.4, step=st, anim="fade", delay=0.35 + k * 0.12),
                T(p, x, 782, 300, 36, m, fs=24, color=G2, weight=400, valign="middle", lh=1.2, step=st, anim="fade", delay=0.4 + k * 0.12),
                T(p, x + 316, 782, 168, 36, "2027. 1. 6.", fs=24, color=IK, weight=500, align="center", valign="middle", fill=SF, radius=6, pad=0, lh=1.0, step=st, anim="fade", delay=0.4 + k * 0.12)]
        if must: els.append(T(p, x + 220, 782, 80, 36, "필수", fs=24, color=WHITE, weight=700, align="center", valign="middle", fill=RD, radius=6, pad=0, lh=1.0, step=3, anim="zoom", dur=0.35, delay=k * 0.1))
    els += D.band(p, "구조는 그대로, 바꾼 것은 단추 색과 빨강의 뜻 두 가지입니다", 4)
    return D.slide("apply", els, D.light_bg(n),
        "[클릭] 1 제목 · 단추 · 칩, 2 카드 셋, 3 ‘필수’ 꼬리표, 4 결론 띠.\n[바꾼 것] 주요 단추 먹색 → 기관 남색 #1F2A44(‘수강 신청하기’ 하나), 빨강 → ‘필수’ 꼬리표에만, 메타 → 교관 · 기수 · 교육일, 아바타 칸은 뺌(교관 사진이 없을 때).\n"
        "[그대로 둔 것] 흰 바탕 · 5% 회색 칩 · 16:9 썸네일 모서리 12 · 제목 2줄 · 길이 배지.\n[원문] 8장 「교육 영상 자료실 — 썸네일 12px 모서리 + 영상 길이 배지 + 제목 2줄 + 메타(교관 · 날짜 · 기수)」, 2-3 「남색 반전 버튼 = ‘신청하기’ 같은 주요 행동」 「소방 레드 1색만 ‘긴급 · 마감 · 필수’에」.\n"
        "[가상] 제목 · 교관 · 기수 · 날짜 · 영상 길이는 지어낸 것. 그림은 TAESTEP 그림.\n" + SRC)


@D.add
def phrases(n, N):
    p = "ph"; els = D.chrome(n, N, "바로 쓰는 지시어") + [D.H1(p, "Claude 에게는 숫자로 시킵니다")]
    cm = [("화면 전체", "레퍼런스 035 기준으로 교육과정 안내 페이지를 만들어 줘. 흰 바탕 · 먹색 글자 · 회색 보조, 강조는 빨강 하나"),
          ("단추", "주요 단추는 ‘신청하기’ 하나만 남색으로, 나머지는 옅은 회색 면 단추로. 높이 40, 알약형"),
          ("목록", "영상 목록은 16:9 썸네일 · 모서리 12 · 제목 2줄 자르기 · 메타는 교관 · 날짜 · 기수로"),
          ("거르기", "과정별 칩 필터를 넣어 줘. 높이 32 · 모서리 8, 고른 칩만 진하게"),
          ("점검", "높이가 32 · 40 아닌 곳, 테두리를 쓴 곳, 빨강을 두 가지 뜻으로 쓴 곳을 찾아 줘"),
          ("슬라이드", "이 장을 흰 바탕 + 강조색 하나로 바꾸고, 글자 크기 대신 굵기로 위계를 줘")]
    for k, (a, c) in enumerate(cm):
        r, q = divmod(k, 2); x = 110 + q * 870; y = 244 + r * 212
        els += [D.tag(p, x, y, 200, a, fill=ORG if k == 4 else NAVY, step=r + 1, anim="fade", delay=q * 0.1),
                D.code(p, x, y + 52, 830, 136, "“" + c + "”", fs=25, valign="middle", step=r + 1, anim="rise", dur=0.5, delay=0.05 + q * 0.1)]
    els += D.band(p, "‘깔끔하게’ 대신 32 · 40 · 12 · 16 — 숫자를 말하면 결과가 같아집니다", 4)
    return D.slide("phrases", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 줄(두 칸씩), 4 결론 띠.\n[지시어] 우리가 쓴 것. 같은 규칙을 한 화면으로 보는 claude.ai 아티팩트 「영상 목록형 화면 디자인 레퍼런스」도 있다 — 거기에는 칩 · 단추 · 검색창 · 카드 · 홈 화면 견본과 CSS 변수가 있다.\n[조심] TAESTEP 앱 화면은 따로 정한 꾸밈 기준(남색 바탕 · 하늘색 하나)을 따른다. 이 지시어는 교육 안내 웹페이지 · 자료실 · 문서 · 슬라이드용.\n" + SRC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "이 화면을 빌릴 때 망치는 다섯 가지")]
    bad = [("로고 · 아이콘 · 색 조합을 따라 그린다", "구조와 비율, 숫자만 빌린다"), ("빨강을 강조마다 쓴다", "‘긴급 · 마감 · 필수’ 한 가지 뜻에만"),
           ("칸마다 테두리를 긋는다", "5% 회색 면과 16px 여백으로 나눈다"), ("높이를 제각각 만든다", "32 · 40 두 가지로 맞춘다"),
           ("제목을 길게 다 보여 준다", "두 줄에서 자르고 …, 전체 제목은 눌러서")]
    for k, (a, b) in enumerate(bad):
        y = 240 + k * 128
        els += [D.card(p, 110, y, 780, 110, step=k + 1, anim="rise", dur=0.5),
                T(p, 134, y + 25, 60, 60, "×", fs=38, color=RED, weight=900, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.1),
                T(p, 206, y, 660, 110, a, fs=30, color=INK, weight=600, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=0.15),
                T(p, 896, y + 25, 60, 60, "›", fs=44, color=MUT, weight=800, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.2),
                D.card(p, 960, y, 850, 110, step=k + 1, anim="rise", dur=0.5, delay=0.15, stroke=ORG, sw=3),
                T(p, 990, y, 800, 110, b, fs=30, color=NAVY, weight=700, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=0.3)]
    els += D.band(p, "빌려 오는 것은 모양이 아니라 숫자와 순서입니다", 6)
    return D.slide("donts", els, D.light_bg(n),
        "[클릭] 1~5 줄, 6 결론 띠.\n[근거] 첫째 줄 = 원문의 경고(‘로고 · 워드마크 · 아이콘 · 브랜드 색 조합을 그대로 복제하지 말 것’). 둘째~다섯째 = 원문 7장 규칙 8가지(강조색 하나 · 선 대신 면 · 높이 규격 2개 · 긴 제목은 2줄에서)를 뒤집어 적은 것. 오른쪽 문장은 우리 정리.\n" + SRC)


@D.add
def where(n, N):
    p = "wh"; els = D.chrome(n, N, "어디에 쓰나", dark=True) + [D.H1(p, "안내 페이지 · 자료실 · 대시보드 · 슬라이드에 씁니다", color=WHITE)]
    rows = [("교육과정 안내 웹페이지", "과정별 칩 필터 · 16:9 카드 그리드 · 주요 단추 하나(‘신청하기’)"),
            ("교육 영상 자료실", "썸네일 모서리 12 · 길이 배지 · 제목 2줄 · 교관 · 날짜 · 기수"),
            ("운영 대시보드", "왼쪽 72px 아이콘 메뉴 · 위 56px 줄 · 5% 회색 카드 면"),
            ("슬라이드 · 인포그래픽", "흰 바탕 + 진한 글자 + 강조색 하나 · 굵기로 위계")]
    for k, (a, b) in enumerate(rows):
        y = 240 + k * 150; hot = k == 1
        els += [S(p, 110, y, 1700, 130, DK if not hot else "#3A2412", radius=18, stroke="#2D4672" if not hot else ORG, sw=2 if not hot else 3, step=k + 1, anim="rise", dur=0.5),
                T(p, 150, y, 560, 130, a, fs=34, color=AMB, weight=800, valign="middle", lh=1.25, step=k + 1, anim="fade", delay=0.1),
                T(p, 730, y, 1050, 130, b, fs=30, color=WHITE, weight=600, valign="middle", lh=1.4, step=k + 1, anim="fade", delay=0.15)]
    els += D.band(p, "TAESTEP 앱 화면은 따로 정한 기준을 따릅니다 — 이것으로 앱을 바꾸지 않습니다", 5)
    return D.slide("where", els, D.dark_bg(),
        "[클릭] 1~4 줄, 5 결론 띠.\n[원문] 8장 「교육 · 행정 자료 적용 예시」 표를 그대로 옮겼다.\n[조심] TAESTEP 앱 화면(메인 · 교안 목록 · DOC · DRONE 등)은 「AI 티 없애기」 꾸밈 기준(바탕 #0A1423 · 강조 하늘색 #5CCBF7 하나)을 따른다. 레퍼런스에 실렸다고 앱 화면을 바꾸지 않는다.\n[넣는 법] 교안 장에 쓸 때는 7장(카드 해부도) · 10장(자료실)을 복제해 그림과 글만 바꾸면 된다.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "숫자는 사용자가 준 실측 문서 그대로입니다")]
    rows = [("원본 자료", "design.md — youtube.com 홈 화면 실측(라이트 모드 · 1150px · 한국어 · 2026-12-17)", NAVY),
            ("그대로 옮김", "색 · 글자 · 간격 · 높이 · 모서리 · 배치 숫자와 규칙 8가지", NAVY),
            ("우리 판단", "교육자료 치환(남색 단추 · 빨강은 필수에만) · 지시어 · 하지 말 것 · 결론 띠", MUT),
            ("견본", "화면은 직접 그렸고 그림은 TAESTEP 그림 — 로고 · 아이콘 복제 없음", MUT),
            ("확인 못 함", "다크 모드 · 휴대폰 · 영상 재생 화면 · 마우스 올림 색 · 움직임 속도", MUT)]
    for k, (kind, t, c) in enumerate(rows):
        y = 240 + k * 112
        els += [D.tag(p, 110, y + 28, 200, kind, fill=c, step=1, anim="fade", delay=k * 0.06),
                T(p, 340, y, 1470, 96, t, fs=28, color=INK, weight=600, valign="middle", lh=1.35, step=1, anim="fade", delay=0.05 + k * 0.06),
                S(p, 110, y + 102, 1700, 2, "#D5DCE8", shape="rect", radius=0, step=1, anim="fade", delay=k * 0.06)]
    els.append(T(p, 110, 816, 1700, 44, "원본 디자인은 수시로 바뀝니다 — 쓰기 전에 지금 화면과 한 번 견줘 봅니다.", fs=26, color=ORG, weight=700, lh=1.4, step=1, anim="fade", delay=0.5))
    els += D.band(p, "수치는 2026-12-17 기준, 1150px 창 · 라이트 모드에서 잰 값입니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처] 사용자가 채팅에 첨부한 design.md(분석 대상 youtube.com 홈(피드) 화면, 실제 화면 캡처 + 브라우저에서 적용 스타일 측정, 분석일 2026-12-17). 이 회차는 웹 검색을 하지 않았다.\n"
        "[원문 한계] 라이트 모드 · 1150px 창 기준. 다크 모드 · 모바일 · 영상 재생 화면 분석 안 함. hover 색 변화 · 애니메이션 속도 측정 안 함. 로고 · 아이콘 · 브랜드 색 조합은 레퍼런스로만.\n"
        "[함께 보기] claude.ai 아티팩트 「영상 목록형 화면 디자인 레퍼런스」(색 · 글자 · 간격 토큰, 칩 · 단추 · 검색창 · 카드 · 홈 화면 · 자료실 견본, CSS 변수).\n" + SRC)


if __name__ == "__main__":
    D.save()
