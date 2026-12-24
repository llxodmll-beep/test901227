#!/usr/bin/env python3
# 레퍼런스 008 · 글꼴 조합 — 2026-12-25 (사용자 요청: design.duonhub.kr 의 레퍼런스를 내 것으로 + 없는 것 추가)
# 그 사이트의 「폰트 페어링 74」는 영문 Google Fonts 조합이라, 우리 자료(한글)에 맞는 조합 12가지를 새로 골라 진짜 글꼴로 견본을 그렸다.
# 견본 그림: taestep/media/dref/ft-*.jpg — 글꼴 파일은 저장소에 넣지 않는다. 견본을 다시 그리려면
#   mkdir fonts && cd fonts && npm i @fontsource/{noto-sans-kr,ibm-plex-sans-kr,gowun-dodum,nanum-gothic,black-han-sans,do-hyeon,gothic-a1,noto-serif-kr,nanum-pen-script,jua,inter,space-grotesk,jetbrains-mono}
#   DREF_FONTS=<그 폴더>/node_modules/@fontsource python3 tools/ref-daily/r008_fonts.py
# DREF_FONTS 가 없으면 그림은 다시 그리지 않고(이미 있는 그림을 씀) 교안만 다시 만든다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from dlib import *
import re

D = Deck("008", "레퍼런스 008 · 글꼴 조합 — 제목과 본문을 짝짓는 법",
         "한글 자료에 맞춘 조합 12가지 · 진짜 글꼴 견본 · 크기와 굵기 기준", "레퍼런스 008 · 글꼴 조합")
T, S, L, I = D.T, D.S, D.L, D.I
FD = os.environ.get("DREF_FONTS", "/tmp/claude-0/s/476792606735/scratchpad/fonts/node_modules/@fontsource")
HAVE = os.path.isdir(FD)
SRCNOTE = ("[확인 범위] 글꼴 라이선스는 받은 @fontsource 패키지(5.3.x)의 package.json · LICENSE 로 확인(모두 OFL-1.1). Pretendard 는 저장소의 taestep/ts/vendor/rhwp/THIRD_PARTY_LICENSES.md 표기(SIL OFL 1.1). "
           "견본 그림은 그 글꼴 파일로 직접 그림(대체 글꼴 아님을 화면으로 확인). 「어울리는 곳 · 피할 곳」 · 판정은 우리 판단. 강의실 거리별 글자 크기와 공문서 글꼴 규정은 검색 요약뿐이라 화면에 숫자를 넣지 않음(확인 필요).")
TILES = []


def face(pkg, *weights):
    """@fontsource 패키지의 @font-face 를 file:// 주소로 바꿔 돌려준다"""
    out = []
    for w in weights:
        p = os.path.join(FD, pkg, "%d.css" % w)
        css = open(p, encoding="utf-8").read()
        css = re.sub(r"url\(\./files/", "url(file://" + os.path.join(FD, pkg, "files") + "/", css)
        out.append(css)
    return "\n".join(out)


FACES = {"Noto Sans KR": ("noto-sans-kr", (400, 800)), "IBM Plex Sans KR": ("ibm-plex-sans-kr", (400, 700)), "Gowun Dodum": ("gowun-dodum", (400,)),
         "Nanum Gothic": ("nanum-gothic", (400, 800)), "Black Han Sans": ("black-han-sans", (400,)), "Do Hyeon": ("do-hyeon", (400,)),
         "Gothic A1": ("gothic-a1", (400, 900)), "Noto Serif KR": ("noto-serif-kr", (400, 700)), "Nanum Pen Script": ("nanum-pen-script", (400,)),
         "Jua": ("jua", (400,)), "Inter": ("inter", (400, 800)), "Space Grotesk": ("space-grotesk", (500, 700)), "JetBrains Mono": ("jetbrains-mono", (500, 700))}


def tile(name, w, h, html, fams=(), bg="#FFFFFF"):
    src = "%s/ft-%s.jpg" % (MEDIA, name)
    if HAVE:
        css = "\n".join(face(FACES[f][0], *FACES[f][1]) for f in fams if f in FACES)
        TILES.append(dict(out="taestep/" + src, w=w, h=h, html=html, css=css, bg=bg))
    return src


def ff(f):
    return "font-family:'%s',Pretendard,sans-serif" % f


# ---- 조합 12가지 ----
# (키, 이름, 판정, 제목 글꼴 · 굵기, 본문 글꼴 · 굵기, 꼬리말(kicker · 글꼴) | None, 제목, 본문, 숫자, 숫자 글꼴, 숫자 설명, 어울리는 곳, 피할 곳, 바탕(light|dark))
PAIRS = [
 ("p01", "Pretendard 굵게 + Pretendard 보통", "우리 기본", ("Pretendard", 800), ("Pretendard", 500), None,
  "첫 5분이 현장을 정합니다", "먼저 도착한 지휘관이 상황을 판단하고 무전으로 짧게 알립니다. 뒤에 오는 대는 그 판단 위에서 움직입니다.",
  "5", None, "분 · 첫 상황 판단", "교안 전부 · 업무보고 화면. TAESTEP 의 기본 글꼴", "따로 없음. 굵기는 500 · 800 두 단계로만 쓴다", "light"),
 ("p02", "Noto Sans KR 굵게 + 보통", "골라 쓴다", ("Noto Sans KR", 800), ("Noto Sans KR", 400), None,
  "대피 먼저, 신고는 그다음", "불을 발견하면 먼저 주변에 알리고 밖으로 나갑니다. 안전한 곳에 도착한 뒤 119에 신고합니다.",
  "119", None, "화재 · 구조 · 구급 신고", "구글 문서 · 웹 · 다른 기관과 주고받는 자료", "Pretendard 와 한 자료에 섞기(닮은 글꼴끼리는 어긋나 보인다)", "light"),
 ("p03", "Black Han Sans + Pretendard", "골라 쓴다", ("Black Han Sans", 400), ("Pretendard", 500), None,
  "훈련은 실전처럼", "표지 · 포스터 · 현수막처럼 멀리서 한 줄만 읽히면 되는 곳에 씁니다. 본문에는 쓰지 않습니다.",
  "D-7", None, "행사 알림 숫자(예시)", "표지 · 포스터 · 현수막 · 구역 표지의 한 줄", "본문 · 표 · 두 줄 넘는 제목(굵기가 하나뿐이고 획이 두껍다)", "dark"),
 ("p04", "Do Hyeon + Noto Sans KR", "골라 쓴다", ("Do Hyeon", 400), ("Noto Sans KR", 400), None,
  "드론 실습 장소가 바뀝니다", "일시와 장소, 준비물을 한눈에 볼 수 있게 적습니다. 자세한 내용은 아래 안내를 확인해 주세요.",
  "14:00", None, "집합 시각(예시)", "단톡방 공지 그림 · 안내문 머리글", "보고서 · 결재 문서(가벼워 보인다)", "light"),
 ("p05", "IBM Plex Sans KR 굵게 + 보통", "골라 쓴다", ("IBM Plex Sans KR", 700), ("IBM Plex Sans KR", 400), None,
  "비행 전 점검 4단계", "기체 · 배터리 · 조종기 · 주변 공역을 차례로 확인합니다. 하나라도 이상하면 띄우지 않습니다.",
  "4", None, "단계 · 비행 전 점검", "드론 · 장비 제원 · 기술 설명 · 표가 많은 자료", "감성적인 표지 · 어린이 대상 자료", "light"),
 ("p06", "Gothic A1 아주 굵게 + 보통", "골라 쓴다", ("Gothic A1", 900), ("Gothic A1", 400), None,
  "숫자는 크게, 글은 작게", "굵기가 아홉 단계라 숫자와 설명의 차이를 크게 벌릴 수 있습니다. 핵심 숫자를 보여 주는 장에 어울립니다.",
  "87", None, "% · 예시(가상) 숫자", "핵심 숫자를 크게 보여 주는 보고 화면 · 인포그래픽", "한 자료에 굵기를 세 단계 넘게 쓰기", "light"),
 ("p07", "Gowun Dodum 하나로", "골라 쓴다", ("Gowun Dodum", 400), ("Gowun Dodum", 400), None,
  "우리 집 대피 지도 그리기", "가족이 함께 집 안에서 밖으로 나가는 길 두 곳을 찾아 그려 봅니다. 모이는 곳도 미리 정해 둡니다.",
  "2", None, "곳 · 나가는 길", "일반인 · 어린이 안전교육 · 체험 활동지", "지휘 · 보고 자료. 굵기가 하나뿐이라 강조는 크기 · 색으로", "light"),
 ("p08", "Nanum Gothic 아주 굵게 + 보통", "골라 쓴다", ("Nanum Gothic", 800), ("Nanum Gothic", 400), None,
  "교육 운영 안내", "유인물과 안내문처럼 인쇄해서 나눠 주는 자료에 무난합니다. 오래 써 온 글꼴이라 낯설지 않습니다.",
  "09:00", None, "등록 시작(예시)", "유인물 · 활동지 · 인쇄 안내문", "아주 굵은 제목이 필요한 표지(굵기가 세 가지뿐)", "light"),
 ("p09", "고정폭 JetBrains Mono + Pretendard", "골라 쓴다", ("Pretendard", 800), ("Pretendard", 500), None,
  "잔압은 숫자로 확인합니다", "압력 · 좌표 · 시각 · 지시어처럼 한 글자도 틀리면 안 되는 것만 고정폭으로 씁니다. 설명은 고딕으로.",
  "270 bar", "JetBrains Mono", "착용 전(교재 예시)", "숫자 · 좌표 · 시각 · 코드 · 지시어 칸", "한글 문장(이 글꼴에는 한글이 없어 다른 글꼴로 바뀐다)", "light"),
 ("p10", "Space Grotesk(영문 · 숫자) + Pretendard", "골라 쓴다", ("Pretendard", 800), ("Pretendard", 500), ("COMMAND · DRONE 02", "Space Grotesk"),
  "두 번째 눈, 드론", "영문 머리말과 숫자만 Space Grotesk 로 바꿉니다. 한글 제목과 본문은 그대로 Pretendard 입니다.",
  "02", "Space Grotesk", "구역 번호", "드론 · 장비 · 기술 교안의 머리말 · 구역 번호", "한글 문장 · 긴 영문 본문(개성이 강하다)", "dark"),
 ("p11", "Inter(영문) + Noto Sans KR(한글)", "골라 쓴다", ("Inter", 800), ("Noto Sans KR", 400), None,
  "Incident Command System", "영문 용어를 그대로 보여 줘야 하는 장에 씁니다. 영문은 Inter, 한글은 Noto Sans KR 이 맡습니다.",
  "ICS", "Inter", "영문 약어", "영문 용어 · 영문 요약을 함께 싣는 자료", "한글만 있는 자료(Pretendard 하나면 된다)", "light"),
 ("p12", "Nanum Pen Script 한 줄 + Pretendard", "골라 쓴다", ("Nanum Pen Script", 400), ("Pretendard", 500), None,
  "오늘도 무사히 돌아옵시다", "마무리 인사 · 감사 문구처럼 사람의 목소리가 필요한 한 줄에만 씁니다. 정보는 고딕으로 적습니다.",
  "한 줄", "Nanum Pen Script", "한 자료에 한 번", "마무리 인사 · 감사 문구 · 손으로 쓴 듯한 메모 한 줄", "정보 · 숫자 · 두 줄 넘는 글 · 작은 크기", "light"),
]


def pair_tile(pr):
    key, name, tag, (hf, hw), (bf, bw), kick, title, body, num, nf, nlab, use, avoid, tone = pr
    dark = tone == "dark"
    bg = "#0B1B33" if dark else "#FFFFFF"; fg = "#FFFFFF" if dark else "#0B1B33"; sub = "#C9D3E3" if dark else "#33435C"; mut = "#9FB0CC" if dark else "#5A6A85"
    pen = hf == "Nanum Pen Script"
    hs = 76 if pen else (60 if hf == "Black Han Sans" else 54)
    if hf == "Inter": hs = 42
    k = ""
    if kick: k = "<div style=\"%s;font-weight:500;font-size:25px;letter-spacing:.14em;color:#FF9A52;margin-bottom:10px\">%s</div>" % (ff(kick[1]), kick[0])
    nfam = nf or hf; nw = 700 if nf in ("JetBrains Mono", "Space Grotesk") else (800 if nf == "Inter" else hw)
    ns = 60 if len(num) > 4 else 72
    if nf == "Nanum Pen Script": ns = 76
    html = ("<div style='position:absolute;inset:0;padding:%dpx 44px 0 44px;color:%s'>%s"
            "<div style=\"%s;font-weight:%d;font-size:%dpx;line-height:1.15;letter-spacing:%s\">%s</div>"
            "<div style=\"%s;font-weight:%d;font-size:26px;line-height:1.55;color:%s;margin-top:%dpx\">%s</div></div>"
            "<div style='position:absolute;left:44px;right:44px;bottom:26px;display:flex;align-items:baseline;gap:18px;border-top:2px solid %s;padding-top:14px'>"
            "<span style=\"%s;font-weight:%d;font-size:%dpx;line-height:1;color:#E8590C\">%s</span>"
            "<span style=\"%s;font-weight:%d;font-size:25px;color:%s\">%s</span></div>") % (
        30 if kick else 36, fg, k, ff(hf), hw, hs, "0" if pen or hf in ("Black Han Sans", "Do Hyeon") else "-0.01em", title,
        ff(bf), bw, sub, 12 if pen else 16, body, "#2B3F63" if dark else "#D5DCE8",
        ff(nfam), nw, ns, num, ff(bf), bw, mut, nlab)
    fams = {hf, bf, nfam} | ({kick[1]} if kick else set())
    return tile(key, 820, 350, html, fams, bg)


def pair_slide(a, b, sid, kicker, title, band, note):
    def fn(n, N):
        p = sid; els = D.chrome(n, N, kicker) + [D.H1(p, title)]
        for k, pr in enumerate((a, b)):
            key, name, tag, (hf, hw), (bf, bw), kick, _t, _b, _n, nf, _nl, use, avoid, tone = pr
            x = 110 + k * 880; st = k + 1
            fl = "제목 %s %d · 본문 %s %d" % (hf, hw, bf, bw)
            if nf and nf != hf: fl = "%s · 본문 %s %d" % ((kick[1] if kick else nf) + (" 머리말 · 숫자" if kick else " 숫자"), bf, bw)
            if key == "p09": fl = "숫자 JetBrains Mono 700 · 글 Pretendard 800 / 500"
            if key == "p12": fl = "한 줄 Nanum Pen Script 400 · 본문 Pretendard 500"
            els += [D.card(p, x, 236, 820, 644, step=st, anim="rise", dur=0.6, stroke=NAVY if tag == "우리 기본" else LINE, sw=3 if tag == "우리 기본" else 2),
                    I(p, x + 3, 239, 814, 347, "%s/ft-%s.jpg" % (MEDIA, key), radius=15, step=st, anim="fade", delay=0.15),
                    D.tag(p, x + 630, 256, 170, tag, fill=ORG if tag == "우리 기본" else SKY, step=st, anim="pop", dur=0.4, delay=0.45),
                    T(p, x + 34, 600, 760, 48, name, fs=33, color=NAVY, weight=800, lh=1.2, step=st, anim="fade", delay=0.25),
                    T(p, x + 34, 650, 760, 38, fl, fs=24, color=MUT, weight=600, font="mono", lh=1.3, step=st, anim="fade", delay=0.3),
                    T(p, x + 34, 698, 760, 78, "<b style='color:#1E8E5A'>어울리는 곳</b>&nbsp; " + use, fs=26, color=INK, weight=500, lh=1.4, step=st, anim="fade", delay=0.35),
                    T(p, x + 34, 782, 760, 78, "<b style='color:#C0392B'>피할 곳</b>&nbsp; " + avoid, fs=26, color=INK, weight=500, lh=1.4, step=st, anim="fade", delay=0.4)]
        els += D.band(p, band, 3)
        return D.slide(sid, els, D.light_bg(n),
            "[클릭] 1 왼쪽 조합, 2 오른쪽 조합, 3 결론 띠.\n[견본] 위 그림은 그 글꼴 파일로 직접 그린 것(제목 한 줄 · 본문 두 줄 · 숫자). 문장과 숫자는 견본용 예시.\n" + note +
            "\n[우리 판단] 어울리는 곳 · 피할 곳 · 「우리 기본 / 골라 쓴다」 판정.\n[TAESTEP] 요소에 줄 수 있는 글꼴은 기본(Pretendard) · mono(JetBrains Mono) · serif(Noto Serif KR) 세 가지. 그 밖의 글꼴은 그림으로 넣거나 공지 그림 · 인포그래픽을 만들 때 지시한다(16장).\n" + SRCNOTE + "\n" + ORIGIN)
    return fn


# ================= 장 =================
@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 008 · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1700, 250, "글꼴은 고르는 것이 아니라<br>짝을 짓는 것입니다", fs=96, color=WHITE, weight=900, lh=1.16, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 490, 1500, 100, "제목은 인상, 본문은 읽기 — 한글 자료에 맞춘 조합 12가지와<br>크기 · 굵기 기준", fs=32, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    fonts = [("Pretendard", 800, "Pretendard"), ("Noto Sans KR", 800, "Noto Sans KR"), ("Black Han Sans", 400, "Black Han Sans"), ("Do Hyeon", 400, "Do Hyeon"),
             ("IBM Plex Sans KR", 700, "IBM Plex Sans KR"), ("Gowun Dodum", 400, "Gowun Dodum"), ("Nanum Pen Script", 400, "Nanum Pen Script")]
    for k, (f, w, lab) in enumerate(fonts):
        src = tile("cv%d" % k, 226, 250, "<div style=\"position:absolute;left:0;right:0;top:8px;text-align:center;%s;font-weight:%d;font-size:150px;line-height:1.2;color:%s\">불</div>"
                   "<div style='position:absolute;left:0;right:0;bottom:16px;text-align:center;font-weight:600;font-size:%dpx;color:#5A6A85'>%s</div>" % (ff(f), w, "#E8590C" if k == 0 else "#0B1B33", 24 if len(lab) < 14 else 23, lab), {f}, "#F4F7FB")
        els.append(I(p, 110 + k * 244, 640, 226, 250, src, radius=16, anim="rise", dur=0.6, delay=0.8 + k * 0.09))
    els.append(T(p, 110, 960, 1500, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고 · 견본은 모두 진짜 글꼴로 그렸습니다", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(),
        "[표지] 같은 글자 「불」을 일곱 글꼴로 — 글꼴이 바뀌면 같은 말의 인상이 달라진다는 것을 먼저 보여 준다.\n[이 교안] 갈래 C(화면 디자인). 사용자 요청(2026-12-25): design.duonhub.kr 의 레퍼런스를 내 것으로 + 없는 것 추가. 그 사이트의 「폰트 페어링 74」는 영문 조합이라 한글 조합을 새로 골랐다.\n" + SRCNOTE + "\n" + ORIGIN, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "오늘 정리한 것 · 한 장 요약") + [D.H1(p, "역할을 나누고, 굵기로 벌리고, 두 가지에서 멈춥니다")]
    items = [("1", "역할을 나눈다", "제목은 <b>인상</b>, 본문은 <b>읽기</b>.<br>개성 있는 글꼴은 제목 한 줄에만,<br>본문은 늘 읽기 쉬운 고딕으로."),
             ("2", "굵기 · 크기로 벌린다", "글꼴을 바꾸지 않아도 된다.<br>같은 글꼴의 <b>800 과 500</b>,<br>54 와 28 이면 위계가 선다."),
             ("3", "두 가지에서 멈춘다", "한 자료에 글꼴은 <b>둘까지</b>.<br>셋째가 필요하면 숫자 · 좌표용<br>고정폭 하나만 더한다.")]
    for k, (no, t, d) in enumerate(items):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 600, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 290, 120, 130, no, fs=110, color=ORG if k == 0 else NAVY, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 450, 480, 60, t, fs=40, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 540, 480, 280, d, fs=30, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "우리 기본은 Pretendard 하나 — 굵게(800)와 보통(500)의 짝입니다", 4)
    return D.slide("summary", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 카드, 4 결론 띠.\n[바탕] 그 사이트의 「폰트 페어링 74」(코어 20 · 다국어 8 · 업종 29 · 모바일 17)는 제목 글꼴 + 본문 글꼴의 짝을 제품 성격별로 묶은 목록이다. 거의 모두 영문 글꼴이라, 짝짓는 생각만 가져오고 한글 조합은 새로 골랐다.\n"
        "[우리 판단] 세 가지 원칙은 그 목록의 짜임(제목 · 본문 역할 나누기, 한 글꼴 굵기 쌍이 여럿)에서 끌어낸 우리 기준. 「두 가지까지」도 우리 기준.\n" + SRCNOTE + "\n" + ORIGIN)


@D.add
def principle(n, N):
    p = "pr"; els = D.chrome(n, N, "짝짓는 원리 — 전과 후") + [D.H1(p, "글꼴을 늘리지 않아도 위계는 굵기와 크기로 섭니다")]
    X = "<div style='position:absolute;left:20px;top:%dpx;width:44px;height:44px;border-radius:22px;background:%s;color:#fff;font-weight:800;font-size:26px;text-align:center;line-height:44px'>%s</div>"
    half = "<div style='position:absolute;left:0;right:0;top:150px;height:2px;background:#D5DCE8'></div>"
    t1 = tile("pr1", 540, 310, X % (18, "#C0392B", "×") + X % (168, "#1E8E5A", "○") + half +
              "<div style=\"position:absolute;left:84px;top:14px;right:16px;%s;font-size:38px;line-height:1.2;color:#7A8699\">화재 대피 요령</div><div style=\"position:absolute;left:84px;top:66px;right:16px;%s;font-size:26px;line-height:1.35;color:#7A8699\">낮은 자세로 벽을 짚고 이동합니다. 승강기는 타지 않습니다.</div>" % (ff("Black Han Sans"), ff("Black Han Sans")) +
              "<div style=\"position:absolute;left:84px;top:164px;right:16px;%s;font-size:40px;line-height:1.2;color:#0B1B33\">화재 대피 요령</div><div style='position:absolute;left:84px;top:220px;right:16px;font-weight:500;font-size:26px;line-height:1.4;color:#1B2B44'>낮은 자세로 벽을 짚고 이동합니다. 승강기는 타지 않습니다.</div>" % ff("Black Han Sans"),
              {"Black Han Sans"})
    t2 = tile("pr2", 540, 310, X % (18, "#C0392B", "×") + X % (168, "#1E8E5A", "○") + half +
              "<div style='position:absolute;left:84px;top:22px;right:16px;font-weight:600;font-size:32px;line-height:1.2;color:#7A8699'>가슴압박은 멈추지 않습니다</div><div style='position:absolute;left:84px;top:72px;right:16px;font-weight:500;font-size:26px;line-height:1.35;letter-spacing:-.02em;color:#7A8699'>자동심장충격기가 올 때까지 이어 갑니다.</div>"
              "<div style='position:absolute;left:84px;top:166px;right:16px;font-weight:800;font-size:38px;line-height:1.2;letter-spacing:-.01em;color:#0B1B33'>가슴압박은 멈추지 않습니다</div><div style='position:absolute;left:84px;top:226px;right:16px;font-weight:500;font-size:25px;line-height:1.4;color:#33435C'>자동심장충격기가 올 때까지 이어 갑니다.</div>")
    t3 = tile("pr3", 540, 310, X % (18, "#C0392B", "×") + X % (168, "#1E8E5A", "○") + half +
              "<div style=\"position:absolute;left:84px;top:12px;right:10px;font-size:30px;line-height:1.38;color:#7A8699\"><span style=\"%s\">드론 실습</span> <span style=\"%s\">장소 변경</span><br><span style=\"%s\">14시 운동장</span> <span style=\"%s\">준비물 확인</span></div>" % (ff("Do Hyeon"), ff("Nanum Pen Script") + ";font-size:38px", ff("Noto Serif KR") + ";font-weight:700", ff("Jua")) +
              "<div style='position:absolute;left:84px;top:166px;right:10px;font-weight:800;font-size:36px;line-height:1.2;color:#0B1B33'>드론 실습 장소 변경</div><div style=\"position:absolute;left:84px;top:222px;right:10px;font-weight:500;font-size:26px;line-height:1.4;color:#33435C\"><span style=\"%s;font-weight:700;color:#E8590C\">14:00</span> 운동장 · 준비물 확인</div>" % ff("JetBrains Mono"),
              {"Do Hyeon", "Nanum Pen Script", "Noto Serif KR", "Jua", "JetBrains Mono"})
    items = [(t1, "역할을 나눈다", "개성 강한 글꼴로 본문까지 쓰면<br>읽기 어렵다. <b>제목 한 줄만</b> 맡기고<br>본문은 고딕으로."),
             (t2, "굵기 · 크기로 벌린다", "600 과 500, 32 와 26 은 닮아서<br>위계가 안 보인다. <b>800 과 500</b>,<br>크기는 1.5배 이상 벌린다."),
             (t3, "두 가지에서 멈춘다", "글꼴이 넷이면 눈이 갈 곳을 잃는다.<br><b>글꼴 하나 + 숫자용 고정폭</b>이면<br>공지 한 장이 정리된다.")]
    for k, (src, t, d) in enumerate(items):
        x = 110 + k * 580; st = k + 1
        els += [D.card(p, x, 236, 540, 640, step=st, anim="rise", dur=0.6),
                I(p, x + 3, 239, 534, 307, src, radius=15, step=st, anim="fade", delay=0.15),
                T(p, x + 34, 566, 480, 54, t, fs=36, color=NAVY, weight=800, lh=1.2, step=st, anim="fade", delay=0.2),
                T(p, x + 34, 640, 490, 230, d, fs=30, color=INK, weight=500, lh=1.55, step=st, anim="fade", delay=0.25)]
    els += D.band(p, "× 와 ○ 의 차이는 글꼴 가짓수가 아니라 역할 · 굵기 · 절제입니다", 4)
    return D.slide("principle", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 카드(위 × = 고치기 전, 아래 ○ = 고친 뒤), 4 결론 띠.\n[견본] ① 위: 제목 · 본문 모두 Black Han Sans / 아래: 제목만 Black Han Sans, 본문 Pretendard 500 ② 위: Pretendard 600(32) + 500(26) / 아래: 800(38) + 500(25) ③ 위: Do Hyeon · Nanum Pen Script · Noto Serif KR · Jua 네 가지 / 아래: Pretendard + JetBrains Mono(시각).\n"
        "[우리 판단] 「크기 1.5배 이상」 · 「두 가지까지」는 우리 기준(검증된 수치가 아님).\n" + SRCNOTE + "\n" + ORIGIN)


@D.add
def kinds(n, N):
    p = "kd"; els = D.chrome(n, N, "글꼴 갈래 — 다섯 가지와 인상") + [D.H1(p, "갈래마다 주는 인상이 달라, 쓰는 자리도 다릅니다")]
    ks = [("고딕(산세리프)", "Pretendard", 800, "대피 먼저<br>신고는 119", 44, "또렷하고 중립적.<br>화면에서 가장 잘 읽힌다.", "기본", NAVY, "교안 · 보고 · 앱 화면 전부"),
          ("명조(세리프)", "Noto Serif KR", 700, "대피 먼저<br>신고는 119", 44, "차분하고 격식 있다.<br>인쇄한 긴 글에 익숙하다.", "인쇄 본문만", "#7A8699", "슬라이드에는 쓰지 않는다"),
          ("둥근 글꼴", "Jua", 400, "대피 먼저<br>신고는 119", 46, "부드럽고 친근하다.<br>가볍게 보일 수 있다.", "골라 쓴다", SKY, "어린이 · 일반인 교육"),
          ("손글씨", "Nanum Pen Script", 400, "대피 먼저<br>신고는 119", 62, "사람의 목소리가 난다.<br>작으면 읽기 어렵다.", "한 줄만", SKY, "인사 · 감사 문구 한 줄"),
          ("고정폭", "JetBrains Mono", 700, "N 37.45<br>270 bar", 44, "기계 · 계측의 느낌.<br>숫자 자리가 맞는다.", "숫자만", SKY, "좌표 · 압력 · 시각 · 코드")]
    for k, (name, f, w, smp, fsz, feel, tag, tc, where) in enumerate(ks):
        x = 110 + k * 344; st = 1 if k < 3 else 2
        src = tile("kd%d" % k, 320, 210, "<div style=\"position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;%s;font-weight:%d;font-size:%dpx;line-height:1.3;color:#0B1B33\"><div>%s</div></div>" % (ff(f), w, fsz, smp), {f}, "#F4F7FB")
        els += [D.card(p, x, 236, 320, 640, step=st, anim="rise", dur=0.55, delay=(k % 3) * 0.1),
                I(p, x + 3, 239, 314, 207, src, radius=15, step=st, anim="fade", delay=0.15 + (k % 3) * 0.1),
                T(p, x + 24, 464, 280, 46, name, fs=31, color=NAVY, weight=800, lh=1.2, step=st, anim="fade", delay=0.2 + (k % 3) * 0.1),
                T(p, x + 24, 512, 290, 38, f, fs=24, color=MUT, weight=600, font="mono", lh=1.3, step=st, anim="fade", delay=0.2 + (k % 3) * 0.1),
                T(p, x + 24, 562, 290, 120, feel, fs=25, color=INK, weight=500, lh=1.5, step=st, anim="fade", delay=0.25 + (k % 3) * 0.1),
                D.tag(p, x + 24, 700, 200, tag, fill=tc, step=st, anim="pop", dur=0.4, delay=0.4 + (k % 3) * 0.1),
                T(p, x + 24, 758, 290, 100, where, fs=25, color=INK, weight=600, lh=1.45, step=st, anim="fade", delay=0.3 + (k % 3) * 0.1)]
    els += D.band(p, "슬라이드는 고딕이 기본 — 명조 · 궁서 같은 옛 느낌 글꼴은 화면에 쓰지 않습니다", 3)
    return D.slide("kinds", els, D.light_bg(n),
        "[클릭] 1 고딕 · 명조 · 둥근 글꼴, 2 손글씨 · 고정폭, 3 결론 띠.\n[견본 글꼴] Pretendard 800 · Noto Serif KR 700 · Jua 400 · Nanum Pen Script 400 · JetBrains Mono 700(이 글꼴에는 한글이 없어 숫자 · 영문으로 그림. 좌표 · 압력은 예시).\n"
        "[사용자 결정] 명조 · 궁서처럼 옛 느낌 나는 글꼴은 슬라이드에 쓰지 않는다(공기호흡기 V3 때 결정). 그래서 명조는 인쇄 문서 본문으로만 소개한다.\n[우리 판단] 갈래별 인상과 쓰는 자리.\n" + SRCNOTE + "\n" + ORIGIN)


P = {pr[0]: pr for pr in PAIRS}
for pr in PAIRS: pair_tile(pr)
D.add(pair_slide(P["p01"], P["p02"], "pairs1", "한글 조합 ① ② — 한 글꼴의 굵기 쌍", "가장 안전한 짝은 같은 글꼴의 굵게와 보통입니다",
                 "글꼴 하나로 끝내는 것이 기본 — 한 자료 안에서는 둘 중 하나만 고릅니다",
                 "[사실] Pretendard 는 앱에 들어 있는 가변 글꼴(100~900). Noto Sans KR 은 받은 패키지 기준 굵기 100~900."))
D.add(pair_slide(P["p03"], P["p04"], "pairs2", "한글 조합 ③ ④ — 제목만 개성 있게", "개성 있는 글꼴은 제목 한 줄, 본문은 고딕이 받습니다",
                 "굵기가 하나뿐인 글꼴은 제목 전용 — 강조는 크기와 색으로 합니다",
                 "[사실] Black Han Sans · Do Hyeon 은 받은 패키지 기준 굵기 400 하나뿐(그래서 본문 · 강조에 쓰기 어렵다)."))
D.add(pair_slide(P["p05"], P["p06"], "pairs3", "한글 조합 ⑤ ⑥ — 기술 자료와 숫자", "기술 자료는 단정한 글꼴, 숫자 장은 굵기 폭이 넓은 글꼴입니다",
                 "숫자를 크게 보여 줄수록 설명 글은 가늘고 작게 — 차이가 메시지입니다",
                 "[사실] IBM Plex Sans KR 은 굵기 100~700, Gothic A1 은 100~900(받은 패키지 기준). 87% 는 견본용 가상 숫자."))
D.add(pair_slide(P["p07"], P["p08"], "pairs4", "한글 조합 ⑦ ⑧ — 부드러운 자료와 인쇄물", "일반인 교육은 부드럽게, 나눠 주는 인쇄물은 익숙하게 갑니다",
                 "받는 사람이 누구인지가 글꼴을 정합니다 — 지휘관 자료와 시민 자료는 다릅니다",
                 "[사실] Gowun Dodum 은 굵기 400 하나, Nanum Gothic 은 400 · 700 · 800(받은 패키지 기준). 「오래 써 온 글꼴이라 낯설지 않다」는 우리 판단."))
D.add(pair_slide(P["p09"], P["p10"], "pairs5", "한글 조합 ⑨ ⑩ — 숫자와 영문만 다른 글꼴로", "셋째 글꼴은 숫자 · 영문 머리말에만 허락합니다",
                 "한글 문장은 그대로 두고, 숫자 · 좌표 · 영문 머리말만 바꿉니다",
                 "[사실] JetBrains Mono · Space Grotesk 에는 한글이 없다(한글은 다른 글꼴로 바뀌어 그려진다). 270 bar 는 공기호흡기 교재의 착용 전 예시 값. TAESTEP 에서 고정폭은 요소의 font: mono."))
D.add(pair_slide(P["p11"], P["p12"], "pairs6", "한글 조합 ⑪ ⑫ — 영문 병기와 손글씨 한 줄", "영문은 영문 글꼴에, 손글씨는 단 한 줄에만 씁니다",
                 "손글씨 · 영문 글꼴은 양념입니다 — 한 자료에 한 번이면 충분합니다",
                 "[사실] Inter 에는 한글이 없어 한글은 뒤에 적은 Noto Sans KR 이 받는다. Nanum Pen Script 는 굵기 400 하나."))


@D.add
def site74(n, N):
    p = "st"; els = D.chrome(n, N, "그 사이트의 74가지에서 건질 것 — 영문 · 숫자용") + [D.H1(p, "74가지는 영문 조합 — 영문 · 숫자 자리에만 가져옵니다")]
    rows = [("05", "미니멀 스위스", "Inter + Inter", "영문 표 · 대시보드 숫자"),
            ("02", "모던 프로페셔널", "Poppins + Open Sans", "영문 발표 자료의 제목 + 본문"),
            ("03", "테크 스타트업", "Space Grotesk + DM Sans", "드론 · 기술 교안의 영문 머리말"),
            ("09", "개발자 모노", "JetBrains Mono + IBM Plex Sans", "지시어 · 코드 · 좌표 칸"),
            ("16", "기업 신뢰", "Lexend + Source Sans 3", "공공 · 접근성이 먼저인 영문 안내"),
            ("31", "금융 신뢰", "IBM Plex Sans + IBM Plex Sans", "숫자가 많은 영문 보고 표"),
            ("42", "대시보드 데이터", "Fira Code + Fira Sans", "계기 · 수치 화면"),
            ("48", "접근성 우선", "Atkinson Hyperlegible 하나로", "저시력 독자를 생각한 영문 자료"),
            ("23", "한국어 모던", "Noto Sans KR + Noto Sans KR", "74가지 가운데 하나뿐인 한글 조합")]
    xs = [110, 210, 560, 1130]; ws = [90, 340, 560, 680]
    els.append(S(p, 110, 236, 1700, 56, NAVY, shape="round", radius=10, anim="fade", dur=0.4))
    for c, h in enumerate(["번호", "이름", "제목 글꼴 + 본문 글꼴", "우리가 쓸 자리"]):
        els.append(T(p, xs[c] + 20, 236, ws[c], 56, h, fs=25, color=WHITE, weight=800, valign="middle", lh=1.2, anim="fade", delay=0.1))
    for r, row in enumerate(rows):
        y = 296 + r * 60; st = 1 if r < 5 else 2; dl = (r if r < 5 else r - 5) * 0.06
        hot = r == 8
        els.append(S(p, 110, y, 1700, 56, "#FFF1E6" if hot else (WHITE if r % 2 == 0 else PALE), shape="round", radius=8, stroke=ORG if hot else LINE, sw=2 if hot else 1, step=st, anim="fade", dur=0.4, delay=dl))
        for c, v in enumerate(row):
            els.append(T(p, xs[c] + 20, y, ws[c], 56, v, fs=26 if c != 2 else 25, color=(ORG if c == 0 else NAVY) if c < 2 else INK, weight=800 if c < 2 else (600 if c == 2 else 500),
                         font="mono" if c in (0, 2) else None, valign="middle", lh=1.2, step=st, anim="fade", delay=dl + 0.05))
    els.append(T(p, 110, 844, 1700, 40, "74 = 코어 20 · 다국어 8 · 업종 특화 29 · 모바일 17. 이름과 글꼴은 그 목록 그대로, 「우리가 쓸 자리」는 새로 적은 판단입니다.", fs=24, color=MUT, weight=600, step=2, anim="fade", delay=0.4))
    els += D.band(p, "한글 자료의 뼈대는 한글 글꼴 — 영문 조합은 머리말과 숫자에만 빌려 옵니다", 3)
    for e in els:
        if e.get("font") is None and "font" in e: del e["font"]
    return D.slide("site74", els, D.light_bg(n),
        "[클릭] 1 위 다섯 줄, 2 아래 네 줄과 설명, 3 결론 띠.\n[사실] 번호 · 이름 · 글꼴 짝은 design.duonhub.kr 의 「폰트 페어링 74」 화면에서 읽은 그대로(2026-12-25 확인). 그 목록의 23번이 유일한 한글 조합(Noto Sans KR).\n"
        "[우리 판단] 아홉 개를 고른 기준(우리 자료에서 영문 · 숫자가 나오는 자리)과 「우리가 쓸 자리」. 이 표의 영문 글꼴들은 견본을 그리지 않았다(Inter · Space Grotesk · JetBrains Mono 만 앞 장에서 그림).\n" + SRCNOTE + "\n" + ORIGIN)


@D.add
def sizes(n, N):
    p = "sz"; els = D.chrome(n, N, "크기 · 굵기 · 줄 간격 — 우리 기준") + [D.H1(p, "크기는 다섯 단계, 굵기는 두 단계면 충분합니다")]
    els.append(D.card(p, 110, 236, 1000, 644, anim="fade", dur=0.4))
    scale = [("핵심 숫자 64~150", "270", 120, 900, ORG, 250, 150), ("제목 54~60", "제목은 한 문장으로", 56, 800, NAVY, 412, 76),
             ("소제목 · 강조 34~40", "카드 제목 · 강조 문장", 38, 800, NAVY, 506, 58), ("본문 26~30", "본문은 한두 줄로 끝냅니다", 28, 500, INK, 584, 48),
             ("가장 작은 글자 24", "꼬리말 · 출처 · 표 머리글", 24, 500, MUT, 652, 44)]
    for k, (lab, smp, fsz, w, c, y, h) in enumerate(scale):
        els += [T(p, 150, y, 560, h, smp, fs=fsz, color=c, weight=w, valign="middle", lh=1.1, step=1, anim="rise", dur=0.5, delay=k * 0.1),
                T(p, 740, y, 350, h, lab, fs=24, color=MUT, weight=700, font="mono", valign="middle", align="right", lh=1.2, step=1, anim="fade", delay=0.1 + k * 0.1)]
    els.append(T(p, 150, 730, 920, 130, "1920×1080 화면 기준입니다. 휴대폰 가로 화면(844×390)에서는<br>24 가 약 9~10px 로 보이므로, 그보다 작은 글자는 만들지 않습니다.", fs=26, color=INK, weight=500, lh=1.5, step=1, anim="fade", delay=0.6))
    els.append(D.card(p, 1150, 236, 660, 644, step=2, anim="rise", dur=0.6))
    rules = [("굵기", "제목 800 · 본문 500", "600 · 700 은 쓰지 않는다 — 닮은 굵기는 위계를 흐린다"),
             ("줄 간격", "제목 1.2 · 본문 1.4~1.55", "제목은 붙이고 본문은 띄운다"),
             ("한 줄 길이", "본문은 두 줄까지", "넘치면 줄이지 말고 말로 옮긴다(노트)"),
             ("어두운 바탕", "가는 굵기 금지", "흰 글자는 500 이상 — 가늘면 번져 보인다")]
    for k, (a, b, c) in enumerate(rules):
        y = 262 + k * 150
        els += [T(p, 1186, y, 200, 40, a, fs=24, color=ORG, weight=800, lh=1.3, step=2, anim="fade", delay=0.15 + k * 0.1),
                T(p, 1186, y + 38, 600, 46, b, fs=32, color=NAVY, weight=800, lh=1.2, step=2, anim="fade", delay=0.2 + k * 0.1),
                T(p, 1186, y + 86, 600, 40, c, fs=24, color=INK, weight=500, lh=1.3, step=2, anim="fade", delay=0.25 + k * 0.1)]
        if k < 3: els.append(S(p, 1186, y + 138, 590, 2, LINE, shape="rect", radius=0, step=2, anim="fade", delay=0.2 + k * 0.1))
    els += D.band(p, "뒷자리에서 읽히는지는 숫자가 아니라 강의실 맨 뒤에서 직접 확인합니다", 3)
    return D.slide("sizes", els, D.light_bg(n),
        "[클릭] 1 크기 다섯 단계(왼쪽 글자는 실제 그 크기), 2 굵기 · 줄 간격 기준, 3 결론 띠.\n[사실 — 우리 규칙] 본문 24 이상(1920 기준) · 휴대폰 가로에서 약 9px 은 CLAUDE.md 「기기별 시인성 점검」. 제목 54~60 · 핵심 숫자 64~150 · 설명 24~30 은 TAESTEP 스킬의 기준. 굵기 800 / 500 · 줄 간격 1.2 / 1.4~1.55 는 레퍼런스 교안 공통 도구(lib.py)가 쓰는 값.\n"
        "[우리 판단] 「600 · 700 은 쓰지 않는다」 · 「본문 두 줄까지」 · 「흰 글자 500 이상」.\n"
        "[확인 필요 — 화면에 넣지 않음] 강의실 거리별 글자 크기: 검색 요약으로는 AV 업계의 표시 크기 기준(AVIXA DISCAS 로 알려진 4 · 6 · 8 규칙 — 가장 먼 사람까지의 거리가 화면 높이의 4 · 6 · 8배 이내, Epson 교육용 백서가 인용)과 글자 높이의 시각(arc minute) 기준이 있으나, 표준 원문을 직접 읽지 못했고 자료마다 재는 대상(화면 높이 ↔ 글자 높이)이 다르다. 그래서 숫자는 싣지 않고 「맨 뒤에서 직접 확인」을 기준으로 둔다.\n"
        "[검색 출처(요약만)] Epson 「Display Size Whitepaper — Education」(epson.co.nz), Texas Instruments dlpy006, 캐나다 정부 FIP 매뉴얼 「Viewing distance and character size」 표 — 모두 원문 미열람.\n" + SRCNOTE + "\n" + ORIGIN)


@D.add
def printed(n, N):
    p = "hw"; els = D.chrome(n, N, "한글(HWP) 문서의 글꼴 — 화면용과 인쇄용은 다르다") + [D.H1(p, "슬라이드의 글꼴 규칙을 결재 문서에 가져가지 않습니다")]
    cols = [("화면 · 슬라이드", NAVY, ["고딕 한 가지(Pretendard)", "굵기 800 / 500 으로 크게 벌린다", "글자는 크게, 한 장에 한 문장", "색 · 움직임으로 강조할 수 있다"]),
            ("인쇄 · 한글 문서", ORG, ["받은 양식의 글꼴 · 크기 그대로", "양식이 없으면 기관의 앞선 문서를 따른다", "긴 본문은 촘촘히, 제목만 굵게", "흑백으로 뽑아도 구분되게 — 굵기 · 밑줄 · 표"])]
    for k, (h, c, ls) in enumerate(cols):
        x = 110 + k * 580; st = k + 1
        els += [D.card(p, x, 236, 540, 640, step=st, anim="rise", dur=0.6, stroke=c, sw=3),
                S(p, x, 236, 540, 84, c, shape="round", radius=18, step=st, anim="fade", delay=0.1),
                T(p, x + 34, 236, 480, 84, h, fs=36, color=WHITE, weight=800, valign="middle", lh=1.2, step=st, anim="fade", delay=0.15)]
        for j, t in enumerate(ls):
            y = 350 + j * 128
            els += [T(p, x + 34, y, 60, 60, "%d" % (j + 1), fs=44, color=c, weight=900, lh=1.0, step=st, anim="fade", delay=0.2 + j * 0.08),
                    T(p, x + 96, y - 2, 420, 110, t, fs=29, color=INK, weight=600, lh=1.4, step=st, anim="fade", delay=0.25 + j * 0.08)]
    x = 1270
    els += [S(p, x, 236, 540, 640, PALE, radius=18, stroke=LINE, sw=2, step=3, anim="rise", dur=0.6),
            T(p, x + 34, 262, 480, 46, "확인하지 못한 것", fs=34, color=RED, weight=800, lh=1.2, step=3, anim="fade", delay=0.15),
            T(p, x + 34, 330, 480, 250, "공문서의 글꼴 · 글자 크기를<br>법령이 정하는지는 이번 검색에서<br><b>확인하지 못했습니다.</b><br>(시행규칙 제2조에는 금액 표기 ·<br>끝 표시가 나올 뿐입니다)", fs=27, color=INK, weight=500, lh=1.55, step=3, anim="fade", delay=0.2),
            S(p, x + 34, 600, 472, 2, LINE, shape="rect", radius=0, step=3, anim="fade", delay=0.25),
            T(p, x + 34, 620, 480, 46, "그래서 기준은 하나", fs=30, color=NAVY, weight=800, lh=1.2, step=3, anim="fade", delay=0.3),
            T(p, x + 34, 676, 480, 180, "받은 양식 · 최종본이 기준입니다.<br>글꼴 이름과 크기를 Claude 가<br>바꾸지 않게, 양식 파일을 함께<br>줍니다.", fs=27, color=INK, weight=500, lh=1.55, step=3, anim="fade", delay=0.35)]
    els += D.band(p, "화면은 멀리서 한 문장, 문서는 가까이서 긴 글 — 글꼴 규칙도 따로 갑니다", 4)
    return D.slide("printed", els, D.light_bg(n),
        "[클릭] 1 화면, 2 인쇄, 3 확인하지 못한 것, 4 결론 띠.\n[우리 판단] 화면 · 인쇄 두 칸의 내용은 우리 기준(사용자 프로필의 「양식 · 기존 파일 · 최종본이 기준」 원칙 + 흑백 인쇄 고려).\n"
        "[확인 필요] 공문서 글꼴 · 글자 크기 규정: 「행정업무의 운영 및 혁신에 관한 규정 시행규칙」(행정안전부령 제408호, 2023. 6. 28. 시행 — 검색 요약) 제2조에는 금액 표기 · 본문 끝 표시가 나오고, 검색 결과에서는 글꼴 · 크기를 정한 조항을 찾지 못했다. 원문 전체를 읽은 것이 아니므로 「없다」고 말하지 않는다. 필요하면 국가법령정보센터 원문과 행정안전부 행정업무운영 편람을 확인.\n"
        "[견본 없음] 한글 프로그램의 글꼴(함초롬바탕 · 휴먼명조 등)은 글꼴 파일이 없어 견본을 그리지 않았다.\n" + SRCNOTE + "\n" + ORIGIN)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것 — 같은 내용, 다른 글꼴 처리") + [D.H1(p, "다섯 가지만 피해도 자료가 정돈돼 보입니다")]
    bad = tile("dn-bad", 820, 430,
        "<div style='position:absolute;inset:0;background:#0B1B33'></div>"
        "<div style=\"position:absolute;left:40px;top:30px;right:30px;%s;font-size:46px;color:#fff\">공기호흡기 착용 실습</div>" % ff("Do Hyeon") +
        "<div style=\"position:absolute;left:40px;top:104px;width:720px;%s;font-weight:100;font-size:28px;line-height:1.5;color:#fff;transform:scaleX(.74);transform-origin:left top\">면체를 쓰고 새는 곳이 없는지 확인합니다. 잔압을 읽고 크게 말합니다.</div>" % ff("Noto Sans KR") +
        "<div style=\"position:absolute;left:40px;top:206px;right:30px;%s;font-weight:700;font-style:italic;font-size:30px;color:#FFD08A\">경보가 울리면 바로 나옵니다</div>" % ff("Noto Serif KR") +
        "<div style=\"position:absolute;left:40px;top:266px;right:30px;%s;font-size:44px;color:#fff\">두 사람이 서로 확인합니다</div>" % ff("Nanum Pen Script") +
        "<div style='position:absolute;left:40px;top:340px;right:30px;font-weight:900;font-size:27px;line-height:1.35;color:#fff'>모든 줄을 굵게 쓰면 어느 줄도 강조되지 않습니다</div>",
        {"Do Hyeon", "Noto Sans KR", "Noto Serif KR", "Nanum Pen Script"}, "#0B1B33")
    # Noto Sans KR 100 굵기는 FACES 에 없으므로 따로 물린다
    if HAVE: TILES[-1]["css"] += "\n" + face("noto-sans-kr", 100)
    good = tile("dn-good", 820, 430,
        "<div style='position:absolute;inset:0;background:#0B1B33'></div>"
        "<div style='position:absolute;left:40px;top:34px;right:30px;font-weight:800;font-size:50px;letter-spacing:-.01em;color:#fff'>공기호흡기 착용 실습</div>"
        "<div style='position:absolute;left:40px;top:116px;right:40px;font-weight:500;font-size:28px;line-height:1.55;color:#DCE4F0'>면체를 쓰고 양압 상태에서 새는 곳이 없는지 확인합니다. 잔압을 읽고 큰 소리로 말합니다.</div>"
        "<div style='position:absolute;left:40px;top:232px;right:40px;font-weight:800;font-size:32px;color:#FFB37A'>경보가 울리면 바로 나옵니다</div>"
        "<div style='position:absolute;left:40px;top:296px;right:40px;font-weight:500;font-size:28px;line-height:1.55;color:#DCE4F0'>두 사람이 서로 확인합니다.<br>강조는 한 줄뿐이라 그 줄이 먼저 보입니다.</div>", (), "#0B1B33")
    els += [D.card(p, 110, 236, 820, 520, anim="fade", dur=0.4),
            I(p, 113, 239, 814, 427, bad, radius=15, anim="fade", delay=0.1),
            T(p, 140, 680, 760, 60, "고치기 전 — 글꼴 넷 · 가는 흰 글자 · 좁힌 장평 · 기울임 · 전부 굵게", fs=25, color=MUT, weight=700, valign="middle", lh=1.3, anim="fade", delay=0.2),
            D.card(p, 990, 236, 820, 520, step=2, anim="rise", dur=0.6, stroke=NAVY, sw=3),
            I(p, 993, 239, 814, 427, good, radius=15, step=2, anim="fade", delay=0.15),
            T(p, 1020, 680, 760, 60, "고친 뒤 — Pretendard 하나 · 800 / 500 · 강조는 한 줄", fs=25, color=ORG, weight=800, valign="middle", lh=1.3, step=2, anim="fade", delay=0.25)]
    marks = [("글꼴 셋 넘게", 700, 262), ("가는 흰 글자", 700, 338), ("좁힌 장평", 700, 386), ("기울인 한글", 700, 446), ("전부 굵게", 700, 586)]
    for k, (m, x, y) in enumerate(marks):
        els.append(D.tag(p, x, y, 220, "× " + m, fill=RED, step=1, anim="pop", dur=0.4, delay=k * 0.15))
    tips = ["글꼴은 둘까지", "어두운 바탕은 500 이상", "장평 · 자간은 그대로", "한글은 기울이지 않는다", "굵게는 한 곳만"]
    for k, t in enumerate(tips):
        els.append(T(p, 110 + k * 344, 784, 320, 76, t, fs=25, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=12, pad=6, lh=1.25, step=2, anim="rise", dur=0.5, delay=0.3 + k * 0.08))
    els += D.band(p, "글꼴로 꾸미려 할수록 흐트러집니다 — 덜어낼수록 읽힙니다", 3)
    return D.slide("donts", els, D.light_bg(n),
        "[클릭] 1 고치기 전 그림에 × 다섯 개, 2 고친 뒤 + 지킬 것 다섯, 3 결론 띠.\n[견본] 고치기 전: Do Hyeon 제목 · Noto Sans KR 100 굵기를 가로 74%로 좁힌 본문 · Noto Serif KR 기울임 · Nanum Pen Script · Pretendard 900. 고친 뒤: Pretendard 800 / 500 + 강조 한 줄(주황). 내용은 공기호흡기 교안의 실습 흐름을 빌린 예시.\n"
        "[사실] 한글 글꼴은 대부분 기울임꼴을 따로 갖고 있지 않아, 기울이면 프로그램이 글자를 기계적으로 눕힌다(받은 한글 패키지들에 italic 파일이 없음을 확인).\n[우리 판단] 다섯 가지 금지와 지킬 것.\n" + SRCNOTE + "\n" + ORIGIN)


@D.add
def prompts(n, N):
    p = "pm"; els = D.chrome(n, N, "바로 쓰는 지시문 — Claude 에게 이렇게 시킨다") + [D.H1(p, "글꼴 이름 · 굵기 · 크기를 숫자로 말하면 결과가 같아집니다")]
    cs = [("교안(TAESTEP)", "글꼴은 Pretendard 하나로.\n제목 800 / 56, 본문 500 / 28, 최소 24.\n숫자 · 좌표만 고정폭(font: mono)으로.\n강조는 장마다 한 곳, 주황색으로."),
          ("단톡방 공지 그림", "제목은 Do Hyeon, 본문은 Noto Sans KR 400.\n글꼴은 이 둘만 쓴다.\n일시 · 장소는 본문보다 1.5배 크게.\n휴대폰에서 확대하지 않아도 읽히게."),
          ("표지 · 포스터", "제목 한 줄만 Black Han Sans 로 크게.\n나머지는 Pretendard 500 으로.\n제목은 12자 안, 두 줄을 넘기지 않게.\n명조 · 궁서 · 손글씨는 쓰지 말 것."),
          ("한글 문서", "첨부한 양식의 글꼴 · 크기 · 줄 간격을\n그대로 따라 줘.\n글꼴을 바꾸거나 더하지 말고,\n강조는 굵게만 써 줘.")]
    for k, (h, c) in enumerate(cs):
        r, cc = divmod(k, 2); x = 110 + cc * 880; y = 236 + r * 322; st = r + 1
        els += [D.tag(p, x, y, 300, h, fill=NAVY if k != 3 else ORG, step=st, anim="pop", dur=0.4, delay=cc * 0.15),
                D.code(p, x, y + 52, 820, 250, c.replace("\n", "<br>"), fs=27, step=st, anim="rise", dur=0.5, delay=0.1 + cc * 0.15)]
    els += D.band(p, "「예쁜 글꼴로」가 아니라 「무슨 글꼴 · 몇 굵기 · 몇 크기로」라고 시킵니다", 3)
    return D.slide("prompts", els, D.light_bg(n),
        "[클릭] 1 위 두 칸(교안 · 공지 그림), 2 아래 두 칸(표지 · 한글 문서), 3 결론 띠.\n[쓰는 법] 칸의 문장을 그대로 복사해 요청 끝에 붙인다. 숫자(800 / 56 등)는 이 교안 12장의 우리 기준.\n"
        "[주의] 그림을 만드는 엔진(공지 그림 · 포스터)은 지시한 글꼴을 정확히 그리지 못할 수 있다 — 글자가 중요한 그림은 글자를 그림에 굽지 말고 따로 얹는다(우리 판단 · 이번에 시험하지 않음).\n" + SRCNOTE + "\n" + ORIGIN)


@D.add
def taestep_how(n, N):
    p = "ts"; els = D.chrome(n, N, "TAESTEP 에 넣는 법 — 지금 되는 것과 안 되는 것") + [D.H1(p, "TAESTEP 의 글자는 세 가지 글꼴, 나머지는 그림으로 넣습니다")]
    items = [("지금 되는 것", NAVY, "요소의 font", "기본(Pretendard)<br><b>mono</b>(JetBrains Mono)<br><b>serif</b>(Noto Serif KR) — 세 가지.<br>굵기는 weight 로 정한다."),
             ("그림으로 넣는 것", SKY, "표지 제목 · 견본", "Black Han Sans · Do Hyeon 같은<br>글꼴은 글자를 그림으로 만들어<br>넣는다(이 교안의 견본처럼)."),
             ("지금 안 되는 것", "#7A8699", "요소마다 다른 글꼴", "글 안에서 글꼴 이름을 적어도<br>엔진이 지운다. 교안 fonts 목록은<br>글꼴을 불러오기만 한다.")]
    for k, (h, c, t, d) in enumerate(items):
        x = 110 + k * 580; st = k + 1
        els += [D.card(p, x, 236, 540, 420, step=st, anim="rise", dur=0.6),
                D.tag(p, x + 34, 262, 240, h, fill=c, step=st, anim="pop", dur=0.4, delay=0.2),
                T(p, x + 34, 322, 480, 50, t, fs=34, color=NAVY, weight=800, lh=1.2, step=st, anim="fade", delay=0.2),
                T(p, x + 34, 388, 490, 250, d, fs=27, color=INK, weight=500, lh=1.55, step=st, anim="fade", delay=0.25)]
    els += [D.code(p, 110, 684, 1700, 190, "{ \"type\": \"text\", \"html\": \"잔압 270 bar\", \"font\": \"mono\", \"weight\": 700, \"fs\": 64 }&nbsp;&nbsp;&nbsp;← 숫자 · 좌표<br>{ \"type\": \"text\", \"html\": \"첫 5분이 현장을 정합니다\", \"weight\": 800, \"fs\": 56 }&nbsp;&nbsp;&nbsp;← 제목(기본 글꼴)<br>{ \"type\": \"image\", \"src\": \"media/dref/ft-p03.jpg\" }&nbsp;&nbsp;&nbsp;← 다른 글꼴은 그림으로", fs=27, step=4, anim="rise", dur=0.5)]
    els += D.band(p, "교안 안에서는 Pretendard 의 굵기 쌍으로 — 다른 글꼴은 표지 한 줄에만 그림으로", 5)
    return D.slide("taestep", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 카드, 4 코드 예, 5 결론 띠.\n[사실 — 코드 확인] taestep/ts/engine.js: 글 요소의 font 는 mono · serif 만 따로 처리하고 나머지는 기본 글꼴. 글 안 span 의 style 은 color · background-color · font-size · font-weight · font-style · text-decoration 만 남긴다(font-family 는 지워짐). 교안의 fonts 목록은 Google Fonts 스타일시트를 불러오기만 한다(2026-12-25 확인).\n"
        "[엔진에 없는 효과(제안)] 글 요소마다 글꼴 고르기(font 에 교안 fonts 목록의 이름을 받기) — 넣을지는 사용자가 정한다. 넣으면 인터넷이 없는 강의실에서는 그 글꼴이 안 보일 수 있다(Google Fonts 에서 받음).\n" + SRCNOTE + "\n" + ORIGIN)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "견본은 진짜 글꼴, 판정은 우리 판단입니다")]
    rows = [("바탕 자료", "디자인스킨 허브 「폰트 페어링 74」 · 원자료 ui-ux-pro-max-skill(MIT)", "조합 이름 · 글꼴 짝을 화면에서 읽음"),
            ("견본 글꼴 13종", "Noto Sans KR · IBM Plex Sans KR · Gowun Dodum · Nanum Gothic · Black Han Sans · Do Hyeon · Gothic A1 · Noto Serif KR · Nanum Pen Script · Jua · Inter · Space Grotesk · JetBrains Mono", "받은 패키지의 LICENSE: 모두 OFL-1.1"),
            ("Pretendard", "앱에 들어 있는 글꼴(taestep/ts/fonts)", "저장소 문서 표기: SIL OFL 1.1"),
            ("우리 기준", "글자 24 이상 · 제목 54~60 · 굵기 800 / 500", "CLAUDE.md · TAESTEP 스킬 · lib.py"),
            ("확인 필요", "강의실 거리별 글자 크기 · 공문서 글꼴 규정", "검색 요약뿐 — 화면에 숫자를 넣지 않음")]
    for k, (a, b, c) in enumerate(rows):
        y = 236 + k * 128; hot = k == 4
        els += [D.card(p, 110, y, 1700, 116, anim="rise", dur=0.5, delay=k * 0.08, stroke=RED if hot else LINE, sw=2),
                T(p, 140, y, 250, 116, a, fs=28, color=RED if hot else NAVY, weight=800, valign="middle", lh=1.25, anim="fade", delay=0.1 + k * 0.08),
                T(p, 400, y, 850, 116, b, fs=24, color=INK, weight=500, valign="middle", lh=1.4, anim="fade", delay=0.12 + k * 0.08),
                T(p, 1280, y, 510, 116, c, fs=24, color=MUT, weight=600, valign="middle", lh=1.4, anim="fade", delay=0.14 + k * 0.08)]
    els += D.band(p, "글꼴 파일은 저장소에 넣지 않았습니다 — 견본 그림만 올렸습니다", 1)
    return D.slide("sources", els, D.light_bg(n),
        "[클릭] 1 결론 띠.\n[글꼴 라이선스] @fontsource 패키지 5.3.x 의 package.json license 값과 LICENSE 파일로 확인: 13종 모두 OFL-1.1(SIL Open Font License 1.1). OFL 의 세부 조건(상업 이용 · 재배포 조건)은 원문을 따른다 — 이 교안에서 조건을 풀어 설명하지 않는다. 견본 그림을 그리는 데만 썼고 글꼴 파일은 저장소에 넣지 않았다.\n"
        "[표에만 나온 영문 글꼴] Poppins · Open Sans · DM Sans · Lexend · Source Sans 3 · IBM Plex Sans · Fira Code · Fira Sans · Atkinson Hyperlegible 은 이름만 옮겼고 라이선스 · 견본을 확인하지 않았다.\n"
        "[실제 기기] 1920×1080 · 1366×768 · 844×390 · 390×844 화면 크기로 띄워 확인. 실제 휴대폰 · 빔프로젝터에서는 확인하지 못했다.\n" + SRCNOTE + "\n" + ORIGIN)


if __name__ == "__main__":
    D.save()   # 장을 지으면서 견본 목록(TILES)이 채워진다
    if HAVE and TILES: tiles(TILES)
    elif not HAVE: print("! DREF_FONTS 없음 — 견본 그림은 다시 그리지 않음")
