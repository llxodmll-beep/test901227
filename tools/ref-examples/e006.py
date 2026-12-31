#!/usr/bin/env python3
# 006 「내 업무 12가지별 추천」 — 6장(우리가 정한 다섯 가지): 줄마다 오른쪽에 그 원칙을 그린 작은 견본.
# 8~19장(처방 12)은 이미 견본 화면 · 색 판이 있고, 2~5 · 7장은 차례 · 원자료 원칙, 20 · 21장은 지시문 · 출처라 그대로 둔다.
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from ex import *
D = Deck("006"); s = D.slide("ours")
for i in (183, 187, 191, 195, 199): s.set("ou-%d" % i, w=740)
X = 1570
def frame(y, st): s.box(X, y + 12, 210, 86, PALE, radius=8, step=st)
y = 240; frame(y, 1)      # 1 한 장 = 메시지 하나 — 제목 한 줄 + 결론 띠
s.box(X + 14, y + 24, 120, 10, NAVY, radius=3, step=1, shape="rect")
s.box(X + 14, y + 44, 80, 6, LINE, radius=3, step=1, shape="rect"); s.box(X + 104, y + 44, 80, 6, LINE, radius=3, step=1, shape="rect")
s.box(X + 14, y + 70, 182, 16, ORANGE, radius=4, step=1)
y = 366; frame(y, 2)      # 2 글자는 24 이상 — 24 크기 글과 그보다 작은 줄
s.text(X + 12, y + 12, 110, 86, "가나다", 24, NAVY, 800, step=2)
s.box(X + 120, y + 44, 44, 4, "#9AA6B8", step=2, shape="rect"); s.box(X + 120, y + 56, 30, 4, "#9AA6B8", step=2, shape="rect")
s.text(X + 166, y + 12, 36, 86, "×", 28, RED, 800, "center", step=2)
y = 492; frame(y, 3)      # 3 강조색은 하나
for k in range(5): s.box(X + 20 + k * 36, y + 41, 28, 28, ORANGE if k == 2 else "#B8C2D3", step=3, shape="ellipse")
y = 618; frame(y, 4)      # 4 AI 티 — 보랏빛 카드 대신 흰 카드와 선
s.box(X + 16, y + 26, 64, 58, "#8B5CF6", radius=14, step=4); s.text(X + 16, y + 26, 64, 58, "×", 34, "#FFFFFF", 800, "center", step=4)
s.text(X + 84, y + 12, 40, 86, "→", 28, MUTED, 700, "center", step=4)
s.box(X + 128, y + 26, 64, 58, "#FFFFFF", NAVY, 2, 6, step=4); s.box(X + 138, y + 66, 44, 8, ORANGE, radius=2, step=4, shape="rect")
y = 744; frame(y, 5)      # 5 명조 대신 Pretendard 굵게
s.text(X + 8, y + 12, 86, 86, "<span style=\"text-decoration:line-through\">소방</span>", 30, RED, 400, "center", font="Noto Serif KR", step=5)
s.text(X + 88, y + 12, 34, 86, "→", 28, MUTED, 700, "center", step=5)
s.text(X + 120, y + 12, 86, 86, "소방", 32, NAVY, 800, "center", step=5, ls=-0.03)
s.note("[예시 — 2026-12-31 붙임] 줄 오른쪽 회색 칸은 그 원칙을 그린 작은 견본이다: 1 제목 한 줄과 결론 띠, 2 24 크기 글과 그보다 작은 줄(쓰지 않음), 3 다섯 가운데 하나만 주황, 4 보랏빛 둥근 카드 대신 흰 카드와 선, 5 명조 대신 굵은 고딕. 견본 속 글은 뜻 없는 예시.")
D.save()
