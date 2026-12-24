#!/usr/bin/env python3
# 「디자인 스킨 레퍼런스」 교안 생성기 — 2026-12-24 (사용자 요청: 디자인스킨허브_스킨300개_정리.xlsx 를 슬라이드 교안 레퍼런스로)
# 자료: tools/skin-ref/data.json (사용자가 준 엑셀 12개 시트를 그대로 옮긴 것 — 색 코드 · 이름 · 설명은 고치지 않았다)
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "ref-daily"))
from lib import *

DATA = json.load(open(os.path.join(os.path.dirname(__file__), "data.json"), encoding="utf-8"))
R = lambda name: DATA[name]["rows"]
TITLE = "디자인 스킨 레퍼런스 — 색 조합 300 · 스타일 · 글꼴 · 그래프 · 요청문"
D = Deck("skin", TITLE, "색 조합 300개와 슬라이드 · 화면 스타일, 글꼴 짝, 그래프 고르기, 요청문을 한곳에", "디자인 스킨 레퍼런스")
T, S = D.T, D.S
BG = {"fill": "#F4F5F7"}                       # 색 견본이 정확히 보이도록 무늬 · 색 번짐 없는 옅은 회색 바탕
DARK = {"fill": "#121314"}
K = "#16181C"; G1 = "#5B6470"; G2 = "#8A929E"; HAIR = "#D5D9E0"
SRC = "[출처] 사용자가 준 파일 「디자인스킨허브_스킨300개_정리.xlsx」(2026-12-24 받음). 이름 · 색 코드 · 설명은 파일 그대로 옮김. 원작성자 · 작성 기준은 파일에 적혀 있지 않아 확인하지 못함."


def lum(h):
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)
def contrast(a, b):
    x, y = sorted([lum(a), lum(b)], reverse=True); return (x + 0.05) / (y + 0.05)
def on(h):
    return "#16181C" if lum(h) > 0.4 else "#FFFFFF"
def hexof(c):
    """파일의 색 값 → (#RRGGBB, 화면에 적을 글). rgba 는 1건(32번)뿐."""
    m = re.match(r"rgba\((\d+),\s*(\d+),\s*(\d+),\s*([\d.]+)\)", c)
    if m: return "#%02X%02X%02X" % tuple(int(m.group(i)) for i in (1, 2, 3)), "흰색 50%"
    return c.upper(), c.upper()
def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def head(n, N, kicker, title, p, toc=True, fs=50):
    els = D.chrome(n, N, kicker) + [T(p, 110, 118, 1500, 80, title, fs=fs, color=K, weight=800, lh=1.2)]
    if toc:
        els.append(T(p, 1640, 66, 170, 46, "목차로", fs=24, color=K, weight=700, align="center", valign="middle", fill=WHITE, radius=8, pad=0, lh=1.0, stroke=HAIR, link="slide:toc"))
    return els


# ───────────── 스킨 300 ─────────────
SK = R("스킨 300개")
CATS = []
for r in SK:
    if not CATS or CATS[-1][0] != r[1]: CATS.append((r[1], []))
    CATS[-1][1].append(r)

def skin_colors(r):
    return [(r[i], ) + hexof(r[i + 1]) for i in (3, 5, 7, 9) if r[i + 1]]          # (색 이름, #hex, 표시 글)
def short_name(nm):
    nm = re.sub(r"\s*테마$", "", nm)
    if len(nm) > 22: nm = re.sub(r"\s*\([^)]*\)", "", nm)
    return nm

def skin_card(p, x, y, r, w=324, delay=0.0, tall=False):
    cols = skin_colors(r); hx = [c[1] for c in cols]
    bg = hx[0]; rest = hx[1:]
    tc = max(rest, key=lambda c: contrast(bg, c))
    if contrast(bg, tc) < 3.0: tc = on(bg)
    others = [c for c in rest if c != tc] or [tc]
    ac = max(others, key=lambda c: contrast(bg, c))
    if contrast(bg, ac) < 1.25: ac = tc
    a = dict(anim="fade", dur=0.35, delay=delay)
    els = [S(p, x, y, w, 722 if tall else 350, WHITE, radius=10, stroke=HAIR, sw=2, **a),
           S(p, x + 2, y + 2, w - 4, 150, bg, shape="rect", radius=0, **a),
           T(p, x + 22, y + 20, 200, 50, "가나다 Aa", fs=34, color=tc, weight=800, lh=1.2, **a),
           S(p, x + 22, y + 80, 74, 8, ac, shape="rect", radius=0, **a),
           S(p, x + 22, y + 104, 190, 8, tc, shape="rect", radius=0, alpha=0.45, **a),
           S(p, x + 22, y + 122, 130, 8, tc, shape="rect", radius=0, alpha=0.45, **a)]
    if len(hx) >= 4:
        els.append(S(p, x + w - 86, y + 78, 62, 52, hx[3] if hx[3] not in (tc, ac) else ac, shape="rect", radius=4, **a))
    else:
        els.append(S(p, x + w - 86, y + 78, 62, 52, ac, shape="rect", radius=4, **a))
    els.append(T(p, x + 14, y + 160, w - 24, 68, '<span style="color:%s">%03d</span> %s' % (G2, int(r[0]), esc(short_name(r[2]))), fs=24, color=K, weight=800, lh=1.3, **a))
    cw = (w - 20 - 8) // 2
    for i, (_, h, lab) in enumerate(cols):
        full = len(cols) == 3 and i == 2
        cx = x + 10 + (i % 2) * (cw + 8); cy = y + 238 + (i // 2) * 50
        kw = {}
        if lum(h) > 0.8: els.append(S(p, cx, cy, (w - 20) if full else cw, 42, h, radius=6, stroke="#C3C8D0", sw=2, **a))
        els.append(T(p, cx, cy, (w - 20) if full else cw, 42, lab, fs=24, color=on(h), weight=700, font="mono" if lab.startswith("#") else "body",
                     align="center", valign="middle", fill=h, radius=6, pad=0, lh=1.0, **kw, **a))
    if tall:   # 5개씩 보는 장: 특징 · 활용 추천을 카드 안에(파일 글 그대로)
        els.append(S(p, x + 14, y + 344, w - 28, 2, HAIR, shape="rect", radius=0, **a))
        els.append(T(p, x + 14, y + 354, w - 26, 360, '%s<br><span style="color:%s"><b style="color:%s">%s</b> %s</span>' % (esc(r[11]), G1, ORG, esc(r[12] or "활용"), esc(r[13])), fs=24, color=INK, weight=500, lh=1.3, **a))
    return els

def skin_note(r):
    cols = " · ".join("%s %s" % (c[0], r[i + 1]) for c, i in zip(skin_colors(r), (3, 5, 7, 9)))
    return "%03d %s\n   색: %s\n   특징: %s\n   %s: %s" % (int(r[0]), r[2], cols, r[11], r[12] or "활용", r[13])

def make_skin(ci, half):
    cat, allrows = CATS[ci]; rows = allrows[half * 5:half * 5 + 5]
    def f(n, N):
        p = "s%02d%s" % (ci, "ab"[half])
        els = head(n, N, "스킨 300 · 분류 %d / %d · %d / 2" % (ci + 1, len(CATS), half + 1), "%s <span style=\"color:%s\">· %03d~%03d</span>" % (esc(cat), G2, int(rows[0][0]), int(rows[-1][0])), p)
        els.append(T(p, 1440, 66, 186, 46, "분류 목록", fs=24, color=K, weight=700, align="center", valign="middle", fill=WHITE, radius=8, pad=0, lh=1.0, stroke=HAIR, link="slide:skinidx"))
        for k, r in enumerate(rows):
            els += skin_card(p, 110 + k * 344, 228, r, delay=0.04 * k, tall=True)
        notes = "[보는 법] 위 색 판 = 첫째 색을 바탕으로 깔았을 때의 느낌(제목 색 · 선 색은 나머지 색에서 대비가 큰 것을 골라 얹음 — 이 배치는 미리보기용 판단). 색 칸 = 파일의 색 코드 그대로. 아래 글 = 파일의 「특징」과 「활용 추천」 그대로(주황 낱말은 파일의 구분 칸).\n\n" + "\n".join(skin_note(r) for r in rows) + "\n\n" + SRC
        kw = dict(section="스킨 300") if (ci == 0 and half == 0) else {}
        return D.slide("skin-%02d%s" % (ci + 1, "" if half == 0 else "b"), els, BG, notes, tr="fade", **kw)
    return f


# ───────────── 앞 장 ─────────────
@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 900, 44, "디자인 레퍼런스 · 2026. 12. 24.", fs=26, color="#F0863A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 220, 900, 340, "디자인 스킨<br>레퍼런스", fs=120, color=WHITE, weight=900, lh=1.12, anim="blur", dur=0.8, delay=0.1),
           T(p, 110, 560, 860, 150, "색 조합 300 · 슬라이드 스타일 15 · 인포그래픽 20<br>그래프 25 · 글꼴 짝 74 · 업종별 처방 161<br>화면 스타일 84 · 용어 63 · 요청문", fs=30, color="#C9CDD4", weight=500, lh=1.55, anim="fade", delay=0.4),
           T(p, 110, 960, 900, 40, "인천소방학교 지휘역량강화센터 · 교안 · 문서 제작 참고", fs=24, color="#C9CDD4", weight=600, anim="fade", delay=0.6)]
    # 오른쪽: 300개 스킨의 첫째 색을 분류 순서대로 15 × 20 칸으로
    x0, y0, cw, gap = 1050, 96, 46, 6
    for i, r in enumerate(SK):
        rr, cc = divmod(i, 15)
        els.append(S(p, x0 + cc * (cw + gap), y0 + rr * (cw - 6 + gap), cw, cw - 6, hexof(r[4])[0], shape="rect", radius=3, anim="fade", dur=0.4, delay=round(0.3 + rr * 0.05 + cc * 0.012, 3)))
    return D.slide("cover", els, DARK, "[표지] 오른쪽 300칸 = 스킨 300개의 첫째 색(001번부터 가로로 15개씩).\n[이 교안] 사용자가 준 엑셀 12개 시트를 찾아보기 쉽게 장으로 옮긴 참고 자료. 발표용이 아니라 골라 쓰는 용도 — 클릭 없이 장만 넘기면 된다.\n" + SRC, tr="fade")

@D.add
def howto(n, N):
    p = "hw"; els = head(n, N, "쓰는 법", "고르고, 번호로 말하고, 요청문에 붙입니다", p)
    items = [("1", "고른다", "분류 목록에서 주제에 가까운<br>분류를 열고, 색 판을 보고<br>스킨을 고릅니다."),
             ("2", "번호로 말한다", "“스킨 <b>008</b>번 색으로”처럼<br>번호나 색 코드를 그대로 말하면<br>같은 색이 나옵니다."),
             ("3", "요청문에 붙인다", "스타일 · 글꼴 · 그래프 장의<br>이름과, 노트에 있는 요청문을<br>함께 붙여 구체적으로 시킵니다.")]
    for k, (no, t, d) in enumerate(items):
        x = 110 + k * 580
        els += [S(p, x, 250, 540, 560, WHITE, radius=10, stroke=HAIR, sw=2, step=k + 1, anim="rise", dur=0.5),
                T(p, x + 40, 286, 120, 130, no, fs=110, color=ORG if k == 1 else K, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.1),
                T(p, x + 40, 440, 460, 60, t, fs=40, color=K, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 530, 470, 240, d, fs=30, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.2)]
    els += D.band(p, "스킨은 특징 · 활용까지 화면에, 스타일 · 처방전의 요청문 전체와 자세한 설명은 발표 노트에 있습니다", 4, y=870)
    return D.slide("howto", els, BG, "[클릭] 1 · 2 · 3 칸, 4 결론 띠.\n[쓰는 법] 스킨 300개는 한 장에 5개씩 특징 · 활용 추천까지 화면에 실었다(2026-12-25 사용자 요청). 화면에 못 실은 내용(스타일별 요청문 전체, 처방전의 이유 · 조건 · 피할 것)은 각 장의 발표 노트에 파일 그대로 옮겨 두었다. 편집 화면에서 장을 고르면 노트가 보인다.\n" + SRC, tr="fade")

SECTIONS = []   # (slide id, 이름, 개수, 한 줄) — 아래에서 채움
@D.add
def toc(n, N):
    p = "tc"; els = head(n, N, "목차 · 누르면 그 장으로", "열두 묶음, 필요한 곳으로 바로 갑니다", p, toc=False)
    for k, (sid, nm, cnt, d) in enumerate(SECTIONS):
        rr, cc = divmod(k, 4); x = 110 + cc * 430; y = 232 + rr * 250
        els += [S(p, x, y, 410, 230, WHITE, radius=10, stroke=K if k == 0 else HAIR, sw=3 if k == 0 else 2, link="slide:" + sid, anim="fade", dur=0.35, delay=0.03 * k),
                T(p, x + 26, y + 20, 200, 80, str(cnt), fs=64, color=ORG if k == 0 else K, weight=900, lh=1.1, link="slide:" + sid, anim="fade", delay=0.03 * k),
                T(p, x + 26, y + 104, 370, 44, nm, fs=30, color=K, weight=800, lh=1.2, link="slide:" + sid, anim="fade", delay=0.03 * k),
                T(p, x + 26, y + 152, 370, 70, d, fs=24, color=G1, weight=500, lh=1.35, link="slide:" + sid, anim="fade", delay=0.03 * k)]
    return D.slide("toc", els, BG, "[목차] 칸을 누르면 그 묶음의 첫 장으로 간다. 모든 장 오른쪽 위 [목차로]를 누르면 이 장으로 돌아온다.\n" + SRC, tr="fade")

@D.add
def skinidx(n, N):
    p = "si"; els = head(n, N, "스킨 300 · 분류 목록 · 누르면 그 장으로", "서른 분류에 열 개씩, 색 조합 300개입니다", p)
    for k, (cat, rows) in enumerate(CATS):
        rr, cc = divmod(k, 6); x = 110 + cc * 286; y = 232 + rr * 150
        lk = "slide:skin-%02d" % (k + 1)
        els += [S(p, x, y, 270, 134, WHITE, radius=10, stroke=HAIR, sw=2, link=lk, anim="fade", dur=0.3, delay=0.015 * k),
                T(p, x + 16, y + 12, 240, 40, '<span style="color:%s">%02d</span> %s' % (G2, k + 1, esc(cat)), fs=24, color=K, weight=800, lh=1.3, link=lk, anim="fade", delay=0.015 * k)]
        for j, r in enumerate(rows):
            els.append(S(p, x + 16 + j * 24, y + 82, 22, 34, hexof(r[4])[0], shape="rect", radius=2, link=lk, anim="fade", delay=0.015 * k))
    return D.slide("skinidx", els, BG, "[분류 목록] 칸 아래 색 띠 = 그 분류 스킨 10개의 첫째 색. 누르면 그 분류 장으로 간다.\n분류: " + " · ".join("%d %s" % (k + 1, c) for k, (c, _) in enumerate(CATS)) + "\n" + SRC, tr="fade")

for ci in range(len(CATS)):
    for half in (0, 1): D.add(make_skin(ci, half))

PICKS = [(8, "남색 바탕 + 주황 강조 — 숫자 · 그래프 보고"), (1, "남색 · 흰색 — 결재 · 대외 보고"), (30, "공공기관 문서 · 안내"), (23, "차분한 경영 보고 · 계획서"),
         (2, "먹색 · 흰색 — 글이 많은 교안"), (147, "먹색 + 주황 — 장비 · 훈련 교안"), (257, "주황 + 남색 — 현장 · 훈련 표지"), (267, "점검표 · 절차 안내"),
         (262, "남색 한 가지 — 회의록 · 공유 자료"), (180, "먹빛 + 붉은 한 점 — 한 문장 장")]
@D.add
def picks(n, N):
    p = "pk"; els = head(n, N, "스킨 300 · 우리 자료에 먼저 써 볼 열 개(제안)", "보고 · 교안에는 차분한 바탕에 강조 한 색이 맞습니다", p)
    byno = {int(r[0]): r for r in SK}
    for k, (no, _) in enumerate(PICKS):
        rr, cc = divmod(k, 5)
        els += skin_card(p, 110 + cc * 344, 228 + rr * 368, byno[no], delay=0.03 * k)
    return D.slide("picks", els, BG, "[판단] 이 열 개는 파일에 있는 추천이 아니라 Claude 가 고른 제안이다. 기준: 바탕과 글자의 대비가 크고, 강조색이 하나로 읽히며, 공공기관 보고 · 소방 교육 자료에 튀지 않는 것.\n"
                   + "\n".join("%03d %s — %s" % (no, byno[no][2], why) for no, why in PICKS)
                   + "\n[주의] 드론 · 심폐소생술 · 공기호흡기 교안처럼 이미 정한 스타일이 있는 교안은 그대로 둔다. 새 자료를 만들 때 고르는 용도.\n" + SRC, tr="fade")


# ───────────── 목록 장 공통 ─────────────
def pages(rows, per):
    return [rows[i:i + per] for i in range(0, len(rows), per)]
def even_pages(rows, per):
    n = -(-len(rows) // per); size = -(-len(rows) // n)
    return pages(rows, size)

def list_slides(sid, kicker, title, rows, per, draw, note, section=None, cols=2, rowh=88, y0=236):
    """두 줄짜리 목록 장. draw(p, x, y, w, row) → els, note(row) → 노트 한 덩어리"""
    pgs = even_pages(rows, per)
    for pi, pg in enumerate(pgs):
        def f(n, N, pi=pi, pg=pg):
            p = "%s%d" % (sid, pi)
            tt = title + (' <span style="color:%s">· %d / %d</span>' % (G2, pi + 1, len(pgs)) if len(pgs) > 1 else "")
            els = head(n, N, kicker, tt, p)
            half = -(-len(pg) // cols); cw = (1700 - (cols - 1) * 40) // cols
            rh = rowh if cols == 1 else min(100, 760 // half)
            for k, r in enumerate(pg):
                cc, rr = divmod(k, half); x = 110 + cc * (cw + 40); y = y0 + rr * rh
                if rr: els.append(S(p, x, y - 5, cw, 2, HAIR, shape="rect", radius=0))
                els += draw(p, x, y, cw, r)
            kw = dict(section=section) if (section and pi == 0) else {}
            return D.slide("%s-%d" % (sid, pi + 1), els, BG, "\n\n".join(note(r) for r in pg) + "\n\n" + SRC, tr="fade", **kw)
        D.add(f)
    return "%s-1" % sid


# 슬라이드 스타일 15
def d_sstyle(p, x, y, w, r):
    return [T(p, x, y + 6, 70, 60, "%02d" % int(r[0]), fs=34, color=G2, weight=800, lh=1.2),
            T(p, x + 80, y + 4, 520, 44, esc(r[1]), fs=30, color=K, weight=800, lh=1.2),
            T(p, x + 80, y + 52, 520, 40, esc(r[2]), fs=26, color=ORG, weight=700, lh=1.2),
            T(p, x + 620, y + 4, 640, 110, esc(r[3]), fs=24, color=INK, weight=500, lh=1.4),
            T(p, x + 1290, y + 4, 410, 110, esc(r[4]), fs=24, color=G1, weight=500, lh=1.4)]
s1 = list_slides("sstyle", "슬라이드 스타일 15 · 이름 · 설명 · 어울리는 곳", "말투와 구성까지 정하는 슬라이드 스타일", R("슬라이드 스타일 15"), 5, d_sstyle,
                 lambda r: "%s %s (%s)\n   설명: %s\n   활용 추천: %s\n   요청문: %s" % (r[0], r[1], r[2], r[3], r[4], r[5]), section="슬라이드 스타일 15", cols=1, rowh=142)

# 인포그래픽 스타일 20
def d_info(p, x, y, w, r):
    return [T(p, x, y + 4, w, 44, '%s <span style="color:%s;font-weight:600">%s</span>' % (esc(r[1]), G2, esc(r[2])), fs=28, color=K, weight=800, lh=1.2),
            T(p, x, y + 50, w, 76, esc(r[3]), fs=24, color=INK, weight=500, lh=1.4)]
s2 = list_slides("info", "인포그래픽 스타일 20 · 그림 요청에 쓰는 화풍 이름", "화풍 이름 하나가 그림의 분위기를 정합니다", R("인포그래픽 스타일 20"), 10, d_info,
                 lambda r: "%s %s (%s)\n   설명: %s\n   한글 요청문: %s\n   영문 요청문: %s" % tuple(r[:6]), section="인포그래픽 스타일 20", rowh=142)

# 차트 처방 25
LV = {"누구나 읽기 쉬워요": ("읽기 쉬움", "#2E7D4F"), "무난해요 · 숫자 표를 곁들이면 더 좋아요": ("무난", "#5B6470"), "표를 꼭 같이 보여주세요": ("표 함께", "#B26A00"), "단독 사용은 피하세요 · 표 필수": ("단독 금지", "#B3261E")}
def d_chart(p, x, y, w, r):
    lab, col = LV.get(r[7], (r[7][:5], G1))
    return [T(p, x, y + 4, 300, 80, esc(r[1]), fs=28, color=K, weight=800, lh=1.25),
            T(p, x + 310, y + 4, 300, 76, esc(r[2]), fs=26, color=ORG, weight=800, lh=1.25),
            T(p, x + 310, y + (46 if len(r[2]) <= 11 else 82), 130, 36, lab, fs=24, color=WHITE, weight=700, align="center", valign="middle", fill=col, radius=6, pad=0, lh=1.0),
            T(p, x + 630, y + 4, 520, 116, esc(r[4]), fs=24, color=INK, weight=500, lh=1.35),
            T(p, x + 1180, y + 4, 520, 116, esc(r[5]), fs=24, color=G1, weight=500, lh=1.35)]
def chart_pages():
    pgs = even_pages(R("차트 처방 25"), 5)
    for pi, pg in enumerate(pgs):
        def f(n, N, pi=pi, pg=pg):
            p = "ch%d" % pi
            els = head(n, N, "그래프 고르기 25 · 상황 → 그래프", '보여 줄 상황이 그래프를 정합니다 <span style="color:%s">· %d / %d</span>' % (G2, pi + 1, len(pgs)), p)
            for hx, ht in ((0, "상황"), (310, "그래프 · 읽기 쉬움"), (630, "이럴 때 좋음"), (1180, "이럴 땐 피함")):
                els.append(T(p, 110 + hx, 222, 500, 36, ht, fs=24, color=G1, weight=700, lh=1.3))
            els.append(S(p, 110, 262, 1700, 3, K, shape="rect", radius=0))
            for k, r in enumerate(pg):
                y = 274 + k * 138
                if k: els.append(S(p, 110, y - 8, 1700, 2, HAIR, shape="rect", radius=0))
                els += d_chart(p, 110, y, 1700, r)
            kw = dict(section="그래프 고르기 25") if pi == 0 else {}
            note = "\n\n".join("%s %s → %s\n   설명: %s\n   이럴 때 좋음: %s\n   이럴 땐 피함: %s\n   누구나 보게 하려면: %s\n   읽기 쉬움: %s" % tuple(r[:8]) for r in pg)
            return D.slide("chart-%d" % (pi + 1), els, BG, note + "\n\n[표시] 작은 꼬리표(읽기 쉬움 · 무난 · 표 함께 · 단독 금지)는 파일의 「읽기 쉬움」 칸을 줄여 적은 것.\n[함께 보기] 레퍼런스 003 · 그래프와 도표.\n" + SRC, tr="fade", **kw)
        D.add(f)
    return "chart-1"
s3 = chart_pages()

# 폰트 페어링 74
def d_font(p, x, y, w, r):
    fonts = ("제목 · 본문 " + r[4]) if r[4] == r[5] else ("제목 %s · 본문 %s" % (r[4], r[5]))
    return [T(p, x, y, w, 40, '<span style="color:%s">%s</span> %s' % (G2, r[0], esc(r[2])), fs=26, color=K, weight=800, lh=1.3),
            T(p, x, y + 36, w, 34, esc(fonts), fs=24, color=G1, weight=500, lh=1.3)]
s4 = None
for grp, nm in (("코어", "기본"), ("업종 특화", "업종 특화"), ("모바일", "모바일"), ("다국어", "다국어")):
    rows = [r for r in R("폰트 페어링 74") if r[1] == grp]
    sid = list_slides("font" + {"코어": "a", "업종 특화": "b", "모바일": "c", "다국어": "d"}[grp], "글꼴 짝 74 · %s %d개" % (nm, len(rows)), "제목 글꼴과 본문 글꼴을 짝으로 고릅니다 — %s" % nm, rows, 20, d_font,
                      lambda r: "%s %s (%s) — %s\n   제목 글꼴: %s · 본문 글꼴: %s · 유형: %s\n   적합한 제품: %s\n   노트: %s\n   키워드: %s" % (r[0], r[2], r[3], r[1], r[4], r[5], r[6], r[7], r[8], r[9]),
                      section="글꼴 짝 74" if grp == "코어" else None)
    s4 = s4 or sid

# 디자인 처방전 161
def d_rx(p, x, y, w, r):
    els = [T(p, x, y, w - 240, 40, '<span style="color:%s">%s</span> %s' % (G2, r[0], esc(r[2])), fs=26, color=K, weight=800, lh=1.3),
           T(p, x, y + 36, w, 34, esc(r[5]), fs=24, color=G1, weight=500, lh=1.3)]
    for j in range(6):
        h = r[9 + j]
        if h: els.append(S(p, x + w - 228 + j * 38, y + 4, 32, 32, h, shape="rect", radius=4, **(dict(stroke=HAIR, sw=2) if lum(h) > 0.8 else {})))
    return els
def n_rx(r):
    return ("%s [%s] %s\n   이유: %s\n   화면 구성: %s · 스타일: %s\n   색 방향: %s · 글꼴 방향: %s\n   효과: %s\n   색: %s\n   %s: %s\n   피할 것: %s"
            % (r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], " ".join(c for c in r[9:15] if c), r[15] or "조건", r[16], r[17]))
s5 = list_slides("rxa", "업종별 처방 161 · 업종 90개 · 이름 · 스타일 · 색 6개", "업종마다 맞는 스타일과 색이 따로 있습니다", [r for r in R("디자인 처방전 161") if r[1] == "업종"], 20, d_rx, n_rx, section="업종별 처방 161")
list_slides("rxb", "업종별 처방 161 · 앱 71개 · 이름 · 스타일 · 색 6개", "앱 종류마다 맞는 스타일과 색이 따로 있습니다", [r for r in R("디자인 처방전 161") if r[1] == "앱"], 20, d_rx, n_rx)

# 화면 스타일 84
def d_ui(p, x, y, w, r):
    nm = '<span style="color:%s">%s</span> %s' % (G2, r[0], esc(r[1]))
    if len(r[1]) + len(r[2]) * 0.6 < 30: nm += ' <span style="color:%s;font-weight:600">%s</span>' % (G2, esc(r[2]))
    return [T(p, x, y, w, 40, nm, fs=26, color=K, weight=800, lh=1.3),
            T(p, x, y + 36, w, 34, "어울리는 곳 — " + esc(r[4]), fs=24, color=G1, weight=500, lh=1.3)]
s6 = None
for grp in ("일반", "모바일", "대시보드", "랜딩 페이지"):
    rows = [r for r in R("화면 스타일 84") if r[3] == grp]
    sid = list_slides("ui" + {"일반": "a", "모바일": "b", "대시보드": "c", "랜딩 페이지": "d"}[grp], "화면 스타일 84 · %s %d개" % (grp, len(rows)), "스타일 이름을 알면 원하는 화면을 정확히 시킬 수 있습니다 — %s" % grp, rows, 20, d_ui,
                      lambda r: "%s %s (%s) — %s\n   어울리는 곳: %s\n   피할 곳: %s" % tuple(r[:6]), section="화면 스타일 84" if grp == "일반" else None)
    s6 = s6 or sid

# 스타일 용어 20
def d_term20(p, x, y, w, r):
    return [T(p, x, y + 4, 380, 110, '<span style="color:%s">%02d</span> %s' % (G2, int(r[0]), esc(r[1])), fs=30, color=K, weight=800, lh=1.25),
            T(p, x + 400, y + 4, 1300, 120, esc(r[2]), fs=26, color=INK, weight=500, lh=1.4)]
s7 = list_slides("st20", "스타일 용어 20 · 자주 나오는 스타일 이름 풀이", "자주 나오는 스타일 이름 스무 개의 뜻입니다", R("스타일 용어 20"), 5, d_term20,
                 lambda r: "%s %s\n   %s" % tuple(r[:3]), section="스타일 용어 20", cols=1, rowh=142)

# 디자인 용어 63
def d_term(p, x, y, w, r):
    return [T(p, x, y, w, 40, '%s <span style="color:%s;font-weight:600">%s</span>' % (esc(r[2]), G2, esc(r[3])), fs=26, color=K, weight=800, lh=1.3),
            T(p, x + w - 170, y, 170, 40, esc(r[1]), fs=24, color=G2, weight=600, align="right", lh=1.4),
            T(p, x, y + 36, w, 34, esc(r[4]), fs=24, color=G1, weight=500, lh=1.3)]
s8 = list_slides("term", "디자인 용어 63 · 용어 · 한 줄 뜻", "용어를 알면 고칠 곳을 한마디로 짚을 수 있습니다", R("디자인 용어 63"), 16, d_term,
                 lambda r: "%s [%s] %s (%s)\n   한 줄 뜻: %s\n   쉬운 설명: %s\n   이렇게 요청: %s" % tuple(r[:7]), section="디자인 용어 63")

# 말 바꾸기 10
def d_say(p, x, y, w, r):
    return [T(p, x, y + 8, 360, 50, "“%s”" % esc(r[1]), fs=32, color=G1, weight=700, lh=1.2),
            T(p, x, y + 62, 420, 60, esc(r[2]), fs=24, color=G2, weight=500, lh=1.3),
            T(p, x + 440, y + 20, 60, 60, "→", fs=40, color=ORG, weight=800, lh=1.2),
            T(p, x + 520, y + 10, 1180, 110, esc(r[3]), fs=32, color=K, weight=800, lh=1.35)]
s9 = list_slides("say", "말 바꾸기 10 · 애매한 말 → 구체적인 말", "애매한 말을 숫자와 대상이 있는 말로 바꿉니다", R("말 바꾸기 10"), 5, d_say,
                 lambda r: "%s “%s” — 왜 애매한가: %s\n   이렇게 바꿔 말하기: %s" % tuple(r[:4]), section="말 바꾸기 10", cols=1, rowh=142)

# 설계 원칙 6
def principles():
    rows = R("설계 원칙 6")
    for pi in range(2):
        def f(n, N, pi=pi):
            p = "pr%d" % pi
            els = head(n, N, "설계 원칙 6 · 처방전 161개에서 뽑은 공통점", '처방전에 되풀이되는 여섯 가지 원칙입니다 <span style="color:%s">· %d / 2</span>' % (G2, pi + 1), p)
            for k, r in enumerate(rows[pi * 3:pi * 3 + 3]):
                x = 110 + k * 580
                els += [S(p, x, 236, 540, 640, WHITE, radius=10, stroke=HAIR, sw=2, anim="fade", dur=0.4, delay=0.08 * k),
                        T(p, x + 36, 262, 120, 100, r[0], fs=84, color=ORG if (pi == 0 and k == 0) else K, weight=900, lh=1.0, anim="fade", delay=0.08 * k),
                        T(p, x + 36, 372, 470, 110, esc(r[1]), fs=36, color=K, weight=800, lh=1.3, anim="fade", delay=0.08 * k),
                        T(p, x + 36, 496, 470, 360, esc(r[2]), fs=28, color=INK, weight=500, lh=1.55, anim="fade", delay=0.08 * k)]
            kw = dict(section="설계 원칙 6") if pi == 0 else {}
            return D.slide("principle-%d" % (pi + 1), els, BG, "\n\n".join("%s %s\n   %s" % tuple(r[:3]) for r in rows[pi * 3:pi * 3 + 3]) + "\n\n" + SRC, tr="fade", **kw)
        D.add(f)
    return "principle-1"
s10 = principles()

# 기본 요청문
@D.add
def prompt(n, N):
    p = "pm"; els = head(n, N, "기본 요청문 · 빈칸에 스킨을 끼워 쓰는 틀", "요청문 하나에 스킨 · 내용 · 출처만 갈아 끼웁니다", p)
    blocks = [("머리말", "16:9 · 글과 그래프가 장 안에 들어오게 · 겹치지 않게"),
              ("디자인 사양 1 — 스킨", "{SKIN_NAME} {SKIN_COLORS} {SKIN_FEATURE} {SKIN_USAGE}"),
              ("디자인 사양 2 — 배치", "제목 왼쪽 · 날짜와 출처 오른쪽 · 본문 6 : 4 두 단 · 카드"),
              ("내용 구성", "요약(큰 숫자) → 핵심 3~4개 · 그래프 · 강조 문장 한 줄"),
              ("마무리 점검", "출처 {SOURCE} · 한 장 안의 정보량 · 시선 흐름"),
              ("넣을 내용", "{CONTENT}")]
    for k, (t, d) in enumerate(blocks):
        y = 236 + k * 112; hot = k in (1, 5)
        els += [S(p, 110, y, 860, 100, WHITE, radius=10, stroke=ORG if hot else HAIR, sw=3 if hot else 2, anim="fade", dur=0.35, delay=0.05 * k),
                T(p, 134, y + 10, 820, 40, t, fs=26, color=ORG if hot else K, weight=800, lh=1.3, anim="fade", delay=0.05 * k),
                T(p, 134, y + 52, 820, 38, esc(d), fs=24, color=G1, weight=500, lh=1.3, font="mono" if "{" in d else "body", anim="fade", delay=0.05 * k)]
    r = SK[7]
    ex = "1. 컬러 스킨 — %s<br>주요 색상: %s<br>특징: %s<br>활용: %s" % (esc(r[2]), ", ".join("%s(%s)" % (r[i], r[i + 1]) for i in (3, 5, 7)), esc(r[11]), esc(r[13]))
    els += [T(p, 1010, 236, 800, 40, "끼워 넣은 보기 — 스킨 008", fs=26, color=K, weight=800, lh=1.3),
            D.code(p, 1010, 288, 800, 290, ex, fs=24),
            T(p, 1010, 610, 800, 190, "주황 테두리 두 칸만 바꾸면 됩니다.<br>틀 전체 글은 이 장의 발표 노트에 있습니다.", fs=28, color=INK, weight=600, lh=1.5)]
    return D.slide("prompt", els, BG, "[기본 요청문 전체 — 파일 그대로]\n" + R("기본 요청문")[0][1] + "\n\n[주의] 이 틀은 HTML 슬라이드 한 장을 만들게 하는 요청문이다. TAESTEP 교안을 만들 때는 스킨 번호 · 색 코드만 말해도 된다(다음 장).\n" + SRC, tr="fade", section="기본 요청문")

@D.add
def taestep(n, N):
    p = "ts"; els = head(n, N, "TAESTEP 에서 쓰는 법", "번호와 쓸 곳을 함께 말하면 그대로 적용됩니다", p)
    says = [("새 교안 색 잡기", "“스킨 008번 색으로 ○○ 교안 만들어 줘”"),
            ("강조색만 바꾸기", "“이 교안 강조색을 스킨 257번의 주황(#E2622F)으로”"),
            ("그림 화풍 정하기", "“인포그래픽 04번 벤토 그리드 화풍으로 그림 만들어 줘”"),
            ("그래프 고르기", "“그래프 고르기 02번(막대)으로 기수별 수료 인원 그려 줘”")]
    for k, (t, d) in enumerate(says):
        y = 236 + k * 124
        els += [S(p, 110, y, 1700, 108, WHITE, radius=10, stroke=HAIR, sw=2, step=k + 1, anim="rise", dur=0.45),
                T(p, 140, y, 380, 108, t, fs=30, color=K, weight=800, valign="middle", lh=1.2, step=k + 1, anim="fade", delay=0.1),
                T(p, 540, y, 1250, 108, d, fs=30, color=INK, weight=600, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=0.15)]
    els.append(T(p, 110, 744, 1700, 110, "지키는 것 — 글자 24 이상 · 강조색은 한 가지 · 바탕과 글자의 대비 · 이미 스타일을 정한 교안(드론 · 심폐소생술 · 공기호흡기)은 그대로", fs=28, color=G1, weight=600, lh=1.5, step=5, anim="fade"))
    els += D.band(p, "스킨은 색을 고르는 도구입니다 — 한 장에 한 메시지, 강조 한 곳은 그대로 지킵니다", 5, y=880)
    return D.slide("taestep", els, BG, "[클릭] 1~4 말하는 보기, 5 지키는 것 + 결론 띠.\n[판단] 이 장은 파일에 없는 내용으로, 우리 작업 규칙(CLAUDE.md · taestep 스킬)에 맞춰 Claude 가 정리한 사용법이다.\n[주의] 스킨의 색 3~4개를 한 장에 다 쓰면 산만해진다. 바탕 1 · 글자 1 · 강조 1 로 줄여 쓴다. 명품 브랜드 · 자동차 · 영화 분류는 특정 상표를 떠올리게 하는 색이므로 대외 문서에는 쓰지 않는 편이 안전하다(판단).\n" + SRC, tr="fade", section="쓰는 법 · 출처")

@D.add
def source(n, N):
    p = "sc"; els = head(n, N, "출처 · 확인 범위", "받은 파일을 그대로 옮겼고, 내용의 근거는 확인하지 못했습니다", p)
    rows = [("자료", "사용자가 준 엑셀 「디자인스킨허브_스킨300개_정리.xlsx」 · 시트 12개 · 2026. 12. 24. 받음"),
            ("옮긴 방식", "이름 · 색 코드 · 설명 · 요청문은 고치지 않고 옮김. 화면에는 핵심만, 나머지는 노트에 전부"),
            ("확인한 것", "스킨 300개 · 색 코드 형식(299개 #RRGGBB, 032번 첫째 색만 반투명 흰색) · 시트별 개수"),
            ("확인 못 한 것", "원작성자 · 작성 기준, 「2026 트렌드 컬러」 등 유행 설명의 근거, 글꼴의 한글 지원 · 사용 조건"),
            ("Claude 가 더한 것", "색 판의 배치(미리보기), 「먼저 써 볼 열 개」, 「TAESTEP 에서 쓰는 법」, 그래프 꼬리표 줄임말")]
    for k, (t, d) in enumerate(rows):
        y = 240 + k * 132
        if k: els.append(S(p, 110, y - 10, 1700, 2, HAIR, shape="rect", radius=0))
        els += [T(p, 110, y, 330, 110, t, fs=30, color=ORG if k == 3 else K, weight=800, lh=1.3),
                T(p, 460, y, 1350, 110, d, fs=28, color=INK, weight=500, lh=1.45)]
    return D.slide("source", els, BG, "[확인 범위] 글꼴 74짝은 대부분 영문 글꼴이다. 한글 문서 · 교안에는 그대로 쓸 수 없는 것이 많으므로 쓰기 전에 한글 지원과 사용 조건을 확인한다(확인 필요).\n[공개 범위] 이 교안은 잠그지 않은 교안이라 저장소 주소를 알면 받을 수 있다.\n" + SRC, tr="fade")

SECTIONS[:] = [("skinidx", "색 조합 스킨", 300, "서른 분류 · 분류마다 열 개"), (s1, "슬라이드 스타일", 15, "말투와 구성까지 정하는 스타일"), (s2, "인포그래픽 스타일", 20, "그림 요청에 쓰는 화풍 이름"),
               (s3, "그래프 고르기", 25, "상황 → 그래프 · 피할 때"), (s4, "글꼴 짝", 74, "제목 글꼴 + 본문 글꼴"), (s5, "업종별 처방", 161, "업종 90 · 앱 71 · 스타일과 색"),
               (s6, "화면 스타일", 84, "일반 · 모바일 · 대시보드 · 랜딩"), (s7, "스타일 용어", 20, "자주 나오는 스타일 이름 풀이"), (s8, "디자인 용어", 63, "용어 · 한 줄 뜻 · 요청하는 말"),
               (s9, "말 바꾸기", 10, "애매한 말 → 구체적인 말"), (s10, "설계 원칙", 6, "처방전에서 뽑은 공통점"), ("prompt", "기본 요청문", 1, "스킨을 끼워 쓰는 틀")]

if __name__ == "__main__":
    D.save(audience="교안 · 문서 · 발표 자료 제작(본인 · 팀 참고)")
