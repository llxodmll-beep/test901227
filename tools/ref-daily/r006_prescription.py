#!/usr/bin/env python3
# 레퍼런스 006 · 디자인 처방전 — 2026-12-25 (사용자 요청: design.duonhub.kr 의 「디자인 처방전」을 내 업무용으로)
# 원자료의 업종별 처방 161개를 옮기지 않고, 실제로 만드는 것 12가지(교안 · 보고 · 공지 · 앱 화면)에 맞춰 새로 썼다.
# 팔레트 · 글자 · 움직임 기준은 이 교안의 제안(판단)이다. 대비 숫자는 dlib.contrast(WCAG 2.x 식)로 계산한 값.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from dlib import *

D = Deck("006", "레퍼런스 006 · 디자인 처방전 — 내 업무 12가지에 맞춘 스타일 · 색 · 글자 · 움직임",
         "같은 내용도 쓰임이 다르면 처방이 다릅니다 — 왜 · 패턴 · 스타일 · 6색 · 글자 · 움직임 · 하지 말 것", "레퍼런스 006 · 디자인 처방전")
T, S, L = D.T, D.S, D.L
NOTE = ("[확인 범위] 원자료(디자인스킨 허브의 처방전 페이지와 자료 파일)는 직접 읽음. 여섯 원칙의 갈래와 움직임 시간(150 · 200~250 · 400~600ms)은 원자료, "
        "풀이 · 소방 교육 예 · 12가지 처방 · 6색 팔레트는 이 교안의 판단. 대비 숫자는 WCAG 2.x 식으로 계산(본문 글자 4.5:1 이상 · 큰 글자와 면 3:1 이상이 그 기준).\n" + ORIGIN)
DEF = ["주색", "보조", "강조", "바탕", "글자", "경고"]
DARK = ["카드 면", "보조 글", "강조", "바탕", "글자", "경고"]
SHORT = ["이론 교안", "실습 안내", "지휘훈련", "드론 교안", "일반인 교육", "업무보고", "A4 보고서", "인포그래픽", "단톡방 공지", "앱 화면", "행사 · 현수막", "활동지"]

# ───────── 처방 12 ─────────
RX = [
 dict(k="이론 교안", sub="밝은 강의실", title="이론 교안은 밝은 바탕에 남색 글자, 주황은 한 곳만",
      why="불을 켠 강의실에서 뒷줄까지 읽혀야 합니다. 밝은 바탕에 짙은 글자가 빔프로젝터에서 가장 덜 바랩니다.",
      pat="표지 → 첫 질문 → 순서 → 구역 3~6장 → 정리", sty="스위스 모더니즘 + 플랫", typ="제목 54 · 굵기 800 / 본문 26~30 / 최소 24",
      mot="등장 0.5~0.7초 · 클릭마다 하나씩",
      pal=["#0B1B33", "#4A5A75", "#E8590C", "#FFFFFF", "#1B2B44", "#C0392B"],
      must=["장마다 결론 띠 한 줄", "단정형 제목 한 문장", "숫자 · 법령에는 출처"], dont=["작은 글씨로 채운 장", "사진만 있는 장", "강조색을 여러 가지로"],
      band="밝은 방에서는 밝은 바탕 — 한 장에 메시지 하나만 남깁니다"),
 dict(k="실습 안내 교안", sub="레인 · 순서 · 초시계", title="실습 안내 장은 멀리서 보이는 큰 숫자와 순서만 둡니다",
      why="교육생이 장비를 들고 움직이며 봅니다. 읽는 화면이 아니라 흘끗 보는 화면이므로 순서 · 시간 · 내 자리만 크게 둡니다.",
      pat="오늘 순서 → 레인 배치 → 한 동작씩 → 초시계", sty="볼드 타이포 + 플랫", typ="숫자 96 이상 · 동작 이름 40 이상",
      mot="초시계 · 교대 신호만 움직임",
      pal=["#12355B", "#5B6B82", "#D9480F", "#F7F8FA", "#111827", "#C92A2A"],
      must=["레인 · 조 번호를 크게", "남은 시간(초시계)", "안전 주의는 빨강 한 줄"], dont=["긴 설명 문장", "생성 그림으로 그린 정밀 자세", "움직이는 배경 · 장식"],
      band="실습 화면은 읽히는 것이 아니라 보이는 것 — 숫자와 순서만"),
 dict(k="지휘훈련 · XVR 브리핑", sub="어두운 방", title="어두운 방의 지휘훈련 화면은 검은 바탕에 호박색 하나",
      why="가상재난 화면과 나란히 놓입니다. 밝은 장이 끼면 눈이 다시 적응해야 하므로 바탕을 어둡게 맞추고 상황 정보만 띄웁니다.",
      pat="상황 부여 → 지도 · 배치 → 판단 질문 → 돌아보기", sty="OLED 다크 + 실시간 모니터링", typ="본문 28 이상 · 굵기 600(어두운 바탕은 굵게)",
      mot="0.15~0.25초로 짧게 · 경고만 깜빡임",
      pal=["#1F2A3A", "#8FA0B8", "#FF9F1C", "#0B0F14", "#E8EDF3", "#FF5C5C"], lab=DARK,
      must=["시각 · 경과 시간 표시", "상태는 색 + 글자로", "판단 질문은 한 장에 하나"], dont=["흰 바탕 장 끼워 넣기", "네온 · 빛 번짐 장식", "빨강을 장식으로 쓰기"],
      band="어두운 방에서는 화면도 어둡게 — 빨강은 경고에만 아껴 둡니다"),
 dict(k="드론 교안", sub="어두운 판", title="드론 교안은 남색 카드와 주황 결론 띠를 그대로 다듬습니다",
      why="영상과 열화상 사진이 주인공입니다. 어두운 남색 바탕이 사진을 살리고, 주황 띠가 그 장의 결론을 붙잡습니다.",
      pat="사진 · 영상 → 판독 포인트 3칸 → 결론 띠", sty="모던 다크 (HUD 는 조준선 장면에만)", typ="설명 24~26 · 핵심 숫자와 행동 34 이상",
      mot="카드 떠오름 · 사진 확대 · 선 닦아내기",
      pal=["#10264A", "#9FB0CC", "#F0863A", "#0A1423", "#F2F5FA", "#FF6B5E"], lab=DARK,
      must=["사진 장에 판독 포인트 3칸", "시행 · 검토 · 계획 구분", "맨 아래 주황 결론 띠"], dont=["그러데이션 글씨 · 유리 상자", "사진 · 영상만 있는 장", "확인하지 못한 숫자"],
      band="사진이 말하게 두고, 주황 띠 한 줄로 결론을 붙잡습니다"),
 dict(k="일반인 안전교육", sub="심폐소생술 등", title="일반인 교육은 쉬운 말, 큰 번호, 따라 할 행동 하나",
      why="처음 배우는 사람이 대상입니다. 전문 용어와 통계보다 지금 따라 할 동작 하나가 기억에 남습니다.",
      pat="실제 사례 → 왜 필요한가 → 순서대로 → 실습", sty="플랫 + 접근성 중심", typ="본문 30 이상 · 한 장에 짧은 문장 하나",
      mot="순서 번호만 차례로 · 0.5초",
      pal=["#0F4C5C", "#5F6F7A", "#D9480F", "#FFFBF5", "#1F2933", "#C1121F"],
      must=["동작 순서에 큰 번호", "실제 사례는 출처와 함께", "최신 지침 기준 · 실명 없이"], dont=["생성 그림으로 그린 손 위치", "전문 용어 · 약어", "겁을 주는 사진"],
      band="한 장에 행동 하나 — 번호를 따라 하면 끝나게 만듭니다"),
 dict(k="학교장 업무보고 슬라이드", sub="대면 7~10분", title="학교장 보고는 결론을 첫 장에, 색은 주황 하나로",
      why="결재권자는 짧은 시간 안에 판단합니다. 무엇을 결정해 달라는지가 먼저 보이고 근거가 뒤따라야 합니다.",
      pat="결론 · 건의 → 배경 → 현황 → 안 → 비교 → 절차", sty="임원 대시보드 + 스위스 모더니즘", typ="제목 60 · 숫자 64~150 · 설명 24~30",
      mot="장마다 클릭 1~4번 · 한 클릭 = 한 메시지",
      pal=["#0B1B33", "#5E6B80", "#E8590C", "#F6F8FB", "#1B2B44", "#B42318"],
      must=["첫 내용 장에 건의 사항", "원문 용어 · 수치 그대로", "부록에 근거 표 · 예상 질의"], dont=["원문에 없는 숫자", "보고자 성명 · 내선번호", "장식용 사진"],
      band="결론부터 — 결정할 것이 첫 장에서 보여야 합니다"),
 dict(k="A4 한 장 보고서", sub="인쇄 · 흑백 복사", title="한 장 보고서는 흑백으로 복사해도 구분되어야 합니다",
      why="결재 문서는 인쇄 · 복사되어 돌아다닙니다. 색이 빠져도 굵기 · 선 · 기호(▲▼)로 뜻이 남아야 합니다.",
      pat="제목 · 요지 → 현황 → 계획 → 협조 · 건의", sty="E-잉크 · 페이퍼 + 미니멀", typ="글꼴 · 크기는 기관 양식을 따름",
      mot="없음(인쇄물)",
      pal=["#000000", "#595959", "#1F3864", "#FFFFFF", "#111111", "#C00000"], lab=["제목", "보조 글", "강조", "종이", "본문", "주의"],
      must=["첫 부분에 보고 요지", "숫자는 표와 ▲▼", "없는 숫자는 「확인 필요」"], dont=["색으로만 구분한 표", "옅은 회색 글자", "면을 채운 진한 바탕"],
      band="색을 빼고도 읽히면 통과 — 인쇄 전에 흑백으로 한 번 봅니다"),
 dict(k="업무용 인포그래픽", sub="한 장 그림", title="업무용 인포그래픽은 흰 바탕, 남색과 회색, 강조 한 곳",
      why="보고서에 붙거나 따로 공유됩니다. 장식이 줄수록 숫자와 순서가 먼저 읽힙니다.",
      pat="제목(결론) → 큰 숫자 → 흐름 · 비교 → 출처", sty="스위스 모더니즘 + 벤토 그리드", typ="제목 굵기 800 · 숫자를 가장 크게",
      mot="없음(그림 한 장)",
      pal=["#1F3A5F", "#6B7688", "#E8590C", "#FFFFFF", "#1B2B44", "#C0392B"],
      must=["꼭 필요한 정보에만 강조", "출처 · 기준일", "휴대전화에서 확대 없이 읽힘"], dont=["아이콘 · 장식으로 채우기", "색 여러 가지", "흐린 숫자 · 오탈자"],
      band="덜어낼수록 숫자가 먼저 보입니다 — 강조는 한 곳"),
 dict(k="단톡방 공지 그림", sub="휴대전화 세로", title="단톡방 공지 그림은 세로 한 장, 누르기 전에 읽혀야 합니다",
      why="채팅 창에서 작은 그림으로 먼저 보입니다. 누르기 전에도 무엇을 · 언제까지가 읽혀야 합니다.",
      pat="무엇 → 언제 · 어디 → 할 일 → 문의", sty="볼드 타이포 + 플랫", typ="맨 윗줄을 가장 크게 · 본문은 4~6줄",
      mot="없음(그림 한 장)",
      pal=["#12355B", "#5B6B82", "#D9480F", "#FFFFFF", "#101828", "#C92A2A"],
      must=["대상 · 일정 · 장소 · 요청 행동", "날짜에는 요일 함께", "맨 위에 가장 큰 한 줄"], dont=["가로로 긴 그림", "칸 많은 표 · 작은 글씨", "개인 전화번호 등 개인정보"],
      band="작게 보여도 읽히는 한 줄 — 나머지는 그 아래에 짧게"),
 dict(k="앱 화면 · 대시보드", sub="TAESTEP", title="앱 화면은 먹색 바탕에 주황 하나, 그림자와 유리는 없습니다",
      why="매일 여는 도구입니다. 꾸밈보다 익숙한 배치와 빠른 반응이 먼저이고, 색이 적을수록 상태가 눈에 띕니다.",
      pat="요약 숫자 → 확인할 일 → 목록 → 상세", sty="플랫 + 데이터 밀집 대시보드", typ="화면 제목 · 구역 · 본문 · 보조 글 네 단계",
      mot="0.15초 안팎 · 누르면 바로 반응",
      pal=["#1C1E20", "#2E3134", "#F0863A", "#121314", "#F2F2F2", "#A0A4AA"], lab=["카드 면", "선", "강조", "바탕", "글자", "보조 글"],
      must=["빈 화면 · 실패 화면을 따로", "다음에 할 일 단추", "모서리 8px 안팎"], dont=["보라 · 파랑 그라데이션 · 빛 번짐", "카드 그림자 · 유리 흐림", "이모지 · 뜻 없는 영어 꼬리표"],
      band="색이 하나면 그 색이 곧 신호 — 주황은 주의와 관리자에만"),
 dict(k="행사 · 수료식 · 현수막", sub="멀리서 보는 출력물", title="현수막과 포스터는 멀리서 읽히는 한 줄이 전부입니다",
      why="걸어가며 몇 초 봅니다. 행사 이름 · 날짜 · 장소 세 가지가 가장 먼 자리에서 읽히면 성공입니다.",
      pat="행사 이름 → 날짜 · 장소 → 주최", sty="볼드 타이포 + 과장된 미니멀리즘", typ="행사 이름 한 줄 · 굵기 800~900",
      mot="없음(출력물)",
      pal=["#0B1B33", "#5E6B80", "#B8860B", "#FFFFFF", "#0B1B33", "#C8102E"], lab=["주색", "보조", "강조(금)", "바탕", "글자", "포인트"],
      must=["이름 · 날짜 · 장소 세 줄", "기관 표지는 공식 파일로", "출력 전 실제 크기로 확인"], dont=["긴 인사말 문장", "생성 그림 속 틀린 계급장 · 복장", "사진 위에 겹친 글자"],
      band="가장 먼 자리에서 세 줄이 읽히면 됩니다"),
 dict(k="유인물 · 활동지", sub="손으로 적는 종이", title="활동지는 쓸 칸을 넓게, 읽을 글은 짧게 둡니다",
      why="교육생이 손으로 적습니다. 인쇄 · 복사를 전제로 흑백에서 선명하고 적을 자리가 충분해야 합니다.",
      pat="오늘 목표 → 빈칸 · 점검표 → 돌아보기", sty="E-잉크 · 페이퍼 + 에디토리얼 그리드", typ="글꼴 · 크기는 기관 양식 · 줄 간격 넉넉히",
      mot="없음(인쇄물)",
      pal=["#222222", "#6B6B6B", "#1F3864", "#FFFFFF", "#111111", "#E6E6E6"], lab=["제목", "보조 글", "강조", "종이", "본문", "빈칸 면"],
      must=["교안과 같은 숫자 · 순서", "손글씨가 들어갈 칸 높이", "이름 · 날짜 · 조 적는 칸"], dont=["슬라이드를 줄여 그대로 인쇄", "진한 바탕 면", "교안과 다른 용어"],
      band="활동지의 주인공은 빈칸 — 적을 자리를 먼저 그립니다"),
]

# ───────── 견본 그림(760×380) ─────────
def bx(l, t, w, h, st="", inner=""):
    return "<div class='abs' style='left:%dpx;top:%dpx;width:%dpx;height:%dpx;%s'>%s</div>" % (l, t, w, h, st, inner)
def tx(l, t, w, s, fs, c, wt=700, al="left"):
    return bx(l, t, w, int(fs * 1.3), "font-size:%dpx;color:%s;font-weight:%d;text-align:%s;line-height:1.3;white-space:nowrap" % (fs, c, wt, al), s)
def bars(l, t, w, n, c, h=10, gap=12, last=0.6):
    return "".join(bx(l, t + i * (h + gap), int(w * (last if i == n - 1 else 1)), h, "background:%s;border-radius:5px" % c) for i in range(n))

def mock(i, P):
    m, s2, a, bg, ink, wr = P
    ln = "#D5DCE8"
    if i == 0:
        h = bx(40, 34, 44, 5, "background:%s" % a) + tx(40, 48, 600, "제목은 단정형 한 문장", 30, m, 800)
        for k in range(3):
            x = 40 + k * 232
            h += bx(x, 112, 216, 170, "background:#fff;border:2px solid %s;border-radius:12px" % ln) + tx(x + 18, 122, 80, str(k + 1), 44, a if k == 0 else m, 900) + bars(x + 18, 196, 180, 3, "#C5CDDA")
        return h + bx(40, 304, 680, 46, "background:%s;border-radius:8px" % a) + tx(58, 311, 500, "결론 띠 한 줄", 24, "#fff", 800)
    if i == 1:
        h = tx(40, 30, 400, "2조 · 착용 → 확인", 30, m, 800) + bx(40, 92, 280, 150, "background:%s;border-radius:14px" % m) + tx(40, 108, 280, "06:00", 88, "#fff", 900, "center") + tx(40, 252, 280, "남은 시간", 24, s2, 700, "center")
        for k in range(6):
            x = 350 + (k % 3) * 124; y = 92 + (k // 3) * 106; on = k == 1
            h += bx(x, y, 110, 92, "background:%s;border:2px solid %s;border-radius:12px" % (a if on else "#fff", a if on else ln)) + tx(x, y + 14, 110, str(k + 1), 48, "#fff" if on else m, 900, "center")
        return h + bx(40, 312, 680, 40, "background:#fff;border:2px solid %s;border-radius:8px" % wr) + tx(56, 316, 600, "안전 주의 한 줄", 24, wr, 800)
    if i == 2:
        h = bx(0, 0, 760, 54, "background:%s" % m) + tx(24, 11, 300, "상황 2 · 화재", 24, ink, 800) + tx(520, 11, 216, "경과 12:40", 24, a, 800, "right")
        h += bx(24, 74, 420, 282, "background:#10161E;border:1px solid #2A3646;border-radius:10px;background-image:linear-gradient(#1B2532 1px,transparent 1px),linear-gradient(90deg,#1B2532 1px,transparent 1px);background-size:42px 42px")
        h += bx(190, 170, 26, 26, "background:%s;border-radius:50%%" % wr) + bx(280, 250, 18, 18, "background:%s;border-radius:50%%" % a) + bx(110, 260, 18, 18, "background:%s;border-radius:50%%" % s2) + bx(150, 130, 110, 110, "border:2px dashed %s;border-radius:50%%" % wr)
        for k, (c, t) in enumerate([(wr, "위험"), (a, "진행"), (s2, "대기")]):
            y = 74 + k * 74
            h += bx(464, y, 272, 62, "background:%s;border-radius:10px" % m) + bx(480, y + 22, 18, 18, "background:%s;border-radius:50%%" % c) + tx(512, y + 14, 200, t, 24, ink, 700)
        return h + bx(464, 300, 272, 56, "border:2px solid %s;border-radius:10px" % a) + tx(464, 312, 272, "판단 질문 하나", 24, a, 800, "center")
    if i == 3:
        h = bx(40, 34, 44, 5, "background:%s" % a) + tx(40, 46, 600, "열화상이 먼저 찾습니다", 30, ink, 800)
        h += bx(40, 104, 330, 186, "border-radius:12px;background:linear-gradient(135deg,#1B3157,#2C4A7A 45%,#7A4A2E 78%,#D98A3D)") + bx(170, 160, 70, 70, "border:2px solid #fff;border-radius:50%;opacity:.85") + bx(204, 150, 2, 90, "background:#fff;opacity:.7") + bx(160, 194, 90, 2, "background:#fff;opacity:.7")
        for k in range(3):
            y = 104 + k * 64
            h += bx(390, y, 330, 54, "background:%s;border:1px solid #23406F;border-radius:10px" % m) + tx(406, y + 10, 40, str(k + 1), 24, a, 900) + bars(446, y + 22, 250, 1, s2, 10, 0, 0.8)
        return h + bx(40, 306, 680, 46, "background:%s;border-radius:8px" % a) + tx(58, 313, 500, "결론 띠 한 줄", 24, "#1A0F06", 800)
    if i == 4:
        h = tx(40, 34, 680, "쓰러진 사람을 보면", 32, m, 800)
        for k, t in enumerate(["확인", "신고", "압박"]):
            x = 40 + k * 232
            h += bx(x, 104, 216, 200, "background:#fff;border:2px solid #E4DCCF;border-radius:16px") + bx(x + 68, 124, 80, 80, "background:%s;border-radius:50%%" % (a if k == 0 else m)) + tx(x + 68, 135, 80, str(k + 1), 44, "#fff", 900, "center") + tx(x, 224, 216, t, 36, ink, 800, "center")
        return h + tx(40, 322, 680, "한 장에 행동 하나", 24, s2, 700)
    if i == 5:
        h = bx(40, 34, 44, 5, "background:%s" % a) + tx(40, 46, 640, "건의: 결정할 것 한 줄", 30, m, 800)
        h += bx(40, 106, 300, 200, "background:#fff;border:3px solid %s;border-radius:12px" % m) + tx(60, 116, 260, "3", 110, a, 900) + bars(60, 262, 240, 2, "#C5CDDA", 10, 10)
        for k in range(2):
            y = 106 + k * 104
            h += bx(360, y, 360, 96, "background:#fff;border:2px solid %s;border-radius:12px" % ln) + tx(378, y + 12, 200, ["배경", "근거"][k], 24, m, 800) + bars(378, y + 54, 320, 2, "#C5CDDA", 8, 10)
        return h + bx(40, 336, 680, 3, "background:%s" % ln) + bx(40, 334, 230, 6, "background:%s" % a)
    if i == 6:
        def page(x, gray):
            c1 = "#111"; c2 = "#444" if gray else a; c3 = "#333" if gray else wr
            p = bx(x, 20, 250, 340, "background:#fff;border:1px solid #BFC6D1") + bx(x + 20, 40, 210, 28, "border-top:3px solid %s;border-bottom:1px solid %s" % (c1, c1)) + tx(x + 20, 76, 210, "요지", 24, c2, 800) + bars(x + 20, 114, 210, 3, "#9AA3B0", 7, 9)
            for r in range(3):
                for c in range(3):
                    p += bx(x + 20 + c * 70, 176 + r * 30, 70, 30, "border:1px solid #777;%s" % ("background:#E6E6E6" if r == 0 else ""))
            p += tx(x + 172, 207, 50, "▲", 24, c3, 900) + tx(x + 172, 237, 50, "▼", 24, c2, 900) + bars(x + 20, 284, 210, 3, "#9AA3B0", 7, 9)
            return p
        return page(90, False) + page(420, True) + tx(90, 0, 0, "", 1, "#000")
    if i == 7:
        h = tx(40, 30, 680, "세 단계면 끝납니다", 32, m, 800) + bx(40, 82, 60, 4, "background:%s" % a)
        for k, t in enumerate(["접수", "검토", "지정"]):
            x = 40 + k * 240
            h += bx(x, 120, 200, 150, "background:%s;border-radius:6px" % (a if k == 2 else ("#EEF1F5" if k == 0 else "#DDE3EB"))) + tx(x + 18, 132, 100, "0%d" % (k + 1), 40, "#fff" if k == 2 else m, 900) + tx(x + 18, 208, 160, t, 30, "#fff" if k == 2 else ink, 800)
            if k < 2: h += tx(x + 200, 172, 40, "›", 36, s2, 800, "center")
        return h + bx(40, 300, 680, 2, "background:#C5CDDA") + tx(40, 312, 680, "출처 · 기준일", 24, s2, 600)
    if i == 8:
        h = bx(250, 14, 196, 352, "background:#fff;border:6px solid #1B1F26;border-radius:26px") + bx(256, 20, 184, 120, "background:%s;border-radius:20px 20px 0 0" % m) + tx(256, 40, 184, "교육 안내", 30, "#fff", 900, "center") + tx(256, 88, 184, "○월 ○일(수)", 26, "#FFD8A8", 800, "center")
        h += bars(274, 162, 148, 4, "#C5CDDA", 9, 13) + bx(274, 268, 148, 40, "background:%s;border-radius:8px" % a) + tx(274, 273, 148, "할 일", 24, "#fff", 800, "center")
        h += bx(500, 120, 200, 150, "background:#fff;border-radius:4px 16px 16px 16px;border:1px solid #D5DCE8") + bx(512, 132, 70, 126, "background:%s;border-radius:6px" % m) + bx(520, 142, 54, 10, "background:#fff;border-radius:3px") + bx(520, 160, 40, 8, "background:#FFD8A8;border-radius:3px") + tx(592, 170, 100, "작게도", 24, ink, 700) + tx(592, 204, 100, "읽힘", 24, a, 800)
        return h + tx(40, 170, 200, "세로 한 장", 28, m, 800)
    if i == 9:
        h = tx(28, 22, 300, "대시보드", 28, ink, 800)
        for k, (v, t) in enumerate([("12", "확인할 일"), ("4", "기한 임박"), ("86%", "진행률")]):
            x = 28 + k * 238
            h += bx(x, 76, 224, 110, "background:%s;border:1px solid %s;border-radius:8px" % (m, s2)) + tx(x + 16, 84, 190, v, 46, a if k == 1 else ink, 800) + tx(x + 16, 144, 190, t, 24, wr, 600)
        for k in range(3):
            y = 204 + k * 50
            h += bx(28, y, 704, 42, "border-bottom:1px solid %s" % s2) + bx(40, y + 14, 12, 12, "background:%s;border-radius:50%%" % (a if k == 0 else s2)) + bars(68, y + 14, 380, 1, "#3A3E42", 12, 0, 1 - k * 0.2)
        return h + bx(600, 20, 132, 42, "background:%s;border-radius:8px" % ink) + tx(600, 26, 132, "새로 만들기", 24, bg, 800, "center")
    if i == 10:
        h = bx(30, 30, 700, 120, "background:%s" % m) + bx(30, 30, 700, 8, "background:%s" % a) + tx(30, 52, 700, "제○기 수료식", 52, "#fff", 900, "center") + tx(30, 116, 700, "날짜 · 장소", 24, "#D9DEE8", 700, "center")
        h += bx(120, 176, 140, 190, "background:#fff;border:1px solid #BFC6D1") + bx(120, 176, 140, 70, "background:%s" % m) + tx(120, 190, 140, "행사", 30, "#fff", 900, "center") + bx(140, 262, 100, 4, "background:%s" % a) + bars(140, 282, 100, 3, "#C5CDDA", 8, 10)
        return h + tx(300, 220, 420, "가장 먼 자리에서", 28, ink, 800) + tx(300, 262, 420, "세 줄이 읽히게", 28, a, 800)
    h = bx(255, 14, 250, 352, "background:#fff;border:1px solid #BFC6D1") + tx(275, 26, 210, "활동지", 26, m, 900) + bx(275, 64, 210, 2, "background:#222")
    for k, t in enumerate(["이름", "날짜", "조"]):
        h += bx(275 + k * 72, 76, 66, 30, "border:1px solid #777") 
    for k in range(3):
        y = 122 + k * 34
        h += bx(275, y, 20, 20, "border:2px solid #222") + bars(305, y + 6, 180, 1, "#9AA3B0", 8, 0, 1 - k * 0.15)
    h += bx(275, 232, 210, 118, "border:2px solid #222;background:%s" % wr)
    return h + tx(40, 150, 200, "빈칸이", 28, m, 800) + tx(40, 190, 200, "주인공", 28, a, 800) + tx(530, 270, 200, "적는 칸", 24, s2, 700)

def make_tiles():
    sp = []
    for i, r in enumerate(RX):
        bgc = {6: "#E9EDF2", 8: "#E9EDF2", 10: "#EEF1F5", 11: "#EEF1F5"}.get(i, r["pal"][3])
        sp.append(dict(out="taestep/media/dref/rx-%02d.jpg" % (i + 1), w=760, h=380, bg=bgc, html=mock(i, r["pal"])))
    tiles(sp)

# ───────── 장 ─────────
@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 006 · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1700, 250, "같은 내용도 쓰임이 다르면<br>처방이 다릅니다", fs=96, color=WHITE, weight=900, lh=1.16, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 490, 1600, 100, "내 업무 12가지 — 교안 · 보고 · 공지 · 앱 화면에 맞춘<br>스타일 · 6색 · 글자 · 움직임 · 하지 말 것", fs=32, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    for i, r in enumerate(RX):
        c, rr = i % 6, i // 6; x = 110 + c * 286; y = 660 + rr * 120
        els.append(T(p, x, y, 270, 40, "%02d %s" % (i + 1, SHORT[i]), fs=24, color="#C9D3E3", weight=700, lh=1.2, anim="fade", delay=0.8 + i * 0.04))
        for j, col in enumerate(r["pal"]):
            els.append(S(p, x + j * 43, y + 44, 39, 28, col, shape="rect", radius=4, stroke="#3A4A66", sw=1, anim="rise", dur=0.5, delay=0.9 + i * 0.04 + j * 0.02))
    els.append(T(p, 110, 960, 1500, 40, "인천소방학교 지휘역량강화센터 · 교안 · 문서 제작 참고 · 팔레트는 제안(판단)", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=1.2))
    return D.slide("cover", els, D.dark_bg(), "[표지] 열두 처방의 6색 띠를 한눈에. 같은 기관 · 같은 내용이라도 쓰임(강의실 · 어두운 방 · 인쇄 · 휴대전화)에 따라 처방이 달라진다는 것이 이 교안의 요지.\n" + NOTE, tr="fade")

@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약") + [D.H1(p, "원칙으로 방향을 잡고, 처방으로 바로 만듭니다")]
    items = [("6 + 5", "원칙", "원자료의 설계 원칙 여섯 가지를<br>소방 교육 · 보고의 예로 풀고,<br>우리가 정한 원칙 다섯 가지를<br>더했습니다."),
             ("12", "처방", "실제로 만드는 것 열두 가지.<br>왜 · 패턴 · 스타일 · 6색 ·<br>글자 · 움직임 · 하지 말 것을<br>한 장에 담았습니다."),
             ("1", "지시문", "처방 번호와 한 줄 조건만<br>적으면 됩니다. 마지막 장의<br>문장을 복사해 Claude 에게<br>그대로 시킵니다.")]
    for k, (no, t, d) in enumerate(items):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 600, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 290, 460, 130, no, fs=110, color=ORG if k == 1 else NAVY, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 450, 460, 60, t, fs=40, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 540, 480, 280, d, fs=30, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "스타일을 고르기 전에 쓰임부터 — 어디서, 누가, 얼마나 멀리서 보는가", 4)
    return D.slide("summary", els, D.light_bg(n), "[클릭] 1 · 2 · 3 카드, 4 결론 띠.\n[말할 내용] 원자료는 업종 161개의 처방이다. 우리는 업종이 하나(소방 교육 · 행정)이므로 업종 대신 쓰임 12가지로 다시 썼다.\n" + NOTE)

@D.add
def howto(n, N):
    p = "hw"; els = D.chrome(n, N, "처방전 읽는 법") + [D.H1(p, "처방 한 장은 여섯 칸으로 읽습니다")]
    cells = [("왜", "이 쓰임이 왜 이런 방향인가.<br>견본보다 먼저 읽는 맥락."), ("패턴", "장 · 구역의 뼈대.<br>무엇을 어떤 순서로 놓는가."),
             ("스타일", "전체 모양의 이름.<br>낯선 이름은 레퍼런스 005 에서."), ("색 · 글자", "역할이 정해진 여섯 색과<br>글자 크기 · 굵기 기준."),
             ("움직임", "등장 · 반응의 길이(초).<br>인쇄물은 「없음」."), ("꼭 · 금지", "반드시 넣을 것과<br>하지 말 것 세 줄씩.")]
    for k, (t, d) in enumerate(cells):
        r, c = divmod(k, 3); x = 110 + c * 580; y = 250 + r * 310
        hot = k == 5
        els += [D.card(p, x, y, 540, 280, step=r + 1, anim="rise", dur=0.55, delay=c * 0.1, stroke=ORG if hot else LINE, sw=3 if hot else 2),
                T(p, x + 34, y + 30, 90, 60, "%d" % (k + 1), fs=48, color=ORG if hot else GRY, weight=900, lh=1.0, step=r + 1, anim="fade", delay=0.15 + c * 0.1),
                T(p, x + 110, y + 30, 400, 60, t, fs=40, color=NAVY, weight=800, lh=1.2, step=r + 1, anim="fade", delay=0.15 + c * 0.1),
                T(p, x + 34, y + 124, 480, 130, d, fs=28, color=INK, weight=500, lh=1.5, step=r + 1, anim="fade", delay=0.2 + c * 0.1)]
    els += D.band(p, "외우는 규칙이 아니라 까닭이 붙은 처방 — 「왜」부터 읽습니다", 3, y=892)
    return D.slide("howto", els, D.light_bg(n), "[클릭] 1 윗줄, 2 아랫줄, 3 결론 띠.\n[출처] 여섯 칸 구성(왜 · 패턴 · 스타일 · 색과 글자 · 효과 · 필수와 금지)은 원자료의 카드 구성을 따름. 각 칸의 풀이는 우리말로 새로 씀.\n" + NOTE)

PR = [("1", "신뢰가 걸린 자료는 꾸밈을 뺀다", "돈 · 건강 · 권리를 맡기는 일일수록<br>장식보다 높은 대비와 정돈이 답.", "결재 문서 · 법령 근거 표에는<br>그라데이션 · 장식 없이 표와 선만"),
      ("2", "숫자를 오래 보는 화면은 어둡게,<br>읽는 자료는 밝게", "지켜보는 화면과 읽는 화면은<br>기본 바탕이 다르다.", "지휘훈련 · 관제 화면은 어두운 바탕,<br>교안 · 보고서는 밝은 바탕"),
      ("3", "움직임의 길이에는 까닭이 있다", "도구는 0.15초 안팎, 보통 반응은<br>0.2~0.25초, 여유는 0.4~0.6초.", "앱 단추는 짧게, 표지 · 구역 장은<br>천천히 — 속도도 메시지"),
      ("4", "마음을 움직일 때만 채도를 올린다", "감정에 호소하면 선명하게,<br>견주고 따질 때는 차분하게.", "안전 캠페인 포스터는 선명하게,<br>후보지 비교표는 채도 낮게"),
      ("5", "누구나 읽히는 것이<br>스타일보다 먼저", "대비 · 글자 크기가 깨지면<br>어떤 스타일도 틀린 선택.", "수료 · 미수료를 색만이 아니라<br>글자와 기호로도 구분"),
      ("6", "하지 말 것이 절반이다", "금지 항목은 실제로 실패한<br>사례를 줄여 놓은 것.", "처방마다 「하지 말 것」 세 줄을<br>만들기 전에 먼저 읽는다")]

def principle_slide(part):
    def fn(n, N):
        p = "pr%d" % part; els = D.chrome(n, N, "설계 원칙 %s — 처방이 갈리는 기준" % ("①" if part == 0 else "②")) + [D.H1(p, ["믿음 · 바탕 · 속도 — 처방이 갈리는 첫 세 기준", "채도 · 접근성 · 금지 — 나머지 세 기준"][part])]
        for k, (no, t, b, ex) in enumerate(PR[part * 3: part * 3 + 3]):
            x = 110 + k * 580
            els += [D.card(p, x, 240, 540, 630, step=k + 1, anim="rise", dur=0.6),
                    T(p, x + 36, 268, 120, 90, no, fs=80, color=ORG, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.1),
                    T(p, x + 36, 376, 480, 110, t, fs=34, color=NAVY, weight=800, lh=1.3, valign="middle", step=k + 1, anim="fade", delay=0.15),
                    T(p, x + 36, 504, 480, 110, b, fs=28, color=INK, weight=500, lh=1.5, step=k + 1, anim="fade", delay=0.2),
                    S(p, x + 36, 640, 468, 2, LINE, shape="rect", radius=0, step=k + 1, anim="wipe", dur=0.5, delay=0.25),
                    T(p, x + 36, 660, 200, 40, "우리 자료에서는", fs=24, color=ORG, weight=800, lh=1.3, step=k + 1, anim="fade", delay=0.3),
                    T(p, x + 36, 708, 480, 130, ex, fs=28, color=INK, weight=600, lh=1.5, step=k + 1, anim="fade", delay=0.3)]
        els += D.band(p, ["꾸밈 · 바탕 · 속도는 취향이 아니라 쓰임이 정합니다", "예쁜 것보다 먼저 — 읽히는가, 하지 말 것을 지켰는가"][part], 4, y=892)
        return D.slide("principle%d" % (part + 1), els, D.light_bg(n),
            "[클릭] 1 · 2 · 3 카드, 4 결론 띠.\n[출처] 원칙의 갈래 여섯 가지와 움직임 시간(150ms · 200~250ms · 400~600ms)은 원자료. 제목 · 풀이는 우리말로 새로 썼고 「우리 자료에서는」 줄은 우리 판단.\n" + NOTE)
    return fn
D.add(principle_slide(0)); D.add(principle_slide(1))

@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 원칙 — 사이트에 없는 것") + [D.H1(p, "여기에 우리가 정한 다섯 가지를 더합니다")]
    rows = [("한 장 = 메시지 하나", "제목은 단정형 한 문장, 맨 아래 결론 띠 한 줄"),
            ("글자는 24 이상", "1920 화면 기준. 그보다 작은 설명 · 각주는 만들지 않는다"),
            ("강조색은 하나", "두 번째 색은 뜻이 있을 때만(예: 출동 = 파랑 · 교육 = 주황)"),
            ("AI 티를 지운다", "보라 · 파랑 그라데이션, 빛 번짐, 유리 효과, 이모지를 쓰지 않는다"),
            ("명조 · 궁서를 쓰지 않는다", "옛 느낌의 글꼴 대신 Pretendard 굵게, 자간 좁게")]
    for k, (t, d) in enumerate(rows):
        y = 240 + k * 126
        els += [D.card(p, 110, y, 1700, 110, step=k + 1, anim="rise", dur=0.5),
                T(p, 140, y, 80, 110, str(k + 1), fs=56, color=ORG if k == 3 else NAVY, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.1),
                T(p, 230, y, 560, 110, t, fs=36, color=NAVY, weight=800, valign="middle", lh=1.2, step=k + 1, anim="fade", delay=0.15),
                T(p, 800, y, 990, 110, d, fs=28, color=INK, weight=500, valign="middle", lh=1.4, step=k + 1, anim="fade", delay=0.2)]
    els += D.band(p, "열두 처방은 모두 이 다섯 가지 위에서 쓰였습니다", 6, y=892)
    return D.slide("ours", els, D.light_bg(n),
        "[클릭] 1~5 원칙, 6 결론 띠.\n[출처] 이 저장소 작업 규칙(CLAUDE.md)의 사용자 결정 — 슬라이드 품질 기준(2026-12-13), 기기별 시인성 점검(2026-12-02, 글자 24 이상), 앱 화면의 꾸밈 기준(2026-12-17), 공기호흡기 교안 V3(2026-12-22, 명조 · 궁서 안 씀). 원자료에는 없는 내용.\n" + NOTE)

@D.add
def index(n, N):
    p = "ix"; els = D.chrome(n, N, "처방 12 · 차례") + [D.H1(p, "만드는 것을 고르면 처방이 나옵니다")]
    for i, r in enumerate(RX):
        rr, c = divmod(i, 4); x = 110 + c * 430; y = 240 + rr * 214
        kw = dict(step=rr + 1, link="slide:rx%02d" % (i + 1))
        els += [D.card(p, x, y, 410, 194, anim="rise", dur=0.5, delay=c * 0.08, **kw),
                T(p, x + 24, y + 18, 80, 50, "%02d" % (i + 1), fs=36, color=ORG, weight=900, lh=1.2, anim="fade", delay=0.1 + c * 0.08, **kw),
                T(p, x + 24, y + 68, 370, 44, r["k"], fs=28, color=NAVY, weight=800, lh=1.3, anim="fade", delay=0.12 + c * 0.08, **kw),
                T(p, x + 24, y + 108, 370, 36, r["sub"], fs=24, color=MUT, weight=600, lh=1.3, anim="fade", delay=0.14 + c * 0.08, **kw)]
        for j, col in enumerate(r["pal"]):
            els.append(S(p, x + 24 + j * 61, y + 154, 56, 18, col, shape="rect", radius=4, stroke="#C5CDDA", sw=1, anim="fade", delay=0.2 + c * 0.08, **kw))
    els += D.band(p, "발표 화면에서 칸을 누르면 그 처방으로 갑니다", 4, y=892)
    return D.slide("index", els, D.light_bg(n), "[클릭] 1 · 2 · 3 줄, 4 결론 띠. 칸을 누르면 해당 처방 장으로 이동(발표 화면).\n[구성] 교안 5(①~⑤) · 보고 3(⑥~⑧) · 공지와 화면 2(⑨ · ⑩) · 출력물 2(⑪ · ⑫).\n" + NOTE)

def rx_slide(i):
    r = RX[i]
    def fn(n, N):
        p = "x%02d" % (i + 1); P = r["pal"]
        els = D.chrome(n, N, "처방 %02d · %s — %s" % (i + 1, r["k"], r["sub"])) + [D.H1(p, r["title"], fs=50)]
        # 왼쪽
        els += [D.card(p, 110, 236, 900, 136, anim="fade", dur=0.4),
                D.tag(p, 134, 256, 90, "왜", fill=ORG, anim="fade"),
                T(p, 244, 248, 750, 112, r["why"], fs=26, color=INK, weight=500, lh=1.42, valign="middle", anim="fade", delay=0.1)]
        for k, (lab, key) in enumerate([("패턴", "pat"), ("스타일", "sty"), ("글자", "typ"), ("움직임", "mot")]):
            y = 392 + k * 58
            els += [D.tag(p, 110, y + 4, 130, lab, fill=NAVY, step=1, anim="rise", dur=0.4, delay=k * 0.1),
                    T(p, 260, y, 750, 48, r[key], fs=26, color=NAVY if key == "sty" else INK, weight=800 if key == "sty" else 600, valign="middle", lh=1.2, step=1, anim="fade", delay=0.1 + k * 0.1)]
        for k, (lab, key, col) in enumerate([("꼭 넣을 것", "must", GRN), ("하지 말 것", "dont", RED)]):
            x = 110 + k * 460
            els += [D.card(p, x, 636, 440, 244, step=3, anim="rise", dur=0.5, delay=k * 0.12, stroke=col, sw=3),
                    T(p, x + 26, 650, 390, 44, lab, fs=28, color=col, weight=800, lh=1.3, step=3, anim="fade", delay=0.1 + k * 0.12),
                    T(p, x + 26, 700, 400, 170, "<br>".join("· " + s for s in r[key]), fs=25, color=INK, weight=600, lh=1.5, step=3, anim="fade", delay=0.15 + k * 0.12)]
        # 오른쪽
        els += [D.I(p, 1050, 236, 760, 380, "media/dref/rx-%02d.jpg" % (i + 1), radius=14, stroke=LINE, sw=2, anim="zoom", dur=0.6, delay=0.1)]
        els += chips(D, p, 1050, 640, P, w=118, h=92, gap=10.4, labels=r.get("lab", DEF), step=2, anim="rise", dur=0.5)
        c1 = contrast(P[4], P[3]); c2 = contrast(P[2], P[3])
        assert c1 >= 4.5, (r["k"], c1)
        msg = "글자 ↔ 바탕 대비 <b>%.1f:1</b> · 강조 ↔ 바탕 <b>%.1f:1</b><br>%s" % (c1, c2, "강조색도 글자로 쓸 수 있습니다" if c2 >= 4.5 else "강조색은 면 · 큰 글자에만 씁니다(본문 글자 금지)")
        els.append(T(p, 1050, 786, 760, 84, msg, fs=24, color=MUT, weight=600, lh=1.45, step=2, anim="fade", delay=0.3))
        els += D.band(p, r["band"], 4)
        notes = ("[클릭] 1 패턴 · 스타일 · 글자 · 움직임, 2 여섯 색과 대비, 3 꼭 넣을 것 · 하지 말 것, 4 결론 띠.\n"
                 "[판단] 이 처방의 팔레트 · 글자 · 움직임 기준은 이 교안의 제안이다(원자료의 업종 처방을 옮긴 것이 아님). 견본 그림은 배치를 보여 주는 약식 그림이고 그 안의 글 · 숫자는 예시.\n"
                 "[대비] 글자 %s ↔ 바탕 %s = %.2f:1, 강조 %s ↔ 바탕 = %.2f:1 (WCAG 2.x 식으로 계산).\n" % (P[4], P[3], c1, P[2], c2) + r.get("note", "") + NOTE)
        return D.slide("rx%02d" % (i + 1), els, D.light_bg(n), notes)
    return fn

RX[0]["note"] = "[근거] 슬라이드 품질 기준 · 기기별 시인성 점검(CLAUDE.md). 등장 시간은 레퍼런스 002(모션 타이밍)의 강의 화면 기준.\n"
RX[1]["note"] = "[근거] 공기호흡기 교안의 6레인 실습 · 초시계 장, 「정확해야 하는 장면은 생성 그림으로 그리지 않는다」(CLAUDE.md). 숫자 96 · 40 은 우리 기준(판단).\n"
RX[2]["note"] = "[근거] 원칙 2(지켜보는 화면은 어둡게) · 원칙 3(도구는 짧게). 「밝은 장이 끼면 눈이 다시 적응」은 일반적 경험에 따른 판단 — 수치 근거는 확인 필요.\n"
RX[3]["note"] = "[근거] 드론 교안 담당 규칙(CLAUDE.md): 어두운 판이 최신, 남색 카드 · 주황 결론 띠 · 차분한 모션, 고급 마감(lux)은 쓰지 않음, 사진만 있는 장 금지, 시행 · 검토 · 계획 구분.\n"
RX[4]["note"] = "[근거] 심폐소생술 교안 담당 규칙(CLAUDE.md): 사례는 출처 확인 · 실명 없음, 정확해야 하는 자세는 생성 그림으로 그리지 않음. 견본의 「확인 · 신고 · 압박」은 배치 예시이며 교육 내용은 최신 지침을 따른다.\n"
RX[5]["note"] = "[근거] taestep 스킬 3-1 「업무보고 교안」(2026-12-05 사용자 결정): 결론부터, 주황 한 가지, 제목 60 · 숫자 64~150 · 설명 24~30, 클릭 1~4번, 공개 저장소이므로 성명 · 내선번호 제외.\n"
RX[6]["note"] = "[근거] 사용자 프로필(짧은 보고는 A4 한 장, 숫자는 표와 ▲▼, 없는 숫자는 확인 필요). 글꼴 · 크기는 기관 양식이 기준이라 숫자를 적지 않음.\n"
RX[7]["note"] = "[근거] 사용자 프로필(업무용 인포그래픽은 흰 배경에 남색 · 회색, 강조 최소, 휴대전화에서 확대 없이 읽히게, 선명도 · 오탈자 확인).\n"
RX[8]["note"] = "[근거] 사용자 프로필(단톡방용 세로 이미지, 공지는 대상 · 일정 · 장소 · 요청 행동). 줄 수(4~6줄)는 우리 기준(판단).\n"
RX[9]["note"] = "[근거] TAESTEP 앱 화면의 꾸밈 기준(2026-12-17) · 메인 화면 색(2026-12-24: 먹색 #121314 + 주황 #F0863A 하나, 강조는 밝은 무채색). 0.15초는 원칙 3의 도구 기준.\n"
RX[10]["note"] = "[판단] 금색은 수료 · 표창 맥락의 제안. 복장 · 계급장은 「소방 레퍼런스」 교안이 기준. 실제 출력 크기 · 여백은 출력 업체 규격 확인 필요.\n"
RX[11]["note"] = "[근거] 공기호흡기 교안 규칙(교안을 고치면 활동지도 같은 숫자 · 순서로 새 판). 칸 높이의 구체적 수치는 정하지 않음(양식 기준).\n"
for i in range(12): D.add(rx_slide(i))

@D.add
def prompt(n, N):
    p = "pm"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "처방 번호와 조건 한 줄이면 시킬 수 있습니다")]
    ex = [("교안", "TAESTEP 으로 「○○」 교안을 만들어 줘. 레퍼런스 006 의 처방 01(이론 교안)대로 —<br>스위스 모더니즘 + 플랫, 남색 #0B1B33 에 강조는 주황 #E8590C 하나,<br>글자 24 이상, 장마다 단정형 제목과 결론 띠, 클릭마다 하나씩."),
          ("보고", "이 보고서를 처방 06(학교장 업무보고)으로 슬라이드로 바꿔 줘.<br>첫 내용 장에 건의 사항, 원문 숫자 그대로, 없는 숫자는 「확인 필요」."),
          ("공지", "이 안내를 처방 09(단톡방 공지 그림)로 세로 한 장 만들어 줘.<br>맨 위 한 줄에 무엇을 · 언제까지, 날짜에는 요일, 개인정보는 빼고.")]
    ys = [240, 470, 660]; hs = [206, 166, 166]
    for k, (t, c) in enumerate(ex):
        els += [D.tag(p, 110, ys[k] + 8, 110, t, fill=ORG if k == 0 else NAVY, step=k + 1, anim="rise", dur=0.4),
                D.code(p, 240, ys[k], 1570, hs[k], c, fs=26, valign="middle", step=k + 1, anim="fade", delay=0.1)]
    els += D.band(p, "「예쁘게」 대신 처방 번호 — 결과가 달라지는 말로 시킵니다", 4)
    return D.slide("prompt", els, D.light_bg(n), "[클릭] 1 · 2 · 3 예문, 4 결론 띠.\n[쓰는 법] 처방 번호 + 바꾸고 싶은 조건(색 · 장 수 · 대상)만 덧붙인다. 더 많은 지시어는 레퍼런스 009(디자인 지시어 사전).\n" + NOTE)

@D.add
def source(n, N):
    p = "sc"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원칙은 원자료에서, 처방은 우리 결정에서 왔습니다")]
    rows = [("원자료", "디자인스킨 허브 「디자인 처방전 161」(design.duonhub.kr · 미래이음연구소 편집) — 직접 읽음"),
            ("원자료의 원본", "nextlevelbuilder/ui-ux-pro-max-skill (MIT License) — 사이트가 밝힌 출처, 저장소는 직접 열지 않음"),
            ("대비 기준", "W3C WCAG 2.x — 본문 글자 4.5:1 · 큰 글자와 면 3:1. 화면의 대비 숫자는 그 식으로 계산"),
            ("우리 결정", "이 저장소의 작업 규칙(품질 기준 · 시인성 점검 · 앱 화면 꾸밈 · 교안 담당 규칙)"),
            ("우리 판단", "열두 처방의 팔레트 · 글자 · 움직임 기준, 견본 그림. 써 보고 고쳐 갈 제안입니다")]
    for k, (t, d) in enumerate(rows):
        y = 240 + k * 126
        els += [D.card(p, 110, y, 1700, 110, anim="rise", dur=0.5, delay=k * 0.08, stroke=ORG if k == 4 else LINE, sw=3 if k == 4 else 2),
                T(p, 140, y, 300, 110, t, fs=30, color=ORG if k == 4 else NAVY, weight=800, valign="middle", lh=1.2, anim="fade", delay=0.1 + k * 0.08),
                T(p, 450, y, 1340, 110, d, fs=26, color=INK, weight=500, valign="middle", lh=1.4, anim="fade", delay=0.15 + k * 0.08)]
    els += D.band(p, "실제 강의실 · 인쇄 · 휴대전화에서 써 본 뒤 처방을 고쳐 갑니다", 1, y=892)
    return D.slide("source", els, D.light_bg(n), "[클릭] 1 결론 띠.\n[확인하지 못한 것] 원본 저장소(GitHub)의 원문, 실제 빔프로젝터 · 인쇄물 · 휴대전화에서의 색. 팔레트는 화면 계산값(대비)까지만 확인.\n" + NOTE)

if __name__ == "__main__":
    make_tiles()
    D.save()
