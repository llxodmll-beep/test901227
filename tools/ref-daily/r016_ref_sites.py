#!/usr/bin/env python3
# 레퍼런스 016 · 디자인 레퍼런스 사이트 지도 — 2026-12-25 (사용자 요청: 공유받은 레퍼런스 사이트를 하나하나 들어가 메뉴를 다 확인해 우리 레퍼런스로)
# 갈래 G(사례 뜯어보기) + C. 바탕: 두온교육 강의실 「레퍼런스 사이트 지도」(duonedu.net/edu/26/12/17-fire/learn.html#refs)의 29곳.
# 조사 원자료: tools/ref-daily/data/r016/*.json (사이트마다 메뉴 · 하위 항목 · 무료 범위 · 확인 범위). 전체 목록 문서: docs/디자인-레퍼런스-사이트-지도.md (이 파일이 함께 만든다).
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *
import json, os

D = Deck("016", "레퍼런스 016 · 디자인 레퍼런스 사이트 지도 — 29곳의 메뉴와 쓰는 법",
         "닮고 싶은 화면을 어디서 찾나 · 사이트마다 메뉴 · 무료 범위 · 우리 자료에 쓰는 법", "레퍼런스 016 · 디자인 레퍼런스 사이트 지도")
T, S, L = D.T, D.S, D.L
GRN = "#1E8E5A"; AMB = "#B26A00"; RED = "#C0392B"; GRY2 = "#D5DCE8"; TINT = "#FDEBDD"
DATA = os.path.join(os.path.dirname(__file__), "data", "r016")
RAW = {}
for g in "ABCDE":
    for s in json.load(open(os.path.join(DATA, g + ".json"), encoding="utf-8")): RAW[s["id"]] = s
MOTION = json.load(open(os.path.join(DATA, "E_motion.json"), encoding="utf-8"))
SRC = ("[바탕] 두온교육 강의실 「레퍼런스 사이트 지도」(duonedu.net — 그 페이지는 2026-12-16 접속 확인이라고 적음). "
       "[우리 확인] 2026-12-25(한국 시각) 사이트마다 직접 열어 메뉴를 확인. 화면의 「확인」 표시 = 직접 열어 봄 · 「일부」 = 그림 등 일부가 안 열림 · 「막힘」 = 자동 접속 차단으로 못 봄. "
       "「우리는 이렇게 씁니다」와 지시어는 우리 판단. 메뉴 이름은 화면 원문.")
STN = {"ok": ("확인", GRN), "part": ("일부 확인", AMB), "block": ("막힘", RED), "login": ("로그인 필요", MUT)}
BR = lambda t: t.replace("\n", "<br>")
GROUPS = ["추천 — 디자인스킨 허브", "공공과 대기업 디자인 기준", "AI 에 바로 붙이는 기준", "실제 서비스 화면과 관리 화면",
          "웹사이트와 첫 화면", "분위기와 발표 자료", "그 밖의 재료와 클로드 안의 레퍼런스"]

def raw_notes(sid, extra=""):
    r = RAW.get(sid)
    if not r: return extra + "\n" + SRC
    out = ["[사이트] %s — %s" % (r["name"], r["url"]), "[확인 범위] " + r.get("checked_note", ""), "[무료 범위] " + str(r.get("free_scope", "")),
           "[AI 에 붙이는 법] " + str(r.get("copy_for_ai", "") or "-"), "[메뉴 전체]"]
    for m in r["menus"]:
        it = " · ".join(str(i) for i in m.get("items", []))
        if len(it) > 700: it = it[:700] + " … (전체는 docs/디자인-레퍼런스-사이트-지도.md)"
        out.append("· %s(%s): %s%s" % (m["name"], m.get("ko", ""), m.get("what", ""), (" — " + it) if it else ""))
    if r.get("unverified"): out.append("[확인 못 한 것] " + " / ".join(str(u) for u in r["unverified"]))
    return (extra + "\n" if extra else "") + "\n".join(out) + "\n" + SRC

def site(sid, g, gi, name, url, st, title, free, menus, use, say, band, extra=""):
    """사이트 한 곳 = 한 장: 왼쪽 메뉴 지도 · 오른쪽 쓰는 법 + 지시어 · 아래 결론 띠"""
    def fn(n, N):
        p = "s" + sid
        els = D.chrome(n, N, "묶음 %d · %s — %s" % (g + 1, GROUPS[g], gi)) + [D.H1(p, title, fs=48)]
        lab, col = STN[st]
        els += [T(p, 110, 208, 190, 44, lab, fs=24, color=WHITE, weight=800, align="center", valign="middle", fill=col, radius=22, pad=0, lh=1.0, anim="fade"),
                T(p, 318, 208, 900, 44, url.replace("https://", ""), fs=26, color=SKY, weight=700, font="mono", valign="middle", lh=1.0, anim="fade", link="url:" + url),
                T(p, 110, 258, 1700, 38, free, fs=24, color=MUT, weight=600, lh=1.3, anim="fade", delay=0.1)]
        els += [D.card(p, 110, 310, 1040, 556, anim="fade", dur=0.4),
                T(p, 138, 324, 600, 40, "메뉴 지도 — " + name, fs=26, color=NAVY, weight=800, lh=1.3, anim="fade", delay=0.1)]
        rh = min(78, 480 // len(menus))
        for k, (a, b) in enumerate(menus):
            y = 376 + k * rh
            els += [T(p, 138, y + 4, 300, rh - 14, a, fs=24, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY if k else ORG, radius=10, pad=4, lh=1.15, anim="rise", dur=0.4, delay=0.15 + k * 0.06),
                    T(p, 456, y, 676, rh - 6, b, fs=24, color=INK, weight=500, valign="middle", lh=1.25, anim="fade", dur=0.4, delay=0.2 + k * 0.06)]
        els += [S(p, 1180, 310, 630, 556, PALE, radius=18, step=1, anim="rise", dur=0.5),
                T(p, 1208, 324, 580, 40, "우리는 이렇게 씁니다", fs=26, color=ORG, weight=800, lh=1.3, step=1, anim="fade", delay=0.1)]
        for k, u in enumerate(use):
            els.append(T(p, 1208, 372 + k * 104, 580, 100, "<b>%d</b>&nbsp; %s" % (k + 1, u), fs=24, color=INK, weight=500, lh=1.3, step=1, anim="fade", delay=0.15 + k * 0.08))
        els.append(D.code(p, 1208, 692, 574, 160, say, fs=24, step=1, anim="fade", delay=0.4))
        els += D.band(p, band, 2, y=892)
        return D.slide("site-" + sid, els, D.light_bg(n),
                       "[클릭] 0 메뉴 지도 → 1 우리는 이렇게 씁니다 + Claude 에게 하는 말 → 2 결론 띠.\n" + raw_notes(sid, extra))
    D.add(fn)

# ───────────────────────── 앞부분
@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 016 · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1700, 250, "닮고 싶은 화면,<br>어디서 찾는지 지도로 그렸습니다", fs=92, color=WHITE, weight=900, lh=1.16, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 490, 1600, 100, "공유받은 레퍼런스 사이트 29곳을 하나씩 열어<br>메뉴 · 무료 범위 · 우리 자료에 쓰는 법을 한 장씩 정리", fs=32, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    cnt = [1, 4, 4, 3, 7, 4, 6]
    short = ["추천", "공공 · 대기업", "AI 에 붙이는 기준", "서비스 화면", "웹 첫 화면", "분위기 · 발표", "재료 · 클로드"]
    x = 110
    for k, t in enumerate(short):
        w = 96 + len(t) * 20
        els.append(T(p, x, 690, w, 64, "%s <b>%d</b>" % (t, cnt[k]), fs=24, color=WHITE, weight=700, align="center", valign="middle", fill=ORG if k == 0 else "#12294C", radius=32, pad=0, lh=1.0, anim="rise", dur=0.5, delay=0.8 + k * 0.08))
        x += w + 12
    els.append(T(p, 110, 960, 1400, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(), "[표지] 정지 표지. 일곱 묶음 29곳.\n[이 교안] 사용자 요청(2026-12-25): 공유받은 레퍼런스 사이트를 하나하나 들어가 메뉴를 다 확인해 우리 레퍼런스로. 하위 메뉴 전체 목록은 docs/디자인-레퍼런스-사이트-지도.md.\n" + SRC, tr="fade")

@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약") + [D.H1(p, "29곳은 일곱 묶음이고, 한 번에 한 곳만 엽니다")]
    rows = [("추천", "디자인스킨 허브", "색 · 처방 · 글꼴 · 그래프 · 용어 — 우리말, 처음이면 여기부터"),
            ("공공 · 대기업 기준", "KRDS · 토스 · Material · Apple", "글자 크기 · 간격 · 대비 같은 ‘숫자 기준’을 가져오는 곳"),
            ("AI 에 붙이는 기준", "getdesign.md · designmd.ai · 21st.dev · shadcn/ui", "기준 문서(DESIGN.md)와 부품 이름을 그대로 복사"),
            ("서비스 · 관리 화면", "Mobbin · Refero · Page Flows", "현황판 · 목록 · 빈 화면 같은 ‘실제 화면’ 찾기"),
            ("웹 첫 화면", "Recent(옛 Godly) · Land-book · Curated · Saaspo · Awwwards · GDWEB · DBCUT", "표지 구도 · 첫인상. 한글 화면은 GDWEB · DBCUT"),
            ("분위기 · 발표", "Pinterest · Behance · Dribbble · Figma 커뮤니티", "색감 모으기 · 발표 자료 틀"),
            ("재료 · 클로드", "눈누 · Coolors · Lucide · Prompt Motion · 클로드 디자인 · 탐색", "글꼴 · 색 · 아이콘 · 움직임 지시문")]
    for k, (a, b, c) in enumerate(rows):
        y = 232 + k * 92
        els += [T(p, 110, y, 330, 76, a, fs=28, color=WHITE, weight=800, align="center", valign="middle", fill=ORG if k == 0 else NAVY, radius=12, pad=0, lh=1.1, step=1 if k else 0, anim="rise", dur=0.4, delay=k * 0.07),
                T(p, 464, y, 700, 76, b, fs=24, color=NAVY, weight=700, valign="middle", lh=1.25, step=1 if k else 0, anim="fade", delay=0.1 + k * 0.07),
                T(p, 1190, y, 620, 76, c, fs=24, color=INK, weight=500, valign="middle", lh=1.25, step=1 if k else 0, anim="fade", delay=0.15 + k * 0.07)]
    els += D.band(p, "여러 곳을 돌지 말고, 만들 화면에 맞는 묶음에서 1개만 고릅니다", 2, y=896)
    return D.slide("summary", els, D.light_bg(n), "[클릭] 0 추천 → 1 나머지 여섯 묶음 → 2 결론 띠.\n[출처] 묶음 이름 · 순서 · 「1개만 고르세요」는 바탕 페이지 그대로. 오른쪽 풀이는 우리 정리.\n" + SRC)

@D.add
def order(n, N):
    p = "od"; els = D.chrome(n, N, "고르는 순서") + [D.H1(p, "그림을 따라 그리지 않고, 기준만 뽑아 옵니다")]
    st = [("1", "화면 종류 정하기", "현황판 · 점검표 · 안내 화면 ·<br>발표 표지 가운데 하나"),
          ("2", "묶음에서 한 곳 열기", "종류에 맞는 사이트 하나.<br>처음이면 디자인스킨 허브"),
          ("3", "화면 1개 캡처", "닮고 싶은 화면 1개만.<br>Win + Shift + S 로 영역 잡기"),
          ("4", "기준 뽑기", "Claude 에 붙이고 색 · 글자 ·<br>간격 · 부품 ‘기준’만 받기")]
    for k, (no, t, d) in enumerate(st):
        x = 110 + k * 432
        els += [D.card(p, x, 260, 404, 560, step=k + 1, anim="rise", dur=0.5, stroke=ORG if k == 3 else LINE, sw=3 if k == 3 else 2),
                T(p, x + 32, 290, 120, 130, no, fs=110, color=ORG if k == 3 else NAVY, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.1),
                T(p, x + 32, 450, 350, 100, t, fs=36, color=NAVY, weight=800, lh=1.25, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 32, 580, 350, 200, d, fs=26, color=INK, weight=500, lh=1.5, step=k + 1, anim="fade", delay=0.2)]
        if k < 3: els.append(L(p, x + 404, 540, 28, 0, sw=4, step=k + 2, anim="wipe", dur=0.3))
    els += D.band(p, "캡처는 견본이 아니라 ‘왜 좋아 보이는지’를 묻기 위한 재료입니다", 5, y=892)
    return D.slide("order", els, D.light_bg(n), "[클릭] 1~4 단계, 5 결론 띠.\n[출처] 네 단계와 「그림을 따라 그리지 않고 기준만 뽑아 옵니다」는 바탕 페이지의 「고르는 순서」 그대로(Mac 은 Cmd+Shift+4).\n" + SRC)

@D.add
def where(n, N):
    p = "wh"; els = D.chrome(n, N, "만들 것 → 갈 곳 (우리 판단)") + [D.H1(p, "만들 화면이 정해지면 갈 곳은 두세 곳으로 줄어듭니다")]
    rows = [("현황판 · 대시보드", ["Mobbin › Web › Screens › Dashboard", "shadcn/ui › Blocks › dashboard-01", "21st.dev › Dashboards"]),
            ("점검표 · 진행 표시", ["KRDS › 컴포넌트 › 단계 표시기", "Mobbin › UI Elements › Checklist", "Refero › UX Patterns"]),
            ("안내 · 빈 화면 · 오류", ["KRDS › 기본 패턴 › 오류 · 확인", "Mobbin › Screens › Empty State", "Apple › Patterns › Feedback"]),
            ("발표 표지 · 첫 장", ["Recent › OG Images", "Land-book › Style › Big Type", "Figma 커뮤니티 › 프레젠테이션"]),
            ("색 · 글꼴 · 아이콘", ["Coolors › Contrast Checker", "눈누 › 무료 폰트 › 허용 범위", "Lucide › Icons"]),
            ("움직임 · 표지 영상", ["Prompt Motion › Kinetic type", "Material › Styles › Motion", "Land-book › Motion"])]
    for k, (a, bs) in enumerate(rows):
        y = 236 + k * 104
        els += [T(p, 110, y, 380, 84, a, fs=28, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=12, pad=0, lh=1.1, step=k // 2 + 1, anim="rise", dur=0.4, delay=(k % 2) * 0.12),
                L(p, 500, y + 42, 40, 0, sw=4, step=k // 2 + 1, anim="wipe", dur=0.3, delay=0.1 + (k % 2) * 0.12)]
        for j, b in enumerate(bs):
            els.append(T(p, 556 + j * 422, y, 408, 84, b, fs=24, color=INK, weight=600, align="center", valign="middle", fill=WHITE, radius=12, pad=6, lh=1.2, stroke=LINE, step=k // 2 + 1, anim="fade", delay=0.15 + (k % 2) * 0.12 + j * 0.05))
    els += D.band(p, "메뉴 이름까지 적어 두면 사이트를 헤매지 않고 그 화면으로 바로 갑니다", 4, y=892)
    return D.slide("where", els, D.light_bg(n), "[클릭] 1 화면(현황판 · 점검표) → 2 안내 · 표지 → 3 재료 · 움직임 → 4 결론 띠.\n[우리 판단] 어느 사이트가 어디에 맞는지는 메뉴를 확인하고 정한 우리 추천. 메뉴 이름은 각 사이트 화면 원문.\n" + SRC)

STAT = [("추천", [("디자인스킨 허브", "ok")]),
        ("공공 · 대기업", [("KRDS", "ok"), ("토스 TDS", "ok"), ("Material", "ok"), ("Apple HIG", "ok")]),
        ("AI 에 붙이는 기준", [("getdesign.md", "ok"), ("designmd.ai", "ok"), ("21st.dev", "ok"), ("shadcn/ui", "part")]),
        ("서비스 화면", [("Mobbin", "part"), ("Refero", "part"), ("Page Flows", "block")]),
        ("웹 첫 화면", [("Recent(Godly)", "part"), ("Land-book", "ok"), ("Curated", "ok"), ("Saaspo", "block"), ("Awwwards", "block"), ("GDWEB", "ok"), ("DBCUT", "ok")]),
        ("분위기 · 발표", [("Pinterest", "part"), ("Behance", "part"), ("Dribbble", "block"), ("Figma", "ok")]),
        ("재료 · 클로드", [("눈누", "ok"), ("Coolors", "ok"), ("Lucide", "ok"), ("Prompt Motion", "ok"), ("클로드 디자인", "login"), ("클로드 탐색", "login")])]

@D.add
def status(n, N):
    p = "st"; els = D.chrome(n, N, "확인 범위 · 2026. 12. 25.") + [D.H1(p, "17곳은 다 열렸고, 6곳은 일부만, 6곳은 열지 못했습니다")]
    for k, (g, ss) in enumerate(STAT):
        y = 232 + k * 82
        els.append(T(p, 110, y, 290, 62, g, fs=26, color=NAVY, weight=800, valign="middle", lh=1.1, anim="fade", delay=k * 0.05))
        for j, (nm, st) in enumerate(ss):
            els.append(T(p, 410 + j * 200, y, 192, 62, nm, fs=24, color=WHITE, weight=700, align="center", valign="middle", fill=STN[st][1], radius=10, pad=2, lh=1.05, anim="rise", dur=0.4, delay=0.1 + k * 0.05 + j * 0.03))
    leg = [("확인 17", GRN, "직접 열어 메뉴를 다 봄"), ("일부 6", AMB, "글 · 분류만(그림 주소 막힘 등)"), ("막힘 4", RED, "자동 접속 차단 — 메뉴 미확인"), ("로그인 2", MUT, "클로드 계정 화면 — 열지 않음")]
    for k, (a, c, b) in enumerate(leg):
        x = 110 + k * 430
        els += [T(p, x, 818, 130, 50, a, fs=24, color=WHITE, weight=800, align="center", valign="middle", fill=c, radius=25, pad=0, lh=1.0, step=1, anim="fade", delay=k * 0.06),
                T(p, x + 140, 818, 290, 50, b, fs=24, color=INK, weight=500, valign="middle", lh=1.1, step=1, anim="fade", delay=0.05 + k * 0.06)]
    els += D.band(p, "막힌 곳은 지어내지 않고 ‘직접 확인 못 함’으로 남겼습니다 — 내 PC 에서는 열립니다", 2, y=896)
    return D.slide("status", els, D.light_bg(n),
        "[클릭] 1 범례 → 2 결론 띠.\n[막힌 곳] Page Flows(Cloudflare 확인 화면) · Saaspo(보안 확인 화면 429) · Awwwards(502) · Dribbble(AWS WAF 확인 화면) — 각각 한 번만 다시 해 보고 멈춤. 사람이 브라우저로 열면 열릴 수 있다(이 검사 환경의 자동 접속이 막힌 것).\n"
        "[일부] Mobbin · Refero · Recent 는 화면 그림을 주는 주소가 막혀 분류 이름과 글만 확인. Pinterest 는 탐색 · Design 분류만, Behance 는 메뉴 · 분야만, shadcn/ui 는 테마 만들기 화면만 못 봄.\n"
        "[Godly] godly.website 는 지금 recent.design 으로 자동 이동한다(직접 확인). recent.design/info 에 ‘Recent also takes the place of Godly’ 문장. 운영자가 같은지는 확인 못 함.\n" + SRC)

# ───────────────────────── 묶음 1 · 추천
site("duonhub", 0, "1 / 1", "디자인스킨 허브", "https://design.duonhub.kr", "ok",
     "디자인스킨 허브 — 우리말로 된 디자인 처방 일곱 메뉴",
     "약관은 ‘회원가입 없이 무료 · 교육 목적’. 화면에서는 로그인 없이 스킨 45개 상세 · 노트북 서식 4개만 열리고 색 코드 · 프롬프트 복사는 로그인",
     [("스킨 갤러리", "색 조합 300개(30갈래 × 10) — 미리보기 · 색 띠 · 특징"),
      ("프롬프트 빌더", "스킨 고르기 → 내용 붙이기 → 완성 프롬프트 복사"),
      ("제미나이 노트북", "요약 스타일 15종 + 인포그래픽 그림 프롬프트 20종"),
      ("디자인 처방전", "업종 161개 처방 · 스타일 84종 · 설계 원칙"),
      ("차트 처방", "상황 25가지별 그래프 — 좋을 때 · 피할 때 · 모두 읽게"),
      ("폰트 페어링", "제목 + 본문 조합 74개(한글 조합은 1개뿐)"),
      ("디자인 용어집", "조립 공식 다섯 칸 · 말 바꾸기 10 · 용어 63개")],
     ["처방전 · 스타일 · 그래프 · 글꼴 · 용어 · 색은 이미 우리 레퍼런스 005~015 으로 옮겨 두었다",
      "새 교안의 색을 잡을 때 처방전의 「정부/공공」 · 「교육」 카드에서 6색과 금지 항목을 본다",
      "숫자 장을 만들기 전 차트 처방에서 ‘피하세요’를 먼저 확인한다"],
     "레퍼런스 006 처방 「이론 교안」대로,\n색은 레퍼런스 010 의 우리 스킨에서\n골라 줘. 그래프는 007 기준으로.",
     "이 사이트의 메뉴는 이미 우리 레퍼런스 005~015 에 나눠 들어 있습니다")

@D.add
def duon2(n, N):
    p = "du2"; els = D.chrome(n, N, "묶음 1 · 추천 — 프롬프트 빌더 · 제미나이 노트북") + [D.H1(p, "프롬프트 빌더와 노트북 서식은 ‘뼈대’만 가져옵니다", fs=48)]
    els += [D.card(p, 110, 232, 830, 630, anim="fade"),
            T(p, 140, 250, 770, 44, "프롬프트 빌더 — 완성 프롬프트의 뼈대", fs=30, color=NAVY, weight=800, anim="fade", delay=0.1)]
    sk = [("머리 지시", "16:9 · HTML · 글자와 그래프가 겹치거나 잘리지 않게"),
          ("디자인 사양 1", "색 스킨 — 이름 · 주요 색 · 특징 · 활용"),
          ("디자인 사양 2", "배치 — 머리 줄(왼쪽 제목 · 오른쪽 날짜/출처) · 본문 2단 60 : 40"),
          ("내용 구성", "요약 → 핵심 구역(그래프 · 핵심 3~4 · 강조 문장)"),
          ("마무리 점검", "아래 출처 표기 · 16:9 · 시선 흐름 · 한 장에 압축"),
          ("붙인 내용", "기사 · 보고서 · 발표 원고를 맨 끝에")]
    for k, (a, b) in enumerate(sk):
        y = 312 + k * 90
        els += [T(p, 140, y, 230, 74, a, fs=24, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=10, pad=0, lh=1.1, step=1, anim="rise", dur=0.4, delay=k * 0.07),
                T(p, 388, y, 530, 74, b, fs=24, color=INK, weight=500, valign="middle", lh=1.25, step=1, anim="fade", delay=0.1 + k * 0.07)]
    els += [D.card(p, 980, 232, 830, 630, anim="fade"),
            T(p, 1010, 250, 770, 44, "제미나이 노트북 — 요약 스타일 15종", fs=30, color=NAVY, weight=800, anim="fade", delay=0.1)]
    styles = ["경영진 보고", "정책 백서", "컨설턴트(논리 나무)", "선생님", "TED 강연", "신문 1면", "토스", "벤토 그리드", "스티브 잡스", "킨포크", "보그 표지", "네오 브루탈리즘", "웹툰 콘티", "게임 퀘스트", "팟캐스트 대담"]
    for k, t in enumerate(styles):
        x = 1010 + (k % 3) * 262; y = 312 + (k // 3) * 66
        els.append(T(p, x, y, 250, 54, t, fs=24, color=WHITE if k < 4 else INK, weight=700, align="center", valign="middle", fill=ORG if k < 4 else PALE, radius=10, pad=0, lh=1.05, step=2, anim="fade", delay=k * 0.03))
    els.append(T(p, 1010, 656, 770, 190, "주황 네 가지(경영진 보고 · 정책 백서 · 컨설턴트 · 선생님)가 우리 일에 맞는 쪽.<br>여기에 인포그래픽 그림 프롬프트 20종(미니멀 · 벤토 · 플랫 · 아이소메트릭 등)이 더 있다. 로그인 없이는 2 + 2개만 열린다.", fs=24, color=INK, weight=500, lh=1.45, step=2, anim="fade", delay=0.4))
    els += D.band(p, "노트북 서식은 레퍼런스 015 에 자세히 — 빌더는 뼈대만 빌립니다", 3, y=892)
    return D.slide("duon2", els, D.light_bg(n),
        "[클릭] 1 빌더 뼈대 → 2 노트북 서식 → 3 결론 띠.\n[출처] 프롬프트 빌더 화면: 세 단계(스킨 선택 → 내용 붙여넣기 + 푸터 출처 표기 → 전체 복사). 완성 프롬프트는 ‘빅4 컨설팅 스타일 · 16:9 · HTML · 본문 2단 60:40’ 으로 고정 — 머리글 수준만 옮겼고 전문은 옮기지 않음. 화면 문구: 입력한 내용은 브라우저에만 저장.\n"
        "[노트북] 요약 스타일 15종 이름: One More Thing(스티브 잡스) · TOSS BLUE LUXE · THE KINFOLK SERIF · BENTO BOLD · NEO-BRUTALISM EDGE · CLASSIC MAGAZINE(보그) · The Logic Tree(컨설턴트) · TED TALK NARRATIVE · THE HEADLINE(신문 1면) · EXECUTIVE ONE-PAGER(경영진 보고) · FRIENDLY CLASSROOM(선생님) · STORYBOARD TOON · QUEST LOG · TALK SHOW SCRIPT · POLICY WHITE PAPER(정책 백서). 쓰는 법: 맞춤 지침 열기 → 프롬프트 붙여넣기 → 요약 명령.\n"
        "[우리 판단] 주황 네 가지 추천, ‘뼈대만 빌린다’.\n" + raw_notes("duonhub"))

# ───────────────────────── 묶음 2 · 공공과 대기업
site("krds", 1, "1 / 4", "KRDS", "https://www.krds.go.kr", "ok",
     "KRDS — 공공 화면의 기준을 숫자째 가져오는 곳",
     "행정안전부 운영 · 로그인 없이 전부 열림 · 유료 표시 없음(저작권 메뉴는 열어 보지 않음)",
     [("시작하기", "디자이너 · 개발자 · 정부 관계자별 안내, 리소스 다운로드"),
      ("디자인 스타일", "색상 · 타이포그래피 · 형태 · 레이아웃 · 아이콘 · 엘리베이션 · 토큰"),
      ("컴포넌트", "아이덴티티 · 탐색 · 레이아웃 및 표현 · 액션 · 선택 · 피드백 · 도움 · 입력"),
      ("기본 패턴", "입력 폼 · 목록 탐색 · 오류 · 확인 · 동의 · 필터링·정렬 등 12개"),
      ("서비스 패턴", "방문 · 검색 · 로그인 · 신청 · 정책 정보 확인 — 여정별"),
      ("소식·소통", "새소식 · 자주 묻는 질문 · 적용 사례 · 자료실 · 동영상"),
      ("KRDS 소개", "디자인 원칙 7 · 네이밍 원칙 · 디지털 포용(접근성)")],
     ["업무 화면 · 보고용 화면의 글자 크기와 줄 간격을 KRDS 숫자로 지정한다",
      "오류 · 빈 화면 · 확인 창은 「기본 패턴」의 오류 · 확인 · 사용자 피드백을 본다",
      "긴급 공지 · 단계 표시기 같은 부품 이름을 그대로 Claude 에게 말한다"],
     "KRDS 기준으로: 본문 17px · 줄 간격\n150% · 모서리 최대 12px · 본문 대비\n4.5:1 이상으로 맞춰 줘.",
     "‘공공기관답게’라는 말 대신 KRDS 의 숫자를 줍니다")

@D.add
def krds2(n, N):
    p = "kr2"; els = D.chrome(n, N, "묶음 2 · 공공과 대기업 디자인 기준 — KRDS 의 숫자") + [D.H1(p, "KRDS 에서 그대로 옮겨 쓸 숫자 여섯 가지", fs=48)]
    cards = [("글자", "17px", "본문 기본 크기 · 줄 간격 150%<br>글꼴 Pretendard GOV"),
             ("모서리", "2~12px", "다섯 단계 2 · 4 · 6 · 10 · 12px<br>가장 둥글어도 12px"),
             ("폭", "1200px", "내용 영역 최대 폭<br>나눔 기준 360 · 768 · 1024 · 1280"),
             ("대비", "4.5 : 1", "본문 글자 최소 대비<br>선명한 화면 모드는 15 : 1"),
             ("아이콘", "24px", "기준 크기(16 · 20 · 24 · 32 · 40)<br>4 또는 8 의 배수"),
             ("색", "5색 뼈대", "주색 #256EF4 · 보조 #063A74<br>글자 #1E2124 · 위험 #DE3412 · 성공 #228738")]
    for k, (a, v, d) in enumerate(cards):
        x = 110 + (k % 3) * 578; y = 236 + (k // 3) * 320
        els += [D.card(p, x, y, 544, 296, step=k // 3 + 1, anim="rise", dur=0.5, delay=(k % 3) * 0.1),
                T(p, x + 30, y + 22, 300, 40, a, fs=26, color=MUT, weight=700, step=k // 3 + 1, anim="fade", delay=0.1 + (k % 3) * 0.1),
                T(p, x + 30, y + 66, 490, 96, v, fs=72, color=ORG if k == 0 else NAVY, weight=900, lh=1.1, step=k // 3 + 1, anim="fade", delay=0.15 + (k % 3) * 0.1),
                T(p, x + 30, y + 176, 490, 100, d, fs=24, color=INK, weight=500, lh=1.45, step=k // 3 + 1, anim="fade", delay=0.2 + (k % 3) * 0.1)]
    els += D.band(p, "색 값은 화면 그림이 아니라 KRDS 의 토큰 파일에서 읽은 값입니다", 3, y=896)
    return D.slide("krds2", els, D.light_bg(n),
        "[클릭] 1 글자 · 모서리 · 폭 → 2 대비 · 아이콘 · 색 → 3 결론 띠.\n[출처] KRDS 디자인 스타일의 타이포그래피 · 형태 · 레이아웃 · 아이콘 · 선명한 화면 모드 쪽(직접 열어 읽음, 2026-12-25). 화면 문구: ‘국문과 영문 모두 Pretendard GOV 서체’, ‘17px을 기본 크기’, ‘최대 1200px의 콘텐츠 영역’, ‘2px~12px의 래디어스 값’. "
        "색 HEX 는 본문에 그림으로만 있어 사이트의 토큰 파일(/resources/css/token/krds_tokens.css)에서 읽음: primary-50 #256ef4 · secondary-70 #063a74 · gray-90 #1e2124 · danger-50 #de3412 · success-50 #228738. 본문 대비 4.5:1 은 색상 쪽 설명, 선명한 화면 모드는 본문 7:1 → 15:1.\n"
        "[주의] 우리 교안은 발표 화면이라 글자는 1920 기준 24 이상(우리 규칙)이 먼저다. KRDS 의 17px 은 업무 화면(웹) 기준.\n[확인 필요] 컴포넌트 수: 화면 표기 ‘총 37 건’과 링크 55개(세어 봄)가 다름.\n" + raw_notes("krds"))

site("toss", 1, "2 / 4", "토스 디자인 시스템", "https://tossmini-docs.toss.im/tds-mobile", "ok",
     "토스 TDS — 휴대폰 화면의 글자 단계와 회색 단계 본보기",
     "모바일 웹용 개발 문서 · 로그인 없이 열림 · 문구(UX 라이팅) 문서는 이 사이트 메뉴에 없음",
     [("소개", "TDS 가 무엇이고 무엇을 지향하는지"),
      ("시작하기", "개발자용 설치 세 단계(패키지 설치 등)"),
      ("파운데이션", "Colors(10색 계열 × 10단계) · Typography(20단계)"),
      ("컴포넌트", "낱개 35개 + 묶음 8개 — Dialog · Toast · BottomCTA 등"),
      ("유틸리티", "창 · 알림을 띄우는 코드 도구"),
      ("마이그레이션", "옛 판에서 옮기는 안내")],
     ["휴대폰 화면 글자 단계는 Typography 표(일반 본문 17 · 작은 본문 15 · 제목 22~30)를 본다",
      "‘회색 10단계 + 강조색 하나’ 구성을 업무 화면 색 정리의 본보기로 삼는다",
      "확인 창 · 알림 · 아래 고정 단추는 Dialog · Toast · BottomCTA 이름으로 시킨다"],
     "휴대폰 화면은 토스 TDS 처럼:\n본문 17 · 제목 22~30, 회색 단계 +\n강조색 하나, 아래에 고정 단추.",
     "바탕 페이지가 말한 ‘쉬운 문구’ 문서는 이 주소에서 찾지 못했습니다")

site("m3", 1, "3 / 4", "Material Design 3", "https://m3.material.io", "ok",
     "Material Design — 부품 이름과 화면 크기 나눔의 표준",
     "구글 운영 · 로그인 없이 전부 열림 · 유료 없음. 그림 · 일부 표는 이번 확인에서 보이지 않음",
     [("Get started", "Material 이 무엇인지와 자료 안내"),
      ("Develop", "플랫폼별 개발 문서(안드로이드 · 웹 등)"),
      ("Foundations", "Accessibility · Content design · Layout · Interaction · Design tokens"),
      ("Styles", "Color · Elevation · Icons · Motion · Shape · Spacing · Typography"),
      ("Components", "Action · containment · communication · navigation · selection · text input"),
      ("Blog", "소식 · 따라 하기 글(2018~2026)")],
     ["모서리 값은 Shape 의 단계표(0 · 4 · 8 · 12 · 16 · 20 · 28dp …)를 자로 쓴다",
      "화면 크기 점검은 Breakpoints(600 · 840 · 1200 · 1600dp)로 나눠 본다",
      "움직임 기준은 Styles › Motion 의 Easing and duration · Transitions"],
     "모서리는 Material 단계 중 8 또는\n12 로 통일, 움직임은 Material 의\nemphasized 감속 느낌으로 차분하게.",
     "부품 이름을 모를 때 여기 Components 목록에서 이름을 찾습니다")

site("hig", 1, "4 / 4", "Apple 휴먼 인터페이스 가이드", "https://developer.apple.com/design/human-interface-guidelines", "ok",
     "Apple 가이드 — 휴대폰 화면 설계 원칙, 한국어판이 있습니다",
     "로그인 없이 열림 · 한국어판은 주소에 /kr/ (글 158개 가운데 17개는 제목이 영어 그대로) · 개별 글 본문은 열지 않음",
     [("Getting started", "플랫폼별 디자인 출발점(iOS · iPadOS · macOS 등)"),
      ("Foundations", "Accessibility · Color · Layout · Typography · Motion · Writing 등 18개"),
      ("Patterns", "Feedback · Loading · Onboarding · Searching · Charting data 등 25개"),
      ("Components", "Content · Layout · Menus · Navigation · Presentation 등 8묶음"),
      ("Inputs", "제스처 · 키보드 · 포인터 등 입력 수단 13개"),
      ("Technologies", "애플 기술 · 서비스별 지침 29개")],
     ["교안의 글자 위계 · 여백 · 대비는 Foundations 의 Typography · Layout · Accessibility 를 기준 문서로",
      "앱의 팝업 · 시트 · 알림은 Components › Presentation(Alerts · Sheets · Popovers)",
      "단추 · 메뉴 글귀는 Foundations › Writing(글쓰기)"],
     "휴대폰 화면은 Apple 가이드의\nLayout · Accessibility 원칙으로:\n누르는 곳은 넉넉히, 글은 짧게.",
     "영어가 부담이면 주소에 /kr/ 을 넣어 한국어판으로 엽니다")

# ───────────────────────── 묶음 3 · AI 에 바로 붙이는 기준
site("getdesign", 2, "1 / 4", "getdesign.md", "https://getdesign.md", "ok",
     "getdesign.md — 유명 사이트의 기준 문서를 통째로 받는 곳",
     "무료 DESIGN.md 135개(받기 · 복사) · 카탈로그 733개와 템플릿 · 움직이는 배경은 유료(Pro 월 $29~)",
     [("Free DESIGN.md", "무료 135개 — 이름 · 한 줄 설명 · 9개 분류"),
      ("Website catalog", "733개(유료) — 사이트별 캡처와 토큰 요약"),
      ("DESIGN.md Pro", "글이나 주소로 사이트 · 앱 화면 만들기(유료 편집기)"),
      ("MCP", "내 AI 도구에 연결하는 지시문 [Copy prompt]"),
      ("Private DESIGN.md", "내가 정한 사이트 한 곳을 분석해 주는 유료 상품($39)"),
      ("Animated backgrounds", "움직이는 배경 47종(소스는 유료 회원)"),
      ("Pricing", "Free · Pro Individual · Pro Team")],
     ["IBM · Notion 같은 ‘문서 · 업무 도구’ 성격의 무료 파일을 받아 머리글 틀을 본다",
      "파일의 Do's and Don'ts 자리에 우리 「AI 티 없애기」 규칙을 옮겨 적는다",
      "그대로 닮게 만들지 않는다 — 색 · 로고는 우리 것으로 바꾼다"],
     "첨부한 DESIGN.md 의 머리글 틀만\n쓰고, 값은 소방 교육기관 업무 화면\n기준으로 바꿔서 다시 써 줘.",
     "받은 파일은 ‘틀’로 쓰고, 값은 우리 기준으로 갈아 끼웁니다",
     extra="[사이트 문구] ‘Independent analysis of publicly observable patterns … Not affiliated with or endorsed by’ — 각 회사가 만든 공식 문서가 아니라 공개된 화면을 분석한 것.")

site("designmd", 2, "2 / 4", "designmd.ai", "https://designmd.ai", "ok",
     "designmd.ai — 사람들이 올린 기준 문서 440개를 골라 받는 곳",
     "화면 문구로는 전부 무료 · 보기와 찾기는 로그인 없이 · 올리기 · 좋아요는 GitHub 로그인",
     [("Explore", "카드 목록 440개 — 태그 · 정렬 · 라이선스 거르기"),
      ("Featured · Trending", "고른 것 3개 · 이번 주 인기 12개 · 새로 올라온 것"),
      ("파일 한 개 화면", "Light / Dark · Visual(색 · 글자 · 부품 견본) / Raw(원문)"),
      ("MCP", "AI 도구에서 바로 찾고 받기(받기는 무료 키 필요)"),
      ("CLI", "터미널 명령으로 받기"),
      ("DESIGN.md Format", "형식 설명 — Colors · Typography · Spacing · Components 등")],
     ["태그 dashboard 로 걸러 업무 현황판의 색 ‘역할 이름’(바탕 · 면 · 글자)을 참고한다",
      "Visual 탭의 배치(색 견본 + 글자 단계 + 부품 + 할 것/말 것)를 우리 기준 안내 장의 본보기로",
      "개인이 올린 자료라 품질이 고르지 않다 — 받은 수 · 라이선스를 보고 고른다"],
     "아래 붙인 DESIGN.md 를 그대로\n따르지 말고, 색 역할 이름과 글자\n단계 구조만 우리 화면에 맞춰 줘.",
     "Raw 탭의 [Copy] 한 번이면 Claude 에 붙일 준비가 끝납니다")

@D.add
def dmd(n, N):
    p = "dm"; els = D.chrome(n, N, "묶음 3 · AI 에 바로 붙이는 기준 — DESIGN.md 한 장의 구조") + [D.H1(p, "기준 문서는 ‘값 묶음’과 ‘글 설명’ 두 층으로 되어 있습니다", fs=48)]
    els += [S(p, 110, 232, 520, 630, NAVY, radius=18, anim="fade"),
            T(p, 140, 250, 460, 44, "위쪽 — 값 묶음(토큰)", fs=28, color="#FFB37A", weight=800, anim="fade", delay=0.1)]
    tk = ["이름 · 분위기 한 문단", "색 — 역할 이름마다 값", "글자 — 역할별 크기 · 굵기", "모서리 · 간격 눈금", "부품 — 위 값을 가리켜 정의"]
    for k, t in enumerate(tk):
        els.append(T(p, 140, 312 + k * 104, 460, 88, t, fs=26, color=WHITE, weight=700, valign="middle", fill="#12294C", radius=12, pad=18, lh=1.2, step=1, anim="rise", dur=0.4, delay=k * 0.07))
    els += [D.card(p, 660, 232, 1150, 630, anim="fade"),
            T(p, 690, 250, 1090, 44, "아래쪽 — 글 설명(머리글 11개)", fs=28, color=NAVY, weight=800, anim="fade", delay=0.1)]
    hd = [("Overview", "분위기와 화면 리듬"), ("Colors", "색의 쓰임새와 까닭"), ("Typography", "어떤 글자를 어디에"), ("Layout", "격자 · 여백 · 구획"),
          ("Elevation & Depth", "그림자 · 겹침"), ("Shapes", "모서리 · 도형"), ("Components", "부품별 바탕 · 글자 · 여백"), ("Do's and Don'ts", "할 것 · 하지 말 것"),
          ("Responsive Behavior", "작은 화면에서 바뀌는 것"), ("Iteration Guide", "고쳐 나갈 때의 지침"), ("Known Gaps", "다루지 못한 부분")]
    for k, (a, b) in enumerate(hd):
        x = 690 + (k % 2) * 550; y = 312 + (k // 2) * 90
        hot = a == "Do's and Don'ts"
        els += [T(p, x, y, 290, 74, a, fs=24, color=WHITE, weight=800, align="center", valign="middle", fill=ORG if hot else NAVY, radius=10, pad=2, lh=1.1, font="mono", step=2, anim="rise", dur=0.4, delay=k * 0.04),
                T(p, x + 300, y, 240, 74, b, fs=24, color=INK, weight=500, valign="middle", lh=1.2, step=2, anim="fade", delay=0.05 + k * 0.04)]
    els += D.band(p, "우리 규칙(명조 안 씀 · 빛 번짐 안 씀)은 ‘할 것 · 하지 말 것’ 칸에 적습니다", 3, y=892)
    return D.slide("dmd", els, D.light_bg(n),
        "[클릭] 1 값 묶음 → 2 머리글 11개 → 3 결론 띠.\n[출처] getdesign.md 의 IBM DESIGN.md 쪽 FAQ: ‘It covers overview, colors, typography, layout, elevation & depth, shapes, components, do's and don'ts, responsive behavior, iteration guide, and known gaps.’ + /what-is-design-md 의 형식 설명(위쪽 YAML 값 묶음 + 아래 글 본문). 파일 본문 탭은 이번 확인에서 비어 보여 머리글 이름까지만 확인(Iteration Guide 는 이름만).\n"
        "[함께 보기] designmd.ai 의 형식 설명은 Colors · Typography · Spacing · Components · Elevation · Guidelines 여섯 칸. 사이트 문구: ‘DESIGN.md is Google's new open format — a single markdown file your AI coding tool reads’.\n"
        "[바탕 페이지의 6목차] 위계 · 간격 · 색(#코드와 비율) · 글자 · 부품 · 상태(빈 화면 · 오류 · 휴대폰) — 우리 자료에는 이 여섯 칸이면 충분하다(뒤 「TAESTEP 에 넣는 법」 장).\n" + SRC)

site("21st", 2, "3 / 4", "21st.dev", "https://21st.dev", "ok",
     "21st.dev — 부품 하나만 바꾸고 싶을 때 여는 곳",
     "무료: 둘러보기 · 검색 · 저장, AI 용 복사는 하루 2번 · 유료 Professional(연 결제 시 월 $10)은 복사 무제한",
     [("Library › Components", "12K — Buttons · Cards · Forms · Dashboards · Navigation 등"),
      ("Library › Templates", "542 — 통째 사이트 틀(일부 유료)"),
      ("Library › Themes", "1.1K — 색 · 모서리 · 글자를 바꾸는 테마"),
      ("Library › Icons", "17,579 — 여러 아이콘 세트를 뜻으로 검색"),
      ("Inspiration", "실제 앱 · 사이트 화면을 ‘순간’으로 검색"),
      ("Taste · Canvas", "좋아하는 것과 까닭 저장 · 안을 나란히 놓고 고르기"),
      ("Docs · Pricing", "문서 · 요금(Starter 무료 / Professional)")],
     ["Dashboards · Stats & KPIs · Tables · Steppers · Empty States 분류를 앱 화면 참고로 본다",
      "우리 앱은 React 가 아니라 코드를 그대로 못 쓴다 — 캡처나 [Copy prompt] 내용을 Claude 에 준다",
      "레퍼런스를 줄 때 ‘왜 좋은지’ 한 줄을 붙인다(이 사이트의 Taste 방식)"],
     "첨부한 카드 배치를 TAESTEP 의 순수\nHTML · CSS 로 옮겨 줘. 그림자 없이,\n모서리 8px, 강조색은 하나만.",
     "통째로 닮지 않고, 단추 · 카드 · 표 하나씩만 가져옵니다")

site("shadcn", 2, "4 / 4", "shadcn/ui", "https://ui.shadcn.com", "part",
     "shadcn/ui — Claude 가 가장 잘 알아듣는 부품 이름표",
     "전부 무료 · 열린 소스 · 로그인 없음. 테마 만들기(/create) 화면만 이번에 보지 못함",
     [("Docs", "설치 · 테마 잡기 · 폼 · 레지스트리 안내"),
      ("Components", "부품 66개(세어 봄) — Sheet · Empty · Skeleton 등"),
      ("Blocks", "조립된 화면 — dashboard-01 · Sidebar 16 · Login 5 · Signup 5"),
      ("Charts", "Area · Bar · Line · Pie · Radar · Radial · Tooltips 예시"),
      ("Directory", "남이 만든 부품 묶음 673개(각자 조건)"),
      ("Typeset", "본문 글 조판 규칙을 조절해 보고 복사"),
      ("Colors", "Tailwind 색 전체 표(50~950 단계) — 눌러서 값 복사")],
     ["부품 이름 66개를 우리 화면 부품의 공통 이름으로 쓴다(예: Sheet = 옆에서 나오는 판)",
      "dashboard-01(옆 메뉴 + 요약 카드 + 그래프 + 표)을 현황판 배치의 기준으로",
      "Colors 의 Neutral · Zinc 단계를 먹색 화면의 면 · 선 · 글자 단계 고르는 자로"],
     "이 표를 shadcn/ui 스타일 표로,\n빈 화면은 Empty, 받는 중은\nSkeleton 으로 만들어 줘.",
     "‘shadcn/ui 스타일로’ 한마디가 긴 설명을 대신합니다")

# ───────────────────────── 묶음 4 · 실제 서비스 화면
site("mobbin", 3, "1 / 3", "Mobbin", "https://mobbin.com", "part",
     "Mobbin — 실제 앱 · 웹 화면 60만 장을 화면 종류로 찾는 곳",
     "무료: 앱 · 사이트 일부만, 흐름(Flows) · 검색은 제외 · Pro 월 $10(연 결제). 화면 그림은 이번 확인에서 보지 못함(분류 이름 · 장수만)",
     [("Mobile / Web / Sites", "휴대폰 앱 · 웹앱 · 웹사이트 세 갈래"),
      ("Categories", "업종별 — Mobile 22 · Web 25묶음"),
      ("Screens", "화면 종류 — Dashboard · Empty State · Error · Kanban Board 등"),
      ("UI Elements", "Control · Imagery · Overlay · View — Accordion · Dialog · Badge 등"),
      ("Flows", "여러 화면이 이어지는 흐름(무료에서는 제외)"),
      ("Sites › Sections · Styles", "웹사이트의 구역과 스타일"),
      ("Pricing · MCP · Colors", "요금 · AI 도구 연결 · 색 이름 사전")],
     ["현황판은 Web › Screens 의 Dashboard 계열(Admin · Status · Monitoring)에서 찾는다",
      "빈 화면 · 오류 · 완료 안내는 Screens › Communication 묶음(Empty State · Error)",
      "점검표 · 진행 표시는 UI Elements 의 Checklist · Progress Indicator"],
     "첨부한 화면에서 그림은 따라 하지\n말고, 정보 순서 · 칸 나눔 · 글자\n위계 기준만 뽑아 줘.",
     "‘이런 화면이 실제로 어떻게 생겼나’가 궁금할 때 여는 곳입니다",
     extra="[사이트 문구] ‘Over 600,000 shipped screens, new every week.’ 요금은 캡처로 확인: Pro $10/월 · Team $16/인·월(연 결제).")

site("refero", 3, "2 / 3", "Refero", "https://refero.design", "part",
     "Refero — 현황판 참고에 강하고, 분위기 꼬리표로 거릅니다",
     "무료: 전체의 약 3%만 · 꼬리표/회사 검색 · 조사(Research) 하루 3회. 목록 그림과 개인 요금은 이번 확인에서 보지 못함",
     [("New research", "만들 것을 글로 적으면 맞는 화면을 찾아 주는 조사 모드"),
      ("Websites", "홍보 · 소개 사이트(업종별 36)"),
      ("Web apps", "웹앱(업종별 41)"),
      ("iOS apps", "아이폰 앱(업종별 36)"),
      ("Styles", "분위기 꼬리표 44 — Minimal & clean · White with one accent 등"),
      ("Pricing", "Free · Pro · Team(좌석당 월 $20) · Lifetime"),
      ("Connect MCP", "AI 도구에 연결")],
     ["Styles 꼬리표 이름(White with one accent · Minimal & clean)을 그대로 분위기 지시어로 쓴다",
      "현황판은 Page Types › Dashboard, 점검표는 UX Patterns › Checklist",
      "조사 모드에 영어로 한 줄(예: dashboard with charts and table) — 하루 3회 무료"],
     "분위기는 ‘흰 바탕에 강조색 하나,\n덜어 낸 깔끔한 화면’(White with\none accent · Minimal & clean).",
     "화면을 못 찾아도 ‘스타일 꼬리표 이름’은 지시어로 남습니다",
     extra="[확인 한계] 목록이 ‘Failed to Fetch’ 로 비어 나옴(그림 · 자료 주소 막힘). Page Types · UX Patterns · UI Elements 는 첫 15개씩만 확인.")

# ───────────────────────── 묶음 5 · 웹사이트와 첫 화면
site("godly", 4, "1 / 7", "Recent(옛 Godly)", "https://recent.design", "part",
     "Godly 주소는 이제 Recent 로 넘어갑니다 — 표지 참고는 OG Images",
     "godly.website → recent.design 자동 이동(직접 확인) · 로그인 없이 목록과 분류가 열림 · 그림은 이번 확인에서 보지 못함",
     [("Design", "첫 화면 — 고른 디자인 피드"),
      ("Launch Videos", "제품 출시 영상 모음"),
      ("Websites", "웹사이트(옛 Godly 가 하던 일) — AI · Agency · Portfolio · SaaS 등"),
      ("OG Images", "링크를 붙이면 뜨는 가로 한 장 그림"),
      ("App Screenshots · Icons", "앱스토어 소개 화면 · 앱 아이콘"),
      ("Tools · Skills", "디자인 도구 모음 · AI 용 디자인 스킬"),
      ("Jobs · Sponsor · Info", "일자리 · 광고 안내 · 소개")],
     ["발표 표지 한 장은 OG Images 가 가장 가깝다 — 가로 한 장에 제목 · 로고만",
      "영상 표지를 구상할 때 Launch Videos 의 첫 장면과 글자 얹는 방식을 본다",
      "Websites 는 해외 최신 경향 — 그대로가 아니라 구도만 본다"],
     "첨부한 그림의 구도(제목 자리 ·\n여백 · 글자 크기 비율)만 따서\n교안 표지 기준을 뽑아 줘.",
     "즐겨찾기에 Godly 가 있다면 주소를 recent.design 으로 바꿉니다",
     extra="[관계] recent.design/info 화면 문구: ‘Recent also takes the place of Godly, the popular website inspiration gallery, with a broader feed that goes beyond sites alone.’ 운영자가 같은지 · 옛 Godly 자료가 그대로인지는 확인 못 함.")

site("landbook", 4, "2 / 7", "Land-book", "https://land-book.com", "ok",
     "Land-book — 첫 화면을 여섯 축으로 걸러 봅니다",
     "무료(Basic): 분류 · 구역 · 움직임 · 제목 문구 일부만, 보드 3개 · Pro 월 $9. 바탕 페이지의 ‘무료입니다’보다 좁다",
     [("Websites", "전체 화면 갤러리 — 쪽 종류 칩 13개 · 정렬 4가지"),
      ("Filters", "Industry 37 · Style 25 · Type 14 · Typography · Color · Platform"),
      ("Sections", "Hero · Features · How it works · Stats · FAQ · Pricing 등 14"),
      ("Motion", "움직임 모음"),
      ("OG Images", "공유 미리보기 그림"),
      ("Headlines", "제목 문구 모음(말투별)"),
      ("Templates · Experts", "웹사이트 틀 · 디자이너/제작사 목록")],
     ["표지는 Filters 에서 Style = Big Type · Dark Colors 로 걸러 큰 글자 구도를 본다",
      "숫자 장은 Sections › Stats, 절차 장은 How it works, 질의응답 장은 FAQ",
      "장 제목을 다듬을 때 Headlines 의 예문을 본다"],
     "숫자 강조 장을 Stats 구역처럼:\n숫자 3개를 크게, 설명은 한 줄,\n장식 없이 여백으로 나눠 줘.",
     "Sections 의 구역 이름이 우리 교안의 ‘장 유형’과 그대로 맞습니다",
     extra="[사이트 문구] ‘Browse 12,000+ website examples.’ · ‘Browse 45,000+ categorized website sections’.")

site("curated", 4, "3 / 7", "Curated Design", "https://curated.design", "ok",
     "Curated — 고른 사이트의 기준 문서를 바로 복사합니다",
     "둘러보기 무료 · 구역은 3,504개 중 16개만 무료 · 기준 문서(design.md)는 짧은 판 무료, 전체는 유료",
     [("Websites", "실제 운영 중인 사이트 2,947곳 갤러리"),
      ("Browse", "업종 · 스타일로 둘러보기"),
      ("Sections", "구역별 모음 — Statistics · Bento · FAQ 등"),
      ("Design systems", "사이트별 색 · 글꼴 · 값 — Light 1,473 · Dark 1,075"),
      ("MCP", "AI 코딩 도구 연결"),
      ("Store · Pricing", "Framer 틀 가게 · 요금"),
      ("About · Changelog", "소개 · 바뀐 내용")],
     ["닮고 싶은 사이트 한 곳의 design.md 짧은 판을 복사해 Claude 에 붙인다 — 캡처 단계를 건너뛴다",
      "먹색 앱 화면과 가까운 기준은 Design systems 에서 Dark 로 걸러 찾는다",
      "움직임이 많은 사이트가 대부분이라 ‘차분한 화면’은 Minimal 로 한 번 더 거른다"],
     "아래 design.md 에서 색 수 ·\n글자 단계 · 여백 규칙만 남기고\n우리 업무 화면용으로 줄여 줘.",
     "캡처 없이 ‘기준 문서’부터 받을 수 있는 유일한 갤러리입니다",
     extra="[사이트 문구] ‘The colors, fonts and tokens of 2,947 live sites, read from their CSS. Copy one as DESIGN.md, or let your agent pull it.’ 구역별 프롬프트 복사는 무료 계정 2회(화면 표기).")

site("gdweb", 4, "4 / 7", "GDWEB", "https://www.gdweb.co.kr", "ok",
     "GDWEB — 한글 화면 수상작을 분야 · 느낌 낱말로 거릅니다",
     "선정작 목록 · 거르기 · 순위는 로그인 없이 열림 · 심사 등록 · 수상 신청은 회원 기능",
     [("선정작품", "올해 선정작 — 분야 37 · 타겟층 11 · 표현방법 16 · 디자인컨셉 22 · 컬러 13"),
      ("연도별 선정작", "지난 해 수상작 · 선정작(2005년부터)"),
      ("수상안내 · 심사방법", "상 종류와 심사 항목 9가지"),
      ("에이전시", "제작사 검색 · 견적 · 주간 순위"),
      ("무료이미지", "무료 이미지 나눔 게시판"),
      ("일본 · 해외 웹사이트", "나라 밖 사이트 모음"),
      ("채용뉴스 · 공지", "구인 · 문의 · 공지")],
     ["분야 「관공서/기관」 · 「교육」 · 「학교/학원」에서 디자인컨셉 「신뢰적인」 · 「심플한」으로 거른다",
      "심사 항목 9가지(타이포그래피 · 레이아웃 · 가독성 등)를 우리 화면 자체 점검표로 빌린다",
      "디자인컨셉 22개 낱말은 우리말이라 Claude 지시어로 그대로 쓴다"],
     "분위기는 ‘신뢰적인 · 심플한 ·\n안정적’. 공공기관 누리집처럼\n단정하게, 색은 세 가지 안에서.",
     "한글 제목이 얹힌 화면을 보려면 해외 사이트보다 여기가 먼저입니다")

site("dbcut", 4, "5 / 7", "DBCUT", "https://www.dbcut.com", "ok",
     "DBCUT — 새로 고친 국내 사이트를 업종 게시판으로 봅니다",
     "목록 · 분류 · 상세 · 사이트 링크는 로그인 없이 열림 · 유료 요금제 안내는 보지 못함(광고 상품만)",
     [("오픈/리뉴얼", "새로 열거나 고친 사이트 — 업종 분류 35"),
      ("외국사이트", "해외 사이트"),
      ("워드프레스 · 쇼핑몰", "만든 방식 · 쇼핑몰 디자인"),
      ("에이전시", "제작사 소개"),
      ("아카이브", "디자이너용 도구 · 자료 링크"),
      ("커뮤니티", "자유 게시판 등"),
      ("구인 · 제작의뢰", "채용 · 의뢰 게시판")],
     ["「기관/단체」 · 「교육/학원」 분류를 조회순으로 놓고 첫 화면의 제목 크기 · 메뉴 수 · 색 수를 견준다",
      "같은 기관의 고치기 전후를 견줘 ‘무엇을 덜어 냈는지’ 본다",
      "별점 다섯 항목(Design · Trend · Usability · Technology · Content)을 점검 기준으로"],
     "첨부한 두 화면(고치기 전 · 후)을\n견줘, 무엇을 덜어 내서 좋아졌는지\n세 가지로 정리해 줘.",
     "‘요즘 국내 기관 누리집이 어떻게 바뀌나’를 보는 곳입니다")

# ───────────────────────── 묶음 6 · 분위기와 발표 자료
site("pinterest", 5, "1 / 4", "Pinterest", "https://www.pinterest.com", "part",
     "Pinterest — 기준이 아니라 ‘분위기’를 모으는 곳",
     "탐색과 주제별 목록은 로그인 없이 열림 · 검색 결과와 핀 상세는 이번 확인에서 빈 화면(로그인 범위 미확인)",
     [("탐색", "주제별 둘러보기(15개 주제)"),
      ("Design", "디자인 주제 — 글꼴 · 책 표지 · 포스터 등"),
      ("검색", "낱말로 핀 찾기(주소 끝에 ?q=낱말)"),
      ("로그인 / 가입", "저장 · 보드 만들기")],
     ["표지 · 인포그래픽의 분위기 그림을 여러 장 모아 참고판을 만든 뒤 Claude 에 함께 준다",
      "검색어는 영어로: presentation design · infographic layout · title slide",
      "핀은 출처 · 저작권이 제각각 — 그대로 쓰지 않고 구도 · 색 참고로만"],
     "첨부한 그림 5장의 공통점을\n색 · 여백 · 글자 굵기로 정리하고\n우리 표지 기준 5줄로 줄여 줘.",
     "한 장을 닮는 것이 아니라 여러 장의 ‘공통점’을 뽑습니다")

site("behance", 5, "2 / 4", "Behance", "https://www.behance.net", "part",
     "Behance — 디자이너의 완성 작업물을 분야 · 도구로 봅니다",
     "첫 화면과 갤러리 일부는 로그인 없이 · 더 보려면 로그인 · Behance Pro 는 유료. 거르기 창과 그림은 이번에 확인 못 함",
     [("둘러보기", "추천작 · 최근작 등 작품 둘러보기"),
      ("분야 갤러리", "분야 15 — 그래픽 디자인 · UI/UX · 모션 · 일러스트 등"),
      ("도구별 갤러리", "쓴 프로그램 13 — After Effects · Figma 등"),
      ("직업 · 채용", "일자리 · 프리랜서 구하기"),
      ("리소스", "의뢰 · 자료"),
      ("Behance Pro", "유료 회원(7일 무료 체험 문구)")],
     ["그래픽 디자인 › 편집 · 타이포그라피에서 표지 · 보고서 표지의 글자 배치를 본다",
      "모션 · After Effects 갤러리에서 표지 영상의 움직임을 보고 Prompt Motion 용어로 옮긴다",
      "UI/UX 갤러리는 업무 화면 배치 참고"],
     "첨부한 발표 자료 표지처럼: 제목은\n왼쪽 아래 크게, 위는 비우고,\n색은 두 가지. 사진은 우리 것으로.",
     "발표 자료 ‘한 벌’의 통일감을 보려면 낱장 모음보다 여기입니다")

site("figma", 5, "3 / 4", "Figma 커뮤니티", "https://www.figma.com/community", "ok",
     "Figma 커뮤니티 — 발표 자료 틀을 통째로 구경하는 자료실",
     "둘러보기는 로그인 없이 · 항목마다 ‘무료/유료’ 표시(프레젠테이션 인기 항목은 본 범위에서 모두 무료) · 파일을 열려면 계정이 필요한지는 미확인",
     [("디자인 리소스", "디자인 자료 · 아이콘 · 화면 묶음"),
      ("프레젠테이션", "발표 틀 — 주제 꼬리표 16(프로페셔널 · 피치덱 · 교육 등)"),
      ("화이트보딩", "다이어그램 · 차트 · 회의 틀(FigJam)"),
      ("웹사이트", "웹사이트 틀(Figma Sites)"),
      ("확장", "플러그인 · 도구(인기 항목은 유료가 많음)"),
      ("에이전트", "Figma 에이전트용 자료(새 메뉴)"),
      ("Figma Buzz", "인쇄물 · 소셜 홍보물 틀")],
     ["[프레젠테이션]에서 교육 꼬리표와 Project Status · Design Review 틀의 장 구성을 본다",
      "색 대비가 뚜렷한 틀의 색 수 · 제목 크기를 우리 슬라이드 기준과 견준다",
      "[화이트보딩]의 다이어그램 틀은 절차 · 조직 도식 장의 모양 참고"],
     "이 발표 틀의 장 구성(표지 → 요약\n→ 본문 3 → 정리)만 빌려서\n우리 교안 차례를 짜 줘.",
     "KRDS 의 Figma 자료도 여기에 있습니다(figma.com/@krds)",
     extra="[확인] 화면이 한국어(/ko-kr/)로 열려 메뉴 이름을 한국어 그대로 적음. [필터] 안의 값은 열지 않음. KRDS 바닥글의 Figma 링크 = https://www.figma.com/@krds (KRDS 화면에서 확인, 그 페이지 자체는 열지 않음).")

# ───────────────────────── 묶음 7 · 재료
site("noonnu", 6, "1 / 6", "눈누", "https://noonnu.cc", "ok",
     "눈누 — 무료 한글 글꼴을 ‘허용 범위’로 거릅니다",
     "목록 · 거르기 · 미리 써보기 · 라이선스 표는 로그인 없이 · 파일은 제작사 쪽에서 받음 · 눈누마켓과 내 손글씨 파일은 유료",
     [("무료 폰트", "전체 목록 — 미리보기 문구 · 크기 · 굵기 개수 조절"),
      ("필터 › 허용 범위", "인쇄 · 웹사이트 · 포장지 · 영상 · 임베딩 · BI/CI · OFL"),
      ("필터 › 폰트 형태", "고딕 · 바탕 · 손글씨 · 장식체 · 픽셀체 · 고전체 등 10"),
      ("폰트 가이드", "쓰임새 14 — PPT·문서 · 영상 자막 · 포스터 등"),
      ("무슨 폰트?", "그림을 올려 글꼴 이름을 묻는 게시판"),
      ("눈누마켓 · 내 손글씨", "유료 글꼴 가게 · 내 글씨로 글꼴 만들기"),
      ("더보기", "공지 · 자주 묻는 질문 · 폰트 도구 · 소개")],
     ["교안 · 보고서 · 영상에 쓸 글꼴은 허용 범위에서 인쇄 + 영상 + 임베딩을 함께 체크한다",
      "공개 저장소에 글꼴 파일을 싣는 것은 재배포에 가깝다 — OFL 허용인 글꼴만 넣는다",
      "폰트 형태는 고딕으로 거르고(명조 · 궁서 안 씀), 굵기가 여러 가지인 글꼴을 고른다"],
     "제목 글꼴은 ○○(눈누 확인: 인쇄 ·\n영상 · 임베딩 허용), 본문은\nPretendard 그대로 둬 줘.",
     "쓰기 전에 글꼴마다 표를 보고, 애매하면 저작권자에게 확인합니다",
     extra="[사이트 문구] ‘※ 위 사용범위는 참고용으로, 정확한 사용범위는 이용 전 폰트 저작권자에게 확인바랍니다.’ 수록 글꼴 수는 화면에 없음. 목록의 글꼴 이름은 그림이라 이번 확인에서 제작사만 읽힘.")

site("coolors", 6, "2 / 6", "Coolors", "https://coolors.co", "ok",
     "Coolors — 색을 뽑는 것보다 ‘대비 검사’에 씁니다",
     "무료: 5색 팔레트 생성 · 대비 검사 · 그라디언트 · 인기 팔레트(가입 없이 열림), 저장 10개 · Pro 월 $3(연 결제)",
     [("Palette Generator", "스페이스바로 5색 조합 뽑기 — 주소가 곧 색 값"),
      ("Explore Palettes", "남이 만든 조합 찾아보기"),
      ("Contrast Checker", "글자색 · 바탕색 대비 값과 합격 여부"),
      ("Image Picker", "그림에서 색 뽑기"),
      ("Palette Visualizer", "실제 디자인 위에 색 입혀 보기"),
      ("Color Picker · Tailwind", "색 정보 · Tailwind 팔레트"),
      ("Gradients · Color Bot", "그라디언트 모음 · AI 색 추천")],
     ["Contrast Checker 에 교안의 글자색 · 바탕색을 넣어 4.5 : 1(작은 글) · 3 : 1(큰 글)을 확인한다",
      "생성기의 View › Blindness 로 그래프 두 색이 색각 이상에서도 구분되는지 본다",
      "생성기 주소를 Claude 에 붙이면 색 다섯 개가 한 번에 전달된다"],
     "이 다섯 색으로 테마를 잡되:\n1번 바탕 · 2번 글자 · 3번 강조,\n강조는 한 화면에 한 곳만.",
     "색을 줄 때는 값과 함께 ‘역할’(바탕 · 글자 · 강조)을 적습니다")

site("lucide", 6, "3 / 6", "Lucide", "https://lucide.dev", "ok",
     "Lucide — 선 아이콘 한 세트로 통일합니다",
     "전부 무료 · 로그인 없음 · ISC 라이선스(저작권 고지를 남기면 사용 · 수정 · 배포 가능). 아이콘 수는 화면에 2212 와 2000+ 두 표기",
     [("Icons", "아이콘 찾기 — 색 · 선 굵기 2px · 크기 24px 맞춰 보기"),
      ("Categories", "분류 45개(Accessibility · Accounts & access 등)"),
      ("아이콘 한 개 화면", "꼬리표 · [Copy SVG] · [Copy JSX] · 비슷한 아이콘"),
      ("Guide", "소개와 쓰는 법"),
      ("Packages", "React · Vue 등 틀별 설치 꾸러미"),
      ("Resources", "라이선스 · 커뮤니티 · 기여 안내"),
      ("MCP (SOON)", "AI 도구 연결 — 준비 중 표시")],
     ["앱 화면은 이모지를 쓰지 않으므로 단추 · 메뉴 그림을 Lucide 한 세트로 통일한다",
      "소방 관련은 fire · siren · shield 같은 영어 낱말로 찾는다(예: flame · siren · life-buoy)",
      "색 · 굵기를 먼저 맞춘 뒤 [Copy SVG] 로 복사해 붙인다"],
     "아이콘은 Lucide 선 아이콘으로,\n굵기 2px · 24px 통일. 이모지는\n쓰지 말아 줘. 불 = flame.",
     "아이콘 이름을 영어로 말해 주면 Claude 가 같은 세트에서 고릅니다")

site("promptmotion", 6, "4 / 6", "Prompt Motion", "https://prompt-motion.com", "ok",
     "Prompt Motion — 모션 영상과 그 프롬프트를 나란히 봅니다",
     "갤러리 · 프롬프트 복사 · Customize 무료(가입 없음) · 영상과 프롬프트의 권리는 만든 사람에게 · Pro 는 대기 명단. 영상은 이번에 못 봄(글만)",
     [("갤러리", "영상 250개(Claude 246 · ChatGPT 4) — 카드마다 프롬프트와 [Copy]"),
      ("태그 11", "Product UI 113 · Kinetic type 106 · Music 54 · Particles 45 · Shapes 43 등"),
      ("Templates", "사이트가 고쳐 쓴 프롬프트 — 3D · showreel"),
      ("Customize a prompt", "콘셉트 · 서체 · 색 · 길이 · 빠르기를 칸으로 바꾸기"),
      ("Blog", "갤러리 프롬프트를 집계한 분석 글 6편"),
      ("Submit · Sponsor", "영상 제출 · 광고 안내"),
      ("Pro", "유료 회원 — 아직 대기 명단")],
     ["프롬프트를 통째로 쓰지 않고 ‘뼈대 여섯 칸’을 우리 표지 영상 지시문의 틀로 쓴다",
      "Charts · Diagrams · Kinetic type 태그가 교안에 가장 가깝다",
      "금지 목록(빛 번짐 · 입자 · 통통 튀는 움직임)은 우리 「AI 티 없애기」와 겹친다"],
     "8초 · 16:9 · 색 2가지. 앞 장면에서\n다음 장면이 나오게 이어 주고,\n빛 번짐 · 입자 · 튀는 움직임 금지.",
     "남의 프롬프트를 베끼지 않고 ‘어떻게 시켰는지’ 구조를 배웁니다",
     extra="[확인] 인기순 앞 60개 + Skill 항목 1개의 프롬프트 글을 읽음(나머지 약 190개는 미확인). 약관 문구: 영상 · 프롬프트에 대해 ‘We don't license them to you’. Pro 표기 $19/월 · $149/년.")

@D.add
def pm2(n, N):
    p = "pm2"; els = D.chrome(n, N, "묶음 7 · 재료 — Prompt Motion 의 프롬프트 뼈대") + [D.H1(p, "잘 만든 모션 프롬프트는 여섯 칸으로 되어 있습니다", fs=48)]
    sk = [("1", "먼저 물어볼 것", "이름 · 문구 · 색 · 사진<br>건너뛰면 쓸 기본값"),
          ("2", "연출", "한 줄 콘셉트 · 길이와 비율<br>색 최대 3 · 서체 · 금지 목록"),
          ("3", "박자 · 시간표", "초(또는 박자)마다 무엇이<br>무엇으로 변하는지"),
          ("4", "만드는 법", "HTML 한 파일 · 가감속 ·<br>소리 · 내보내는 도구"),
          ("5", "자주 틀리는 곳", "글자 잘림 · 겹침 · 빈 시간<br>같은 주의 사항"),
          ("6", "먼저 보여 줄 것", "정지 화면(스토리보드)부터<br>확인받고 진행")]
    for k, (no, t, d) in enumerate(sk):
        x = 110 + (k % 3) * 578; y = 236 + (k // 3) * 316
        hot = k in (1, 5)
        els += [D.card(p, x, y, 544, 292, step=k // 3 + 1, anim="rise", dur=0.5, delay=(k % 3) * 0.1, stroke=ORG if hot else LINE, sw=3 if hot else 2),
                T(p, x + 28, y + 24, 90, 100, no, fs=84, color=ORG if hot else NAVY, weight=900, lh=1.0, step=k // 3 + 1, anim="fade", delay=0.1 + (k % 3) * 0.1),
                T(p, x + 130, y + 36, 390, 70, t, fs=34, color=NAVY, weight=800, valign="middle", lh=1.2, step=k // 3 + 1, anim="fade", delay=0.15 + (k % 3) * 0.1),
                T(p, x + 28, y + 150, 490, 120, d, fs=26, color=INK, weight=500, lh=1.45, step=k // 3 + 1, anim="fade", delay=0.2 + (k % 3) * 0.1)]
    els += D.band(p, "우리에게 가장 쓸모 있는 칸은 ‘금지 목록’과 ‘정지 화면부터 확인’입니다", 3, y=892)
    return D.slide("pm2", els, D.light_bg(n),
        "[클릭] 1 앞 세 칸 → 2 뒤 세 칸 → 3 결론 띠.\n[출처] prompt-motion.com 갤러리의 프롬프트 61개를 읽고 공통 구조를 정리한 것(우리 정리 — 사이트가 이 여섯 칸을 공식 틀로 내건 것은 아니다). 원문 칸 이름: <inputs> · <direction> · <structure> · <build> · <gotchas> · <start>(선택: <script> 내레이션, <voice> 음성). 짧은 프롬프트는 ‘길이 + 무엇을 위한 영상인지’만 있기도 하다.\n"
        "[Customize 도구가 바꾸게 해 주는 칸] Concept · Typeface · Palette · Length(seconds) · Tempo(BPM) · Size + Creativity(Safe/Balanced/Wild) · Pace(Calm/Balanced/Frantic) · Polish(Quick/Standard/Obsessive).\n"
        "[뼈대 원문 정리] " + MOTION["prompt_skeleton"] + "\n[권리] 프롬프트 · 영상의 권리는 만든 사람에게 있다 — 전문을 옮기지 않고 구조만 실었다.\n" + SRC)

@D.add
def pm3(n, N):
    p = "pm3"; els = D.chrome(n, N, "묶음 7 · 재료 — 모션 지시어 12개") + [D.H1(p, "움직임을 시킬 때 통하는 말 — 쓸 말 9개, 금지할 말 3개", fs=48)]
    terms = [("morph", "한 요소가 모양 · 색을 바꿔 다음 요소가 됨", 0), ("mask reveal", "가림막 뒤에서 글자가 솟아오르듯 나타남", 0), ("draw", "선 · 막대 · 그래프가 한쪽 끝부터 그려짐", 0),
             ("push-in", "카메라가 대상으로 다가가 화면을 채움", 0), ("pull back", "뒤로 빠지며 전체를 보여 줌 — 마무리에", 0), ("ease-out", "빠르게 들어와 천천히 멈춤", 0),
             ("letter by letter", "글자가 한 자씩 차례로 등장", 0), ("end card", "끝에 이름 · 로고를 고정해 보여 줌", 0), ("loop", "끝 장면을 첫 장면과 맞춰 끊김 없이 반복", 0),
             ("bouncy easing", "요소마다 통통 튐 — 만화처럼 보임", 1), ("crossfade", "겹쳐 넘기기 — 설계 안 한 전환", 1), ("dead time", "아무 일 없는 빈 시간 0.5~1초 넘게", 1)]
    for k, (a, b, bad) in enumerate(terms):
        x = 110 + (k % 3) * 578; y = 232 + (k // 3) * 158
        els += [D.card(p, x, y, 544, 140, step=k // 3 + 1, anim="rise", dur=0.4, delay=(k % 3) * 0.08, stroke=RED if bad else LINE, sw=3 if bad else 2),
                T(p, x + 24, y + 14, 380, 50, a, fs=30, color=RED if bad else NAVY, weight=800, font="mono", valign="middle", lh=1.1, step=k // 3 + 1, anim="fade", delay=0.1 + (k % 3) * 0.08),
                T(p, x + 24, y + 68, 500, 64, b, fs=24, color=INK, weight=500, lh=1.25, step=k // 3 + 1, anim="fade", delay=0.15 + (k % 3) * 0.08)]
        if bad: els.append(T(p, x + 420, y + 16, 104, 44, "금지", fs=24, color=WHITE, weight=800, align="center", valign="middle", fill=RED, radius=22, pad=0, lh=1.0, step=4, anim="fade", delay=(k % 3) * 0.08))
    els += D.band(p, "지시문 끝에 ‘금지 + 대신 할 것’을 붙이면 AI 티가 줄어듭니다", 5, y=892)
    return D.slide("pm3", els, D.light_bg(n),
        "[클릭] 1~3 쓸 말 아홉 → 4 금지 셋 → 5 결론 띠.\n[출처] 프롬프트 61개에 되풀이해 나온 낱말 40개를 정리한 것 가운데 12개(전체는 tools/ref-daily/data/r016/E_motion.json 의 motion_terms 와 docs 문서). 뜻풀이는 우리 정리. ‘금지’ 셋은 여러 프롬프트의 Banned 목록에 실제로 오른 것.\n"
        "[TAESTEP 에서] morph = 장 넘김 모핑(tr: morph) · mask reveal = anim mask · draw = wipe / 차트 그리기 · letter by letter = chars · ease-out = ease: out. 레퍼런스 001(카메라 말) · 002(타이밍)와 함께 본다.\n"
        "[전체 40개] " + " / ".join("%s(%s)" % (t["term"], t["ko"]) for t in MOTION["motion_terms"]) + "\n" + SRC)

# ───────────────────────── 막힌 곳 · 클로드
@D.add
def blocked(n, N):
    p = "bl"; els = D.chrome(n, N, "직접 확인하지 못한 네 곳") + [D.H1(p, "네 곳은 자동 접속이 막혀 소개 문구만 옮깁니다", fs=48)]
    cs = [("Page Flows", "pageflows.com", "가입 · 결제처럼 여러 단계로 이어지는 흐름을 영상으로. UX 순서를 설계할 때.", "확인 화면(Cloudflare)에서 멈춤"),
          ("Saaspo", "saaspo.com", "서비스 소개 사이트 모음.", "보안 확인 화면(429)에서 멈춤"),
          ("Awwwards", "www.awwwards.com", "수상작 위주. 눈높이를 올릴 때.", "접속 오류(502)"),
          ("Dribbble", "dribbble.com", "화면 시안 모음. 구상 단계 그림이 많아 그대로 만들기는 어렵다.", "확인 화면(AWS WAF)에서 멈춤")]
    for k, (a, u, d, why) in enumerate(cs):
        x = 110 + k * 432
        els += [D.card(p, x, 240, 404, 600, step=1, anim="rise", dur=0.5, delay=k * 0.1),
                T(p, x + 28, 262, 150, 44, "막힘", fs=24, color=WHITE, weight=800, align="center", valign="middle", fill=RED, radius=22, pad=0, lh=1.0, step=1, anim="fade", delay=0.1 + k * 0.1),
                T(p, x + 28, 326, 350, 60, a, fs=40, color=NAVY, weight=800, lh=1.2, step=1, anim="fade", delay=0.15 + k * 0.1),
                T(p, x + 28, 392, 350, 40, u, fs=24, color=SKY, weight=700, font="mono", lh=1.2, step=1, anim="fade", delay=0.15 + k * 0.1, link="url:https://" + u),
                T(p, x + 28, 452, 350, 40, "바탕 페이지의 소개", fs=24, color=MUT, weight=700, step=1, anim="fade", delay=0.2 + k * 0.1),
                T(p, x + 28, 494, 350, 190, d, fs=26, color=INK, weight=500, lh=1.45, step=1, anim="fade", delay=0.2 + k * 0.1),
                T(p, x + 28, 716, 350, 100, "까닭: " + why, fs=24, color=RED, weight=600, lh=1.35, step=2, anim="fade", delay=k * 0.08)]
    els += D.band(p, "메뉴는 내 PC 에서 열어 캡처해 주시면 이 장을 채웁니다", 3, y=892)
    return D.slide("blocked", els, D.light_bg(n),
        "[클릭] 1 네 곳 → 2 막힌 까닭 → 3 결론 띠.\n[사실] 네 곳 모두 한 번만 다시 시도하고 멈췄다(차단을 돌아가지 않음). 메뉴 · 요금 · 무료 범위는 모두 미확인 — 화면의 설명은 바탕 페이지(두온교육 강의실)의 소개 문구를 옮긴 것이고, 우리가 확인한 내용이 아니다.\n"
        "[바탕 페이지의 주의] ‘Mobbin, Refero, 21st.dev는 무료로 볼 수 있는 범위에 제한이 있습니다.’ · ‘기관망에서 해외 사이트가 막혔을지도 모릅니다. 디자인스킨 허브와 KRDS를 먼저 쓰세요.’\n" + SRC)

@D.add
def claude2(n, N):
    p = "cl"; els = D.chrome(n, N, "묶음 7 · 클로드 안의 레퍼런스") + [D.H1(p, "클로드 안의 두 곳은 계정 화면이라 열지 않았습니다", fs=48)]
    cs = [("클로드 디자인", "claude.ai/design", "클로드에서 대화로 시안 · 시제품 · 발표 자료를 만든다. 유료 요금제 전용이고 웹에서만 된다. (바탕 페이지: 소개 글 기준이라 화면은 당일 확인)"),
          ("클로드 탐색", "claude.ai/explore", "다른 사람이 클로드로 만든 화면(아티팩트) 모음. 「내 버전 만들기」로 사본을 만들어 바로 고친다.")]
    for k, (a, u, d) in enumerate(cs):
        x = 110 + k * 866
        els += [D.card(p, x, 240, 834, 480, step=1, anim="rise", dur=0.5, delay=k * 0.12),
                T(p, x + 36, 264, 200, 44, "로그인 필요", fs=24, color=WHITE, weight=800, align="center", valign="middle", fill=MUT, radius=22, pad=0, lh=1.0, step=1, anim="fade", delay=0.1 + k * 0.12),
                T(p, x + 36, 330, 760, 64, a, fs=44, color=NAVY, weight=800, lh=1.2, step=1, anim="fade", delay=0.15 + k * 0.12),
                T(p, x + 36, 400, 760, 40, u, fs=26, color=SKY, weight=700, font="mono", lh=1.2, step=1, anim="fade", delay=0.15 + k * 0.12, link="url:https://" + u),
                T(p, x + 36, 466, 760, 40, "바탕 페이지의 소개", fs=24, color=MUT, weight=700, step=1, anim="fade", delay=0.2 + k * 0.12),
                T(p, x + 36, 510, 760, 200, d, fs=28, color=INK, weight=500, lh=1.5, step=1, anim="fade", delay=0.2 + k * 0.12)]
    els.append(T(p, 110, 748, 1700, 80, "두 곳 모두 사용자 본인 계정으로 들어가는 화면이다. 검사 환경에서 계정 화면을 여는 일은 하지 않는다 — 메뉴와 요금은 직접 열어 확인.", fs=24, color=RED, weight=600, lh=1.4, step=2, anim="fade"))
    els += D.band(p, "남이 만든 화면을 ‘내 버전’으로 고쳐 보는 것이 가장 빠른 연습입니다", 3, y=892)
    return D.slide("claude2", els, D.light_bg(n),
        "[클릭] 1 두 곳 → 2 열지 않은 까닭 → 3 결론 띠.\n[사실] 화면의 설명은 바탕 페이지의 문구를 옮긴 것. 유료 요금제 전용 · 웹 전용이라는 것도 그 페이지 표기이며 우리가 확인하지 않았다(확인 필요). 결론 띠는 우리 판단.\n" + SRC)

# ───────────────────────── 마무리
@D.add
def dont(n, N):
    p = "dn"; els = D.chrome(n, N, "지킬 것 · 하지 말 것") + [D.H1(p, "레퍼런스는 베끼는 것이 아니라 ‘까닭’을 가져오는 일입니다")]
    it = [("그림을 따라 그리지 않는다", "색 · 글자 · 간격 · 부품의 ‘기준’만 뽑는다. 로고 · 사진 · 문구는 가져오지 않는다."),
          ("한 번에 한 곳, 한 장만", "여러 사이트를 섞으면 기준이 서로 싸운다. 닮고 싶은 화면 1개로 시작한다."),
          ("무료 범위와 권리를 먼저 본다", "글꼴은 눈누의 허용 범위 표, 프롬프트 · 핀 · 작품은 만든 사람의 것."),
          ("우리 규칙이 먼저다", "글자 24 이상 · 명조 안 씀 · 빛 번짐과 유리 효과 안 씀 · 강조색 하나."),
          ("캡처에 남의 정보를 넣지 않는다", "로그인한 화면 · 이름 · 연락처가 보이는 화면은 잘라 내고 붙인다.")]
    for k, (a, b) in enumerate(it):
        y = 236 + k * 126
        els += [D.card(p, 110, y, 1700, 108, step=k + 1, anim="rise", dur=0.4, stroke=ORG if k == 3 else LINE, sw=3 if k == 3 else 2),
                T(p, 140, y, 70, 108, str(k + 1), fs=48, color=ORG if k == 3 else NAVY, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.1),
                T(p, 220, y, 600, 108, a, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=k + 1, anim="fade", delay=0.12),
                T(p, 840, y, 940, 108, b, fs=24, color=INK, weight=500, valign="middle", lh=1.35, step=k + 1, anim="fade", delay=0.16)]
    els += D.band(p, "좋아 보이는 화면을 만나면 ‘왜 좋은지 한 줄’을 같이 적어 둡니다", 6, y=892)
    return D.slide("dont", els, D.light_bg(n), "[클릭] 1~5 항목, 6 결론 띠.\n[출처] 1 · 2 는 바탕 페이지(「그림을 따라 그리지 않고 기준만」 · 「1개만 고르세요」). 3 은 눈누 · Prompt Motion 의 화면 문구에서. 4 · 5 는 우리 규칙(CLAUDE.md 의 시인성 · 꾸밈 기준)과 우리 판단.\n" + SRC)

@D.add
def howto(n, N):
    p = "hw"; els = D.chrome(n, N, "TAESTEP 에 넣는 법") + [D.H1(p, "캡처 한 장 → 여섯 목차 기준 → 교안 요청에 붙이기")]
    st = [("1", "캡처를 Claude 에 붙인다", "새 대화에 Ctrl + V"), ("2", "‘기준만 뽑아 줘’라고 한다", "여섯 목차로 받기"), ("3", "기준을 저장해 둔다", "색은 #코드, 규칙은 숫자로"), ("4", "교안 · 화면 요청에 함께 준다", "「이 기준을 지켜서」")]
    for k, (no, t, d) in enumerate(st):
        y = 236 + k * 152
        els += [T(p, 110, y, 84, 84, no, fs=44, color=WHITE, weight=900, align="center", valign="middle", fill=ORG if k == 1 else NAVY, radius=42, pad=0, lh=1.0, step=k + 1, anim="pop", dur=0.4),
                T(p, 216, y - 4, 560, 52, t, fs=32, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.1),
                T(p, 216, y + 50, 560, 40, d, fs=24, color=MUT, weight=600, lh=1.2, step=k + 1, anim="fade", delay=0.15)]
    els.append(D.code(p, 820, 236, 990, 380, BR("첨부한 화면을 레퍼런스로 삼아 디자인 기준을 만들어 줘.\n그림을 따라 그리지 말고, 좋아 보이게 하는 기준만.\n목차 6가지:\n 1 위계 — 가장 먼저 보이는 것과 그 크기\n 2 간격 — 간격 단위와 묶음 사이 간격\n 3 색 — 바탕 · 주색 · 강조색 값(#코드)과 비율\n 4 글자 — 글꼴, 제목 · 본문 크기와 굵기, 줄 간격\n 5 부품 — 단추 · 카드 · 표 · 꼬리표의 모양 규칙\n 6 상태 — 빈 화면, 오류, 휴대폰 화면 규칙"), fs=24, step=2, anim="fade", delay=0.2))
    els.append(D.code(p, 820, 640, 990, 210, BR("위 기준을 지켜서 TAESTEP 교안으로 만들어 줘.\n여기에 우리 규칙을 더해: 글자 24 이상, 강조색 하나,\n명조 · 빛 번짐 · 유리 효과 · 이모지 없이.\n빨강은 경고와 핵심 한 곳에만."), fs=24, step=4, anim="fade", delay=0.2))
    els += D.band(p, "‘세련되게’ 같은 말이 남아 있으면 숫자로 바꿔 달라고 다시 시킵니다", 5, y=892)
    return D.slide("howto", els, D.light_bg(n),
        "[클릭] 1 붙이기 → 2 기준 뽑기(위 지시문) → 3 저장 → 4 요청에 붙이기(아래 지시문) → 5 결론 띠.\n[출처] 위 지시문과 여섯 목차(위계 · 간격 · 색 · 글자 · 부품 · 상태)는 바탕 페이지 「DESIGN.md 기준 뽑기 — 방법 1」의 프롬프트를 줄여 옮긴 것. 결과 확인 기준(색 값이 #코드인지 · 「빨강은 1곳만」처럼 지킬 수 있는 규칙인지 · 「세련되게」는 숫자로)도 그 페이지. 아래 지시문은 우리 규칙을 더한 우리 것.\n"
        "[방법 2] 디자인스킨 허브의 스킨 · 글꼴 짝이나 getdesign.md · Curated 에서 복사한 기준 문서를 붙이고 「소방 교육기관 업무 화면용으로 여섯 목차로 줄여 줘」.\n" + SRC)

@D.add
def sources(n, N):
    p = "sc"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "직접 연 것과 열지 못한 것을 나눠 적었습니다")]
    rows = [("바탕", "두온교육 강의실 「레퍼런스 사이트 지도」 · 「DESIGN.md 기준 뽑기」 — 묶음 · 순서 · 소개 문구 · 지시문"),
            ("직접 확인 17곳", "메뉴를 하나씩 열어 이름 · 하위 항목 · 무료 범위를 화면에 적힌 대로 옮김(2026. 12. 25.)"),
            ("일부 확인 6곳", "Mobbin · Refero · Recent · Pinterest · Behance · shadcn/ui — 글과 분류까지, 그림 · 일부 화면은 못 봄"),
            ("열지 못한 6곳", "Page Flows · Saaspo · Awwwards · Dribbble(자동 접속 차단) · 클로드 디자인 · 탐색(계정 화면)"),
            ("우리 판단", "「우리는 이렇게 씁니다」 · 지시어 · 결론 띠 · 만들 것 → 갈 곳"),
            ("전체 목록", "하위 메뉴 · 분류 · 거르기 값 전부는 저장소의 docs/디자인-레퍼런스-사이트-지도.md")]
    for k, (a, b) in enumerate(rows):
        y = 236 + k * 104
        els += [T(p, 110, y, 330, 84, a, fs=26, color=WHITE, weight=800, align="center", valign="middle", fill=ORG if k == 4 else NAVY, radius=12, pad=0, lh=1.1, anim="rise", dur=0.4, delay=k * 0.06),
                T(p, 464, y, 1346, 84, b, fs=24, color=INK, weight=500, valign="middle", lh=1.3, anim="fade", delay=0.1 + k * 0.06)]
    els += D.band(p, "요금 · 무료 범위 · 메뉴는 바뀝니다 — 쓰기 전에 그 사이트에서 다시 확인합니다", 1, y=892)
    return D.slide("sources", els, D.light_bg(n),
        "[확인 방법] 검사 환경의 브라우저(자동) · 내려받기로 열었다. 로그인 · 가입 · 결제는 하지 않았고, 차단을 돌아가지 않았다. 요금 숫자는 화면 표기 그대로(달러).\n"
        "[주소] " + " · ".join(sorted(r["url"] for r in RAW.values())) + "\n" + SRC)

# ───────────────────────── 전체 목록 문서
def write_doc():
    order = ["duonhub", "krds", "toss", "m3", "hig", "getdesign", "designmd", "21st", "shadcn", "mobbin", "refero", "pageflows", "godly", "landbook", "curated", "saaspo", "awwwards", "gdweb", "dbcut",
             "pinterest", "behance", "dribbble", "figma", "noonnu", "coolors", "lucide", "promptmotion"]
    gof = dict(duonhub=0, krds=1, toss=1, m3=1, hig=1, getdesign=2, designmd=2, shadcn=2, mobbin=3, refero=3, pageflows=3, godly=4, landbook=4, curated=4, saaspo=4, awwwards=4, gdweb=4, dbcut=4,
               pinterest=5, behance=5, dribbble=5, figma=5, noonnu=6, coolors=6, lucide=6, promptmotion=6); gof["21st"] = 2
    o = ["# 디자인 레퍼런스 사이트 지도 — 29곳의 메뉴 전체 목록", "",
         "- 교안: TAESTEP 「레퍼런스 016 · 디자인 레퍼런스 사이트 지도 — 29곳의 메뉴와 쓰는 법」(폴더 레퍼런스). 이 문서는 그 교안의 화면에 다 싣지 못한 **하위 메뉴 · 분류 · 거르기 값 전부**다.",
         "- 바탕: 두온교육 강의실 「레퍼런스 사이트 지도」(`duonedu.net/edu/26/12/17-fire/learn.html#refs`, 그 페이지는 2026-12-16 접속 확인이라고 적음).",
         "- 우리 확인: 2026-12-25(한국 시각). 자동 브라우저 · 내려받기로 직접 열었고 로그인 · 가입 · 결제는 하지 않았다. `확인 상태`가 partial = 일부만, blocked = 자동 접속 차단으로 못 봄.",
         "- 메뉴 · 분류 이름은 화면 원문, `(판단)` 이 붙은 줄은 우리 판단이다. 요금 · 무료 범위 · 메뉴는 바뀌므로 쓰기 전에 그 사이트에서 다시 확인한다.",
         "- 원자료: `tools/ref-daily/data/r016/*.json` · 생성기 `tools/ref-daily/r016_ref_sites.py`.", "",
         "클로드 디자인(claude.ai/design) · 클로드 탐색(claude.ai/explore)은 계정 화면이라 열지 않았다(바탕 페이지 소개만 교안에 실음).", ""]
    cur = -1
    for sid in order:
        r = RAW[sid]
        if gof[sid] != cur:
            cur = gof[sid]; o += ["## 묶음 %d · %s" % (cur + 1, GROUPS[cur]), ""]
        o += ["### %s — %s" % (r["name"], r["url"]), "", "- 확인 상태: **%s** — %s" % (r["checked"], r.get("checked_note", "")), "- 한 줄: " + str(r.get("one_line", "")),
              "- 무료 범위: " + str(r.get("free_scope", "")), "- AI 에 붙이는 법: " + str(r.get("copy_for_ai", "") or "-")]
        if r.get("site_claims"): o.append("- 화면 문구: " + " / ".join(str(c) for c in r["site_claims"]))
        if r["menus"]:
            o += ["", "| 메뉴 | 뜻 | 들어 있는 것 | 하위 항목 · 분류 |", "|---|---|---|---|"]
            for m in r["menus"]:
                c = lambda s: str(s).replace("|", "¦").replace("\n", " ")
                o.append("| %s | %s | %s | %s |" % (c(m["name"]), c(m.get("ko", "")), c(m.get("what", "")), c(" · ".join(str(i) for i in m.get("items", [])))))
        for key, lab in (("filters", "거르기"), ("use_for_us", "우리에게 쓰는 법"), ("howto_steps", "쓰는 순서"), ("picks", "볼 만한 항목"), ("unverified", "확인 못 한 것")):
            if r.get(key): o += ["", "**%s**" % lab, ""] + ["- " + str(x) for x in r[key]]
        o.append("")
    o += ["## 붙임 · Prompt Motion 에서 뽑은 것", "", "**프롬프트 뼈대(우리 정리)** — " + MOTION["prompt_skeleton"], "", "**태그**: " + " · ".join("%s(%s) %s" % (c["name"], c["ko"], c.get("count", "")) for c in MOTION["categories"]), "",
          "| 모션 지시어 | 우리말 | 뜻 |", "|---|---|---|"] + ["| %s | %s | %s |" % (t["term"], t["ko"], t["meaning"]) for t in MOTION["motion_terms"]]
    o += ["", "**읽은 대표 항목** (제목 · 태그 · 도구 · 구조 요약 — 프롬프트 전문은 옮기지 않음. 권리는 만든 사람에게 있음)", ""]
    for it in MOTION["items"]:
        o.append("- " + " · ".join(str(v) if not isinstance(v, list) else ", ".join(map(str, v)) for v in it.values()))
    open(os.path.join(ROOT, "docs", "디자인-레퍼런스-사이트-지도.md"), "w", encoding="utf-8").write("\n".join(o) + "\n")
    print("doc ok", len(o), "줄")

if __name__ == "__main__":
    D.save(); write_doc()
