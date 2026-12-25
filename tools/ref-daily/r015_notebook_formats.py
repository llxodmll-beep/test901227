#!/usr/bin/env python3
# 레퍼런스 015 · 제미나이 노트북 서식 — 2026-12-25 (사용자 요청: design.duonhub.kr/notebooklm.html 을 기본으로 그 이상 → 교안으로도)
# 짝: 복사해 쓰는 판은 자료실의 taestep/library/files/gemini-notebook-formats.html (서식 문구의 원본은 그 파일).
# 바탕 자료의 구성(요약 서식 + 그림 프롬프트)만 견주었고, 서식 이름 · 문구 · 예시는 모두 새로 썼다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
# 2026-12-25 교안에 직접 고친 내용(6장 추가 · 5 · 7 · 13장 문구 · 노트)을 이 생성기에도 옮겼다 — 그 시점의 교안과 똑같이 나오는 것을 대조함(수정 시각 제외).
from lib import *

def code(D, p, x, y, w, h, txt, fs=24, lh=1.4, **kw):
    """lib 의 code 와 같되 줄 간격을 바꿀 수 있다"""
    return D.T(p, x, y, w, h, txt, fs=fs, color=INK, weight=600, font="mono", fill=PALE, radius=10, pad=14, lh=lh, **kw)

D = Deck("015", "레퍼런스 015 · 제미나이 노트북 서식 — 한 문단 대신 일곱 칸 지시문",
         "구글 제미나이 노트북(구 NotebookLM)에 붙여 넣는 서식 33 · 기능별 8 · 그림 조합 192 · 검증 6", "레퍼런스 015 · 제미나이 노트북 서식")
T, S, L = D.T, D.S, D.L
GRY2 = "#D5DCE8"
PAGE = "https://llxodmll-beep.github.io/test901227/taestep/library/files/gemini-notebook-formats.html"
SRCNOTE = ("[확인 범위] 이름 변경(NotebookLM → Gemini Notebook, 2026. 7. 16.) · 채팅 맞춤 설정 목표 칸 10,000자(2025. 12. 4. 발표로 보도) · 인포그래픽 기본 모양 10종과 슬라이드 PPTX 내보내기(2026. 3. 20.)는 "
           "Google 블로그 · Workspace Updates 의 검색 요약으로 확인(원문 전체 미열람). 스튜디오 메뉴의 한글 이름 · 요금제별 범위는 화면에서 확인 필요. "
           "서식 문구는 이 교안과 자료실 판에서 새로 쓴 것(우리 판단)이고, 33종을 가상 소스로 다른 AI 모델에 돌려 보고 다듬었다(2026. 12. 25.). 실제 제미나이 노트북에 넣어 결과를 견주어 보지는 않았다.\n"
           "[바탕 자료] 디자인스킨 허브 「제미나이 노트북 서식」(design.duonhub.kr/notebooklm.html — 요약 15종 · 그림 20종). 구성만 견주었고 문구는 옮겨 오지 않음.\n"
           "[복사해 쓰는 판] TAESTEP 자료실 → 「제미나이 노트북 서식 실무판」.")


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 015 · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1700, 250, "한 문단 서식 대신<br>일곱 칸 지시문", fs=96, color=WHITE, weight=900, lh=1.16, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 490, 1600, 100, "구글 제미나이 노트북(구 NotebookLM)에 붙여 넣는 서식 —<br>보고 · 강의 · 공유 자료를 소스에 있는 내용만으로 만들게 하는 법", fs=32, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    nums = [("33", "요약 · 슬라이드 서식"), ("8", "기능별 지시문"), ("192", "그림 프롬프트 조합"), ("6", "검증 프롬프트")]
    for k, (v, t) in enumerate(nums):
        x = 110 + k * 400
        els += [S(p, x, 690, 370, 190, "#13264A", radius=16, stroke="#2B4370", sw=2, anim="rise", dur=0.6, delay=0.8 + k * 0.12),
                T(p, x + 32, 708, 320, 100, "<span data-count=\"%s\">%s</span>" % (v, v), fs=84, color=WHITE if k else "#FFB37A", weight=900, lh=1.1, anim="fade", delay=0.95 + k * 0.12),
                T(p, x + 32, 818, 320, 40, t, fs=26, color="#C9D3E3", weight=600, anim="fade", delay=1.0 + k * 0.12)]
    els.append(T(p, 110, 960, 1400, 40, "인천소방학교 지휘역량강화센터 · 교안 · 보고 자료 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(),
        "[표지] 숫자 네 개 = 자료실 판에 담긴 것(서식 33 · 기능별 8 · 그림 조합 24 × 8 = 192 · 검증 6).\n[이 교안] 사용자 요청(2026-12-25): 디자인스킨 허브의 「제미나이 노트북 서식」을 기본으로 그 이상. 복사는 자료실 판에서, 이 교안은 원리와 고르는 법을 설명한다.\n" + SRCNOTE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약") + [D.H1(p, "말투를 시키지 말고, 받을 결과물을 칸으로 정합니다")]
    items = [("1", "일곱 칸으로 시킨다", "역할 · 상황 · 구성 · 문체 ·<br>근거 규칙 · 출력 형식 · 자체 점검.<br><b>누가 보고, 몇 장이고,<br>어떤 모양으로 받을지</b>를 적는다."),
             ("2", "지어내지 못하게 막는다", "<b>소스에 없는 숫자 · 날짜 · 법령은<br>만들지 않는다.</b><br>없으면 「확인 필요」,<br>소스끼리 다르면 「충돌」."),
             ("3", "받은 뒤 한 번 더 건다", "같은 채팅창에<br><b>숫자 대조 · 출처 없는 문장 찾기</b>를<br>붙여 넣는다.<br>보고 자료는 여기까지가 한 벌.")]
    for k, (no, t, d) in enumerate(items):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 600, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 290, 120, 130, no, fs=110, color=ORG if k == 0 else NAVY, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 450, 470, 60, t, fs=38, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 540, 480, 280, d, fs=28, color=INK, weight=500, lh=1.6, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "노트북은 올린 소스만 봅니다 — 그 장점을 지시문이 지켜 줘야 합니다", 4)
    return D.slide("summary", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 카드, 4 결론 띠.\n[말할 내용] 유명 발표자 말투를 흉내 내게 하는 서식은 재미는 있지만 업무 결과물이 되지 않는다. 우리가 필요한 것은 보고서 · 교안 · 공지 · 회의록이다.\n[구분] 세 가지 원칙은 우리 판단(사용자 작업 지침의 「정확성 우선 · 독자별 작성 기준」을 지시문으로 옮긴 것).\n" + SRCNOTE)


@D.add
def why(n, N):
    p = "wy"; els = D.chrome(n, N, "왜 일곱 칸인가") + [D.H1(p, "한 문단 서식은 가장 중요한 네 가지를 비워 둡니다")]
    els += [T(p, 110, 232, 800, 40, "한 문단 서식(예시)", fs=26, color=MUT, weight=800, step=1, anim="fade"),
            D.code(p, 110, 280, 800, 170, "당신은 발표 전문가입니다. 복잡한 내용을<br>핵심만 간결하고 임팩트 있게 요약하세요.", fs=28, step=1, anim="rise", dur=0.5)]
    miss = [("누가 보나", "말투 · 깊이가 정해지지 않음"), ("얼마나", "장 수 · 시간 · 쪽수가 없음"), ("소스에 없으면", "그럴듯한 말로 채움"), ("어떤 모양으로", "받을 때마다 형식이 다름")]
    for i, (a, b) in enumerate(miss):
        y = 478 + i * 96
        els += [T(p, 110, y, 250, 76, a, fs=28, color=WHITE, weight=800, align="center", valign="middle", fill=MUT, radius=12, pad=0, lh=1.0, step=2, anim="left", dur=0.5, delay=i * 0.1),
                T(p, 384, y, 530, 76, b, fs=28, color=INK, weight=600, valign="middle", lh=1.3, step=2, anim="fade", delay=0.15 + i * 0.1)]
    els += [T(p, 1010, 232, 800, 40, "일곱 칸 지시문", fs=26, color=ORG, weight=800, step=3, anim="fade"),
            D.card(p, 1010, 280, 800, 578, stroke=NAVY, sw=3, step=3, anim="rise", dur=0.5)]
    seven = [("역할", "보고서를 쓰는 기획 담당자"), ("상황", "주제 · 볼 사람 · 목적 · 분량"), ("구성", "1. 요지 2. 근거 3. 현황 …"), ("문체", "결론 먼저, 개조식"),
             ("근거 규칙", "소스에 없으면 「확인 필요」"), ("출력 형식", "소제목 + 개조식, 비교는 표"), ("자체 점검", "분량 · 숫자 · 용어 확인")]
    for i, (a, b) in enumerate(seven):
        y = 300 + i * 78
        hot = i in (1, 4, 5)
        els += [D.tag(p, 1040, y + 12, 190, a, fill=ORG if hot else NAVY, step=3, anim="fade", delay=0.15 + i * 0.06),
                T(p, 1254, y, 540, 64, b, fs=27, color=INK, weight=700 if hot else 500, valign="middle", lh=1.2, step=3, anim="fade", delay=0.2 + i * 0.06)]
    els += D.band(p, "비워 둔 칸은 AI 가 채웁니다 — 주황 세 칸이 빠진 네 가지를 메웁니다", 4)
    return D.slide("why", els, D.light_bg(n),
        "[클릭] 1 한 문단 서식, 2 빠진 네 가지, 3 일곱 칸, 4 결론 띠.\n[말할 내용] 왼쪽 예시는 설명을 위해 이 교안에서 직접 쓴 것이다(바탕 자료의 문구를 옮긴 것이 아님). 바탕 자료의 서식은 한 문단 200자 안팎이고 말투 · 구조를 정해 준다. 빠진 것은 독자 · 분량 · 근거 처리 · 출력 모양이다.\n"
        "[구분] 「빠진 네 가지」는 우리 판단.\n" + SRCNOTE)


@D.add
def anatomy(n, N):
    p = "an"; els = D.chrome(n, N, "지시문의 구조") + [D.H1(p, "일곱 칸을 위에서부터 채우면 지시문이 됩니다")]
    rows = [("역할", "누구로서 쓰는가", "너는 공공기관에서 기관장 보고서를 쓰는 기획 담당자다", 1),
            ("상황", "주제 · 볼 사람 · 목적 · 분량", "주제: ○○ / 볼 사람: 기관장 / 목적: 결정 요청 / A4 한 장", 1),
            ("구성", "순서를 번호로", "1. 보고 요지 2. 배경 · 근거 3. 현황 4. 계획 5. 요청 사항", 2),
            ("문체", "볼 사람에 맞춘 말투", "결론과 요청을 맨 앞에. 개조식(~함, ~임). 판단에 필요한 숫자만", 2),
            ("근거 규칙", "지어내지 못하게", "소스에 없는 숫자 · 날짜 · 법령은 만들지 않는다. 없으면 「확인 필요」", 3),
            ("출력 형식", "받을 모양", "제목 → 소제목 → 개조식 본문. 숫자 비교는 표로", 3),
            ("자체 점검", "내보내기 전 확인", "분량 · 숫자 · 용어 · 되풀이를 확인하고 고친 뒤 출력", 3)]
    for i, (a, b, c, st) in enumerate(rows):
        y = 236 + i * 92
        els += [T(p, 110, y + 8, 220, 64, a, fs=28, color=WHITE, weight=800, align="center", valign="middle", fill=ORG if i == 4 else NAVY, radius=12, pad=0, lh=1.0, anim="rise", dur=0.5, delay=i * 0.06),
                T(p, 354, y, 420, 80, b, fs=28, color=NAVY, weight=700, valign="middle", lh=1.3, step=st, anim="fade", delay=0.05),
                D.code(p, 790, y + 6, 1020, 68, c, fs=24, valign="middle", step=st, anim="wipe", dur=0.5, delay=0.1)]
    els += D.band(p, "상황 칸만 바꾸면 같은 서식을 어떤 주제에도 다시 씁니다", 4)
    return D.slide("anatomy", els, D.light_bg(n),
        "[클릭] 처음 = 칸 이름, 1 역할 · 상황, 2 구성 · 문체, 3 근거 규칙 · 출력 형식 · 자체 점검, 4 결론 띠.\n[말할 내용] 자료실 판은 「내 상황 넣기」에 주제 · 볼 사람 · 목적 · 시간 · 장 수를 한 번 적으면 33종 모두에 채워진다.\n[구분] 칸 구성은 우리 판단(역할 · 맥락 · 형식 · 제약을 나눠 쓰는 일반적인 프롬프트 작성법을 업무용으로 정리).\n" + SRCNOTE)


@D.add
def rules(n, N):
    p = "ru"; els = D.chrome(n, N, "근거 규칙") + [D.H1(p, "네 줄이 그럴듯한 거짓말을 막습니다")]
    rows = [("올린 소스에 있는 내용만 쓴다.<br>소스에 없는 숫자 · 날짜 · 법령 · 담당자는 만들지 않는다.", "일반 상식으로 빈 곳을 채우는 것"),
            ("숫자 · 날짜 · 조문 · 기관 이름은 소스 표기 그대로,<br>출처는 서식마다 정한 자리에 적는다.", "반올림 · 이름 바꿔 쓰기 · 출처 모를 숫자"),
            ("확인되지 않으면 「확인 필요」,<br>소스끼리 다르면 둘 다 적고 「충돌」.", "연도 · 금액이 다른 문서를 한쪽으로 뭉개는 것"),
            ("사실 / 추정 / 의견을 구분해서 쓴다.", "검토 의견이 확정된 사실처럼 보고되는 것")]
    els += [T(p, 110, 228, 1000, 40, "지시문에 붙는 문장", fs=26, color=MUT, weight=800), T(p, 1160, 228, 650, 40, "막는 것", fs=26, color=MUT, weight=800)]
    for i, (a, b) in enumerate(rows):
        y = 276 + i * 150
        els += [D.code(p, 110, y, 1000, 126, a, fs=26, valign="middle", step=i + 1, anim="rise", dur=0.5),
                L(p, 1118, y + 62, 34, 2, stroke=ORG, sw=4, step=i + 1, anim="wipe", dur=0.4, delay=0.2),
                T(p, 1160, y, 650, 126, b, fs=28, color=NAVY, weight=700, valign="middle", lh=1.35, step=i + 1, anim="fade", delay=0.3)]
    els += D.band(p, "결재 문서의 숫자는 「그대로 옮겨라 · 없으면 비워라」 두 마디로 지킵니다", 5)
    return D.slide("rules", els, D.light_bg(n),
        "[클릭] 1~4 규칙 한 줄씩, 5 결론 띠.\n[말할 내용] 자료실 판은 [근거 규칙 붙이기]가 기본으로 켜져 있다. 이 네 줄이 뼈대이고, 실제로 돌려 본 뒤 다음 장의 규칙을 더했다.\n[출처 자리] 결재 문서 = 맨 아래 「※ 근거」 / 슬라이드 = 장마다 「근거」 줄 / 표 = 정해진 칸 / 공지 · 공문 · 대본처럼 그대로 보내거나 읽는 글 = 본문 밖 「※ 근거(쓸 때 지움)」.\n[주의] 규칙을 붙여도 틀릴 수 있다. 그래서 뒤의 검증 프롬프트(숫자 대조)를 한 번 더 건다.\n[구분] 규칙 문장과 「막는 것」은 우리 판단.\n" + SRCNOTE)


# 2026-12-25 서식 33종을 실제로 돌려 본 뒤 넣은 장(6장). 그전에 만든 장들의 요소 번호 · 배경 순서가 바뀌지 않게
# 번호는 「근거 규칙」 장과 같은 자리(085~)를 쓰고, 배경은 넣기 전 순서를 따른다(지금 올라가 있는 교안과 같게).
_light_bg = D.light_bg
D.light_bg = lambda n: _light_bg(5 if n == 6 else (n - 1 if n > 6 else n))

@D.add
def tested(n, N):
    keep = D.cnt; D.cnt = 84
    p = "rt"; els = D.chrome(n, N, "돌려 보고 더한 규칙") + [D.H1(p, "실제로 돌려 보니 네 줄로는 모자랐습니다")]
    rows = [("합계 · 비율 · 차액 · 날짜 계산처럼<br>소스에 없는 숫자를 계산해 넣지 않는다.", "「수료율 90%」처럼 소스에 없는 계산값"),
            ("[구성]에 적은 것만 쓴다.<br>머리 단락 · 안내 묶음 · 표기 설명을 보태지 않는다.", "맨 위에 끼어든 「결론 및 요청」 · 일정 안내"),
            ("[사실] · [의견] 꼬리표를 문장마다 달지 않는다.<br>누구 의견인지 문장으로 적는다.", "문장마다 붙은 꼬리표와 출처 표시"),
            ("「확인 필요」는 본문에 되풀이하지 않고<br>맨 아래에 3개 이내로 한 번 적는다.", "본문에 5~10번 흩어진 「확인 필요」")]
    els += [T(p, 110, 228, 1000, 40, "돌려 본 뒤 더한 문장", fs=26, color=MUT, weight=800), T(p, 1160, 228, 650, 40, "고치기 전에 나온 것", fs=26, color=MUT, weight=800)]
    for i, (a, b) in enumerate(rows):
        y = 276 + i * 150
        els += [D.code(p, 110, y, 1000, 126, a, fs=26, valign="middle", step=i + 1, anim="rise", dur=0.5),
                L(p, 1118, y + 62, 34, 2, stroke=ORG, sw=4, step=i + 1, anim="wipe", dur=0.4, delay=0.2),
                T(p, 1160, y, 650, 126, b, fs=28, color=NAVY, weight=700, valign="middle", lh=1.35, step=i + 1, anim="fade", delay=0.3)]
    els += D.band(p, "33종을 가상 소스로 돌려 보고 더한 규칙입니다 — 실제 노트북에서는 써 보며 더 다듬습니다", 5)
    D.cnt = keep
    return D.slide("tested", els, D.light_bg(n),
        "[클릭] 1~4 규칙 한 줄씩, 5 결론 띠.\n[말할 내용] 2026. 12. 25. 자료실 판의 서식 33종을 가상 소스(운영계획 · 운영 결과 · 검토 자료 · 회의 기록 · 교재 발췌 · 교육 안내 초안)에 실제로 돌려 보고 고쳤다. 고치기 전에는 공지 · 공문 · 대담 대사 안에까지 출처 표시가 붙고, 강의용 서식 맨 위에 일정 안내가 끼어들고, 소스에 없는 계산값이 나왔다.\n"
        "[서식별로 더한 것] 대외 공문 = 내부 사정(예산 잔액 · 만족도)을 넣지 않고 기한 · 붙임은 소스에 없으면 빈칸 / 회의록 = 회의 기록만, 「발언자: 내용 (의견 · 제안 · 지시)」 / 대조표 = 같은 것을 가리키는 값이 다를 때만 「불일치」 / 체크리스트 = 그 자리에서 확인하는 행동만.\n"
        "[시험 범위] 제미나이 노트북이 아닌 다른 AI 모델 두 개(작은 것 · 중간 것)로 돌렸다. 고친 뒤 시험은 서식마다 1~2회, 소스는 가상 문서 한 묶음. 실제 노트북에서는 결과가 다를 수 있다.\n"
        "[구분] 돌려 본 결과는 사실(우리 시험), 규칙 문장과 판단은 우리 것.\n" + SRCNOTE)


@D.add
def audience(n, N):
    p = "au"; els = D.chrome(n, N, "볼 사람별 문체") + [D.H1(p, "같은 소스도 볼 사람이 바뀌면 문체 칸이 바뀝니다")]
    cs = [("기관장 · 상급자", "보고 · 결재", "결론과 요청 사항을 맨 앞에.<br>개조식(~함, ~임).<br>판단에 필요한 숫자와 근거만.", "한 장 업무보고<br>검토보고(안 비교)"),
          ("교육생 · 참가자", "안내 · 교육", "쉬운 말, 친절한 존댓말.<br>용어는 처음에 한 줄로 풀이.<br>안내는 언제 · 어디서부터.", "교안 뼈대<br>쉬운 말 설명"),
          ("동료 · 실무자", "공유 · 협업", "일정 · 담당자 · 할 일 · 마감을<br>빠짐없이.<br>읽고 바로 실행할 수 있게.", "직원 공유 회의록<br>실습 진행 카드"),
          ("외부 기관 · 민원인", "대외", "격식 있는 문체.<br>사실과 근거를 정확히.<br>오해할 표현 · 개인정보 금지.", "대외 공문 요지<br>정책 제안서")]
    for k, (a, b, c, d) in enumerate(cs):
        x = 110 + k * 432
        els += [D.card(p, x, 250, 404, 600, step=k + 1, anim="rise", dur=0.55),
                S(p, x, 250, 404, 10, ORG if k == 0 else NAVY, shape="rect", radius=0, step=k + 1, anim="wipe", dur=0.5, delay=0.1),
                T(p, x + 32, 296, 350, 50, a, fs=34, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 32, 352, 350, 40, b, fs=26, color=ORG if k == 0 else MUT, weight=700, step=k + 1, anim="fade", delay=0.2),
                S(p, x + 32, 412, 340, 2, LINE, shape="rect", radius=0, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 32, 440, 350, 170, c, fs=27, color=INK, weight=500, lh=1.65, step=k + 1, anim="fade", delay=0.25),
                T(p, x + 32, 650, 350, 40, "잘 맞는 서식", fs=24, color=MUT, weight=700, step=k + 1, anim="fade", delay=0.3),
                T(p, x + 32, 696, 340, 124, d, fs=28, color=NAVY, weight=800, valign="middle", fill=PALE, radius=12, pad=16, lh=1.5, step=k + 1, anim="fade", delay=0.35)]
    els += D.band(p, "볼 사람을 고르지 않으면 누구에게도 맞지 않는 글이 나옵니다", 5)
    return D.slide("audience", els, D.light_bg(n),
        "[클릭] 1~4 볼 사람 한 칸씩, 5 결론 띠.\n[말할 내용] 자료실 판의 「볼 사람」 칸에서 고르면 문체 칸이 이 문장으로 바뀐다. 「직접 적기」도 있다(예: 신임 소방사 30명, 드론을 처음 다룸).\n"
        "[구분] 네 갈래와 문장은 사용자 작업 지침의 「독자별 작성 기준」을 옮긴 것. 공지 · 기사 · 대본처럼 말투가 서식에 이미 정해진 것은 볼 사람 문체를 겹치지 않는다.\n" + SRCNOTE)


FMT = [
 ("보고", "결재권자가 첫 줄에서 결론을 봅니다", "보고 서식은 「요청 사항」 칸이 빠지지 않게 짰습니다", [
  ("한 장 업무보고", "결론 · 요청이 첫 줄에 보이는 A4 한 장", "요지 → 배경 · 근거 → 현황 → 계획 → 요청 사항 → 향후 계획"),
  ("검토보고(안 비교)", "여러 안을 같은 잣대로 견주고 추천", "검토 배경 → 비교 기준 → 안별 비교표 → 추천안 → 추가 확인"),
  ("회의 결과보고", "안건별 논의 · 결정 · 후속조치", "회의 개요 → 안건별 세 칸 → 지시 · 당부 → 향후 계획"),
  ("추진계획(안)", "근거에서 향후계획까지 한 흐름", "근거 → 필요성 → 목표 → 현황 → 계획 → 안전 · 예산 → 기대효과"),
  ("발표 시나리오", "받아서 바로 읽는 발표 멘트", "핵심 메시지 → 지금 여건 → 남은 과제 → 요청하는 결정"),
  ("예상 질의 · 답변", "참석자 관점의 어려운 질문 10개", "참석자별 관점 → 질문 → 답변 → 근거 → 준비할 자료"),
  ("정책 제안서", "격식 있는 제안 구조", "개요 → 현황 분석 → 문제점 → 시사점 → 제언 → 기대효과")]),
 ("강의", "강의 서식은 시간과 행동으로 끝납니다", "교안 뼈대로 틀을 잡고, 나머지 일곱 가지로 살을 붙입니다", [
  ("교안 뼈대", "학습목표 · 시간 배분 · 장별 내용", "학습목표 3 → 시간 배분표 → 첫 질문 → 구역별 장 → 확인 → 정리"),
  ("첫 질문 오프닝", "강의 첫 3분, 질문 하나로 시작", "한 장면 → 질문 → 짝 토의 30초 → 학습목표로 잇는 말"),
  ("사례로 가르치기", "판단 지점에서 멈추는 사례 수업", "상황 → 판단 지점 → 실제 조치 → 결과 → 교훈"),
  ("확인 문제", "객관식 · OX · 한 줄 답과 해설", "목표별 문항 배분 → 문제 → 정답 · 해설 → 근거 소스"),
  ("실습 진행 카드", "조 편성 · 순서 · 시간 · 안전", "목표 → 준비물 → 조 · 역할 → 순서표 → 중지 기준 → 확인"),
  ("쉬운 말 설명", "처음 듣는 사람 눈높이", "한 문장 요약 → 비유 → 예시 2 → 헷갈리는 점 → 세 가지"),
  ("강사 노트", "장마다 멘트 · 예상 질문 · 시간", "[시간] → 멘트 → 강조 → 예상 질문 → 넘어가는 말"),
  ("유인물 한 장", "핵심 정리 + 빈칸 채우기", "학습목표 → 핵심 개념 5 → 빈칸 5문항 → 체크리스트")]),
 ("공유", "공유 서식은 받는 사람이 할 일을 남깁니다", "공지 · 기사 · 공문은 말투가 서식에 정해져 있습니다", [
  ("단톡방 공지", "대상 · 일정 · 장소 · 할 일이 바로", "한 줄 요지 → 대상 → 일시 · 장소 → 준비물 → 요청과 기한"),
  ("직원 공유 회의록", "무엇이 정해졌고 누가 하는지", "세 줄 요약 → 안건별 세 칸 → 실행 과제 표 → 남은 쟁점"),
  ("카드뉴스", "6~8컷, 컷마다 문구와 그림 지시", "표지 → 왜 중요한가 → 핵심 3컷 → 행동 요령 → 마무리"),
  ("신문 1면", "가장 중요한 사실부터", "제목 → 첫 문장(누가 · 언제 · 무엇을) → 숫자 상자 → 배경"),
  ("소식지 꼭지", "사람과 현장이 보이는 짧은 기사", "장면 → 무슨 일 → 반응(소스에 있을 때만) → 의미 → 다음"),
  ("대외 공문 요지", "격식 있는 협조 요청 · 회신", "제목 → 관련 근거 → 요지 → 요청 사항 → 기한 · 붙임")]),
 ("분석", "분석 서식은 결재 전에 약한 곳을 찾습니다", "「반대 심문」과 「소스 대조표」는 내보내기 전에 한 번씩 돌립니다", [
  ("논리 나무", "문제 → 원인 → 대책, 겹치지 않게", "문제 한 문장 → 원인 3~4갈래 → 근거 → 대책 → 먼저 할 것"),
  ("반대 심문", "약점 · 반론 · 보완할 점", "약한 주장 3 → 근거 빠진 숫자 → 앞뒤 안 맞는 곳 → 반론"),
  ("타임라인", "지난 일과 앞으로의 일정", "날짜 / 내용 / 주체 / 완료 · 진행 · 예정 · 검토 / 근거"),
  ("용어 사전", "용어 · 약어를 쉬운 말로", "용어 → 한 줄 풀이 → 쓰인 곳 → 비슷한 말과 차이"),
  ("사후 검토", "계획과 실제를 견주고 다음 조치", "계획 → 실제 → 잘된 점 → 고칠 점 → 다음 조치"),
  ("소스 대조표", "문서끼리 숫자 · 날짜가 맞는지", "항목 → 소스별 값 → 어긋난 곳 → 어느 쪽이 최신인지")]),
 ("표현", "표현 서식은 같은 내용의 그릇만 바꿉니다", "내용은 소스 그대로, 담는 모양만 고릅니다", [
  ("한 문장 · 세 낱말", "가장 중요한 것 하나만", "전체를 한 문장 → 세 낱말 → 낱말마다 한 장"),
  ("네 칸 정리", "개념 · 숫자 · 연결 · 남은 과제", "핵심 개념 / 근거 숫자 / 연결되는 것 / 남은 과제"),
  ("세 막 이야기", "장면 → 깨달음 → 행동", "1막 장면 → 2막 예상과 달랐던 것 → 3막 오늘 할 한 가지"),
  ("대담 대본", "진행자와 전문가의 문답", "여는 말 → 질문 5~7 → 중간 정리 → 가져갈 한 가지"),
  ("영상 콘티", "컷마다 화면 · 내레이션 · 자막", "첫 3초 → 문제 제기 → 핵심 3컷 → 행동 요령 → 마지막"),
  ("체크리스트", "읽지 않고 따라 하는 점검표", "시작 전 → 진행 중 → 끝난 뒤 → 이상이 있을 때")]),
]

def fmt_slide(gi):
    g, title, band, rows = FMT[gi]
    def f(n, N):
        p = "f%d" % gi; els = D.chrome(n, N, "서식 도감 %d / 5 — %s %d종" % (gi + 1, g, len(rows))) + [D.H1(p, title)]
        rh = 82 if len(rows) >= 8 else (92 if len(rows) == 7 else 104)
        for i, (a, b, c) in enumerate(rows):
            y = 232 + i * rh; h = rh - 12
            els += [T(p, 110, y, 340, h, a, fs=28, color=INK, weight=800, align="center", valign="middle", fill=GRY2, radius=14, pad=0, lh=1.15, anim="rise", dur=0.5, delay=i * 0.06),
                    T(p, 474, y, 500, h, b, fs=26, color=NAVY, weight=700, valign="middle", lh=1.3, step=1, anim="fade", delay=i * 0.06),
                    S(p, 990, y, 820, h, WHITE, radius=12, stroke=LINE, sw=2, step=2, anim="wipe", dur=0.5, delay=i * 0.06),
                    S(p, 990, y, 8, h, ORG, shape="rect", radius=0, step=2, anim="fade", delay=i * 0.06),
                    T(p, 1016, y, 784, h, c, fs=24, color=INK, weight=600, valign="middle", lh=1.3, step=2, anim="fade", delay=0.2 + i * 0.06)]
        els += D.band(p, band, 3)
        return D.slide("fmt%d" % (gi + 1), els, D.light_bg(n),
            "[클릭] 처음 = 서식 이름, 1 = 한 줄 설명, 2 = 구성(지시문의 [구성] 칸), 3 = 결론 띠.\n[말할 내용] 오른쪽 구성은 줄인 것이다. 전체 지시문(역할 · 근거 규칙 · 출력 형식 포함)은 자료실 판에서 [복사].\n"
            "[구분] 서식 이름 · 구성은 이 교안에서 새로 쓴 것(우리 판단). 보고 · 회의록 서식의 순서와 「미정 · 확인 필요」 표시는 사용자 작업 지침을 따름.\n" + SRCNOTE, **({"section": "서식 도감"} if gi == 0 else {}))
    return f
for _i in range(5): D.add(fmt_slide(_i))


@D.add
def sample(n, N):
    p = "ex"; els = D.chrome(n, N, "완성된 지시문 — 한 장 업무보고") + [D.H1(p, "복사하면 이런 지시문이 채팅창에 들어갑니다")]
    left = ("<b>[역할]</b><br>너는 공공기관에서 기관장 보고서를 쓰는<br>기획 담당자다.<br><br>"
            "<b>[상황]</b><br>- 주제: (내가 적은 주제)<br>- 볼 사람: 기관장 · 상급자<br>- 목적: 결정 요청<br>- 분량: A4 한 장<br><br>"
            "<b>[구성]</b><br>1. 보고 요지(2줄)　2. 추진 배경 · 근거<br>3. 현황(숫자, 비교는 표)　4. 쟁점 · 추진 내용<br>5. 요청 사항　6. 향후 계획")
    right = ("<b>[문체]</b><br>결론과 요청 사항을 맨 앞에. 개조식.<br><br>"
             "<b>[근거 규칙]</b><br>- 소스에 있는 내용만. 없는 숫자 · 날짜 ·<br>　법령 · 담당자는 만들지 않는다.<br>- 표기 그대로 + 근거는 맨 아래에 모음.<br>- 계산값 금지. 「확인 필요」는 맨 아래에.<br><br>"
             "<b>[출력 형식]</b><br>제목 → 소제목 → 개조식. 비교는 표.<br><br>"
             "<b>[자체 점검]</b><br>분량 · 숫자 · 용어 · 되풀이 확인 뒤 출력.")
    els += [code(D, p, 110, 232, 840, 640, left, fs=25, lh=1.42, step=1, anim="rise", dur=0.5),
            code(D, p, 970, 232, 840, 640, right, fs=25, lh=1.42, step=2, anim="rise", dur=0.5)]
    els += D.band(p, "붙여 넣고 한 줄만 더 — 「올린 소스를 위 지침대로 정리해 줘」", 3)
    return D.slide("sample", els, D.light_bg(n),
        "[클릭] 1 앞의 세 칸, 2 뒤의 네 칸, 3 결론 띠.\n[말할 내용] 화면은 줄여 적은 것이다(전체 약 730자). 맞춤 설정 목표 칸의 한도 10,000자(검색 요약 — 화면에서 확인 필요) 안에 충분히 들어간다.\n"
        "[넣는 곳] 채팅창 설정(맞춤 설정)의 목표 칸에 넣으면 그 노트북의 모든 답에 적용되고, 채팅창에 넣으면 그 한 번만 적용된다.\n" + SRCNOTE)


@D.add
def studio(n, N):
    p = "st"; els = D.chrome(n, N, "기능별 지시문 8종") + [D.H1(p, "스튜디오 칸에는 짧게, 모양과 내용을 함께 적습니다")]
    rows = [("슬라이드 자료", "[모양] 흰 배경 · 남색 · 회색 + [내용] 누구에게 · 몇 장 · 몇 분"),
            ("인포그래픽", "맨 위 결론 한 문장, 가운데 큰 숫자 하나, 아래 근거 3개"),
            ("음성 개요", "듣는 사람 · 집중할 것 · 건너뛸 것 · 끝에 기억할 세 가지"),
            ("동영상 개요", "질문 → 핵심 3 → 해야 할 일. 한 화면에 글 3줄 이내"),
            ("마인드맵", "큰 가지 4~6개, 8자 이내 명사, 가지마다 근거 소스"),
            ("플래시카드 · 퀴즈", "외울 것과 이해할 것을 반반, 문항마다 해설 · 근거"),
            ("보고서", "요지 → 근거 → 현황 → 계획 → 요청. 개조식, 비교는 표"),
            ("채팅 기본값", "근거 규칙 네 줄 + 결론 먼저 + 용어 풀이 — 늘 켜 둔다")]
    for i, (a, b) in enumerate(rows):
        col, r = i % 2, i // 2; x = 110 + col * 860; y = 236 + r * 160; st = r + 1
        els += [D.card(p, x, y, 840, 140, step=st, anim="rise", dur=0.5, delay=col * 0.1),
                S(p, x, y, 10, 140, ORG if i == 7 else NAVY, shape="rect", radius=0, step=st, anim="fade", delay=col * 0.1),
                T(p, x + 36, y + 14, 780, 46, a, fs=30, color=NAVY, weight=800, lh=1.2, step=st, anim="fade", delay=0.1 + col * 0.1),
                T(p, x + 36, y + 64, 790, 70, b, fs=25, color=INK, weight=500, lh=1.35, step=st, anim="fade", delay=0.15 + col * 0.1)]
    els += D.band(p, "「채팅 기본값」을 먼저 넣어 두면 나머지 일곱 가지의 사고가 줄어듭니다", 5)
    return D.slide("studio", els, D.light_bg(n),
        "[클릭] 1~4 두 칸씩, 5 결론 띠.\n[말할 내용] 스튜디오에서 만들 것을 고르면 나오는 [맞춤 설정] 칸에 넣는 짧은 지시문이다. 슬라이드 자료는 「모양 지시 + 내용 지시」를 함께 쓰는 것이 Google 블로그의 예시 방식(검색 요약).\n"
        "[확인 필요] 메뉴의 한글 이름 · 요금제별 제공 범위는 화면에서 확인. 인포그래픽은 기본 모양 10종을 고를 수 있게 됐다(2026. 3. 20. Workspace Updates, 검색 요약).\n" + SRCNOTE, section="기능 · 그림")


@D.add
def combo(n, N):
    p = "cb"; els = D.chrome(n, N, "그림 프롬프트 조합") + [D.H1(p, "화풍과 배치를 따로 골라 192가지로 조립합니다")]
    cols = [("화풍 24", ["업무용 깔끔", "공공 브리핑", "아이소메트릭", "관제 화면"], 3),
            ("배치 8", ["한 장 요약", "절차 단계", "비교 2단", "배치 · 동선"], 3),
            ("비율 4", ["가로 16:9", "세로 9:16", "A4 세로", "정사각"], 0),
            ("글자 처리 3", ["글자 없이", "제목만 한글", "짧은 이름표"], 0)]
    for k, (h, opts, pick) in enumerate(cols):
        x = 110 + k * 432; st = min(k + 1, 3)
        els.append(T(p, x, 232, 404, 40, h, fs=26, color=MUT, weight=800, step=st, anim="fade"))
        for j, o in enumerate(opts):
            on = j == pick
            els.append(T(p, x, 280 + j * 66, 404, 54, o, fs=26, color=WHITE if on else INK, weight=800 if on else 600, align="center", valign="middle",
                         fill=ORG if on else GRY2, radius=27, pad=0, lh=1.0, step=st, anim="rise", dur=0.45, delay=j * 0.06))
    els.append(code(D, p, 110, 560, 1700, 310,
        "Infographic about \"(주제)\".<br>Layout: top-down site layout with labeled zones, movement arrows and a legend.<br>"
        "Style: dark operations dashboard style, charcoal background, thin light lines, one orange accent, crisp with no glow.<br>"
        "Aspect ratio: 16:9 landscape.<br>Text: No text, no numbers, no logos. Leave clean empty areas where text will be added later.<br>"
        "One clear focal point, generous margins, no watermark, no logos.", fs=25, lh=1.5, step=4, anim="rise", dur=0.5))
    els += D.band(p, "글자는 비워서 받고 나중에 얹습니다 — 그림 속 글자 · 숫자는 틀릴 수 있습니다", 5)
    return D.slide("combo", els, D.light_bg(n),
        "[클릭] 1 화풍, 2 배치, 3 비율 · 글자 처리, 4 조립된 영문 프롬프트, 5 결론 띠.\n[말할 내용] 주황 = 고른 것(관제 화면 × 배치 · 동선 × 16:9 × 글자 없이). 자료실 판에서 누르면 국문 · 영문이 바로 조립된다. 색도 바꿀 수 있다(남색 · 회색 / 먹색 + 주황 / 흑백).\n"
        "[주의] 정확해야 하는 장면(응급처치 손 위치, 계급장 · 복장 · 차량 표기, 장비 조작 순서)은 생성 그림으로 만들지 않는다. 소방 복장 · 차량은 「소방 레퍼런스」 교안이 기준.\n"
        "[구분] 화풍 · 배치 이름과 문구는 새로 쓴 것. 이 프롬프트로 실제 그림을 만들어 보지는 않았다.\n" + SRCNOTE)


STY = [("업무용 깔끔", ["#FFFFFF", "#1F3A5F", "#8A94A3", "#E3A23B"]), ("공공 브리핑", ["#F4F6F8", "#0B4F8A", "#5B6B7B", "#C8D3DD"]), ("스위스 타이포", ["#F2F0EB", "#111111", "#D62B1F", "#BDBDBD"]),
       ("라인 아이콘", ["#FFFFFF", "#222222", "#7A7A7A", "#2F6FED"]), ("플랫 일러스트", ["#FAFAF7", "#2E5E8C", "#E9A23B", "#3E3E3E"]), ("아이소메트릭", ["#EEF1F4", "#3B6EA5", "#F0863A", "#2B2F36"]),
       ("설계도", ["#123A63", "#FFFFFF", "#8FB6DD", "#F2C14E"]), ("벤토 칸", ["#F3F3F1", "#FFFFFF", "#1D1D1F", "#FF8A3D"]), ("신문 그래픽", ["#F5F1E8", "#1A1A1A", "#8C2F1B", "#6E6E6E"]),
       ("지도 · 지형", ["#EDEFEA", "#2F4F3E", "#C7CEC2", "#E4572E"]), ("관제 화면", ["#0F1418", "#1F2A33", "#D8DEE3", "#F0863A"]), ("안전 표지", ["#FFFFFF", "#111111", "#F2B705", "#C8102E"]),
       ("손그림 스케치", ["#FBF8F1", "#2B2B2B", "#4F7CAC", "#E9C46A"]), ("칠판 분필", ["#24332C", "#F3F0E6", "#F2C14E", "#9FC5B0"]), ("종이 오림", ["#F6EFE4", "#D9713C", "#3F6C7A", "#F2C57C"]),
       ("수채화", ["#FBFAF6", "#7FA6B8", "#E8B4A0", "#5E6B5A"]), ("먹선 단색", ["#FFFFFF", "#111111", "#555555", "#BBBBBB"]), ("사진 + 표시", ["#2A2A2A", "#FFFFFF", "#F0863A", "#9A9A9A"]),
       ("3D 점토", ["#F4EDE6", "#F2A07B", "#7DB9B6", "#F6D186"]), ("만화 컷", ["#FFFFFF", "#1B1B1B", "#F4D35E", "#EE6C4D"]), ("레트로 포스터", ["#EFE3CB", "#C8412B", "#1F4E5F", "#E2A93B"]),
       ("픽셀", ["#1B1F3B", "#F4F4F4", "#6BCB77", "#FFD93D"]), ("점과 선 연결망", ["#FAFAFA", "#2B2D42", "#8D99AE", "#EF8354"]), ("네온 선", ["#101014", "#F8F8F8", "#39D5C9", "#FF5C8A"])]

@D.add
def styles(n, N):
    p = "sy"; els = D.chrome(n, N, "화풍 24") + [D.H1(p, "업무 자료는 앞줄 네 가지면 충분합니다")]
    best = {0, 1, 5, 10}
    for i, (nm, cs) in enumerate(STY):
        c, r = i % 6, i // 6; x = 110 + c * 286; y = 236 + r * 158; d = r * 0.1 + c * 0.03
        els.append(D.card(p, x, y, 270, 142, radius=12, anim="rise", dur=0.45, delay=d))
        for j, col in enumerate(cs):
            els.append(S(p, x + 16 + j * 60, y + 16, 58, 50, col, shape="rect", radius=0, stroke="#C5CDDA", sw=1, anim="fade", delay=d + 0.1))
        els.append(T(p, x + 14, y + 80, 244, 46, nm, fs=26, color=NAVY, weight=800, valign="middle", lh=1.1, anim="fade", delay=d + 0.15))
        if i in best:
            els.append(S(p, x - 4, y - 4, 278, 150, "transparent", radius=14, stroke=ORG, sw=5, step=1, anim="fade", dur=0.4, delay=0.08 * len([b for b in best if b < i])))
    els += D.band(p, "보고 = 업무용 깔끔 · 공공 브리핑 / 시설 · 배치 = 아이소메트릭 / 지휘 · 드론 = 관제 화면", 2, y=880)
    return D.slide("styles", els, D.light_bg(n),
        "[클릭] 처음 = 24가지 색 견본, 1 = 업무에 먼저 쓸 네 가지(주황 테두리), 2 = 결론 띠.\n[말할 내용] 색 견본은 그 화풍의 대표 색 네 가지다(화풍 프롬프트에 적은 색을 옮긴 것, 실제 생성 결과의 색이 아님).\n"
        "[구분] 「앞줄 네 가지」 추천은 우리 판단 — 업무용 인포그래픽은 흰 배경에 남색 · 회색, 장식 최소(사용자 선호). 나머지 화풍은 홍보 · 어린이 · 일반인 안내에.\n" + SRCNOTE)


@D.add
def verify(n, N):
    p = "vf"; els = D.chrome(n, N, "검증 프롬프트 6종") + [D.H1(p, "받은 결과물에 같은 채팅창에서 한 번 더 겁니다")]
    cs = [("숫자 · 날짜 대조", "결과물의 모든 숫자를 소스 원문과<br>나란히 표로. 「소스에 없음」을 맨 위로."),
          ("출처 없는 문장 찾기", "소스로 뒷받침할 수 없는 문장,<br>소스보다 세게 말한 문장을 골라낸다."),
          ("소스끼리 충돌", "문서마다 다른 연도 · 금액 · 인원 ·<br>부서 이름. 추측 없이 충돌만."),
          ("빠진 것 찾기", "소스에는 있는데 결과물에 없는 것<br>가운데 판단에 영향을 줄 5개."),
          ("읽는 사람 눈으로", "풀이 없는 용어, 설명 없이 나온<br>이름 · 숫자, 할 일이 불분명한 문장."),
          ("마지막 교정", "오탈자 · 표기 통일 · 날짜와 요일.<br>「원래 → 고침」 목록 먼저.")]
    for i, (a, b) in enumerate(cs):
        c, r = i % 3, i // 3; x = 110 + c * 580; y = 244 + r * 316; st = r + 1
        els += [D.card(p, x, y, 540, 290, stroke=ORG if i == 0 else LINE, sw=4 if i == 0 else 2, step=st, anim="rise", dur=0.5, delay=c * 0.1),
                T(p, x + 36, y + 26, 80, 70, str(i + 1), fs=60, color=ORG if i == 0 else NAVY, weight=900, lh=1.0, step=st, anim="fade", delay=0.1 + c * 0.1),
                T(p, x + 110, y + 34, 410, 56, a, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=st, anim="fade", delay=0.15 + c * 0.1),
                T(p, x + 36, y + 122, 480, 150, b, fs=26, color=INK, weight=500, lh=1.55, step=st, anim="fade", delay=0.2 + c * 0.1)]
    els += D.band(p, "보고 · 결재용은 최소한 1번 「숫자 · 날짜 대조」까지 하고 내보냅니다", 3)
    return D.slide("verify", els, D.light_bg(n),
        "[클릭] 1 윗줄(1~3), 2 아랫줄(4~6), 3 결론 띠.\n[말할 내용] 근거 규칙을 붙여도 숫자가 틀릴 수 있다. 검증은 고치게 하지 않고 목록만 받는다 — 무엇을 고칠지는 사람이 정한다.\n[구분] 여섯 가지와 순서는 우리 판단.\n" + SRCNOTE, section="검증 · 주의")


@D.add
def caution(n, N):
    p = "ca"; els = D.chrome(n, N, "올리기 전 · 쓰기 전") + [D.H1(p, "서식보다 먼저, 무엇을 올릴지를 정합니다")]
    cs = [("개인정보 · 비공개 문서", "명단 · 평가 결과 · 연락처 · 대외비는 기관 규정에서<br>외부 서비스 입력이 허용되는지 먼저 확인."),
          ("노트북은 올린 소스만 본다", "필요한 법령 · 지침 · 통계표 원문을<br>소스로 함께 올린다."),
          ("낡은 소스는 낡은 결과", "개정 전 법령 · 지난해 계획서가 섞이지 않게<br>파일 이름에 기준일을 적는다."),
          ("한 지시문에 한 결과물", "보고서 · 공지 · 퀴즈를 한 번에 시키면<br>모두 얕아진다."),
          ("인용 표시를 눌러 본다", "답변의 출처 번호를 눌러 원문 위치를 확인.<br>인용이 없는 문장은 다시 거른다."),
          ("결과물은 초안이다", "제목 · 숫자 · 기관 이름을 확인하고<br>결재 문서는 기관 양식으로 옮긴다.")]
    for i, (a, b) in enumerate(cs):
        c, r = i % 2, i // 2; x = 110 + c * 860; y = 236 + r * 212; st = r + 1
        els += [D.card(p, x, y, 840, 192, step=st, anim="rise", dur=0.5, delay=c * 0.1),
                S(p, x, y, 10, 192, ORG if i == 0 else NAVY, shape="rect", radius=0, step=st, anim="fade", delay=c * 0.1),
                T(p, x + 38, y + 20, 780, 50, a, fs=32, color=ORG if i == 0 else NAVY, weight=800, lh=1.2, step=st, anim="fade", delay=0.1 + c * 0.1),
                T(p, x + 38, y + 78, 790, 100, b, fs=26, color=INK, weight=500, lh=1.5, step=st, anim="fade", delay=0.15 + c * 0.1)]
    els += D.band(p, "애매하면 이름 · 번호를 지운 판을 올립니다", 4)
    return D.slide("caution", els, D.light_bg(n),
        "[클릭] 1~3 두 칸씩, 4 결론 띠.\n[말할 내용] 첫 칸이 가장 중요하다. 교육생 명단 · 평가 결과 · 내부 검토 문서는 올리기 전에 기관의 보안 · 개인정보 규정을 확인한다.\n"
        "[확인 필요] 기관별 생성형 AI 이용 지침의 구체적 내용은 이 교안에서 확인하지 않았다 — 소속 기관의 최신 지침을 직접 확인.\n[구분] 여섯 가지는 우리 판단.\n" + SRCNOTE)


@D.add
def howto(n, N):
    p = "hw"; els = D.chrome(n, N, "업무에 넣는 법") + [D.H1(p, "다섯 걸음이면 초안에서 결재본까지 갑니다")]
    st5 = [("1", "소스 올리기", "원문 · 근거 법령 ·<br>기존 양식을 함께"), ("2", "기본값 넣기", "채팅 맞춤 설정에<br>근거 규칙 네 줄"), ("3", "서식 복사", "자료실 판에서<br>상황 넣고 [복사]"),
           ("4", "검증", "숫자 대조 →<br>출처 없는 문장"), ("5", "옮기기", "기관 양식 · TAESTEP<br>교안으로 다듬기")]
    for k, (no, t, d) in enumerate(st5):
        x = 110 + k * 346; hgt = 110 + k * 26
        els += [S(p, x, 560 - hgt, 316, hgt, ORG if k == 4 else NAVY, shape="block", depth=18, radius=0, step=k + 1, anim="rise", dur=0.55),
                T(p, x + 20, 560 - hgt + 14, 100, 70, no, fs=56, color=WHITE, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x, 590, 316, 50, t, fs=32, color=NAVY, weight=800, align="center", lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x, 644, 316, 90, d, fs=26, color=INK, weight=500, align="center", lh=1.45, step=k + 1, anim="fade", delay=0.25)]
    els += [T(p, 110, 770, 1700, 84, "복사해 쓰는 판 열기 — TAESTEP 자료실 「제미나이 노트북 서식 실무판」", fs=30, color=NAVY, weight=800, align="center", valign="middle",
              fill=WHITE, radius=14, pad=0, lh=1.2, link="url:" + PAGE, step=6, anim="rise", dur=0.5),
            S(p, 110, 770, 1700, 84, "transparent", radius=14, stroke=NAVY, sw=3, step=6, anim="fade")]
    els += D.band(p, "노트북은 초안을 만들고, 결재본은 사람이 양식에 옮겨 완성합니다", 7)
    return D.slide("howto", els, D.light_bg(n),
        "[클릭] 1~5 걸음 하나씩, 6 자료실 판 링크(누르면 열림), 7 결론 띠.\n[말할 내용] 5번이 빠지면 안 된다. 노트북의 슬라이드 · 보고서는 초안이다. 보고서는 기관 양식(hwpx)으로, 강의는 TAESTEP 교안으로 옮겨 다듬는다.\n"
        "[TAESTEP 에 넣는 법] 「교안 뼈대」 · 「강사 노트」 서식으로 받은 장별 내용(제목 · 화면 문구 · 발표 멘트)을 Claude 에게 주고 「TAESTEP 교안으로 만들어 줘」라고 하면 된다.\n" + SRCNOTE)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "기능 정보는 검색 요약, 서식 문구는 직접 쓴 것입니다")]
    rows = [("이름 변경", "NotebookLM → Gemini Notebook, 2026. 7. 16. — Google 블로그 · Workspace Updates", "검색 요약"),
            ("맞춤 설정 글자 수", "목표 칸 500자 → 10,000자, 2025. 12. 4. 발표로 보도 — Google 블로그", "검색 요약 · 화면 확인 필요"),
            ("슬라이드 자료 지시", "모양 지시 + 내용 지시 — Google 블로그 「8 ways … Slide Decks」", "검색 요약"),
            ("인포그래픽 10종 · PPTX", "기본 모양 10종, 슬라이드 PPTX 내보내기 — Workspace Updates 2026. 3. 20.", "검색 요약"),
            ("견준 기본판", "디자인스킨 허브 「제미나이 노트북 서식」(요약 15 · 그림 20)", "원문 확인 · 문구는 옮기지 않음"),
            ("서식 33 · 지시문 8 · 검증 6", "이 교안과 자료실 판에서 새로 씀", "가상 소스 시험 · 실제 미확인")]
    for i, (a, b, c) in enumerate(rows):
        y = 236 + i * 106
        els += [T(p, 110, y, 360, 90, a, fs=27, color=NAVY, weight=800, valign="middle", lh=1.25, anim="fade", delay=i * 0.06),
                T(p, 490, y, 900, 90, b, fs=25, color=INK, weight=500, valign="middle", lh=1.35, anim="fade", delay=i * 0.06),
                T(p, 1410, y + 18, 400, 54, c, fs=24, color=WHITE if i < 5 else NAVY, weight=700, align="center", valign="middle", fill=MUT if i < 4 else (NAVY if i == 4 else GRY2), radius=27, pad=0, lh=1.1, anim="fade", delay=0.1 + i * 0.06),
                S(p, 110, y + 96, 1700, 2, LINE, shape="rect", radius=0, anim="fade", delay=i * 0.06)]
    els += D.band(p, "한두 가지를 실제 업무에 써 보고, 어색한 서식은 고쳐 가며 씁니다", 1, y=890)
    return D.slide("sources", els, D.light_bg(n),
        "[클릭] 1 결론 띠.\n[출처 주소] blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook · workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html · "
        "blog.google/technology/google-labs/notebooklm-custom-personas-engine-upgrade · blog.google/technology/google-labs/8-ways-to-make-the-most-out-of-slide-decks-in-notebooklm · "
        "workspaceupdates.googleblog.com/2026/03/new-ways-to-customize-and-interact-with-your-content-in-NotebookLM.html · design.duonhub.kr/notebooklm.html\n" + SRCNOTE)


if __name__ == "__main__":
    D.save(audience="교안 · 보고 자료 제작(본인 · 팀 참고)")
