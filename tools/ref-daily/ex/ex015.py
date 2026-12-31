#!/usr/bin/env python3
# 레퍼런스 015 「예시 붙이기」(2026-12-31) — 지시문만 있던 교안에 「받는 결과의 모양」 견본 장 둘을 끼운다(13장 뒤 · 검증 장 뒤).
# 견본의 과정 · 숫자는 가상이고 직접 쓴 것이다(AI 실제 답이 아님). 이미 끼웠으면 아무것도 하지 않는다.
from exlib import *
f, d = load("015")
ids = [s["id"] for s in d["slides"]]

if "sampleout" not in ids:
    X, Y, W = 800, 232, 1010          # 종이(한 장 보고 견본)
    paper = [
        R("so-p", X, Y, W, 644, stroke=LINE, sw=2, radius=6, step=0, anim="rise", dur=0.5),
        T("so-p0", X + 36, Y + 22, W - 72, 46, "소방드론 실무 과정 1기 운영 결과 보고", fs=32, color=NAVY, weight=800, lh=1.2, valign="middle", anim="fade", delay=0.1),
        R("so-pl", X + 36, Y + 76, W - 72, 3, fill=NAVY, radius=0, anim="fade", delay=0.1),
        T("so-p1", X + 36, Y + 92, W - 72, 82, '<b>1. 보고 요지</b><br>수료 18명(정원 20명). 2기는 실습 4시간을 늘리고자 함', fs=25, lh=1.5, anim="fade", delay=0.15),
        T("so-p2", X + 36, Y + 184, W - 72, 40, '<b>2. 추진 배경 · 근거</b>　운영계획 1쪽', fs=25, lh=1.4, valign="middle", anim="fade", delay=0.2),
        T("so-p3", X + 36, Y + 232, 190, 40, '<b>3. 현황</b>', fs=25, lh=1.4, valign="middle", anim="fade", delay=0.25),
        {"id": "so-tb", "type": "table", "x": X + 230, "y": Y + 232, "w": 520, "h": 132, "rows": [["구분", "정원", "수료"], ["1기", "20명", "18명"]], "head": True, "plain": True, "fs": 25, "anim": "fade", "delay": 0.25},
        T("so-p4", X + 36, Y + 376, W - 72, 40, '<b>4. 쟁점 · 추진 내용</b>　실습 시간 부족', fs=25, lh=1.4, valign="middle", anim="fade", delay=0.3),
        T("so-p5", X + 36, Y + 424, W - 72, 40, '<b>5. 요청 사항</b>　2기 실습 4시간 추가 승인', fs=25, lh=1.4, valign="middle", anim="fade", delay=0.35),
        T("so-p6", X + 36, Y + 472, W - 72, 40, '<b>6. 향후 계획</b>　2기 계획(안) 보고', fs=25, lh=1.4, valign="middle", anim="fade", delay=0.4),
        R("so-pm", X + 36, Y + 528, W - 72, 2, fill=LINE, radius=0, anim="fade", delay=0.45),
        T("so-p7", X + 36, Y + 538, W - 72, 88, '근거 · ① 운영계획 ② 결과 명단<br><span style="color:#C92A2A;font-weight:800">확인 필요</span> · 예산 집행액(소스에 없음)', fs=24, color=MUTE, lh=1.5, anim="fade", delay=0.45),
    ]
    rows = [("구성", "소제목 여섯 개가 차례대로", (Y + 88, 430)),
            ("문체", "첫 줄이 결론과 요청", (Y + 88, 92)),
            ("출력 형식", "비교는 표로", (Y + 226, 144)),
            ("근거 규칙", "없는 것은 맨 아래 ‘확인 필요’", (Y + 532, 100))]
    left = [T("so-lh", 110, 236, 640, 40, "지시문의 칸 → 보고서에서 볼 자리", fs=26, color=MUTE, weight=800, lh=1.2, valign="middle", anim="fade")]
    marks = []
    for k, (tag, txt, (hy, hh)) in enumerate(rows, 1):
        y = 300 + (k - 1) * 138
        left += [T(f"so-g{k}", 110, y, 200, 56, tag, fs=26, color="#FFFFFF", weight=800, align="center", lh=1.0, valign="middle", fill=ORG if k in (2, 4) else NAVY, radius=28, pad=0, step=k, anim="left", dur=0.5),
                 T(f"so-d{k}", 110, y + 64, 640, 50, txt, fs=28, color=INK, weight=700, lh=1.2, valign="middle", step=k, anim="fade", delay=0.15),
                 ]
        marks += [R(f"so-h{k}", X + 20, hy, W - 40, hh, fill="rgba(232,89,12,0.07)", stroke=ORG, sw=4, radius=10, step=k, exit=k + 1, anim="fade", dur=0.4, rd=0)]
    new_slide(d, "sample", "sampleout", "받는 결과의 모양 — 한 장 업무보고 (가상 견본)", "지시문의 칸이 보고서의 자리로 그대로 옮겨집니다",
              left + paper + marks, "받은 초안은 내용보다 먼저, 지시문의 칸이 지켜졌는지부터 봅니다", 5,
              "[클릭] 1 구성, 2 문체, 3 출력 형식, 4 근거 규칙(클릭마다 오른쪽 종이의 해당 자리에 주황 테두리), 5 결론 띠.\n"
              "[말할 내용] 앞 장의 지시문을 넣었을 때 돌아오는 한 장 보고의 모양이다. 칸마다 결과물의 어디에 드러나는지 짚는다 — 구성은 소제목 여섯 개, 문체는 첫 줄(결론 · 요청), 출력 형식은 표, 근거 규칙은 맨 아래 「확인 필요」.\n"
              "[견본] 오른쪽 종이는 이 교안에서 직접 쓴 가상 견본이다(과정 이름 · 18명 · 20명 · 4시간은 모두 지어낸 예시). 실제 제미나이 노트북이 낸 결과가 아니며, 실제 결과는 소스와 모델에 따라 달라진다.\n"
              "[구분] 「칸 → 자리」 네 짝은 우리 판단. 2026-12-31 예시 붙이기로 더한 장.")

if "verifyout" not in ids:
    body = [
        T("vo-q", 110, 236, 1700, 40, "결과물(가상)에 1번 「숫자 · 날짜 대조」를 걸었을 때", fs=26, color=MUTE, weight=800, lh=1.2, valign="middle", anim="fade"),
        {"id": "vo-tb", "type": "table", "x": 110, "y": 292, "w": 1700, "h": 400, "rows": [
            ["결과물에 적힌 것", "소스 원문", "판정"],
            ["수료율 90%", "없음 (명단 18명 · 계획 20명만 있음)", "소스에 없음 · 계산값"],
            ["3. 15.(월) 개강", "운영계획 ‘3. 15. 개강’", "요일은 소스에 없음"],
            ["수료 18명", "결과 명단 18명", "같음"],
            ["정원 20명", "운영계획 20명", "같음"]], "head": True, "fs": 28, "step": 1, "anim": "rise", "dur": 0.5},
        R("vo-h", 110, 372, 1700, 162, fill="rgba(232,89,12,0.07)", stroke=ORG, sw=4, radius=10, step=2, anim="fade", dur=0.4, rd=0),
        T("vo-n1", 110, 716, 840, 150, '<span style="color:#E8590C;font-weight:800">맨 위 두 줄부터 봅니다</span><br>‘소스에 없음’을 위로 올리라고 했기 때문에<br>고칠 곳이 먼저 나옵니다', fs=27, lh=1.5, fill="#FFFFFF", stroke=LINE, sw=2, radius=12, pad=22, valign="middle", step=2, anim="rise", dur=0.5),
        T("vo-n2", 970, 716, 840, 150, '<span style="color:#0B1B33;font-weight:800">고치는 것은 사람입니다</span><br>90%는 엑셀로 다시 계산하고,<br>요일은 달력으로 확인한 뒤 적습니다', fs=27, lh=1.5, fill="#FFFFFF", stroke=LINE, sw=2, radius=12, pad=22, valign="middle", step=3, anim="rise", dur=0.5),
    ]
    new_slide(d, "verify", "verifyout", "받는 결과의 모양 — 숫자 · 날짜 대조 (가상 견본)", "1번을 걸면 이런 대조표가 돌아옵니다",
              body, "‘같음’이 아닌 줄만 원문을 열어 다시 봅니다", 4,
              "[클릭] 1 대조표, 2 맨 위 두 줄 표시와 왼쪽 설명, 3 오른쪽 설명, 4 결론 띠.\n"
              "[말할 내용] 앞 장 1번 「숫자 · 날짜 대조」를 걸었을 때 돌아오는 표의 모양이다. 검증은 고치게 하지 않고 목록만 받는다 — 무엇을 고칠지는 사람이 정한다.\n"
              "[견본] 표는 이 교안에서 직접 쓴 가상 견본이다(18명 · 20명 · 90% · 3. 15.는 지어낸 예시, 앞의 「받는 결과의 모양 — 한 장 업무보고」 견본과 같은 가상 과정). 2027. 3. 15.는 달력으로 월요일이 맞지만, 소스에 요일이 없으면 「소스에 없음」으로 돌아오는 것이 바른 결과라는 뜻으로 넣었다. 실제 제미나이 노트북이 낸 결과가 아니다.\n"
              "[구분] 2026-12-31 예시 붙이기로 더한 장.")

save(f, d, "2026-12-31T22:40:00.000Z")
print("ok", len(d["slides"]))
