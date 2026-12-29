#!/usr/bin/env python3
# 레퍼런스 049 · 수업 효과 45가지 — 2026-12-29 (사용자 요청: 받은 「효과 견본」을 우리 레퍼런스로)
# 바탕: docs/ryupt-효과-견본-요약.md (원본 코드 · 그림은 저장소에 없다 — 옮기지 않는다)
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("049", "레퍼런스 049 · 수업 효과 45가지 — 되는 것, 비슷한 것, 없는 것",
         "받은 효과 견본 45가지를 TAESTEP 효과와 견줌 · 되는 것은 직접 움직이는 시연과 시킬 말 · 없는 것은 쓰임만", "레퍼런스 049",
         name="움직임 — 수업 효과 45가지, TAESTEP 에서 되는 것 (049)")
T, S, I = D.T, D.S, D.I
GRY = "#AAB4C8"; GRY2 = "#D5DCE8"; RED = "#C0392B"; DK = "#12294C"; SOFT = "#C9D3E3"; AMB = "#FFB37A"
FIRE = "media/drone-fire-wide.jpg"
SRC = ("[확인 범위] 바탕 자료는 사용자가 준 다른 교안 앱(RyuPT)의 「효과 견본」 47장이다. 효과 이름 · 갈래 · 쓰임만 우리말로 다시 적었고 그 앱의 문장 · 코드 · 그림은 옮기지 않았다. "
       "「있음 · 비슷 · 없음」은 그 자료의 요약 문서와 TAESTEP 효과 표 · 엔진 코드의 이름을 견준 우리 판단이다. 원본 화면을 띄워 보지 못했고 효과를 하나씩 나란히 돌려 보지도 않았다. "
       "시연 속 시각 · 인원 · 장면은 지어낸 예시이고, 화재 사진은 설명용으로 만든 그림이다(실제 현장 아님).")
MORE = "[같이 볼 것] 효과 값 하나하나의 견본은 「슬라이드 모션 · 효과 레퍼런스」, 빠르기는 002, 표지 움직임은 022, 영상용 움직임은 039.\n"
ST = {"있음": (ORG, WHITE, None), "비슷": (NAVY, WHITE, None), "없음": (WHITE, MUT, GRY)}


def stage(p, fill=NAVY, h=500, **kw):
    return S(p, 110, 240, 1130, h, fill, radius=18, anim="fade", dur=0.4, **kw)


def say(p, txt):
    """무대 아래 — Claude 에게 이렇게 말한다"""
    return [D.tag(p, 110, 766, 200, "이렇게 말한다", fill=ORG, anim="fade", delay=0.3),
            D.code(p, 330, 756, 910, 104, txt, fs=24, valign="middle", anim="fade", delay=0.35)]


def rows(p, items, y=240, gap=None):
    """오른쪽 목록 — (장 번호, 효과 이름, 있음|비슷|없음, 우리 쪽 이름 · 차이)"""
    n = len(items); gap = gap or min(128, (860 - y) // n); e = []
    for k, (no, name, st, ours) in enumerate(items):
        yy = y + k * gap; f, c, sk = ST[st]; d = 0.15 + k * 0.07
        kw = dict(stroke=sk, sw=2) if sk else {}
        e.append(T(p, 1280, yy + 4, 92, 40, st, fs=24, color=c, weight=800, align="center", valign="middle", fill=f, radius=20, pad=0, lh=1.0, anim="fade", delay=d, **kw))
        e.append(T(p, 1388, yy, 430, 48, "<b>%s</b>&nbsp; %s" % (no, name), fs=28, color=NAVY if st != "없음" else INK, weight=800, lh=1.3, anim="fade", delay=d))
        e.append(T(p, 1280, yy + 52, 538, gap - 60, ours, fs=24, color=MUT if st == "없음" else INK, weight=500, lh=1.35, anim="fade", delay=d + 0.05))
    return e


@D.add
def cover(n, N):
    p = "cv"
    els = [I(p, 880, 0, 1040, 1080, FIRE, radius=0, anim="fade", dur=0.8),
           S(p, 0, 0, 890, 1080, NAVY, shape="rect", radius=0, anim="fade", dur=0.6),
           S(p, 890, 0, 10, 1080, ORG, shape="rect", radius=0, anim="wipe", dur=0.8, delay=0.3),
           T(p, 110, 170, 760, 44, "레퍼런스 · 움직임 · 049 · 2026. 12. 29.", fs=26, color=AMB, weight=700, anim="fade", dur=0.5),
           T(p, 110, 236, 770, 400, "수업 효과<br>45가지,<br>되는 것", fs=100, color=WHITE, weight=900, lh=1.18, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 640, 740, 170, "지금 되는 것 14, 비슷한 것 17, 없는 것 14.<br>되는 것은 직접 움직여 보입니다", fs=34, color=SOFT, weight=600, lh=1.5, anim="fade", delay=0.5),
           T(p, 110, 960, 760, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color=SOFT, weight=600, anim="fade", delay=0.8)]
    return D.slide("cover", els, {"fill": NAVY},
        "[표지] 다른 교안 앱의 효과 견본 45가지를 받아, TAESTEP 에서 지금 되는 것 · 비슷하게 되는 것 · 없는 것으로 나눴다. 되는 것은 장마다 직접 움직이는 시연과 Claude 에게 시킬 말을 붙였다.\n"
        "[그림] 오른쪽 화재 사진은 설명용으로 만든 그림이다(실제 현장 아님).\n" + MORE + SRC, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약") + [D.H1(p, "45가지 가운데 31가지는 지금도 같거나 비슷하게 됩니다")]
    part = [("있음", 14, ORG, "지금 효과로 그대로 된다", "장마다 <b>직접 움직이는 시연</b>과<br>시킬 말을 붙였습니다.", "화재 사진 살리기 · 스포트라이트 · 초시계"),
            ("비슷", 17, NAVY, "가까운 효과로 대신한다", "가장 가까운 효과로 보이고<br><b>무엇이 다른지</b> 적었습니다.", "메트로놈 · 층 빠르기 · 장비 기울이기"),
            ("없음", 14, GRY, "아직 없다", "만들지 않았습니다. <b>무엇인지와<br>쓰임</b>만 적고 제안으로 올렸습니다.", "사진 비교 밀기 · 손들기 집계 · 360도 사진")]
    x = 110
    for k, (st, v, c, t, d, ex) in enumerate(part):
        w = round(1700 * v / 45)
        els += [S(p, x, 250, w - 6, 56, c, shape="rect", radius=8, anim="wipe", dur=0.9, delay=k * 0.25)]
        x += w
        cx = 110 + k * 580
        els += [D.card(p, cx, 350, 540, 490, step=k + 1, anim="rise", dur=0.6, stroke=ORG if k == 0 else LINE, sw=3 if k == 0 else 2),
                T(p, cx + 40, 380, 300, 140, '<span data-count="%d">%d</span>' % (v, v), fs=120, color=c if k < 2 else MUT, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.1),
                T(p, cx + 250, 420, 250, 60, st, fs=44, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.15),
                T(p, cx + 40, 550, 470, 50, t, fs=32, color=NAVY, weight=800, lh=1.3, step=k + 1, anim="fade", delay=0.2),
                T(p, cx + 40, 620, 470, 100, d, fs=28, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.25),
                S(p, cx + 40, 736, 460, 2, GRY2, shape="rect", radius=0, step=k + 1, anim="fade", delay=0.3),
                T(p, cx + 40, 750, 470, 76, ex, fs=24, color=MUT, weight=600, lh=1.4, step=k + 1, anim="fade", delay=0.3)]
    els += D.band(p, "새 효과를 찾기 전에, 이미 있는 효과로 되는지부터 봅니다", 4)
    return D.slide("summary", els, D.light_bg(n),
        "[클릭] 1 있음, 2 비슷, 3 없음, 4 결론 띠.\n[셈] 14 + 17 + 14 = 45, 있음 + 비슷 = 31. 위 막대의 길이는 이 비율 그대로다.\n"
        "[있음 14] 2 · 3 · 9 · 10 · 11 · 18 · 20 · 21 · 23 · 24 · 30 · 31 · 32 · 33장.\n[비슷 17] 4 · 5 · 6 · 12 · 13 · 19 · 22 · 25 · 26 · 28 · 35 · 37 · 39 · 41 · 42 · 43 · 45장.\n[없음 14] 1 · 7 · 8 · 14 · 15 · 16 · 17 · 27 · 29 · 34 · 36 · 38 · 40 · 44장.\n"
        "[판단] 나눈 기준은 우리 것이다 — 「비슷」의 정도는 화면을 나란히 놓고 본 것이 아니다.\n" + SRC)


@D.add
def choose(n, N):
    p = "ch"; els = D.chrome(n, N, "고르는 법") + [D.H1(p, "효과는 모양이 아니라 가르칠 것으로 고릅니다")]
    tb = [("원인과 결과", "조건 바꿔 보기 · 멈추고 예측하기", "멈추고 예측하기", 1),
          ("구조와 순서", "단계별 분해 · 건물 속 펼치기 · 동선 그리기", "동선 그리기 · 입체 평면도(비슷)", 1),
          ("볼 곳 짚기", "손글씨 표시 · 사진 기사 집중 · 손전등", "스포트라이트 · 형광펜(비슷)", 1),
          ("둘을 견주기", "사진 비교 밀기 · 실제 크기 비교 · 투시 렌즈", "없음 — 두 장을 이어 넘겨서", 0),
          ("여러 팀의 움직임", "네 화면 동시 진행 · 시점 바꾸기", "3D 현장 장치(전용 교안에서만)", 0),
          ("현장에 있는 느낌", "걸어 들어가는 3D 현장 · 360도 사진", "3D 현장 장치(보기만)", 0),
          ("숫자 실감", "숫자를 사람으로 · 실제 크기 비교", "점을 도형으로 직접 그림", 0)]
    els += [T(p, 110, 236, 330, 40, "가르치려는 것", fs=26, color=MUT, weight=800, anim="fade"),
            T(p, 470, 236, 700, 40, "받은 자료가 권한 효과 (제3자 의견)", fs=26, color=MUT, weight=800, anim="fade"),
            T(p, 1200, 236, 610, 40, "지금 TAESTEP 으로", fs=26, color=ORG, weight=800, step=1, anim="fade")]
    for k, (a, b, c, ok) in enumerate(tb):
        y = 288 + k * 84
        els += [S(p, 110, y, 1700, 2, GRY2, shape="rect", radius=0, anim="fade", delay=k * 0.05),
                T(p, 110, y + 4, 340, 78, a, fs=30, color=NAVY, weight=800, valign="middle", lh=1.2, anim="fade", delay=0.05 + k * 0.05),
                T(p, 470, y + 4, 700, 78, b, fs=26, color=INK, weight=500, valign="middle", lh=1.3, anim="fade", delay=0.08 + k * 0.05),
                T(p, 1200, y + 4, 610, 78, c, fs=26, color=ORG if ok else MUT, weight=800 if ok else 600, valign="middle", lh=1.3, step=1, anim="fade", delay=k * 0.06)]
    els += D.band(p, "위 세 줄은 지금 바로 됩니다. 아래 네 줄은 다른 방법으로 돌아갑니다", 2, y=892)
    return D.slide("choose", els, D.light_bg(n),
        "[클릭] 1 오른쪽 칸(지금 TAESTEP 으로), 2 결론 띠.\n[제3자 의견] 왼쪽 두 칸은 받은 자료 46장의 「고르는 법」을 우리말로 옮긴 것이다. 그 앱을 만든 쪽의 권고이며 연구 근거는 확인하지 못했다.\n"
        "[판단] 오른쪽 칸은 우리 대조 결과다. 주황 = 지금 효과로 됨, 회색 = 없거나 전용 교안에서만.\n[같이 볼 것] 배움에 도움이 되는 표시 · 빼기의 연구 근거는 레퍼런스 029.\n" + SRC)


@D.add
def backdrop(n, N):
    p = "bg"; els = D.chrome(n, N, "갈래 ① 배경") + [D.H1(p, "멈춘 사진도 불빛과 경광등만 얹으면 살아납니다")]
    fx = [{"t": "glow", "x": 60, "y": 30, "r": 16, "c": "fire", "a": 0.75, "s": 1}, {"t": "glow", "x": 81, "y": 31, "r": 9, "c": "fire", "a": 0.7, "s": 1.3, "d": 0.4},
          {"t": "glow", "x": 41, "y": 50, "r": 7, "c": "amber", "a": 0.6, "s": 0.8, "d": 0.2}, {"t": "embers", "x": 60, "y": 34, "r": 30, "c": "fire", "a": 0.8, "s": 0.8, "n": 14},
          {"t": "smoke", "x": 50, "y": 14, "r": 44, "c": "white", "a": 0.3, "s": 0.5},
          {"t": "beacon", "x": 2.5, "y": 75, "r": 1.6, "c": "red", "a": 0.9, "s": 0.8}, {"t": "beacon", "x": 12, "y": 83, "r": 1.6, "c": "red", "a": 0.9, "s": 0.8, "d": 0.3},
          {"t": "beacon", "x": 88, "y": 84, "r": 1.6, "c": "red", "a": 0.9, "s": 0.8, "d": 0.5}]
    els += [stage(p), I(p, 110, 240, 1130, 500, FIRE, radius=18, anim="fade", dur=0.6, kb="zoom-in", kbSpeed=1.2, kbAmt=1.0, fx=fx),
            T(p, 130, 688, 420, 40, "설명용 그림 · 실제 현장 아님", fs=24, color=WHITE, weight=600, lh=1.2, fill="rgba(11,27,51,.72)", radius=8, pad=8, anim="fade", delay=0.4)]
    els += say(p, "이 사진을 천천히 당기고, 불 자리에 불빛과 불티,\n소방차 지붕에 경광등을 얹어 줘")
    els += rows(p, [("2", "살아 있는 사진", "있음", "배경 움직임(B1~B6) + 살아 있는 효과"),
                    ("3", "화재 현장 사진 살리기", "있음", "경광등 F1 · 불빛 F2 · 연기 F3 · 불티 F4"),
                    ("4", "물줄기가 흐르는 사진", "비슷", "물결 반짝임 F16 · 비 F5 — 물줄기는 없음"),
                    ("5 · 6", "3D 화재 현장 · 불꽃", "비슷", "불빛과 불티로 대신 — 불꽃을 그리지는 않음"),
                    ("1 · 7 · 8", "알갱이 · 도시 비행", "없음", "빛 알갱이로 모이기 · 도시 비행 · 알갱이 나무")])
    els += D.band(p, "효과는 사진 속 실제 불 · 차 자리에만 놓습니다. 한 장에 12개 안쪽입니다", 1, y=892)
    return D.slide("backdrop", els, D.light_bg(n),
        "[클릭] 1 결론 띠. 사진은 장이 열리면 저절로 움직인다(발표 화면에서만).\n[TAESTEP] 그림 요소의 kb: zoom-in + fx: glow(불빛) · embers(불티) · smoke(연기) · beacon(경광등). 장 배경에 넣을 때는 bg.motion + bg.fx.\n"
        "[차이] 4장 — 우리는 물결 반짝임과 비만 있고 관창에서 나가는 물줄기를 흐르게 하지는 못한다. 5 · 6장 — 사진 없이 3D 로 그리는 배경은 없다(선착대 교안의 3D 현장 장치는 그 교안 전용). 7장은 지금 영상(V1)으로 대신한다.\n"
        "[규칙] 효과 12개 안쪽은 TAESTEP 스킬의 기준이다.\n[그림] 설명용으로 만든 그림이다. 직원에게 공유할 때 실제 현장 사진처럼 쓰지 않는다.\n" + MORE + SRC)


@D.add
def letters(n, N):
    p = "lt"; els = D.chrome(n, N, "갈래 ② 글자와 등장") + [D.H1(p, "글자 효과는 내용의 성격에 맞춰 하나만 고릅니다")]
    els += [stage(p),
            T(p, 170, 268, 300, 40, "시각 · 기록은 타자기", fs=24, color=SOFT, weight=700, anim="fade"),
            T(p, 170, 306, 1010, 70, "14:32 화재 신고 접수", fs=50, color=WHITE, weight=700, font="mono", lh=1.2, step=1, anim="type"),
            T(p, 170, 388, 300, 40, "판정 · 구역은 글자 해독", fs=24, color=SOFT, weight=700, anim="fade"),
            T(p, 170, 426, 1010, 70, "판정 : 대응 1단계", fs=50, color=AMB, weight=800, font="mono", lh=1.2, step=2, anim="scramble", dur=1.2),
            T(p, 170, 508, 300, 40, "인원 · 시간은 세어 올리기", fs=24, color=SOFT, weight=700, anim="fade"),
            T(p, 170, 546, 1010, 70, '출동 인원 <span data-count="46">46</span>명', fs=50, color=WHITE, weight=800, lh=1.2, step=3, anim="fade"),
            T(p, 170, 628, 300, 40, "제목 · 핵심 문장은 초점", fs=24, color=SOFT, weight=700, anim="fade"),
            T(p, 170, 662, 1010, 66, "먼저 사람부터 확인합니다", fs=46, color=WHITE, weight=800, lh=1.2, step=4, anim="blur", dur=0.9)]
    els += say(p, "시각은 타자기로, 판정은 글자 해독으로,\n인원 숫자는 0부터 세어 올라가게 해 줘")
    els += rows(p, [("9", "글자 등장 여섯 가지", "있음", "타자기 S7 · 해독 S8 · 숫자 N1 · 초점 A9 · 글자마다 A11"),
                    ("9", "그 가운데 「빛나며 모이기」", "없음", "글자가 빛 알갱이에서 모여드는 것"),
                    ("31", "흐림 · 회전 · 깜빡임", "있음", "A9 · 3D 돌아 들어오기 A16 · 깜빡임 E4"),
                    ("10", "사진 확대 · 떠 있기", "있음", "천천히 당기기 B1 · 둥둥 G7"),
                    ("11", "유리 카드 · 빛 테두리", "있음", "반투명 카드 · 테두리 빛 G2 — 우리는 아껴 씀"),
                    ("32", "빛줄기 훑기 · 빛 스침", "있음", "빛줄기 F6 · 조준선 F17 · 사진 빛줄기 G5")])
    els += D.band(p, "한 장에 글자 효과 하나. 나머지 글은 조용히 나타나게 둡니다", 5, y=892)
    return D.slide("letters", els, D.light_bg(n),
        "[클릭] 1 타자기, 2 글자 해독, 3 숫자 세기, 4 초점, 5 결론 띠. 이 장은 네 가지를 견주려고 한 화면에 모은 것이다 — 실제 교안에서는 한 장에 하나만 쓴다.\n"
        "[TAESTEP] anim: type(S7) · scramble(S8) · blur(A9), 글 안의 숫자를 data-count 로 감싸기(N1).\n"
        "[예시] 14:32 · 대응 1단계 · 46명은 지어낸 값이다.\n[우리 규칙] 유리 카드 · 빛 테두리는 드론 · 공기호흡기 교안에서 쓰지 않기로 했다(사용자 결정). 숫자 세기는 연도 · 날짜 · 문서번호에 쓰지 않는다.\n" + MORE + SRC)


@D.add
def turns(n, N):
    p = "tr"; els = D.chrome(n, N, "갈래 ③ 장 넘김") + [D.H1(p, "이 장은 원형으로 열렸습니다. 이런 넘김은 부가 바뀔 때만 씁니다")]
    names = [("서서히", "fade"), ("밀기", "slide"), ("위로", "up"), ("덮기", "cover"), ("닦기", "wipe"), ("당기기", "zoom"),
             ("흐림", "blur"), ("이어 움직임", "morph"), ("원형 열기", "iris"), ("바로", "none")]
    els += [stage(p, fill=WHITE, stroke=LINE, sw=2)]
    for k, (a, b) in enumerate(names):
        x = 150 + (k % 5) * 212; y = 286 + (k // 5) * 190; hot = b == "iris"
        els += [S(p, x, y, 196, 160, ORG if hot else PALE, radius=12, anim="rise", dur=0.45, delay=0.05 * k),
                T(p, x, y + 30, 196, 50, a, fs=30, color=WHITE if hot else NAVY, weight=800, align="center", lh=1.2, anim="fade", delay=0.1 + 0.05 * k),
                T(p, x, y + 92, 196, 40, b, fs=24, color=WHITE if hot else MUT, weight=600, align="center", font="mono", lh=1.2, anim="fade", delay=0.1 + 0.05 * k)]
    els.append(T(p, 150, 676, 1050, 44, "여기에 같은 그림을 다음 장에서 키우는 「모핑 돋보기」, 칸 자리를 바꾸는 「모핑 재배치」가 더 있습니다", fs=24, color=MUT, weight=600, lh=1.3, anim="fade", delay=0.6))
    els += say(p, "부가 바뀌는 장만 원형으로 열고,\n나머지 장은 서서히 넘어가게 해 줘")
    els += rows(p, [("12", "장 전환 열세 가지", "비슷", "우리는 열 가지(바로 넘기기 포함) + 모핑 응용 둘"),
                    ("12", "강한 전환 다섯", "없음", "warp · card · portal · liquid · tear — 받은 자료도 구역 표지에만 쓰라고 함"),
                    ("24", "영화 오프닝", "있음", "시네마틱 표지 — 견본과 만드는 법은 022")], gap=150)
    els += D.band(p, "넘김이 눈에 띌수록 내용은 덜 기억됩니다. 기본은 서서히입니다", 1, y=892)
    return D.slide("turns", els, D.light_bg(n),
        "[클릭] 1 결론 띠. 이 장으로 넘어올 때 원형 열기(T12)가 한 번 보인다.\n[TAESTEP] 교안 기본은 transition, 장마다 다르게는 그 장의 tr. 값: fade · slide · up · cover · wipe · zoom · blur · morph · iris · none.\n"
        "[제3자 의견] 「강한 전환은 구역 표지에만」은 받은 자료의 원칙이다. 결론 띠의 「덜 기억된다」는 우리 판단이며 잰 값이 아니다.\n"
        "[같이 볼 것] 한 장처럼 이어 넘기는 모핑은 레퍼런스 004, 넘김 빠르기는 002.\n" + SRC, tr="iris")


@D.add
def point(n, N):
    p = "pt"; els = D.chrome(n, N, "갈래 ④ 짚어 주기") + [D.H1(p, "볼 곳 하나만 밝히면 설명이 절반으로 줄어듭니다")]
    els += [stage(p), I(p, 110, 240, 1130, 500, FIRE, radius=18, anim="fade", dur=0.6),
            S(p, 420, 440, 330, 230, "none", shape="round", radius=16, stroke=ORG, sw=5, spot=0.72, step=1, exit=3, anim="fade", dur=0.6),
            T(p, 770, 470, 300, 56, "무너진 가운데", fs=32, color=WHITE, weight=800, lh=1.2, step=1, exit=3, anim="fade", delay=0.3),
            T(p, 770, 528, 420, 120, "진입 전에 <mark>붕괴 범위</mark>부터<br>봅니다", fs=30, color=WHITE, weight=700, lh=1.45, step=2, exit=3, anim="fade", emph="mark", emphAt=2),
            S(p, 420, 440, 330, 230, "none", shape="round", radius=16, stroke=ORG, sw=5, step=3, anim="fade", dur=0.3)]
    els += say(p, "무너진 가운데만 밝게 남기고 나머지는 어둡게,\n다음 클릭에 「붕괴 범위」를 형광펜으로 칠해 줘")
    els += rows(p, [("18", "사진 · 기사 집중", "있음", "스포트라이트 G1 — 도형 바깥을 어둡게"),
                    ("28", "손전등", "비슷", "정해 둔 자리만 밝힘 — 마우스를 따라가지 않음"),
                    ("37", "손글씨 표시", "비슷", "형광펜 E5 · 밑줄 E6 — 손으로 그린 동그라미 · 화살표 · 가위표는 없음"),
                    ("19", "사진 모음판", "비슷", "모핑 돋보기 T10 — 누른 자리에서 커지지는 않음")], gap=150)
    els += D.band(p, "밝히는 곳은 한 장에 하나. 두 곳을 밝히면 아무 곳도 안 보입니다", 3, y=892)
    return D.slide("point", els, D.light_bg(n),
        "[클릭] 1 스포트라이트(가운데만 밝게), 2 형광펜, 3 어둠을 걷고 결론 띠.\n[TAESTEP] 도형의 spot: 0.72(바깥을 덮는 어둠의 세기) — 그 도형보다 뒤에 놓은 요소만 밝게 남는다. 글 안 낱말은 mark 로 감싸고 emph: mark.\n"
        "[차이] 28장 손전등은 발표자가 마우스로 비추는 방식이라고 요약돼 있다 — 우리는 미리 정한 자리만 된다. 37장은 손글씨 느낌의 선으로 그리는 표시다 — 레퍼런스 023 에 밑줄 · 마커 시연 화면이 있지만 엔진 효과는 아니다.\n"
        "[판단] 「절반으로」 · 「하나만」은 우리 경험에 따른 말이며 잰 값이 아니다. 표시의 효과에 대한 연구는 레퍼런스 029.\n[그림] 설명용 그림(실제 현장 아님). 붕괴 지점 표시는 시연용이다.\n" + SRC)


@D.add
def flow(n, N):
    p = "fl"; els = D.chrome(n, N, "갈래 ⑤ 흐름과 시간") + [D.H1(p, "경과는 띠로 깔고, 지금 말하는 칸만 색을 바꿉니다")]
    cells = [("14:32", "신고 접수"), ("14:38", "선착대 도착"), ("14:41", "지휘권 선언"), ("14:55", "대응 1단계"), ("15:20", "초진")]
    els += [stage(p), T(p, 170, 268, 700, 40, "사고 경과 (지어낸 예시)", fs=24, color=SOFT, weight=700, anim="fade")]
    for k, (t, d) in enumerate(cells):
        x = 170 + k * 204; hot = k == 2
        els += [S(p, x, 330, 192, 150, DK, radius=10, stroke="#8FA0BC", sw=2, step=1, anim="left", dur=0.45, delay=k * 0.15),
                T(p, x, 346, 192, 56, t, fs=38, color=WHITE, weight=800, align="center", font="mono", lh=1.2, step=1, anim="fade", delay=0.1 + k * 0.15),
                T(p, x, 410, 192, 50, d, fs=26, color=SOFT, weight=600, align="center", lh=1.2, step=1, anim="fade", delay=0.1 + k * 0.15)]
        if hot:
            els += [S(p, x, 330, 192, 150, ORG, radius=10, step=2, anim="fade", dur=0.4),
                    T(p, x, 346, 192, 56, t, fs=38, color=WHITE, weight=800, align="center", font="mono", lh=1.2, step=2, anim="fade"),
                    T(p, x, 410, 192, 50, d, fs=26, color=WHITE, weight=800, align="center", lh=1.2, step=2, anim="fade")]
    els += [T(p, 170, 530, 640, 180, "도착해서 지휘권을 선언하기까지<br>이 시간을 실제로 기다려 봅니다", fs=34, color=WHITE, weight=700, lh=1.5, step=3, anim="fade"),
            dict(id=D.nid(p), type="widget", kind="countdown", x=930, y=510, w=210, h=210, sec=10, unit="초", look="dark", step=3, anim="fade")]
    els += say(p, "경과를 다섯 칸 띠로 놓고 지휘권 선언 칸만 주황으로,\n다음 클릭에 10초 초시계를 띄워 줘")
    els += rows(p, [("20", "사고 경과 띠", "있음", "단계 카드 차례로(C4) + 한 칸만 강조색"),
                    ("21", "체감 시계", "있음", "초시계 장치 — 나타나는 클릭에 시작"),
                    ("30", "동선 그리기", "있음", "경로 따라 움직이기 A15 — 시연은 039 「따라가는 길」"),
                    ("23", "영상 멈춤 지점", "있음", "클릭하면 영상이 멈추고 설명이 나옴 — 공기호흡기 교안 24장")], gap=150)
    els += D.band(p, "시간은 말로 하지 않고 실제로 기다리게 할 때 기억에 남습니다", 4, y=892)
    return D.slide("flow", els, D.light_bg(n),
        "[클릭] 1 경과 띠, 2 한 칸 강조, 3 초시계 시작(10초), 4 결론 띠.\n[TAESTEP] 카드 anim: left 를 delay 로 차례로, 강조 칸은 같은 자리에 주황 카드를 다음 클릭에 얹는다. 초시계는 widget countdown(sec 10).\n"
        "[예시] 시각과 단계는 모두 지어낸 것이다. 실제 사례를 넣을 때는 기사 · 보고서로 확인하고 실명은 넣지 않는다(레퍼런스 034).\n"
        "[주의] 영상 멈춤은 발표 화면의 기능이고 편집 화면에서 따로 누르는 단추는 확인하지 못했다 — 넣을 때는 Claude 에게 시킨다.\n[판단] 결론 띠는 우리 의견이다.\n" + SRC)


@D.add
def versus(n, N):
    p = "vs"; els = D.chrome(n, N, "갈래 ⑥ 견주기와 숫자") + [D.H1(p, "밀어서 견주는 화면은 아직 없습니다. 지금은 두 장으로 넘깁니다")]
    els += [stage(p, fill=WHITE, stroke=LINE, sw=2),
            T(p, 150, 262, 700, 40, "이런 모습입니다 — 움직이지 않는 그림", fs=24, color=MUT, weight=700, anim="fade"),
            S(p, 150, 316, 525, 380, GRY2, shape="rect", radius=0, anim="fade", delay=0.1), S(p, 675, 316, 525, 380, PALE, shape="rect", radius=0, stroke=LINE, sw=2, anim="fade", delay=0.1),
            T(p, 150, 316, 525, 380, "잘못된 예", fs=44, color=MUT, weight=800, align="center", valign="middle", lh=1.2, anim="fade", delay=0.2),
            T(p, 675, 316, 525, 380, "바른 예", fs=44, color=NAVY, weight=800, align="center", valign="middle", lh=1.2, anim="fade", delay=0.2),
            S(p, 671, 300, 8, 412, ORG, shape="rect", radius=0, anim="wipe", dur=0.5, delay=0.3),
            S(p, 641, 472, 68, 68, ORG, shape="ellipse", anim="pop", dur=0.4, delay=0.5),
            T(p, 641, 472, 68, 68, "↔", fs=36, color=WHITE, weight=900, align="center", valign="middle", lh=1.0, anim="fade", delay=0.6)]
    els += say(p, "잘못된 예 장을 복제해서 바른 예로 바꾸고,\n두 장 사이를 이어 움직이게(모핑) 넘겨 줘")
    els += rows(p, [("17", "사진 비교 밀기", "없음", "가운데 손잡이를 밀어 전 · 후를 견줌"),
                    ("29", "투시 렌즈", "없음", "같은 사진 위에 다른 모습을 렌즈로 — 열화상 느낌은 연출"),
                    ("44", "실제 크기 비교", "없음", "사람 → 문 → 소방차 → 건물 순으로 크기 실감"),
                    ("42", "숫자를 사람으로", "비슷", "점을 도형으로 직접 그림 — 시연은 047")], gap=150)
    els += D.band(p, "넣을 만한 첫 후보는 사진 비교 밀기입니다 (우리 판단)", 1, y=892)
    return D.slide("versus", els, D.light_bg(n),
        "[클릭] 1 결론 띠. 왼쪽 그림은 사진 비교 밀기가 어떤 모습인지 직접 그린 것이고 움직이지 않는다.\n[지금 하는 법] 장을 복제해 내용을 바꾸고 tr: morph(T8) — 같은 자리 요소가 이어 바뀐다. 숫자 전 · 후는 N8.\n"
        "[주의] 29장 투시 렌즈의 열화상 느낌은 받은 자료도 「연출」이라고 밝혔다. 실제 열화상 판독을 가르칠 때는 실제 영상을 쓴다.\n"
        "[판단] 첫 후보를 고른 까닭 — 잘못된 자세 ↔ 바른 자세, 훈련 전 ↔ 후처럼 우리 교안에 쓸 자리가 가장 많다. 넣을지는 사용자가 정한다.\n" + SRC)


@D.add
def depth(n, N):
    p = "dp"; els = D.chrome(n, N, "갈래 ⑦ 깊이와 카메라") + [D.H1(p, "깊이는 앞 · 뒤 층의 빠르기 차이로 만듭니다")]
    els += [stage(p, fill="#0B1B33")]
    for k, (x, w, h) in enumerate([(190, 150, 230), (380, 210, 300), (640, 160, 200), (850, 240, 270)]):
        els.append(S(p, x, 610 - h, w, h, "#22395E", shape="rect", radius=4, anim="fade", dur=0.5, par=0.6))
    for k, (x, w, h) in enumerate([(130, 260, 190), (560, 330, 240), (960, 220, 170)]):
        els.append(S(p, x, 660 - h, w, h, "#3A5687", shape="rect", radius=4, anim="fade", dur=0.5, par=1.6))
    els += [S(p, 110, 660, 1130, 80, "#061020", shape="rect", radius=0, anim="fade"),
            S(p, 300, 618, 250, 74, ORG, radius=12, anim="fade", dur=0.5, par=3), S(p, 330, 680, 46, 46, "#10151F", shape="ellipse", anim="fade", par=3), S(p, 480, 680, 46, 46, "#10151F", shape="ellipse", anim="fade", par=3),
            T(p, 150, 262, 500, 40, "뒤 건물 · 앞 건물 · 차량 (도형)", fs=24, color=SOFT, weight=700, anim="fade")]
    els += say(p, "뒤 건물은 느리게, 앞 건물은 조금 빠르게,\n차량은 가장 빠르게 들어오도록 층 빠르기를 줘")
    els += rows(p, [("25", "입체 사진", "비슷", "층 빠르기 G10 · 오려 낸 층 F14 — 장이 열릴 때 한 번만 움직임"),
                    ("26", "카메라 이동", "비슷", "장 복제 + 모핑 돋보기 T10 — 한 장 안에서는 안 됨"),
                    ("27", "초점 이동", "없음", "앞 인물에서 뒤 인물로 초점이 옮겨 감"),
                    ("24", "영화 오프닝", "있음", "시네마틱 표지 — 022")], gap=150)
    els += D.band(p, "사진으로 할 때는 앞에 있는 것을 따로 오려 낸 그림이 한 장 더 필요합니다", 1, y=892)
    return D.slide("depth", els, D.light_bg(n),
        "[클릭] 1 결론 띠. 장이 열릴 때 세 층이 다른 거리에서 제자리로 온다(다시 보려면 앞 장으로 갔다 온다).\n[TAESTEP] 요소의 par(-3~3) + 장의 parAmt(거리) · parDur(초). 사진은 bg.fx 의 layer(오려 낸 투명 그림)로.\n"
        "[차이] 받은 자료의 입체 사진은 앞 · 뒤 층이 계속 다른 속도로 움직인다고 요약돼 있다 — 우리 것은 열릴 때 한 번이다.\n[같이 볼 것] 층 빠르기의 견본은 레퍼런스 022 「엔진으로 직접 보기」.\n" + SRC,
        parAmt=140, parDur=7, tr="fade")


@D.add
def solid(n, N):
    p = "sd"; els = D.chrome(n, N, "갈래 ⑧ 입체와 여러 팀") + [D.H1(p, "장비는 살짝 기울여 입체감만 줍니다. 한 바퀴 돌리기는 없습니다")]
    els += [stage(p), I(p, 300, 256, 700, 468, "media/drone-m30t-dark.jpg", radius=14, anim="zoom", dur=0.7, idle="tilt", idleA=0.7, idleP=6)]
    els += say(p, "드론 사진이 나온 뒤 천천히 입체로 기울었다\n돌아오게 해 줘")
    els += rows(p, [("45", "장비 돌려 보기", "비슷", "기울기 G9 — 각도별 이름표는 없음"),
                    ("43 · 39", "건물 속 · 3D 현장", "비슷", "입체 평면도 · 3D 현장 장치 — 전용 교안에서, 보기만"),
                    ("41", "시점 바꾸기", "비슷", "3D 현장 장치의 카메라 바꾸기"),
                    ("36", "단계별 분해", "없음", "부품이 떨어지며 이름표가 붙음"),
                    ("40", "네 화면 동시 진행", "없음", "지휘 · 진압 · 구조 · 구급을 같은 시각 막대로")])
    els += D.band(p, "입체 장치는 교안마다 따로 만든 것입니다. 다른 교안에 그대로 옮겨 쓰지 못합니다", 1, y=892)
    return D.slide("solid", els, D.light_bg(n),
        "[클릭] 1 결론 띠. 사진은 나온 뒤 6초마다 한 번 기울었다 돌아온다.\n[TAESTEP] 그림 요소의 idle: tilt(G9), idleA 세기 · idleP 주기.\n"
        "[차이] 3D 현장 장치(firstin3d)는 「실기평가표 해설」 전용, 입체 평면도(floor3d)는 그 장치를 넣은 교안에서만 돈다. 걸어 다니거나 층을 펼치는 조작은 확인하지 못했다.\n"
        "[그림] 드론 사진은 드론 교안에서 쓰는 기종 그림이다.\n[주의] 계속 움직이는 효과(idle)는 한 장에 한 곳만 — 프로필 교안에서 정한 기준이다.\n" + SRC)


@D.add
def sim(n, N):
    p = "si"; els = D.chrome(n, N, "갈래 ⑨ 모의와 체험") + [D.H1(p, "모의 화면은 원리를 보이는 그림입니다. 측정값이 아닙니다")]
    fx = [{"t": "smoke", "x": 30, "y": 30, "r": 40, "c": "white", "a": 0.55, "s": 0.6}, {"t": "smoke", "x": 62, "y": 24, "r": 46, "c": "white", "a": 0.5, "s": 0.4, "d": 0.6},
          {"t": "smoke", "x": 82, "y": 34, "r": 30, "c": "white", "a": 0.45, "s": 0.7, "d": 1.1}, {"t": "glow", "x": 14, "y": 84, "r": 12, "c": "fire", "a": 0.7, "s": 1}]
    els += [stage(p, fill="#0A1423"), I(p, 110, 240, 1130, 500, "media/drone2nd-dark-bg.jpg", radius=18, anim="fade", dur=0.5, alpha=0.7, fx=fx),
            T(p, 170, 600, 1000, 110, "연기 효과는 스스로 흐를 뿐,<br>손으로 저어도 흩어지지 않습니다", fs=34, color=WHITE, weight=700, lh=1.45, anim="fade", delay=0.4)]
    els += say(p, "어두운 바탕 위쪽에 연기를 세 군데,\n왼쪽 아래에 불빛을 하나 얹어 줘")
    els += rows(p, [("35", "살아 있는 연기", "비슷", "연기 F3 — 저어도 반응하지 않음"),
                    ("22", "대피 모의", "비슷", "교안 전용 모의 장치는 있음(다수사상자 흐름) — 대피용은 없음"),
                    ("34", "조건 바꿔 보기", "없음", "문을 열고 닫으면 연기 흐름이 달라짐"),
                    ("38", "360도 사진", "없음", "돌려 보며 위험한 곳을 찾음")], gap=150)
    els += D.band(p, "연기 · 대피를 숫자로 말해야 할 때는 실험 · 연구 자료를 따로 붙입니다", 1, y=892)
    return D.slide("sim", els, D.light_bg(n),
        "[클릭] 1 결론 띠.\n[TAESTEP] 그림 요소(또는 장 배경)의 fx: smoke · glow.\n[제3자 의견] 받은 자료도 대피 모의를 「개념 그림 — 측정값 아님」이라고 밝혔다.\n"
        "[주의] 절차 · 자세처럼 정확해야 하는 장면은 모의 그림으로 가르치지 않고 공식 교재 · 실제 영상을 쓴다(우리 규칙).\n[같이 볼 것] 연기층이 위에서 두꺼워지는 그림은 039 「속을 보여 주기」.\n" + SRC)


@D.add
def klass(n, N):
    p = "kl"; els = D.chrome(n, N, "갈래 ⑩ 수업 도구") + [D.H1(p, "박자와 초시계는 있습니다. 뽑기와 집계는 없습니다")]
    els += [stage(p, fill=WHITE, stroke=LINE, sw=2),
            T(p, 150, 262, 500, 40, "가슴압박 박자 (예시 값 분당 110회)", fs=24, color=MUT, weight=700, anim="fade"),
            dict(id=D.nid(p), type="widget", kind="metronome", x=160, y=350, w=520, h=290, bpm=110, cap="박자 예시", anim="fade"),
            T(p, 790, 262, 400, 40, "생각할 시간", fs=24, color=MUT, weight=700, step=1, anim="fade"),
            dict(id=D.nid(p), type="widget", kind="countdown", x=830, y=350, w=290, h=290, sec=15, unit="초", step=1, anim="fade")]
    els += say(p, "왼쪽에 분당 110회 메트로놈,\n클릭하면 오른쪽에 15초 초시계가 돌게 해 줘")
    els += rows(p, [("13", "가슴압박 박자 연습", "비슷", "메트로놈 장치 — 누른 박자의 판정은 없음"),
                    ("33", "멈추고 예측하기", "있음", "질문 → 초시계 → 정답 공개(C5) — 견본은 038 · 034"),
                    ("14", "이름 뽑기 · 조 편성", "없음", "명단은 개인정보 — 넣더라도 그 기기에만"),
                    ("15", "손들기 집계 · 점수판", "없음", "지금은 손을 들게 하고 말로 셈"),
                    ("16", "심전도 리듬 바꿔 보기", "없음", "파형은 공식 자료로 확인해야 함")])
    els += D.band(p, "수업 도구는 꾸밈이 아닙니다. 실습 시간을 줄여 주는 것만 넣습니다", 2, y=892)
    return D.slide("klass", els, D.light_bg(n),
        "[클릭] 1 초시계 시작(15초), 2 결론 띠. 메트로놈은 장이 열리면 박자대로 움직이고, 소리는 단추를 눌러야 난다.\n[TAESTEP] widget metronome(bpm · cap) · widget countdown(sec).\n"
        "[확인 필요] 분당 110회는 장치의 기본값을 그대로 쓴 예시다. 실제 교육의 압박 속도는 심폐소생술 교안의 근거(대한심폐소생협회 가이드라인)를 따른다 — 이 교안에서 원문을 다시 대조하지는 않았다.\n"
        "[차이] 13장은 눌러서 박자를 맞춰 보는 화면이라고 요약돼 있다 — 우리는 보여 주기만 한다. 15장 집계는 레퍼런스 038 기록에도 「엔진에 없음」으로 적혀 있다.\n" + SRC)


@D.add
def missing(n, N):
    p = "ms"; els = D.chrome(n, N, "없는 효과") + [D.H1(p, "없는 14가지 가운데 수업에 바로 쓰일 것부터 고릅니다")]
    it = [("17", "사진 비교 밀기", 1), ("15", "손들기 집계 · 점수판", 0), ("14", "이름 뽑기 · 조 편성", 0), ("44", "실제 크기 비교", 0), ("29", "투시 렌즈", 0),
          ("36", "단계별 분해", 0), ("40", "네 화면 동시 진행", 0), ("34", "조건 바꿔 보기", 0), ("16", "심전도 리듬", 0), ("38", "360도 사진", 0),
          ("27", "초점 이동", 0), ("1", "빛 알갱이로 모이기", 0), ("7", "도시 비행 장면", 0), ("8", "빛 알갱이 나무", 0)]
    for k, (no, t, hot) in enumerate(it):
        x = 110 + (k % 5) * 344; y = 250 + (k // 5) * 124
        els += [D.card(p, x, y, 324, 104, radius=12, stroke=ORG if hot else LINE, sw=4 if hot else 2, anim="rise", dur=0.4, delay=0.04 * k),
                T(p, x + 18, y, 66, 104, no, fs=32, color=ORG if hot else MUT, weight=900, valign="middle", lh=1.0, anim="fade", delay=0.05 + 0.04 * k),
                T(p, x + 84, y, 232, 104, t, fs=26, color=NAVY, weight=700, valign="middle", lh=1.25, anim="fade", delay=0.05 + 0.04 * k)]
    els += [T(p, 110, 640, 1700, 44, "먼저 넣을 만한 것 (우리 판단)", fs=28, color=ORG, weight=800, step=1, anim="fade")]
    pick = [("17 사진 비교 밀기", "잘못된 예 ↔ 바른 예,<br>훈련 전 ↔ 후"), ("37 손글씨 표시", "지금은 형광펜 · 밑줄만.<br>동그라미 · 화살표를 더함"), ("13 박자 판정", "메트로놈에 「누른 박자가<br>맞는지」를 더함")]
    for k, (a, b) in enumerate(pick):
        x = 110 + k * 574
        els += [T(p, x, 694, 554, 50, a, fs=32, color=NAVY, weight=800, lh=1.2, step=1, anim="rise", dur=0.4, delay=0.1 * k),
                T(p, x, 746, 554, 110, b, fs=26, color=INK, weight=500, lh=1.45, step=1, anim="fade", delay=0.1 + 0.1 * k)]
    els += D.band(p, "이 교안은 아무것도 엔진에 넣지 않았습니다. 고르신 것만 넣습니다", 2, y=892)
    return D.slide("missing", els, D.light_bg(n),
        "[클릭] 1 먼저 넣을 만한 것, 2 결론 띠.\n[판단] 세 가지를 고른 기준은 「우리 교안에 쓸 자리가 많은가」다. 37 · 13은 「비슷」에 든 것을 채우는 일이라 위 14칸에는 없다.\n"
        "[주의] 14 이름 뽑기는 명단이 개인정보라 저장소에 올리지 않고 그 기기에만 두어야 한다. 16 심전도는 파형이 틀리면 안 되므로 공식 교재 대조가 먼저다.\n"
        "[기록] 이 14가지는 docs/reference-deck-log.md 의 「엔진에 없는 효과(제안)」 칸에 올렸다.\n" + SRC)


@D.add
def rules(n, N):
    p = "ru"; els = D.chrome(n, N, "쓰는 원칙 · 하지 말 것") + [D.H1(p, "효과는 아껴 쓸 때만 효과가 있습니다")]
    els += [T(p, 110, 236, 820, 44, "받은 자료의 원칙 (제3자 의견)", fs=28, color=NAVY, weight=800, anim="fade"), T(p, 990, 236, 820, 44, "우리가 더하는 것 — 하지 말 것", fs=28, color=RED, weight=800, anim="fade")]
    a = ["한 장에 효과 하나", "한 강의에 서너 번", "강한 효과는 표지 · 구역 표지에만", "내용과 상관없는 꾸밈은 넣지 않는다"]
    b = ["절차 · 자세를 모의 그림으로 가르치기", "만든 장면을 실제 현장 사진처럼 쓰기", "명단을 공개된 곳에 올리기 (이름 뽑기)", "남의 효과 코드 · 그림을 그대로 옮기기"]
    for k in range(4):
        y = 294 + k * 142
        els += [D.card(p, 110, y, 820, 122, step=1, anim="rise", dur=0.5, delay=0.08 * k),
                T(p, 140, y, 60, 122, str(k + 1), fs=44, color=ORG, weight=900, valign="middle", lh=1.0, step=1, anim="fade", delay=0.1 + 0.08 * k),
                T(p, 206, y, 700, 122, a[k], fs=32, color=NAVY, weight=700, valign="middle", lh=1.35, step=1, anim="fade", delay=0.1 + 0.08 * k),
                D.card(p, 990, y, 820, 122, step=2, anim="rise", dur=0.5, delay=0.08 * k),
                T(p, 1014, y + 31, 60, 60, "×", fs=38, color=RED, weight=900, align="center", valign="middle", lh=1.0, step=2, anim="fade", delay=0.1 + 0.08 * k),
                T(p, 1086, y, 700, 122, b[k], fs=31, color=INK, weight=600, valign="middle", lh=1.35, step=2, anim="fade", delay=0.1 + 0.08 * k)]
    els += D.band(p, "넣기 전에 묻습니다. 이 효과를 빼면 무엇을 못 가르치는가", 3, y=892)
    return D.slide("rules", els, D.light_bg(n),
        "[클릭] 1 받은 자료의 원칙, 2 우리가 더하는 것, 3 결론 띠.\n[제3자 의견] 왼쪽 네 줄은 받은 자료 46 · 47장의 원칙을 우리말로 줄인 것이다. 「서너 번」의 근거는 그 자료에 없었다.\n"
        "[우리 규칙] 오른쪽은 CLAUDE.md 와 사용자 지침에서 가져왔다 — 정확해야 하는 장면은 공식 교재 · 실제 사진, 만든 그림은 설명용임을 밝힘, 개인정보는 공개 저장소에 올리지 않음.\n"
        "[같이 볼 것] 얼마나 빠르게 · 언제 넣나는 레퍼런스 002, 배움에 남는 표시는 029.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "이름과 코드로 견준 결과입니다. 화면을 나란히 본 것은 아닙니다")]
    rws = [("바탕 자료", "사용자가 준 「효과 견본」 47장(다른 교안 앱) — 이름 · 갈래 · 쓰임만 우리말로 옮김", NAVY),
           ("직접 확인", "TAESTEP 효과 표(코드 A · E · T · B · F · G · W · N · S)와 엔진의 장치 이름", ORG),
           ("직접 확인", "이 교안의 시연 — 모두 지금 있는 효과로 만들어 네 가지 화면 크기에서 띄워 봄", ORG),
           ("제3자 의견", "고르는 법 표 · 쓰는 원칙 네 줄 — 받은 자료를 만든 쪽의 권고", NAVY),
           ("우리 판단", "있음 14 · 비슷 17 · 없음 14 나누기, 먼저 넣을 만한 세 가지, 결론 띠", MUT),
           ("지어낸 예시", "시연 속 시각 · 인원 · 단계. 화재 사진은 설명용 그림", MUT)]
    for k, (kind, t, c) in enumerate(rws):
        y = 236 + k * 92
        els += [D.tag(p, 110, y + 18, 190, kind, fill=c, step=1, anim="fade", delay=k * 0.06),
                T(p, 330, y, 1480, 76, t, fs=27, color=INK, weight=600, valign="middle", lh=1.35, step=1, anim="fade", delay=0.05 + k * 0.06),
                S(p, 110, y + 83, 1700, 2, GRY2, shape="rect", radius=0, step=1, anim="fade", delay=k * 0.06)]
    els.append(T(p, 110, 800, 1700, 76, "못 한 것: 받은 자료의 화면 띄워 보기 · 효과 하나씩 나란히 돌려 보기 · 그 자료를 공개해도 되는지 확인(그래서 코드와 그림은 싣지 않음)", fs=26, color=RED, weight=700, lh=1.4, step=1, anim="fade", delay=0.5))
    els += D.band(p, "「비슷」으로 적은 17가지는 실제로 써 보면 판정이 바뀔 수 있습니다", 2, y=892)
    return D.slide("sources", els, D.light_bg(n),
        "[클릭] 1 표, 2 결론 띠.\n[바탕] docs/ryupt-효과-견본-요약.md (2026. 12. 29. 통합 세션이 원본을 읽고 추린 요약). 이 교안은 그 요약만 보고 만들었다 — 원본 문서 · 코드 · 그림은 보지 않았다.\n"
        "[대조한 곳] docs/TAESTEP-모션-레퍼런스.md · .claude/skills/taestep/SKILL.md · taestep/ts/engine.js 의 장치 이름 · docs/reference-deck-log.md (2026. 12. 29. 확인).\n"
        "[확인한 화면] 1920×1080 · 1366×768 · 844×390 · 390×844(검사용 크롬). 실제 휴대전화 · 사파리 · 빔프로젝터는 확인하지 못했다.\n" + SRC)


if __name__ == "__main__":
    D.save()
