#!/usr/bin/env python3
# 레퍼런스 014 · 색 스킨 300 — 2026-12-25 (사용자 요청: "색 스킨 300개도 낱개로 다 넣어줘")
# 디자인스킨 허브 「스킨 갤러리」의 색 묶음 300개(갈래 30 × 10)를 갈래마다 한 장씩 싣는다.
# 옮긴 것: 갈래 · 이름 · 색 이름 · 색 값(r014_data.py). 옮기지 않은 것: 설명 문장(특징 · 활용) · 그림.
# 더한 것: 묶음마다 색끼리의 가장 큰 대비(WCAG 2.x 계산) — 글자에 쓸 수 있는 짝이 있는지.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
import math, itertools
from dlib import *
from r014_data import CATS, SKINS

D = Deck("014", "레퍼런스 014 · 색 스킨 300 — 갈래 30가지, 묶음마다 대비 계산",
         "색 묶음 300개 낱개 도감 — 이름 · 색 값 · 색끼리의 가장 큰 대비", "레퍼런스 014 · 색 스킨 300")
T, S = D.T, D.S
SRC = ("[바탕 자료] 디자인스킨 허브 「스킨 갤러리」(design.duonhub.kr/skins.html — 미래이음연구소, 자료 판 4.0 · 2026-07-21 표기, 2026-12-25 읽음). "
       "갈래 · 묶음 이름 · 색 이름 · 색 값은 그 자료 그대로이고, 설명 문장과 그림은 옮기지 않았다.")
SCOPE = ("[확인 범위] 대비 숫자는 이 생성기가 WCAG 2.x 식으로 계산(소수 첫째 자리 버림). 「글자 대비 통과」 = 묶음 안의 두 색 가운데 가장 큰 대비가 4.5 : 1 이상이라는 뜻일 뿐, "
         "그 묶음의 모든 짝이 읽힌다는 뜻이 아니다. 색이 우리 자료에 어울리는지는 판정하지 않았다. 실제 빔프로젝터 · 인쇄물로는 확인하지 못함.")


def fl(r): return math.floor(r * 10) / 10
def best(cs):
    """묶음 안에서 대비가 가장 큰 두 색 → (대비, 어두운 쪽, 밝은 쪽)"""
    r, a, b = max((contrast(a[1], b[1]), a[1], b[1]) for a, b in itertools.combinations(cs, 2))
    if lum(a) > lum(b): a, b = b, a
    return fl(r), a, b
def vcol(r): return GRN if r >= 7 else NAVY if r >= 4.5 else "#9A4A06" if r >= 3 else RED
def short(n): return n[:-3] if n.endswith(" 테마") else n

BY = {c: [s for s in SKINS if s[0] == c] for c, _ in CATS}
STAT = {c: [best(s[2])[0] for s in BY[c]] for c, _ in CATS}
ALL = [best(s[2])[0] for s in SKINS]
N7 = sum(r >= 7 for r in ALL); N45 = sum(4.5 <= r < 7 for r in ALL); N3 = sum(3 <= r < 4.5 for r in ALL); N0 = sum(r < 3 for r in ALL)
FIRST = 4  # 갈래 첫 장의 번호(표지 · 읽는 법 · 차례 다음)


def cell(p, x, y, s, k):
    cat, name, cs = s; r, a, b = best(cs); d = 0.04 * k
    els = [T(p, x, y, 820, 40, short(name), fs=27, color=NAVY, weight=800, lh=1.2, anim="fade", delay=d)]
    for i, (lab, hx, al) in enumerate(cs):
        cx = x + i * 150
        els.append(S(p, cx, y + 44, 142, 60, hx, shape="round", radius=8, stroke="#C5CDDA", sw=1, anim="fade", delay=d))
        els.append(T(p, cx, y + 44, 142, 60, hx + ("<br>" + al.strip() if al else ""), fs=24, color=ink_on(hx), weight=700, align="center", valign="middle",
                     font="mono", lh=1.05, anim="fade", delay=d))
    els.append(T(p, x + 612, y + 44, 208, 60, "%.1f : 1" % r, fs=30, color=vcol(r), weight=800, align="right", valign="middle", lh=1.0, anim="fade", delay=d))
    return els


def cat_slide(ci):
    cid, cname = CATS[ci]; sk = BY[cid]
    def fn(n, N):
        p = "c%02d" % (ci + 1); ok = sum(r >= 4.5 for r in STAT[cid])
        els = D.chrome(n, N, "갈래 %02d / 30 · %s" % (ci + 1, cname))
        ttl = ("「%s」 갈래는 10개 모두 글자 대비를 통과합니다" % cname) if ok == 10 else ("「%s」 갈래는 10개 가운데 %d개가 글자 대비를 통과합니다" % (cname, ok))
        els.append(D.H1(p, ttl, fs=48))
        els += [S(p, 110, 214, 1700, 2, LINE, shape="rect", radius=0),
                T(p, 110, 222, 600, 36, "이름 · 색 값", fs=24, color=MUT, weight=700),
                T(p, 722, 222, 228, 36, "가장 큰 대비", fs=24, color=MUT, weight=700, align="right"),
                T(p, 980, 222, 600, 36, "이름 · 색 값", fs=24, color=MUT, weight=700),
                T(p, 1592, 222, 218, 36, "가장 큰 대비", fs=24, color=MUT, weight=700, align="right")]
        for k, s in enumerate(sk):
            col, row = divmod(k, 5)
            els += cell(p, 110 + col * 870, 270 + row * 124, s, k)
            if row < 4: els.append(S(p, 110 + col * 870, 270 + row * 124 + 114, 830, 1, "#D5DCE8", shape="rect", radius=0))
        r, a, b, nm = max((best(s[2]) + (short(s[1]),) for s in sk), key=lambda t: t[0])
        els += D.band(p, "가장 또렷한 짝 — 「%s」의 %s 위 %s, %.1f : 1" % (nm, b, a, r), 1, y=900)
        notes = ("[클릭] 1 결론 띠.\n[읽는 법] 줄마다 묶음 이름 · 색 값(HEX) · 그 묶음의 두 색 사이에서 가장 큰 대비. 초록 = 7 이상, 남색 = 4.5 이상, 갈색 = 3 이상(큰 글자만), 빨강 = 3 미만.\n[색 이름]\n"
                 + "\n".join("· %s — %s" % (s[1], ", ".join("%s %s%s" % (l, h, al) for l, h, al in s[2])) for s in sk)
                 + "\n" + SCOPE + "\n" + SRC)
        return D.slide("cat-" + cid, els, D.light_bg(n), notes, tr="fade")
    return fn


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 014 · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1700, 250, "색 묶음 300개,<br>이름과 색 값으로 찾습니다", fs=96, color=WHITE, weight=900, lh=1.16, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 490, 1600, 100, "갈래 30가지 × 10개 — 묶음마다 색 값과<br>색끼리의 가장 큰 대비를 함께 실었습니다", fs=32, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    # 갈래마다 첫 묶음의 첫 색 30칸
    for i, (cid, _) in enumerate(CATS):
        els.append(S(p, 110 + i * 56.7, 700, 50, 130, BY[cid][0][2][0][1], shape="rect", radius=6, stroke="#5E7399", sw=1, anim="wipe", dur=0.5, delay=0.8 + i * 0.03))
    els += [T(p, 110, 848, 1400, 40, "띠 한 칸 = 갈래 하나(그 갈래 첫 묶음의 첫 색)", fs=26, color="#C9D3E3", weight=600, anim="fade", delay=1.8),
            T(p, 110, 960, 1500, 40, "인천소방학교 지휘역량강화센터 · 교안 · 문서 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9)]
    return D.slide("cover", els, D.dark_bg(),
        "[표지] 사용자 요청(2026-12-25): 「색 스킨 300개도 낱개로 다 넣어줘」. 레퍼런스 010(색 스킨과 대비)에서 구조만 다룬 사이트의 색 묶음 300개를 갈래마다 한 장씩 실었다.\n" + SCOPE + "\n" + SRC, tr="fade")


@D.add
def howto(n, N):
    p = "hw"; els = D.chrome(n, N, "읽는 법") + [D.H1(p, "한 줄에 이름 · 색 값 · 가장 큰 대비가 들어 있습니다")]
    ex = SKINS[0]; r, a, b = best(ex[2])
    els += [D.card(p, 110, 250, 900, 190, anim="rise")] + cell(p, 146, 286, ex, 0)
    rows = [("이름", "사이트의 묶음 이름 그대로입니다(끝의 ‘테마’만 뗐습니다). Claude 에게 이 이름과 색 값을 함께 말합니다."),
            ("색 값", "묶음마다 색이 3~4개입니다. 칸 안의 글자가 그 색의 HEX 값입니다. 색 이름은 노트에 있습니다."),
            ("가장 큰 대비", "그 묶음의 두 색 사이에서 가장 큰 대비입니다. 4.5 : 1 이상이어야 본문 글자로 쓸 짝이 있습니다.")]
    for k, (h, d) in enumerate(rows):
        y = 250 + k * 112
        els += [D.tag(p, 1060, y + 14, 190, h, step=1, anim="fade", delay=k * 0.1),
                T(p, 1270, y, 540, 104, d, fs=24, color=INK, weight=500, lh=1.4, valign="middle", step=1, anim="fade", delay=0.05 + k * 0.1)]
    lv = [("7 이상", "강화 통과", GRN, N7), ("4.5 이상", "본문 통과", NAVY, N45), ("3 이상", "큰 글자만", "#9A4A06", N3), ("3 미만", "글자 짝 없음", RED, N0)]
    for k, (a1, a2, col, cnt) in enumerate(lv):
        x = 110 + k * 430
        els += [D.card(p, x, 620, 410, 230, step=2, anim="rise", delay=k * 0.08),
                T(p, x + 30, 640, 350, 70, a1, fs=44, color=col, weight=800, lh=1.2, step=2, anim="fade", delay=0.1 + k * 0.08),
                T(p, x + 30, 712, 350, 40, a2, fs=26, color=INK, weight=700, step=2, anim="fade", delay=0.1 + k * 0.08),
                T(p, x + 30, 762, 350, 60, "300개 가운데 <b>%d개</b>" % cnt, fs=30, color=NAVY, weight=600, step=2, anim="fade", delay=0.15 + k * 0.08)]
    els += D.band(p, "묶음의 색은 3~4개뿐입니다 — 여섯 역할로 늘리는 법은 레퍼런스 010 에 있습니다", 3, y=884)
    return D.slide("howto", els, D.light_bg(n),
        "[클릭] 1 세 가지 설명, 2 대비 네 단계와 300개 집계, 3 결론 띠.\n[계산] 집계는 이 생성기가 300개를 모두 계산해 센 값: 7 이상 %d · 4.5 이상 7 미만 %d · 3 이상 4.5 미만 %d · 3 미만 %d(합 %d).\n"
        "[주의] ‘가장 큰 대비’는 그 묶음에서 가장 잘 읽히는 한 짝의 값이다. 나머지 짝은 더 낮다. 반투명 색(‘50%%’ 표시)은 불투명한 값으로 계산했다.\n" % (N7, N45, N3, N0, len(ALL)) + SCOPE + "\n" + SRC)


@D.add
def toc(n, N):
    p = "tc"; els = D.chrome(n, N, "차례 — 갈래 30가지") + [D.H1(p, "갈래 이름으로 찾고, 장 번호로 넘깁니다")]
    for i, (cid, nm) in enumerate(CATS):
        col, row = divmod(i, 10); x = 110 + col * 573; y = 240 + row * 64
        ok = sum(r >= 4.5 for r in STAT[cid])
        els += [T(p, x, y, 70, 56, "%d" % (FIRST + i), fs=26, color=ORG, weight=800, valign="middle", anim="fade", delay=col * 0.1),
                T(p, x + 74, y, 300, 56, nm, fs=26, color=NAVY, weight=700, valign="middle", anim="fade", delay=col * 0.1)]
        for j in range(4):
            els.append(S(p, x + 388 + j * 30, y + 16, 26, 26, BY[cid][0][2][min(j, len(BY[cid][0][2]) - 1)][1], shape="rect", radius=4, stroke="#C5CDDA", sw=1, anim="fade", delay=col * 0.1))
    els += D.band(p, "주황 숫자가 그 갈래의 장 번호입니다 — 갈래마다 한 장, 한 장에 10개", 1, y=900)
    return D.slide("toc", els, D.light_bg(n),
        "[클릭] 1 결론 띠.\n[읽는 법] 숫자 = 그 갈래가 있는 장 번호, 네모 넷 = 그 갈래 첫 묶음의 색. 갈래 이름은 사이트 표기 그대로.\n" + SCOPE + "\n" + SRC)


for _i in range(len(CATS)): D.add(cat_slide(_i))


@D.add
def use(n, N):
    p = "us"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "묶음 이름과 색 값을 함께 적으면 같은 색이 나옵니다")]
    ex = SKINS[0]; hx = " · ".join(c[1] for c in ex[2])
    rows = [("색 지정", "이 교안은 「%s」 색으로 만들어 줘(%s).\n바탕은 가장 밝은 색, 글자는 가장 어두운 색으로 하고 나머지는 강조에만 써 줘." % (short(ex[1]), hx)),
            ("모자란 색 채우기", "이 묶음에는 글자색과 경고색이 없어. 글자는 바탕과 대비 4.5 : 1 이상인 어두운 색으로,\n경고는 빨강 계열 하나로 더해서 여섯 색으로 맞춰 줘."),
            ("대비 점검", "이 묶음으로 만든 장에서 글자 ↔ 바탕 대비를 계산해 4.5 : 1 아래인 곳을 표로 알려 줘.\n고칠 때는 같은 색의 더 진한 단계로 내려 줘.")]
    for k, (h, c) in enumerate(rows):
        y = 260 + k * 200
        els += [D.tag(p, 110, y + 6, 230, h, fill=ORG if k == 0 else NAVY, step=k + 1, anim="fade"),
                D.code(p, 370, y, 1440, 150, c.replace("\n", "<br>"), step=k + 1, anim="rise", delay=0.05)]
    els += D.band(p, "분위기로 고르되, 글자색과 바탕만은 대비 숫자로 정합니다", 4, y=884)
    return D.slide("use", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 지시문, 4 결론 띠.\n[우리 판단] 지시문 세 개는 이 교안에서 새로 쓴 것. 사이트의 색 묶음은 색이 3~4개라 여섯 역할(주색 · 보조 · 강조 · 바탕 · 글자 · 경고)이 다 차지 않는다 — 모자란 역할을 채우는 법은 레퍼런스 010.\n" + SCOPE + "\n" + SRC)


@D.add
def sources(n, N):
    p = "sc"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "색 값은 원자료 그대로, 대비는 직접 계산했습니다")]
    rows = [("옮긴 것", "갈래 30 · 묶음 이름 300 · 색 이름과 색 값 — 디자인스킨 허브 스킨 갤러리(미래이음연구소), 2026-12-25 읽음", NAVY),
            ("옮기지 않은 것", "묶음마다 붙은 설명 문장(특징 · 활용) · 미리보기 그림 · 프롬프트 빌더 — 원문은 사이트에서 봅니다", "#7A8699"),
            ("직접 계산", "묶음마다 가장 큰 대비와 통과 집계 — WCAG 2.x 식(tools/ref-daily/dlib.py), 소수 첫째 자리 버림", GRN),
            ("판정하지 않은 것", "색이 우리 자료(교안 · 보고 · 공지)에 어울리는지 — 우리 일에 쓰는 묶음은 레퍼런스 010 의 20개", "#9A4A06"),
            ("확인 못 한 것", "실제 빔프로젝터 · 복합기 · 휴대전화에서 보이는 색, 사이트의 이용약관 전문", RED)]
    for k, (a, d, col) in enumerate(rows):
        y = 240 + k * 124
        els += [D.tag(p, 110, y + 34, 250, a, fill=col, step=1 if k < 2 else 2, anim="fade", delay=(k % 3) * 0.1),
                T(p, 390, y, 1420, 108, d, fs=26, color=INK, weight=500, valign="middle", lh=1.4, step=1 if k < 2 else 2, anim="fade", delay=0.05 + (k % 3) * 0.1)]
    els += D.band(p, "원문 주소 — design.duonhub.kr/skins.html", 3, y=884)
    return D.slide("sources", els, D.light_bg(n),
        "[클릭] 1 옮긴 것 · 옮기지 않은 것, 2 계산 · 판정 · 확인 못 한 것, 3 결론 띠.\n"
        "[검사한 화면] 생성 뒤 1920×1080 전 장, 1366×768 · 844×390 · 390×844 일부 장을 캡처로 확인. 실제 휴대전화 · 사파리 · 빔프로젝터는 확인하지 못함.\n"
        "[엔진에 없는 효과(제안)] 색 칩을 누르면 HEX 가 복사되는 요소(레퍼런스 010 과 같은 제안).\n" + SCOPE + "\n" + SRC)


if __name__ == "__main__":
    assert len(SKINS) == 300 and all(len(v) == 10 for v in BY.values())
    D.save()
