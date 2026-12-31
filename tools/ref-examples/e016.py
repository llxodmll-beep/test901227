#!/usr/bin/env python3
# 016 「참고 사이트 29곳」 — 33장(모션 지시어 12개): 지금 엔진으로 보여 줄 수 있는 여섯 낱말에 직접 움직이는 작은 시연.
# 나머지 장은 사이트 메뉴 · 쓰는 법을 정리한 목록이라 예시를 붙이지 않는다(붙이면 남의 화면을 옮기게 된다).
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from ex import *
D = Deck("016"); s = D.slide("pm3")
for i in (892, 895, 898, 901, 904, 907, 910, 913, 916): s.set("pm3-%d" % i, w=380)
def zone(cx, cy, st):
    s.box(cx + 410, cy + 16, 118, 108, PALE, radius=8, step=st); return cx + 410, cy + 16
x, y = zone(688, 232, 1)    # mask reveal — 가림막에서 올라오기
s.text(x, y + 26, 118, 56, "지휘", 36, NAVY, 800, "center", step=1, anim="mask", dur=0.9, delay=0.7)
x, y = zone(1266, 232, 1)   # draw — 한쪽 끝부터 그려짐
s.box(x + 14, y + 30, 90, 10, ORANGE, radius=2, step=1, anim="wipe", dur=1.0, delay=0.7, shape="rect")
s.box(x + 14, y + 54, 60, 10, NAVY, radius=2, step=1, anim="wipe", dur=1.0, delay=1.1, shape="rect")
s.box(x + 14, y + 78, 76, 10, "#9AA6B8", radius=2, step=1, anim="wipe", dur=1.0, delay=1.5, shape="rect")
x, y = zone(110, 390, 2)    # push-in — 다가가며 커짐
s.box(x + 29, y + 24, 60, 60, NAVY, radius=10, step=2, anim="zoom", dur=1.2, delay=0.7, ease="out")
x, y = zone(1266, 390, 2)   # ease-out — 빠르게 들어와 천천히 멈춤
s.box(x + 76, y + 40, 28, 28, ORANGE, step=2, anim="left", dur=1.2, delay=0.7, ease="out", shape="ellipse")
x, y = zone(110, 548, 3)    # letter by letter — 한 자씩
s.text(x, y + 26, 118, 56, "현장 도착", 26, NAVY, 800, "center", step=3, anim="chars", delay=0.7)
x, y = zone(110, 706, 4)    # bouncy easing(금지) — 통통 튐
s.set("pm3-920", x=400, y=722); s.set("pm3-919", w=380)
s.box(x + 40, y + 35, 38, 38, RED, step=4, anim="pop", dur=0.9, delay=0.7, ease="back", shape="ellipse")
s.note("[예시 — 2026-12-31 붙임] 회색 칸 여섯 곳은 그 낱말을 지금 엔진 효과로 직접 움직인 시연이다(카드가 나온 뒤 0.7초에 한 번): mask reveal = 가림막에서 올라오기, draw = 닦아 내기, push-in = 커지며 나오기, ease-out = 천천히 멈추기, letter by letter = 글자마다, bouncy easing = 통통 튀기(금지 예). morph · pull back · end card · loop · crossfade · dead time 은 한 칸 안에서 보여 줄 수 없어 글만 두었다 — 움직임 교안(「움직임」 종류)에서 본다. 한 번만 움직이므로 다시 보려면 앞 장으로 갔다 온다.")
D.save()
