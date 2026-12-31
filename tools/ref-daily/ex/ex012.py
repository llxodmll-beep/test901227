#!/usr/bin/env python3
# 레퍼런스 012 「예시 붙이기」(2026-12-31) — 4장 「느낌 말 바꾸기」의 첫 줄(‘밋밋해’)을 실제 화면 세 장으로 견주는 견본 장을 18장 뒤에 끼운다.
# 다른 교안이 「012 17장」을 가리키므로 17장까지의 쪽 번호가 밀리지 않게 뒤쪽에 끼운다. 이미 끼웠으면 아무것도 하지 않는다.
from exlib import *
f, d = load("012")
if "feelout" not in [s["id"] for s in d["slides"]]:
    W, H, Y = 540, 304, 300
    body = []
    def mini(k, x, cap, sub, step, hot=False):
        o = [T(f"fo-c{k}", x, 236, W, 44, cap, fs=26, color=ORG if hot else MUTE, weight=800, lh=1.2, valign="middle", step=step, anim="fade"),
             R(f"fo-m{k}", x, Y, W, H, stroke=ORG if hot else LINE, sw=4 if hot else 2, radius=8, step=step, anim="rise", dur=0.5),
             T(f"fo-s{k}", x, Y + H + 12, W, 76, sub, fs=24, color=INK, weight=600, lh=1.4, step=step, anim="fade", delay=0.2)]
        return o
    x1, x2, x3 = 110, 690, 1270
    # ① 원래 화면: 제목과 본문 크기가 비슷하다
    body += mini(1, x1, "① 원래 화면", "제목 28 · 본문 24<br>크기 차이가 거의 없다", 0)
    body += [T("fo-1a", x1 + 32, Y + 44, W - 64, 44, "공기호흡기 경보는 55 bar", fs=28, color=NAVY, weight=700, lh=1.2, valign="middle", rd=0),
             T("fo-1b", x1 + 32, Y + 104, W - 64, 40, "경보가 울리면 바로 빠져나온다", fs=24, color=INK, weight=500, lh=1.2, valign="middle", rd=0),
             T("fo-1c", x1 + 32, Y + 156, W - 64, 40, "짝과 함께 움직인다", fs=24, color=INK, weight=500, lh=1.2, valign="middle", rd=0)]
    # ② ‘밋밋해’라고만 했을 때: 색이 늘어난다
    body += mini(2, x2, "② “밋밋해”라고만 하면", "색과 상자가 늘어난다<br>크기는 그대로다", 1)
    body += [T("fo-2a", x2 + 32, Y + 36, W - 64, 52, "공기호흡기 경보는 55 bar", fs=28, color="#FFFFFF", weight=700, lh=1.2, valign="middle", fill="#6741D9", radius=10, pad=14, step=1, anim="fade", delay=0.15, rd=0),
             T("fo-2b", x2 + 32, Y + 104, W - 64, 48, "경보가 울리면 바로 빠져나온다", fs=24, color="#0B1B33", weight=500, lh=1.2, valign="middle", fill="#B2F2BB", radius=10, pad=14, step=1, anim="fade", delay=0.2, rd=0),
             T("fo-2c", x2 + 32, Y + 164, W - 64, 48, "짝과 함께 움직인다", fs=24, color="#0B1B33", weight=500, lh=1.2, valign="middle", fill="#FFD8A8", radius=10, pad=14, step=1, anim="fade", delay=0.25, rd=0)]
    # ③ 바꾼 말대로: 크기 차이 2.5배, 강조색 한 곳
    body += mini(3, x3, "③ 바꾼 말대로", "제목 60 · 본문 24(2.5배)<br>주황은 숫자 한 곳", 2, hot=True)
    body += [T("fo-3a", x3 + 32, Y + 30, W - 64, 84, '경보는 <span style="color:#E8590C">55 bar</span>', fs=60, color=NAVY, weight=800, lh=1.1, valign="middle", step=2, anim="fade", delay=0.15, rd=0),
             T("fo-3b", x3 + 32, Y + 136, W - 64, 40, "경보가 울리면 바로 빠져나온다", fs=24, color=INK, weight=500, lh=1.2, valign="middle", step=2, anim="fade", delay=0.2, rd=0),
             T("fo-3c", x3 + 32, Y + 184, W - 64, 40, "짝과 함께 움직인다", fs=24, color=INK, weight=500, lh=1.2, valign="middle", step=2, anim="fade", delay=0.25, rd=0)]
    body += [T("fo-pl", 110, 716, 250, 40, "바꾼 말", fs=24, color="#FFFFFF", weight=800, align="center", lh=1.0, valign="middle", fill=NAVY, radius=20, pad=0, step=2, anim="fade"),
             T("fo-pp", 110, 768, 1700, 104, "색을 더하지 말고, 제목과 본문의 크기 차이를 2.5배로 벌리고 한 곳만 강조색으로 해 줘.", fs=28, color=INK, weight=600, lh=1.4, font="mono", fill=PALE, radius=10, pad=18, valign="middle", step=2, anim="rise", dur=0.5)]
    new_slide(d, "examples", "feelout", "느낌 말 바꾸기 — 실제로 바꿔 보면 (견본)", "“밋밋해”에 ‘무엇을 · 얼마나’를 붙이면 화면이 이렇게 달라집니다",
              body, "느낌 말은 그대로 두고, 바꿀 것 하나와 숫자 하나를 붙입니다", 3,
              "[클릭] 1 ‘밋밋해’라고만 했을 때, 2 바꾼 말대로 한 화면과 요청 문장, 3 결론 띠.\n"
              "[말할 내용] 4장 「느낌 말 바꾸기」의 첫 줄을 화면으로 옮긴 것이다. ‘밋밋해’는 색이 모자란 것이 아니라 크기 차이가 없다는 뜻이다. 그 말만 하면 색과 상자가 늘어나기 쉽고(②), ‘크기 차이 2.5배 · 강조색 한 곳’이라고 하면 ③처럼 나온다.\n"
              "[견본] 세 화면은 이 교안에서 직접 그린 것이다. ②는 흔히 돌아오는 결과를 우리가 짐작해 그린 것(우리 판단)이며 AI가 실제로 낸 화면이 아니다. 화면 속 문구(경보 55 bar)는 공기호흡기 교안의 교재 수치를 빌린 예시다. ②의 보라 · 연두 · 살구색은 ‘이렇게 하지 말 것’의 견본이라 일부러 쓴 것이다.\n"
              "[구분] 요청 문장은 4장의 것 그대로. 2026-12-31 예시 붙이기로 더한 장.")
    save(f, d, "2026-12-31T23:00:00.000Z")
    print("ok", len(d["slides"]))
