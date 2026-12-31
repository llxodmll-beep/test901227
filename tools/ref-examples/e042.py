#!/usr/bin/env python3
# 042 「신청서 앞과 뒤」 — 13장(우리 자료에 옮기는 법): 「접수 알림 문자」 세 줄을 실제 문자 말풍선 견본으로.
# 4~12장은 이미 요소 견본이 있고, 3장은 조문, 2 · 14~16장은 정리 · 지시문 · 출처라 그대로 둔다.
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from ex import *
D = Deck("042"); s = D.slide("ours")
s.text(1284, 408, 497, 36, "받는 사람이 보는 문자(가상)", 24, MUTED, 600, step=1, before="ou-362")
s.box(1284, 450, 497, 244, "#DCEFE5", radius=24, step=1, anim="rise", before="ou-362")
for i, y in (("ou-362", 462), ("ou-363", 536), ("ou-364", 610)):
    e = s.el(i); e.pop("fill", None); e.update(x=1312, y=y, w=450, h=72, align="left", fs=30, weight=700)
s.note("[예시 — 2026-12-31 붙임] 셋째 칸의 세 줄을 문자 말풍선 한 통으로 묶었다(문구는 그대로, ○○ · ○월 ○일은 채워 쓸 자리). ‘이 세 줄이 한 통’임을 보여 주고 먼저 할 하나로 넘어간다.")
D.save()
