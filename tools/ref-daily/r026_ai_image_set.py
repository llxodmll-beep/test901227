#!/usr/bin/env python3
# 레퍼런스 026 · AI 그림 한 벌 맞추기 — 2026-12-25 (매일 레퍼런스 교안 · 갈래 F AI 그림 · 첫 회)
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("026", "레퍼런스 026 · AI 그림 한 벌 맞추기 — 공통 문장 + 장면 문장, 그리고 검수",
         "프롬프트를 둘로 나누기 · 글자와 숫자는 그림 밖에 · 바꿀 것과 지킬 것을 따로 보기", "레퍼런스 026 · AI 그림 한 벌 맞추기")
T, S = D.T, D.S
GRY = "#AAB4C8"; GRY2 = "#D5DCE8"; TINT = "#FDEBDD"; CREAM = "#F4EDE0"; RED = "#C0392B"
SRCNOTE = "[확인 범위] OpenAI 쿡북 두 편과 프롬프트 파일은 GitHub 원문을 직접 읽음(2026-12-25). OpenAI · Google 의 프롬프트 안내서 누리집은 이 환경에서 열리지 않아 검색 요약. 화면의 예문 · 견본 그림은 우리가 만든 것이고, 이 예문으로 실제 그림을 만들어 보지는 않았다."


def frame(p, x, y, w, h, hue, **kw):
    """같은 화풍의 '그림 한 장' 견본 — 남색 바탕 + 아래 띠 + 주제 도형 하나."""
    k = dict(kw)
    return [S(p, x, y, w, h, "#12294C", radius=14, stroke="#2D4672", sw=2, **k),
            S(p, x + 14, y + h - 46, w - 28, 10, hue, shape="rect", radius=5, **k)]


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 026 · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1700, 250, "그림 열 장이<br>한 사람이 그린 것처럼", fs=96, color=WHITE, weight=900, lh=1.16, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 490, 1500, 100, "AI 그림 한 벌 맞추기 — 프롬프트를 ‘공통 문장’과 ‘장면 문장’으로 나누고,<br>바꿀 것과 지킬 것을 따로 검수하기", fs=32, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    for k in range(4):
        x = 110 + k * 300
        els += [S(p, x, 680, 270, 170, "#12294C", radius=14, stroke="#2D4672", sw=2, anim="rise", dur=0.6, delay=0.8 + k * 0.12),
                S(p, x + 20, 800, 230, 10, ORG, shape="rect", radius=5, anim="wipe", dur=0.6, delay=1.1 + k * 0.12),
                S(p, x + 95 + (k % 2) * 30, 712 + (k % 3) * 8, 64 + k * 8, 64, ["#5CCBF7", "#C9D3E3", "#FFB37A", "#8FA0BC"][k], shape=["ellipse", "round", "triangle", "diamond"][k], radius=10, anim="pop", dur=0.5, delay=1.2 + k * 0.12)]
    els.append(T(p, 110, 960, 1400, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(),
        "[표지] 네 칸의 주제(도형)는 다르지만 바탕 · 테두리 · 아래 주황 띠는 같다 — ‘공통 문장은 같고 장면 문장만 다르다’를 그림으로.\n[이 교안] 갈래 F(AI 그림) 첫 회. 그림 한 장을 잘 뽑는 법이 아니라, 교안 한 편의 그림을 한 벌로 맞추고 검수하는 법.\n" + SRCNOTE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "오늘 찾은 것 · 한 장 요약") + [D.H1(p, "프롬프트는 둘로 나누고, 검수는 따로 합니다")]
    items = [("1", "공통 문장 + 장면 문장", "화풍 · 조명 · 재질 · 금지 사항은<br><b>한 번 써서 모든 그림에 그대로</b><br>붙이고, 장면만 바꿔 쓴다."),
             ("2", "글자 · 숫자는 그림 밖에", "그림 속 글자와 그래프는 틀릴 수<br>있다. <b>값이 정확해야 하면</b><br>화면의 글 · 차트로 얹는다."),
             ("3", "바꿀 것 · 지킬 것 따로", "고친 곳이 맞는지와 <b>나머지가<br>그대로인지</b>를 따로 본다.<br>평균 점수는 흠을 가린다.")]
    for k, (no, t, d) in enumerate(items):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 600, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 290, 120, 130, no, fs=110, color=ORG if k == 0 else NAVY, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 450, 480, 60, t, fs=40, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 540, 480, 280, d, fs=30, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "잘 그리게 하는 말보다, 똑같이 그리게 하는 말과 확인하는 눈이 먼저입니다", 4)
    return D.slide("summary", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 카드, 4 결론 띠.\n[출처] ① OpenAI 쿡북 예제의 프롬프트 파일(transparent_assets/prompts.py): 상품 네 개가 ‘brand_prompt’ 한 덩어리(화풍 · 조명 · 재질 · 금지)를 함께 쓰고 물건 설명만 다르다 ② 같은 쿡북 글: 그래프 그림은 글자 · 막대 높이를 확인하고, 고칠 수 있는 값 · 정확한 수치가 필요하면 자료에 연결된 차트를 쓰라고 함 ③ 쿡북 「Image Evals」: 요청한 변경과 그대로 있어야 할 것을 따로 검사.\n" + SRCNOTE)


@D.add
def split(n, N):
    p = "sp"; els = D.chrome(n, N, "기법 ① — 공통 문장 + 장면 문장") + [D.H1(p, "공통 문장은 한 번만 쓰고, 장면 문장만 갈아 끼웁니다")]
    els += [S(p, 110, 250, 620, 610, NAVY, radius=18, anim="rise", dur=0.6),
            T(p, 150, 280, 540, 44, "공통 문장 — 모든 그림에 그대로", fs=28, color="#FFB37A", weight=800, anim="fade", delay=0.2)]
    for k, (a, b) in enumerate([("무엇의 그림", "어느 기관 · 어떤 자료의 그림인가"), ("화풍 · 재질", "사진인가 그림인가, 선 · 면 · 질감"), ("조명 · 색", "빛의 방향, 주된 색 두세 가지"), ("구도 · 여백", "대상 전체가 보이게, 가장자리 여백"), ("금지", "글자 · 워터마크 · 테두리 · 배경")]):
        y = 344 + k * 100
        els += [T(p, 150, y, 190, 80, a, fs=26, color=WHITE, weight=800, align="center", valign="middle", fill="#1D3B6B", radius=12, pad=0, lh=1.2, anim="rise", dur=0.45, delay=0.3 + k * 0.08),
                T(p, 360, y, 350, 80, b, fs=24, color="#C9D3E3", weight=600, valign="middle", lh=1.35, anim="fade", delay=0.35 + k * 0.08)]
    els.append(T(p, 748, 500, 70, 90, "+", fs=80, color=ORG, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="pop", dur=0.4))
    scenes = [("장면 1", "현장 도착 — 차에서 내려 건물을 올려다보는 지휘관"), ("장면 2", "첫 보고 — 무전기를 든 손과 상황판"), ("장면 3", "지휘권 넘기기 — 마주 선 두 사람")]
    for k, (a, b) in enumerate(scenes):
        y = 250 + k * 206
        els += [D.card(p, 840, y, 970, 186, step=k + 1, anim="right", dur=0.55, stroke=ORG if k == 0 else LINE, sw=3 if k == 0 else 2)]
        els += [e for e in frame(p, 864, y + 20, 220, 146, ORG, step=k + 1, anim="fade", delay=0.15)]
        els += [S(p, 938 + k * 12, y + 44, 70, 70, ["#5CCBF7", "#FFB37A", "#C9D3E3"][k], shape=["ellipse", "round", "diamond"][k], radius=10, step=k + 1, anim="pop", dur=0.4, delay=0.3),
                T(p, 1110, y + 26, 200, 44, a, fs=26, color=ORG, weight=800, step=k + 1, anim="fade", delay=0.2),
                T(p, 1110, y + 74, 680, 90, b, fs=28, color=INK, weight=600, lh=1.4, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "그림마다 화풍 말을 새로 쓰면, 그림마다 화풍이 달라집니다", 4, y=892)
    return D.slide("split", els, D.light_bg(n),
        "[말할 내용] 왼쪽 남색 판은 그대로 있고 오른쪽 장면만 하나씩 들어온다. 세 그림의 바탕 · 띠가 같은 것은 공통 문장이 같기 때문.\n[클릭] 1 · 2 · 3 장면, 4 결론 띠.\n"
        "[출처 · 원문 확인] openai/openai-cookbook 의 examples/multimodal/transparent_assets/prompts.py — brand_prompt 한 덩어리(‘…warm side-lit editorial studio photography… Full object completely visible and generously padded… No backdrop, no rectangle, no plinth, no cast shadow, no readable writing, no label text, no watermark.’)에 상품 네 개(amber-parfum · botanical-oil · reed-diffuser · garden-candle)의 물건 설명만 따로 둔다.\n"
        "[우리 판단] 다섯 칸으로 나눈 것은 그 프롬프트를 읽고 우리가 정리한 것(원문은 칸을 나누지 않았다). 장면 예시는 지어낸 것.\n" + SRCNOTE)


@D.add
def sentence(n, N):
    p = "sn"; els = D.chrome(n, N, "기법 ② — 낱말이 아니라 문장으로") + [D.H1(p, "낱말을 늘어놓지 말고, 장면을 한 문단으로 적습니다")]
    els += [D.card(p, 110, 250, 640, 520),
            D.tag(p, 140, 276, 170, "낱말 나열", fill=MUT),
            T(p, 140, 690, 580, 60, "무엇이 어디서 무엇을 하는지 알 수 없다", fs=26, color=MUT, weight=600, lh=1.3, anim="fade", delay=0.5)]
    for k, w in enumerate(["소방관", "화재", "건물", "밤", "사실적", "고화질", "멋진", "4K"]):
        r, c = divmod(k, 2)
        els.append(T(p, 140 + c * 290, 340 + r * 84, 270, 66, w, fs=28, color=INK, weight=600, align="center", valign="middle", fill=PALE, radius=33, pad=0, lh=1.0, anim="pop", dur=0.35, delay=0.1 + k * 0.05))
    els += [D.card(p, 790, 250, 1020, 520, stroke=ORG, sw=3), D.tag(p, 820, 276, 170, "장면 서술", fill=ORG)]
    parts = [("누가", "주황 기동복을 입은 현장 지휘관이", NAVY), ("무엇을", "무전기를 들고 건물을 올려다본다.", NAVY), ("어디서", "밤, 5층 상가 건물 앞 도로. 창에서 연기가 난다.", NAVY), ("구도", "허리 위 뒷모습, 낮은 눈높이. 오른쪽 위는 비워 둔다.", ORG), ("화풍 · 빛", "차분한 색의 사실적 삽화, 소방차 불빛이 옆에서 비춘다.", NAVY)]
    for k, (a, b, c) in enumerate(parts):
        y = 340 + k * 82
        els += [T(p, 820, y, 170, 64, a, fs=26, color=WHITE, weight=800, align="center", valign="middle", fill=c, radius=12, pad=0, lh=1.0, step=k + 1, anim="rise", dur=0.45),
                T(p, 1010, y, 780, 64, b, fs=27, color=INK, weight=600, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=0.1)]
    els.append(T(p, 110, 794, 1700, 80, "구도 칸에 <b>글자가 올라갈 빈자리</b>를 함께 적는다 — 전면 그림 장에서 글을 그림의 어두운 면에 놓을 수 있다.", fs=26, color=INK, weight=500, lh=1.45, step=6, anim="fade"))
    els += D.band(p, "누가 · 무엇을 · 어디서 · 구도 · 화풍과 빛 — 다섯 가지를 문장으로", 7, y=892)
    return D.slide("sentence", els, D.light_bg(n),
        "[클릭] 1~5 문장 다섯 줄, 6 빈자리 이야기, 7 결론 띠.\n[출처 · 검색 요약] Google 개발자 블로그 「How to prompt Gemini 2.5 Flash Image Generation for the best results」: 낱말 나열보다 장면을 서술하는 문단이 더 일관된 그림을 만든다고 함. Google Cloud 블로그의 안내는 주제 · 행동 · 장소/맥락 · 구도 · 화풍의 틀을 제시. 사실적인 그림은 카메라 각도 · 렌즈 · 조명을 적으라고 함. (원문 미열람)\n"
        "[우리 판단] ‘글자가 올라갈 빈자리를 구도에 적기’는 우리 교안 규칙(전면 그림 장은 글자를 어두운 면에)에서 나온 것. 예문은 지어낸 것이고 이 문장으로 그림을 만들어 보지는 않았다.\n[주의] 소방 기동복은 고정 문구 + 참고 그림을 함께 쓴다(뒤 장).\n" + SRCNOTE)


@D.add
def textout(n, N):
    p = "tx"; els = D.chrome(n, N, "기법 ③ — 글자 · 숫자는 그림 밖에") + [D.H1(p, "값이 정확해야 하는 것은 그림에 넣지 않고 화면에서 얹습니다")]
    els += [D.card(p, 110, 250, 820, 600), T(p, 140, 272, 760, 44, "그림 속 그래프 — 글자는 맞는데 높이가 다르다", fs=28, color=MUT, weight=800, anim="fade"),
            D.card(p, 990, 250, 820, 600, stroke=ORG, sw=3), T(p, 1020, 272, 760, 44, "화면에서 그린 그래프 — 값대로 그려진다", fs=28, color=ORG, weight=800, step=2, anim="fade")]
    vals = [42, 51, 63, 78]; wrong = [42, 47, 52, 58]
    for side, hs, x0, st in ((0, wrong, 180, 0), (1, vals, 1060, 2)):
        for k, v in enumerate(vals):
            h = round(hs[k] * 5.2); x = x0 + k * 170
            kw = dict(step=st) if st else {}
            els += [S(p, x, 760 - h, 110, h, ORG if (side and k == 3) else GRY, shape="rect", radius=6, anim="wipe", dur=0.6, delay=0.2 + k * 0.1, **kw),
                    T(p, x - 20, 706 - h, 150, 46, str(v), fs=30, color=NAVY, weight=800, align="center", lh=1.0, anim="fade", delay=0.5 + k * 0.1, **kw),
                    T(p, x - 20, 772, 150, 40, "%d분기" % (k + 1), fs=24, color=MUT, weight=600, align="center", lh=1.0, anim="fade", delay=0.3, **kw)]
        els.append(S(p, x0 - 30, 760, 720, 3, LINE, shape="rect", radius=0, anim="fade", **(dict(step=st) if st else {})))
    els += [T(p, 560, 330, 350, 90, "78 ÷ 42 = <b>1.86배</b>여야 하는데<br>그림은 1.38배", fs=24, color=RED, weight=700, lh=1.4, align="right", step=1, anim="fade"),
            T(p, 1020, 330, 420, 90, "넷째 막대 = 첫째의<br><b>1.86배</b>", fs=24, color=ORG, weight=700, lh=1.4, step=2, anim="fade", delay=0.6)]
    els += D.band(p, "글자가 맞아도 높이를 잰다 — 정확한 값은 차트 요소 · 글 요소로", 3, y=892)
    return D.slide("textout", els, D.light_bg(n),
        "[말할 내용] 왼쪽은 ‘그림으로 뽑은 그래프’를 흉내 낸 것 — 숫자 꼬리표는 42 · 51 · 63 · 78 로 맞지만 막대 높이는 42 · 47 · 52 · 58 비율로 그렸다(일부러 틀리게 그린 견본). 오른쪽은 값대로.\n[클릭] 1 틀린 곳, 2 화면에서 그린 그래프, 3 결론 띠.\n"
        "[출처 · 원문 확인] OpenAI 쿡북 「Generate and check transparent PNG assets」 2절: 예제 자료(가상) 1분기 4,200만 · 4분기 7,800만 달러 — ‘4분기는 1분기보다 약 86% 높다. 0에서 시작하는 막대 그래프라면 넷째 막대가 첫째의 약 1.86배 높이여야 한다. 꼬리표 네 개가 모두 맞아도 비율을 확인하라… 고칠 수 있는 값이나 믿을 만한 수치 정밀도가 필요하면 자료에 연결된 차트를 쓰라.’\n"
        "[계산 확인] 78 ÷ 42 = 1.857…, 58 ÷ 42 = 1.38.\n[TAESTEP] 차트 요소(막대 · 선 · 원형, 「강조할 항목」) · 글 요소 · 숫자 세기로 얹는다. 003 · 007 · 013 회차 참고.\n[우리 판단] 한글 글자는 그림에서 더 잘 틀린다는 것은 우리 경험(출처 없음) — 그래서 그림에는 글자를 넣지 않는 것을 기본으로.\n" + SRCNOTE)


@D.add
def alpha(n, N):
    p = "al"; els = D.chrome(n, N, "기법 ④ — 배경 없는 그림은 두 바탕에서 본다") + [D.H1(p, "밝은 바탕에서 멀쩡한 그림이 어두운 바탕에서 테가 납니다")]
    els += [S(p, 110, 250, 820, 520, CREAM, radius=18, stroke=LINE, sw=2), S(p, 990, 250, 820, 520, NAVY, radius=18, step=1, anim="fade", dur=0.6),
            T(p, 140, 272, 400, 44, "밝은 바탕", fs=28, color=MUT, weight=800), T(p, 1020, 272, 400, 44, "어두운 바탕", fs=28, color="#C9D3E3", weight=800, step=1, anim="fade")]
    for x0, st, ring in ((370, 0, CREAM), (1250, 1, "#F2F5FA")):
        kw = dict(step=st) if st else {}
        els += [S(p, x0 - 8, 372, 316, 316, ring, shape="ellipse", anim="fade", **kw),
                S(p, x0, 380, 300, 300, ORG, shape="ellipse", anim="zoom", dur=0.6, **kw),
                S(p, x0 + 120, 320, 60, 120, "#1D3B6B", radius=12, anim="fade", delay=0.2, **kw)]
    els += [S(p, 1215, 345, 370, 370, "none", shape="ellipse", stroke=RED, sw=4, dash=True, step=2, anim="pop", dur=0.5),
            T(p, 1570, 600, 230, 90, "가장자리의<br>밝은 테", fs=26, color="#F0A3A3", weight=800, lh=1.3, step=2, anim="fade", delay=0.2)]
    for k, t in enumerate(["가는 부분이 사라지지 않았나", "가장자리에 밝은 테가 없나", "네모난 바탕이 남지 않았나"]):
        els.append(T(p, 110 + k * 580, 794, 540, 66, "✓ " + t, fs=26, color=NAVY, weight=700, valign="middle", fill=PALE, radius=12, pad=18, lh=1.2, step=3, anim="rise", dur=0.45, delay=k * 0.1))
    els += D.band(p, "어두운 판 · 흰색 판에 같이 쓸 그림은 두 바탕에 올려 보고 넣습니다", 4, y=892)
    return D.slide("alpha", els, D.light_bg(n),
        "[말할 내용] 같은 그림을 밝은 바탕과 어두운 바탕에 놓았다. 가장자리에 남은 밝은 테는 밝은 바탕에서는 안 보이고 어두운 바탕에서 드러난다(견본 — 도형으로 그린 것).\n[클릭] 1 어두운 바탕, 2 테 표시, 3 볼 것 세 가지, 4 결론 띠.\n"
        "[출처 · 원문 확인] OpenAI 쿡북 「Generate and check transparent PNG assets」: ‘투명한 상품 사진이 크림색에서는 괜찮아 보이고 남색에서는 옅은 테를 보일 수 있다. 다시 쓰기 전에 같은 파일을 두 바탕에서 확인하라.’ 가는 스포이트 · 유리 가장자리처럼 가는 부분은 크림색에서 사라질 수 있고, 네모난 판이나 옅은 윤곽은 남색에서 드러난다고 함. 예제의 자동 검사(완전히 투명한 점 1% 이상 · 반 이상 불투명한 점 1% 이상)는 ‘가장자리가 자연스러운지는 알려 주지 못한다’고 밝힘 — 눈으로 봐야 한다.\n"
        "[우리 자료] 드론 교안은 어두운 판 · 흰색 판 두 가지라 같은 그림을 두 바탕에 쓴다.\n" + SRCNOTE)


@D.add
def evals(n, N):
    p = "ev"; els = D.chrome(n, N, "기법 ⑤ — 고친 그림의 검수") + [D.H1(p, "평균 4점이어도, 한 항목이 2점이면 불합격입니다")]
    els.append(T(p, 110, 236, 1700, 44, "요청: 간판의 낱말 하나만 바꿔 달라 → 낱말은 맞게 바뀌었는데 옆의 그림도 함께 바뀌었다", fs=28, color=NAVY, weight=700, anim="fade"))
    rows = [("바꿀 것이 바뀌었나", 5, ORG), ("나머지는 그대로인가", 2, RED), ("화풍이 같은가", 5, ORG)]
    for k, (t, v, c) in enumerate(rows):
        y = 320 + k * 120
        els += [T(p, 110, y, 420, 90, t, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=k * 0.1),
                S(p, 550, y + 15, 900, 60, PALE, shape="rect", radius=10, step=1, anim="fade", delay=k * 0.1),
                S(p, 550, y + 15, 180 * v, 60, c if k == 1 else GRY, shape="rect", radius=10, step=1, anim="wipe", dur=0.7, delay=0.2 + k * 0.12),
                T(p, 1480, y, 120, 90, '<span data-count="%d">%d</span>점' % (v, v), fs=44, color=c if k == 1 else NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade", delay=0.3 + k * 0.12)]
    els += [S(p, 550 + 180 * 4 - 2, 306, 4, 368, NAVY, shape="rect", radius=0, step=2, anim="wipe", dur=0.5),
            T(p, 1130, 262, 280, 40, "합격선 4점", fs=24, color=NAVY, weight=800, align="center", step=2, anim="fade", delay=0.2),
            D.card(p, 110, 700, 820, 150, step=3, anim="rise", dur=0.5),
            T(p, 140, 716, 760, 44, "평균으로 보면", fs=26, color=MUT, weight=800, step=3, anim="fade", delay=0.1),
            T(p, 140, 762, 760, 70, "(5 + 2 + 5) ÷ 3 = <b>4.0점</b> — 통과로 보인다", fs=32, color=INK, weight=600, lh=1.3, step=3, anim="fade", delay=0.15),
            D.card(p, 990, 700, 820, 150, step=4, anim="rise", dur=0.5, stroke=ORG, sw=3),
            T(p, 1020, 716, 760, 44, "항목마다 보면", fs=26, color=ORG, weight=800, step=4, anim="fade", delay=0.1),
            T(p, 1020, 762, 760, 70, "‘나머지는 그대로’가 2점 — <b>불합격</b>", fs=32, color=INK, weight=600, lh=1.3, step=4, anim="fade", delay=0.15)]
    els += D.band(p, "합격선을 먼저 대고, 평균은 그다음에 — 기준은 그림을 보기 전에 적어 둡니다", 5, y=892)
    return D.slide("evals", els, D.light_bg(n),
        "[클릭] 1 세 점수, 2 합격선, 3 평균, 4 항목별, 5 결론 띠.\n[출처 · 원문 확인] OpenAI 쿡북 「Image Evals for Image Generation and Editing Use Cases」: 빵집 로고의 FIELD 를 BUTTER 로 바꾸는 예 — ‘새 낱말 5 · 보존 2 · 화풍 5 인 로고는 불합격이다. 평균 4 는 망가진 그림 표시를 가린다. 점수를 합치기 전에 기준선을 적용하라.’ 로고 사례의 기준선은 5점 만점에 4점(바뀐 정확도 · 바꾼 곳 밖의 보존 · 화풍 일관). ‘결과물을 보기 전에 요구 사항을 적어라’, ‘요청한 변경과 그대로 있어야 할 모든 것을 따로 검사하라’.\n"
        "[같은 글] 재킷 입혀 보기 사례: 옷깃 · 단추 수 · 주머니를 참고 그림과 견주고, 가까이 잘라 보면 전체 화면에서는 안 보이던 바뀐 단추를 찾기 쉽다 — 우리 자료로는 계급장 · 흉장 · 패치가 여기에 해당.\n"
        "[계산 확인] (5 + 2 + 5) ÷ 3 = 4.0.\n" + SRCNOTE)


@D.add
def keep(n, N):
    p = "kp"; els = D.chrome(n, N, "기법 ⑥ — 여러 번 고칠 때") + [D.H1(p, "고칠 때마다 ‘지킬 것’을 다시 적고, 사람은 통째로 붙여 넣습니다")]
    items = [("지킬 것을 매번 다시 적는다", "“옷 · 얼굴 · 배경은 그대로, 손에 든 것만 무전기로.”<br>한 번 말했다고 다음 수정에서도 지켜지지 않는다.", "OpenAI 안내서 · 검색 요약"),
             ("꼭 지켜야 할 곳은 합성한다", "말로만 지키게 하지 않고, 승인한 부분을 원래<br>그림 위에 얹는다(그림 편집 도구에서).", "OpenAI 안내서 · 검색 요약"),
             ("참고 그림을 올리고 이름을 붙인다", "인물 · 물건마다 또렷한 참고 그림을 올리고<br>‘지휘관 A’처럼 이름을 붙여 부른다.", "Google 안내서 · 검색 요약"),
             ("인물 설명은 고치지 않고 통째로", "새 장면마다 인물 설명 문단을 그대로 복사해<br>붙인다. 줄여 쓰면 사람이 달라진다.", "Google 안내서 · 검색 요약")]
    for k, (t, d, src) in enumerate(items):
        r, c = divmod(k, 2); x = 110 + c * 870; y = 250 + r * 310
        els += [D.card(p, x, y, 830, 286, step=k + 1, anim="rise", dur=0.5),
                T(p, x + 30, y + 24, 64, 64, str(k + 1), fs=30, color=WHITE, weight=900, align="center", valign="middle", fill=ORG if k == 0 else NAVY, radius=32, pad=0, lh=1.0, step=k + 1, anim="fade", delay=0.1),
                T(p, x + 112, y + 24, 690, 64, t, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 30, y + 110, 770, 110, d, fs=26, color=INK, weight=500, lh=1.5, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 30, y + 232, 770, 36, src, fs=24, color=MUT, weight=600, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "그래도 가끔 어긋납니다 — 제작사도 그렇게 적어 두었습니다. 매번 눈으로 봅니다", 5, y=892)
    return D.slide("keep", els, D.light_bg(n),
        "[클릭] 1~4 카드, 5 결론 띠.\n[출처 · 검색 요약(원문 미열람)] ① · ② OpenAI 개발자 문서의 GPT Image 프롬프트 안내서: 반복해서 고치면 지키려던 세부가 바뀔 수 있으니 제약을 다시 적고 결과를 매번 살펴보라, 고정해야 하는 곳은 프롬프트에만 기대지 말고 승인한 편집을 원래 그림에 합성하라. ③ Google DeepMind 프롬프트 안내: 또렷한 참고 그림을 올리고 인물 · 물건마다 다른 이름을 붙이라. ④ Google 의 영상 생성 안내(다른 제품): 새 장면마다 인물 설명 전체를 고치지 않고 붙여 넣으라 — 정지 그림에도 쓸 만한 방법이라는 것은 우리 판단. Google 은 인물 일관성이 ‘항상 맞지는 않을 수 있다’고 밝힘.\n"
        "[확인 필요] 위 네 가지는 검색 결과의 요약으로만 확인했다. 모델 판(버전)마다 안내가 다를 수 있다.\n" + SRCNOTE)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 규칙과 맞추기", dark=True) + [D.H1(p, "우리 교안에서는 여기에 네 가지가 더 붙습니다", color=WHITE)]
    items = [("소방 기동복 · 차량 · 계급장", "고정 문구 + 참고 그림을 반드시 함께. 기준은 교안 「소방 레퍼런스 — 차량 · 항공 · 복장 · 계급장 · 헬멧」."),
             ("정확해야 하는 자세는 그리지 않는다", "영아 가슴압박처럼 틀리면 안 되는 장면은 생성 그림을 쓰지 않는다."),
             ("바꾼 그림은 새 이름으로", "같은 파일 이름으로 덮어쓰지 않는다 — …-b.jpg, …-c.jpg 로 올리고 교안의 주소를 바꾼다."),
             ("넣은 뒤 네 가지 화면에서", "글자가 그림의 밝은 부분(사람 · 차량 · 불빛) 위에 얹히지 않았는지 본다.")]
    for k, (t, d) in enumerate(items):
        y = 250 + k * 150
        els += [S(p, 110, y, 1700, 130, "#12294C", radius=16, stroke="#2D4672", sw=2, step=k + 1, anim="rise", dur=0.5),
                T(p, 140, y + 33, 64, 64, str(k + 1), fs=30, color=NAVY, weight=900, align="center", valign="middle", fill="#FFB37A", radius=32, pad=0, lh=1.0, step=k + 1, anim="fade", delay=0.1),
                T(p, 230, y, 560, 130, t, fs=30, color=WHITE, weight=800, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=0.15),
                T(p, 810, y, 970, 130, d, fs=26, color="#C9D3E3", weight=500, valign="middle", lh=1.45, step=k + 1, anim="fade", delay=0.2)]
    els += D.band(p, "공통 문장의 ‘금지’ 칸과 검수의 ‘지킬 것’ 칸에 이 네 가지를 먼저 적습니다", 5, y=880)
    return D.slide("ours", els, D.dark_bg(),
        "[클릭] 1~4 줄, 5 결론 띠.\n[근거] 저장소 작업 규칙(CLAUDE.md): 「소방 기동복 그림(고정 복장)」 — 주황 바탕 + 남색 칼라 · 어깨 · 옆판 · 소매 끝, 왼팔 소방 엠블럼 · 오른팔 태극기, 등판 「소방 119」, gpt-image 스킬 6장의 고정 문구와 참고 그림을 함께 쓴다 / 「그림 교체」 — 같은 파일 이름으로 덮어쓰지 않는다 / 「기기별 시인성 점검」 / 심폐소생술 교안 — 정확해야 하는 장면은 생성 그림으로 그리지 않는다.\n"
        "[만드는 길] 그림은 Codex CLI($imagegen)가 1순위(2026-12-17 사용자 지시).\n" + SRCNOTE)


@D.add
def phrases(n, N):
    p = "ph"; els = D.chrome(n, N, "바로 쓰는 예문") + [D.H1(p, "공통 문장 하나 + 장면 한 줄 + 검수 한 줄입니다")]
    els += [T(p, 110, 236, 800, 40, "① 공통 문장 (모든 그림에 그대로)", fs=26, color=NAVY, weight=800, anim="fade"),
            D.code(p, 110, 284, 1700, 196, "Illustration for a Korean fire academy command-training slide deck. Calm semi-realistic editorial illustration, muted navy and gray palette with one orange accent, soft side light from fire-engine lamps at night. Subject fully visible with generous empty margin. No text, no letters, no numbers, no watermark, no frame.", fs=24, step=1, anim="rise", dur=0.5),
            T(p, 110, 498, 800, 40, "② 장면 문장 (그림마다 바꿈)", fs=26, color=NAVY, weight=800, step=2, anim="fade"),
            D.code(p, 110, 546, 1700, 120, "An incident commander seen from behind at waist height looks up at a five-story building with smoke from the third-floor windows, radio in hand. Keep the upper-right area dark and empty.", fs=24, step=2, anim="rise", dur=0.5),
            T(p, 110, 684, 800, 40, "③ Claude 에게 시킬 때", fs=26, color=NAVY, weight=800, step=3, anim="fade")]
    cmds = ["이 교안 그림 5장, 공통 문장 하나로 맞춰서 한 벌로", "그림에 글자 · 숫자 넣지 말고 화면에서 얹어 줘", "손에 든 것만 바꾸고 옷 · 얼굴 · 배경은 그대로인지 따로 확인"]
    for k, c in enumerate(cmds):
        els.append(D.code(p, 110 + k * 574, 732, 554, 120, "“" + c + "”", fs=24, valign="middle", step=3, anim="rise", dur=0.5, delay=k * 0.08))
    els += D.band(p, "영어 문장은 견본입니다 — 소방 복장이 나오는 그림은 고정 문구와 참고 그림을 더합니다", 4, y=892)
    return D.slide("phrases", els, D.light_bg(n),
        "[클릭] 1 공통 문장, 2 장면 문장, 3 지시어, 4 결론 띠.\n[예문] 우리가 쓴 견본이다(쿡북의 brand_prompt 짜임 — 무엇의 그림 · 화풍 · 조명 · 구도 · 금지 — 을 본떴다). 이 문장으로 실제 그림을 만들어 보지는 않았다 — [확인 필요].\n"
        "[주의] 돈이 드는 생성은 이 교안을 만들면서 하지 않았다. 실제로 만들 때는 Codex CLI($imagegen)로, 소방 기동복이 나오면 gpt-image 스킬 6장의 고정 문구 + 참고 그림을 붙인다.\n" + SRCNOTE)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "그림이 따로 놀게 만드는 네 가지")]
    bad = [("그림마다 화풍 말을 새로 쓴다", "공통 문장을 한 번 정해 그대로 붙인다"),
           ("그림 속에 제목 · 숫자 · 그래프를 넣는다", "글 요소 · 차트 요소로 화면에서 얹는다"),
           ("고친 곳만 보고 넘긴다", "나머지가 그대로인지 따로 본다(가까이 잘라서)"),
           ("한 바탕에서만 보고 넣는다", "밝은 바탕 · 어두운 바탕 · 네 가지 화면에서 본다")]
    els += [T(p, 110, 240, 820, 44, "이렇게 하면", fs=28, color=RED, weight=800, anim="fade"), T(p, 990, 240, 820, 44, "이렇게 바꾼다", fs=28, color=ORG, weight=800, anim="fade")]
    for k, (a, b) in enumerate(bad):
        y = 298 + k * 140
        els += [D.card(p, 110, y, 820, 120, step=k + 1, anim="rise", dur=0.5),
                T(p, 134, y + 30, 60, 60, "×", fs=38, color=RED, weight=900, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.1),
                T(p, 206, y, 700, 120, a, fs=30, color=INK, weight=600, valign="middle", lh=1.35, step=k + 1, anim="fade", delay=0.15),
                T(p, 936, y + 30, 50, 60, "›", fs=44, color=MUT, weight=800, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.2),
                D.card(p, 990, y, 820, 120, step=k + 1, anim="rise", dur=0.5, delay=0.15, stroke=ORG, sw=3),
                T(p, 1020, y, 770, 120, b, fs=30, color=NAVY, weight=700, valign="middle", lh=1.35, step=k + 1, anim="fade", delay=0.3)]
    els += D.band(p, "한 벌은 프롬프트에서 반, 검수에서 반 만들어집니다", 5, y=892)
    return D.slide("donts", els, D.light_bg(n),
        "[클릭] 1~4 줄, 5 결론 띠.\n[근거] 앞 장들의 출처를 뒤집어 정리한 것. 첫째 · 둘째 · 넷째 줄은 OpenAI 쿡북(원문 확인), 셋째 줄은 쿡북 「Image Evals」(원문 확인). ‘네 가지 화면’은 우리 규칙.\n" + SRCNOTE)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "읽은 것과 읽지 못한 것")]
    rows = [("원문 확인", "OpenAI 쿡북 — Generate and check transparent PNG assets (GitHub)", ORG),
            ("원문 확인", "OpenAI 쿡북 — Image Evals for Image Generation and Editing Use Cases (GitHub)", ORG),
            ("원문 확인", "OpenAI 쿡북 예제 — transparent_assets/prompts.py (공통 문장 + 물건 설명)", ORG),
            ("검색 요약", "OpenAI 개발자 문서 — GPT Image 프롬프트 안내서 (누리집이 이 환경에서 열리지 않음)", NAVY),
            ("검색 요약", "Google — Gemini 그림 생성 프롬프트 안내(개발자 블로그 · Cloud · DeepMind)", NAVY),
            ("우리 기준", "공통 문장 다섯 칸 · 글자는 그림 밖에 · 예문 · 견본 그림", MUT)]
    for k, (kind, t, c) in enumerate(rows):
        y = 240 + k * 96
        els += [D.tag(p, 110, y + 18, 190, kind, fill=c, step=1, anim="fade", delay=k * 0.06),
                T(p, 330, y, 1480, 76, t, fs=27, color=INK, weight=600, valign="middle", lh=1.35, step=1, anim="fade", delay=0.05 + k * 0.06),
                S(p, 110, y + 84, 1700, 2, GRY2, shape="rect", radius=0, step=1, anim="fade", delay=k * 0.06)]
    els.append(T(p, 110, 826, 1700, 40, "확인 못 함: 예문으로 실제 그림 만들기(돈이 드는 생성은 하지 않음) · 모델 판마다 다른 세부 · 한글 글자의 정확도 수치", fs=24, color=ORG, weight=700, step=1, anim="fade", delay=0.5))
    els += D.band(p, "다음 회차 후보 — 참고 그림을 쓰는 법, 글자 없는 배경 만들기, 소방 복장 · 차량 정확도", 2, y=892)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소]\n- https://github.com/openai/openai-cookbook/blob/main/examples/multimodal/transparent-image-assets-for-campaigns-and-presentations.md\n- https://github.com/openai/openai-cookbook/blob/main/examples/multimodal/image_evals.md\n- https://github.com/openai/openai-cookbook/blob/main/examples/multimodal/transparent_assets/prompts.py\n- https://developers.openai.com/api/docs/guides/image-prompting (검색 요약)\n- https://developers.googleblog.com/en/how-to-prompt-gemini-2-5-flash-image-generation-for-the-best-results/ (검색 요약)\n- https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana (검색 요약)\n- https://deepmind.google/models/gemini-image/prompt-guide/ (검색 요약)\n- https://blog.google/products/gemini/image-generation-prompting-tips/ (검색 요약)\n" + SRCNOTE)


if __name__ == "__main__":
    D.save()
