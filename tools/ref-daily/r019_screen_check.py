#!/usr/bin/env python3
# 레퍼런스 019 · 화면 품질 점검표 10 — 2026-12-25 (사용자 요청: 두온교육 강의실의 「화면 품질 점검표」를 레퍼런스로 + 쉬운 예시)
# 자료: 두온교육 강의실(인천소방학교 역량강화교육 2026. 12. 17.) 3교시 「화면 품질 점검표」 10항목 — duonedu.net/edu/26/12/17-fire/learn.html#checkui (2026-12-25 원문 읽음).
# 항목 이름 · 확인할 것은 그 표를 따랐고, 걸린 화면 ↔ 고친 화면 견본 · 소방학교 예시 · 「시킬 말」 · 우리 자료에 옮기는 법은 이 교안에서 새로 만든 것(우리 판단).
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from dlib import *

NO = "019"
D = Deck(NO, "레퍼런스 %s · 화면 품질 점검표 10 — 걸린 화면과 고친 화면으로 보기" % NO,
         "만든 화면을 열 가지로 살피고, 걸린 것은 한 번에 하나씩 고쳐 달라고 하기", "레퍼런스 %s · 화면 품질 점검표 10" % NO)
T, S = D.T, D.S
RED = "#B23A2E"; GRN = "#1E7A4E"; SOFT = "#F6F8FB"
SRC = "[출처] 두온교육 강의실(인천소방학교 역량강화교육 2026. 12. 17.) 3교시 다듬기 「화면 품질 점검표」 10항목 — duonedu.net/edu/26/12/17-fire/learn.html#checkui, 2026-12-25 원문을 읽음."
SCOPE = "[확인 범위] 항목 이름과 「확인할 것」은 그 표 그대로. 걸린 화면 · 고친 화면 견본, 소방학교 예시, 「시킬 말」은 이 교안에서 새로 그리고 쓴 것(우리 판단)."

ITEMS = [("위계", "3초 안에 가장 중요한<br>정보가 보인다"),
         ("주요 단추", "가장 중요한 단추가<br>화면에 1개다"),
         ("색", "강조색이 한두 곳에만<br>있다"),
         ("글자", "크기 단계가 분명하고<br>본문은 16px 이상"),
         ("간격", "묶음 사이가<br>묶음 안보다 넓다"),
         ("부품", "같은 역할의 단추 · 카드는<br>같은 모양이다"),
         ("빈 화면 · 오류", "자료가 없거나 잘못 넣으면<br>다음 할 일을 알려 준다"),
         ("휴대폰", "폭 360px 에서<br>가로로 넘치지 않는다"),
         ("접근성", "대비 4.5:1 · 누름 44px,<br>색만으로 전하지 않는다"),
         ("문구", "단추 이름이<br>할 일을 말한다")]


def btn(p, x, y, w, h, txt, kind="fill", fs=24, **kw):
    """견본 단추 — fill(주황 채움) · line(테두리) · text(글만) · gray"""
    if kind == "fill": return [S(p, x, y, w, h, ORG, txt, fs=fs, color=WHITE, radius=10, weight=800, **kw)]
    if kind == "navy": return [S(p, x, y, w, h, NAVY, txt, fs=fs, color=WHITE, radius=10, weight=800, **kw)]
    if kind == "line": return [S(p, x, y, w, h, WHITE, txt, fs=fs, color=NAVY, radius=10, weight=700, stroke=NAVY, sw=2, **kw)]
    if kind == "gray": return [S(p, x, y, w, h, GRY2, txt, fs=fs, color=INK, radius=10, weight=700, **kw)]
    return [T(p, x, y, w, h, txt, fs=fs, color=MUT, weight=700, align="center", valign="middle", lh=1.0, **kw)]


def bars(p, x, y, w, n, gap=30, h=14, c=GRY2, **kw):
    ws = [1.0, 0.84, 0.93, 0.6, 0.88]
    return [S(p, x, y + i * gap, round(w * ws[i % 5]), h, c, shape="rect", radius=7, **kw) for i in range(n)]


# ---------------------------------------------------------------- 항목별 견본(가로 770 · 세로 300 안에 그린다)
def m1(p, x, y, ok, kw):
    if not ok:
        els = []
        for k, t in enumerate(["공지 2건", "이번 주 일정", "점검 3건 남음", "자료실", "교관 연락처", "지난 기록"]):
            r, c = divmod(k, 3)
            els.append(S(p, x + c * 258, y + 20 + r * 140, 244, 124, SOFT, t, fs=26, color=INK, weight=600, radius=10, stroke=LINE, sw=2, **kw))
        return els
    return [S(p, x, y + 10, 770, 170, NAVY, radius=12, **kw),
            T(p, x + 30, y + 22, 180, 150, "3", fs=120, color="#FFB37A", weight=900, lh=1.2, **kw),
            T(p, x + 150, y + 40, 580, 50, "오늘 남은 장비 점검", fs=28, color="#C9D3E3", weight=600, lh=1.2, **kw),
            T(p, x + 150, y + 92, 580, 60, "3건 — 17시까지", fs=44, color=WHITE, weight=900, lh=1.2, **kw)] + \
           [S(p, x + k * 258, y + 200, 244, 84, SOFT, t, fs=24, color=MUT, weight=600, radius=10, stroke=LINE, sw=2, **kw) for k, t in enumerate(["공지 2건", "이번 주 일정", "자료실"])]


def m2(p, x, y, ok, kw):
    els = [T(p, x, y + 10, 770, 50, "드론 비행 전 점검 — 3기 2조", fs=30, color=NAVY, weight=800, lh=1.2, **kw)] + bars(p, x, y + 84, 700, 4, gap=34, **kw)
    names = ["점검 저장", "임시 저장", "인쇄", "취소"]
    for k, t in enumerate(names):
        kind = "fill" if (not ok or k == 0) else ("line" if k == 1 else "text")
        els += btn(p, x + k * 194, y + 226, 180, 64, t, kind, **kw)
    return els


def m3(p, x, y, ok, kw):
    cols = ["#C0392B", "#2B6FD6", "#1E8E5A", "#7B3FB5", "#E8590C", "#0E8C8C"]
    names = ["수료 42", "미수료 6", "보조교관 8", "기체 12", "기한 지남 2", "이번 달 3회"]
    els = []
    for k, t in enumerate(names):
        r, c = divmod(k, 3); hot = k == 4
        if ok: fill, col, st = (ORG, WHITE, None) if hot else (SOFT, INK, LINE)
        else: fill, col, st = cols[k], WHITE, None
        o = dict(kw);
        if st: o.update(stroke=st, sw=2)
        els.append(S(p, x + c * 258, y + 20 + r * 140, 244, 124, fill, t, fs=27, color=col, weight=800, radius=10, **o))
    return els


def m4(p, x, y, ok, kw):
    if not ok:
        return [T(p, x, y + 20, 770, 270, "실무교육 3기 안내<br>일정<br>12. 28.(월) 09:00 실기교육장 집결<br>준비물<br>기동복 · 안전화 · 신분증", fs=26, color=INK, weight=500, lh=1.9, **kw)]
    return [T(p, x, y + 6, 770, 70, "실무교육 3기 안내", fs=50, color=NAVY, weight=900, lh=1.2, **kw),
            T(p, x, y + 92, 770, 44, "일정", fs=32, color=NAVY, weight=800, lh=1.2, **kw),
            T(p, x, y + 138, 770, 40, "12. 28.(월) 09:00 실기교육장 집결", fs=25, color=INK, weight=500, lh=1.3, **kw),
            T(p, x, y + 200, 770, 44, "준비물", fs=32, color=NAVY, weight=800, lh=1.2, **kw),
            T(p, x, y + 246, 770, 40, "기동복 · 안전화 · 신분증", fs=25, color=INK, weight=500, lh=1.3, **kw)]


def m5(p, x, y, ok, kw):
    rows = [("교육생", True), ("성명 · 소속", False), ("연락처", False), ("기체", True), ("기종 · 번호", False), ("배터리 잔량", False)]
    els = []; yy = y + 8
    for k, (t, head) in enumerate(rows):
        if ok and head and k: yy += 44
        if head: els.append(T(p, x, yy, 360, 40, t, fs=27, color=NAVY, weight=800, lh=1.2, **kw))
        else:
            els += [T(p, x, yy, 220, 40, t, fs=24, color=MUT, weight=600, lh=1.3, **kw),
                    S(p, x + 230, yy + 2, 330, 34, SOFT, shape="rect", radius=6, stroke=LINE, sw=2, **kw)]
        yy += 46 if not ok else 42
    if ok:
        els += [S(p, x + 600, y + 134, 4, 44, ORG, shape="rect", radius=2, **kw),
                T(p, x + 616, y + 136, 160, 40, "넓게", fs=26, color=ORG, weight=800, lh=1.2, **kw),
                T(p, x + 600, y + 52, 170, 40, "좁게", fs=24, color=MUT, weight=700, lh=1.2, **kw)]
    return els


def m6(p, x, y, ok, kw):
    els = [T(p, x, y + 6, 770, 40, "세 화면의 「다음」 단추", fs=25, color=MUT, weight=700, lh=1.2, **kw)]
    for k, t in enumerate(["1 신청", "2 서류", "3 확인"]):
        cx = x + k * 258
        els += [S(p, cx, y + 56, 244, 232, SOFT, radius=10, stroke=LINE, sw=2, **kw),
                T(p, cx + 18, y + 68, 210, 40, t, fs=25, color=NAVY, weight=800, lh=1.2, **kw)] + bars(p, cx + 18, y + 122, 200, 2, gap=30, **kw)
        if ok: els += btn(p, cx + 18, y + 204, 208, 62, "다음", "fill", fs=26, **kw)
        elif k == 0: els += btn(p, cx + 18, y + 204, 208, 62, "다음", "fill", fs=26, **kw)
        elif k == 1: els.append(S(p, cx + 70, y + 208, 156, 54, "#2B6FD6", "다음 →", fs=24, color=WHITE, radius=27, weight=700, **kw))
        else: els.append(S(p, cx + 18, y + 216, 120, 46, WHITE, "NEXT", fs=24, color=GRN, radius=0, weight=800, stroke=GRN, sw=3, **kw))
    return els


def m7(p, x, y, ok, kw):
    els = [S(p, x, y + 6, 376, 284, SOFT, radius=10, stroke=LINE, sw=2, **kw), S(p, x + 394, y + 6, 376, 284, SOFT, radius=10, stroke=LINE, sw=2, **kw),
           T(p, x + 18, y + 16, 340, 38, "빈 화면", fs=24, color=MUT, weight=700, lh=1.2, **kw), T(p, x + 412, y + 16, 340, 38, "잘못 넣었을 때", fs=24, color=MUT, weight=700, lh=1.2, **kw)]
    if not ok:
        els += [T(p, x + 18, y + 120, 340, 50, "자료 없음", fs=30, color=GRY, weight=700, align="center", lh=1.2, **kw),
                S(p, x + 412, y + 70, 340, 50, WHITE, "25/12", fs=24, color=INK, radius=6, stroke=RED, sw=3, weight=600, **kw),
                T(p, x + 412, y + 136, 340, 44, "오류", fs=28, color=RED, weight=800, lh=1.2, **kw)]
    else:
        els += [T(p, x + 18, y + 64, 340, 84, "아직 점검 기록이<br>없습니다", fs=28, color=NAVY, weight=800, align="center", lh=1.35, **kw)] + \
               btn(p, x + 48, y + 176, 280, 64, "첫 점검 기록하기", "fill", **kw) + \
               [S(p, x + 412, y + 70, 340, 50, WHITE, "25/12", fs=24, color=INK, radius=6, stroke=RED, sw=3, weight=600, **kw),
                T(p, x + 412, y + 132, 344, 130, "날짜를 다시 넣어 주세요<br>예: 2026. 12. 25.", fs=25, color=RED, weight=700, lh=1.5, **kw)]
    return els


def m8(p, x, y, ok, kw):
    px = x + 40
    els = [S(p, px, y, 300, 296, WHITE, radius=22, stroke=NAVY, sw=5, **kw),
           T(p, px, y + 12, 300, 36, "폭 360px", fs=24, color=MUT, weight=700, align="center", lh=1.2, **kw)]
    if not ok:
        els += [S(p, px + 18, y + 58, 560, 50, NAVY, "기수 · 성명 · 소속 · 계급 · 수료", fs=24, color=WHITE, radius=6, weight=700, **kw)]
        els += [S(p, px + 18, y + 114 + k * 56, 560, 48, SOFT, shape="rect", radius=6, stroke=LINE, sw=2, **kw) for k in range(3)]
        els += [S(p, px + 300, y + 40, 6, 250, RED, shape="rect", radius=3, **kw),
                T(p, px + 330, y + 236, 400, 60, "← 여기서부터 화면 밖", fs=26, color=RED, weight=800, lh=1.2, **kw)]
    else:
        for k, (a, b) in enumerate([("3기 · 김○○", "수료"), ("3기 · 이○○", "수료"), ("3기 · 박○○", "미수료")]):
            els += [S(p, px + 18, y + 56 + k * 76, 264, 66, SOFT, radius=8, stroke=LINE, sw=2, **kw),
                    T(p, px + 30, y + 56 + k * 76, 160, 66, a, fs=24, color=INK, weight=700, valign="middle", lh=1.1, **kw),
                    T(p, px + 180, y + 56 + k * 76, 94, 66, b, fs=24, color=NAVY if k < 2 else ORG, weight=800, align="right", valign="middle", lh=1.1, **kw)]
        els += [T(p, x + 380, y + 70, 380, 160, "표를 카드로 바꿔<br>세로로 쌓음<br>— 옆으로 밀 일이 없음", fs=26, color=NAVY, weight=700, lh=1.5, **kw)]
    return els


LOW = "#A9B4C6"
def m9(p, x, y, ok, kw):
    els = []
    heads = ["대비", "누르는 곳", "색만으로"]
    for k, h in enumerate(heads):
        cx = x + k * 258
        els += [S(p, cx, y + 6, 244, 284, SOFT, radius=10, stroke=LINE, sw=2, **kw), T(p, cx + 16, y + 14, 212, 38, h, fs=24, color=MUT, weight=700, lh=1.2, **kw)]
    c = LOW if not ok else INK
    els += [S(p, x + 16, y + 66, 212, 110, WHITE, "집결 09:00", fs=30, color=c, radius=8, weight=700, stroke=LINE, sw=2, **kw),
            T(p, x + 16, y + 190, 212, 80, "%.1f : 1" % contrast(c, WHITE), fs=40, color=RED if not ok else GRN, weight=900, align="center", lh=1.2, **kw)]
    s = 26 if not ok else 64
    els += [S(p, x + 258 + 122 - s // 2, y + 120 - s // 2, s, s, NAVY, "" if not ok else "×", fs=34, color=WHITE, radius=6, weight=800, **kw),
            T(p, x + 258 + 16, y + 190, 212, 80, "24px" if not ok else "44px", fs=40, color=RED if not ok else GRN, weight=900, align="center", lh=1.2, **kw)]
    for j, (col, word) in enumerate([("#1E8E5A", "정상"), ("#C0392B", "고장")]):
        yy = y + 76 + j * 70
        els.append(S(p, x + 516 + 30, yy, 40, 40, col, "", fs=26, color=WHITE, radius=20, weight=900, **kw))
        els.append(T(p, x + 516 + 86, yy - 4, 150, 48, ("3호기" if j == 0 else "7호기") + ("" if not ok else " " + word), fs=25, color=INK, weight=700, valign="middle", lh=1.1, **kw))
    els.append(T(p, x + 516 + 16, y + 214, 212, 50, "색뿐" if not ok else "색 + 글", fs=32, color=RED if not ok else GRN, weight=900, align="center", lh=1.2, **kw))
    return els


def m10(p, x, y, ok, kw):
    pairs = [("확인", "점검 저장"), ("제출", "신청서 보내기"), ("OK", "기체 3대 반납")]
    q = ["점검표를 다 채운 뒤", "교육 신청서를 쓴 뒤", "훈련이 끝난 뒤"]
    els = []
    for k, (a, b) in enumerate(pairs):
        yy = y + 14 + k * 96
        els.append(T(p, x, yy, 360, 72, q[k], fs=26, color=INK, weight=600, valign="middle", lh=1.2, **kw))
        els += btn(p, x + 380, yy, 330, 72, b if ok else a, "fill" if k == 0 else "navy", fs=28, **kw)
    return els


MOCK = [m1, m2, m3, m4, m5, m6, m7, m8, m9, m10]
PAGES = [
    ("가장 중요한 정보 하나가 3초 안에 보여야 합니다", "모두 같은 크기 — 무엇부터 볼지 모름", "남은 점검 3건이 먼저 보임",
     "화면을 3초만 보고 눈을 감는다. 무엇이 기억나는가?", "이 화면에서 가장 중요한 정보는\n「오늘 남은 점검 건수」야.\n그것만 가장 크게, 나머지는 작게 해 줘.",
     "크기가 같으면 중요도도 같아 보입니다 — 하나만 키웁니다"),
    ("가장 중요한 단추는 화면에 하나만 둡니다", "주황 단추 넷 — 어느 것이 끝내는 단추인가", "채운 단추는 「점검 저장」 하나",
     "색을 채운 단추를 센다. 2개 이상이면 걸림", "주요 단추는 「점검 저장」 하나만\n색을 채워 줘. 나머지는 테두리만\n있거나 글만 있는 단추로 바꿔 줘.",
     "채운 단추가 둘이면 사람은 멈춥니다 — 끝내는 단추 하나만 채웁니다"),
    ("강조색은 한두 곳에만 씁니다", "칸마다 다른 색 — 전부 강조 = 강조 없음", "주황은 「기한 지남 2」 한 곳",
     "회색 아닌 색이 칠해진 곳을 센다. 3곳 이상이면 걸림", "색은 회색 계열 + 강조색 하나로\n줄여 줘. 강조색은 지금 조치가\n필요한 「기한 지남」에만 써 줘.",
     "색이 많을수록 눈은 갈 곳을 잃습니다 — 조치가 필요한 곳에만 씁니다"),
    ("글자는 크기 단계가 보이고, 본문은 16px 이상입니다", "제목 · 소제목 · 본문이 같은 크기", "제목 › 소제목 › 본문 세 단계",
     "제목 · 소제목 · 본문을 손가락으로 짚을 수 있는가? 본문이 16px 이상인가?", "글자 크기를 제목 · 소제목 · 본문\n세 단계로 나누고, 본문은\n16px 이상으로 해 줘.",
     "크기 단계가 곧 차례입니다 — 세 단계면 충분합니다"),
    ("묶음 사이는 넓게, 묶음 안은 좁게 띄웁니다", "줄 간격이 모두 같음 — 어디서 끊기는지 모름", "교육생 묶음 / 기체 묶음이 갈림",
     "선 · 상자 없이 간격만으로 묶음이 갈리는가?", "관련 있는 칸끼리 가깝게 붙이고,\n묶음과 묶음 사이는 그 두 배\n이상 띄워 줘.",
     "가까우면 한 묶음으로 읽습니다 — 선을 긋기 전에 간격부터 벌립니다"),
    ("같은 역할이면 같은 모양으로 만듭니다", "화면마다 「다음」 단추의 색 · 모양 · 자리가 다름", "세 화면의 「다음」이 같은 모양 · 같은 자리",
     "같은 일을 하는 단추 · 카드를 나란히 놓으면 똑같은가?", "「다음」 단추를 모든 화면에서\n같은 색 · 같은 크기 · 같은 자리로\n통일해 줘.",
     "모양이 다르면 다른 기능으로 압니다 — 한 번 배우면 끝까지 통하게"),
    ("빈 화면과 오류는 다음 할 일을 알려 줍니다", "「자료 없음」 · 「오류」 — 그래서 무엇을 하라는지 없음", "무슨 상태인지 + 다음에 할 일",
     "자료를 다 지워 본다. 일부러 틀리게 넣어 본다. 다음 할 일이 보이는가?", "자료가 없을 때는 무슨 상태인지와\n시작 단추를, 잘못 넣었을 때는\n어떻게 고치는지 예시와 함께 보여 줘.",
     "막힌 곳에서 사람이 떠납니다 — 상태 한 줄 + 다음 할 일 하나"),
    ("휴대폰 폭 360px 에서 가로로 넘치지 않습니다", "표가 화면 밖으로 나감 — 옆으로 밀어야 보임", "카드로 쌓아 한 화면 안에",
     "창을 가장 좁게 줄인다. 아래에 가로 막대가 생기는가?", "폭 360px 에서 가로로 넘치지\n않게 해 줘. 표는 휴대폰에서\n카드 모양으로 세로로 쌓아 줘.",
     "교육생은 휴대폰으로 엽니다 — 가장 좁은 폭에서 먼저 봅니다"),
    ("흐린 글 · 작은 단추 · 색뿐인 표시를 없앱니다", "흐린 글 · 작은 단추 · 색으로만 구분", "진한 글 · 큰 단추 · 색 + 글",
     "대비 4.5:1 이상인가? 누르는 곳이 44px 이상인가? 흑백으로 봐도 뜻이 통하는가?", "글자 대비를 4.5:1 이상, 누르는\n곳을 44px 이상으로 하고, 상태는\n색과 함께 글로도 적어 줘.",
     "햇빛 아래 · 장갑 낀 손 · 흑백 인쇄에서도 통해야 합니다"),
    ("단추 이름은 누르면 일어날 일을 말합니다", "「확인」 · 「제출」 · 「OK」 — 누르면 무슨 일이?", "누르면 일어날 일이 이름에",
     "단추 이름만 따로 읽어도 무슨 일이 일어나는지 아는가?", "단추 이름을 「확인」 · 「제출」\n대신 「점검 저장」처럼 하는 일을\n말하는 이름으로 바꿔 줘.",
     "「확인」은 아무것도 말하지 않습니다 — 「무엇을 + 어떻게」로 적습니다"),
]


# ---------------------------------------------------------------- 1 표지
@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · %s · 화면 점검 · 2026. 12. 25." % NO, fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1000, 380, "만든 화면,<br>열 가지만<br>살펴봅니다", fs=92, color=WHITE, weight=900, lh=1.2, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 650, 1000, 100, "화면 품질 점검표 10항목 — 항목마다<br>걸린 화면과 고친 화면을 나란히 놓고 봅니다", fs=30, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    for k, (name, _) in enumerate(ITEMS):
        r, c = divmod(k, 2); x = 1200 + c * 310; y = 230 + r * 120; dl = round(0.6 + k * 0.08, 2)
        els += [S(p, x, y, 290, 100, "#14294B", radius=12, stroke="#34496E", sw=2, anim="rise", dur=0.4, delay=dl),
                T(p, x + 16, y, 60, 100, str(k + 1), fs=40, color="#FFB37A", weight=900, valign="middle", lh=1.0, anim="fade", delay=dl),
                T(p, x + 76, y, 206, 100, name, fs=27, color=WHITE, weight=800, valign="middle", lh=1.15, anim="fade", delay=dl)]
    els.append(T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 · 보고 · 화면 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(),
        "[표지] 사용자 요청(2026-12-25): 두온교육 강의실의 「화면 품질 점검표」를 레퍼런스로 만들고 예시로 쉽게.\n"
        "[이 교안] 10항목마다 한 장 — 왼쪽 걸린 화면, 오른쪽 고친 화면, 아래에 스스로 물어볼 질문과 Claude 에게 시킬 말.\n" + SRC + "\n" + SCOPE, tr="fade")


# ---------------------------------------------------------------- 2 한 장 요약
@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 점검 10항목") + [D.H1(p, "화면은 열 가지 질문으로 점검합니다")]
    for k, (name, d) in enumerate(ITEMS):
        r, c = divmod(k, 5); x = 110 + c * 344; y = 240 + r * 320; dl = round(k * 0.06, 2)
        els += [D.card(p, x, y, 324, 300, step=1, anim="rise", dur=0.5, delay=dl),
                T(p, x + 22, y + 14, 110, 84, str(k + 1), fs=64, color=ORG, weight=900, lh=1.2, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 22, y + 100, 290, 50, name, fs=36, color=NAVY, weight=800, lh=1.2, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 22, y + 158, 296, 130, d, fs=26, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15)]
    els += D.band(p, "숫자가 있는 항목은 넷입니다 — 3초 · 1개 · 16px · 360px (+ 접근성 4.5:1 · 44px)", 2)
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 화면이 ‘어딘가 어색하다’고 느낄 때 무엇이 걸렸는지 짚어 주는 열 가지. 위에서부터 차례로 보면 된다.\n[클릭] 1 열 칸, 2 결론 띠.\n"
        "[사실 — 원문] 항목 이름과 확인할 것은 점검표 그대로다(1 위계 ~ 10 문구).\n" + SRC + "\n" + SCOPE)


# ---------------------------------------------------------------- 3 쓰는 법
@D.add
def howto(n, N):
    p = "hw"; els = D.chrome(n, N, "쓰는 법 — 한 번에 하나씩") + [D.H1(p, "걸린 항목은 한 번에 하나씩 고쳐 달라고 합니다")]
    steps = [("1", "화면을 만든다", "먼저 돌아가게 만든다.<br>처음부터 예쁘게 하려 하지 않는다"),
             ("2", "열 가지로 살핀다", "1번부터 차례로.<br>걸린 번호만 적어 둔다"),
             ("3", "하나씩 고친다", "「4번 글자가 걸렸어.<br>본문을 16px 이상으로」"),
             ("4", "다시 본다", "고친 뒤 그 항목과<br>옆 항목이 괜찮은지 확인")]
    for k, (no, t, d) in enumerate(steps):
        x = 110 + k * 430
        els += [D.card(p, x, 250, 410, 330, step=k + 1, anim="rise", dur=0.5),
                T(p, x + 26, 270, 76, 76, no, fs=38, color=WHITE, weight=900, align="center", valign="middle", fill=ORG if k == 2 else NAVY, radius=38, pad=0, lh=1.0, step=k + 1, anim="pop", dur=0.4),
                T(p, x + 26, 366, 360, 50, t, fs=36, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.1),
                T(p, x + 26, 430, 360, 130, d, fs=26, color=INK, weight=500, lh=1.45, step=k + 1, anim="fade", delay=0.15)]
    els += [S(p, 110, 610, 840, 260, "#FBEDEA", radius=16, stroke=RED, sw=2, step=5, anim="rise", dur=0.5),
            D.tag(p, 134, 630, 190, "이렇게 말고", fill=RED, step=5, anim="fade"),
            T(p, 134, 684, 800, 170, "「전체적으로 더 예쁘고<br>세련되게 고쳐 줘」", fs=36, color=RED, weight=800, lh=1.4, step=5, anim="fade", delay=0.1),
            S(p, 970, 610, 840, 260, "#EAF5EF", radius=16, stroke=GRN, sw=2, step=5, anim="rise", dur=0.5, delay=0.15),
            D.tag(p, 994, 630, 150, "이렇게", fill=GRN, step=5, anim="fade", delay=0.15),
            T(p, 994, 684, 800, 170, "「2번이 걸렸어. 색을 채운 단추는<br>『점검 저장』 하나만 남겨 줘」", fs=36, color=GRN, weight=800, lh=1.4, step=5, anim="fade", delay=0.25)]
    els += D.band(p, "한꺼번에 시키면 무엇이 좋아졌는지 모릅니다 — 번호 하나, 요청 하나", 6)
    return D.slide("howto", els, D.light_bg(n),
        "[말할 내용] 점검표는 채점표가 아니라 ‘무엇을 고쳐 달라고 할지’ 정하는 도구다.\n[클릭] 1~4 순서, 5 나쁜 요청 · 좋은 요청, 6 결론 띠.\n"
        "[사실 — 원문] 「만든 화면을 10개 항목으로 살펴봅니다. 걸린 항목은 한 번에 하나씩 고쳐 달라고 요청하세요.」\n"
        "[우리 판단] 4단계로 나눈 것과 ‘이렇게 말고 · 이렇게’ 예문은 이 교안에서 쓴 것.\n" + SRC)


# ---------------------------------------------------------------- 4~13 항목 장
def make_item(k):
    name, _ = ITEMS[k]; title, bad, good, ask, say, band = PAGES[k]
    def fn(n, N):
        p = "i%02d" % (k + 1)
        els = D.chrome(n, N, "점검 %d — %s" % (k + 1, name)) + [D.H1(p, title, fs=52)]
        for side in (0, 1):
            x = 110 + side * 860; kw = dict(step=side, anim="fade", dur=0.4) if side else dict(anim="fade", dur=0.4)
            els += [D.card(p, x, 230, 840, 440, **(dict(kw, anim="rise", dur=0.5, stroke=GRN if side else RED, sw=3))),
                    D.tag(p, x + 22, 246, 120, "고침" if side else "걸림", fill=GRN if side else RED, **kw),
                    T(p, x + 156, 246, 670, 40, good if side else bad, fs=25, color=GRN if side else RED, weight=800, valign="middle", lh=1.15, **kw)]
            els += MOCK[k](p, x + 35, 310, bool(side), kw)
        els += [S(p, 110, 690, 840, 190, NAVY, radius=16, step=2, anim="rise", dur=0.5),
                T(p, 134, 704, 600, 40, "이렇게 확인합니다", fs=25, color="#FFB37A", weight=800, lh=1.2, step=2, anim="fade", delay=0.1),
                T(p, 134, 752, 792, 116, ask, fs=31, color=WHITE, weight=700, lh=1.4, wrap="balance", step=2, anim="fade", delay=0.15),
                D.tag(p, 970, 690, 290, "Claude 에게 시킬 말", fill=ORG, step=2, anim="fade", delay=0.2),
                D.code(p, 970, 738, 840, 142, say.replace("\n", " "), fs=26, step=2, anim="rise", dur=0.5, delay=0.25)]
        els += D.band(p, band, 3)
        note = ("[말할 내용] 점검 %d 「%s」 — %s\n[클릭] 1 고친 화면, 2 확인하는 법 · 시킬 말, 3 결론 띠.\n"
                "[사실 — 원문] 확인할 것: %s\n[우리 판단] 걸린 화면 · 고친 화면 견본과 소방학교 예시, 확인하는 법, 시킬 말은 이 교안에서 만든 것.\n"
                % (k + 1, name, band, ORIG.get(k, ITEMS[k][1].replace("<br>", " "))))
        note += EXTRA.get(k, "") + SRC
        return D.slide("item%02d" % (k + 1), els, D.light_bg(n), note, tr="cover" if k else "fade")
    return fn


ORIG = {8: "대비 4.5:1 이상, 누르는 곳 44px 이상, 색만으로 뜻을 전하지 않는다", 3: "제목 · 본문 크기 단계가 분명하고 본문은 16px 이상이다", 9: "단추 이름이 할 일을 말한다(예: 「점검 저장」)"}
EXTRA = {
    3: "[옮길 때] 16px 는 웹 · 앱 화면 기준이다. 우리 슬라이드는 1920 기준 24 이상(휴대폰 가로에서 약 9px)이 규칙이다 — 15장.\n",
    7: "[옮길 때] 우리 점검 크기: 390×844 · 844×390 과 가장 좁은 360px.\n",
    8: "[계산] 견본의 흐린 글 %s on 흰색 = %.1f:1, 진한 글 %s on 흰색 = %.1f:1 (WCAG 2.x 대비 식으로 직접 계산).\n"
       "[확인 필요] 4.5:1 · 44px 의 근거 문서(WCAG)는 이번에 원문을 다시 읽지 않았다 — 점검표의 숫자를 그대로 옮겼다. 우리 TAESTEP 앱의 터치 기준은 40px 이상(CLAUDE.md)이라 표의 44px 보다 작다.\n"
       % (LOW, contrast(LOW, WHITE), INK, contrast(INK, WHITE)),
}
for _k in range(10): D.add(make_item(_k))


# ---------------------------------------------------------------- 14 우리 자료에 옮기기
@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기기 — 교안 · 보고서 · TAESTEP 화면") + [D.H1(p, "같은 열 가지를 교안과 보고서에도 씁니다")]
    rows = [("1 위계", "슬라이드 한 장 = 메시지 하나, 제목은 단정형 한 문장", "보고서는 결론 · 요청을 첫 줄에"),
            ("3 색", "강조색은 장마다 한 곳(결론 띠 · 핵심 숫자)", "표의 색 칸은 조치 필요한 곳만"),
            ("4 글자", "슬라이드 글자 24 이상(1920 기준), 핵심 숫자 34 이상", "화면의 16px 대신 우리 규칙을 적용"),
            ("8 휴대폰", "교안은 844×390 · 390×844 에서도 확인", "단톡방 그림은 확대 없이 읽히게"),
            ("9 접근성", "글자를 그림의 밝은 곳에 얹지 않는다", "흑백 인쇄해도 표 · 그래프가 읽히게"),
            ("10 문구", "결론 띠는 할 일 · 판단을 말하는 한 줄", "제목에 「~ 검토」 대신 「~ 승인 요청」")]
    els += [S(p, 110, 236, 1700, 60, NAVY, shape="rect", radius=10, anim="fade"),
            T(p, 134, 236, 240, 60, "점검 항목", fs=25, color=WHITE, weight=800, valign="middle", lh=1.0, anim="fade"),
            T(p, 400, 236, 700, 60, "교안(슬라이드)에서는", fs=25, color=WHITE, weight=800, valign="middle", lh=1.0, anim="fade"),
            T(p, 1130, 236, 660, 60, "보고서 · 공지에서는", fs=25, color=WHITE, weight=800, valign="middle", lh=1.0, anim="fade")]
    for k, (a, b, c) in enumerate(rows):
        y = 306 + k * 96; st = 1 + k // 2
        els += [S(p, 110, y, 1700, 86, WHITE if k % 2 else SOFT, shape="rect", radius=10, stroke=LINE, sw=2, step=st, anim="rise", dur=0.4, delay=round((k % 2) * 0.1, 2)),
                T(p, 134, y, 250, 86, a, fs=28, color=ORG, weight=900, valign="middle", lh=1.1, step=st, anim="fade", delay=0.1),
                T(p, 400, y, 710, 86, b, fs=25, color=INK, weight=600, valign="middle", lh=1.3, step=st, anim="fade", delay=0.1),
                T(p, 1130, y, 670, 86, c, fs=25, color=INK, weight=600, valign="middle", lh=1.3, step=st, anim="fade", delay=0.1)]
    els += D.band(p, "화면 기준의 숫자(16px · 44px)는 그대로 옮기지 않고 우리 규칙의 숫자로 바꿔 씁니다", 4)
    return D.slide("ours", els, D.light_bg(n),
        "[말할 내용] 점검표는 웹 화면용이지만 원리는 교안 · 보고서에도 같다. 숫자만 우리 규칙으로 바꾼다.\n[클릭] 1~3 두 줄씩, 4 결론 띠.\n"
        "[우리 판단] 이 표 전체가 우리 판단이다. 근거: 저장소의 작업 규칙(슬라이드 글자 24 이상 · 한 장 = 메시지 하나 · 기기별 시인성 점검 · TAESTEP 터치 40px 이상)과 사용자의 보고서 선호(결론 먼저 · A4 한 장).\n"
        "[주의] 2 · 5 · 6 · 7번은 화면(앱)에서 뜻이 가장 크다 — TAESTEP 앱 화면 점검에 그대로 쓴다.\n" + SRC)


# ---------------------------------------------------------------- 15 복사해 쓰는 요청문
@D.add
def prompts(n, N):
    p = "pr"; els = D.chrome(n, N, "바로 쓰는 요청문 — 복사해서 Claude 에게") + [D.H1(p, "점검도 Claude 에게 시킬 수 있습니다")]
    els += [D.tag(p, 110, 240, 250, "① 점검만 시키기", fill=NAVY, step=1, anim="fade"),
            D.code(p, 110, 290, 840, 330, "방금 만든 화면을 「화면 품질 점검표<br>10」으로 점검해 줘.<br>항목마다 통과 / 걸림을 표로 보여 주고,<br>걸린 항목은 어디가 왜 걸렸는지<br>한 줄로 적어 줘.<br>아직 고치지는 마.", fs=29, step=1, anim="rise", dur=0.5, delay=0.1),
            D.tag(p, 970, 240, 250, "② 하나씩 고치기", fill=ORG, step=2, anim="fade"),
            D.code(p, 970, 290, 840, 330, "걸린 것 가운데 2번(주요 단추)만<br>먼저 고쳐 줘.<br>다른 곳은 건드리지 말고,<br>고친 뒤 수정 전 · 후 화면을<br>나란히 보여 줘.", fs=29, step=2, anim="rise", dur=0.5, delay=0.1),
            D.tag(p, 110, 644, 300, "③ 처음부터 지키게 하기", fill=GRN, step=3, anim="fade"),
            D.code(p, 110, 694, 1700, 176, "화면을 만들 때 다음을 지켜 줘: 가장 중요한 정보 하나를 가장 크게 / 색을 채운 단추는 1개 /\n강조색은 한두 곳 / 본문 16px 이상 / 묶음 사이 간격은 묶음 안의 두 배 / 빈 화면 · 오류에는 다음 할 일 /\n폭 360px 에서 넘침 없음 / 대비 4.5:1 · 누르는 곳 44px / 단추 이름은 하는 일로.", fs=25, step=3, anim="rise", dur=0.5, delay=0.1)]
    els += D.band(p, "점검 → 번호 고르기 → 하나 고치기 → 전후 비교, 이 순서를 되풀이합니다", 4)
    return D.slide("prompts", els, D.light_bg(n),
        "[말할 내용] 점검 자체도 맡길 수 있다. 다만 ‘고치지는 마’를 붙여 점검과 수정을 나눈다.\n[클릭] 1 점검만, 2 하나씩, 3 처음부터, 4 결론 띠.\n"
        "[우리 판단] 요청문 세 개는 이 교안에서 쓴 것. ‘묶음 사이는 묶음 안의 두 배’는 원문(「묶음 사이가 묶음 안보다 넓다」)에 우리가 붙인 숫자다.\n"
        "[우리 저장소에서] 사용자가 「화면 품질 점검표로 봐 줘」라고 하면 이 교안의 10항목으로 점검한다.\n" + SRC)


# ---------------------------------------------------------------- 16 출처
@D.add
def source(n, N):
    p = "sc"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "항목은 원문 그대로, 예시는 새로 그렸습니다")]
    cards = [("원문에서 온 것", NAVY, "점검 10항목의 이름과 「확인할 것」<br>(3초 · 1개 · 16px · 360px · 4.5:1 · 44px)<br><br>두온교육 강의실 — 인천소방학교<br>역량강화교육(2026. 12. 17.) 3교시<br>「화면 품질 점검표」, 2026. 12. 25. 읽음"),
             ("이 교안에서 만든 것", ORG, "걸린 화면 · 고친 화면 견본 20개<br>소방학교 예시(점검 · 명단 · 신청)<br>확인하는 법 · 시킬 말 · 요청문 3개<br>우리 자료에 옮기는 표<br><br>— 모두 우리 판단"),
             ("확인하지 못한 것", RED, "4.5:1 · 44px 의 근거 문서(WCAG)는<br>이번에 원문을 다시 읽지 않음<br><br>견본은 도형으로 그린 그림 —<br>실제 휴대폰 · 실제 화면에서<br>재 본 것이 아님")]
    for k, (t, c, d) in enumerate(cards):
        x = 110 + k * 574
        els += [D.card(p, x, 250, 554, 600, step=k + 1, anim="rise", dur=0.5),
                S(p, x, 250, 554, 80, c, t, fs=30, color=WHITE, weight=800, radius=18, step=k + 1, anim="fade"),
                T(p, x + 28, 360, 506, 470, d, fs=28, color=INK, weight=500, lh=1.5, step=k + 1, anim="fade", delay=0.15)]
    els += D.band(p, "「화면 품질 점검표 ○번」이라고 말하면 이 교안의 그 번호로 점검 · 수정합니다", 4)
    return D.slide("source", els, D.light_bg(n),
        "[말할 내용] 무엇이 원문이고 무엇이 우리가 더한 것인지 구분해 둔다.\n[클릭] 1~3 칸, 4 결론 띠.\n" + SRC + "\n" + SCOPE +
        "\n[확인 필요] 4.5:1(글자 대비) · 44px(누르는 곳 크기)의 근거 문서는 이번에 원문을 다시 읽지 않았다. 우리 TAESTEP 앱의 터치 기준은 40px 이상이다.")


if __name__ == "__main__":
    D.save()
