#!/usr/bin/env python3
# 033 「단추 · 확인 창 문구」 — 6장(물을 때와 안 물을 때): 셋째 칸의 글 옆에 그 방법의 실제 화면 견본 네 개.
# 나머지 장은 이미 견본이 있거나(3·4·5·7·8·9·12) 문장 전 → 후(10·11), 정리 · 출처 장이라 그대로 둔다.
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from ex import *
D = Deck("033"); s = D.slide("when")
s.set("wh-141", x=640, w=250, align="center"); s.set("wh-142", x=920, w=330)
s.text(1270, 240, 520, 40, "견본(가상)", 26, MUTED, 600, step=1, valign="top")
rows = [(288, "wh-147", "wh-148"), (436, "wh-153", "wh-154"), (584, "wh-159", "wh-160"), (732, "wh-165", "wh-166")]
for y, b, c in rows:
    for i in (int(b[3:]) - 2, int(b[3:]) - 1): s.set("wh-%d" % i, w=470)
    s.set(b, x=640, w=250); s.set(c, x=920, w=330, fs=26)
y = 288  # 되돌릴 수 있다 → 묻지 않고, 한 뒤에 [되돌리기]
s.box(1270, y + 35, 520, 64, NAVY, step=1)
s.text(1292, y + 35, 320, 64, "3기 명단에서 뺐습니다", 24, "#FFFFFF", 600, step=1)
s.text(1630, y + 35, 140, 64, "<u>되돌리기</u>", 24, "#FFB27A", 800, "right", step=1)
y = 436  # 날마다 하는 일 → 묻지 않고, 고칠 수 있게
s.box(1270, y + 35, 370, 64, "#FFFFFF", LINE, step=1)
s.text(1290, y + 35, 340, 64, "<span style=\"color:#1E6B4A\">✓ 저장됨</span> · 현장지휘 기본", 24, INK, 600, step=1)
s.btn(1656, y + 35, 134, 64, "고치기", "line", step=1)
y = 584  # 드물고 못 되돌린다 → 한 번 묻는다
s.box(1270, y + 8, 520, 118, "#FFFFFF", ORANGE, 3, step=1)
s.text(1290, y + 14, 480, 44, "3기 명단 24명을 지웁니다", 24, NAVY, 800, step=1)
s.btn(1444, y + 66, 150, 48, "남겨 두기", "line", step=1)
s.btn(1606, y + 66, 170, 48, "명단 지우기", "fill", step=1)
y = 732  # 아주 크게 잃는다 → 이름을 직접 쓰게
s.box(1270, y + 35, 370, 64, "#FFFFFF", RED, step=1)
s.text(1290, y + 35, 340, 64, "2026년 자료<span style=\"color:#B23A2E\">|</span>", 24, INK, 600, step=1)
s.btn(1656, y + 35, 134, 64, "지우기", "fill", RED, step=1)
s.note("[예시 — 2026-12-31 붙임] 오른쪽 견본 네 개는 직접 그린 가상 화면이다: ① 한 뒤에 뜨는 알림과 [되돌리기] ② 저장 표시와 [고치기] ③ 대상 · 수를 적은 확인 창 ④ 이름을 똑같이 적어야 눌리는 지우기. 줄마다 손으로 짚으며 ‘묻는 대신 무엇을 두는지’를 말한다.")
D.save()
