#!/usr/bin/env python3
# 레퍼런스 020 · 모션 브리프 — 2026-12-25 (사용자 요청: duonedu.net 강의실 「모션 브리프로 예시 만들기」를 슬라이드 레퍼런스로, 보고 이해하기 쉽게)
# 자료: 두온교육 강의실 learn.html#mbrief + js/motion-brief.js(칸 이름 · 고르는 값 · 예시 3개 · 프롬프트 틀) — 2026-12-25 원문을 직접 읽음.
# 움직이는 예시 3개(taestep/media/mbrief/reveal-*.html)는 그 브리프 3개를 받아 이 교안에서 새로 만든 것(원 사이트의 완성 예시를 옮기지 않음).
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
import os
from lib import *

D = Deck("020", "레퍼런스 020 · 모션 브리프 — 네 묶음 열한 칸으로 움직이는 화면 주문하기",
         "칸을 채우면 프롬프트가 되고, 프롬프트를 붙여 넣으면 이름이 나타나는 짧은 영상이 됩니다 — 예시 3개를 직접 만들어 봄", "레퍼런스 020 · 모션 브리프")
T, S, L = D.T, D.S, D.L
GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E7A4F"
BASE = os.environ.get("MB_BASE", "https://llxodmll-beep.github.io/test901227") + "/taestep/media/mbrief/"
SRC = "[출처] 두온교육 강의실 「모션 브리프로 예시 만들기」(duonedu.net/edu/26/12/17-fire/learn.html#mbrief) — 2026-12-25 원문과 그 화면의 프롬프트 틀을 직접 읽음."
SCOPE = ("[확인 범위] 칸 이름 · 고르는 값 · 예시 세 개의 칸 내용 · 프롬프트 문장 · 「막혔을 때」는 원문 그대로. "
         "움직이는 예시 세 개 · 스토리라인 세 개 · 「쓰는 요령」 · 시간 줄 · 우리 업무 예시는 이 교안에서 새로 만든 것(우리 판단). 클로드의 결과는 매번 다르다(원문도 그렇게 밝힘).")


def embed(p, x, y, w, h, name, **kw):
    e = dict(id=D.nid(p), type="embed", x=x, y=y, w=w, h=h, url=BASE + "reveal-%s.html" % name, poster="media/mbrief/poster-%s.jpg" % name, autoplay=True, radius=12)
    e.update(kw); return e


def fields(p, rows, y0=250, rh=200):
    """칸 설명 줄 — 칸 이름 | 예시 값(119안전센터) | 쓰는 요령"""
    els = [T(p, 110, y0 - 2, 300, 40, "칸 이름", fs=24, color=MUT, weight=700),
           T(p, 440, y0 - 2, 640, 40, "예시 「119안전센터 소개」에 든 값", fs=24, color=MUT, weight=700),
           T(p, 1130, y0 - 2, 680, 40, "쓰는 요령 (우리 판단)", fs=24, color=MUT, weight=700)]
    for k, (name, val, tip) in enumerate(rows):
        y = y0 + 48 + k * rh; st = k + 1
        els += [D.card(p, 110, y, 1700, rh - 18, step=st, anim="rise", dur=0.5),
                S(p, 110, y, 12, rh - 18, ORG, shape="rect", radius=0, step=st, anim="fade"),
                T(p, 146, y, 280, rh - 18, name, fs=36, color=NAVY, weight=900, valign="middle", lh=1.2, step=st, anim="fade", delay=0.1),
                D.code(p, 440, y + 20, 650, rh - 58, val, fs=25, valign="middle", step=st, anim="fade", delay=0.15),
                T(p, 1130, y, 660, rh - 18, tip, fs=26, color=INK, weight=600, valign="middle", lh=1.4, step=st, anim="fade", delay=0.2)]
    return els


# ------------------------------------------------------------------ 1 표지
@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 020 · AI 모션 · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1000, 380, "칸을 채우면<br>움직이는 화면이<br>됩니다", fs=96, color=WHITE, weight=900, lh=1.2, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 650, 1050, 100, "모션 브리프 — 네 묶음 열한 칸으로<br>이름이 나타나는 짧은 영상(브랜드 리빌)을 주문하는 법", fs=30, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    for k, (no, s) in enumerate([("1", "브랜드"), ("2", "영상 스펙"), ("3", "콘셉트"), ("4", "톤 & 모션")]):
        y = 250 + k * 130; dl = round(0.7 + k * 0.18, 2)
        els += [S(p, 1250, y, 560, 104, "#132A4E", radius=14, stroke="#34496E", sw=2, anim="rise", dur=0.5, delay=dl),
                T(p, 1276, y + 22, 60, 60, no, fs=30, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=30, pad=0, lh=1.0, anim="fade", delay=dl + 0.1),
                T(p, 1360, y, 430, 104, s, fs=38, color=WHITE, weight=800, valign="middle", lh=1.1, anim="fade", delay=dl + 0.1)]
    els += [T(p, 1250, 784, 560, 44, "↓ 프롬프트 한 편 ↓ 움직이는 예시 파일", fs=26, color="#FFB37A", weight=700, align="center", anim="fade", delay=1.6),
            T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 · 보고 · 영상 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9)]
    return D.slide("cover", els, D.dark_bg(),
        "[표지] 사용자 요청(2026-12-25): 두온교육 강의실의 「모션 브리프로 예시 만들기」를 슬라이드 레퍼런스로, 보고 이해하기 쉽게.\n"
        "[이 교안] ① 모션 브리프가 무엇인지 ② 열한 칸을 어떻게 채우는지 ③ 예시 브리프 세 개로 실제 움직이는 화면을 만들어 본 결과 ④ 막혔을 때 ⑤ 우리 업무에 옮긴 브리프.\n"
        "[함께 볼 것] 레퍼런스 019 「화면 품질 점검표 10」 — 같은 강의실의 바로 다음 쪽. 만든 화면은 그 점검표로 살핀다.\n"
        "[앞 회차와 다른 점] 001 은 AI 영상의 카메라 말, 002 는 슬라이드 모션의 시간이었다. 이 교안은 「이름이 나타나는 짧은 영상」을 칸 채우기로 주문하는 틀이다.\n" + SRC + "\n" + SCOPE, tr="fade")


# ------------------------------------------------------------------ 2 한 장 요약
@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 모션 브리프란") + [D.H1(p, "모션 브리프는 영상을 말로 주문하는 주문서입니다")]
    gs = [("1", "브랜드", "브랜드명 · 한 줄 소개 · 키워드", "3칸"), ("2", "영상 스펙", "길이 · 비율 · 색상 · 사운드", "4칸"),
          ("3", "콘셉트", "아이디어 (비워도 됨)", "1칸"), ("4", "톤 & 모션", "레퍼런스 · 서체 · 피할 것", "3칸")]
    for k, (no, t, d, c) in enumerate(gs):
        y = 250 + k * 156; dl = round(k * 0.1, 2)
        els += [D.card(p, 110, y, 760, 138, step=1, anim="rise", dur=0.5, delay=dl),
                T(p, 134, y + 39, 60, 60, no, fs=30, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=30, pad=0, lh=1.0, step=1, anim="fade", delay=dl + 0.1),
                T(p, 216, y + 20, 440, 50, t, fs=36, color=NAVY, weight=900, lh=1.2, step=1, anim="fade", delay=dl + 0.1),
                T(p, 216, y + 78, 520, 40, d, fs=25, color=INK, weight=500, lh=1.3, step=1, anim="fade", delay=dl + 0.15),
                T(p, 720, y + 39, 130, 60, c, fs=34, color=ORG, weight=900, align="right", valign="middle", lh=1.0, step=1, anim="fade", delay=dl + 0.15)]
    els += [L(p, 890, 548, 90, 0, step=2, anim="wipe", dur=0.4),
            S(p, 1000, 330, 360, 440, NAVY, radius=18, step=2, anim="rise", dur=0.5),
            T(p, 1000, 360, 360, 170, '<span data-count="11">11</span>', fs=150, color=WHITE, weight=900, align="center", lh=1.1, step=2, anim="fade", delay=0.1),
            T(p, 1000, 540, 360, 50, "칸을 채우면", fs=30, color="#FFB37A", weight=800, align="center", step=2, anim="fade", delay=0.15),
            T(p, 1020, 606, 320, 140, "프롬프트 한 편이<br>저절로 완성", fs=34, color=WHITE, weight=800, align="center", lh=1.35, step=2, anim="fade", delay=0.2),
            L(p, 1380, 548, 90, 0, step=3, anim="wipe", dur=0.4),
            D.card(p, 1490, 330, 320, 440, step=3, anim="rise", dur=0.5, stroke=ORG, sw=3),
            S(p, 1514, 356, 272, 153, "#0B1B34", radius=8, step=3, anim="fade", delay=0.1),
            T(p, 1514, 356, 272, 153, "OO119안전센터", fs=30, color=WHITE, weight=800, align="center", valign="middle", lh=1.0, step=3, anim="blur", dur=0.8, delay=0.3),
            T(p, 1514, 530, 272, 100, "클로드에<br>붙여 넣으면", fs=28, color=MUT, weight=700, align="center", lh=1.35, step=3, anim="fade", delay=0.15),
            T(p, 1514, 640, 272, 110, "움직이는<br>예시 파일", fs=38, color=NAVY, weight=900, align="center", lh=1.25, step=3, anim="fade", delay=0.2)]
    els += D.band(p, "「멋지게 만들어 줘」 대신 네 묶음 열한 칸 — 빠진 칸이 없으면 결과가 흔들리지 않습니다", 4)
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 모션 브리프는 영상 제작을 맡길 때 쓰는 주문서다. 네 묶음(브랜드 · 영상 스펙 · 콘셉트 · 톤 & 모션) 열한 칸을 채우면 그대로 프롬프트가 된다.\n[클릭] 1 네 묶음, 2 열한 칸 → 프롬프트, 3 결과 파일, 4 결론 띠.\n"
        "[사실 — 원문] 묶음과 칸 이름: 1. 브랜드(브랜드명 · 한 줄 소개 · 키워드) 2. 영상 스펙(길이 · 비율 · 색상 · 사운드) 3. 콘셉트(아이디어) 4. 톤 & 모션(레퍼런스 · 텍스트 서체 · 피할 것). 여기에 「결과 형식」(HTML · MP4) 고르기가 하나 더 있다.\n"
        "[우리 판단] 「열한 칸」으로 센 것, 「주문서」라는 비유, 결론 띠 문장.\n" + SRC)


# ------------------------------------------------------------------ 3 브랜드 리빌
@D.add
def reveal(n, N):
    p = "rv"; els = D.chrome(n, N, "먼저 결과부터 — 브랜드 리빌") + [D.H1(p, "브랜드 리빌은 이름이 나타나는 6~15초짜리 영상입니다")]
    els += [embed(p, 770, 250, 1040, 585, "center"),
            T(p, 770, 842, 1040, 40, "이 교안에서 브리프대로 만든 예시 · 화면을 누르면 다시 재생", fs=24, color=MUT, weight=600, align="right")]
    pts = [("무엇", "이름 · 한 줄 소개가<br>차례로 나타나고 멈춤"), ("길이", "6 · 8 · 10 · 15초<br>가운데 고름"), ("쓰는 곳", "교육 오프닝 · 캠페인 ·<br>기관 소개 첫 화면")]
    for k, (a, b) in enumerate(pts):
        y = 250 + k * 200
        els += [D.card(p, 110, y, 630, 180, step=k + 1, anim="rise", dur=0.5),
                D.tag(p, 134, y + 24, 130, a, fill=NAVY, step=k + 1, anim="fade", delay=0.1),
                T(p, 134, y + 74, 590, 96, b, fs=30, color=NAVY, weight=800, lh=1.35, step=k + 1, anim="fade", delay=0.15)]
    els += D.band(p, "오른쪽 8초가 이 교안의 목표물 — 이것을 칸 채우기만으로 주문합니다", 4)
    return D.slide("reveal", els, D.light_bg(n),
        "[말할 내용] 설명보다 결과를 먼저 본다. 오른쪽은 예시 브리프 「119안전센터 소개」로 만든 8초 화면이다. 가는 선 → 한 번 퍼지는 붉은 빛 → 이름 → 한 줄 소개 → 멈춤.\n[클릭] 1 무엇, 2 길이, 3 쓰는 곳, 4 결론 띠. 오른쪽 화면을 누르면 다시 재생된다.\n"
        "[사실 — 원문] 「브랜드 리빌(이름이 나타나는 짧은 영상)」, 길이는 6초 · 8초 · 10초 · 15초 가운데 고른다. 예시 세 개 = 119안전센터 소개 · 겨울철 화재예방 캠페인 · 교육 과정 오프닝.\n"
        "[우리 판단] 「쓰는 곳」은 그 예시 세 개의 쓰임을 묶어 쓴 것.\n[화면] 움직이는 예시는 인터넷이 있어야 재생된다. 끊기면 마지막 장면 그림만 보인다.\n" + SRC)


# ------------------------------------------------------------------ 4 순서
@D.add
def flow(n, N):
    p = "fl"; els = D.chrome(n, N, "순서 — 네 걸음") + [D.H1(p, "예시를 고르고, 고치고, 복사해, 붙여 넣습니다")]
    st = [("1", "예시 고르기", "예시 세 개 가운데 하나를<br>누르면 칸이 채워진다"),
          ("2", "칸 고치기", "내 내용으로 고친다.<br>고칠 때마다 아래<br>프롬프트가 바로 바뀐다"),
          ("3", "프롬프트 복사", "「프롬프트 복사」<br>단추를 누른다"),
          ("4", "붙여 넣기", "클로드 새 대화에 붙여 넣어 보낸다.<br>HTML 을 골랐으면 옆 결과<br>화면에서 바로 재생")]
    for k, (no, t, d) in enumerate(st):
        x = 110 + k * 430; hot = k == 3
        els += [S(p, x, 260, 400, 110, ORG if hot else NAVY, shape="chevron" if k else "round", radius=14, step=k + 1, anim="left", dur=0.5),
                T(p, x + (96 if k else 20), 260, 240 if k else 360, 110, "%s &nbsp;%s" % (no, t), fs=29, color=WHITE, weight=900, align="center", valign="middle", lh=1.15, step=k + 1, anim="fade", delay=0.15),
                D.card(p, x, 400, 400, 300, step=k + 1, anim="rise", dur=0.5, delay=0.1, **(dict(stroke=ORG, sw=3) if hot else {})),
                T(p, x + 24, 400, 352, 300, d, fs=28, color=INK, weight=600, valign="middle", lh=1.5, step=k + 1, anim="fade", delay=0.2)]
    els += [S(p, 110, 730, 1700, 130, PALE, radius=14, step=5, anim="fade"),
            T(p, 140, 730, 1640, 130, "<b>우리는 한 걸음 더 줄일 수 있습니다</b> — 칸 내용을 Claude 에게 말로 불러 주면 같은 틀로 바로 만들어 줍니다.<br>(이 교안의 예시 세 개가 그렇게 만든 것)", fs=28, color=NAVY, weight=600, valign="middle", lh=1.45, step=5, anim="fade", delay=0.1)]
    els += D.band(p, "빈칸에서 시작하지 않습니다 — 잘된 예시를 불러 놓고 내 것으로 고칩니다", 6)
    return D.slide("flow", els, D.light_bg(n),
        "[말할 내용] 원문 화면의 순서는 세 줄이다: 예시 고르기 → 칸 고치기 → 프롬프트 복사 후 클로드 새 대화에 붙여 넣기. 여기서는 복사와 붙여 넣기를 나눠 네 걸음으로 그렸다.\n[클릭] 1~4 걸음, 5 우리 방식, 6 결론 띠.\n"
        "[사실 — 원문] 「아래 예시 고르기에서 하나를 누르세요. 칸이 채워집니다 / 칸을 내 내용으로 고치세요. 고칠 때마다 맨 아래 프롬프트가 바로 바뀝니다 / 프롬프트 복사를 누르고 클로드 새 대화에 붙여 넣어 보내세요. HTML을 고르면 대화 옆 결과 화면에서 움직임이 바로 재생됩니다.」\n"
        "[우리 판단] 5번 칸(말로 불러 주기)과 결론 띠.\n" + SRC)


# ------------------------------------------------------------------ 5 묶음 1
@D.add
def g1(n, N):
    p = "g1"; els = D.chrome(n, N, "묶음 1 — 브랜드 (3칸)") + [D.H1(p, "첫 묶음은 누구의 영상인지를 세 줄로 정합니다")]
    els += fields(p, [("브랜드명", "OO119안전센터", "화면에 그대로 찍히는 글자.<br>띄어쓰기 · 숫자까지 그대로 적는다"),
                      ("한 줄 소개", "우리 동네를 24시간 지키는<br>119안전센터", "이름 아래에 뜨는 문장.<br>한 줄(스무 자 안팎)로 끝낸다"),
                      ("키워드", "신뢰, 신속, 이웃", "쉼표로 3개 안팎.<br>움직임의 분위기를 정하는 말")])
    els += D.band(p, "브랜드명과 한 줄 소개는 필수 — 비어 있으면 「채우세요」 경고가 뜹니다", 4)
    return D.slide("g1", els, D.light_bg(n),
        "[말할 내용] 첫 묶음은 화면에 찍힐 글자를 정한다. 이름과 한 줄 소개는 그대로 화면에 나오므로 오탈자 없이 적는다. 키워드는 화면에 나오지 않고 분위기를 정한다.\n[클릭] 1 브랜드명, 2 한 줄 소개, 3 키워드, 4 결론 띠.\n"
        "[사실 — 원문] 칸 이름 세 개, 「키워드 (쉼표로 3개 안팎)」, 예시 값. 브랜드명 · 한 줄 소개가 비면 「브랜드명과 한 줄 소개를 채우세요」가 뜬다. 브랜드명은 60자, 한 줄 소개는 100자까지 들어간다.\n"
        "[우리 판단] 오른쪽 「쓰는 요령」 전부(스무 자 안팎 포함).\n" + SRC)


# ------------------------------------------------------------------ 6 묶음 2
@D.add
def g2(n, N):
    p = "g2"; els = D.chrome(n, N, "묶음 2 — 영상 스펙 (4칸)") + [D.H1(p, "둘째 묶음은 길이 · 비율 · 색 · 소리를 고릅니다")]
    # 길이
    els += [D.card(p, 110, 250, 840, 300, step=1, anim="rise", dur=0.5), D.tag(p, 134, 270, 110, "길이", step=1, anim="fade")]
    for k, s in enumerate(["6", "8", "10", "15"]):
        hot = k == 1; x = 134 + k * 200
        els += [S(p, x, 330, 180, 130, ORG if hot else PALE, radius=12, step=1, anim="pop", dur=0.4, delay=round(0.1 + k * 0.08, 2)),
                T(p, x, 330, 180, 130, '%s<span style="font-size:28px"> 초</span>' % s, fs=64, color=WHITE if hot else NAVY, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=round(0.15 + k * 0.08, 2))]
    els.append(T(p, 134, 476, 800, 60, "이름 + 한 줄이면 6~8초, 장면이 셋 이상이면 10초부터", fs=25, color=INK, weight=600, valign="middle", step=1, anim="fade", delay=0.4))
    # 비율
    els += [D.card(p, 970, 250, 840, 300, step=2, anim="rise", dur=0.5), D.tag(p, 994, 270, 110, "비율", step=2, anim="fade")]
    for k, (w, h, a, b) in enumerate([(224, 126, "16:9", "가로 화면"), (72, 128, "9:16", "휴대폰 세로"), (126, 126, "1:1", "정사각형")]):
        cx = 1130 + k * 270; hot = k == 0
        els += [S(p, cx - w // 2, 330 + (130 - h) // 2, w, h, NAVY if hot else GRY2, shape="rect", radius=6, step=2, anim="zoom", dur=0.4, delay=round(0.1 + k * 0.1, 2)),
                T(p, cx - 130, 470, 260, 70, "<b>%s</b> %s" % (a, b), fs=26, color=NAVY, weight=600, align="center", valign="middle", lh=1.2, step=2, anim="fade", delay=round(0.15 + k * 0.1, 2))]
    # 색상
    els += [D.card(p, 110, 570, 840, 300, step=3, anim="rise", dur=0.5), D.tag(p, 134, 590, 110, "색상", step=3, anim="fade")]
    for k, (c, nm, fg) in enumerate([("#0B1B34", "바탕", WHITE), ("#FFFFFF", "글자", NAVY), ("#C8102E", "포인트 1곳", WHITE)]):
        x = 134 + k * 268
        els += [S(p, x, 650, 250, 110, c, radius=10, stroke="#C5CDDA", sw=1, step=3, anim="fade", delay=round(0.1 + k * 0.08, 2)),
                T(p, x, 650, 250, 110, "%s<br>%s" % (nm, c), fs=25, color=fg, weight=700, align="center", valign="middle", lh=1.35, step=3, anim="fade", delay=round(0.15 + k * 0.08, 2))]
    els.append(T(p, 134, 776, 800, 80, "색 이름만 말고 색 값(#)까지, 강조는 「1곳」이라고 수를 적는다", fs=25, color=INK, weight=600, valign="middle", step=3, anim="fade", delay=0.3))
    # 사운드
    els += [D.card(p, 970, 570, 840, 300, step=4, anim="rise", dur=0.5), D.tag(p, 994, 590, 130, "사운드", step=4, anim="fade")]
    for k, s in enumerate(["없음", "잔잔한 배경음", "짧은 효과음 1번"]):
        hot = k == 0; x = 994 + k * 268
        els += [T(p, x, 650, 250, 110, s, fs=27, color=WHITE if hot else NAVY, weight=800, align="center", valign="middle", fill=NAVY if hot else PALE, radius=10, pad=6, lh=1.25, step=4, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els.append(T(p, 994, 776, 800, 80, "강의실 · 회의실에서 틀 것이면 「없음」이 안전하다", fs=25, color=INK, weight=600, valign="middle", step=4, anim="fade", delay=0.3))
    els += D.band(p, "고르는 칸은 고르기만, 색상만 직접 씁니다 — 색 값과 강조 개수까지", 5)
    return D.slide("g2", els, D.light_bg(n),
        "[말할 내용] 둘째 묶음은 영상의 규격이다. 길이 · 비율 · 사운드는 정해진 값에서 고르고 색상만 글로 적는다. 색을 칠한 칸이 예시 「119안전센터 소개」의 값이다(8초 · 16:9 · 사운드 없음).\n[클릭] 1 길이, 2 비율, 3 색상, 4 사운드, 5 결론 띠.\n"
        "[사실 — 원문] 길이 6초 · 8초 · 10초 · 15초 / 비율 16:9(가로 화면) · 9:16(휴대폰 세로 화면) · 1:1(정사각형) / 사운드 없음 · 잔잔한 배경음 · 짧은 효과음 1번. 예시 색상 「남색 #0B1B34 바탕, 흰 글자, 빨강 #C8102E 포인트 1곳」.\n"
        "[우리 판단] 칸마다 아래 한 줄 요령(6~8초 / 10초부터, 색 값과 개수, 강의실이면 없음). 글자색 #FFFFFF 는 「흰 글자」를 색 값으로 옮겨 적은 것.\n" + SRC)


# ------------------------------------------------------------------ 7 묶음 3
@D.add
def g3(n, N):
    p = "g3"; els = D.chrome(n, N, "묶음 3 — 콘셉트 (1칸)") + [D.H1(p, "아이디어 칸은 채워도 되고, 비워도 됩니다")]
    els += [S(p, 110, 470, 300, 180, NAVY, radius=18, anim="rise", dur=0.5),
            T(p, 110, 470, 300, 180, "아이디어<br>칸", fs=40, color=WHITE, weight=900, align="center", valign="middle", lh=1.25, anim="fade", delay=0.1),
            L(p, 420, 500, 130, -130, step=1, anim="wipe", dur=0.4), L(p, 420, 620, 130, 130, step=2, anim="wipe", dur=0.4, stroke=NAVY),
            D.tag(p, 570, 250, 150, "채우면", fill=ORG, step=1, anim="fade"),
            D.card(p, 570, 300, 1240, 240, step=1, anim="rise", dur=0.5, stroke=ORG, sw=3),
            D.code(p, 594, 322, 1192, 126, "어두운 화면에 가는 선 하나가 그어지고, 선이 사이렌 불빛처럼 한 번 퍼진 뒤 센터 이름이 또렷하게 나타난다. 마지막에 한 줄 소개가 아래에 떠오르고 멈춘다.", fs=25, step=1, anim="fade", delay=0.15),
            T(p, 594, 458, 1192, 70, "→ 적은 순서 그대로 만든다. <b>처음 · 가운데 · 끝</b>을 한 문장씩.", fs=28, color=NAVY, weight=700, valign="middle", step=1, anim="fade", delay=0.2),
            D.tag(p, 570, 580, 150, "비우면", fill=NAVY, step=2, anim="fade"),
            D.card(p, 570, 630, 1240, 240, step=2, anim="rise", dur=0.5),
            D.code(p, 594, 652, 1192, 92, "아이디어가 없으니 브랜드에 맞는 스토리라인 3개를 먼저 제안해줘. 내가 고르면 그걸로 만들어줘.", fs=25, step=2, anim="fade", delay=0.15),
            T(p, 594, 756, 1192, 100, "→ 줄거리 3개가 먼저 온다. 번호를 골라 <b>「2번으로 만들어 줘」</b>라고 보내면 그때 만든다.", fs=28, color=NAVY, weight=700, valign="middle", lh=1.4, step=2, anim="fade", delay=0.2)]
    els += D.band(p, "떠오르는 장면이 없으면 억지로 쓰지 않습니다 — 비워 두고 세 가지를 받아 고릅니다", 3)
    return D.slide("g3", els, D.light_bg(n),
        "[말할 내용] 가장 어려운 칸이 아이디어다. 원문 틀은 이 칸을 비워도 되게 만들어 놓았다. 비우면 프롬프트의 그 줄이 「스토리라인 3개를 먼저 제안해줘」로 바뀐다.\n[클릭] 1 채우면, 2 비우면, 3 결론 띠.\n"
        "[사실 — 원문] 「아이디어 (비워 두면 스토리라인 3개를 먼저 제안받습니다)」. 비웠을 때 프롬프트 문장: 「아이디어가 없으니 브랜드에 맞는 스토리라인 3개를 먼저 제안해줘. 내가 고르면 그걸로 만들어줘.」 예시 「겨울철 화재예방 캠페인」이 이 칸을 비운 예시다. 막혔을 때: 「마음에 드는 번호를 골라 2번으로 만들어 줘라고 보내세요」.\n"
        "[우리 판단] 「처음 · 가운데 · 끝을 한 문장씩」.\n" + SRC)


# ------------------------------------------------------------------ 8 묶음 4
@D.add
def g4(n, N):
    p = "g4"; els = D.chrome(n, N, "묶음 4 — 톤 & 모션 (3칸)") + [D.H1(p, "마지막 묶음은 닮을 것과 피할 것을 적습니다")]
    els += fields(p, [("레퍼런스", "OpenAI·Claude 브랜드 영상처럼<br>깔끔하고 세련되게", "「○○처럼」 한 줄.<br>누구나 떠올릴 수 있는 것으로"),
                      ("텍스트 서체", "고딕 계열(Pretendard)", "글꼴 이름까지 적는다.<br>한글이 깨지는 것을 막는다"),
                      ("피할 것", "화면 흔들림, 플래시,<br>쿵 하는 임팩트, 이모지", "가장 값진 칸. 싫은 것을<br>낱말로 늘어놓는다")])
    els += D.band(p, "「피할 것」을 비우면 흔들림 · 번쩍임이 기본으로 따라옵니다 — 이 칸부터 채웁니다", 4)
    return D.slide("g4", els, D.light_bg(n),
        "[말할 내용] 넷째 묶음은 분위기다. 레퍼런스는 닮고 싶은 것, 서체는 글꼴, 피할 것은 금지 목록이다.\n[클릭] 1 레퍼런스, 2 텍스트 서체, 3 피할 것, 4 결론 띠.\n"
        "[사실 — 원문] 칸 이름 세 개와 예시 값. 다른 두 예시의 「피할 것」: 캠페인 = 불타는 장면, 공포감을 주는 연출, 깜빡임 / 교육 오프닝 = 화면 흔들림, 번쩍임, 기관 로고 새로 그리기. 막혔을 때: 「한글 글꼴은 Pretendard 또는 Noto Sans KR로 바꿔 줘」.\n"
        "[우리 판단] 「쓰는 요령」과 결론 띠. 「비우면 흔들림 · 번쩍임이 따라온다」는 우리 경험에서 나온 말이고 시험해 센 숫자는 없다.\n" + SRC)


# ------------------------------------------------------------------ 9 결과 형식
@D.add
def outform(n, N):
    p = "of"; els = D.chrome(n, N, "결과 형식 — 무엇으로 받을까") + [D.H1(p, "처음에는 HTML 로 받고, 영상 파일은 그다음입니다")]
    cols = [("HTML 애니메이션", "권장", ORG, ["채팅 옆 결과 화면에서 바로 재생", "끝나면 마지막 장면에서 멈춤", "「다시 보기」 단추가 하나 붙음", "글자가 또렷하고 고치기 쉽다"], "첫 문장: …브라우저에서 바로 재생되는 HTML 애니메이션 한 파일로 만들어줘."),
            ("MP4 영상", "공통 프롬프트 원문", NAVY, ["코드로 직접 그려 영상 파일로 뽑음", "클로드가 코드를 실행할 수 있어야 함", "파일이 안 나오면 HTML 로 바꿔 다시", "PPT · 단톡방에 넣기 좋다"], "첫 문장: …코드로 직접 렌더링해서 MP4로 만들어줘.")]
    for k, (t, tg, c, ls, say) in enumerate(cols):
        x = 110 + k * 860; st = k + 1
        els += [D.card(p, x, 250, 840, 620, step=st, anim="rise", dur=0.5, **(dict(stroke=ORG, sw=3) if k == 0 else {})),
                T(p, x + 30, 272, 520, 60, t, fs=42, color=NAVY, weight=900, lh=1.2, step=st, anim="fade", delay=0.1),
                D.tag(p, x + 840 - 30 - (130 if k == 0 else 290), 282, 130 if k == 0 else 290, tg, fill=c, step=st, anim="fade", delay=0.1)]
        for j, s in enumerate(ls):
            els += [S(p, x + 34, 372 + j * 70, 14, 14, c, shape="ellipse", step=st, anim="fade", delay=round(0.15 + j * 0.06, 2)),
                    T(p, x + 66, 352 + j * 70, 750, 54, s, fs=29, color=INK, weight=600, valign="middle", lh=1.2, step=st, anim="fade", delay=round(0.15 + j * 0.06, 2))]
        els.append(D.code(p, x + 30, 650, 780, 196, say, fs=25, valign="middle", step=st, anim="fade", delay=0.4))
    els += D.band(p, "바뀌는 것은 프롬프트의 첫 문장 하나 — 나머지 칸은 그대로입니다", 3)
    return D.slide("outform", els, D.light_bg(n),
        "[말할 내용] 결과를 HTML 로 받을지 MP4 로 받을지 고른다. 고르면 프롬프트의 첫 문장만 달라진다.\n[클릭] 1 HTML, 2 MP4, 3 결론 띠.\n"
        "[사실 — 원문] 「HTML 애니메이션 (채팅에서 바로 재생, 권장)」 · 「MP4 영상 (공통 프롬프트 원문)」. 「MP4로 렌더링하려면 클로드가 코드를 실행할 수 있어야 합니다. MP4 파일이 나오지 않으면 HTML로 바꿔 다시 보내세요.」 첫 문장 두 가지는 원문 틀 그대로.\n"
        "[우리 판단] 「글자가 또렷하고 고치기 쉽다」 · 「PPT · 단톡방에 넣기 좋다」.\n[우리 교안에서는] HTML 로 받은 파일은 TAESTEP 장에 웹 화면으로 넣을 수 있다(이 교안이 그렇게 넣었다). MP4 는 그림 · 영상 요소로 넣는다.\n" + SRC)


# ------------------------------------------------------------------ 10 완성된 프롬프트
@D.add
def prompt(n, N):
    p = "pr"; els = D.chrome(n, N, "완성된 프롬프트 — 예시 「119안전센터 소개」") + [D.H1(p, "열한 칸은 이렇게 한 편의 프롬프트가 됩니다")]
    els += [D.code(p, 110, 240, 1700, 104, "아래 브리프로 브랜드 리빌 모션그래픽을 기획하고, 브라우저에서 바로 재생되는 HTML 애니메이션 한 파일로 만들어줘. 끝나면 마지막 장면에서 멈추고, 다시 보기 단추를 하나 넣어줘.", fs=24, valign="middle", anim="fade", dur=0.4)]
    blocks = [(110, 360, 840, 200, "<b>1. 브랜드</b><br>브랜드명: OO119안전센터<br>한 줄 소개: 우리 동네를 24시간 지키는 119안전센터<br>키워드: 신뢰, 신속, 이웃"),
              (110, 576, 840, 296, "<b>2. 영상 스펙</b><br>길이: 8초<br>비율: 16:9 (가로 화면)<br>색상: 남색 #0B1B34 바탕, 흰 글자, 빨강 #C8102E 포인트 1곳<br>사운드: 없음"),
              (970, 360, 840, 236, "<b>3. 콘셉트</b><br>아이디어: 어두운 화면에 가는 선 하나가 그어지고, 선이 사이렌 불빛처럼 한 번 퍼진 뒤 센터 이름이 또렷하게 나타난다. 마지막에 한 줄 소개가 아래에 떠오르고 멈춘다."),
              (970, 612, 840, 260, "<b>4. 톤 & 모션</b><br>레퍼런스: OpenAI·Claude 브랜드 영상처럼 깔끔하고 세련되게<br>텍스트 서체: 고딕 계열(Pretendard)<br>피할 것: 화면 흔들림, 플래시, 쿵 하는 임팩트, 이모지")]
    for k, (x, y, w, h, t) in enumerate(blocks):
        els.append(D.code(p, x, y, w, h, t, fs=24, step=k + 1, anim="rise", dur=0.5))
    els += D.band(p, "이 글을 통째로 복사해 Claude 새 대화에 붙여 넣으면 끝 — 전문은 이 장 노트에 있습니다", 5)
    full = ("아래 브리프로 브랜드 리빌 모션그래픽을 기획하고, 브라우저에서 바로 재생되는 HTML 애니메이션 한 파일로 만들어줘. 끝나면 마지막 장면에서 멈추고, 다시 보기 단추를 하나 넣어줘.\n\n"
            " 1. 브랜드\n브랜드명: OO119안전센터\n한 줄 소개: 우리 동네를 24시간 지키는 119안전센터\n키워드: 신뢰, 신속, 이웃\n\n"
            " 2. 영상 스펙\n길이: 8초\n비율: 16:9 (가로 화면)\n색상: 남색 #0B1B34 바탕, 흰 글자, 빨강 #C8102E 포인트 1곳\n사운드: 없음\n\n"
            " 3. 콘셉트\n아이디어: 어두운 화면에 가는 선 하나가 그어지고, 선이 사이렌 불빛처럼 한 번 퍼진 뒤 센터 이름이 또렷하게 나타난다. 마지막에 한 줄 소개가 아래에 떠오르고 멈춘다.\n\n"
            " 4. 톤 & 모션\n레퍼런스: OpenAI·Claude 브랜드 영상처럼 깔끔하고 세련되게\n텍스트 서체: 고딕 계열(Pretendard)\n피할 것: 화면 흔들림, 플래시, 쿵 하는 임팩트, 이모지")
    return D.slide("prompt", els, D.light_bg(n),
        "[말할 내용] 칸을 채우면 맨 아래에 이 글이 저절로 만들어진다. 첫 문장(무엇으로 받을지) + 네 묶음.\n[클릭] 1~4 묶음, 5 결론 띠.\n"
        "[복사해 쓰는 전문 — 원문 틀 그대로, 예시 「119안전센터 소개」 · HTML]\n" + full + "\n\n" + SRC)


# ------------------------------------------------------------------ 11 예시 ①
def brief_card(p, x, y, w, h, rows, step=0):
    els = [D.card(p, x, y, w, h, step=step, anim="rise", dur=0.5)]
    rh = (h - 36) / len(rows)
    for k, (a, b) in enumerate(rows):
        yy = round(y + 18 + k * rh)
        els += [T(p, x + 22, yy, 150, round(rh), a, fs=24, color=MUT, weight=700, valign="middle", lh=1.2, step=step, anim="fade", delay=round(0.1 + k * 0.05, 2)),
                T(p, x + 172, yy, w - 194, round(rh), b, fs=25, color=NAVY, weight=700, valign="middle", lh=1.3, step=step, anim="fade", delay=round(0.1 + k * 0.05, 2))]
    return els


@D.add
def ex1(n, N):
    p = "e1"; els = D.chrome(n, N, "예시 ① — 119안전센터 소개 (아이디어를 채운 경우)") + [D.H1(p, "예시 ① 브리프대로, 선 하나에서 이름이 나옵니다")]
    els += brief_card(p, 110, 250, 630, 620, [("브랜드", "OO119안전센터"), ("소개", "우리 동네를 24시간 지키는 119안전센터"), ("스펙", "8초 · 16:9 · 소리 없음"),
                                              ("색", "남색 바탕 · 흰 글자 · 빨강 1곳"), ("아이디어", "선 → 한 번 퍼짐 → 이름 → 한 줄 소개 → 멈춤"), ("톤", "깔끔하고 세련되게 · 고딕"), ("피할 것", "흔들림 · 플래시 · 쿵 · 이모지")])
    els += [embed(p, 770, 250, 1040, 585, "center"),
            T(p, 770, 842, 1040, 40, "브리프 ①로 이 교안에서 만든 결과 · 화면을 누르면 다시 재생", fs=24, color=MUT, weight=600, align="right")]
    els += D.band(p, "빨강은 정말 한 곳(이름 아래 점)뿐 — 「포인트 1곳」이라고 수를 적은 덕입니다", 1)
    return D.slide("ex1", els, D.light_bg(n),
        "[말할 내용] 예시 ①은 아이디어 칸을 채운 경우다. 왼쪽 칸과 오른쪽 화면을 하나씩 견줘 본다. 남색 바탕, 흰 글자, 빨강은 퍼지는 빛과 이름 아래 점뿐이다.\n[클릭] 1 결론 띠. 화면을 누르면 다시 재생.\n"
        "[사실 — 원문] 왼쪽 칸 내용(줄여 적음 — 전문은 10장 노트).\n[이 교안에서 만든 것] 오른쪽 화면(taestep/media/mbrief/reveal-center.html). 원 사이트에도 같은 브리프의 완성 예시가 있는데 그것을 옮기지 않고 새로 만들었다. 퍼진 뒤에 남는 빨강을 「이름 아래 점 하나」로 정한 것은 우리 판단.\n"
        "[확인] 흔들림 · 플래시 · 이모지 없음, 8초에 멈춤, 다시 보기 단추 있음.\n" + SRC)


# ------------------------------------------------------------------ 12 문장 → 시간
@D.add
def timeline(n, N):
    p = "tl"; els = D.chrome(n, N, "뜯어보기 — 아이디어 문장이 화면이 되는 자리") + [D.H1(p, "아이디어 한 문장이 8초의 시간표가 됩니다")]
    segs = [(0.3, 1.5, "가는 선 하나가<br>그어지고", "선 긋기", NAVY), (1.4, 3.0, "사이렌 불빛처럼<br>한 번 퍼진 뒤", "빛 한 번", RED),
            (2.7, 3.9, "센터 이름이<br>또렷하게", "이름", NAVY), (4.8, 5.7, "한 줄 소개가<br>아래에 떠오르고", "소개", NAVY), (5.7, 8.0, "멈춘다", "멈춤 · 읽는 시간", "#7C8AA3")]
    X0, W = 170, 1580; px = W / 8.0
    els += [S(p, X0, 640, W, 4, LINE, shape="rect", radius=0, anim="wipe", dur=0.6)]
    for s in range(9):
        els += [S(p, round(X0 + s * px) - 1, 628, 3, 28, MUT, shape="rect", radius=0, anim="fade", delay=0.2),
                T(p, round(X0 + s * px) - 50, 664, 100, 40, "%d초" % s, fs=24, color=MUT, weight=700, align="center", tnum=True, anim="fade", delay=0.2)]
    for k, (a, b, say, nm, c) in enumerate(segs):
        st = k + 1; cx = 110 + k * 344
        els += [D.code(p, cx, 250, 324, 130, say, fs=26, align="center", valign="middle", step=st, anim="rise", dur=0.5),
                T(p, cx, 386, 324, 40, "↓", fs=28, color=ORG, weight=900, align="center", step=st, anim="fade", delay=0.1),
                S(p, round(X0 + a * px), 452 + (k % 2) * 84, round((b - a) * px), 68, c, radius=10, step=st, anim="wipe", dur=0.7, delay=0.15),
                T(p, round(X0 + a * px), 452 + (k % 2) * 84, max(round((b - a) * px), 150), 68, "&nbsp;" + nm, fs=25, color=WHITE, weight=800, valign="middle", lh=1.1, step=st, anim="fade", delay=0.3)]
    els += [S(p, 110, 730, 1700, 140, PALE, radius=14, step=6, anim="fade"),
            T(p, 140, 730, 1640, 140, "<b>읽는 법</b> — 움직임은 앞 5.7초에 몰려 있고, 뒤 2.3초는 가만히 서 있습니다. 「멈춘다」를 적지 않으면 이 읽는 시간이 사라집니다.", fs=28, color=NAVY, weight=600, valign="middle", lh=1.45, step=6, anim="fade", delay=0.1)]
    els += D.band(p, "문장의 순서 = 화면의 순서 — 장면마다 쉼표로 끊어 적으면 그대로 나옵니다", 7)
    return D.slide("timeline", els, D.light_bg(n),
        "[말할 내용] 예시 ①의 아이디어 문장을 쉼표에서 끊으면 다섯 토막이다. 토막 하나가 화면의 한 장면이 된다. 아래 시간 줄은 이 교안이 만든 예시 ①의 실제 시간이다.\n[클릭] 1~5 토막, 6 읽는 법, 7 결론 띠.\n"
        "[사실] 위 다섯 토막의 문장은 원문 아이디어 칸 그대로(끊기만 함).\n[이 교안에서 만든 것] 시간 값(선 0.3~1.5초, 빛 1.4~3.0초, 이름 2.7~3.9초, 소개 4.8~5.7초, 그 뒤 멈춤)은 우리가 만든 예시 파일의 값이다. 클로드가 만들 때마다 달라진다.\n"
        "[우리 판단] 「멈춘다를 적지 않으면 읽는 시간이 사라진다」 — 원문 첫 문장에도 「끝나면 마지막 장면에서 멈추고」가 따로 들어 있다.\n" + SRC)


# ------------------------------------------------------------------ 13 예시 ② 스토리라인
@D.add
def ex2a(n, N):
    p = "s2"; els = D.chrome(n, N, "예시 ② — 겨울철 화재예방 캠페인 (아이디어를 비운 경우)") + [D.H1(p, "예시 ② 아이디어를 비우면 줄거리 세 개가 먼저 옵니다")]
    els += [D.code(p, 110, 240, 1700, 100, "브랜드명: 겨울철 화재예방 캠페인 · 10초 · 9:16 (휴대폰 세로 화면) · 바탕 #F6F4EF, 글자 남색 #12284C, 강조 주황 1곳<br>아이디어: (비움) · 피할 것: 불타는 장면, 공포감을 주는 연출, 깜빡임", fs=24, valign="middle", anim="fade", dur=0.4)]
    sl = [("1", "콘센트 하나", "문어발 멀티탭 선이 한 줄씩 정리되고, 마지막 플러그 하나가 뽑히며 캠페인 이름이 나온다"),
          ("2", "자기 전, 세 가지", "난방기 전원 끄기 · 플러그 뽑기 · 주변 물건 치우기가 차례로 체크되고, 캠페인 이름과 문구가 나온다"),
          ("3", "따뜻한 점 하나", "차가운 화면 가운데 주황 점 하나가 천천히 커져 방을 데우듯 번지고, 그 안에서 이름이 나온다")]
    for k, (no, t, d) in enumerate(sl):
        x = 110 + k * 573; hot = k == 1
        els += [D.card(p, x, 360, 553, 400, step=1, anim="rise", dur=0.5, delay=round(k * 0.12, 2)),
                T(p, x + 26, 384, 64, 64, no, fs=32, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=32, pad=0, lh=1.0, step=1, anim="fade", delay=round(0.1 + k * 0.12, 2)),
                T(p, x + 108, 384, 420, 64, t, fs=36, color=NAVY, weight=900, valign="middle", lh=1.1, step=1, anim="fade", delay=round(0.1 + k * 0.12, 2)),
                T(p, x + 26, 470, 501, 270, d, fs=31, color=INK, weight=500, lh=1.55, step=1, anim="fade", delay=round(0.15 + k * 0.12, 2))]
        if hot:
            els += [S(p, x - 4, 356, 561, 408, "transparent", radius=20, stroke=ORG, sw=6, step=2, anim="fade", dur=0.4, emph="pulse"),
                    D.tag(p, x + 553 - 26 - 110, 396, 110, "선택", fill=ORG, step=2, anim="pop", dur=0.4)]
    els += [D.code(p, 110, 780, 1700, 90, "2번으로 만들어 줘.", fs=30, align="center", valign="middle", step=2, anim="rise", dur=0.5)]
    els += D.band(p, "세 개를 받아 하나를 고르는 데 1분 — 빈칸 앞에서 고민하는 것보다 빠릅니다", 3)
    return D.slide("ex2a", els, D.light_bg(n),
        "[말할 내용] 예시 ②는 아이디어 칸이 비어 있다. 그대로 보내면 영상이 아니라 줄거리 세 개가 먼저 온다. 여기서는 2번을 골랐다. 겁을 주지 않고, 따라 할 행동이 화면에 남기 때문이다.\n[클릭] 1 줄거리 세 개, 2 고르기, 3 결론 띠.\n"
        "[사실 — 원문] 위 칸의 브리프 내용, 「겨울철 화재예방 캠페인은 아이디어 칸이 비어 있습니다. 클로드가 스토리라인 3개를 먼저 제안합니다.」\n"
        "[이 교안에서 만든 것] 줄거리 세 개와 2번을 고른 까닭(우리 판단). 클로드가 내놓는 줄거리는 매번 다르다. 세 가지 행동(전원 끄기 · 플러그 뽑기 · 주변 물건 치우기)은 예시용 문구다 — 실제 캠페인에 쓸 때는 소방청 겨울철 화재예방 안내 문구와 대조한다(확인 필요).\n" + SRC)


# ------------------------------------------------------------------ 14 예시 ② 결과
@D.add
def ex2b(n, N):
    p = "e2"; els = D.chrome(n, N, "예시 ② — 결과 (10초 · 휴대폰 세로)") + [D.H1(p, "예시 ② 세 번 체크하고, 주황은 한 곳에만 칠합니다")]
    els += [embed(p, 1310, 240, 360, 640, "campaign", radius=14),
            T(p, 1310, 884, 360, 40, "누르면 다시 재생", fs=24, color=MUT, weight=600, align="center")]
    pts = [("9:16", "휴대폰 세로", "글자를 왼쪽에 맞추고 위에서 아래로 쌓았다. 단톡방 · 전광판 세로 화면용"),
           ("주황 1곳", "화재예방 밑줄", "체크 표시까지 주황으로 칠하면 네 곳이 된다. 그래서 체크는 남색"),
           ("피할 것", "불 · 공포 · 깜빡임", "불 그림이 하나도 없다. 대신 따라 할 행동 세 줄이 남는다"),
           ("배경음", "넣지 않음", "브리프는 「잔잔한 배경음」. 음원이 없어 이 예시에는 넣지 않았다")]
    for k, (a, b, d) in enumerate(pts):
        y = 250 + k * 158
        els += [D.card(p, 110, y, 1150, 140, step=k + 1, anim="rise", dur=0.5),
                T(p, 134, y, 200, 140, a, fs=36, color=ORG if k == 1 else NAVY, weight=900, valign="middle", lh=1.1, step=k + 1, anim="fade", delay=0.1),
                T(p, 340, y, 270, 140, b, fs=28, color=NAVY, weight=800, valign="middle", lh=1.25, step=k + 1, anim="fade", delay=0.15),
                T(p, 620, y, 620, 140, d, fs=25, color=INK, weight=500, valign="middle", lh=1.4, step=k + 1, anim="fade", delay=0.2)]
    return D.slide("ex2b", els, D.light_bg(n),
        "[말할 내용] 2번 줄거리로 만든 결과다. 세로 화면이라 글자를 왼쪽에 맞추고 위에서 아래로 쌓았다. 주황은 「화재예방」 밑줄 한 곳뿐이다.\n[클릭] 1 비율, 2 주황 1곳, 3 피할 것, 4 배경음.\n"
        "[이 교안에서 만든 것] 화면(taestep/media/mbrief/reveal-campaign.html)과 네 줄 풀이.\n"
        "[브리프와 다른 점 — 숨기지 않음] 브리프의 사운드는 「잔잔한 배경음」인데 이 예시에는 소리가 없다. 쓸 수 있는 음원이 없었고, 브라우저는 소리가 나는 화면을 저절로 틀어 주지 않는다. 소리가 필요하면 MP4 로 받아 음원을 따로 입힌다.\n"
        "[확인 필요] 화면 속 세 가지 행동 문구는 예시용이다(13장 노트).\n" + SRC, trLate=True)


# ------------------------------------------------------------------ 15 예시 ③
@D.add
def ex3(n, N):
    p = "e3"; els = D.chrome(n, N, "예시 ③ — 교육 과정 오프닝 (6초)") + [D.H1(p, "예시 ③ 6초면 과정 이름과 날짜까지 넣을 수 있습니다")]
    els += brief_card(p, 110, 250, 630, 620, [("브랜드", "인천소방학교 역량강화교육"), ("소개", "레퍼런스로 높이는 화면 품질"), ("스펙", "6초 · 16:9 · 소리 없음"),
                                              ("색", "검정 바탕 · 흰 글자 · 파랑 포인트"), ("아이디어", "별빛 → 이름이 한 단어씩 → 날짜가 아래에"), ("서체", "손글씨 제목 + 고딕 본문"), ("피할 것", "흔들림 · 번쩍임 · 로고 새로 그리기")])
    els += [embed(p, 770, 250, 1040, 585, "course"),
            T(p, 770, 842, 1040, 40, "브리프 ③으로 이 교안에서 만든 결과 · 화면을 누르면 다시 재생", fs=24, color=MUT, weight=600, align="right")]
    els += D.band(p, "「한 단어씩」 · 「날짜가 아래에」 — 순서와 자리를 적으면 6초도 넉넉합니다", 1)
    return D.slide("ex3", els, D.light_bg(n),
        "[말할 내용] 예시 ③은 강의 첫 화면에 쓰는 오프닝이다. 가장 짧은 6초인데 이름 두 낱말 · 한 줄 소개 · 날짜가 모두 들어갔다.\n[클릭] 1 결론 띠.\n"
        "[사실 — 원문] 왼쪽 칸 내용(줄여 적음). 아이디어 원문: 「별빛이 흩어진 검정 화면에서 과정 이름이 한 단어씩 나타나고, 마지막에 날짜 2026. 12. 17.이 아래에 떠오른다.」 색상 원문: 「검정 바탕 #050608, 흰 글자, 파랑 #147cc0 포인트」.\n"
        "[이 교안에서 만든 것] 화면(taestep/media/mbrief/reveal-course.html). 손글씨 = 나눔손글씨 펜(SIL OFL), 본문 = Pretendard. 파랑은 가운데 짧은 줄과 날짜에 썼다(날짜는 검정 위에서 읽히도록 밝은 파랑 — 우리 판단). 「기관 로고 새로 그리기」를 피할 것에 적었으므로 로고는 넣지 않았다.\n" + SRC)


# ------------------------------------------------------------------ 16 막혔을 때
@D.add
def stuck(n, N):
    p = "st"; els = D.chrome(n, N, "막혔을 때 — 다시 보내는 한 줄") + [D.H1(p, "마음에 안 들면 처음부터 다시가 아니라, 한 줄만 더 보냅니다")]
    rows = [("움직임이 너무 많고 정신없다", "움직임은 이름이 나타나는 장면 하나만 남기고 나머지는 빼 줘"),
            ("한글이 깨지거나 글꼴이 이상하다", "한글 글꼴은 Pretendard 또는 Noto Sans KR로 바꿔 줘"),
            ("줄거리만 나오고 영상이 없다", "2번으로 만들어 줘"),
            ("MP4 파일이 나오지 않는다", "(결과 형식을 HTML 로 바꿔 다시 보낸다)")]
    for k, (a, b) in enumerate(rows):
        y = 250 + k * 122; st = k + 1
        els += [D.card(p, 110, y, 1700, 106, step=st, anim="rise", dur=0.5),
                T(p, 140, y, 600, 106, a, fs=29, color=NAVY, weight=800, valign="middle", lh=1.25, step=st, anim="fade", delay=0.1),
                T(p, 746, y, 50, 106, "→", fs=32, color=ORG, weight=900, align="center", valign="middle", step=st, anim="fade", delay=0.15),
                D.code(p, 810, y + 14, 976, 78, b, fs=25, valign="middle", step=st, anim="fade", delay=0.2)]
    els += [S(p, 110, 744, 1700, 126, "#FBEDEA", radius=14, stroke=RED, sw=2, step=5, anim="fade"),
            D.tag(p, 134, 787, 110, "주의", fill=RED, step=5, anim="fade", delay=0.1),
            T(p, 268, 744, 1520, 126, "기관 로고는 <b>받은 원본 파일만</b> 그대로 올리고 새로 그리게 하지 않습니다. <b>실명 · 연락처</b>는 넣지 않습니다.", fs=28, color=NAVY, weight=600, valign="middle", lh=1.45, step=5, anim="fade", delay=0.15)]
    els += D.band(p, "고칠 것은 한 번에 하나씩 — 한 줄에 한 가지만 말합니다", 6)
    return D.slide("stuck", els, D.light_bg(n),
        "[말할 내용] 결과가 마음에 안 들 때 브리프를 처음부터 다시 쓰지 않는다. 같은 대화에 고칠 한 줄을 보낸다.\n[클릭] 1~4 경우, 5 주의, 6 결론 띠.\n"
        "[사실 — 원문] 앞의 세 줄은 원문 「막혔을 때」 그대로. 넷째 줄은 결과 형식 안내(「MP4 파일이 나오지 않으면 HTML로 바꿔 다시 보내세요」)를 옮긴 것. 주의 문장: 「기관 로고는 받은 원본 파일만 그대로 올리고, 새로 그리게 하지 마세요. 실명과 연락처는 넣지 않습니다.」\n"
        "[우리 판단] 결론 띠(「한 번에 하나씩」은 원문 다음 쪽 「화면 품질 점검표」 머리말 — 걸린 항목은 한 번에 하나씩 고쳐 달라고 요청 — 과 같은 뜻).\n" + SRC)


# ------------------------------------------------------------------ 17 우리 업무
@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 업무에 옮기기 — 바로 쓰는 브리프 (우리 판단 예시)") + [D.H1(p, "우리 과정 이름으로 칸만 바꾸면 됩니다")]
    cols = [("지휘역량강화센터 소개", ["8초 · 16:9 · 소리 없음", "먹색 #121314 바탕 · 흰 글자 · 주황 #F0863A 1곳", "무전 파형 같은 가는 선이 한 번 지나가고, 센터 이름이 나타난 뒤 멈춘다", "피할 것: 불 · 폭발 장면, 흔들림, 이모지"]),
            ("드론 실무교육 오프닝", ["6초 · 16:9 · 소리 없음", "남색 바탕 · 흰 글자 · 주황 1곳", "위에서 내려다본 격자 위로 점 하나가 길을 그리고, 그 끝에서 과정 이름이 나타난다", "피할 것: 실제 기체 로고, 번쩍임, 빠른 회전"]),
            ("가상재난 지휘훈련 안내", ["10초 · 16:9 · 소리 없음", "검정 바탕 · 흰 글자 · 파랑 1곳", "(비움 — 줄거리 세 개를 먼저 받는다)", "피할 것: 게임 같은 연출, 공포감, 깜빡임"])]
    labs = ["스펙", "색", "아이디어", "피할 것"]
    for k, (t, ls) in enumerate(cols):
        x = 110 + k * 573; st = k + 1
        els += [D.card(p, x, 250, 553, 620, step=st, anim="rise", dur=0.5),
                S(p, x, 250, 553, 84, NAVY, radius=18, step=st, anim="fade"),
                T(p, x + 24, 250, 505, 84, t, fs=32, color=WHITE, weight=900, valign="middle", lh=1.1, step=st, anim="fade", delay=0.1)]
        ys = [350, 430, 540, 760]; hs = [70, 100, 210, 100]
        for j, s in enumerate(ls):
            s = s.replace("피할 것: ", "")
            els += [T(p, x + 24, ys[j], 120, 40, labs[j], fs=24, color=ORG, weight=800, lh=1.3, step=st, anim="fade", delay=round(0.15 + j * 0.05, 2)),
                    T(p, x + 150, ys[j], 385, hs[j], s, fs=25, color=INK, weight=600, lh=1.4, step=st, anim="fade", delay=round(0.15 + j * 0.05, 2))]
    els += D.band(p, "받은 HTML 파일을 Claude 에게 주고 「이 교안 표지 다음 장에 넣어 줘」라고 하면 교안에 들어갑니다", 4)
    return D.slide("ours", els, D.light_bg(n),
        "[말할 내용] 같은 틀에 우리 과정 이름을 넣은 브리프 세 개다. 셋째는 일부러 아이디어를 비웠다.\n[클릭] 1~3 브리프, 4 결론 띠.\n"
        "[우리 판단] 이 장의 내용 전부. 과정 이름은 우리 업무에서 쓰는 말로 적은 예시이고, 색 · 길이 · 줄거리는 제안이다(확정된 것이 아님). 기관 로고는 받은 원본 파일만 쓴다.\n"
        "[복사해 쓰는 전문 — 지휘역량강화센터 소개]\n아래 브리프로 브랜드 리빌 모션그래픽을 기획하고, 브라우저에서 바로 재생되는 HTML 애니메이션 한 파일로 만들어줘. 끝나면 마지막 장면에서 멈추고, 다시 보기 단추를 하나 넣어줘.\n\n"
        " 1. 브랜드\n브랜드명: 지휘역량강화센터\n한 줄 소개: (한 줄 소개를 적는다)\n키워드: 판단, 침착, 현장\n\n 2. 영상 스펙\n길이: 8초\n비율: 16:9 (가로 화면)\n색상: 먹색 #121314 바탕, 흰 글자, 주황 #F0863A 포인트 1곳\n사운드: 없음\n\n"
        " 3. 콘셉트\n아이디어: 어두운 화면에 무전 파형 같은 가는 선이 왼쪽에서 오른쪽으로 한 번 지나가고, 선이 잦아든 자리에서 센터 이름이 또렷하게 나타난다. 마지막에 한 줄 소개가 아래에 떠오르고 멈춘다.\n\n"
        " 4. 톤 & 모션\n레퍼런스: 조용한 영화 타이틀처럼\n텍스트 서체: 고딕 계열(Pretendard)\n피할 것: 불 · 폭발 장면, 화면 흔들림, 플래시, 이모지\n"
        "[TAESTEP 에 넣는 법] HTML 로 받은 파일을 채팅에 올리고 「○○ 교안 ○장에 웹 화면으로 넣어 줘」라고 하면 Claude 가 파일을 올리고 장에 넣는다(이 교안의 3 · 11 · 14 · 15장이 그렇게 넣은 것). 인터넷이 없으면 마지막 장면 그림만 보인다.\n" + SRC)


# ------------------------------------------------------------------ 18 출처
@D.add
def source(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위", dark=True) + [D.H1(p, "원문에서 온 것과 이 교안이 만든 것을 나눠 둡니다", color=WHITE)]
    cols = [("원문 그대로", "#FFB37A", ["묶음 넷 · 칸 이름 열하나 · 결과 형식 둘", "고르는 값(길이 4 · 비율 3 · 사운드 3)", "예시 브리프 세 개의 칸 내용", "프롬프트 문장 틀 · 「막혔을 때」 · 주의"]),
            ("이 교안에서 만든 것", "#8FC7FF", ["움직이는 예시 화면 세 개", "스토리라인 세 개와 고른 까닭", "「쓰는 요령」 · 8초 시간표", "우리 업무 브리프 세 개"]),
            ("확인하지 못한 것", "#F2A093", ["원문 「공통프롬프트.txt」 파일 자체", "클로드 채팅에서의 실제 결과(매번 다름)", "MP4 로 받는 길", "실제 휴대폰 · 사파리에서의 재생"])]
    for k, (t, c, ls) in enumerate(cols):
        x = 110 + k * 573; st = k + 1
        els += [S(p, x, 250, 553, 500, "#132A4E", radius=18, stroke="#34496E", sw=2, step=st, anim="rise", dur=0.5),
                T(p, x + 26, 270, 500, 56, t, fs=34, color=c, weight=900, lh=1.2, step=st, anim="fade", delay=0.1)]
        for j, s in enumerate(ls):
            els.append(T(p, x + 26, 348 + j * 96, 501, 90, "· " + s, fs=26, color=WHITE, weight=500, lh=1.4, step=st, anim="fade", delay=round(0.15 + j * 0.05, 2)))
    els += [T(p, 110, 776, 1700, 100, "원문: 두온교육 강의실 「모션 브리프로 예시 만들기」 — duonedu.net/edu/26/12/17-fire/learn.html#mbrief<br>2026. 12. 25. 화면과 프롬프트 틀을 직접 읽음", fs=25, color="#C9D3E3", weight=500, lh=1.5, step=3, anim="fade", delay=0.3)]
    els += D.band(p, "칸을 채우면 움직이는 화면이 됩니다 — 다음 오프닝은 브리프 한 장으로 주문합니다", 4)
    return D.slide("source", els, D.dark_bg(),
        "[말할 내용] 무엇이 원문이고 무엇이 우리가 더한 것인지 나눠 둔다.\n[클릭] 1 원문, 2 만든 것, 3 못 한 것, 4 결론 띠.\n"
        "[읽은 것] learn.html 의 「모션 브리프로 예시 만들기」 쪽과 그 화면의 프롬프트 틀(motion-brief.js), 완성 예시(examples/motion-reveal.html) — 2026-12-25. 완성 예시는 구조만 보고 옮기지 않았다.\n"
        "[확인하지 못한 것] 원문 주석에 적힌 「공통프롬프트.txt」 파일은 받지 못했다(화면의 틀로 대신 확인). 클로드 채팅에 프롬프트를 실제로 붙여 넣은 결과는 이 교안에 없다 — 예시 세 개는 같은 브리프를 받아 이 작업에서 직접 만든 것이다. 검사는 크롬 계열에서만 했다.\n" + SRC + "\n" + SCOPE)


if __name__ == "__main__":
    D.save()
