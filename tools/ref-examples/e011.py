#!/usr/bin/env python3
# 011 「한글 글꼴 조합 24가지」 — 2장(한 장 요약): 원칙 카드 세 장 아래에 그 원칙대로 쓴 글 견본.
# 나머지 장은 이미 실제 글꼴 견본(4~17 · 19 · 20)이거나 규정 · 출처 장(18 · 22 · 23)이라 그대로 둔다.
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from ex import *
D = Deck("011"); s = D.slide("summary")
def strip(x, step): s.box(x, 696, 480, 128, PALE, radius=10, step=step, anim="rise")
strip(150, 1)   # 1 본문은 고딕 하나 — 같은 고딕, 굵기만
s.text(170, 704, 440, 56, "경보가 울리면 즉시 탈출합니다", 30, NAVY, 800, step=1)
s.text(170, 760, 440, 54, "잔압 55 bar 에서 경보가 울립니다", 26, INK, 500, step=1)
strip(730, 2)   # 2 제목에만 성격을 — 제목 한 줄만 굵은 글꼴
s.text(750, 704, 440, 56, "즉시 탈출합니다", 36, NAVY, 400, font="Black Han Sans", step=2)
s.text(750, 760, 440, 54, "잔압 55 bar 에서 경보가 울립니다", 26, INK, 500, step=2)
strip(1310, 3)  # 3 나머지는 굵기 · 크기 — 한 글꼴, 세 굵기
s.text(1330, 704, 440, 56, "현장 도착 3분", 36, NAVY, 800, step=3)
s.text(1330, 760, 440, 54, "<b style=\"color:#E8590C\">먼저 하는 세 가지</b> · 무전 보고", 26, INK, 400, step=3)
s.note("[예시 — 2026-12-31 붙임] 카드 아래 회색 띠는 그 원칙대로 쓴 견본이다(문장은 견본용 예시). 1 = 고딕 하나를 굵기 800 · 500 으로, 2 = 제목 한 줄만 Black Han Sans, 3 = 한 글꼴의 굵기 800 · 700 · 400.")
D.save()
