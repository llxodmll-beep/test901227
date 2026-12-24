#!/usr/bin/env python3
# 레퍼런스 010 · 색 스킨과 대비 — 2026-12-25 (사용자 요청: design.duonhub.kr 의 레퍼런스를 내 것으로 + 없는 것 추가)
# 그 사이트 「스킨 갤러리」(3색 묶음 300개)를 옮기지 않고, 우리 일에 쓰는 6색 스킨 20개를 새로 고르고
# 사이트에 없는 대비 · 강의실 · 색각 이상 · 안전색 · 인쇄를 더했다. 대비 숫자는 모두 dlib.contrast 로 계산한 값이다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
import math
from dlib import *

D = Deck("010", "레퍼런스 010 · 색 스킨과 대비 — 강의실 · 인쇄 · 색각 이상까지",
         "우리 일에 쓰는 6색 스킨 20개 · 대비 계산 · 강의실 · 색각 이상 · 안전색 · 인쇄", "레퍼런스 010 · 색 스킨과 대비")
T, S, L = D.T, D.S, D.L
TD = "taestep/" + MEDIA + "/"
ROLES = ["주색", "보조", "강조", "바탕", "글자", "경고"]
SCOPE = ("[확인 범위] 대비 숫자는 WCAG 2.x 계산식으로 이 생성기가 직접 계산(소수 첫째 자리 버림). WCAG 기준 · Okabe–Ito 색 · ISO 3864 뜻 · 투사 화면 대비 규격은 웹 검색 요약으로 확인(원문 전체 미열람). "
         "새로 고른 스킨의 색은 [판단 · 제안] — 실제 빔프로젝터 · 인쇄물로는 확인하지 못함.")


def rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def mix(a, b, t):
    A, B = rgb(a), rgb(b); return "#%02X%02X%02X" % tuple(round(A[i] + (B[i] - A[i]) * t) for i in range(3))
def cr(a, b): return math.floor(contrast(a, b) * 10) / 10
def crs(a, b): return "%.1f : 1" % cr(a, b)
def verdict(r): return ("강화 통과", GRN) if r >= 7 else ("본문 통과", NAVY) if r >= 4.5 else ("큰 글자만", "#9A4A06") if r >= 3 else ("미달", RED)


def mini(c, title="제목은 한 문장으로", w=480, h=270):
    """6색으로 그린 슬라이드 미니어처"""
    P, S2, A, B, TX, W = c; card = mix(B, TX, 0.07); hs = [52, 70, 96, 62, 80]
    bars = "".join("<div class='abs' style='left:%dpx;bottom:44px;width:26px;height:%dpx;border-radius:3px;background:%s'></div>" % (286 + i * 36, v, A if i == 2 else mix(B, S2, 0.55)) for i, v in enumerate(hs))
    return ("<div class='abs' style='inset:0;background:%s'></div>" % B
            + "<div class='abs' style='left:28px;top:26px;width:36px;height:5px;background:%s'></div>" % A
            + "<div class='abs' style='left:28px;top:40px;font:800 25px Pretendard;letter-spacing:-.5px;color:%s'>%s</div>" % (P, title)
            + "<div class='abs' style='left:28px;top:78px;font:600 14px Pretendard;color:%s'>보조 설명은 보조색으로 씁니다</div>" % S2
            + "<div class='abs' style='left:28px;top:112px;width:226px;height:126px;border-radius:8px;background:%s'></div>" % card
            + "<div class='abs' style='left:42px;top:124px;width:200px;font:500 13.5px/1.6 Pretendard;color:%s'>본문 글자는 바탕과 대비가 가장 큰 색. <b style=\"color:%s\">강조는 한 곳만</b> 씁니다.</div>" % (TX, A)
            + "<div class='abs' style='left:42px;top:204px;padding:2px 10px;border-radius:10px;font:700 11.5px Pretendard;background:%s;color:%s'>주의 · 경고</div>" % (W, ink2(W))
            + bars + "<div class='abs' style='left:278px;bottom:42px;width:188px;height:2px;background:%s'></div>" % mix(B, TX, 0.35))
def ink2(h): return "#FFFFFF" if contrast(h, "#FFFFFF") >= contrast(h, "#111111") else "#111111"


# ── 우리 색 스킨 20개 ── (이름, 꼬리표, 쓰임, [주색, 보조, 강조, 바탕, 글자, 경고], 칩 이름(없으면 ROLES), 대비 줄(없으면 계산))
NOW = "지금 쓰는 색"; NEW = "제안"
SK = {
 "report": ("보고 · 결재", "보고는 남색 · 회색에 주황 한 곳이면 충분합니다", "보고 · 결재 문서는 색이 적을수록 무게가 실립니다", [
   ("결재 남색", NOW, "학교장 보고 · 업무보고 슬라이드", ["#0B1B33", "#4A5A75", "#E8590C", "#FFFFFF", "#1B2B44", "#C0392B"]),
   ("회색 보고", NEW, "숫자 · 표가 많은 검토보고", ["#27313F", "#5F6B7A", "#1F5FBF", "#F6F7F9", "#1C2430", "#B42318"]),
   ("인쇄 한 장", NEW, "흑백 복사까지 가는 A4 한 장 보고", ["#1F2A44", "#59626F", "#9A4A06", "#FFFFFF", "#111827", "#B91C1C"])]),
 "light": ("교안 · 밝은 판", "밝은 강의실에서는 밝은 바탕에 진한 글자가 기본입니다", "밝은 판은 바탕을 순백 대신 아주 옅은 색으로 둡니다", [
   ("레퍼런스 밝은 판", NOW, "레퍼런스 교안 · 이론 교안의 기본", ["#0B1B33", "#4A5A75", "#E8590C", "#EEF2F8", "#1B2B44", "#C0392B"]),
   ("맑은 하늘", NEW, "드론 · 기술 이론(밝은 강의실)", ["#14467A", "#3D5878", "#D9480F", "#F4F8FD", "#14233A", "#C0392B"]),
   ("종이와 먹", NEW, "글이 많은 유인물 · 활동지", ["#2B2B2B", "#666666", "#C2410C", "#FAF7F2", "#1F1F1F", "#B42318"])]),
 "dark": ("교안 · 어두운 판", "어두운 판은 사진 · 영상이 주인공일 때만 씁니다", "어두운 판의 글자는 순백보다 한 단계 낮춰 눈부심을 줄입니다", [
   ("드론 어두운 판", NOW + " 계열", "드론 교안 최신판 · 영상 판독 장", ["#FFFFFF", "#C9D3E3", "#FF8A3D", "#0B1B33", "#F1F4F9", "#FF6B5E"]),
   ("현장 마감", "호박색은 " + NOW, "공기호흡기 교안 V3 · 실습 안내", ["#F4F1EA", "#B9B4AA", "#E8A45C", "#17181A", "#ECE9E2", "#F2705F"]),
   ("야간 훈련", NEW, "지휘훈련 · 야간 상황 브리핑", ["#EAF2F0", "#A9BDB8", "#F2B84B", "#0E1F1C", "#E6EFEC", "#FF7A6B"])]),
 "field": ("현장 · 소방 / 드론 · 기술", "주황은 강조에, 경광 적색은 경고에만 씁니다", "현장 색은 실물(기동복 · 방화복 · 관제 화면)에서 가져옵니다", [
   ("기동복 남색 · 주황", NEW, "소방 실습 교안 · 안전교육", ["#12305C", "#4E5D78", "#E8590C", "#FFF7F0", "#1B2438", "#B42318"]),
   ("방화복 먹색", NEW, "현장지휘 · 화재 사례 장면", ["#F5F2E8", "#B8B3A6", "#E6D25A", "#1A1B1D", "#EFECE3", "#FF6B5E"]),
   ("드론 관제", NEW, "드론 영상 판독 · 관제 화면 장", ["#E6F3F5", "#9DB7BD", "#3CC8B4", "#0C1A22", "#E3EEF1", "#FF7A6B"]),
   ("기술 도면", NEW, "장비 구조 · 절차 도식", ["#16324F", "#4B6075", "#0E7C86", "#F3F6F8", "#172A3A", "#B42318"])]),
 "warm": ("일반인 교육 / 행사 · 계절", "일반인 교육은 따뜻한 바탕으로 문턱을 낮춥니다", "따뜻한 색을 써도 글자 대비 4.5는 그대로 지킵니다", [
   ("따뜻한 안내", NEW, "심폐소생술 · 일반인 안전교육", ["#7A3E12", "#6B5B4E", "#D9480F", "#FFF9F1", "#2B2118", "#B42318"]),
   ("어린이 안전", NEW, "어린이 · 가족 대상 체험 교육", ["#1D4E89", "#4A6485", "#C2570A", "#FFFDF5", "#1F2A3A", "#C0392B"]),
   ("수료식 감청 · 금", NEW, "수료식 · 행사 표지", ["#FFFFFF", "#C4CCDA", "#D9B45A", "#0E2244", "#F2F4F8", "#FF7A6B"]),
   ("봄 산불 조심", NEW, "계절 캠페인 · 단톡방 공지 그림", ["#1F5A3A", "#4F6B5B", "#D9480F", "#F6FAF4", "#1B2A20", "#B42318"])]),
 "app": ("앱 화면 · 그래프 · 상태", "앱 화면은 먹색에 주황 하나, 그래프는 두 색이면 됩니다", "화면 · 그래프의 색은 뜻이 정해진 것만 남깁니다", [
   ("TAESTEP 먹색", "먹색 · 주황은 확정", "TAESTEP 앱 화면(메인 · 목록 · 편집)", ["#F2F2F2", "#A8ABB0", "#F0863A", "#121314", "#E8E8E8", "#FF6B5E"]),
   ("그래프 두 색", NOW, "수료 · 미수료처럼 둘을 견주는 그래프", ["#3D93E0", "#E07B2E", "#8A94A6", "#FFFFFF", "#1B2B44", "#B8C2D3"],
    ["수료", "미수료", "진행 중", "바탕", "글자", "축 선"], "파랑 · 주황은 색각 이상에서도 갈리는 짝(저장소 기록)"),
   ("상태 세 가지", NEW, "정상 · 주의 · 위험 표시(색 + 모양 + 글자)", ["#1E8E5A", "#9A6700", "#C0392B", "#FFFFFF", "#1B2B44", "#8A94A6"],
    ["정상 ●", "주의 ▲", "위험 ■", "바탕", "글자", "꺼짐"], "세 색 모두 흰 바탕 글자 대비 4.5 이상")]),
}
ALL = [(k, i, s) for k, v in SK.items() for i, s in enumerate(v[3])]
# 점검: 표준 여섯 역할 스킨은 글자 · 주색 · 보조 ↔ 바탕 4.5 이상, 강조 · 경고 ↔ 바탕 3 이상
for k, i, s in ALL:
    if len(s) > 4: continue
    P, S2, A, B, TX, W = s[3]
    for nm, c, lim in (("글자", TX, 4.5), ("주색", P, 4.5), ("보조", S2, 4.5), ("강조", A, 3), ("경고", W, 3)):
        if contrast(c, B) < lim: print("! 대비 미달", s[0], nm, c, B, "%.2f" % contrast(c, B))


def make_tiles():
    sp = []
    for k, i, s in ALL:
        c = s[3]
        if len(s) > 4:   # 특수 스킨: 견본을 따로 그린다
            if k == "app" and i == 1:
                html = ("<div class='abs' style='inset:0;background:#fff'></div><div class='abs' style='left:28px;top:26px;font:800 22px Pretendard;color:#1B2B44'>수료가 미수료보다 많습니다</div>"
                        + "".join("<div class='abs' style='left:%dpx;bottom:50px;width:44px;height:%dpx;background:%s;border-radius:3px'></div>" % (60 + g * 140 + j * 50, hh, col)
                                  for g, pair in enumerate([(120, 46), (140, 30), (96, 70)]) for j, (hh, col) in enumerate(zip(pair, ("#3D93E0", "#E07B2E"))))
                        + "<div class='abs' style='left:40px;bottom:48px;width:400px;height:2px;background:#B8C2D3'></div>"
                        + "".join("<div class='abs' style='left:%dpx;bottom:22px;width:94px;text-align:center;font:600 14px Pretendard;color:#4A5A75'>%d기</div>" % (60 + g * 140, g + 1) for g in range(3)))
            else:
                rows = [("●", "정상", "#1E8E5A"), ("▲", "주의", "#9A6700"), ("■", "위험", "#C0392B")]
                html = ("<div class='abs' style='inset:0;background:#fff'></div><div class='abs' style='left:28px;top:24px;font:800 22px Pretendard;color:#1B2B44'>색 + 모양 + 글자</div>"
                        + "".join("<div class='abs' style='left:28px;top:%dpx;width:424px;height:54px;border-radius:8px;border:2px solid %s;display:flex;align-items:center;gap:14px;padding-left:18px;font:800 22px Pretendard;color:%s'><span>%s</span><span>%s</span><span style=\"font:500 15px Pretendard;color:#1B2B44\">3번 레인 장비</span></div>" % (66 + r * 64, col, col, sym, nm)
                                  for r, (sym, nm, col) in enumerate(rows)))
            bg = "#fff"
        else:
            html = mini(c); bg = c[3]
        sp.append(dict(out="%ssk-%s-%d.jpg" % (TD, k, i + 1), w=480, h=270, html=html, bg=bg))
    # 6색 역할 견본(큰 것)
    c = SK["light"][3][0][3]
    sp.append(dict(out=TD + "sk-roles.jpg", w=800, h=450, bg=c[3], html=
        "<div style='position:absolute;left:0;top:0;transform:scale(1.6667);transform-origin:0 0;width:480px;height:270px'>" + mini(c, "3기 수료 인원이 가장 많았습니다") + "</div>"))
    # 강의실: 밝은 판 · 어두운 판 × 그대로 · 흰 막 30%
    lt = SK["light"][3][0][3]; dk = SK["dark"][3][0][3]
    for nm, c in (("light", lt), ("dark", dk)):
        for veil in (0, 30):
            sp.append(dict(out="%ssk-room-%s-%d.jpg" % (TD, nm, veil), w=480, h=270, bg=c[3],
                           html=mini(c, "밝은 방에서 본 화면" if veil else "어두운 방에서 본 화면") + ("<div class='abs' style='inset:0;background:rgba(255,255,255,.3)'></div>" if veil else "")))
    # 인쇄: 밝기가 같은 세 색 ↔ 밝기를 벌린 세 색, 각각 색 · 회색조
    def chart(cols, label):
        hs = [150, 110, 130]; names = ["가 과정", "나 과정", "다 과정"]; vals = ["31", "22", "27"]
        return ("<div class='abs' style='inset:0;background:#fff'></div>"
                + "".join("<div class='abs' style='left:%dpx;bottom:44px;width:86px;height:%dpx;background:%s'></div>" % (50 + i * 128, hs[i], cols[i]) for i in range(3))
                + ("".join("<div class='abs' style='left:%dpx;bottom:%dpx;width:86px;text-align:center;font:800 20px Pretendard;color:#1B2B44'>%s</div>" % (50 + i * 128, 48 + hs[i], vals[i]) for i in range(3)) if label else "")
                + ("".join("<div class='abs' style='left:%dpx;bottom:12px;width:126px;text-align:center;font:700 16px Pretendard;color:#1B2B44'>%s</div>" % (30 + i * 128, names[i]) for i in range(3)) if label else "")
                + "<div class='abs' style='left:30px;bottom:42px;width:384px;height:2px;background:#4A5A75'></div>")
    same = ["#E8590C", "#1E8E5A", "#3C78D6"]; apart = ["#0B1B33", "#E8590C", "#B8C2D3"]
    for nm, cols, lab in (("same", same, False), ("apart", apart, True)):
        for g in (0, 1):
            sp.append(dict(out="%ssk-print-%s-%d.jpg" % (TD, nm, g), w=444, h=250, bg="#fff", html="<div class='abs' style='inset:0;%s'>%s</div>" % ("filter:grayscale(1);" if g else "", chart(cols, lab))))
    # 하지 말 것 4쌍
    def box(inner, bg="#fff"): return "<div class='abs' style='inset:0;background:%s'></div>%s" % (bg, inner)
    many = ["#E03131", "#F08C00", "#2F9E44", "#1971C2", "#7048E8", "#C2255C", "#0C8599"]
    lines = lambda cols, bold=None: "".join("<div class='abs' style='left:26px;top:%dpx;width:%dpx;height:16px;border-radius:8px;background:%s'></div>" % (24 + i * 23, 190 + (i * 37) % 120, cols[i % len(cols)]) for i in range(7))
    bad_good = [
        (box(lines(many)), box(lines(["#B8C2D3", "#B8C2D3", "#E8590C", "#B8C2D3", "#B8C2D3", "#B8C2D3", "#B8C2D3"]))),
        (box("<div class='abs' style='left:26px;top:36px;width:348px;font:800 30px/1.4 Pretendard;color:#000'>순검정 글자와<br>순백 바탕의 큰 면</div>", "#FFFFFF"),
         box("<div class='abs' style='left:26px;top:36px;width:348px;font:800 30px/1.4 Pretendard;color:#1B2B44'>먹남색 글자와<br>옅은 바탕의 큰 면</div>", "#EEF2F8")),
        (box("<div class='abs' style='left:26px;top:52px;width:348px;font:800 34px Pretendard;color:#1E40FF'>빨강 위 파랑 글자</div>", "#E11D2E"),
         box("<div class='abs' style='left:26px;top:52px;width:348px;font:800 34px Pretendard;color:#FFFFFF'>남색 위 흰 글자</div><div class='abs' style='left:26px;top:108px;width:120px;height:8px;background:#E8590C'></div>", "#0B1B33")),
        (box("".join("<div class='abs' style='left:%dpx;top:44px;width:78px;height:96px;border-radius:8px;background:%s'></div>" % (26 + i * 88, c) for i, c in enumerate(["#E03131", "#2F9E44", "#1971C2", "#F08C00"]))),
         box("".join("<div class='abs' style='left:%dpx;top:44px;width:78px;height:96px;border-radius:8px;background:%s'></div>" % (26 + i * 88, c) for i, c in enumerate(["#D5DCE8", "#D5DCE8", "#E8590C", "#D5DCE8"])))),
    ]
    for i, (b, g) in enumerate(bad_good):
        sp.append(dict(out="%ssk-dont-%d-a.jpg" % (TD, i + 1), w=400, h=186, html=b)); sp.append(dict(out="%ssk-dont-%d-b.jpg" % (TD, i + 1), w=400, h=186, html=g))
    tiles(sp)


def IMG(p, x, y, w, h, name, **kw):
    o = dict(radius=10, stroke="#C5CDDA", sw=2); o.update(kw); return D.I(p, x, y, w, h, MEDIA + "/" + name, **o)


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 010 · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1700, 250, "색은 고르는 것이 아니라<br>역할을 맡기는 것입니다", fs=96, color=WHITE, weight=900, lh=1.16, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 490, 1600, 100, "우리 일에 쓰는 6색 스킨 20개 · 대비 계산<br>강의실 · 색각 이상 · 안전색 · 인쇄까지", fs=32, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    c = SK["report"][3][0][3]; ws = [1020, 170, 170, 136, 102, 102]; cols = [c[3], c[0], c[1], c[4], c[2], c[5]]; x = 110
    for k, (w, col) in enumerate(zip(ws, cols)):
        els.append(S(p, x, 690, w - 6, 150, col, shape="rect", radius=8, stroke="#5E7399", sw=2, anim="wipe", dur=0.7, delay=0.9 + k * 0.1)); x += w
    els += [T(p, 110, 858, 1000, 40, "바탕이 가장 넓고, 강조는 가장 좁습니다", fs=26, color="#C9D3E3", weight=600, anim="fade", delay=1.6),
            T(p, 110, 960, 1500, 40, "인천소방학교 지휘역량강화센터 · 교안 · 문서 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9)]
    return D.slide("cover", els, D.dark_bg(),
        "[표지] 아래 띠 = 「결재 남색」 스킨의 여섯 색을 쓰는 넓이대로 늘어놓은 것(바탕이 가장 넓고 강조 · 경고가 가장 좁다).\n[이 교안] 디자인 레퍼런스 005~010 가운데 색 편. 사용자 요청(2026-12-25): 디자인스킨 허브의 레퍼런스를 내 것으로 + 없는 것 추가.\n" + SCOPE + "\n" + ORIGIN, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약") + [D.H1(p, "색은 여섯 역할로 나누고, 대비는 숫자로 확인합니다")]
    items = [("1", "여섯 역할", "주색 · 보조 · 강조 · 바탕 · 글자 · 경고.<br>색을 고르기 전에 <b>맡길 일</b>부터<br>정한다. 역할 없는 색은 넣지 않는다."),
             ("2", "대비는 숫자", "글자와 바탕의 대비는<br>본문 <b>4.5 : 1</b>, 큰 글자 <b>3 : 1</b> 이상.<br>눈대중이 아니라 계산으로 확인한다."),
             ("3", "색만 믿지 않는다", "밝은 강의실 · 흑백 복사 · 색각 이상<br>에서는 색이 사라진다.<br><b>밝기 차이 · 모양 · 글자</b>를 함께 쓴다.")]
    for k, (no, t, d) in enumerate(items):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 600, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 290, 120, 130, no, fs=110, color=ORG if k == 0 else NAVY, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 450, 460, 60, t, fs=40, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 540, 480, 280, d, fs=28, color=INK, weight=500, lh=1.6, step=k + 1, anim="fade", delay=0.25)]
    c = SK["report"][3][0][3]
    els += chips(D, p, 150, 716, c, w=72, h=72, gap=6, labels=None, fs=1, step=1, anim="fade", delay=0.35) if False else [S(p, 150 + i * 78, 730, 70, 70, col, shape="round", radius=10, stroke="#C5CDDA", sw=1, step=1, anim="pop", dur=0.4, delay=0.3 + i * 0.05) for i, col in enumerate(c)]
    els += [T(p, 730, 720, 300, 90, "가나다 Aa", fs=40, color="#1B2B44", weight=800, align="center", valign="middle", fill=WHITE, radius=10, pad=0, lh=1.0, stroke="#C5CDDA", sw=2, step=2, anim="fade", delay=0.3),
            T(p, 1040, 720, 150, 90, crs("#1B2B44", "#FFFFFF"), fs=28, color=NAVY, weight=800, align="center", valign="middle", lh=1.0, step=2, anim="fade", delay=0.35)]
    for i, (sym, col) in enumerate((("●", "#1E8E5A"), ("▲", "#9A6700"), ("■", "#C0392B"))):
        els.append(T(p, 1310 + i * 150, 720, 130, 90, sym + " " + ("정상", "주의", "위험")[i], fs=28, color=col, weight=800, valign="middle", lh=1.0, step=3, anim="fade", delay=0.3 + i * 0.08))
    els += D.band(p, "뒤의 스킨 20개는 이 세 가지를 통과한 것만 실었습니다", 4)
    return D.slide("summary", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 카드, 4 결론 띠.\n[말할 내용] 색을 ‘예쁜 색’으로 고르면 장마다 달라진다. 역할을 먼저 정하면 교안이 바뀌어도 규칙이 남는다.\n"
        "[사실] 4.5 : 1 · 3 : 1 은 WCAG 2.x 성공 기준 1.4.3(검색 요약). [우리 판단] ‘여섯 역할’ 구분은 디자인스킨 허브 처방전의 6색 팔레트 구조를 우리 일에 맞게 이름 붙인 것.\n" + SCOPE + "\n" + ORIGIN)


@D.add
def roles(n, N):
    p = "rl"; els = D.chrome(n, N, "6색의 역할 — 넓이가 다르다") + [D.H1(p, "여섯 색은 맡은 일도, 쓰는 넓이도 다릅니다")]
    c = SK["light"][3][0][3]
    els += [IMG(p, 110, 244, 800, 450, "sk-roles.jpg", anim="zoom", dur=0.6),
            T(p, 110, 704, 800, 40, "견본 — 「레퍼런스 밝은 판」 여섯 색으로 그린 한 장(그래프 숫자는 예시)", fs=24, color=MUT, weight=600, anim="fade", delay=0.3)]
    info = [("바탕", c[3], "가장 넓은 면. 순백보다 아주 옅은 색"), ("글자", c[4], "본문. 바탕과 대비가 가장 큰 색"), ("주색", c[0], "제목 · 큰 면. 교안의 인상을 정한다"),
            ("보조", c[1], "설명 · 꼬리말 · 덜 중요한 것"), ("강조", c[2], "한 장에 한 곳. 결론 · 핵심 숫자"), ("경고", c[5], "위험 · 금지 · 오류에만")]
    for k, (nm, col, d) in enumerate(info):
        y = 244 + k * 76; st = 1 if k < 2 else 2 if k < 4 else 3
        els += [S(p, 970, y, 64, 64, col, shape="round", radius=10, stroke="#C5CDDA", sw=1, step=st, anim="pop", dur=0.4, delay=(k % 2) * 0.12),
                T(p, 1052, y, 110, 64, nm, fs=30, color=NAVY, weight=800, valign="middle", lh=1.1, step=st, anim="fade", delay=(k % 2) * 0.12),
                T(p, 1166, y, 650, 64, d, fs=25, color=INK, weight=500, valign="middle", lh=1.25, step=st, anim="fade", delay=0.1 + (k % 2) * 0.12)]
    # 60-30-10 띠
    els.append(T(p, 110, 770, 420, 44, "넓이의 어림 — 60 · 30 · 10", fs=26, color=NAVY, weight=800, valign="middle", step=4, anim="fade"))
    x = 540
    for k, (w, col, lab, ink) in enumerate([(762, c[3], "바탕 60", NAVY), (381, c[0], "주색 · 보조 · 글자 30", WHITE), (127, c[2], "강조 10", WHITE)]):
        els.append(T(p, x, 766, w - 6, 56, lab, fs=24, color=ink, weight=800, align="center", valign="middle", fill=col, radius=8, pad=0, lh=1.0, stroke="#C5CDDA", sw=1, step=4, anim="wipe", dur=0.6, delay=k * 0.15)); x += w
    els += D.band(p, "강조색이 넓어지면 더는 강조가 아닙니다. 한 장에 한 곳만", 5, y=850)
    return D.slide("roles", els, D.light_bg(n),
        "[클릭] 1 바탕 · 글자, 2 주색 · 보조, 3 강조 · 경고, 4 넓이 띠, 5 결론 띠.\n"
        "[제3자 자료] 60-30-10 은 실내 · 화면 디자인에서 널리 쓰는 경험칙(정확한 규격이 아님 — 어림으로만). 6색 묶음(주색 · 보조 · 강조 · 바탕 · 글자 · 경고) 구조는 디자인스킨 허브 처방전의 팔레트 칸에서 가져옴.\n"
        "[우리 판단] 역할별 설명과 ‘강조는 한 장에 한 곳’은 우리 기준(레퍼런스 003 의 ‘회색 바탕 + 한 곳만’과 같은 원리).\n" + SCOPE + "\n" + ORIGIN)


@D.add
def wcag(n, N):
    p = "wc"; els = D.chrome(n, N, "대비 계산 — 눈대중 대신 숫자") + [D.H1(p, "글자와 바탕의 대비는 4.5 : 1 부터 통과입니다")]
    pills = [("본문 글자", "4.5 : 1 이상", NAVY), ("큰 글자(18pt · 굵은 14pt 이상)", "3 : 1 이상", "#9A4A06"), ("강화 기준", "7 : 1 이상", GRN)]
    x = 110
    for k, (a, b, col) in enumerate(pills):
        w = [470, 720, 470][k]
        els += [T(p, x, 236, w, 64, "%s  <b>%s</b>" % (a, b), fs=26, color=WHITE, weight=600, align="center", valign="middle", fill=col, radius=32, pad=0, lh=1.0, step=1, anim="rise", dur=0.5, delay=k * 0.12)]; x += w + 20
    pairs = [("#1B2B44", "#FFFFFF"), ("#4A5A75", "#FFFFFF"), ("#8A94A6", "#FFFFFF"), ("#B8C2D3", "#FFFFFF"),
             ("#E8590C", "#FFFFFF"), ("#FFFFFF", "#0B1B33"), ("#F0863A", "#121314"), ("#C9D3E3", "#0B1B33")]
    for k, (fg, bg) in enumerate(pairs):
        r, c = divmod(k, 4); x = 110 + c * 430; y = 326 + r * 272; st = r + 2; ratio = cr(fg, bg); vd, vc = verdict(ratio)
        els += [D.card(p, x, y, 410, 256, step=st, anim="rise", dur=0.5, delay=c * 0.08),
                T(p, x + 14, y + 14, 382, 110, "가나다 Aa 123", fs=44, color=fg, weight=800, align="center", valign="middle", fill=bg, radius=10, pad=0, lh=1.0, stroke="#C5CDDA", sw=1, step=st, anim="fade", delay=0.1 + c * 0.08),
                T(p, x + 20, y + 134, 370, 40, "%s  위  %s" % (fg, bg), fs=24, color=MUT, weight=600, font="mono", lh=1.2, step=st, anim="fade", delay=0.15 + c * 0.08),
                T(p, x + 20, y + 184, 190, 56, "%.1f : 1" % ratio, fs=38, color=NAVY, weight=900, valign="middle", lh=1.0, step=st, anim="fade", delay=0.2 + c * 0.08),
                D.tag(p, x + 226, y + 192, 164, vd, fill=vc, step=st, anim="pop", dur=0.4, delay=0.3 + c * 0.08)]
    els += D.band(p, "옅은 회색 글자와 흰 바탕 위 주황 본문은 계산하면 떨어집니다", 4, y=892)
    return D.slide("wcag", els, D.light_bg(n),
        "[클릭] 1 기준 세 가지, 2 윗줄, 3 아랫줄, 4 결론 띠.\n[말할 내용] 주황 #E8590C 는 흰 바탕에서 3.6 : 1 정도라 제목 · 띠 같은 큰 글자에만 쓰고 본문 글자색으로는 쓰지 않는다. 옅은 회색(#8A94A6 · #B8C2D3)은 선 · 꼬리표용이지 본문용이 아니다.\n"
        "[사실 · 검색 요약] WCAG 2.x 성공 기준 1.4.3 Contrast (Minimum, AA): 글자 4.5 : 1, 큰 글자(18pt 이상 또는 굵은 14pt 이상) 3 : 1. 1.4.6 Contrast (Enhanced, AAA): 7 : 1(큰 글자 4.5 : 1). 반올림하지 않는다(4.499 는 미달) — W3C 「Understanding SC 1.4.3 · 1.4.6」(w3.org/WAI/WCAG21/Understanding/contrast-minimum · contrast-enhanced), 2026-12-25 검색 요약.\n"
        "[계산] 화면의 숫자는 이 생성기가 WCAG 상대 휘도 식으로 계산해 소수 첫째 자리에서 버린 값. [참고] WCAG 는 웹 콘텐츠 기준이고 투사 화면 규격이 아니다 — 강의 화면에서는 ‘최소선’으로 쓴다(우리 판단).\n" + SCOPE + "\n" + ORIGIN)


def skin_slide(key):
    cat, title, band, skins = SK[key]
    def fn(n, N):
        p = "s" + key[:2]; els = D.chrome(n, N, "우리 색 스킨 — " + cat) + [D.H1(p, title)]
        four = len(skins) == 4; RH = 152 if four else 205; gap = 8 if four else 10; tw, th = (240, 135) if four else (300, 169)
        for i, s in enumerate(skins):
            nm, tg, use, c = s[:4]; labels = s[4] if len(s) > 4 else ROLES; st = i + 1
            y = 236 + i * (RH + gap); ty = y + (RH - th) // 2; tx = 128 + tw + 22
            now = "지금" in tg or "확정" in tg; nw = 310 if four else 250
            els += [D.card(p, 110, y, 1700, RH, step=st, anim="rise", dur=0.55),
                    IMG(p, 128, ty, tw, th, "sk-%s-%d.jpg" % (key, i + 1), radius=8, sw=1, step=st, anim="fade", delay=0.1),
                    T(p, tx, y + (10 if four else 20), nw, 44, nm, fs=32, color=NAVY, weight=800, lh=1.2, step=st, anim="fade", delay=0.12),
                    D.tag(p, tx + nw + 10, y + (12 if four else 22), 250, tg, fill=NAVY if now else "#7A8699", step=st, anim="fade", delay=0.15),
                    T(p, tx, y + (56 if four else 76), 560, 40, use, fs=25, color=INK, weight=500, lh=1.3, step=st, anim="fade", delay=0.18)]
            if len(s) > 5: ct = s[5]
            else: ct = "글자↔바탕 <b>%s</b> · 강조↔바탕 <b>%s</b>" % (crs(c[4], c[3]), crs(c[2], c[3]))
            els.append(T(p, tx, y + (98 if four else 132), 570, 40, ct, fs=24, color=MUT, weight=600, lh=1.3, step=st, anim="fade", delay=0.2))
            cw = 126; cx = 1800 - 18 - (6 * cw + 5 * 8)
            els += chips(D, p, cx, y + (12 if four else 26), c, w=cw, h=90 if four else 108, gap=8, labels=labels, step=st, anim="fade", delay=0.22)
        els += D.band(p, band, len(skins) + 1, y=896)
        note = "\n".join("· %s [%s] %s — %s" % (s[0], s[1], s[2], " ".join("%s %s" % (l, h) for l, h in zip(s[4] if len(s) > 4 else ROLES, s[3]))) for s in skins)
        return D.slide("skin-" + key, els, D.light_bg(n),
            "[클릭] 스킨 하나씩, 마지막에 결론 띠.\n[스킨]\n" + note + "\n"
            "[꼬리표] 「지금 쓰는 색」 = 이 저장소의 교안 · 앱에서 이미 쓰는 색(lib.py 의 남색 #0B1B33 · 주황 #E8590C, 공기호흡기 V3 호박색 #E8A45C, 앱 화면 먹색 #121314 · 주황 #F0863A, 그래프 수료 #3D93E0 · 미수료 #E07B2E). 그 스킨 안에서도 나머지 칸은 맞춰 고른 제안. 「제안」 = 새로 고른 것[판단 · 제안].\n"
            "[계산] 대비는 이 생성기가 계산(소수 첫째 자리 버림). 표준 여섯 역할 스킨은 글자 · 주색 · 보조 ↔ 바탕 4.5 이상, 강조 · 경고 ↔ 바탕 3 이상인지 생성할 때 점검함. 어두운 판의 ‘주색’은 제목에 쓰는 밝은 색이다.\n" + SCOPE + "\n" + ORIGIN)
    fn.__name__ = "skin_" + key; return fn
for _k in SK: D.add(skin_slide(_k))


@D.add
def site300(n, N):
    p = "st"; els = D.chrome(n, N, "그 사이트의 스킨 300개에서 배울 것") + [D.H1(p, "색 묶음에 이름을 붙이면 다시 쓰기 쉬워집니다")]
    cats = ["사업계획서", "명품 브랜드", "산업 분야", "디자인 트렌드", "국가별 감성", "럭셔리 자동차", "아이스크림", "과일 테마", "직업·전문 분야", "무비 & 시리즈",
            "계절 시즌", "자연 풍경", "보석 광물", "카페 디저트", "테크 퓨처", "2026 트렌드 컬러", "음악 장르", "예술 사조", "스포츠 액티브", "한국 전통",
            "플라워 가든", "애니멀 컬러", "세계 도시", "키즈 에듀", "티 & 칵테일", "감정 무드", "문구 스테이셔너리", "뉴트로 추억", "별자리 감성", "세계 미식"]
    hot = {0, 2, 8, 10}
    for k, c in enumerate(cats):
        r, col = divmod(k, 6); x = 110 + col * 285; y = 240 + r * 66
        els.append(T(p, x, y, 273, 54, c, fs=24, color=WHITE if k in hot else INK, weight=700, align="center", valign="middle", fill=NAVY if k in hot else WHITE, radius=10, pad=0, lh=1.0,
                     stroke=LINE, sw=2, step=1, anim="fade", dur=0.4, delay=r * 0.08 + col * 0.03))
    els.append(T(p, 110, 580, 1700, 40, "갈래 30개 × 10개 = 300개. 스킨 하나 = 이름 + 색 3개 + 특징 한 줄 + 활용 한 줄. 남색 칸 = 우리 일과 가까운 갈래(우리 판단)", fs=24, color=MUT, weight=600, step=1, anim="fade", delay=0.5))
    take = [("가져올 것", "이름 붙은 색 묶음", "‘결재 남색으로’ 한마디면<br>여섯 색이 한꺼번에 정해진다.", NAVY),
            ("더할 것", "3색 → 6색 + 대비", "바탕 · 글자 · 경고까지 정하고<br>대비 숫자를 함께 적어 둔다.", ORG),
            ("거를 것", "분위기만 있는 색", "보고 · 교육에 쓰기 전에<br>4.5 : 1 계산을 먼저 통과시킨다.", "#7A8699")]
    for k, (a, t, d, col) in enumerate(take):
        x = 110 + k * 580
        els += [D.card(p, x, 640, 540, 230, step=k + 2, anim="rise", dur=0.5),
                D.tag(p, x + 28, y := 660, 160, a, fill=col, step=k + 2, anim="fade", delay=0.1),
                T(p, x + 28, 712, 490, 46, t, fs=32, color=NAVY, weight=800, lh=1.2, step=k + 2, anim="fade", delay=0.15),
                T(p, x + 28, 766, 490, 90, d, fs=25, color=INK, weight=500, lh=1.5, step=k + 2, anim="fade", delay=0.2)]
    els += D.band(p, "스킨은 300개가 아니라 자주 쓰는 몇 개에 이름이 있으면 됩니다", 5, y=896)
    return D.slide("site300", els, D.light_bg(n),
        "[클릭] 1 갈래 30개, 2 · 3 · 4 카드, 5 결론 띠.\n[제3자 자료] 디자인스킨 허브 「스킨 갤러리」(design.duonhub.kr/skins.html, 자료 파일의 판 4.0 · 2026-07-21 표기) — 갈래 30개 이름과 ‘이름 + 색 3개 + 특징 + 활용’ 구조만 옮김. 개별 스킨 300개의 이름 · 문구 · 색은 옮기지 않았다(그 사이트의 편집물).\n"
        "[우리 판단] 가져올 것 · 더할 것 · 거를 것, 남색 칸 표시.\n" + SCOPE + "\n" + ORIGIN)


@D.add
def room(n, N):
    p = "rm"; els = D.chrome(n, N, "강의실 — 빛이 섞이면 대비가 준다") + [D.H1(p, "방이 밝아지면 대비는 절반 아래로 떨어집니다")]
    lt = SK["light"][3][0][3]; dk = SK["dark"][3][0][3]; veil = lambda c: mix(c, "#FFFFFF", 0.3)
    cols = [("밝은 판", "light", lt), ("어두운 판", "dark", dk)]
    for k, (nm, key, c) in enumerate(cols):
        x = 110 + k * 870
        els += [D.card(p, x, 236, 830, 452, step=k + 1, anim="rise", dur=0.55),
                T(p, x + 24, 248, 400, 44, nm, fs=30, color=NAVY, weight=800, step=k + 1, anim="fade", delay=0.1),
                IMG(p, x + 24, 300, 380, 214, "sk-room-%s-0.jpg" % key, radius=8, sw=1, step=k + 1, anim="fade", delay=0.15),
                IMG(p, x + 426, 300, 380, 214, "sk-room-%s-30.jpg" % key, radius=8, sw=1, step=k + 1, anim="fade", delay=0.3),
                T(p, x + 24, 520, 380, 38, "어두운 방", fs=24, color=MUT, weight=700, align="center", step=k + 1, anim="fade", delay=0.15),
                T(p, x + 426, 520, 380, 38, "밝은 방(흰 막 30% 흉내)", fs=24, color=MUT, weight=700, align="center", step=k + 1, anim="fade", delay=0.3)]
        for j, (lab, col) in enumerate((("본문 글자", c[4]), ("보조 글자", c[1]))):
            y = 566 + j * 56; r0 = cr(col, c[3]); r1 = cr(veil(col), veil(c[3]))
            els += [T(p, x + 24, y, 170, 50, lab, fs=26, color=INK, weight=700, valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.35),
                    T(p, x + 200, y, 204, 50, "%.1f : 1" % r0, fs=34, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.35),
                    T(p, x + 404, y, 30, 50, "›", fs=34, color=MUT, weight=800, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.4),
                    T(p, x + 440, y, 190, 50, "%.1f : 1" % r1, fs=34, color=RED if r1 < 4.5 else NAVY, weight=900, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.45),
                    D.tag(p, x + 640, y + 5, 166, verdict(r1)[0], fill=verdict(r1)[1], step=k + 1, anim="pop", dur=0.4, delay=0.55)]
    tips = [("밝은 방", "진한 글자만 쓴다.<br>옅은 회색 글자는 쓰지 않는다"), ("어두운 판", "어두운 면이 회색으로 뜬다.<br>사진 · 영상 장에만 쓴다"), ("모를 때", "밝은 판으로 만든다.<br>맨 뒷자리에 서서 한 번 본다")]
    for k, (a, d) in enumerate(tips):
        x = 110 + k * 580
        els += [T(p, x, 708, 160, 150, a, fs=26, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=12, pad=0, lh=1.2, step=3, anim="rise", dur=0.5, delay=k * 0.12),
                T(p, x + 180, 708, 380, 150, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=3, anim="fade", delay=0.1 + k * 0.12)]
    els += D.band(p, "대비는 방이 밝아질 것까지 넉넉히 — 보조 글자부터 사라집니다", 4, y=884)
    return D.slide("room", els, D.light_bg(n),
        "[클릭] 1 밝은 판, 2 어두운 판, 3 대처 세 가지, 4 결론 띠.\n"
        "[흉내 낸 그림] 오른쪽 그림은 화면 전체에 흰 막 30%를 씌운 것 — 방의 빛이 스크린에 섞이는 모습을 단순하게 흉내 낸 것이고 실제 강의실 측정값이 아니다. 숫자는 그 흰 막을 씌운 뒤의 글자 · 바탕 색으로 다시 계산한 대비다. 이 흉내에서는 밝은 판 · 어두운 판 모두 대비가 절반 아래로 떨어지고, 대비가 낮던 보조 글자가 먼저 기준 아래로 내려간다.\n"
        "[제3자 자료 · 검색 요약] ANSI/INFOCOMM 3M-2011 「Projected Image System Contrast Ratio」는 방의 빛이 있는 상태에서 화면 대비를 재고, 보기만 하는 용도(Passive Viewing — 교실 · 회의실) 최소 7 : 1, 기본 판단(Basic Decision Making) 최소 15 : 1 을 둔다고 함(ANSI 웹스토어 소개 · 관련 자료 검색 요약, 규격 원문 미열람 — 화면에는 넣지 않음).\n"
        "[우리 판단] 대처 세 가지. ‘어두운 판은 사진 · 영상 장에만’은 TAESTEP 기본 테마가 밝은 바탕이라는 사용자 결정과 같은 방향. [확인 필요] 우리 강의실 빔프로젝터 · 전자칠판의 실제 밝기와 대비는 재 보지 않았다.\n" + SCOPE + "\n" + ORIGIN)


@D.add
def cvd(n, N):
    p = "cb"; els = D.chrome(n, N, "색각 이상 — 색만으로 말하지 않는다") + [D.H1(p, "빨강과 초록만으로 나누면 누군가는 못 봅니다")]
    oi = [("#000000", "검정"), ("#E69F00", "주황"), ("#56B4E9", "하늘"), ("#009E73", "청록"), ("#F0E442", "노랑"), ("#0072B2", "파랑"), ("#D55E00", "주홍"), ("#CC79A7", "붉은 보라")]
    els += [D.card(p, 110, 236, 1700, 250, step=1, anim="rise", dur=0.5),
            T(p, 138, 250, 900, 44, "Okabe–Ito 8색 — 색각 이상에서도 서로 갈리게 고른 묶음", fs=28, color=NAVY, weight=800, step=1, anim="fade", delay=0.1)]
    els += chips(D, p, 138, 306, [c for c, _ in oi], w=196, h=110, gap=10, labels=[nm for _, nm in oi], step=1, anim="fade", delay=0.2)
    # 색만 ↔ 색 + 모양 + 글자
    els += [D.card(p, 110, 506, 830, 360, step=2, anim="rise", dur=0.5),
            T(p, 138, 520, 600, 44, "색만 — 빨강 · 초록 점", fs=28, color=MUT, weight=800, step=2, anim="fade", delay=0.1)]
    for k, (col, lab) in enumerate([("#2F9E44", "1레인"), ("#E03131", "2레인"), ("#2F9E44", "3레인")]):
        y = 586 + k * 86
        els += [S(p, 150, y, 56, 56, col, shape="ellipse", step=2, anim="pop", dur=0.4, delay=0.15 + k * 0.1),
                T(p, 230, y, 300, 56, lab, fs=28, color=INK, weight=700, valign="middle", lh=1.1, step=2, anim="fade", delay=0.15 + k * 0.1)]
    els.append(T(p, 520, 600, 400, 200, "어느 레인이<br>문제인지<br>색이 안 보이면<br>알 수 없다", fs=26, color=RED, weight=700, lh=1.45, step=2, anim="fade", delay=0.5))
    els += [D.card(p, 980, 506, 830, 360, step=3, anim="rise", dur=0.5, stroke=NAVY, sw=3),
            T(p, 1008, 520, 700, 44, "색 + 모양 + 글자", fs=28, color=ORG, weight=800, step=3, anim="fade", delay=0.1)]
    for k, (col, sym, lab, stt) in enumerate([("#1E8E5A", "●", "1레인", "정상"), ("#C0392B", "■", "2레인", "면체 누설 — 교체"), ("#1E8E5A", "●", "3레인", "정상")]):
        y = 586 + k * 86
        els += [T(p, 1016, y, 60, 56, sym, fs=40, color=col, weight=800, align="center", valign="middle", lh=1.0, step=3, anim="pop", dur=0.4, delay=0.15 + k * 0.1),
                T(p, 1090, y, 150, 56, lab, fs=28, color=INK, weight=700, valign="middle", lh=1.1, step=3, anim="fade", delay=0.15 + k * 0.1),
                T(p, 1250, y + 4, 530, 48, stt, fs=26, color=WHITE if k == 1 else col, weight=800, valign="middle", lh=1.1, fill=col if k == 1 else None, radius=8, pad=12 if k == 1 else 0, step=3, anim="fade", delay=0.2 + k * 0.1)]
    els += D.band(p, "색을 지워도 뜻이 남는지 — 모양과 글자로 한 번 더 적습니다", 4, y=892)
    return D.slide("cvd", els, D.light_bg(n),
        "[클릭] 1 여덟 색, 2 색만, 3 색 + 모양 + 글자, 4 결론 띠. 레인 예시는 가상.\n"
        "[제3자 자료 · 검색 요약] Okabe–Ito 묶음: 검정 #000000 · 주황 #E69F00 · 하늘 #56B4E9 · 청록 #009E73 · 노랑 #F0E442 · 파랑 #0072B2 · 주홍 #D55E00 · 붉은 보라 #CC79A7 — Okabe & Ito 「Color Universal Design」(2008, jfly.uni-koeln.de/color), Wong(2011, Nature Methods)로 널리 알려짐. HEX 는 R 꾸러미(see · colorblindr) 문서 등 여러 곳에서 같은 값으로 확인(검색 요약, 원 누리집은 직접 열지 못함).\n"
        "[주의] 노랑 #F0E442 · 하늘 #56B4E9 는 흰 바탕 위 글자색으로는 대비가 모자라다 — 면 · 선 · 점에 쓰고 글자는 따로 적는다(계산: 노랑↔흰 %s, 하늘↔흰 %s).\n"
        "[우리 판단] 색 + 모양 + 글자 예시. [확인 필요] 색각 이상 비율 숫자는 이 장에 넣지 않았다(출처를 확인하지 못함).\n" % (crs("#F0E442", "#FFFFFF"), crs("#56B4E9", "#FFFFFF")) + SCOPE + "\n" + ORIGIN)


@D.add
def safety(n, N):
    p = "sf"; els = D.chrome(n, N, "안전색 — 색에 이미 뜻이 있다") + [D.H1(p, "빨강은 이미 ‘금지 · 소방’이라는 뜻을 갖고 있습니다")]
    rows = [("#B3261E", "빨강", "금지 · 소방 설비", "하지 말 것, 소화기 · 소화전 자리"), ("#F2B600", "노랑", "경고", "조심할 위험이 있다"),
            ("#1E8E5A", "초록", "안전 상태", "비상구 · 대피 · 응급처치 자리"), ("#1F5FBF", "파랑", "지시", "반드시 해야 할 것(보호구 착용 등)")]
    for k, (col, nm, mean, ex) in enumerate(rows):
        x = 110 + k * 430
        els += [D.card(p, x, 240, 410, 340, step=k + 1, anim="rise", dur=0.5),
                S(p, x + 24, 264, 362, 130, col, shape="round", radius=12, html=nm, fs=44, color=ink_on(col), step=k + 1, anim="zoom", dur=0.5, delay=0.1),
                T(p, x + 24, 416, 362, 56, mean, fs=34, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 24, 478, 362, 90, ex, fs=26, color=INK, weight=500, lh=1.5, step=k + 1, anim="fade", delay=0.25)]
    els.append(T(p, 110, 594, 1700, 40, "뜻은 ISO 3864-1 의 안전색(검색 요약). 색 면은 화면용 근사색 — 실제 표지 색은 규격의 색 번호를 따른다", fs=24, color=MUT, weight=600, step=4, anim="fade", delay=0.4))
    use = [("교안에서", "빨강은 <b>위험 · 금지 · 오류</b>에만.<br>강조는 주황 · 남색으로 한다"), ("그래프에서", "빨강 막대 = ‘나쁨’으로 읽힌다.<br>뜻이 없으면 회색 + 강조색 하나"), ("안전표지 그림은", "임의로 색을 바꾸지 않는다.<br>표지는 규격 그림을 그대로 쓴다")]
    for k, (a, d) in enumerate(use):
        x = 110 + k * 580
        els += [T(p, x, 656, 180, 190, a, fs=26, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=12, pad=0, lh=1.2, step=5, anim="rise", dur=0.5, delay=k * 0.12),
                T(p, x + 204, 656, 356, 190, d, fs=26, color=INK, weight=500, valign="middle", lh=1.5, step=5, anim="fade", delay=0.1 + k * 0.12)]
    els += D.band(p, "빨강을 강조색으로 쓰면 진짜 경고가 나올 때 힘을 잃습니다", 6, y=884)
    return D.slide("safety", els, D.light_bg(n),
        "[클릭] 1~4 색 네 가지, 5 우리 자료에 잇기, 6 결론 띠.\n"
        "[제3자 자료 · 검색 요약] ISO 3864-1(2011판 기준 요약): 빨강 = 금지 · 소방 설비(Prohibition / Fire equipment, 대비색 흰색), 노랑 = 경고(Warning), 초록 = 안전 상태(Safe condition), 파랑 = 지시(Mandatory action, 대비색 흰색). 색은 RAL 번호로 든다고 함(신호 노랑 RAL 1003 · 신호 빨강 RAL 3001 · 신호 파랑 RAL 5005 · 신호 초록 RAL 6032 — 위키백과 요약). 1984년판은 배정이 달랐다 — 옛 표를 쓰지 않는다.\n"
        "[확인 필요] 규격 원문(ISO · KS)은 유료라 읽지 못했다. 우리나라 대응 규격 번호(KS S ISO 3864-1)와 「산업안전보건법 시행규칙」 안전보건표지의 색 기준은 이 교안에서 확인하지 못함 — 실제 표지를 만들 때는 법령 원문을 본다. 화면의 HEX 는 규격 색이 아니라 화면용 근사색.\n"
        "[우리 판단] ‘교안에서 · 그래프에서 · 안전표지 그림은’ 세 줄.\n" + SCOPE + "\n" + ORIGIN)


@D.add
def printing(n, N):
    p = "pr"; els = D.chrome(n, N, "인쇄 · 흑백 복사 — 색은 밝기로 바뀐다") + [D.H1(p, "밝기가 같은 색은 흑백 복사에서 한 색이 됩니다")]
    sets = [("same", "색으로만 나눈 그래프", "주황 · 초록 · 파랑 — 화면에서는 잘 갈린다", False), ("apart", "밝기를 벌리고 값을 적은 그래프", "진한 남색 · 주황 · 옅은 회색 + 이름 · 값", True)]
    for k, (key, t, d, good) in enumerate(sets):
        x = 110 + k * 870; st = k * 2 + 1
        els += [D.card(p, x, 236, 830, 500, step=st, anim="rise", dur=0.55, stroke=NAVY if good else LINE, sw=3 if good else 2),
                T(p, x + 24, 250, 780, 44, t, fs=30, color=ORG if good else NAVY, weight=800, step=st, anim="fade", delay=0.1),
                T(p, x + 24, 298, 780, 40, d, fs=24, color=MUT, weight=600, step=st, anim="fade", delay=0.15),
                IMG(p, x + 24, 350, 380, 214, "sk-print-%s-0.jpg" % key, radius=8, sw=1, step=st, anim="fade", delay=0.2),
                T(p, x + 24, 572, 380, 40, "색 화면", fs=24, color=MUT, weight=700, align="center", step=st, anim="fade", delay=0.2),
                T(p, x + 400, 350, 30, 214, "›", fs=44, color=MUT, weight=800, align="center", valign="middle", lh=1.0, step=st + 1, anim="fade"),
                IMG(p, x + 426, 350, 380, 214, "sk-print-%s-1.jpg" % key, radius=8, sw=1, step=st + 1, anim="fade", dur=0.6),
                T(p, x + 426, 572, 380, 40, "흑백으로 바꾼 모습", fs=24, color=MUT, weight=700, align="center", step=st + 1, anim="fade"),
                T(p, x + 24, 622, 780, 100, ("세 막대가 <b>같은 회색</b>이 된다.<br>범례가 색 이름이면 읽을 길이 없다." if not good else "막대가 <b>진함 · 중간 · 옅음</b>으로 갈린다.<br>이름과 값이 막대에 붙어 있어 범례가 필요 없다."),
                  fs=27, color=RED if not good else INK, weight=600, lh=1.55, step=st + 1, anim="fade", delay=0.2)]
    els.append(T(p, 110, 756, 1700, 100, "<b>확인하는 법</b> — 인쇄 미리 보기를 ‘흑백’으로 바꿔 본다 · 화면을 찍어 휴대전화 사진 편집의 흑백 필터로 본다", fs=26, color=INK, weight=500, valign="middle", fill=PALE, radius=12, pad=24, lh=1.4, step=5, anim="rise", dur=0.5))
    els += D.band(p, "인쇄할 자료는 흑백으로 한 번 바꿔 보고 내보냅니다", 6, y=884)
    return D.slide("printing", els, D.light_bg(n),
        "[클릭] 1 왼쪽 색 화면, 2 왼쪽 흑백, 3 오른쪽 색 화면, 4 오른쪽 흑백, 5 확인하는 법, 6 결론 띠. 그래프 숫자는 예시(가상).\n"
        "[실제 견본] 오른쪽 그림은 같은 그림에 브라우저의 회색조 변환(CSS filter: grayscale)을 건 것. 왼쪽 세 색(#E8590C · #1E8E5A · #3C78D6)은 그 변환에서 밝기가 거의 같도록 일부러 고른 색이다. 실제 복사기 · 프린터의 흑백 변환은 기기마다 조금씩 다르다[확인 필요 — 우리 복합기로 출력해 보지 않음].\n"
        "[우리 판단] 흑백으로 가는 자료는 ① 밝기를 세 단계 이상 벌리고 ② 이름 · 값을 그림에 직접 적는다. 「인쇄 한 장」 스킨의 강조색(#9A4A06)은 회색으로 바뀌어도 글자로 읽히도록 어둡게 잡은 것.\n" + SCOPE + "\n" + ORIGIN)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "색이 늘수록 메시지는 흐려집니다")]
    items = [("색을 다섯 가지 넘게", "회색 + 강조색 하나로 줄인다", "색이 많으면 어느 줄이 중요한지 사라진다"), ("순검정 · 순백의 큰 면", "먹남색 글자 + 아주 옅은 바탕", "대비가 가장 센 짝이라 오래 보면 눈이 부시다"),
             ("채도 높은 색끼리 맞대기", "한쪽은 무채색 · 남색으로 받친다", "두 색의 경계가 떨려 보여 글자가 안 읽힌다"), ("뜻 없는 색 구분", "같은 것은 같은 색, 다른 하나만 강조", "항목마다 색이 다르면 청중은 색의 뜻을 찾는다")]
    for k, (bad, good, why) in enumerate(items):
        r, c = divmod(k, 2); x = 110 + c * 870; y = 236 + r * 318; st = k + 1
        els += [D.card(p, x, y, 830, 300, step=st, anim="rise", dur=0.5),
                IMG(p, x + 20, y + 20, 385, 179, "sk-dont-%d-a.jpg" % (k + 1), radius=8, sw=1, step=st, anim="fade", delay=0.1),
                IMG(p, x + 425, y + 20, 385, 179, "sk-dont-%d-b.jpg" % (k + 1), radius=8, sw=2, stroke=NAVY, step=st, anim="fade", delay=0.25),
                T(p, x + 20, y + 206, 385, 40, "<b>×</b> " + bad, fs=25, color=RED, weight=700, lh=1.35, step=st, anim="fade", delay=0.15),
                T(p, x + 425, y + 206, 390, 40, "<b>○</b> " + good, fs=25, color=NAVY, weight=700, lh=1.35, step=st, anim="fade", delay=0.3),
                T(p, x + 20, y + 250, 790, 40, why, fs=24, color=MUT, weight=600, lh=1.3, step=st, anim="fade", delay=0.35)]
    els += D.band(p, "넣을 색이 아니라 뺄 색을 먼저 찾습니다", 5, y=892)
    return D.slide("donts", els, D.light_bg(n),
        "[클릭] 1~4 하지 말 것과 바꾼 모습, 5 결론 띠.\n"
        "[우리 판단] 네 가지 모두 우리 기준이다. ① 색이 많으면 어느 것이 중요한지 사라진다(레퍼런스 003 과 같은 원리) ② 순검정 #000000 과 순백 #FFFFFF 의 큰 면은 대비가 21 : 1 로 가장 세서 오래 보면 눈이 부시다 — 대비 기준(4.5)은 넉넉히 넘기되 양 끝 값은 피한다 ③ 채도 높은 빨강 · 파랑을 맞대면 경계가 떨려 보인다(견본: 빨강 위 파랑 글자, 대비 %s) ④ 항목마다 색이 다르면 청중은 색의 뜻을 찾는다.\n"
        "[참고] CLAUDE.md 의 앱 화면 기준(보라 · 파랑 그라데이션, 빛 번짐 금지 · 강조색 하나)과 같은 방향.\n" % crs("#1E40FF", "#E11D2E") + SCOPE + "\n" + ORIGIN)


@D.add
def prompts(n, N):
    p = "pt"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "스킨 이름과 역할을 말하면 색이 한 번에 정해집니다")]
    ps = [("스킨으로 시키기", "이 교안은 「결재 남색」 스킨으로 만들어 줘.\n주색 #0B1B33 · 보조 #4A5A75 · 강조 #E8590C · 바탕 #FFFFFF · 글자 #1B2B44 · 경고 #C0392B.\n강조색은 장마다 한 곳(결론 띠나 핵심 숫자)에만 써 줘."),
          ("대비 점검 시키기", "이 교안의 글자색 ↔ 바탕색 대비를 모두 계산해서\n4.5 : 1 아래인 곳을 장 번호와 함께 표로 알려 줘.\n고칠 때는 색을 바꾸지 말고 같은 색의 더 진한 단계로 내려 줘."),
          ("흑백 · 색각 이상 점검", "이 그래프를 흑백으로 바꾼 그림도 같이 보여 줘.\n막대가 밝기만으로 구분되지 않으면 밝기를 벌리고,\n범례 대신 이름과 값을 막대에 직접 적어 줘.")]
    for k, (t, code) in enumerate(ps):
        y = 250 + k * 208
        els += [D.tag(p, 110, y + 6, 300, t, fill=NAVY if k else ORG, step=k + 1, anim="fade"),
                D.code(p, 430, y, 1380, 184, code.replace("\n", "<br>"), fs=26, step=k + 1, anim="rise", dur=0.5, delay=0.1)]
    els += D.band(p, "색 이름(HEX)까지 적어 주면 다음 교안에서도 같은 색이 나옵니다", 4, y=892)
    return D.slide("prompts", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 지시문, 4 결론 띠.\n[쓰는 법] 지시문은 그대로 복사해 Claude 에게 준다. 스킨 이름은 이 교안 5~10장의 이름을 쓴다. 대비 계산은 tools/ref-daily/dlib.py 의 contrast() 와 같은 식(WCAG 2.x)이다.\n[우리 판단] 지시문 세 개는 이 교안에서 새로 쓴 것.\n" + SCOPE + "\n" + ORIGIN)


@D.add
def sources(n, N):
    p = "sc"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "숫자는 계산했고, 기준은 검색 요약으로 확인했습니다")]
    rows = [("직접 계산", "대비 숫자 전부 — WCAG 2.x 상대 휘도 식(tools/ref-daily/dlib.py), 소수 첫째 자리 버림", GRN),
            ("직접 읽음", "디자인스킨 허브 스킨 갤러리 자료(갈래 30 × 10 = 300, 구조만 참고) · 이 저장소의 색 기록(CLAUDE.md · lib.py)", NAVY),
            ("검색 요약", "W3C WCAG 2.1 Understanding 1.4.3 · 1.4.6 / Okabe & Ito Color Universal Design(2008) · Wong(2011)", "#9A4A06"),
            ("검색 요약", "ISO 3864-1 안전색의 뜻(위키백과 요약) / ANSI/INFOCOMM 3M-2011 투사 화면 대비(노트에만)", "#9A4A06"),
            ("확인 못 함", "실제 빔프로젝터 · 복합기 출력 · 휴대전화 · KS 대응 규격과 안전보건표지 법령 원문 · 색각 이상 비율", RED),
            ("우리 판단", "새로 고른 스킨의 색(꼬리표 「제안」) · 60-30-10 어림 · 강의실 대처 · 하지 말 것 네 가지", "#7A8699")]
    for k, (a, d, col) in enumerate(rows):
        y = 240 + k * 104
        els += [D.tag(p, 110, y + 26, 190, a, fill=col, step=1 if k < 2 else 2 if k < 4 else 3, anim="fade", delay=(k % 2) * 0.1),
                T(p, 324, y, 1486, 92, d, fs=25, color=INK, weight=500, valign="middle", lh=1.4, step=1 if k < 2 else 2 if k < 4 else 3, anim="fade", delay=0.05 + (k % 2) * 0.1)]
    els += D.band(p, "쓰기 전에 우리 강의실 화면과 복합기로 한 번 확인합니다", 4, y=884)
    return D.slide("sources", els, D.light_bg(n),
        "[클릭] 1 계산 · 직접 읽음, 2 검색 요약, 3 확인 못 함 · 우리 판단, 4 결론 띠.\n"
        "[출처 주소] w3.org/WAI/WCAG21/Understanding/contrast-minimum · contrast-enhanced / jfly.uni-koeln.de/color(Okabe & Ito, 직접 열지 못함) / en.wikipedia.org/wiki/ISO_3864 / webstore.ansi.org(ANSI/INFOCOMM 3M-2011 소개) / design.duonhub.kr/skins.html.\n"
        "[검사한 화면] 생성 뒤 1920×1080 전 장, 1366×768 · 844×390 · 390×844 일부 장을 캡처로 확인. 실제 휴대전화 · 사파리 · 빔프로젝터는 확인하지 못함.\n"
        "[엔진에 없는 효과(제안)] ① 색 칩을 누르면 HEX 가 복사되는 요소 ② 그림 요소의 흑백 전환을 클릭으로 켜고 끄기(지금은 gray 값이 고정) ③ 글상자 색 ↔ 바탕 대비를 편집 화면에서 숫자로 보여 주기.\n" + SCOPE + "\n" + ORIGIN)


if __name__ == "__main__":
    import sys
    if "--no-tiles" not in sys.argv: make_tiles()
    D.save()
